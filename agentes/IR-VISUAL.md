# Impulso Real · Noticias visuales — manual del módulo de imágenes (desde el 23 dic 2026)

**Origen:** «Proyecto Impulso Real — Medio digital de noticias visuales», mandato de Alberto del 22 dic 2026. **Se suma** a los videos diarios de IR (cómic 12:30, noticia en cómic 16:00, Paper Cut 19:30) y a los documentales de YouTube: **no los detiene ni los cambia**. Las 5 imágenes no cuentan dentro del máximo de 3 piezas del agente de video.
Página: facebook.com/ImpulsoReall (Windsor `facebook_organic`, cuenta **148464441688589**). Misión: informar, sorprender, generar comunidad y volver a Impulso Real un medio rentable y sostenible.

## 1. Calendario diario (hora de Ciudad Juárez)

| Hora | Pieza | Formatos preferidos |
|---|---|---|
| 07:30 | Noticia relevante (últimas 24–48 h) | A · G |
| 10:30 | Tecnología e inteligencia artificial | A · C · G |
| 13:00 | Ciencia o curiosidades | A · B · D |
| 17:30 | Negocios o actualidad | B · C · G |
| 20:30 | Historia, conversación o reflexión | D · E · F |

- Lo produce la tarea **«Agente IR · Noticias visuales»** cada día a las 5:43 a. m. y deja las 5 programadas en Facebook.
- **Noticia extraordinaria verificada:** sustituye a una de las 5 ya programadas (se cancela con `facebook_organic_delete_post` y se programa la nueva). Nunca se agrega una sexta.
- No repetir el tema del video del día (revisa `cola/` y `comic/` de hoy) ni temas de los últimos 30 días (`visual/`, `posts/`, `comic/`, `papercut/`, `plastilina/`).

## 2. Mezcla semanal (35 imágenes)
IA y tecnología 25 % (~9) · Noticias del momento 25 % (~9) · Ciencia y universo 20 % (~7) · Negocios y emprendimiento 15 % (~5) · Misterios e historias extraordinarias 10 % (~3) · Desarrollo personal 5 % (~2).
- Temas de IA: OpenAI, Anthropic y Claude, Google y Gemini, NVIDIA, Musk, SpaceX, robótica, automatización, profesiones del futuro.
- Misterios (Grinberg, Pachita, civilizaciones antiguas, hechos inexplicables): **separa hecho demostrado de hipótesis, creencia o testimonio**. Sello «SIN CONFIRMAR» o «SE LE ATRIBUYE» cuando aplique; nunca se presentan como ciencia.
- Desarrollo personal: reflexión original (estoicismo, disciplina, hábitos), nunca frase motivacional genérica.

## 3. Investigación y verificación (cada mañana)
Para cada noticia candidata: (1) hecho principal, (2) fecha del hecho, (3) **dos fuentes independientes** (una primaria cuando exista: comunicados oficiales, NASA, ESA, organismos científicos, empresas, INEGI, Banxico, DOF), (4) relevancia para México y Latinoamérica, (5) por qué le importa a la audiencia, (6) URLs en `sources`, (7) si da para una imagen atractiva.
Puntaje para elegir (100): relevancia 25 · curiosidad 20 · utilidad 15 · que se comparta 15 · actualidad 10 · originalidad 10 · potencial visual 5. **≥ 80 se produce.**
Si algo no se puede verificar, **no se publica**. Nada de citas, cifras, estudios o declaraciones inventadas.
**Retención (no se programa; aviso a Alberto):** acusaciones, información médica delicada, tragedias, política partidista, temas controversiales que pidan revisión, patrocinios y derechos dudosos.

## 4. Formatos (motor `engine/build_visual.py`, 1080×1350 JPG, $0)
A noticia de impacto · B infografía (2–4 cifras grandes) · C comparativa (2 columnas) · D historia sorprendente (escena a todo el cuadro) · E pregunta de interés · F reflexión Impulso Real · G noticia explicada (imagen + 2–4 datos).
- Alternar: dos horarios seguidos no repiten formato; cada formato al menos 2 veces por semana.
- Titular de 6–12 palabras con la palabra clave en `<em>` (naranja). Estructuras: «Lo que está cambiando en…», «El descubrimiento que sorprendió a…», «Así funciona el negocio detrás de…», «Lo que sabemos sobre…», «El dato que explica por qué…». Sin clickbait engañoso ni alarmismo.
- Identidad: negro #0B0F14, carbón #171C24, naranja #FF6B00, naranja secundario #FF9500, blanco, gris #CBD5E1; Montserrat ExtraBold/SemiBold/Regular (Inter, Oswald y Archivo Black no están instaladas; se agregan si Alberto las quiere). Logo discreto en el pie.
- Carnero con bufanda naranja: el formato F lo usa si existe `engine/assets/carnero.png` (falta exportarlo del motor 2D; mientras, F va con comillas).

