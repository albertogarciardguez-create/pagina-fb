#!/usr/bin/env python3
"""Infografías de la marca personal de Alberto García (LinkedIn / Facebook personal).

    python3 engine/build_infografia_ag.py personal/ejemplos/<id>.json   ->  salida/<id>/<id>.png (2160x2700)

Esquema (ver personal/ejemplos/):
{
  "id": "2026-12-02-ag-tema",
  "pill": "NOTICIA · IA Y VENTAS · MÉXICO",          # etiqueta dorada de arriba
  "titulo": "La IA ya no solo recomienda.<br><em>Ya arma el carrito.</em>",   # <em> = dorado, <br> = salto
  "sub": "Una línea de contexto.",
  "bloques": [
    {"tipo": "pasos",    "titulo": "¿QUÉ HACE?", "items": [{"icono": "box", "texto": "..."}]},                 # 3-4
    {"tipo": "datos",    "titulo": "LOS NÚMEROS", "items": [{"icono": "up", "n": "135 → 902", "texto": "...", "nota": "..."}]},  # 2-4
    {"tipo": "lectura",  "titulo": "MI LECTURA COMO DIRECTOR COMERCIAL", "items": ["<b>Idea.</b> Explicación."]},  # 2-3
    {"tipo": "tarjetas", "items": [{"icono": "tag", "titulo": "...", "sintoma": "...", "accion": "..."}]},     # 4 (2x2)
    {"tipo": "agenda",   "titulo": "...", "items": [{"tiempo": "0–5", "unidad": "MIN", "icono": "flag", "titulo": "...", "texto": "..."}]},
    {"tipo": "reglas",   "titulo": "3 REGLAS", "items": ["...", "...", "..."]},
    {"tipo": "frase",    "texto": "Vender más no sirve si cada venta <em>deja menos.</em>"},
    {"tipo": "pregunta", "texto": "¿...?"}
  ],
  "fuente": "Fuente: Infobae · 1 de diciembre de 2026",   # opcional (obligatoria en noticias)
  "firma": {"nombre": "ALBERTO GARCÍA", "cargo": "Director Comercial · Consultor en estrategia comercial"}  # opcional
}
Íconos: robot box truck cart card up down ticket globe pie check chat tag puzzle clock coins drop target alert
users flag bulb chip rocket car money doc shield lock cloud phone building handshake search gear bolt calendar.
Si el contenido no cabe, reduce la escala del cuerpo (hasta 84%) y, si aun así no cabe, imprime AVISO y sale con código 3.
"""
import html, json, pathlib, sys

from playwright.sync_api import sync_playwright

RAIZ = pathlib.Path(__file__).resolve().parent.parent
FUENTES = RAIZ / "engine" / "fonts"

