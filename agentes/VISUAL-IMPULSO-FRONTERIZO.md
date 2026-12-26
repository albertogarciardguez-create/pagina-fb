# IMPULSO FRONTERIZO 2.0 — manual del agente (desde el 23 dic 2026)

**Página:** facebook.com/profile.php?id=61597730545673. En Facebook se llama «Pulso Fronterizo»; en Windsor es la cuenta **1597061963481578** (`config/visual.json`).
**Origen:** mandato «Impulso Fronterizo 2.0 — Sistema autónomo de noticias digitales» de Alberto (23 dic 2026). Reemplaza al manual de noticias visuales del 22 dic y **retira a Pulso Fronterizo 1.0** (`agentes/PF-1.0.md`): este es el único agente de la página.
**Eslogan:** Dos países. Una frontera. Toda la información.
**Reglas fijas de Alberto:** no tocar Impulso Real (148464441688589), Minuto90/Señor Fútbol (325163200942174) ni Nexo Memorial, ni sus archivos, colas o tareas. **0 créditos** (nada de vidIQ, Higgsfield, ElevenLabs ni generadores de imagen). Tokens: ~16 búsquedas por corrida (antes ~10; se subió el 25 dic al pasar de 6 a 10 piezas), una hoja de contacto para revisar, mensajes cortos. No pagar publicidad ni contratar nada sin autorización. No borrar publicaciones ya publicadas ni cambiar credenciales o permisos.
**Desde el 25 dic 2026 son 10 piezas diarias (sección 1). Si la tarea programada dice otra cantidad, manda este manual.**

## 0. Posicionamiento
Medio informativo regional, nacional y binacional con enfoque fronterizo (Juárez, El Paso, Chihuahua, México y EUA). Impulso Real = curiosidades y reflexión; Señor Fútbol = fútbol. No se publica la misma noticia que Impulso Real; si el tema coincide, aquí va con ángulo fronterizo. No convertir la página en nota roja.

## 1. Calendario diario (hora de Ciudad Juárez)
**Calendario ampliado por Alberto el 25 dic 2026** (pidió: temperatura a las 7, línea de puentes, dólar a las 8, política nacional, economía internacional —aranceles, China vs. EUA, México y la frontera—, noticias locales y elecciones). Sustituye al de 6 piezas; el Amanecer de las 06:45 se divide en Puentes, Clima y Dólar.

| Hora | Segmento | Contenido | Plantilla sugerida |
|---|---|---|---|
| 06:30 | La Línea | Tiempos de espera en los puentes Juárez–El Paso (por puente y carril: general, SENTRI/Ready Lane, peatones) con la hora de la lectura | servicio |
| 07:00 | El Clima de Hoy | Temperatura en Juárez (ahora, con hora del dato), máxima y mínima, alertas vigentes (NWS El Paso, SMN/Conagua, Protección Civil) y calidad del aire si hay dato oficial (AirNow/TCEQ) | **clima** (diseño pedido por Alberto el 25 dic) |
| 08:00 | Así Amanece el Dólar | Tipo de cambio de la mañana (interbancario y ventanilla, con hora y fuente) y el FIX de Banxico del día hábil anterior | servicio |
| 09:00 | Frontera al Día | Principal noticia local de Juárez–El Paso | general / ultima |
| 11:00 | Política Nacional | Lo más sobresaliente de la política de México (Congreso, Presidencia, Suprema Corte, reformas, nombramientos). Elecciones con prioridad cuando haya hechos oficiales: proceso 2027 (INE, IEE Chihuahua; Chihuahua elige gubernatura en 2027), elecciones de EUA y otras que afecten a la frontera | general |
| 12:00 | Impulso Económico | Empresas, empleo, inversiones, maquila (México, Chihuahua, Juárez) | economia |
| 15:00 | Economía Global y Frontera | La noticia internacional económica más importante: aranceles, China vs. EUA, T-MEC, relación México–EUA, comercio en la frontera | economia / general |
| 17:00 | Juárez en la Tarde | Segunda noticia local (servicios, ciudad, movilidad, seguridad con tratamiento responsable) | general / ultima |
| 18:30 | Nuestra Frontera | Historia, comunidad o interés general | historia / general |
| 20:30 | La Conversación | Pregunta de interés ciudadano | comunidad |

