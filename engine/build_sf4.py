#!/usr/bin/env python3
"""Señor Fútbol 4.0 — plantillas gráficas deportivas (25 dic 2026, pedido de Alberto). 1080×1350, $0, sin mascota.

  python3 engine/build_sf4.py posts/<id>.json     # salida/<id>/<id>.jpg (+ copia en docs/tarjetas/) + post.txt

Plantillas ("plantilla"):
  resultado | medio_tiempo | gol   {local, visita, cl, cv, gl, gv, estado ("FINAL", "MEDIO TIEMPO", "GOL · 67'"),
                                    autores {l: ["Mbappé 23'"], v: [...]}, nota (consecuencia), proximo}
  ultima                            {titulo (con <em>), bajada, dato {n, l}}               (etiqueta roja ÚLTIMA HORA)
  fichaje                           {jugador, de, a, cde, ca, titulo, bajada, estado: "CONFIRMADO"}
  alineacion                        {equipo, c, formacion, lineas [[POR], [DEF…], [MED…], [DEL…]], dt}
  tabla                             {titulo, filas [{pos, t, pj, pts, hl, c}] (máx. 10), pie}
  destacado                         {nombre, equipo, c, stats [{n, l}] (máx. 3), oficial: true|false, partido}
  comparativa                       {l {t, c}, r {t, c}, filas [{label, l, r, mejor: "l"|"r"}] (máx. 5), titulo}
  agenda                            {fecha, items [{h, partido, liga}] (máx. 7)}
  — Series de Señor Fútbol (29 dic 2026, agentes/SF-SERIES.md) —
  debate                            {pregunta (<em>), opciones [{t, arg, c}] (2–3; arg = argumento con dato verificado)}
  sentencia                         {frase (<em>; opinión editorial), contexto (hechos verificados)}   sello OPINIÓN automático
  var                               {partido, minuto, jugada, decision, regla (texto de la regla IFAB), veredicto (opinión)}
  portada                           {fecha, principal {titulo (<em>), bajada}, secundarias [{tag, t}] (máx. 4)}
  humor                             {arriba, abajo (<em>), contexto (el hecho real, verificado)}       sin burlas a personas
  once_aficion = alineacion con etiqueta «EL ONCE DE LA AFICIÓN» (lineas, formacion, equipo = "SEÑOR FÚTBOL", dt opcional)
  etiqueta (opcional) cambia la etiqueta blanca (p. ej. «MARCADOR FINAL», «CARA A CARA», «MERCADO CALIENTE»).
  sello (opcional, cualquier plantilla): "CONFIRMADO" | "RUMOR" | "OPINIÓN" → sello arriba a la derecha.
Comunes: id, liga (chip), fuente (obligatoria si hay datos), actualizado ("26 dic · 1:45 p. m."), post, hashtags, sources.
Identidad SF: negro #0B0D10, verde lima #C4F52B, blanco cálido #F2F1EB, rojo #FF3B30 solo para ÚLTIMA HORA/EN VIVO.
Bebas Neue en titulares y números; Montserrat/Inter en textos. Colores de los clubes solo como barras o bloques: nunca escudos ni logos.
"""
import json, os, re, shutil, sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter

ENGINE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(ENGINE)
W, H, M = 1080, 1350, 64
NEG, LIMA, BL, ROJO, GRIS, PANEL = "#0B0D10", "#C4F52B", "#F2F1EB", "#FF3B30", "#8C929C", "#161A20"
FT = {"bb": "BebasNeue-Regular.ttf", "xb": "Montserrat-ExtraBold.ttf", "b": "Montserrat-SemiBold.ttf", "i": "Inter-Regular.otf", "is": "Inter-SemiBold.otf"}
ETQ = {"resultado": "RESULTADO FINAL", "medio_tiempo": "MEDIO TIEMPO", "gol": "¡GOL!", "ultima": "ÚLTIMA HORA", "fichaje": "FICHAJE",
       "alineacion": "ALINEACIÓN OFICIAL", "tabla": "TABLA", "destacado": "JUGADOR DESTACADO", "comparativa": "CARA A CARA", "agenda": "AGENDA DEL DÍA",
       "debate": "EL DEBATE", "sentencia": "LA SENTENCIA DEL DÍA", "var": "EL VAR DE SEÑOR FÚTBOL", "portada": "LA PORTADA DEL DÍA",
       "humor": "HUMOR DE LA JORNADA", "once_aficion": "EL ONCE DE LA AFICIÓN"}


