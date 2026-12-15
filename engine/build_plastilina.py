#!/usr/bin/env python3
"""Documental de plastilina (Impulso Real, 15 dic 2026): 3D real en Blender, 12 poses por segundo, sin créditos.

  python3 engine/build_plastilina.py plastilina/<id>.json --preview      # hoja de revisión (2 poses por escena, baja resolución)
  python3 engine/build_plastilina.py plastilina/<id>.json voz            # 1) voz, tiempos y mezcla de audio
  python3 engine/build_plastilina.py plastilina/<id>.json cuadros 3/18   # 2) la parte 3 de 18 (GitHub corre las 18 a la vez)
  python3 engine/build_plastilina.py plastilina/<id>.json armar          # 3) subtítulos, textos, transiciones y MP4 1080×1920 a 30 fps
  python3 engine/build_plastilina.py plastilina/<id>.json                # en el publicador: baja el video ya renderizado del release "cola"

El render completo lo hace .github/workflows/plastilina.yml al subir plastilina/<id>.json. Guía: engine/plastilina/LEEME.md
"""
import glob, io, json, math, os, random, subprocess, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

ENGINE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(ENGINE); sys.path.insert(0, ENGINE)
W, H, FPS, PPS = 1080, 1920, 30, 12
NAR, BLA, NEG = (255, 107, 0), (255, 255, 255), (16, 16, 16)
_F = {}


def log(*a):
    print("[plastilina]", *a, flush=True)


def F(tam, n="ExtraBold"):
    k = (tam, n)
    if k not in _F:
        _F[k] = ImageFont.truetype(os.path.join(ENGINE, "fonts", f"Montserrat-{n}.ttf"), tam)
    return _F[k]


def blender():
    for p in (os.environ.get("BLENDER_PY"), "/opt/bl/bin/python", sys.executable):
        if p and subprocess.run([p, "-c", "import bpy"], capture_output=True).returncode == 0:
            return p
    sys.exit("Falta Blender para Python: python3 -m venv /opt/bl && /opt/bl/bin/pip install bpy==5.3.1")


def preparar_voz(h, path, out):
    import build_diorama as D
    raw, tm = D.voz(h, path, out); tm = D.eventos(h, tm); json.dump(tm, open(os.path.join(out, "timing.json"), "w"), ensure_ascii=False, indent=1)
    D.mezcla(h, out, raw, tm); log(f"duración {tm['total']:.1f} s · {len(h['scenes'])} escenas · voz {tm.get('motor')}")
    return tm


def ease(x):
    x = min(1, max(0, x)); return x * x * (3 - 2 * x)


def rebote(x):
    return 0 if x <= 0 else 1 if x >= 1 else 1 + 2.4 * (x - 1) ** 3 + 1.4 * (x - 1) ** 2


