# Señor Fútbol 4.0 — Reestructuración estratégica (aprobada por Alberto el 25 dic 2026)

> **Manda sobre todo lo anterior de Señor Fútbol** (SF 3.0, mascota presentadora, Deportivo La Cuota, PLAN 8 DIC en lo que toca a SF).
> **Capa adicional desde el 29 dic 2026: `agentes/SF-SERIES.md`** (10 series permanentes y 8 publicaciones extra al día, con su propia tarea programada). No cambia nada de esta guía; las series usan las plantillas nuevas de `build_sf4.py` (debate, sentencia, var, portada, humor, once_aficion) y el humor tipográfico original sí está permitido ahí (sin mascota).
> Filosofía: **informar rápido, diseñar excepcionalmente y publicar cuando el aficionado está buscando información.**
> Prueba de **30 días: del 26 dic 2026 al 24 ene 2027.** Lo publicado antes no se borra: es la referencia para medir.

## 1. Qué se suspende (desde el 26 dic)
| Formato | Estado | Nota |
|---|---|---|
| Mascota presentadora (`plantilla: mascota`) | **Suspendido** | El logo sigue como marca de la página; no aparece en gráficas ni videos nuevos |
| Deportivo La Cuota (2D «personas», elenco `la-cuota`) | **Suspendido** | Historias de barrio y ficción |
| Leyendas del Tri en 2D (personajes animados) | **Suspendido** | Las historias reales vuelven solo si se ligan a la actualidad y en la plantilla `deportivo` (sin personajes) |
| Gráficas de humor SF 3.0 (`build_post.py` estilo editorial con mascota) | **Suspendido** | Las sustituye `engine/build_sf4.py` |
| Juegos con personajes (cuadrícula, once, trayectoria) | **Suspendido** | |
| Documental dominical 2.5D con personajes | **Pausado** | Vuelve como análisis horizontal sin personajes cuando exista la plantilla horizontal |
| **La Ciencia del Fútbol 3D** | **Se queda dentro del 10 %** (decisión de Alberto, 25 dic) | No es diaria: máx. 2–3 por semana y, cuando se pueda, ligada a algo de la jornada (un penal fallado, un gol de tiro libre, el VAR del día) |

Las piezas que ya estaban programadas para el 25 dic salen igual (decisión de Alberto).

## 2. Mezcla de la prueba de 30 días
**Por formato (recursos):** 50 % imágenes informativas y resultados · 40 % videos cortos de actualidad · 10 % videos horizontales de análisis.
**Por tema:** 35 % resultados y noticias de partidos importantes · 25 % actualidad y fichajes · 20 % estadísticas y comparativas · 10 % análisis y debate · 10 % curiosidades e historias reales ligadas a la actualidad.

**Temas: SOLO estos (pedido de Alberto, 25 dic: «nada más que sea noticias de…»):** Premier League · Champions League · Liga MX · Real Madrid · Barcelona · PSG · Cristiano Ronaldo · Messi. Todo lo demás queda fuera (otras ligas, Selección, Femenil, mexicanos en el extranjero), salvo que el hecho toque a uno de estos (p. ej. un mexicano que juega la Champions o la Premier). Cada día se eligen las noticias y partidos de esta lista con más interés para el aficionado mexicano.

## 3. Calendario diario (hora de Ciudad Juárez; se ajusta cada semana con datos)
| Hora | Pieza | Formato |
|---|---|---|
| 07:00 | Agenda futbolística del día | Imagen `agenda` |
| 09:00 | Noticia internacional | Imagen `ultima` / `fichaje` |
| 12:00 | Estadística o comparativa | Imagen `comparativa` / `tabla` / `destacado`, o video |
| 13:00 | La Ciencia del Fútbol (solo los días que toque, máx. 2–3 por semana) | Video 3D |
| 14:00 | Actualidad deportiva | Video corto `deportivo` (20–45 s) |
| 17:00 | Noticias y previas de los partidos de la noche | Imagen o video |
| Al terminar cada partido prioritario | Resultado final | Imagen `resultado` + video corto si el partido lo amerita |
| 21:30–23:00 | **EL FÚTBOL DEL DÍA — Señor Fútbol** | Video 45–90 s |

- Mínimo 60 min entre piezas que no sean resultados. Windsor permite hasta 30 publicaciones al día.
- Sin partidos relevantes: noticias confirmadas, fichajes, estadísticas o la agenda que viene. **Nunca relleno.**
- Si una hora ya pasó o faltan menos de 25 min, la pieza pasa a la siguiente media hora libre o no se hace.

