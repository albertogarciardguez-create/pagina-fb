#!/usr/bin/env python3
"""Prepara un video de «¿Cómo funcionan las cosas?» para Remotion.

  python3 remotion/preparar.py remotion/temas/<id>.json [voz.mp3]

- Con voz.mp3 (la de ElevenLabs): recorta silencios largos, ajusta el ritmo para que el video no pase de
  `ajuste.voz_max` segundos, encuentra el inicio y fin de cada oración (pausas ↔ finales de oración) y reparte
  las palabras dentro de cada oración para los subtítulos palabra por palabra.
- Sin voz (revisión local): tiempos estimados por proporción de caracteres y voz en silencio.
- Genera la música ambiental original y los efectos de sonido (todo sintetizado aquí, sin archivos de terceros).

Salida: remotion/public/<id>/voz.wav, remotion/public/<id>/fondo.wav y remotion/build/<id>.json (props).
"""
import json, os, re, subprocess, sys
import numpy as np, soundfile as sf
from scipy.signal import butter, sosfilt

SR = 44100
AQUI = os.path.dirname(os.path.abspath(__file__))
rng = np.random.default_rng(7)


def frases(t):
    t = re.sub(r"\s+", " ", t.strip())
    return [p.strip() for p in re.split(r"(?<=[.!?…])\s+(?=[¿¡«“\"A-ZÁÉÍÓÚÑ0-9])", t) if p.strip()]


def silencios(y, min_dur=0.1, umbral=-34):
    hop = int(SR * 0.01)
    n = len(y) // hop
    e = np.sqrt(np.mean(y[: n * hop].reshape(n, hop) ** 2, axis=1) + 1e-12)
    db = 20 * np.log10(e / e.max())
    sil = db < umbral
    out, i = [], 0
    while i < n:
        if sil[i]:
            j = i
            while j < n and sil[j]:
                j += 1
            if (j - i) * 0.01 >= min_dur:
                out.append((i * 0.01, j * 0.01))
            i = j
        else:
            i += 1
    voz = np.where(~sil)[0]
    return out, voz[0] * 0.01, voz[-1] * 0.01 + 0.01


def cargar(mp3, aj):
    tmp = "/tmp/_cf_voz.wav"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", mp3, "-ac", "1", "-ar", str(SR), tmp], check=True)
    y, _ = sf.read(tmp, dtype="float32")
    S, t0, t1 = silencios(y, 0.12)
    pm = aj.get("pausa_max", 0.3)
    partes, pos = [], int(max(0, t0 - 0.04) * SR)
    for a, b in S:
        if a <= t0 or b >= t1 or b - a <= pm:
            continue
        partes.append(y[pos:int((a + pm / 2) * SR)]); pos = int((b - pm / 2) * SR)
    partes.append(y[pos:int(min(len(y) / SR, t1 + 0.08) * SR)])
    y = np.concatenate(partes)
    dur = len(y) / SR
    tempo = min(aj.get("tempo_max", 1.12), max(1.0, dur / aj.get("voz_max", 58.5)))
    if tempo > 1.001:
        sf.write(tmp, y, SR)
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", tmp, "-filter:a", f"atempo={tempo:.4f}", tmp + ".b.wav"], check=True)
        y, _ = sf.read(tmp + ".b.wav", dtype="float32")
    print(f"voz: {dur:.1f} s sin pausas largas → {len(y) / SR:.1f} s (ritmo x{tempo:.3f})")
    return y / max(1e-6, np.abs(y).max()) * 0.82


