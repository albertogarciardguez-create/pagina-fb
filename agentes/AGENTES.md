# Agentes de redes — Señor Fútbol e Impulso Real

Tres agentes (tareas programadas de Claude) y un publicador (GitHub Actions) trabajan en cadena. Alberto solo autoriza el temario.

```
Sábado      PLANEADOR ──► temario de la semana en la hoja "Temario" (Autorizado vacío)
                              │  Alberto marca Sí / Sí con cambios / No
Diario      AGENTE IR (5:20 am) y AGENTE SF (8:45 am)
            leen las filas de HOY con "Sí…" ─► escriben la historia ─► revisan la hoja de revisión
            ─► commit de stories|diorama + cola/<id>.json ─► push a main
GitHub      PUBLICADOR (.github/workflows/publicar.yml)
            genera el MP4 ─► Facebook y YouTube programados ─► Instagram y TikTok a su hora
            ─► estado en cola/estado/<id>.json
```

**Hoja de autorización:** [Calendario de contenido · Agentes de redes](https://docs.google.com/spreadsheets/d/1ewGkUnSL1Pk5DqJpj5Ra-ZVddGcYqDM7EW1ksnU3qwg/edit) — ID `1ewGkUnSL1Pk5DqJpj5Ra-ZVddGcYqDM7EW1ksnU3qwg`, pestaña `Temario`.
Columnas: A Fecha (AAAA-MM-DD) · B Hora (HH:MM, Ciudad Juárez) · C Página (`Señor Fútbol` | `Impulso Real`) · D Formato · E Tema · F Gancho / ángulo · G Redes (`FB, IG, YT, TikTok`) · H Autorizado (`Sí` | `Sí con cambios` | `No` | vacío) · I Cambios que pides · J Estado · K Liga.

## Reglas para todos los agentes

- **Nada se produce sin autorización.** Cuenta como autorizada la fila cuya columna H diga `Sí`, `Sí con cambios` o `Autorizado` (sin importar mayúsculas). Si la columna I (Cambios que pides) trae algo, aplícalo siempre. Vacío o `No` = no se hace.
- Gasta pocos tokens: no leas archivos enteros que no necesitas, un solo preview por video salvo que haya errores, mensajes finales cortos.
- Español mexicano. Nunca inventes datos; todo dato real se verifica (ver CLAUDE.md). Sin escudos, logos, fotos ni clips de terceros. Nada de apuestas.
- Nunca pongas tokens ni llaves en el repositorio, en la hoja ni en mensajes. Los secretos viven solo en GitHub.
- Clona con `git clone --depth 30 https://github.com/albertogarciardguez-create/pagina-fb ~/pagina-fb` (tiempo de espera generoso) y corre `bash setup.sh` antes de generar.

## 🟠 ACTUALIZACIÓN AUDIOVISUAL · IR · retro del Panel (21 dic 2026, pedido de Alberto: «tómalo en cuenta y toma acción inmediata»)
Panel de Facebook de Impulso Real, últimos 30 días (21 nov – 20 dic): 12,658 visualizaciones (−19 %), 4,864 reproducciones de 3 s (+8 %), **52 reproducciones de 1 minuto (−89 %)**, 1 d 6 h de reproducción (+1 %). Reels = 99.6 % de las visualizaciones; **no seguidores = 99.5 %**.
Lectura: el 3 s sube, pero casi nadie llega al minuto, porque desde el 16 dic todos los videos duran 44–58 s: **no pueden sumar reproducciones de 1 minuto**. Y casi todo el alcance es de gente que no nos sigue: conseguimos vistas, no seguidores.

Reglas desde el 22 dic (prueba de una sola variable esta semana: la duración):
1. **Toda pieza de modelo A (minidocumental) dura 62–75 s**: plastilina de Grinberg ya está hecha y no se toca; aplica a los cómics de modelo A y, si Alberto lo aprueba, a Paper Cut (su rango actual es 45–60 s). Los modelos B (30–60 s) y C (25–45 s) no cambian sin autorización.
2. Para que lleguen al minuto: gancho en 0–2 s, **re-gancho a los 25–30 s** («pero lo que nadie sabe es…») y **una revelación guardada para los 50–55 s**; la pregunta final va después del segundo 60. Sin relleno: si no hay historia para 62 s, se hace modelo B o C corto.
3. En el control diario, por pieza: duración, % visto y, cuando Windsor lo dé, vistas de 1 minuto. Se compara la mediana de las piezas de ≥62 s contra la de 44–58 s (misma vía, Windsor) el domingo 27 dic. Si el % visto cae más de un tercio y no suben las de 1 minuto, se regresa a 45–58 s.
4. Seguidores (siguiente variable, no esta semana): proponer a Alberto probar el cierre «Sígueme: cada noche una historia que no te contaron» en lugar de la pregunta A/B en una pieza al día.

## 🎬 FORMATO DE VIDEO DE IMPULSO REAL (desde el 16 dic 2026, aprobado por Alberto el 15 dic)
Los videos diarios de Impulso Real son dos: **cómic** a las 12:30 (`"motor": "comic"`) y **plastilina 3D** a las 19:30 (`"motor": "plastilina"`). Reemplazan a la plantilla 2D «personas» solo en Impulso Real; Señor Fútbol no cambia. **Los temas no cambian**: mandan las filas autorizadas de la hoja Temario. A las 16:00 va una **noticia explicada** en cómic (pedido de Alberto, 15 dic): un hecho de las últimas 72 h con 2 fuentes y qué significa para la gente; si ese día no hay noticia verificable, va la gráfica. Máximo 3 piezas al día. Guía: `engine/plastilina/LEEME.md`.

**Publicación por Windsor (Alberto lo autorizó el 16 dic 2026; vale desde el 17 dic):** los reels de Impulso Real salen por Windsor, no por el publicador, hasta que Alberto confirme que la app de Meta está «En vivo». Por Windsor los reels de SF alcanzaron 215–270 reproducciones; por el publicador, los de IR, de 0 a 4.
1. Toda pieza de IR lleva `"solo_render": true` en `cola/<id>.json` (la plastilina también: el publicador solo copia el MP4 ya renderizado al release). Commit y push.
2. Espera a que `cola/estado/<id>.json` traiga `"video"` y programa esa liga con `facebook_organic_create_video_post`: cuenta `148464441688589`, `description` = campo `texto`, `scheduled_publish_time` en UTC (Juárez + 7 h). Gráficas: JPG en `docs/tarjetas/`, liga raw y `facebook_organic_create_photo_post`.
3. Comprueba con `facebook_organic_list_scheduled_posts` (tarda un par de minutos) que salga **una sola vez** a su hora. No repitas la llamada de programar sin revisar antes la lista.
4. Escribe `cola/estado/<id>.json` con `"estado": "completo"` y en `redes.facebook` `ok`, `id`, `url`, `programado` y `"via": "windsor"`; commit y push.
5. Windsor está en plan de prueba (termina cerca del 25 dic). Si ya no deja publicar, quita `solo_render`, usa el publicador como respaldo y dilo en la primera línea del mensaje final y del aviso.
Registra la vía de cada pieza en el control. Si tras 4 reels por Windsor siguen en 1–10 reproducciones, dilo y propón la siguiente prueba.

## 🟧 IMPULSO REAL 2.0 (desde el 14 dic 2026, 07:00) — para Impulso Real manda sobre todo lo de abajo

Alberto emitió el 13 dic el «Mandato permanente de Dirección General · Impulso Real 2.0». **El agente IR sigue `agentes/IR-2.0.md`**: medio digital («Entiende el mundo. Descubre lo que hay detrás.») con dinero, negocios, curiosidades, noticias explicadas e historias; 6 publicaciones diarias en Facebook (07:30, 09:30, 12:30 reel, 15:30, 18:30 reel, 20:30 reel); autorización automática con retención de lo delicado; franquicias; puntaje de temas; control diario en `agentes/ir-control/` y reporte semanal con benchmark los domingos. Del PLAN 8 DIC se conservan la plantilla 2D, las voces, la lista de retención y las reglas de YouTube. Señor Fútbol sigue con `SF-2.0.md`.

## 🟢 SEÑOR FÚTBOL 3.0 + pedido de Alberto del 15 dic 2026 (tarde) — manda sobre SF 2.0 y sobre el máximo de 2 piezas

Alberto contestó: «Súbelos tú en horarios con mayor audiencia en Facebook», presentador «diario, no solo de Liga MX: Real Madrid, Barcelona, Champions League y Premier League», y «agrega lo nuevo, no lo quites, para ver si generamos más tráfico». Prueba hasta el 21 dic:

| Hora (Juárez) | Pieza |
|---|---|
| 12:30 | Gráfica SF 3.0 (`"estilo": "editorial"`, `"pagina": "senorfutbol"`: Bebas Neue y verde lima) |
| 14:00 | Plan anterior, 1.ª fila de Alberto del día en la hoja |
| 16:00 | Plan anterior, 2.ª fila del día |
| 18:00 | Presentador: **la mascota del logo** hablando y bailando, nunca la foto de Alberto (`presentador/LEEME.md`): Real Madrid, Barcelona, Champions y Premier; Liga MX máximo 2 de cada 7 |
| 20:00 | Reel del Deportivo La Cuota (SF 3.0) |

- **Horario:** Sprout Social 2026 da martes y miércoles de 12:00 a 20:00 como lo mejor (dato global, hora local). En la página, las subidas manuales alcanzaron 221–268 personas entre las 12:00 y las 22:00, sin una hora ganadora. Se ajusta con datos propios el 21 dic.
- **Publicar por Windsor, no por el publicador**, hasta que la app de Meta esté en modo «En vivo»: ver `CONFIGURAR.md`, sección 1. Desde la nube de Claude no se pueden subir archivos al release, así que el archivo público sale de tres lugares: **reels 2D** → `cola/<id>.json` con `"solo_render": true`; GitHub genera el MP4 y lo deja en el release sin publicarlo (espera a que `cola/estado/<id>.json` traiga `video`); **gráficas** → copia el JPG a `docs/tarjetas/` y usa su liga raw; el **presentador mascota** se genera igual que los reels 2D. Pasos: (1) deja el archivo público; (2) comprueba la liga con `curl -I`; (3) prográmalo con `facebook_organic_create_video_post` o `facebook_organic_create_photo_post` (`scheduled_publish_time` en UTC); (4) comprueba que quedó programado; (5) escribe `cola/estado/<id>.json` con `"estado": "completo"` y, en `redes.facebook`, `ok`, `id`, `url` y `"via": "windsor"`. Toda pieza que salga por Windsor lleva `"solo_render": true` en la cola, para que el publicador nunca la duplique.
- Siguen vigentes el puntaje de calidad ≥ 85, la lista de RETÉN y las 2 fuentes.

### 🎯 Objetivos semanales del Panel profesional (pedido de Alberto, 23 dic 2026: «estos son los objetivos de la página para que lo consideres dentro de las publicaciones»)
Facebook pone tareas cada semana (domingo a sábado) con el enfoque «Ganar más dinero con mi contenido». La página **ya está ganando dinero** y es **Recomendable**. Semana del 20 al 26 dic (captura del 23 dic, 4:16 p. m., 27 %): reel con enlace de afiliación (0/1) · publicación con enlace de afiliación (0/1) · **36 publicaciones públicas nuevas (7/36)** · **12 reels públicos nuevos (7/12)** · leer «Información sobre contenido original» (lo hace Alberto en el Panel).
- **Cada corrida:** copia las tareas y el avance de la semana en el control del día (de la captura más reciente que mande Alberto o de Drive «SF Panel profesional»; si no hay captura, cuenta lo publicado desde el domingo con `facebook_organic_list_scheduled_posts` y Windsor) y calcula lo que falta por día hasta el sábado.
- **Reels:** la meta semanal manda sobre el mínimo diario: si faltan más reels de los que salen en el plan del día, agrega uno más (otra leyenda del Tri, Lalo y Maru o una mascota extra), siempre ≥ 85.
- **Publicaciones públicas:** cuentan reels, fotos y textos. Si faltan, suma piezas ligeras que no necesitan render: hasta 3 **SF · Noticia deportiva** (foto, 2 fuentes, reglas de la sección 3) y **preguntas de debate en texto** (una idea, sin pedir likes ni «comenta SÍ»; nada de cebo de interacción), repartidas entre las 10:00 y las 22:00 con al menos 60 min entre piezas. Windsor permite hasta 30 por día. Nunca relleno repetido: si no hay calidad, se queda corto y se dice en el control.
- **Enlaces de afiliación:** solo con el enlace que dé Alberto (en `config/ligas.json` o en su respuesta); nunca inventes uno. Va en el texto del post, marcado como afiliado, y en un reel donde el producto venga al caso (equipo de fútbol amateur, no apuestas).

## 🟩 SEÑOR FÚTBOL 2.0 (desde el 13 dic 2026) — solo referencia técnica; manda el bloque de arriba

**Presentador a cámara (desde el 15 dic):** pieza 9 diaria de SF a las 17:30 con la cara de Alberto (autorizada por él) y lipsync gratis (SadTalker). Todo el proceso está en `presentador/LEEME.md`: las fotos viven en su Drive («SF Presentador») y nunca en git.

Alberto emitió el 12 dic el Mandato «Señor Fútbol 2.0» con sus anexos 00 y 01. **El agente SF sigue `agentes/SF-2.0.md`**: 8 publicaciones diarias en Facebook (2 reels + imágenes), autorización automática (retiene lo delicado), mezcla editorial más amplia (no solo Liga MX), puntaje de temas, control diario en `agentes/sf-control/` con el Panel profesional y reporte semanal los domingos. Del PLAN 8 DIC se conservan la plantilla 2D de los reels, los juegos y las voces. Impulso Real sigue igual.

## ✅ PLAN 8 DIC 2026 · NUEVA DIRECCIÓN 2D — manda sobre todo lo demás de esta guía (también sobre el «PLAN 4 DIC») y sobre el prompt de tu tarea

**Alberto aprobó el 8 dic los dos pilotos 2D y pidió que TODOS los videos diarios de Impulso Real y de Señor Fútbol se hagan así desde el 9 dic.** Ejemplos aprobados: `diorama/piloto-ir-manana-2d.json` (IR, 35 s) y `diorama/piloto-sf-penal-2d.json` (SF, 34 s). Manual de la plantilla: **`engine/p2d/LEEME.md`** (léelo completo antes de escribir el primer guion).

1. **Motor y plantilla:** historia en `diorama/AAAA-MM-DD-<ir|sf>-<tema>-2d.json` con `"plantilla": "personas"`, `"marca": "impulso"` o `"senorfutbol"`, `"tts": "edge"`, `"edge_voz": "es-MX-JorgeNeural"` (`"edge_tono": "-3Hz"` en IR, `"-2Hz"` en SF), `"gancho"`, `resalta` en cada escena y `redes_textos`. En la cola: `"motor": "diorama"`. En las estrellas (IR 20:00 diario, SF 19:00 L-M-V) agrega `"tts": "elevenlabs", "tts_respaldo": "edge"` mientras haya cupo (regla de los 45 al mes). Ya no se usan para el diario: papel, infografía, explica, iso, sombra, cine, imágenes de Gemini ni motor `reel` (la prueba A/B de imágenes vs. papel termina aquí).
2. **Excepción:** los juegos semanales de SF (Cuadrícula, La Trayectoria y Arma tu Once) siguen con su escena (`grid`, `trayecto`, `once`) porque el juego interactivo depende de ella. **¿Qué harías?** y la **Pizarra** sí pasan a 2D: entrenador o jugadores en `entrenamiento`/`vestidor`/`cancha_lado`, con `pausa`, `flechas`, `circulos` y `chips` para explicar.
3. **Temas autorizados:** respeta el tema, el gancho y los cambios que pidió Alberto en la hoja; solo cambia el formato visual. Si la fila dice otro formato (papel, iso, «Consejo explicado»…), hazla igual en 2D y escribe en J «2D (plan 8 dic)».
4. **Formatos y duración** (el nombre exacto va en `"formato"` de la cola):

| Página | Hora | Formato | Duración | Qué es |
|---|---|---|---|---|
| IR | 12:00 | **IR · Historia 2D** | 30–40 s | Una situación cotidiana con la que el público se identifica (hábitos, teléfono, dinero, trabajo, pareja, hijos, papás, tiempo) o un consejo práctico contado con personajes; también la historia detrás de una canción o tradición (nunca la grabación ni letras con derechos). |
| IR | 20:00 | **IR · Historia estrella 2D** | 45–70 s | Historia real, bíblica, leyenda del deporte o parábola con giro (escenarios `pueblo`, `campo`, `estadio`…). Las personas reales salen como personajes genéricos, sin parecido ni logos. |
| SF | 13:15 | **SF · Liguilla 2D** / **SF · Polémica 2D** / **SF · ¿Qué harías? 2D** (martes) | 30–40 s | Aficionado, periodista, árbitro o jugadores contando el conflicto; datos en `marcador`, `pantalla` y `chips`. |
| SF | 19:00 | **SF · Leyenda 2D** / **SF · Explica 2D** (jugadas, reglas, curiosidades, psicología del futbolista) / **SF · Pizarra 2D** (viernes) | 35–60 s | Historia o explicación con personajes, cámara lenta, `pausa` de análisis y `split` cuando ayude. |

5. **Estructura (de la referencia aprobada):** 0–3 s situación visual que engancha (no logo, no saludo); 3–10 s el problema; 10–25 s la historia contada con acciones (cada escena = una acción nueva: alguien hace algo, un objeto cambia); 25–35 s desenlace o revelación; cierre con pregunta natural. Subtítulos arriba con 1–3 palabras clave en `resalta`. Cámara siempre en movimiento (`cam`→`cam2`, `camSteps`), acercamiento a la cara en el momento emocional. Nada de diapositivas con frases: los textos en pantalla son solo chips cortos, notas, marcadores o globos.
6. **Producción:** copia el piloto más parecido, cambia personajes (`p` y `cambia`), escenarios y acciones; preview (`build_diorama.py --preview`), revisa `revision.png` y `cuadro0.jpg` con Read; si una escena no se entiende, renderiza más cuadros y corrige posiciones (que nadie quede cortado, encimado, flotando ni tapado por los subtítulos). Si falta un escenario u objeto, agrégalo en `engine/p2d/fondos.js` con el mismo estilo, anótalo en `engine/p2d/LEEME.md` y dilo en una línea en el mensaje final (es la única excepción a «no cambies engine/»). Licencias nuevas en `engine/p2d/LICENCIAS.md`.
7. **El planeador del sábado** planea con los formatos de la tabla del punto 4 (mismos horarios: IR 12:00 y 20:00; SF 13:15 y 19:00) y deja de escribir prompts de imágenes.

## ⚠️ PLAN 4 DIC 2026 — manda sobre todo lo demás de esta guía y sobre el prompt de tu tarea

**Diagnóstico (capturas de Alberto, 4 dic):**
- **Facebook dejó de repartir.** SF: 5,821 vistas en 28 días (−49 %); desde el 21 nov casi cero y desde el 27 nov cada publicación tiene 0–2 impresiones. La página NO tiene infracciones y las recomendaciones están activas: no es castigo, es que publicamos 6 piezas al día (noticias en foto de Europa, posts de foto) que nadie toca y Facebook aprendió a no mostrarlas. IR: 211 publicaciones en 28 días, ~40 vistas y 0.13 seguidores por pieza; monetización de IR: “no cumple los requisitos”.
- **Lo que sí da vistas:** TikTok SF “Medio Toluca se va a Qatar… y el otro medio juega la vuelta” = **26 K** (Liguilla + conflicto + lista concreta de nombres). TikTok IR: el 3D cinematográfico = **31.4 K** y 572. YouTube Shorts IR: leyendas del deporte que lo tenían todo en contra (Viegavani 1.9 K, Kobe 1 K, Jordan 1 K), “¿qué pasaría si…?” (piso 100, elevador, arroz y celular ≈1 K), Starship 1.3 K, Interestelar 934. **Lo que no:** frases estoicas sueltas (14–200), noticias en foto (0), posts de foto (0).
- **Portadas vacías:** en TikTok casi todos los videos de 2–150 vistas tienen de primer cuadro un fondo vacío (cielo, papel liso, negro). Sin gancho escrito en el cuadro 0 nadie se detiene.

**Decisiones (desde el 4 dic):**
1. **Volumen: 2 reels al día por página y nada más.** Quedan SUSPENDIDOS: `SF · Noticia deportiva`, `IR · Noticia del día` y `Post foto` (las dos páginas). Aunque la hoja diga “Sí”, no se producen: en Estado escribe `Suspendido (plan 4 dic)`. El planeador ya no los pone. Horarios que quedan: SF 13:15 y 19:00; IR 12:00 y 20:00.
2. **Formatos que se planean desde la semana del 8 dic** (los demás de la tabla de abajo quedan fuera salvo que Alberto los pida):

| Página | Formato | Duración | Qué es | Gancho 0–2 s |
|---|---|---|---|---|
| SF | **SF · Liguilla** / **SF · Polémica** (13:15) | 30–40 s | Como el de 26 K: el conflicto en una frase y la **lista concreta en pantalla** (quién se va, quién juega, qué necesita, cifras). Solo Liga MX, Selección y FC Juárez: nada de ligas europeas. | “Medio Toluca se va a Qatar… y el otro medio juega la vuelta.” |
| SF | **SF · Leyenda** (19:00) — reemplaza “El día que…” | 45–60 s | Historia real de un futbolista o equipo que lo tenía todo en contra (rechazado, sin dinero, una injusticia), estilo “Hilos del Tiempo”: cada escena con año y lugar, una cifra grande, giro final y cierre de serie. Mexicanos y Liga MX primero. Verificado con 2 fuentes. | Contraste imposible: “Lo rechazaron 3 veces… y terminó en un Mundial.” |
| SF | **SF · Cuadrícula** 🧪 (pedido de Alberto, 7 dic 2026; en la franja de Trivia/Polémica de las 19:00, 1 vez por semana) | 30–40 s | Juego 3×3 (escena `grid`, ejemplo `stories/ejemplo-sf-cuadricula.json`): filas y columnas = clubes de Liga MX escritos con sus colores (nunca escudos) o condiciones (“Fue a un Mundial”, “Jugó en Europa”, “Pasó por Bravos”). Se llena 1 casilla de ejemplo, se marca la más difícil (re-gancho) y se cierra con la cuadrícula fija para pausar: “¿Cuántas llenas… más de 5 o menos? Mañana, las respuestas.” Cada casilla debe tener al menos una respuesta verificada con 2 fuentes (en `respuestas` y `sources`). **Juego interactivo (pedido de Alberto, 7 dic):** agrega a la historia el bloque `juego` (`n`, `titulo`, `vidas`, `jugadores` [{`n`, `ap`, `alias`, `celdas`: TODAS las casillas que cumple, verificado}]) y corre `python3 engine/build_juego.py stories/<id>.json` → `docs/cuadricula/<id>.html` (publicado en la dirección de `config/juego.json`, hoy https://senorfubol.netlify.app; nunca uses la de github.io, lleva el nombre de Alberto). Corre `build_juego.py` DESPUÉS de crear la cola (así el botón «Pegar mi resultado en el video» abre el reel). En la cola pon `"comentarios"`: [{`texto`: link del juego escrito como `{juego}/cuadricula/<id>.html` (el publicador pone la dirección), `horas`: 0}, {`texto`: respuestas + “El próximo miércoles, la #N”, `horas`: 24}]: el publicador los deja como comentarios de la página (el primero en cuanto sale el reel, el segundo un día después, que reactiva la publicación). El juego trae «Retar a mis amigos» (compartir en Facebook, con tarjeta de vista previa `docs/cuadricula/<id>.png`) y «Seguir a Señor Fútbol». La voz y la pastilla final dicen “juégala completa en el link del primer comentario”. Ejemplo: `stories/2026-12-09-b-cuadricula-final.json` + `cola/2026-12-09-sf-cuadricula-final.json`. | “¿Llenas las nueve?” |
| SF | **SF · La Trayectoria** 🧪 (pedido de Alberto, 7 dic 2026; **sábado 13:15**) | 30–40 s | Juego “¿quién es?” con las camisetas de los clubes de su carrera en orden (escena `trayecto`). El reel muestra 1 jugador completo (destapa 3 camisetas, re-gancho con las demás, cuenta 3-2-1 y la banda con el nombre) y enseña 2 camisetas del siguiente; el juego (`juego.tipo: "trayectoria"`, 3 rondas fácil/medio/difícil) va en el link del primer comentario y las respuestas en un comentario a las 24 h. Cada club y año con 2 fuentes (Wikipedia + Transfermarkt/Soccerway/medio); si dos fuentes no coinciden en el año, se usa el de la llegada efectiva. Ejemplo: `stories/2026-12-12-a-trayectoria-1.json` + `cola/2026-12-12-sf-trayectoria-1.json`. | “¿Lo adivinas con 3 camisetas?” |
| SF | **SF · Arma tu Once** 🧪 (pedido de Alberto, 7 dic 2026; **jueves 13:15**) | 25–35 s | El once de Señor Fútbol en cancha 4-3-3 (escena `once`) con leyendas de dos clubes o de uno (“Chivas vs Cruz Azul”, “el once histórico de Bravos”, “la Selección de los 90”) y una elección polémica marcada; el juego (`juego.tipo: "once"`, 24–30 jugadores con club, posición y dato verificados) deja a cada quien armar el suyo y pegar su resultado. No tiene respuesta correcta: lo que se verifica es que cada jugador jugó en ese club y en esa posición. Ejemplo: `stories/2026-12-10-a-arma-tu-once-final.json`. | “Un solo once: ¿Chivas o Cruz Azul?” |
| SF | **SF · ¿Qué harías?** (pedido de Alberto, 7 dic 2026; **martes 13:15**, solo video) | 40–50 s | Pizarra de fútbol 7 en la plantilla **iso con `"tema": "azul"`** (motor `diorama`, `vis: jugada`): el problema, la jugada congelada (`pausa`) con `opciones` A/B/C sobre la cancha y cuenta 3-2-1 (`cnt` con `desde: 3`), la respuesta (`opciones.revela` ilumina la correcta y se van), la solución animada, el error común y cierre A/B. Sin datos reales que verificar (si se menciona un equipo profesional, se verifica). No repitas conceptos de pizarras anteriores (revisa `diorama/*pizarra*` y `*que-harias*`). Ejemplo: `diorama/2026-12-15-sf-que-harias-2contra1.json`. | “¿Qué harías aquí?” |
| SF | **SF · Pizarra F7** (viernes 19:00) | 50–60 s | Una idea táctica + ejercicio, sin promocionar productos. **Pedido de Alberto (7 dic 2026): TODAS las pizarras y los “¿Qué harías?” van en la plantilla iso con cancha azul** (`"plantilla": "iso", "tema": "azul"`, `vis: jugada`, equipo `eq: "l"`, rival `eq: "c"`), nunca en la escena `board` plana: así se ve más claro el movimiento. Ejemplo: `diorama/2026-12-04-sf-pizarra-azul-salida.json`. | Igual que antes. |
| IR | **IR · Consejo explicado** (12:00, diario) — **pedido de Alberto (5 dic 2026), reemplaza a “¿Qué pasaría si…?” y a “Historia detrás” en esta franja** | 35–50 s | Un consejo práctico de **familia y seguridad** o de **la vida cotidiana**, explicado con diagramas animados como los videos de referencia que mandó (glorieta, punto ciego del tráiler, sillita del niño, goteras): el problema en una frase, “son solo 2/3 reglas”, cada regla con su chip (`PASO 1 · …`), ✓ lo correcto y ✗ el error, el error común en rojo (`PROHIBIDO`), y una tarjeta de **resumen “GUÁRDALO”** al final. Plantilla **`explica`** (ver “Plantilla explica” en CLAUDE.md; ejemplo `diorama/ejemplo-ir-consejo-aceite-sarten.json`). Cada dato se verifica con 2 fuentes oficiales (Protección Civil, IMSS, Cruz Roja, bomberos, OMS, NHTSA…). Nada de consejos médicos de dosis ni diagnósticos. | “Si se prende el sartén: ¿le echas agua?” |
| IR | **IR · Leyenda** (20:00, L-M-V) | 45–60 s | Leyendas del deporte que NO son fútbol (básquet, box, F1, tenis) o personajes reales rechazados que ganaron: Kobe, Jordan, Canelo… Verificado. | “Rechazaron a Michael Jordan… y el entrenador tenía razón.” |
| IR | **IR · Historia estrella** (20:00, M-J-S-D) | 61–75 s | Sigue la prueba A/B; si hay imágenes de Alberto, va en 3D/imágenes (es lo que ganó 31.4 K). | Igual que antes. |

   Fuera: frases estoicas sueltas, “Fe que consuela” con “escribe amén” y cualquier tema de tecnología en foto.
3. **Cuadro 0 obligatorio — campo `"gancho"` en TODA historia nueva** (reel, diorama, papel, infografía, iso): `"gancho": "No subas al <em>piso 100</em>"` (máx. 7 palabras; `\n` para partir; `<em>` = palabra en color de la marca). El motor (`engine/gancho.py`) lo pone en etiquetas grandes desde el cuadro 0 y lo desvanece a los 2.2 s (`"gancho_dur"` lo cambia), así la portada de TikTok/Facebook nunca sale vacía. Además, la figura principal debe verse desde el inicio. Revisa `salida/<id>/cuadro0.jpg` con Read antes del commit: si no se lee el gancho o tapa algo importante, corrige.
4. **Cierre único, sin pedir interacción:** prohibido “escribe amén”, “comparte”, “etiqueta a”, “dale like” (Facebook baja el alcance de las páginas que lo hacen, también si va en el audio). El cierre es una pregunta fácil A/B + **gancho de serie** (“Mañana: el portero que nadie quería…”), y la última imagen conecta con la primera para que el video se repita.
5. **Ritmo:** cambio visual cada 1.5–2.5 s y una etiqueta de contexto arriba (año, lugar, “LIGUILLA · VUELTA”) en las escenas que cambian de momento.
6. **Dinero = Facebook con video.** Todo el plan va a que Facebook invite a SF e IR a **Monetización de contenido** (paga por reels, historias, fotos y texto; es por invitación y premia contenido original, constante y que retiene). Señales que movemos: impresiones por reel, segundos vistos, seguidores nuevos, 0 contenido reutilizado. Estrellas en SF: una frase al final solo en la Leyenda del viernes. Nada de productos ni ligas dentro de los videos.
**Referencias de estilo que mandó Alberto (4 dic) — copiar la estructura, nunca el contenido:**
- *Táctica fútbol sala (35 s):* cancha azul oscuro con cámara que se mueve sin cortes, etiquetas “PASO 1 / PASO 2 / LA CLAVE” arriba, tags sobre los jugadores (“PASE TAPADO”, “¡PARADA!”), gancho en dos bandas (“2 CONTRA 1 / Y ESTÁS SOLO”) y cierre “¿Tu equipo lo defiende así?”. → Modelo para **SF · Pizarra F7** con la plantilla `iso` (`vis: jugada`): un problema concreto, 3 pasos etiquetados, el resultado. **Ya existe:** `"tema": "azul"` en la historia (cancha azul oscuro con luces, sin tribuna), tu equipo con `"eq": "l"` (verde lima), rivales `"eq": "c"` (rojo), `tag` por escena = etiqueta del paso (“PASO 1 · ÁBRETE A LA BANDA”). Ejemplo aprobado de 39 s: `diorama/2026-12-04-sf-pizarra-azul-salida.json`.
- *Balón parado fútbol 5 (33 s):* cancha 3D, cámara lenta que se acerca, etiquetas chicas (“ángulo libre”, “otro palo”) y cierre “Una más para el próximo partido”. → Igual, para la Pizarra.
- *Afirmaciones con diapasones de neón (72 s):* fondo negro, líneas de luz que se encienden una por una, frases que suben de nivel (“Yo tengo… Yo siento… Yo puedo… Yo amo”), todo dibujado en código. → **Experimento 🧪 de IR** (fe/crecimiento): plantilla nueva en código, sin imágenes; se planea una vez por semana y se mide.
- *Historia real en 3D realista (98 s):* rescate dramático contado con personajes 3D, subtítulos de una palabra al centro, cortes cada 2–4 s. → Es el estilo del video de IR con 31.4 K: se usa en la **Historia estrella con imágenes** cuando Alberto genere las imágenes/clips (Gemini/Wan); sin imágenes, se hace en papel.
- Común a todas: **la cámara nunca está quieta** (el movimiento cuenta como cambio visual aunque no haya corte) y el texto en pantalla es corto y con una palabra resaltada.

7. **Medición de la semana 5–11 dic** (la revisa el Radar del viernes 11): impresiones > 0 en todas las publicaciones de FB desde el 6 dic, mediana de vistas por reel y seguidores nuevos por publicación. Si el 11 dic SF sigue con < 50 vistas por reel en FB, Facebook se queda solo con la estrella y el resto se prioriza para TikTok y YouTube.

## Objetivo número 1: MONETIZAR — plan de choque (desde el 27 nov 2026)

**Diagnóstico (datos del 28 oct al 26 nov 2026):**
- **Solo Facebook recibe los videos.** Instagram, YouTube y TikTok salen “omitidos (faltan secretos)” en todas las filas: el 75 % del trabajo de los agentes no llega a nadie. Hasta que Alberto cargue los secretos (`agentes/CONFIGURAR.md`), TikTok y YouTube los sube él a mano con los textos del mensaje final.
- **Facebook casi no reparte los reels** (1–7 reproducciones por reel según la API, 0 seguidores nuevos) y **Señor Fútbol pierde seguidores** cada día (1,633 → 1,619 en una semana). Publicar 9 piezas al día con la misma plantilla no crece la página: la entrena a mostrar poco.
- **TikTok de Impulso Real es lo único que crece** (58,896 vistas y 195 seguidores en 30 días), pero casi la mitad vino de un solo video (“la historia detrás de Arrópame”). Mediana: 249 vistas, **8.8 s vistos de promedio, retención 12 %**: el problema es el gancho y los primeros 5 segundos, no la cantidad.
- **Lo que funcionó:** la historia escondida detrás de una canción, un símbolo o una tradición conocida (Arrópame, “canciones que hablan de rescate”, la Catrina), parábolas cortas y memento mori. **Lo que no:** películas “explicadas en papel” de 2 min, lecciones de autores (Brian Tracy, Jim Rohn), finanzas, tecnología, estoicismo en clase, textos en MAYÚSCULAS y hashtags de relleno.
- En los nichos (vidIQ, nov 2026) lo que explota en cuentas chicas en español es: “la historia detrás de [canción]” (0.5–1.3 M vistas), historias de fe con un dolor con el que te identificas, series numeradas; en Liga MX: “¿qué necesita X para pasar?”, polémicas, humor de rivalidad y trivia.

**Decisiones (mandan sobre cualquier otra parte de esta guía):**
1. **Menos y mejor: 6 piezas al día** (por página: 2 reels + 1 post de foto). Desde el 28 nov, además, **2 noticias del día en foto en Impulso Real** (pedido de Alberto; ver “IR · Noticia del día”) y, desde el 27 nov, **3 noticias deportivas en foto en Señor Fútbol** (ver “SF · Noticia deportiva”). Lo que se ahorra va a mejor guion, mejor gancho y voz de Edgardo en los videos estrella.
2. **Cambian los pilares** (tabla de formatos abajo). Se dejan de producir: IR Tecnología, IR Lección de autores, IR Finanzas, IR Reflexión de la mañana, SF Posiciones 3D, SF Explica 3D y SF Jugada 3D diarios. La Pizarra F7 queda **una vez por semana (viernes)**.
3. **Duración:** reels de crecimiento **30–45 s**; el video estrella de la noche **61–75 s** (cuenta para TikTok Creator Rewards y para minutos vistos en Facebook).
4. **Cada video pasa la lista de retención** (abajo) antes de hacer commit. Si no la pasa, se reescribe el inicio.
5. **Dinero que ya se puede cobrar:** Señor Fútbol tiene más de 500 seguidores hace más de 30 días → **Estrellas de Facebook** (Meta Business Suite → Monetización). Una vez por semana, solo en la historia estrella de SF, el cierre puede decir “si te gustó, mándame una estrella ⭐”. Nada de pedir dinero en cada video.

| Plataforma | Requisito para cobrar | Plazo realista con este plan |
|---|---|---|
| **Facebook SF** | Estrellas: 500 seguidores 30 días (ya cumple). Monetización de contenido: por invitación, paga por contenido original. | Estrellas: ya. Invitación: llega con reels que retengan; meta interna 2,500 seguidores. |
| **TikTok IR** | Creator Rewards (México): 10,000 seguidores + 100,000 vistas en 30 días; solo videos de 1 min o más. | Las vistas ya casi están (59 k/30 d); los seguidores son el cuello de botella → series y cierre con motivo para seguir. |
| **YouTube Shorts** | Nivel 1: 500 subs + 3 M vistas/90 d. YPP: 1,000 subs + 10 M vistas/90 d (**20 M desde el 1 feb 2027**). | Imposible antes de feb 2027 sin subir Shorts todos los días: primero los secretos de YouTube. |
| **Instagram** | Sin pago directo; sirve para seguidores y marcas. | Mismos reels cuando estén los secretos. |

### Pilares y formatos (los únicos que se planean)

| Página | Formato | Duración | Qué es | Gancho tipo (0–2 s) |
|---|---|---|---|---|
| IR | **IR · Historia detrás** (12:00) | 35–50 s | El origen escondido de una canción, símbolo, tradición o fecha que todos conocen (canciones de cuna, himnos, villancicos, Día de Muertos, Nochebuena, Guadalupe, Posadas, Año Nuevo). Se **narra** la historia: nunca se usa la grabación ni se citan letras con derechos (solo se nombra la canción; letras de antes de 1929 sí se pueden citar). | “Esta canción la cantaste mil veces… y nunca supiste por qué se escribió.” |
| IR | **IR · Fe que consuela** (12:00, alterna) | 40–55 s | Historia bíblica contada desde un dolor con el que te identificas (soledad, deudas, traición, espera, culpa). Personaje en papel, sin sermón. | “Si hoy sientes que nadie te ve… esta mujer pensó lo mismo.” |
| IR | **IR · Historia estrella** (20:00, Edgardo) | 61–75 s | Historia real, bíblica o parábola con giro final; en serie cuando se pueda (“Parte 1 de 2”). | Empieza en el momento más tenso (“Le quedaban seis horas de oxígeno…”). |
| SF | **SF · Liguilla** (13:15) | 30–40 s | Resultado de anoche + qué necesita cada uno para pasar / quién llega mejor. Datos verificados del día. | “Con este resultado, a X ya solo le sirve una cosa…” |
| SF | **SF · Polémica** (19:00 o 13:15) | 30–45 s | La jugada, decisión o declaración más discutida del día; dos posturas y voto A/B. Sin insultos. | “¿Era penal? Medio México dice que sí… y el reglamento dice otra cosa.” |
| SF | **SF · El día que…** (19:00, Edgardo L-M-V) | 61–75 s | Una historia épica real de Liga MX o del fútbol mexicano contada como película (verificada; sin escudos ni fotos). | “Minuto noventa y tres. El portero sube… y nadie lo marca.” |
| SF | **SF · Trivia** (19:00, alterna) | 30–40 s | 5 preguntas con cuenta regresiva (“¿cuántas aciertas?”); la respuesta en los comentarios de la última. | “Solo el 1 % de los aficionados contesta las cinco.” |
| SF | **SF · Pizarra F7** (viernes 19:00) | 61–70 s | Una idea táctica de fútbol 7 con ejercicio, para el fin de semana de liga. **Pedido de Alberto (2 dic 2026): las ideas salen de cómo juegan el Como de Cesc Fàbregas (Serie A) y la Selección de España, alternándolos, aplicadas a fútbol 7** (“Así presiona el Como… y así lo haces en tu liga”). Lo que se diga de su forma de jugar se verifica con 2 fuentes (análisis táctico de medios confiables); sin escudos ni parecidos a jugadores. | “¿Tu equipo no pasa de media cancha? Le falta un solo pase.” |
| IR | **IR · Noticia del día** (10:00 y 17:30, solo FB, post foto) | – | Lo más importante de las últimas 24 h en tecnología, innovación, deportes que no son fútbol (Checo, Canelo, NFL, box; el fútbol es de SF), México y el mundo, estilo “última hora”. Tarjeta con un dibujo de papel recortado que representa la noticia (código, gratis) y el texto con la marca de IR: sin fotos de personas, logos, banderas ni capturas de tuits. Pedido por Alberto el 27 nov para atraer público. | Primera línea = el hecho en una frase (“Un tribunal de Ámsterdam podría frenar la venta de…”). |
| SF | **SF · Noticia deportiva** (11:30, 15:30 y 17:30, solo FB, post foto) | – | 3 al día. Lo más fuerte de las últimas 24–36 h en fútbol: Liga MX, Selección Mexicana (mayor y juveniles), mexicanos en el extranjero, LaLiga, Premier League, MLS, Champions/Europa/Conference y Mundial 2026. Estilo “última hora”: dibujo de papel recortado + el hecho + fuente, con la marca de SF (papel/verde). Sin fotos, escudos, logos ni banderas. Pedido por Alberto el 27 nov para generar más visitas. | Primera línea = el hecho en una frase (“El Milan le remontó un 2-0 al Olympiacos del Hormiga…”). |
| Ambas | **Post foto** (SF 10:30 · IR 15:00, solo FB) | – | Encuesta A/B, “completa la frase”, dato del día o frase. | Pregunta de respuesta en una palabra. |

Fechas que se aprovechan (el planeador las pone sí o sí): Liguilla (semifinales y final de diciembre), **12 dic Virgen de Guadalupe**, **16–24 dic Posadas**, **24–25 dic Navidad**, **31 dic Año Nuevo (uvas, maletas)**, Reyes 6 ene.

### Lista de retención (cada video, antes del commit)

1. **Segundo 0:** la primera imagen ya tiene movimiento y el gancho escrito (máx. 7 palabras, en oraciones normales, no TODO EN MAYÚSCULAS). Sin logo, sin saludo, sin “hoy te voy a contar”.
2. **Segundos 0–3:** queda claro de qué trata y por qué quedarse (una promesa: “al final vas a entender por qué…”).
3. Cambio visual cada 1.5–2.5 s; frases de voz de máx. 12 palabras.
4. **Re-gancho a la mitad** (“pero lo que nadie sabe es…”).
5. **Final en bucle:** la última frase conecta con la primera para que se repita.
6. **Un solo llamado** al final y con motivo: seguir (“sígueme: cada noche una historia que no te contaron”) o comentar A/B. No apiles “guarda, comparte, comenta y sígueme”.
7. Duración según la tabla; si pasa, se recorta contexto, nunca el gancho.
8. **Señor Fútbol: todos los reels entre 30 y 45 s** (panel de Facebook del 21 dic: «mejor duración 30–45 s, +34 %»). Solo 3.9 % de las vistas vienen de seguidores: el cierre de las series con continuidad (leyendas del Tri) dice por qué seguir («aquí vamos contando los goles del Tri, uno por uno»).

### Texto del post (todas las redes)
- Primera línea = el gancho (no el título). Una pregunta fácil de contestar. **3 hashtags**: 1 amplio (#LigaMX, #Fe, #Historias) + 2 del tema. Sin ligas en reels (bajan el alcance) y sin emojis de relleno.
- TikTok: ≤150 caracteres; YouTube: título que se busca (“La historia detrás de…”, “¿Qué necesita X para…?”) + #Shorts.

## Indicadores (lo que deben mover los agentes)

Cada publicación se mide en FB, IG y YouTube (TikTok no da datos sin auditoría) y se resume en **`cola/metricas/RESUMEN.md`** (lo actualiza el publicador una vez al día). Desde el 27 nov las reproducciones de Facebook toman la métrica de **vistas** del panel (`post_media_view`) cuando es mayor que las de reels.

**Puntaje = 10×seguidores nuevos + reproducciones/25 + 2×compartidos + 2×comentarios + guardados + 0.5×reacciones**

- La métrica que manda cada semana: **vistas medianas por formato** y **seguidores netos por página**.
- Regla 70/20/10 al planear: 70 % de los formatos con mejor mediana, 20 % variaciones (otro tema, otro gancho), 10 % experimentos (🧪).
- Un formato con mediana por debajo de la de su página **dos semanas seguidas** (≥4 publicaciones) se deja de planear. Un video que pase de 3× la mediana se convierte en **serie** (parte 2, mismo tipo de tema) en la semana siguiente.
- Los agentes diarios copian la **estructura y el tipo de gancho** del Top 5 (no el tema).

## Horarios (Ciudad Juárez) — desde el 4 dic: 4 reels al día (2 por página), nada más

| Franja | Facebook / YouTube | Instagram | TikTok |
|---|---|---|---|
| IR · Consejo explicado | 12:00 | 12:00 | 12:00 |
| SF · Liguilla / Polémica | 13:15 | 12:30 | 14:00 |
| SF · Leyenda (Pizarra F7 los viernes) | 19:00 | 19:00 | 19:00 |
| IR · Leyenda (L-M-V) / Historia estrella (M-J-S-D) | 20:00 | 19:30 | 20:00 |

Suspendidas desde el 4 dic (no se planean ni se producen): IR · Noticia del día, SF · Noticia deportiva y Post foto de las dos páginas.

### Prueba A/B del video estrella de Impulso Real (30 nov – 13 dic 2026)

Pregunta: ¿el estilo con imágenes (diorama de plastilina) retiene y trae más seguidores que el papel mejorado (subtítulos grandes, empujón de cámara)? Se decide con datos, no con gustos.

| Días de la estrella IR (20:00) | Versión | `"formato"` en la cola |
|---|---|---|
| Martes, jueves y domingo | **Imágenes**: motor `diorama` sin plantilla (imágenes fijas animadas: cámara, boil, polvo, títulos), voz Edgardo | `IR · Historia estrella (imágenes)` |
| Lunes, miércoles, viernes y sábado | **Papel mejorado** (plantilla `papel`), voz Edgardo | `IR · Historia estrella (papel)` |

Mismo tipo de tema en las dos (historia real, bíblica o parábola con giro), misma duración (61–75 s) y misma hora, para que lo único que cambie sea el estilo.

**Cómo llegan las imágenes (sin gastar créditos):**
1. El **planeador** (sábado), por cada fila de imágenes de la semana, escribe `diorama/guiones/<id>-imagenes.md` con **8 prompts** (p01…p08), uno por escena, en este estilo fijo: *“Diorama de plastilina en stop-motion, figuras de plastilina hechas a mano, escenario en miniatura de papel recortado, luz cálida cinematográfica, formato vertical 9:16, sin texto, sin logotipos, [escena]”*, con los mismos personajes descritos igual en cada prompt (ropa, colores, edad) para que se parezcan. Personajes genéricos: nunca el parecido de una persona real ni de un actor. En el mensaje final le pega a Alberto los prompts de cada video.
2. **Alberto** los genera en Gemini y los sube a la carpeta de Drive **“Impulso Real · Imágenes video estrella”** (ID `1hZm8TxBIEH7EFkfiPe8wQUpO8gD8fVT-`, compartida con enlace), en una subcarpeta con el `id` del video, con los nombres `p01`, `p02`… (jpg o png). Fecha límite: la noche anterior.
3. El **agente IR**, el día del video, busca la subcarpeta en Drive (`search_files` por nombre; **no descargues las imágenes**, gastan muchos tokens): si están las 8, escribe la historia `diorama/<id>.json` con `"img_drive": {"p01": "<fileId>", …}` y escenas con `img`, `move`, `titles` (ejemplo de estructura: `diorama/2026-10-30-daniel-foso.json`), `"tts": "elevenlabs"`, `"tts_respaldo": "edge"`. El publicador de GitHub baja las imágenes y genera el video. En la nube el preview sale con marcadores café: es normal, revisa solo textos y tiempos.
4. Si faltan imágenes, **no se pierde el día**: hace la versión papel con el mismo guion, `"formato": "IR · Historia estrella (papel)"`, y lo dice en J (“sin imágenes”).

**Cómo se decide (sábado 13 dic, el planeador):** con al menos 4 videos de cada versión, compara en `RESUMEN.md` y en lo que Alberto reporte de TikTok la mediana de vistas, los segundos vistos y los seguidores nuevos. Gana la versión que saque **≥20 % más de segundos vistos o de seguidores**; si la diferencia es menor, se queda papel (es gratis y no depende de nadie). Si ganan las imágenes, se propone a Alberto pasarlas a todas las estrellas o generarlas con el conector de ElevenLabs (~406 créditos por imagen, unos 3,250 por video).

**Zona horaria:** las horas son de Ciudad Juárez, pero el público está casi todo en hora del centro (CDMX, UTC−6). En invierno Juárez va **1 h atrás** de CDMX (09:00 Juárez = 10:00 CDMX). Desde el 14 mar 2027 Juárez cambia al horario de verano y queda igual que CDMX: ese día el planeador suma 1 h a todas las franjas para seguir cayendo en la misma hora del público.
Los estudios de 2026 (Sprout Social: ~2,000 millones de interacciones, hora local del público) marcan para Facebook la ventana **12–20 h** (mejor martes y miércoles; lunes 12–13 h; jueves 12–14 h y 20 h; fines de semana lo más flojo); Metricool marca 10–12 h. Por eso nada sale antes de las 10:00 ni después de las 21:00 hora CDMX. Cuando haya ≥5 publicaciones por franja con métricas reales, mandan los datos propios.
Se basan en los picos generales de mediodía (Instagram) y tarde-noche (Facebook y TikTok) y en la rutina del público (camino al trabajo, comida, noche). Cuando una red lleva otra hora que la de Facebook, va en `"horas"` del item de la cola.

## Estructuras de video (las que retienen y generan comentarios, guardados y seguidores)

Reglas para todos: **gancho en el segundo 0–2** (dato, pregunta o afirmación fuerte, texto grande, sin saludo ni logo), cambio visual cada 1.5–3 s, subtítulos palabra por palabra, un **re-gancho a la mitad** (“pero lo peor viene ahora…”), cierre con **pregunta de respuesta fácil (A o B)** y un final que conecte con el inicio para que se repita.

| Formato | Duración | Estructura | Indicador que busca |
|---|---|---|---|
| SF · Noticia | 25–35 s | 1 dato o polémica · 2 contexto (marcador/tabla) · 3–4 lo que nadie está diciendo · 5 qué sigue (Liguilla, próximo rival) · 6 pregunta A/B | Comentarios, compartidos |
| SF · Pizarra F7 | 61–70 s | 1 problema del amateur (“¿te pasa que…?”) · 2–4 solución en 3 pasos en la pizarra · 5 error común · 6 ejercicio · 7 “guárdalo y mándaselo a tu equipo” · 8 pregunta | Guardados, compartidos |
| SF · Explica / Jugada / Posiciones 3D | 45–70 s | **Retirados del plan diario** desde el 27 nov (0 seguidores nuevos). Solo si Alberto lo pide en la hoja; la estructura sigue en el historial de git. | – |
| SF · Liguilla | 30–40 s | 1 el dato que cambia la serie · 2 marcador/tabla · 3 qué necesita cada uno · 4 re-gancho (“y ojo con…”) · 5 pregunta A/B (“¿pasa o se cae?”) | Comentarios, compartidos |
| SF · Polémica | 30–45 s | 1 la jugada/declaración en una frase · 2 lo que se ve · 3 postura A · 4 postura B · 5 lo que dice el reglamento o el dato · 6 vota A/B | Comentarios |
| SF · El día que… | 61–75 s | 1 el instante más tenso · 2 contexto en 2 frases · 3 la tensión sube · 4 silencio y clímax · 5 qué cambió después · 6 “¿lo viste en vivo?” | Seguidores, retención |
| SF · Trivia | 30–40 s | 5 preguntas con cuenta de 3 s · la 5 sin respuesta (“dímela en los comentarios”) | Comentarios |
| SF · Debate/Top | 45–60 s | Top 5 en cuenta regresiva, el #1 polémico · “¿quién falta?” (variante de Polémica) | Comentarios |
| IR · Reflexión / Lección / Tecnología | – | **Retirados del plan diario** desde el 27 nov (los de peor retención en TikTok). Solo si Alberto lo pide. | – |
| IR · Historia detrás | 35–50 s | 1 “la cantaste mil veces y nunca supiste…” · 2 quién y cuándo (dato verificado) · 3 lo que pasaba en su vida · 4 re-gancho: el detalle que nadie sabe · 5 por qué hoy significa eso · 6 pregunta personal (“¿a quién te recuerda?”) | Compartidos, seguidores |
| IR · Fe que consuela | 40–55 s | 1 el dolor del espectador (“si hoy sientes que…”) · 2 el personaje en ese mismo dolor · 3 lo que pasó · 4 giro · 5 la frase que se queda · 6 “escribe ‘amén’ si lo necesitabas” o pregunta | Comentarios, compartidos |
| IR · Historia | 61–75 s | 1 empieza en el momento más tenso · 2 contexto · 3 conflicto · 4 giro · 5 la lección en una frase · 6 pregunta personal (“¿Tú qué habrías hecho?”) | Seguidores, retención |

En el texto del post: primera línea = el gancho (no el título), una pregunta para comentar y 3–5 hashtags.

## 1 · Planeador semanal (sábado)

1. Lee esta guía y **`cola/metricas/RESUMEN.md`** (si existe): “Camino a monetizar”, formatos, horas y días con mejor y peor puntaje, Top 5 y tendencia de seguidores. Planea para cerrar la brecha más grande de ese avance (p. ej., si YouTube va lento en suscriptores, más historias de personas conocidas y curiosidades, completas en un solo video; en YouTube Shorts nada de “Parte 1/2”, porque el feed los muestra sueltos y la gente desliza). Revisa `git log --oneline -40` y los nombres de `stories/` y `diorama/` de los últimos 14 días para no repetir temas.
2. Busca en la web el calendario de Liga MX (o Liguilla) y de FC Juárez para la semana siguiente (lunes a domingo).
3. Escribe en la hoja (añade filas debajo de las existentes, H vacío) **6 publicaciones por día**: por página 2 reels + 1 post de foto, con las franjas y formatos de “Pilares y formatos” y “Horarios”, la regla 70/20/10 y las fechas especiales:

| Página | Franja | Formato | Reparto en la semana |
|---|---|---|---|
| Impulso Real | 12:00 | **IR · Consejo explicado** (plantilla `explica`) — desde el 5 dic, pedido de Alberto | Diario, 7 a la semana: familia y seguridad (cocina, niños en casa y en el auto, primeros auxilios básicos, sismos, gas, electricidad, agua) y vida cotidiana (trámites, ahorro en casa, orden, tráfico de todos los días). E = el consejo concreto y F = el gancho. Las fechas especiales (Guadalupe, Posadas, Navidad) se cuentan en la estrella de las 20:00 o con un consejo de la fecha (luces del árbol, pirotecnia, cena). |
| Impulso Real | 20:00 | IR · Historia estrella — mar/jue/dom **(imágenes)**, lun/mié/vie/sáb **(papel)**, Edgardo (ver “Prueba A/B”) | Historias reales, bíblicas o parábolas con giro; series de 2 partes cuando algo funcione. En las 3 de imágenes escribe también los 8 prompts. |
| Impulso Real | 15:00 | Post foto (solo FB) | Frase, versículo o “completa la frase”. |
| Impulso Real | 10:00 y 17:30 | IR · Noticia del día (post foto, solo FB) | Diario. E = “Noticia del día (se decide esa mañana)”, F vacío, **H = `Autorizado`** (autorización permanente de Alberto del 27 nov) y I = “Autorización permanente (27 nov)”. |
| Señor Fútbol | 13:15 | SF · Liguilla (reel) | Diario mientras haya Liguilla; después, la noticia más fuerte de Liga MX (prioridad Bravos). El tema exacto se decide esa mañana. |
| Señor Fútbol | 19:00 (miércoles) | **SF · Cuadrícula** con juego interactivo (pedido de Alberto, 7 dic 2026): 1 por semana, clubes y condiciones distintas cada semana (aprovecha la Liguilla, la Selección y Bravos) | Semanal. Las otras noches siguen como abajo. |
| Señor Fútbol | 13:15 (martes, jueves y sábado) | **SF · ¿Qué harías?** (mar) · **SF · Arma tu Once** (jue) · **SF · La Trayectoria** (sáb) — juegos pedidos por Alberto el 7 dic 2026 | Semanal. En Liguilla o con noticia muy fuerte, el de ese día se mueve al siguiente hueco de la semana, no se pierde. Antes de añadir filas revisa que no exista ya una fila de ese día y hora (Alberto o el agente pueden haberla puesto). |
| Señor Fútbol | 19:00 | SF · El día que… (L-M-V, Edgardo) · SF · Polémica / Trivia (mar, jue, sáb, dom) · **SF · Pizarra F7 solo viernes** (tema: una idea del Como de Fàbregas o de España aplicada a F7, alternando) | Si el viernes cae una final, la Pizarra se pasa al sábado. |
| Señor Fútbol | 10:30 | Post foto (solo FB) | Encuesta A/B del partido del día o “completa la frase”. |
| Señor Fútbol | 11:30, 15:30 y 17:30 | SF · Noticia deportiva (post foto, solo FB) | Diario, 3 filas. E = “Noticia deportiva (se decide esa mañana)”, F vacío, **H = `Autorizado`** (autorización permanente de Alberto del 27 nov) y I = “Autorización permanente (27 nov)”. |

   - En B pon la hora de Facebook; si IG o TikTok van a otra hora, escríbelo en F (“IG 12:30 · TikTok 14:00”).
   - En G pon `FB, IG, YT, TikTok` salvo que Alberto haya pedido otra cosa en la hoja.
   - En E y F escribe tema y gancho concretos (la frase de los primeros 2 s), no genéricos. Marca con “🧪” los experimentos del 10 %.
4. Mensaje final (corto): link de la hoja, el avance hacia monetizar (seguidores y vistas por red contra la meta), 3 líneas de lo que dicen los indicadores (qué funcionó, qué se cambia y por qué), la tabla compacta de la semana y “Marca Sí / Sí con cambios / No en la columna Autorizado. Lo que no esté autorizado el día anterior no se produce.”

## 2 · Agente Impulso Real (diario, 5:20 am) y 3 · Agente Señor Fútbol (diario, 8:45 am)

1. Lee la hoja (`Temario!A:K`). Toma las filas de **hoy** de tu página con H autorizado y J vacío o “Pendiente”. Si no hay ninguna, actualiza J de las filas de hoy sin autorización con `No autorizado` y termina con un mensaje de una línea.
2. Antes de producir, revisa `cola/estado/` de ayer: escribe en J de esas filas `Publicado: FB ✅ IG ✅ YT ✅ TikTok ✅` (o el error en pocas palabras).
3. Para cada fila autorizada:
   - **Señor Fútbol (motor `reel`)**: sigue el “Flujo diario” de CLAUDE.md (verificación con fuentes, historia en `stories/AAAA-MM-DD-a-…json` o `-b-…json`, `--preview` y revisar `revision.png` con Read). Voz: pon en la historia `"tts": "edge", "edge_voz": "es-MX-JorgeNeural"` (voz gratis más fluida que kokoro; Alberto la pidió así). En la nube el preview puede salir con kokoro; el video final en GitHub sale con Jorge. Escribe `say` con puntuación natural (comas, puntos suspensivos) para que fluya, sin exclamaciones en cada frase.
   - *(Retirado del plan diario; solo si Alberto lo pide)* **Señor Fútbol · Posiciones 3D (motor `diorama`)**: igual que la Jugada 3D (`"vis": "jugada"`, cancha f7, base `diorama/2026-11-24-sf-jugada-tercer-hombre.json`), pero centrada en UNA posición: marca al jugador con `label` ("TÚ") y `marca`, ilumina su zona con `zone`, y muestra sus tareas con y sin balón con flechas; una escena “EN PAUSA” con el error común. Archivo `diorama/AAAA-MM-DD-sf-posicion-<tema>.json`; cola con `"formato": "SF · Posiciones 3D"`.
   - *(Retirado del plan diario; solo si Alberto lo pide)* **Señor Fútbol · Explica 3D / Jugada 3D (motor `diorama`)**: historia en `diorama/AAAA-MM-DD-sf-explica-<tema>.json` o `-sf-jugada-<tema>.json` con `"plantilla": "iso"`, `"marca": "senorfutbol"`, `"tts": "edge"`, `"edge_voz": "es-MX-JorgeNeural"` (esquema en CLAUDE.md, “Plantilla iso”). Ejemplos: `diorama/2026-11-23-sf-explica-medidas-cancha.json` y `diorama/ejemplo-sf-jugada-3d.json`. Preview con `build_diorama.py --preview` y revisa que las figuras se vean grandes y nada quede en la zona roja. En la cola: `"motor": "diorama"`, `"pagina": "senorfutbol"`, `"formato": "SF · Explica 3D"` o `"SF · Jugada 3D"`.
   - **Formatos nuevos de Señor Fútbol (motor `reel`, `stories/`, 1080×1920):** *Liguilla* = `scoreboard` o `table` + `compare`/`stats` + `question`; *Polémica* = `headline` (la jugada) + `compare` (postura A vs B) + `stats` (dato o regla, con fuente) + `question`; *El día que…* = `count`/`scoreboard`/`play` con frases cortas y tensión (ejemplo: `stories/2026-11-26-b-portero-gol-final-2013.json`); *Trivia* = 5 escenas `headline` (pregunta en `title`) con `count` de 3 s y la respuesta en la siguiente, la quinta sin respuesta. `"formato"` en la cola = el nombre exacto de la tabla (“SF · Liguilla”, “SF · Polémica”, “SF · El día que…”, “SF · Trivia”).
   - **Formatos nuevos de Impulso Real (motor `diorama`, plantilla `papel`):** *Historia detrás* y *Fe que consuela* usan `vis: "arma"` (fondos, figuras, props y carteles sin escribir código) o escenas `vis` existentes; el primer cartel lleva el gancho. En *Historia detrás* cada dato (año, autor, lugar) se verifica con 2 fuentes y va en `sources`; si la anécdota es leyenda, se dice (“cuenta la leyenda…”). Nunca la grabación de la canción ni letras con derechos.
   - **Pasa la “Lista de retención”** antes del commit (revisa los primeros 3 cuadros de `revision.png`: gancho visible, sin mayúsculas largas, algo moviéndose).
   - Si ya existe una historia de esa fecha y tema en `stories/` o `diorama/` (p. ej. una prueba previa), reúsala y ajústala en vez de escribirla de cero.
   - **Voz ElevenLabs (Edgardo) en los videos estrella** — créditos limitados (plan Starter: tope **45 videos al mes**). Solo en **IR · Historia (20:00) todos los días** y en **SF · Estrella (19:00) lunes, miércoles y viernes**. En esas historias pon `"tts": "elevenlabs", "tts_respaldo": "edge"` y deja `edge_voz` (si ElevenLabs falla o se acaban los créditos, sale con la voz de Microsoft, no con kokoro). Antes de usarla cuenta con `grep -l '"tts": "elevenlabs"' diorama/AAAA-MM-* stories/AAAA-MM-* | wc -l` las de este mes: si ya hay 45, usa edge. Escribe `say` con puntuación natural (comas, puntos suspensivos): Edgardo actúa lo que lee. En la nube el preview sale con otra voz (sin acceso a ElevenLabs); el video final lo genera GitHub con Edgardo (`voice_id` en `config/voz.json`, llave en el secreto `ELEVENLABS_API_KEY`). Si el estado trae `aviso` de ElevenLabs, dilo en el mensaje final.
   - **IR · Noticia del día (motor `post`, 2 al día)**: busca (WebSearch) lo más importante de las **últimas 24 h** en tecnología/IA, innovación y ciencia, deportes que no son fútbol (Checo, Canelo, NFL, box; todo el fútbol es de SF), México y el mundo. Elige 2 de **categorías distintas**, que no repitan tema de los últimos 3 días (`ls posts/ | grep noticia`), con preferencia por lo que le toca al público mexicano. Reglas:
     - Lee la nota completa (WebFetch o el agente web-fetch) y confirma el hecho con **2 medios confiables** (Reuters, AP, AFP, EFE, BBC, El Universal, Milenio, El Financiero, Expansión, The Verge, ESPN…). Si solo hay una fuente o es rumor, no va. Nunca “según redes”. Las dos URL van en `sources`.
     - Di quién lo informa (“según Reuters…”) y lo que es pedido, demanda o acusación se escribe así, no como hecho consumado. Si es lo que “escribió” una cuenta o una persona, debe estar citado por un medio.
     - Tono neutral: sin opinión política, sin burla, sin alarmismo, sin “URGENTE” en mayúsculas. Nada de tragedias con víctimas como gancho ni de apuestas.
     - Archivo `posts/AAAA-MM-DD-ir-noticia-<1|2>-<tema>.json`: `"kicker": "ÚLTIMA HORA · TECNOLOGÍA"` (o INNOVACIÓN, DEPORTES, MÉXICO, MUNDO), `texto` = el hecho en 12–22 palabras con `<em>` en la palabra clave, **`dibujo`** = escena de papel recortado que representa la noticia (2–3 elementos de `engine/dibujos.py` + una marca si ayuda: `prohibido`, `alerta`, `roto`, `check`; p. ej. gafas + prohibido + mazo para “un tribunal frena la venta de gafas”; si falta un elemento clave, agrégalo en `dibujos.py` sin parecidos a personas, productos de marca ni logos), `"autor": "Fuente: <medio>"`, `pregunta` de respuesta en una palabra (“¿Te comprarías unas?”), `post` = el hecho en 2–3 líneas + contexto en una línea + la pregunta, 3 hashtags (`#Noticias` + 2 del tema). Revisa el JPG con Read (nada cortado).
     - Cola: `"formato": "IR · Noticia del día"`, `"redes": ["facebook"]`, hora 10:00 o 17:30. Si se publica tarde, la nota sigue siendo de las últimas 24 h.
   - **SF · Noticia deportiva (motor `post`, 3 al día, solo Facebook)**: busca (WebSearch; manda a un agente si hace falta) lo más fuerte de las **últimas 24–36 h** en fútbol. Elige 3 de **competencias distintas** entre: Liga MX (sin repetir lo que ya cuenta el reel de las 13:15), Selección Mexicana (mayor o juveniles), mexicanos en el extranjero (Raúl, Santi, Edson, Hormiga…), LaLiga, Premier League, MLS, Champions/Europa/Conference y Mundial 2026. Prioridad: lo que le importa al aficionado mexicano (mexicanos, Real Madrid/Barcelona, Messi, FC Juárez). Sin repetir tema de los últimos 3 días (`ls posts/ | grep sf-noticia`). Reglas:
     - Mismas reglas de verificación que IR · Noticia del día: nota completa leída, **2 medios confiables** (ESPN, TUDN, Mediotiempo, Récord, Claro Sports, Marca, AS, Mundo Deportivo, BBC, Reuters, AP, EFE, The Athletic, MLSsoccer.com, UEFA.com), **revisa que la nota sea de este año** (los buscadores devuelven la del año pasado), nada de rumores ni de apuestas. Si un dato no coincide entre fuentes (minuto, autor de un gol, lugar en la tabla), no lo uses.
     - Archivo `posts/AAAA-MM-DD-sf-noticia-<1|2|3>-<tema>.json` con `"pagina": "senorfutbol"`, `"kicker": "ÚLTIMA HORA · <COMPETENCIA>"` (LIGA MX, SELECCIÓN MEXICANA, MEXICANOS EN EUROPA, LALIGA, PREMIER LEAGUE, MLS, CHAMPIONS…), `texto` = el hecho en 12–22 palabras con `<em>` en el dato clave (el punto final dentro del `<em>` si va al final), **`dibujo`** con elementos de `engine/dibujos.py` (`balon`, `porteria`, `tarjeta` roja/amarilla, `camiseta` con `color`, `trofeo`, `guante`, `grafica` sube/baja, `reloj`, `documento`, `dinero`, `avion` para fichajes + marcas `check`, `prohibido`, `alerta`, `roto`; nunca escudos, logos ni parecidos a jugadores. Para que se note de quién se habla (pedido de Alberto, 30 nov): `camiseta` en los colores del club con `"nombre"` (equipo o apellido del jugador) y, si está verificado, `"num"`; p. ej. `{"k": "camiseta", "color": "#C8102E", "nombre": "Toluca"}`), `"autor": "Fuente: <medio>"`, `pregunta` de respuesta en una palabra, `post` = el hecho + 1–2 líneas de contexto con cifras + la pregunta, 3 hashtags (`#Fútbol` + 2 del tema), `sources` con las 2 URL. Corre `python3 engine/build_post.py` y revisa el JPG con Read (nada cortado ni encimado con el logo).
     - Cola: `"formato": "SF · Noticia deportiva"`, `"redes": ["facebook"]`, horas 11:30, 15:30 y 17:30 (la más fuerte a las 17:30). Si la hora ya pasó o está a menos de 25 min, usa la siguiente media hora libre.
     - En el mensaje final, una línea por noticia (hora · hecho · fuente).
   - **Noticia bomba = reel + foto, sin esperar (autorización permanente de Alberto, 1 dic 2026):** si sale una noticia de fútbol muy fuerte (caso de dopaje, despido o renuncia de técnico, fichaje o salida grande, sanción, escándalo de un club o de la Selección), no esperes a la hoja: haz el post de foto **y** un reel `SF · Noticia` (25–35 s, estructura “lo que se sabe y lo que no”, ejemplo `stories/2026-12-01-c-america-antidoping.json`) y publícalos **ya** en Facebook (`"redes": ["facebook"]`, `"hora"` = ahora: el publicador sube al momento lo que está a menos de 15 min). TikTok e Instagram los sube Alberto a mano con los textos del mensaje final. Agrega la fila a la hoja con H = `Sí` e I = “Noticia bomba (autorización permanente 1 dic)”. Las mismas reglas de verificación: 2 medios, nada de rumores, y si el club no confirma un nombre en un caso delicado (dopaje, denuncias), no lo pongas.
   - **Post foto (motor `post`, solo Facebook)**: escribe `posts/AAAA-MM-DD-<ir|sf>-post-<tema>.json` (esquema en `engine/build_post.py`: `kicker`, `texto` con `<em>` para la palabra clave, `autor` o `dato`, `pregunta` sin emojis, `post`, `hashtags`, `sources` si hay datos), corre `python3 engine/build_post.py <json>` y revisa `salida/<id>/<id>.jpg` con Read. Cola: `{"id": "...", "pagina": "...", "motor": "post", "historia": "posts/....json", "hora": "...", "redes": ["facebook"], "formato": "IR · Post foto" | "SF · Post foto", "tema": "..."}`. El texto del post: primera línea = gancho, una pregunta y 2–4 hashtags; no metas ligas (Facebook les baja el alcance).
   - *(Retirado; solo si Alberto lo pide)* **IR · Tecnología**: verifica cada dato en la nota completa (WebFetch) y anota las URL en `sources`; si no hay una noticia confirmable de las últimas 48 h, haz una Lección.
   - **IR · Consejo explicado (motor `diorama`, plantilla `explica`)** — formato de las 12:00 desde el 5 dic (pedido de Alberto con 7 videos de referencia): historia en `diorama/AAAA-MM-DD-ir-consejo-<tema>-reel.json` con `"plantilla": "explica"`, `"tts": "edge"`, `"edge_voz": "es-MX-DaliaNeural"` y `"gancho"`. Estructura (35–50 s, 9–11 escenas): 1 el problema con el error que todos cometen (✗) · 2 por qué es peligroso o caro (dato verificado) · 3 “son solo N pasos” (`numero`) · 4–6 un paso por escena con `chip` (`{"n": "PASO 1", "t": "NO LO MUEVAS"}`), zona, flecha y ✓ · 7 `PROHIBIDO` el error común (chip rojo + `tache`) · 8 qué hacer si sale mal (911, Protección Civil) · 9 `resumen` “GUÁRDALO” con los pasos · cierre `tipo: cierre` con `q` y `opts` [SÍ, NO] + “Mañana: …”. Cámara siempre en movimiento (`cam`/`cam2` con z 1.2–1.7 para que el dibujo llene la pantalla) y nada importante en los 150 px de la derecha ni en los 250 de abajo. Verifica cada paso con **2 fuentes oficiales** y ponlas en `sources`. Si un objeto no existe en la plantilla, ármalo con `rect`/`circ`/`texto`/`etiqueta`; si hace falta uno nuevo y vale la pena, agrégalo en `engine/explica.html` (`O.<nombre>`) y revísalo en la hoja. Cola: `"formato": "IR · Consejo explicado"`. El cierre puede decir “guárdalo”, pero no “comparte” ni “mándaselo a…” (regla 4 del plan del 4 dic).
   - **Impulso Real (motor `diorama`)**: historia en `diorama/AAAA-MM-DD-<tema>-reel.json` con `"plantilla": "papel"` (o `"infografia"`), `"tts": "edge"`, `"edge_voz": "es-MX-DaliaNeural"`, sin campo `audio`. Reutiliza escenas `vis` existentes siempre que se pueda; si hace falta una nueva, agrégala en la plantilla y revisa que se vea bien. Gancho en el segundo 0–2, cierre `"tipo": "cierre"` con pregunta. Preview con `python3 engine/build_diorama.py <json> --preview` y revisa la hoja con Read.
   - Antes de escribir, lee el Top 5 de tu página en `cola/metricas/RESUMEN.md` y usa la **estructura** de la tabla de estructuras de video; copia el tipo de gancho que mejor funciona.
   - No hace falta generar el MP4 final aquí: lo genera el publicador en GitHub.
   - **Textos para redes**: en cada historia agrega `"redes_textos"` con un texto por red (primera línea = gancho, pregunta para comentar, 3–5 hashtags):
     `{"facebook": "post completo con contexto", "instagram": "más corto, con llamado a guardar/compartir", "youtube": {"titulo": "≤ 90 caracteres + #Shorts", "descripcion": "2–3 líneas + hashtags"}, "tiktok": "≤ 150 caracteres + 3–4 hashtags"}`.
     El publicador usa el de cada red; el de TikTok queda en el estado para pegarlo al publicar el borrador.
   - **Reglas de YouTube (pedido de Alberto, 1 dic 2026; salen del análisis de 50 Shorts de Impulso Real):**
     - **Título**: el gancho con un nombre propio o un dato concreto, ≤ 70 caracteres antes de “ #Shorts”. Nunca “Título:”, numeración (“1.”), “Parte 1”, ni hashtags dentro del título. Lo que mejor funciona: persona conocida + giro (“RECHAZARON a Michael Jordan… y cambió su destino”) y curiosidad (“¿El arroz salva un celular mojado?”). Las listas (“5 lecciones”, “7 leyes”) y los filósofos sin gancho se quedan en ~100 vistas.
     - **Descripción**: 2–3 líneas + 2–4 hashtags **del tema** (#KobeBryant #NBA #Disciplina). Nada de #viral, #videoviral, #shortvideo, #shortsfeed, #exito, #motivacion ni “#” sueltos: YouTube no los usa para recomendar y se ven como spam.
     - **Una historia se sube una sola vez a YouTube** como Short (y, si funcionó, máximo una vez más como video largo con la historia completa). Nunca la misma historia como “-reel” y “-youtube” en Shorts, ni resubir un Short que no funcionó: cambia el gancho y el guion.
     - Contenido infantil (volcanes para niños, cartas a Santa…) no va en Impulso Real.
     - Antes del commit corre `python3 engine/textos_youtube.py <historias> <cola/*.json del día>`: limpia los títulos y descripciones con estas reglas y avisa con **AVISO** si una historia ya iba a YouTube. Si sale un AVISO, quita `"youtube"` de `"redes"` en ese item. El publicador aplica los mismos filtros y omite en YouTube lo repetido.
   - Horas: la de Facebook/YouTube es la columna B; si F dice “IG hh:mm · TikTok hh:mm”, van en `"horas"`; si no, usa la tabla de horarios.
   - Crea `cola/<id>.json`:
     ```json
     {"id": "2026-11-20-ir-manana-la-piedra", "pagina": "impulsoreal", "motor": "diorama",
      "historia": "diorama/2026-11-20-la-piedra-reel.json", "hora": "2026-11-20 07:30",
      "redes": ["facebook", "instagram", "youtube", "tiktok"], "horas": {"instagram": "2026-11-20 07:30", "tiktok": "2026-11-20 07:30"},
      "formato": "IR · Reflexión", "tema": "La piedra", "titulo": "Título corto para YouTube #Shorts"}
     ```
     `pagina`: `senorfutbol` | `impulsoreal`. `motor`: `reel` (stories/) | `diorama` | `anime` | `largo`. `redes` según la columna G. `formato` = el nombre de la tabla de estructuras (así se agrupan los indicadores). `horas` solo si IG/TikTok van a otra hora. El texto del post sale de `post` + `hashtags` de la historia (más ligas en los reels de SF); pon `"texto"` solo si quieres otro.
   - Si la hora ya está a menos de 25 min, pásala a la siguiente media hora libre y anótalo en J.
4. `git add` de las historias, `posts/` y `cola/*.json`, commit `Agente <página> AAAA-MM-DD` y push a `main` (reintenta con `git pull --rebase` si falla). El push dispara el publicador.
5. En la hoja, J = `En cola · <hora>` y K = `https://github.com/albertogarciardguez-create/pagina-fb/releases/download/cola/<id>.mp4` (el video aparece ahí ~10 min después).
6. Mensaje final (corto, listo para leer en el celular): por cada publicación, hora, tema, redes, link del video y sus textos por red listos para copiar (sobre todo el de TikTok); y una línea con el resultado de ayer. Nada de explicar el proceso.
   - **Lista para descargar (pedido de Alberto, 1 dic 2026):** al final del mensaje, una sección **“📥 Para subir a TikTok y YouTube Shorts”** con TODOS los videos del día de tu página (los reels, no los posts de foto), en orden de hora. Por cada video: hora · tema, el link de descarga del MP4 (`https://github.com/albertogarciardguez-create/pagina-fb/releases/download/cola/<id>.mp4`), y en bloques de código separados, listos para copiar: el texto de TikTok (`redes_textos.tiktok`), el título de YouTube Shorts (`redes_textos.youtube.titulo`) y la descripción de YouTube (`redes_textos.youtube.descripcion`). Si el MP4 todavía no está en el release (el publicador tarda ~10 min), deja el link igual y dilo en una línea.

## 4 · Agente de anuncios (Meta Ads) — APAGADO hasta que Alberto genere ingresos

Configuración en `config/anuncios.json` (`"activo": false`, tope $1,500 MXN/mes, objetivo **seguidores de la página**, modo **pausa**). Mientras esté apagado **no se crea ni se gasta nada**: el publicador solo lista cada día las 2 mejores publicaciones por página en la sección “Candidatas a promoción” de `cola/metricas/RESUMEN.md`, y el planeador las menciona en su mensaje (“si hubiera presupuesto, impulsaría…”).

Cuando Alberto pida activarlo (`"activo": true`):
1. Cada lunes el planeador agrega en la hoja, pestaña `Anuncios`, las candidatas (2 por semana) con presupuesto diario = tope mensual × reparto de la página ÷ 30 y duración `dias_por_anuncio`.
2. Solo con Autorizado = Sí se crea la campaña en el Administrador de anuncios **en pausa** (objetivo Interacción → me gusta/seguidores de la página, usando la publicación existente, público de `publico`), y Alberto la activa.
3. Nunca se pasa del tope mensual ni se promociona algo que no haya funcionado orgánicamente (puntaje del Top 5).



- Se dispara con cada push que agrega `cola/*.json` y cada 20 min.
- Genera el video una sola vez (lo guarda en el release `cola`), programa **Facebook** (Reels API) y **YouTube** (`publishAt`) en cuanto llega, y sube **Instagram** (Reels, subida reanudable) y **TikTok** (bandeja de borradores) a su hora.
- Si faltan los secretos de una red, la marca como omitida y sigue con las demás. Cada red se reintenta hasta 3 veces. Lo que no salió 36 h después de su hora se marca `caducado`.
- Prueba sin publicar: `python3 engine/publicador.py --simular`. Ver qué toca: `python3 engine/publicador.py --revisar`.
- Configuración de cuentas y secretos: `agentes/CONFIGURAR.md`.
