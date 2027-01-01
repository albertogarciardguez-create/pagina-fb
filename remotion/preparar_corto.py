#!/usr/bin/env python3
"""Cortos live-action con IA (clips de video + narración) → props para la composición «Corto».

  python3 remotion/preparar_corto.py remotion/cortos/<id>.json

Baja los clips (`clips[].url`) y la voz (`voz_url`), corta la voz en tantos trozos como entradas tenga
`narracion` (por sus pausas más largas), reparte palabras para subtítulos y escribe remotion/build/<id>.json.
"""
import json, os, subprocess, sys
import numpy as np, soundfile as sf
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from preparar import silencios, palabras, SR, AQUI


def baja(url, dest):
    if not os.path.exists(dest):
        subprocess.run(["curl", "-sfL", "-o", dest, url], check=True)


def dur(f):
    return float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", f]).decode())


def main():
    c = json.load(open(sys.argv[1], encoding="utf-8"))
    pub = os.path.join(AQUI, "public", c["id"]); os.makedirs(pub, exist_ok=True)
    clips = []
    for k, cl in enumerate(c["clips"]):
        raw = f"/tmp/{c['id']}-{k}.mp4"; baja(cl["url"], raw)
        out = os.path.join(pub, f"clip{k}.mp4")
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", raw, "-vf", "scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,fps=30",
                        "-c:v", "libx264", "-crf", "16", "-preset", "medium", "-c:a", "aac", "-ar", "48000", "-ac", "2", out], check=True)
        clips.append({"file": f"{c['id']}/clip{k}.mp4", "dur": round(dur(out), 3), **{x: cl[x] for x in cl if x != "url"}})
    segs = []
    if c.get("voz_url"):
        baja(c["voz_url"], "/tmp/corto_voz.mp3")
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", "/tmp/corto_voz.mp3", "-ac", "1", "-ar", str(SR), "/tmp/corto_voz.wav"], check=True)
        y, _ = sf.read("/tmp/corto_voz.wav", dtype="float32")
        W = [w for w in c["voz_words"] if w.get("type", "word") == "word"]
        for k, n in enumerate(c["narracion"]):
            ws = W[n["w"][0]: n["w"][1] + 1]
            a, b = max(0, ws[0]["start"] - 0.04), ws[-1]["end"] + 0.12
            seg = y[int(a * SR): int(b * SR)]
            seg = seg / max(1e-6, np.abs(seg).max()) * 0.9
            f = os.path.join(pub, f"voz{k}.wav"); sf.write(f, seg, SR)
            sh = n["en"] - a
            segs.append({"file": f"{c['id']}/voz{k}.wav", "en": n["en"], "dur": round(len(seg) / SR, 3), "text": " ".join(w["text"] for w in ws),
                         "words": [{"w": w["text"], "s": round(w["start"] + sh, 3), "e": round(w["end"] + sh, 3)} for w in ws]})
            print(f"voz {k}: {len(seg) / SR:.2f} s en {n['en']} s · {segs[-1]['text']}")
    dialogo = [{"text": x["text"], "en": x["en"], "hasta": x["hasta"], "words": palabras(x["text"], x["en"], x["hasta"])} for x in c.get("dialogo", [])]
    total = round(sum(x["dur"] for x in clips) + c.get("cierre", {}).get("dur", 2.5), 3)
    os.makedirs(os.path.join(AQUI, "build"), exist_ok=True)
    json.dump({"corto": c, "clips": clips, "voz": segs, "dialogo": dialogo, "total": total},
              open(os.path.join(AQUI, "build", c["id"] + ".json"), "w"), ensure_ascii=False)
    print(f"{c['id']}: {total} s, {len(clips)} clips")


if __name__ == "__main__":
    main()
