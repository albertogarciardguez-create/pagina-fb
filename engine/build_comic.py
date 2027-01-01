#!/usr/bin/env python3
"""Presentador de cómic editorial (2D, cuerpo completo, lip sync). Voz gratis de Microsoft con tiempos reales por palabra; $0.

  python3 engine/build_comic.py comic/<id>.json --preview    # hoja salida/<id>/revision.png
  python3 engine/build_comic.py comic/<id>.json              # MP4 1080×1920 a 30 fps + post.txt

Escena: say; fondo [papel, banda]; rayos; x (dónde se para, 540 = centro); cam [{x,y,z, <tiempo>, corte, dur}]; fuente; marca;
  gestos [{<tiempo>, g, cara, yaw (−1 izq … 1 der), lean, dur, x (camina hasta), I/D: [x,y,mano] o {"ancla": id, "mano", "off"}}];
  graficos [{k, id, <tiempo>, hasta, capa: atras|frente, …}]: titulo, barra, informe, empresas, numero, habilidades, robot, golpe;
  y genéricos: cartel {t, l, w, h, c}, sello {t}, regalos {cajas}, arbol {deco, apaga}, corona {cae, cy}, castillo, nacimiento (campos en engine/comic.html, sobre cada uno);
  hogar y espacio: fuego, luna, marcax {tipo: ok|no}, apagador {off}, contacto {clavijas, chispa}, calefactor, regadera, metro {w, t}, ovni, sonda {haz}, helio {burbuja, rayos, filamento, remolino, cola, zoom, borroso, nitido}. navidad y dinero (18 dic): santa {traje, cambia, saco}, obispo, trineo, marco {t, l, hijo}, banco {t}, credito, votos {a, b, segundo}, curva {pts, min, max, meta, tn}, casa {candado}, alcancia. trabajo e IA (19 dic): sobre {t, sale, vacio}, dia {mes, de, a, cambia}, romano, ley {t, l, c}, telefono {cab, msj [{t, yo}]}, solicitud {t, sello}, vigila {haz, espejo}, gente {cuantos, nota, marcos}; espacio, cuerpo y viajes (20 dic): astronauta {traje, alto, flota, saluda}, estacion, cromosoma {largo, corto}, puntos {si, cambia}, adn, arteria {engrosa}, playa {precio, gris}, hotel {t, apaga, l, lAt}, maleta, buscador {q, res [{t, l, anuncio}]}, pasos {items [{t, l}]}; mente, noche y cielo (21 dic): cama {duerme}, nube {a, b, bAt, l, cola, t, repite}, despertador {t, t2, cambia}, cerebro {corre, calma}, bucle {t, para}, libreta {items, cierra, tapa}, globot {sol, marca, incl}, reloj24 {noche, t, l}, horizonte {modo baja|sube, mueve, t, l}; banco acepta simb. arbol acepta luzoff (apaga solo las luces).
  historias y cielo (22 dic): lonchera {abre, nota (false = vacía), c}, nota {t, firma, fecha, cerrada, sello, abre, escribe {<tiempo>, dur}}, cajazap {t, abre, lluvia, n}, fugaces {rad, l, cada, luna {<tiempo>}, lunaPos, t}, cometa {cruza, dur}.
  cohete y cielo profundo (23 dic): torre {pieza nave|propulsor, atrapa, baja, quieto, t}, radiotel {capta}, impreso {codigo, marca, wow, t}, magnetar {enciende, nube, t, l}.
  bosque (24 dic): bosque {cae, llega, centro, arriba (vista aérea en abanico), vacio, t, n}.
  espacio (25 dic): webb {plegado, parasol, alas, brilla, t}, galaxia {zoom, l, estrellas}, cohete {sube, carga}.
  océano, compras y mercado (26 dic): mar {w, h, mics, fuente, suena, iceberg {dx, rompe}, calamar, t}, onda {rapido, t, l}, frasco {cuantas, quita {a}, brilla, l, tapa}, verdura {tipo jitomate|calabacita|tomate|papa, p, flecha sube|baja, l}.
  historia antigua (27 dic): anticitera {escanea, limpio, gira, l} (bulto corroído → rayos X → engranes de bronce que giran), eclipse {cubre, l}; libreta: cada renglón acepta tacha {<tiempo>} (raya roja).
  estoicos, rescate y cuevas (28 dic): filosofo {tipo maestro|joven, espejo, explica, habla {<tiempo>, dur}, c}, lampara {tipo hierro|barro, altar, roba, llega}, muros {perfora, sale, t} (vista desde arriba), cueva {w, h, crece, inunda, minero, temp, t}, cristal {despierta, l}; banco acepta simb "" (sin moneda).
  memoria y mirada (29 dic): espejo {mejora {<tiempo>}, dur, cuenta, l} (dibujo en espejo: la estrella sale cada vez más limpia), hipocampo {quita {<tiempo>}, t} (cerebro desde arriba), rebanadas {corta {<tiempo>}, n, t}, camiseta {c, brilla {<tiempo>}, t} (cara de caricatura genérica); gente acepta solo [índices] (marcos solo a esos).
  salud, deporte y tecnología (30 dic): podometro {tipo retro|reloj, de, a, dur, cuenta {<tiempo>}, l, t}, huellas {dx, dy, n, cada}, pelota {vuela {<tiempo>}, golpe} (béisbol), crt {lineas, lineas2, cambia {<tiempo>}, alerta, tam, il} (pantalla de fósforo verde), binario {llena, dur, salta {<tiempo>}, t, t2, tt} (32 bits que se desbordan), corazon {t, c}.
  fin de año, ciencia y deporte (31 dic): uvas {n, come {<tiempo>}, cada, cuenta} (12 uvas que se comen una por una con contador), embudo {gota, crece {<tiempo>}, dur, cae {<tiempo>}, t} (experimento de la gota de brea bajo campana de vidrio), camarav {t, falla {<tiempo>}} (cámara de video con REC; se va a «SIN SEÑAL»), corredor {c, num, short, tenis, avanza, espejo} (corredor genérico sin rasgos, ciclo de carrera).
  Plantilla "acuarela" (31 dic, piloto YouTube de IR): "plantilla": "acuarela" usa engine/acuarela.html (caricatura suave pintada, cuarto con ventana, tablero de corcho y chica original). Escena: say, cam {x,y,z} y cam2, chica {x, cara feliz|sorpresa|pensativa|seria, pose normal|pin (mano [x,y])|senala|brazos|piensa|hola, tilt} o false, tablero (false = sin tablero), obj (mundo) y hud (pantalla) [{k, <tiempo>, hasta, …}]: foto {tipo avion|casa|ahorro|libro|correr, x, y, rot, esc, t}, nota {t, k2, c, x, y, rot, esc, tam}, hilo {de, a}, titulo {t, x, y, tam}, bateria {de, a, baja, dur, l}, lista {titulo, items [{t, ok, <tiempo>}]}, woop {pasos [4 tiempos]}, comparar {izq {e, t}, der {e, t}, gana}, corazones {x, y}, sello {t, x, y}, marca {y}; fuente. Historia: subY (altura de subtítulos).
  Sin presentador en una escena: "x": -700 (silencio con la escena clave: "gap" largo).
Historia: "persona": "ella" = presentadora (úsala con es-MX-DaliaNeural); sin ese campo, el presentador de siempre.
Tiempo: {"p": "palabra", "n": 2 (segunda vez), "d": ±s} = cuando dice esa palabra · {"r": s} = segundos desde el inicio de la escena.
Gestos g: relajado, abre, abre_der, abre_izq, senala_der, senala_izq, senala_arriba, camara, pecho, junta, ancho, encoge, piensa, para, cadera, explica.
Caras: neutral, feliz, serio, sorpresa, duda, preocupado, picaro, enfasis. Manos: relajada, abierta, plana, senala, puno, pinza, camara.
"""
import asyncio, base64, io, json, os, re, subprocess, sys
import numpy as np, soundfile as sf

