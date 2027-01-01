# Impulso Fronterizo · noticiero vertical en Remotion

Videos informativos 1080×1920 de 30 a 60 s, con estilo de noticiero. El costo es $0: la voz sale de edge-tts (voz es-MX-JorgeNeural) y la música se genera aquí mismo. Para una noticia nueva **solo se escribe un JSON** en `noticias/`; el código no se toca.

```bash
cd remotion-if && npm install          # una vez
python3 producir.py noticias/<id>.json --hoja
# → ../salida/<id>/<id>.mp4 · portada.jpg · facebook.txt · subtitulos.srt · revision.jpg
npx remotion studio                     # vista previa interactiva (opcional)
node revisar.mjs public/props/<id>.json /tmp/x 30 200 400   # cuadros sueltos para revisar sin renderizar todo
```

## Estructura recomendada (55 s)
1. 0–3 s `titular` · 2. 3–10 s `mapa` (qué pasó y dónde) · 3. 10–30 s `puntos` / `cifras` / `cita` / `foto` (desarrollo) ·
4. 30–45 s `linea_tiempo` / `barras` / `linea` (antecedentes e impacto) · 5. 45–55 s `puntos` (información útil) · 6. `cierre`.
La duración de cada escena la da su narración (`say`); si el total sale de 30–60 s, `producir.py` imprime `AVISO`.

## Plantillas (`"plantilla"`)
| valor | etiqueta y acento | uso |
|---|---|---|
| `general` | NOTICIA · azul | noticia general |
| `ultima` | ÚLTIMA HORA · rojo con parpadeo; cintillo rojo | solo cuando está confirmado y es urgente |
| `clima` | CLIMA · celeste | con escena `clima` |
| `economia` | ECONOMÍA FRONTERIZA · verde | con `linea`, `barras`, `cifras` |
| `movilidad` | MOVILIDAD FRONTERIZA · amarillo | con `mapa` (puentes ya ubicados) y `puentes` |
| `reportaje` | REPORTAJE · celeste | piezas de contexto más largas |

## Campos de la noticia
`id`, `plantilla`, `fecha` («31 DIC 2026»), `lugar`, `seccion`, `banda` {`titulo`, `fuente`} (banda inferior, desde la escena 2), `ticker` [textos del cintillo, todos verificados], `portada` {`kicker`, `titulo` con `<em>`}, `escenas` [...], `post`, `hashtags`, `fuentes` [{`nombre`, `url`}]. Voz: `voz` (def. es-MX-JorgeNeural), `rate` (def. +6 %), `pitch`; `gap` (pausa entre escenas), `musica_vol` (def. 0.10), `bpm`.

## Escenas (`tipo`)
Campos comunes: `say` (narración; números con letra), `gap`, `rate`; sin `say`, se usa `dur` (en segundos). `at` = momento (0–1) dentro de la narración en que aparece cada elemento.
- `titular`: `kicker`, `titulo` (`<em>` resalta), `lugar`; fondo = mapa o `foto`.
- `mapa`: `titulo`, `centro` [lat, lon], `zoom`, `zoom2` (acercamiento), `zona` {lat, lon, r (grados), at}, `pines` [{`lugar`: juarez|elpaso|pdn|lerdo|bota|zaragoza|sanjeronimo|aeropuerto_elp|aeropuerto_cjs, o `lat`/`lon`/`t`; `sub`, `at`, `color`: rojo, `lado`: izq|der, `dy` (separar etiquetas)}]. Es un mapa de referencia dibujado en código (lo dice en pantalla).
- `foto`: `foto` {`archivo` (en `public/fotos/`), `credito`, `ilustrativa`: true → etiqueta IMAGEN ILUSTRATIVA, `foco` [x, y]}, `titulo`. Solo fotos con licencia revisada (ver `agentes/VISUAL-IMPULSO-FRONTERIZO.md` §4); nunca fuera de contexto.
- `puntos`: `titulo`, `items` [{`t`, `sub`, `icono`, `color`, `at`}].
- `cita`: `q`, `autor`, `cargo` (solo declaraciones textuales con fuente).
- `cifras`: `titulo`, `items` [{`v` (número que cuenta hacia arriba o texto), `dec`, `pre`, `suf`, `label`, `color`}].
- `barras`: `titulo`, `items` [{`t`, `v`, `hl`, `color`}], `pre`, `unidad`, `dec`, `nota`.
- `linea`: `titulo`, `puntos` [{`t`, `v`}], `pre`, `dec`, `nota`.
- `linea_tiempo`: `titulo`, `items` [{`fecha`, `t`, `color`, `at`}].
- `clima`: `ciudad`, `temp`, `max`, `min`, `estado`, `cielo` (noche), `horas` [{`h`, `temp`, `icono`: sol|luna|nube|sol_nube|lluvia|nieve|viento|tormenta}], `alerta` {`titulo`, `t`} (solo si hay aviso oficial).
- `puentes`: `titulo`, `columnas`, `filas` [{`puente`, `valores` [...]}], `hora` (hora de la lectura, obligatoria).
- `cierre`: marca, eslogan y «Síguenos»; `min` = duración mínima.

## Reglas
Lo que no esté verificado no entra: ni cifras, ni citas, ni el cintillo. Si algo es preliminar, se dice en la narración y en la banda. Las fotos que no son del hecho se marcan como ilustrativas. La Remotion License es gratuita para personas físicas y empresas de hasta 3 empleados; arriba de eso requiere licencia de empresa.
Ejemplos: `noticias/2026-12-31-disparos-al-aire.json` (noticia real, verificada) y `noticias/ejemplo-plantillas.json` (muestra de todas las escenas con datos de relleno: no publicar).
