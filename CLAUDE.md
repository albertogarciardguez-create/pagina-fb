# Fábrica de reels — Señor Fútbol

> **Señor Fútbol 4.0 (desde el 26 dic 2026):** sin mascota ni personajes; noticias, resultados y estadísticas con `engine/build_sf4.py` (gráficas) y la plantilla `deportivo` (video). Guía: `agentes/SF-4.0.md`; manda sobre lo de SF que sigue. **Capa adicional (29 dic): `agentes/SF-SERIES.md`** — 10 series permanentes y 8 publicaciones extra al día.
>
> **Series en Remotion (31 dic 2026):** «El Debate de Señor Fútbol» (martes 20:30) y «Leyendas de la Liga MX» (jueves 20:30), adicionales a la programación: `agentes/SF-REMOTION.md`, motor `engine/build_remotion.py`, plantillas en `remotion-sf/` (la carpeta `remotion/` es de otra serie: «¿Cómo funcionan las cosas?»), episodios en `episodios/`.
>
> **Realismo humano y cine 3D (1 ene 2027):** toda pieza que busque realismo humano o acabado de cine 3D sigue **`agentes/ESTANDAR-REALISMO-3D.md`** (PBR, mocap, rig facial, iluminación y física; 10 reglas obligatorias; niveles de render medidos). No aplica a los formatos 2D aprobados.
>
> **Agentes de redes:** si te lanzó una tarea programada de “Agentes de redes” (planeador, agente Señor Fútbol o agente Impulso Real), sigue **`agentes/AGENTES.md`**: solo se produce lo que Alberto autorizó en la hoja de temario, y la publicación la hace GitHub Actions a partir de `cola/*.json`. Cuentas y secretos: `agentes/CONFIGURAR.md`.

Este repositorio genera los reels animados de la página de Facebook **Señor Fútbol** (facebook.com/senorfutbol), de Alberto García (Ciudad Juárez). Formato: video vertical 1080×1920, 25–35 s, gráficas animadas estilo papel/tinta, voz en off en español, música y efectos, subtítulos. **Nadie sale a cuadro.** Todo el contenido es original (sin escudos, fotos ni clips de transmisiones), para que la página pueda monetizar.

## Flujo diario (lo que debe hacer la tarea programada)

Cada mañana se entregan **2 videos distintos**:

| Video | Contenido | Duración | Publicar |
|---|---|---|---|
| **A — La noticia** (`"kind": "noticia"`) | Lo más fuerte de Liga MX en las últimas 24 h: resultado, polémica, crisis o racha, fichaje, declaración. Prioridad a FC Juárez. | 25–35 s, 6–8 escenas | **1:00–2:00 pm** |
| **B — La Pizarra Señor Fútbol** (`"kind": "pizarra"`) | Táctica de **fútbol 7** para entrenadores y jugadores de ligas amateur, con ideas del juego de posición y la presión estilo **PSG de Luis Enrique** (presión alta, regla de 5 segundos, salida desde atrás, defensas por dentro, falso 9, tercer hombre, amplitud, bloque junto, balón parado, sistemas 2-3-1 / 3-2-1 / 3-1-2 / 2-1-2-1). Usa escenas `board`. Incluye un ejercicio para entrenarlo. | 45–65 s, 8–10 escenas | **8:00–9:30 pm** |

**Desde el 7 dic 2026 (pedido de Alberto) las pizarras se hacen en la plantilla iso con cancha azul** (`diorama/`, `"plantilla": "iso", "tema": "azul"`, ver “Plantilla iso” y `diorama/2026-12-04-sf-pizarra-azul-salida.json`), no con escenas `board`. Reglas de la Pizarra: es contenido que no caduca, no necesita noticia ni fuentes (solo verifica cualquier dato real que menciones); termina con "Guarda este video para tu próximo entrenamiento" y una pregunta. Ejemplo completo: `stories/2026-10-16-pizarra-presion-psg.json`. Nunca uses escudos ni logos de clubes.

Todos los videos usan `"captionMode": "words"` (subtítulos de 1–2 palabras a la vez).

Los dos videos no deben repetir tema, equipo protagonista ni gancho. Revisa `stories/` para no repetir los temas de los últimos 7 días.

1. **Instalar** (una vez por sesión): `bash setup.sh`
2. **Elegir los temas.** Video A: primero corre `python3 engine/noticias.py` y lee `noticias/AAAA-MM-DD.md` (temas de las últimas 36 h ya agrupados y ordenados, con ⭐ si es de FC Juárez y ⚠️ si se parece a una historia reciente). Si termina con código 2 (sin internet desde la terminal, como en la nube), busca en la web lo más relevante de Liga MX de las últimas 24–48 h y el calendario de hoy. Ese archivo son pistas, no datos: el paso 3 sigue siendo obligatorio. Si hay algo de **FC Juárez**, dale prioridad. Video B: elige el siguiente concepto táctico de fútbol 7 que no se haya hecho en `stories/` (revisa los `kind: pizarra` anteriores).
3. **Verificar datos.** Cada número y cada hecho debe salir de una fuente confiable (Mediotiempo, ESPN, Récord, TUDN, Claro Sports, El Informador, sitio oficial de la Liga MX, etc.). Usa WebFetch para leer la nota, no solo el titular. **Nunca inventes ni estimes un dato.** Si no puedes confirmarlo, no lo uses. Anota las URL en `sources`.
4. **Escribir las dos historias** en `stories/AAAA-MM-DD-a-tema-corto.json` (noticia) y `stories/AAAA-MM-DD-b-pizarra-tema.json` (pizarra). Ejemplos: `stories/2026-10-15-juarez-ultimo.json` y `stories/2026-10-16-pizarra-presion-psg.json`.
   - Duración y número de escenas según la tabla de arriba.
   - Escena 1 = gancho fuerte (dato impactante en los primeros 3 s) y campo `"gancho"` en la historia (máx. 7 palabras, `<em>` resalta): `engine/gancho.py` lo pone en etiquetas grandes desde el cuadro 0 (portada). Revisa `salida/<id>/cuadro0.jpg`.
   - Última escena = tipo `question`, con una pregunta polémica y "¡Te leo en los comentarios!" en la voz.
   - `say`: lo que dice la voz. Español mexicano, frases cortas, exclamaciones y preguntas para darle energía. **Números con letra** ("ochenta y cuatro"), nunca dígitos.
   - `captions`: el mismo texto partido en trozos de 2–5 palabras, con dígitos ("84") y `<em>palabra</em>` para resaltar en verde las palabras clave.
   - Textos en pantalla en MAYÚSCULAS y cortos.