def F(k, s):
    return ImageFont.truetype(os.path.join(ENGINE, "fonts", FT[k]), int(s))


def rgb(c):
    c = c.lstrip("#"); return tuple(int(c[i:i + 2], 16) for i in (0, 2, 4))


def tw(d, s, f):
    return d.textlength(s, font=f)


def fit(d, s, k, z, maxw, minz=24):
    while z > minz and tw(d, s, F(k, z)) > maxw:
        z -= 2
    return F(k, z)


def ctext(d, s, cx, cy, f, c):
    d.text((cx, cy), s, font=f, fill=c, anchor="mm")


def fondo(h):
    im = Image.new("RGB", (W, H), NEG); c1, c2 = h.get("colores") or [h.get("cl", "#1E4FB0"), h.get("cv", "#C8204A")]
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    d.polygon([(0, 0), (760, 0), (0, 900)], fill=rgb(c1) + (120,)); d.polygon([(W, H), (300, H), (W, 520)], fill=rgb(c2) + (120,))
    lay = lay.filter(ImageFilter.GaussianBlur(120)); im.paste(lay, (0, 0), lay)
    ln = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(ln)
    for k in range(9):  # líneas de velocidad, tenues
        x = 80 + k * 130; d.line([(x, 0), (x - 420, H)], fill=((255, 255, 255) if k % 3 else rgb(LIMA)) + (22,), width=3)
    im.paste(ln, (0, 0), ln)
    return im


def cabecera(d, h, etq, rojo=False):
    d.rectangle([M, 54, M + 12, 118], fill=LIMA); d.text((M + 30, 86), "SEÑOR FÚTBOL", font=F("bb", 64), fill=BL, anchor="lm")
    if h.get("liga"):
        f = F("xb", 26); w = tw(d, h["liga"], f) + 40; d.rounded_rectangle([W - M - w, 62, W - M, 110], 10, fill=LIMA); ctext(d, h["liga"], W - M - w / 2, 87, f, NEG)
    f = F("xb", 34); w = tw(d, etq, f) + 56; c = ROJO if rojo else BL
    d.rounded_rectangle([M, 150, M + w, 212], 10, fill=c); ctext(d, etq, M + w / 2, 182, f, BL if rojo else NEG)
    if h.get("actualizado"):
        d.text((M + w + 22, 182), h["actualizado"], font=F("is", 26), fill=GRIS, anchor="lm")


def pie(d, h):
    d.line([(M, H - 96), (W - M, H - 96)], fill=(60, 64, 72), width=2)
    if h.get("fuente"):
        d.text((M, H - 58), h["fuente"], font=F("i", 26), fill=GRIS, anchor="lm")
    d.text((W - M, H - 58), "SEÑOR FÚTBOL", font=F("bb", 40), fill=LIMA, anchor="rm")


def titular(d, txt, x, y, maxw, z=104, minz=56, maxl=3):
    """Texto con <em>…</em> en lima; envuelve por palabras. Devuelve la y final."""
    partes = re.split(r"(<em>.*?</em>)", txt); toks = []
    for p in partes:
        em = p.startswith("<em>"); p = re.sub(r"</?em>", "", p)
        toks += [(w, em) for w in p.split()]
    while True:
        f = F("bb", z); sp = tw(d, " ", f); ls, cur, cw = [], [], 0
        for w, em in toks:
            ww = tw(d, w, f)
            if cur and cw + sp + ww > maxw:
                ls.append(cur); cur, cw = [], 0
            cur.append((w, em, ww)); cw += (sp if len(cur) > 1 else 0) + ww
        if cur:
            ls.append(cur)
        if len(ls) <= maxl or z <= minz:
            break
        z -= 4
    for ln in ls:
        xx = x
        for w, em, ww in ln:
            d.text((xx, y), w, font=f, fill=LIMA if em else BL); xx += ww + sp
        y += int(z * 0.98)
    return y