def alinear(y, sents):
    """Fin de cada oración = una pausa del audio (programación dinámica contra la duración esperada)."""
    P, t0, t1 = silencios(y, 0.09)
    P = [p for p in P if p[0] > t0 and p[1] < t1]
    L = np.array([len(s) + 6 for s in sents], float)
    e = L / L.sum() * (t1 - t0)
    n, m = len(sents) - 1, len(P)
    if m < n:
        raise SystemExit(f"hay {m} pausas para {n} cortes: revisa el audio")
    ini = [t0] + [b for a, b in P]
    dur = [0.0] + [b - a for a, b in P]
    INF = 1e18
    D = np.full((n + 1, m + 1), INF); B = np.zeros((n + 1, m + 1), int); D[0, 0] = 0
    for i in range(1, n + 1):
        for j in range(i, m + 1):
            best, bj = INF, 0
            for q in range(i - 1, j):
                if D[i - 1, q] >= INF:
                    continue
                c = D[i - 1, q] + ((ini[j] - ini[q]) - e[i - 1]) ** 2 / max(.4, e[i - 1]) - .6 * dur[j]
                if c < best:
                    best, bj = c, q
            D[i, j], B[i, j] = best, bj
    j = min(range(n, m + 1), key=lambda j: D[n, j] + ((t1 - ini[j]) - e[n]) ** 2 / max(.4, e[n]))
    cortes = []
    for i in range(n, 0, -1):
        cortes.append(P[j - 1]); j = B[i, j]
    cortes = cortes[::-1]
    return [t0] + [b for a, b in cortes], [a for a, b in cortes] + [t1]


def palabras(texto, a, b):
    ws = texto.split()
    peso = np.array([len(re.sub(r"[^\wáéíóúñü]", "", w, flags=re.I)) + 1.2 + (2.2 if re.search(r"[,:;]$", w) else 0) for w in ws])
    cum = np.concatenate([[0], np.cumsum(peso)]) / peso.sum() * (b - a) + a
    return [{"w": w, "s": round(cum[i], 3), "e": round(cum[i + 1], 3)} for i, w in enumerate(ws)]


# ---------------------------------------------------------------- sonido (todo sintetizado)
def env(n, at=0.01, rel=0.2):
    e = np.ones(n); a, r = int(at * SR), int(rel * SR)
    if a: e[:a] = np.linspace(0, 1, a)
    if r: e[-r:] *= np.linspace(1, 0, r)
    return e


def banda(x, lo, hi):
    return sosfilt(butter(2, [lo / (SR / 2), hi / (SR / 2)], "band", output="sos"), x)


def tono(f, d):
    t = np.arange(int(d * SR)) / SR
    return np.sin(2 * np.pi * f * t), t


