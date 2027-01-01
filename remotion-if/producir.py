#!/usr/bin/env python3
"""Impulso Fronterizo · noticiero en Remotion (vertical 1080×1920, 30–60 s, $0).

  python3 producir.py noticias/<id>.json            # voz + música + MP4 + portada + textos en ../salida/<id>/
  python3 producir.py noticias/<id>.json --hoja     # además, hoja de revisión con 8 cuadros (revision.jpg)

Flujo: cada escena con `say` se narra con edge-tts (voz neuronal es-MX-JorgeNeural, gratis, sin llave) y sus
marcas de palabra dan los subtítulos sincronizados; la música informativa se genera aquí (original, bajo volumen);
las duraciones se calculan solas y se pasan como props a Remotion. Nada del código cambia entre noticias:
solo el JSON (ver LEEME.md).
"""
import asyncio, hashlib, json, math, os, re, shutil, subprocess, sys, wave
from pathlib import Path

import numpy as np

RAIZ = Path(__file__).resolve().parent
SALIDA = RAIZ.parent / "salida"
CACHE = Path.home() / ".cache" / "impulsofronterizo" / "voz"
SR = 48000
import glob
CHROME = os.environ.get("CHROME") or next(iter(sorted(glob.glob("/opt/pw-browsers/chromium-*/chrome-linux64/chrome"), reverse=True)), None)


def sh(cmd, **kw):
    r = subprocess.run(cmd, capture_output=True, text=True, **kw)
    if r.returncode:
        print(r.stdout[-3000:], r.stderr[-3000:])
        raise SystemExit(f"falló: {' '.join(map(str, cmd[:4]))}…")
    return r.stdout


def dur_audio(p):
    return float(sh(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(p)]).strip())


async def _tts(texto, voz, rate, pitch, mp3):
    import edge_tts
    c = edge_tts.Communicate(texto, voz, rate=rate, pitch=pitch, boundary="WordBoundary")
    marcas = []
    with open(mp3, "wb") as f:
        async for ch in c.stream():
            if ch["type"] == "audio":
                f.write(ch["data"])
            elif ch["type"] == "WordBoundary":
                marcas.append({"t": ch["text"], "ini": ch["offset"] / 1e7, "fin": (ch["offset"] + ch["duration"]) / 1e7})
    return marcas


def narrar(texto, voz, rate, pitch):
    CACHE.mkdir(parents=True, exist_ok=True)
    h = hashlib.sha1(f"{voz}|{rate}|{pitch}|{texto}".encode()).hexdigest()[:16]
    mp3, js = CACHE / f"{h}.mp3", CACHE / f"{h}.json"
    if not (mp3.exists() and js.exists()):
        marcas = asyncio.run(_tts(texto, voz, rate, pitch, mp3))
        js.write_text(json.dumps(marcas, ensure_ascii=False))
    return mp3, json.loads(js.read_text())


