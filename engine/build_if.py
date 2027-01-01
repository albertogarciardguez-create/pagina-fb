#!/usr/bin/env python3
"""Impulso Fronterizo 2.0 — plantillas editoriales (23 dic 2026). Una imagen 1080×1350 por JSON; $0.
Motor propio de la página (no toca engine/build_visual.py, que también usa Impulso Real).

  python3 engine/build_if.py visual/<id>.json        # salida/<id>/<id>.jpg (+ copia en docs/tarjetas/) + post.txt

JSON:
  {"id": "AAAA-MM-DD-if-<HHMM>-<tema>", "plantilla": "ultima|general|economia|servicio|comunidad|historia",
   "seccion": "ECONOMÍA Y NEGOCIOS", "lugar": "MÉXICO",          # línea naranja: SECCIÓN | LUGAR
   "titulo": "Texto con hasta 3 <em>palabras</em> en naranja",  # breve: 6–12 palabras
   "bajada": "una línea de contexto (opcional)",
   "foto": {"archivo": "visual/fotos/x.jpg", "credito": "Foto: Autor / Wikimedia Commons (CC BY 4.0)", "foco": [0.5, 0.4],
            "anio": "1965"},                                   # foto con licencia revisada (protagonista, 55–70 %)
   "arte": {"k": "luna|papel_picado|barras|linea|mapa|puente", ...},  # linea: puntos [{a,t,hl}]; mapa: rio [[x,y]], puntos [{t,sub,x,y,hl,lado}], flecha, chip; puente: izq, der             # sin foto: ilustración dibujada en código (etiqueta ILUSTRACIÓN)
       # barras: {"titulo": "...", "items": [{"t": "Total", "v": 2.8}], "unidad": " %", "nota": "..."}
   "indicadores": [{"t": "Dólar (FIX)", "v": "$18.10", "nota": "↑ 3 cts", "color": "verde|rojo"}],  # servicio (2–5)
   "actualizado": "23 dic 2026 · 11:30 a. m.",                 # ultima y servicio (obligatorio ahí)
   "fuente": "Fuente: INEGI",                                  # obligatoria salvo comunidad sin datos
   "post": "...", "hashtags": ["#ImpulsoFronterizo", ...], "sources": ["https://..."], "puntaje": {...}}

Plantillas (manual: agentes/VISUAL-IMPULSO-FRONTERIZO.md): ultima (etiqueta roja ÚLTIMA HORA, lugar y hora) ·
general · economia (foto o gráfica sencilla) · servicio (indicadores con fecha y hora) · comunidad (pregunta) ·
historia (foto histórica con año y fuente) · clima (07:00: cielo noche|amanecer|dia|nublado, ciudad, temperatura gigante,
máx/mín, tarjetas de alerta, calidad del aire con barra de color e ICA, y pronóstico por hora con íconos dibujados;
esquema en el ejemplo visual/ejemplo-if-clima.json). Paleta 2.0: #0C1119 #1C3854 #FF781D #F5F7FA #DC2626 #22C55E.
Montserrat ExtraBold/SemiBold para titulares y encabezados; Inter para textos secundarios.
"""
import json, math, os, random, re, shutil, sys
from PIL import Image, ImageDraw, ImageFilter, ImageFont

ENGINE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(ENGINE)
W, H, M = 1080, 1350, 64
NEG, AZUL, NAR, BLA, ROJO, VERDE, GRI = "#0C1119", "#1C3854", "#FF781D", "#F5F7FA", "#DC2626", "#22C55E", "#AEB8C6"
FT = {"xb": "Montserrat-ExtraBold.ttf", "b": "Montserrat-SemiBold.ttf", "r": "Montserrat-Regular.ttf", "i": "Inter-Regular.otf", "is": "Inter-SemiBold.otf"}
MEDIA = {"ultima": 860, "general": 860, "economia": 800, "comunidad": 820, "historia": 880, "servicio": 0, "clima": 0}


def F(k, s):
    p = os.path.join(ENGINE, "fonts", FT[k])
    if not os.path.exists(p):
        p = os.path.join(ENGINE, "fonts", "Montserrat-Regular.ttf")
    return ImageFont.truetype(p, int(s))


def toks(txt):
    out = []
    for parte in re.split(r"(<em>.*?</em>)", txt):
        em = parte.startswith("<em>")
        out += [(w, em) for w in re.sub(r"</?em>", "", parte).split()]
    return out


def lineas(d, tk, f, ancho):
    ls, cur = [], []
    for w in tk:
        if cur and d.textlength(" ".join(x for x, _ in cur + [w]), font=f) > ancho:
            ls.append(cur); cur = [w]
        else:
            cur.append(w)
    return ls + ([cur] if cur else [])


def titular(d, txt, x, y, ancho, alto, maxs=84, mins=44, inter=1.1):
    tk = toks(txt)
    if sum(1 for _, e in tk if e) > 3:
        sys.exit("Regla 2.0: máximo 3 palabras en naranja en el titular.")
    for s in range(maxs, mins - 1, -2):
        f = F("xb", s); ls = lineas(d, tk, f, ancho)
        if len(ls) * s * inter <= alto:
            break
    for l in ls:
        xx = x
        for w, em in l:
            if re.fullmatch(r"[?!.,:;)»]+", w) and xx > x:  # puntuación pegada a la palabra anterior
                xx -= d.textlength(" ", font=f)
            d.text((xx, y), w, font=f, fill=NAR if em else BLA); xx += d.textlength(w + " ", font=f)
        y += s * inter
    return y


