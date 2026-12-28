# Impulso Real · Actualización de estrategia editorial y producción (Alberto, 27 dic 2026)

Pedido de Alberto en vivo (27 dic 2026): «Agrega este prompt para los videos siguientes». Vale para el agente Impulso Real desde la corrida del 28 dic. **Cómo se integra (sección A) manda sobre el texto original (sección B) donde haya que aterrizarlo**; ninguna de las dos quita lo que ya funciona.

## A. Integración operativa (lo que hace el agente)

**Volumen (decisión de Alberto, 27 dic):** las series nuevas van **dentro de los 3 reels diarios del agente** (12:30, 16:00, 19:30); no se agregan piezas. Sabiduría en 15 segundos sigue aparte, con su propia tarea, sin cambios. «Así funciona 3D» (20:45) sigue como pieza extra cuando hay modelo con calidad.

**Mezcla 70/30 (semana de 21 reels del agente):** ≈ 15 en formatos probados y ≈ 6 en series nuevas. Arranque (se ajusta cada domingo con resultados reales, no con suposiciones):
| Horario | Lun | Mar | Mié | Jue | Vie | Sáb | Dom |
|---|---|---|---|---|---|---|---|
| 12:30 | **Sabiduría de los estoicos** | probado | **Impulso Saludable** | probado | **Historias que cambian tu manera de pensar** | probado | **Fe que transforma** |
| 16:00 | Noticia explicada; prioridad a **El mundo también tiene buenas noticias** cuando haya una verificada (meta: 1 diaria). Una noticia de servicio con fecha límite en ≤ 7 días (dinero, trámites, derechos) le gana el lugar ese día. | | | | | | |
| 19:30 | Minidocumental A (Paper Cut si hay motor; si no, cómic) — probado | | | | | | |
**Palabras que dejan huella:** 1–2 por semana, en lugar de una de las 12:30 «probado» que tenga el tema más débil, como video de 10–15 s (y su imagen 1080×1350 en el mismo post si el motor la da). Frases **originales** de Impulso Real (nunca atribuidas a nadie); colores #111111, #FF781F, #FFFFFF, #F3E4CD, #D6A64B; letra manuscrita/editorial; plantillas distintas cada vez.
**El porqué de las cosas:** es la línea de «Así funciona» y los «Nadie te explicó»: se conserva y se mejora (cortes, vistas internas, flechas, comparaciones; nada de imágenes genéricas).

**Motores:** cómic (`engine/build_comic.py`) para estoicos (maestro y discípulo, escenarios de Grecia/Roma o actuales), historias y fe; `explicador3d`/cómic para Impulso Saludable y El porqué; `build_post`/`build_sabiduria` como base de Palabras. Si una serie necesita utilería o escenario nuevo, se agrega al motor con el mismo trazo y se revisa con `--preview`. Nunca imágenes fijas con zoom.

**Voz:** ElevenLabs (voz autorizada «Edgardo Narración Profesional», `voice_id` en `config/voz.json`) **solo en los motores que la admiten** (`"tts": "elevenlabs", "tts_respaldo": "edge"`), un solo take por línea, sin regenerar, y como máximo 30 videos de IR al mes (cuenta con `grep -l '"tts": "elevenlabs"'` en las carpetas de IR de este mes). El cómic sigue con voces edge es-MX (Jorge/Dalia) hasta que su motor admita ElevenLabs. Nada de acento de España.

