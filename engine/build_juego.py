#!/usr/bin/env python3
"""Genera el juego interactivo "Cuadrícula" de Señor Fútbol a partir de una historia con escena `grid`.

Uso:  python3 engine/build_juego.py stories/<historia>.json
Sale: docs/cuadricula/<id>.html (enlace fijo de ese juego) y docs/cuadricula/index.html (el más reciente).
GitHub Pages publica la carpeta docs/ en https://albertogarciardguez-create.github.io/pagina-fb/

La historia necesita un bloque "juego":
  {"n": 1, "titulo": "Cuadrícula Señor Fútbol #1", "vidas": 5,
   "jugadores": [{"n": "Alexis Vega", "ap": "VEGA", "alias": ["vega"], "celdas": ["A2", "B2"]}, ...]}
`celdas` = TODAS las casillas que ese jugador cumple (verificado: ojo con las condiciones de columna, p. ej. "Jugó en Europa").
Cada casilla debe tener al menos un jugador.
"""
import json, os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
# Dirección pública (config/juego.json). Nunca la de GitHub Pages: lleva el nombre de Alberto.
BASE_URL = (json.load(open(os.path.join(ROOT, "config", "juego.json"), encoding="utf-8")).get("base_url") or "").rstrip("/")
BASE_URL = (BASE_URL + "/cuadricula/") if BASE_URL else "./"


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


def main():
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    ruta = sys.argv[1]
    st = json.load(open(ruta, encoding="utf-8"))
    grid = next((s for s in st.get("scenes", []) if s.get("type") == "grid" and s.get("cols")), None)
    j = st.get("juego")
    if not grid or not j:
        sys.exit("La historia necesita una escena grid con cols/rows y un bloque 'juego'.")
    celdas = {f"{c}{r}" for c in "ABC" for r in (1, 2, 3)}
    cubiertas = set()
    for p in j["jugadores"]:
        malas = set(p["celdas"]) - celdas
        if malas:
            sys.exit(f"{p['n']}: casillas inválidas {malas}")
        cubiertas |= set(p["celdas"])
    if celdas - cubiertas:
        sys.exit(f"Casillas sin respuesta: {sorted(celdas - cubiertas)}")
    cola = next((json.load(open(os.path.join(ROOT, "cola", f), encoding="utf-8")).get("id")
                 for f in sorted(os.listdir(os.path.join(ROOT, "cola"))) if f.endswith(".json")
                 and json.load(open(os.path.join(ROOT, "cola", f), encoding="utf-8")).get("historia", "").endswith(os.path.basename(ruta))), None)
    url = BASE_URL + f"{st['id']}.html"
    datos = {"id": st["id"], "url": url if url.startswith("http") else None, "cola": cola, "n": j.get("n"), "titulo": j.get("titulo") or "Cuadrícula Señor Fútbol",
             "vidas": j.get("vidas", 5), "cols": grid["cols"], "rows": grid["rows"], "jugadores": j["jugadores"]}
    tpl = open(os.path.join(ROOT, "engine", "cuadricula.html"), encoding="utf-8").read()
    html = (tpl.replace("__DATOS__", json.dumps(datos, ensure_ascii=False).replace("</", "<\\/"))
               .replace("__OGTITLE__", datos["titulo"] + ": ¿llenas las 9?")
               .replace("__URL__", url).replace("__IMG__", BASE_URL + f"{st['id']}.png"))
    out = os.path.join(ROOT, "docs", "cuadricula")
    os.makedirs(out, exist_ok=True)
    for nombre in (f"{st['id']}.html", "index.html"):
        open(os.path.join(out, nombre), "w", encoding="utf-8").write(html)
    open(os.path.join(ROOT, "docs", ".nojekyll"), "w").close()
    tarjeta(os.path.join(out, f"{st['id']}.html"), os.path.join(out, f"{st['id']}.png"))
    if not cola:
        print("AVISO: no encontré el cola/*.json de esta historia; crea la cola y vuelve a correr esto para que el botón abra el reel.")
    print("juego listo:", os.path.join(out, f"{st['id']}.html"))
    print("enlace:", BASE_URL + f"{st['id']}.html")


if __name__ == "__main__":
    main()