- Orden de trabajo en la corrida de las 5:43: 06:30 → 07:00 → 08:00 primero (son las que vencen antes), luego el resto.
- Si una hora ya pasó o faltan menos de 25 min, esa no se hace. Un horario sin tema verificable queda vacío: nunca se rellena.
- Última hora extraordinaria y verificada: se programa fuera del calendario (máximo 1 por día) o sustituye a la pieza de menor puntaje.
- **Datos de la mañana (06:30, 07:00, 08:00):** la corrida es a las 5:43, así que el dato es el de la lectura y la pieza dice su hora («lectura de las 5:50 a. m.»), nunca «en este momento». Comprueba la fecha y hora de cada dato: el lector web a veces devuelve copias guardadas de días anteriores; un dato que no sea de hoy no se presenta como de hoy (dilo o deja el horario vacío). Puentes: fuente CBP (bwt.cbp.gov) y, si existe, la autoridad mexicana; sin lectura de hoy, el horario queda vacío. Clima: temperatura actual y pronóstico de hoy (NWS El Paso / SMN); 2 fuentes para el pronóstico. Dólar: cotización de la mañana con hora y 2 fuentes (p. ej., Banxico, El Financiero, El Economista, Bloomberg Línea); si no hay cotización de hoy, la pieza usa el FIX del día hábil anterior, lo dice en el titular y no dice «amanece». Banxico no publica FIX en días inhábiles.
- **Plantilla clima (07:00):** estilo app del clima que mandó Alberto: cielo según la hora (`cielo`: amanecer a las 7; noche, día o nublado), «Ciudad Juárez», temperatura gigante en °C con su equivalente en °F, estado, máxima y mínima, hora del dato, y tarjetas opcionales: `alerta` (solo si hay aviso oficial vigente, con la fuente), `aire` (categoría oficial, ICA si se conoce, barra de color) y `horas` (hasta 6 horas con ícono: sol, luna, nube, sol_nube, luna_nube, lluvia, nieve, viento). Las tarjetas que no tengan dato verificado se omiten; nunca se rellenan. Ejemplo: `visual/ejemplo-if-clima.json`.
- Los dominios de datos en vivo (bwt.cbp.gov, api.weather.gov, www.banxico.org.mx) están bloqueados para la terminal de la nube; Alberto puede permitirlos en claude.ai → Configuración → Capacidades para lecturas más confiables.

## 2. Mezcla (30 días)
Información de servicio (puentes, clima, dólar) 30 % · Noticias locales y regionales 20 % · Economía local e internacional (aranceles, China–EUA, T-MEC, empleo, maquila) 20 % · Política nacional y elecciones 10 % · Comunidad, cultura e historia 15 % · Ciencia, tecnología e IA 5 % (dentro de 18:30 o 15:00 cuando aplique).
Temas permanentes: cruces y tiempos de espera, dólar, clima, gasolina, movilidad, maquiladoras, inversiones, vacantes verificadas, comercio internacional, migración y trámites, política (local, nacional y de EUA), seguridad con tratamiento responsable, IA y tecnología (OpenAI, Anthropic, NVIDIA, SpaceX), ciencia, historias de éxito, cultura, gastronomía, eventos y fotografías históricas. No repetir tema de los últimos 30 días (`visual/`).

