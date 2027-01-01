#!/usr/bin/env python3
"""Series de Señor Fútbol hechas en Remotion (31 dic 2026, pedido de Alberto): «El Debate de Señor Fútbol» y
«Leyendas de la Liga MX». Plantillas en remotion-sf/src (Debate.tsx, Leyenda.tsx); elenco fijo en remotion-sf/elenco.json.

  python3 engine/build_remotion.py episodios/<id>.json            # salida/<id>/<id>.mp4 + portada.jpg + post.txt + textos.md
  python3 engine/build_remotion.py episodios/<id>.json --preview  # voz + hoja salida/<id>/revision.png (render rápido a 40 %)

Episodio (JSON):
  comunes: id, serie ("debate" | "leyendas"), chip (p. ej. "LIGA MX"), resalta [palabras en lima], cc {"frase hablada": "16"}
           (cambia la frase por dígitos en los subtítulos), cierre {say, q [2 líneas], opts [2]}, portada {etiqueta, titulo (<em>, \\n), sub},
           titulo_video, post (Facebook), redes_textos {tiktok, youtube_titulo, youtube}, hashtags, sources.
  debate:   pregunta (pantalla 0–4 s, <em> y \\n), turnos [{quien: "A"|"B", say, plano (general|cerca|medio|dividida|reaccion|graf),
           interrumpe (entra 0.35 s antes de que acabe el otro), reaccion (corte al que escucha a la mitad), gap,
           graf {k: dato|versus|lista|marcador, …, fuente}}]. El primer turno dice la pregunta. Analistas FICTICIOS (elenco fijo).
  leyendas: jugador {nombre, corto (espalda de la camiseta), apodo, c1, c2, num (solo si está verificado),
           foto {src (ruta dentro de remotion-sf/public), credito, licencia} SOLO con licencia libre}, escenas [{say, gap,
           vis {k: gancho|retrato|ruta|linea|cifras|titulos|legado|marcador|dato|versus|lista, …}}].
Voz: edge (Jorge/Dalia, con tiempos por palabra); si no hay red, kokoro (aviso). Música original generada (numpy).
El render usa el Chromium local (/opt/pw-browsers o ~/.cache/ms-playwright); en GitHub Actions lo instala el publicador.
"""
import asyncio, glob, hashlib, json, os, re, shutil, subprocess, sys

import numpy as np
import soundfile as sf

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REM = os.path.join(ROOT, "remotion-sf")
FPS = 30
SR = 44100
CACHE = os.path.expanduser("~/.cache/senorfutbol/remotion")
AVISOS = []


def aviso(t):
    AVISOS.append(t)
    print("AVISO:", t, flush=True)


# ---------------- voz ----------------
def voz_edge(texto, voz, rate, pitch, mp3):
    import edge_tts

    async def run():
        c = edge_tts.Communicate(texto, voz, rate=rate, pitch=pitch, boundary="WordBoundary")
        pal, audio = [], bytearray()
        async for ch in c.stream():
            if ch["type"] == "audio":
                audio.extend(ch["data"])
            elif ch["type"] == "WordBoundary":
                pal.append([ch["text"], ch["offset"] / 1e7, (ch["offset"] + ch["duration"]) / 1e7])
        open(mp3, "wb").write(bytes(audio))
        return pal

    for intento in range(3):
        try:
            return asyncio.run(run())
        except Exception as e:  # red inestable
            err = e
    raise RuntimeError(f"edge-tts: {err}")


def voz_kokoro(texto, wav):
    sys.path.insert(0, os.path.join(ROOT, "engine"))
    from kokoro_onnx import Kokoro
    from build import ensure_model
    m, v = ensure_model()
    a, sr = Kokoro(m, v).create(texto, voice="em_alex", speed=1.08, lang="es-419")
    sf.write(wav, a, sr)
    d = len(a) / sr
    ws = texto.split()
    tot = sum(len(w) for w in ws) or 1
    pal, t = [], 0.05
    for w in ws:
        dd = (d - 0.1) * len(w) / tot
        pal.append([w.strip(".,;:¿?¡!\"«»"), t, t + dd * 0.9])
        t += dd
    return pal


