# Sabiduría en 15 segundos · Impulso Real (aprobada por Alberto el 24 dic 2026)

Serie diaria, adicional a todo lo demás de Impulso Real. **3 videos al día**, 10–15 s, 1080×1920, 30 fps, una sola frase verificada.

| Hora (Cd. Juárez) | Tema | Estilo |
|---|---|---|
| 07:00 | Biblia (salmos, proverbios, evangelios, Josué, Isaías, Romanos…) | `"estilo": "biblia"` |
| 11:00 | Estoicos, filósofos, sabiduría oriental, grandes personajes | `"estilo": "hud"` |
| 21:30 | Reflexión de vida (disciplina, silencio, carácter, perdón, familia…) de un autor verificado | `"estilo": "hud"` |

Estilos aprobados (24 dic): **hud** = el de los videos de Elon Musk y Epicteto (grafito, retícula, esquinas con etiquetas mono, íconos de línea que se dibujan, Inter + Lora itálica naranja, barra de progreso); **biblia** = el de Elías (arena cálida, figura plana, Lora con la clave en itálica ocre). Nada de collage ni de la plantilla de grabado.

```bash
python3 engine/build_sabiduria.py sabiduria/<id>.json --preview   # hoja salida/<id>/revision.png (revísala con Read)
python3 engine/build_sabiduria.py sabiduria/<id>.json             # MP4 local (opcional; en producción lo hace GitHub)
```

## Historia (`sabiduria/AAAA-MM-DD-sab-<tema>.json`)
- `id`, `serie`: "Sabiduría en 15 segundos", `estilo`: hud|biblia, `categoria`, `voz`: "jorge" (es-MX-JorgeNeural; Alberto la eligió el 23 dic, no usar ElevenLabs), `edge_rate` ("+0%" a "+4%"), `edge_tono` ("-4Hz"), `cola` (2.4).
- `gancho_voz`: 4–9 palabras habladas ANTES de la frase (pregunta directa al espectador: «¿Quieres vengarte de quien te hizo daño?»). Tiene que enganchar en los primeros 3 s; la frase empieza antes del segundo 3.5.
- `frase` (10–26 palabras, exactamente como se escribe), `resaltar` [palabras clave, con su puntuación], `autor`, `obra` (libro, capítulo/sección; «traducción libre» si la traducción es nuestra).
- hud: `gancho` {kicker (mono, MAYÚSCULAS), titulo (≤ 22 caracteres), sub (itálica naranja)}, `hud` {tr: "SABIDURÍA 0NN", bl: categoría}, `vis` + `clave` (palabra de la frase en la que pasa la acción): `venganza` (dos personas, ≠), `reloj`, `montana` (sendero y bandera; `cima`), `balanza` (`etiquetas` [izq, der]), `arbol` (frutos), `puerta` (se abre la luz), `espejo` (persona frente a su reflejo punteado con «?» que se vuelve nítido en la `clave`; `etiquetas` [izq, der] cambia «TÚ» y «QUIEN ERES»), `cuarto` (persona sentada junto a una ventana; las notificaciones se apagan y la ventana se enciende en la `clave`: silencio, calma, quietud), `compas` (tres caminantes al mismo paso y uno aparte, naranja, que oye otra música y toma su propio camino en la `clave`: autenticidad, ir contra la corriente; usa `vis_y` ≈ 1520). `escalera` (peldaños que se encienden uno por uno con `peldanos` [palabras de la frase] y `etiquetas` [texto de cada peldaño]; un punto sube saltando: hábitos, práctica, progreso; con frase de 6 renglones usa `tam` 70 y `vis_y` 1580). `huellas` (un caminante avanza dejando huellas naranjas; delante, camino punteado con «?»; en la `clave` las huellas se encienden «= TU CAMINO»; `etiquetas` [izq, der]: camino, avanzar sin certezas). `sombra` (persona frente a una sombra enorme con ojos que tiembla, «LO QUE IMAGINAS»; en la `clave` se encoge a una piedrita naranja «LO QUE ES»: miedo, ansiedad, preocupación; `etiquetas` [izq, der], `radio` def. 200, `vis_y` def. 1500; con este ícono usa `sub_y` ≈ 1640). En `puerta`, `fig_dy` (def. 230) acerca la figura a la puerta; `seguir_y` mueve el botón SEGUIR + en cualquier estilo. `vis_y` mueve el ícono y `sub_y` (def. 1560) el subtítulo del gancho, para frases largas (con `tam` ≈ 70). Si ninguno sirve, agrega uno en `VIS` de `engine/sabiduria_plano.html` con el mismo trazo (función `traza`, colores `C`), y revísalo.
- biblia: `etiqueta` ("LA BIBLIA · JOSUÉ"), `referencia` ("JOSUÉ 1, 9 · REINA-VALERA 1909"), `escena` montanas|mar|desierto, `clave` (el sol abre o el mar se calma), `accion` (palabra en que la figura levanta el bastón), `cierre` (fragmento literal del versículo, 2 renglones con \n).
- `fuente` {cita, urls}, `post`, `hashtags` (3–5), `redes_textos` {tiktok, youtube {titulo, descripcion}}.

## Reglas
- **Verificación:** cada frase con 2 fuentes confiables (texto original o traducción publicada: Gutenberg, MIT Classics, Wikisource, Perseus, editoriales, universidades). Nada atribuido solo por imágenes virales (Einstein, Lincoln, Confucio, Maquiavelo y Robert Frost tienen muchas falsas: «Dame seis horas…», «Una persona inteligente resuelve…» y «Desahogarte es como…» NO se usan). Si no se confirma, se descarta. Registra la fuente en `fuente` y en `sabiduria/banco.md`.
- **Biblia:** Reina-Valera 1909 (dominio público). No usar TLA, NVI, NTV ni RVR1960 (tienen derechos). Libro, capítulo, versículo y versión en pantalla. Trato respetuoso.
- Una frase por video, sin repetir autor el mismo día ni frase en 90 días (revisa `sabiduria/banco.md`).
- Sin fotos ni retratos de personas reales: solo íconos de línea o figuras genéricas.
- Pregunta del post natural («¿Qué significa esto para ti?», «¿Estás de acuerdo?», «¿En qué momento necesitabas escuchar esto?»), sin pedir likes ni compartir; 3–5 hashtags (#ImpulsoReal #SabiduriaDiaria + 1–3 del tema).
- Revisión: la hoja `--preview` con Read (texto legible, nada encimado, gancho visible en el cuadro 0) antes de subir.

## Publicación
`cola/<id>.json` con `"motor": "sabiduria"`, `"formato": "IR · Sabiduría en 15 segundos"`, `"solo_render": true`, `"hora"`, `"texto"` (post + hashtags), `"redes_textos"`. Push → GitHub renderiza (≈5 min) → `cola/estado/<id>.json` trae `video` → programarlo en Facebook por Windsor (`facebook_organic_create_video_post`, cuenta 148464441688589, hora UTC = Juárez + 7) → verificar con `facebook_organic_list_scheduled_posts` → estado `completo` con `"via": "windsor"`.