def parrafo(d, txt, x, y, ancho, f, color, inter=1.32, maxl=2):
    for l in lineas(d, [(w, False) for w in txt.split()], f, ancho)[:maxl]:
        d.text((x, y), " ".join(w for w, _ in l), font=f, fill=color); y += f.size * inter
    return y


def cubrir(img, w, h, foco=(.5, .45)):
    r = max(w / img.width, h / img.height); img = img.resize((round(img.width * r), round(img.height * r)), Image.LANCZOS)
    x = int((img.width - w) * foco[0]); y = int((img.height - h) * foco[1])
    return img.crop((x, y, x + w, y + h))


def degradado(im, y0, y1, color=(12, 17, 25), curva=1.6):
    g = Image.new("L", (1, 256))
    for i in range(256):
        g.putpixel((0, i), int(255 * min(1, (i / 255) ** curva * 1.1)))
    g = g.resize((W, max(1, y1 - y0))); im.paste(Image.new("RGB", (W, y1 - y0), color), (0, y0), g)


# ---------- ilustraciones dibujadas en código (sin fotos ni IA) ----------
def arte_luna(w, h, o):
    rnd = random.Random(7); im = Image.new("RGB", (w, h)); d = ImageDraw.Draw(im)
    top, mid, low = (14, 20, 44), (52, 44, 86), (196, 112, 92)
    for y in range(h):
        t = y / h
        c = [int(top[k] + (mid[k] - top[k]) * min(1, t / .62)) if t < .62 else int(mid[k] + (low[k] - mid[k]) * ((t - .62) / .38)) for k in range(3)]
        d.line([(0, y), (w, y)], fill=tuple(c))
    for _ in range(140):
        x, y = rnd.random() * w, rnd.random() * h * .55; r = rnd.choice([1, 1, 1.5, 2])
        d.ellipse([x - r, y - r, x + r, y + r], fill=(255, 255, 255, ) if r > 1.4 else (200, 205, 230))
    cx, cy, R = int(w * .66), int(h * .30), int(o.get("r", 120))
    glow = Image.new("L", (w, h)); ImageDraw.Draw(glow).ellipse([cx - R * 2.6, cy - R * 2.6, cx + R * 2.6, cy + R * 2.6], fill=110)
    im.paste(Image.new("RGB", (w, h), (255, 236, 205)), (0, 0), glow.filter(ImageFilter.GaussianBlur(R * 1.1)))
    luna = Image.new("RGB", (2 * R, 2 * R), (246, 236, 214)); ld = ImageDraw.Draw(luna)
    for _ in range(26):
        x, y, r = rnd.uniform(.15, .85) * 2 * R, rnd.uniform(.15, .85) * 2 * R, rnd.uniform(.08, .26) * R
        ld.ellipse([x - r, y - r * .8, x + r, y + r * .8], fill=(206, 194, 176))
    luna = luna.filter(ImageFilter.GaussianBlur(R * .07))
    for _ in range(40):
        x, y, r = rnd.uniform(.1, .9) * 2 * R, rnd.uniform(.1, .9) * 2 * R, rnd.uniform(.01, .04) * R
        ImageDraw.Draw(luna).ellipse([x - r, y - r, x + r, y + r], outline=(225, 214, 196))
    sombra = Image.new("L", (2 * R, 2 * R), 0); sd = ImageDraw.Draw(sombra)
    for k in range(R):
        sd.ellipse([k * .35, k * .35, 2 * R - k * .35, 2 * R - k * .35], fill=int(255 - 70 * (1 - k / R) ** 3))
    masc = Image.new("L", (2 * R, 2 * R), 0); ImageDraw.Draw(masc).ellipse([0, 0, 2 * R - 1, 2 * R - 1], fill=255)
    from PIL import ImageChops
    im.paste(luna, (cx - R, cy - R), ImageChops.multiply(masc, sombra))
    for capa, (col, base, amp, sem) in enumerate([((70, 46, 66), .70, .16, 3), ((36, 26, 44), .80, .12, 11), ((16, 14, 24), .90, .06, 5)]):
        r2 = random.Random(sem); pts = [(0, h)]; y0 = h * base
        fases = [r2.uniform(0, 6) for _ in range(4)]
        for x in range(0, w + 20, 20):
            yy = y0 - amp * h * (.55 * math.sin(x / w * 2.2 + fases[0]) + .3 * math.sin(x / w * 5.1 + fases[1]) + .15 * math.sin(x / w * 11 + fases[2])) - (amp * h * .9 if capa == 0 and .25 < x / w < .6 else 0) * math.sin((x / w - .25) / .35 * math.pi)
            pts.append((x, yy))
        pts.append((w, h)); d.polygon(pts, fill=col)
    for _ in range(260):  # luces de ciudad al pie
        x, y = rnd.random() * w, h * rnd.uniform(.93, .995)
        d.point((x, y), fill=rnd.choice([(255, 196, 110), (255, 230, 170), (255, 160, 90)]))
    return im