def marcador(im, d, h):
    y0 = 300; d.rounded_rectangle([M, y0, W - M, y0 + 470], 28, fill=PANEL)
    est = h.get("estado") or ETQ[h["plantilla"]]; f = F("xb", 30); w = tw(d, est, f) + 44; viva = "VIVO" in est or "GOL" in est
    d.rounded_rectangle([W / 2 - w / 2, y0 - 26, W / 2 + w / 2, y0 + 26], 10, fill=ROJO if viva else LIMA); ctext(d, est, W / 2, y0, f, BL if viva else NEG)
    for cx, n, c in ((W / 2 - 230, h["local"], h.get("cl", LIMA)), (W / 2 + 230, h["visita"], h.get("cv", BL))):
        d.rounded_rectangle([cx - 190, y0 + 64, cx + 190, y0 + 80], 6, fill=c)
        ctext(d, n, cx, y0 + 130, fit(d, n, "bb", 72, 380), BL)
    ctext(d, f"{h['gl']}", W / 2 - 150, y0 + 285, F("bb", 260), BL); ctext(d, "-", W / 2, y0 + 275, F("bb", 150), GRIS); ctext(d, f"{h['gv']}", W / 2 + 150, y0 + 285, F("bb", 260), BL)
    au = h.get("autores", {})
    for cx, side in ((W / 2 - 230, "l"), (W / 2 + 230, "v")):
        for k, a in enumerate(au.get(side, [])[:3]):
            ctext(d, a, cx, y0 + 410 + k * 36, fit(d, a, "is", 30, 360), BL)
    y = y0 + 520
    if h.get("nota"):
        y = titular(d, h["nota"], M, y, W - 2 * M, 78, 48, 3) + 10
    if h.get("proximo"):
        f = F("is", 30); t = "PRÓXIMO: " + h["proximo"]; w = tw(d, t, f) + 40; d.rounded_rectangle([M, y + 10, M + w, y + 66], 10, fill=PANEL); d.text((M + 20, y + 38), t, font=f, fill=BL, anchor="lm")


def ultima(im, d, h):
    y = titular(d, h["titulo"], M, 290, W - 2 * M, 118, 64, 4)
    if h.get("bajada"):
        f = F("is", 34); y += 20
        for ln in envolver(d, h["bajada"], f, W - 2 * M)[:3]:
            d.text((M, y), ln, font=f, fill=BL); y += 48
    if h.get("dato"):
        y += 40; dn = str(h["dato"]["n"]); ctext(d, dn, W / 2, y + 130, fit(d, dn, "bb", 300, W - 2 * M), LIMA)
        l = h["dato"].get("l", ""); f = F("xb", 32); w = tw(d, l, f) + 50; d.rounded_rectangle([W / 2 - w / 2, y + 270, W / 2 + w / 2, y + 330], 10, fill=PANEL); ctext(d, l, W / 2, y + 300, f, BL)


def envolver(d, s, f, maxw):
    ls, cur = [], ""
    for w in s.split():
        if cur and tw(d, cur + " " + w, f) > maxw:
            ls.append(cur); cur = w
        else:
            cur = (cur + " " + w).strip()
    return ls + ([cur] if cur else [])


