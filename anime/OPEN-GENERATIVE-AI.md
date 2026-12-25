# Dibujos gratis para el formato anime con Open-Generative-AI (pedido de Alberto, 25 dic 2026)

Open-Generative-AI (github.com/Anil-matcha/Open-Generative-AI, licencia MIT, ~40 mil estrellas) tiene dos caminos:
- **Nube (Muapi):** pide llave y cobra por uso. **No lo usamos.**
- **Local, gratis, en la app de escritorio:** motor `sd.cpp` incluido (SD 1.5, SDXL, Z-Image). En una Mac con chip M usa la GPU (Metal). Z-Image pide **16 GB de RAM**; con 8 GB usa SD 1.5. **Video local no funciona en Mac** (Wan2GP pide tarjeta NVIDIA/AMD): el movimiento lo pone nuestro motor (cámara, cámara lenta, flash, temblor, líneas).

Desde la nube de Claude no se puede correr (no hay GPU y Hugging Face está bloqueado), así que los dibujos se hacen en la Mac de Alberto y el resto lo hace el agente.

## Pasos (Alberto, una vez por video)
1. Instala la app de escritorio para macOS (Apple Silicon). La primera vez macOS la bloquea porque no está notarizada: Configuración → Privacidad y seguridad → «Abrir de todos modos».
2. En la app elige el motor local `sd.cpp` y descarga el modelo **Z-Image Turbo** (o SDXL / SD 1.5 si tienes 8 GB). No metas ninguna llave de API.
3. Abre `salida/<id>/prompts-<id>.md` (te lo manda el agente): primero las hojas de personaje y después una imagen por toma, en formato 16:9, con el prompt tal cual.
4. Guarda cada imagen con su nombre (`t01.png`, `t02.png`…) en Google Drive, carpeta **«SF Anime / <id>»**.
5. Avísale al agente (o espera su siguiente corrida): descarga las imágenes, arma el video con `engine/build_anime.py`, lo revisa y lo programa por Windsor.

## Reglas que no cambian
- Sin escudos, patrocinadores ni marcas (si sale alguno, se vuelve a generar).
- Jugadores reales solo como personajes inspirados (dorsal, peinado, colores), no retratos; el post dice «Recreación animada con personajes inspirados».
- A la estrella real no se le ponen frases inventadas: hablan personajes genéricos (comentarista, aficionado).
- Datos con 2 fuentes en `sources`. Temas solo de Premier, Champions, Liga MX, Real Madrid, Barcelona, PSG, Cristiano y Messi.