def arte_papel_picado(w, h, o):
    rnd = random.Random(3); im = Image.new("RGB", (w, h), (20, 30, 52)); d = ImageDraw.Draw(im, "RGBA")
    bok = Image.new("RGB", (w, h), (20, 30, 52)); bd = ImageDraw.Draw(bok)
    for _ in range(70):
        x, y, r = rnd.random() * w, rnd.uniform(.35, 1) * h, rnd.uniform(14, 46)
        bd.ellipse([x - r, y - r, x + r, y + r], fill=rnd.choice([(255, 170, 80), (255, 120, 40), (255, 214, 140), (220, 60, 60)]))
    im = Image.blend(im, bok.filter(ImageFilter.GaussianBlur(22)), .55); d = ImageDraw.Draw(im, "RGBA")
    cols = [(255, 120, 29), (220, 38, 38), (34, 197, 94), (245, 247, 250), (236, 72, 153), (250, 204, 21), (59, 130, 246)]
    for fila, (y0, n, fw) in enumerate([(30, 7, 150), (300, 6, 175)]):
        d.line([(0, y0), (w, y0 + 18)], fill=(240, 240, 240), width=3)
        for k in range(n):
            x0 = k * (w / n) + 8 + (fila * 40) % 60; yb = y0 + 18 * x0 / w; c = cols[(k + fila * 3) % len(cols)]
            fh = int(fw * 1.25); band = Image.new("RGBA", (fw, fh), c + (240,)); bdw = ImageDraw.Draw(band)
            for j in range(0, fw, 20):  # orilla de flecos
                bdw.polygon([(j, fh), (j + 10, fh - 16), (j + 20, fh)], fill=(0, 0, 0, 0))
            cx, cy = fw / 2, fh * .45
            for a in range(8):  # flor recortada
                ang = a / 8 * math.tau; px, py = cx + math.cos(ang) * fw * .2, cy + math.sin(ang) * fw * .2
                bdw.ellipse([px - 11, py - 11, px + 11, py + 11], fill=(0, 0, 0, 0))
            bdw.ellipse([cx - 14, cy - 14, cx + 14, cy + 14], fill=(0, 0, 0, 0))
            for j in range(3):
                yy = fh * .14 + j * 8; bdw.line([(14, yy + 4), (fw - 14, yy + 4)], fill=(0, 0, 0, 0), width=3)
            for j in range(6):
                bdw.polygon([(16 + j * (fw - 32) / 6, fh * .78), (16 + (j + .5) * (fw - 32) / 6, fh * .72), (16 + (j + 1) * (fw - 32) / 6, fh * .78), (16 + (j + .5) * (fw - 32) / 6, fh * .84)], fill=(0, 0, 0, 0))
            band = band.rotate(rnd.uniform(-5, 5), resample=Image.BICUBIC, expand=True)
            im.paste(band, (int(x0), int(yb)), band)
    return im


def arte_barras(w, h, o):
    im = Image.new("RGB", (w, h), AZUL); d = ImageDraw.Draw(im, "RGBA")
    for x in range(-h, w, 34):
        d.line([(x, 0), (x + h, h)], fill=(255, 255, 255, 10), width=2)
    d.text((M, 150), o.get("titulo", ""), font=F("b", 34), fill=BLA)
    items = o["items"]; vmax = max(abs(i["v"]) for i in items) * 1.15; y = 250; bw = w - 2 * M - 300
    for it in items:
        d.text((M, y + 34), it["t"], font=F("is", 32), fill=BLA, anchor="lm")
        x0 = M + 260; L = bw * abs(it["v"]) / vmax
        d.rounded_rectangle([x0, y + 8, x0 + bw, y + 60], 12, fill=(255, 255, 255, 22))
        d.rounded_rectangle([x0, y + 8, x0 + L, y + 60], 12, fill=NAR if it.get("hl") else "#F5F7FACC")
        d.text((x0 + L + 18, y + 34), (f'{it["v"]:,}' if isinstance(it["v"], int) else f'{it["v"]:.1f}') + o.get("unidad", " %"), font=F("xb", 40), fill=BLA, anchor="lm")
        y += 108
    if o.get("nota"):
        parrafo(d, o["nota"], M, y + 16, w - 2 * M, F("i", 26), "#C9D3E0", maxl=2)
    return im


def _cielo(w, h, top, low, sem=5, estrellas=120):
    rnd = random.Random(sem); im = Image.new("RGB", (w, h)); d = ImageDraw.Draw(im, "RGBA")
    for y in range(h):
        t = y / h; d.line([(0, y), (w, y)], fill=tuple(int(top[k] + (low[k] - top[k]) * t) for k in range(3)))
    for _ in range(estrellas):
        x, y = rnd.random() * w, rnd.random() * h * .5; r = rnd.choice([1, 1, 1.6])
        d.ellipse([x - r, y - r, x + r, y + r], fill=(230, 235, 250, 220))
    return im, d, rnd


