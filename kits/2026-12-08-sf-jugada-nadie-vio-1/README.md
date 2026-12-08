# Señor Fútbol · La jugada que nadie vio #1 — “El error defensivo que casi nadie ve”

**Video:** `salida/2026-12-08-sf-jugada-nadie-vio-1/2026-12-08-sf-jugada-nadie-vio-1.mp4` (lo regenera el comando de abajo) · 1080×1920 · 30 fps · H.264 + AAC · **42 s**
**Proyecto editable:** `diorama/2026-12-08-sf-jugada-nadie-vio-1.json` (guion, posiciones, flechas, zonas y cámaras) + plantilla `engine/iso.html` (motor 3D en Canvas, tema `"esmeralda"`).
**Portada:** `portada.jpg` · **Subtítulos:** `subtitulos.srt`

```bash
python3 engine/build_diorama.py diorama/2026-12-08-sf-jugada-nadie-vio-1.json --preview   # hoja de revisión
python3 engine/build_diorama.py diorama/2026-12-08-sf-jugada-nadie-vio-1.json             # MP4 final
```

Es una **recreación ilustrativa** (no reproduce un partido real), así que no lleva datos ni fuentes que verificar. Todo es original: cancha y jugadores dibujados en código, música y efectos generados por el motor, voz es-MX-JorgeNeural, sin escudos, logos, fotos ni clips de terceros.

## Guion y storyboard

| # | Tiempo | Cámara | Lo que se ve | Voz |
|---|---|---|---|---|
| 1 | 0–4.5 s | Aérea (74°) que baja a 60° y se acerca | Línea de 4 de negro; el central derecho sale y se ilumina en rojo el **ESPACIO** detrás. Gancho en etiquetas desde el cuadro 0. | “Un solo movimiento puede destruir una defensa completa.” |
| 2 | 4.5–12.6 s | 58°, media cancha | Banda verde **LÍNEA DE 4**; el balón circula del 8 al 10, que conduce; anillo sobre el central. | “Observa esta defensa. Parece perfectamente organizada… pero todo cambia cuando un jugador abandona su posición.” |
| 3 | 12.6–19.5 s | Acercamiento | El central sale a presionar (flecha roja, etiqueta **SALE SOLO**), **EN PAUSA**, zona roja **ESPACIO**. | “Cuando sale a presionar sin coordinación… aparece un espacio que el delantero puede aprovechar.” |
| 4 | 19.5–27.7 s | Travelling hacia el área | Desmarque del 9 (flecha curva), pase al espacio del 10, remate: **GOL**. | “El atacante no necesita superar a toda la defensa. Solo necesita detectar ese espacio… antes que los demás.” |
| 5 | 27.7–34.6 s | Media cancha | La misma salida, pero el otro central y los laterales se cierran: zona verde **CERRADO** (con cobertura). | “Por eso defender no es solamente marcar jugadores. También es controlar los espacios.” |
| 6 | 34.6–42 s | Cierre de marca | “¿De quién fue el error?” · DEL DEFENSOR / DE TODO EL EQUIPO · logo + SÍGUENOS. | “¿El error fue del defensor… o de todo el equipo?” |

## Tres ganchos alternativos
1. “Tu defensa estaba perfecta… <em>hasta este paso</em>” 
2. “Este espacio rojo <em>vale un gol</em>”
3. “El central hizo lo correcto… <em>y por eso perdieron</em>”

(Se cambia en `"gancho"` del JSON; máx. 7 palabras.)

## Textos para publicar

**Facebook**
> Un solo movimiento puede destruir una defensa completa.
>
> El central sale a presionar sin coordinación… y deja el espacio que el delantero estaba esperando. Defender no es solo marcar jugadores: es controlar los espacios.
> (Recreación ilustrativa, no es un partido real.)
>
> ¿El error fue del defensor o de todo el equipo?
>
> #Futbol #TacticaFutbol #SeñorFútbol

