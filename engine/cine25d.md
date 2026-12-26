# Formato CINEMATIC-2.5D-LONG — plantilla `cine25d`

Documental horizontal premium para YouTube (Impulso Real y Señor Fútbol): personajes caricaturizados **2D** dentro de escenarios **3D** (Three.js) con iluminación cinematográfica, cámara de cine, narrador masculino mexicano y subtítulos blanco/negro. Desde el 21 dic 2026 (piloto aprobado por Alberto) es el formato de TODOS los documentales horizontales; sustituye a la plantilla `plano` (textos, iconos y gráficas). Los reels verticales diarios siguen con sus formatos.

```bash
python3 engine/build_diorama.py diorama/<id>.json --preview   # voz + hoja de revisión
python3 engine/build_diorama.py diorama/<id>.json             # MP4 1920x1080 30 fps (+ youtube.txt, subtitulos.srt y miniatura.jpg si hay "youtube" y "miniatura")
```
Render en la nube ≈ 0.7 s por cuadro (70 s ≈ 25 min). Los documentales completos van en `documentales/<id>.json` y los renderiza GitHub Actions repartidos en 20 partes (`--parte K/N` y `--armar`). Ver `agentes/PRODUCTORA.md`.

## Historia
`"formato": "horizontal"`, `"plantilla": "cine25d"`, `"marca": "impulso" | "senorfutbol"`, voz `"tts": "edge", "edge_voz": "es-MX-JorgeNeural"` (masculina, México), `paleta`, `clave` (palabras resaltadas en ámbar en subtítulos; las cifras se resaltan solas), `cc` (números en letra → dígitos en subtítulos), `aviso` (chip «RECREACIÓN ILUSTRATIVA»; `false` lo quita), `elenco` (personajes extra).

## Escena
- `set`: `calle` (noche, dos tiendas, postes con luz volumétrica, edificios con ventanas, autos, llovizna), `tienda` (interior: estantes, refrigeradores, mostrador, caja, cafetera con vapor, ventana a la calle), `1978` (tienda antigua cálida: madera, rayos de sol, cajas con botellas, carrito, polvo, sepia), `ciudad` (vista aérea nocturna con tiendas que se encienden: `ciudad` {`s`,`at`,`dur`,`apagaS`,`apagaAt`,`apaga`}). Nuevos sets: función en la sección «escenarios» de `cine25d.html`.
- **Regla de Alberto (25 dic 2026): cada documental lleva el DISEÑO DE SU TEMA.** Se conserva la estructura (personajes 2D, cámara, luz, subtítulos, capítulos), pero los escenarios, la utilería y los carteles salen del tema. Los sets del piloto de OXXO (`calle` con tiendas «ABIERTO 24 H», `tienda`, `1978`, la `ciudad` con tiendas que se encienden) solo se usan si el tema es de tiendas o comercio. Si el tema necesita un lugar que no existe, se construye en `cine25d.html` antes de escribir las escenas.
- Sets temáticos disponibles (21–25 dic): `aula` (sala de investigación con pizarrón: `pizarra` {titulo, lineas, barras, nota}), `casa` (comedor en Año Nuevo: 12 uvas, reloj de pared `reloj` {de, a, s, at, dur} en minutos antes de las 12, árbol, series de luces, ventana con fuegos), `gimnasio` (caminadoras, pesas, calendario de enero con el 12 marcado), `parque` (pista para correr al amanecer, árboles, bancas, postes; `lluvia: true`), `babilonia` (zigurat, puerta azul, murallas de adobe, palmeras, antorchas, mercado). En `ciudad`: `"ciudad": {"ocultar": true}` quita las tiendas y `"fuegos": true` agrega fuegos artificiales (también en `casa`). Elenco de época por historia con `"elenco"` (ejemplo: babilonio y babilonia en `documentales/2026-12-30-ir-dia-que-te-rindes.json`).
- `cam`: [{`at` 0–1 de la escena, `pos` [x,y,z], `mira` [x,y,z] o id de actor, `fov`}] — travelling, paneo, acercamiento, sobre el hombro, aérea, órbita; `temblor` (cámara en mano, def. 0.02).
- `actores`: [{`id` (beto, lupita, rogelio, ana o del `elenco`), `p` [x,z], `mira` 1/−1 (hacia la derecha/izquierda de pantalla), `pose`, `cara`, `obj`, `ruta` [{`s`,`at`,`a` [x,z],`dur`,`pose` (p. ej. empuja = camina empujando)}], `acc` [{`s`,`at`,`pose`,`cara`,`obj`,`mira`,`habla`}]}].
  - Poses: quieto, camina, senala, sorpresa, sostiene, paga, saluda, piensa, empuja, brazos, bebe.
  - Caras: neutral, feliz, contento, sorpresa, curioso, preocupado, miedo, reflexion.
  - Objetos: cafe, recibo, celular.
- `carrito` {`de`: actor, `dx`} (el carrito 3D acompaña al actor), `rotulo` {`t`,`sub`,`s`,`at`,`dur`} (lugar y fecha, máquina de escribir), `contador` {`de`,`a`,`pre`,`suf`,`l`,`color`,`s`,`at`,`dur`} (discreto, arriba a la derecha), `grado` {`sepia`,`calor`}, `bloom`.
- Audio: `ambiente` (ciudad, interior, estadio, llano, olas), `sfx` [{`k`: pasos|puerta|caja|whoosh|tick|campana|pop|vibra|ovacion|silbato…, `s`, `at`, `g`}], `mus` (menor, mayor, foso, comedia, cumbia), `nivel`.
- Cierre: `"tipo": "cierre"` con `q` (2 líneas) → pregunta, logo, marca y SUSCRÍBETE.

## Elenco recurrente (no cambiar su diseño)
- **Beto** — joven curioso, sudadera naranja #FF7A25, tupé negro: el espectador de Impulso Real.
- **Lupita** — cajera, chaleco violeta #5844B5, chongo.
- **Don Rogelio** — tendero de 1978, bigote, camisa ámbar y tirantes.
- **Ana** — clienta, blusa azul #344BC4, cabello largo.
Señor Fútbol usa el elenco del «Deportivo La Cuota» cuando se agreguen sus diseños a `ELENCO` (pendiente tras la aprobación).

## Reglas
Sin marcas ni logos reales dibujados (letreros genéricos «ABIERTO 24 H»), sin fotos ni clips de terceros, narración en español de México, datos verificados con fuente en `sources`, simulaciones marcadas. Escenas no estáticas: siempre hay movimiento de cámara y una acción de personaje.
