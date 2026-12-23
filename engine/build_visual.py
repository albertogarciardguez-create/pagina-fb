#!/usr/bin/env python3
"""Noticias visuales (módulo de imágenes, 22 dic 2026; página en config/visual.json). Una imagen 1080×1350 terminada por JSON; $0.

  python3 engine/build_visual.py visual/<id>.json          # salida/<id>/<id>.jpg (+ copia en docs/tarjetas/)

JSON:
  {"id": "AAAA-MM-DD-if-v-<HHMM>-<tema>", "pagina": "impulsofronterizo", "formato": "A".."G",
   "categoria": "IA Y TECNOLOGÍA",                    # chip de arriba (ver agentes/IR-VISUAL.md)
   "titulo": "El robot que ya <em>dobla ropa</em> solo", # 6–12 palabras; <em> = naranja
   "sub": "una línea de contexto",                     # opcional
   "imagen": {"archivo": "ruta.png" | "comic": {escena de engine/comic.html}, "t": 2.4,
              "tipo": "ilustracion" | "foto" | "ia", "credito": "NASA (dominio público)", "foco": [x, y]},
   "datos": [{"n": "70 %", "t": "explicación corta"}],          # B (2–4) y G (2–4)
   "comparativa": {"a": "OpenAI", "b": "Google", "filas": [{"t": "Usuarios", "a": "…", "b": "…", "gana": "a"}]},  # C
   "pregunta": "¿Tú lo usarías?",                      # E (y opcional en A/D/G)
   "frase": "…", "autor": "…",                         # F
   "fuente": "Fuente: NASA, 21 dic 2026",              # obligatoria si hay datos
   "post": "texto del post", "hashtags": ["#..."], "sources": ["https://..."]}

Formatos: A noticia de impacto · B infografía · C comparativa · D historia sorprendente (imagen a todo el cuadro)
· E pregunta de interés · F reflexión · G noticia explicada (imagen + 2–4 datos).
Imagen: "comic" dibuja una escena del motor de cómic (gráficos de engine/comic.html, sin voz) y toma el cuadro del
segundo "t"; "archivo" usa una imagen propia, con licencia o generada (marca "tipo": "ia" → etiqueta visible).
Nunca fotos de otros medios. Paleta oficial: #0B0F14, #171C24, #FF6B00, #FF9500, #FFFFFF, #CBD5E1.
"""
import base64, io, json, os, re, shutil, sys
from PIL import Image, ImageDraw, ImageFilter, ImageFont

ENGINE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(ENGINE)
W, H, M = 1080, 1350, 64
NEG, CAR, NAR, NAR2, BLA, GRI = "#0B0F14", "#171C24", "#FF6B00", "#FF9500", "#FFFFFF", "#CBD5E1"
FT = {"xb": "Montserrat-ExtraBold.ttf", "sb": "Montserrat-SemiBold.ttf", "rg": "Montserrat-Regular.ttf"}


def F(k, s):
    return ImageFont.truetype(os.path.join(ENGINE, "fonts", FT[k]), int(s))


def toks(txt):
    out = []
    for parte in re.split(r"(<em>.*?</em>)", txt):
        em = parte.startswith("<em>")
        for w in re.sub(r"</?em>", "", parte).split():
            out.append((w, em))
    return out


def lineas(d, tk, f, ancho):
    ls, cur = [], []
    for w in tk:
        prueba = " ".join(x for x, _ in cur + [w])
        if cur and d.textlength(prueba, font=f) > ancho:
            ls.append(cur); cur = [w]
        else:
            cur.append(w)
    return ls + ([cur] if cur else [])


def titular(d, txt, x, y, ancho, alto, maxs=96, mins=50, color=BLA, inter=1.08):
    """Escribe el titular ajustando el tamaño al espacio; devuelve la y final."""
    tk = toks(txt)
    for s in range(maxs, mins - 1, -2):
        f = F("xb", s); ls = lineas(d, tk, f, ancho)
        if len(ls) * s * inter <= alto and all(d.textlength(" ".join(w for w, _ in l), font=f) <= ancho for l in ls):
            break
    yy = y
    for l in ls:
        xx = x
        for w, em in l:
            d.text((xx, yy), w, font=f, fill=NAR if em else color); xx += d.textlength(w + " ", font=f)
        yy += s * inter
    return yy