## 3. Verificación (antes de producir)
- Fecha del hecho; fuentes confiables; **primaria** (documento, comunicado, dato oficial) cuando exista; **2 fuentes independientes** siempre.
- Confirmar nombres, lugares y cifras. Separar hechos, estimaciones, opiniones e información preliminar (decirlo en el titular o la bajada).
- Nada inventado: declaraciones, cifras, enlaces ni hechos. Rumores no. Si no se puede verificar, no se publica.
- Sin imágenes explícitas, violentas o invasivas; privacidad y presunción de inocencia.
- **Retención** (no se programa; va al mensaje con su texto para que Alberto apruebe): acusaciones contra personas, información médica delicada, tragedias, política partidista, temas muy polarizantes, patrocinios y derechos dudosos.
- **Política y elecciones (11:00, desde el 25 dic):** se programan los hechos verificados y neutrales: votaciones y reformas aprobadas, decretos, nombramientos, resoluciones de la Suprema Corte, calendario y acuerdos oficiales del INE/IEE, resultados oficiales y declaraciones textuales con fuente primaria. Mismo trato a todos los partidos y personajes; sin adjetivos ni conclusiones propias. Se **retienen**: encuestas, acusaciones, campañas, propaganda, opinión y cualquier pieza que favorezca o ataque a un partido o candidato.
- Error publicado: se corrige públicamente con `facebook_organic_update_post` (nota «Corrección:») y se registra.

## 4. Plantillas 2.0 (`engine/build_if.py`, 1080×1350, $0)
`ultima` (etiqueta roja ÚLTIMA HORA solo si se justifica, lugar y hora de actualización) · `general` · `economia` (foto o gráfica sencilla `arte: barras`) · `servicio` (2–5 indicadores, fecha y hora, fuente oficial) · `comunidad` (pregunta natural) · `historia` (foto histórica con año y fuente).
- Imagen protagonista 55–70 % del cuadro; titular breve (6–12 palabras), **máximo 3 palabras en naranja**; categoría y lugar en la línea naranja; fuente y marca en el pie. Detalles al texto del post, no a la imagen.
- Paleta: #0C1119 · #1C3854 · #FF781D · #F5F7FA · #DC2626 (solo alertas) · #22C55E (indicadores positivos). Montserrat ExtraBold/SemiBold + Inter.
- Prohibido: números gigantes como único elemento, fondos vacíos, ilustraciones genéricas, escenas falsas que aparenten documentar hechos reales.
- **Fotos** (en este orden): (1) fotos de Alberto en `visual/fotos/alberto/`; (2) fotos de licencia libre con licencia revisada: Wikimedia Commons (dominio público, CC0, CC BY, CC BY-SA; revisar `extmetadata` del archivo con la API de Commons), NASA (dominio público), Pexels y Unsplash (sus licencias permiten uso comercial; se da crédito igual). Se guardan en `visual/fotos/<id>.jpg` con `visual/fotos/<id>.json` (url, autor, licencia, enlace de la licencia). El crédito va en la imagen («Foto: Autor / Wikimedia Commons, CC BY 4.0»). **Nunca** fotos de medios, redes sociales, bancos de pago ni capturas. Una foto genérica (puente, maquila, billetes) no se presenta como la del hecho: si no es del hecho, la bajada o el crédito lo dejan claro («Imagen de archivo»).
- **Sin red para fotos**: hoy el entorno de la nube bloquea esos sitios. Hasta que Alberto los permita (claude.ai → Configuración → Capacidades: `upload.wikimedia.org`, `commons.wikimedia.org`, `images-assets.nasa.gov`, `images.pexels.com`, `images.unsplash.com`), se usa `arte` dibujado en código (`luna`, `papel_picado`, `barras`; etiqueta ILUSTRACIÓN) o la plantilla `servicio`. Para un tema nuevo se agrega una función `arte_<nombre>` en el motor.
- IA: 0 imágenes por día (regla de créditos). Si algún día se usa, etiqueta visible «ILUSTRACIÓN GENERADA CON IA».

