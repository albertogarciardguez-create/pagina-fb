# Impulso Real 2.0 — manual operativo del agente IR

**Origen:** «IMPULSO REAL 2.0 · Mandato permanente de Dirección General», v2.0, emitido por Alberto el 13 dic 2026. **Inicio: lunes 14 dic 2026, 07:00 (Ciudad Juárez).** Es permanente hasta que Alberto mande otra cosa. Página: facebook.com/ImpulsoReall.
**Para Impulso Real manda sobre todo lo demás de `AGENTES.md`**, incluidos el «PLAN 4 DIC», el «PLAN 8 DIC» (en temas, volumen y autorización) y la tabla «Pilares y formatos». Señor Fútbol sigue con `SF-2.0.md`.
⚠️ El texto que llegó se corta en la sección 24 («Contenido original y…»). Las secciones 25 en adelante no se aplican hasta que Alberto las mande completas.

## Qué cambia (en una línea)

Impulso Real deja de ser una página de reflexión, fe y motivación con 2 reels al día. Ahora es un **medio digital** que explica dinero, negocios, curiosidades, noticias, ciencia, tecnología, comportamiento humano e historias. Eslogan: **«Entiende el mundo. Descubre lo que hay detrás.»** El público debe pensar «eso no lo sabía», «ahora entiendo cómo funciona» o «esto me sirve». No hacemos frases motivacionales genéricas ni repetimos noticias sin contexto.

## Decisiones de operación (13 dic; se pueden cambiar con una línea de Alberto)

1. **Autorización automática**, igual que SF 2.0: el agente elige, verifica, produce y publica sin esperar la columna H de Temario. Las filas que Alberto ya llenó se respetan (tema, gancho, «Cambios que pides»). Una fila con H = `No` no se hace. Todo lo que agrega el agente va a Temario con H = `Auto (IR 2.0)`.
   - **Se retiene para Alberto** (J = `Retenido: revisión de Alberto`, sin cola), según la sección 22: contenido médico sensible, asesoría financiera específica («compra X», «invierte en Y»), acusaciones, tragedias delicadas, patrocinios, información no confirmada y material con derechos dudosos.
2. **Volumen: 6 publicaciones diarias en Facebook** (el mandato pide de 4 a 6): **3 reels 2D + 3 imágenes 1080×1350**. Si un día no hay material verificable para las 6, se publican menos y se dice por qué. **Freno:** si al cumplir 7 días (21 dic) el alcance diario de la página no sube contra la línea base (mediana de ~7 personas al día, del 6 al 11 dic), se baja a 4 piezas y se dice en el reporte.
3. **La tarea se queda a las 5:21 am** (Ciudad Juárez). No se crean tareas nuevas: el control diario, el reporte semanal y el benchmark van dentro de la misma corrida.
4. **Color de marca:** el logo oficial (`engine/assets/impulso_logo.png`) y todas las plantillas usan **#FF6A3D**. El mandato propone **#F58232**. Según la sección 05, se usan los colores oficiales: **#FF6A3D se queda** y la diferencia queda documentada aquí. Si Alberto quiere #F58232, se cambia en `engine/build_post.py` (MARCA impulsoreal), `engine/personas.html` y `engine/plano.html` en un solo commit. Negro, blanco, gris y crema del mandato ya coinciden con lo que hay (#0F0F10 / #ECE9E3). Verde, rojo y amarillo solo se usan para resultados o alertas.
5. **Videos largos (sección 16):** empieza con **1 investigación por semana** (5–8 min), que se produce en la corrida del sábado y se publica el domingo a las 18:30 en Facebook (en YouTube cuando estén los secretos). De cada una salen derivados durante la semana (3 cortos, 2 infografías, 1 pregunta). Se sube a 3 por semana solo si los datos lo justifican. Plantilla: `plano` (`build_largo.py`, la de YouTube de IR). Render en la nube: ~20–40 min.

## Calendario diario de Facebook (hora de Ciudad Juárez)

| Hora | Pieza | Franquicias que caben | Objetivo principal |
|---|---|---|---|
| 07:30 | Imagen · noticia relevante de las últimas 24 h, explicada | Impulso Real Informa | descubrimiento |
| 09:30 | Imagen · dato curioso o infografía | Un Dato que No Sabías, Así Funciona, Mitos y Realidades | compartidos |
| 12:30 | **Reel 1** · educativo, 25–45 s | Lo que Nadie te Explica, Así Funciona, Psicología Cotidiana, Mitos y Realidades | retención |
| 15:30 | Imagen · economía o negocios (comparación, cifra oficial, «cuánto te cuesta») | Tu Dinero, El Negocio Detrás | guardados y comentarios |
| 18:30 | **Reel 2** · investigación o explicación, 45–90 s (domingo: video largo) | El Negocio Detrás, Detrás de las Grandes Marcas, Tu Dinero | tiempo de reproducción |
| 20:30 | **Reel 3** · historia humana o emotiva, 45–90 s (Dylan Arony con respaldo edge) | Historias que Dejan Huella | seguidores |

