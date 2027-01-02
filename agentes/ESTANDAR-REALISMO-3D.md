# Estándar de realismo humano y cine 3D (pedido de Alberto, 1 ene 2027)

Vale para **toda pieza de Impulso Real o Señor Fútbol que busque realismo humano o acabado de cine 3D** (documentales `cine25d`, plantilla `cine`, `sombra`, «Así funciona 3D» y cualquier motor 3D nuevo). **No cambia** los formatos 2D aprobados (cómic, viñetas, `personas`, `papel`, `explica`, gráficas): ahí la caricatura es a propósito (regla 1: «cuando se busque realismo humano»). No modifica nada de lo programado.

## 1. Lo que pidió Alberto (texto de referencia)
- **Modelado y animación humana:** malla base humana realista, proporciones anatómicas correctas, captura de movimiento, animación esquelética, cinemática inversa, rig facial, microexpresiones, movimiento natural de ojos, sincronía labial precisa, lenguaje corporal natural.
- **Materiales y texturas:** PBR; texturas de alta resolución; mapas normal, roughness y displacement; subsurface scattering en piel; cabello, tela, madera, piedra y metal realistas; imperfecciones naturales.
- **Iluminación y efectos:** iluminación global, oclusión ambiental, ray tracing cuando sea compatible, luz de cine, sombras suaves, humo y niebla volumétricos, partículas, reflejos y sombras coherentes.
- **Simulación física:** tela, cabello, viento, movimiento físico, gravedad, inercia, colisiones, interacción natural personaje–objeto.
- **Dirección:** profundidad de campo, motion blur, corrección de color de cine, cámara natural, tracking, dolly in/out, planos general, medio, primer plano y detalle, composición profesional, continuidad entre escenas.

## 2. Reglas obligatorias (textuales)
1. Evitar personajes construidos únicamente con cilindros, cubos y esferas cuando se busque realismo humano.
2. Evitar movimientos robóticos y repetitivos.
3. Mantener la consistencia de personajes, vestuario y escenarios.
4. Respetar proporciones físicas y anatómicas.
5. Verificar la correspondencia entre la narración y las imágenes.
6. No aplicar efectos cinematográficos innecesarios a gráficos informativos.
7. Identificar las recreaciones históricas generadas con IA.
8. Reutilizar modelos, texturas, animaciones y componentes previamente desarrollados.
9. Utilizar Remotion para el montaje, subtítulos y composición; Three.js, Blender u otros motores compatibles cuando se requiera renderizado 3D avanzado.
10. Seleccionar únicamente las técnicas necesarias para cada escena, optimizando tokens, créditos y tiempos de renderizado.

## 3. Cómo se aterriza en este repositorio
| Necesidad | Herramienta (gratis, licencia apta para monetizar) | Nota |
|---|---|---|
| Malla humana realista con rig y visemas | MakeHuman / MPFB2 en Blender (los modelos exportados son CC0) → glTF | Un elenco fijo por serie, guardado en `engine/elenco3d/` y reutilizado (reglas 3 y 8). Nada de parecidos con personas reales. |
| Captura de movimiento | Base de datos de mocap de CMU (libre de uso) retargeteada en Blender; IK para pies y manos en contacto | Mixamo requiere cuenta de Adobe: solo si Alberto baja los clips en su Mac. |
| Sincronía labial | Tiempos por palabra de edge/ElevenLabs (ya los da `build_comic.py`) + Rhubarb Lip Sync (MIT) → visemas | Microexpresiones y mirada: capas de ruido suave + parpadeo y sacádicos con reglas, nunca ciclos fijos (regla 2). |
| Materiales PBR y texturas | Poly Haven y ambientCG (CC0): texturas, HDRI y modelos | Nada de texturas de bancos con derechos dudosos. |
| Tela, cabello, viento, física | Simulación de Blender horneada (CPU) | Se hornea una vez y se reutiliza. |
| Render | Ver sección 4 | |
| Montaje, subtítulos, composición | Remotion (`remotion-sf/` ya existe) | Los gráficos informativos van limpios, sin DOF, blur ni grano (regla 6). |
| Rótulo | «Recreación ilustrativa 3D»; si alguna imagen o clip sale de un generador de IA: «Recreación generada con IA» | Regla 7. |

