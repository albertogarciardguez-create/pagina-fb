# Plantilla "personas" — animación 2D con personajes humanos

Sistema para producir reels de Impulso Real y Señor Fútbol con personajes 2D expresivos, sin APIs de pago.
Se conecta al motor que ya existía (`engine/build_diorama.py`): la voz, la alineación, la música generada,
los efectos, el gancho de portada (`gancho.py`), `post.txt` y la publicación por `cola/` funcionan igual.

```bash
python3 engine/build_diorama.py diorama/piloto-ir-manana-2d.json --preview   # salida/<id>/revision.png + cuadro0.jpg (segundos)
python3 engine/build_diorama.py diorama/piloto-ir-manana-2d.json             # MP4 1080×1920, 30 fps, H.264 + AAC (~3–5 min en la nube)
python3 engine/producir.py                                                    # en la Mac: renderiza lo que esté en cola/ para hoy, sin Claude
```

## Archivos

| Archivo | Qué tiene |
|---|---|
| `engine/personas.html` | La plantilla: cámara, capas, subtítulos estilo referencia, globos, chips, análisis (flechas, círculos, pausa), cámara lenta, destello, pantalla dividida, transiciones y cierre de marca (carnero de IR o logo de SF). |
| `engine/p2d/rig.js` | Personajes por capas y articulaciones, biblioteca de personajes, expresiones, poses y ciclos (caminar, correr). |
| `engine/p2d/fondos.js` | Escenarios y utilería. |
| `diorama/piloto-ir-manana-2d.json` | Piloto Impulso Real (ejemplo completo). |
| `diorama/piloto-sf-penal-2d.json` | Piloto Señor Fútbol (ejemplo completo, con pantalla dividida y pausa de análisis). |

## Personajes (`"p"`)

Impulso Real: `daniel` (protagonista, sudadera azul), `sofia`, `ernesto` (mayor, lentes y barba), `lucia`, `marco` (jefe, traje), `ana`, `nino`.
Señor Fútbol: `jugador`, `portero`, `entrenador`, `arbitro`, `aficionado`, `periodista`, `suplente`, `rival`.
Cada uno se puede ajustar sin tocar código con `"cambia": {"ropa": {"t": "playera", "c": "#FF6A3D"}}` (tipos de ropa: playera, camisa, sudadera, saco, jersey, portero, pechera; peinados: corto, peinado, largo, coleta, rizado, rapado, calvo; también `barba` 0–1, `lentes`, `guantes`, `medias`, `num`).

Capas de cada personaje: pierna lejana, brazo lejano, torso, pierna cercana, brazo cercano, cuello y cabeza (orejas, cara, ojos con párpados y brillo, cejas, nariz, mejillas, barba, boca, pelo de atrás y de enfrente). Articulaciones: hombro, codo, cadera, rodilla y cuello. Vistas: frente (`"v": 0`), lado (`"v": 1` con `"dir": 1/-1`) y espalda (`"esp": true`, con número en la camiseta).

## Deportivo La Cuota: personajes fijos y diálogos (SF 3.0, 15 dic 2026)

