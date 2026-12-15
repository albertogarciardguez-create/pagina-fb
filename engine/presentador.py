#!/usr/bin/env python3
"""Señor Fútbol · Presentador (talking head con la cara de Alberto, autorizada por él el 15 dic 2026).

  python3 engine/presentador.py presentador/<id>.json            # MP4 1080×1920 25 fps + post.txt en salida/<id>/
  python3 engine/presentador.py presentador/<id>.json --preview  # solo voz + cuadros de muestra (sin lipsync)

Esquema (presentador/<id>.json):
  {"id": "2026-12-15-sf-presentador-bicampeon", "voz": "es-MX-JorgeNeural", "tono": "-2Hz", "rate": "+6%",
   "gancho": "Hay algo que <em>nadie</em> dice",          # portada (cuadro 0)
   "escenario": "podcast" | "noticiero" | "pizarra",     # foto ~/.config/senorfutbol/presentador-<escenario>.png
   "segmentos": [
     {"t": "P", "say": "...", "plano": "cerca|medio"},       # presentador a cámara (lipsync)
     {"t": "G", "say": "...", "img": "salida/<post>/<post>.jpg" | "posts/<post>.json", "chip": "DATO"}  # gráfico con voz en off
   ],
   "resalta": ["bicampeón", "once"],                         # palabras en recuadro lima
   "post": "...", "hashtags": [...], "sources": [...], "redes_textos": {...}}

Lipsync: SadTalker (código abierto, Apache-2.0) en CPU, ~2.7 s por cuadro con 2 núcleos.
  - SADTALKER = carpeta del repo con .venv y checkpoints (def. ~/SadTalker).
  - Foto fuente: PRESENTADOR_FOTO o ~/.config/senorfutbol/presentador.png (estudio ya compuesto, 1080×1920).
    La foto NO va en git (decisión de seguridad del 15 dic): vive en Google Drive de Alberto, carpeta «SF Presentador»
    (presentador-podcast.jpg, -noticiero.jpg, -pizarra.jpg); el agente la baja a ~/.config/senorfutbol/ en cada corrida.
  Instalación (una vez por sesión, ~5 min, todo desde GitHub/PyPI): bash presentador/instalar.sh
Etiqueta de IA: el video lleva «Animación y voz con IA» (Meta pide etiquetar personas realistas alteradas con IA).
"""
import json, os, subprocess, sys, asyncio, shutil
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

RAIZ = Path(__file__).resolve().parent.parent
W, H, FPS = 1080, 1920, 25
LIMA = (181, 225, 47)
F = RAIZ / "engine/fonts"


def font(n, s):
    return ImageFont.truetype(str(F / n), s)


def sh(c):
    subprocess.run(c, shell=True, check=True)


def dur(p):
    return float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(p)]))


async def _tts(txt, out, voz, rate, tono):
    import edge_tts
    c = edge_tts.Communicate(txt, voz, rate=rate, pitch=tono, boundary="WordBoundary")
    words = []
    with open(out, "wb") as f:
        async for ch in c.stream():
            if ch["type"] == "audio":
                f.write(ch["data"])
            elif ch["type"] == "WordBoundary":
                words.append([ch["offset"] / 1e7, (ch["offset"] + ch["duration"]) / 1e7, ch["text"]])
    return words


def voz(h, tmp):
    t = 0.0
    for i, s in enumerate(h["segmentos"]):
        s["words"] = asyncio.run(_tts(s["say"], tmp / f"l{i}.mp3", h.get("voz", "es-MX-JorgeNeural"), h.get("rate", "+6%"), h.get("tono", "-2Hz")))
        sh(f"ffmpeg -y -loglevel error -i {tmp}/l{i}.mp3 -af apad=pad_dur={s.get('gap', 0.25)} -ar 16000 -ac 1 {tmp}/l{i}.wav")
        s["dur"], s["t0"] = dur(tmp / f"l{i}.wav"), t
        t += s["dur"]
    (tmp / "todo.txt").write_text("".join(f"file 'l{i}.wav'\n" for i in range(len(h["segmentos"]))))
    sh(f"ffmpeg -y -loglevel error -f concat -safe 0 -i {tmp}/todo.txt -c copy {tmp}/voz.wav")
    P = [i for i, s in enumerate(h["segmentos"]) if s["t"] == "P"]
    (tmp / "p.txt").write_text("".join(f"file 'l{i}.wav'\n" for i in P))
    sh(f"ffmpeg -y -loglevel error -f concat -safe 0 -i {tmp}/p.txt -c copy {tmp}/presentador.wav")
    return t


