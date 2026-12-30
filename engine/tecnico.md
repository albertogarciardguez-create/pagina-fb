# Plantilla "tecnico" — 3D Technical Explainer · Cel Shading (24 dic 2026)

Línea **adicional** de Señor Fútbol e Impulso Real pedida por Alberto el 24 dic 2026 («agrega este estilo de videos, no cambies lo calendarizado»): explicadores de «cómo funciona» con objetos 3D en sombreado cel (3 tonos y contorno negro), vista explotada, corte transversal y flujos internos. **No reemplaza nada del calendario.** Mientras Alberto no apruebe los pilotos, no se publica nada de esta línea.

## Arquitectura (por qué así)
- **Three.js r149** (ya está en `engine/vendor/three.min.js`, licencia MIT) dentro de `engine/tecnico.html`, renderizado cuadro por cuadro con Playwright por `engine/build_diorama.py` (`"plantilla": "tecnico"`). Voz, alineación de frases, subtítulos, música, efectos, portada (`gancho`) y MP4 salen del mismo flujo que los demás reels.
- Se descartaron Blender y Remotion porque no están instalados en la nube ni en GitHub Actions y no añaden nada que este flujo no haga. React Three Fiber tampoco: es Three.js con otra envoltura.
- Costo: **$0** en render (≈ 0.3 s por cuadro en la nube; 66 s de video ≈ 10 min). La voz final usa ElevenLabs (Dylan Arony) en GitHub con respaldo edge; cuenta para el tope de 45 videos al mes.
- Todo es función del tiempo: cualquier cuadro se puede renderizar suelto para revisar.

## Estilo (lo que la hace distinta)
- `MeshToonMaterial` con 3 tonos y contorno negro por casco invertido (normales promediadas para que no se abra en las esquinas). Colores planos de la marca: SF verde lima, negro, blanco y verde césped; IR grafito, naranja #FF6A3D y crema.
- Cámara siempre en movimiento: cada escena define a dónde va (`cam`) y una órbita lenta (`orbita`, °/s).
- Cada afirmación lleva su demostración: el objeto se arma, se explota, se corta o fluye algo por dentro. Nada de imágenes fijas con zoom ni personajes a cámara.

## Esquema de la historia (`tecnico/<id>.json`)
```json
{"id": "...", "plantilla": "tecnico", "marca": "senorfutbol" | "impulso",
 "tts": "elevenlabs", "tts_respaldo": "edge", "edge_voz": "es-MX-JorgeNeural", "edge_tono": "-2Hz",
 "gancho": "¿Qué hay dentro\n<em>de un balón?</em>", "pisoY": -1.3,
 "cam0": {"pos": [x, y, z], "mira": [x, y, z], "fov": 34},
 "objetos": [{"id": "balon", "k": "balon", "pos": [0, 0, 0], "rot": [0, 0, 0], "esc": 1, "gira": 0}],
 "scenes": [{"say": "...", "mus": "menor|mayor|foso",
   "tw":  [{"p": "balon.explota", "a": 1, "s": 0, "at": 0.5, "dur": 0.8, "e": "back|lin"}],
   "cam": [{"s": 0, "at": 0.2, "pos": [..], "mira": [..], "fov": 34, "orbita": 6, "dur": 1.4}],
   "chips": [{"t": "CAPA 1 · CUBIERTA", "s": 0, "at": 0}],
   "cifras": [{"t": "68–70 CM", "sub": "DE CIRCUNFERENCIA", "s": 0, "at": 0.6, "y": 360, "tam": 170, "col": "#3DDC84", "hasta": {"s": 1, "at": 0}}],
   "etq": [{"o": "balon", "parte": "forro", "t": "FORRO", "sub": "4 CAPAS", "s": 0, "at": 0.7, "lado": "i|d", "y": 330, "hasta": {...}}],
   "flash": {"s": 0, "at": 0.5}, "sfx": [{"k": "whoosh", "s": 0, "at": 0.5}]},
  {"tipo": "cierre", "say": "pregunta", "q": ["línea 1", "línea 2"], "opts": ["A", "B"]}]}
```
- **Tiempos:** `{"s": oración, "at": 0–1}` o `{"r": segundos desde el inicio de la escena}`. Las oraciones se cortan en `.`, `?` y `!` (no en `…`).
- **`tw` (tweens):** `"<objeto>.<parámetro>"` va al valor `a` en `dur` segundos. El estado sigue igual en las escenas siguientes hasta que otro tween lo cambie. Comunes a todos: `pos`, `rot` (grados), `esc` (0.001 = escondido; con `"e": "back"` aparece con rebote), `gira` (°/s, se integra: cambiarlo no hace saltar el objeto), `ver`.
- **Etiquetas:** punto + línea guía + pastilla; la línea sale de la pieza (`parte`) y la pastilla va a la izquierda o a la derecha. Deja libres los 150 px de la derecha y los 250 de abajo (subtítulos en y = 1540).

