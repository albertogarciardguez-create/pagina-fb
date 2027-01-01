#!/usr/bin/env python3
"""Publicador de la cola (corre en GitHub Actions; ver agentes/AGENTES.md).

Cada archivo cola/<id>.json es una publicación autorizada:
  {"id": "2026-11-19-sf-a-bravos", "pagina": "senorfutbol" | "impulsoreal" | "pulsofronterizo",
   "motor": "reel" | "diorama" | "anime" | "largo" | "post", "historia": "stories/....json" (post: "posts/....json"),
   "hora": "2026-11-19 13:15",                       # hora de Ciudad Juárez
   "redes": ["facebook", "instagram", "youtube", "tiktok"],
   "titulo": "Título para YouTube (opcional)", "texto": "texto del post (opcional; si no, sale de post.txt)"}
Si la historia trae "redes_textos" {"facebook": "...", "instagram": "...", "youtube": {"titulo", "descripcion"},
"tiktok": "..."}, cada red usa su texto (TikTok va a la bandeja: su texto queda en el estado para pegarlo).

El estado de cada una queda en cola/estado/<id>.json. El video se genera una sola vez y se guarda como
archivo del release "cola" del repositorio, para que las corridas siguientes no lo vuelvan a generar.

  python3 engine/publicador.py --revisar     # imprime trabajo=si|no y generar=si|no (para el workflow)
  python3 engine/publicador.py               # genera y publica lo que toca
  python3 engine/publicador.py --simular     # igual, pero sin llamar a las API ni generar (prueba)
"""
import glob, json, os, re, subprocess, sys, time, unicodedata
from datetime import datetime, timezone
from zoneinfo import ZoneInfo

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "engine"))
import redes  # noqa: E402

TZ = ZoneInfo("America/Ciudad_Juarez")
MOTORES = {"reel": "engine/build.py", "diorama": "engine/build_diorama.py", "anime": "engine/build_anime.py", "largo": "engine/build_largo.py",
           "post": "engine/build_post.py",  # post = foto de Facebook (no reel), solo red "facebook"
           "visual": "engine/build_visual.py",
           "if": "engine/build_if.py",  # Impulso Fronterizo 2.0 (foto), solo "facebook"  # visual = noticias visuales de IR (22 dic 2026), foto, solo "facebook"
           "presentador": "engine/presentador.py",  # Alberto a cámara (lipsync); el agente sube el MP4 al release antes
           "plastilina": "engine/build_plastilina.py",  # documental 3D de IR; plastilina.yml deja el MP4 en el release antes
           "comic": "engine/build_comic.py",  # presentador ilustrado de IR (2D, lip sync)
           "sabiduria": "engine/build_sabiduria.py",  # IR · Sabiduría en 15 segundos (frase + ElevenLabs, 23 dic 2026)
           "vineta": "engine/build_vineta.py",
           "remotion": "engine/build_remotion.py"}  # SF · El Debate y Leyendas de la Liga MX (Remotion, 31 dic 2026; agentes/SF-REMOTION.md)
FOTOS = ("post", "visual", "if", "vineta")  # motores que producen una foto (JPG), no un video
PREF = {"senorfutbol": "SF", "impulsoreal": "IR", "pulsofronterizo": "PF",
        "impulsofronterizo": "PF"}  # misma página de Facebook («Pulso Fronterizo»): secretos PF_
ESPERAN_HORA = {"instagram": 5 * 60, "tiktok": 30 * 60}  # se mandan hasta (hora - margen); FB y YouTube se programan desde ya
MAX_INTENTOS = 3
CADUCA = 36 * 3600  # una publicación que no salió 36 h después de su hora ya no se manda (noticias viejas)
SIMULAR = "--simular" in sys.argv


def log(*a):
    print("[publicador]", *a, flush=True)


def env(n):
    return os.environ.get(n, "").strip()


def epoch(hora):
    return datetime.strptime(hora, "%Y-%m-%d %H:%M").replace(tzinfo=TZ).timestamp()


def hora_red(item, red):
    """Cada red puede tener su propia hora: "horas": {"tiktok": "2026-11-20 19:00"}; si no, usa "hora"."""
    return epoch(item.get("horas", {}).get(red, item["hora"]))


