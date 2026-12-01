#!/usr/bin/env python3
"""Limpia los textos de YouTube antes de hacer commit (los mismos filtros que usa el publicador).

  python3 engine/textos_youtube.py diorama/<historia>.json cola/<id>.json ...
  python3 engine/textos_youtube.py --todo        # todas las historias y la cola

En cada historia corrige redes_textos.youtube.titulo y .descripcion; en cada cola/<id>.json, "titulo":
  - quita "Título:", la numeración "1." y todos los hashtags del título (solo deja " #Shorts" al final de los Shorts)
  - corta a 90 caracteres sin partir palabras
  - en la descripción quita los "#" sueltos, los hashtags genéricos (#viral, #videoviral, #shortvideo…) y los repetidos;
    deja máximo 4 del tema
Además avisa (AVISO) si una historia de la cola ya se mandó a YouTube con otro id: YouTube castiga lo repetido.
"""
import glob, json, os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "engine"))
import publicador as P  # noqa: E402


def reemplazar(ruta, cambios):
    """Cambia solo esos textos dentro del archivo, sin reformatear el resto del JSON."""
    s = open(ruta, encoding="utf-8").read()
    for viejo, nuevo in cambios:
        for ascii_ in (False, True):
            v = json.dumps(viejo, ensure_ascii=ascii_)
            if v in s:
                s = s.replace(v, json.dumps(nuevo, ensure_ascii=ascii_), 1)
                break
        else:
            raise ValueError(f"no encontré el texto «{viejo[:40]}» tal cual en el archivo")
    json.loads(s)
    with open(ruta, "w", encoding="utf-8") as f:
        f.write(s)


def historia(ruta):
    d = json.load(open(ruta, encoding="utf-8"))
    yt = (d.get("redes_textos") or {}).get("youtube")
    if not isinstance(yt, dict):
        return False
    short = d.get("formato") != "horizontal" and not ruta.startswith(os.path.join(ROOT, "largos"))
    nuevo = {**yt, "titulo": P.limpiar_titulo(yt.get("titulo", ""), short), "descripcion": P.limpiar_hashtags(yt.get("descripcion", ""))}
    if nuevo == yt:
        return False
    reemplazar(ruta, [(yt.get(k, ""), nuevo[k]) for k in ("titulo", "descripcion") if yt.get(k, "") != nuevo[k]])
    que = f"título «{yt.get('titulo', '')}» → «{nuevo['titulo']}»" if nuevo["titulo"] != yt.get("titulo") else "hashtags de la descripción"
    print(f"{os.path.relpath(ruta, ROOT)}: {que}")
    return True


def cola(ruta, todos):
    d = json.load(open(ruta, encoding="utf-8"))
    d.setdefault("id", os.path.basename(ruta)[:-5])
    cambio = False
    if d.get("titulo"):
        h = P.leer_historia(d) if d.get("historia") else {}
        t = P.limpiar_titulo(d["titulo"], P.es_short(d, h))
        if t != d["titulo"]:
            print(f"{os.path.relpath(ruta, ROOT)}: «{d['titulo']}» → «{t}»")
            reemplazar(ruta, [(d["titulo"], t)])
            cambio = True
    if "youtube" in d.get("redes", []):
        base, short = P.base_historia(d.get("historia")), P.es_short(d)
        for o in todos:
            if o["id"] < d["id"] and "youtube" in o.get("redes", []) and P.base_historia(o.get("historia")) == base and P.es_short(o) == short:
                print(f"AVISO {d['id']}: la historia ya iba a YouTube en {o['id']}. Quita \"youtube\" de \"redes\" o cambia la historia.")
                break
    return cambio


def main():
    args = sys.argv[1:]
    if not args or args == ["-h"] or args == ["--help"]:
        print(__doc__)
        return
    if args == ["--todo"]:
        args = sorted(glob.glob(os.path.join(ROOT, "diorama", "*.json")) + glob.glob(os.path.join(ROOT, "stories", "*.json"))
                      + glob.glob(os.path.join(ROOT, "anime", "*.json")) + glob.glob(os.path.join(ROOT, "largos", "*.json"))
                      + glob.glob(os.path.join(ROOT, "cola", "*.json")))
    todos = list(P.items())
    n = 0
    for a in args:
        ruta = os.path.abspath(a)
        try:
            n += cola(ruta, todos) if os.path.dirname(ruta) == os.path.join(ROOT, "cola") else historia(ruta)
        except Exception as e:
            print(f"AVISO {a}: no pude revisarlo ({e})")
    print(f"listo: {n} archivo(s) corregido(s)")


if __name__ == "__main__":
    main()