def voz(texto, cfg):
    os.makedirs(CACHE, exist_ok=True)
    clave = hashlib.sha1(json.dumps([texto, cfg.get("voz"), cfg.get("rate"), cfg.get("pitch")]).encode()).hexdigest()[:16]
    mp3, js = os.path.join(CACHE, clave + ".mp3"), os.path.join(CACHE, clave + ".json")
    if os.path.exists(mp3) and os.path.exists(js):
        return mp3, json.load(open(js))
    try:
        pal = voz_edge(texto, cfg["voz"], cfg.get("rate", "+0%"), cfg.get("pitch", "+0Hz"), mp3)
        if os.path.getsize(mp3) < 2000:
            raise RuntimeError("audio vacío")
    except Exception as e:
        aviso(f"sin edge-tts ({e.__class__.__name__}): voz de respaldo kokoro")
        wav = os.path.join(CACHE, clave + ".wav")
        pal = voz_kokoro(texto, wav)
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", wav, "-b:a", "160k", mp3], check=True)
        js = os.path.join(CACHE, clave + ".k.json")  # no se guarda como edge
    json.dump(pal, open(js, "w"), ensure_ascii=False)
    return mp3, pal


def duracion(p):
    return float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", p],
                                capture_output=True, text=True).stdout.strip())


def envolvente(mp3):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", mp3, "-ac", "1", "-ar", "16000", "-f", "f32le", "-"], capture_output=True).stdout
    a = np.frombuffer(raw, dtype=np.float32)
    n = 16000 // FPS
    k = len(a) // n
    if k == 0:
        return [0]
    r = np.sqrt((a[:k * n].reshape(k, n) ** 2).mean(1))
    r = r / (np.percentile(r, 95) + 1e-6)
    r = np.convolve(r, [0.25, 0.5, 0.25], mode="same")
    return [round(float(min(1, max(0, x))), 3) for x in r]


