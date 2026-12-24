# Plantilla «explicador3d» · 3D Technical Explainer con cel shading (motor alternativo)

Segundo motor para la línea «Así funciona · 3D Technical Explainer» (ver `agentes/AGENTES.md` → «ASÍ FUNCIONA» y la plantilla `tecnico`). El mismo 24 dic, otra sesión hizo la plantilla `tecnico` (pilotos cajero y balón) y esta sesión hizo `explicador3d` (pilotos elevador y balón) a partir del mismo pedido de Alberto. **Alberto decide cuál motor se queda**; mientras tanto no se produce ni se publica nada con este.

Qué hace: objetos 3D con sombreado de caricatura (3 tonos), contorno negro, vista desmontada (`explota`), corte (`corte`), mecanismos que se mueven, cámara que se desliza entre escenas, etiquetas con línea guía ancladas a piezas 3D, datos grandes, sello, subtítulos palabra por palabra al 68 % de la altura y cierre de marca. No hay personajes hablando: los protagonistas son los objetos.

```bash
python3 engine/build_diorama.py tecnico/<id>.json --preview   # voz + hoja salida/<id>/revision.png
python3 engine/build_diorama.py tecnico/<id>.json             # MP4 1080×1920 a 30 fps + post.txt
```

Motor: Three.js (copia local en `engine/vendor/three.min.js`, licencia MIT) dentro del mismo navegador sin pantalla que usan las demás plantillas. Costo: $0 y sin créditos. Voz gratis (edge); cuando se apruebe, el render final puede ir con ElevenLabs (`"tts": "elevenlabs", "tts_respaldo": "edge"`), que solo funciona en GitHub o en la Mac, no en la nube de Claude. Render en la nube: ~0.4 s por cuadro con 2 procesos.

## Historia

```json
{"id": "...", "plantilla": "explicador3d", "modelo": "elevador" | "balon", "marca": "impulso" | "senorfutbol",
 "tts": "edge", "edge_voz": "es-MX-JorgeNeural", "speed": 1.06, "pausaFrase": 0.25, "pausaEscena": 0.35, "cola": 3.0,
 "scenes": [ {...}, {"tipo": "cierre", "say": "...", "q": ["línea 1", "línea 2"]} ],
 "post": "...", "hashtags": [], "sources": [], "redes_textos": {...}}
```

Marca: `impulso` = fondo blanco cálido, acento naranja #FF6D19, Montserrat ExtraBold. `senorfutbol` = fondo carbón, acento verde lima #C4F52B, Bebas Neue, logo y «SÍGUENOS +».

## Escena

Los tiempos van con `s` (número de oración de `say`, desde 0) y `f` (fracción 0–1 dentro de esa oración), como en la plantilla «sombra».

| Campo | Qué hace |
|---|---|
| `say` | voz; números con letra |
| `cam` | `{az, el, dist, mira [x,y,z], fov}`. La cámara se desliza desde la escena anterior en 0.9 s. `corteCam: true` = corte seco |
| `cam2` | a dónde va durante la escena (`s`, `f`, `dur` opcionales) |
| `titulo` | chip(s) arriba; `\n` = otra línea. En la escena 1 se ve desde el cuadro 0 (gancho) |
| `etiquetas` | `[{t, parte, lado: i|d, dy, off [x,y,z], s, f}]`: rótulo con línea guía a una pieza |
| `dato` | `{n, l, s, f, y}`: número grande en tarjeta del color de la marca |
| `sello` | `{t, s, f, y}`: sello que cae |
| `resalta` | `["pieza", ...]`: la pieza late con el color de la marca |
| `flash` | `{s, f}`: destello blanco |
| `fuente` | texto chico abajo (dentro de la zona segura) |
| `mus`, `sfx` | igual que en diorama (`foso`, `menor`, `mayor`; `whoosh`, `golpe`, `pop`, `tick`, `piedra`, `sello`, `alarma`, `tambor`, `patada`, `resbalon`…) |

Parámetros del modelo: número o `{a, de, s, f, dur}`. Los marcados con * continúan donde los dejó la escena anterior.

- **elevador**: `explota`* (0–1, vista desmontada), `carro`* (altura de la cabina en m; el contrapeso y las poleas se mueven solos), `rompe` (1 = se corta el cable), `caida` (m que cae la cabina), `pinzas` (0–1, las mordazas se cierran sobre el riel; salen chispas), `velocidad` (el regulador gira y abre sus contrapesos), `seccion`* (corte de un cable con torones y alambres). Piezas: motor, polea, cables, cabina, contrapeso, rieles, regulador, pinzas, amortiguadores, seccion.
- **balon**: `corte`* (0–1, se va la cuña y queda el corte por capas), `gira`*, `cinta` (cinta de medir en el ecuador), `compara` y `desinfla` (cámara de látex contra butilo), `aguja` (aguja del inflador entra a la válvula), `alza`*. Piezas: cubierta, forro, camara, valvula, cinta, latex, butilo.

## Modelo nuevo

En `engine/explicador3d.html`, `MOD.<nombre> = () => { …construye con caja/cil/malla y toon(color)…; pieza('nombre', obj); return (i, t) => { …usa val(i, t, 'param', def, carry)… } }`. El contorno sale solo con `malla(..., e)` (grosor en metros). Todo se calcula en función de `t`, así cualquier cuadro se renderiza suelto. Las proporciones pueden exagerarse para que se lean (capas del balón), pero **ninguna pieza ficticia se presenta como real**: lleva «Ilustración simplificada».

## Reglas editoriales

- Cada afirmación importante tiene su demostración en pantalla (pieza que se mueve, corte, dato).
- Gancho visual en 0–3 s; misterio 3–10 s; desmontaje y mecanismo 10–45 s; descubrimiento 45–80 s; cierre con pregunta natural.
- Todo dato con 2 fuentes y en `sources`; sin marcas ni logos de terceros (balón genérico).
- Duración: IR 60–80 s; SF 45–50 s mientras siga la regla de 30–45 s del Panel (se decide con Alberto).

## Por qué Three.js y no Blender o Remotion

- **Three.js en el navegador** usa el mismo flujo de render que ya tienen las otras plantillas. Es gratis, corre en la nube y en GitHub, y cada escena se escribe como datos (JSON).
- **Blender** daría mejor acabado, pero cada objeto hay que modelarlo a mano y en la nube renderiza mucho más lento. Queda como opción para piezas estrella.
- **Remotion** no hace falta: la composición, los subtítulos y la exportación ya los hace el motor.
