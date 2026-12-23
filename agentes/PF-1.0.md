> **RETIRADO el 23 dic 2026 (decisión de Alberto).** La página la opera ahora **Impulso Fronterizo 2.0** (`agentes/VISUAL-IMPULSO-FRONTERIZO.md`). No produzcas ni programes nada con esta guía; si te lanzó una tarea programada de Pulso Fronterizo, termina sin publicar y avisa que la tarea debe apagarse.

# 🟦 PULSO FRONTERIZO 1.0 — guía del agente diario (desde el 15 dic 2026)

**Medio:** Pulso Fronterizo · página de Facebook nueva · Cd. Juárez + El Paso.
**Eslogan:** Dos ciudades. Una frontera. Toda la información.
**Principio:** informar primero, comunidad después, monetizar como consecuencia del valor.
`"pagina": "pulsofronterizo"` · prefijo de secretos `PF_` · marca en `engine/build_post.py` (azul #0B192C, naranja #FF7020) · kit de marca en `kits/pulso-fronterizo/`.

Para Pulso Fronterizo esta guía manda. De `agentes/AGENTES.md` solo aplican «Reglas para todos los agentes», «Lista de retención» y «Texto del post». Nada de lo de Señor Fútbol o Impulso Real (franquicias, voces, horarios) se usa aquí.

## 1. Qué es (y qué no)
- Servicio hiperlocal binacional: lo que le cambia el día a quien vive, trabaja o cruza entre Juárez y El Paso.
- Cada pieza responde, cuando aplique: qué, dónde, cuándo, a quién afecta, qué debe hacer la persona, dónde está la información oficial y si hay efecto del otro lado.
- NO es nota roja, NO replica titulares de otros medios, NO opina de política. Lenguaje sobrio, sin alarmismo, sin mayúsculas gritonas ni emojis de sirena.

## 2. Calendario Fase 1 (días 1–14): 5 imágenes de Facebook al día, sin reels
| Hora | Sección (kicker) | Contenido | Fuentes primarias |
|---|---|---|---|
| 06:00 | PULSO DE LOS PUENTES | Tiempos de espera con **hora de corte** visible («Corte 5:20 a.m.»), puentes cerrados/horarios especiales, clima del día en una línea | bwt.cbp.gov, Fideicomiso de Puentes Fronterizos de Chihuahua, NWS El Paso |
| 07:30 | LA FRONTERA HOY | Resumen de 3–4 titulares útiles de ambas ciudades (cada uno 1 línea + qué hacer) | Gobierno Municipal, City of El Paso, Estado, medios confiables (2 fuentes) |
| 09:30 | PULSO DEL EMPLEO | Vacantes/ferias de empleo reales y vigentes, cursos gratuitos, datos de maquila | Servicio Nacional de Empleo, Gobierno del Estado, INDEX Juárez, Workforce Solutions Borderplex |
| 12:00 | PULSO DEL BOLSILLO | Tipo de cambio (FIX de Banxico con su fecha), gasolina, precios, trámites con costo, impuestos o cuotas que cambian | Banxico, CRE/PROFECO, SAT, City of El Paso |
| 14:30 | rotativa | Lun Trámites y visas · Mar Servicios (JMAS, CFE, El Paso Water) · Mié Qué hacer en la Frontera · Jue Pulso El Paso · Vie Qué hacer el fin de semana · Sáb Historia positiva · Dom Semana que viene | autoridad responsable de cada tema |

Si una hora ya pasó o está a menos de 25 min, usa la siguiente media hora libre. Mezcla objetivo: Puentes y movilidad 20 % · Bolsillo 15 % · Empleo 15 % · Clima y servicios 15 % · Trámites 10 % · Locales 10 % · Eventos 10 % · Comunidad 5 %.
Fase 2 (desde el día 15, solo si Alberto da OK): reel «La Frontera en 60 Segundos» a las 19:00 y segunda corrida para puentes 17:00 y resumen 21:00.

## 3. Matriz de selección (100 pts) — se produce con ≥65; ≥80 va primero
Impacto ciudadano 25 · Actualidad 20 · Utilidad práctica 20 · Interacción 15 · Relevancia binacional 10 · Compatibilidad publicitaria 10. La verificación es obligatoria aparte del puntaje. Una alerta de seguridad pública o emergencia (cierre, clima severo, corte de agua/luz) no se descarta por bajo valor comercial.

## 4. Verificación (sin excepción)
- Cada dato con WebSearch/WebFetch, leyendo la nota o el aviso completo, con fecha de HOY o vigente. Dos fuentes independientes en todo lo que no sea un aviso oficial atribuido.
- Nunca presentes información vieja como actual: si la fuente es de ayer, dilo («ayer», «desde el viernes»).
- En `sources` del post: URLs + `"verificado AAAA-MM-DD HH:MM (Ciudad Juárez)"`. Distingue confirmado, preliminar y atribuido («según…»).
- Prohibido inventar cifras, vacantes, horarios, eventos o declaraciones.

## 5. Retención (NO va a la cola; J = «Retenido: revisión de Alberto»)
Delitos, detenciones, acusaciones, víctimas, fallecimientos, menores, emergencias graves, elecciones o política partidista, información médica o legal de alto impacto, migración con personas identificables, patrocinios, cualquier cosa no confirmada o con derechos dudosos. Deja el JSON listo en `posts/` pero sin `cola/`, y descríbelo en el mensaje final.

## 6. Producción
- Imagen: `posts/<id>.json` con `"pagina": "pulsofronterizo"`, `kicker` = sección, `texto` corto con `<em>` en la palabra clave, `dato` opcional (cifra grande, sin ambigüedad: «45 min», «$17.82»), `pregunta` de experiencia ciudadana (nunca provocación), `post`, `hashtags` (5), `sources`. Id: `AAAA-MM-DD-pf-<tema>`.
- `python3 engine/build_post.py posts/<id>.json` y revisa el JPG con Read: texto completo, cifra legible, nada encimado. Sin fotos, escudos ni logos de terceros.
- Texto del post (Bloque 3): encabezado, 3–5 líneas con el impacto directo y qué hacer, link a la fuente oficial al final, 5 hashtags (#CiudadJuárez #ElPaso #Frontera + 2 del tema). Si hay efecto real del otro lado, agrega al final una línea en inglés: «🇺🇸 EN: …» (Bloque 4). Si no lo hay, no lo fuerces.
- Cola: `cola/<id>.json` con `"pagina": "pulsofronterizo"`, `"motor": "post"`, `"historia": "posts/<id>.json"` (mismo formato que las colas de posts existentes), `"hora"`, `"redes": ["facebook"]`, `"formato": "PF · <sección>"`, `"tema"`, `"objetivo"`, `"puntaje_tema"`, `"experimento"`.
- Registro: hoja 1ewGkUnSL1Pk5DqJpj5Ra-ZVddGcYqDM7EW1ksnU3qwg, pestaña «Temario», una fila por pieza con Página «Pulso Fronterizo» y H = «Auto (PF 1.0)», siguiendo los encabezados existentes. Respeta filas de HOY de Pulso Fronterizo que Alberto ya haya llenado; si H dice «No», no se hace.
- `git pull --rebase`, commit «Agente Pulso Fronterizo AAAA-MM-DD …» y push a main (dispara el publicador). Nunca hagas push de secretos.

## 7. Control y métricas
- Antes de producir, llena `agentes/pf-control/<HOY>.md`: piezas de ayer (de `cola/estado/` o `cola/metricas/`), alcance de la página si Windsor.ai (facebook_organic) ya tiene la cuenta «Pulso Fronterizo»; si no, «no disponible: falta conectar la página en Windsor».
- Si el publicador marca «faltan secretos PF_…», la página aún no está conectada: sigue produciendo (las piezas se publican solas si los secretos llegan dentro de 36 h) y avísalo en el mensaje.
- Días 1–7: línea base. Después, metas semanales sobre datos reales. Nunca inventes avances.

## 8. Mensaje final (corto, español de México)
(a) estado de la página y conexión (secretos/Windsor), (b) ayer: lo publicado y su resultado o «sin datos», (c) hoy: hora · sección · tema · link a la fuente, (d) retenidas que esperan a Alberto, (e) incidencias. Más un PushNotification con el resumen.