**Instagram**
> El error defensivo que casi nadie ve. ¿Fue del defensor o de todo el equipo?
>
> #Futbol #TacticaFutbol #SeñorFútbol

**TikTok**
> El error defensivo que casi nadie ve… ¿del defensor o de todo el equipo? #Futbol #TacticaFutbol #Defensa #SeñorFútbol

**YouTube Shorts**
- Título: El error defensivo que casi nadie ve #Shorts
- Descripción: Un central sale a presionar sin coordinación y abre el espacio para el delantero. Defender también es controlar los espacios. Recreación ilustrativa. #Futbol #TacticaFutbol #Defensa

## Control de calidad (después de corregir)

| Criterio | Nota | Qué se corrigió |
|---|---|---|
| Impacto visual | 8 | Tema nuevo “esmeralda” (cancha verde esmeralda, estadio negro con reflectores blancos); jugadores más grandes (`esc` 5.2) y cámaras más cerradas. |
| Originalidad | 9 | Todo dibujado en código, sin material de terceros. |
| Claridad táctica | 8 | Se quitaron etiquetas que se encimaban (“LO VE”, “CUBRE”); un concepto por escena. |
| Precisión futbolística | 9 | Concepto estándar (salida del central sin cobertura → espacio a la espalda; la cobertura lo cierra). |
| Calidad de animación | 7 | Motor 2.5D isométrico; no es 3D realista con luces dinámicas. |
| Ritmo narrativo | 8 | Gancho en el cuadro 0, cambio visual cada 2–3 s, 42 s. |
| Potencial de retención | 7 | El gol llega a la mitad (re-gancho); la escena 5 podría ser más corta. |
| Capacidad de debate | 8 | Pregunta A/B sin respuesta obvia. |

## Diez ideas para los siguientes videos
1. **La jugada que nadie vio:** el lateral que no cierra y deja el segundo palo libre.
2. **La jugada que nadie vio:** por qué el delantero “no hace nada”… y arrastra a dos centrales.
3. **La jugada que nadie vio:** el pase atrás que rompe una presión de 3.
4. **¿Qué pasaría si…?** se jugara con 10 contra 11 desde el minuto 1 (hipotético, cómo se reacomodan).
5. **¿Qué pasaría si…?** no existiera el fuera de lugar (hipotético: dónde se pararían los delanteros).
6. **Fútbol explicado en un minuto:** el fuera de lugar en 5 dibujos (regla 11 del IFAB, verificada).
7. **Fútbol explicado en un minuto:** qué es el “tercer hombre” y por qué lo usan todos los equipos grandes.
8. **Historias del minuto 90:** una remontada real de Liga MX contada con marcador animado (verificada con 2 fuentes).
9. **El debate de Señor Fútbol:** ¿línea de 4 o línea de 3? Ventajas de cada una en la misma jugada.
10. **El debate de Señor Fútbol:** ¿presionar arriba o esperar atrás? La misma jugada con las dos decisiones.

## Sistema reutilizable (para el siguiente episodio)
1. Copia `diorama/2026-12-08-sf-jugada-nadie-vio-1.json` con el nuevo id.
2. Cambia `say`, `tag`, las posiciones (`team`/`rival`, coordenadas 0–100: `y` 0 = portería de arriba), las flechas (`pass`, `run`, `press`), zonas (`red`/`green`), `pausa` y las cámaras (`cam`/`cam2`).
3. Deja `"tema": "esmeralda"` (esta serie), `"cancha": "f11"` y `"esc": 5.2`. Equipo que defiende `eq: "k"` (negro), atacantes `eq: "w"` (blanco), portero `po`.
4. Preview → revisa `salida/<id>/revision.png` y `cuadro0.jpg` → render.
5. Para publicarlo: `cola/<id>.json` con `"motor": "diorama"` (ver `agentes/AGENTES.md`).