5. **Revisar** cada una: `python3 engine/build.py stories/<archivo>.json --preview` y abre `salida/<id>/revision.png` con Read. Revisa que no haya textos encimados o cortados, que todo se lea y que los datos sean correctos. Si hay cuadros que no se distinguen bien, abre los individuales en `salida/<id>/revision/`. Corrige y repite.
6. **Generar los videos**: `python3 engine/build.py stories/<archivo>.json` (~3–5 min cada uno). Quedan en `salida/<id>/<id>.mp4` y el texto para publicar en `salida/<id>/post.txt`, que ya incluye las ligas de `config/ligas.json` que correspondan al `kind` del video (libro, afiliados, publicidad).
7. **Entregar a Alberto**: manda los dos MP4 con SendUserFile. En tu mensaje final, para cada video (A y B) incluye, listo para copiar: la hora exacta sugerida para programarlo hoy, el texto del post con hashtags y las fuentes.
8. **Guardar**: haz commit solo de los JSON de las historias (`salida/` está ignorada) y push a `main`. Si el push falla, continúa.

## Voz en off

El motor de voz se elige en `config/voz.json` (`"motor"`), o para una prueba con `VOZ_MOTOR=<motor> python3 engine/build.py ...`:

| Motor | Qué es | Requisitos |
|---|---|---|
| `kokoro` | Voz offline gratuita (`em_alex`). Respaldo de todos los demás. | Ninguno (lo instala `setup.sh`) |
| `elevenlabs` | Voz más expresiva por API; puede ser la voz clonada de Alberto. Gasta créditos. | Llave en `~/.config/senorfutbol/elevenlabs.key` o `ELEVENLABS_API_KEY`; `voice_id` en `config/voz.json` |
| `chatterbox` | Voz clonada de Alberto a partir de una grabación, con control de emoción (`exageracion`). Gratis y local, licencia MIT; en la Mac usa el chip M. | `python3 -m pip install chatterbox-tts` y la grabación en `chatterbox.referencia` (10–20 s, WAV) |

- Cada computadora puede tener sus propios ajustes en `~/.config/senorfutbol/voz.json` (fuera de git; mismo formato, solo lo que cambia, p. ej. `{"motor": "chatterbox"}`). Tienen prioridad sobre `config/voz.json`.
- Si el motor elegido falla (sin llave, sin internet, sin paquete o sin grabación), el video sale completo con `kokoro` y `build.py` imprime `AVISO:`. Menciona ese aviso en el mensaje final.
- Cada línea se guarda en caché (`~/.cache/senorfutbol/voz/`): la hoja de revisión y el video final usan el mismo audio y ElevenLabs no cobra dos veces. Cambiar el texto de una escena solo regenera esa línea (y, con ElevenLabs, las vecinas, porque usa el contexto para la entonación).
- Nunca guardes la llave de ElevenLabs en el repositorio ni la pongas en un mensaje.
- En la nube no hay acceso a ElevenLabs ni a Hugging Face desde la terminal: ahí siempre sale con `kokoro`.

## Publicación automática (cuando esté configurada)

Después del paso 6, intenta programar cada video directo en la página:

1. Busca en Google Drive (conector) el archivo **`senorfutbol-facebook.json`** con `{"page_id": "...", "token": "..."}`. Nunca copies el token al repositorio, a un commit ni a tu mensaje.
2. Programa cada video con su hora del día (formato `AAAA-MM-DD HH:MM`, hora de Ciudad Juárez):
   `FB_PAGE_ID=<page_id> FB_PAGE_TOKEN=<token> python3 engine/publish.py salida/<id>/<id>.mp4 salida/<id>/post.txt "<hora>"`
3. Si salió bien, en tu mensaje final di que el video **ya quedó programado** y a qué hora (Alberto puede borrarlo en Meta Business Suite si algo no le gusta), y manda igual el MP4 con SendUserFile para que lo vea.
4. Si no existe el archivo, no hay acceso de red a Facebook o la API marca error (token vencido, permisos), entrega como siempre para publicar a mano y explica el error en una línea.

## Esquema de la historia

```json
{
  "id": "2026-10-16-tema",            // igual al nombre del archivo, sin .json
  "header": "LIGA MX · APERTURA 2026",  // línea pequeña bajo la marca
  "voice": "em_alex",                   // voz por defecto (la que eligió Alberto)
  "kind": "noticia",                    // noticia | pizarra (decide qué ligas lleva el post)
  "captionMode": "words",               // subtítulos de 1–2 palabras
  "scenes": [ { "type": "...", "say": "...", "captions": ["..."], "bg": "18", ... } ],
  "post": "Texto para publicar con pregunta al final 👇",
  "hashtags": ["#LigaMX", "..."],
  "sources": ["https://..."]
}
```

Campos comunes de cada escena: `type`, `say`, `captions`, `bg` (palabra o número gigante de fondo, opcional), `speed` (velocidad de voz, 1.05–1.15, def. 1.12), `gap` (silencio después, s, def. 0.3). Colores permitidos donde aplique: `ink`, `green`, `red`.