CSS = """
@font-face{font-family:MontAG;font-weight:800;src:url('FONTS/Montserrat-ExtraBold.ttf')}
@font-face{font-family:MontAG;font-weight:600 700;src:url('FONTS/Montserrat-SemiBold.ttf')}
@font-face{font-family:MontAG;font-weight:400 500;src:url('FONTS/Montserrat-Regular.ttf')}
:root{--navy:#0B1F3A;--blue:#1D5FD1;--sky:#E8F0FD;--gold:#F0A933;--green:#17996A;--red:#D64545;--ink:#14213D;--dim:#5B6679;--line:#DCE3EE;--bg:#F3F6FA;--M:MontAG,Montserrat,sans-serif;--I:Inter,'DejaVu Sans',sans-serif}
*{margin:0;padding:0;box-sizing:border-box}
body{width:1080px;height:1350px;background:var(--bg);font-family:var(--I);color:var(--ink);overflow:hidden;position:relative}
.hd{background:var(--navy);color:#fff;padding:40px 60px 34px;position:relative;overflow:hidden}
.hd:after{content:"";position:absolute;right:-120px;top:-120px;width:420px;height:420px;border-radius:50%;border:2px solid rgba(255,255,255,.08);box-shadow:0 0 0 60px rgba(255,255,255,.03)}
.pill{display:inline-block;font:700 19px var(--M);letter-spacing:2.5px;color:var(--gold);border:2px solid var(--gold);border-radius:40px;padding:8px 20px}
h1{font:800 58px/1.06 var(--M);margin-top:20px;letter-spacing:-1px}h1 em{font-style:normal;color:var(--gold)}
.sub{font:500 24px/1.35 var(--I);color:#C9D4E5;margin-top:14px}
.wrap{padding:28px 60px 0}
.lbl{font:800 21px var(--M);letter-spacing:2px;color:var(--blue);margin:0 0 16px;display:flex;align-items:center;gap:12px}
.lbl:after{content:"";flex:1;height:2px;background:var(--line)}
.sec{margin-bottom:20px}
.card{background:#fff;border:1.5px solid var(--line);border-radius:18px}
svg.i{width:100%;height:100%;stroke:currentColor;fill:none;stroke-width:2.2;stroke-linecap:round;stroke-linejoin:round}
.ic{width:62px;height:62px;border-radius:50%;background:var(--sky);color:var(--blue);display:flex;align-items:center;justify-content:center;padding:14px;flex:none}
.ok{width:34px;height:34px;border-radius:50%;background:var(--green);color:#fff;padding:7px;flex:none;display:inline-block}
.steps{display:flex;gap:10px}.st{flex:1;padding:14px 12px;text-align:center;position:relative}
.st .ic{margin:0 auto 12px}.st p{font:600 19px/1.3 var(--I)}.st .n{position:absolute;top:10px;left:12px;font:800 16px var(--M);color:var(--gold)}
.grid{display:grid;grid-template-columns:1fr 1fr;gap:14px}.sc{display:flex;gap:18px;align-items:center;padding:14px 20px}
.sc b{display:block;font:800 40px var(--M);color:var(--navy);letter-spacing:-.5px}.sc p{font:600 18px/1.25 var(--I)}.sc small{font:500 15.5px var(--I);color:var(--dim)}
.rd{padding:6px 24px}.rd div{display:flex;gap:16px;align-items:center;padding:9px 0;font:400 19.5px/1.35 var(--I);border-bottom:1px solid var(--line)}.rd div:last-child{border:0}
.g2{display:grid;grid-template-columns:1fr 1fr;gap:18px}.fg{padding:20px 22px 18px;position:relative}
.fg .top{display:flex;gap:16px;align-items:center;margin-bottom:12px}.fg .ic{background:#FDECEC;color:var(--red)}
.fg h3{font:800 27px/1.15 var(--M);color:var(--navy);padding-right:48px}.fg .n{position:absolute;right:20px;top:14px;font:800 34px var(--M);color:#DCE4F0}
.k{font:800 15px var(--M);letter-spacing:1.5px;margin-bottom:4px}.k.r{color:var(--red)}.k.g{color:var(--green)}
.fg p{font:400 19px/1.33 var(--I);margin-bottom:10px}.fg p:last-child{margin:0}
.row{display:flex;gap:22px;align-items:stretch;margin-bottom:14px}
.tm{width:132px;flex:none;background:var(--navy);color:#fff;border-radius:16px;display:flex;flex-direction:column;align-items:center;justify-content:center}
.tm b{font:800 32px var(--M)}.tm span{font:600 15px var(--I);color:var(--gold);letter-spacing:1.5px}
.row .card{flex:1;display:flex;gap:20px;align-items:center;padding:20px 24px}
.row h3{font:800 26px var(--M);color:var(--navy);margin-bottom:6px}.row p{font:400 19.5px/1.35 var(--I);color:#2A3550}
.rules{display:flex;gap:12px}.rules div{flex:1;background:var(--sky);border-radius:14px;padding:16px 14px;display:flex;gap:10px;align-items:center;font:700 18.5px/1.25 var(--I);color:var(--navy)}
.rules .ok{width:30px;height:30px;padding:6px}
.big{margin:4px 0 20px;text-align:center;font:800 29px/1.2 var(--M);color:var(--navy)}.big em{font-style:normal;color:var(--blue)}
.q{margin-bottom:20px;background:var(--blue);color:#fff;border-radius:16px;padding:16px 24px;display:flex;align-items:center;gap:20px;font:700 26px/1.3 var(--M)}
.q .ic{background:rgba(255,255,255,.16);color:#fff}
.src{font:500 16px var(--I);color:var(--dim);margin-top:-6px}
.ft{position:absolute;left:0;right:0;bottom:0;height:118px;background:var(--navy);color:#fff;display:flex;align-items:center;padding:0 60px;gap:20px}
.mono{width:70px;height:70px;border-radius:50%;border:3px solid var(--gold);display:flex;align-items:center;justify-content:center;font:800 27px var(--M)}
.who b{display:block;font:800 25px var(--M);letter-spacing:1px}.who span{font:500 19px var(--I);color:#AFC0DA}
.cta{margin-left:auto;text-align:right;font:700 21px var(--M);color:var(--gold)}.cta span{display:block;font:500 17px var(--I);color:#AFC0DA;margin-top:4px}
"""