## 4. Medición real de render (1 ene 2027, esta nube: 2 núcleos, sin GPU)
- **Blender 5.3.1 (bpy) se instala y funciona** (`pip install --break-system-packages bpy`).
- **Cycles CPU**, 1080×1920, 32 muestras + denoise, piel con SSS, niebla volumétrica y DOF: **218 s por cuadro**. Un reel de 60 s a 30 fps serían ~109 horas: **no es viable** en la nube ni en GitHub Actions (límite de 6 h por trabajo). Sirve solo para fotos fijas, portadas o planos detalle muy cortos.
- **EEVEE** no arranca sin GPU (error EGL): no se puede usar en la nube.
- **Three.js (WebGL, CPU)**, como la plantilla `cine`: ~1.3 s por cuadro → un video de 60 s ≈ 40 min. Es la vía de producción en la nube: PBR (`MeshPhysicalMaterial`, aproximación de SSS con transmisión/sheen), sombras suaves, niebla, DOF, bloom, grano y color grading en post; sin ray tracing real.
- **En la Mac de Alberto (chip M, Metal)**: EEVEE con GPU debería bajar a segundos por cuadro; falta medirlo allá antes de prometer tiempos.

Niveles por escena (regla 10): **N1** gráfico informativo plano (Remotion) · **N2** 3D en tiempo real Three.js con PBR y luz de cine (nube) · **N3** Blender EEVEE en la Mac (realismo humano completo) · **N4** Cycles solo para portadas y fotos fijas.

## 5. Revisión antes de publicar (se suma a la auditoría de siempre)
Proporciones y anatomía; que nadie camine ni gesticule en bucle visible; mismo vestuario y escenario entre tomas; que cada imagen corresponda a lo que dice la voz en ese momento; que los gráficos informativos no lleven efectos de cine; rótulo de recreación visible.

## 6. Primer destino elegido por Alberto (1 ene 2027): documentales horizontales (`cine25d`)
- **Render:** viable. El workflow `documental.yml` reparte cada documental en 20 máquinas; a ~0.7 s por cuadro sobra margen (un documental de 10 min admite hasta ~20 s por cuadro por parte dentro del límite de 6 h). Three.js con PBR, sombras suaves, GTAO, niebla volumétrica, DOF, motion blur y color grading cabe ahí.
- **Humano realista:** el cuerpo sí se puede hacer aquí. MPFB2 (MakeHuman para Blender, activos CC0) se clona de GitHub y corre con `bpy` 5.3.1: malla base, proporciones por sexo/edad/complexión, rig estándar, expresiones y visemas → exportar glTF a `engine/elenco3d/`.
- **Bloqueo (medido hoy):** la red de esta nube solo deja pasar GitHub y registros de paquetes. **No hay piel, ojos, pelo ni ropa realistas disponibles:** el paquete `makehuman_system_assets` está en files.makehumancommunity.org, y las texturas y HDRI CC0 de Poly Haven están en dl.polyhaven.org; las dos direcciones están bloqueadas (HTTP 403). Sin eso, el humano saldría como un maniquí gris, y eso rompe la regla 1.
- **Cómo se destraba (decide Alberto):** (a) permitir esos dominios en claude.ai → Settings → Capabilities (polyhaven.org, dl.polyhaven.org, files.makehumancommunity.org, ambientcg.com); o (b) que Alberto descargue en su Mac el paquete de activos de MakeHuman y las texturas de Poly Haven y los suba a Drive; la parte CC0 que se use se guarda en el repositorio para reutilizarla (regla 8).
- **Mientras tanto** los documentales programados siguen en `cine25d` como están (personajes 2D aprobados). Nada de lo calendarizado cambia hasta que Alberto apruebe un piloto de ~20 s con el humano realista.

## 7. Primera prueba (2 ene 2027): `prueba-realista-ingeniero-1981`
- Motor nuevo `engine/realista/` (guía `engine/realista/LEEME.md`) y workflow «Toma realista (render)». Toma de 10 s, 1920×1080, 24 fps, Cycles con 20 muestras y denoise: **≈ 111 s por cuadro por máquina en GitHub; 24 máquinas → ≈ 45 min en total**. Un documental completo así no cabe: el realismo se reserva para tomas clave (10–30 s) y el resto sigue en el motor del documental.
- Lo que ya funciona: malla anatómica CC0, piel con SSS, pelo de hebras, ojos que miran, parpadeo, respiración, IK de brazos, luz de cine, niebla volumétrica, DOF, motion blur y rótulo de recreación.
- Brechas antes de usarlo en un documental: la ropa sigue pegada al cuerpo (falta simular tela o usar prendas modeladas), la piel todavía se ve de CG (faltan texturas fotográficas CC0), no hay mocap ni sincronía labial en esta toma, y el decorado es sencillo.
