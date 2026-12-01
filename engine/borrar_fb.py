#!/usr/bin/env python3
"""Borra publicaciones de Facebook por ID (p. ej. duplicados). Lo corre el workflow borrar-fb.yml con los secretos.

  python3 engine/borrar_fb.py senorfutbol 123,456

Protección: nunca borra un ID que esté guardado en cola/estado/ (esas son las publicaciones buenas).
"""
import glob, json, os, sys, urllib.parse
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import redes

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PREF = {"senorfutbol": "SF", "impulsoreal": "IR"}


def main():
    pagina, ids = sys.argv[1], [i.strip() for i in sys.argv[2].split(",") if i.strip()]
    page_id, token = os.environ[f"{PREF[pagina]}_FB_PAGE_ID"], os.environ[f"{PREF[pagina]}_FB_TOKEN"]
    buenos = set()
    for f in glob.glob(os.path.join(ROOT, "cola", "estado", "*.json")):
        fb = json.load(open(f, encoding="utf-8")).get("redes", {}).get("facebook", {})
        if fb.get("id"):
            buenos.add(str(fb["id"]))
    q = urllib.parse.quote(token)
    fallas = 0
    for i in ids:
        if i in buenos:
            print("NO se borra (está en cola/estado, es la buena):", i)
            continue
        hecho = False
        for obj in (i, f"{page_id}_{i}"):
            try:
                r = redes.http("DELETE", f"{redes.GRAPH}/{obj}?access_token={q}")
                if r.get("success") is True or r.get("_texto", "").strip() == "true":
                    print("borrado:", obj)
                    hecho = True
                    break
                print("respuesta rara para", obj, r)
            except Exception as e:
                print("no se pudo con", obj, "->", str(e)[:200])
        fallas += not hecho
    sys.exit(1 if fallas else 0)


if __name__ == "__main__":
    main()
