# Impulso Real — auditoría inicial y línea base (13 dic 2026)

**Fuentes:**
- Windsor.ai `facebook_organic`, cuenta «Impulso Real» 148464441688589, del 15 nov al 12 dic. La prueba gratis solo da 30 días, así que **no hay dato de 90 días**.
- Windsor.ai `tiktok_organic`, últimos 28 días.
- `cola/metricas/publicaciones.json` y `seguidores.json` (API de Meta, medidos el 13 dic).

## 1. Facebook: la página casi no se distribuye

| Periodo | Personas alcanzadas/día (mediana) | Vistas de video | Interacciones | Seguidores |
|---|---|---|---|---|
| 15–16 nov | ~240 | 108 | 6 | 28 |
| **17–19 nov (pico)** | **1,728 · 2,699 · 1,216** | 2,128 | 77 | **28 → 40 (+12)** |
| 20 nov–12 dic | **~9** (días sueltos de ~200: 28–29 nov, 1, 4 y 12 dic) | 389 | 14 | 40 → 46 |
| **6–11 dic (línea base)** | **~4–6** | 15 | 0 | 46 (0 nuevos) |

- La página tiene **46 seguidores**. Sus reels sacan una mediana de **1 reproducción** (75 piezas del 19 nov al 12 dic, 103 reproducciones en total, máximo 5) y **0 seguidores atribuidos**. En 7 días: 14 piezas, 19 reproducciones, 0 reacciones, 0 comentarios, 0 compartidos.
- El pico del 17 al 19 de noviembre es anterior a la medición por pieza (empieza el 19 nov). Hay que averiguar qué se publicó esos días: puede ser el único caso documentado de distribución orgánica real. Los días sueltos de ~200 personas no coinciden con ninguna pieza medida que destaque: pueden ser publicaciones compartidas o algo hecho a mano (pregunta para Alberto).
- Lectura honesta: con 1 reproducción por pieza no se puede comparar un formato contra otro. El problema no es el tema ni el diseño, es que **Facebook no está mostrando la página**. Antes de subir a 6 piezas diarias hay que revisar el **Estado de la cuenta** en el Panel profesional: restricciones, contenido no original o recomendaciones desactivadas. Sin acceso desde aquí (ver la sección 4).

### Por formato (Facebook, mediana de reproducciones; muestra mínima)
Historia detrás 3 (7 piezas) · Reflexión 2.5 (8) · Fe que consuela 2 (4) · Historia 1.5 (8) · Historia estrella papel 1 (10) · Noticia del día 1 (15) · Post foto 0.5 (10) · Historia 2D 0.5 (4) · Historia estrella 2D 0.5 (4).
Las mejores fueron «1 % mejor cada día» (5 repr., 13 s vistos), «El pago mínimo de la tarjeta» (4) y «La historia detrás de Jingle Bells» (4, 7.6 s). Hora con mejor puntaje: 09:00 (3 piezas); peores: 20:00 y 15:00.

## 2. TikTok: la única red donde IR crece

- Últimos 28 días: **76 videos, 31,946 vistas, mediana de 425 por video, 28 seguidores nuevos y 7.3 s vistos de promedio** (retención baja: el gancho sigue siendo el problema).
- Última semana (6–12 dic): 19 videos, 8,235 vistas, mediana de 415, 1 seguidor.
- Los mejores: la carta de una niña a Santa (927), la historia real de Santa Claus (890), «Interestelar en 2 minutos» (849), «No todo se pierde de golpe» (785, **6 seguidores**), el emperador y Diógenes (780), la canción navideña que nació… (755) y «No puedes cambiar a quien no ve el problema» (748, **6 seguidores y 7 compartidos, 14 s vistos**).
- Patrones que se repiten: la historia detrás de algo conocido (Navidad, canciones), la psicología cotidiana y las historias reales con giro. Encajan en «Historias que Dejan Huella», «Psicología Cotidiana» y «Un Dato que No Sabías». **Dinero y negocios en TikTok no tiene muestra todavía:** la prueba del 14 al 20 dic lo va a medir.
- Instagram y YouTube nunca han publicado (faltan secretos): no hay datos.

## 3. Operación actual (qué funciona y qué sobra)

| Elemento | Estado | Decisión |
|---|---|---|
| Tarea «Agente Impulso Real» (5:21 am diario) | funciona; solo producía filas autorizadas | se actualiza su texto a IR 2.0 (respaldo en `agentes/respaldos/`) |
| Planeador semanal | no está en la lista de tareas (no planeó la semana del 14 dic) | no se recrea; IR 2.0 elige sus temas |
| Radar de contenido (viernes) | activo; usa vidIQ (≤10 créditos) | se queda; sus ideas sirven como insumo |
| Publicador (GitHub Actions) | funciona en Facebook; IG, YT y TikTok «faltan secretos» | sin cambios; Alberto sube TikTok a mano |
| Plantilla 2D «personas» | funciona; 13 dic: bosque, trinchera, rayo, gorra y sombrero; **carnero como personaje** | base de todos los reels |
| `build_post.py` (imagen 1080×1350, marca IR) | funciona | base de las 3 imágenes diarias |
| ElevenLabs (Edgardo) | **la llave no está en GitHub**: la estrella sale con Jorge | Alberto: cargar `ELEVENLABS_API_KEY` o aceptar Jorge |
| Gemini, papel, infografía, sombra, cine, iso | retirados del diario | sin gasto |
| Costos visibles | voz edge, plantillas, GitHub Actions: $0. Claude: no se ve desde aquí. ElevenLabs Starter: 0 usos este mes por la falta de llave | – |

**Desperdicio identificado:**
1. Los 2 reels diarios en Facebook (y antes 6 piezas) llegaron a casi nadie. Más volumen no arregla la distribución si hay una restricción en la cuenta.
2. Las piezas que suben a TikTok (Alberto, a mano) no están en el repositorio con la misma métrica, así que no se pueden cruzar con Facebook pieza por pieza.

## 4. Lo que no se pudo ver (falta un permiso o un dato)

| Dato | Qué hace falta |
|---|---|
| Panel profesional: nivel, objetivos, Estado de la cuenta, monetización | capturas en Drive «IR Panel profesional», o «Requerir esta computadora» + Claude in Chrome |
| Datos de más de 30 días | plan de pago de Windsor (la prueba vence ~25 dic) |
| Windsor dentro de la tarea IR | agregar el conector Windsor.ai a la tarea «Agente Impulso Real» (desde claude.ai, en la configuración de la tarea) |
| Comentarios de Facebook (sección 19) | permiso `pages_read_user_content` en el token del publicador y una función nueva en `engine/` |
| Costo mensual de Claude y ElevenLabs | Alberto |
| Las secciones 25+ del mandato | el texto llegó cortado en la 24 |

## 5. Metas de la semana 14–20 dic (contra esta base)

Por la base tan baja, los porcentajes del mandato se miden en números absolutos:
- **Alcance:** mediana diaria de ≥ 10 personas (+20 % sobre ~8).
- **Vistas de video:** ≥ 20 por semana en Facebook (+25 % sobre 15).
- **Seguidores:** ≥ 2 nuevos en la semana.
- **Comentarios y compartidos:** ≥ 1 de cada uno.
- **TikTok:** mediana ≥ 425 vistas y ≥ 10 seguidores.
- **Cumplimiento:** ≥ 95 % de las piezas programadas publicadas.
