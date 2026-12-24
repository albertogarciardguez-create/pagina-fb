#!/usr/bin/env python3
"""Sabiduría en 15 segundos · Impulso Real (módulo sabiduria-en-15-segundos, 23 dic 2026).

Una frase verificada por video (10–15 s, 1080×1920, 30 fps, H.264 + AAC): la frase aparece desde el cuadro 0
y se revela palabra por palabra con la voz; ilustración de grabado animada; autor y obra al final; firma discreta.

  python3 engine/build_sabiduria.py sabiduria/<id>.json --preview   # hoja salida/<id>/revision.png (+ cuadro0.jpg)
  python3 engine/build_sabiduria.py sabiduria/<id>.json             # salida/<id>/<id>.mp4 + post.txt + creditos.json

Voz (cambio de Alberto, 23 dic): Jorge de Microsoft (es-MX-JorgeNeural, edge), con "gancho_voz" = frase corta antes de la cita.
Estilos de Impulso Real (24 dic, referencias de Alberto): "estilo": "hud" (grafito, retícula, íconos de línea) o "biblia"
(ilustración plana cálida) → engine/sabiduria_plano.html. Plantillas: "F" = collage editorial (engine/sabiduria_collage.html); las demás, engine/sabiduria.html.
Con "voz": "elevenlabs", ElevenLabs es obligatoria (voice_id y modelo de config/voz.json, o "eleven" en la historia), con marcas de
tiempo por carácter. Cada audio se guarda en ~/.cache/senorfutbol/voz/ para no volver a cobrarlo. Antes de generar
consulta el saldo; si no alcanza, o si ElevenLabs falla, el video NO se hace (no se sustituye la voz sin permiso de
Alberto). Solo la hoja de revisión (--preview) puede salir con la voz gratis de Microsoft y lo marca como PRUEBA.

Historia: id, frase, resaltar [palabras], autor, obra, kicker (gancho escrito del segundo 0), escena (reloj…),
plantilla (A–F), categoria, fuente {cita, urls}, eleven {estabilidad, estilo, velocidad}, post, redes_textos, hashtags.
"""
import asyncio, base64, hashlib, io, json, os, subprocess, sys, urllib.error, urllib.request
import numpy as np
import soundfile as sf

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ENGINE = os.path.join(ROOT, "engine")
CACHE = os.path.expanduser("~/.cache/senorfutbol/voz")
FPS, SR, LEAD = 30, 44100, 0.22


def log(*a):
    print("[sabiduria]", *a, flush=True)


def _llave():
    k = os.environ.get("ELEVENLABS_API_KEY", "").strip()
    p = os.path.expanduser("~/.config/senorfutbol/elevenlabs.key")
    if not k and os.path.exists(p):
        k = open(p).read().strip()
    return k