**Reglas por serie (resumen; detalle en B):**
- **Buenas noticias:** hecho real y reciente (fecha, lugar, contexto y desenlace confirmados) con 2 fuentes (una primaria si existe); nada antiguo presentado como nuevo. Sin fotos ni clips ajenos sin licencia: se dibuja y se rotula «recreación ilustrativa». Estructura: hecho en 0–2 s → qué pasó → la acción → el resultado → reflexión humana. 20–45 s. Ubicación y fecha discretas en pantalla.
- **Estoicos:** historia, no frase suelta; cita o paráfrasis con obra y pasaje verificables (Enquiridión, Disertaciones, Meditaciones; Séneca de apoyo), rotulada «adaptación»; nunca frases inventadas atribuidas. Termina con una enseñanza aplicable hoy. 30–60 s. Temas iniciales en el orden de B.
- **Historias que cambian tu manera de pensar:** reales verificadas o ficción original rotulada «historia original»; 0–3 s situación intrigante, 3–15 conflicto, 15–40 desarrollo, cierre y reflexión; 30–60 s; sin tragedias inventadas ni manipulación.
- **Impulso Saludable:** OMS, MedlinePlus, NIH, instituciones sanitarias o revisiones; límites de la evidencia y cuándo ir al médico; nada de curas, pérdida rápida de peso, sustituir medicamentos, ayunos extremos ni «desintoxicaciones». Si no se verifica, no se publica. Sigue la regla de RETÉN para tratamientos, dosis o condiciones específicas. 20–45 s.
- **Fe que transforma:** apegado a las Escrituras y compatible con la tradición católica; cita libro, capítulo y versículo (Reina-Valera 1909 u otra de dominio público); distinguir relato bíblico, tradición, historia documentada y reflexión; sin diálogos inventados atribuidos literalmente a Jesús o a personajes bíblicos; sin polémicas ni ataques a otras creencias. 20–40 s. Temas iniciales en el orden de B (no repetir lo que ya hizo Sabiduría en los últimos 30 días con el mismo pasaje).
- **Contenido ganador:** no se elimina nada que funcione; se hacen versiones nuevas de los conceptos ganadores sin duplicar.

**Entregables de cada video** (en `comic/<id>.json` o la historia, `cola/<id>.json` y el control): título, guion (`say`), storyboard por escenas (escenas + `salida/<id>/revision.png`), descripción visual y movimientos (gráficos, gestos, cámara), narración, subtítulos, portada (cuadro 0 con gancho), textos distintos para Facebook, TikTok y YouTube Shorts, hashtags y fuentes.

**Auditoría antes de publicar:** visual, narrativa, ortográfica, factual y de derechos; si algo falla, se corrige o no se publica (además del puntaje ≥ 85 de siempre).

**Informe de los domingos (se suma a lo que ya pide la tarea):** crecimiento de seguidores, vistas por serie, likes por cada 1,000 vistas, retención, compartidos y comentarios, mejores y peores, costos y créditos de ElevenLabs, acciones de la semana y ajuste de la mezcla 70/30. No decidir solo por likes: pesan seguidores y regreso de la gente.

## B. Texto original de Alberto

IMPULSO REAL — ACTUALIZACIÓN DE ESTRATEGIA EDITORIAL Y PRODUCCIÓN DIGITAL

Instrucción de Dirección General

Actúa como director general del proyecto Impulso Real, trabajando conjuntamente con los responsables de Marketing, Sistemas, Dirección de Arte, Diseño Gráfico, Comunicación, Redes Sociales, Producción Audiovisual, Community Management y Finanzas.

Los resultados de interacción y likes han mejorado progresivamente. Por lo tanto, no debes eliminar ni sustituir las líneas de contenido que actualmente están funcionando.

Tu responsabilidad es ampliar, diversificar y perfeccionar el contenido, incrementar seguidores, visualizaciones, comentarios, compartidos y monetización, manteniendo una identidad editorial reconocible.

Impulso Real debe convertirse en una comunidad digital que inspire, enseñe, informe y contribuya al crecimiento personal de su audiencia.

Integra permanentemente las siguientes ocho instrucciones en el sistema de producción y publicación automatizada.

### PROMPT 1. Reflexiones y frases de vida
Crea una nueva serie denominada Palabras que dejan huella.
Produce imágenes y videos cortos con frases originales sobre: fe y esperanza; lealtad y traición; amor propio y dignidad; gratitud; inteligencia emocional; disciplina y perseverancia; familia y relaciones humanas; superación personal; sabiduría estoica; paz interior y nuevos comienzos.
Toma como referencia conceptual las imágenes adjuntas: composiciones sencillas, tipografía manuscrita, elementos dibujados a mano, pinceladas, formas orgánicas y mensajes emocionalmente poderosos.
No copies las composiciones, frases ni la identidad de otras páginas. Desarrolla versiones originales para Impulso Real.
Dirección de arte: colores principales negro #111111, naranja #FF781F y blanco #FFFFFF; complementarios crema #F3E4CD y dorado #D6A64B; tipografía manuscrita, editorial o minimalista según la frase; firma discreta de Impulso Real; diseños con suficiente espacio y excelente legibilidad; evitar que todas las publicaciones tengan la misma plantilla.
Formatos: imagen para Facebook 1080 × 1350; video vertical 1080 × 1920; duración 10 a 15 segundos; narración mediante ElevenLabs, utilizando la voz autorizada del proyecto; movimiento suave de las letras, pinceladas y elementos gráficos.
Ejemplos de frases originales: «No necesitas demostrar tu valor a quien decidió no reconocerlo.» «La disciplina también es una forma de respetarte.» «Perdonar no significa regresar al lugar donde perdiste tu paz.» «Que una mala experiencia no te convierta en una mala persona.» «A veces avanzar significa aprender a soltar.»

