"""Plastilina · render de cuadros con Blender (Cycles, CPU). Lo llama engine/build_plastilina.py; también corre en paralelo en GitHub.

  python render.py <historia.json> <timing.json> <carpeta> --poses a-b|lista --ancho 720 --muestras 20 [--paso n]
Escribe p00001.jpg… (una por pose; POSES = 12 por segundo).
"""
import argparse, json, math, os, sys, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bpy
from mathutils import Vector
from base import *
from munecos import CARAS, POSES, crear
from escenarios import PROPS, SETS

PPS = 12


class Escena:
    def __init__(s, sc, st, t0, t1):
        bpy.ops.wm.read_factory_settings(use_empty=True); limpiar_materiales(); s.sc, s.st, s.t0, s.t1 = sc, st, t0, t1; s.an = []
        o = dict(sc.get("setOpc", {})); SETS[sc["set"]](o); s.an_set = o.get("_an", [])
        s.act = []
        for a in sc.get("actores", []):
            m = crear(a["p"], loc=(a.get("x", 0), a.get("y", 0)), rot=math.radians(a.get("rot", 0)), esc=a.get("esc", 1), **a.get("cambia", {})); m.raiz.location.z = a.get("z", 0); m.sentado = a.get("sentado", False); s.act.append((a, m))
        s.pr = []
        for p in sc.get("props", []):
            p = dict(p); p.setdefault("x", 0); p.setdefault("y", 0); v = vacio((p["x"], p["y"], p.get("z", 0)), None, tuple(math.radians(p.get(k, 0)) for k in ("rx", "ry", "rot"))); f = PROPS[p["k"]](v, p); s.pr.append((p, v, f, s.T(p, None)))
        s.cam = camara(); s.S = bpy.context.scene

    def T(s, e, nada=0.0):
        """{"s": oración, "at": 0–1} | {"r": segundos desde el inicio} -> tiempo absoluto"""
        if e is None or ("s" not in e and "r" not in e and "at" not in e):
            return nada
        if "r" in e:
            return s.t0 + e["r"]
        se = s.st["sents"][min(e.get("s", 0), len(s.st["sents"]) - 1)]; return se["start"] + e.get("at", 0) * (se["end"] - se["start"])

    def poner(s, t):
        r = t - s.t0; dur = s.t1 - s.t0; hervir(int(t * 6))
        for f in s.an_set:
            f(t, r)
        for j, (a, m) in enumerate(s.act):
            pose, cara, mira, gira, x, y, z, rot = POSES[a.get("pose", "reposo")], CARAS[a.get("cara", "neutral")], a.get("mira", [0, 0]), a.get("gira", 0), a.get("x", 0), a.get("y", 0), a.get("z", 0), a.get("rot", 0); manos = a.get("manos"); cam = None; hab = a.get("habla", False)
            for e in a.get("acc", []):
                ta = s.T(e, s.t0)
                if t < ta:
                    break
                d = e.get("dur", .35); q = (t - ta) / d; p = ease(q)
                if "pose" in e:
                    N = POSES[e["pose"]]; pose = tuple(tuple(lerp(u, w, p)) if isinstance(u, tuple) else lerp(u, w, p) for u, w in zip(pose, N))
                if "cara" in e:
                    cara = tuple(lerp(list(cara), list(CARAS[e["cara"]]), ease(q * 1.6)))
                mira = lerp(list(mira), e["mira"], p) if "mira" in e else mira; gira = lerp(gira, e["gira"], p) if "gira" in e else gira; rot = lerp(rot, e["rot"], p) if "rot" in e else rot; z = lerp(z, e["z"], p) if "z" in e else z
                manos = e.get("manos", manos); hab = e.get("habla", hab)
                if "x" in e or "y" in e:
                    dm = e.get("dur", 1.2); pm = min(1, max(0, (t - ta) / dm)); x, y = lerp(x, e.get("x", x), pm), lerp(y, e.get("y", y), pm); cam = t * 9 if pm < 1 and not e.get("desliza") else None
            if hab:
                o = abs(math.sin(t * 13 + j)) * .06 + .01; cara = (*cara[:5], max(cara[5], o))
            f = (t * .37 + j * .31) % 1; parp = 1.0 if f < .035 else 0.0
            m.raiz.location = (x, y, z); m.raiz.rotation_euler = (0, 0, math.radians(rot)); m.poner(pose, cara, mira, gira, manos, cam, t, 1.0, parp)
        for p, v, f, ta in s.pr:
            ini = ta if ta is not None else s.t0; rr = t - ini; k = 1.0 if ta is None or p.get("sinPop") else rebote(rr / .35); e = p.get("esc", 1); loc = [p["x"], p["y"], p.get("z", 0)]; R = [p.get("rx", 0), p.get("ry", 0), p.get("rot", 0)]
            for q in p.get("mov", []):
                tm = s.T(q, s.t0)
                if t >= tm:
                    u = (t - tm) / q.get("dur", 1); u = min(1, u) if q.get("lineal") else (ease(u) if not q.get("acelera") else min(1, u) ** 2); loc = lerp(loc, [q.get("x", loc[0]), q.get("y", loc[1]), q.get("z", loc[2])], u); R = lerp(R, [q.get("rx", R[0]), q.get("ry", R[1]), q.get("rot", R[2])], u); e = lerp(e, q.get("esc", e), u)
            if p.get("tiembla"):
                loc[0] += math.sin(t * 41) * p["tiembla"]; loc[2] += math.sin(t * 37) * p["tiembla"]
            vis = rr >= 0 and not (p.get("hasta") and t > s.T(p["hasta"])); v.location = loc if vis else (0, -60, -60); v.rotation_euler = tuple(math.radians(a) for a in R); v.scale = (max(.001, e * k),) * 3
            if f:
                f(t, rr)
        # cámara: [{"de": 0–1 de la escena, "pos", "mira", "lente", "corte": true, "f"}]
        C = s.sc.get("cam") or [{"de": 0, "pos": [0, -5, 1.5], "mira": [0, 0, 1.2], "lente": 50}]; u = r / dur; i = max(k for k, c in enumerate(C) if c["de"] <= max(0, u) or k == 0); a = C[i]; b = C[i + 1] if i + 1 < len(C) and not C[i + 1].get("corte") else None
        fin = b["de"] if b else (C[i + 1]["de"] if i + 1 < len(C) else 1.0); q = min(1, max(0, (u - a["de"]) / max(.001, fin - a["de"]))); G = lambda c, k, d: c.get(k, d)
        if b:
            p = ease(q); pos, mi, le, fs = lerp(a["pos"], b["pos"], p), lerp(a["mira"], b["mira"], p), lerp(G(a, "lente", 50), G(b, "lente", 50), p), lerp(G(a, "f", 1.6), G(b, "f", 1.6), p)
        else:  # plano final: acercamiento lento para que la cámara nunca esté quieta
            em = G(a, "empuja", .06); pos = lerp(a["pos"], a["mira"], em * q); mi, le, fs = a["mira"], G(a, "lente", 50), G(a, "f", 1.6)
        te = s.sc.get("tiembla")
        if te and t >= s.T(te) and t <= s.T(te) + te.get("dur", .6):
            h = te.get("g", .03) * (1 - (t - s.T(te)) / te.get("dur", .6)); pos = [pos[0] + math.sin(t * 61) * h, pos[1], pos[2] + math.cos(t * 53) * h]
        mirar(s.cam, pos, mi); s.cam.data.lens = le; s.cam.data.dof.focus_distance = (Vector(pos) - Vector(s.sc.get("foco", mi))).length; s.cam.data.dof.aperture_fstop = fs