def metricas_pendientes():
    """Una vez al día, después de las 6 am, si hay secretos de Meta o YouTube."""
    if not (env("SF_FB_TOKEN") or env("IR_FB_TOKEN") or env("YT_CLIENT_ID")) or datetime.now(TZ).hour < 6:
        return False
    p = os.path.join(ROOT, "cola", "metricas", "seguidores.json")
    hoy = datetime.now(TZ).strftime("%Y-%m-%d")
    return not (os.path.exists(p) and hoy in json.load(open(p, encoding="utf-8")))


def estado_path(i):
    return os.path.join(ROOT, "cola", "estado", f"{i}.json")


def cargar_estado(i):
    p = estado_path(i)
    return json.load(open(p, encoding="utf-8")) if os.path.exists(p) else {"redes": {}}


def guardar_estado(i, est):
    os.makedirs(os.path.dirname(estado_path(i)), exist_ok=True)
    est["actualizado"] = datetime.now(TZ).strftime("%Y-%m-%d %H:%M")
    json.dump(est, open(estado_path(i), "w", encoding="utf-8"), ensure_ascii=False, indent=1)


def credenciales(red, pagina):
    p = PREF[pagina]
    need = {"facebook": [f"{p}_FB_PAGE_ID", f"{p}_FB_TOKEN"],
            "instagram": [f"{p}_IG_ID", f"{p}_FB_TOKEN"],
            "youtube": ["YT_CLIENT_ID", "YT_CLIENT_SECRET", f"{p}_YT_REFRESH"],
            "tiktok": ["TIKTOK_CLIENT_KEY", "TIKTOK_CLIENT_SECRET", f"{p}_TIKTOK_REFRESH"]}[red]
    faltan = [n for n in need if not env(n)]
    return (None, faltan) if faltan else ([env(n) for n in need], [])


def pendientes(item, est, ahora):
    """Redes que toca intentar en esta corrida."""
    out = []
    for red in item.get("redes", []):
        ts = hora_red(item, red)
        r = est["redes"].get(red, {})
        if r.get("omitido", "").startswith("faltan secretos") and credenciales(red, item["pagina"])[0] and ahora < ts + CADUCA:
            est["redes"].pop(red)  # ya se configuraron los secretos: se vuelve a intentar
            r = {}
        if r.get("ok") or r.get("omitido") or r.get("intentos", 0) >= MAX_INTENTOS:
            continue
        if ahora < ts - ESPERAN_HORA.get(red, 10 ** 9):
            continue
        out.append(red)
    return out


def terminado(item, est):
    return all(est["redes"].get(r, {}).get("ok") or est["redes"].get(r, {}).get("omitido")
               or est["redes"].get(r, {}).get("intentos", 0) >= MAX_INTENTOS for r in item.get("redes", []))


def items():
    for f in sorted(glob.glob(os.path.join(ROOT, "cola", "*.json"))):
        try:
            it = json.load(open(f, encoding="utf-8"))
        except Exception as e:
            log("JSON inválido:", os.path.basename(f), e)
            continue
        it.setdefault("id", os.path.basename(f)[:-5])
        if it.get("pagina") not in PREF or it.get("motor", "reel") not in MOTORES or not it.get("hora"):
            log("item incompleto (pagina/motor/hora):", it["id"])
            continue
        yield it


def gh(*args, check=True):
    return subprocess.run(["gh", *args], cwd=ROOT, check=check, capture_output=True, text=True)


