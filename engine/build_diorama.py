#!/usr/bin/env python3
"""Reels "diorama" de Impulso Real: imágenes fijas estilo stop-motion (plastilina + papel) animadas sin gastar créditos.

  python3 engine/build_diorama.py diorama/<historia>.json --preview   # solo hoja de revisión (salida/<id>/revision.png)
  python3 engine/build_diorama.py diorama/<historia>.json             # MP4 1080x1920 30 fps + post.txt

Imágenes: diorama/img/<id>/<nombre>.(jpg|jpeg|png|webp), con los nombres de "img" de cada escena (p01a, p02...).
Voz: diorama/audio/<id>.mp3 (la toma de ElevenLabs). Se alinea sola con engine/alinear.py.
Si falta el audio, usa la voz gratuita kokoro solo para probar (imprime AVISO).
"""
import base64, hashlib, io, json, os, shutil, subprocess, sys
import numpy as np, soundfile as sf

ENGINE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(ENGINE)
sys.path.insert(0, ENGINE)
from build_largo import lp, SR, _tts, srt  # noqa: E402

FPS = 30
EXT = (".jpg", ".jpeg", ".png", ".webp")


def log(*a):
    print("[diorama]", *a, flush=True)


# ---------- voz y tiempos ----------
def voz(story, path, out):
    mp3 = os.path.join(ROOT, story.get("audio", f"diorama/audio/{story['id']}.mp3"))
    base = mp3[:-4]
    partes = [f"{base}_{k}.mp3" for k in range(1, 30) if os.path.exists(f"{base}_{k}.mp3")]
    if not os.path.exists(mp3) and partes:  # voz larga entregada en varias partes: _1.mp3, _2.mp3...
        gap = story.get("pausaPartes", 0.6)  # silencio entre partes (p. ej. cambios de voz en un diálogo)
        ins = sum([["-i", x] for x in partes], [])
        fil = "".join(f"[{k}:a]aresample=44100,aformat=channel_layouts=mono,apad=pad_dur={gap}[a{k}];" for k in range(len(partes)))
        fil += "".join(f"[a{k}]" for k in range(len(partes))) + f"concat=n={len(partes)}:v=0:a=1[o]"
        subprocess.run(["ffmpeg", "-v", "error", "-y", *ins, "-filter_complex", fil, "-map", "[o]", "-c:a", "libmp3lame", "-q:a", "2", mp3], check=True)
        log(f"voz: uní {len(partes)} partes en {os.path.relpath(mp3, ROOT)}")
    if os.path.exists(mp3):
        log("voz: alineando", os.path.relpath(mp3, ROOT))
        subprocess.run([sys.executable, os.path.join(ENGINE, "alinear.py"), mp3, path], check=True, cwd=ROOT)
        return os.path.join(out, "voz_raw.wav"), json.load(open(os.path.join(out, "timing.json"), encoding="utf-8"))
    import voces
    st = dict(story, scenes=[dict(s, type="plano") for s in story["scenes"]])
    motor, _ = voces.cargar_config(story)
    log(f"voz: sin MP3 en {os.path.relpath(mp3, ROOT)}; genero con el motor '{motor}'")
    try:
        return _tts(st, out, voces.crear(st))
    except voces.MotorNoDisponible as e:
        resp = story.get("tts_respaldo")  # p. ej. "edge": si ElevenLabs falla, mejor la voz de Microsoft que kokoro
        if resp and resp != motor:
            try:
                log(f"AVISO: el motor '{motor}' falló ({e}); uso '{resp}'.")
                return _tts(st, out, voces.crear(st, resp), aviso=str(e))
            except voces.MotorNoDisponible as e2:
                e = e2
        log(f"AVISO: el motor '{motor}' falló ({e}); uso kokoro.")
        return _tts(st, out, voces.crear(st, "kokoro"), aviso=str(e))


def eventos(story, timing):
    ts = timing["scenes"]
    cuts = [0.0] + [round(max(0.0, s["sents"][0]["start"] - 0.12), 3) for s in ts[1:]]
    ev = []
    for sc, st in zip(story["scenes"], ts):
        def at(s=0, f=0.0, st=st):
            se = st["sents"][min(s, len(st["sents"]) - 1)]
            return round(se["start"] + f * (se["end"] - se["start"]) - 0.05, 3)
        e = {"titles": [at(tt.get("s", 0), tt.get("at", 0)) for tt in sc.get("titles", [])],
             "sfx": [round(at(x.get("s", 0), x.get("at", 0)) + x.get("d", 0), 3) for x in sc.get("sfx", [])]}
        if sc.get("dial"):
            e["dial"] = at(sc["dial"].get("s", 0), sc["dial"].get("at", 0))
        ev.append(e)
    timing["cuts"], timing["ev"] = cuts, ev
    return timing


# ---------- audio: música por actos + efectos, todo generado ----------
def _tono(f, x, ph, arm):
    return sum(a * np.sin(2 * np.pi * f * (h + 1) * x + ph) for h, a in enumerate(arm))


def capa(N, acordes, seg, rng, arm, vib=0.0):
    out = np.zeros(N)
    for c in range(int(np.ceil(N / SR / seg)) + 1):
        a = int(c * seg * SR)
        if a >= N:
            break
        b = min(N, int((c + 1) * seg * SR + 1.5 * SR)); n = b - a; x = np.arange(n) / SR
        env = np.minimum(1, x / 1.2) * np.minimum(1, np.maximum(0, (n / SR - x) / 1.5))
        xx = x + (vib * np.sin(2 * np.pi * 5 * x) if vib else 0)
        s = np.zeros(n)
        for f in acordes[c % len(acordes)]:
            for det in (-0.5, 0.6):
                s += _tono(f + det, xx, rng.uniform(0, 6.28), arm) * (0.25 if f < 100 else 0.15)
        out[a:b] += s * env
    return lp(out, 0.05)


def bombo(n_s=0.4, f0=40, f1=55):
    x = np.arange(int(n_s * SR)) / SR
    return np.sin(2 * np.pi * np.cumsum(f0 + f1 * np.exp(-x / 0.035)) / SR) * np.exp(-x / 0.14)


def _archivo_sonido(k):
    """Sonido descargado (Pixabay, Freesound CC0, etc.) en diorama/sonidos/<k>.wav|mp3: reemplaza al generado."""
    for ext in (".wav", ".mp3", ".ogg", ".flac"):
        p = os.path.join(ROOT, "diorama", "sonidos", k + ext)
        if os.path.exists(p):
            subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", p, "-ac", "1", "-ar", str(SR), "/tmp/_sfx.wav"], check=True)
            a, _ = sf.read("/tmp/_sfx.wav")
            return a / max(1e-6, np.abs(a).max()) * 0.8
    return None