# ---------------- música original ----------------
def musica(serie, total, wav):
    rng = np.random.default_rng(7)
    N = int(total * SR)
    t = np.arange(N) / SR
    out = np.zeros(N)

    def lp(x, k):
        y = np.copy(x)
        for i in range(1, len(y)):
            y[i] = y[i - 1] + k * (y[i] - y[i - 1])
        return y

    def pega(at, x, g):
        i0 = int(at * SR)
        if 0 <= i0 < N:
            i1 = min(N, i0 + len(x))
            out[i0:i1] += x[:i1 - i0] * g

    if serie == "debate":  # pulso de estudio, discreto: bombo suave, hi-hat y un bajo
        bt = 60 / 112
        y = np.arange(int(0.35 * SR)) / SR
        bombo = np.sin(2 * np.pi * (50 * y + 60 * (1 - np.exp(-y / 0.03)) * 0.03)) * np.exp(-y / 0.12)
        nz = rng.standard_normal(int(0.05 * SR))
        hat = (nz - lp(nz, 0.35)) * np.exp(-np.arange(len(nz)) / SR / 0.01)
        raiz = [55.0, 55.0, 49.0, 41.2]
        for b in range(int(total / bt) + 1):
            pega(b * bt, bombo, 0.55)
            pega((b + 0.5) * bt, hat, 0.18)
            f = raiz[(b // 4) % 4]
            yy = np.arange(int(bt * 0.9 * SR)) / SR
            pega(b * bt, np.sin(2 * np.pi * f * yy) * np.exp(-yy / 0.25) * 0.5 + np.sin(4 * np.pi * f * yy) * np.exp(-yy / 0.1) * 0.2, 0.5)
        # entrada (golpe + barrido)
        sw = rng.standard_normal(int(0.9 * SR)) * np.linspace(0, 1, int(0.9 * SR)) ** 2
        pega(0, lp(sw, 0.08), 0.5)
        out *= 0.16
    else:  # épica: acordes de cuerdas (menor), timbales cada compás y ambiente de estadio
        bt = 60 / 84
        acordes = [[110.0, 130.81, 164.81], [87.31, 110.0, 130.81], [130.81, 164.81, 196.0], [98.0, 123.47, 146.83]]
        comp = 4 * bt
        for c in range(int(total / comp) + 1):
            fs = acordes[c % 4]
            yy = np.arange(int(comp * 1.05 * SR)) / SR
            env = np.minimum(1, yy / 0.6) * np.minimum(1, (comp * 1.05 - yy) / 0.5)
            s = sum(sum(np.sin(2 * np.pi * f * k * d * yy) / k for k in range(1, 6)) for f in fs for d in (0.997, 1.003))
            pega(c * comp, s * env, 0.05 * min(1, 0.4 + c * 0.12))
            yk = np.arange(int(0.6 * SR)) / SR
            tim = np.sin(2 * np.pi * 65 * yk * (1 + 0.3 * np.exp(-yk / 0.05))) * np.exp(-yk / 0.35)
            pega(c * comp, tim, 0.6)
            if c % 2:
                pega(c * comp + 2.5 * bt, tim, 0.35)
        crowd = lp(rng.standard_normal(N), 0.05)
        crowd = crowd / (np.abs(crowd).max() + 1e-9) * (0.5 + 0.5 * np.sin(2 * np.pi * t / 11) ** 2)
        out += crowd * 0.25
        out *= 0.22
    fade = int(1.5 * SR)
    out[-fade:] *= np.linspace(1, 0, fade)
    out = np.clip(out, -1, 1)
    sf.write(wav, np.stack([out, out], 1).astype(np.float32), SR)


# ---------------- armado ----------------
def chrome():
    for c in [os.environ.get("REMOTION_CHROME", ""), "/opt/pw-browsers/chromium"] + sorted(glob.glob(os.path.expanduser("~/.cache/ms-playwright/chromium-*/chrome-linux*/chrome"))):
        if c and os.path.exists(c):
            return c
    return None


def fuentes_listas():
    d = os.path.expanduser("~/.local/share/fonts/senorfutbol")
    os.makedirs(d, exist_ok=True)
    nuevas = False
    for f in glob.glob(os.path.join(REM, "public", "fonts", "*.ttf")):
        if not os.path.exists(os.path.join(d, os.path.basename(f))):
            shutil.copy(f, d)
            nuevas = True
    if nuevas:
        subprocess.run(["fc-cache", "-f", d], check=False)


def npm_listo():
    if not os.path.isdir(os.path.join(REM, "node_modules", "@remotion", "cli")):
        subprocess.run(["npm", "install", "--no-audit", "--no-fund"], cwd=REM, check=True)


def agrupa(pal):
    g, n, prev = 0, 0, None
    for p in pal:
        corta = prev is not None and (n >= 3 or p["de"] - prev["a"] > 8 or p["linea"] != prev["linea"] or re.search(r"[.,;:?!]$", prev["t"]))
        if corta:
            g += 1
            n = 0
        p["g"] = g
        n += 1
        prev = p
    for p in pal:
        p["t"] = re.sub(r"^[,;:]+|[,;:.]+$", "", p["t"])
    return pal


def aplica_cc(pal, cc):
    if not cc:
        return pal
    norm = lambda s: re.sub(r"[^\wáéíóúñü]", "", s.lower())
    frases = sorted(((k.split(), v) for k, v in cc.items()), key=lambda x: -len(x[0]))
    out, i = [], 0
    while i < len(pal):
        for ws, rep in frases:
            tramo = pal[i:i + len(ws)]
            if len(tramo) == len(ws) and all(norm(a["t"]) == norm(b) for a, b in zip(tramo, ws)) and all(x["linea"] == tramo[0]["linea"] for x in tramo):
                cola = re.search(r"[.,;:?!]+$", tramo[-1]["t"])
                out.append({**tramo[0], "t": rep + (cola.group(0) if cola else ""), "a": tramo[-1]["a"]})
                i += len(ws)
                break
        else:
            out.append(pal[i])
            i += 1
    return out


def normaliza(mp4):
    """Volumen de redes (≈ -16 LUFS), sin volver a codificar el video."""
    tmp = mp4 + ".tmp.mp4"
    r = subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", mp4, "-c:v", "copy", "-af", "loudnorm=I=-16:TP=-1.5:LRA=11", "-c:a", "aac", "-b:a", "192k",
                        "-movflags", "+faststart", tmp])
    if r.returncode == 0:
        os.replace(tmp, mp4)
    else:
        aviso("no se pudo normalizar el volumen")


