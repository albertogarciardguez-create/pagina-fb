#!/usr/bin/env python3
"""Genera los juegos interactivos de Señor Fútbol a partir de una historia de reel.

Uso:  python3 engine/build_juego.py stories/<historia>.json
Sale: docs/<tipo>/<id>.html (enlace fijo), docs/<tipo>/index.html (el más reciente) y docs/<tipo>/<id>.png
(tarjeta de vista previa para Facebook). Netlify publica docs/ en la dirección de config/juego.json.
Córrelo DESPUÉS de crear el cola/*.json (así el botón «Pegar mi resultado en el video» abre el reel).

Bloque "juego" de la historia según "tipo":
- "cuadricula" (def.): necesita una escena grid con cols/rows.
    {"n": 1, "titulo": "...", "vidas": 5, "jugadores": [{"n", "ap", "alias", "celdas": TODAS las casillas que cumple}]}
- "trayectoria": {"tipo": "trayectoria", "n": 1, "titulo": "...",
    "rondas": [{"n": "Rafael Márquez", "alias": ["rafa marquez"], "pista_final": "...",
                "clubes": [{"club": "ATLAS", "anio": 1996, "prestamo": false, "c": "#C8102E", "c2": "#000000", "rayas": true}]}],
    "nombres": ["otros jugadores para el autocompletado (solo nombres)"]}
- "once": {"tipo": "once", "n": 1, "titulo": "...", "sub": "...", "pregunta": "...",
    "clubes": {"chivas": {"t": "CHIVAS", "c": "#C8102E", "c2": "#FFFFFF", "rayas": true, "emoji": "🔴"}},
    "jugadores": [{"n", "ap", "club": clave de clubes, "pos": "POR|DEF|MED|DEL", "dato"}]}   (mín. 1 POR, 4 DEF, 3 MED, 3 DEL)
"""
import json, os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
# Dirección pública (config/juego.json). Nunca la de GitHub Pages: lleva el nombre de Alberto.
BASE = (json.load(open(os.path.join(ROOT, "config", "juego.json"), encoding="utf-8")).get("base_url") or "").rstrip("/")
OG = {"cuadricula": ("¿llenas las 9?", "Llena las 9 casillas: un jugador que cumpla su fila y su columna. ¿Cuántas sacas?"),
      "trayectoria": ("¿quién es?", "Adivina al jugador solo con las camisetas de su carrera. Entre menos necesites, más puntos."),
      "once": ("arma el tuyo", "Elige un jugador por posición y compara tu once con el de los demás.")}


def tarjeta(html, png):
    """Imagen 1200x630 que muestra Facebook al compartir el link (og:image)."""
    from playwright.sync_api import sync_playwright
    f = os.path.join(ROOT, "engine", "fonts")
    css = (f"@font-face{{font-family:Anton;src:url(file://{f}/anton-latin-400-normal.woff2)}}"
           f"@font-face{{font-family:'Barlow Condensed';font-weight:600;src:url(file://{f}/barlow-condensed-latin-600-normal.woff2)}}"
           f"@font-face{{font-family:'Barlow Condensed';font-weight:800;src:url(file://{f}/barlow-condensed-latin-800-normal.woff2)}}")
    with sync_playwright() as p:
        b = p.chromium.launch()
        pg = b.new_page(viewport={"width": 1200, "height": 630})
        pg.route("**/fonts.googleapis.com/**", lambda r: r.abort())
        pg.route("**/raw.githubusercontent.com/**", lambda r: r.abort())
        pg.goto(f"file://{html}#card")
        pg.add_style_tag(content=css)
        pg.evaluate("document.fonts.ready")
        pg.wait_for_timeout(600)
        pg.screenshot(path=png)
        b.close()


def validar_cuadricula(st, j):
    grid = next((s for s in st.get("scenes", []) if s.get("type") == "grid" and s.get("cols")), None)
    if not grid:
        sys.exit("La Cuadrícula necesita una escena grid con cols/rows.")
    celdas = {f"{c}{r}" for c in "ABC" for r in (1, 2, 3)}
    cubiertas = set()
    for p in j["jugadores"]:
        malas = set(p["celdas"]) - celdas
        if malas:
            sys.exit(f"{p['n']}: casillas inválidas {malas}")
        cubiertas |= set(p["celdas"])
    if celdas - cubiertas:
        sys.exit(f"Casillas sin respuesta: {sorted(celdas - cubiertas)}")
    return {"vidas": j.get("vidas", 5), "cols": grid["cols"], "rows": grid["rows"], "jugadores": j["jugadores"]}