## 4. Cobertura de partidos (antes, durante y después)
- **Antes:** horario, alineaciones confirmadas (solo cuando el club o la liga las publique), antecedentes, jugadores clave, estadística y diseño del enfrentamiento.
- **Durante:** marcador, goles, expulsiones y medio tiempo. **Límite real:** los agentes corren en horarios fijos (06:07 activa; 15:37 y 21:03 en cuanto Alberto apruebe crear esas dos tareas), así que «durante» solo se cubre si una corrida cae con el partido en juego. Para un partido de máxima prioridad (clásico, final, México, liguilla) el agente de la mañana puede crear UNA corrida extra de una sola vez al final del partido (create_trigger con `run_once_at`); nada más.
- **Después:** resultado final, autores de los goles, jugador destacado (si no hay reconocimiento oficial, decir «selección editorial de Señor Fútbol»), estadística, consecuencia en la tabla, próximo partido y una pregunta concreta. Se publica en cuanto una fuente confiable confirma el resultado.

## 5. Plantillas
### Gráficas 1080×1350 — `engine/build_sf4.py` (nuevo, 25 dic)
`resultado` · `medio_tiempo` · `gol` · `ultima` · `fichaje` · `alineacion` · `tabla` · `destacado` · `comparativa` · `agenda`. Esquema en el docstring; ejemplos en `posts/ejemplos-sf4/`. Negro #0B0D10, verde lima #C4F52B, blanco cálido #F2F1EB, rojo #FF3B30 solo para ÚLTIMA HORA/EN VIVO/GOL; Bebas Neue en titulares y números. Colores de los clubes solo como barras o bloques. **Sin mascota, sin escudos, sin logos.**
Archivos: `posts/AAAA-MM-DD-sf4-<HHMM>-<tema>.json` → `python3 engine/build_sf4.py <json>` → `salida/<id>/<id>.jpg` y copia en `docs/tarjetas/` (liga raw para Windsor).

### Video vertical 1080×1920 — plantilla `deportivo` (`engine/deportivo.html`, motor diorama)
`"plantilla": "deportivo"`, `"mus": "deportivo"` (pulso original de 124 bpm), `"liga"`, `"colores"` [c1, c2] de los equipos. Escena: `say`, `resalta`, `chip` {t, s, at, rojo}, `colores`, `golpes`, `fuente` y `graf` [{k, s/at o r, hasta, ya}]:
`marcador` {local, visita, cl, cv, gl, gv, min, goles [{lado l|v, s, at}] (el gol suma y truena «¡GOL!»), autores {l, v}} · `titular` {t (\n), hl [renglones en lima], sub} · `dato` {n, l, cuenta, pre, suf} · `barras` {titulo, items [{t, v, c}], base} · `versus` {l, r, filas [{label, l, r, mejor}]} · `tabla` {titulo, filas [{pos, t, pts, hl, c}]} · `lista` {titulo, items [{a, t, c}]} (goles con minuto, agenda con hora). Cierre `"tipo": "cierre"` con `q` [2 líneas] y `opts` [2]. Ejemplo: `diorama/ejemplo-sf4-resultado.json`.
**Estructura obligatoria:** 0–3 s titular impactante y resultado (gancho escrito en el cuadro 0) · 3–10 s contexto · 10–25 s goles, protagonistas y estadísticas · 25–35 s impacto (tabla, consecuencia) · cierre con pregunta futbolística concreta. 20–45 s; «El Fútbol del Día» 45–90 s.
Remotion: no hace falta por ahora; esta plantilla hace lo mismo (JSON → video) y se renderiza gratis en GitHub Actions. Si algún día se cambia, ojo con su licencia para empresas.