class Capa:
    """Todo lo que va encima del 3D: gancho, subtítulos palabra por palabra, textos animados, cifras que cuentan y etiqueta de recreación."""
    def __init__(s, h, tm):
        s.h, s.tm = h, tm; s.sub = []
        for i, (sc, st) in enumerate(zip(h["scenes"], tm["scenes"])):
            claves = {limpia(x) for x in sc.get("resalta", [])}
            for se in st["sents"]:
                ws = se["text"].split(); pe = [len(limpia(w)) + 1.6 + (2.5 if w[-1] in ",.…:;?!" else 0) for w in ws]; tot = sum(pe); t = se["start"]; pal = []
                for w, q in zip(ws, pe):
                    d = (se["end"] - se["start"]) * q / tot; pal.append((w, t, t + d, limpia(w) in claves)); t += d
                g = []
                for p in pal:
                    g.append(p)
                    if len(g) >= 4 or sum(len(x[0]) for x in g) > 17 or p[0][-1] in ",.…:;?!":
                        s.sub.append((g, i)); g = []
                if g:
                    s.sub.append((g, i))
        for k in range(len(s.sub)):
            s.sub[k] = (*s.sub[k], s.sub[k + 1][0][0][1] if k + 1 < len(s.sub) else tm["total"])

    def at(s, i, e, nada):
        if e is None:
            return nada
        if "r" in e:
            return s.tm["cuts"][i] + e["r"]
        se = s.tm["scenes"][i]["sents"]; se = se[min(e.get("s", 0), len(se) - 1)]; return se["start"] + e.get("at", 0) * (se["end"] - se["start"])

    def texto(s, im, t, cx, cy, tam, col=BLA, esc=1.0, rot=0, borde=None, caja=None, alfa=1.0, n="ExtraBold"):
        an = max(F(max(8, int(tam)), n).getlength(x) for x in t.split("\n") or [" "]); tam = tam * min(1, (900 if caja else 1000) / max(1, an))
        f = F(max(8, int(tam * esc)), n); ls = t.split("\n"); an = max(f.getlength(x) for x in ls); al = int(tam * esc * 1.12); pad = int(tam * esc * .3); w, hh = int(an + pad * 4), al * len(ls) + pad * 3
        c = Image.new("RGBA", (w, hh), (0, 0, 0, 0)); d = ImageDraw.Draw(c)
        if caja:
            d.rounded_rectangle([pad * .6, pad * .5, w - pad * .6, hh - pad * .5], int(tam * .16), fill=caja + (240,))
        for k, x in enumerate(ls):
            d.text((w / 2, pad * 1.4 + al * (k + .5)), x, font=f, fill=col + (255,), anchor="mm", stroke_width=0 if caja else max(2, int(tam * esc * (.07 if borde is None else borde))), stroke_fill=NEG + (255,))
        if rot:
            c = c.rotate(rot, Image.BICUBIC, expand=True)
        if alfa < 1:
            c.putalpha(c.getchannel("A").point(lambda v: int(v * alfa)))
        im.paste(c, (int(cx - c.width / 2), int(cy - c.height / 2)), c)

    def poner(s, im, t):
        cuts = s.tm["cuts"]; i = max(k for k, c in enumerate(cuts) if c <= t or k == 0); sc = s.h["scenes"][i]
        for o in sc.get("textos", []):
            t0 = s.at(i, o, cuts[i]); t1 = s.at(i, o.get("hasta"), 1e9); r = t - t0
            if r < 0 or t > t1 + .18:
                continue
            sal = 1 - ease((t - t1) / .18) if t > t1 else 1; tipo = o.get("tipo", "golpe"); tam = o.get("tam", 120); col = tuple(int(o["col"][k:k + 2], 16) for k in (1, 3, 5)) if o.get("col") else BLA; caja = NAR if o.get("caja") == "naranja" else NEG if o.get("caja") == "negro" else None; tx = o.get("t", ""); e, rot, y = 1.0, o.get("rot", 0), o.get("y", 420); al = sal
            if tipo == "golpe":
                e = 1 + .9 * (1 - ease(r / .16)); al *= ease(r / .1)
            elif tipo == "sube":
                y += 90 * (1 - rebote(r / .35)); al *= ease(r / .2)
            elif tipo == "maquina":
                tx = tx[:max(1, int(r * o.get("cps", 18)))] + ("▌" if int(t * 5) % 2 and len(tx) > r * o.get("cps", 18) else "")
            elif tipo == "cuenta":
                q = ease(r / o.get("dur", 1.1)); v = o["de"] + (o["a"] - o["de"]) * q; tx = o.get("pre", "") + f"{v:,.{o.get('dec', 0)}f}" + o.get("suf", ""); e = 1 + .12 * math.sin(math.pi * min(1, r / o.get("dur", 1.1)))
            s.texto(im, tx, o.get("x", 540), y, tam, col, e, rot, caja=caja, alfa=al)
            if o.get("l"):
                s.texto(im, o["l"], o.get("x", 540), y + tam * .85, int(tam * .36), BLA, 1, 0, alfa=al, n="SemiBold")
        if sc.get("recreacion"):
            s.texto(im, "Recreación artística", 232, 96, 27, (230, 225, 215), 1, 0, borde=.06, n="SemiBold", alfa=.85)
        if sc.get("sinsub"):
            return
        for g, j, fin in s.sub:
            if g[0][1] - .03 <= t < fin and j == i:
                if t > g[-1][2] + .5:
                    break
                tam = 68; f = F(tam); sp = f.getlength(" "); anchos = [f.getlength(w) for w, *_ in g]; tot = sum(anchos) + sp * (len(g) - 1); e = min(1, 960 / tot)
                if e < 1:
                    tam = int(tam * e); f = F(tam); sp = f.getlength(" "); anchos = [f.getlength(w) for w, *_ in g]; tot = sum(anchos) + sp * (len(g) - 1)
                x = 540 - tot / 2; y = sc.get("subY", 1395); d = ImageDraw.Draw(im)
                for (w, a, b, k), an in zip(g, anchos):
                    act = a - .02 <= t < b; dicho = t >= a - .02; yy = y - (10 * math.sin(math.pi * min(1, max(0, (t - a) / .22))) if act else 0)
                    if k and dicho:
                        d.rounded_rectangle([x - 13, yy - tam * .68, x + an + 13, yy + tam * .62], 14, fill=NAR)
                        d.text((x, yy), w, font=f, fill=NEG, anchor="lm")
                    else:
                        d.text((x, yy), w, font=f, fill=(255, 159, 67) if act else BLA if dicho else (205, 202, 196), anchor="lm", stroke_width=6, stroke_fill=NEG)
                    x += an + sp
                break


