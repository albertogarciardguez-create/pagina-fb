# Mentes que cambiaron el mundo — plantilla documental (Remotion)

Serie vertical de Impulso Real (1080×1920, 30 fps, 60–90 s). Todo el episodio sale de **un JSON** en `episodios/`:
filósofo, rasgos del retrato, mapas, línea del tiempo, citas, ideas, legado, narración y cierre.
La identidad (negro/dorado/sepia, tipografías Cardo + Crimson Text + Montserrat, logo de IR, grano de película,
sellos de HECHO / INTERPRETACIÓN / CITA VERIFICADA, aviso de recreación) es la misma en todos los episodios.

```bash
npm install                                      # una vez
python3 preparar.py episodios/01-nietzsche.json  # voz (edge-tts, gratis) + música original + efectos + tiempos
node render.mjs episodios/01-nietzsche.json --revision   # cuadros sueltos en salida/<id>/rev/
node render.mjs episodios/01-nietzsche.json              # salida/<id>/<id>.mp4 + portada.jpg
npx remotion studio                              # vista previa interactiva (pasa --props con {ep, linea})
```
En la nube usa `/usr/bin/google-chrome` (variable `CHROME` para otro navegador; `PROCESOS` = hilos de render).
Si edge-tts falla por certificados, agrega el certificado del proxy al bundle de certifi.

## Estructura narrativa (campo `acto`)
1 gancho (0–5 s) · 2 origen y contexto (5–20) · 3 vida (20–40) · 4 ideas (40–65) · 5 legado (65–80) · 6 reflexión (80–90).
Los actos cambian la música (progresión, pulso, intensidad) y las pausas. `preparar.py` imprime la duración:
ajusta el texto hasta quedar entre 60 y 90 s. Tiempos finos en `"tiempos"` {pre, gap, gapActo, gapCita, final} y `"inicio"`.

## Campos del episodio
`id` (= nombre del archivo), `serie`, `numero`, `filosofo` {nombre, corto, vida, origen, `rasgos`},
`aviso`, `voz` {voz, rate, pitch}, `musica` {raiz (MIDI), tempo}, `cc` (frases de la voz → cifras en subtítulo),
`escenas`, `titulo`, `portada` {linea1, linea2, sub}, `descripcion`, `hashtags`, `fuentes`.

`rasgos` del retrato grabado: `pelo` atras|corto|calvo|largo|rizado|mono · `bigote` grande|fino|false ·
`barba` larga|corta|false · `ropa` levita|toga|tunica|hanfu|peluca · `gafas`.
Ej. Sócrates `{calvo, barba larga, toga}`, Marco Aurelio `{rizado, barba corta, toga}`, Kant `{peluca, levita}`,
Confucio `{mono, barba larga, hanfu}`, Schopenhauer `{calvo, levita}`.

## Escenas (`tipo`) — comunes: `say`, `acto`, `sello`, `kicker`, `clave` (palabras en dorado), `sinSubt`, `zoom`
Todos los `at` son fracción de la línea de voz (0–1).
| tipo | campos |
|---|---|
| `retrato` | `nombre` (\n), `sub` |
| `mapa` | `region` {lat:[min,max], lon:[min,max]}, `lugares` [{n, sub, lat, lon, at}], `ruta` (une los lugares en orden) — costas y fronteras reales (Natural Earth 1:50m) |
| `escenario` | `fondo` aula|guerra|alpes|ciudad|estudio, `rotulo` {t, sub, at} |
| `linea` | `hitos` [{anio, t, at}] (línea del tiempo vertical) |
| `manuscrito` | `cita` (\n), `original` (idioma original), `ref` (obra, año, §) — solo citas verificadas |
| `idea` | `figura` vacio|circulo|escalera, `concepto`, `sub`, `conceptoAt` |
| `archivo` | `izq` y `der` {t, sub, items[], at} (contraste: hecho vs. versión distorsionada, etc.) |
| `legado` | `ramas` [3–4 corrientes] |
| `imagen` | `img` (archivo en `public/<id>/img/`), `credito`, `desde`/`hasta` [x%, y%, zoom], `tono` sepia|color |
| `cierre` | `lead` (\n), `pregunta` (\n), `firma` |

**Imágenes históricas reales:** pon pinturas, grabados o manuscritos de dominio público (p. ej. Wikimedia Commons)
en `public/<id>/img/` y úsalos con `tipo: "imagen"` y su `credito`. Las ilustraciones generadas por la plantilla son
recreaciones y el aviso queda siempre en pantalla; nunca las presentes como retratos o fotos auténticas.

## Reglas de rigor
Cada fecha, hecho y cita con fuente en `fuentes`. Citas solo con obra y sección (`ref`). Interpretaciones con
`"sello": "INTERPRETACIÓN"` y dichas como tales en la voz ("para muchos estudiosos…"). Anécdotas dudosas, fuera
(p. ej. el caballo de Turín). Nada de frases populares sin respaldo documental.

Para un tema nuevo (escenario o figura) se agrega una función en `src/escenas/Escenario.tsx` o `Graficos.tsx`.
Fuentes tipográficas con licencia OFL (en `public/fuentes`). Música y efectos sintetizados en `preparar.py`.