### Estilo «mesa de trabajo» — **el estilo de todos los videos de SF 4.0** (pedido de Alberto, 25 dic, con video de referencia)
`"tema": "mesa"` en la historia (misma plantilla `deportivo`, mismos `graf`): vista desde arriba de una mesa de madera con utilería (vaso de lápices, tela a cuadros, silbato, clip, libreta con la cancha a lápiz); cada gráfico sale impreso como foto con borde crema que cae sobre la mesa y la anterior queda debajo; arriba, el texto se va escribiendo palabra por palabra en versalitas (Cinzel) y las palabras de `resalta` en cursiva (Cormorant). La fuente va en una etiqueta de papel. Cierre: tarjeta de libreta con la pregunta y las opciones. **En este tema no se usa `gancho`**: la primera oración ya aparece escrita en el cuadro 0. Opcional por escena: `recorte` [y0, y1] (zona del gráfico que se imprime; def. [260, 1360]) y `textoY`. Ejemplo: `diorama/ejemplo-sf4-mesa.json`. Los documentales horizontales del 10 % se harán en este mismo estilo cuando exista la versión horizontal.

### Anime «El día que…» (pedido de Alberto, 25 dic, con referencias de anime deportivo)
Para momentos históricos de los 8 temas (p. ej. la chilena de Cristiano a la Juventus). Motor `engine/build_anime.py` (guía `anime/BIBLIA.md`); los dibujos los hace Alberto gratis en **Gemini** (prompts a prueba de rechazos en `anime/prompts-gemini/<id>.md`: personajes originales, sin nombres reales, marcas ni menores) o en su Mac con Open-Generative-AI (`anime/OPEN-GENERATIVE-AI.md`) y los deja en Drive «SF Anime / <id>». **Cada corrida revisa esa carpeta:** si están todas las imágenes de una historia de `anime/`, las descarga a `anime/img/<carpeta>/` (fuera de git), corre `python3 engine/build_anime.py anime/<id>.json`, revisa cuadros con Read, sube el MP4 a la rama «videos» (liga raw) y lo programa por Windsor en el siguiente horario libre (de preferencia 20:00). Hasta 2 por semana. Es la única excepción a «sin personajes»: sin escudos ni marcas, estrella real como personaje inspirado y sin frases inventadas en su boca. Primera historia lista: `anime/2026-12-26-sf-anime-cristiano-chilena.json`. Para cada historia nueva escribe también su `anime/prompts-gemini/<id>.md` con las mismas reglas y mándaselo a Alberto.

### Fotografías
**Sin fotos por ahora** (decisión de Alberto, 25 dic): el proyecto no tiene licencia. Cuando la haya, se agrega un campo `foto` a las plantillas. Nunca fotos, capturas ni clips de transmisiones sin derechos.

## 6. Voz
`"tts": "edge", "edge_voz": "es-MX-JorgeNeural"` en todo. ElevenLabs solo en «El Fútbol del Día» y dentro del tope de 45 videos al mes (`"tts": "elevenlabs", "tts_respaldo": "edge"`). Hoy GitHub no tiene la llave de ElevenLabs: sale con Jorge y el estado trae `aviso`.

## 7. Verificación (cada pieza)
1. Fuentes confiables y oficiales: sitio de la liga o del club, ESPN, TUDN, Mediotiempo, Récord, Claro Sports, Marca, AS, Mundo Deportivo, BBC, Reuters, AP, EFE, The Athletic, UEFA.com, OneFootball (solo como guía de marcador; el dato se confirma en otra fuente).
2. Estado real del partido (terminado, en juego, suspendido) y la fecha de la nota (los buscadores traen la del año pasado).
3. Nombres, marcador, minutos y cifras **con 2 fuentes**. Si no coinciden, no se usa.
4. Rumor ≠ noticia: un rumor no va como titular; si se menciona, dice «se reporta», quién lo reporta y lo que falta confirmar.
5. Diseño → voz (si aplica) → control de calidad → publicación por Windsor → registro.
Si una fuente o integración no está disponible, se dice. **Nunca se inventa información ni se simula una publicación.**

**Calidad (≥ 85 publica; 70–84 mejora; < 70 no sale):** gancho 20 · actualidad y rapidez 20 · exactitud verificada 15 · valor informativo 15 · conversación 10 · calidad visual 10 · monetizable 10.
**RETÉN** (J = «Retenido: revisión de Alberto»): acusaciones, lesiones graves o fallecimientos, temas legales, dopaje sin confirmación del club, patrocinios y derechos dudosos.