def arte_linea(w, h, o):
    """Línea de tiempo: {"titulo", "puntos": [{"a": "JUL 2026", "t": "texto corto", "hl": true}], "nota"}."""
    im = Image.new("RGB", (w, h), AZUL); d = ImageDraw.Draw(im, "RGBA")
    for x in range(-h, w, 34):
        d.line([(x, 0), (x + h, h)], fill=(255, 255, 255, 10), width=2)
    d.text((M, 150), o.get("titulo", ""), font=F("b", 34), fill=BLA)
    pts = o["puntos"]; n = len(pts); y = 330; cw = (w - 2 * M) / n; x0, x1 = M + cw / 2, w - M - cw / 2
    d.line([(x0, y), (x1, y)], fill=(255, 255, 255, 90), width=6)
    paso = (x1 - x0) / max(1, n - 1)
    for i, p in enumerate(pts):
        x = x0 + i * paso; c = NAR if p.get("hl") else BLA
        d.ellipse([x - 22, y - 22, x + 22, y + 22], fill=c); d.ellipse([x - 9, y - 9, x + 9, y + 9], fill=AZUL)
        d.text((x, y - 56), p["a"], font=F("xb", 34), fill=c, anchor="ms")
        f = F("is", 30); ancho = cw - 26
        for j, l in enumerate(lineas(d, [(q, False) for q in p["t"].split()], f, ancho)[:5]):
            d.text((x, y + 70 + j * 40), " ".join(q for q, _ in l), font=f, fill=BLA, anchor="ma")
    if o.get("nota"):
        parrafo(d, o["nota"], M, h - 300, w - 2 * M, F("i", 26), "#C9D3E0", maxl=2)
    return im


def arte_mapa(w, h, o):
    """Mapa esquemático del río: {"puntos": [{"t", "sub", "x", "y", "hl"}], "rio": [[x,y],...] (0–1), "chip": "1846"}."""
    im, d, rnd = _cielo(w, h, (24, 38, 58), (58, 64, 70), sem=9, estrellas=0)
    for _ in range(900):  # textura de terreno
        x, y = rnd.random() * w, rnd.random() * h; d.point((x, y), fill=(255, 255, 255, 18))
    for k in range(0, w, 90):
        d.line([(k, 0), (k, h)], fill=(255, 255, 255, 10)); 
    for k in range(0, h, 90):
        d.line([(0, k), (w, k)], fill=(255, 255, 255, 10))
    rio = [(px * w, py * h) for px, py in o["rio"]]
    d.line(rio, fill=(60, 150, 220, 120), width=26, joint="curve"); d.line(rio, fill=(110, 190, 245), width=10, joint="curve")
    if o.get("rio_t"):
        d.text((rio[1][0] + 30, rio[1][1]), o["rio_t"], font=F("is", 26), fill=(150, 205, 245), anchor="lm")
    for p in o["puntos"]:
        x, y = p["x"] * w, p["y"] * h; c = NAR if p.get("hl") else BLA
        if p.get("hl"):
            d.ellipse([x - 46, y - 46, x + 46, y + 46], fill=(255, 120, 29, 60))
        d.ellipse([x - 16, y - 16, x + 16, y + 16], fill=c, outline=NEG, width=4)
        lado = p.get("lado", "r"); ax = x + 34 if lado == "r" else x - 34; an = "l" if lado == "r" else "r"
        d.text((ax, y - 4), p["t"], font=F("xb", 36), fill=c, anchor=an + "s")
        if p.get("sub"):
            d.text((ax, y + 6), p["sub"], font=F("is", 24), fill=GRI, anchor=an + "t")
    if o.get("flecha"):
        (ax, ay), (bx, by) = [(q[0] * w, q[1] * h) for q in o["flecha"]]
        for k in range(0, 100, 8):
            t0, t1 = k / 100, (k + 4) / 100
            d.line([(ax + (bx - ax) * t0, ay + (by - ay) * t0), (ax + (bx - ax) * t1, ay + (by - ay) * t1)], fill=NAR, width=6)
        ang = math.atan2(by - ay, bx - ax)
        d.polygon([(bx, by), (bx - 30 * math.cos(ang - .45), by - 30 * math.sin(ang - .45)), (bx - 30 * math.cos(ang + .45), by - 30 * math.sin(ang + .45))], fill=NAR)
    if o.get("chip"):
        f = F("xb", 40); t = o["chip"]; tw = d.textlength(t, font=f)
        d.rounded_rectangle([M, 130, M + tw + 44, 196], 14, fill=NAR); d.text((M + 22, 163), t, font=f, fill=NEG, anchor="lm")
    d.text((w - M, 163), "N ↑", font=F("b", 30), fill=GRI, anchor="rm")
    return im