def asegurar_video(item, est):
    """Devuelve (mp4, texto). Genera el video si no existe; si ya se generó en otra corrida, lo baja del release."""
    historia = json.load(open(os.path.join(ROOT, item["historia"]), encoding="utf-8"))
    sid = historia["id"]
    carpeta = os.path.join(ROOT, "salida", sid)
    ext = ".jpg" if item.get("motor") in FOTOS else ".mp4"
    mp4 = os.path.join(carpeta, f"{sid}{ext}")
    if not os.path.exists(mp4) and est.get("video") and not SIMULAR:
        os.makedirs(carpeta, exist_ok=True)
        r = gh("release", "download", "cola", "-p", f"{item['id']}{ext}", "-O", mp4, "--clobber", check=False)
        if r.returncode:
            log("no pude bajar el video del release; lo genero de nuevo:", r.stderr.strip()[:200])
    if not os.path.exists(mp4):
        if SIMULAR:
            return "(simulado)" + ext, item.get("texto") or historia.get("post", "")
        log("generando", item["historia"], "con", MOTORES[item.get("motor", "reel")])
        r = subprocess.run([sys.executable, MOTORES[item.get("motor", "reel")], item["historia"]], cwd=ROOT,
                           capture_output=True, text=True)
        print(r.stdout[-3000:], r.stderr[-3000:], flush=True)
        if r.returncode:
            raise RuntimeError(f"el motor falló ({r.returncode}): " + (r.stderr or r.stdout)[-1200:])
        if "AVISO" in r.stdout + r.stderr:
            est["aviso"] = [l for l in (r.stdout + r.stderr).splitlines() if "AVISO" in l][-1][:300]
        gh("release", "view", "cola", check=False).returncode and gh(
            "release", "create", "cola", "--title", "Cola de publicación", "--notes",
            "Videos generados por el publicador automático (agentes/AGENTES.md).", check=False)
        tmp = os.path.join(carpeta, f"{item['id']}{ext}")
        if tmp != mp4:
            subprocess.run(["cp", mp4, tmp], check=True)
        r = gh("release", "upload", "cola", tmp, "--clobber", check=False)
        if r.returncode == 0:
            repo = env("GITHUB_REPOSITORY")
            est["video"] = f"https://github.com/{repo}/releases/download/cola/{item['id']}{ext}" if repo else True
        else:
            log("AVISO: no pude guardar el video en el release:", r.stderr.strip()[:200])
    post = os.path.join(carpeta, "post.txt")
    texto = item.get("texto") or (open(post, encoding="utf-8").read().split("\n---\n")[0].strip() if os.path.exists(post) else historia.get("post", ""))
    return mp4, texto


def leer_historia(item):
    try:
        return json.load(open(os.path.join(ROOT, item["historia"]), encoding="utf-8"))
    except Exception:
        return {}


def textos_red(item):
    return leer_historia(item).get("redes_textos") or {}


# ---------------- Limpieza de títulos y hashtags para YouTube ----------------
# Hashtags genéricos que no le dicen nada a YouTube sobre el tema (y se ven como spam).
HASHTAGS_GENERICOS = {"viral", "videoviral", "viralvideo", "vídeoviral", "video", "videos", "shorts", "short", "shortvideo",
                      "shortsvideo", "shortvideos", "shorstvideo", "shortsfeed", "shortsviral", "youtubeshorts", "fyp", "foryou",
                      "parati", "paratii", "tendencia", "trending", "audiencia", "exito", "éxito", "motivacion", "motivación",
                      "reels", "reel", "tiktok"}
MAX_HASHTAGS = 4


class Duplicado(Exception):
    pass


def es_short(item, historia=None):
    """Vertical = Short. Los largos (motor "largo" o historia con "formato": "horizontal") no llevan #Shorts."""
    historia = historia if historia is not None else leer_historia(item)
    return item.get("motor") != "largo" and historia.get("formato") != "horizontal"


def limpiar_titulo(titulo, short=True):
    t = (titulo or "").strip().split("\n")[0]
    t = re.sub(r"^\s*(t[ií]tulo|title)\s*[:：-]\s*", "", t, flags=re.I)   # "Título: ..." que se cuela del guion
    t = re.sub(r"^\s*\d{1,2}\s*[.)\-]\s+", "", t)                        # "1. ..." numeración de lista
    t = re.sub(r"(?<!\w)#[A-Za-z\u00C0-\u024F][\w\u00C0-\u024F]*", " ", t)   # todos los hashtags (no "#1")
    t = re.sub(r"(?<!\S)#(?=\s|$)", " ", t)                                     # "#" sueltos
    t = re.sub(r"\s+", " ", t).strip(" |·-–—,;:")
    if len(t) > 90:
        t = t[:90].rsplit(" ", 1)[0].rstrip(" |·-–—,;:") + "…"
    return f"{t} #Shorts" if short else t