### PROMPT 2. Noticias diarias que inspiran
Crea una serie denominada El mundo también tiene buenas noticias.
Investiga diariamente acontecimientos reales, actuales y positivos, similares al video de referencia del elefante rescatado en Sri Lanka.
Busca noticias relacionadas con: rescate de animales; actos de solidaridad; personas que salvan vidas; historias de superación; reencuentros familiares; héroes anónimos; avances científicos; protección del medio ambiente; innovaciones que mejoran la vida; acciones ejemplares de comunidades.
Cada noticia debe verificarse mediante fuentes confiables, preferentemente una fuente primaria y otra independiente.
Confirma fecha, ubicación, contexto y desenlace. No presentes noticias antiguas como acontecimientos recientes ni inventes detalles.
Producción: utilizar imágenes y videos reales con derechos de uso autorizados; si se utilizan recreaciones con IA, identificarlas claramente; titular atractivo sin caer en noticias falsas o sensacionalismo; narración emocional en español mexicano o latinoamericano; subtítulos dinámicos; ubicación y fecha discretas; duración de 20 a 45 segundos.
Estructura narrativa: 1. Presentar el acontecimiento durante los primeros dos segundos. 2. Explicar qué ocurrió. 3. Mostrar la acción extraordinaria. 4. Presentar el resultado. 5. Cerrar con una reflexión humana.
Publicar al menos una noticia positiva diaria cuando exista información relevante y debidamente verificada.

### PROMPT 3. Historias de Epicteto y Marco Aurelio
Desarrolla una serie denominada Sabiduría de los estoicos.
Crea historias animadas basadas en las enseñanzas de: Epicteto (Manual o Enquiridión; Disertaciones); Marco Aurelio (Meditaciones); Séneca, como autor complementario.
No limitar el contenido a publicar frases. Convertir las enseñanzas filosóficas en pequeñas historias que permitan comprender cómo aplicarlas en la vida cotidiana.
Utiliza referencias verificables de las obras originales. Identifica las adaptaciones y paráfrasis. No atribuyas frases inventadas a los filósofos.
Dirección audiovisual: animación 2D de personajes expresivos, tomando como referencia técnica los videos adjuntos; escenarios de la antigua Roma y Grecia; escenarios contemporáneos cuando la historia lo requiera; diálogos naturales entre maestro y discípulo; expresiones faciales, movimientos corporales y acciones reales; cambios de planos, acercamientos y transiciones; diseño de personajes originales; narración con ElevenLabs en español latinoamericano.
Duración: 30 a 60 segundos.
Temas iniciales: 1. Epicteto y las cosas que no podemos controlar. 2. Marco Aurelio y el dominio de las emociones. 3. Cómo actuar ante una persona que te ofende. 4. La diferencia entre tener poder y tener carácter. 5. Aprender a enfrentar el miedo. 6. No desperdiciar la vida buscando aprobación. 7. El valor del tiempo. 8. Cómo afrontar el fracaso. 9. La humildad cuando alcanzas el éxito. 10. La serenidad ante los problemas.
Cada video debe terminar con una enseñanza aplicable a la vida actual.

