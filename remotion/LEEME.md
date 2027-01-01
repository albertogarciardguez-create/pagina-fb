# ¿Cómo funcionan las cosas? · plantilla Remotion (Impulso Real)

Explicadores verticales 1080×1920, 45–60 s, 30 fps: objeto en corte, piezas internas, flujo animado, flechas,
zooms, voz en off (ElevenLabs, Dylan Arony), subtítulos palabra por palabra, música ambiental y efectos originales.

**El contenido vive en `temas/<id>.json`; el código (`src/Video.jsx`) no cambia entre temas.**

| Parte del JSON | Qué define |
|---|---|
| `tema` | colores (fondo, tinta, acento, calor, tibio, frio, frio2…) |
| `claves` | palabras del subtítulo que se pintan de color calor / frío / acento |
| `mundo.piezas` | dibujo del objeto: `rect`, `linea`, `comida`, `termometro`, `motor`, `valvula`, `puerta`, `tapa` (cubierta que se escanea para mostrar el interior), `ondas` (flechas onduladas de calor/aire) |
| `mundo.tramos` | el circuito: `pts` o `serp` (serpentín), colores inicio→fin y grosor; las partículas recorren todos los tramos en orden |
| `escenas[]` | `say` (lo que dice la voz: una escena = un párrafo), `cam`/`cam2`/`camSteps` (x, y, z del mundo), `chip` (PASO n), `big` (texto grande con `<em>`), `foco` (ids que se quedan encendidos), `v` (valores animados: tapa, flujo, vel, vibra, puerta, termo, spray, atenua y cualquier id de `ondas`), `etiquetas` (con línea guía al punto `p`), `insignias`, `pregunta` (cierre), `sfx` |
| `musica` | acordes del fondo ambiental (se genera en `preparar.py`) |
| `publicacion`, `sources` | textos para publicar y fuentes verificadas |

Tiempos: `s` = número de oración dentro de la escena, `at` = 0–1 dentro de esa oración.

Flujo: escribir el tema → generar la voz una sola vez con ElevenLabs (texto = los `say` separados por línea en blanco)
→ poner la liga en `audio_url` → push. GitHub Actions (`remotion.yml`) baja la voz, recorta pausas largas, ajusta el
ritmo a ≤ `ajuste.voz_max` s, alinea oraciones y palabras, sintetiza música/efectos, renderiza y sube
`<id>.mp4` y `<id>-portada.jpg` al release `cola`.

Revisión local (sin voz): `python3 remotion/preparar.py remotion/temas/<id>.json` y luego
`npx remotion still src/index.js ComoFunciona out/x.png --frame=300 --props=build/<id>.json` (dentro de `remotion/`).