`"elenco": "la-cuota"` carga `diorama/personajes/la-cuota.json` (apariencia **y voz** de cada uno; no se cambian entre episodios): `brayan`, `chuy`, `tacho`, `kevin`, `tono`, `memo`, y secundarios `beto` (niño reportero) y `arbi` (árbitro). Ejemplo: `diorama/2026-12-15-sf-brayan-profesional-2d.json`.
- Diálogo: `"voz": "brayan"` en la escena, o una lista con una voz por oración (`"voz": ["beto", "brayan"]`). Mueve la boca quien habla y sale su nombre sobre el subtítulo. Las voces distintas solo salen con `"tts": "edge"`.
- Fondo `llano` (cancha de tierra, malla ciclónica, sierra; `luz`: dia|tarde|atardecer, `porteriaX`, `solX`). Utilería: asador, hielera, mesa_plegable, polvo (`radio`, `dur`), rodadora. En la mano (`obj`, y `objI` para la izquierda): libreta, pinzas, taco, zapato_dorado (el taco de Brayan como teléfono), tacos_colgados (la prenda de Don Chuy) (16 dic); `taco` es el otro taco azul de Toño (17 dic). Toalla a la cintura: `"cambia": {"toalla": "#F4F1EA", "ropa": {"t": "playera", "c": <piel>}, …}`, de frente; ejemplo `diorama/2026-12-17-sf-ya-voy-llegando-2d.json`.
- Poses: chilena, tirado, sentado_piso (de lado), reclamar, jarras, anotar, microfono, asar. Música `"mus": "comedia"`; `"corte": true` = silencio para el remate; `"ambiente": "llano"`. Efectos: golpe, resbalon, grillos, asado.
- `moneda` {radio, vuelo {s, at}, dur, n, doble: true = dos soles} y `pizarron` (media cancha de F7 desde arriba: `jug` [{id, x, y, c, t}], `balon`, `pasos` [{s, at, dur, pos, balon, flecha, pase}]; ejemplo `diorama/2026-12-18-sf-esquina-corta-2d.json`) (18 dic).
- `tendedero` {items [{t, anio, c, c2, rayas, s, at | ya | r: 999}], paso}: camisetas lisas colgadas que se voltean de «?» al club (juego La Trayectoria con personajes; ejemplo `diorama/2026-12-19-sf-trayectoria-guardado-2d.json`, que también lleva el bloque `juego`). `lona` {w, h, t [patrocinadores inventados]}, `mesa_prensa` {w} y `gis` {a: [nombre, goles], b} = conferencia de prensa en el llano (`diorama/2026-12-19-sf-conferencia-siete-cero-2d.json`) (19 dic).
- `once_cancha` {w, h, jug: [{t, x, y, c, c2, rayas, s, at | ya, hl}]}: once en cancha completa, las camisetas entran una por una sobre los «?» (`diorama/2026-12-20-sf-once-ideal-apertura-2d.json`). Peinado `melena` (pelo largo suelto, con el cuello a la vista) y en la mano `servilletas` (20 dic).
- Elenco `"la-tribuna"`: Lalo y Maru, dos aficionados que discuten la polémica del día (`diorama/2026-12-18-sf-juarez-nueve-o-portero-2d.json`). En `gradas`, `fondoOpc.apaga` 0–1 oscurece a la afición para que resalten (18 dic).
- Rasgos nuevos de un personaje: `grosor`, `ancho`, `barriga`, `cinta`, `bigote`, `pluma`, `rodilleras`, `delantal`, `cangurera`, `guantesT`, `zapatoI`, `ropa.nombre` (espalda); peinados `copete`, `revuelto`. Escena: `vineta` 0–1 y `subFondo` (banda oscura tras el subtítulo).

## Expresiones (`"cara"`)

neutral, feliz, muyfeliz, triste, sorpresa, preocupado, frustrado, enojado, determinado, cansado, concentrado, dormido, asustado, grito.
Parpadeo automático, mirada (`"mira": [x, y]` de −1 a 1) y boca que habla (`"habla": true` en una acción).

## Poses y movimientos (`"pose"`)

De pie: pie, relajado, brazos_cruzados, manos_cadera, telefono, telefono2, pie_tel, saludar, senalar, manos_cabeza, puno, celebrar, encoger, pensar.
Sentado: sentado, sentado_frente, sentado_telefono, sentado_encorvado, sentado_borde, sentado_borde_tel, escribir. Otras: agachado, acostado.
Fútbol: portero_listo, lanzarse_izq, lanzarse_der, carrera_tiro, patear, apoyo_frente.
Ciclos: caminar y correr salen solos cuando una acción mueve al personaje (`"x"` destino; `"corre": true` para correr). Saltos con `"salto"` (px). Una pose también puede ir escrita a mano: `{"ad": [hombro, codo], "pi": [cadera, rodilla], "lean", "hd", "hy", "rot"}`.

## Escenarios (`"fondo"`)