def fichaje(im, d, h):
    ctext(d, h["jugador"], W / 2, 330, fit(d, h["jugador"], "bb", 150, W - 2 * M), BL)
    y = 450
    for cx, n, c in ((270, h["de"], h.get("cde", GRIS)), (W - 270, h["a"], h.get("ca", LIMA))):
        d.rounded_rectangle([cx - 200, y, cx + 200, y + 170], 22, fill=PANEL); d.rounded_rectangle([cx - 200, y, cx + 200, y + 18], 8, fill=c)
        ctext(d, n, cx, y + 98, fit(d, n, "bb", 70, 360), BL)
    d.polygon([(470, y + 70), (590, y + 70), (590, y + 40), (640, y + 85), (590, y + 130), (590, y + 100), (470, y + 100)], fill=LIMA)
    if h.get("estado"):
        f = F("xb", 40); w = tw(d, h["estado"], f) + 60; d.rounded_rectangle([W / 2 - w / 2, y + 210, W / 2 + w / 2, y + 280], 12, outline=LIMA, width=5); ctext(d, h["estado"], W / 2, y + 245, f, LIMA)
    yy = y + 330
    if h.get("titulo"):
        yy = titular(d, h["titulo"], M, yy, W - 2 * M, 80, 48, 3)
    if h.get("bajada"):
        for ln in envolver(d, h["bajada"], F("is", 32), W - 2 * M)[:3]:
            d.text((M, yy + 10), ln, font=F("is", 32), fill=BL); yy += 46


def alineacion(im, d, h):
    x0, y0, x1, y1 = M, 300, W - M, 1170
    d.rounded_rectangle([x0, y0, x1, y1], 24, fill="#12351F"); d.rounded_rectangle([x0, y0, x1, y1], 24, outline=(255, 255, 255), width=3)
    d.line([(x0, y0 + 40), (x1, y0 + 40)], fill=(255, 255, 255, 60), width=1)
    d.rectangle([W / 2 - 200, y1 - 150, W / 2 + 200, y1], outline=(255, 255, 255), width=3); ym = (y0 + y1) / 2; d.line([(x0, ym), (x1, ym)], fill=(255, 255, 255), width=2); d.ellipse([W / 2 - 100, ym - 100, W / 2 + 100, ym + 100], outline=(255, 255, 255), width=3)
    ls = h["lineas"]; n = len(ls); c = h.get("c", LIMA)
    for k, ln in enumerate(ls):
        y = y1 - 90 - k * (y1 - y0 - 160) / max(1, n - 1)
        for j, nom in enumerate(ln):
            x = x0 + (x1 - x0) * (j + 1) / (len(ln) + 1)
            d.ellipse([x - 30, y - 30, x + 30, y + 30], fill=c, outline=NEG, width=4)
            ctext(d, nom, x, y + 56, fit(d, nom, "xb", 26, (x1 - x0) / (len(ln) + 1) - 6), BL)
    d.text((M, 262), f"{h['equipo']} · {h.get('formacion', '')}", font=F("bb", 50), fill=BL, anchor="lm")
    if h.get("dt"):
        d.text((W - M, 262), "DT: " + h["dt"], font=F("is", 28), fill=GRIS, anchor="rm")


def tabla(im, d, h):
    d.text((M, 270), h.get("titulo", ""), font=F("bb", 70), fill=BL, anchor="lm")
    d.text((W - M - 150, 330), "PJ", font=F("xb", 24), fill=GRIS, anchor="mm"); d.text((W - M - 50, 330), "PTS", font=F("xb", 24), fill=GRIS, anchor="mm")
    y = 360; rows = h["filas"][:10]; rh = min(84, int(760 / max(1, len(rows))))
    for r in rows:
        hl = r.get("hl"); d.rounded_rectangle([M, y, W - M, y + rh - 10], 12, fill=LIMA if hl else PANEL); c = NEG if hl else BL
        d.text((M + 40, y + (rh - 10) / 2), str(r["pos"]), font=F("bb", 52), fill=NEG if hl else GRIS, anchor="mm")
        d.rounded_rectangle([M + 80, y + 14, M + 90, y + rh - 24], 4, fill=r.get("c", NEG if hl else LIMA))
        d.text((M + 112, y + (rh - 10) / 2), r["t"], font=fit(d, r["t"], "bb", 52, 600), fill=c, anchor="lm")
        if "pj" in r:
            d.text((W - M - 150, y + (rh - 10) / 2), str(r["pj"]), font=F("bb", 48), fill=c, anchor="mm")
        d.text((W - M - 50, y + (rh - 10) / 2), str(r["pts"]), font=F("bb", 58), fill=c, anchor="mm"); y += rh
    if h.get("pie_tabla"):
        d.text((M, y + 20), h["pie_tabla"], font=F("is", 28), fill=GRIS)


