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
BASE_URL = "https://albertogarciardguez-create.github.io/pagina-fb/cuadricula/"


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
    datos = {"id": st["id"], "n": j.get("n"), "titulo": j.get("titulo") or "Cuadrícula Señor Fútbol",
             "vidas": j.get("vidas", 5), "cols": grid["cols"], "rows": grid["rows"], "jugadores": j["jugadores"]}
    tpl = open(os.path.join(ROOT, "engine", "cuadricula.html"), encoding="utf-8").read()
    html = (tpl.replace("__DATOS__", json.dumps(datos, ensure_ascii=False).replace("</", "<\\/"))
               .replace("__OGTITLE__", datos["titulo"]))
    out = os.path.join(ROOT, "docs", "cuadricula")
    os.makedirs(out, exist_ok=True)
    for nombre in (f"{st['id']}.html", "index.html"):
        open(os.path.join(out, nombre), "w", encoding="utf-8").write(html)
    open(os.path.join(ROOT, "docs", ".nojekyll"), "w").close()
    print("juego listo:", os.path.join(out, f"{st['id']}.html"))
    print("enlace:", BASE_URL + f"{st['id']}.html")


if __name__ == "__main__":
    main()