ENGINE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(ENGINE); sys.path.insert(0, ENGINE); FPS = 30


def log(*a):
    print("[comic]", *a, flush=True)


def hablar(tx, voz, rate, tono, mp3):
    import edge_tts

    async def f():
        b, w = b"", []
        async for x in edge_tts.Communicate(tx, voz, rate=rate, pitch=tono, boundary="WordBoundary").stream():
            if x["type"] == "audio":
                b += x["data"]
            else:
                w.append((x["offset"] / 1e7, (x["offset"] + x["duration"]) / 1e7, x["text"]))
        open(mp3, "wb").write(b); return w
    for k in range(3):
        try:
            return asyncio.run(f())
        except Exception as e:
            if k == 2:
                raise
            log("reintento de voz:", e.__class__.__name__)


def voz(h, out):
    sr = 24000; t = h.get("inicio", .1); P = [np.zeros(int(t * sr), np.float32)]; cuts, words, scenes = [], [], []
    for i, s in enumerate(h["scenes"]):
        mp3 = os.path.join(out, f"v{i}.mp3"); W = hablar(s["say"], h.get("edge_voz", "es-MX-JorgeNeural"), s.get("rate", h.get("rate", "+4%")), h.get("edge_tono", "+0Hz"), mp3)
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", mp3, "-ac", "1", "-ar", str(sr), mp3[:-3] + "wav"], check=True); a, _ = sf.read(mp3[:-3] + "wav", dtype="float32"); a0 = max(0, W[0][0] - .06); a1 = min(len(a) / sr, W[-1][1] + .12); a = a[int(a0 * sr):int(a1 * sr)]
        cuts.append(0.0 if i == 0 else round(t - .1, 3)); vis = s["say"].split(); j = 0
        for x, y, tx in W:  # empareja cada palabra hablada con la escrita (para conservar signos y acentos)
            lim = lambda z: re.sub(r"[^\wáéíóúüñ]", "", z.lower())
            while j < len(vis) - 1 and lim(tx) not in lim(vis[j]):
                j += 1
            words.append({"i": i, "t": tx, "v": vis[j] if lim(tx) == lim(vis[j]) else tx, "a": round(t + x - a0, 3), "b": round(t + y - a0, 3)}); j = min(j + 1, len(vis) - 1)
        d = len(a) / sr; scenes.append({"i": i, "start": t, "end": t + d, "sents": [{"start": t, "end": t + d, "text": s["say"]}]}); P += [a, np.zeros(int(sr * s.get("gap", .18)), np.float32)]; t += d + s.get("gap", .18)
    P.append(np.zeros(int(sr * h.get("cola", 1.3)), np.float32)); t += h.get("cola", 1.3); y = np.concatenate(P); y /= max(1e-6, np.abs(y).max()) / .92; raw = os.path.join(out, "voz_raw.wav"); sf.write(raw, y, sr)
    n = int(sr / 60); m = len(y) // n; e = np.sqrt((y[:m * n].reshape(m, n) ** 2).mean(1)); e = np.convolve(e, np.ones(3) / 3, "same"); e = np.clip(e / max(1e-6, np.percentile(e[e > .01], 88)), 0, 1.15); tm = {"total": round(t, 3), "cuts": cuts, "words": words, "scenes": scenes, "env": [round(float(v), 3) for v in e]}

    def T(i, q):
        if "p" in q:
            l = lambda z: re.sub(r"[^\wáéíóúüñ]", "", z.lower()); ws = [w for w in words if w["i"] == i and l(w["t"]) == l(q["p"])]; return ws[q.get("n", 1) - 1]["a"] + q.get("d", 0)
        return cuts[i] + q.get("r", 0)
    tm["ev"] = [{"titles": [], "sfx": [T(i, x) for x in s.get("sfx", [])]} for i, s in enumerate(h["scenes"])]; json.dump(tm, open(os.path.join(out, "timing.json"), "w"), ensure_ascii=False); log(f"voz: {t:.1f} s · {len(words)} palabras con tiempo real"); return raw, tm


