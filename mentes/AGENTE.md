# Agente de «Mentes que cambiaron el mundo» (Impulso Real)

Pedido de Alberto (31 dic 2026): serie vertical de filósofos en Impulso Real, **martes, jueves y sábado a las 14:00
(Ciudad Juárez)**, en **Facebook, YouTube Shorts y TikTok**. Cada filósofo ocupa **3 episodios seguidos**
(1 vida · 2 su gran idea a fondo · 3 su idea en tu vida hoy). Calendario y estado: `mentes/calendario.json`.
Plantilla y esquema: `mentes/LEEME.md`. Episodio modelo: `mentes/episodios/01-nietzsche.json`.

La tarea programada corre **martes, jueves y sábado a las 13:57** y hace, en este orden:

## A. Publicar en TikTok el episodio de HOY (a las 14:00)
1. Busca en `calendario.json` el episodio con `fecha` = hoy. Si no existe o `estado` no es `programado`, avísale
   a Alberto (PushNotification) y sigue con B.
2. Comprueba con Windsor `facebook_organic_list_scheduled_posts` (cuenta 148464441688589) que el de hoy está
   programado (o ya salió). Si falta en Facebook, publícalo ya con `facebook_organic_create_video_post` sin hora.
3. Publica en TikTok (`tiktok_organic_create_video_post`, cuenta `_000WmMRA4A2ykOZJJ-sH6wjL7MzDUMfOo0V`) con
   `video_url` = `https://github.com/albertogarciardguez-create/pagina-fb/releases/download/cola/mentes-<id>.mp4`,
   `caption` = `tiktok` del episodio (o `descripcion` recortada a 2,200 caracteres), `is_ai_generated: true`.
   Una sola vez: si la llamada da error, no la repitas a ciegas; revisa y anótalo.
4. En `calendario.json`: `tiktok` = id o error, `estado` = `publicado`.

## B. Producir el SIGUIENTE episodio (el que toca en la próxima fecha del calendario)
1. Si ya tiene `estado` `programado`, no hagas nada más.
2. **Investigación** (WebSearch/WebFetch, máx. ~8 búsquedas): Stanford Encyclopedia of Philosophy, Internet
   Encyclopedia of Philosophy, Britannica y las obras originales (Perseus, Gutenberg, Wikisource). Cada fecha, hecho y
   cita con fuente en `fuentes`. Citas solo con obra y pasaje (`ref`) y texto original si es posible. Nunca frases
   populares sin respaldo (p. ej. «solo sé que no sé nada» no es literal de Sócrates: explícalo así si sale).
   Hechos vs. interpretaciones con `sello`; anécdotas dudosas, fuera o dichas como leyenda.
3. **Guion** en `mentes/episodios/<id>.json` (id del calendario). Mismo esquema y estructura de 6 actos que el modelo,
   `numero` = `n` del calendario, `portada`, `titulo`, `descripcion` (con fuentes y «Ilustraciones: recreación
   artística. Voz generada con IA.»), `hashtags`, `tiktok` (texto corto con 3–5 hashtags) y `rasgos` del retrato
   del filósofo. Parte 2 y 3: más escenas `manuscrito`, `idea` y `cierre` con una pregunta práctica; el kicker
   de la primera escena dice «PARTE 2 DE 3» o «PARTE 3 DE 3». Textos en pantalla en MAYÚSCULAS y cortos;
   números con letra en `say`.
4. `python3 preparar.py episodios/<id>.json` (duración **60–90 s**; ajusta el texto hasta que quepa) y
   `node render.mjs episodios/<id>.json --revision`; revisa con Read algunos cuadros de `salida/<id>/rev/`
   (nada encimado ni cortado). Máximo 2 vueltas. Si un tema pide otro escenario o figura, agrégalo en
   `src/escenas/` y documéntalo en `LEEME.md`.
5. `git pull --rebase`, commit y push del JSON: el workflow «Mentes que cambiaron el mundo (Remotion)» renderiza
   y deja `mentes-<id>.mp4` y `mentes-<id>-portada.jpg` en el release `cola` (~20 min). Espera con `sleep`
   siguiendo `gh api repos/albertogarciardguez-create/pagina-fb/actions/workflows/mentes.yml/runs?per_page=1`.
   Si falla, lee el log del job y corrige.
6. **Programa** para la fecha del episodio a las 14:00 de Juárez (en UTC: +7 h en invierno, +6 h desde el 14 mar):
   - Facebook: `facebook_organic_create_video_post` con `title` = `titulo`, `description` = `descripcion` + hashtags,
     `scheduled_publish_time`, `is_ai_generated: true`. Luego confirma con `list_scheduled_posts` que sale una vez.
   - YouTube Shorts: **NO lo subas por Windsor mientras Windsor siga en el plan gratis** (1 subida por semana para
     todo el equipo, y la usa el documental de los miércoles). En su lugar pon en el mensaje final el link del MP4
     y el título y la descripción listos para copiar, para que Alberto lo suba a mano. Si Alberto mejora el plan de
     Windsor (anótalo aquí), usa `youtube_upload_video` (cuenta 216051): `title` = `titulo` + « #Shorts» (≤100),
     `description`, `tags`, `made_for_kids: false`, `privacy_status: private`, `publish_at` (ISO con zona),
     `default_language: es`, `default_audio_language: es`, `category_id: 27`.
7. En `calendario.json`: `estado` = `programado`, `fb`, `yt` (ids). Commit y push.

## Mensaje y aviso
PushNotification solo si algo falló o quedó sin programar. Si todo salió bien, mensaje final corto: episodio
publicado hoy en TikTok y el siguiente (título, fecha, redes). Costo: 0 (voz edge, render en GitHub). Nada de
ElevenLabs, generadores de imagen ni video de pago. Sin fotos de personas: solo las ilustraciones de la plantilla
o pinturas/grabados de dominio público con crédito (escena `imagen`).