def _api(path, key, body=None):
    req = urllib.request.Request("https://api.elevenlabs.io" + path, data=json.dumps(body).encode() if body else None,
                                 method="POST" if body else "GET", headers={"xi-api-key": key, "Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=120) as r:
        return json.loads(r.read())


def eleven_mcp(h, out):
    """Audio ya generado con ElevenLabs desde el conector de Claude (historia: voz_eleven {url, words, voice_id, modelo, creditos}).
    Sirve mientras falte el secreto ELEVENLABS_API_KEY en GitHub: el runner baja el MP3 una vez y lo guarda en caché."""
    v = h["voz_eleven"]; os.makedirs(CACHE, exist_ok=True)
    cm = os.path.join(CACHE, "sabiduria-" + hashlib.sha1((v.get("generation_id") or v["url"]).encode()).hexdigest()[:16] + ".mp3")
    if not os.path.exists(cm):
        with urllib.request.urlopen(v["url"], timeout=120) as r:
            open(cm, "wb").write(r.read())
    mp3 = os.path.join(out, "voz.mp3"); open(mp3, "wb").write(open(cm, "rb").read())
    json.dump({"voice_id": v.get("voice_id"), "modelo": v.get("modelo"), "creditos": v.get("creditos"), "via": "conector ElevenLabs (Claude)"},
              open(os.path.join(out, "creditos.json"), "w"), ensure_ascii=False, indent=1)
    return mp3, [(w["start"], w["end"], w["text"]) for w in v["words"]], "elevenlabs"


def pausas(mp3, ws, h, out):
    """Silencios con intención después de las palabras que cierran idea (pausas {"tiempo…": 0.45}), sin acelerar ni estirar la voz."""
    ps = h.get("pausas") or {}
    if not ps:
        return mp3, ws
    wav = os.path.join(out, "voz_p.wav")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", mp3, "-ac", "1", "-ar", str(SR), wav], check=True)
    a, _ = sf.read(wav); a = a if a.ndim == 1 else a.mean(1); piezas, nuevo, corr, i0 = [], [], 0.0, 0
    for k, (t0, t1, tx) in enumerate(ws):
        nuevo.append((t0 + corr, t1 + corr, tx))
        if tx in ps and k + 1 < len(ws):
            cut = int((t1 + ws[k + 1][0]) / 2 * SR); piezas += [a[i0:cut], np.zeros(int(ps[tx] * SR))]; i0 = cut; corr += ps[tx]
    piezas.append(a[i0:]); sf.write(wav, np.concatenate(piezas).astype(np.float32), SR)
    return wav, nuevo


def eleven(h, out):
    if h.get("voz_eleven"):
        return eleven_mcp(h, out)
    cfg = json.load(open(os.path.join(ROOT, "config", "voz.json")))["elevenlabs"]
    e = h.get("eleven", {})
    vid, modelo = e.get("voice_id", cfg["voice_id"]), e.get("modelo", cfg.get("modelo", "eleven_multilingual_v2"))
    vs = {"stability": e.get("estabilidad", 0.5), "similarity_boost": e.get("similitud", 0.8), "style": e.get("estilo", 0.3),
          "use_speaker_boost": True, "speed": e.get("velocidad", 0.95)}
    body = {"text": h["frase"], "model_id": modelo, "voice_settings": vs}
    clave = hashlib.sha1(json.dumps([vid, body], sort_keys=True).encode()).hexdigest()[:16]
    os.makedirs(CACHE, exist_ok=True); cj = os.path.join(CACHE, f"sabiduria-{clave}.json")
    cred = {"voice_id": vid, "modelo": modelo, "caracteres": len(h["frase"]), "cache": os.path.exists(cj)}
    if not os.path.exists(cj):
        key = _llave()
        if not key:
            raise RuntimeError("falta la llave de ElevenLabs (secreto ELEVENLABS_API_KEY)")
        try:
            sub = _api("/v1/user/subscription", key)
            cred.update(antes_usados=sub.get("character_count"), limite=sub.get("character_limit"))
            if sub.get("character_limit") and sub["character_limit"] - sub.get("character_count", 0) < len(h["frase"]) * 2:
                raise RuntimeError(f"ALERTA: créditos de ElevenLabs insuficientes ({sub['character_count']}/{sub['character_limit']})")
        except urllib.error.HTTPError as x:
            log("no se pudo leer el saldo (", x.code, "); sigo")
        try:
            r = _api(f"/v1/text-to-speech/{vid}/with-timestamps?output_format=mp3_44100_128", key, body)
        except urllib.error.HTTPError as x:
            raise RuntimeError(f"ElevenLabs respondió {x.code}: {x.read().decode('utf-8', 'ignore')[:300]}")
        json.dump(r, open(cj, "w"))
    r = json.load(open(cj)); mp3 = os.path.join(out, "voz.mp3"); open(mp3, "wb").write(base64.b64decode(r["audio_base64"]))
    al = r.get("alignment") or r.get("normalized_alignment"); ws, cur = [], None
    for ch, a, b in zip(al["characters"], al["character_start_times_seconds"], al["character_end_times_seconds"]):
        if ch.isspace():
            cur = None; continue
        if cur is None:
            cur = [a, b, ""]; ws.append(cur)
        cur[1] = b; cur[2] += ch
    json.dump(cred, open(os.path.join(out, "creditos.json"), "w"), ensure_ascii=False, indent=1)
    log("voz ElevenLabs", "(caché, sin costo)" if cred["cache"] else f"(nueva: {len(h['frase'])} caracteres)")
    return mp3, [tuple(w) for w in ws], "elevenlabs"


def texto_voz(h):
    return ((h.get("gancho_voz", "") + " ") if h.get("gancho_voz") else "") + h["frase"]


def edge(h, out):
    """Voz de la serie (Alberto, 23 dic): Jorge de Microsoft, español de México. Gratis, con tiempos reales por palabra."""
    import edge_tts
    mp3 = os.path.join(out, "voz.mp3")

    async def f():
        b, w = b"", []
        async for x in edge_tts.Communicate(texto_voz(h), h.get("edge_voz", "es-MX-JorgeNeural"), rate=h.get("edge_rate", "-4%"),
                                            pitch=h.get("edge_tono", "-4Hz"), boundary="WordBoundary").stream():
            if x["type"] == "audio":
                b += x["data"]
            else:
                w.append((x["offset"] / 1e7, (x["offset"] + x["duration"]) / 1e7, x["text"]))
        open(mp3, "wb").write(b); return w
    for k in range(3):
        try:
            return mp3, asyncio.run(f()), "edge · " + h.get("edge_voz", "es-MX-JorgeNeural")
        except Exception as e:
            if k == 2:
                raise
            log("reintento de voz:", e.__class__.__name__)


def palabras(h, ws):
    """Reparte los tiempos de la voz sobre las palabras tal como se escriben (con su puntuación); las del gancho hablado van marcadas."""
    ng = len(h.get("gancho_voz", "").split())
    toks, out, j = texto_voz(h).split(), [], 0
    for k, tk in enumerate(toks):
        if j < len(ws):
            a, b = ws[j][0], ws[j][1]; j += 1
        else:
            a = b = out[-1]["t1"] if out else 0
        out.append({"w": tk, "t0": round(a + LEAD, 3), "t1": round(b + LEAD, 3), **({"gancho": True} if k < ng else {})})
    return out


def mezcla(mp3, out, total, seed, eventos=(), h=None):
    h = h or {}
    v = os.path.join(out, "voz.wav")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", mp3, "-ac", "1", "-ar", str(SR), "-af",
                    "highpass=f=70,acompressor=threshold=-20dB:ratio=2.5:attack=5:release=150:makeup=2,alimiter=limit=0.9", v], check=True)
    a, _ = sf.read(v); a = a if a.ndim == 1 else a.mean(1)
    N = int(total * SR); t = np.arange(N) / SR; rng = np.random.default_rng(seed); voz = np.zeros(N)
    i0 = int(LEAD * SR); voz[i0:i0 + len(a)] = a[:max(0, N - i0)]
    pad = sum(np.sin(2 * np.pi * f * t + rng.random() * 6) * g for f, g in [(55, .5), (82.4, .35), (110, .3), (164.8, .18), (220, .08)])
    pad *= (0.8 + 0.2 * np.sin(2 * np.pi * t / 7)) * np.minimum(1, t / 1.2) * np.minimum(1, (total - t) / 1.5)
    ar = np.convolve(rng.standard_normal(N), np.ones(30) / 30, "same") * np.minimum(1, t / .5)  # arena
    mix = voz + pad / np.abs(pad).max() * 0.045 + ar / (np.abs(ar).max() + 1e-9) * 0.012
    if eventos:  # golpes de papel y sellos del collage (efectos generados, sin archivos de terceros)
        sys.path.insert(0, ENGINE); import build_diorama as D
        for e in eventos:
            x = D.sfx_sig(e["k"], rng); i = int(max(0, e["t"]) * SR); n = min(len(x), N - i)
            if n > 0:
                mix[i:i + n] += x[:n] * {"sello": .55, "campana": .3, "whoosh": .45, "tick": .7}.get(e["k"], .9)
        for k in (range(1, int(total)) if h.get("plantilla") == "F" else ()):  # tic del reloj
            x = D.sfx_sig("tick", rng); i = int((k + 0.6) * SR); n = min(len(x), N - i)
            if n > 0:
                mix[i:i + n] += x[:n] * 0.25
    w = os.path.join(out, "mezcla.wav"); sf.write(w, np.clip(mix, -1, 1).astype(np.float32), SR); return w