| type | Para qué | Campos |
|---|---|---|
| `stats` | 1–3 datos gigantes | `items`: [{`n`, `label`, `color`}] |
| `table` | fragmento de tabla general | `title`, `sub`, `rows`: [{`pos`, `team`, `pts`, `hl`}] (máx. 6, `hl:true` resalta), `stamp` (sello rojo opcional) |
| `results` | racha de resultados | `title`, `seq`: ["W","D","L","Q"] (G/E/P, Q = pendiente; máx. 16), `labels` (opcional, def. J1..), `counter`: {`value`, `label` (usa \n), `color`, `plus`, `suffix`} |
| `scoreboard` | marcador con goles animados | `tag`, `home`, `away`, `goals`: [{`side`:"home"/"away", `at`: 0–1 = momento dentro de la línea de voz}], `note`, `noteHL`, `ballsFor` |
| `play` | jugada animada en media cancha | `minute`, `vs`, `sub`, `play`: corner_right, corner_left, cross_right, cross_left, shot, penalty, counter; `passer`, `scorer`, `result` |
| `count` | cuenta regresiva / lo que falta | `big`, `dots` (0–10), `sub`, `subLabel`, `subColor` |
| `headline` | titular de noticia (fichaje, declaración) | `tag`, `title` (usa \n), `sub` |
| `compare` | cara a cara entre dos equipos/jugadores | `title`, `left`, `right`, `rows`: [{`label`, `l`, `r`}] (máx. 4) |
| `ranking` | top con barras (goleo, puntos, etc.) | `title`, `sub`, `rows`: [{`name`, `team`, `val`, `hl`}] (máx. 5) |
| `question` | cierre para comentarios | `pre`, `q` (usa \n), `opts`: [2 opciones, o 3 para “¿Qué harías?”] |
| `board` | **pizarra táctica de fútbol 7** (cancha completa) | ver abajo |
| `trayecto` | **juego “La Trayectoria”**: camisetas de los clubes de un jugador en orden | `clubes` [{`club`, `anio`, `prestamo`, `c`, `c2`, `rayas`}] (máx. 9), `vis` (cuántas se ven desde el inicio), `hasta` (cuántas se ven al final; las demás salen como “?”), `nombre` {`t`, `sub`, `at`} (banda con la respuesta). Ejemplo: `stories/2026-12-12-a-trayectoria-1.json` |
| `once` | **juego “Arma tu Once”**: cancha 4-3-3 con camisetas | `jug` [11 × {`ap`, `c`, `c2`, `rayas`, `at` (-1 = ya está)}] en orden POR, 4 DEF, 3 MED, 3 DEL; `hl` [índices que laten], `hlAt`, `contador` (chip arriba, p. ej. “6 CHIVAS · 5 CRUZ AZUL”), `contadorAt`. Ejemplo: `stories/2026-12-10-a-arma-tu-once-final.json` |
| `grid` | **juego “Cuadrícula”** 3×3: un jugador por casilla que cumpla fila y columna | `cols` y `rows` [3 × {`t` (usa \n), `c` color del club, `tc` color del texto, `rayas` color de las rayas (Chivas)}; sin `c` = condición en negro]; cada casilla es una camiseta vacía con “?” y al llenarse toma los colores de su fila (izquierda) y su columna (derecha), `inherit` (copia la cuadrícula y lo ya llenado de la escena `grid` anterior), `fill` [{`cell` "A2", `t` (apellido, como en la espalda), `num` (dorsal, solo si está verificado), `at`}], `hl` [{`cell`, `at`, `color` red, `label` "DIFÍCIL"}], `foot` + `footAt` (pastilla abajo). Columnas A–C, filas 1–3. Ejemplo: `stories/ejemplo-sf-cuadricula.json` (guarda las respuestas en `respuestas`) |

### Escena `board` (pizarra)

Coordenadas en % de la cancha: `x` 0–100 de izquierda a derecha, `y` 0–100 de arriba (portería rival) a abajo (portería propia).

```json
{"type": "board", "title": "REGLA DE LOS 5 SEGUNDOS", "say": "...", "captions": ["..."],
 "team":  [{"id": "PO", "x": 50, "y": 94}, {"id": "DI", "label": "DF", "x": 32, "y": 78}, ...],   // 7 jugadores verdes (label opcional, máx. 3 letras)
 "rival": [{"id": "R1", "x": 50, "y": 6}, ...],                                                  // rojos
 "ball": "MC",                                   // id del que la tiene o [x, y]
 "inherit": false,                               // true = arranca con las posiciones finales de la escena board anterior (omite team/rival)
 "view": "top",                                  // opcional: acerca la media cancha de arriba (y 0–50 llena toda la pizarra); úsalo en balón parado y jugadas en el área
 "timer": {"from": 5, "label": "SEG", "at": 0.12, "end": 0.95},   // cuenta regresiva opcional
 "note": "EJERCICIO",                            // etiqueta opcional
 "steps": [                                      // momentos dentro de la línea de voz (at 0–1)
   {"at": 0.2, "pos": {"MD": [82, 36]}, "ball": "R6",
    "arrows": [{"from": "MD", "to": [82, 37], "kind": "press"}],   // kind: pass (punteada), run (verde), press (roja); from/to = id o [x,y]; "curve" opcional
    "zone": {"x": 56, "y": 26, "w": 42, "h": 26, "label": "PRESIÓN", "color": "red|green"}, "zoneHold": true, "hit": true}
 ]}
```

Una flecha de carrera o presión debe terminar donde el jugador queda en ese paso (`pos`). Revisa en la hoja de revisión que ningún jugador quede encimado con otro.

## Reglas

- Sin escudos, logos, fotos ni video de transmisiones: solo las gráficas de la plantilla.
- Polémica sí, insultos o burlas a personas no. Nada de promover apuestas.
- Si no hay una noticia de Liga MX con datos verificables ese día, haz un video de contexto (tabla, goleo, carrera por la Liguilla) con datos confirmados, nunca inventados.
- No cambies `engine/` en la tarea diaria salvo que algo esté roto; si lo arreglas, explícalo en el mensaje final.

---

# Documentales horizontales CINEMATIC-2.5D-LONG (desde el 21 dic 2026)

Formato aprobado por Alberto para TODOS los documentales horizontales (Impulso Real miércoles 7 p. m., Señor Fútbol domingo 6 p. m.): personajes 2D caricaturizados en escenarios 3D con luz de cine, plantilla `cine25d` (`engine/cine25d.html`, guía `engine/cine25d.md`). Historias en `documentales/<id>.json`; el render lo hace GitHub Actions (`documental.yml`). Flujo: `agentes/PRODUCTORA.md`; sistema editorial: `agentes/EDITORIAL_CINEMATIC.md`. Lo que sigue (plantillas `plano` y largos) queda como referencia.

# Videos largos para YouTube — Impulso Real

Además de los reels, el repositorio genera **videos largos horizontales (1920×1080, 8–10 min)** para el canal de YouTube **Impulso Real** (historias de estoicismo, liderazgo y fortaleza interior). Sin rostro: tipografía cinemática dorado/negro, íconos de línea que se dibujan, voz en off, música ambiental generada y capítulos.

