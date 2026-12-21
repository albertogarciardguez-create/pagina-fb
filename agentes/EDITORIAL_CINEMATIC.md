# Sistema editorial — CINEMATIC-2.5D-LONG (propuesta del 21 dic 2026, se activa cuando Alberto apruebe el piloto)

## Calendario (hora de Ciudad Juárez)
| Día | Qué | Canal |
|---|---|---|
| Lunes | Investigación semanal + informe ejecutivo + calendario | ambos |
| Miércoles 7:00 p. m. | Documental horizontal 8–10 min | Impulso Real (YouTube) |
| Domingo 6:00 p. m. | Documental horizontal 8–10 min | Señor Fútbol (con apoyo de Impulso Real) |
Los reels verticales diarios siguen igual. Cada documental lleva 3 verticales: avance (antes), escena destacada (día del estreno) y curiosidad (después).

## Mezcla mensual
40 % actualidad y tendencias verificadas · 30 % interés permanente · 20 % controversias o misterios documentados · 10 % experimentos creativos.

## Investigación de cada lunes
1. Google Trends, YouTube y conversación en redes (solo herramientas gratuitas: WebSearch; vidIQ solo si Alberto autoriza créditos).
2. Estadísticas de los canales (Windsor.ai/YouTube Studio si hay acceso).
3. 20 temas candidatos → puntuación /100: interés 20 · título y miniatura 20 · capacidad narrativa 15 · retención 15 · adaptación a 2.5D 10 · actualidad 10 · originalidad y confiabilidad 10. Umbral 85. Cada puntuación con evidencia.
4. Elegir los 2 documentales de la semana; banco editorial ≥ 30 temas en `agentes/banco_editorial.md`; no repetir sin enfoque nuevo.

## Retroalimentación (24 h, 72 h, 7 días)
Vistas, CTR, retención a 30 s, duración media, % visto, suscriptores, comentarios, horas de reproducción y costo. Comparar solo con videos del mismo formato y canal.
🟢 Escalar · 🟡 Optimizar · 🔴 Rediseñar/suspender · 🔵 Prueba experimental · ⚪ Esperar datos.
Nunca inventar estadísticas; nada se publica sin pasar control de calidad y verificación.

## Limitación técnica conocida
Render en la nube ≈ 0.7 s/cuadro: un documental de 9 min ≈ 3 h en una sola corrida. Opciones: (a) renderizar en la Mac de Alberto con `python3 engine/build_diorama.py`, (b) producir en la nube por partes (actos de ~3 min) y unir con ffmpeg, (c) GitHub Actions como los reels de plastilina.