def arte_puente(w, h, o):
    """Dos ciudades y un puente de noche: {"izq": "JUÁREZ", "der": "EL PASO"}."""
    im, d, rnd = _cielo(w, h, (12, 18, 40), (64, 48, 78), sem=4, estrellas=160)
    for capa, (col, base, amp, sem) in enumerate([((44, 36, 66), .52, .10, 2), ((28, 24, 44), .60, .06, 8)]):
        r2 = random.Random(sem); f0 = r2.uniform(0, 6); pts = [(0, h)]
        for x in range(0, w + 20, 20):
            pts.append((x, h * base - amp * h * (.6 * math.sin(x / w * 3 + f0) + .4 * math.sin(x / w * 7 + f0 * 2))))
        pts.append((w, h)); d.polygon(pts, fill=col)
    yb = h * .70
    for lado in (0, 1):  # edificios con ventanas encendidas
        xs = range(0, int(w * .42), 46) if lado == 0 else range(int(w * .58), w, 46)
        for x in xs:
            bh = rnd.uniform(.05, .17) * h; d.rectangle([x, yb - bh, x + 40, yb], fill=(20, 18, 32))
            for wy in range(int(yb - bh) + 10, int(yb) - 8, 16):
                for wx in (x + 8, x + 24):
                    if rnd.random() < .55:
                        d.rectangle([wx, wy, wx + 7, wy + 7], fill=rnd.choice([(255, 196, 110), (255, 226, 160), (255, 150, 70)]))
    d.rectangle([0, yb, w, h], fill=(16, 22, 36))
    for y in range(int(yb + 40), int(h), 14):  # reflejos del río
        for _ in range(4):
            x = rnd.random() * w; d.line([(x, y), (x + rnd.uniform(20, 70), y)], fill=(255, 190, 110, 60), width=2)
    d.rectangle([0, yb + 20, w, yb + 34], fill=(70, 130, 190, 90))
    x0, x1, yt = w * .18, w * .82, yb - 40  # puente
    d.rectangle([x0, yt, x1, yt + 16], fill=(210, 214, 224))
    for k in range(8):
        x = x0 + (x1 - x0) * (k + .5) / 8; d.rectangle([x - 6, yt + 16, x + 6, yb + 30], fill=(170, 176, 190))
    for k in range(14):
        x = x0 + (x1 - x0) * k / 13; d.ellipse([x - 5, yt - 14, x + 5, yt - 4], fill=(255, 214, 140))
        g = Image.new("L", (w, h)); ImageDraw.Draw(g).ellipse([x - 28, yt - 36, x + 28, yt + 18], fill=70)
    f = F("xb", 40)
    if o.get("izq"):
        d.text((M, yb + 70), o["izq"], font=f, fill=BLA)
    if o.get("der"):
        d.text((w - M, yb + 70), o["der"], font=f, fill=BLA, anchor="ra")
    return im


ARTE = {"luna": arte_luna, "papel_picado": arte_papel_picado, "barras": arte_barras, "linea": arte_linea, "mapa": arte_mapa, "puente": arte_puente}


def media(h, alto):
    if h.get("foto"):
        f = h["foto"]; src = Image.open(os.path.join(ROOT, f["archivo"])).convert("RGB")
        if h.get("plantilla") == "historia" and f.get("bn", True):
            src = src.convert("L").convert("RGB")
        return cubrir(src, W, alto, tuple(f.get("foco", (.5, .45)))), f.get("credito", "")
    if h.get("arte"):
        return ARTE[h["arte"]["k"]](W, alto, h["arte"]), "ILUSTRACIÓN"
    return None, ""


def sello_marca(d, y=M - 8):
    f = F("xb", 24); t = "IMPULSO FRONTERIZO"; tw = d.textlength(t, font=f)
    d.rounded_rectangle([M - 4, y, M + tw + 62, y + 52], 26, fill=(12, 17, 25, 200))
    d.ellipse([M + 14, y + 16, M + 34, y + 36], fill=NAR); d.text((M + 46, y + 26), t, font=f, fill=BLA, anchor="lm")


def credito(d, t, y=M - 2):
    if not t:
        return
    f = F("is", 18); w = d.textlength(t.upper(), font=f)
    d.rounded_rectangle([W - M - w - 28, y, W - M, y + 38], 10, fill=(12, 17, 25, 200))
    d.text((W - M - 14, y + 19), t.upper(), font=f, fill=GRI, anchor="rm")


def pie(d, h):
    y = H - 96; d.line([(M, y), (W - M, y)], fill="#273041", width=2)
    f = F("xb", 24); t = "IMPULSO FRONTERIZO"; tw = d.textlength(t, font=f)
    d.ellipse([W - M - tw - 34, y + 38, W - M - tw - 14, y + 58], fill=NAR); d.text((W - M, y + 48), t, font=f, fill=BLA, anchor="rm")
    izq = " · ".join(x for x in [h.get("fuente"), h.get("actualizado") and "Act. " + h["actualizado"]] if x)
    if izq:
        parrafo(d, izq, M, y + 34, W - 2 * M - tw - 70, F("i", 21), GRI, maxl=1)


# ---------- plantilla clima (07:00 El Clima de Hoy; pedido de Alberto, 25 dic 2026) ----------
CIELOS = {"noche": ((8, 10, 28), (38, 40, 84)), "amanecer": ((22, 32, 74), (168, 96, 92)),
          "dia": ((30, 96, 170), (120, 176, 226)), "nublado": ((58, 68, 86), (118, 128, 146))}


