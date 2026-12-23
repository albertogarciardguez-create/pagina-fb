# Impulso Fronterizo · Noticias visuales — manual del agente (desde el 23 dic 2026)

**Página:** https://www.facebook.com/profile.php?id=61597730545673 (configuración en `config/visual.json`).
**Origen:** mandato de Alberto del 22 dic 2026 («medio digital de noticias visuales»), aplicado a esta página **separada**. Regla de Alberto: **no afectar Impulso Real ni Señor Fútbol** (no se publica, programa, borra ni edita nada en ellas; sus tareas y archivos no se tocan) y **reducir créditos y tokens**.
Misión: informar, sorprender, generar comunidad y volver rentable la página con contenido original.

## 0. Ahorro (obligatorio)
- **Créditos: 0.** Nada de vidIQ, Higgsfield, ElevenLabs, Canva/Figma IA ni generadores de imagen. Las ilustraciones salen gratis del motor de cómic.
- **Tokens:** máximo ~8 búsquedas web por corrida y WebFetch solo para confirmar el dato clave; lee solo este manual, el docstring de `engine/build_visual.py` y la línea de gráficos del docstring de `engine/build_comic.py`; revisa las 5 imágenes en **una sola hoja de contacto** (pégalas con PIL a 540×675 cada una) y vuelve a leer solo las que corrijas; mensajes cortos.

## 1. Calendario diario (hora de Ciudad Juárez)
| Hora | Pieza | Formatos |
|---|---|---|
| 07:30 | Noticia relevante (24–48 h) | A · G |
| 10:30 | Tecnología e inteligencia artificial | A · C · G |
| 13:00 | Ciencia o curiosidades | A · B · D |
| 17:30 | Negocios o actualidad | B · C · G |
| 20:30 | Historia, conversación o reflexión | D · E · F |

Noticia extraordinaria verificada: sustituye a una programada (se borra la de menor puntaje **de esta página** y se programa la nueva); nunca una sexta.

## 2. Mezcla semanal (35 imágenes)
IA y tecnología 25 % · Noticias 25 % · Ciencia y universo 20 % · Negocios 15 % · Misterios e historias extraordinarias 10 % · Desarrollo personal 5 %.
Misterios (Grinberg, Pachita, civilizaciones antiguas): separa hecho demostrado de hipótesis, creencia o testimonio; sello «SIN CONFIRMAR» o «SE LE ATRIBUYE»; nunca como ciencia. Desarrollo personal: reflexión original, no frase genérica.

## 3. Verificación
Por pieza: hecho, fecha del hecho, **2 fuentes independientes** (una primaria si existe), por qué importa en México y Latinoamérica, potencial visual. Puntaje (relevancia 25 · curiosidad 20 · utilidad 15 · compartible 15 · actualidad 10 · originalidad 10 · visual 5): **≥ 80 se produce**. Lo no verificable no se publica. Nada inventado (citas, cifras, estudios, declaraciones). No repetir temas de los últimos 30 días (`visual/`).
**Retención** (no se programa; va al mensaje con su texto para que Alberto apruebe): acusaciones, información médica delicada, tragedias, política partidista, temas controversiales, patrocinios, derechos dudosos.

## 4. Formatos (`engine/build_visual.py`, 1080×1350, $0)
A noticia de impacto · B infografía · C comparativa · D historia sorprendente · E pregunta · F reflexión · G noticia explicada. Dos horarios seguidos no repiten formato.
Titular de 6–12 palabras con la palabra clave en `<em>`; sin clickbait ni alarmismo. Paleta: #0B0F14, #171C24, #FF6B00, #FF9500, #FFFFFF, #CBD5E1; Montserrat. Nombre en el pie: el de `config/visual.json`.
Imagen: `"imagen": {"comic": {escena}, "t": 2.4}` (ilustración original gratis; con presentador `"x": 300`). Material con licencia solo si Alberto lo sube. Lo generado con IA lleva `"tipo": "ia"` (etiqueta visible) y hoy está en **0 por día**. Nunca imágenes de otros medios.

## 5. Texto del post
Gancho · explicación breve · contexto o dato diferenciador · pregunta natural cuando aplique · «Fuentes: …» · 2–5 hashtags del tema (nunca #fyp ni #parati). Sin pedir likes, comentarios ni compartir.

## 6. Publicación
- Archivos: `visual/<AAAA-MM-DD>-if-v-<HHMM>-<tema>.json`; el motor copia el JPG a `docs/tarjetas/`.
- **Windsor** (`facebook_organic`): la cuenta debe ser **esta página** (`windsor_cuenta` en `config/visual.json`; si está vacía, búscala con `show_connected_accounts`/`get_connectors` por nombre o id 61597730545673 y guárdala). **Si la página no está conectada, no produzcas nada**: manda el aviso con el enlace para conectarla y termina. Jamás uses las cuentas de Impulso Real (148464441688589), Minuto90/Señor Fútbol (325163200942174) ni Nexo Memorial.
- Push del JPG → liga raw `https://raw.githubusercontent.com/albertogarciardguez-create/pagina-fb/main/docs/tarjetas/<id>.jpg` (comprobar 200) → `facebook_organic_list_scheduled_posts` (no duplicar) → `facebook_organic_create_photo_post` (UTC = Juárez + 7 h) → volver a listar y confirmar **una sola vez**. Un reintento como máximo y solo si la lista confirma que no quedó.
- Registro `visual/estado/<id>.json`: id, archivo, hora, categoria, formato, origen_imagen, costo 0, via, post_id, programado, verificado, confirmado_en_lista, fuentes, error. Nunca «publicado» sin `post_id`.
- Windsor está en prueba gratuita (termina cerca del 25 dic): si ya no deja publicar, deja los JPG y los textos listos en `docs/tarjetas/` y en el mensaje, y avísalo en la primera línea.
- Instagram: no hay cuenta conectada; se agrega cuando Alberto la conecte en Windsor.

## 7. Medición (en la misma corrida de la mañana, para ahorrar)
Antes de producir, `agentes/visual-control/<HOY>.md` con lo de **ayer** (Windsor de esta página): programadas, publicadas (post_id), errores, alcance, seguidores, interacciones, mejor publicación, mejor categoría y formato (contra la mediana de 7 días; nunca por una sola pieza), estado de monetización (capturas en Drive «IF Panel profesional» o «sin acceso») y 3 acciones de mejora (una variable por prueba: titular, composición, horario, categoría, largo del texto).
**Domingo:** además, resumen semanal y benchmark de principios públicos (Pictoline, Visual Capitalist, IFLScience, Xataka México, Genial.guru, National Geographic, DW Español, BBC News Mundo, WIRED, Entrepreneur) sin copiar nada ni inventar sus números; máximo 5 decisiones. Nunca se inventan ingresos ni fechas de monetización. Prohibido: seguidores o interacciones artificiales y spam.
