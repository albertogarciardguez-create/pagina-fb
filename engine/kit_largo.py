#!/usr/bin/env python3
"""Genera el storyboard con tiempos reales, prompts de Veo por escena y capítulos de un video largo.
Uso: python3 engine/kit_largo.py largos/<id>.json  ->  kits/<id>/STORYBOARD.md
Requiere salida/<id>/timing.json (se crea con build_largo.py --preview o el render)."""
import json, re, math, sys, pathlib
p = pathlib.Path(sys.argv[1]); d = json.load(open(p)); sid = d["id"]
T = json.load(open(f"salida/{sid}/timing.json")); L = T["scenes"]; tot = T["total"]; S = d["scenes"]
ts = lambda s: f"{int(max(0,s)//60)}:{int(max(0,s)%60):02d}"
strip = lambda s: re.sub(r"</?em>", "", str(s))
VIS = {"phone": "Personaje geométrico (cabeza marfil, cuerpo amarillo, ojos y cejas animados) con celular; interfaz ficticia donde caen tarjetas; total a la derecha",
 "ink": "Ícono de línea que se dibuja en un dial giratorio; textos palabra por palabra", "chapter": "Número de capítulo gigante, dial giratorio y barrido naranja",
 "timeline": "Línea de tiempo con punto que avanza; cada hito se enciende al mencionarse", "split": "Pantalla dividida; elementos entran por columnas",
 "stats": "Contadores en anillos; cifras que suben", "eq": "Ecuación animada; resultado que cuenta hacia arriba con subrayado naranja",
 "bars": "Barras que crecen; la clave en naranja con brillo", "list": "Nodo central con cuatro tarjetas unidas por líneas con pulsos",
 "gente": "Dos personajes geométricos con etiqueta y frase, expresiones distintas", "route": "Mapa abstracto; ruta punteada que se traza con un punto brillante",
 "puntos": "Campo de puntos (tiendas) que se llena con contador; puntos naranjas marcan cierres", "duo": "Dos cajas unidas por flecha punteada con pulsos",
 "cal": "Calendario que se llena día a día; moneda en cada cobro", "quote": "Cita que se ilumina palabra por palabra", "step": "Paso numerado con lista", "end": "Flecha que se dibuja, pregunta final y botón SUSCRÍBETE"}
SFX = {"phone": "Ping por tarjeta", "eq": "Tick por término; moneda en el resultado", "chapter": "Golpe grave", "bars": "Tick por barra", "stats": "Tick por cifra",
 "list": "Tick por tarjeta", "route": "Tick por punto", "timeline": "Tick por hito", "puntos": "Tick al iniciar; golpe en cierres", "cal": "Moneda por cobro"}
VEO = {"phone": "a geometric character with a smartphone, fictional app cards popping in", "ink": "a single line-art icon drawing itself inside a rotating dial",
 "chapter": "a big chapter number inside a rotating tick-mark dial", "timeline": "a glowing timeline with milestones lighting up", "split": "a split-screen comparison board",
 "stats": "animated ring gauges filling up", "eq": "an animated equation with coins", "bars": "growing bar charts", "list": "four cards orbiting a central node",
 "gente": "two geometric characters with expressive eyes facing each other", "route": "a stylized map with a dotted route being drawn", "puntos": "thousands of small glowing dots filling a dark map",
 "duo": "two boxes connected by a pulsing dotted arrow", "cal": "a wall calendar flipping months with coins dropping", "end": "a closing card with a pulsing subscribe button"}
def screen(s):
    o = [strip(s[k]) for k in ("title", "kicker") if s.get(k)]
    if s["type"] == "chapter": o.append(f"CAPÍTULO {s['n']:02d} · {s['title']}")
    o += [strip(l["t"]) for l in s.get("lines", [])]
    o += [f"{q['y']} — {q['t']}" for q in s.get("points", []) if "t" in q]
    o += [f"{q['label']} ({q.get('sub','')})" for q in s.get("points", []) if "label" in q]
    for k in ("left", "right"):
        c = s.get(k)
        if isinstance(c, dict): o.append(f"{c.get('title') or c.get('role')}: " + (" / ".join(i["t"] for i in c["items"]) if c.get("items") else c.get("name", "")))
    if s["type"] == "eq": o += [" ".join(q.get("op") or q["t"] for q in r["items"]) for r in s["rows"]]
    if s["type"] == "stats": o += [f"{i['n']} {i['label']}" for i in s["items"]]
    if s["type"] == "bars": o.append(" · ".join(f"{i['l']}: {i['v']}" for i in s["items"]))
    if s["type"] == "list": o.append(s.get("center", "") + " → " + " · ".join(i["t"] for i in s["items"]))
    if s["type"] == "gente": o.append(" · ".join(f"{i['t']}: {i['sub']}" for i in s["items"]))
    if s["type"] == "phone": o.append(" · ".join(f"{i['app']} ${i['m']}" for i in s["items"]))
    if s["type"] == "puntos": o.append(f"{s.get('label','')} {s.get('total',''):,} · {s.get('sub','')}" + (f" · {s.get('rojosT')} {s.get('rojosL','')}" if s.get("rojosS") is not None else ""))
    if s["type"] == "end": o += [strip(s["q"]), "SUSCRÍBETE +"]
    if s.get("foot"): o.append(strip(s["foot"]))
    if s.get("fuente"): o.append(s["fuente"])
    return "<br>".join(o).replace("|", "/")
rows, veo = [], []
for i, s in enumerate(S):
    a = L[i]["start"]; b = L[i + 1]["start"] if i + 1 < len(L) else tot; n = max(1, math.ceil((b - a) / 8))
    rows.append(f"| {i+1} | {ts(a)}–{ts(b)} | {s['say']} | {screen(s)} | {VIS.get(s['type'],'')} | {SFX.get(s['type'],'Barrido (whoosh) de entrada')} |")
    veo.append(f"**Escena {i+1} · {ts(a)}–{ts(b)} · {n} clip{'s' if n>1 else ''} de 8 s** — `{VEO.get(s['type'],'motion graphics')}, illustrating: \"{strip(s.get('title') or s.get('kicker') or s['say'].split('.')[0])[:120]}\". Flat 2D documentary motion graphics, navy #172338 background, ivory #F6F3EB lines, orange #F47A38 and yellow #F5C84B accents, geometric characters with expressive eyes and eyebrows, no logos, no real brands, no readable text, slow smooth camera move, 16:9.`")
caps = ["0:00 " + d.get("youtube", {}).get("intro", "Intro")] + [f"{ts(L[i]['start']-.3)} {s['title']}" for i, s in enumerate(S) if s["type"] == "chapter"]
out = pathlib.Path(f"kits/{sid}"); out.mkdir(parents=True, exist_ok=True)
(out / "STORYBOARD.md").write_text(f"# Storyboard con tiempos reales · {d.get('youtube',{}).get('titulo',sid)}\nDuración: **{ts(tot)}**\n\n## Capítulos\n" + "\n".join(caps) +
 "\n\n| # | Tiempo | Narración exacta | Texto en pantalla, gráfico y fuente | Animación y cámara | Sonido |\n|---|---|---|---|---|---|\n" + "\n".join(rows) +
 "\n\nCámara en todas las escenas: zoom lento 3 % + golpe de 1.2 % por oración + deslizamiento de entrada; barrido naranja entre escenas; parallax de cuadrícula y partículas.\n\n## Prompts por escena para Gemini Veo (opcionales; gastan créditos de Gemini)\n" + "\n\n".join(veo) + "\n")
print(ts(tot)); print("\n".join(caps))