## 5. Imagen principal: de dónde sale
1. **Ilustración original gratis (por defecto):** `"imagen": {"comic": {escena}, "t": 2.4}` dibuja una escena con los gráficos del motor de cómic (astronauta, luna, robot, banco, cerebro, cometa, etc.; lista en el docstring de `engine/build_comic.py`). Con presentador: `"x": 300`; sin él: se omite `x`. Se revisa con Read.
2. **Material propio, con licencia o de dominio público verificado:** `"imagen": {"archivo": "visual/img/<id>.jpg", "tipo": "foto", "credito": "NASA (dominio público)"}`. La tarea en la nube **no puede descargar** de NASA ni de Wikimedia (red bloqueada): solo si Alberto sube el archivo.
3. **Imagen generada con IA (fotografía cinematográfica):** solo con presupuesto autorizado por Alberto (hoy **0 imágenes/día**). Costo de referencia (22 dic 2026): vidIQ 12–28 créditos por imagen (saldo actual 12); Higgsfield plan gratis con 1 crédito. Siempre `"tipo": "ia"` → etiqueta visible «ILUSTRACIÓN GENERADA CON IA».
Nunca se descargan imágenes de otros medios. La etiqueta de procedencia la pone el motor; el crédito y la licencia quedan en el JSON.

## 6. Texto del post
Gancho de curiosidad en la primera línea · explicación breve · contexto o dato diferenciador · pregunta natural cuando aplique · «Fuentes: …» con medio y fecha · 2–5 hashtags del tema (nunca #fyp ni #parati). Español latinoamericano natural, sin frases genéricas de IA. Prohibido pedir likes, comentarios, etiquetas o compartir.

## 7. Publicación y control
- Archivos: `visual/<id>.json` (id `AAAA-MM-DD-ir-v-<hora>-<tema>`, p. ej. `2026-12-23-ir-v-0730-…`), JPG en `docs/tarjetas/<id>.jpg` (lo copia el motor).
- **Vía Windsor** (mientras Alberto no confirme la app de Meta «En vivo»): push del JPG → liga raw `https://raw.githubusercontent.com/albertogarciardguez-create/pagina-fb/main/docs/tarjetas/<id>.jpg` → `facebook_organic_create_photo_post` (cuenta 148464441688589, `caption` = post, `scheduled_publish_time` en UTC = Juárez + 7 h, mínimo 10 min a futuro).
- **Antes de programar**, `facebook_organic_list_scheduled_posts`: si ya hay una publicación con ese titular u hora, no se duplica. Después, se vuelve a listar para confirmar que quedó **una sola vez**. Un error se registra y se reintenta **una** vez como máximo, solo si la lista confirma que no quedó.
- Registro por pieza en `visual/estado/<id>.json`: `id`, `archivo`, `hora`, `via`, `post_id`, `programado`, `verificado` (fecha y hora), `fuentes`, `error` si lo hubo. Nunca se dice «publicado» sin el `post_id` que regresa Facebook.
- **Respaldo (Windsor sin acceso; su prueba termina cerca del 25 dic):** `cola/<id>.json` con `"pagina": "impulsoreal"`, `"motor": "visual"`, `"historia": "visual/<id>.json"`, `"hora"`, `"redes": ["facebook"]` → lo publica el publicador de GitHub (ojo: con la app de Meta en modo desarrollo su alcance fue de 0–4 personas). Se avisa en la primera línea del reporte.
- Credenciales: solo en GitHub Secrets y en las conexiones. Nunca en el repo, la hoja ni los mensajes.
- **Instagram:** la cuenta de IR no está conectada en Windsor y el publicador solo sube reels a Instagram. Para versiones de Instagram falta conectar Instagram de Impulso Real en Windsor (o agregar fotos de IG al publicador).

## 8. Medición y reportes
- **Reporte diario (21:40, tarea «IR · Reporte diario de noticias visuales»), `agentes/ir-control/visual-AAAA-MM-DD.md`:** programadas, publicadas (con `post_id`), errores, alcance total de la página, seguidores ganados, interacciones, mejor publicación, mejor categoría, estado de monetización (capturas de Drive «IR Panel profesional» o «sin acceso») y 3 acciones de mejora para mañana. Por imagen: alcance, vistas, reacciones, comentarios, compartidos, seguidores, tasa de interacción, hora, categoría, formato, origen de la imagen y costo.
- **Domingo:** tablero semanal **imágenes contra videos** (alcance, interacciones, seguidores, tiempo y costo de producción por pieza), con el mismo periodo y la misma vía de publicación.
- **Pruebas controladas (una variable por semana):** titular, composición, ilustración contra foto (cuando haya fotos), horario, categoría, largo del texto, carnero sí/no. Nunca se concluye con una sola pieza; lo que funciona se replica con historias y diseños nuevos.
- **Benchmark (domingo):** Pictoline, Visual Capitalist, IFLScience, Xataka México, Genial.guru, National Geographic, DW Español, BBC News Mundo, WIRED, Entrepreneur: temas, titulares, formatos visuales y publicaciones destacadas. Solo principios; está prohibido copiar textos, ilustraciones, fotos o diseños.
- **Monetización:** se revisa el Panel profesional (capturas en Drive) — acceso al programa, infracciones, originalidad, restricciones, visualizaciones calificadas e ingresos. Nunca se inventan ingresos ni se promete fecha.
- Prohibido: seguidores o interacciones artificiales, spam, pedir reacciones.
