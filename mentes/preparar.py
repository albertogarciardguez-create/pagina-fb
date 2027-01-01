#!/usr/bin/env python3
"""Mentes que cambiaron el mundo — preparación de un episodio.

python3 preparar.py episodios/<id>.json

Genera en public/<id>/:
  voz_NN.mp3        narración por escena (edge-tts, gratis) con tiempos por palabra
  mezcla.wav        voz + música original + ambiente + efectos, normalizada (-14 LUFS)
  linea.json        tiempos de cada escena y de cada palabra (lo lee Remotion)
y en public/comun/ las texturas compartidas (papel y grano de película).
Todo el audio se sintetiza aquí: no usa música ni efectos de terceros.
"""
import asyncio, json, os, re, subprocess, sys, unicodedata
import numpy as np
from scipy import signal

SR = 48000
FPS = 30
AQUI = os.path.dirname(os.path.abspath(__file__))

# Números frecuentes en la voz -> cifras en el subtítulo (se completan con "cc" del episodio o escena)
CC_BASE = {
    "mil ochocientos cuarenta y cuatro": "1844", "mil ochocientos setenta y nueve": "1879",
    "mil ochocientos setenta": "1870", "mil ochocientos ochenta y dos": "1882",
    "mil ochocientos ochenta y nueve": "1889", "mil novecientos": "1900",
    "veinticuatro": "24", "tres de enero": "3 de enero", "siglo veinte": "siglo XX",
    "once": "11", "cuatro": "4", "diez": "10",
}


def norm(s):
    s = unicodedata.normalize("NFD", s.lower())
    return re.sub(r"[^a-z0-9ñ]", "", "".join(c for c in s if unicodedata.category(c) != "Mn"))


# ---------------------------------------------------------------- voz
async def tts(texto, voz, rate, pitch, destino):
    import edge_tts
    com = edge_tts.Communicate(texto, voz, rate=rate, pitch=pitch, boundary="WordBoundary")
    palabras = []
    with open(destino, "wb") as f:
        async for ch in com.stream():
            if ch["type"] == "audio":
                f.write(ch["data"])
            elif ch["type"] == "WordBoundary":
                s = ch["offset"] / 1e7
                palabras.append({"w": ch["text"], "s": s, "e": s + ch["duration"] / 1e7})
    return palabras


def leer_wav(ruta):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", ruta, "-f", "f32le", "-ac", "1", "-ar", str(SR), "-"],
                         capture_output=True, check=True).stdout
    return np.frombuffer(raw, dtype=np.float32).copy()


def alinear(say, bounds):
    """Pone la puntuación del guion sobre las palabras que dio el TTS (mismo orden)."""
    tokens = say.split()
    out, j = [], 0
    for b in bounds:
        nb = norm(b["w"])
        k = j
        while k < len(tokens) and norm(tokens[k]) != nb and not norm(tokens[k]).startswith(nb):
            k += 1
        if k < len(tokens):
            txt = tokens[k]; j = k + 1
        else:
            txt = b["w"]
        out.append({"w": txt, "s": round(b["s"], 3), "e": round(b["e"], 3)})
    return out


def aplicar_cc(words, cc):
    """Une frases numéricas en una sola palabra con cifra (solo para el subtítulo)."""
    frases = sorted(cc.items(), key=lambda kv: -len(kv[0].split()))
    res, i = [], 0
    while i < len(words):
        hecho = False
        for frase, cifra in frases:
            fs = [norm(x) for x in frase.split()]
            n = len(fs)
            if [norm(w["w"]) for w in words[i:i + n]] == fs:
                cola = re.sub(r"^[\wáéíóúüñÁÉÍÓÚÜÑ]+", "", words[i + n - 1]["w"])
                res.append({"w": cifra + cola, "s": words[i]["s"], "e": words[i + n - 1]["e"]})
                i += n; hecho = True; break
        if not hecho:
            res.append(words[i]); i += 1
    return res


# ---------------------------------------------------------------- síntesis
def lp(x, fc, order=2):
    b, a = signal.butter(order, fc / (SR / 2), "low")
    return signal.lfilter(b, a, x)