ICONOS = {
 "robot": '<rect x="5" y="8" width="14" height="11" rx="3"/><path d="M12 4v4M9 13h.01M15 13h.01M9.5 16h5M3 13v2M21 13v2"/><circle cx="12" cy="3.5" r="1"/>',
 "box": '<path d="M3 7l9-4 9 4-9 4-9-4z"/><path d="M3 7v10l9 4 9-4V7M12 11v10"/>',
 "truck": '<path d="M2 6h11v10H2zM13 9h4l4 4v3h-8"/><circle cx="6" cy="18" r="2"/><circle cx="17" cy="18" r="2"/>',
 "cart": '<path d="M3 4h2l2.5 11h11L21 7H6.2"/><circle cx="9" cy="19" r="1.6"/><circle cx="17" cy="19" r="1.6"/>',
 "card": '<rect x="2.5" y="5" width="19" height="14" rx="2.5"/><path d="M2.5 10h19M6 15h4"/>',
 "up": '<path d="M3 17l6-6 4 4 8-8"/><path d="M15 7h6v6"/>',
 "down": '<path d="M3 7l6 6 4-4 8 8"/><path d="M15 17h6v-6"/>',
 "ticket": '<path d="M3 8a2 2 0 002-2h14a2 2 0 002 2v2a2 2 0 000 4v2a2 2 0 01-2 2H5a2 2 0 01-2-2v-2a2 2 0 000-4z"/><path d="M12 9v6"/>',
 "globe": '<circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3c3 3.5 3 14.5 0 18M12 3c-3 3.5-3 14.5 0 18"/>',
 "pie": '<path d="M12 3v9h9a9 9 0 11-9-9z"/><path d="M15 3.5A9 9 0 0120.5 9H15z"/>',
 "check": '<path d="M5 12.5l4.5 4.5L19 7.5"/>',
 "chat": '<path d="M4 5h16v11H9l-5 4z"/><path d="M8 10h8"/>',
 "tag": '<path d="M3 12V4h8l10 10-8 8z"/><circle cx="7.5" cy="8.5" r="1.4"/>',
 "puzzle": '<path d="M5 8h3a2 2 0 114 0h3v3a2 2 0 110 4v3H5v-3a2 2 0 100-4z"/>',
 "clock": '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3.5 2"/>',
 "coins": '<ellipse cx="9" cy="7" rx="6" ry="2.6"/><path d="M3 7v4c0 1.4 2.7 2.6 6 2.6s6-1.2 6-2.6V7"/><path d="M9 13.6v3.8c0 1.4 2.7 2.6 6 2.6s6-1.2 6-2.6v-4c0-1.4-2.7-2.6-6-2.6"/>',
 "drop": '<path d="M12 3s6 7 6 11a6 6 0 01-12 0c0-4 6-11 6-11z"/>',
 "target": '<circle cx="12" cy="12" r="9"/><circle cx="12" cy="12" r="5"/><circle cx="12" cy="12" r="1.2"/>',
 "alert": '<path d="M12 3l10 18H2z"/><path d="M12 10v5M12 18h.01"/>',
 "users": '<circle cx="9" cy="8" r="3.2"/><path d="M3 20c0-3.3 2.7-6 6-6s6 2.7 6 6"/><circle cx="17" cy="9" r="2.6"/><path d="M16.5 14c2.7.2 4.5 2.6 4.5 5.5"/>',
 "flag": '<path d="M5 21V4M5 4h11l-2 4 2 4H5"/>',
 "bulb": '<path d="M9 18h6M10 21h4M12 3a6 6 0 00-3.5 10.9c.6.5 1 1.2 1 2.1h5c0-.9.4-1.6 1-2.1A6 6 0 0012 3z"/>',
 "chip": '<rect x="6" y="6" width="12" height="12" rx="2"/><rect x="9.5" y="9.5" width="5" height="5"/><path d="M9 2v4M15 2v4M9 18v4M15 18v4M2 9h4M2 15h4M18 9h4M18 15h4"/>',
 "rocket": '<path d="M12 2c3 2 5 6 5 10l-2 4H9l-2-4c0-4 2-8 5-10z"/><circle cx="12" cy="10" r="1.8"/><path d="M9 16l-2 4 3-1M15 16l2 4-3-1"/>',
 "car": '<path d="M3 16v-4l2-5h14l2 5v4H3z"/><path d="M3 12h18"/><circle cx="7.5" cy="16.5" r="1.8"/><circle cx="16.5" cy="16.5" r="1.8"/>',
 "money": '<rect x="2.5" y="6" width="19" height="12" rx="2"/><circle cx="12" cy="12" r="2.8"/><path d="M6 9.5v.01M18 14.5v.01"/>',
 "doc": '<path d="M6 2.5h8l4 4v15H6z"/><path d="M14 2.5v4h4M9 12h6M9 16h6"/>',
 "shield": '<path d="M12 3l8 3v6c0 4.5-3.4 8-8 9-4.6-1-8-4.5-8-9V6z"/><path d="M8.5 12l2.5 2.5 4.5-5"/>',
 "lock": '<rect x="5" y="10.5" width="14" height="10" rx="2"/><path d="M8 10.5V7a4 4 0 018 0v3.5"/>',
 "cloud": '<path d="M7 18a4.5 4.5 0 01-.6-9A6 6 0 0118 9.5a4.3 4.3 0 01-.5 8.5z"/>',
 "phone": '<rect x="7" y="2.5" width="10" height="19" rx="2.5"/><path d="M11 18.5h2"/>',
 "building": '<path d="M4 21V5l8-3v19M12 8h8v13M2 21h20M7 8v.01M7 12v.01M7 16v.01M16 12v.01M16 16v.01"/>',
 "handshake": '<path d="M2 11l4-4 4 2 3-2 3 1 6 5"/><path d="M6 7v6l5 5 2-1 2 1 3-3-4-4"/><path d="M11 18l-2-2"/>',
 "search": '<circle cx="10.5" cy="10.5" r="6.5"/><path d="M15.5 15.5L21 21"/>',
 "gear": '<circle cx="12" cy="12" r="3.2"/><path d="M12 2v3M12 19v3M2 12h3M19 12h3M4.9 4.9l2.1 2.1M17 17l2.1 2.1M4.9 19.1L7 17M17 7l2.1-2.1"/>',
 "bolt": '<path d="M13 2L4 14h7l-1 8 9-12h-7z"/>',
 "calendar": '<rect x="3" y="5" width="18" height="16" rx="2"/><path d="M3 10h18M8 3v4M16 3v4"/>',
}


