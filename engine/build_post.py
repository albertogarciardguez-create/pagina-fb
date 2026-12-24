#!/usr/bin/env python3
"""Imagen para publicación de Facebook (no reel): frase o dato + pregunta, con la marca de cada página.

  python3 engine/build_post.py posts/<id>.json            # salida/<id>/<id>.jpg + post.txt
  python3 engine/build_post.py posts/<id>.json --preview  # igual (es instantáneo); revisa el JPG con Read

Esquema (posts/<id>.json):
  {"id": "2026-11-24-ir-post-tracy", "pagina": "impulsoreal" | "senorfutbol" | "alberto",
   "firma": {"nombre": "Alberto García", "cargo": "Director Comercial"},  # solo pagina alberto (cargo opcional)
   "kicker": "BRIAN TRACY",                      # etiqueta pequeña arriba (opcional)
   "texto": "Escribe tus metas <em>a mano</em>.",  # frase o dato grande; <em> = acento de la marca
   "autor": "— Brian Tracy",                     # opcional, en itálica bajo la frase
   "dato": "84",                                  # opcional (SF): número gigante sobre el texto
   "pregunta": "¿Las escribes o solo las piensas?",  # va en la banda de abajo
   "dibujo": [{"k": "gafas"}, {"k": "mazo"}, {"k": "prohibido"}],  # opcional: escena de papel recortado
        # arriba (engine/dibujos.py; elementos y marcas en su docstring; muestra: python3 engine/dibujos.py)
   "columnas": [{"titulo": "SE VAN\nA QATAR", "sub": "según Récord", "grupos": [{"pos": "Defensas", "nombres": ["..."]}]},
                {"titulo": "...", "grupos": [...]}],  # opcional: dos listas bajo el texto (alto del texto: "alto_texto")
   "estilo": "editorial", "fondo": "negro" | "claro", "ilustracion": "luna", "filas": [{"n": "1/3", "t": "texto corto"}], "fuente": "…",
        # SF 3.0: con "pagina": "senorfutbol" sale en Bebas Neue, negro/blanco cálido y verde lima, con la mascota en la banda
        # "ilustracion": "porteria_calle" + "marco" [x0, x1, y0, y1] + "texto_x": el titular va dentro de una portería de ladrillos (16 dic)
        # "ilustracion": "dos_canchas" + "canchas" [{titulo, jug [[x, y, color]], balon, flechas [[[x,y],[x,y]]], notas [[x, y, texto]]} × 2] (% de la cancha; 17 dic)
        # "ilustracion": "ticket" + "ticket" {cab [líneas], filas [[concepto, precio]], total [concepto, precio], pie, y, rot} y "fondo": "lima": nota de compra sobre verde lima, banda negra (18 dic)
        # "ilustracion": "cuerpo" + "partes" [[lado "i"|"d", y del rótulo, [x, y] del punto en la figura, TÍTULO, texto]]: jugador de frente con rótulos (19 dic)
        # "ilustracion": "carta" + "carta" {para, filas [texto], pd [líneas], firma, y, rot}: carta en hoja rayada con palomitas de balón (20 dic)
        # "ilustracion": "marcador" + "marcador" {local, visita (\n = 2 renglones), gl, gv, etiqueta, pie, y}: marcador de estadio; "filas" debajo = los minutos (n "3'") (23 dic)
        # "ilustracion": "chat" + "chat" {titulo, sub, y, fin, tam, ancho, sep, msgs [{de, t, h, c, yo}], escribiendo}: chat del equipo con globos (24 dic)
        # "ilustracion": "regalos" + "regalos" [{quien, pidio, toco, c, c2, rot, dx}]: intercambio, caja abierta con lo que pidió (tachado) y lo que le tocó; "fondo": "claro" (21 dic)
        # IR 3.0 (15 dic 2026): infografía editorial minimalista (#111111, #FF6D19, #F2F1EB); "texto" = titular, máx. 4 filas
   "post": "texto del post con pregunta 👇", "hashtags": ["#..."], "sources": ["https://..."]}
Formato 1080×1350 (4:5, el que más ocupa en el feed). Sin fotos, escudos ni logos de terceros.
"""
import json, os, re, sys
from PIL import Image, ImageDraw, ImageFilter, ImageFont

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
F = os.path.join(ROOT, "engine", "fonts")
W, H = 1080, 1350
MARCA = {
    "impulsoreal": dict(bg="#0F0F10", fg="#ECE9E3", acc="#FF6A3D", dim="#8A8781", banda="#1C1C1E",
                        logo="impulso_logo.png", nombre="IMPULSO REAL", grid=True),
    "senorfutbol": dict(bg="#F2EFE8", fg="#151515", acc="#4F7A06", dim="#6F6A62", banda="#151515",
                        logo="senorfutbol_logo.png", nombre="SEÑOR FÚTBOL", grid=False),
    # Pulso Fronterizo (Cd. Juárez–El Paso): azul editorial #0B192C + naranja #FF7020; rojo #DC2626 solo alertas
    "pulsofronterizo": dict(bg="#0B192C", fg="#FFFFFF", acc="#FF7020", dim="#94A3B8", banda="#071221",
                            logo="pulsofronterizo_logo.png", nombre="PULSO FRONTERIZO", grid=True,
                            linea="#0F2038", glow="#13294A"),
    # marca personal de Alberto (Facebook y LinkedIn personales): sin logo, monograma AG + firma
    "alberto": dict(bg="#0D1117", fg="#ECE9E3", acc="#4EA8FF", dim="#8B93A1", banda="#151B25",
                    logo=None, nombre="ALBERTO GARCÍA", grid=True, linea="#141A24", glow="#12263F"),
}


