# Productora de YouTube — Prompt Maestro V2 (versión ahorradora)

Instrucciones para la tarea programada **«Productora: documental del viernes»** y para cualquier sesión que produzca un video horizontal largo.
Pedido de Alberto (18 dic 2026): aplicar el Prompt Maestro V2, **1 video cada viernes**, cuidando al máximo los créditos.

## 1. Qué canal toca
Lee `agentes/productora_estado.json`. Se alterna: si el último fue `impulso_real`, hoy toca `senor_futbol`, y viceversa. Al terminar, actualiza el archivo (canal, fecha, id del video, título) y haz commit.

| Canal | Duración | Plantilla | Voz | Colores |
|---|---|---|---|---|
| Impulso Real (YouTube @Impulso_Real) | 9–10 min (~1,500–1,600 palabras a speed 1.06) | `largos/` con `"plantilla": "plano"` y paleta azul noche #172338 / naranja #F47A38 / marfil #F6F3EB / amarillo #F5C84B, Montserrat | Dalia (edge) | ver ejemplos `largos/2026-12-1*-*.json` |
| Señor Fútbol (FB senorfutbol / TikTok @senor_futbol_) | 8–9 min | `diorama/` con `"plantilla": "iso"` + `"formato": "horizontal"` si funciona, si no `largos/` plano con paleta verde cancha | Jorge (edge) | papel/verde de la marca |

Nunca mezclar temas de los dos canales.

## 2. Reglas de ahorro (obligatorias)
- **Sin ElevenLabs, sin Veo, sin Higgsfield, sin generación de imágenes de pago.** Voz edge gratis; música y efectos generados por el motor.
- **Sin vidIQ de pago** (cada búsqueda cuesta 5 créditos). Tendencias con WebSearch (máx. ~6 búsquedas en total) y, si existen, datos propios de Windsor/YouTube Studio.
- Reutiliza escenas de la plantilla (`phone`, `cal`, `bars`, `eq`, `gente`, `route`, `timeline`, `split`, `stats`, `list`, `ink`). Agrega código nuevo solo si una escena lo exige.
- Una sola hoja de revisión (`--preview`), corrige y renderiza una vez. Nada de renders de prueba completos.
- Kit en un solo archivo `kits/<id>/KIT.md` generado con script a partir del JSON y `timing.json`.

## 3. Flujo (resumen del Prompt Maestro V2)
1. **Investigar** (yt-viral como guía de criterio): 5 temas con demanda, evidencia y coherencia editorial; elegir uno y justificar. No elegir un tema solo porque un canal grande tuvo muchas vistas.
2. **Empaque antes que guion** (yt-package): 10 títulos → `python3 skills_ext/youtube-agent-skill/skills/yt-package/title.py titulos.txt`; 3 miniaturas; el texto de la miniatura no repite el título y tiene máx. 3 palabras. Promesa central + pregunta narrativa.
3. **Ganchos** (yt-script): 5 ganchos → `hookscore.py` (puntuación orientada a inglés: úsala como referencia, no como veredicto). Sin presentar el canal en los primeros 20 s.
4. **Estructura:** gancho 0:00–0:20 · conflicto 0:20–1:00 · antecedentes 1–3 · desarrollo 3–5:30 · revelación 5:30–7:30 · consecuencias 7:30–9 · conclusión (responde la promesa, reflexión útil, invita a otro video del canal). Nunca rellenar.
5. **Guion palabra por palabra** en el JSON; cada escena con fuente en `fuente`. Hechos / estimaciones atribuidas / hipótesis / simulaciones separados en pantalla y en el kit.
6. **Biblia visual** (motion-art-direction, animation-principles como referencia): personajes, paleta, tipografía, voz, sistema de movimiento, 16:9, elementos recurrentes. Ver `kits/biblia-impulso-real.md`.
7. **Producción:** `python3 engine/build_largo.py largos/<id>.json --preview` → revisar `revision.png` → corregir → `LARGO_PROCESOS=2 python3 engine/build_largo.py largos/<id>.json`.
8. **Auditoría:** hechos, cálculos (con código), nombres y fechas, ortografía, `ffprobe` de la duración, 2–3 cuadros revisados con Read, 16:9.
9. **Entrega:** MP4, `miniatura.jpg`, `subtitulos.srt`, `youtube.txt` y `KIT.md` con SendUserFile. Kit = los 16 entregables: investigación y fuentes, 5 temas, tema elegido, 10 títulos, 3 miniaturas, guion, storyboard, biblia visual, prompts por escena (para usar más tarde si Alberto quiere Veo), plan de animación, lista de edición (yt-edit), control de calidad, recursos finales, 5 Shorts (yt-shorts), textos de publicación (yt-seo), plan de revisión de resultados (yt-retention / yt-audit).
10. **Resultados:** si hay datos reales (Windsor/YouTube), revisa el video del viernes anterior del mismo canal y clasifica ESCALAR / MANTENER / CORREGIR / SUSPENDER. No mezclar métricas de los dos canales.
11. Commit de JSON, kit y estado; push a `main`. Nunca publicar sin permiso explícito.

## 4. Skills integradas (copiadas en `skills_ext/`, licencias MIT incluidas)
- `skills_ext/youtube-agent-skill/` — yt-viral, yt-script (hookscore.py), yt-package (title.py), yt-edit (deadair.py), yt-retention (retention.py), yt-shorts, yt-seo, yt-audit, yt-chapters (chapters.py), yt-plan, yt-comment. Scripts locales en Python, sin conexiones de red (revisado 18 dic 2026).
- `skills_ext/motion-skills/skills/` — explainer-video, chart-animation, animated-infographic, motion-art-direction, animation-principles, remotion-video. Se usan como **guía de dirección**. **Remotion no está instalado**: el motor propio (`engine/plano.html` + `build_largo.py`) cubre lo mismo sin dependencias nuevas.
- `awesome-claude-video-skills` — solo catálogo de referencia; no se instaló nada de él.
- Perfiles de voz: `skills_ext/youtube/voice-impulso-real.md` y `voice-senor-futbol.md` (sustituyen a `~/.claude/youtube/voice.md` que piden las skills).