def ic(nombre):
    return f'<svg class="i" viewBox="0 0 24 24">{ICONOS.get(nombre, ICONOS["bulb"])}</svg>'


def lbl(t):
    return f'<div class="lbl">{t}</div>' if t else ""


def bloque(b):
    t, it = b["tipo"], b.get("items", [])
    if t == "pasos":
        return f'<div class="sec">{lbl(b.get("titulo"))}<div class="steps">' + "".join(
            f'<div class="card st"><span class="n">{i+1}</span><div class="ic">{ic(x["icono"])}</div><p>{x["texto"]}</p></div>'
            for i, x in enumerate(it)) + "</div></div>"
    if t == "datos":
        return f'<div class="sec">{lbl(b.get("titulo"))}<div class="grid">' + "".join(
            f'<div class="card sc"><div class="ic">{ic(x["icono"])}</div><div><b>{x["n"]}</b><p>{x["texto"]}</p>'
            f'<small>{x.get("nota", "")}</small></div></div>' for x in it) + "</div></div>"
    if t == "lectura":
        return f'<div class="sec">{lbl(b.get("titulo"))}<div class="card rd">' + "".join(
            f'<div><span class="ok">{ic("check")}</span><span>{x}</span></div>' for x in it) + "</div></div>"
    if t == "tarjetas":
        return f'<div class="sec">{lbl(b.get("titulo"))}<div class="g2">' + "".join(
            f'<div class="card fg"><span class="n">{i+1:02d}</span><div class="top"><div class="ic">{ic(x["icono"])}</div><h3>{x["titulo"]}</h3></div>'
            f'<div class="k r">{x.get("etiqueta1", "SÍNTOMA")}</div><p>{x["sintoma"]}</p>'
            f'<div class="k g">{x.get("etiqueta2", "QUÉ HACER")}</div><p>{x["accion"]}</p></div>' for i, x in enumerate(it)) + "</div></div>"
    if t == "agenda":
        return f'<div class="sec">{lbl(b.get("titulo"))}' + "".join(
            f'<div class="row"><div class="tm"><b>{x["tiempo"]}</b><span>{x.get("unidad", "MIN")}</span></div>'
            f'<div class="card"><div class="ic">{ic(x["icono"])}</div><div><h3>{x["titulo"]}</h3><p>{x["texto"]}</p></div></div></div>'
            for x in it) + "</div>"
    if t == "reglas":
        return f'<div class="sec">{lbl(b.get("titulo"))}<div class="rules">' + "".join(
            f'<div><span class="ok">{ic("check")}</span>{x}</div>' for x in it) + "</div></div>"
    if t == "frase":
        return f'<div class="big">{b["texto"]}</div>'
    if t == "pregunta":
        return f'<div class="q"><div class="ic">{ic("chat")}</div>{b["texto"]}</div>'
    raise SystemExit(f"tipo de bloque desconocido: {t}")