def icono(im, k, x, y, r=26):
    """Íconos del clima dibujados en código: sol, luna, nube, sol_nube, luna_nube, lluvia, nieve, viento."""
    S = 4 * r; L = Image.new("RGBA", (S, S), (0, 0, 0, 0)); d = ImageDraw.Draw(L); x0, y0 = x, y; x = y = S / 2

    def nube(cx, cy, s=1, col=(236, 240, 248, 255)):
        for dx, dy, rr in ((-.55, .15, .55), (0, -.2, .75), (.6, .15, .55)):
            d.ellipse([cx + dx * r * s - rr * r * s, cy + dy * r * s - rr * r * s, cx + dx * r * s + rr * r * s, cy + dy * r * s + rr * r * s], fill=col)
        d.rounded_rectangle([cx - 1.1 * r * s, cy, cx + 1.1 * r * s, cy + .7 * r * s], int(.35 * r * s), fill=col)
    if k in ("sol", "sol_nube"):
        cx, cy = (x - r * .35, y - r * .3) if k == "sol_nube" else (x, y)
        for a in range(0, 360, 45):
            t = math.radians(a); d.line([(cx + math.cos(t) * r * .78, cy + math.sin(t) * r * .78), (cx + math.cos(t) * r * 1.05, cy + math.sin(t) * r * 1.05)], fill=(255, 205, 60, 255), width=5)
        d.ellipse([cx - r * .55, cy - r * .55, cx + r * .55, cy + r * .55], fill=(255, 214, 70, 255))
    if k in ("luna", "luna_nube"):
        cx, cy = (x - r * .35, y - r * .3) if k == "luna_nube" else (x, y)
        d.ellipse([cx - r * .7, cy - r * .7, cx + r * .7, cy + r * .7], fill=(244, 246, 252, 255))
        d.ellipse([cx - r * .15, cy - r * .95, cx + r * 1.05, cy + r * .3], fill=(0, 0, 0, 0))  # recorte: media luna
        for sx, sy, ss in ((.75, -.55, .16), (1.0, .05, .11)):  # estrellitas
            d.ellipse([cx + sx * r - ss * r, cy + sy * r - ss * r, cx + sx * r + ss * r, cy + sy * r + ss * r], fill=(244, 246, 252, 255))
    if k in ("nube", "sol_nube", "luna_nube", "lluvia", "nieve"):
        nube(x + (r * .2 if k in ("sol_nube", "luna_nube") else 0), y + (r * .15 if k != "nube" else 0), .8)
    if k == "lluvia":
        for i in (-1, 0, 1):
            d.line([(x + i * r * .55, y + r * .85), (x + i * r * .55 - 6, y + r * 1.25)], fill=(120, 190, 250, 255), width=5)
    if k == "nieve":
        for i in (-1, 0, 1):
            d.ellipse([x + i * r * .55 - 5, y + r * .9, x + i * r * .55 + 5, y + r * 1.1], fill=(245, 247, 250, 255))
    if k == "viento":
        for i, l in enumerate((1.1, .8, 1.0)):
            yy = y - r * .45 + i * r * .45; d.line([(x - r, yy), (x - r + 2 * r * l, yy)], fill=(220, 228, 240, 255), width=5)
    im.paste(L, (int(x0 - S / 2), int(y0 - S / 2)), L)


def tarjeta(d, x, y, w, h):
    d.rounded_rectangle([x, y, x + w, y + h], 30, fill=(255, 255, 255, 26), outline=(255, 255, 255, 34), width=2)