def lipsync(tmp, foto):
    st = Path(os.environ.get("SADTALKER", Path.home() / "SadTalker"))
    out = tmp / "st"
    if out.exists():
        shutil.rmtree(out)
    sh(f"cd {st} && .venv/bin/python inference.py --driven_audio {tmp}/presentador.wav --source_image {foto} "
       f"--result_dir {out} --still --preprocess full --size 256 --expression_scale 1.15 --cpu > {tmp}/sadtalker.log 2>&1")
    return sorted(out.glob("*.mp4"))[0]


def frames_video(path, w, h):
    p = subprocess.Popen(["ffmpeg", "-loglevel", "error", "-i", str(path), "-vf", f"scale={w}:{h},fps={FPS}", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
    while True:
        b = p.stdout.read(w * h * 3)
        if len(b) < w * h * 3:
            break
        yield Image.frombytes("RGB", (w, h), b)


def img_grafico(s):
    ref = s["img"]
    if ref.endswith(".json"):
        pid = json.load(open(RAIZ / ref))["id"]
        ref = f"salida/{pid}/{pid}.jpg"
        if not (RAIZ / ref).exists():
            sh(f"cd {RAIZ} && python3 engine/build_post.py {s['img']} > /dev/null")
    return Image.open(RAIZ / ref if not ref.startswith("/") else ref).convert("RGB")


def plano(fr, tipo, k):
    """cerca = primer plano de la cara (corte de cámara); medio = plano completo con empuje lento."""
    z = (1.32 if tipo == "cerca" else 1.0) + 0.035 * k
    cw, ch = int(W / z), int(H / z)
    cy = 0.47 if tipo == "cerca" else 0.5
    x0, y0 = (W - cw) // 2, int((H - ch) * cy)
    return fr.crop((x0, y0, x0 + cw, y0 + ch)).resize((W, H), Image.BICUBIC)


def subtitulo(d, words, t, resalta):
    act = [w for w in words if w[0] <= t + 0.05]
    if not act:
        return
    i = len(act) - 1
    g0 = (i // 3) * 3
    grupo = words[g0:g0 + 3]
    f = font("Montserrat-ExtraBold.ttf", 76)
    piezas = [w[2] for w in grupo]
    anchos = [d.textlength(p, font=f) for p in piezas]
    total = sum(anchos) + 24 * (len(piezas) - 1)
    if total > W - 100:  # palabras largas: baja la letra para que no se corte en los bordes
        f = font("Montserrat-ExtraBold.ttf", int(76 * (W - 100) / total) - 1)
        anchos = [d.textlength(p, font=f) for p in piezas]
        total = sum(anchos) + 24 * (len(piezas) - 1)
    x, y = (W - total) / 2, 300
    for j, (p, a) in enumerate(zip(piezas, anchos)):
        es_act = g0 + j == i
        clave = p.strip("¿?¡!.,…").lower() in resalta
        if es_act or clave:
            d.rounded_rectangle([x - 12, y - 6, x + a + 12, y + 92], 14, fill=LIMA if clave else (255, 255, 255))
            d.text((x, y), p, font=f, fill=(18, 18, 18))
        else:
            d.text((x, y), p, font=f, fill=(255, 255, 255), stroke_width=6, stroke_fill=(0, 0, 0))
        x += a + 24


def marca(d, t):
    d.rounded_rectangle([40, 70, 380, 124], 27, fill=(18, 18, 18))
    d.text((64, 80), "SEÑOR FÚTBOL", font=font("Montserrat-ExtraBold.ttf", 30), fill=LIMA)
    fi = font("Montserrat-SemiBold.ttf", 24)
    d.text((W - 40 - d.textlength("Animación y voz con IA", font=fi), H - 70), "Animación y voz con IA", font=fi, fill=(200, 200, 200))


def componer(h, tmp, total, st_video, salida):
    res = {w.lower() for w in h.get("resalta", [])}
    pv = frames_video(st_video, W, H) if st_video else None
    foto = Image.open(h["_foto"]).convert("RGB") if not st_video else None
    enc = subprocess.Popen(f"ffmpeg -y -loglevel error -f rawvideo -pix_fmt rgb24 -s {W}x{H} -r {FPS} -i - -i {tmp}/voz.wav "
                           f"-f lavfi -i \"sine=f=110:r=44100,volume=0.012,aecho=0.8:0.7:500:0.4,tremolo=f=2:d=0.4\" "
                           f"-filter_complex \"[1:a][2:a]amix=inputs=2:duration=first:normalize=0[a]\" -map 0:v -map \"[a]\" "
                           f"-c:v libx264 -preset veryfast -crf 20 -pix_fmt yuv420p -c:a aac -b:a 160k -shortest {salida}",
                           shell=True, stdin=subprocess.PIPE)
    ult = None
    for s in h["segmentos"]:
        n = int(round(s["dur"] * FPS))
        g = img_grafico(s) if s["t"] == "G" else None
        for k in range(n):
            t = k / FPS
            if s["t"] == "P":
                if pv:  # si al lipsync le faltan unos cuadros al final, se sostiene el último
                    ult = next(pv, None) or ult
                fr = ult if pv else foto
                fr = plano(fr, s.get("plano", "medio"), t / max(s["dur"], 1))
            else:
                fr = Image.new("RGB", (W, H), (18, 18, 18))
                z = 0.88 + 0.04 * t / s["dur"]
                gi = g.resize((int(W * z), int(W * z * g.height / g.width)))
                fr.paste(gi, ((W - gi.width) // 2, 520 + int(20 * (1 - t / s["dur"]))))
                if s.get("chip"):
                    dd = ImageDraw.Draw(fr)
                    fc = font("Montserrat-ExtraBold.ttf", 30)
                    cw = dd.textlength(s["chip"], font=fc) / 2 + 28
                    dd.rounded_rectangle([W // 2 - cw, 450, W // 2 + cw, 505], 27, fill=LIMA)
                    dd.text((W // 2, 478), s["chip"], font=font("Montserrat-ExtraBold.ttf", 30), fill=(18, 18, 18), anchor="mm")
            d = ImageDraw.Draw(fr)
            marca(d, t)
            subtitulo(d, s["words"], t, res)
            enc.stdin.write(fr.tobytes())
    enc.stdin.close()
    enc.wait()


def main():
    hp = Path(sys.argv[1])
    h = json.load(open(hp))
    prev = "--preview" in sys.argv
    out = RAIZ / "salida" / h["id"]
    tmp = out / "tmp"
    tmp.mkdir(parents=True, exist_ok=True)
    cfg = Path.home() / ".config/senorfutbol"
    cands = [cfg / f"presentador-{h.get('escenario', 'podcast')}.{e}" for e in ("png", "jpg")] + [cfg / "presentador-podcast.jpg", cfg / "presentador.png"]
    h["_foto"] = os.environ.get("PRESENTADOR_FOTO") or str(next((c for c in cands if c.exists()), cands[0]))
    total = voz(h, tmp)
    print(f"[presentador] voz: {total:.1f} s · a cámara: {sum(s['dur'] for s in h['segmentos'] if s['t'] == 'P'):.1f} s")
    stv = None if prev else (Path(os.environ["LIPSYNC_LISTO"]) if os.environ.get("LIPSYNC_LISTO") else lipsync(tmp, h["_foto"]))
    mp4 = out / f"{h['id']}{'-preview' if prev else ''}.mp4"
    componer(h, tmp, total, stv, mp4)
    txt = h.get("post", "") + "\n\n" + " ".join(h.get("hashtags", []))
    (out / "post.txt").write_text(txt.strip() + "\n")
    sh(f"ffmpeg -y -loglevel error -ss 0.3 -i {mp4} -frames:v 1 {out}/cuadro0.jpg")
    print(f"[presentador] listo: {mp4}")


if __name__ == "__main__":
    main()