## Modelos disponibles (`"k"`)
| k | Piezas (`parte`) | Parámetros |
|---|---|---|
| `balon` | cubierta (32 paneles), forro (4 capas), camara, aire, valvula | `explota` (paneles hacia afuera; > 2.4 se van de cuadro), `corte` 0–1 (cuña que siempre mira a la cámara), `capas` (el forro se separa a un lado), `presion` (flechas de aire), `cinta` (cinta métrica), `interior` |
| `cajero` | frente, teclado, lector, pc, puerta (bóveda), casetes, dispensador, sensor, lado_i, lado_d, techo, fondo | `explota`, `carcasa` 0/1, `puerta`, `casetes`, `tarjeta` (−1 = no se ve; 0→1 entra), `pin` (teclas que se hunden), `billetes` (recorrido casete → sensores → ranura); opciones `color`, `pantalla` [2 líneas], `casetes` [colores] |
| `edificio` | banco | — |
| `senal` | — | `ver`, `viaje` (0–0.5 ida, 0.5–1 regreso en verde); opciones `de`, `a`, `alto` |
| `candado` | candado | `cierra` |
| `casete` | casete | `tinta` (billetes manchados), `sacude` |

**Tema nuevo = modelo nuevo:** se agrega `MOD.<nombre> = (o) => ({ G, parts, anchor(parte), update(v, t) })` en `engine/tecnico.html` con `caja`, `cil`, `malla` (toon + contorno) y `texto` (pantallas). Cada pieza que se explota guarda su posición base y su vector de explosión. Anótalo en la tabla de arriba.

## Reglas editoriales (del brief de Alberto)
- Vertical 1080×1920, 30 fps, **60–120 s**; horizontal 1920×1080 de 6–10 min solo si el tema lo pide (`"formato": "horizontal"`).
- Estructura: 0–3 s pregunta con demostración inmediata · 3–10 s el objeto y el misterio · 10–45 s desarmar y explicar · 45–80 s el descubrimiento · cierre que resuelve y pregunta natural.
- Cada dato con **2 fuentes** en `sources` y la explicación en `nota`. El modelo es ilustrativo: nunca presentes una pieza inventada como real; si una pieza cambia según el fabricante, dilo en `nota` y no lo afirmes en la voz.
- Entregables en la historia: `post`, `hashtags`, `redes_textos` (facebook, instagram, youtube {titulo, descripcion}, tiktok), `comentario_fijado`, `sources`, `nota`; en la cola, `hora`, `calidad` y `costo`. Portada = `cuadro0.jpg` (gancho) o `miniatura.jpg` en horizontal.
- Revisión: `python3 engine/build_diorama.py tecnico/<id>.json --preview` y Read de `revision.png`; la hoja toma el cuadro a +0.8 s de cada escena, así que revisa también cuadros a media escena (la cámara y las etiquetas entran después).

Pilotos (24 dic 2026): `tecnico/2026-12-24-sf-tecnico-interior-balon.json` y `tecnico/2026-12-24-ir-tecnico-cajero.json`.