def construir_clima(h):
    c = h["clima"]; top, low = CIELOS.get(c.get("cielo", "noche"), CIELOS["noche"])
    im, d, rnd = _cielo(W, H, top, low, sem=11, estrellas=0)
    d = ImageDraw.Draw(im, "RGBA")
    n = {"noche": 260, "amanecer": 70}.get(c.get("cielo", "noche"), 0)
    while n > 0:  # estrellas fuera de la columna de texto
        x, y = rnd.random() * W, rnd.random() * 660
        if 230 < x < 850 and y > 130:
            continue
        r = rnd.choice([1, 1, 1.6, 2.2]); d.ellipse([x - r, y - r, x + r, y + r], fill=(230, 235, 250, 220)); n -= 1
    if c.get("cielo", "noche") == "noche":  # luna llena con cráteres suaves
        mx, my, mr = 170, 420, 70
        for k in range(30, 0, -3):
            d.ellipse([mx - mr - k, my - mr - k, mx + mr + k, my + mr + k], fill=(200, 210, 255, 3))
        d.ellipse([mx - mr, my - mr, mx + mr, my + mr], fill=(214, 218, 232))
        for dx, dy, rr in ((-25, -20, 18), (20, 10, 14), (-5, 35, 11), (30, -30, 9), (-38, 18, 8)):
            d.ellipse([mx + dx - rr, my + dy - rr, mx + dx + rr, my + dy + rr], fill=(178, 184, 204))
    elif c.get("cielo") in ("dia", "amanecer"):
        sx, sy, sr = 160, 400, 62
        for k in range(56, 0, -4):
            d.ellipse([sx - sr - k, sy - sr - k, sx + sr + k, sy + sr + k], fill=(255, 210, 120, 5))
        d.ellipse([sx - sr, sy - sr, sx + sr, sy + sr], fill=(255, 214, 110))
    sello_marca(d)
    sec = " | ".join(x for x in [h.get("seccion", "El Clima de Hoy").upper(), h.get("lugar", "").upper()] if x)
    d.text((W - M, M + 18), sec, font=F("b", 24), fill=NAR, anchor="ra")
    cx = W // 2; y = 150
    d.text((cx, y), c.get("etiqueta", "HOY").upper(), font=F("b", 28), fill=(230, 234, 244), anchor="mt"); y += 44
    d.text((cx, y), c.get("ciudad", "Ciudad Juárez"), font=F("b", 78), fill=BLA, anchor="mt"); y += 104
    t = f'{c["temp"]}°'; ft = F("r", 200)
    d.text((cx + 16, y), t, font=ft, fill=BLA, anchor="mt"); y += 210
    sub = c.get("estado", "")
    if c.get("f", True):
        sub += f'  ·  {round(c["temp"] * 9 / 5 + 32)} °F'
    d.text((cx, y), sub, font=F("b", 42), fill=BLA, anchor="mt"); y += 56
    d.text((cx, y), f'Máxima: {c["max"]}°   Mínima: {c["min"]}°', font=F("b", 40), fill=BLA, anchor="mt"); y += 56
    if c.get("hora_dato"):
        d.text((cx, y), f'Temperatura de las {c["hora_dato"]}', font=F("i", 24), fill=(210, 216, 230), anchor="mt"); y += 34
    tope = H - 118; x0, w = M, W - 2 * M; gap = 18
    bloques = [k for k in ("alerta", "aire", "nota", "horas") if c.get(k)]
    altos = {"alerta": 140, "aire": 166, "nota": 150, "horas": 188}
    total = sum(altos[k] for k in bloques) + gap * (len(bloques) - 1)
    y = max(y + 6, tope - total)  # tarjetas ancladas abajo
    if c.get("alerta"):
        a = c["alerta"]; hh = altos["alerta"]; tarjeta(d, x0, y, w, hh)
        tx, ty = x0 + 44, y + 40  # triángulo de alerta
        d.polygon([(tx, ty - 22), (tx - 22, ty + 18), (tx + 22, ty + 18)], fill=(255, 196, 64)); d.text((tx, ty + 6), "!", font=F("xb", 26), fill=NEG, anchor="mm")
        d.text((x0 + 84, y + 42), a.get("titulo", "Alerta del clima"), font=F("xb", 38), fill=BLA, anchor="lm")
        parrafo(d, a["t"], x0 + 36, y + 70, w - 72, F("i", 27), BLA, maxl=1)
        if a.get("fuente"):
            d.text((x0 + 36, y + hh - 16), a["fuente"], font=F("i", 21), fill=(190, 198, 216), anchor="ls")
        y += hh + gap
    if c.get("aire"):
        a = c["aire"]; hh = altos["aire"]; tarjeta(d, x0, y, w, hh)
        d.text((x0 + 36, y + 42), a.get("cat", "Calidad del aire"), font=F("xb", 38), fill=BLA, anchor="lm")
        if a.get("aqi") is not None:
            d.text((x0 + w - 36, y + 42), f'ICA {a["aqi"]}', font=F("b", 32), fill=BLA, anchor="rm")
        bx0, bx1, by = x0 + 36, x0 + w - 36, y + 82
        stops = [(0, (34, 197, 94)), (.25, (250, 204, 21)), (.45, (249, 115, 22)), (.65, (220, 38, 38)), (.85, (168, 32, 160)), (1, (126, 20, 60))]
        for xx in range(int(bx0), int(bx1)):
            t = (xx - bx0) / (bx1 - bx0)
            for (t0, c0), (t1, c1) in zip(stops, stops[1:]):
                if t0 <= t <= t1:
                    u = (t - t0) / (t1 - t0); col = tuple(int(c0[i] + (c1[i] - c0[i]) * u) for i in range(3)); break
            d.line([(xx, by - 5), (xx, by + 5)], fill=col)
        nivel = a.get("nivel", min(1, (a.get("aqi") or 0) / 400)); px = bx0 + (bx1 - bx0) * nivel
        d.ellipse([px - 11, by - 11, px + 11, by + 11], fill=BLA, outline=NEG, width=3)
        parrafo(d, a.get("t", ""), x0 + 36, y + 100, w - 72, F("i", 26), BLA, maxl=1)
        if a.get("fuente"):
            d.text((x0 + 36, y + hh - 14), a["fuente"], font=F("i", 20), fill=(190, 198, 216), anchor="ls")
        y += hh + gap
    if c.get("nota"):  # tarjeta informativa sin ícono de alerta (p. ej., pronóstico de mañana)
        a = c["nota"]; hh = altos["nota"]; tarjeta(d, x0, y, w, hh)
        d.text((x0 + 36, y + 42), a.get("titulo", ""), font=F("xb", 36), fill=BLA, anchor="lm")
        parrafo(d, a.get("t", ""), x0 + 36, y + 70, w - 72, F("i", 27), BLA, maxl=1)
        if a.get("fuente"):
            d.text((x0 + 36, y + hh - 14), a["fuente"], font=F("i", 21), fill=(190, 198, 216), anchor="ls")
        y += hh + gap
    if c.get("horas"):
        hs = c["horas"][:6]; hh = altos["horas"]; tarjeta(d, x0, y, w, hh)
        d.text((x0 + 36, y + 32), c.get("horas_titulo", "Pronóstico por hora (°C)"), font=F("b", 28), fill=(230, 234, 244), anchor="lm")
        paso = (w - 40) / len(hs)
        for i, it in enumerate(hs):
            xx = x0 + 20 + paso * (i + .5)
            d.text((xx, y + 74), it["h"], font=F("b", 28), fill=BLA, anchor="mm")
            icono(im, it.get("i", "luna"), xx, y + 116, 22)
            d.text((xx, y + 160), f'{it["t"]}°', font=F("b", 32), fill=BLA, anchor="mm")
    d.rectangle([0, H - 104, W, H], fill=(12, 17, 25, 170))
    pie(d, h)
    return im


