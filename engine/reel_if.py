"""Impulso Fronterizo — reel vertical (1080×1920, 30 fps) hecho con las tarjetas ya publicadas. $0.

  python3 engine/reel_if.py --semana 2026-12-27            # «La semana en la frontera»: piezas de los 7 días previos
  python3 engine/reel_if.py --ids 2026-12-29-if-presentate 2026-12-29-if-0630-puentes ... --id <reel-id>

Voz: edge-tts (voces neuronales de Microsoft, gratis, sin llave; def. es-MX-JorgeNeural), con respaldo
kokoro (offline) si no hay red. IF_VOZ=es-MX-DaliaNeural cambia la voz; IF_VOZ=kokoro fuerza la offline.
Salida: salida/<id>/<id>.mp4 y copia en docs/reels/<id>.mp4 (la liga raw de GitHub es la que se da a Windsor).
Cada escena usa la tarjeta JPG de salida/<pieza>/ (o docs/tarjetas/) y su titular como narración,
salvo que la pieza tenga "reel": "texto para la voz".
"""
import argparse, asyncio, datetime as dt, glob, json, os, re, shutil, subprocess, sys, tempfile
import numpy as np, soundfile as sf
from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FUENTES = os.path.join(ROOT, "engine", "fonts")
NEG, NAR, BLA, AZUL = (12, 17, 25), (255, 120, 29), (245, 247, 250), (28, 56, 84)
SR = 24000
SERVICIO = ("0630", "0700", "0730", "0800")  # datos del día: no se reciclan en el resumen semanal


def F(n, s):
    return ImageFont.truetype(os.path.join(FUENTES, n), s)


def limpio(t):
    return re.sub(r"<[^>]+>", "", t or "").strip()


def voz_edge(texto, voz, wav):
    import edge_tts
    mp3 = wav[:-4] + ".mp3"
    asyncio.run(edge_tts.Communicate(texto, voz, rate="+4%").save(mp3))
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", mp3, "-ar", str(SR), "-ac", "1", wav], check=True)
    a, _ = sf.read(wav, dtype="float32")
    return a


_kok = None


def voz_kokoro(texto):
    global _kok
    if _kok is None:
        sys.path.insert(0, os.path.join(ROOT, "engine"))
        from kokoro_onnx import Kokoro
        from build import ensure_model
        _kok = Kokoro(*ensure_model())
    a, sr = _kok.create(texto, voice="em_alex", speed=1.05, lang="es-419")
    return np.asarray(a, dtype=np.float32)


def tarjeta(pid):
    for p in (f"salida/{pid}/{pid}.jpg", f"docs/tarjetas/{pid}.jpg"):
        if os.path.exists(os.path.join(ROOT, p)):
            return os.path.join(ROOT, p)
    sys.exit(f"Falta la tarjeta de {pid}")


def cuadro(img, chip, texto, out):
    im = Image.new("RGB", (1080, 1920), NEG); d = ImageDraw.Draw(im)
    d.rectangle([0, 0, 1080, 220], fill=AZUL)
    d.ellipse([60, 92, 92, 124], fill=NAR)
    d.text((110, 108), "IMPULSO FRONTERIZO", font=F("Montserrat-ExtraBold.ttf", 50), fill=BLA, anchor="lm")
    d.text((60, 190), "Dos países. Una frontera. Toda la información.", font=F("Inter-Regular.otf", 30), fill=(200, 210, 225), anchor="lm")
    fc = F("Montserrat-ExtraBold.ttf", 40); tw = d.textlength(chip, font=fc)
    d.rounded_rectangle([60, 270, 60 + tw + 50, 340], 16, fill=NAR); d.text((85, 305), chip, font=fc, fill=NEG, anchor="lm")
    im.paste(Image.open(img).convert("RGB").resize((960, 1200)), (60, 380))
    f = F("Montserrat-ExtraBold.ttf", 46); lineas, cur = [], ""
    for w in texto.split():
        t = (cur + " " + w).strip()
        if d.textlength(t, font=f) > 960 and cur:
            lineas.append(cur); cur = w
        else:
            cur = t
    lineas.append(cur); y = 1630
    for ln in lineas[:4]:
        d.text((540, y), ln, font=f, fill=BLA, anchor="mt"); y += 60
    im.save(out)