- Antes las publicaciones eran a las 12:00 y 20:00; ahora pasan a 12:30 y 20:30. Instagram y TikTok van a la misma hora que Facebook. YouTube Shorts y TikTok solo llevan los reels; las imágenes van con `"redes": ["facebook"]`.
- Las 6 piezas del día no pueden repetir tema ni competir entre sí. La noticia de las 07:30 puede tener su explicación a las 18:30, pero con otro ángulo.
- **Noticia de última hora verificada** (2 fuentes, que no esté en la lista de retención): se publica ya (`"hora"` = ahora) y desplaza a la pieza más débil del día.
- Lo que más le funcionó a IR en TikTok (la historia detrás de canciones y tradiciones, historias reales con giro) sigue vivo dentro de «Historias que Dejan Huella» y «Un Dato que No Sabías». La fe y la motivación ya no son pilares: entran solo como historia humana o tradición (máximo 5 % de motivación).

## Mezcla editorial (piloto; se ajusta con datos)

25 % dinero, economía y negocios · 25 % curiosidades e investigaciones · 20 % noticias y actualidad · 15 % historias humanas y psicología · 10 % ciencia y tecnología · 5 % motivación.
En 42 piezas por semana: ~10–11 de dinero y negocios, ~10–11 de curiosidades, ~8 de noticias, ~6 de historias y psicología, ~4 de ciencia y tecnología, ~2 de motivación. No se produce nada solo para llenar la cuota.

## Franquicias (series permanentes)

Cada pieza lleva su franquicia: en reels, en el chip/`tag` de la primera escena; en imágenes, en el `kicker` («EL NEGOCIO DETRÁS · TEMU»). Todas usan negro + naranja #FF6A3D + crema. Lo que distingue a cada una es el formato y el ícono del dibujo.

| Franquicia | Formato | Público | Frecuencia | Indicador | Plantilla |
|---|---|---|---|---|---|
| El Negocio Detrás | reel 45–90 s | emprendedor, curioso | 2/sem | tiempo de reproducción | 2D personas (`oficina`, `empresa`, `pantalla`) |
| Lo que Nadie te Explica | reel 25–45 s | curioso | 2/sem | retención | 2D personas + carnero investigador |
| Tu Dinero | imagen o reel | trabajador | 3/sem | guardados | `build_post` (`dato`, `columnas`) / 2D (`cocina`, `sala`) |
| Impulso Real Informa | imagen | todos | 7/sem | alcance | `build_post` con `dibujo` |
| Historias que Dejan Huella | reel 45–90 s | historias humanas | 7/sem (20:30) | seguidores | 2D personas (modelo `2026-12-13-ir-estrella-tregua-1914-2d.json`) |
| Un Dato que No Sabías | imagen o reel 10–20 s | curioso | 4/sem | compartidos | `build_post` / 2D corto |
| Así Funciona | reel o infografía | curioso, trabajador | 2/sem | retención | 2D personas con `flechas`, `circulos`, `pausa` |
| Detrás de las Grandes Marcas | reel 45–90 s | emprendedor | 1/sem | tiempo de reproducción | 2D personas |
| Psicología Cotidiana | reel 25–45 s | todos | 2/sem | comentarios | 2D personas (modelo `piloto-ir-manana-2d.json`) |
| Mitos y Realidades | imagen o reel | curioso | 2/sem | compartidos | `build_post` (✗/✓) / 2D |

**Mascota:** el carnero con bufanda naranja ya puede salir como personaje en los reels (`{"k": "carnero", "lupa": true}` = investigador; ver `engine/p2d/LEEME.md`). No se cambian sus rasgos ni colores. Sale cuando ayuda a la historia (investigador en «Lo que Nadie te Explica» y «Así Funciona»), no en todas.

## Tendencias de Facebook (pedido de Alberto, 13 dic)