## 8. Plataformas
- **Facebook:** todo (gráficas, Reels, estadísticas, debates) por Windsor (`facebook_organic_create_photo_post` / `_video_post`, cuenta 325163200942174) mientras la app de Meta no esté «En vivo».
- **TikTok:** videos dinámicos, resultados, comparativas y resúmenes; los sube Alberto con el texto del mensaje final (no hay publicación automática).
- **YouTube Shorts:** resultados grandes, noticias y análisis breves (`redes_textos.youtube`).
- **YouTube horizontal:** análisis de jornada, rivalidades, fichajes y documentales de 8–10 min **sin personajes** (pendiente: plantilla horizontal).
Cada red con su propio texto (`redes_textos`): primera línea = el dato; una pregunta concreta; 3–5 hashtags del tema; nunca pedir likes ni #fyp.

## 9. Benchmark (referencias, nunca copia)
Somos Invictos (noticias, resultados y estadísticas) · 433 (tendencias y cultura) · B/R Football (calidad gráfica) · ESPN FC (comparativas y debate) · OneFootball (marcadores y alineaciones) · Juanfutbol (lenguaje cercano) · MedioTiempo (fútbol mexicano) · Bolavip (fichajes).
- **Diario (gratis):** revisar titulares de sus sitios web (WebSearch/WebFetch) para detectar los temas del día. Desde la nube no se pueden leer sus métricas de Facebook/Instagram/TikTok: no se inventan.
- **Semanal (viernes, Radar):** vidIQ con tope de 10 créditos para ver publicaciones destacadas de esas cuentas (temas, diseño, duración, horarios). Se toma la estructura, nunca textos, diseños, videos ni identidad visual.

## 10. Indicadores y tablero semanal (domingo, `agentes/sf-control/semana-<fecha>.md`)
Seguidores nuevos · alcance · reproducciones · comentarios · reacciones · compartidos · retención (s promedio) · mejores horarios · 5 mejores y 5 peores · costo y créditos · estado de monetización (Panel). **Comparación contra los 30 días anteriores de SF 3.0** (línea base abajo). Pruebas de una variable a la vez (formato, titular, hora o duración); escalar lo que funciona, ajustar o suspender lo que no, nunca por una sola pieza.

### Línea base SF 3.0 (Windsor, 25 dic 2026)
- Reels de los últimos 14 días: **mediana 262 reproducciones**; dos picos (El Matador 6,704; Once ideal 6,013) y el resto 200–350.
- Personas alcanzadas por día: 564 (24 dic), 776 (23 dic), 846 (22 dic), 10,777 (21 dic, por los dos picos), 1,454 (20 dic).
- Seguidores: 1,624 (25 dic). +10 en la última semana.
- El domingo 27 dic el agente completa la línea base de 30 días (26 nov–25 dic) con Windsor.

## 11. Metas semanales del Panel profesional (captura de Alberto, 29 dic: «tómalos en cuenta para las acciones»)
Semana 27 dic–2 ene: **41 publicaciones públicas (2/41) · 12 reels (2/12)** · 1 reel y 1 publicación con enlace de afiliación (0/1; faltan los enlaces de Mercado Libre de Alberto en `config/ligas.json`) · 5 seguidores ✅. Ritmo hasta el sábado: **≈9 publicaciones y 2–3 videos de SF al día**, siempre ≥ 85 y sin relleno. Detalle y avance: `agentes/AGENTES.md` → «Objetivos semanales del Panel profesional».
- **El Panel no cuadra con lo publicado por Windsor** (≈19 piezas del 27 al 29 dic contra 2 y 2). Prueba de una variable desde el 29 dic en la noche: **El Fútbol del Día se publica con `facebook_organic_create_reel` al momento, dentro de 21:30–23:00** (los Reels no se pueden programar; si falla, `create_video_post` como siempre y se anota). Los demás videos siguen con `create_video_post` hasta ver si el contador del Panel sube con esas piezas.
- Cada corrida anota en su control lo publicado en la semana contra la última captura del Panel.

