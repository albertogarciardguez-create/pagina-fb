# Presentador de Señor Fútbol: la mascota del logo (desde el 15 dic 2026, tarde)

**Pedido de Alberto:** «en vez de mi cara y mi foto, cambia a la mascota del logo hablando… algo más alegre, más movido, más sabor». **Ya no se usa su foto ni su cara.** Sale todos los días a las 18:00. Temas: Real Madrid, Barcelona, Champions y Premier; Liga MX máximo 2 de cada 7. Datos con 2 fuentes.

```bash
python3 engine/build_diorama.py diorama/<id>.json --preview   # y luego sin --preview: ~45 s de render
```
Copia `diorama/2026-12-15-sf-mascota-champions.json` (25 s) y cambia guion, gráficos y colores. Cola: `"motor": "diorama"`, `"solo_render": true`, `"formato": "SF · Mascota"`.

**Tono (obligatorio):** alegre y de barrio, nunca de noticiero. Frases de 3 a 9 palabras, exclamaciones, dichos («¡Ay, caramba!», «¡agárrate!», «compadre»). No copies las mismas muletillas cada día. 20–30 s y 4–6 escenas, cada una con otro color, otra pose y otro gráfico. Nada de burlas a personas, apuestas ni escudos.

**Esquema** (`"plantilla": "mascota"`; motor `engine/mascota.html`):
- Historia: `voces` {nombre: {voz, tono, vel}}; `voz` por escena o lista, una por oración (grito, alegre, misterio, rapido); `bpm` 104; `musica_vol` 2.3; `mus: "cumbia"` (original, generada). La voz debe quedar unos 9 dB o más sobre la música.
- Escena: `fondo` lima|noche|blanco|blaugrana|morado|fiesta, `entra: "rodando"` (solo la primera: llega como balón y le cae el sombrero), `pose` jarras|saludo|arriba|senala|senala_izq|encoger|camara|baile|sombrero|lentes (hace los lentes con las manos; 17 dic), `cara` normal|picaro|sorpresa|feliz|duda|bravo, `suda`, `confeti` n, `resalta`, `x` `y` `s_` (tamaño), `golpes` [{s, at}] (sacudida), `firma` {s, at}.
- `acc` [{s, at, pose, cara, mira [x, y], salto px, gira vueltas, suda, x, y, s_}].
- `graf` [{k, s, at | r, hasta, ya (visible desde el cuadro 0), x, y, z}]: `grande` {t, sub, c}, `cuenta` {de, a, pre, suf, sub}, `balones` {n}, `camisetas` {items [{t, p, c}], la primera va grande}, `carrera` {items [{t, v, c}], base 18 (valor que llena la barra; cámbialo con `base`)}, `trofeo`, `globo` {t, c}, `tarjeta` {c, t, x, y, z} (roja o amarilla; 17 dic), `tacon` {y} (taconazo animado hacia una portería; 19 dic), `pastel` {n velitas, t, sopla {s, at}} (se apagan con humo) y `regalo` {t, sub, c, c2, abre {s, at}, y 745} (caja que se abre y suelta la cifra) (21 dic; ejemplo `diorama/2026-12-21-sf-mascota-mbappe-28.json`).
- Efectos: corneta, silbato, ovacion, pop, golpe, resbalon, sello, tick.
- **Portada:** el cuadro 0 lleva el gancho en `grande` con `"ya": true, "r": 0`.
- Para que el subtítulo no tape los gráficos: `"subY": 200` en la escena, y en las de cifra grande `y` 1240, `s_` .84 (16 dic).
- Revisa que el sombrero no tape los gráficos y que nada pase de y = 1670, salvo la firma.

---

# Archivo: versión anterior con la foto de Alberto (retirada el 15 dic; no usar)

# Señor Fútbol · Presentador a cámara (talking head)

**Pedido de Alberto (15 dic 2026):** agregar a Señor Fútbol videos con un presentador humano que habla a cámara (noticias, resultados del día y eventos principales). Alberto eligió que el presentador sea **él mismo** (su cara, con su permiso) y probar primero el motor gratuito.
Sale **todos los días a las 18:00** y no reemplaza a nada. Se prueba del 15 al 21 de diciembre.
**Temas (Alberto, 15 dic por la tarde):** no solo Liga MX; rota entre **Real Madrid, Barcelona, Champions League y Premier League**, con Liga MX máximo 2 de cada 7. El horario y la forma de publicar (por Windsor) están en `agentes/AGENTES.md`, bloque «SEÑOR FÚTBOL 3.0 + pedido del 15 dic».

## Personaje
- **Rostro:** Alberto García, con traje gris y corbata oscura (foto de origen enviada por él el 15 dic).
- **Voz:** `es-MX-JorgeNeural` (edge, gratis), con tono −2 Hz y velocidad +6 %. Cuando Alberto mande 1 minuto de su voz, se puede clonar en ElevenLabs para que suene a él.
- **Personalidad:** directo y apasionado. Da su opinión, pero la marca como opinión («Mi opinión: …»). Nunca inventa datos.
- **Escenarios** (en el Drive de Alberto, carpeta **«SF Presentador»**, id `1Iba5T7CiiqiLr3vwCnXJuddoVrGTqUXj`):
  - `podcast`: pared oscura, tiras LED lima, pantallas con cancha y logo, micrófono y balón. Se usa para debate y opinión.
  - `noticiero`: azul con barra lima. Se usa para noticias y resultados.
  - `pizarra`: cancha táctica verde. Se usa para explicaciones y femenil.
