# Plantilla "toon" — personajes humanos 2D (Impulso Real y Señor Fútbol)

Nueva dirección creativa pedida por Alberto el 8 dic 2026: historias con **personas animadas en 2D** (cara, ojos, cejas, boca, cabello, ropa, brazos y piernas articulados), escenarios reutilizables y cámara en movimiento. Sustituye a los maniquíes sin rostro (`sombra`) y a la pizarra estática. **Estado: alternativa. El 8 dic Alberto aprobó en otra sesión la plantilla «personas» (`engine/personas.html`, `engine/p2d/`) y el diario ya usa esa (ver `agentes/AGENTES.md` → PLAN 8 DIC). Esta plantilla no se usa en el diario; queda para comparar y reutilizar ideas.**

- Motor: `engine/toon.html` (HTML Canvas 2D, todo dibujado en código) + `engine/build_diorama.py` (voz, tiempos, música, efectos, render con Chromium y FFmpeg). No se reconstruyó nada: es una plantilla más del motor que ya usamos.
- Pilotos: `toon/piloto-ir-toon-manana.json` (Impulso Real, 30.3 s) y `toon/piloto-sf-toon-penal.json` (Señor Fútbol, 29.7 s).
- Hoja de modelos (personajes, uniformes y emociones): `toon/hoja-modelo.jpg` (se regenera con `toon/hoja-modelo.json`).

```bash
python3 engine/build_diorama.py toon/<historia>.json --preview   # voz + hoja salida/<id>/revision.png (prueba rápida de baja resolución)
python3 engine/build_diorama.py toon/<historia>.json             # MP4 1080x1920 30 fps + post.txt en salida/<id>/
```

## 1. Diagnóstico de las referencias

**Video 1 (TDAH, 65 s, 720×1280)** — referencia para explicaciones educativas:

| Aspecto | Qué hace | Cómo lo adoptamos |
|---|---|---|
| Personajes | Niño de cabeza grande (≈ 1/3 del cuerpo), ojos grandes con brillo, sombreado plano suave, uniforme con detalles | Cabeza grande, ojos con brillo y párpados, cejas independientes, mejillas, ropa con detalles (cuello, cierres, números) |
| Expresiones | Cambian con la frase (atento → sorprendido → agobiado) | 18 emociones con parpadeo automático y boca que se mueve al hablar |
| Movimiento | Lápiz que tiembla, pierna que se mueve, mano que entra a cuadro | Respiración constante, animaciones (teclear, deslizar el teléfono, correr, celebrar) y cambios de pose mezclados en 0.3 s |
| Composición | Personaje centrado en el tercio medio; texto arriba; zona inferior libre | Subtítulos arriba (y = 330), acción al centro, zona de botones de Reels libre |
| Escenarios | Pocos y repetidos (escritorio, “cerebro” de partículas, carretera de noche, gráfica de estudio) | 19 escenarios reutilizables + utilería; el mismo cuarto vuelve con otra luz para marcar el paso del tiempo |
| Cámara | Acercamientos lentos constantes, corte cada 2–3 s | `cam` → `cam2` en cada escena (siempre se mueve), `camPasos`, `temblor`, parpadeo corto en cada corte |
| Iluminación | Fondo azul marino, charcos de luz cálida de lámpara, brillos | Luz por escena (madrugada, noche, amanecer, día, tarde), `luzCalida`, viñeta, brillo del teléfono en la cara |
| Ritmo | Una idea por escena; metáforas visuales para lo abstracto | Una acción nueva por escena; globos de pensamiento y marcas de análisis para lo abstracto |
| Subtítulos | 1–4 palabras, blancos, palabra clave en negritas | ≤ 3 palabras en Montserrat ExtraBold; solo las palabras de `clave` van en chip de color |
| Narración y sonido | Voz tranquila, música suave, efectos puntuales | Voz es-MX, música generada por actos (`menor`, `foso`, `mayor`), efectos generados (alarma, vibración, latido, pop, silbato, patada, manos, ovación) y whoosh en cada corte |
| Gancho | Situación visual en el segundo 0 (el niño regañado) | Escena 1 = situación (alarma, portero en primer plano) + gancho grande 1.8–2.2 s |
| Identificación | El espectador se ve en el niño | Protagonistas comunes (Andrés que pospone; el portero que lee el penal) |
| Desenlace | Revelación (“moverse = despertar”) y cierre | Revelación en acción (sale a correr / ataja) y pregunta de cierre sobre la última toma |
| Automatización | Recursos repetidos, cambios por parámetros | Todo es JSON: personaje + pose + emoción + escenario + cámara; el guion decide, el motor anima |

**Video 2 (historia del empleado): no llegó.** Solo se recibió el video 1 (dos veces). Cuando lo mandes, se revisa y se ajusta el ritmo de las historias.

Lo que falta del video 1 y conviene agregar para videos educativos: metáforas tipo “medidor/batería”, gráficas de estudio y la mano que entra a cuadro.

## 2. Modificaciones al sistema

- `engine/toon.html` (nuevo): personajes articulados, emociones, poses, animaciones, escenarios, utilería, globos, marcas de análisis, cámara, subtítulos y cierre con el carnero (IR) o el logo (SF).
- `engine/build_diorama.py`: efectos nuevos `alarma`, `pop`, `vibra`, `latido`; con `toon` el corte suena con un whoosh en lugar de papel.
- Rendimiento: el público del estadio se dibuja una sola vez por fase en un lienzo aparte (con el desenfoque ya aplicado). Bajó de ~40 s a ~0.06 s por cuadro en el estadio.

