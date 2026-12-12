# Señor Fútbol — línea base y auditoría inicial (12 dic 2026)

Fuente: `cola/metricas/publicaciones.json` y `seguidores.json` (API de Meta, medidos el 12 dic 08:54). Datos desde el 19 nov 2026 (no hay 90 días). Todo es **Facebook orgánico**; IG, YouTube y TikTok de SF nunca han publicado (faltan secretos), así que no hay datos de esas redes.

## Lo que no se pudo ver (permisos que faltan)

| Dato | Estado | Qué hace falta |
|---|---|---|
| Nivel, desafíos, requisitos, Estado de la cuenta, restricciones, Monetización (Panel profesional) | **Sin acceso** | Capturas en Drive «SF Panel profesional», o «Requerir esta computadora» + Claude in Chrome, o Alberto lo revisa |
| Alcance, visitas al perfil, seguidores perdidos por día, retención por segundo | Sin acceso | Conectar la página en Windsor.ai (`facebook_organic`) y añadir ese conector a la tarea del agente SF |
| Métricas de las 33 imágenes | **Medición rota** hasta hoy (se medían como video → siempre 0). Arreglado en `engine/metricas.py` el 12 dic; las de los últimos 14 días se vuelven a medir | – |
| Costos | Claude: no visible desde la tarea. ElevenLabs: plan Starter (45 videos/mes); la llave no está en GitHub, así que hoy no se gasta. Voz edge, plantillas y GitHub Actions: $0 | Alberto: costo mensual de Claude y ElevenLabs |

## Números (Facebook, reels)

| Periodo | Publicaciones | Reproducciones | Mediana | Máximo | Reacciones | Comentarios | Compartidos | Seguidores nuevos (atribuidos a reels) |
|---|---|---|---|---|---|---|---|---|
| Últimos 7 días (5–11 dic) | 14 reels | 36 | 3 | 5 | 3 | 0 | 0 | 0 |
| 19 nov–11 dic | 50 reels + 33 imágenes | 105 (solo reels) | 2 (reels) | 10 | 12 | 0 | 2 | 0 |

Seguidores de la página: **1,633 (19 nov) → 1,615 (12 dic) = −18**.

## Por formato (reels, mediana de reproducciones · segundos vistos de promedio)

| Grupo | Formatos |
|---|---|
| A · arriba del resto (aún con muy pocas vistas) | Leyenda (3.5 · 5 s), Leyenda 2D (3 · 29 s), Cuadrícula (3 · 29 s), Explica 3D (3 · 20 s), Debate/Top (2.5 · 32 s), Arma tu Once (3 · 7 s) |
| B · promedio | Liguilla (2 · 5 s, 11 piezas), Polémica (2 · 2 s), Trivia (2 · 6 s), Liguilla 2D (2 · 19 s), Jugada 3D (2 · 11 s) |
| C · abajo | Pizarra F7 (1.5), Pizarra 2D (1), Noticia (1 · 22 s), El día que… (1), Polémica 2D (0) |

Lectura honesta: con medianas de 1–3 reproducciones **no hay diferencia estadística entre formatos**; lo único claro es que los formatos 2D y los juegos se ven más segundos (19–29 s contra 2–6 s de los anteriores). El problema principal no es el formato: **Facebook casi no está mostrando los reels** (una página de 1,615 seguidores con 3 vistas por reel). Por eso la primera prioridad es ver el **Estado de la cuenta** en el Panel profesional (restricciones de distribución, contenido no original, recomendaciones).

## Hora y día

13:15 da el mejor puntaje (0.5 promedio, 23 piezas) contra 19:00 (0.1, 18 piezas). Martes es el mejor día. Muestra todavía muy chica.

## Riesgo del volumen 5–8 al día

Del 27 nov al 4 dic se publicaron 6 piezas diarias y la página no creció; por eso se bajó a 2. Ahora sí se va a poder medir si las imágenes funcionan (antes no se medían). Regla de la prueba: si tras 3 días las imágenes siguen con mediana < 5 vistas y los reels bajan contra su mediana, se reduce la frecuencia (semáforo ROJO del mandato).

## Datos de página (Windsor.ai, conectado el 12 dic)

En Windsor la página aparece como **«Minuto90» (cuenta 325163200942174)**: tiene exactamente los 1,615 seguidores de Señor Fútbol. Alberto debe confirmar que es la misma página.

| Periodo | Personas alcanzadas por día (prom.) | Reproducciones de video de 3 s por día | Interacciones por día | Seguidores |
|---|---|---|---|---|
| 12–19 nov | ~376 (máx. 775 el 17 nov) | ~66 | 2.6 | 1,618 → 1,616 |
| 20–23 nov | ~30 | ~10 | 1 | 1,617 |
| 24 nov–4 dic | ~5 | ~3 | 1.2 | 1,616 → 1,615 |
| 5–11 dic | **~2** | ~3 | 0.4 | 1,615 |

**Hallazgo principal:** el alcance de TODA la página cayó ~99 % entre el 19 y el 24 nov y no se ha recuperado. No es un formato: es la página. Coincide con el arranque de los agentes (19 nov) y con el aumento de volumen (hasta 9 piezas diarias desde el 27 nov). Hipótesis por confirmar en Estado de la cuenta: limitación de recomendaciones o de distribución (contenido no original, spam o patrón de publicación). Visitas al perfil: 0 todos los días del 5 al 11 dic.