def parrafo(d, txt, x, y, ancho, f, color, inter=1.3, maxl=3):
    ls = lineas(d, [(w, False) for w in txt.split()], f, ancho)[:maxl]
    for l in ls:
        d.text((x, y), " ".join(w for w, _ in l), font=f, fill=color); y += f.size * inter
    return y


def chip(d, t, x, y, relleno=None):
    f = F("sb", 24); w = d.textlength(t, font=f)
    d.rounded_rectangle([x, y, x + w + 40, y + 48], 24, fill=relleno, outline=NAR, width=3)
    d.text((x + 20, y + 24), t, font=f, fill=BLA, anchor="lm")


def degradado(im, y0, y1, alfa=255, color=(11, 15, 20), curva=1.4):
    g = Image.new("L", (1, 256), 0)
    for i in range(256):
        g.putpixel((0, i), int(alfa * min(1, (i / 255) ** curva * 1.15)))
    g = g.resize((W, max(1, y1 - y0))); capa = Image.new("RGB", (W, y1 - y0), color)
    im.paste(capa, (0, y0), g)


def cubrir(img, w, h, foco=(.5, .45)):
    r = max(w / img.width, h / img.height); img = img.resize((round(img.width * r), round(img.height * r)), Image.LANCZOS)
    x = int((img.width - w) * foco[0]); y = int((img.height - h) * foco[1])
    return img.crop((x, y, x + w, y + h))


def ilustracion_comic(esc, t, out):
    """Cuadro de una escena del motor de cómic, sin voz (tiempos falsos): ilustración original y gratuita."""
    from playwright.sync_api import sync_playwright
    dur = float(esc.pop("dur", 5)); esc.setdefault("say", "."); esc.setdefault("x", -700)
    h = {"id": "visual", "scenes": [esc], "sin_subtitulos": True}
    tm = {"total": dur + 1, "cuts": [0.0], "words": [{"i": 0, "t": ".", "v": ".", "a": dur - .2, "b": dur - .1}],
          "scenes": [{"i": 0, "start": 0, "end": dur, "sents": [{"start": 0, "end": dur, "text": ""}]}],
          "env": [0.0] * int((dur + 1) * 60), "ev": [{"titles": [], "sfx": []}]}
    with sync_playwright() as pw:
        br = pw.chromium.launch(args=["--disable-gpu", "--allow-file-access-from-files"]); pg = br.new_page(viewport={"width": 1080, "height": 1920})
        er = []; pg.on("pageerror", lambda e: er.append(str(e)))
        pg.add_init_script(f"window.STORY={json.dumps(h, ensure_ascii=False)};window.TIMING={json.dumps(tm)};")
        pg.goto(f"file://{ENGINE}/comic.html")
        try:
            pg.wait_for_function("window.READY===true", timeout=30000)
        except Exception:
            sys.exit("Error en la escena de cómic: " + "; ".join(er))
        b = base64.b64decode(pg.evaluate("t=>window.frame(t)", t)); br.close()
    im = Image.open(io.BytesIO(b)).convert("RGB"); im.save(os.path.join(out, "ilustracion.jpg"), quality=90)
    return im


def heroe(h, out, w, hh):
    i = h.get("imagen")
    if not i:
        return None
    if "comic" in i:
        src = ilustracion_comic(dict(i["comic"]), i.get("t", 2.4), out)
        src = src.crop(tuple(i.get("recorte", [24, 24, 1056, 1150])))
    else:
        src = Image.open(os.path.join(ROOT, i["archivo"])).convert("RGB")
    return cubrir(src, w, hh, tuple(i.get("foco", (.5, .45))))


def etiqueta_imagen(d, h, y):
    i = h.get("imagen") or {}
    t = {"ia": "ILUSTRACIÓN GENERADA CON IA", "ilustracion": "ILUSTRACIÓN", "recreacion": "RECREACIÓN ILUSTRATIVA"}.get(i.get("tipo", "ilustracion"), "")
    if i.get("credito"):
        t = (t + " · " if t else "") + i["credito"].upper()
    if t:
        f = F("sb", 18); w = d.textlength(t, font=f)
        d.rounded_rectangle([W - M - w - 24, y, W - M, y + 34], 8, fill="#0B0F14CC")
        d.text((W - M - 12, y + 17), t, font=f, fill=GRI, anchor="rm")