- **Las fotos no van en git.** Una prueba de subirlas al repositorio público fue bloqueada por seguridad. El agente las baja del Drive en cada corrida con `download_file_content` a `~/.config/senorfutbol/presentador-<escenario>.jpg`.

## Motor
| Paso | Herramienta | Costo |
|---|---|---|
| Voz con tiempos por palabra | edge-tts (Jorge) | $0 |
| Lipsync de la foto (boca, cara y párpados) | **SadTalker** (Apache-2.0, código abierto, en CPU) | $0, pero lento: ~2.7 s por cuadro con 2 núcleos (≈ 45–60 min por 15–18 s a cámara) |
| Composición: planos de cerca y medio, gráficos, subtítulos palabra por palabra, marca, música y etiqueta de IA | `engine/presentador.py` (PIL + FFmpeg) | $0 |

Herramientas revisadas el 15 dic:
- HeyGen y D-ID no están conectados.
- **vidIQ** tiene 25 créditos y **Higgsfield** 1, así que no alcanzan.
- **ElevenLabs** (Starter) tiene 50 imágenes y 10 videos con 50 % de descuento. No se usó: para leer la foto necesitaba subirla a una URL pública.
- LivePortrait está en Hugging Face, que está bloqueado en la nube. Wav2Lip y SadTalker sí bajan sus modelos de GitHub.

**Límite honesto:** es una foto animada con lipsync real, no un video grabado. La boca, la cara y los párpados se mueven; el cuerpo queda quieto (modo `--still`). En la foto de origen Alberto mira de lado, y eso se nota.
**Mejora pendiente** (depende de Alberto):
1. Una foto de frente viendo a cámara.
2. Ideal: un video de 15–20 s hablando a cámara. Con un video real el lipsync se ve mucho más natural.
3. 1 minuto de su voz para clonarla.

## Producción diaria (agente SF, pieza de las 18:00)
1. `bash presentador/instalar.sh` (unos 5 min). Baja los 3 escenarios del Drive a `~/.config/senorfutbol/`.
2. Elige el tema más fuerte del día que **no** repita las otras 8 piezas: resultado, noticia, evento grande o debate con datos. Verifícalo igual que todo (2 fuentes si es sensible). Aplica la lista de retención de SF-2.0.
3. Escribe `presentador/AAAA-MM-DD-sf-presentador-<tema>.json` (esquema en el docstring de `engine/presentador.py`):
   - 30–45 s en total, con **12–18 s a cámara** (cuanto más tiempo a cámara, más tarda el render).
   - Orden: gancho a cámara (`plano: cerca`), datos con gráficos `G` (usa los JPG de los posts del día o haz uno con `build_post.py`), opinión o revelación a cámara (`medio`) y cierre con pregunta a cámara (`cerca`).
   - El texto del post termina con «(Video con animación y voz generadas con IA a partir de la imagen de Alberto García.)».
4. Revisa con `python3 engine/presentador.py <json> --preview` (foto fija, segundos) y con Read de algunos cuadros. Luego render completo: `python3 engine/presentador.py <json>` en segundo plano, sin bloquear el resto de la corrida.
5. Sube solo el MP4 terminado a la rama `videos` (`<id>.mp4`; Alberto lo autorizó el 15 dic) y prográmalo por Windsor con su liga raw. Crea `cola/<id>.json` con `"motor": "presentador"`, `"solo_render": true`, `"formato": "SF · Presentador"`, hora, franquicia, objetivo y puntaje, y `cola/estado/<id>.json` con `video` y `"via": "windsor"`. Detalle en `agentes/AGENTES.md`.
6. Si el render no termina antes de las 17:30, la pieza se pasa a las 19:00 o al día siguiente. Nunca se publica a medias.

## Medición (7 días)
Por cada video: vistas, retención de 3 s, tiempo promedio, % completo, reacciones, comentarios, compartidos, seguidores y costo (hoy $0). Se compara contra el reel 2D del día en `agentes/sf-control/`. El 21 dic se decide si sigue, cambia o se escala.

## Pilotos (15 dic)
| Piloto | Escenario | Tema | Fuentes |
|---|---|---|---|
| `2026-12-15-sf-presentador-bicampeon` | podcast | Cruz Azul bicampeón: opinión y debate | Claro Sports, El Financiero, TV Azteca, TUDN |
| `2026-12-15-sf-presentador-intercontinental` | noticiero | Mamelodi (verdugo del verdugo de Toluca) vs PSG, mié 16 | Al Jazeera, Redgol, Bolavip |
| `2026-12-15-sf-presentador-femenil-revancha` | pizarra | América golea 4-0 a Pumas; final femenil vs Rayadas, revancha | La Razón, Oncediario, SI, El Financiero, N+ |

**Aviso (15 dic):** mientras corre el lipsync (~46 min por 19 s a cámara) la sesión no debe quedarse esperando una respuesta ni terminar: la máquina se reinicia y se pierde el avance. Si el MP4 de SadTalker ya existe, recompón en segundos con `LIPSYNC_LISTO=<ruta>`.