def destacado(im, d, h):
    c = h.get("c", LIMA); d.rounded_rectangle([M, 270, W - M, 560], 28, fill=PANEL); d.rounded_rectangle([M, 270, M + 18, 560], 8, fill=c)
    ctext(d, h["nombre"], W / 2, 380, fit(d, h["nombre"], "bb", 140, W - 2 * M - 60), BL)
    ctext(d, h.get("equipo", "") + (" · " + h["partido"] if h.get("partido") else ""), W / 2, 480, fit(d, h.get("equipo", ""), "is", 34, W - 2 * M - 60), GRIS)
    st = h.get("stats", [])[:3]; n = max(1, len(st))
    for k, s in enumerate(st):
        cx = M + (W - 2 * M) * (k + .5) / n; ctext(d, str(s["n"]), cx, 740, fit(d, str(s["n"]), "bb", 230, (W - 2 * M) / n - 20), LIMA)
        for j, ln in enumerate(envolver(d, s["l"], F("xb", 28), (W - 2 * M) / n - 30)[:2]):
            ctext(d, ln, cx, 880 + j * 38, F("xb", 28), BL)
    if not h.get("oficial"):
        f = F("is", 26); t = "Selección editorial de Señor Fútbol"; d.text((W / 2, 1010), t, font=f, fill=GRIS, anchor="mm")


def comparativa(im, d, h):
    if h.get("titulo"):
        d.text((M, 270), h["titulo"], font=F("bb", 64), fill=BL, anchor="lm")
    y0 = 330
    for cx, s in ((300, h["l"]), (W - 300, h["r"])):
        d.rounded_rectangle([cx - 230, y0, cx + 230, y0 + 120], 18, fill=PANEL); d.rounded_rectangle([cx - 230, y0, cx + 230, y0 + 14], 6, fill=s.get("c", LIMA))
        ctext(d, s["t"], cx, y0 + 70, fit(d, s["t"], "bb", 64, 420), BL)
    ctext(d, "VS", W / 2, y0 + 64, F("bb", 60), LIMA)
    y = y0 + 160
    for f in h["filas"][:5]:
        d.rounded_rectangle([M, y, W - M, y + 128], 16, fill=PANEL)
        ctext(d, f["label"].upper(), W / 2, y + 64, fit(d, f["label"].upper(), "xb", 26, 380), GRIS)
        ctext(d, str(f["l"]), 230, y + 66, F("bb", 96), LIMA if f.get("mejor") == "l" else BL); ctext(d, str(f["r"]), W - 230, y + 66, F("bb", 96), LIMA if f.get("mejor") == "r" else BL); y += 146


def agenda(im, d, h):
    d.text((M, 270), h.get("fecha", ""), font=F("bb", 70), fill=BL, anchor="lm"); y = 340; its = h["items"][:7]; rh = min(118, int(820 / max(1, len(its))))
    for it in its:
        d.rounded_rectangle([M, y, W - M, y + rh - 14], 16, fill=PANEL); d.rounded_rectangle([M, y, M + 190, y + rh - 14], 16, fill=LIMA)
        ctext(d, it["h"], M + 95, y + (rh - 14) / 2, fit(d, it["h"], "bb", 56, 170), NEG)
        d.text((M + 220, y + (rh - 14) / 2 - (14 if it.get("liga") else 0)), it["partido"], font=fit(d, it["partido"], "bb", 54, 680), fill=BL, anchor="lm")
        if it.get("liga"):
            d.text((M + 220, y + (rh - 14) / 2 + 30), it["liga"], font=F("is", 24), fill=GRIS, anchor="lm")
        y += rh
    d.text((M, y + 14), "Hora de Ciudad Juárez", font=F("is", 26), fill=GRIS)