Cada corrida revisa las **Tendencias del Panel para empresas** de Facebook («Tendencias actuales») como fuente de temas:
- **Cómo se ven:** la tarea en la nube **no tiene acceso a Facebook** (no hay navegador ni permiso en el token). Se leen las capturas que Alberto deje en Google Drive, carpeta **«IR Panel profesional»** (o «IR Tendencias»). Si la tarea tiene Claude in Chrome («Requerir esta computadora»), se abre business.facebook.com → Tendencias **solo para leer**.
- **Filtro:** solo sirve una tendencia que se pueda contar con un ángulo de IR (dinero, negocio, tecnología que le toca a la gente, curiosidad, protección del consumidor) y que le importe al público de México. Se descarta la política de otro país, las acusaciones contra personas (van a la lista de retención), el espectáculo sin ángulo y los deportes (esos son de SF).
- **Siempre se verifica:** la tendencia es una pista, no un dato. Se lee la nota completa en 2 fuentes y se atribuye lo que es reclamo o rumor («según los hackers…»).
- Una tendencia que pasa el filtro tiene prioridad en las 07:30 (Informa) o en el reel de las 12:30, siempre que su puntaje sea ≥ 80. En `cola/<id>.json` va `"origen": "tendencia FB"`, para medir si las tendencias rinden más que los temas propios.
- 13 dic (primera captura): Nestlé confirma ciberataque → 14 dic 07:30 · Spotify «Audio Twin» → 14 dic 12:30. Descartadas: Maryland/Wes Moore (política de EE. UU. y acusación), Edge 158 (poco interés en México), Scream 8 y Cesafi (sin ángulo IR).

## Antes de producir: puntaje del tema (sección 11)

Relevancia para la audiencia 25 · Curiosidad 20 · Utilidad 15 · Que se comparta 15 · Actualidad o vigencia 10 · Originalidad 10 · Viabilidad 5.
**≥ 80** se produce · **65–79** solo como prueba o reformulado · **< 65** se descarta. El puntaje sirve para elegir; no predice que algo se haga viral y no sustituye la verificación.
En cada `cola/<id>.json` van `"franquicia"`, `"objetivo"`, `"puntaje_tema"` y `"experimento"` (la variable que se prueba).

## Verificación (secciones 12 y 22)

- Fuentes primarias primero: INEGI, Banxico, CONDUSEF, PROFECO, universidades, organismos científicos, informes de empresas, autoridades. Después, medios confiables. Se lee la nota completa (WebFetch).
- **2 fuentes** en noticias, dinero, ciencia e historia. Se anotan las URL en `sources` y la fecha de consulta en `nota`. Revisa que la nota sea de este año.
- En el texto se distingue qué es hecho, opinión, estimación, ejemplo hipotético («supongamos que…») o tradición («cuenta la tradición…»).
- **Dinero:** se explican mecanismos (cómo funciona el pago mínimo o el CAT), pero no se dice a nadie en qué invertir ni qué comprar. Los ejemplos con números se marcan como ejemplo y se calculan con código.
- Nada de afirmaciones médicas, noticias falsas, citas inventadas ni datos privados de terceros (tampoco ingresos de las páginas del benchmark).
- Si una plataforma lo exige, se marca el contenido hecho o alterado con IA. Las recreaciones de hechos reales llevan «recreación ilustrativa» cuando se pueda confundir con algo real.

## Producción

- **Reels:** plantilla 2D «personas» (motor `diorama`), `"marca": "impulso"`, voz edge `es-MX-JorgeNeural` (`edge_tono` -3Hz). En la de las 20:30 va `"tts": "elevenlabs", "tts_respaldo": "edge"` mientras haya cupo (45 al mes; hoy la llave no está en GitHub y sale con Jorge). Estructura (sección 14): 0–2 s gancho · 2–6 s planteamiento · 6–20 s desarrollo · 20 s+ revelación · cierre con pregunta natural. Sin intro ni logo al inicio. Se prueban duraciones de 10–20, 25–45 y 45–90 s. Siguen valiendo la lista de retención y las reglas de YouTube de `AGENTES.md`.
- **Imágenes:** `posts/AAAA-MM-DD-ir-<franquicia>-<tema>.json` + `python3 engine/build_post.py` (1080×1350, marca impulsoreal). Revisa el JPG con Read: nada cortado, se lee en el celular, máximo dos familias de letra, la palabra clave en naranja con `<em>`. Cola con `"motor": "post"` y `"redes": ["facebook"]`.
- **Ganchos (sección 15):** del tipo «Pagas todos los meses, pero tu deuda no desaparece», «¿Cómo pueden vender tan barato?», «Esto sucede cada día y casi nadie lo nota». El título tiene que cumplir lo que promete: nada de clickbait engañoso.
- **Textos por red (sección 18):** `redes_textos` con un texto distinto para cada red (no se pega el mismo en todas), 3 hashtags del tema y sin marcas de agua de otras plataformas.
- **Costo:** nada de créditos de generación (Gemini, Higgsfield, vidIQ de pago) para lo que se puede hacer con plantillas. ElevenLabs solo en la estrella. Se reaprovechan las investigaciones ya hechas (pago mínimo, Temu y Shein, suscripciones…) antes de empezar de cero.
- **Duplicados:** el `id` es único (`AAAA-MM-DD-ir-<tema>`). Antes de reintentar algo que falló, revisa `cola/estado/<id>.json`.