def main():
    h = json.load(open(sys.argv[1], encoding="utf-8")); prev = "--preview" in sys.argv
    out = os.path.join(ROOT, "salida", h["id"]); os.makedirs(out, exist_ok=True)
    if h.get("voz", "jorge") == "elevenlabs":
        try:
            mp3, ws, motor = eleven(h, out)
        except Exception as e:
            if not prev:
                sys.exit(f"ALERTA ElevenLabs: {e}. No se genera el video (la serie no cambia de voz sin autorización).")
            log("AVISO: sin ElevenLabs en esta sesión (", str(e)[:120], "); la hoja de revisión usa Jorge")
            mp3, ws, motor = edge(h, out)
    else:
        mp3, ws, motor = edge(h, out)
    mp3, ws = pausas(mp3, ws, h, out)
    dur = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", mp3], capture_output=True, text=True).stdout)
    W = palabras(h, ws); fin_voz = W[-1]["t1"]
    total = round(min(15.0, max(10.0, fin_voz + h.get("cola", 3.2))), 2)
    if fin_voz > 14.0:
        sys.exit(f"La frase dura {fin_voz:.1f} s con la voz: es demasiado larga para 15 s")
    tm = {"words": W, "total": total, "fin_voz": fin_voz, "voz": motor}
    json.dump(tm, open(os.path.join(out, "timing.json"), "w"), ensure_ascii=False, indent=1)
    log(f"voz {motor}: {dur:.1f} s · video {total:.1f} s")
    from PIL import Image
    from playwright.sync_api import sync_playwright
    with sync_playwright() as pw:
        br = pw.chromium.launch(args=["--disable-gpu", "--allow-file-access-from-files"]); pg = br.new_page(viewport={"width": 1080, "height": 1920})
        er = []; pg.on("pageerror", lambda e: er.append(str(e)))
        pg.add_init_script(f"window.STORY={json.dumps(h, ensure_ascii=False)};window.TIMING={json.dumps(tm, ensure_ascii=False)};")
        pg.goto(f"file://{ENGINE}/" + ("sabiduria_plano.html" if h.get("estilo") in ("hud", "biblia") else "sabiduria_collage.html" if h.get("plantilla") == "F" else "sabiduria.html"))
        try:
            pg.wait_for_function("window.READY===true", timeout=30000)
        except Exception:
            sys.exit("Error en la plantilla: " + "; ".join(er))
        cua = lambda t: base64.b64decode(pg.evaluate("t=>window.frame(t)", t))
        open(os.path.join(out, "cuadro0.jpg"), "wb").write(cua(0))
        if prev:
            ts = [0, .3, .8, 1.5, 2.5, 3.5, fin_voz * .65, fin_voz * .85, fin_voz + .8, total - .3]
            hj = Image.new("RGB", (5 * 280, 2 * 490), (30, 30, 30))
            for k, t in enumerate(ts):
                hj.paste(Image.open(io.BytesIO(cua(t))).resize((270, 480)), (k % 5 * 280 + 5, k // 5 * 490 + 5))
            hj.save(os.path.join(out, "revision.png")); br.close(); log("hoja lista:", os.path.join(out, "revision.png")); return
        au = mezcla(mp3, out, total, int(hashlib.md5(h["id"].encode()).hexdigest()[:8], 16), pg.evaluate("window.EVENTS||[]"), h); mp4 = os.path.join(out, h["id"] + ".mp4")
        ff = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "image2pipe", "-framerate", str(FPS), "-c:v", "mjpeg", "-i", "-", "-i", au,
                               "-c:v", "libx264", "-preset", "medium", "-crf", "18", "-pix_fmt", "yuv420p", "-r", str(FPS), "-c:a", "aac", "-b:a", "192k",
                               "-shortest", "-movflags", "+faststart", mp4], stdin=subprocess.PIPE)
        for f in range(int(total * FPS)):
            ff.stdin.write(cua(f / FPS))
        ff.stdin.close(); ff.wait(); br.close()
    open(os.path.join(out, "portada.jpg"), "wb").write(open(os.path.join(out, "cuadro0.jpg"), "rb").read())
    open(os.path.join(out, "post.txt"), "w", encoding="utf-8").write((h.get("post", "") + "\n\n" + " ".join(h.get("hashtags", []))).strip() + "\n")
    log("listo:", mp4)


if __name__ == "__main__":
    main()
