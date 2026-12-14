#!/usr/bin/env python3
"""Pulso Fronterizo v2 (alto impacto): pin de ubicación + pulso. Uso: python3 marca_pf2.py <fuentes> <salida>"""
import math, os, sys
from PIL import Image, ImageDraw, ImageFont

FON, OUT = sys.argv[1], sys.argv[2]
os.makedirs(OUT, exist_ok=True)
AZUL, NAR, BLA, ROJO = "#0B192C", "#FF7020", "#FFFFFF", "#DC2626"
S = 3


def f(n, s):
    return ImageFont.truetype(os.path.join(FON, n), s)


def pin(d, cx, cy, R, col):
    t = math.acos(1 / 1.8)
    d.ellipse([cx - R, cy - R, cx + R, cy + R], fill=col)
    d.polygon([(cx - R * math.sin(t), cy + R * math.cos(t)), (cx + R * math.sin(t), cy + R * math.cos(t)), (cx, cy + R * 1.8)], fill=col)


def marca(L, fondo=NAR, forma="circulo", linea=True):
    """Isotipo cuadrado de lado L: fondo naranja, pin blanco, pulso azul que atraviesa la frontera."""
    Z = L * S
    im = Image.new("RGBA", (Z, Z), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    if forma == "circulo":
        d.ellipse([0, 0, Z - 1, Z - 1], fill=fondo)
    elif forma == "cuadro":
        d.rounded_rectangle([0, 0, Z - 1, Z - 1], radius=int(Z * .22), fill=fondo)
    cx, cy, R = Z / 2, Z * .40, Z * .25
    lw = int(Z * .045)
    if linea:  # pulso plano a ambos lados del pin (la línea fronteriza)
        m = Z * (.10 if forma == "circulo" else .08)
        d.line([(m, cy), (cx - R, cy)], fill=AZUL, width=lw)
        d.line([(cx + R, cy), (Z - m, cy)], fill=AZUL, width=lw)
        for x in (m, Z - m):
            d.ellipse([x - lw * .9, cy - lw * .9, x + lw * .9, cy + lw * .9], fill=AZUL)
    pin(d, cx, cy, R, BLA)
    r2 = R * .70
    d.ellipse([cx - r2, cy - r2, cx + r2, cy + r2], fill=AZUL)
    pts = [(-.72, 0), (-.34, 0), (-.20, .34), (-.02, -.86), (.17, .70), (.32, 0), (.72, 0)]
    d.line([(cx + px * r2 * .82, cy + py * r2 * .82) for px, py in pts], fill=NAR, width=int(lw * .75), joint="curve")
    return im.resize((L, L), Image.LANCZOS)


def palabra(d, x, y, t1, oscuro=True):
    d.text((x, y), "PULSO", font=t1, fill=BLA if oscuro else AZUL)
    d.text((x, y + t1.size * .92), "FRONTERIZO", font=t1, fill=NAR)


# 1) isotipo para posts y foto de perfil (el círculo naranja es lo que más resalta en el feed)
marca(1080, forma="cuadro").save(os.path.join(OUT, "pulsofronterizo_logo.png"))
perfil = Image.new("RGB", (1080, 1080), NAR)
iso = marca(1080, forma=None)
perfil.paste(iso, (0, 80), iso)  # solo el símbolo: en círculo pequeño se lee mejor sin texto
perfil.save(os.path.join(OUT, "facebook-perfil.png"))

# 2) logos horizontales
for oscuro, nombre in ((True, "logo-horizontal-fondo-oscuro.png"), (False, "logo-horizontal-fondo-claro.png")):
    im = Image.new("RGBA", (1500, 420), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    iso = marca(400)
    im.paste(iso, (10, 10), iso)
    t1 = f("Montserrat-ExtraBold.ttf", 150)
    palabra(d, 450, 40, t1, oscuro)
    fin = 450 + d.textlength("FRONTERIZO", font=t1)
    im.crop((0, 0, int(fin) + 20, 420)).save(os.path.join(OUT, nombre))

# 3) portada 1640×856: bloque naranja con el isotipo + titular gigante + lo que el público gana
W, H = 1640, 856
por = Image.new("RGB", (W, H), AZUL)
dd = ImageDraw.Draw(por)
dd.rectangle([0, 0, 560, H], fill=NAR)
iso = marca(500, forma=None)
por.paste(iso, (30, 150), iso)
t1 = f("Montserrat-ExtraBold.ttf", 132)
palabra(dd, 640, 170, t1, True)
dd.rectangle([644, 450, 760, 460], fill=NAR)
t2 = f("Montserrat-SemiBold.ttf", 40)
dd.text((644, 490), "Dos ciudades. Una frontera.", font=t2, fill=BLA)
dd.text((644, 540), "Toda la información.", font=t2, fill=BLA)
t3 = f("Montserrat-ExtraBold.ttf", 30)
x = 644
for i, s in enumerate(("PUENTES", "DÓLAR", "EMPLEO", "CLIMA", "TRÁMITES")):
    w = dd.textlength(s, font=t3)
    dd.rounded_rectangle([x, 640, x + w + 36, 694], radius=27, outline=NAR, width=3)
    dd.text((x + 18, 667), s, font=t3, fill=BLA, anchor="lm")
    x += w + 52
dd.ellipse([644, 742, 662, 760], fill=ROJO)
dd.text((676, 751), "CD. JUÁREZ  ·  EL PASO  ·  TODOS LOS DÍAS", font=f("Montserrat-SemiBold.ttf", 26), fill="#B7C0CD", anchor="lm")
por.save(os.path.join(OUT, "facebook-portada.png"))
print("ok")