```bash
python3 engine/build_largo.py largos/<historia>.json --preview   # voz + hoja de revisión (salida/<id>/revision.png)
python3 engine/build_largo.py largos/<historia>.json             # MP4 + miniatura.jpg + subtitulos.srt + youtube.txt
VOZ_MOTOR=chatterbox python3 engine/build_largo.py ...           # con la voz clonada de Alberto (en la Mac)
```

Ejemplo completo: `largos/2026-10-19-epicteto-stockdale.json`. Render: ~30–40 min en la nube (2 procesos); `LARGO_PROCESOS=6` en la Mac lo acelera.

Reglas del guion:
- 1,200–1,400 palabras (≈ 8–9 min), español mexicano, números con letra en `say`. Gancho fuerte en los primeros 30 s, promesa de lo que van a aprender, 3–4 capítulos (`chapter`), ejercicios prácticos y cierre con pregunta para comentarios.
- Cada `say` se parte en oraciones; los campos `s` (índice de oración, desde 0) sincronizan qué aparece en pantalla con lo que dice la voz.
- Cada dato histórico se verifica en una fuente confiable y se anota en `sources`. Si una anécdota no es segura, se dice ("cuenta una historia antigua…").
- Contenido original: nada de clips, fotos ni música de terceros (política de contenido reutilizado/inauténtico de YouTube).

Tipos de escena: `chapter` (n, title), `ink` (icon, kicker, lines[{t, style: big|mid|small|label|tag, color: gold|red|dimc, s}]), `quote` (q, qs, qe, author, pre), `stats` (items[{n, label, s}], foot, footS), `timeline` (title, points[{y, t, s}]), `split` (left/right {title, s, items[{t, s}]}, strikeS, foot), `step` (n, title, items[{t, s}]), `list` (title, items, foot, footY), `duo` (left/right {role, name, s}, arrowS, foot), `end` (q, subS, foot). Íconos: parachute, bars, scroll, chain, column, laurel, sunrise, mind, key, moon. `bg` = palabra gigante de fondo. `thumb` define la miniatura, `youtube` el título/descripción/etiquetas y `cc` los reemplazos de números para los subtítulos.

## Plantilla "plano" (estilo de los reels de TikTok/Facebook) — la que se usa desde el episodio 2

Con `"plantilla": "plano"` en la historia, `build_largo.py` usa `engine/plano.html`: fondo #0F0F10 con cuadrícula, líneas #ECE9E3, acento naranja #FF6A3D, Inter + Lora itálica + DejaVu Sans Mono, igual que la marca de Impulso Real en Facebook, TikTok y YouTube. Es más dinámica: subtítulos palabra por palabra con la palabra actual en naranja, palabras que entran una por una, contadores animados, pulsos en líneas punteadas, zoom en cada oración, barrido naranja entre escenas, partículas y reloj. Alberto pidió este estilo porque al primer video le faltó dinamismo.

- Campos extra de la historia: `"musica": "pulso"` (bombo suave a `"bpm"`), `"speed"` 1.06, `"pausaFrase"` 0.22, `"pausaEscena"` 0.6.
- Duración mínima **8:00** (YouTube solo permite anuncios a mitad del video desde 8 min): ~1,350–1,450 palabras con ese ritmo.
- Escena nueva `route` (viajes/mapas): `title`, `points` [{`x`,`y` en %, `label`, `sub`, `s`, `up`}], `counter` {`value`, `suffix`, `label`, `s`, `dur`}. En `list` hay `center` y los elementos aceptan `d`; en `stats` también.
- Íconos extra: ship, ice, boat, mountain, compass, people, flame, heart (`accIdx` = trazo que va en naranja).
- `thumb` admite `<em>` en el título (palabra en Lora naranja). Ejemplo completo: `largos/2026-10-26-shackleton-endurance.json`. Render ~20–25 min en la nube.

## Reels "diorama" (Impulso Real) — historias en stop-motion de plastilina y papel

`engine/build_diorama.py` anima **imágenes fijas** (estilo diorama: figuras de plastilina, escenarios de papel recortado) sin gastar créditos: cámara (in, out, left, right, up, down, shake, none), "boil" de stop-motion a 12 fps, polvo, grano, viñeta, títulos de dos líneas en Montserrat (negrita + ligera), puntos de progreso por acto, el dial del logo como elemento narrativo (`dias` cuenta, `noche` gira) y cierre con el logo de Impulso Real, pregunta, "IMPULSO REAL" y botón "SEGUIR +". Música por actos (`menor`, `foso` con latido, `mayor`) y efectos (`tambor`, `sello`, `rugido`, `piedra`, `tick`, `papel`, `campana`) generados, sin archivos de terceros.

```bash
python3 engine/build_diorama.py diorama/<historia>.json --preview   # hoja salida/<id>/revision.png (líneas rojas = zona segura)
python3 engine/build_diorama.py diorama/<historia>.json             # MP4 1080x1920 30 fps + post.txt
```