def sfx_sig(k, rng):
    a = _archivo_sonido(k)
    if a is not None:
        return a

    def xs(sec):
        return np.arange(int(sec * SR)) / SR
    if k == "tick":
        x = xs(.06); return np.sin(2 * np.pi * 2100 * x) * np.exp(-x / 0.008) * 0.35
    if k == "papel":
        x = xs(.35); z = rng.standard_normal(len(x)); z = z - lp(z, 0.3)
        return z * np.exp(-x / 0.1) * np.minimum(1, x / 0.01) * (0.4 + 0.6 * (rng.random(len(x)) < 0.25)) * 0.22
    if k == "whoosh":
        x = xs(.9); return lp(rng.standard_normal(len(x)), 0.08) * np.sin(np.pi * x / 0.9) ** 2 * 0.4
    if k == "sello":
        x = xs(.5); return (np.sin(2 * np.pi * 60 * x) * np.exp(-x / 0.08) + rng.standard_normal(len(x)) * np.exp(-x / 0.004) * 0.6) * 0.8
    if k == "piedra":
        x = xs(1.6); z = lp(rng.standard_normal(len(x)), 0.03)
        env = np.minimum(1, x / 0.2) * np.minimum(1, np.maximum(0, (1.6 - x) / 0.3))
        return (z * (0.6 + 0.4 * np.sin(2 * np.pi * 7 * x)) * 5 + np.sin(2 * np.pi * 38 * x) * 0.5) * env * 0.5
    if k == "rugido":
        x = xs(1.8); z = lp(rng.standard_normal(len(x)), 0.02)
        tone = np.sin(2 * np.pi * np.cumsum(95 - 25 * x / 1.8) / SR)
        env = np.minimum(1, x / 0.25) * np.exp(-np.maximum(0, x - 0.5) / 0.5)
        return (z * 6 * (0.5 + 0.5 * np.sin(2 * np.pi * 28 * x)) + tone * 0.5) * env * 0.55
    if k == "campana":
        x = xs(3.5); return sum(np.sin(2 * np.pi * f * x) * np.exp(-x / 1.2) for f in (293.66, 369.99, 440.0, 587.33)) * np.minimum(1, x / 0.005) * 0.25
    if k == "olas":
        x = xs(3.0); return lp(rng.standard_normal(len(x)), 0.04) * np.sin(np.pi * x / 3.0) ** 2 * 1.6
    if k == "trueno":
        x = xs(3.0); z = rng.standard_normal(len(x))
        return (z * np.exp(-x / 0.05) * 0.5 + lp(z, 0.01) * 14 * np.exp(-x / 1.1) * np.minimum(1, x / 0.08)) * 0.6
    if k == "agua":
        x = xs(1.2); z = rng.standard_normal(len(x))
        return (lp(z, 0.25) * np.exp(-x / 0.12) + lp(z, 0.03) * 3 * np.exp(-x / 0.5)) * 0.6
    if k == "estadio":  # murmullo de estadio (4 s, se encadena)
        x = xs(4.0); z = rng.standard_normal(len(x))
        voces = lp(z, 0.12) - lp(z, 0.02)
        return voces * (0.75 + 0.25 * np.sin(2 * np.pi * 0.35 * x + rng.random() * 6)) * np.sin(np.pi * x / 4.0) ** 0.5 * 1.1
    if k == "ovacion":  # el estadio explota
        x = xs(4.5); z = rng.standard_normal(len(x))
        env = np.minimum(1, x / 0.25) * np.exp(-np.maximum(0, x - 1.0) / 1.6)
        return (lp(z, 0.2) - lp(z, 0.015)) * env * 2.4
    if k == "silbato":
        x = xs(0.55); f = 2850 + 140 * np.sin(2 * np.pi * 28 * x)
        env = np.minimum(1, x / 0.02) * np.minimum(1, (0.55 - x) / 0.08)
        return np.sin(2 * np.pi * np.cumsum(f) / SR) * (0.8 + 0.2 * (rng.random(len(x)) - 0.5)) * env * 0.35
    if k == "patada":  # golpe seco al balón
        x = xs(0.3); return (np.sin(2 * np.pi * np.cumsum(90 + 260 * np.exp(-x / 0.01)) / SR) * np.exp(-x / 0.05) + rng.standard_normal(len(x)) * np.exp(-x / 0.006) * 0.7) * 0.9
    if k == "sirena":  # sirena de alerta grave, lejana (2.4 s)
        x = xs(2.4); f = 430 + 210 * np.sin(2 * np.pi * x / 2.4 - np.pi / 2)
        ph = 2 * np.pi * np.cumsum(f) / SR
        return lp(np.sin(ph) + 0.4 * np.sin(2 * ph), 0.25) * np.sin(np.pi * x / 2.4) ** 0.6 * 0.5
    if k == "alarma":  # despertador: pitidos dobles
        x = xs(1.6); on = ((x % 0.4) < 0.09) | (((x % 0.4) > 0.13) & ((x % 0.4) < 0.22))
        return np.sin(2 * np.pi * 2350 * x) * on * 0.45
    if k == "pop":  # aparece un objeto o un globo
        x = xs(0.18); return np.sin(2 * np.pi * np.cumsum(500 + 900 * np.exp(-x / 0.02)) / SR) * np.exp(-x / 0.04) * 0.6
    if k == "vibra":  # teléfono vibrando
        x = xs(0.8); return lp(rng.standard_normal(len(x)), 0.02) * np.sin(2 * np.pi * 160 * x) * ((x % 0.4) < 0.25) * 2.5
    if k == "golpe":  # costalazo cómico: golpe grave + resorte
        x = xs(0.9); return (np.sin(2 * np.pi * np.cumsum(48 + 150 * np.exp(-x / 0.03)) / SR) * np.exp(-x / 0.12) * 1.1 + rng.standard_normal(len(x)) * np.exp(-x / 0.012) * 0.6
                             + np.sin(2 * np.pi * np.cumsum(190 + 60 * np.sin(2 * np.pi * 13 * x)) / SR) * np.exp(-np.maximum(0, x - 0.08) / 0.2) * (x > 0.08) * 0.35)
    if k == "resbalon":  # silbato de émbolo que cae
        x = xs(0.9); return np.sin(2 * np.pi * np.cumsum(1500 - 1050 * (x / 0.9) ** 1.3 + 14 * np.sin(2 * np.pi * 9 * x)) / SR) * np.minimum(1, x / 0.04) * np.minimum(1, (0.9 - x) / 0.1) * 0.4
    if k == "corneta":  # corneta de estadio, dos toques
        x = xs(0.75); on = ((x < 0.2) | (x > 0.3)).astype(float); on = lp(on, 0.004)
        return sum(np.sin(2 * np.pi * f * h * x) / h for f in (466.2, 587.3) for h in range(1, 8)) * on * np.minimum(1, (0.75 - x) / 0.06) * 0.16
    if k == "grillos":
        x = xs(1.8); return np.sin(2 * np.pi * 4300 * x) * (np.sin(2 * np.pi * 32 * x) > 0) * ((x % 0.6) < 0.3) * 0.22
    if k == "asado":  # chisporroteo de la carne
        x = xs(3.0); z = rng.standard_normal(len(x)); z = z - lp(z, 0.4)
        return (z * 0.10 + z * (rng.random(len(x)) > 0.9985).astype(float) * 2.0) * np.sin(np.pi * x / 3.0) ** 0.4
    if k == "llano":  # cancha de barrio: viento suave y pájaros
        x = xs(4.0); v = lp(rng.standard_normal(len(x)), 0.02) * (0.7 + 0.3 * np.sin(2 * np.pi * 0.5 * x)) * 2.2
        for t0 in rng.uniform(0.3, 3.4, 3):
            y = x - t0; v += np.sin(2 * np.pi * np.cumsum(3100 + 700 * np.sin(2 * np.pi * 11 * x)) / SR) * ((y > 0) & (y < 0.28)) * np.sin(np.pi * np.clip(y / 0.28, 0, 1)) * 0.22
        return v * np.sin(np.pi * x / 4.0) ** 0.5
    if k == "latido":
        x = xs(1.0); b = np.sin(2 * np.pi * np.cumsum(45 + 30 * np.exp(-x / 0.03)) / SR) * np.exp(-x / 0.09)
        return b + np.roll(b, int(0.24 * SR)) * 0.7
    if k == "pasos":  # cuatro pasos suaves sobre banqueta
        x = xs(2.0); o = np.zeros(len(x))
        for j in range(4):
            y = x - j * 0.48; m = (y >= 0) & (y < 0.12)
            o[m] += (np.sin(2 * np.pi * 85 * y[m]) * np.exp(-y[m] / 0.03) + rng.standard_normal(m.sum()) * np.exp(-y[m] / 0.015) * 0.5) * (0.9 if j % 2 else 0.7)
        return o * 0.8
    if k == "puerta":  # campanita de puerta de tienda: ding-dong
        x = xs(1.6); a = np.sin(2 * np.pi * 1318.5 * x) * np.exp(-x / 0.45); y = np.maximum(0, x - 0.38)
        return (a + np.sin(2 * np.pi * 1046.5 * y) * np.exp(-y / 0.5) * (x > 0.38)) * 0.35
    if k == "caja":  # caja registradora: bip + cajón
        x = xs(0.9); b = np.sin(2 * np.pi * 2400 * x) * (x < 0.09)
        y = np.maximum(0, x - 0.25); cj = lp(rng.standard_normal(len(x)), 0.3) * np.exp(-y / 0.08) * (x > 0.25) * 1.5
        return (b * 0.3 + cj * 0.5)
    if k == "ciudad":  # calle de noche: rumor de tráfico lejano
        x = xs(4.0); z = lp(rng.standard_normal(len(x)), 0.008) * 9
        return z * (0.7 + 0.3 * np.sin(2 * np.pi * 0.2 * x + rng.random() * 6)) * np.sin(np.pi * x / 4.0) ** 0.5 * 0.6
    if k == "interior":  # tienda: zumbido de refrigeradores
        x = xs(4.0); return (np.sin(2 * np.pi * 120 * x) * 0.05 + lp(rng.standard_normal(len(x)), 0.05) * 0.3) * np.sin(np.pi * x / 4.0) ** 0.5
    if k == "manos":  # guantes contra el balón
        x = xs(0.25); return (rng.standard_normal(len(x)) * np.exp(-x / 0.012) + np.sin(2 * np.pi * 140 * x) * np.exp(-x / 0.04)) * 0.8
    # "tambor": golpe grave de apertura
    x = xs(2.5); s = np.sin(2 * np.pi * np.cumsum(32 + 40 * np.exp(-x / 0.08)) / SR) * np.exp(-x / 0.9)
    return s * 0.9 + lp(rng.standard_normal(len(x)), 0.05) * np.exp(-x / 0.6) * 0.4