def hp(x, fc, order=2):
    b, a = signal.butter(order, fc / (SR / 2), "high")
    return signal.lfilter(b, a, x)


def mtof(m):
    return 440.0 * 2 ** ((m - 69) / 12)


def saw(f, n, fase=0.0):
    t = np.arange(n) / SR
    return 2 * ((t * f + fase) % 1.0) - 1


def reverb(x, segundos=3.2, mezcla=0.35, semilla=1):
    rng = np.random.default_rng(semilla)
    n = int(SR * segundos)
    ir = rng.standard_normal(n) * np.exp(-np.linspace(0, 7, n))
    ir = lp(ir, 5000)
    ir /= np.sqrt(np.sum(ir ** 2))
    mojado = signal.fftconvolve(x, ir)[: len(x)]
    return (1 - mezcla) * x + mezcla * mojado * 0.6


def env_adsr(n, a, r):
    e = np.ones(n)
    na, nr = min(n, int(a * SR)), min(n, int(r * SR))
    e[:na] = np.linspace(0, 1, na) ** 1.5
    if nr:
        e[-nr:] *= np.linspace(1, 0, nr) ** 1.5
    return e


def cuerdas(notas, dur, detune=0.18):
    n = int(dur * SR)
    x = np.zeros(n)
    for m in notas:
        f = mtof(m)
        for d in (-detune, 0, detune):
            x += saw(f * 2 ** (d / 12), n, fase=np.random.rand())
    x = lp(x, 900 + 400 * np.random.rand(), 3)
    vib = 1 + 0.08 * np.sin(2 * np.pi * 0.17 * np.arange(n) / SR)
    return x * vib / (len(notas) * 3)


def piano(m, dur=3.5, vel=0.5):
    n = int(dur * SR)
    t = np.arange(n) / SR
    f = mtof(m)
    x = sum((0.6 ** k) * np.sin(2 * np.pi * f * (k + 1) * t * (1 + 0.0004 * k)) for k in range(6))
    e = np.exp(-t * (1.6 + 0.02 * m / 10)) * (1 - np.exp(-t * 400))
    return lp(x * e, 3500) * vel * 0.35


def tambor(dur=2.5, f0=55, vel=1.0):
    n = int(dur * SR)
    t = np.arange(n) / SR
    f = f0 * (1 + 1.2 * np.exp(-t * 18))
    x = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 2.2)
    ruido = lp(np.random.randn(n), 900) * np.exp(-t * 14) * 0.5
    return (x + ruido) * vel


def ruido_marron(n, semilla=3):
    rng = np.random.default_rng(semilla)
    x = np.cumsum(rng.standard_normal(n))
    x = hp(x, 20)
    return x / (np.max(np.abs(x)) + 1e-9)


def viento(n):
    x = ruido_marron(n, 7)
    mod = 0.6 + 0.4 * np.sin(2 * np.pi * 0.07 * np.arange(n) / SR + 1.3)
    return lp(x, 700) * mod


def papel(dur=0.6):
    n = int(dur * SR)
    x = np.random.randn(n)
    x = signal.lfilter(*signal.butter(2, [1500 / (SR / 2), 7000 / (SR / 2)], "band"), x)
    grit = (np.random.rand(n) > 0.985) * np.random.randn(n) * 3
    e = np.exp(-np.linspace(0, 5, n)) * (1 - np.exp(-np.linspace(0, 40, n)))
    return (x + grit) * e * 0.35


def pluma(dur=1.6):
    n = int(dur * SR)
    x = np.random.randn(n)
    x = signal.lfilter(*signal.butter(2, [2500 / (SR / 2), 9000 / (SR / 2)], "band"), x)
    trazos = (np.sin(2 * np.pi * 5.5 * np.arange(n) / SR) > 0.1).astype(float)
    trazos = lp(trazos, 40)
    return x * trazos * env_adsr(n, 0.05, 0.3) * 0.18