def font(n, s):
    if n == "lora":
        f = ImageFont.truetype(os.path.join(F, "Lora-Italic-Variable.ttf"), s)
        try:
            f.set_variation_by_axes([600])
        except Exception:
            pass
        return f
    return ImageFont.truetype(os.path.join(F, {"xb": "Montserrat-ExtraBold.ttf", "sb": "Montserrat-SemiBold.ttf",
                                                "rg": "Montserrat-Regular.ttf", "bb": "BebasNeue-Regular.ttf"}[n]), s)


def tokens(texto):
    """'Hola <em>mundo</em>' -> [('Hola', False), ('mundo', True)] palabra por palabra."""
    out = []
    for parte in re.split(r"(<em>.*?</em>)", texto):
        em = parte.startswith("<em>")
        for i, w in enumerate(re.sub(r"</?em>", "", parte).split()):
            if i == 0 and out and not parte[:1].isspace() and re.fullmatch(r"[.,;:!?…»”)]+", w):
                out[-1] = (out[-1][0] + w, out[-1][1])  # "</em>." pega el punto a la palabra anterior
            else:
                out.append((w, em))
    return out


def envolver(d, toks, f, ancho):
    lineas, cur, cw = [], [], 0
    sp = d.textlength(" ", font=f)
    for w, em in toks:
        lw = d.textlength(w, font=f)
        if cur and cw + sp + lw > ancho:
            lineas.append(cur); cur, cw = [], 0
        cur.append((w, em, lw)); cw += (sp if len(cur) > 1 else 0) + lw
    if cur:
        lineas.append(cur)
    return lineas, sp


def ajustar(d, toks, ancho, alto, maxs=112, mins=54, fn="xb"):
    for s in range(maxs, mins - 1, -4):
        f = font(fn, s)
        lineas, sp = envolver(d, toks, f, ancho)
        if len(lineas) * s * 1.18 <= alto and max(d.textlength(w, font=f) for w, _ in toks) <= ancho:
            return f, s, lineas, sp
    f = font(fn, mins)
    return (f, mins, *envolver(d, toks, f, ancho))