def mezcla(story, out, raw, timing):
    proc = os.path.join(out, "voz.wav")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", raw, "-ar", str(SR), "-af",
                    "highpass=f=80,equalizer=f=200:t=q:w=1:g=1.5,equalizer=f=3000:t=q:w=1.2:g=2.5,"
                    "acompressor=threshold=-20dB:ratio=3:attack=5:release=120:makeup=3,alimiter=limit=0.9", proc], check=True)
    v, _ = sf.read(proc)
    v = v if v.ndim == 1 else v.mean(1)
    N = len(v); t = np.arange(N) / SR
    seed = int(hashlib.md5(story["id"].encode()).hexdigest()[:8], 16); rng = np.random.default_rng(seed)
    cuts, total = timing["cuts"], len(v) / SR
    capas = {
        "menor": capa(N, [[73.42, 146.83, 174.61, 220.0], [58.27, 116.54, 146.83, 174.61],
                          [49.0, 98.0, 146.83, 196.0], [55.0, 110.0, 138.59, 164.81]], 4.0, rng, (1, .5, .25, .12)),
        "mayor": capa(N, [[73.42, 146.83, 185.0, 220.0, 293.66], [98.0, 146.83, 196.0, 246.94, 293.66],
                          [110.0, 138.59, 164.81, 220.0, 277.18], [73.42, 146.83, 185.0, 220.0, 293.66]], 3.0, rng,
                      (1, .45, .3, .2, .1), vib=0.0012),
    }
    dron = lp(np.sin(2 * np.pi * 36.71 * t) + .6 * np.sin(2 * np.pi * 55 * t) + .3 * np.sin(2 * np.pi * 73.42 * t), 0.05)
    lat = np.zeros(N); kb = bombo(); beat = 60 / 66
    for k in range(int(total / beat)):
        for off, gn in ((0, 1.0), (0.24, 0.65)):
            i0 = int((k * beat + off) * SR); i1 = min(N, i0 + len(kb))
            if i0 < N:
                lat[i0:i1] += kb[:i1 - i0] * gn
    capas["foso"] = dron / max(1e-6, np.abs(dron).max()) * 0.5 + lat / max(1e-6, np.abs(lat).max()) * 0.9
    if any(sc.get("mus") == "comedia" for sc in story["scenes"]):  # tuba y pizzicato juguetón, 116 bpm (SF 3.0)
        com = np.zeros(N); bt = 60 / 116
        bajo, ac = [65.41, 98.0, 87.31, 98.0], [[261.63, 329.63, 392.0], [246.94, 293.66, 392.0], [261.63, 349.23, 440.0], [246.94, 349.23, 392.0]]
        mel = [659.25, 0, 587.33, 523.25, 587.33, 0, 493.88, 392.0, 440.0, 0, 523.25, 587.33, 493.88, 440.0, 392.0, 0]

        def nota(at, f, d, g, arm):
            i0 = int(at * SR); n = min(int(d * SR * 5), N - i0)
            if n > 0 and f:
                y = np.arange(n) / SR; com[i0:i0 + n] += _tono(f, y, 0, arm) * np.exp(-y / d) * np.minimum(1, y / 0.006) * g
        for b in range(int(total / bt) + 1):
            c = (b // 2) % 4
            if b % 2 == 0:
                nota(b * bt, bajo[c], 0.16, 1.0, (1, .55, .3, .15))
            else:
                for f in ac[c]:
                    nota(b * bt, f, 0.07, 0.3, (1, .4, .15))
            nota(b * bt, mel[b % 16], 0.11, 0.32, (1, .25, .1)); nota((b + 0.5) * bt, mel[(b * 3 + 5) % 16] if b % 4 == 3 else 0, 0.08, 0.22, (1, .25))
        capas["comedia"] = com
    if any(sc.get("mus") == "deportivo" for sc in story["scenes"]):  # pulso deportivo original, 124 bpm: bombo, palmada, hi-hat y bajo (SF 4.0)
        dep = np.zeros(N); bt = 60 / 124; kb = bombo(); nz = rng.standard_normal(int(0.25 * SR))
        def pega(at, x, gn):
            i0 = int(at * SR); i1 = min(N, i0 + len(x))
            if 0 <= i0 < N:
                dep[i0:i1] += x[:i1 - i0] * gn
        palm = lp(nz, 0.25) * np.exp(-np.arange(len(nz)) / SR / 0.05); hat = (nz - lp(nz, 0.4))[:int(0.06 * SR)] * np.exp(-np.arange(int(0.06 * SR)) / SR / 0.012)
        raiz = [55.0, 55.0, 43.65, 49.0]
        for b in range(int(total / bt) + 1):
            pega(b * bt, kb, 1.0)
            if b % 2 == 1:
                pega(b * bt, palm, 0.55)
            for h in (0, 0.5):
                pega((b + h) * bt, hat, 0.35 if h else 0.2)
            f = raiz[(b // 4) % 4]; n = int(bt * 0.45 * SR); y = np.arange(n) / SR
            pega((b + 0.5) * bt, _tono(f * 2, y, 0, (1, .6, .35, .2)) * np.exp(-y / 0.12), 0.5)
        capas["deportivo"] = dep
    if any(sc.get("mus") == "cumbia" for sc in story["scenes"]):  # cumbia original generada: güira, congas, bajo, acordeón y trompetas
        com = np.zeros(N); bt = 60 / story.get("bpm", 104)
        bajo = [[65.41, 98.0, 82.41], [87.31, 130.81, 110.0], [98.0, 146.83, 123.47], [65.41, 98.0, 82.41]]
        ac = [[523.25, 659.25, 783.99], [523.25, 698.46, 880.0], [493.88, 587.33, 783.99], [523.25, 659.25, 783.99]]
        riff = [[783.99, 880, 783.99, 659.25, 0, 659.25, 783.99, 0], [880, 880, 1046.5, 880, 0, 698.46, 880, 0], [783.99, 987.77, 880, 783.99, 0, 587.33, 698.46, 0], [659.25, 783.99, 659.25, 523.25, 0, 523.25, 587.33, 659.25]]

        def pon(at, s, g):
            i0 = int(at * SR); n = min(len(s), N - i0)
            if n > 0 and i0 >= 0:
                com[i0:i0 + n] += s[:n] * g

        def acord(f, d):  # lengüetas: dos sierras un poco desafinadas
            y = np.arange(int(d * SR)) / SR
            return sum(sum(np.sin(2 * np.pi * f * k * det * y) / k for k in range(1, 9)) for det in (0.996, 1.004)) * np.minimum(1, y / 0.012) * np.minimum(1, (d - y) / 0.03)
        y = np.arange(int(0.07 * SR)) / SR; z = rng.standard_normal(len(y)); gui = (z - lp(z, 0.5)) * np.exp(-y / 0.022); guil = (z - lp(z, 0.5)) * np.exp(-y / 0.05)
        y = np.arange(int(0.3 * SR)) / SR; conga = lambda f: np.sin(2 * np.pi * np.cumsum(f + f * 0.5 * np.exp(-y / 0.012)) / SR) * np.exp(-y / 0.07)
        kb2 = bombo(0.3, 52, 90)
        for b in range(int(total / bt) + 1):
            a = b * bt; c = (b // 4) % 4; q = b % 4
            pon(a, kb2, 1.0 if q % 2 == 0 else 0.55)
            pon(a, guil, 0.5); pon(a + bt / 2, gui, 0.42); pon(a + bt * 0.75, gui, 0.42)
            pon(a + bt / 2, conga(210), 0.55); pon(a + bt * 0.75, conga(210), 0.4)
            if q == 3:
                pon(a + bt / 4, conga(160), 0.5)
            yb = np.arange(int(bt * 0.85 * SR)) / SR
            for f, off in ([(bajo[c][0], 0)] if q % 2 == 0 else [(bajo[c][1], 0), (bajo[c][2], bt / 2)]):
                pon(a + off, _tono(f, yb[:int((bt * 0.85 if not off else bt * 0.42) * SR)], 0, (1, .5, .22, .1)) * np.exp(-yb[:int((bt * 0.85 if not off else bt * 0.42) * SR)] / 0.28), 0.85)
            for f in ac[c]:
                pon(a + bt / 2, acord(f / 2, bt * 0.3), 0.075)
            for h in (0, 1):
                f = riff[c][(q * 2 + h) % 8]
                if f:
                    pon(a + h * bt / 2, acord(f, bt * 0.42), 0.13)
        capas["cumbia"] = com
    gan = {k: np.zeros(N) for k in capas}
    mask = np.ones(N)
    for i, sc in enumerate(story["scenes"]):
        a = int(cuts[i] * SR); b = int((cuts[i + 1] if i + 1 < len(cuts) else total) * SR)
        m = sc.get("mus", "menor")
        if m in gan:
            gan[m][a:b] = sc.get("nivel", 1.0)
        if sc.get("corte"):  # silencio en seco al terminar la línea de esta escena
            c0 = int((timing["scenes"][i]["end"] + 0.03) * SR); r = int(0.012 * SR)
            mask[c0:b] = 0; mask[c0:c0 + r] = np.linspace(1, 0, min(r, max(0, b - c0)))[:len(mask[c0:c0 + r])]
    mus = sum(capas[k] / max(1e-6, np.abs(capas[k]).max()) * lp(gan[k], 1 / (0.35 * SR)) for k in capas)
    if story.get("musica_archivo"):  # pista libre de derechos descargada (Pixabay, YouTube Audio Library…), en bucle
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-stream_loop", "-1", "-i", os.path.join(ROOT, story["musica_archivo"]),
                        "-t", str(N / SR), "-ac", "1", "-ar", str(SR), "/tmp/_mus.wav"], check=True)
        m, _ = sf.read("/tmp/_mus.wav"); m = np.pad(m, (0, max(0, N - len(m))))[:N]
        mus = m / max(1e-6, np.abs(m).max()) * 1.6
    ir_n = int(2.5 * SR); ir = rng.standard_normal(ir_n) * np.exp(-np.arange(ir_n) / SR / 0.7); ir = lp(ir, 0.3); ir /= np.abs(ir).sum() / 8
    from numpy.fft import rfft, irfft
    L = 1 << int(np.ceil(np.log2(N + ir_n)))
    mus = mus * 0.6 + irfft(rfft(mus, L) * rfft(ir, L), L)[:N] * 0.4
    mus = mus / max(1e-6, np.abs(mus).max()) * mask
    w = int(.08 * SR); ve = np.convolve(np.abs(v), np.ones(w) / w, mode="same")
    mus = mus * 0.2 * story.get("musica_vol", 1.0) * lp(np.where(ve > 0.015, 0.55, 1.0), 0.00025)
    f = int(2.0 * SR); mus[-f:] *= np.linspace(1, 0, f)
    sfx = np.zeros(N)

    def add(k, at, gain=1.0):
        s = sfx_sig(k, rng); i = int(at * SR)
        if 0 <= i < N:
            j = min(N, i + len(s)); sfx[i:j] += s[:j - i] * gain
    for i, (sc, e) in enumerate(zip(story["scenes"], timing["ev"])):
        if sc.get("tipo") == "cierre":
            add("whoosh", cuts[i] + 0.25); add("campana", cuts[i] + 1.3, 0.8)
        elif sc.get("tipo") == "recorte":
            add("papel", cuts[i] - 0.05, 0.8)
            fin = cuts[i + 1] if i + 1 < len(cuts) else total; dur = fin - cuts[i]
            ws = [w for ln in sc.get("recorte", {}).get("titulo", "").split("|") for w in ln.split()]
            span = min(dur * 0.55, 0.32 * len(ws) + 0.4)
            for k in range(len(ws)):
                add("papel", cuts[i] + 0.15 + k * span / max(1, len(ws)), 0.9)
            if sc.get("recorte", {}).get("sello"):
                sa = sc["recorte"].get("selloAt"); add("sello", cuts[i] + (sa * dur if sa is not None else dur * 0.55), 0.7)
        elif sc.get("tipo") == "capitulo":
            add("whoosh", cuts[i] - 0.3)
        elif i > 0 and story.get("plantilla") == "mascota":
            add("whoosh", cuts[i] - 0.18, 0.9); add("pop", cuts[i] + 0.1, 0.9)
        elif i > 0 and story.get("plantilla") == "deportivo":
            add("whoosh", cuts[i] - 0.12, 0.8)
        elif i > 0 and story.get("plantilla") == "toon":
            add("whoosh", cuts[i] - 0.12, 0.35)
        elif i > 0 and story.get("plantilla") in ("cine25d", "ysi"):
            add("whoosh", cuts[i] - 0.2, 0.45)
        elif i > 0 and story.get("plantilla") != "cine":
            add("papel", cuts[i] - 0.05, 0.8)
        if sc.get("ambiente") == "estadio" or (story.get("plantilla") == "cine" and sc.get("ambiente") != "no"):
            fin = cuts[i + 1] if i + 1 < len(cuts) else total
            for at in np.arange(cuts[i], fin, 3.0):
                add("estadio", at, 0.55)
        if sc.get("ambiente") in ("ciudad", "interior"):
            fin = cuts[i + 1] if i + 1 < len(cuts) else total
            for at in np.arange(cuts[i], fin, 3.6):
                add(sc["ambiente"], at, 0.5)
        if sc.get("ambiente") == "llano":
            fin = cuts[i + 1] if i + 1 < len(cuts) else total
            for at in np.arange(cuts[i], fin, 3.0):
                add("llano", at, 0.4)
        if sc.get("ambiente") == "olas":
            fin = cuts[i + 1] if i + 1 < len(cuts) else total
            for at in np.arange(cuts[i], fin - 1.0, 2.4):
                add("olas", at, 0.45)
        for x, at in zip(sc.get("sfx", []), e["sfx"]):
            add(x["k"], at, x.get("g", 1.0))
        d = sc.get("dial")
        if d and d.get("tipo") == "dias":
            for j in range(d.get("n", 30)):
                add("tick", e["dial"] + 0.2 + j * d.get("dur", 2.0) / d.get("n", 30), 0.5)
        elif d:
            fin = cuts[i + 1] if i + 1 < len(cuts) else total
            for at in np.arange(e["dial"], fin - 0.3, 0.5):
                add("tick", at, 0.45)
    out_a = v * 0.95 + mus + sfx * 0.32
    out_a = out_a / max(1e-6, np.abs(out_a).max()) * 0.95
    path = os.path.join(out, "mezcla.wav"); sf.write(path, out_a, SR)
    return path


# ---------- imágenes y render ----------
def rellenar(im, f):
    """Cubre una franja lisa de arriba (fracción f de la altura) con la escena reflejada y desenfocada."""
    from PIL import Image, ImageFilter
    w, h = im.size; b = int(h * f)
    if b < 4:
        return im
    rad = max(8, w / 40)
    fill = im.crop((0, b, w, min(h, 2 * b))).transpose(Image.FLIP_TOP_BOTTOM).resize((w, b)).filter(ImageFilter.GaussianBlur(rad))
    out = im.copy(); out.paste(fill, (0, 0))
    s = max(6, int(h * 0.04)); blur = out.filter(ImageFilter.GaussianBlur(rad))
    col = np.clip((b + s - np.arange(h)) / (2 * s), 0, 1)
    mask = Image.fromarray((np.repeat(col[:, None], w, 1) * 255).astype(np.uint8))
    return Image.composite(blur, out, mask)


def componer(im, alto=1300, fx=0.5, W=1080, H=1920):
    """Imagen horizontal en reel vertical: la escena nítida a `alto` px (recortada a lo ancho en fx)
    sobre la misma imagen ampliada, desenfocada y oscurecida."""
    from PIL import Image, ImageFilter, ImageEnhance
    r = max(W / im.width, H / im.height)
    bg = im.resize((round(im.width * r), round(im.height * r)), Image.LANCZOS)
    bg = bg.crop(((bg.width - W) // 2, (bg.height - H) // 2, (bg.width - W) // 2 + W, (bg.height - H) // 2 + H))
    bg = ImageEnhance.Brightness(bg.filter(ImageFilter.GaussianBlur(40))).enhance(0.55)
    fw = round(im.width * alto / im.height); fg = im.resize((fw, alto), Image.LANCZOS)
    x0 = int(min(max(fx * fw - W / 2, 0), max(fw - W, 0))); fg = fg.crop((x0, 0, x0 + min(W, fw), alto))
    y0 = (H - alto) // 2
    m = Image.new("L", fg.size, 255); s = 60
    for i in range(s):  # bordes suaves (arriba/abajo, o a los lados si no llena el ancho)
        v = int(255 * i / s)
        if alto < H:
            m.paste(v, (0, i, fg.width, i + 1)); m.paste(v, (0, alto - 1 - i, fg.width, alto - i))
        if fg.width < W:
            m.paste(v, (i, 0, i + 1, alto)); m.paste(v, (fg.width - 1 - i, 0, fg.width - i, alto))
    bg.paste(fg, ((W - fg.width) // 2, y0), m)
    return bg


def data_url(path, max_lado=2400, franja=0.0, comp=None):
    from PIL import Image
    im = Image.open(path).convert("RGB")
    if franja:
        im = rellenar(im, franja)
    if comp and (im.width > im.height) != (comp[2] > comp[3]):  # orientación distinta a la del video
        im = componer(im, min(comp[0], comp[3]), comp[1], comp[2], comp[3])
    if max(im.size) > max_lado:
        r = max_lado / max(im.size); im = im.resize((round(im.width * r), round(im.height * r)), Image.LANCZOS)
    b = io.BytesIO(); im.save(b, "JPEG", quality=90)
    return "data:image/jpeg;base64," + base64.b64encode(b.getvalue()).decode()


def bajar_drive(story, carpeta):
    """Imágenes que Alberto subió a una carpeta de Drive compartida con enlace: {"img_drive": {"p01": "<fileId>"}}.
    Se bajan solo si faltan (en GitHub hay internet; en la nube de Claude no)."""
    import urllib.request
    for n, fid in (story.get("img_drive") or {}).items():
        if any(os.path.exists(os.path.join(carpeta, n + e)) for e in EXT):
            continue
        os.makedirs(carpeta, exist_ok=True)
        for url in (f"https://drive.usercontent.google.com/download?id={fid}&export=download&confirm=t",
                    f"https://drive.google.com/uc?export=download&id={fid}"):
            try:
                data = urllib.request.urlopen(url, timeout=60).read()
                if data[:4] in (b"\x89PNG", b"RIFF") or data[:3] == b"\xff\xd8\xff":
                    ext = ".png" if data[:4] == b"\x89PNG" else ".webp" if data[:4] == b"RIFF" else ".jpg"
                    open(os.path.join(carpeta, n + ext), "wb").write(data)
                    break
            except Exception as e:  # noqa: BLE001
                print(f"[diorama] AVISO: no se pudo bajar {n} de Drive ({e})")


def imagenes(story):
    carpeta = os.path.join(ROOT, story.get("imagenes", f"diorama/img/{story['id']}"))
    bajar_drive(story, carpeta)
    out, faltan = {}, []
    fr = dict(story.get("franjas", {}))
    if os.path.exists(os.path.join(carpeta, "franjas.json")):  # franjas lisas que dejó el generador de imágenes
        fr.update(json.load(open(os.path.join(carpeta, "franjas.json"))))
    for sc in story["scenes"]:
        for n in sc.get("img", []):
            p = next((os.path.join(carpeta, n + e) for e in EXT if os.path.exists(os.path.join(carpeta, n + e))), None)
            if p:
                c = story.get("componer"); hz = story.get("formato") == "horizontal"
                comp = (c.get("alto", 1080 if hz else 1300), c.get("x", {}).get(n, 0.5), *((1920, 1080) if hz else (1080, 1920))) if c else None
                out[n] = data_url(p, franja=fr.get(n, 0.0), comp=comp)
            else:
                faltan.append(n)
    if faltan:
        log(f"AVISO: faltan imágenes en {os.path.relpath(carpeta, ROOT)}: {', '.join(faltan)} (salen como marcador café)")
    return out


def clips(story, out):
    """Clips de video (p. ej. Gemini/Veo) en la carpeta de imágenes: <clip>.mp4 → cuadros a 12 fps (look stop-motion)."""
    carpeta = os.path.join(ROOT, story.get("imagenes", f"diorama/img/{story['id']}"))
    res = {}
    for sc in story["scenes"]:
        c = sc.get("clip")
        if not c or c in res:
            continue
        src = next((os.path.join(carpeta, c + e) for e in (".mp4", ".mov", ".webm") if os.path.exists(os.path.join(carpeta, c + e))), None)
        if not src:
            continue
        d = os.path.join(out, "clips", c); shutil.rmtree(d, ignore_errors=True); os.makedirs(d)  # sin cuadros viejos de otro clip
        lado = "1920:-2" if story.get("formato") == "horizontal" else "-2:1920"
        vf = f"fps=12,scale={lado}"
        cp = story.get("componer") if story.get("formato") != "horizontal" else None
        if cp:  # clip horizontal en reel vertical: nítido al centro sobre fondo desenfocado
            a = cp.get("alto", 1300); fx = cp.get("x", {}).get(c, 0.5)
            vf = (f"fps=12,split[a][b];[a]scale=-2:1920,crop=1080:1920,boxblur=30:2,eq=brightness=-0.18[bg];"
                  f"[b]scale=-2:{a},crop='min(1080,iw)':{a}:'max(0,min(iw-1080,{fx}*iw-540))':0[fg];"
                  f"[bg][fg]overlay=(W-w)/2:(H-h)/2")
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", src, "-vf", vf, "-frames:v", "120", "-q:v", "3", f"{d}/f%03d.jpg"], check=True)
        res[c] = [f"file://{d}/{f}" for f in sorted(os.listdir(d)) if f.endswith(".jpg")]
        log(f"clip {c}: {len(res[c])} cuadros")
    return res


def abrir(pw, story, timing, imgs, cl=None):
    br = pw.chromium.launch(args=(["--use-angle=swiftshader", "--enable-unsafe-swiftshader", "--ignore-gpu-blocklist"] if story.get("plantilla") in ("cine", "cine25d", "tecnico") else ["--disable-gpu"]) + ["--allow-file-access-from-files"])
    hz = story.get("formato") == "horizontal"
    pg = br.new_page(viewport={"width": 1920 if hz else 1080, "height": 1080 if hz else 1920})
    errors = []
    pg.on("pageerror", lambda e: errors.append(str(e)))
    logo = data_url(os.path.join(ENGINE, "assets", "senorfutbol_logo.png" if story.get("marca") == "senorfutbol" else "impulso_logo.png"))
    pg.add_init_script(f"window.STORY={json.dumps(story, ensure_ascii=False)};window.TIMING={json.dumps(timing)};"
                       f"window.IMGS={json.dumps(imgs)};window.LOGO={json.dumps(logo)};window.CLIPS={json.dumps(cl or {})};")
    pg.goto(f"file://{ENGINE}/{story.get('plantilla', 'diorama')}.html")  # "infografia" = animación vectorial sin imágenes
    try:
        pg.wait_for_function("window.READY===true", timeout=60000)
    except Exception:
        pass
    if errors or not pg.evaluate("window.READY===true"):
        sys.exit("Error en la plantilla: " + "; ".join(errors))
    return br, pg


def cuadro(pg, t):
    return base64.b64decode(pg.evaluate("t=>window.frame(t)", t))


def revision(pg, story, timing, out):
    from PIL import Image, ImageDraw
    cuts, ev, total = timing["cuts"], timing["ev"], timing["total"]
    hz = story.get("formato") == "horizontal"
    tw, th, cols = (384, 216, 4) if hz else (270, 480, 5)
    n = len(story["scenes"]); rows = (n + cols - 1) // cols
    hoja = Image.new("RGB", (cols * tw + (cols + 1) * 8, rows * (th + 30) + 8), (24, 24, 24))
    d = ImageDraw.Draw(hoja)
    for i, sc in enumerate(story["scenes"]):
        fin = cuts[i + 1] if i + 1 < len(cuts) else total
        t = total - 0.4 if sc.get("tipo") == "cierre" else (cuts[i] + 0.85 * (fin - cuts[i])) if sc.get("tipo") == "recorte" or story.get("plantilla") in ("iso", "explica", "deportivo") else min(fin - 0.35, max([cuts[i] + 0.8] + [x + 0.7 for x in ev[i]["titles"]] + ([ev[i]["dial"] + 2.3] if "dial" in ev[i] else [])))
        im = Image.open(io.BytesIO(cuadro(pg, t))).resize((tw, th))
        dd = ImageDraw.Draw(im)  # zona segura: 250 px abajo y 150 px a la derecha (botones de TikTok/Reels)
        if not hz:
            dd.line([(0, th * 1670 / 1920), (tw, th * 1670 / 1920)], fill=(255, 60, 60), width=1)
            dd.line([(tw * 930 / 1080, 0), (tw * 930 / 1080, th)], fill=(255, 60, 60), width=1)
        x, y = 8 + (i % cols) * (tw + 8), 8 + (i // cols) * (th + 30)
        hoja.paste(im, (x, y)); d.text((x + 4, y + th + 6), f"{i + 1}  {t:.1f}s  {', '.join(sc.get('img', []))}", fill=(230, 230, 230))
    p = os.path.join(out, "revision.png"); hoja.save(p)
    log("hoja de revisión:", os.path.relpath(p, ROOT))


def youtube(story, timing, out):
    """Subtítulos .srt, youtube.txt con capítulos y miniatura.jpg (video largo)."""
    srt(timing, os.path.join(out, "subtitulos.srt"), story.get("cc"))
    yt = story["youtube"]
    mmss = lambda x: f"{int(x // 60)}:{int(x % 60):02d}"
    caps = ["0:00 " + yt.get("intro", "Introducción")]
    caps += [f"{mmss(timing['cuts'][i])} {sc['cap_titulo'].replace(chr(10), ' ')}" for i, sc in enumerate(story["scenes"]) if sc.get("tipo") == "capitulo" or (sc.get("cap_titulo") and story.get("plantilla") == "papel")]
    txt = [yt["titulo"], "", yt["descripcion"], "", "Capítulos:", *caps, "", " ".join(yt.get("hashtags", [])), "", "Etiquetas: " + ", ".join(yt.get("etiquetas", []))]
    open(os.path.join(out, "youtube.txt"), "w", encoding="utf-8").write("\n".join(txt) + "\n")
    log("youtube.txt y subtitulos.srt listos")


def miniatura(pg, story, timing, out):
    m = story.get("miniatura")
    if m is None:
        return
    from PIL import Image
    t = max([timing["cuts"][m] + 0.9] + [x + 0.9 for x in timing["ev"][m]["titles"]])
    papel = story.get("plantilla") in ("papel", "cine25d") and story.get("thumb")
    if papel:  # en papel la miniatura lleva los carteles de "thumb" encima, a media escena (con todo ya armado)
        fin = timing["cuts"][m + 1] if m + 1 < len(timing["cuts"]) else timing["total"]
        t = timing["cuts"][m] + story.get("miniatura_t", 0.7) * (fin - timing["cuts"][m]); pg.evaluate("window.THUMB = true")
    img = cuadro(pg, t)
    if papel:
        pg.evaluate("window.THUMB = false")
    Image.open(io.BytesIO(img)).convert("RGB").resize((1280, 720)).save(os.path.join(out, "miniatura.jpg"), quality=92)


def armar_partes(story, out, raw, timing):
    """Une los tramos renderizados por separado (--parte K/N) y les pone la mezcla de audio."""
    ps = sorted(f for f in os.listdir(os.path.join(out, "partes")) if f.endswith(".mp4"))
    lista = os.path.join(out, "partes", "lista.txt")
    open(lista, "w").write("".join(f"file '{f}'\n" for f in ps))
    audio = mezcla(story, out, raw, timing)
    mp4 = os.path.join(out, f"{story['id']}.mp4")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", lista, "-i", audio, "-map", "0:v", "-map", "1:a",
                    "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", mp4], check=True)
    if story.get("youtube"):
        youtube(story, timing, out)
    post = story.get("post", "") + "\n\n" + " ".join(story.get("hashtags", []))
    open(os.path.join(out, "post.txt"), "w", encoding="utf-8").write(post.strip() + "\n")
    log(f"listo ({len(ps)} partes):", os.path.relpath(mp4, ROOT))


def main():
    path = os.path.abspath(sys.argv[1]); preview = "--preview" in sys.argv; solo_mini = "--miniatura" in sys.argv
    story = json.load(open(path, encoding="utf-8"))
    if isinstance(story.get("elenco"), str):  # personajes y voces fijos de una serie: diorama/personajes/<elenco>.json
        el = json.load(open(os.path.join(ROOT, "diorama", "personajes", story["elenco"] + ".json"), encoding="utf-8"))
        story["elencoDatos"] = el
        story["voces"] = {**{k: p["voz"] for k, p in el["personajes"].items() if p.get("voz")}, **story.get("voces", {})}
    out = os.path.join(ROOT, "salida", story["id"]); os.makedirs(out, exist_ok=True)
    parte = sys.argv[sys.argv.index("--parte") + 1] if "--parte" in sys.argv else None  # "K/N": solo ese tramo de cuadros (render repartido en GitHub)
    armar = "--armar" in sys.argv  # une salida/<id>/partes/*.mp4 con el audio
    previo = os.path.join(out, "timing.json"), os.path.join(out, "voz_raw.wav")
    if (parte or armar) and all(os.path.exists(x) for x in previo):  # voz y tiempos ya hechos por --preview: mismos cortes en todas las partes
        timing, raw = json.load(open(previo[0], encoding="utf-8")), previo[1]
    else:
        raw, timing = voz(story, path, out)
        timing = eventos(story, timing)
    if armar:
        return armar_partes(story, out, raw, timing)
    if story.get("plantilla") == "mascota":  # volumen de la voz a 30 cuadros por segundo: mueve la boca
        a, sr = sf.read(raw); a = a if a.ndim == 1 else a.mean(1); n = int(timing["total"] * FPS) + 2; w = sr // FPS
        e = np.array([np.sqrt(np.mean(a[k * w:(k + 1) * w] ** 2)) if len(a[k * w:(k + 1) * w]) else 0 for k in range(n)])
        e = np.clip(e / max(1e-6, np.percentile(e[e > 0.004], 92)), 0, 1) ** 0.8; e[e < 0.12] = 0
        timing["env"], timing["bpm"] = [round(float(x), 3) for x in e], story.get("bpm", 104)
    json.dump(timing, open(os.path.join(out, "timing.json"), "w"), indent=1, ensure_ascii=False)
    log(f"duración: {timing['total']:.1f} s · {len(story['scenes'])} escenas")
    imgs = imagenes(story)
    from playwright.sync_api import sync_playwright
    with sync_playwright() as pw:
        br, pg = abrir(pw, story, timing, imgs, clips(story, out))
        from gancho import Gancho
        g = Gancho(story, "senorfutbol" if story.get("marca") == "senorfutbol" else "impulso")
        if parte:
            k, n = map(int, parte.split("/")); nf = int(timing["total"] * FPS); f0, f1 = k * nf // n, (k + 1) * nf // n
            os.makedirs(os.path.join(out, "partes"), exist_ok=True)
            ff = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "image2pipe", "-framerate", str(FPS), "-c:v", "mjpeg", "-i", "-",
                                   "-c:v", "libx264", "-preset", "veryfast", "-crf", "21", "-pix_fmt", "yuv420p", "-r", str(FPS),
                                   os.path.join(out, "partes", f"p{k:03d}.mp4")], stdin=subprocess.PIPE)
            for f in range(f0, f1):
                ff.stdin.write(g.aplicar(cuadro(pg, f / FPS), f / FPS))
                if (f - f0) % 300 == 0:
                    log(f"  parte {k}/{n}: cuadro {f - f0}/{f1 - f0}")
            ff.stdin.close(); ff.wait(); br.close(); return
        if not solo_mini:
            revision(pg, story, timing, out)
            open(os.path.join(out, "cuadro0.jpg"), "wb").write(g.aplicar(cuadro(pg, 0.05), 0.05))
        if story.get("formato") == "horizontal" or solo_mini:
            miniatura(pg, story, timing, out)
        if preview or solo_mini:
            br.close(); return
        audio = mezcla(story, out, raw, timing)
        mp4 = os.path.join(out, f"{story['id']}.mp4")
        nf = int(timing["total"] * FPS)
        ff = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "image2pipe", "-framerate", str(FPS), "-c:v", "mjpeg", "-i", "-",
                               "-i", audio, "-c:v", "libx264", "-preset", "veryfast", "-crf", "21", "-pix_fmt", "yuv420p",
                               "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", mp4], stdin=subprocess.PIPE)
        for f in range(nf):
            ff.stdin.write(g.aplicar(cuadro(pg, f / FPS), f / FPS))
            if f % 300 == 0:
                log(f"  cuadro {f}/{nf}")
        ff.stdin.close(); ff.wait(); br.close()
    if story.get("youtube"):
        youtube(story, timing, out)
    post = story.get("post", "") + "\n\n" + " ".join(story.get("hashtags", []))
    open(os.path.join(out, "post.txt"), "w", encoding="utf-8").write(post.strip() + "\n")
    if timing.get("aviso_voz"):
        log(f"AVISO: la voz no salió con el motor elegido; se usó el respaldo ({timing['aviso_voz']}).")
    log("listo:", os.path.relpath(mp4, ROOT))


if __name__ == "__main__":
    main()