def soplo(dur=1.4):
    n = int(dur * SR)
    x = np.random.randn(n)
    t = np.linspace(0, 1, n)
    out = np.zeros(n)
    for i in range(0, n, 2048):
        fc = 300 + 3500 * np.sin(np.pi * t[i]) ** 2
        seg = x[i:i + 2048]
        out[i:i + 2048] = signal.lfilter(*signal.butter(2, fc / (SR / 2), "low"), seg)
    return out * np.sin(np.pi * t) ** 2 * 0.5


def tic(n_tics=8, intervalo=0.5):
    n = int((n_tics * intervalo + 0.2) * SR)
    x = np.zeros(n)
    for k in range(n_tics):
        i = int(k * intervalo * SR)
        m = int(0.03 * SR)
        clic = np.random.randn(m) * np.exp(-np.linspace(0, 12, m))
        x[i:i + m] += hp(clic, 2500) * (0.5 if k % 2 else 0.35)
    return x


def poner(buf, x, t, g=1.0):
    i = int(t * SR)
    if i >= len(buf):
        return
    x = x[: len(buf) - i]
    buf[i:i + len(x)] += x * g


# Progresiones por acto (grados sobre la raíz, modo menor)
PROG = {
    1: [(0, 7, 12, 15)],
    2: [(0, 7, 15), (-4, 3, 8), (3, 10, 15), (-2, 5, 10)],
    3: [(0, 7, 15), (-4, 3, 8), (-7, 0, 8), (-5, 2, 7)],
    4: [(0, 7, 15, 19), (-4, 3, 8, 15), (3, 10, 15, 19), (-2, 5, 10, 14)],
    5: [(-4, 3, 8, 12), (-2, 5, 10, 14), (0, 7, 12, 15), (-5, 2, 10, 14)],
    6: [(0, 7, 14, 15), (-4, 3, 10, 15)],
}
NIVEL = {1: 0.55, 2: 0.6, 3: 0.7, 4: 0.8, 5: 0.95, 6: 0.7}


def musica(linea, total, cfg):
    raiz = cfg.get("raiz", 38)
    tempo = cfg.get("tempo", 56)
    n = int(total * SR)
    L = np.zeros(n); R = np.zeros(n)
    np.random.seed(11)
    # dron de fondo
    t = np.arange(n) / SR
    dron = (saw(mtof(raiz - 12), n) + 0.6 * saw(mtof(raiz - 5), n, 0.3))
    dron = lp(dron, 220, 3) * (0.7 + 0.3 * np.sin(2 * np.pi * 0.05 * t)) * 0.16
    L += dron; R += dron
    beat = 60.0 / tempo
    # acordes por escena (cambian cada 4 pulsos)
    for esc in linea:
        acto = esc["acto"]
        prog = PROG.get(acto, PROG[2])
        t0, t1 = esc["t0"], esc["t0"] + esc["dur"]
        paso = 4 * beat
        k = 0
        tt = t0
        while tt < t1 - 0.2:
            d = min(paso + 1.5, t1 - tt + 1.5)
            acorde = [raiz + 12 + g for g in prog[(esc["i"] + k) % len(prog)]]
            c = cuerdas(acorde, d) * env_adsr(int(d * SR), 1.2, 1.4) * NIVEL[acto] * 0.9
            pan = 0.5 + 0.2 * np.sin(k)
            poner(L, c, tt, 1 - pan * 0.5); poner(R, c, tt, 0.5 + pan * 0.5)
            # piano: arpegio lento desde el acto 2
            if acto >= 2 and esc["tipo"] not in ("manuscrito",):
                arp = [acorde[0] + 12, acorde[1] + 12, acorde[-1] + 12, acorde[1] + 24]
                for j, m in enumerate(arp):
                    tp = tt + j * beat
                    if tp < t1 - 0.3:
                        p = piano(m, 3.5, 0.55 if j == 0 else 0.38)
                        poner(L, p, tp, 0.8 if j % 2 else 1.0); poner(R, p, tp, 1.0 if j % 2 else 0.8)
            tt += paso; k += 1
        # pulso grave en las ideas y en el legado
        if acto in (4, 5):
            tp = t0
            while tp < t1 - 0.5:
                g = 0.22 if acto == 4 else 0.3
                poner(L, tambor(2.0, 50, g), tp); poner(R, tambor(2.0, 50, g), tp)
                tp += 2 * beat
    L = reverb(L, 3.5, 0.45, 2); R = reverb(R, 3.5, 0.45, 5)
    # final: todo se apaga lento
    fade = int(3.5 * SR)
    L[-fade:] *= np.linspace(1, 0, fade) ** 2; R[-fade:] *= np.linspace(1, 0, fade) ** 2
    ini = int(1.5 * SR)
    L[:ini] *= np.linspace(0, 1, ini); R[:ini] *= np.linspace(0, 1, ini)
    return L, R