def musica(total, bpm=96, salida=None):
    """Cama informativa original: pulso suave + acordes de pad (La m – Fa – Do – Sol). Sin archivos de terceros."""
    n = int(total * SR)
    t = np.arange(n) / SR
    out = np.zeros(n)
    acordes = [[57, 60, 64], [53, 57, 60], [48, 52, 55], [55, 59, 62]]
    compas = 4 * 60 / bpm
    f = lambda m: 440 * 2 ** ((m - 69) / 12)
    for i in range(int(total / compas) + 1):
        a = acordes[i % 4]
        s, e = int(i * compas * SR), min(n, int((i + 1) * compas * SR) + SR // 4)
        if s >= n:
            break
        tt = t[s:e] - t[s]
        env = np.minimum(1, tt / 0.6) * np.exp(-tt / (compas * 1.4))
        for m in a:
            out[s:e] += 0.05 * env * (np.sin(2 * np.pi * f(m) * tt) + 0.3 * np.sin(2 * np.pi * f(m) * 2 * tt + 0.3))
        out[s:e] += 0.05 * env * np.sin(2 * np.pi * f(a[0] - 24) * tt)
    beat = 60 / bpm
    for k in range(int(total / beat) + 1):
        s = int(k * beat * SR)
        if s >= n:
            break
        tt = np.arange(min(int(0.18 * SR), n - s)) / SR
        out[s:s + len(tt)] += (0.22 if k % 4 == 0 else 0.12) * np.sin(2 * np.pi * (55 + 60 * np.exp(-tt * 30)) * tt) * np.exp(-tt * 18)
        # tic de «reloj de noticiero» en los contratiempos
        s2 = int((k + 0.5) * beat * SR)
        if s2 < n - 800:
            tt2 = np.arange(800) / SR
            out[s2:s2 + 800] += 0.018 * np.sin(2 * np.pi * 2400 * tt2) * np.exp(-tt2 * 120)
    fade = np.minimum(1, np.minimum(t / 1.2, (total - t) / 1.5))
    out *= np.clip(fade, 0, 1)
    out /= max(1e-9, np.abs(out).max())
    pcm = (out * 0.9 * 32767).astype(np.int16)
    with wave.open(str(salida), "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes(pcm.tobytes())


def puntuar(texto, marcas):
    """Devuelve la puntuación del guion a las palabras (edge-tts la quita) para cortar los subtítulos por frase."""
    pos, baja = 0, texto.lower()
    for m in marcas:
        i = baja.find(m["t"].lower(), pos)
        if i < 0:
            continue
        fin = i + len(m["t"])
        nxt = re.match(r"[.,;:?!¡¿»”]+", texto[fin:])
        if nxt:
            m["t"] = texto[i:fin] + nxt.group(0).rstrip("¡¿")
        pos = fin
    return marcas


def bloques_sub(palabras, max_pal=4, max_car=24):
    bl, cur = [], []
    for w in palabras:
        cur.append(w)
        txt = " ".join(x["t"] for x in cur)
        if len(cur) >= max_pal or len(txt) >= max_car or re.search(r"[.,;:?!]$", w["t"]):
            bl.append(cur); cur = []
    if cur:
        bl.append(cur)
    return [{"ini": b[0]["ini"], "fin": b[-1]["fin"], "w": b} for b in bl]


def srt(bloques):
    def ts(s):
        ms = int(round(s * 1000)); h, ms = divmod(ms, 3600000); m, ms = divmod(ms, 60000); s_, ms = divmod(ms, 1000)
        return f"{h:02}:{m:02}:{s_:02},{ms:03}"
    return "\n".join(f"{i+1}\n{ts(b['ini'])} --> {ts(b['fin'])}\n{' '.join(w['t'] for w in b['w'])}\n" for i, b in enumerate(bloques))


def main():
    if len(sys.argv) < 2:
        raise SystemExit(__doc__)
    src = Path(sys.argv[1]).resolve()
    hoja = "--hoja" in sys.argv
    N = json.loads(src.read_text())
    nid = N["id"]
    voz = N.get("voz", "es-MX-JorgeNeural")
    rate = N.get("rate", "+6%")
    pitch = N.get("pitch", "-2Hz")
    out = SALIDA / nid
    out.mkdir(parents=True, exist_ok=True)
    (RAIZ / "public" / "audio").mkdir(parents=True, exist_ok=True)
    (RAIZ / "public" / "props").mkdir(parents=True, exist_ok=True)

    # 1) voz por escena y línea de tiempo
    cursor, palabras, pistas = N.get("inicio", 0.25), [], []
    for i, e in enumerate(N["escenas"]):
        e["_ini"] = round(cursor, 3)
        if e.get("say"):
            mp3, marcas = narrar(e["say"], voz, e.get("rate", rate), pitch)
            d = dur_audio(mp3)
            pistas.append((mp3, cursor))
            palabras += puntuar(e["say"], [{"t": m["t"], "ini": round(cursor + m["ini"], 3), "fin": round(cursor + m["fin"], 3)} for m in marcas])
        else:
            d = e.get("dur", 2.5)
        if e["tipo"] == "cierre":
            d = max(d, e.get("min", 3.2))
        e["_dur"] = round(d, 3)
        cursor += d + e.get("gap", N.get("gap", 0.3))
    total = round(cursor + N.get("cola", 0.4), 2)
    if not 30 <= total <= 60:
        print(f"AVISO: el video dura {total:.1f} s (meta 30–60 s)")

    # 2) mezcla: voz + música original a bajo volumen
    voz_wav, mus_wav, mezcla = out / "voz.wav", out / "musica.wav", RAIZ / "public" / "audio" / f"{nid}.wav"
    ins, filt = [], []
    for k, (mp3, ini) in enumerate(pistas):
        ins += ["-i", str(mp3)]
        filt.append(f"[{k}:a]aresample={SR},adelay={int(ini*1000)}:all=1[v{k}]")
    filt.append("".join(f"[v{k}]" for k in range(len(pistas))) + f"amix=inputs={len(pistas)}:normalize=0,apad=whole_dur={total},loudnorm=I=-16:TP=-1.5[v]")
    sh(["ffmpeg", "-y", *ins, "-filter_complex", ";".join(filt), "-map", "[v]", "-ar", str(SR), "-ac", "1", "-t", str(total), str(voz_wav)])
    musica(total, N.get("bpm", 96), mus_wav)
    vol = N.get("musica_vol", 0.10)
    sh(["ffmpeg", "-y", "-i", str(voz_wav), "-i", str(mus_wav), "-filter_complex",
        f"[1:a]volume={vol}[m];[0:a][m]amix=inputs=2:normalize=0:duration=first[a]", "-map", "[a]", "-ar", str(SR), "-ac", "2", str(mezcla)])

    # 3) props para Remotion
    bl = bloques_sub(palabras)
    props = {k: v for k, v in N.items() if k not in ("post", "hashtags", "fuentes")}
    props.update({"audio": f"audio/{nid}.wav", "duracion": total, "subtitulos": bl})
    pj = RAIZ / "public" / "props" / f"{nid}.json"
    pj.write_text(json.dumps(props, ensure_ascii=False))

    # 4) render
    chrome = ["--browser-executable", CHROME] if CHROME else []
    mp4 = out / f"{nid}.mp4"
    print(f"[remotion] {total:.1f} s · {len(N['escenas'])} escenas")
    sh(["npx", "remotion", "render", "src/index.ts", "Noticia", str(mp4), f"--props={pj}", "--codec=h264", "--crf=20",
        "--audio-codec=aac", "--concurrency=" + str(N.get("procesos", os.cpu_count() or 2)), *chrome], cwd=RAIZ)
    sh(["npx", "remotion", "still", "src/index.ts", "Portada", str(out / "portada.jpg"), f"--props={pj}", "--image-format=jpeg", *chrome], cwd=RAIZ)

    # 5) textos
    (out / "subtitulos.srt").write_text(srt(bl))
    fuentes = N.get("fuentes", [])
    post = N.get("post", "").strip()
    post += "\n\nFuentes:\n" + "\n".join(f"{f['nombre']}: {f['url']}" for f in fuentes) if fuentes else ""
    post += "\n\n" + " ".join(N.get("hashtags", []))
    (out / "facebook.txt").write_text(post.strip() + "\n")

    if hoja:
        fr = out / "cuadros"; shutil.rmtree(fr, ignore_errors=True); fr.mkdir()
        for i in range(8):
            sh(["ffmpeg", "-y", "-ss", f"{total*(i+0.5)/8:.2f}", "-i", str(mp4), "-frames:v", "1", "-vf", "scale=360:640", str(fr / f"{i}.jpg")])
        sh(["ffmpeg", "-y", "-i", str(fr / "%d.jpg"), "-vf", "tile=4x2", "-frames:v", "1", str(out / "revision.jpg")])
    print(f"[listo] {mp4}\n        {out/'portada.jpg'}\n        {out/'facebook.txt'}")


if __name__ == "__main__":
    main()