def main():
    h = json.load(open(sys.argv[1], encoding="utf-8")); out = os.path.join(ROOT, "salida", h["id"]); os.makedirs(out, exist_ok=True); raw, tm = voz(h, out)
    from PIL import Image
    from playwright.sync_api import sync_playwright
    with sync_playwright() as pw:
        br = pw.chromium.launch(args=["--disable-gpu", "--allow-file-access-from-files"]); pg = br.new_page(viewport={"width": 1080, "height": 1920}); er = []; pg.on("pageerror", lambda e: er.append(str(e))); pg.add_init_script(f"window.STORY={json.dumps(h, ensure_ascii=False)};window.TIMING={json.dumps(tm, ensure_ascii=False)};"); pg.goto(f"file://{ENGINE}/{h.get('plantilla', 'comic')}.html")
        try:
            pg.wait_for_function("window.READY===true", timeout=30000)
        except Exception:
            sys.exit("Error en la plantilla: " + "; ".join(er))
        cua = lambda t: base64.b64decode(pg.evaluate("t=>window.frame(t)", t)); fin = tm["cuts"][1:] + [tm["total"]]; ts = [a + f * (b - a) for a, b in zip(tm["cuts"], fin) for f in (.22, .55, .9)]
        if "--t" in sys.argv:
            ts = [float(x) for x in sys.argv[sys.argv.index("--t") + 1].split(",")]
        if "--preview" in sys.argv or "--t" in sys.argv:
            c = 7; hj = Image.new("RGB", (c * 280, -(-len(ts) // c) * 490), (30, 30, 30))
            for k, t in enumerate(ts):
                hj.paste(Image.open(io.BytesIO(cua(t))).resize((270, 480)), (k % c * 280 + 5, k // c * 490 + 5))
            hj.save(os.path.join(out, "revision.png")); log("hoja lista"); br.close(); return
        import build_diorama as D
        au = D.mezcla(h, out, raw, tm); mp4 = os.path.join(out, h["id"] + ".mp4"); ff = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "image2pipe", "-framerate", str(FPS), "-c:v", "mjpeg", "-i", "-", "-i", au, "-c:v", "libx264", "-preset", "medium", "-crf", "19", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", mp4], stdin=subprocess.PIPE); n = int(tm["total"] * FPS)
        for f in range(n):
            b = cua(f / FPS); ff.stdin.write(b)
            if f == 20:
                open(os.path.join(out, "portada.jpg"), "wb").write(b)
            if f % 200 == 0:
                log(f"cuadro {f}/{n}")
        ff.stdin.close(); ff.wait(); br.close()
    open(os.path.join(out, "post.txt"), "w", encoding="utf-8").write((h.get("post", "") + "\n\n" + " ".join(h.get("hashtags", []))).strip() + "\n"); log("listo:", mp4)


if __name__ == "__main__":
    main()