def bloque_texto(d, s, x, y, f, c, maxw, maxl=4, lh=None):
    lh = lh or int(f.size * 1.4)
    for ln in envolver(d, s, f, maxw)[:maxl]:
        d.text((x, y), ln, font=f, fill=c); y += lh
    return y


def debate(im, d, h):
    y = titular(d, h["pregunta"], M, 270, W - 2 * M, 104, 60, 3) + 30
    ops = h["opciones"][:3]; n = len(ops); alto = (H - 150 - y - 20 * (n - 1)) / n; alto = min(alto, 280)
    for k, o in enumerate(ops):
        c = o.get("c", LIMA); y1 = y + alto
        d.rounded_rectangle([M, y, W - M, y1], 22, fill=PANEL); d.rounded_rectangle([M, y, M + 16, y1], 8, fill=c)
        letra = "ABC"[k]; d.ellipse([M + 44, y + 30, M + 124, y + 110], fill=c); ctext(d, letra, M + 84, y + 72, F("bb", 64), NEG)
        d.text((M + 150, y + 70), o["t"], font=fit(d, o["t"], "bb", 66, W - 2 * M - 190), fill=BL, anchor="lm")
        if o.get("arg"):
            bloque_texto(d, o["arg"], M + 150, y + 112, F("is", 28), GRIS, W - 2 * M - 190, max(1, int((alto - 118) // 38)), 38)
        y = y1 + 20


def sentencia(im, d, h):
    d.text((M - 6, 250), "\u201c", font=F("bb", 260), fill=LIMA)
    y = titular(d, h["frase"], M, 470, W - 2 * M, 120, 64, 5) + 30
    d.rectangle([M, y, M + 140, y + 10], fill=LIMA); y += 50
    if h.get("contexto"):
        bloque_texto(d, h["contexto"], M, y, F("is", 34), BL, W - 2 * M, 5, 48)


def var(im, d, h):
    f = F("xb", 30); t = (h.get("partido", "") + ("  ·  " + h["minuto"] if h.get("minuto") else "")).upper()
    d.text((M, 262), t, font=fit(d, t, "xb", 30, W - 2 * M), fill=GRIS, anchor="lm")
    y = titular(d, h["jugada"], M, 300, W - 2 * M, 84, 52, 3) + 24
    for lab, txt, c in (("LA DECISIÓN", h.get("decision"), BL), ("LO QUE DICE LA REGLA", h.get("regla"), BL), ("NUESTRO VEREDICTO · OPINIÓN", h.get("veredicto"), LIMA)):
        if not txt:
            continue
        ls = envolver(d, txt, F("is", 32), W - 2 * M - 60)[:4]; alto = 76 + 44 * len(ls)
        d.rounded_rectangle([M, y, W - M, y + alto], 18, fill=PANEL); d.text((M + 30, y + 22), lab, font=F("xb", 24), fill=c)
        yy = y + 62
        for ln in ls:
            d.text((M + 30, yy), ln, font=F("is", 32), fill=BL); yy += 44
        y += alto + 18


def portada(im, d, h):
    if h.get("fecha"):
        d.text((M, 262), h["fecha"].upper(), font=F("xb", 30), fill=GRIS, anchor="lm")
    pr = h["principal"]; y = titular(d, pr["titulo"], M, 300, W - 2 * M, 124, 70, 3) + 10
    if pr.get("bajada"):
        y = bloque_texto(d, pr["bajada"], M, y, F("is", 34), BL, W - 2 * M, 3, 46) + 10
    sec = h.get("secundarias", [])[:4]
    if sec:
        n = len(sec); alto = min(150, (H - 130 - y - 16 * n) / n)
        for it in sec:
            d.rounded_rectangle([M, y, W - M, y + alto], 16, fill=PANEL)
            tag = it.get("tag", ""); ft = F("xb", 24); wt = tw(d, tag, ft) + 30 if tag else 0
            if tag:
                d.rounded_rectangle([M + 24, y + alto / 2 - 22, M + 24 + wt, y + alto / 2 + 22], 8, fill=LIMA); ctext(d, tag, M + 24 + wt / 2, y + alto / 2, ft, NEG)
            ls = envolver(d, it["t"], F("b", 32), W - 2 * M - wt - 70)[:2]; yy = y + alto / 2 - (len(ls) - 1) * 21
            for ln in ls:
                d.text((M + 48 + wt, yy), ln, font=F("b", 32), fill=BL, anchor="lm"); yy += 42
            y += alto + 16


def humor(im, d, h):
    ls = envolver(d, h["arriba"], F("xb", 50), W - 2 * M - 80)[:4]; y1 = 270 + 70 + 66 * len(ls)
    d.rounded_rectangle([M, 270, W - M, y1], 26, fill=PANEL)
    y = 300
    for ln in ls:
        ctext(d, ln, W / 2, y + 40, F("xb", 50), BL); y += 66
    y = titular(d, h["abajo"], M, y1 + 50, W - 2 * M, 120, 64, 4) + 20
    if h.get("contexto"):
        f = F("is", 28); t = "El dato real: " + h["contexto"]
        bloque_texto(d, t, M, max(y, H - 290), f, GRIS, W - 2 * M, 3, 40)


def sello(d, h):
    t = h["sello"].upper(); c = {"CONFIRMADO": LIMA, "RUMOR": "#FFB020"}.get(t, BL)
    f = F("xb", 28); w = tw(d, t, f) + 44; x1 = W - M; y = 150
    d.rounded_rectangle([x1 - w, y, x1, y + 58], 10, outline=c, width=4); ctext(d, t, x1 - w / 2, y + 29, f, c)


PL = {"resultado": marcador, "medio_tiempo": marcador, "gol": marcador, "ultima": ultima, "fichaje": fichaje, "alineacion": alineacion,
      "tabla": tabla, "destacado": destacado, "comparativa": comparativa, "agenda": agenda,
      "debate": debate, "sentencia": sentencia, "var": var, "portada": portada, "humor": humor, "once_aficion": alineacion}


def construir(h, out):
    pl = h["plantilla"]; im = fondo(h); d = ImageDraw.Draw(im)
    cabecera(d, h, h.get("etiqueta") or ETQ[pl], rojo=pl in ("ultima", "gol") or "VIVO" in (h.get("estado") or ""))
    PL[pl](im, d, h)
    if pl in ("sentencia",) and not h.get("sello"):
        h["sello"] = "OPINIÓN"
    if h.get("sello"):
        sello(d, h)
    pie(d, h); im.save(out, quality=93)


def main():
    path = sys.argv[1]; h = json.load(open(path, encoding="utf-8")); sid = h["id"]
    out = os.path.join(ROOT, "salida", sid); os.makedirs(out, exist_ok=True); jpg = os.path.join(out, sid + ".jpg")
    construir(h, jpg)
    os.makedirs(os.path.join(ROOT, "docs", "tarjetas"), exist_ok=True); shutil.copy(jpg, os.path.join(ROOT, "docs", "tarjetas", sid + ".jpg"))
    post = (h.get("post", "") + ("\n\n" + " ".join(h.get("hashtags", [])) if h.get("hashtags") else "")).strip()
    open(os.path.join(out, "post.txt"), "w", encoding="utf-8").write(post + "\n")
    print(jpg)


if __name__ == "__main__":
    main()