def sfx(k, d):
    d = d or 1.0
    n = int(d * SR)
    if k == "golpe":
        s, t = tono(52, 1.1); return 0.9 * s * np.exp(-t * 4.5) + 0.25 * banda(rng.standard_normal(len(t)), 60, 400) * np.exp(-t * 12)
    if k == "clic":
        x = banda(rng.standard_normal(int(.03 * SR)), 1500, 6000); return 0.5 * x * np.exp(-np.arange(len(x)) / SR * 160)
    if k == "pop":
        t = np.arange(int(.09 * SR)) / SR; return 0.35 * np.sin(2 * np.pi * (650 + 2600 * t) * t) * np.exp(-t * 45)
    if k == "ding":
        s1, t = tono(1318.5, 1.6); s2, _ = tono(2637, 1.6); return 0.3 * (s1 + .35 * s2) * np.exp(-t * 3)
    if k == "woosh":
        t = np.arange(int(.55 * SR)) / SR; x = rng.standard_normal(len(t))
        lo = banda(x, 300, 1200) * np.sin(np.pi * t / .55) ** 2; return 0.22 * lo
    if k == "escaner":
        t = np.arange(int(1.6 * SR)) / SR; f = 300 + 900 * t / 1.6
        return 0.12 * np.sin(2 * np.pi * np.cumsum(f) / SR) * (0.6 + .4 * np.sin(2 * np.pi * 9 * t)) * env(len(t), .1, .4)
    if k == "zumbido":  # compresor: zumbido grave con armónicos
        t = np.arange(n) / SR
        x = sum(a * np.sin(2 * np.pi * f * t) for f, a in ((60, 1), (120, .7), (180, .35), (240, .2), (300, .1)))
        return 0.13 * x * (0.85 + .15 * np.sin(2 * np.pi * 3.1 * t)) * env(n, .5, .6)
    if k == "piston":
        t = np.arange(n) / SR; ph = (t * 7.5) % 1
        return 0.25 * np.sin(2 * np.pi * 85 * t) * np.exp(-ph * 14) * env(n, .2, .3)
    if k == "fluido":
        t = np.arange(n) / SR; x = banda(rng.standard_normal(n), 250, 1400)
        return 0.09 * x * (0.55 + .45 * np.sin(2 * np.pi * .7 * t + 1)) * env(n, .6, .8)
    if k == "burbujas":
        out = np.zeros(n)
        for _ in range(int(d * 9)):
            p = rng.integers(0, max(1, n - 4000)); f = rng.uniform(380, 900); tt = np.arange(3000) / SR
            out[p:p + 3000] += 0.12 * np.sin(2 * np.pi * f * (1 + 3 * tt) * tt) * np.exp(-tt * 40)
        return out * env(n, .2, .4)
    if k == "siseo":  # el refrigerante al pasar por la válvula suena como un siseo
        x = np.diff(rng.standard_normal(n + 1)); x = banda(x, 3000, 12000)
        return 0.16 * x * env(n, .25, .8)
    if k == "calor":
        t = np.arange(n) / SR; x = banda(rng.standard_normal(n), 800, 3000)
        return 0.06 * x * (0.5 + .5 * np.sin(2 * np.pi * 1.3 * t)) * env(n, .5, .8)
    if k == "puerta":
        t = np.arange(int(1.2 * SR)) / SR
        sello = 0.5 * banda(rng.standard_normal(len(t)), 80, 900) * np.exp(-t * 25)
        rech = 0.12 * np.sin(2 * np.pi * np.cumsum(170 - 50 * t + 6 * np.sin(2 * np.pi * 13 * t)) / SR) * np.exp(-t * 2) * (t > .08)
        return sello + rech
    if k == "sube":
        t = np.arange(n) / SR; f = 220 + 500 * (t / d) ** 1.5
        return 0.1 * np.sin(2 * np.pi * np.cumsum(f) / SR) * env(n, .1, .3)
    return np.zeros(1)


NOTAS = {"C": 0, "D": 2, "E": 4, "F": 5, "G": 7, "A": 9, "B": 11}


def hz(n):
    return 440 * 2 ** ((NOTAS[n[0]] + 12 * (int(n[-1]) + 1) - 69) / 12)


def musica(total, cfg, fin):
    n = int(total * SR); out = np.zeros(n); t = np.arange(n) / SR
    comp = cfg.get("compas", 4.0); ac = cfg["acordes"]
    k = 0
    while k * comp < total:
        a = int(k * comp * SR); b = min(n, int(((k + 1) * comp + 1.5) * SR))
        tt = t[a:b] - k * comp
        ch = ac[k % len(ac)] if k * comp < fin else ac[0]
        s = sum(np.sin(2 * np.pi * hz(x) * tt) + .3 * np.sin(2 * np.pi * hz(x) * 2.003 * tt) for x in ch) / len(ch)
        e = np.minimum(1, tt / 1.2) * np.exp(-np.maximum(0, tt - comp) * 2.5)
        out[a:b] += s * e
        k += 1
    out = sosfilt(butter(2, 1800 / (SR / 2), output="sos"), out) * cfg.get("nivel", .1)
    beat = comp / 4
    ph = (t % beat) / beat
    out += cfg.get("pulso", .05) * np.sin(2 * np.pi * 55 * t) * np.exp(-ph * beat * 18)
    out *= np.minimum(1, t / 1.0) * np.clip((total - t) / 1.2, 0, 1)
    return out


