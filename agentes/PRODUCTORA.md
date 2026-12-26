# Productora de YouTube — CINEMATIC-2.5D-LONG (desde el 21 dic 2026)

Alberto aprobó el piloto 2.5D el 21 dic 2026 («quedó espectacular, aprobado»). Desde entonces **todos los documentales horizontales** se hacen en la plantilla `cine25d` (personajes 2D caricaturizados en escenarios 3D con luz de cine). La plantilla `plano` y el documental único de los viernes quedan retirados. Los reels verticales diarios no cambian.

Sistema editorial completo (mezcla, puntuación, evaluación): `agentes/EDITORIAL_CINEMATIC.md`. Formato y esquema: `engine/cine25d.md`. Ejemplo: `diorama/piloto-cine25d-oxxo.json`.

## Calendario (hora de Ciudad Juárez = America/Denver)
| Tarea programada | Cuándo corre | Qué entrega |
|---|---|---|
| Productora · Investigación del lunes | lunes | 20 candidatos puntuados, banco ≥30 temas (`agentes/banco_editorial.md`), temas de miércoles y domingo, informe ejecutivo con métricas 24 h / 72 h / 7 días |
| Productora · Documental Impulso Real | miércoles temprano | documental 8–10 min listo para publicarse **7:00 p. m.** + 3 verticales de promoción |
| Productora · Documental Señor Fútbol | domingo temprano | documental 8–10 min listo para publicarse **6:00 p. m.** + 3 verticales de promoción |

Tema de cada documental: el que dejó elegido la investigación del lunes en `agentes/banco_editorial.md` (sección «Semana …»). Si no existe, elige tú con el mismo método y dilo.

## Reglas de ahorro (obligatorias)
- Sin ElevenLabs, Veo, Higgsfield, vidIQ de pago ni generadores de imagen. Voz edge gratis: **es-MX-JorgeNeural** (masculina mexicana) en los dos canales.
- Investigación con WebSearch/WebFetch (máx. ~8 búsquedas por documental).
- Una sola hoja de revisión local (`--preview`) y el render final en GitHub Actions (gratis): **no renderices los 9 minutos en la sesión** (tardaría ~3 h).

## Flujo de producción
1. **Guion** 1,250–1,450 palabras (≈ 8:30–9:30 con speed 1.0), español de México, números con letra en `say`. Estructura: gancho 0:00–0:08 · contexto hasta 0:30 · desarrollo · revelación · conclusión · cierre con pregunta y recomendación de otro video del canal. Cada dato con fuente en `sources`; estimaciones y simulaciones marcadas.
2. **Historia** `documentales/<AAAA-MM-DD>-<ir|sf>-<tema>.json` (el `id` igual al nombre). 30–45 escenas de 10–20 s, cada una con movimiento de cámara y acción de personaje; nunca texto largo sobre fondo fijo. `"youtube"` {titulo, descripcion, hashtags, etiquetas, intro} y escenas `"tipo": "capitulo"` con `cap_titulo` para los capítulos; `"miniatura"` = índice de la escena para la miniatura.
3. **Diseño según el tema (regla de Alberto, 25 dic 2026):** cada documental tiene sus propios escenarios, utilería y carteles del tema; se mantiene la estructura (personajes 2D, animación, cámara, luz, subtítulos). Nunca reutilices los escenarios de OXXO (calle de tiendas, tienda, 1978, ciudad de tiendas) en un tema que no sea de comercio. Si falta un lugar, constrúyelo primero en `engine/cine25d.html`.
   **Sets y elenco:** usa los existentes (calle, tienda, 1978, ciudad; Beto, Lupita, Rogelio, Ana). Si el tema necesita otro (oficina, fábrica, laboratorio, estadio, cancha, vestidor…), agrégalo en `engine/cine25d.html` siguiendo los sets actuales y documéntalo en `engine/cine25d.md`. Señor Fútbol: paleta verde #167D45 / verde oscuro #103A2E / blanco / dorado #E9B949 / azul noche #17243C, `"marca": "senorfutbol"`; sin escudos, logos ni jugadores reales dibujados con parecido.
4. **Revisión local:** `python3 engine/build_diorama.py documentales/<id>.json --preview` → abre `salida/<id>/revision.png` con Read; si dudas de una escena, saca cuadros sueltos. Corrige y repite (máx. 2 vueltas).
5. **Render en GitHub:** commit y push del JSON (`git pull --rebase` antes). El workflow «Documental 2.5D (render)» reparte el video en 20 máquinas y deja en el release `cola`: `<id>.mp4`, `<id>-miniatura.jpg`, `<id>-subtitulos.srt`, `<id>-youtube.txt` (~30–50 min). Sigue el avance con `gh api repos/albertogarciardguez-create/pagina-fb/actions/runs?per_page=5`. Al terminar descarga con `gh release download cola -p '<id>*' -D salida/<id>/`.
6. **Auditoría:** ffprobe (8–10 min, 1920×1080, 30 fps), 3 cuadros revisados con Read, cifras contra fuentes, ortografía de subtítulos.
7. **Promoción (3 verticales por documental):** avance (antes), escena destacada (día del estreno) y curiosidad (después), 20–40 s, 1080×1920, con el estilo del canal; deja sus JSON y entrégalos con el documental.
8. **Entrega con SendUserFile:** MP4, miniatura, subtítulos, youtube.txt y los verticales; hora sugerida de publicación. **Nunca publiques sin permiso de Alberto.**
9. Actualiza `agentes/productora_estado.json` y el banco editorial; commit y push.

## Skills de apoyo (en `skills_ext/`, MIT)
youtube-agent-skill (yt-viral, yt-script/hookscore.py, yt-package/title.py, yt-shorts, yt-seo, yt-retention, yt-audit) y motion-skills como guía de dirección. Perfiles de voz: `skills_ext/youtube/voice-*.md`.