## 3. Bibliotecas

**Personajes** (`REPARTO_BASE`; cualquier campo se puede cambiar con `cfg` o con `reparto` en la historia):
- Impulso Real: `andres` (protagonista, sudadera), `sofia`, `mateo`, `lucia`, `jefe` (traje y corbata naranja), `abuela`, y el carnero con bufanda naranja (`cfg: {"mascota": true}` o prop `carnero`).
- Señor Fútbol: `delantero` (9), `portero` (1, guantes), `entrenador`, `arbitro`, `aficionado` (10), `periodista`, `suplente`. Uniformes genéricos sin escudos.
- Atributos: `piel` (clara|media|morena|oscura), `pelo`, `peinado` (corto|peinado|largo|chongo|rizado|rapado|calvo), `barba` (sombra|completa|bigote), `ropa` (sudadera|blusa|playera|saco|traje|sueter|jersey|chamarra), `c`, `c2`, `num`, `short`, `medias`, `pantalon`, `zapatos`, `guantes`, `lentes`, `corbata`.

**Emociones** (`emo`): neutro, feliz, euforia, triste, llora, sorpresa, preocupado, frustrado, enojado, decidido, cansado, dormido, concentrado, confiado, pensativo, nervioso, aburrido, asombro_feliz. Parpadeo automático; boca animada con `habla`.

**Poses** (`pose`): parado, firme, manos_cintura, brazos_cruzados, senala, piensa, telefono, telefono_oreja, frustrado, celebra, puno, triste, sentado, sentado_telefono, escribe, sentado_triste, sentado_manos_cabeza, acostado, apaga, agachado, listo_portero, patea (con `patea`), estirada (con `estira`: lado, mueve).

**Animaciones** (`anim`): respira (siempre), camina, corre, saluda, habla, teclea, desliza, celebra, late. Desplazamientos con `mov` (encadenables, con escala para acercarse a cámara). Voltear con `vista` (frente|perfil), `dir` y `gira`; mirar con `mira`.

**Escenarios** (`fondo`): cuarto, sala, oficina, cocina, calle (`avanza`), gimnasio, cafeteria, escuela, transporte, juntas, empresa · estadio (`salta`), cancha (`punto`, `porteria`), arco, vestidor, tunel, gradas, prensa, entrenamiento. Luz: madrugada, noche, amanecer, dia, tarde.

**Utilería** (`props`): alarma (`suena`), buro, cama, cobija, laptop (`texto`), mesa, telefono, calendario (`pasa` con `claves` = mes sincronizado con la voz), lista (`titulo`, `items`), taza, tenis, balon (`vuela`, `rebota`), porteria, guantes (vista del portero), carnero, texto. Todos aceptan `aparece`, `capa`, `s_`, `rot`.

**Cámara y transiciones**: `cam` {z, x, y} → `cam2`, `camPasos`, `temblor`, `lento` (chip ◀◀ LENTO), `flash`, `tinte`, parpadeo en cada corte.

**Capas de información**: `globos` (diálogo o pensamiento; nunca se salen de la pantalla), `marcas` (círculo + etiqueta sobre una parte del cuerpo: `delantero.cadera`, `delantero.pieL`, `portero.manoR`, …), `rotulos`.

## 4. Licencias

| Recurso | Origen | Licencia |
|---|---|---|
| Personajes, escenarios, utilería, animaciones | Dibujados en código en `engine/toon.html` | Propios |
| Música y efectos | Generados por código en `engine/build_diorama.py` | Propios |
| Tipografía Montserrat | `engine/fonts/` | SIL Open Font License 1.1 |
| Voz | edge-tts (voz es-MX-JorgeNeural, servicio gratuito de Microsoft) con respaldo Kokoro ONNX local | edge-tts: herramienta de código abierto; Kokoro: Apache-2.0 |
| Chromium/Playwright, FFmpeg | Render | Apache-2.0 / LGPL |

Sin escudos, logos de clubes, fotos ni clips de terceros. Los personajes son genéricos (no se parecen a nadie real).

## 5. Consumo de créditos

- APIs de pago usadas: **ninguna** (ni imágenes, ni video, ni ElevenLabs).
- Créditos de Claude: solo esta sesión de desarrollo (programar la plantilla y los dos guiones). Cada video nuevo ya no necesita programar: solo escribir el JSON del guion.

## 6. Tiempo de render

| Dónde | Video de 30 s |
|---|---|
| Nube (2 vCPU, sin GPU) | ~1 min (voz 30 s + cuadros ~30 s) |
| Mac con chip M | estimado 30–60 s |

Comparado con la plantilla 3D `cine` (~20 min por video) y `sombra` (~16 min).

## 7. Plan de producción diaria (después de aprobar los pilotos)

1. El planeador elige el tema del día por página (sin repetir los últimos 14 días) y lo anota en la hoja de temario.
2. El agente de cada página escribe el guion en la estructura 0–3 / 3–10 / 10–25 / 25–35 s + cierre, elige personajes y escenarios de esta biblioteca y verifica cualquier dato real.
3. `--preview` → revisa `revision.png` (encimados, cortes, legibilidad) → corrige.
4. Render (~1 min) y `post.txt`; entra a `cola/` y GitHub Actions lo publica a su hora.
5. Si una historia pide un escenario u objeto que no existe, se agrega una sola vez a la biblioteca (no se rehace en cada video).

Corre en local con `bash setup.sh` y los mismos comandos; no necesita una conversación abierta.
