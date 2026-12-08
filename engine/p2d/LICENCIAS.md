# Registro de licencias — plantilla "personas" (y "sombra")

| Recurso | Dónde | Origen | Licencia / uso comercial |
|---|---|---|---|
| Personajes, poses, caras, escenarios, utilería, carnero de Impulso Real | `engine/p2d/*.js`, `engine/personas.html` | Dibujados en código para este proyecto (no copian ningún personaje ni recurso de los videos de referencia) | Propios de Alberto García. Uso comercial sí. |
| Logo de Señor Fútbol y logo de Impulso Real | `engine/assets/*.png` | Marca de Alberto | Propios. |
| Montserrat (ExtraBold, SemiBold, Regular) | `engine/fonts/` | Google Fonts | SIL Open Font License 1.1: uso comercial sí. |
| Música (capas "foso", "menor", "mayor") | `engine/build_diorama.py` (`mezcla`) | Sintetizada con numpy en cada render | Propia. Uso comercial sí. Sin Content ID de terceros. |
| Efectos (tick, papel, sello, tambor, campana, piedra, rugido…) | `engine/build_diorama.py` (`sfx_sig`) | Sintetizados en código | Propios. Si se agrega un archivo en `diorama/sonidos/`, anotar aquí su licencia. |
| Three.js r149 (solo plantilla "sombra") | `engine/vendor/three.min.js` | threejs.org | MIT: uso comercial sí. |
| Voz Kokoro (`em_alex`, respaldo local) | `kokoro-onnx` + modelo Kokoro-82M | hexgrad/Kokoro-82M | Modelo Apache 2.0: uso comercial sí. Funciona sin internet. |
| Voz Microsoft (`es-MX-JorgeNeural`, `es-MX-DaliaNeural`) por `edge-tts` | `engine/voces.py` | Servicio de lectura en voz alta de Microsoft Edge | La librería es LGPL/MIT, pero el servicio de voz es de Microsoft y no publica una licencia que autorice el uso comercial. **Riesgo:** para monetizar sin dudas, usar Kokoro, Piper (voces MIT/CC) o ElevenLabs con plan que incluya licencia comercial. |
| Voz ElevenLabs (Edgardo) | `engine/voces.py` | API de ElevenLabs (plan de Alberto) | Los planes de pago incluyen licencia comercial. Gasta créditos. |
| Playwright, FFmpeg, numpy, Pillow | sistema | — | Apache 2.0 / LGPL / BSD / HPND: herramientas, no aparecen en el video. |

Regla: cualquier recurso nuevo (sonido, pista, fuente, imagen) se agrega a esta tabla antes de publicarlo.