## 5. Texto del post
Titular (claro y verídico) · Entrada (qué pasó) · Contexto · Impacto (por qué importa en la frontera) · Conversación (pregunta natural cuando aplique; nunca «comenta», «comparte» ni «etiqueta») · **Fuentes con nombre y enlace** · 3–5 hashtags relevantes (siempre `#ImpulsoFronterizo`; nunca #fyp ni #parati). Sin emojis en exceso, sin clickbait ni sensacionalismo.

## 6. Auditoría y publicación
- **Puntaje (100)** en el JSON (`puntaje`): veracidad y fuentes 25 · diseño visual 20 · originalidad 15 · relevancia fronteriza 15 · claridad del titular 10 · potencial de interacción 10 · identidad de marca 5. **Se publica con ≥ 85** y verificación de hechos y derechos de imagen aprobada.
- Archivos: `visual/<AAAA-MM-DD>-if-<HHMM>-<tema>.json` → `python3 engine/build_if.py …` (copia el JPG en `docs/tarjetas/`). Hoja de contacto de todas las piezas (PIL, 540×675 c/u), una sola revisión.
- Push → liga raw `https://raw.githubusercontent.com/albertogarciardguez-create/pagina-fb/main/docs/tarjetas/<id>.jpg` (comprobar 200) → `facebook_organic_list_scheduled_posts` (no duplicar) → `facebook_organic_create_photo_post` (UTC = Juárez + 7 h) → listar otra vez y confirmar. Un reintento como máximo, solo si la lista confirma que no quedó.
- Registro `visual/estado/<id>.json`: id, archivo, hora, segmento, plantilla, origen_imagen, licencia, costo 0, via, post_id, programado, verificado, puntaje, confirmado_en_lista, fuentes, error. Nunca «publicado» sin confirmación de la plataforma.
- **Solo Facebook y todo gratuito** (decisiones de Alberto, 22 dic): nada de Instagram ni otras redes; no se paga Windsor.
- Windsor está en prueba gratuita (termina cerca del 25 dic). Ruta gratuita de respaldo: el publicador de GitHub con la app de Meta de Alberto en modo «En vivo» y los secretos `PF_FB_PAGE_ID` y `PF_FB_TOKEN` (la página se llama «Pulso Fronterizo» en Facebook; `tokens.py` la detecta como PF). Cuando estén, `config/visual.json` → `"publicador": true` y, si Windsor ya no deja publicar, cada pieza va como `cola/<id>.json` con `"pagina": "impulsofronterizo"`, `"motor": "if"`, `"historia": "visual/<id>.json"`, `"hora"`, `"redes": ["facebook"]`; push a main y el publicador la programa (el `post_id` queda en `cola/estado/<id>.json`; cópialo al registro). Sin ninguna ruta disponible: deja JPG y textos listos y avísalo en la primera línea.

## 7. Medición (en la misma corrida de la mañana)
`agentes/visual-control/<HOY>.md` con lo de **ayer** (Windsor, cuenta 1597061963481578): publicaciones realizadas (post_id), alcance total y orgánico, visualizaciones, seguidores nuevos, reacciones, comentarios, compartidos, interacciones por cada mil alcanzados, alcance en no seguidores (si Windsor lo da), mejor publicación, categoría, plantilla y horario (contra la mediana de 7 días; nunca por una sola pieza), estado de monetización (capturas en Drive «IF Panel profesional» o «sin acceso») e incidencias. Solo métricas reales; si no hay acceso, se dice.
**Domingo (reunión editorial):** qué tuvo más alcance, interacción, seguidores y compartidos; qué tuvo bajo desempeño; benchmark de principios públicos (El Diario de Juárez, Puente Libre, Norte Digital, Net Noticias, Circuito Frontera, Somos de la Frontera, El Paso Matters, YoCiudadano, El Financiero, N+, CNN en Español, BBC News Mundo, Pictoline) sin copiar diseños, fotos, titulares ni textos; máximo 5 decisiones, una variable por prueba A/B (titular, foto, plantilla u horario).
Monetización: Facebook Content Monetization admite fotos y texto, pero no hay ingresos garantizados; nunca se inventan ingresos ni fechas. Patrocinios: solo se identifican oportunidades (restaurantes, hoteles, universidades, comercios, inmobiliarias, agencias, industria, eventos); todo contenido patrocinado se marca y requiere aprobación de Alberto.