Impulso Real: habitacion, escritorio, sala, cocina, calle, oficina, gimnasio, cafeteria, escuela, transporte, empresa, juntas, pueblo (casas de adobe y palmeras: historias bíblicas o de otra época), campo, comedor (mesa familiar con lámpara colgante y retrato; 10 dic), espacio (cielo negro con estrellas; 10 dic), pista (autódromo con tribuna, reflectores y pianos; `fondoOpc.vel` = px/s para que el piso corra; 11 dic), cerro (cerro seco con piedras, nopales y matorral, p. ej. el Tepeyac; 12 dic), bosque (cordillera azul con pinos; `luz: "tormenta"` oscurece y relampaguea, `lluvia`; 13 dic), bunker (centro de alerta de los 80: concreto, tuberías y consolas; `alerta: true` = luz roja que gira; 15 dic), trinchera (frente de 1914: lodo, parapeto de enfrente, árboles rotos, alambre, nieve; `nieve`/`alambre` false para quitarlos; 13 dic).
baño de casa `bano` (azulejo claro, regadera abierta, lavabo; `agua`/`vapor` false para quitarlos; 17 dic).
Señor Fútbol: estadio, cancha_lado, porteria_frente, porteria_atras, vestidor, tunel, gradas, prensa, entrenamiento.
Opciones en `"fondoOpc"`: `luz` (noche, amanecer, dia, atardecer, tarde), `ciclo` (segundos por día: ventanas que pasan de día a noche), `salta` (afición saltando), `porteriaX`, `puntoX`.

## Utilería (`"props"`)

alarma (`suena`), laptop (`texto`, `on`), telefono_mesa, calendario (`mes`, o `de`/`a` para que los meses se arranquen), lista (`titulo`, `items`, `checks`), nota (`t`, `c`, `caeEn`), notif (`t`, `ic`, `col`), reloj (`vel`, `hora`), tenis, puerta (`abierta`), balon (`radio`), taza, texto, silla (`alto`, `dir`), cobija, mesa, mesa_centro, gota, estela, cono, marcador (`local`, `visita`, `gl`, `gv`, `min`, `cl`, `cv`), pantalla (`titulo`, `filas` [[texto, valor]], `marca`, `col`: tabla o "qué necesita" que aparece renglón por renglón), cartel (`t`: año y lugar, letrero), guitarra, trofeo, pelota (béisbol, `radio`), monticulo (`w`: montículo del lanzador), tierra (corte del planeta con capas y túnel: `radio`, `etiquetas`, `viajero` {`t0`, `per` = s por cruce, `vueltas`}), hoyo (`w`, `h`), plato (`comida`), regalo (`c`), foquitos (luces navideñas: `w`, `caida`, `apagados`), pinata (piñata de 7 picos colgada: `cuerda`, `mece`, `golpes` [tiempos], `rompe` {s, at} = picos que vuelan y dulces que caen hasta `piso` px, `etiquetas` [7 textos] con `etqDe`/`etqDt`; 11 dic), monoplaza (auto de carreras genérico de lado: `c`, `c2`, `num`, `casco`, `vel` = líneas de velocidad; 11 dic), maleta (`c`; 11 dic), rosas (`n`, `w`, `brota` {s, at} = brotan una por una; 12 dic), tilma (manta de ayate: `abre` {s, at} = caen rosas hasta `piso`, `imagen` {s, at} = aparece la imagen de la Virgen de Guadalupe estilizada; 12 dic), resplandor (luz dorada con rayos, `radio`; 12 dic), rayo (`golpes` [tiempos], `alto`: cae hasta el punto del prop; úsalo con `flash`/`tiembla` y el efecto `trueno`), nube (`w`), torre (de vigía, `h`, `fuego`), sacos (muro de costales, `w`, `filas`; con `capa: "frente"` tapa a los personajes), arbolito (con velas, `h`, `velas`), cruz (13 dic).
carnero (la mascota de IR, con bufanda naranja, como personaje en escena: `lupa` = investigador, `senala` [x, y]; 13 dic, IR 2.0).
`"cambia": {"gorra": {"t": "gorra" | "sombrero", "c", "c2"}}` = gorra de soldado con visera o sombrero de guardabosques de ala ancha (13 dic). Ojo: `r` en un prop es el tiempo de aparición, no el radio.
muro_radar (pantalla gigante con mapa abstracto: `w`, `h`, `alerta` {s, at}, `misiles` [tiempos], `texto`, `calma`), consola (`w`, `monitor`, `alerta`), telefono_disco (`suena`, `descolgado` {s, at}), reloj_digital (`t`), satelite, sol (`radio`), orbe (borde de la Tierra con nubes: `destello` {s, at}, `dx`, `dy`) (15 dic). Pose `auricular` + `obj: "auricular"` = hablar por teléfono de disco; efecto `sirena`.
En las manos (`obj`): telefono, balon, taza, pelota, palo (de piñata; 11 dic). `"cambia": {"lentes": "oscuros"}` = lentes negros; `"lentes": "venda"` = venda roja en los ojos (11 dic).
Si falta un escenario u objeto, se agrega en `engine/p2d/fondos.js` con el mismo estilo (formas planas, paleta oscura, luz cálida) y se anota aquí.
Cada prop acepta `x`, `y`, `s_` (escala), `rot`, `gira`, `capa` (`fondo` o `frente`), aparición con `{s, at}` o `{r}`, `hasta`, y `mov` `{x, y, s_, dur, arco, lineal}` para moverlo.

