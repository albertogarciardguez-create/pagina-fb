# Marca personal de Alberto García (LinkedIn / Facebook personal)

Infografías 1080×1350 (se exportan a 2160×2700) en azul marino y dorado, con pie "Alberto García · Director Comercial · Consultor en estrategia comercial — ¿Hablamos?".

    python3 engine/build_infografia_ag.py personal/ejemplos/<archivo>.json   # -> salida/<id>/<id>.png

- Noticia del día: `ejemplos/2026-12-02-ag-noticia-ia-carrito.json` (pasos + datos + lectura + fuente). Cada dato sale de la nota.
- Post de consultoría (los lunes): `ejemplos/ag-consejo-fugas-de-margen.json` (tarjetas 2×2) y `ejemplos/ag-consejo-junta-30-minutos.json` (agenda + reglas).
- Bloques: pasos, datos, lectura, tarjetas, agenda, reglas, frase, pregunta. Esquema e íconos en el docstring del script.
- Si el texto no cabe, el script reduce el cuerpo hasta 84 %; si aun así no cabe imprime AVISO y sale con código 3: recorta texto.
- Contenido siempre original: nada copiado de otros consultores ni sus marcas.
