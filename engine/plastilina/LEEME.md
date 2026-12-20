# Plastilina 3D y presentador de cómic (Impulso Real, 15 dic 2026)

Estado: **aprobado por Alberto el 15 dic 2026** como formato de los videos diarios de Impulso Real, en lugar de la plantilla 2D «personas». Solo cambió el formato: los temas siguen siendo los autorizados en la hoja Temario.
Respaldo del sistema 2D: rama de git `respaldo-2d-2026-12-15` (volver: `git checkout origin/respaldo-2d-2026-12-15 -- engine agentes`).

## A. Documental de plastilina (`"motor": "plastilina"`)
3D real en Blender 5.3 (paquete `bpy`, gratis), 12 poses por segundo, MP4 1080×1920 a 30 fps.

1. Escribe `plastilina/<id>.json`. Copia el piloto más parecido: `piloto-plastilina-starship-16` (noticia), `-nvidia-30-dias` (negocios), `-grinberg` (misterio).
2. `python3 engine/build_plastilina.py plastilina/<id>.json --preview` (unos 2 min) y revisa `salida/<id>/revision.png`. Local: `python3 -m venv /opt/bl --system-site-packages && /opt/bl/bin/pip install bpy==5.3.1`.
3. Commit y push: `.github/workflows/plastilina.yml` lo renderiza en 18 partes y deja `<id>.mp4` y `<id>-portada.jpg` en el release `cola`. **No publica.**
4. Cuando el MP4 esté en el release, revísalo y sube `cola/<id>.json`. Antes no: el publicador fallaría por falta de video.

Tiempo medido el 15 dic: 39 min en promedio por parte (máx. 60) a 900 px y 24 muestras; 3 videos juntos tardaron 2 h 26 min. `"ancho": 720, "muestras": 20` es más rápido y menos nítido.

- Personajes (`munecos.py`, ELENCO): cientifico, chamana, detective, agente, ejecutivo, fundador, fundadora, japones, ingeniera, ingeniero, trabajador, periodista, robot, carnero. `"cambia"` ajusta ropa, pelo o piel. Las personas reales salen como personaje genérico y con `"recreacion": true`.
- Escenarios (`escenarios.py`, `s_…`): estudio_noche, laboratorio, casa_adobe, oficina90, cafeteria, sala_juntas, servidores, plataforma, mar, espacio, control, mesa (fondo liso para gráficas), calle_mexico, desierto {hora: atardecer|noche|tormenta}.
- Utilería (`p_…`): cohete, torre, reflector, chip, tarjeta, servidor, barras, flecha, letras, mapa (mexico, eua, japon, china, taiwan), tierra, calendario, tablero, expediente, ventana, puerta, librero, pilalibros, eeg, matraces, vela, moneda, pila, maletin, consola_juego, crt, maquina, sobre {t: NO/SÍ}, manuscrito {parado}, carriola, lampara, puerta {num, brilla, abre, no}, oveja, casita, torbellino, libro {t}, bandera {t} (golf), pelota, trofeo {n}, podio {t}, microfonos, escuela {t}, rosal {vida 0–1 o [[s, valor]], caidos, brote, humeda, maceta} (se marchita o revive), regadera {agua [desde, hasta]}, celular {t}, elefante {cria, estaca [x, y], jala/camina [[desde, hasta]], sale (s en que se zafa la estaca), triste, trompa [desde, hasta]} (mira a +X; con rot −50 da la cara), arbol {h}, carpa y más. Ejemplo: `plastilina/2026-12-21-ir-elefante-estaca.json`. Escenario golf {hora: dia|atardecer}; poses golf_listo, golf_atras, golf_fin y copa; en `cambia`, `"gorra": color` y `"palo": true` (palo de golf en la mano).
- Escena: `say`, `set`, `setOpc`, `actores` (pose, cara, mira, gira, acc), `props`, `cam` [{de 0–1, pos, mira, lente, corte}], `textos` (golpe, sube, maquina, cuenta), `trans` (latigo, zoom, plastilina, flash, fundido, corte), `resalta`, `mus`, `sfx`. Tiempos: `{"s": oración, "at": 0–1}` o `{"r": segundos}`.

## B. Presentador de cómic (`"motor": "comic"`)
Personaje 2D de cuerpo completo con esqueleto, sincronización labial por palabra, parpadeo y gestos; mueve y señala los gráficos. Se genera en unos 2 min. Esquema en el docstring de `engine/build_comic.py`; ejemplos: `comic/presentador-ia-empleo-2030.json` (datos) y `comic/2026-12-16-ir-arbol-navidad.json` (historia con cartel, sello, arbol, corona, castillo, regalos, nacimiento). Con `"persona": "ella"` sale la presentadora (voz es-MX-DaliaNeural), como en `comic/2026-12-17-ir-arbol-toda-la-noche.json`; dinero y noticias económicas (banco, votos, curva, credito, casa, alcancia): `comic/2026-12-18-ir-banxico-tarjeta.json`; estampas con personajes (santa, obispo, marco, trineo): `comic/2026-12-18-ir-santa-claus.json`; noticia de ciencia con sistema solar: `comic/2026-12-17-ir-nasa-filamento.json`. Ojo: `{"p": "y"}` toma la primera «y» de la escena; usa `"n"` para otra.

## C. Ritmo diario
- 12:30 video en cómic (se genera el mismo día). 16:00 noticia explicada en cómic (si no hay noticia verificable, gráfica). 19:30 video en plastilina.
- La plastilina se prepara con un día de anticipación: hoy se sube la historia de mañana (`plastilina/AAAA-MM-DD-ir-<tema>.json`, con la fecha en que se publica) y mañana se revisa el MP4 del release y se sube su `cola/<id>.json`. Así nadie espera el render.
- Para revisar el MP4 desde una sesión de Claude, `gh release download` está bloqueado; bájalo por REST:
  `R=repos/albertogarciardguez-create/pagina-fb; RID=$(gh api $R/releases/tags/cola -q .id); for p in 1 2 3 4 5 6; do gh api "$R/releases/$RID/assets?per_page=100&page=$p" -q '.[]|select(.name=="<id>.mp4")|.id'; done` y con ese número `gh api -H "Accept: application/octet-stream" $R/releases/assets/<número> > salida/<id>/<id>.mp4`. Si no aparece el número, todavía no termina el render.
- Si el MP4 no está listo, el video de las 19:30 se hace en cómic. No se regresa a «personas» sin que Alberto lo pida.
- No edites un `plastilina/*.json` ya renderizado: cada push a esos archivos vuelve a renderizarlo completo. Los textos para redes van en `cola/<id>.json` (`texto`, `titulo`).

- Desde el 17 dic 2026 la pieza se publica por Windsor: `cola/<id>.json` lleva `"solo_render": true` (pasos en `agentes/AGENTES.md`, «FORMATO DE VIDEO DE IMPULSO REAL»).

## Límites
- La boca de los muñecos de plastilina es aproximada (narra una voz en off); la del presentador sí va sincronizada con cada palabra.
- Los gestos del presentador están programados; no hay captura de movimiento porque no hay cámara ni actor.
- Los movimientos de la plastilina salen de poses predefinidas; una acción nueva (pelear, manejar) requiere programarla.
- Voz gratuita es-MX-JorgeNeural. ElevenLabs solo con autorización de Alberto.