def limpiar_hashtags(texto):
    """Quita los "#" sueltos, los hashtags genéricos y los repetidos; deja máximo MAX_HASHTAGS del tema."""
    vistos, n = set(), 0

    def cambia(m):
        nonlocal n
        tag = m.group(2)
        k = norm(tag)
        if not tag or k in HASHTAGS_GENERICOS or k in vistos or n >= MAX_HASHTAGS:
            return m.group(1)
        vistos.add(k)
        n += 1
        return m.group(1) + "#" + tag

    t = re.sub(r"(^|\s)#((?:[A-Za-z\u00C0-\u024F][\w\u00C0-\u024F]*)?)(?=\s|$)", cambia, texto or "")
    return "\n".join(re.sub(r"[ \t]{2,}", " ", ln).strip() for ln in t.split("\n")).strip()


def norm(s):
    s = unicodedata.normalize("NFD", (s or "").lower())
    return re.sub(r"[^a-z0-9]+", "", "".join(c for c in s if unicodedata.category(c) != "Mn"))


def base_historia(ruta):
    """diorama/2026-11-15-don-ernesto-reel.json y -youtube.json son la misma historia."""
    b = os.path.splitext(os.path.basename(ruta or ""))[0]
    return re.sub(r"-(reel|youtube|tiktok|facebook|ig|instagram|horizontal|vertical)$", "", b)


def revisar_duplicado_youtube(item, titulo, short):
    """YouTube castiga el contenido repetido: una historia va una sola vez como Short y una como video largo."""
    base, clave = base_historia(item.get("historia")), norm(titulo.replace("#Shorts", ""))
    for otro in items():
        if otro["id"] == item["id"]:
            continue
        yt = cargar_estado(otro["id"]).get("redes", {}).get("youtube", {})
        if not yt.get("ok") or es_short(otro) != short:
            continue
        previo = yt.get("titulo") or otro.get("titulo") or ""
        if base_historia(otro.get("historia")) == base or (clave and norm(previo.replace("#Shorts", "")) == clave):
            raise Duplicado(f"ya se publicó en YouTube como {otro['id']} ({yt.get('url') or 'sin liga'})")


