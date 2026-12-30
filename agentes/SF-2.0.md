# Señor Fútbol 2.0 — manual operativo del agente SF

**Origen:** Mandato Operativo y Estratégico «Señor Fútbol 2.0», Anexo 00 (activación) y Anexo 01 (niveles y monetización de Facebook), emitidos por Alberto (Dirección General) el 12 dic 2026. **Inicio: domingo 13 dic 2026.** Vigencia permanente.
**Manda sobre todo lo demás de `AGENTES.md` para Señor Fútbol** (también sobre el «PLAN 4 DIC» y el «PLAN 8 DIC» en volumen y autorización). Impulso Real no cambia.

## Decisiones de Alberto (12 dic 2026)

1. **Volumen: 8 publicaciones diarias en Facebook** (Alberto, 12 dic: «8 publicaciones») (reels + imágenes 1080×1350), como pide el mandato. Se revierte la parte del PLAN 4 DIC que dejó SF en 2 reels: vuelven las imágenes (`motor: post`). La calidad no se negocia: si un día no hay material verificable para las 8, se publican menos y se dice por qué.
2. **Autorización automática total.** El agente elige, produce y publica sin esperar la columna H de Temario. Las filas que Alberto ya llenó (tema, gancho, cambios) se respetan; una fila con H = `No` no se hace. Todo lo que el agente agrega va a Temario con H = `Auto (SF 2.0)`.
   - **Se retiene para Alberto** (fila con J = `Retenido: revisión de Alberto`, sin cola): acusaciones contra personas, dopaje, denuncias, lesiones graves o fallecimientos, controversias legales, crisis reputacionales, patrocinios, cualquier gasto, material con derechos dudosos.
3. **Panel profesional:** se usan las tres vías (ver «Panel profesional»). Alberto autorizó las visualizaciones necesarias.
4. **Horario de la tarea: se queda a las 8:46** (Ciudad Juárez). Los reportes van dentro de la misma tarea; no se crean tareas nuevas.

## Alerta de distribución (12 dic)

Windsor muestra que el alcance de la página cayó de ~376 personas/día (12–19 nov) a ~2 (5–11 dic). Mientras no se recupere, cada control diario reporta primero esta cifra y el semáforo se juzga con ella. Si en 3 días el alcance diario de la página no sube con el volumen nuevo, baja la frecuencia y dilo en el mensaje.

## Calendario diario de Facebook — 8 publicaciones (decisión de Alberto, 12 dic)

| Hora | Pieza | Franquicias que caben |
|---|---|---|
| 07:00 | Imagen · Partidos del día — **se prepara en la corrida del día anterior** con el calendario oficial; si no hay partidos relevantes, El Dato del Día o efeméride | Resultados y Posiciones, El Dato del Día |
| 10:00 | Imagen · Actualidad y resultado de anoche (el mandato dice 09:00; la corrida termina después de las 9) | Señor Fútbol Informa |
| 11:30 | Imagen · Trivia o dato | Adivina al Futbolista, El Dato del Día |
| 13:15 | **Reel 1** (2D «personas» o juego semanal) | Polémica del Día, ¿Qué Fue de Él?, Cara a Cara, juegos |
| 14:45 | Imagen · Estadística o análisis | Resultados y Posiciones, Cara a Cara, El Negocio del Fútbol |
| 16:00 | Imagen · Debate | La Polémica del Día, La Voz del Aficionado |
| **17:30** | **Reel · Presentador a cámara** (Alberto, lipsync; desde el 15 dic, prueba de 7 días) | Señor Fútbol Informa, resultados, evento del día, opinión con datos — ver `presentador/LEEME.md` |
| 19:00 | **Reel 2** (2D «personas») | Leyendas del Fútbol, Historias que No Conocías, Pizarra (viernes) |
| 20:30 | Imagen · Noticia destacada o conversación | Señor Fútbol Informa, Fútbol Femenil |

Son 9 al día desde el 15 dic (3 reels, uno de ellos del presentador, + 6 imágenes; Alberto, 15 dic: «agrega videos de este tipo», pieza 9 a las 17:30). Cada corrida deja lista la de 07:00 del día siguiente. Las 8 piezas no pueden repetir tema ni competir entre sí: si dos tocan el mismo partido, cada una con un ángulo distinto (calendario, dato, debate, historia).

- IG, YouTube y TikTok: solo los reels (como hoy). Las imágenes van `"redes": ["facebook"]`.
- **Límite que el agente no puede cumplir solo:** resultados a 10–15 min del final de un partido. La tarea corre una vez al día; para cubrir partidos de noche haría falta otra corrida (decisión de Alberto). Mientras tanto, el resultado de anoche sale a las 10:00.
- Noticia bomba: se publica ya (regla de AGENTES.md), salvo que caiga en la lista de retención.

## Mezcla editorial (semana)

25 % noticias y resultados · 20 % debates y polémicas sustentadas · 20 % historias, leyendas y nostalgia · 15 % retos y trivias · 10 % estadísticas y análisis · 10 % fútbol femenil y regional (Liga MX Femenil, Bravos femenil, fútbol de Ciudad Juárez).
Ya no es solo Liga MX: también Selección, mexicanos en el extranjero, Champions, Premier, LaLiga y MLS cuando le importen al aficionado mexicano. Prioridad FC Juárez.
**Prueba 13–19 dic:** cada formato (noticia/resultado, debate, trivia, historia animada, leyenda, comparación, femenil, curiosidad) sale **al menos 2 veces** en la semana. Ninguno se declara ganador por un solo video.

## Antes de producir: puntaje del tema (interno, no es predicción)