def construir(h):
    f = h.get("firma", {})
    nombre = f.get("nombre", "ALBERTO GARCÍA").upper()
    cargo = f.get("cargo", "Director Comercial · Consultor en estrategia comercial")
    cuerpo = "".join(bloque(b) for b in h["bloques"])
    sub = f'<p class="sub">{h["sub"]}</p>' if h.get("sub") else ""
    if h.get("fuente"):
        cuerpo += f'<div class="src">{html.escape(h["fuente"])}</div>'
    pie = (f'<div class="ft"><div class="mono">AG</div><div class="who"><b>{nombre}</b><span>{cargo}</span></div>'
           f'<div class="cta">{h.get("cta", "¿HABLAMOS?")}<span>{h.get("cta_sub", "Escríbeme por mensaje")}</span></div></div>')
    css = CSS.replace("FONTS/", FUENTES.as_uri() + "/")
    return (f'<!doctype html><html><head><meta charset="utf-8"><style>{css}</style></head><body>'
            f'<div class="hd"><span class="pill">{h["pill"]}</span><h1>{h["titulo"]}</h1>'
            f'{sub}</div>'
            f'<div class="wrap">{cuerpo}</div>{pie}</body></html>')


MIDE = """() => {const f=document.querySelector('.ft'), w=document.querySelector('.wrap');
  let fondo=0; w.querySelectorAll('*').forEach(e=>{const r=e.getBoundingClientRect(); if(r.height) fondo=Math.max(fondo,r.bottom)});
  const ancho=[...document.querySelectorAll('h1,.wrap *')].some(e=>e.scrollWidth>e.clientWidth+2 && getComputedStyle(e).overflow!=='visible');
  return {sobra: Math.round(f.getBoundingClientRect().top - 16 - fondo), ancho}}"""


def main():
    if len(sys.argv) < 2:
        raise SystemExit(__doc__)
    ruta = pathlib.Path(sys.argv[1]).resolve()
    h = json.loads(ruta.read_text())
    out = RAIZ / "salida" / h["id"]
    out.mkdir(parents=True, exist_ok=True)
    pagina = out / f'{h["id"]}.html'
    pagina.write_text(construir(h))
    codigo = 0
    with sync_playwright() as p:
        nav = p.chromium.launch()
        pg = nav.new_page(viewport={"width": 1080, "height": 1350}, device_scale_factor=2)
        pg.goto(pagina.as_uri())
        pg.wait_for_timeout(400)
        escala = 1.0
        m = pg.evaluate(MIDE)
        while m["sobra"] < 0 and escala > 0.84:
            escala = round(escala - 0.02, 2)
            pg.evaluate(f"document.querySelector('.wrap').style.zoom='{escala}'")
            m = pg.evaluate(MIDE)
        if m["sobra"] < 0:
            print(f"AVISO: no cabe; faltan {-m['sobra']} px. Recorta texto o quita un bloque.")
            codigo = 3
        elif escala < 1:
            print(f"(cuerpo reducido al {int(escala*100)}% para que quepa)")
        png = out / f'{h["id"]}.png'
        pg.screenshot(path=str(png))
        nav.close()
    print(png)
    sys.exit(codigo)


if __name__ == "__main__":
    main()