## Comunidad (sección 19)

El agente **no puede leer ni contestar comentarios de Facebook** desde la tarea (el publicador no lee comentarios y no hay permiso de moderación). Mientras no se agregue esa función: Alberto contesta, y el agente usa las preguntas que se repitan (si Alberto las pasa o si aparecen en `cola/metricas/`) como temas nuevos. Las preguntas de cierre son naturales («¿Cuántas suscripciones pagas?»). Prohibido pedir que reaccionen, compartan o etiqueten, y prohibido generar comentarios artificiales.

## Medición

**Control diario `agentes/ir-control/AAAA-MM-DD.md`** (plantilla `agentes/ir-control/PLANTILLA-DIA.md`):
- Primero, el alcance de la página en Windsor.ai (`facebook_organic`, cuenta **«Impulso Real» 148464441688589**; campos `page_total_media_view_unique`, `page_impressions`, `page_video_views`, `page_post_engagements`, `page_daily_follows`, `page_daily_unfollows_unique`, `page_follows`) contra la línea base. Después TikTok (`tiktok_organic`, «Impulso Real»).
- Por pieza, desde `cola/metricas/publicaciones.json`: 24 h y 72 h. **El corte de 2 h no existe** (el publicador mide una vez al día): se marca «n/d».
- Semáforo por franquicia contra su propia mediana, igual que en SF 2.0. No se borran publicaciones por tener pocas vistas.
- Si Windsor no está en la tarea o venció la prueba (cerca del 25 dic), se dice y se trabaja con `publicaciones.json`.

**Panel profesional (niveles y objetivos de Facebook):** se busca en Google Drive la carpeta **«IR Panel profesional»** (capturas de Alberto) y se registra lo que aparezca tal cual. Si no existe: «sin acceso al Panel: faltan capturas». Nunca se inventa un avance.

**Prueba 14–20 dic (sección 23):** una variable principal por pieza (gancho, duración, mascota sí/no, voz, hora, imagen o reel). Se comparan piezas equivalentes a 24 h y 72 h, y ningún formato gana por un solo video viral. Cuando haya datos suficientes: 70 % validados, 20 % mejoras, 10 % experimentos.

**Metas semanales del mandato (sección 24, internas):** visualizaciones +25 %, alcance +20 %, seguidores nuevos +15 %, likes +20 %, comentarios +25 %, compartidos +25 %, retención comparable +10 pp, costo por publicación −30 %, cumplimiento de lo aprobado ≥95 %. Todo contra la línea base real (`agentes/ir-control/LINEA-BASE-2026-12-13.md`).

**Reporte semanal (domingos, `agentes/ir-control/semana-AAAA-MM-DD.md`):** resultados contra las metas; mejores y peores piezas; franquicias en verde, amarillo o rojo; costos (ElevenLabs con `account_get_usage` si responde); **benchmark** de Cerebros, Pictoline, Genial, Moris Dieck y Oh My Goal (solo lo visible públicamente: temas, titulares, formatos y principios; sin copiar nada ni inventar sus números); máximo 5 decisiones con responsable, acción, indicador y fecha. Lo que tiene menos de 72 h es «preliminar».

## Focus groups (sección 08)

Materiales en `agentes/ir-control/focus-groups.md`. El agente no recluta ni entrevista: Alberto (o quien él designe) hace las sesiones o las encuestas y entrega respuestas reales. Sin respuestas reales no se reporta ningún hallazgo. Mientras tanto se usan estadísticas y comentarios públicos.

## Mensaje final de cada corrida

Corto y ejecutivo:
- (a) alcance de la página y Panel;
- (b) resultados de ayer contra la mediana;
- (c) hoy: por pieza hora, franquicia, tema, objetivo, redes, link y fuentes; las retenidas, si hay;
- (d) experimento del día e incidencias.

Al final va «📥 Para subir a TikTok y YouTube Shorts» con los reels del día, como dice `AGENTES.md`, paso 6. También un PushNotification con el resumen.