- Imágenes en `diorama/img/<id>/` con los nombres de `img` (p01a, p02…; jpg/png/webp). Voz de ElevenLabs en `diorama/audio/<id>.mp3`: se alinea sola por pausas (`engine/alinear.py`), así que cada `say` debe ser exactamente lo que dice la voz. Sin audio, sale con kokoro (prueba). Ambas carpetas están fuera de git.
- Escena: `say`, `img` [1, o 2 con `split`], `move`, `int` (intensidad del movimiento, def. 1; también `"intensidad"` en la historia), `acto` (1–5), `mus`, `nivel`, `corte` (música en seco al terminar la línea), `fade`, `polvo`, `foco`, `titles` [{`b`, `l`, `pos`: top|high|mid|topleft|topright|left|lowleft|low|center|q, `color`: arena, `caja` (banda oscura detrás, para fondos claros), `big`, `s`, `at`}], `dial` {`tipo`: dias|noche, `n`, `sub`, `s`, `at`, `dur`, `vuelta`, `y`, `r`}, `sfx` [{`k`, `s`, `at`, `d`, `g`}]. Última escena `"tipo": "cierre"`. Ejemplo: `diorama/2026-10-30-daniel-foso.json`. Extras: `chip` (etiqueta de año/lugar arriba a la izquierda, p. ej. "1986 · MÉXICO"; baja los títulos altos para no encimarse) y `clip` (nombre de un video `<clip>.mp4` en la carpeta de imágenes, p. ej. de Gemini/Veo: se usa a 12 fps con look stop-motion y se queda en el último cuadro; si falta, se usa `img`). Ejemplo con todo: `diorama/2026-11-03-maradona-youtube.json`. Para usar imágenes y clips horizontales en un reel vertical: `"componer": {"alto": 1250, "x": {"m02": 0.7}}` (la escena nítida al centro sobre la misma imagen desenfocada; `x` = punto horizontal 0–1 que queda al centro). Ejemplo: `diorama/2026-11-03-maradona-reel.json`. Escenas `"tipo": "recorte"` = periódico animado sin imágenes (palabras recortadas que caen una por una con sonido de papel): `recorte` {`titulo` (líneas separadas con `|`), `sub` (bajada en máquina de escribir), `marca` (índice de palabra que se encierra con marcador rojo), `sello` y `selloAt` (sello de goma), `lista` (recortes pequeños)}; en la historia `periodico` y `edicion` cambian el encabezado. Ejemplo: `diorama/2026-11-04-proposito.json`.
- **Plantilla "infografia"** (`"plantilla": "infografia"` en la historia, `engine/infografia.html`): la misma historia SIN imágenes, todo dibujado en código al estilo de las historias animadas de TikTok — personajes genéricos con volumen (sin parecido a nadie), multitudes, mapas con rutas, contadores, subtítulos palabra por palabra arriba con la palabra actual en naranja, brasas y cierre de marca. Escena: `say`, `vis` (isla, barco, corazon, camiseta, lluvia, goles, camilla, trofeo, mundiales, frase), `tag` (píldora naranja), `cnt` [{`n`, `l`, `s`, `at`, `dur`, `y`, `pre`, `suf`, `color`: red}], `mus`, `acto`, `sfx`; cierre con `"tipo": "cierre"` y `q` [línea 1, línea 2]. Para un tema nuevo se agregan funciones `V.<vis>` en la plantilla. Ejemplo: `diorama/2026-11-05-cristiano-infografia.json`.
- **Plantilla "papel"** (`"plantilla": "papel"`, `engine/papel.html`): video explicativo en PAPEL RECORTADO sin imágenes — piezas con borde irregular, sombra, textura y boil a 12 fps, personajes de papel genéricos, subtítulos en tira de papel con marcador naranja. Escena: `say`, `vis` (jalar, venda, escalera, rebote, cuerda, pregunta, consecuencias, limite, cerca, puerta), `tag` (número en círculo), `titulo` (cartel), `mus`, `acto`, `sfx` (usa `papel`); cierre con `q`. Ejemplo: `diorama/2026-11-17-no-puedes-cambiar.json`. Funciona también en horizontal (`"formato": "horizontal"`): las escenas `V2` (polvo, plaga, librero, nasa, despedida, cohete, saturno, ola, mensajes, hielo, agujero, teseracto, reloj, estacion, leccion, abrazo) se dibujan en un escenario de 1000×1000 que sirve para los dos formatos; `thumb` [2 líneas] + `window.THUMB` da la miniatura. Ejemplo: `diorama/2026-11-17-interestelar-reel.json` y `-youtube.json` (comparten audio). Escenas de La llegada: futuro, mapa, reclutan, concha, logograma, pizarra, alarma, herramienta, bomba, tiempo, hija, llamada, partida, decision, circulo (`diorama/2026-11-17-la-llegada-*.json`). Escenas de Nin (samurái): kanji, paciencia, sol_nieve, motivacion, tres, microondas, roca, gotas, minuto, reto (`diorama/2026-11-18-nin-samurai-*.json`). Escenas de La piedra: piedra, tropiezo, proyectil, construye, asiento, juguete, honda, marmol, diferencia, camino, escalon (`diorama/2026-11-18-la-piedra-*.json`); `fig` acepta `piel`. Escenas de Hamlet: elsinor, boda, fantasma, veneno, locura, ser, teatro, tapiz, ofelia, calavera, duelo, final, dudar, ahora (`diorama/2026-11-19-hamlet-*.json`). Escena genérica `vis: "arma"` (sin escribir código): `arma` {`fondo`: dia|noche|atardecer|amanecer|interior|campo|ciudad|ring, `luz`, `figs` [{`x`,`y`,`h`,`o` (opciones de fig), `guantes`, `camina` [x0,x1], `cae` {s,f,dur}, `sube` {s,f,n}, `salta`, `s`,`f`}], `props` [{`k`: pan|pez|roca|corazon|lista(`titulo`,`items`)|escalera|cinturon|gente|cuerdas|campana|luna|sol|canasta, `x`,`y`,`s_`,`s`,`f`}], `carteles` [{`t`,`x`,`y`,`col`,`size`,`s`,`f`,`tacha`}], `contador` {de,a,pre,suf,y,s,f,dur}}; ejemplos `diorama/2026-11-21-*-reel.json`. Escenas de Los Amantes de Teruel: teruel, pobre, plazo, guerra, espera, bodaT, regreso, beso, funeral, juntos, mausoleo, tiempoAmor, abrazoYa (`diorama/2026-11-19-amantes-teruel-*.json`).
- **Plantilla "iso"** (`"plantilla": "iso"`, `engine/iso.html`) — **Señor Fútbol, video de las 17:00** (`"marca": "senorfutbol"` pone su logo y el cierre "SÍGUENOS +"): mundo 3D isométrico dibujado en código, estilo de los videos de referencia de Alberto (estadio con gente que se arma por partes; cancha 3D con jugadores marcados). Mundo en metros (x ancho, y largo, z alto; centro de la cancha = 0,0). Cámara por escena: `cam` {`rot` (°), `e` (elevación °, 90 = desde arriba), `zoom` (px/m), `t` [x,y], `cy` (0–1)}, `cam2` (a dónde se mueve durante la escena) y `camSteps` [{`s`,`at`,`cam`,`dur`}]. Subtítulos palabra por palabra arriba (palabra actual en verde), `titulo` (cartel, `tituloAt`), `tag`, `cnt` (contadores como en infografía, con `s`/`at`).
  - `"vis": "explica"`: `fondo` cielo|lluvia|noche|pasto y `obj` [{`k`, … , `s`/`at` para aparecer, `dur`, `hasta`}]: `cancha` {`tipo` f11|f7|f5, `ancho`, `largo`, `x`, `y`, `rot`, `base` (losa de maqueta)}, `estadio` {`forma` rect|esquinas|oval, `ancho`, `largo`, `filas`, `techo` no|anillo, `cables`, `gente` 0–1, `salta`; las gradas suben al aparecer}, `gradas` {`x`,`y`,`rot`,`largo`,`filas`,`techo` voladizo|postes, `techoAS` {s,at} para que el techo aparezca después}, `persona` {`x`,`y`,`eq` a|b|po|c|n, `esc` (6–8 para que se vea en tomas abiertas), `num`, `anillo`}, `fila` (n personas), `caja` {x,y,z,w,d,h,rot,color}, `porteria`, `balon`, `cota` {`de`,`a`,`z`,`t`,`color`} (medida con etiqueta), `flecha` {`de`,`a`,`tipo` carrera|pase|presion,`curva`}, `zona`, `etiqueta` {x,y,z,t,`bg` lime|red}, `arboles` {pts}.
  - `"vis": "jugada"`: cancha 3D (`"cancha"`: f7 por defecto) con coordenadas de pizarra 0–100 (igual que la escena `board`: y 0 = portería rival): `team`, `rival` [{`id`,`x`,`y`,`eq`,`label` ("TÚ"),`num`}], `ball`, `inherit`, `sigue` (cámara sigue al balón), `steps` [{`s`,`at`,`pos`,`ball`,`arrows` (kind pass|run|press),`zone`,`tags` {id: "ÚLTIMO"} (etiqueta azul),`marca` [ids] (anillo que late),`pausa` (chip "❚❚ EN PAUSA"),`cam`,`dur`}]. Chip "FÚTBOL 7" arriba a la izquierda (`chip` lo cambia).
  - `"tema"`: `"azul"` (pizarras) o `"esmeralda"` (serie “La jugada que nadie vio”: cancha verde esmeralda, estadio negro, equipos `eq: "k"` negro y `eq: "w"` blanco; con `"cancha": "f11"` usa `"esc": 5.2` para que se vean los jugadores). Ejemplo y kit completo (guion, storyboard, SRT, portada, textos, ideas): `diorama/2026-12-08-sf-jugada-nadie-vio-1.json` y `kits/2026-12-08-sf-jugada-nadie-vio-1/`.
  - `opciones` {`items` [3 textos], `s`/`at`, `correcta` (índice), `revela` {`s`,`at`} (ilumina la correcta y luego se van), `dura`}: tarjetas A/B/C sobre la cancha para “¿Qué harías?” (ejemplo `diorama/2026-12-15-sf-que-harias-2contra1.json`).
  - Cierre `"tipo": "cierre"` con `q` [2 líneas] y `opts` [2 opciones]. Ejemplos: `diorama/2026-11-23-sf-explica-medidas-cancha.json` y `diorama/ejemplo-sf-jugada-3d.json`.