def escenas_semana(fin):
    """Piezas publicadas de los 7 días previos a `fin` (sin servicio del día ni preguntas), una por día y mejor puntaje, máx. 5."""
    f = dt.date.fromisoformat(fin); dias = {(f - dt.timedelta(days=k)).isoformat() for k in range(1, 8)}
    cand = []
    for p in glob.glob(os.path.join(ROOT, "visual/estado/*-if-*.json")):
        r = json.load(open(p, encoding="utf-8")); pid = r["id"]
        if pid[:10] not in dias or any(f"-if-{s}" in pid for s in SERVICIO) or "reel" in pid or not r.get("post_id"):
            continue
        h = os.path.join(ROOT, f"visual/{pid}.json")
        if os.path.exists(h) and os.path.exists(os.path.join(ROOT, f"docs/tarjetas/{pid}.jpg")):
            if json.load(open(h, encoding="utf-8")).get("plantilla") == "comunidad":
                continue  # las preguntas no son noticias de la semana
            cand.append((r.get("puntaje") or 0, pid))
    cand.sort(reverse=True); ids, dias_usados = [], set()
    for _, pid in cand:  # una pieza por día primero, luego el resto por puntaje
        if pid[:10] not in dias_usados and len(ids) < 5:
            ids.append(pid); dias_usados.add(pid[:10])
    for _, pid in cand:
        if pid not in ids and len(ids) < 5:
            ids.append(pid)
    ids = sorted(ids)
    return ids


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--ids", nargs="*"); ap.add_argument("--semana"); ap.add_argument("--id")
    a = ap.parse_args(); os.chdir(ROOT)
    if a.semana:
        ids = escenas_semana(a.semana); rid = a.id or f"{a.semana}-if-reel-semana"
        intro = ("ESTA SEMANA", "Esto pasó esta semana en la frontera, en Impulso Fronterizo.")
    else:
        ids = a.ids or []; rid = a.id or "reel-if"; intro = None
    if not ids:
        sys.exit("Sin piezas para el reel.")
    esc = []
    if intro:
        esc.append((tarjeta(ids[0]), *intro))
    for pid in ids:
        h = json.load(open(f"visual/{pid}.json", encoding="utf-8"))
        chip = limpio(h.get("seccion", "")).upper()
        if a.semana:
            d0 = dt.date.fromisoformat(pid[:10]); dn = ["LUNES", "MARTES", "MIÉRCOLES", "JUEVES", "VIERNES", "SÁBADO", "DOMINGO"][d0.weekday()]
            chip = f"{dn} {d0.day} · {chip}"
        esc.append((tarjeta(pid), chip[:34], h.get("reel") or limpio(h["titulo"]) + "."))
    esc.append((tarjeta(ids[-1] if not a.semana else ids[0]), "SÍGUENOS", "Cada dato lleva su fuente. Síguenos: Impulso Fronterizo."))
    voz = os.environ.get("IF_VOZ", "es-MX-JorgeNeural"); motor = "edge" if voz != "kokoro" else "kokoro"
    tmp = tempfile.mkdtemp(); lista, pistas = [], []
    for i, (img, chip, txt) in enumerate(esc):
        try:
            if motor != "edge":
                raise RuntimeError("kokoro forzada")
            au = voz_edge(txt, voz, f"{tmp}/v{i}.wav")
        except Exception as e:
            if motor == "edge":
                print(f"AVISO: edge-tts falló ({e}); el reel sale con kokoro"); motor = "kokoro"
                pistas = [voz_kokoro(t) for _, _, t in esc[:i]] if i else []
            au = voz_kokoro(txt)
        pistas.append(au)
    for i, ((img, chip, txt), au) in enumerate(zip(esc, pistas)):
        au = np.concatenate([np.zeros(int(.25 * SR)), au, np.zeros(int(.4 * SR))]).astype(np.float32); pistas[i] = au
        p = f"{tmp}/e{i}.png"; cuadro(img, chip, txt, p); lista.append((p, len(au) / SR))
    v = np.concatenate(pistas); T = len(v) / SR
    if not 3 <= T <= 90:
        sys.exit(f"Duración fuera de rango para reel: {T:.1f} s")
    t = np.arange(len(v)) / SR
    pad = sum(np.sin(2 * np.pi * f * t) for f in (110, 164.8, 220, 277.2)) * .012 * (.6 + .4 * np.sin(2 * np.pi * t / 8))
    mix = v + pad * np.minimum(1, np.minimum(t / 1.5, (T - t) / 1.5))
    sf.write(f"{tmp}/a.wav", (mix / max(1, np.abs(mix).max() / .95)).astype(np.float32), SR)
    with open(f"{tmp}/l.txt", "w") as fh:
        for p, du in lista:
            fh.write(f"file '{p}'\nduration {du:.3f}\n")
        fh.write(f"file '{lista[-1][0]}'\n")
    os.makedirs(f"salida/{rid}", exist_ok=True); out = f"salida/{rid}/{rid}.mp4"
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", f"{tmp}/l.txt", "-i", f"{tmp}/a.wav",
                    "-vf", "fps=30,format=yuv420p", "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-c:a", "aac", "-b:a", "160k",
                    "-shortest", "-movflags", "+faststart", out], check=True)
    os.makedirs("docs/reels", exist_ok=True); shutil.copy(out, f"docs/reels/{rid}.mp4")
    print(f"[reel-if] {out} · {T:.1f} s · voz {voz if motor == 'edge' else 'kokoro em_alex'} · piezas: {', '.join(ids)}")


if __name__ == "__main__":
    main()