### Ajuste con datos del Panel (captura de Alberto, 29 dic 5:03 p. m., últimos 30 días 29 nov–28 dic; pidió «agrega reels adicionales si se requiere… continúa con la estrategia funcional»)
- 35,759 visualizaciones (+402 %), 11,786 reproducciones de 3 s (+885 %), 12 de 1 minuto (−70 %), 2 d 12 h de reproducción (+667 %). **Reels 99.2 % de las visualizaciones · fotos 0.7 % · texto 0.2 %.** 98.4 % de no seguidores. «Qué funciona»: **Reels** y **30–45 s**.
- Contenido destacado: **«Cristiano sigue en 992» (28 dic 14:00, primer video SF 4.0 en tema mesa) = 7,087 reproducciones, el mejor de los 30 días**; México 1-0 Alemania 6,710; Once 6,031; Man United último en Navidad 1,563.
- **Regla nueva (manda sobre la mezcla 50/40/10 de la sección 2 mientras dure la meta de reels):** cada día **3–4 videos de SF de 30–45 s** en tema mesa: 14:00 actualidad, video del resultado más importante de la tarde, **un reel extra a las 19:00 todos los días, fines de semana incluidos** (Alberto, 29 dic) (lo hace la corrida de la tarde; la de la mañana puede dejarlo programado si ya tiene el tema) con el mejor tema verificado del día que no tenga video (resultado, fichaje oficial, dato fuerte de los 8 temas) y El Fútbol del Día (45–90 s). Las imágenes se quedan para agenda, noticias y resultados al momento (sirven para informar y para la meta de publicaciones), pero no son las que dan alcance. Cristiano, Messi, Real Madrid, Barça y la Premier son los temas a los que se les da video primero.

## 12. Fuera del fútbol: NFL (pedido de Alberto, 31 dic 2026: «publica partidos de la NFL por lo pronto como algo que diga fuera del fútbol y los resultados de la NFL este fin de semana»)
Excepción a la lista de temas de la sección 2, **mientras Alberto no diga otra cosa**. No cuenta para la mezcla ni desplaza a los 8 temas: va además.
- **Etiqueta obligatoria `"etiqueta": "FUERA DEL FÚTBOL"`** y chip `"liga": "NFL · SEMANA <n>"`; hashtags `#NFL #FueraDelFútbol` + equipos. Nombres de los equipos en inglés, como los dice la afición (Cowboys, Chiefs, 49ers…); «X en Y» = visitante en local. Horas siempre de Cd. Juárez (ET − 2 h).
- **Agenda:** una imagen `agenda` por semana (máx. 7 juegos en la tarjeta; la lista completa en el texto). Semana 17 ya publicada el 31 dic 18:05 (foto 1559049229605751).
- **Resultados (se publican al momento, como los de fútbol; no cuentan para la regla de 60 min):** imagen `resultado` con `estado: "FINAL"`, `cl`/`cv` colores del equipo, `gl`/`gv` puntos; `autores` opcional (solo jugadas de anotación o figuras con 2 fuentes, p. ej. «TD Chase 3er cuarto»); `nota` = consecuencia confirmada (playoffs, división, racha) o nada; `proximo` solo si está confirmado. Imagen propia para Cowboys (el equipo más seguido en México), los juegos de sábado, Sunday Night y Monday Night y cualquier juego que decida división o lugar de playoffs; los demás juegos de un mismo horario van juntos en una tarjeta `agenda` con `"etiqueta": "RESULTADOS NFL"`, `fecha` («DOMINGO 3 · JUEGOS DE LAS 11:00»), `items` [{`h`: "FINAL", `partido`: "COWBOYS 27-24 GIANTS" (ganador primero), `liga`: dato breve}] (máx. 7 por tarjeta; si son más, 2 tarjetas con `facebook_organic_create_multi_photo_post`).
- **Verificación:** marcador final con 2 fuentes (NFL.com, ESPN, CBS Sports, AP, Pro-Football-Reference); nada de apuestas, cuotas ni líneas. Calidad ≥ 85 con la misma rúbrica.
- **Qué corrida publica qué:** 06:07 → lo que terminó la noche anterior (jueves y lunes en la noche, SNF); 15:37 → bloque dominical de las 11:00; 21:03 → juegos de la tarde (sábado 14:30, domingo 14:05/14:25) y los de la noche si ya terminaron. Agenda de la Semana 17 y sus juegos: `agentes/sf-control/agenda-2026-12-31.json` (partidos y próximos); cada corrida de la mañana copia a su agenda los juegos NFL de su día.
- Sin video por ahora (los reels siguen siendo para los 8 temas) salvo que Alberto lo pida.

## 13. Series en Remotion (31 dic 2026, adicionales)
«El Debate de Señor Fútbol» (martes 20:30) y «Leyendas de la Liga MX» (jueves 20:30), un episodio por semana de cada una. Guía completa: `agentes/SF-REMOTION.md`. Las corridas de SF 4.0 y de Series no las producen ni cambian nada por ellas (la pieza de Series de las 20:00 sigue igual); solo evitan poner otra pieza nueva a las 20:30 esos días.