def construir(h, out):
    if h.get("plantilla") == "clima":
        return construir_clima(h)
    pl = h.get("plantilla", "general"); im = Image.new("RGB", (W, H), NEG); alto = MEDIA[pl]; cred = ""
    if pl == "servicio":
        d = ImageDraw.Draw(im, "RGBA"); d.rectangle([0, 0, W, 136], fill=AZUL); sello_marca(d)
        y = 150
    else:
        img, cred = media(h, alto)
        if img is None:
            sys.exit("Plantilla 2.0 sin foto ni arte: no se permiten fondos vacíos.")
        im.paste(img, (0, 0)); degradado(im, alto - 300, alto); d = ImageDraw.Draw(im, "RGBA")
        credito(d, cred)  # la marca va en el pie, como en las plantillas aprobadas
        if pl == "historia" and (h.get("foto") or {}).get("anio"):
            f = F("xb", 34); t = h["foto"]["anio"]; tw = d.textlength(t, font=f)
            d.rounded_rectangle([M, alto - 150, M + tw + 40, alto - 92], 12, fill=NAR); d.text((M + 20, alto - 121), t, font=f, fill=NEG, anchor="lm")
        y = alto - 60
    d = ImageDraw.Draw(im, "RGBA"); tope = H - 120
    sec = " | ".join(x for x in [h.get("seccion", "").upper(), h.get("lugar", "").upper()] if x)
    if pl == "ultima":
        f = F("xb", 26); tw = d.textlength("ÚLTIMA HORA", font=f)
        d.rounded_rectangle([M, y - 8, M + tw + 36, y + 40], 8, fill=ROJO); d.text((M + 18, y + 16), "ÚLTIMA HORA", font=f, fill=BLA, anchor="lm")
        d.text((M + tw + 56, y + 16), sec, font=F("b", 28), fill=NAR, anchor="lm"); y += 62
    else:
        d.text((M, y), sec, font=F("b", 30), fill=NAR); y += 56
    reserva = (100 * len(h.get("indicadores", [])[:5]) + 20) if pl == "servicio" else 0
    y = titular(d, h["titulo"], M, y, W - 2 * M, tope - y - reserva - (86 if h.get("bajada") else 10), maxs=80 if pl != "servicio" else 72)
    if h.get("bajada"):
        y = parrafo(d, h["bajada"], M, y + 10, W - 2 * M, F("i", 30), GRI, maxl=2)
    if pl == "servicio":
        ind = h.get("indicadores", [])[:5]
        y = max(y + 40, 520); paso = max(100, min(150, (tope - 30 - y) // max(1, len(ind)))); alto_c = paso - 18
        for it in ind:
            d.rounded_rectangle([M, y, W - M, y + alto_c], 16, fill="#151C28")
            d.rectangle([M, y + 16, M + 6, y + alto_c - 16], fill=NAR)
            d.text((M + 32, y + alto_c // 2), it["t"], font=F("is", 32), fill=GRI, anchor="lm")
            d.text((W - M - 28, y + alto_c // 2), it["v"], font=F("xb", 46), fill=BLA, anchor="rm")
            if it.get("nota"):
                c = {"verde": VERDE, "rojo": ROJO}.get(it.get("color"), NAR); vw = d.textlength(it["v"], font=F("xb", 46))
                d.text((W - M - 52 - vw, y + alto_c // 2), it["nota"], font=F("is", 26), fill=c, anchor="rm")
            y += paso
    pie(d, h)
    return im


def main():
    h = json.load(open(sys.argv[1], encoding="utf-8"))
    out = os.path.join(ROOT, "salida", h["id"]); os.makedirs(out, exist_ok=True)
    im = construir(h, out); jpg = os.path.join(out, h["id"] + ".jpg"); im.save(jpg, quality=92)
    dest = os.path.join(ROOT, "docs", "tarjetas"); os.makedirs(dest, exist_ok=True); shutil.copy(jpg, os.path.join(dest, h["id"] + ".jpg"))
    open(os.path.join(out, "post.txt"), "w", encoding="utf-8").write((h.get("post", "") + "\n\n" + " ".join(h.get("hashtags", []))).strip() + "\n")
    print("[if]", jpg)


if __name__ == "__main__":
    main()