def ajustes(S, ancho, muestras, hilos=0):
    S.render.engine = "CYCLES"; c = S.cycles; c.device = "CPU"; c.samples = muestras; c.use_denoising = True; c.denoiser = "OPENIMAGEDENOISE"; c.max_bounces = 3; c.diffuse_bounces = 2; c.glossy_bounces = 2; c.transparent_max_bounces = 4; c.use_adaptive_sampling = True; c.adaptive_threshold = .06; c.caustics_reflective = c.caustics_refractive = False; c.sample_clamp_indirect = 4
    S.render.resolution_x, S.render.resolution_y = ancho, ancho * 16 // 9; S.render.resolution_percentage = 100; S.render.use_persistent_data = True; S.view_settings.view_transform = "AgX"; S.view_settings.look = "AgX - Medium High Contrast"; S.view_settings.exposure = .25
    S.render.image_settings.file_format = "JPEG"; S.render.image_settings.quality = 96
    if hilos:
        S.render.threads_mode = "FIXED"; S.render.threads = hilos


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("historia"); ap.add_argument("timing"); ap.add_argument("carpeta"); ap.add_argument("--poses", default=""); ap.add_argument("--ancho", type=int, default=720); ap.add_argument("--muestras", type=int, default=20); a = ap.parse_args(sys.argv[1:])
    H = json.load(open(a.historia, encoding="utf-8")); tm = json.load(open(a.timing)); cuts = tm["cuts"]; total = tm["total"]; n = math.ceil(total * PPS); os.makedirs(a.carpeta, exist_ok=True)
    if "/" in a.poses:  # k/N: reparte el video entre N máquinas, por tramos seguidos
        k, N = map(int, a.poses.split("/")); lista = list(range(n * k // N, n * (k + 1) // N))
    elif "-" in a.poses:
        x, y = map(int, a.poses.split("-")); lista = list(range(x, min(y, n)))
    else:
        lista = [int(x) for x in a.poses.split(",")] if a.poses else list(range(n))
    act, E = None, None; t00 = time.time()
    for k in lista:
        t = k / PPS; i = max(j for j, c in enumerate(cuts) if c <= t + 1e-6 or j == 0)
        if i != act:
            E = Escena(H["scenes"][i], tm["scenes"][i], cuts[i], cuts[i + 1] if i + 1 < len(cuts) else total); act = i
        ajustes(E.S, a.ancho, H["scenes"][i].get("muestras", a.muestras)); E.poner(t); E.S.render.filepath = os.path.join(a.carpeta, f"p{k:05d}.jpg"); bpy.ops.render.render(write_still=True)
        print(f"[plastilina] pose {k} escena {i + 1} · {time.time() - t00:.0f} s", flush=True)


if __name__ == "__main__":
    main()