def marca(h):
    cfg = json.load(open(os.path.join(ROOT, "config", "visual.json"), encoding="utf-8"))
    return cfg["paginas"][h.get("pagina", cfg["default"])]


def pie(im, d, h):
    y = H - 92; mk = marca(h)
    d.line([(M, y), (W - M, y)], fill="#2A313C", width=2)
    f = F("xb", 22); txt = mk["nombre"]; tw = d.textlength(txt, font=f)
    if mk.get("logo"):
        logo = Image.open(os.path.join(ENGINE, "assets", mk["logo"])).convert("RGBA").resize((52, 52))
        im.paste(logo, (int(W - M - tw - 64), y + 20), logo)
    else:  # sin logo: punto de pulso naranja
        cx, cy = W - M - tw - 30, y + 46
        d.ellipse([cx - 11, cy - 11, cx + 11, cy + 11], fill=NAR)
    d.text((W - M, y + 46), txt, font=f, fill=BLA, anchor="rm")
    if h.get("fuente"):
        parrafo(d, h["fuente"], M, y + 32, W - 2 * M - tw - 110, F("rg", 20), GRI, maxl=1)


def construir(h, out):
    fmt = h.get("formato", "A").upper(); im = Image.new("RGB", (W, H), NEG); d = ImageDraw.Draw(im, "RGBA")
    cat = h.get("categoria", "IMPULSO REAL").upper(); tope = H - 120
    if fmt in ("A", "E", "G"):
        alto = {"A": 760, "E": 800, "G": 560}[fmt]; img = heroe(h, out, W, alto)
        if img:
            im.paste(img, (0, 0)); degradado(im, alto - 320, alto)
        d = ImageDraw.Draw(im, "RGBA"); chip(d, cat, M, M, relleno="#0B0F14B3"); etiqueta_imagen(d, h, M + 7)
        y = alto - (70 if fmt != "G" else 30)
        if fmt == "E":
            y = titular(d, h.get("pregunta") or h["titulo"], M, y, W - 2 * M, tope - y - 90, maxs=92)
            if h.get("sub"):
                parrafo(d, h["sub"], M, y + 16, W - 2 * M, F("rg", 30), GRI, maxl=2)
        else:
            reserva = 0 if fmt == "A" else 110 * len(h.get("datos", [])[:4])
            y = titular(d, h["titulo"], M, y, W - 2 * M, tope - y - reserva - (90 if h.get("sub") else 20), maxs=88 if fmt == "A" else 70)
            if h.get("sub"):
                y = parrafo(d, h["sub"], M, y + 12, W - 2 * M, F("rg", 30), GRI, maxl=2)
            if fmt == "G":
                y += 26
                for k, x in enumerate(h.get("datos", [])[:4]):
                    d.rounded_rectangle([M, y, M + 64, y + 64], 14, fill=NAR); d.text((M + 32, y + 32), str(k + 1), font=F("xb", 34), fill=NEG, anchor="mm")
                    parrafo(d, x["t"] if "n" not in x else f'{x["n"]} · {x["t"]}', M + 92, y + 4, W - 2 * M - 92, F("sb", 29), BLA, inter=1.2, maxl=2)
                    y += 104
    elif fmt == "D":
        img = heroe(h, out, W, H)
        if img:
            im.paste(img, (0, 0))
        degradado(im, 430, H, curva=.8); d = ImageDraw.Draw(im, "RGBA"); chip(d, cat, M, M, relleno="#0B0F14B3")
        if (h.get("imagen") or {}).get("tipo") in (None, "ilustracion"):
            h["imagen"]["tipo"] = "recreacion"
        etiqueta_imagen(d, h, M + 7)
        y = titular(d, h["titulo"], M, 760, W - 2 * M, 300, maxs=88)
        if h.get("sub"):
            parrafo(d, h["sub"], M, y + 14, W - 2 * M, F("rg", 31), GRI, maxl=3)
    elif fmt == "B":
        d.rectangle([0, 0, W, H], fill=NEG); chip(d, cat, M, M)
        y = titular(d, h["titulo"], M, M + 90, W - 2 * M, 330, maxs=84)
        datos = h.get("datos", [])[:4]; paso = (tope - y - 40) / max(1, len(datos)); y += 30
        for x in datos:
            d.line([(M, y), (W - M, y)], fill="#2A313C", width=2)
            fn = F("xb", 88); d.text((M, y + 18), x["n"], font=fn, fill=NAR)
            nx = M + max(260, d.textlength(x["n"], font=fn) + 36)
            parrafo(d, x["t"], nx, y + 30, W - M - nx, F("sb", 30), BLA, inter=1.22, maxl=3); y += paso
    elif fmt == "C":
        c = h["comparativa"]; chip(d, cat, M, M)
        y = titular(d, h["titulo"], M, M + 90, W - 2 * M, 300, maxs=80) + 30
        cx = [M + 380, M + 380 + (W - 2 * M - 380) / 2]; cw = (W - 2 * M - 380) / 2 - 12
        for k, lado in enumerate("ab"):
            d.rounded_rectangle([cx[k], y, cx[k] + cw, y + 76], 16, fill=NAR if k == 0 else NAR2)
            d.text((cx[k] + cw / 2, y + 38), c[lado].upper(), font=F("xb", 28), fill=NEG, anchor="mm")
        y += 100; filas = c.get("filas", [])[:5]; paso = (tope - y - 20) / max(1, len(filas))
        for fl in filas:
            d.rounded_rectangle([M, y, W - M, y + paso - 14], 14, fill=CAR)
            parrafo(d, fl["t"], M + 24, y + paso / 2 - 34, 340, F("sb", 27), GRI, inter=1.15, maxl=2)
            for k, lado in enumerate("ab"):
                gana = fl.get("gana") == lado
                parrafo(d, str(fl[lado]), cx[k] + 12, y + paso / 2 - 30, cw - 24, F("xb" if gana else "sb", 34 if gana else 30), NAR if gana else BLA, inter=1.1, maxl=2)
            y += paso
    elif fmt == "F":
        d.rectangle([0, 0, W, H], fill=CAR)
        glow = Image.new("RGB", (W, H), CAR); ImageDraw.Draw(glow).ellipse([W * .1, H * .08, W * .9, H * .6], fill="#3A2212")
        im.paste(glow.filter(ImageFilter.GaussianBlur(140)), (0, 0)); d = ImageDraw.Draw(im, "RGBA")
        masc = os.path.join(ENGINE, "assets", "carnero.png")
        if os.path.exists(masc):
            m = Image.open(masc).convert("RGBA"); m.thumbnail((520, 520)); im.paste(m, ((W - m.width) // 2, 120), m); y0 = 120 + m.height + 40
        else:
            d.text((M, 200), "“", font=F("xb", 220), fill=NAR); y0 = 430
        chip(d, cat, M, M)
        y = titular(d, h["frase"], M, y0, W - 2 * M, tope - y0 - 90, maxs=78)
        if h.get("autor"):
            d.text((M, y + 20), "— " + h["autor"], font=F("sb", 30), fill=NAR2)
    pie(im, ImageDraw.Draw(im, "RGBA"), h)
    return im


def main():
    path = sys.argv[1]; h = json.load(open(path, encoding="utf-8"))
    out = os.path.join(ROOT, "salida", h["id"]); os.makedirs(out, exist_ok=True)
    im = construir(h, out); jpg = os.path.join(out, h["id"] + ".jpg"); im.save(jpg, quality=92)
    dest = os.path.join(ROOT, "docs", "tarjetas"); os.makedirs(dest, exist_ok=True); shutil.copy(jpg, os.path.join(dest, h["id"] + ".jpg"))
    texto = (h.get("post", "") + "\n\n" + " ".join(h.get("hashtags", []))).strip()
    open(os.path.join(out, "post.txt"), "w", encoding="utf-8").write(texto + "\n")
    print("[visual]", jpg)


if __name__ == "__main__":
    main()