Relevancia 25 · Actualidad 20 · Conversación 15 · Compartible 15 · Originalidad 15 · Viabilidad de verificar y producir 10.
≥ 80 se produce · 65–79 solo como prueba o respaldo · < 65 se reformula o descarta. Ningún puntaje autoriza un dato sin verificar.
En cada `cola/<id>.json` agrega `"franquicia"`, `"objetivo"` (retención, descubrimiento, conversación, seguidores o tiempo de reproducción), `"puntaje_tema"` y `"experimento"` (la variable que se prueba, si hay).

## Verificación y transparencia

- Fuentes oficiales o medios confiables; nota completa leída; **2 fuentes** en noticias sensibles; fecha y hora de verificación en `sources` o en el reporte.
- Distingue en el texto: resultado oficial, noticia confirmada, información preliminar, rumor atribuido, opinión, pronóstico, simulación. Una simulación nunca se presenta como hecho.
- Las recreaciones animadas llevan el aviso que corresponda («recreación ilustrativa») cuando muestran un hecho real.
- Sin escudos, logos, fotos, transmisiones ni música comercial (los escudos son marcas: el mandato pide «solo recursos permitidos»). Identidad: verde lima, negro, blanco, crema, la mascota del balón con sombrero y bigote.
- Prohibido: comprar seguidores, cuentas falsas, intercambio de interacciones, pedir «comenta/comparte/etiqueta» para dar información, inventar polémicas, citas, testimonios, participantes o cifras.

## Panel profesional y monetización de Facebook (Anexo 01)

Fuentes, en este orden (usa todas las que funcionen ese día):
1. **Capturas de Alberto** en Google Drive, carpeta **«SF Panel profesional»** (búscala con el conector de Drive, baja las imágenes más recientes y léelas con Read). Registra los requisitos **exactamente como aparecen**.
2. **Chrome de Alberto** (solo si la corrida tiene las herramientas de Claude in Chrome, es decir, si Alberto activó «Requerir esta computadora»): abre `business.facebook.com` → Panel profesional de Señor Fútbol y **solo lee** nivel, desafíos, Estado de la cuenta y Monetización. No cambies nada de la página.
3. **Windsor.ai `facebook_organic`**, cuenta **«Minuto90» (325163200942174)**, que es como Windsor nombra a Señor Fútbol (1,615 seguidores; confirmar con Alberto). Campos diarios: `page_total_media_view_unique` (personas alcanzadas), `page_impressions`, `page_video_views`, `page_post_engagements`, `page_daily_follows`, `page_daily_unfollows_unique`, `page_views_total`, `page_follows`. No uses las cuentas «Nexo Memorial» ni «Impulso Real» para SF. La prueba de Windsor vence cerca del 25 dic.
4. Siempre: `cola/metricas/publicaciones.json` y `seguidores.json` (API de Meta, los actualiza el publicador cada mañana, ~08:56).

Si una fuente no está, escribe «sin acceso a <dato>: falta <permiso>». Nunca inventes un avance ni trates un dato faltante como cero. Separa siempre **niveles/desafíos de la página** de **requisitos oficiales de elegibilidad** (Monetización de contenido es por invitación).

## Control diario — `agentes/sf-control/AAAA-MM-DD.md` (cada corrida)

Plantilla: `agentes/sf-control/PLANTILLA-DIA.md`. Incluye: Panel (meta de Facebook, avance, faltante, días disponibles, proyección, acción correctiva, contenidos que aportan), resultados del día anterior y variación contra la mediana de 7 días, 3 mejores y 3 peores, aprendizajes, calendario del día con objetivo de cada pieza, experimento del día, costo estimado, incidencias y acciones. Las mediciones a 24 h y 72 h salen de `publicaciones.json`; **la de 2 h no existe** (el publicador mide una vez al día) y se marca «n/d».
Semáforo por formato (contra su propia mediana): VERDE = arriba de la referencia → hacer más piezas originales con el mismo principio; AMARILLO = cerca → cambiar UNA variable; ROJO = abajo de forma consistente → analizar, bajar frecuencia o rediseñar. No borres publicaciones por pocas vistas.
Métricas calculadas cuando haya alcance: interacción/alcance ×100, seguidores/alcance ×100, compartidos y comentarios por mil alcanzados, costo por mil vistas y por seguidor.

## Reporte semanal — domingos, `agentes/sf-control/semana-AAAA-MM-DD.md`

Nivel de Facebook al inicio y al cierre, objetivos cumplidos y pendientes, variación de seguidores, vistas, reacciones, comentarios y compartidos, contenidos de mayor rendimiento, estado de monetización, costos (ElevenLabs con `account_get_usage` si el conector responde; Claude no es visible desde aquí), benchmark de competidores (solo lo visible públicamente; nunca ingresos ni alcance interno de terceros), **máximo 5 decisiones** con responsable, acción, indicador y fecha, y plan de recuperación de lo incumplido. Resultados de piezas con menos de 72 h = «preliminar».
Fechas de control: 20 dic resultados preliminares · 21–27 dic escalar lo que gane · 28–31 dic evaluación y plan de enero.

## Focus groups

Materiales en `agentes/sf-control/focus-groups.md`. El agente no puede reclutar ni entrevistar: solo prepara materiales y analiza respuestas reales que Alberto entregue. Mientras tanto, usa comentarios públicos y estadísticas. Prohibido inventar participantes u opiniones.

## Lo que sigue igual

Plantilla 2D «personas» para los reels, juegos semanales con su escena, voces (edge Jorge; Dylan Arony con respaldo en la estrella L-M-V), lista de retención, reglas de textos de YouTube, `cola/` + push a `main`, link de descarga y textos de TikTok/Shorts en el mensaje final.