def editorial(h):
    """Infografía editorial de Impulso Real 3.0: titular grande, filas dato + explicación y una ilustración geométrica."""
    import math, random
    claro = h.get("fondo") == "claro"
    bg, fg, acc, gris = ("#F2F1EB", "#111111", "#FF6D19", "#444444") if claro else ("#111111", "#F2F1EB", "#FF6D19", "#A9A7A0")
    sf = h.get("pagina") == "senorfutbol"  # SF 3.0: Bebas Neue y verde lima (sobre claro, el acento va como resaltador)
    tit = "bb" if sf else "xb"
    if sf:
        acc = "#C4F52B"
    lima = h.get("fondo") == "lima"  # todo el fondo en verde lima y la banda en negro (18 dic)
    if lima:
        bg, fg = acc, "#111111"
    tinta = "#111111" if sf and (claro or lima) else acc
    S = 2  # supermuestreo: bordes limpios en círculos y líneas
    im = Image.new("RGB", (W * S, H * S), bg)
    d = ImageDraw.Draw(im)
    if h.get("ilustracion") == "luna":  # la Luna que falta: contorno punteado con un gajo que se borra
        rnd = random.Random(7)
        for _ in range(90):
            x, y, r = rnd.randint(0, W), rnd.randint(0, 560), rnd.choice([1, 1, 2])
            if 130 < y < 500 and x < 880:
                continue
            d.ellipse([(x - r) * S, (y - r) * S, (x + r) * S, (y + r) * S], fill="#5A5852")
        cx, cy, R = 925, 130, 172
        d.ellipse([(cx - R) * S, (cy - R) * S, (cx + R) * S, (cy + R) * S], fill="#1B1B1B")
        for k in range(48):
            if k % 2 == 0:
                d.arc([(cx - R) * S, (cy - R) * S, (cx + R) * S, (cy + R) * S], k * 7.5, k * 7.5 + 7.5, fill=acc, width=6 * S)
        for x, y, r in [(-70, -40, 36), (50, 30, 46), (-40, 90, 22), (80, -80, 18)]:
            d.ellipse([(cx + x - r) * S, (cy + y - r) * S, (cx + x + r) * S, (cy + y + r) * S], outline="#3A3936", width=4 * S)
    if h.get("ilustracion") == "porteria_calle":  # cascarita: dos ladrillos y la portería imaginaria punteada alrededor del titular
        gx0, gx1, gy0, gy1 = h.get("marco", [80, 1000, 180, 600])
        for (ax, ay), (bx, by) in [((gx0 + 40, gy1 - 60), (gx0 + 40, gy0)), ((gx0 + 40, gy0), (gx1 - 40, gy0)), ((gx1 - 40, gy0), (gx1 - 40, gy1 - 60))]:
            n = int(math.hypot(bx - ax, by - ay) // 34)
            for k in range(n):
                if k % 2 == 0:
                    d.line([((ax + (bx - ax) * k / n) * S, (ay + (by - ay) * k / n) * S), ((ax + (bx - ax) * (k + 1) / n) * S, (ay + (by - ay) * (k + 1) / n) * S)], fill=acc, width=9 * S)
        for cx in (gx0 + 40, gx1 - 40):
            d.rounded_rectangle([(cx - 62) * S, (gy1 - 52) * S, (cx + 62) * S, (gy1 + 6) * S], 8 * S, fill="#C4552D")
            for q in (-30, 0, 30):
                d.ellipse([(cx + q - 8) * S, (gy1 - 31) * S, (cx + q + 8) * S, (gy1 - 15) * S], fill="#7E2F16")
        d.line([(0, (gy1 + 8) * S), (W * S, (gy1 + 8) * S)], fill="#5A5852", width=4 * S)
        bx, by, R = gx1 - 190, gy1 - 34, 40  # balón
        d.ellipse([(bx - R) * S, (by - R) * S, (bx + R) * S, (by + R) * S], fill="#F2F1EB")
        pent = [(bx + 17 * math.cos(math.radians(a - 90)), by + 17 * math.sin(math.radians(a - 90))) for a in range(0, 360, 72)]
        d.polygon([(x * S, y * S) for x, y in pent], fill="#111111")
        for x, y in pent:
            ux, uy = (x - bx) / 17, (y - by) / 17
            d.line([(x * S, y * S), ((bx + ux * 31) * S, (by + uy * 31) * S)], fill="#111111", width=4 * S)
            d.ellipse([(bx + ux * 34 - 6) * S, (by + uy * 34 - 6) * S, (bx + ux * 34 + 6) * S, (by + uy * 34 + 6) * S], fill="#111111")
    if h.get("ilustracion") == "dos_canchas":  # el plan del pizarrón contra lo que pasa en la cancha (17 dic)
        rosa = h.get("canchas")
        for n, c in enumerate(rosa):
            X, Y, A, B = (80, 560)[n], h.get("canchas_y", 560), 440, 560
            P = lambda q: ((X + A * q[0] / 100) * S, (Y + B * q[1] / 100) * S)
            verde = "#1F3B22" if n == 0 else "#6B4A2C"
            d.rounded_rectangle([X * S, Y * S, (X + A) * S, (Y + B) * S], 18 * S, fill=verde)
            ln = "#8FB08A" if n == 0 else "#B8946A"
            d.rounded_rectangle([(X + 14) * S, (Y + 14) * S, (X + A - 14) * S, (Y + B - 14) * S], 6 * S, outline=ln, width=4 * S)
            d.line([P((3.5, 50)), P((96.5, 50))], fill=ln, width=4 * S)
            cx, cy = P((50, 50)); d.ellipse([cx - 56 * S, cy - 56 * S, cx + 56 * S, cy + 56 * S], outline=ln, width=4 * S)
            for y0, y1 in ((2.6, 15), (85, 97.4)):
                d.rectangle([P((28, y0)), P((72, y1))], outline=ln, width=4 * S)
            for a0, a1 in c.get("flechas", []):
                (ax, ay), (bx, by) = P(a0), P(a1); an = math.atan2(by - ay, bx - ax); L = math.hypot(bx - ax, by - ay); m = int(L // (26 * S))
                for k in range(m):
                    if k % 2 == 0:
                        d.line([(ax + (bx - ax) * k / m, ay + (by - ay) * k / m), (ax + (bx - ax) * (k + 1) / m, ay + (by - ay) * (k + 1) / m)], fill=acc, width=7 * S)
                d.polygon([(bx + math.cos(an) * 22 * S, by + math.sin(an) * 22 * S), (bx + math.cos(an + 2.3) * 20 * S, by + math.sin(an + 2.3) * 20 * S), (bx + math.cos(an - 2.3) * 20 * S, by + math.sin(an - 2.3) * 20 * S)], fill=acc)
            for q in c["jug"]:
                x, y = P(q); R = 23 * S
                d.ellipse([x - R - 4 * S, y - R - 4 * S, x + R + 4 * S, y + R + 4 * S], fill="#111111")
                d.ellipse([x - R, y - R, x + R, y + R], fill="#C8202B" if len(q) < 3 else q[2])
            x, y = P(c["balon"]); R = 13 * S
            d.ellipse([x - R - 4 * S, y - R - 4 * S, x + R + 4 * S, y + R + 4 * S], fill="#111111"); d.ellipse([x - R, y - R, x + R, y + R], fill="#FFFFFF")
            if n:  # polvareda alrededor de la bola de gente
                for k in range(10):
                    q = math.radians(k * 36); px, py = x + math.cos(q) * 116 * S, y + 8 * S + math.sin(q) * 112 * S
                    d.arc([px - 20 * S, py - 20 * S, px + 20 * S, py + 20 * S], k * 36 - 90, k * 36 + 90, fill="#D9B98A", width=5 * S)
    if h.get("ilustracion") == "cuerpo":  # parte médico: jugador de domingo de frente, con rótulos a los lados (19 dic)
        P = lambda *a: [v * S for v in a]
        L = lambda pts, w, c: (d.line([(x * S, y * S) for x, y in pts], fill=c, width=w * S, joint="curve"), [d.ellipse(P(x - w / 2, y - w / 2, x + w / 2, y + w / 2), fill=c) for x, y in pts])
        piel, rojo, neg = "#C98E64", "#C8202B", "#111111"
        d.ellipse(P(330, 1140, 750, 1184), fill="#DAD7CC")  # sombra
        for m in (-1, 1):
            X = lambda q: 540 + m * q
            L([(X(52), 850), (X(64), 985), (X(62), 1120)], 62, piel)                      # pierna
            L([(X(63), 1035), (X(62), 1120)], 60, "#FFFFFF"); d.rectangle(P(min(X(33), X(93)), 1034, max(X(33), X(93)), 1056), fill=rojo)  # media
            L([(X(64), 1146), (X(104), 1152)], 46, neg)                                   # zapato
            L([(X(118), 560), (X(196), 668), (X(120), 752)], 52, piel)                    # brazo en jarra
            L([(X(112), 548), (X(160), 616)], 74, rojo)                                   # manga
        L([(602, 968), (602, 1000)], 72, "#E9E3D8"); L([(566, 984), (640, 984)], 8, "#B9B3A6")   # rodillera
        for q in (1098, 1112, 1126):
            L([(446, q), (510, q + 6)], 8, "#D9C9A8")                                      # venda del tobillo
        d.polygon(P(424, 800, 656, 800, 672, 910, 552, 916, 540, 862, 528, 916, 408, 910), fill="#7C1119")  # short
        d.rounded_rectangle(P(418, 520, 662, 812), 60 * S, fill=rojo); d.ellipse(P(404, 628, 676, 834), fill=rojo)  # playera y panza
        d.rectangle(P(500, 470, 580, 540), fill=piel); d.pieslice(P(490, 486, 590, 566), 0, 180, fill=piel)  # cuello
        d.text((540 * S, 690 * S), "8", font=font("bb", 190 * S), fill="#FFFFFF", anchor="mm")
        d.ellipse(P(454, 320, 626, 506), fill=piel); d.ellipse(P(438, 396, 470, 440), fill=piel); d.ellipse(P(610, 396, 642, 440), fill=piel)
        d.pieslice(P(450, 306, 630, 478), 190, 350, fill="#2A1C14"); d.polygon(P(452, 384, 628, 384, 600, 362, 480, 362), fill="#2A1C14")
        d.rectangle(P(454, 374, 626, 394), fill="#FFFFFF")                                # cinta
        for x in (506, 574):
            d.ellipse(P(x - 11, 412, x + 11, 434), fill="#FFFFFF"); d.ellipse(P(x - 5, 417, x + 7, 431), fill=neg)
        d.arc(P(504, 428, 576, 478), 20, 160, fill=neg, width=7 * S)
        g0 = [(676, 356), (694, 388), (676, 400), (658, 388)]                              # gota de sudor
        d.polygon([(x * S, y * S) for x, y in g0], fill="#3BA9FF"); d.ellipse(P(658, 372, 694, 406), fill="#3BA9FF")
    im = im.resize((W, H), Image.LANCZOS)
    if h.get("ilustracion") == "ticket":  # nota de compra con el papel dentado, un poco girada
        tk = h["ticket"]; tw, lh = 820, 66; n = len(tk["filas"])
        th = 70 + 46 * len(tk["cab"]) + 40 + lh * n + 40 + 110 + 70
        pap = Image.new("RGBA", (tw * 2, th * 2), (0, 0, 0, 0)); p = ImageDraw.Draw(pap)
        dt = 20; pts = [(0, 30)]
        for k in range(0, tw // dt):
            pts += [(k * dt + dt / 2, 8), ((k + 1) * dt, 30)]
        pts += [(tw, th - 30)]
        for k in range(tw // dt, 0, -1):
            pts += [(k * dt - dt / 2, th - 8), ((k - 1) * dt, th - 30)]
        p.polygon([(a * 2, b * 2) for a, b in pts], fill="#FFFFFF")
        mono = lambda z, b=True: ImageFont.truetype(next(f for f in ("/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf", os.path.join(F, "DejaVuSansMono-Bold.ttf"), os.path.join(F, "Montserrat-SemiBold.ttf")) if os.path.exists(f)), z * 2)
        yy = 70
        for k, t in enumerate(tk["cab"]):
            p.text((tw, yy * 2), t, font=mono(34 if k == 0 else 25), fill="#111111", anchor="mm"); yy += 46
        raya = lambda q: [p.line([(a * 2, q * 2), ((a + 12) * 2, q * 2)], fill="#8A8781", width=5) for a in range(44, tw - 50, 22)]
        raya(yy); yy += 48
        for a, b in tk["filas"]:
            fm = mono(27); p.text((44 * 2, yy * 2), a, font=fm, fill="#111111", anchor="lm"); p.text(((tw - 44) * 2, yy * 2), b, font=fm, fill="#C8202B" if b.isupper() and not b.startswith("$") else "#111111", anchor="rm")
            xa, xb = 44 + p.textlength(a, font=fm) / 2 + 14, tw - 44 - p.textlength(b, font=fm) / 2 - 14
            while xa < xb:
                p.ellipse([xa * 2 - 3, yy * 2 + 14, xa * 2 + 3, yy * 2 + 20], fill="#B5B1A8"); xa += 14
            yy += lh
        raya(yy); yy += 62
        p.text((44 * 2, yy * 2), tk["total"][0], font=font("bb", 132), fill="#111111", anchor="lm"); p.text(((tw - 44) * 2, yy * 2 + 6), tk["total"][1], font=font("bb", 92), fill="#C8202B", anchor="rm"); yy += 72
        p.text((tw, yy * 2), tk["pie"], font=mono(24), fill="#444444", anchor="mm")
        pap = pap.rotate(tk.get("rot", 1.6), expand=True, resample=Image.BICUBIC)
        pap = pap.resize((pap.width // 2, pap.height // 2), Image.LANCZOS)
        px, py = (W - pap.width) // 2, tk.get("y", 400)
        som = Image.new("RGBA", pap.size, (17, 17, 17, 0)); som.putalpha(pap.getchannel("A").point(lambda v: v * 90 // 255))
        im.paste(som, (px + 12, py + 16), som); im.paste(pap, (px, py), pap)
    if h.get("ilustracion") == "carta":  # carta a Santa: hoja rayada, margen rojo, cinta y lista con casillas (20 dic)
        ca = h["carta"]; tw, lh = 880, ca.get("alto", 84)
        th = 120 + 96 + lh * len(ca["filas"]) + 30 + 54 * len(ca.get("pd", [])) + 110
        pap = Image.new("RGBA", (tw * 2, th * 2), "#FFFFFF"); p = ImageDraw.Draw(pap)
        for q in range(150, th - 10, 42):
            p.line([(0, q * 2), (tw * 2, q * 2)], fill="#DCE6EE", width=3)
        p.line([(92 * 2, 0), (92 * 2, th * 2)], fill="#E9A3A0", width=4)
        for q in range(60, th, 150):
            p.ellipse([(34 - 13) * 2, (q - 13) * 2, (34 + 13) * 2, (q + 13) * 2], fill=bg)
        esc = lambda z: font("lora", z * 2)
        p.text((124 * 2, 96 * 2), ca["para"], font=esc(64), fill="#C8202B", anchor="lm"); yy = 206
        for k, tx in enumerate(ca["filas"]):
            p.ellipse([124 * 2, (yy - 17) * 2, 158 * 2, (yy + 17) * 2], outline="#111111", width=6); pe = [(141 + 8 * math.cos(math.radians(a - 90)), yy + 8 * math.sin(math.radians(a - 90))) for a in range(0, 360, 72)]
            p.polygon([(a * 2, b * 2) for a, b in pe], fill="#111111")
            p.text((182 * 2, yy * 2), tx, font=esc(42), fill="#1B2A44", anchor="lm"); yy += lh
        yy += 18
        for k, tx in enumerate(ca.get("pd", [])):
            p.text((124 * 2, yy * 2), tx, font=esc(37), fill="#C8202B" if k == 0 else "#1B2A44", anchor="lm"); yy += 54
        yy += 22; p.text(((tw - 60) * 2, yy * 2), ca["firma"], font=esc(46), fill="#1B2A44", anchor="rm")
        pap = pap.rotate(ca.get("rot", -1.6), expand=True, resample=Image.BICUBIC); pap = pap.resize((pap.width // 2, pap.height // 2), Image.LANCZOS)
        px, py = (W - pap.width) // 2, ca.get("y", 400)
        som = Image.new("RGBA", pap.size, (17, 17, 17, 0)); som.putalpha(pap.getchannel("A").point(lambda v: v * 90 // 255))
        im.paste(som, (px + 12, py + 16), som); im.paste(pap, (px, py), pap)
        ci = Image.new("RGBA", (230, 58), (196, 245, 43, 225)).rotate(-5, expand=True, resample=Image.BICUBIC); im.paste(ci, (W // 2 - ci.width // 2, py - 26), ci)
    if h.get("ilustracion") == "regalos":  # intercambio: una caja abierta por persona, lo que pidió (tachado) y lo que le tocó (21 dic)
        d = ImageDraw.Draw(im); y0, alto = h.get("regalos_y", 400), h.get("regalos_alto", 196); z = lambda *v: [a * 4 for a in v]
        for k, rg in enumerate(h["regalos"]):
            yy = y0 + k * alto; c, m = rg["c"], rg.get("c2", "#111111")
            if k:
                d.line([(80, yy - 20), (1000, yy - 20)], fill="#CFCCC2", width=3)
            caja = Image.new("RGBA", (190 * 4, 180 * 4), (0, 0, 0, 0)); q = ImageDraw.Draw(caja)
            q.rounded_rectangle(z(29, 76, 161, 168), 32, fill="#111111"); q.rounded_rectangle(z(36, 83, 154, 161), 14, fill=c); q.rectangle(z(84, 83, 106, 161), fill=m)
            tapa = Image.new("RGBA", (190 * 4, 74 * 4), (0, 0, 0, 0)); q = ImageDraw.Draw(tapa)
            q.ellipse(z(48, 2, 96, 38), fill="#111111"); q.ellipse(z(94, 2, 142, 38), fill="#111111"); q.ellipse(z(56, 10, 88, 30), fill=m); q.ellipse(z(102, 10, 134, 30), fill=m)
            q.rounded_rectangle(z(18, 34, 172, 70), 32, fill="#111111"); q.rounded_rectangle(z(25, 41, 165, 63), 14, fill=c); q.rectangle(z(84, 41, 106, 63), fill=m)
            tapa = tapa.rotate(rg.get("rot", 14), expand=True, resample=Image.BICUBIC); caja.alpha_composite(tapa, (max(0, int((95 + rg.get("dx", 0)) * 4 - tapa.width / 2)), max(0, int(44 * 4 - tapa.height / 2)))) if tapa.width <= caja.width else caja.alpha_composite(tapa.crop(((tapa.width - caja.width) // 2, 0, (tapa.width + caja.width) // 2, tapa.height)), (0, max(0, int(44 * 4 - tapa.height / 2))))
            caja = caja.resize((190, 180), Image.LANCZOS); im.paste(caja, (62, yy - 12), caja)
    d = ImageDraw.Draw(im)
    x0 = 80
    for n, c in enumerate(h.get("canchas", [])):
        X, Y, A = (80, 560)[n], h.get("canchas_y", 560), 440
        d.text((X, Y - 36), c["titulo"], font=font("bb", 56), fill=(fg if n == 0 else acc), anchor="lm")
        for x, y, t in c.get("notas", []):
            fn = font("sb", 25); w = d.textlength(t, font=fn); px, py = X + A * x / 100, Y + 560 * y / 100
            px = min(max(px, X + w / 2 + 22), X + A - w / 2 - 22)
            d.rounded_rectangle([px - w / 2 - 14, py - 21, px + w / 2 + 14, py + 21], 12, fill="#F2F1EB"); d.text((px, py), t, font=fn, fill="#111111", anchor="mm")
    for lado, yy, (px, py), tt, tx in h.get("partes", []):
        izq = lado == "i"; xx = 60 if izq else W - 60
        ls, _ = envolver(d, [(w, False) for w in tx.split()], font("sb", 30), 262)
        xe = (xx + 268) if izq else (xx - 268)
        d.line([(xx, yy + 36), (xe, yy + 36), (px, py)], fill="#111111", width=4, joint="curve"); d.ellipse([px - 11, py - 11, px + 11, py + 11], fill="#111111"); d.ellipse([px - 6, py - 6, px + 6, py + 6], fill=acc)
        d.text((xx, yy), tt, font=font("bb", 62), fill="#111111", anchor="lm" if izq else "rm")
        for k, ln in enumerate(ls):
            d.text((xx, yy + 66 + k * 38), " ".join(w for w, _, _ in ln), font=font("sb", 30), fill="#444444", anchor="lm" if izq else "rm")
    for k, rg in enumerate(h.get("regalos", [])):
        yy = h.get("regalos_y", 400) + k * h.get("regalos_alto", 196); xx = 272
        d.text((xx, yy + 26), rg["quien"].upper(), font=font("bb", 40), fill="#111111", anchor="lm"); wq = d.textlength(rg["quien"].upper(), font=font("bb", 40))
        fp = font("sb", 32); tp = "pidió " + rg["pidio"]; d.text((xx + wq + 16, yy + 26), tp, font=fp, fill="#6F6A62", anchor="lm")
        w0 = d.textlength("pidió ", font=fp); d.line([(xx + wq + 14 + w0, yy + 28), (xx + wq + 20 + d.textlength(tp, font=fp), yy + 24)], fill="#C8202B", width=5)
        fz = 76
        while d.textlength(rg["toco"].upper(), font=font("bb", fz)) > W - 80 - xx:
            fz -= 2
        d.text((xx, yy + 104), rg["toco"].upper(), font=font("bb", fz), fill="#111111", anchor="lm")
    mc = h.get("marcador") if h.get("ilustracion") == "marcador" else None
    if mc:  # marcador de estadio: dos «equipos», goles gigantes y etiqueta FINAL; las filas debajo son los minutos (23 dic)
        my = mc.get("y", 400); mh = 230
        d.rounded_rectangle([x0, my, W - x0, my + mh], 26, fill="#1C1C1C", outline=acc, width=6)
        d.rounded_rectangle([W / 2 - 92, my - 24, W / 2 + 92, my + 24], 14, fill=acc)
        d.text((W / 2, my), mc.get("etiqueta", "FINAL"), font=font("bb", 40), fill="#111111", anchor="mm")
        for lado, nom in ((0, mc["local"]), (1, mc["visita"])):
            cx = x0 + (W - 2 * x0) * (0.21 if lado == 0 else 0.79); fz = 54
            while max(d.textlength(t, font=font("bb", fz)) for t in nom.split("\n")) > 300:
                fz -= 2
            ls = nom.split("\n"); lh = fz * 1.02
            for k, t in enumerate(ls):
                d.text((cx, my + mh / 2 + (k - (len(ls) - 1) / 2) * lh + 4), t, font=font("bb", fz), fill="#F2F1EB", anchor="mm")
        d.text((W / 2, my + mh / 2 + 10), f'{mc["gl"]} - {mc["gv"]}', font=font("bb", 170), fill=acc, anchor="mm")
        if mc.get("pie"):
            d.text((W / 2, my + mh + 40), mc["pie"], font=font("sb", 28), fill=gris, anchor="mm")
    ch = h.get("chat") if h.get("ilustracion") == "chat" else None
    if ch:  # chat del equipo: barra con el nombre del grupo y globos con nombre y hora (24 dic)
        cy, cb = ch.get("y", 360), ch.get("fin", 1180)
        d.rounded_rectangle([x0, cy, W - x0, cb], 34, fill="#1C1C1C", outline="#3A3936", width=3)
        d.rounded_rectangle([x0, cy, W - x0, cy + 96], 34, fill=acc); d.rectangle([x0, cy + 60, W - x0, cy + 96], fill=acc)
        d.text((x0 + 36, cy + 50), ch["titulo"], font=font("bb", 52), fill="#111111", anchor="lm")
        d.text((W - x0 - 36, cy + 50), ch.get("sub", ""), font=font("sb", 26), fill="#111111", anchor="rm")
        yy = cy + 124; fn, fnm, fh = font("sb", ch.get("tam", 33)), font("bb", 30), font("rg", 22); lh = ch.get("tam", 33) * 1.27
        for m in ch["msgs"]:
            ls, _ = envolver(d, [(w, False) for w in m["t"].split()], fn, ch.get("ancho", 660))
            lines = [" ".join(w for w, _, _ in ln) for ln in ls]
            tw = max(max(d.textlength(l, font=fn) for l in lines), d.textlength(m["de"].upper(), font=fnm) + d.textlength(m.get("h", ""), font=fh) + 40)
            bh = 48 + len(lines) * lh + 16; yo = m.get("yo")
            bx0 = (W - x0 - 28 - tw - 44) if yo else x0 + 28; bx1 = bx0 + tw + 44
            d.rounded_rectangle([bx0, yy, bx1, yy + bh], 24, fill=acc if yo else "#F2F1EB")
            d.text((bx0 + 22, yy + 28), m["de"].upper(), font=fnm, fill="#111111" if yo else m.get("c", "#2E7D1F"), anchor="lm")
            d.text((bx1 - 22, yy + 28), m.get("h", ""), font=fh, fill="#6F6A62", anchor="rm")
            ty = yy + 50
            for l in lines:
                d.text((bx0 + 22, ty), l, font=fn, fill="#111111"); ty += lh
            yy += bh + ch.get("sep", 20)
        if ch.get("escribiendo"):
            d.text((x0 + 40, min(yy + 22, cb - 30)), ch["escribiendo"], font=font("sb", 28), fill=acc, anchor="lm")
    if h.get("kicker"):
        d.text((x0, 96), h["kicker"].upper(), font=font("sb", 30), fill=tinta, anchor="lm")
    y = h.get("texto_y", 150)
    f, s, lineas, sp = ajustar(d, tokens(h["texto"]), h.get("texto_ancho", W - 160), h.get("texto_alto", 420), h.get("texto_max", 150 if sf else 84), 48, tit)
    for ln in lineas:
        x = h.get("texto_x", x0)
        for w, em, lw in ln:
            if em and lima:  # sobre lima, la palabra clave va en recuadro negro
                d.rectangle([x - 12, y + s * 0.07, x + lw + 12, y + s * 1.19], fill="#111111")
            if em and sf and claro:
                d.rectangle([x - 10, y + s * 0.02, x + lw + 10, y + s * 1.06], fill=acc)
            d.text((x, y + (s * 0.08 if sf else 0)), w, font=f, fill=((acc if lima else tinta) if em else fg))
            x += lw + sp
        y += s * 1.1
    filas = h.get("filas", [])
    fy0, fy1 = h.get("filas_y", y + 60), 1150
    alto = (fy1 - fy0) / max(1, len(filas))
    nw = h.get("n_ancho", 330)
    for k, fl in enumerate(filas):
        yy = fy0 + k * alto
        d.line([(x0, yy), (W - x0, yy)], fill="#CFCCC2" if claro else "#3A3936", width=3)
        fs = h.get("n_tam", 128 if sf else 92)  # n_tam: mismo tamaño para todas las filas
        while d.textlength(fl["n"], font=font(tit, fs)) > nw - 30:
            fs -= 4
        d.text((x0, yy + alto / 2 + 2), fl["n"], font=font(tit, fs), fill=tinta, anchor="lm")
        ff = font("sb", h.get("fila_tam", 36))
        tl, _ = envolver(d, [(w, False) for w in fl["t"].split()], ff, W - x0 * 2 - nw)
        lh = h.get("fila_tam", 36) * 1.24
        ty = yy + alto / 2 - len(tl) * lh / 2 + 4
        for ln in tl:
            d.text((x0 + nw, ty), " ".join(w for w, _, _ in ln), font=ff, fill=fg)
            ty += lh
    if h.get("fuente"):
        d.text((x0, 1180), h["fuente"], font=font("rg", 25), fill=gris, anchor="lm")
    d.rectangle([0, 1215, W, H], fill="#111111" if lima else acc)
    fq = font(tit, 62 if sf else 40)
    while d.textlength(h["pregunta"], font=fq) > W - (300 if sf else 440):
        fq = font(tit, fq.size - 2)
    d.text((x0, 1282), h["pregunta"], font=fq, fill=acc if lima else "#111111", anchor="lm")
    if sf:  # la mascota, en la banda
        logo = Image.open(os.path.join(ROOT, "engine", "assets", "senorfutbol_logo.png")).convert("RGBA").resize((118, 118), Image.LANCZOS)
        m = Image.new("L", (118, 118), 0)
        ImageDraw.Draw(m).ellipse([0, 0, 117, 117], fill=255)
        im.paste(logo, (W - x0 - 118, 1224), m)
    else:
        d.text((W - x0, 1282), "IMPULSO REAL", font=font("xb", 22), fill="#111111", anchor="rm")
    return im


def construir(path):
    h = json.load(open(path, encoding="utf-8"))
    if h.get("estilo") == "editorial":
        return guardar(h, editorial(h))
    m = MARCA[h["pagina"]]
    im = Image.new("RGB", (W, H), m["bg"])
    d = ImageDraw.Draw(im)
    if m["grid"]:
        for x in range(0, W, 60):
            d.line([(x, 0), (x, H)], fill=m.get("linea", "#17171A"), width=1)
        for y in range(0, H, 60):
            d.line([(0, y), (W, y)], fill=m.get("linea", "#17171A"), width=1)
        glow = Image.new("RGB", (W, H), m["bg"])
        ImageDraw.Draw(glow).ellipse([W * 0.15, H * 0.12, W * 0.85, H * 0.62], fill=m.get("glow", "#2A1A14"))
        im = Image.blend(im, glow.filter(ImageFilter.GaussianBlur(160)), 0.55)
        d = ImageDraw.Draw(im)
    else:  # papel: marco de tinta y líneas de cuaderno tenues
        for y in range(180, H - 230, 64):
            d.line([(70, y), (W - 70, y)], fill="#E4DFD4", width=2)
        d.rectangle([34, 34, W - 34, H - 34], outline=m["fg"], width=4)

    x0, ancho = 96, W - 192
    y = 120
    dib = h.get("dibujo")
    bh = 220 if dib else 300  # alto de la banda inferior
    if h.get("kicker"):
        fk = font("sb", 34)
        k = h["kicker"].upper()
        tw = d.textlength(k, font=fk)
        d.rounded_rectangle([x0 - 4, y - 8, x0 + tw + 36, y + 50], 26, outline=m["acc"], width=3)
        d.text((x0 + 16, y + 21), k, font=fk, fill=m["acc"], anchor="lm")
        y += 100
    if dib:
        import dibujos
        pw, ph = W - 120, 470
        panel = Image.new("RGBA", (pw, ph), (0, 0, 0, 0))
        esc = dibujos.dibujar(dib, pw, ph, h.get("dibujo_fondo", "#E9E1D0"), seed=len(h["id"]))
        mask = Image.new("L", (pw, ph), 0)
        ImageDraw.Draw(mask).rounded_rectangle([0, 0, pw - 1, ph - 1], 36, fill=255)
        im.paste(esc, (60, y - 10), mask)
        d = ImageDraw.Draw(im)
        y += ph + 30
    if h.get("dato"):
        fd = font("xb", 260)
        d.text((x0 - 8, y - 20), str(h["dato"]), font=fd, fill=m["acc"], anchor="la")
        y += 270
    banda_y = H - bh
    cols = h.get("columnas")
    if cols:  # dos listas lado a lado bajo el texto (p. ej. quién se va / quién se queda, por posición)
        bh = 220
        banda_y = H - bh
        alto_txt = h.get("alto_texto", 190)
        cy0 = y + alto_txt + 20
        cw = (ancho - 40) // 2
        for i, c in enumerate(cols[:2]):
            cx = x0 + i * (cw + 40)
            col = m["acc"] if i == 0 else m["fg"]
            yy = cy0
            d.rectangle([cx, yy, cx + cw, yy + 6], fill=col)
            yy += 22
            for ln in c["titulo"].upper().split("\n"):
                d.text((cx, yy), ln, font=font("xb", 40), fill=col)
                yy += 46
            if c.get("sub"):
                d.text((cx, yy + 2), c["sub"], font=font("lora", 26), fill=m["dim"])
                yy += 44
            yy += 6
            for g in c.get("grupos", []):
                tn = h.get("lista_tam", 29)  # tamaño de los nombres (listas largas: 26)
                d.text((cx, yy), g["pos"].upper(), font=font("sb", round(tn * 0.76)), fill=m["acc"])
                yy += round(tn * 1.03)
                for n in g["nombres"]:
                    d.text((cx, yy), n, font=font("sb", tn), fill=m["fg"])
                    yy += round(tn * 1.2)
                yy += 8
            for j, ln in enumerate(c.get("nota", "").split("\n") if c.get("nota") else []):
                d.text((cx, yy + 16 + j * 36), ln, font=font("lora", 28), fill=m["dim"])
            if c.get("nota"):
                yy += 16 + len(c["nota"].split("\n")) * 36
            if c.get("dibujo"):  # escena chica al pie de la columna (camiseta con nombre, avión, etc.)
                import dibujos
                dh = int(banda_y - 24 - (yy + 10))
                if dh > 90:
                    esc = dibujos.dibujar(c["dibujo"], cw, dh, None, seed=len(h["id"]) + i)
                    im.paste(esc, (cx, int(yy + 10)), esc)
                    d = ImageDraw.Draw(im)
        alto = alto_txt
    else:
        alto = banda_y - y - ((90 if dib else 110) if h.get("autor") else 50)
    f, s, lineas, sp = ajustar(d, tokens(h["texto"]), ancho, alto, 84 if (h.get("dato") or dib) else 112, 44 if dib else 54)
    lh = s * 1.18
    ty = y + max(0, (alto - len(lineas) * lh) / 2) if not (h.get("dato") or cols) else y
    for ln in lineas:
        x = x0
        for w, em, lw in ln:
            d.text((x, ty), w, font=f, fill=m["acc"] if em else m["fg"])
            x += lw + sp
        ty += lh
    if h.get("autor"):
        d.text((x0, ty + (12 if dib else 24)), h["autor"], font=font("lora", 38 if dib else 44), fill=m["dim"])

    # banda inferior: pregunta + marca
    d.rectangle([0, banda_y, W, H], fill=m["banda"])
    d.rectangle([0, banda_y, W, banda_y + 8], fill=m["acc"])
    fq = font("sb", 46)
    q = re.sub(r"[^\u0000-\u2FFF]", "", h.get("pregunta", "")).strip()  # sin emojis (la fuente no los tiene)
    qtoks = [(w, False) for w in q.split()]
    ql, qsp = envolver(d, qtoks, fq, W - (410 if m["logo"] is None else 330))
    qy = banda_y + bh // 2 - len(ql) * 29
    for ln in ql:
        d.text((x0, qy), " ".join(w for w, _, _ in ln), font=fq, fill="#F2EFE8")
        qy += 58
    ls = 120 if (dib or cols) else 170
    if m["logo"] is None:  # firma personal: monograma + nombre + cargo opcional ("firma": {"nombre", "cargo"})
        fr = h.get("firma", {})
        nombre, cargo = fr.get("nombre", m["nombre"]).upper(), fr.get("cargo", "").upper()
        cx, r = W - 96 - 70, 52
        cy = banda_y + (34 if cargo else 44) + r
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill="#0D1117", outline=m["acc"], width=4)
        d.text((cx, cy + 2), fr.get("iniciales", "AG"), font=font("xb", 44), fill="#F2EFE8", anchor="mm")
        d.text((cx, cy + r + 30), nombre, font=font("sb", 22), fill="#F2EFE8", anchor="mm")
        if cargo:
            d.text((cx, cy + r + 58), cargo, font=font("sb", 17), fill=m["acc"], anchor="mm")
    else:
        logo = Image.open(os.path.join(ROOT, "engine", "assets", m["logo"])).convert("RGBA").resize((ls, ls))
        im.paste(logo, (W - 96 - ls, banda_y + (30 if (dib or cols) else 40)), logo)
        d.text((W - 96 - ls // 2, banda_y + (30 if (dib or cols) else 40) + ls + 22), m["nombre"], font=font("sb", 22), fill="#F2EFE8", anchor="mm")

    return guardar(h, im)


def guardar(h, im):
    out = os.path.join(ROOT, "salida", h["id"])
    os.makedirs(out, exist_ok=True)
    jpg = os.path.join(out, f"{h['id']}.jpg")
    im.convert("RGB").save(jpg, quality=92)
    tags = " ".join(h.get("hashtags", []))
    open(os.path.join(out, "post.txt"), "w", encoding="utf-8").write((h.get("post", "") + ("\n\n" + tags if tags else "")).strip() + "\n")
    print("[post]", jpg)
    return jpg


if __name__ == "__main__":
    construir(sys.argv[1])