def publicar(red, item, mp4, texto, cred, ahora):
    tr = textos_red(item).get(red)
    if red == "youtube" and isinstance(tr, dict):
        item = {**item, "titulo": item.get("titulo") or tr.get("titulo")}
        texto = tr.get("descripcion") or texto
    elif isinstance(tr, str) and tr.strip() and not item.get("texto"):
        texto = tr.strip()
    ts = hora_red(item, red)
    futuro = ts > ahora + 15 * 60
    if SIMULAR:
        return {"id": "simulado", "url": None, "programado": futuro and red in ("facebook", "youtube")}
    if red == "facebook" and item.get("motor") in FOTOS:
        return redes.facebook_foto(cred[0], cred[1], mp4, texto, ts if futuro else None)
    if item.get("motor") in FOTOS:
        raise ValueError(f"las publicaciones de foto solo van a Facebook, no a {red}")
    if red == "facebook":
        return redes.facebook_reel(cred[0], cred[1], mp4, texto, ts if futuro else None)
    if red == "instagram":
        return redes.instagram_reel(cred[0], cred[1], mp4, texto)
    if red == "youtube":
        short = es_short(item)
        titulo = limpiar_titulo(item.get("titulo") or texto.split("\n")[0], short)
        revisar_duplicado_youtube(item, titulo, short)
        texto = limpiar_hashtags(texto)
        tags = [h.lstrip("#") for h in texto.split() if h.startswith("#") and len(h) > 1]
        when = datetime.fromtimestamp(ts, timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ") if futuro else None
        res = redes.youtube_short(*cred, mp4, titulo, texto, when, tags, {"senorfutbol": "17", "pulsofronterizo": "25"}.get(item["pagina"], "22"))
        return {**res, "titulo": titulo}
    if red == "tiktok":
        res = redes.tiktok_borrador(*cred, mp4)
        return {**(res or {}), "texto_para_pegar": texto}
    raise ValueError(red)


def base_juego():
    try:
        return (json.load(open(os.path.join(ROOT, "config", "juego.json"), encoding="utf-8")).get("base_url") or "").rstrip("/")
    except Exception:
        return ""


def lista_comentarios(item):
    """Comentarios de la página en su propio reel: "comentario" (texto, al salir) o "comentarios" [{"texto", "horas"}]
    (horas después de la publicación; p. ej. el link del juego a las 0 h y las respuestas a las 24 h)."""
    out = [{"texto": item["comentario"], "horas": 0}] if item.get("comentario") else []
    out += [c for c in item.get("comentarios", []) if c.get("texto")]
    base = base_juego()
    # {juego} = dirección pública de los juegos; si no está configurada, ese comentario no se pone (no exponer la de GitHub)
    return [{**c, "texto": c["texto"].replace("{juego}", base)} if "{juego}" not in c["texto"] or base else {**c, "omitir": True} for c in out]


def comentario_pendiente(item, est, ahora):
    fb = est.get("redes", {}).get("facebook", {})
    if not (fb.get("ok") and fb.get("id") and fb.get("id") != "simulado"):
        return []
    hechos = est.get("comentarios", {})
    t0 = epoch(item["hora"])
    return [k for k, c in enumerate(lista_comentarios(item))
            if not c.get("omitir") and not hechos.get(str(k), {}).get("ok") and hechos.get(str(k), {}).get("intentos", 0) < MAX_INTENTOS
            and t0 + 120 + 3600 * float(c.get("horas", 0)) <= ahora < t0 + CADUCA + 3600 * float(c.get("horas", 0))]


def comentar(item, est, ks):
    cred, _ = credenciales("facebook", item["pagina"])
    if not cred or SIMULAR:
        return
    lista = lista_comentarios(item)
    hechos = est.setdefault("comentarios", {})
    for k in ks:
        prev = hechos.get(str(k), {})
        try:
            res = redes.facebook_comentario(cred[1], est["redes"]["facebook"]["id"], lista[k]["texto"])
            hechos[str(k)] = {"ok": True, **res, "fecha": datetime.now(TZ).strftime("%Y-%m-%d %H:%M")}
            log(item["id"], f"comentario {k} OK")
        except Exception as e:
            hechos[str(k)] = {"ok": False, "error": str(e)[:300], "intentos": prev.get("intentos", 0) + 1}
            log(item["id"], f"comentario {k} ERROR", str(e)[:300])
    guardar_estado(item["id"], est)


def siguiente(ahora):
    """Segundos hasta la próxima red que espera su hora (IG/TikTok); -1 si no hay ninguna."""
    prox = None
    for item in items():
        est = cargar_estado(item["id"])
        if est.get("estado") in ("completo", "caducado", "error"):
            continue
        for red in item.get("redes", []):
            r = est["redes"].get(red, {})
            if red not in ESPERAN_HORA or r.get("ok") or r.get("omitido") or r.get("intentos", 0) >= MAX_INTENTOS:
                continue
            t = hora_red(item, red) - ESPERAN_HORA[red] + 60
            if t > ahora and (prox is None or t < prox):
                prox = t
    return -1 if prox is None else int(prox - ahora)


def main():
    ahora = time.time()
    if "--siguiente" in sys.argv:
        print(f"espera={siguiente(ahora)}")
        return
    revisar = "--revisar" in sys.argv
    trabajo = generar = False
    resumen = []
    for item in items():
        est = cargar_estado(item["id"])
        ks = comentario_pendiente(item, est, ahora)
        if ks:
            trabajo = True
            if not revisar:
                comentar(item, est, ks)
        if est.get("estado") in ("completo", "caducado"):
            continue
        if item.get("solo_render"):  # genera y guarda el MP4/JPG en el release, sin publicar: el agente lo programa por Windsor
            if est.get("video") or est.get("estado") == "error":
                continue
            trabajo = generar = True
            if revisar:
                continue
            try:
                asegurar_video(item, est)
            except Exception as e:
                est["error_video"] = str(e)[-1500:]
                est["intentos_video"] = est.get("intentos_video", 0) + 1
                if est["intentos_video"] >= MAX_INTENTOS:
                    est["estado"] = "error"
                log("ERROR al generar", item["id"], e)
            guardar_estado(item["id"], est)
            continue
        ts = epoch(item["hora"])
        if ahora > ts + CADUCA and not any(r.get("ok") for r in est["redes"].values()):
            est["estado"] = "caducado"
            if not revisar:
                guardar_estado(item["id"], est)
                log("caducado (pasaron más de 36 h de su hora):", item["id"])
            trabajo = True
            continue
        reds = pendientes(item, est, ahora)
        if not reds:
            continue
        trabajo = True
        if not est.get("video"):
            generar = True
        if revisar:
            continue
        try:
            mp4, texto = asegurar_video(item, est)
        except Exception as e:
            est["error_video"] = str(e)[-1500:]
            est["intentos_video"] = est.get("intentos_video", 0) + 1
            if est["intentos_video"] >= MAX_INTENTOS:
                est["estado"] = "error"
            guardar_estado(item["id"], est)
            log("ERROR al generar", item["id"], e)
            continue
        for red in reds:
            cred, faltan = credenciales(red, item["pagina"])
            r = est["redes"].get(red, {})
            if cred is None and not SIMULAR:
                est["redes"][red] = {"omitido": "faltan secretos: " + ", ".join(faltan)}
                log(item["id"], red, "omitido (faltan secretos)")
                continue
            try:
                res = publicar(red, item, mp4, texto, cred, ahora)
                est["redes"][red] = {"ok": True, **res, "fecha": datetime.now(TZ).strftime("%Y-%m-%d %H:%M")}
                log(item["id"], red, "OK", res.get("url") or "")
            except Duplicado as e:
                est["redes"][red] = {"omitido": f"duplicado: {e}"}
                log(item["id"], red, "omitido (duplicado)", e)
            except Exception as e:
                est["redes"][red] = {"ok": False, "error": str(e)[:500], "intentos": r.get("intentos", 0) + 1}
                log(item["id"], red, "ERROR", str(e)[:300])
        if terminado(item, est):
            est["estado"] = "completo"
        guardar_estado(item["id"], est)
        resumen.append((item, est))
    medir = metricas_pendientes()
    if revisar and env("GITHUB_STEP_SUMMARY"):
        nombres = [f"{p}_{n}" for p in ("SF", "IR", "PF") for n in ("FB_PAGE_ID", "FB_TOKEN", "IG_ID", "YT_REFRESH", "TIKTOK_REFRESH")]
        nombres += ["YT_CLIENT_ID", "YT_CLIENT_SECRET", "TIKTOK_CLIENT_KEY", "TIKTOK_CLIENT_SECRET"]
        with open(env("GITHUB_STEP_SUMMARY"), "a", encoding="utf-8") as f:
            f.write("### Secretos que ve el publicador\n\n" + " · ".join(f"{n} {'✅' if env(n) else '—'}" for n in nombres) + "\n\n")
    if revisar:
        print(f"trabajo={'si' if trabajo or medir else 'no'}")
        print(f"generar={'si' if generar else 'no'}")
        return
    if medir and not SIMULAR:
        try:
            import metricas
            metricas.main()
            log("indicadores actualizados: cola/metricas/RESUMEN.md")
        except Exception as e:
            log("AVISO: no pude actualizar indicadores:", str(e)[:300])
    if resumen and env("GITHUB_STEP_SUMMARY"):
        with open(env("GITHUB_STEP_SUMMARY"), "a", encoding="utf-8") as f:
            f.write("| Publicación | Hora | Red | Resultado |\n|---|---|---|---|\n")
            for it, est in resumen:
                for red, r in est["redes"].items():
                    res = "✅ " + (r.get("url") or "") if r.get("ok") else ("⏭️ " + r["omitido"] if r.get("omitido") else "❌ " + r.get("error", "")[:120])
                    f.write(f"| {it['id']} | {it['hora']} | {red} | {res} |\n")


if __name__ == "__main__":
    main()
