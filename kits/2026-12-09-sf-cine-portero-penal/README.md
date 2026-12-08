# Señor Fútbol · “Lo que ve un portero antes de un penal” (nueva dirección: cine 3D)

**Video:** 1080×1920 · 30 fps · H.264 + AAC · 32 s. Lo genera:

```bash
python3 engine/build_diorama.py diorama/2026-12-09-sf-cine-portero-penal.json --preview   # hoja de revisión
python3 engine/build_diorama.py diorama/2026-12-09-sf-cine-portero-penal.json             # MP4 (~20 min en la nube)
```

**Proyecto editable:** `diorama/2026-12-09-sf-cine-portero-penal.json` (guion, tomas, cámara lenta, uniformes) + motor `engine/cine.html` (Three.js / WebGL). **Recursos:** todo generado por código — estadio, público, pasto, jugadores, balón, música, murmullo, silbato, golpe y ovación; Three.js va copiado en `engine/vendor/three/` (licencia MIT). Sin modelos, fotos, escudos, música ni video de terceros. La escena dice “RECREACIÓN ILUSTRATIVA” arriba todo el tiempo.

## Qué cambió frente al formato anterior

| Diagnóstico | Antes (pizarra) | Ahora (cine 3D) |
|---|---|---|
| Parecía capacitación | Cancha plana vista desde arriba, flechas y etiquetas | Estadio de noche, cámara a ras de pasto, sin flechas; solo 3 etiquetas discretas en una escena |
| Jugadores diminutos | Figuras de 40–60 px | Jugadores de cuerpo completo (piernas, rodillas, brazos, cara) que llenan la pantalla en primeros planos |
| Misma perspectiva | Una cámara isométrica | 6 tomas distintas: detrás del portero, primer plano de botines, vista subjetiva del portero, golpeo a ras de pasto, cámara que persigue al balón, contraplano de la atajada, grúa final |
| Sin tensión | Ritmo de explicación | Cámara lenta progresiva (la carrera dura 6 s en pantalla, el disparo y la estirada 8 s), murmullo, silbato, latido, silencio y ovación |
| Sin profundidad | Todo nítido y plano | Profundidad de campo real (fondo desenfocado), niebla, brillo de reflectores, sombras, grano y viñeta |
| Cierre largo | Tarjeta fija con logo varios segundos | Pregunta y firma breves sobre la última toma (~3 s) |

## Guion y tomas

| # | Toma | Voz |
|---|---|---|
| 1 | Detrás del portero (fuera de foco en primer plano), el tirador coloca el balón; la cámara se acerca entre la red | “En un penal, el portero tiene que decidir… en una fracción de segundo.” |
| 2 | Primer plano de botines y medias a ras de pasto; camina hacia atrás; silbato | “Por eso intenta leer detalles que muchos aficionados nunca observan.” |
| 3 | Vista subjetiva del portero; la carrera en cámara lenta, zoom lento; etiquetas LA CARRERA · LA CADERA · PIE DE APOYO | “La carrera, la cadera y el pie de apoyo pueden darle pistas… aunque ninguna garantiza la dirección del disparo.” |
| 4 | Golpeo a ras de pasto en súper cámara lenta y la cámara persigue al balón con su estela | “Debe decidir si anticipa el disparo… o espera para reaccionar.” |
| 5 | Contraplano: la estirada y la atajada con las yemas; ovación; el portero cae, se levanta de rodillas y festeja | “Y a veces, una sola decisión… cambia la historia del partido.” |
| 6 | Grúa que sube sobre el área; pregunta y firma | “¿Tú esperarías… o elegirías un lado?” |

## Ganchos alternativos (campo `"gancho"`)
1. Lo que ve el portero (el que va)
2. Tienes medio segundo para adivinar
3. ¿Adivinar o esperar?

## Textos
- **Facebook:** Lo que ve un portero antes de un penal. Tiene una fracción de segundo: la carrera, la cadera y el pie de apoyo le dan pistas… pero ninguna garantiza el lado. ¿Adivinar o esperar? (Recreación ilustrativa animada por Señor Fútbol.) ¿Tú esperarías o elegirías un lado? #Futbol #Penal #Portero
- **Instagram:** Lo que ve un portero antes de un penal. ¿Tú esperarías o elegirías un lado? #Futbol #Penal #Portero
- **TikTok:** Lo que ve un portero antes de un penal… ¿esperas o eliges un lado? #Futbol #Penal #Portero #SeñorFútbol
- **YouTube Shorts:** “Lo que ve un portero antes de un penal #Shorts” — La carrera, la cadera y el pie de apoyo dan pistas, pero ninguna garantiza el lado. Recreación ilustrativa en 3D. #Futbol #Penal #Portero

## Límites honestos
- Es 3D estilizado hecho en código (como un videojuego sencillo), no animación de estudio: las caras son simples y el público lejano es de bloques; por eso el fondo va desenfocado.
- La “narración natural” es la voz es-MX-JorgeNeural; con ElevenLabs (Edgardo) sonaría más actuada.
- Por ahora la plantilla trae una sola coreografía (penal). Cada jugada nueva (tiro libre, remate de cabeza, mano a mano) es una coreografía más en `engine/cine.html`.

## Revisión contra el prompt (8 dic)
| Pedido | Cumple | Nota |
|---|---|---|
| 9:16, 1080×1920, 30 fps | ✅ | H.264 + AAC |
| 32 s | ✅ | 32.1 s (antes 30.7: se restauró la narración completa de las escenas 3 y 4) |
| Narración del guion | ✅ | Las 6 frases como vienen en el prompt (pausas con “…” para que suene natural) |
| Jugadores con proporciones humanas, primeros planos, a nivel de cancha | ✅ | 6 tomas distintas, ninguna aérea fija |
| Profundidad de campo, sombras, niebla, luces de estadio | ✅ | |
| Cámara lenta con valor narrativo | ✅ | Carrera, golpeo y estirada |
| Sin saturar de etiquetas | ✅ | Solo 3 pistas en la escena 3; ya no se enciman con los subtítulos (corregido) |
| Logo breve | ✅ | ~3 s sobre la última toma, sin tarjeta fija |
| Recreación ilustrativa | ✅ | Chip arriba todo el video |
| Audio y música autorizados | ✅ | Generados por el motor (sin archivos de terceros) |
| Demostración de 5 s y comparación | ✅ | `comparacion.jpg`: mismo segundo del formato anterior y del nuevo |
| Movimientos naturales | ⚠️ | Correctos, pero de videojuego sencillo; las caras siguen siendo simples (se les agregó boca y mentón) |