def efectos(linea, total):
    n = int(total * SR)
    fx = np.zeros(n)
    amb = viento(n) * 0.05
    for esc in linea:
        t0, d, tipo, fondo = esc["t0"], esc["dur"], esc["tipo"], esc.get("fondo")
        if esc["i"] > 0:
            poner(fx, soplo(1.3), t0 - 0.55, 0.35)
        if tipo in ("mapa", "linea", "archivo"):
            poner(fx, papel(0.7), t0 + 0.1, 0.9)
        if tipo == "manuscrito":
            poner(fx, papel(0.6), t0 + 0.05, 0.8)
            poner(fx, pluma(min(2.2, d * 0.5)), t0 + 0.5, 1.0)
        if tipo == "linea":
            poner(fx, tic(int(d / 0.9), 0.9), t0 + 0.3, 0.6)
        if fondo == "guerra":
            for k in range(3):
                poner(fx, tambor(3.0, 38, 0.35), t0 + 0.6 + k * 1.9)
        if fondo == "ciudad":
            poner(fx, tambor(4.0, 32, 1.1), t0 + 0.25)
        if tipo == "retrato" and esc["i"] == 0:
            poner(fx, tambor(4.0, 36, 0.9), t0 + 0.05)
    return fx + amb


# ---------------------------------------------------------------- texturas
def texturas(dest):
    os.makedirs(dest, exist_ok=True)
    from PIL import Image, ImageFilter
    if not os.path.exists(os.path.join(dest, "papel.jpg")):
        rng = np.random.default_rng(4)
        w, h = 1080, 1920
        base = rng.standard_normal((h // 4, w // 4))
        img = Image.fromarray(((base - base.min()) / np.ptp(base) * 255).astype(np.uint8)).resize((w, h), Image.BICUBIC)
        img = img.filter(ImageFilter.GaussianBlur(6))
        fibra = rng.standard_normal((h, w)) * 10
        a = np.asarray(img, dtype=float) * 0.25 + fibra
        a = (a - a.min()) / np.ptp(a)
        col = np.stack([200 + 40 * a, 180 + 38 * a, 140 + 30 * a], -1)
        Image.fromarray(col.clip(0, 255).astype(np.uint8)).save(os.path.join(dest, "papel.jpg"), quality=88)
    for k in range(6):
        p = os.path.join(dest, f"grano_{k}.png")
        if os.path.exists(p):
            continue
        rng = np.random.default_rng(100 + k)
        g = rng.normal(128, 38, (960, 540)).clip(0, 255).astype(np.uint8)
        alpha = np.full_like(g, 40)
        Image.fromarray(np.stack([g, g, g, alpha], -1), "RGBA").save(p)


# ---------------------------------------------------------------- principal
def main(ruta):
    ep = json.load(open(ruta))
    eid = ep["id"]
    out = os.path.join(AQUI, "public", eid)
    os.makedirs(out, exist_ok=True)
    texturas(os.path.join(AQUI, "public", "comun"))
    vz = ep.get("voz", {})
    voz, rate, pitch = vz.get("voz", "es-MX-JorgeNeural"), vz.get("rate", "-6%"), vz.get("pitch", "-5Hz")
    cc_ep = {**CC_BASE, **ep.get("cc", {})}

    inicio = ep.get("inicio", 0.7)
    linea, t = [], inicio
    voces = []
    escenas = ep["escenas"]
    for i, esc in enumerate(escenas):
        mp3 = os.path.join(out, f"voz_{i:02d}.mp3")
        clave = os.path.join(out, f"voz_{i:02d}.json")
        firma = f"{voz}|{rate}|{pitch}|{esc['say']}"
        if os.path.exists(clave) and os.path.exists(mp3) and json.load(open(clave)).get("firma") == firma:
            bounds = json.load(open(clave))["bounds"]
        else:
            bounds = asyncio.run(tts(esc["say"], voz, rate, pitch, mp3))
            json.dump({"firma": firma, "bounds": bounds}, open(clave, "w"), ensure_ascii=False)
        wav = leer_wav(mp3)
        # recorta silencio final del TTS
        umbral = np.where(np.abs(wav) > 0.01)[0]
        vdur = (umbral[-1] / SR + 0.08) if len(umbral) else len(wav) / SR
        words = aplicar_cc(alinear(esc["say"], bounds), {**cc_ep, **esc.get("cc", {})})
        sig = escenas[i + 1] if i + 1 < len(escenas) else None
        T = {"pre": 0.25, "gap": 0.55, "gapActo": 0.95, "gapCita": 1.1, "final": 3.6, **ep.get("tiempos", {})}
        gap = esc.get("gap", T["gap"] if sig and sig["acto"] == esc["acto"] else T["gapActo"])
        if esc["tipo"] == "manuscrito":
            gap = esc.get("gap", T["gapCita"])
        if sig is None:
            gap = esc.get("gap", T["final"])
        pre = esc.get("pre", T["pre"])
        dur = pre + vdur + gap
        linea.append({"i": i, "acto": esc["acto"], "tipo": esc["tipo"], "fondo": esc.get("fondo"),
                      "t0": round(t, 3), "dur": round(dur, 3), "voz": round(pre, 3), "vdur": round(vdur, 3),
                      "words": [{**w, "s": round(w["s"] + pre, 3), "e": round(w["e"] + pre, 3)} for w in words]})
        voces.append((t + pre, wav[: int(vdur * SR)]))
        t += dur
    total = t
    n = int(total * SR)
    # voz
    V = np.zeros(n)
    for t0, w in voces:
        poner(V, w, t0)
    V = hp(V, 70)
    V = 0.85 * V + 0.15 * reverb(V, 1.2, 1.0, 9)
    # música con ducking bajo la voz
    L, R = musica(linea, total, ep.get("musica", {}))
    envv = lp(np.abs(V), 3, 1)
    envv = envv / (envv.max() + 1e-9)
    duck = 1 - 0.55 * np.clip(envv * 4, 0, 1)
    fx = efectos(linea, total)
    mL = V * 1.0 + L * duck * 0.55 + fx * 0.7
    mR = V * 1.0 + R * duck * 0.55 + fx * 0.7
    est = np.stack([mL, mR], -1)
    est /= (np.max(np.abs(est)) + 1e-9) / 0.9
    crudo = os.path.join(out, "_mezcla_cruda.wav")
    import wave
    with wave.open(crudo, "wb") as f:
        f.setnchannels(2); f.setsampwidth(2); f.setframerate(SR)
        f.writeframes((est * 32767).astype(np.int16).tobytes())
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", crudo, "-af", "loudnorm=I=-14:TP=-1.5:LRA=9",
                    "-ar", str(SR), os.path.join(out, "mezcla.wav")], check=True)
    os.remove(crudo)
    frames = int(np.ceil(total * FPS))
    json.dump({"fps": FPS, "total": round(total, 3), "frames": frames, "escenas": linea},
              open(os.path.join(out, "linea.json"), "w"), ensure_ascii=False, indent=1)
    print(f"{eid}: {total:.1f} s, {len(linea)} escenas, {frames} cuadros")
    for e in linea:
        print(f"  {e['i']:2d} acto {e['acto']} {e['tipo']:<10} {e['t0']:6.1f}s  +{e['dur']:.1f}")


if __name__ == "__main__":
    main(sys.argv[1])
