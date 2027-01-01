# Señor Fútbol · Series en Remotion: «El Debate de Señor Fútbol» y «Leyendas de la Liga MX»

> Pedido de Alberto (31 dic 2026): dos series **adicionales** a la programación (no quitan ni mueven nada de SF 4.0 ni de SF Series).
> Decisiones de Alberto ese día: analistas **hechos en código** con voces gratis (no avatares de pago) · fotos **solo con licencia libre** (Wikimedia Commons CC/dominio público con crédito en pantalla); si no hay, sin foto · **1 episodio por semana de cada serie**.
> Motor: `engine/build_remotion.py` + plantillas Remotion en `remotion-sf/` (licencia gratuita de Remotion para personas y empresas de hasta 3 empleados: Alberto entra ahí). Costo: $0.

## Calendario
| Serie | Día y hora (Cd. Juárez) | Duración | Corrida que lo produce |
|---|---|---|---|
| El Debate de Señor Fútbol | **martes 20:30** | 60–90 s | tarea «SF Remotion · El Debate» (martes 11:43) |
| Leyendas de la Liga MX | **jueves 20:30** | 60–90 s | tarea «SF Remotion · Leyendas» (jueves 11:23) |

Primeros episodios (hechos el 31 dic): `episodios/2027-01-05-debate-cruz-azul-tri.json` (mar 5 ene) y `episodios/2027-01-07-leyendas-cardozo.json` (jue 7 ene).

## Cómo se hace un episodio
1. Tema: **Debate** = la polémica más fuerte de la semana de Liga MX (o de los 8 temas de SF 4.0) con datos verificables; **Leyendas** = un jugador histórico de la Liga MX que no se haya hecho (revisa `episodios/`). Lista de ideas al final.
2. Investiga: cada número, fecha, título y hecho con **2 fuentes confiables** (sección 7 de `SF-4.0.md`); lo que no coincide no se usa. Declaraciones textuales solo si 2 medios las citan igual; si no, no hay frase. Hechos y opiniones separados (en el Debate las opiniones son de los personajes; los datos que dicen son reales).
3. Escribe `episodios/<AAAA-MM-DD>-debate-<tema>.json` o `-leyendas-<jugador>.json` (esquema en el docstring de `engine/build_remotion.py`; copia la estructura de los ejemplos). Números con letra en `say`; `cc` los cambia por dígitos en los subtítulos.
4. `python3 engine/build_remotion.py episodios/<id>.json --preview` y revisa `salida/<id>/revision.png` y `portada.jpg` con Read (nada cortado ni encimado, cifras iguales a las fuentes, duración 60–90 s; el script avisa si se sale). Corrige y repite.
5. `python3 engine/build_remotion.py episodios/<id>.json` (≈ 7–11 min en la nube) → `salida/<id>/<id>.mp4`, `portada.jpg`, `post.txt`, `textos.md` (Facebook, TikTok, YouTube Shorts, pregunta y fuentes). Revisa 4 cuadros del MP4 con Read.
6. Publica: sube el MP4 y la portada a la rama `videos` (`sf-series/<id>.mp4`, `sf-series/<id>-portada.jpg`; git worktree), comprueba la liga raw con curl, y `facebook_organic_create_video_post` (cuenta 325163200942174) con `title` = `titulo_video`, `description` = post.txt, `scheduled_publish_time` = día de la serie 20:30 Juárez (= 03:30Z del día siguiente) e **`is_ai_generated: true`**. Comprueba, escribe `cola/estado/<id>.json` («completo», redes.facebook {ok, id, programado, via windsor}), anota en el control del día y en la hoja Temario (H = «Auto (SF Remotion)»), commit y push (los MP4 no van a `main`).
7. Mensaje final: hora, tema, fuentes, link y «📥 Para subir a TikTok / YouTube Shorts» con la liga raw del MP4 y los textos de `textos.md` en bloque de código.

## El Debate de Señor Fútbol
- **Elenco fijo** (`remotion-sf/elenco.json`, no se cambia): **Nacho Arredondo** (A, «el apasionado», directo y polémico; voz es-MX-JorgeNeural +9 %, −3 Hz; saco azul marino, barba) y **Regina Saldívar** (B, «la analista», estratégica y con estadísticas; voz es-MX-DaliaNeural +4 %; saco vino, lentes). Personajes ficticios originales: no imitan a periodistas reales. Ninguno tiene siempre la razón: alterna quién «gana» el argumento de la semana.
- Estudio propio de SF (pantalla LED «EL DEBATE», escritorio con la marca, micrófonos), cintillos con nombre y rol la primera vez que habla cada uno, cámaras: `general`, `cerca` (primer plano del que habla), `medio`, `reaccion` (corte al que escucha), `dividida` (pantalla partida en los choques) y `graf` (estudio abajo, gráfico arriba). Aviso fijo «Analistas ficticios · Video hecho con IA».
- Estructura: 0–4 s pregunta polémica (primer turno; pantalla «LA PREGUNTA DE HOY») · 4–18 postura de A · 18–32 respuesta de B (con gráfico) · 32–50 intercambio (usa `interrumpe` y `reaccion`) · 50–65 estadísticas y contraargumentos (gráfico) · 65–80 conclusión de ambos · 80–90 pregunta directa a la audiencia (`cierre`, 2 opciones).
- Español mexicano natural, frases cortas, interrupciones ocasionales, desacuerdo fuerte pero respetuoso; nada de insultos, burlas a personas, acusaciones ni apuestas.

## Leyendas de la Liga MX
- Documental vertical sin personajes: estadio de noche dibujado en código con parallax, público con flashes, luz dramática, música épica original y ambiente de estadio generados; camiseta de la época con los colores del club (sin escudos ni logos) o **foto con licencia libre** (`jugador.foto` con `src` dentro de `remotion-sf/public/`, `credito` y `licencia`; si falta algo, el script la quita). Nunca fotos de otro jugador como si fuera el protagonista, ni de agencias (Getty, Imago, Mexsport…).
- Escenas (`vis.k`): `gancho`, `retrato`, `ruta` (de dónde llegó), `linea` (línea del tiempo), `cifras` (contadores), `titulos` (copas por torneo), `legado`, `marcador` (marcador histórico), `dato`, `versus`, `lista`.
- Estructura: 0–4 s afirmación sorprendente · 4–15 presentación y orígenes · 15–35 trayectoria en México · 35–55 mejores momentos, estadísticas y campeonatos · 55–75 impacto y legado · 75–90 pregunta polémica (`cierre`). Narración apasionada (voz es-MX-JorgeNeural); aviso «Narración con voz de IA».
- Ideas (verificar todo antes): Cuauhtémoc Blanco · Jared Borgetti · Hugo Sánchez (en México) · Carlos Hermosillo · Evanivaldo Castro «Cabinho» · Christian Benítez «Chucho» · André-Pierre Gignac · Salvador Cabañas · Benjamín Galindo · Ramón Ramírez · Claudio Suárez · Jorge Campos · Óscar «Conejo» Pérez · Alberto García Aspe · Alfredo Tena.

## Límites honestos
- Los analistas son ilustraciones vectoriales animadas (boca según el volumen de la voz, parpadeo, gestos), no avatares fotorrealistas: así lo decidió Alberto para no gastar créditos. Si algún día se quiere el estilo fotorrealista, el montaje de Remotion sirve igual: solo se cambian las escenas del estudio por clips.
- En la nube, edge-tts sí tiene red; si falla, sale con kokoro y el script imprime `AVISO:` (dilo en el mensaje final).