- **Plantilla "cine"** (`"plantilla": "cine"`, `engine/cine.html`) — **Señor Fútbol, mini documentales animados en 3D real** (prueba del 8 dic 2026; desde el 9 dic la producción diaria va en la plantilla "personas", así que esta solo se usa si Alberto la pide). Three.js (WebGL, copia local en `engine/vendor/three/`, licencia MIT) con estadio de noche (tribunas con público que salta, reflectores con conos de luz, pantallas LED propias), pasto en 3D, jugadores con proporciones humanas y animación de cuerpo completo, sombras, niebla, profundidad de campo, brillo, grano y viñeta. Render con llvmpipe (~1.3 s por cuadro en la nube: un video de 30 s tarda ~20 min). Campos de la historia: `"jugada": "penal"` (coreografía: coloca el balón, camina atrás, carrera, golpeo, estirada y atajada, el portero festeja y el tirador se lleva las manos a la cabeza), `"mapa"` [{`s`, `at`, `a`}] (qué segundo de la acción toca en cada punto de cada escena: así se hace la cámara lenta), `"kit"` {`tirador`, `portero`: `c`, `c2`, `short`, `medias`, `botas`, `num`, `numc`, `guantes`, `piel`, `pelo`}, `"clave"` (palabras del subtítulo en verde), `"aviso"` (chip arriba; def. “RECREACIÓN ILUSTRATIVA”), `"inicio"`/`"cola"`/`"pausaEscena"` para ajustar la duración. Escena: `say`, `cam` [{`at`, `pos`, `mira`, `fov`, `foco`, `ap`}] — `pos`/`mira`/`foco` aceptan `[x,y,z]` (metros; portería en z=0, punto penal en z=11), `"balon"`, `"tirador.pies|cabeza|pecho|cadera|apoyo"`, `"portero.manos|cabeza|…"` o {`de`, `off`} para seguir algo; `ap` = apertura (0.0007 normal, 0.003 primer plano con fondo muy desenfocado) —, `temblor` (cámara en mano), `ocultar` ["portero"] (toma subjetiva), `pistas` [{`t`, `de`, `at`, `dur`, `lado`}] (máx. 3 etiquetas discretas), `mus` (foso = tensión, mayor = desenlace), `sfx` (`silbato`, `patada`, `manos`, `ovacion`; el murmullo `estadio` va solo). Cierre `"tipo": "cierre"` con `q` (2 líneas, \n): pregunta y firma breves sobre la última toma, sin tarjeta fija. Ejemplo completo: `diorama/2026-12-09-sf-cine-portero-penal.json` y su kit en `kits/2026-12-09-sf-cine-portero-penal/`. Para jugadas nuevas (tiro libre, remate, atajada a mano cambiada…) se agrega otra coreografía en la plantilla junto a la del penal.
- **Plantilla "explica"** (`"plantilla": "explica"`, `engine/explica.html`) — **Impulso Real · Consejo explicado (12:00)**, al estilo de los explicadores que mandó Alberto (glorieta, punto ciego, sillita del niño): fondo oscuro, dibujos planos, subtítulos palabra por palabra con la palabra actual en chip amarillo, chip de paso arriba y cámara que siempre se mueve. Escena: `say`, `fondo` (oscuro|cocina|cuarto|noche|calle|verde), `cam` {`z`, `x`, `y`} y `cam2` (a dónde va; sin `cam2` empuja 6 %), `chip` {`n` ("PASO 1", "PROHIBIDO"), `t`, `col`: amarillo|rojo|verde|azul}, `pie` {`t`, `col`, `s`, `at`} (pastilla abajo), `flash` {`s`,`at`,`col`}, `tiembla` {`s`,`at`} y `obj` [{`k`, `x`, `y` (pie del objeto, en px de 1080×1920), `s_` (escala), `rot`, `espejo`, `s`/`at` (aparece con rebote), `hasta` {`s`,`at`} (se va), `mov` {`a`: [x,y], `s`, `at`, `dur`}, `late`, `flota`}]. Objetos: persona {`ropa`, `piel`, `pelo`, `pantalon`, `nino`, `largo`, `cara`: feliz|serio|susto, `pose`: frente|brazos|alto|senala}, bebe, auto {`vista`: arriba|lado, `col`}, casa {`luz`}, estufa {`fuego`}, sarten {`fuego`: true|"grande", `tapa`}, olla {`vapor`}, fuego {`w`,`h`}, tapa, extintor, vaso, gota, enchufe {`protector`}, medicina, pastillas, botiquin, telefono {`t`, `sub`, `pantalla`}, reloj {`gira`, `t`}, cama, puerta {`candado`}, ventana {`noche`, `abierta`}, escalera {`reja`}, llave, candado, foco {`on`}, termometro {`nivel`, `t`}, tina, plato, mesa, silla, alerta, corazon, calendario {`t`, `sub`}, dinero, mochila, perro, basura, cubeta; y para armar lo que falte: rect {`w`,`h`,`r`,`col`}, circ {`r`}, texto {`t`,`size`,`col`}, etiqueta {`t`,`col`,`size`}, numero {`t`,`r`,`col`}, marca {`tipo`: ok|no} (✓/✗), tache (✗ grande), zona {`w`,`h`,`col`,`t`} (área que brilla), anillo (pulso), flecha {`de`, `a`, `curva`, `col`, `punteada`, `dur`} (se dibuja), contador {`de`,`a`,`pre`,`suf`,`l`}, resumen {`titulo`, `items` ("\n" = renglón chico), `paso`}. Cierre `"tipo": "cierre"` con `q` [2 líneas] y `opts` [2 opciones]. Ejemplo completo: `diorama/ejemplo-ir-consejo-aceite-sarten.json`.
- **Plantilla "sombra"** (`"plantilla": "sombra"`, `engine/sombra.html`, Three.js en `engine/vendor/three.min.js`) — **Impulso Real · historias 3D minimalistas** (pedido de Alberto, 8 dic 2026): fondo negro, luz naranja/dorada, sombras reales, polvo dorado, bloom, grano y cámara siempre en movimiento. Personaje fijo de la serie: **El Andante**, maniquí 3D sin rostro (grafito mate) con una "chispa" naranja en el pecho y un anillo de luz en el cuello que se apaga cuando pospone y se enciende cuando actúa; su "otra versión" es el mismo cuerpo en cobre iluminado. Subtítulos de 1–3 palabras a 1430 px (palabra actual en naranja #FF6A3D), corte por negro entre escenas y cierre con logo, pregunta (`q`), IMPULSO REAL y SEGUIR +. Escena: `say`, `vis`, `mus`, `nivel`, `sfx`, `gap` (silencio extra después de la línea, para que la acción respire). `vis` disponibles: `calendario` (sentado de perfil, las hojas de un año se arrancan cada vez más rápido), `metas` (tres paneles de luz: se medio levanta en la oración 0, estira el brazo en la 1 y se recarga en la 2; cada meta se apaga al terminar su oración), `dividido` (pantalla dividida: él quieto en luz fría a la izquierda, su otra versión construye un camino de losas encendidas a la derecha), `luz` (se levanta en la oración 0, la chispa se enciende y en la oración 1 al 62 % da el primer paso hacia una puerta de luz). Voz recomendada: `"tts": "edge", "edge_voz": "es-MX-JorgeNeural", "edge_tono": "-6Hz"` (o ElevenLabs Dylan Arony con `tts_respaldo`), `speed` ≈ 0.93, `pausaFrase` 0.6. Para una historia nueva se agrega una función `VIS.<nombre>(i, t, r, D)` que coloca personajes (`colocar`, `aplicar` con `POSE`/`mixP`/`caminar`, `chispa`), luces y cámara (`setCam`, `camLerp`) en función del tiempo (cada cuadro se puede renderizar suelto). Render en la nube ≈ 1 cuadro por segundo (32 s ≈ 16 min). Ejemplo: `diorama/2026-12-08-ir-sombra-manana-reel.json`.
- **Plantilla "personas"** (`"plantilla": "personas"`, `engine/personas.html` + `engine/p2d/`) — **formato de TODOS los reels diarios de Impulso Real y Señor Fútbol desde el 9 dic 2026 (Alberto aprobó los pilotos el 8 dic)**; ejemplos: `diorama/piloto-ir-manana-2d.json` y `diorama/piloto-sf-penal-2d.json`; reglas de producción en `agentes/AGENTES.md` → «PLAN 8 DIC». Personajes humanos 2D articulados con cara expresiva (ojos, párpados, cejas, boca, pelo, ropa), biblioteca de personajes de IR y SF, 14 expresiones, poses y ciclos de caminar/correr, 21 escenarios (casa, oficina, calle, gimnasio, estadio, cancha, vestidor…), utilería animada, cámara con paneos y acercamientos, pantalla dividida, pausa de análisis con flechas y círculos, globos de diálogo, subtítulos arriba estilo referencia (claves en recuadro con `resalta`) y cierre con el carnero de IR o el logo de SF (`"marca"`). Esquema, listas y reglas en **`engine/p2d/LEEME.md`**; licencias en `engine/p2d/LICENCIAS.md`. Render local sin Claude: `python3 engine/producir.py` (videos de `cola/` del día).
- Plantilla "toon" (`engine/toon.html`, `toon/README.md`): pilotos 2D alternativos hechos en otra sesión el mismo 8 dic (`toon/piloto-*.json`). **No es para el diario**: el formato aprobado es «personas» (arriba). Se conserva solo para comparar y reutilizar ideas.
- Video largo de YouTube: `"formato": "horizontal"` (1920×1080), `"actos"` (número de puntos), escenas `"tipo": "capitulo"` con `cap` y `cap_titulo` (la voz también dice el capítulo), `"youtube"` {titulo, descripcion, hashtags, etiquetas} → `youtube.txt` con capítulos, `subtitulos.srt` y `miniatura.jpg` (escena `"miniatura"`). Ambiente `"ambiente": "olas"` y efectos `trueno`, `agua`. Voz gratis sin ElevenLabs: `"tts": "edge"` en la historia (voces de Microsoft; `"edge_voz"`, p. ej. es-MX-DaliaNeural; necesita internet, en la nube el certificado del proxy debe estar en certifi). Sonidos descargados libres de derechos en `diorama/sonidos/<nombre>.mp3` reemplazan al efecto generado del mismo nombre (tambor, campana, olas…), y `"musica_archivo"` usa una pista propia en bucle. Si la voz viene en partes (`<id>_1.mp3`, `<id>_2.mp3`…), se unen solas. Ejemplos: `diorama/2026-10-31-jonas-youtube.json` (≈8:15) y `diorama/2026-10-31-jonas-reel.json`; guiones para pegar en ElevenLabs en `diorama/guiones/`.

---

# Reels ANIME ÉPICO "El día que…" (Señor Fútbol e Impulso Real)

`engine/build_anime.py` arma el formato de anime deportivo de TikTok: 1080×1920 negro, título fijo de 2 líneas arriba, imagen 16:9 al centro, subtítulos abajo, **diálogos cortos de personajes (sin narrador)**, corte cada ~2 s, música épica generada con silencio antes del clímax, cámara lenta, flash, temblor, líneas de velocidad, ovación y cierre de la marca (`"marca": "senorfutbol" | "impulso"`). Todo lo del formato (estructura en 6 actos, estilo de dibujo, prompts, modos gratis/híbrido/completo, reglas de monetización y esquema) está en **`anime/BIBLIA.md`**: léela antes de escribir una historia.

```bash
python3 engine/build_anime.py anime/<id>.json --prompts   # prompts para generar las imágenes/clips
python3 engine/build_anime.py anime/<id>.json             # salida/<id>/<id>.mp4 + portada.jpg + revision.jpg + post.txt
```

Imágenes/clips en `anime/img/<carpeta>/tNN.png|mp4` y audios propios en `anime/audio/` (fuera de git). Si falta una imagen sale una tarjeta con su prompt. Sin escudos ni logos en los dibujos; jugadores reales solo como personajes inspirados. Plantillas: `anime/2026-11-05-portero-ultimo-minuto.json` y `anime/2026-11-05-david-goliat.json`.

---

# Así funciona · 3D Technical Explainer, cel shading (desde el 24 dic 2026, piloto)

Línea adicional de SF e IR (pedido de Alberto: «agrega este estilo de videos, no cambies lo calendarizado»): objetos 3D con sombreado cel y contorno negro, vista explotada, corte transversal y flujos internos. Motor elegido (24 dic): plantilla `explicador3d` v2 (`engine/explicador3d.html`, guía `engine/explicador3d.md`); la plantilla `tecnico` queda archivada. Historias en `tecnico/`, reglas en `agentes/AGENTES.md` → «ASÍ FUNCIONA» y «🎬 FORMATO DE VIDEO DE IMPULSO REAL». IR: aprobado como pieza extra diaria a las 20:45. SF («La Ciencia del Fútbol»): pruebas en revisión con el agente de SF.

```bash
python3 engine/build_diorama.py tecnico/<id>.json --preview
```

---

# Videos diarios de Impulso Real: plastilina 3D y cómic (desde el 16 dic 2026)

Alberto los aprobó el 15 dic 2026 en lugar de la plantilla 2D «personas» (que sigue vigente en Señor Fútbol). Los temas no cambian: salen de la hoja Temario. Guía única: **`engine/plastilina/LEEME.md`**.

```bash
python3 engine/build_plastilina.py plastilina/<id>.json --preview   # hoja de revisión; el MP4 lo renderiza plastilina.yml al hacer push
python3 engine/build_comic.py comic/<id>.json                       # presentador ilustrado, ~2 min
```

---

# Presentador de Señor Fútbol: la mascota del logo (desde el 15 dic 2026)

`engine/build_diorama.py diorama/<id>.json` con `"plantilla": "mascota"`: el Señor Fútbol del logo habla, baila y presenta la nota con cumbia. Guía: `presentador/LEEME.md`. Ejemplo: `diorama/2026-12-15-sf-mascota-champions.json`.

## Retirado (no usar): presentador con la foto de Alberto

`engine/presentador.py presentador/<id>.json`: Alberto habla a cámara (su foto con lipsync de SadTalker, voz edge Jorge) mezclado con gráficos de los posts del día, subtítulos palabra por palabra y la etiqueta «Animación y voz con IA». Instalación: `bash presentador/instalar.sh`. Las fotos de los escenarios están en el Drive de Alberto («SF Presentador») y **no van en git**. Proceso, costos y límites: `presentador/LEEME.md`.

---

# Posts de foto para Facebook (no reels)

`engine/build_post.py posts/<id>.json` → `salida/<id>/<id>.jpg` (1080×1350) + `post.txt`. Frase o dato grande (`texto` con `<em>`), `kicker`, `autor` o `dato`, y `pregunta` en la banda de abajo con el logo de la página (`pagina`: impulsoreal = negro/naranja; senorfutbol = papel/verde). En la cola van con `"motor": "post"` y `"redes": ["facebook"]`; el publicador los programa con `/photos` (`scheduled_publish_time`). Horarios y reglas en `agentes/AGENTES.md`.

---

# Marca personal de Alberto (LinkedIn / Facebook personal)

`engine/build_infografia_ag.py personal/ejemplos/<id>.json` → `salida/<id>/<id>.png`: infografías azul marino/dorado con su firma de Director Comercial y Consultor. Ver `personal/README.md`. La usa la tarea programada "Noticias tech para FB y LinkedIn personal".
