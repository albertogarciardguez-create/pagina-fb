# SEÑOR FÚTBOL · LA CIENCIA DEL FÚTBOL — pruebas de 15–20 s (24 dic 2026)

**Estado:** pruebas para revisión de Alberto. No están en la cola, no se publican y no hay publicación automática de esta categoría hasta que él apruebe el estándar visual.

| Prueba | Archivo | Duración | Render (nube, 2 núcleos, sin GPU) | Créditos |
|---|---|---|---|---|
| 1 · Desmontaje del balón | `tecnico/prueba-sf-1-desmontaje.json` | 16.5 s | 18 min | $0 |
| 2 · Física de un disparo | `tecnico/prueba-sf-2-disparo.json` | 14.3 s | 18 min | $0 |
| 3 · Recorrido por el estadio | `tecnico/prueba-sf-3-estadio.json` | 13.9 s (por debajo de 15 s) | 18 min | $0 |

**Herramientas:**
- Motor propio `explicador3d` v2: Three.js en navegador sin pantalla, con contorno de tinta por posproceso (bordes de profundidad y normales), sombreado de 3 tonos y texturas de material hechas en código.
- Voz gratis de Microsoft (edge, Jorge). ElevenLabs no se puede usar desde la nube; en el render final iría con ElevenLabs.
- Música y efectos generados.
- Sin modelos ni recursos de terceros.

**Datos verificados:** contacto de unos 9 ms y deformación máxima de 6.2 cm en la patada con el empeine (Shinkai et al., 2009, cámaras de 5,000 cuadros/s, PubMed 19276844). En pantalla dice «MEDICIÓN REAL»; la animación dice «Simulación ilustrativa». Capas del balón: cubierta de PU o PVC, forro de poliéster o algodón (o nailon), cámara de látex o butilo (Royal Society of Chemistry, Epic Sports). Los grosores están exagerados para que se lean.

## Comparación contra el piloto anterior
`comparativa.jpg` (arriba, el piloto del balón; abajo, las pruebas v2).

| | Piloto anterior | Pruebas v2 |
|---|---|---|
| Escenario | Fondo negro cuadriculado | Estadio completo de noche: cancha reglamentaria con líneas, porterías con red, 4 tribunas con butacas y público, techos, torres de luz |
| Balón | Esfera con textura plana | 32 paneles con costuras hundidas en la geometría y grano de PU |
| Capas | Círculos de colores en un corte | Desmontaje vertical por capas, con textura de material en cada una (tela, hule, PU) |
| Física | No había | Futbolista original con carrera y patada, deformación en el golpe, onda de impacto, vuelo con estela y red que se estira |
| Cámara | Tomas casi fijas | Aéreo → cancha → detalle, órbitas, cámara lenta, seguimiento del balón |
| Subtítulos | Grandes, encima del objeto | Secundarios, abajo, en pastilla |
| Contorno | Casco invertido (irregular) | Tinta por posproceso (silueta y aristas internas) |

## Evaluación (autoevaluación; falta la revisión humana)
| Criterio (peso) | 1 · Desmontaje | 2 · Disparo | 3 · Estadio |
|---|---|---|---|
| Modelado y detalle (20) | 14 | 13 | 12 |
| Animación (25) | 17 | 17 | 13 |
| Dirección de arte (20) | 14 | 14 | 13 |
| Cámara (15) | 10 | 11 | 11 |
| Explicación (15) | 13 | 13 | 9 |
| Identidad SF (5) | 5 | 5 | 5 |
| **Total** | **73 · 🔴** | **73 · 🔴** | **63 · 🔴** |

Con la misma tabla, el piloto anterior queda en unos 50. Hay una mejora clara, pero **ninguna prueba llega al verde (90) ni al amarillo (75)**.

## Qué falta y por qué (auditoría del motor)
1. **Modelado:** el futbolista, el botín y el estadio están armados en código con formas sencillas. La referencia usa modelos hechos a mano, con caras, manos, pliegues y estructura metálica. En código no se llega a ese nivel en un tiempo razonable.
2. **Render:** en la nube no hay GPU. Three.js tarda unos 2 s por cuadro con el posproceso. Blender sí se instaló aquí (`bpy` 5.0.1), pero **EEVEE no arranca sin GPU**, y Cycles en CPU tardó 16 s por cuadro a 540 × 960. A 1080 × 1920 serían más de 1 min por cuadro, unas 10 h por 20 s. Con GitHub Actions pasa lo mismo: no hay GPU.
3. **Animación de personajes:** una patada creíble necesita un esqueleto con poses de captura o hechas por un animador. Las 8 poses clave que se programaron se ven rígidas.

## Propuestas de mejora (para llegar a verde)
1. **Blender con EEVEE en la Mac de Alberto (chip M) como motor de render**, con materiales toon (Shader to RGB) y líneas (Line Art o Freestyle). Yo escribo los scripts `bpy` que arman cada escena desde el mismo JSON de la historia, y la Mac renderiza, como ya se hace con chatterbox o `producir.py`. Antes de comprometerse hay que medir el tiempo por cuadro en su Mac.
2. **Biblioteca de modelos originales (o con licencia comercial):** balón por capas, botín, futbolista con esqueleto, portería, estadio modular, cámara del VAR, césped por capas. Lo más eficiente es encargar los modelos base a un modelador 3D (hay que cotizar) y que yo los anime y automatice. Las licencias tienen que permitir uso comercial en redes.
3. **Animación del futbolista:** esqueleto estándar con poses de patada, pase, tiro libre y recepción, hechas por el modelador o con animaciones de licencia comercial.
4. **Mientras tanto,** el motor v2 sirve para gráficos técnicos sencillos (cortes y desmontajes de objetos), no para el nivel de la referencia.
5. **Narración:** ElevenLabs desde GitHub o la Mac, con la regla de créditos actual.

La prueba IR del elevador quedó con el modelo v2 (edificio con fachada de vidrio, rieles en T, polea con canales, motor con aletas), pero no se renderizó: se dio prioridad a las tres pruebas de SF que pidió Alberto.
