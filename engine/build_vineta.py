#!/usr/bin/env python3
"""Viñetas de La Cabrita (Impulso Real): imagen 1080×1350 con 1–4 cuadros, globos y remate irónico. $0, sin IA de imagen.

  python3 engine/build_vineta.py vinetas/<id>.json      # salida/<id>/<id>.jpg + post.txt

Personaje original (30 dic 2026, pedido de Alberto: «cambia los personajes por una cabrita»): La Cabrita
(k "cabra", tono "blanca", acc ["campana"]: cencerro naranja), sarcástica y estoica a su pesar; los demás papeles
los hacen cabras de otro tono: coach "cafe" con acc ["banda"], jefe "gris" con ["corbata", "lentes"].
Ningún parecido con personajes de otras tiras: nada de pollos, notas adhesivas ni firmas imitadas.
(Don Nopal y La Tuna, del 29 dic, quedan en la plantilla solo como respaldo.)

Esquema (vinetas/<id>.json):
  {"id": "...", "titulo": "LA DICOTOMÍA DEL CONTROL" (opcional, caja arriba), "tamTitulo": 64, "pie": "La Cabrita",
   "filas": [{"alto": 1, "paneles": [{"ancho": 1, "fondo": "#FFFDF7", "piso": 0.93 | false,
       "personajes": [{"k": "cabra" | "nopal" | "tuna", "tono": blanca | cafe | gris | negra, "x": 0–1, "y": 0–1 (apoyo), "esc": 1, "mira": -1 | 0 | 1,
                       "cara": plano | harto | feliz | sorpresa | triste | dormido,
                       "brazos": abajo | arriba | celebra | cruzados | senala | hombros, "inclina": -1…1 (solo nopal),
                       "acc": ["campana", "banda", "corbata", "lentes", "cafe"]}],
       "globos": [{"t": "texto", "x", "y" (centro, 0–1), "w" (0–1), "de": índice del personaje | "a": [x, y], "tipo": habla | piensa, "tam": 46}],
       "textos": [{"t": "__Paso 1:__ texto *naranja*", "x", "y", "w", "tam", "al": left | center}],
       "props": [{"k": escritorio {t, laptop} | despertador {suena} | cama | letrero {t, w, h, tam} | calendario {mes, dia} | cobija {w, h} (con "frente": true se dibuja encima del personaje), "x", "y", "esc"}]}]}],
   "post": "...", "hashtags": [...], "tema": "estoicos | superación | psicología | trabajo | vida diaria"}
Texto: __subrayado__ y *naranja*. Coordenadas relativas al cuadro. Una idea por viñeta; el remate en el último cuadro.
"""
import json, os, sys, base64
from playwright.sync_api import sync_playwright

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

def construir(ruta):
    S = json.load(open(ruta, encoding='utf-8'))
    out = os.path.join(RAIZ, 'salida', S['id']); os.makedirs(out, exist_ok=True)
    with sync_playwright() as p:
        b = p.chromium.launch(); pg = b.new_page(viewport={'width': 1080, 'height': 1350})
        pg.goto('file://' + os.path.join(RAIZ, 'engine', 'vineta.html')); pg.wait_for_function('window.READY === true', timeout=20000)
        data = pg.evaluate('S => dibuja(S)', S); b.close()
    jpg = os.path.join(out, S['id'] + '.jpg'); open(jpg, 'wb').write(base64.b64decode(data))
    txt = (S.get('post', '') + '\n\n' + ' '.join(S.get('hashtags', []))).strip()
    open(os.path.join(out, 'post.txt'), 'w', encoding='utf-8').write(txt + '\n')
    print('[vineta]', jpg)

if __name__ == '__main__':
    for r in sys.argv[1:]: construir(r)