def limpia(w):
    return "".join(c for c in w.lower() if c.isalnum())


class Transicion:
    """latigo | zoom | plastilina | flash | fundido | corte (campo "trans" de la escena que entra)."""
    def __init__(s):
        r = random.Random(9); s.b = [(r.uniform(0, W), r.uniform(0, H), r.uniform(230, 420), r.uniform(0, .25)) for _ in range(34)]

    def desplaza(s, im, dx, des):
        a = np.roll(np.asarray(im), int(dx), axis=1); p = Image.fromarray(a)
        if des > 2:
            p = p.resize((max(8, int(W / des)), H // 2), Image.BOX).resize((W, H), Image.BILINEAR)
        return p

    def zoom(s, im, e, des=0):
        w, h = int(W / e), int(H / e); p = im.crop(((W - w) // 2, (H - h) // 2, (W + w) // 2, (H + h) // 2)).resize((W, H), Image.BILINEAR); return p.filter(ImageFilter.GaussianBlur(des)) if des > .5 else p

    def aplicar(s, tipo, A, B, q):
        """q de −1 (antes del corte) a 1 (después)."""
        im, u = (A, 1 + q) if q < 0 else (B, 1 - q); k = u * u
        if tipo == "latigo":
            return s.desplaza(im, (-1 if q < 0 else 1) * k * W * .55, 1 + k * 34)
        if tipo == "zoom":
            return s.zoom(im, 1 + k * (.55 if q < 0 else .3), k * 9)
        if tipo == "flash":
            return Image.blend(im, Image.new("RGB", im.size, (255, 238, 214)), k * .92)
        if tipo == "fundido":
            return Image.blend(im, Image.new("RGB", im.size, (6, 6, 8)), ease(u))
        if tipo == "plastilina":
            im = im.copy(); d = ImageDraw.Draw(im)
            for x, y, r, de in s.b:
                e = rebote(min(1, max(0, (u * 1.25 - de)))); R = r * e
                if R > 4:
                    d.ellipse([x - R, y - R, x + R, y + R], fill=(196, 74, 0)); d.ellipse([x - R * .97, y - R, x + R * .9, y + R * .9], fill=NAR); d.ellipse([x - R * .62, y - R * .72, x - R * .12, y - R * .4], fill=(255, 138, 52))
            return im
        return im


def vineta():
    y, x = np.mgrid[0:H, 0:W]; r = np.sqrt(((x - W / 2) / (W * .72)) ** 2 + ((y - H / 2) / (H * .66)) ** 2); return np.clip(1.05 - .42 * np.clip(r - .45, 0, 1) ** 1.4, 0, 1.05)[..., None].astype(np.float32)


def armar(h, tm, out, dcu, mp4, t_ini=0, t_fin=None, crf="20"):
    from gancho import capa as capa_gancho
    C, T = Capa(h, tm), Transicion(); V = vineta(); cuts = tm["cuts"]; rn = np.random.default_rng(3); GR = [rn.normal(0, 4.2, (H // 2, W // 2, 1)).astype(np.float32).repeat(2, 0).repeat(2, 1) for _ in range(6)]; cache = {}

    def pose(k):
        if k not in cache:
            if len(cache) > 6:
                cache.clear()
            p = os.path.join(dcu, f"p{k:05d}.jpg"); cache[k] = Image.open(p).convert("RGB").resize((W, H), Image.LANCZOS).filter(ImageFilter.UnsharpMask(1.6, 55, 2))
        return cache[k]
    np_ = math.ceil(tm["total"] * PPS); gan = capa_gancho(h, W, H, "impulso"); gd = h.get("gancho_dur", 2.0); ff = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-ss", str(t_ini), "-i", os.path.join(out, "mezcla.wav"), "-c:v", "libx264", "-preset", "medium", "-crf", crf, "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", mp4], stdin=subprocess.PIPE); n = int((t_fin or tm["total"]) * FPS)
    for f in range(int(t_ini * FPS), n):
        t = f / FPS; k = min(np_ - 1, int(t * PPS + 1e-6)); im = pose(k); D = .2
        for j in range(1, len(cuts)):
            tp = h["scenes"][j].get("trans", "latigo"); q = (t - cuts[j]) / D
            if tp != "corte" and -1 < q < 1:
                a = min(np_ - 1, math.ceil(cuts[j] * PPS) - 1); im = T.aplicar(tp, pose(a) if q < 0 else None, pose(max(k, a + 1)) if q >= 0 else None, q)
        a = np.asarray(im, np.float32) * V + GR[f // 3 % 6]; im = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)); C.poner(im, t)
        if gan is not None and t < gd:
            g = gan; e = rebote((t + .12) / .2) if t < .1 else 1
            if t > gd - .3:
                g = gan.copy(); g.putalpha(g.getchannel("A").point(lambda v: int(v * (gd - t) / .3)))
            im.paste(g, (0, 0), g)
        if f == int(t_ini * FPS):
            im.save(os.path.join(out, "portada.jpg"), quality=93)
        ff.stdin.write(im.tobytes())
        if f % 300 == 0:
            log(f"cuadro {f}/{n}")
    ff.stdin.close(); ff.wait()


def revision(h, tm, out, jp):
    """Dos momentos por escena, con sus textos encima."""
    cuts = tm["cuts"] + [tm["total"]]; ps = []
    for i in range(len(h["scenes"])):
        for f in (.3, .82):
            ps.append(int((cuts[i] + f * (cuts[i + 1] - cuts[i])) * PPS))
    d = os.path.join(out, "previa"); [os.remove(x) for x in glob.glob(d + "/*.jpg")]
    subprocess.run([blender(), os.path.join(ENGINE, "plastilina", "render.py"), jp, os.path.join(out, "timing.json"), d, "--poses", ",".join(map(str, ps)), "--ancho", "360", "--muestras", "10"], check=True, stdout=subprocess.DEVNULL)
    C = Capa(h, tm); V = vineta(); n = len(ps); cols = 8; fi = (n + cols - 1) // cols; hoja = Image.new("RGB", (cols * 248, fi * 440), (20, 20, 20))
    for k, p in enumerate(ps):
        im = Image.open(os.path.join(d, f"p{p:05d}.jpg")).convert("RGB").resize((W, H), Image.LANCZOS); im = Image.fromarray(np.clip(np.asarray(im, np.float32) * V, 0, 255).astype(np.uint8)); C.poner(im, p / PPS); hoja.paste(im.resize((240, 427)), (k % cols * 248 + 4, k // cols * 440 + 6))
    hoja.save(os.path.join(out, "revision.png")); log("hoja:", os.path.join(out, "revision.png"))


def main():
    jp = os.path.abspath(sys.argv[1]); h = json.load(open(jp, encoding="utf-8")); out = os.path.join(ROOT, "salida", h["id"]); os.makedirs(out, exist_ok=True); mp4 = os.path.join(out, h["id"] + ".mp4"); m = sys.argv[2] if len(sys.argv) > 2 else ""; tj = os.path.join(out, "timing.json"); dcu = os.path.join(out, "cuadros")
    if m == "--preview":
        revision(h, preparar_voz(h, jp, out), out, jp)
    elif m == "voz":
        preparar_voz(h, jp, out)
    elif m == "cuadros":
        subprocess.run([blender(), os.path.join(ENGINE, "plastilina", "render.py"), jp, tj, dcu, "--poses", sys.argv[3], "--ancho", str(h.get("ancho", 720)), "--muestras", str(h.get("muestras", 20))], check=True)
    elif m == "armar":
        tm = json.load(open(tj)); falta = [k for k in range(math.ceil(tm["total"] * PPS)) if not os.path.exists(os.path.join(dcu, f"p{k:05d}.jpg"))]
        if falta:
            sys.exit(f"Faltan {len(falta)} poses: {falta[:10]}…")
        armar(h, tm, out, dcu, mp4)
    elif not os.path.exists(mp4):
        r = subprocess.run(["gh", "release", "download", "cola", "-p", h["id"] + ".mp4", "-O", mp4, "--clobber"], cwd=ROOT, capture_output=True, text=True)
        if r.returncode:
            sys.exit("El video de plastilina todavía no está en el release (lo genera plastilina.yml): " + r.stderr[-300:])
    open(os.path.join(out, "post.txt"), "w", encoding="utf-8").write((h.get("post", "") + "\n\n" + " ".join(h.get("hashtags", []))).strip() + "\n")


if __name__ == "__main__":
    main()