def main():
    tp = sys.argv[1]
    mp3 = sys.argv[2] if len(sys.argv) > 2 and os.path.exists(sys.argv[2]) else None
    tema = json.load(open(tp, encoding="utf-8"))
    aj = tema.get("ajuste", {})
    intro, cola = aj.get("intro", .25), aj.get("cola", 1.5)
    sents = []
    for i, sc in enumerate(tema["escenas"]):
        for f in frases(sc["say"]):
            sents.append((i, f))
    if mp3:
        y = cargar(mp3, aj)
        st, en = alinear(y, [s for _, s in sents])
    else:
        print("sin voz: tiempos estimados (solo revisión)")
        L = np.array([len(s) + 6 for _, s in sents], float); vt = aj.get("voz_max", 58.5)
        cum = np.concatenate([[0], np.cumsum(L)]) / L.sum() * vt
        st = list(cum[:-1]); en = [c - 0.3 for c in cum[1:]]
        y = np.zeros(int(vt * SR), np.float32)
    total = round(intro + len(y) / SR + cola, 3)
    S = [{"i": k, "scene": sents[k][0], "text": sents[k][1], "start": round(st[k] + intro, 3), "end": round(en[k] + intro, 3),
          "words": palabras(sents[k][1], st[k] + intro, en[k] + intro)} for k in range(len(sents))]
    scenes = []
    for i in range(len(tema["escenas"])):
        q = [s for s in S if s["scene"] == i]
        scenes.append({"start": q[0]["start"], "end": q[-1]["end"], "sents": [s["i"] for s in q]})
    for i in range(len(scenes) - 1):  # cada escena dura hasta que empieza la siguiente
        scenes[i]["until"] = scenes[i + 1]["start"]
    scenes[-1]["until"] = total
    timing = {"total": total, "sents": S, "scenes": scenes}

    def T(i, s=0, at=0.0):
        x = S[scenes[i]["sents"][min(s, len(scenes[i]["sents"]) - 1)]]
        return x["start"] + at * (x["end"] - x["start"])

    n = int(total * SR)
    fx = np.zeros(n)

    def poner(x, t0, g=1.0):
        a = int(max(0, t0) * SR); b = min(n, a + len(x))
        if b > a: fx[a:b] += g * x[: b - a]

    for i, sc in enumerate(tema["escenas"]):
        if i:
            poner(sfx("woosh", .55), scenes[i]["start"] - .35, .8)
        for e in sc.get("sfx", []):
            poner(sfx(e["k"], e.get("d")), T(i, e.get("s", 0), e.get("at", 0)), e.get("g", 1.0))
        for e in sc.get("etiquetas", []) + sc.get("insignias", []):
            poner(sfx("pop", 0), T(i, e.get("s", 0), e.get("at", 0)), .45)
    mus = musica(total, tema["musica"], scenes[-1]["start"])
    fondo = np.clip((mus + fx) * 0.8, -0.6, 0.6)
    pub = os.path.join(AQUI, "public", tema["id"]); os.makedirs(pub, exist_ok=True)
    voz = np.concatenate([np.zeros(int(intro * SR), np.float32), y, np.zeros(int(cola * SR), np.float32)])
    sf.write(os.path.join(pub, "voz.wav"), voz, SR)
    sf.write(os.path.join(pub, "fondo.wav"), np.stack([fondo, fondo], 1).astype(np.float32), SR)
    os.makedirs(os.path.join(AQUI, "build"), exist_ok=True)
    json.dump({"tema": tema, "timing": timing}, open(os.path.join(AQUI, "build", tema["id"] + ".json"), "w"), ensure_ascii=False)
    print(f"{tema['id']}: {total:.1f} s, {len(S)} oraciones")
    for k, s in enumerate(S):
        print(f"  {s['start']:6.2f}-{s['end']:6.2f}  {s['text'][:60]}")


if __name__ == "__main__":
    main()