## Esquema de una escena

```json
{"say": "Lo que dice la voz.", "fondo": "habitacion", "fondoOpc": {"luz": "noche"},
 "cam": {"x": 540, "y": 1100, "z": 1.4}, "cam2": {"x": 600, "y": 1080, "z": 1.6},
 "camSteps": [{"s": 1, "at": 0.2, "cam": {"x": 900, "y": 950, "z": 2.2}, "dur": 0.8}],
 "actores": [{"id": "d", "p": "daniel", "x": 400, "y": 1500, "v": 1, "dir": 1, "pose": "pie", "cara": "neutral",
              "acc": [{"s": 0, "at": 0.5, "x": 700, "dur": 1.2}, {"s": 1, "at": 0, "pose": "manos_cabeza", "cara": "triste"}]}],
 "props": [{"k": "alarma", "x": 815, "y": 1300, "suena": true, "hasta": {"r": 1.2}}],
 "globos": [{"de": "d", "t": "Mañana…", "s": 0, "at": 0.2, "piensa": true}],
 "chips": [{"t": "0 de 3", "y": 1600, "s": 1, "at": 0.5}],
 "flechas": [{"de": [580, 1180], "a": [460, 1130], "s": 0, "at": 0.6}], "circulos": [{"x": 580, "y": 1180, "r": 38}],
 "pausa": {"s": 0, "at": 0.4}, "lento": {...}, "flash": {...}, "tiembla": {...},
 "split": {"arriba": {"x": 300, "y": 1040, "z": 3}, "abajo": {"x": 1200, "y": 1075, "z": 3}},
 "resalta": ["palabra", "clave"], "subY": 300, "trans": "fundido|barrido|corte", "tono": "rgba(255,150,70,.35)",
 "mus": "foso|menor|mayor", "nivel": 1, "gap": 0.4, "sfx": [{"k": "tick", "s": 0, "at": 0.1}]}
```

Tiempos: `{"s": n, "at": 0–1}` = oración n de la escena y fracción de esa oración (se sincroniza con la voz), `{"r": seg}` = segundos desde el inicio de la escena, `{"fin": seg}` = segundos antes del final.
El mundo mide en px: el piso está en `y = 1500`; a cámara `z = 1` se ve un cuadro de 1080×1920 centrado en `(x, y)`.

## Reglas de estilo (de la referencia)

- Subtítulos arriba, 2–4 palabras, lo dicho en blanco, lo que falta en gris, palabras clave en recuadro del color de la marca (`resalta`).
- Una idea por escena, cámara siempre en movimiento, pocos cortes duros: se cambia de plano con acercamientos, paneos y pantalla dividida.
- Los objetos cuentan la historia (alarma, notas que se caen, notificaciones, calendario, lista): nada de diapositivas con frases.
- Gancho visual en el segundo 0 y campo `"gancho"` para la portada; cierre con pregunta natural y la marca.
