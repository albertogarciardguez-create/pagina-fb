#!/usr/bin/env python3
"""Producción local sin Claude: renderiza los videos de la cola de un día.

Uso (en la Mac o cualquier computadora con el repositorio y `bash setup.sh`):
    python3 engine/producir.py                 # hoy (hora de Ciudad Juárez)
    python3 engine/producir.py 2026-12-09      # otro día
    python3 engine/producir.py --todo          # también re-renderiza lo que ya tiene MP4

Toma cada cola/<id>.json de ese día con motor "diorama", corre build_diorama.py (voz, animación, música,
subtítulos, post.txt) y deja todo en salida/<id-historia>/. Los guiones los escribe el agente programado
(o una persona); este script solo produce. Para publicar, el push a main ya lo hace GitHub Actions.
"""
import datetime, glob, json, os, subprocess, sys, time

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def hoy():
    try:
        from zoneinfo import ZoneInfo
        return datetime.datetime.now(ZoneInfo("America/Ciudad_Juarez")).strftime("%Y-%m-%d")
    except Exception:
        return datetime.date.today().isoformat()


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    dia, todo = (args[0] if args else hoy()), "--todo" in sys.argv
    items = []
    for p in sorted(glob.glob(os.path.join(ROOT, "cola", "*.json"))):
        c = json.load(open(p, encoding="utf-8"))
        if str(c.get("hora", "")).startswith(dia) and c.get("motor") == "diorama":
            items.append(c)
    if not items:
        print(f"No hay videos de motor diorama en cola/ para {dia}."); return
    for c in items:
        hist = os.path.join(ROOT, c["historia"]); hid = json.load(open(hist, encoding="utf-8"))["id"]
        mp4 = os.path.join(ROOT, "salida", hid, f"{hid}.mp4")
        if os.path.exists(mp4) and not todo:
            print(f"✓ ya existe {os.path.relpath(mp4, ROOT)}"); continue
        t0 = time.time(); print(f"→ {c['id']} ({c.get('hora')})")
        r = subprocess.run([sys.executable, os.path.join(ROOT, "engine", "build_diorama.py"), hist], cwd=ROOT)
        print(("✓" if r.returncode == 0 else "✗ falló"), f"{c['id']} en {time.time() - t0:.0f} s")


if __name__ == "__main__":
    main()