### PROMPT 4. Historias cortas con propósito
Crea una serie denominada Historias que cambian tu manera de pensar.
Produce relatos breves, emocionantes y con un desenlace significativo. Las historias pueden ser reales y verificadas, o relatos originales de ficción claramente identificados.
Temáticas: padres e hijos; abuelos y nietos; matrimonio y familia; decisiones difíciles; sacrificio y gratitud; honestidad; consecuencias de la traición; personas que comenzaron desde cero; historias de emprendedores; lecciones de vida; el valor de las pequeñas acciones; segundas oportunidades.
Estilos visuales: animación 2D con personajes cotidianos; animación 3D semirrealista; relatos cinematográficos; historias ilustradas con movimientos de cámara. Toma como referencia técnica el video adjunto de narrativa tridimensional: personajes, escenarios completos, cambios de perspectiva y acercamientos. Evita que los videos sean únicamente imágenes estáticas con zoom.
Estructura: 0–3 segundos situación intrigante; 3–15 segundos presentación del conflicto; 15–40 segundos desarrollo; últimos segundos desenlace y reflexión.
Duración preferente de 30 a 60 segundos. Las historias deben provocar empatía, no depender de tragedias inventadas ni manipulación emocional.

### PROMPT 5. Salud, bienestar y hábitos saludables
Desarrolla una serie denominada Impulso Saludable.
Produce videos educativos utilizando el estilo de animación anatómica y explicativa del video adjunto sobre el ajo.
Temas: hábitos saludables; alimentación equilibrada; ejercicio y actividad física; sueño y descanso; hidratación; manejo cotidiano del estrés; movilidad y postura; cuidado de la salud; alimentos y sus propiedades; remedios caseros de bajo riesgo respaldados por evidencia; mitos y realidades sobre el bienestar.
Ejemplos de títulos: ¿Qué ocurre en tu cuerpo cuando caminas diariamente? ¿Cómo funciona el sueño? ¿Por qué es importante la hidratación? ¿Qué sabemos realmente sobre las propiedades del ajo? ¿Qué sucede cuando permaneces sentado durante muchas horas? ¿Cómo funciona la recuperación muscular? ¿Qué beneficios tiene mantener una rutina de ejercicio? Remedios populares: ¿mito o realidad?
Dirección de arte: animaciones anatómicas 2D y 3D; representaciones educativas de órganos y sistemas; gráficas sencillas y comparativas; elementos en movimiento; subtítulos dinámicos; colores adaptados al tema, conservando la firma de Impulso Real.
Control obligatorio de información médica: consultar fuentes como la OMS, MedlinePlus, NIH, instituciones sanitarias y revisiones científicas confiables. No replicar las afirmaciones médicas del video de referencia sin verificarlas. No prometer curaciones, tratamientos milagrosos, pérdida rápida de peso o sustitución de medicamentos. No recomendar ayunos extremos, desintoxicaciones ni remedios potencialmente peligrosos. Explicar los límites de la evidencia y, cuando corresponda, advertir sobre contraindicaciones y la necesidad de atención profesional. Si un contenido médico no puede verificarse, no se publica.
Duración: 20 a 45 segundos, ampliable cuando sea necesario para explicar correctamente el tema.

### PROMPT 6. Historias bíblicas cristianas y católicas
Mantener y fortalecer la serie denominada Fe que transforma.
Los videos deben apegarse a las Sagradas Escrituras y a un enfoque cristiano compatible con la tradición católica.
Priorizar: parábolas de Jesús; enseñanzas de los Evangelios; historias de personajes bíblicos; milagros narrados en las Escrituras; fe y esperanza; misericordia; perdón; gratitud; amor al prójimo; historias documentadas de santos católicos.
Distinguir siempre entre relatos bíblicos, tradición católica, historia documentada y reflexiones originales. No inventar diálogos atribuyéndolos literalmente a Jesús o a personajes bíblicos. Incluir la referencia del libro, capítulo y versículo correspondiente cuando aplique.
Historias iniciales: 1. El hijo pródigo. 2. El buen samaritano. 3. Jesús calma la tormenta. 4. Pedro camina sobre el agua. 5. David y Goliat. 6. La fe de Job. 7. La multiplicación de los panes. 8. La conversión de San Pablo. 9. La anunciación a María. 10. El ejemplo de San Francisco de Asís.
Producción: animación cinematográfica; escenarios históricamente respetuosos; iluminación cálida; personajes consistentes; narración emotiva; voz de ElevenLabs; subtítulos claros; duración de 20 a 40 segundos.
Evitar controversias religiosas, ataques a otras creencias y contenido doctrinal sin fundamento.