def construir(ruta, preview=False):
    h = json.load(open(ruta, encoding="utf-8"))
    sid, serie = h["id"], h.get("serie", "debate")
    elenco = json.load(open(os.path.join(REM, "elenco.json"), encoding="utf-8"))
    sal = os.path.join(ROOT, "salida", sid)
    pub = os.path.join(REM, "public", "ep", sid)
    shutil.rmtree(pub, ignore_errors=True)
    os.makedirs(sal, exist_ok=True)
    os.makedirs(pub, exist_ok=True)
    piezas = h["turnos"] if serie == "debate" else h["escenas"]
    piezas = piezas + [dict(h["cierre"], _cierre=True)]
    t = 0.35
    lineas, palabras = [], []
    vistos = set()
    for i, pz in enumerate(piezas):
        quien = pz.get("quien", "A") if serie == "debate" else "N"
        cfg = elenco["narrador"] if quien == "N" else elenco[quien]
        if pz.get("_cierre") and serie == "debate":
            cfg = elenco[pz.get("quien", "B")]
            quien = pz.get("quien", "B")
        mp3, pal = voz(pz["say"], cfg)
        d = duracion(mp3)
        de = t - (0.35 if pz.get("interrumpe") and i else 0)
        src = f"ep/{sid}/l{i:02d}.mp3"
        shutil.copy(mp3, os.path.join(REM, "public", src))
        fde, fa = int(round(de * FPS)), int(round((de + d) * FPS))
        L = {k: v for k, v in pz.items() if k not in ("say",)}
        L.update({"de": fde, "a": fa, "src": src, "env": envolvente(mp3), "quien": quien})
        if serie == "debate" and not pz.get("_cierre"):
            if quien not in vistos:
                L["cintillo"] = True
                vistos.add(quien)
            otro = "B" if quien == "A" else "A"
            pl = pz.get("plano")
            if i == 0 and h.get("pregunta"):
                planos = [{"de": fde, "plano": "pregunta", "quien": quien}]
                if d > 4.5:
                    planos.append({"de": fde + int(4.2 * FPS), "plano": "cerca", "quien": quien})
            elif pz.get("graf"):
                planos = [{"de": fde, "plano": "medio", "quien": quien}, {"de": fde + int(0.9 * FPS), "plano": "graf", "quien": quien}]
            elif pl == "dividida":
                planos = [{"de": fde, "plano": "dividida", "quien": quien}]
            else:
                primero = pl or ("cerca" if i % 2 else "medio")
                planos = [{"de": fde, "plano": primero, "quien": quien}]
                if pz.get("reaccion"):
                    planos.append({"de": fde + int(d * 0.55 * FPS), "plano": "reaccion", "quien": otro})
                    planos.append({"de": fde + int((d * 0.55 + 1.3) * FPS), "plano": primero, "quien": quien})
                elif d > 5.5 and not pl:
                    planos.append({"de": fde + int(d * 0.6 * FPS), "plano": "general", "quien": quien})
            L["planos"] = planos
        lineas.append(L)
        for w in pal:
            palabras.append({"t": w[0], "de": int(round((de + w[1]) * FPS)), "a": int(round((de + w[2]) * FPS)), "linea": i})
        t = de + d + pz.get("gap", 0.22 if serie == "debate" else 0.38)
    cierre_de = lineas[-1]["de"]
    total = t + 2.6
    frames = int(total * FPS)
    palabras = agrupa(aplica_cc([p for p in palabras if p["linea"] < len(piezas) - 1], h.get("cc")))
    musica(serie, total, os.path.join(pub, "musica.wav"))
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", os.path.join(pub, "musica.wav"), "-b:a", "192k", os.path.join(pub, "musica.mp3")], check=True)
    os.remove(os.path.join(pub, "musica.wav"))
    props = {k: v for k, v in h.items() if k not in ("turnos", "escenas", "post", "redes_textos", "sources", "hashtags", "cc")}
    props.update({"lineas": lineas, "palabras": palabras, "duracion": frames, "musica": f"ep/{sid}/musica.mp3",
                  "cierre": {"q": h["cierre"]["q"], "opts": h["cierre"]["opts"], "de": cierre_de}})
    if serie == "debate":
        props["elenco"] = elenco
    if props.get("jugador", {}).get("foto"):
        f = props["jugador"]["foto"]
        if not (f.get("licencia") and f.get("credito")) or not os.path.exists(os.path.join(REM, "public", f["src"])):
            aviso("foto sin licencia/crédito o sin archivo: el episodio sale sin foto")
            props["jugador"].pop("foto")
    pj = os.path.join(sal, "props.json")
    json.dump(props, open(pj, "w"), ensure_ascii=False)
    print(f"[remotion] {sid}: {total:.1f} s, {len(lineas)} líneas", flush=True)
    if total > 92 or total < 55:
        aviso(f"duración {total:.1f} s fuera de 60–90 s")

    npm_listo()
    fuentes_listas()
    comp = "Debate" if serie == "debate" else "Leyenda"
    base = ["npx", "remotion"]
    extra = ["--props", pj, "--log", "error", "--timeout", "120000"]
    ch = chrome()
    if ch:
        extra += ["--browser-executable", ch]
    conc = os.environ.get("REMOTION_CONCURRENCY", str(max(1, min(4, (os.cpu_count() or 2)))))
    # portada
    subprocess.run(base + ["still", "src/index.ts", "Portada" + comp, os.path.join(sal, "portada.png"), "--frame", "0"] + extra, cwd=REM, check=True)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", os.path.join(sal, "portada.png"), "-q:v", "2", os.path.join(sal, "portada.jpg")], check=True)
    if preview:
        mp4 = os.path.join(sal, "preview.mp4")
        subprocess.run(base + ["render", "src/index.ts", comp, mp4, "--scale", "0.4", "--concurrency", conc, "--crf", "28"] + extra, cwd=REM, check=True)
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", mp4, "-vf", f"fps=16/{total:.2f},tile=8x2:padding=6:color=white", "-frames:v", "1",
                        os.path.join(sal, "revision.png")], check=True)
        print(os.path.join(sal, "revision.png"))
    else:
        mp4 = os.path.join(sal, f"{sid}.mp4")
        subprocess.run(base + ["render", "src/index.ts", comp, mp4, "--concurrency", conc, "--crf", "20", "--audio-bitrate", "192k"] + extra, cwd=REM, check=True)
        normaliza(mp4)
        print(mp4)
    # textos
    tags = " ".join(h.get("hashtags", []))
    post = (h.get("post", "") + ("\n\n" + tags if tags else "")).strip()
    open(os.path.join(sal, "post.txt"), "w", encoding="utf-8").write(post + "\n")
    rt = h.get("redes_textos", {})
    md = [f"# {h.get('titulo_video', sid)}", "", "## Facebook", post, "", "## TikTok", rt.get("tiktok", post), "",
          "## YouTube Shorts", "Título: " + rt.get("youtube_titulo", h.get("titulo_video", "")), "", rt.get("youtube", post), "",
          "## Pregunta", " ".join(h["cierre"]["q"]), "", "## Fuentes"] + [f"- {s}" for s in h.get("sources", [])]
    open(os.path.join(sal, "textos.md"), "w", encoding="utf-8").write("\n".join(md) + "\n")
    if not preview:
        shutil.rmtree(pub, ignore_errors=True)


if __name__ == "__main__":
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    if not args:
        print(__doc__)
        sys.exit(1)
    construir(args[0], preview="--preview" in sys.argv)