def validar_trayectoria(st, j):
    for r in j["rondas"]:
        if not r.get("clubes") or len(r["clubes"]) < 3:
            sys.exit(f"{r.get('n')}: necesita al menos 3 clubes")
    return {"rondas": j["rondas"], "nombres": j.get("nombres", [])}


def validar_once(st, j):
    cuenta = {}
    for p in j["jugadores"]:
        if p["club"] not in j["clubes"]:
            sys.exit(f"{p['n']}: club '{p['club']}' no está en 'clubes'")
        cuenta[p["pos"]] = cuenta.get(p["pos"], 0) + 1
    for pos, mn in (("POR", 1), ("DEF", 4), ("MED", 3), ("DEL", 3)):
        if cuenta.get(pos, 0) < mn:
            sys.exit(f"Faltan jugadores de {pos}: hay {cuenta.get(pos, 0)}, mínimo {mn}")
    return {"clubes": j["clubes"], "jugadores": j["jugadores"], "sub": j.get("sub"), "pregunta": j.get("pregunta")}


def main():
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    ruta = sys.argv[1]
    st = json.load(open(ruta, encoding="utf-8"))
    j = st.get("juego")
    if not j:
        sys.exit("La historia necesita un bloque 'juego'.")
    tipo = j.get("tipo", "cuadricula")
    extra = {"cuadricula": validar_cuadricula, "trayectoria": validar_trayectoria, "once": validar_once}[tipo](st, j)
    cola = None
    for f in sorted(os.listdir(os.path.join(ROOT, "cola"))):
        if f.endswith(".json"):
            c = json.load(open(os.path.join(ROOT, "cola", f), encoding="utf-8"))
            if c.get("historia", "").endswith(os.path.basename(ruta)):
                cola = c.get("id")
    base = f"{BASE}/{tipo}/" if BASE else "./"
    url = base + f"{st['id']}.html"
    titulo = j.get("titulo") or "Señor Fútbol"
    datos = {"id": st["id"], "url": url if url.startswith("http") else None, "cola": cola, "n": j.get("n"), "titulo": titulo, **extra}
    og = (f'<meta property="og:title" content="{titulo}: {OG[tipo][0]}">\n'
          f'<meta property="og:description" content="{OG[tipo][1]}">\n'
          f'<meta property="og:type" content="website">\n<meta property="og:url" content="{url}">\n'
          f'<meta property="og:image" content="{base}{st["id"]}.png">\n'
          '<meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">\n'
          '<meta name="twitter:card" content="summary_large_image">')
    tpl = open(os.path.join(ROOT, "engine", f"{tipo}.html"), encoding="utf-8").read()
    comun = open(os.path.join(ROOT, "engine", "juego_base.html"), encoding="utf-8").read()
    css = comun.split("<!--CSS-->")[1].split("<!--JS-->")[0]
    js = comun.split("<!--JS-->")[1]
    html = (tpl.replace("__BASE_CSS__", css).replace("__BASE_JS__", js).replace("__OG__", og)
               .replace("__OGTITLE__", f"{titulo}: {OG[tipo][0]}").replace("__URL__", url).replace("__IMG__", f"{base}{st['id']}.png")
               .replace("__DATOS__", json.dumps(datos, ensure_ascii=False).replace("</", "<\\/")))
    out = os.path.join(ROOT, "docs", tipo)
    os.makedirs(out, exist_ok=True)
    for nombre in (f"{st['id']}.html", "index.html"):
        open(os.path.join(out, nombre), "w", encoding="utf-8").write(html)
    open(os.path.join(ROOT, "docs", ".nojekyll"), "w").close()
    tarjeta(os.path.join(out, f"{st['id']}.html"), os.path.join(out, f"{st['id']}.png"))
    if not cola:
        print("AVISO: no encontré el cola/*.json de esta historia; crea la cola y vuelve a correr esto para que el botón abra el reel.")
    print("juego listo:", os.path.join(out, f"{st['id']}.html"))
    print("enlace:", url)


if __name__ == "__main__":
    main()