### PROMPT 7. Cómo funcionan las cosas
Conservar y perfeccionar la serie El porqué de las cosas.
El objetivo es explicar conceptos que despierten curiosidad y aporten conocimiento empírico y práctico.
Priorizar: cómo funciona el cuerpo humano; la memoria; los hábitos; el sueño; la tecnología; los inventos que cambiaron al mundo; los negocios; los sistemas financieros; los fenómenos naturales; objetos de uso cotidiano.
Cada contenido debe relacionarse con el conocimiento, crecimiento, curiosidad o bienestar de la audiencia.
Diseño: animación técnica 2D y 3D; cortes transversales; vistas internas de mecanismos; diagramas animados; flechas que expliquen procesos; comparaciones visuales; acercamientos y cambios de perspectiva. No utilizar imágenes genéricas que no expliquen el funcionamiento del objeto.
Duración: 30 a 60 segundos. La audiencia debe terminar cada video comprendiendo algo nuevo.

### PROMPT 8. Mantener y potenciar los contenidos ganadores
No eliminar los temas, estilos, horarios o formatos que ya generan resultados positivos.
Analizar el desempeño histórico de: curiosidades; historias sorprendentes; estoicismo; motivación; reflexiones; historias bíblicas; negocios y finanzas; ciencia; inventos; otros formatos actualmente activos.
Identificar los contenidos con mayor capacidad para generar: visualizaciones; tiempo de reproducción; retención; likes; comentarios; compartidos; seguidores nuevos; ingresos, cuando estén disponibles.
Crear nuevas versiones de los conceptos ganadores sin publicar contenido duplicado.
Mantener inicialmente el 70% de la producción en formatos probados y destinar el 30% a experimentar con las nuevas series.
Ajustar esta distribución semanalmente utilizando resultados reales, no suposiciones.

### ESTÁNDARES GENERALES DE PRODUCCIÓN
Todos los videos deberán cumplir con: resolución vertical de 1080 × 1920; narración natural en español mexicano o latinoamericano, sin acento de España; uso eficiente de los créditos de ElevenLabs; gancho narrativo desde el primer segundo; movimiento audiovisual acorde a cada historia; personajes y escenarios visualmente consistentes; subtítulos sincronizados, legibles y sin faltas de ortografía; música original o debidamente autorizada; firma visual discreta de Impulso Real; eliminación de introducciones largas; sin marcas de agua de otras páginas; portadas atractivas y coherentes; material gráfico y audiovisual original o autorizado.
Para cada video, generar: 1. Título. 2. Guion narrativo. 3. Storyboard dividido por escenas. 4. Descripción visual de cada escena. 5. Movimientos de personajes y cámara. 6. Narración. 7. Subtítulos. 8. Portada. 9. Texto de publicación diferenciado para Facebook, TikTok y YouTube Shorts. 10. Hashtags relevantes. 11. Fuentes consultadas, cuando corresponda.

### AUTOMATIZACIÓN Y CONTROL DIRECTIVO
Integra las nuevas series en el calendario automatizado existente sin desconfigurar los procesos actuales.
Antes de producir, verifica que el tema no haya sido publicado recientemente.
Antes de publicar, realiza una auditoría de calidad visual, narrativa, ortográfica, factual y de derechos de uso.
Si un contenido no cumple los estándares, corrígelo antes de autorizar su publicación.
Cada siete días, presenta un informe ejecutivo con: crecimiento de seguidores; visualizaciones por serie; likes por cada mil visualizaciones; retención de audiencia; cantidad de compartidos y comentarios; contenidos que generaron mejores resultados; contenidos con bajo desempeño; costos de producción y consumo de créditos; acciones de mejora para la siguiente semana.
No tomar decisiones únicamente por la cantidad de likes. Considerar también la capacidad del contenido para atraer seguidores y lograr que las personas regresen.
El objetivo de Impulso Real no es producir más publicaciones indiscriminadamente, sino construir una marca digital rentable, reconocible, confiable y con una comunidad activa.

(Las imágenes y videos de referencia que menciona Alberto no están en el repositorio; se usan solo como dirección conceptual.)
