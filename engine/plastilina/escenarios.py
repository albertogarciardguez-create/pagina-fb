"""Plastilina · utilería (PROPS) y escenarios a escala (SETS). Cada SET arma su decorado y sus luces."""
import json, math, os, random
from mathutils import Vector
from base import *

AQUI = os.path.dirname(os.path.abspath(__file__)); PI = math.pi


# ---------- utilería: f(v, o) construye dentro del vacío v (origen en el piso/base, mirando a −Y); puede devolver una función anim(t, r) ----------
def p_escritorio(v, o):
    c = o.get("c", "madera"); w, d = o.get("w", 1.9), o.get("d", .8); caja(w, d, .08, mat(c), v, (0, 0, .70), bisel=.03)
    for x in (-w / 2 + .22, w / 2 - .22):
        caja(.36, d * .85, .70, mat("madera2" if c == "madera" else c), v, (x, 0, 0), bisel=.03)
        for z in (.12, .38):
            caja(.28, .04, .2, mat(c), v, (x, -d * .43, z), bisel=.015); bola(.022, mat("amarillo", "metal"), v, (x, -d * .47, z + .1), seg=12)


def p_mesa(v, o):
    r = o.get("r", .6); cilindro(r, .06, mat(o.get("c", "crema")), v, (0, 0, .68)); cilindro(.07, .68, mat("acero", "metal"), v); cilindro(.3, .04, mat("acero", "metal"), v)


def p_crt(v, o):
    c = mat(o.get("c", "#CDBF9C")); caja(.62, .5, .5, c, v, (0, .05, .07), bisel=.07); caja(.4, .34, .07, c, v, (0, .02, 0), bisel=.02)
    caja(.46, .04, .34, mat(o.get("pantalla", "#0E3B2C"), "luz", fuerza=o.get("f", 1.2)), v, (0, -.195, .16), bisel=.03, abollar=0)
    if o.get("t"):
        letras(o["t"], o.get("tam", .1), mat(o.get("ct", "#7CFFB0"), "luz", fuerza=5), v, (0, -.225, .30 - o.get("tam", .1) * .35), grosor=.05)
    k = caja(.6, .22, .04, c, v, (0, -.42, 0), bisel=.015)
    for a in range(10):
        for b in range(3):
            caja(.042, .042, .025, mat("#EFE6CF"), v, (-.24 + a * .053, -.48 + b * .055, .035), bisel=.008, abollar=0)


def p_maquina(v, o):
    n = mat("negro"); caja(.5, .42, .14, n, v, (0, 0, 0), bisel=.04); caja(.46, .2, .16, n, v, (0, .1, .12), bisel=.05); cilindro(.05, .56, mat("carbon"), v, (-.28, .1, .31), (0, PI / 2, 0)); caja(.3, .01, .3, mat("papel"), v, (0, .12, .30), (-.15, 0, 0), bisel=.002)
    for f in range(3):
        for k in range(8):
            cilindro(.02, .02, mat("crema"), v, (-.18 + k * .051 + f * .01, -.17 + f * .055, .13 + f * .025), seg=12)


def p_taza(v, o):
    cilindro(.07, .14, mat(o.get("c", "naranja")), v); cilindro(.058, .005, mat("cafe", "liso"), v, (0, 0, .139)); tubo([(.065, 0, .11), (.12, 0, .09), (.065, 0, .035)], .014, mat(o.get("c", "naranja")), v, res=3)
    hs = [bola(.02, mat("blanco"), v, (0, 0, .2), seg=10) for _ in range(3)] if o.get("humo") else []

    def anim(t, r):
        for k, h in enumerate(hs):
            q = (t * .45 + k / 3) % 1; h.location = (math.sin(q * 6 + k) * .03, 0, .17 + q * .28); h.scale = (math.sin(q * PI) * 1.2 + .01,) * 3
    return anim


def p_papeles(v, o):
    rnd = random.Random(o.get("n", 8))
    for k in range(o.get("n", 8)):
        caja(.21, .28, .006, mat(rnd.choice(["papel", "blanco", "crema"])), v, (rnd.uniform(-.35, .35), rnd.uniform(-.15, .15), k * .006), (0, 0, rnd.uniform(-.8, .8)), bisel=.002, abollar=.006, semilla=k)


def p_expediente(v, o):
    c = mat(o.get("c", "#C99A4B")); caja(.46, .03, .6, c, v, (0, .03, 0), bisel=.012); caja(.16, .03, .06, c, v, (-.12, .03, .58), bisel=.01); caja(.4, .02, .5, mat("papel"), v, (0, .008, .04), bisel=.005); caja(.46, .025, .58, c, v, (0, -.02, 0), bisel=.012)
    letras(o.get("t", "CASO"), o.get("tam", .1), mat(o.get("ct", "rojo")), v, (0, -.035, .28), (PI / 2, 0, 0), .12)


def p_archivero(v, o):
    c = mat(o.get("c", "#5E6B63")); caja(.6, .55, 1.35, c, v, bisel=.03); cj = []
    for k in range(3):
        g = vacio((0, -.27, .08 + k * .42), v); cj.append(g); caja(.52, .04, .36, c, g, bisel=.02); caja(.5, .45, .02, mat("carbon"), g, (0, .24, 0), bisel=.005); caja(.16, .05, .03, mat("acero", "metal"), g, (0, -.03, .2), bisel=.01); caja(.16, .01, .07, mat("papel"), g, (0, -.022, .27), bisel=.004)

    def anim(t, r):
        if o.get("abre") is not None:
            cj[1].location.y = -.27 - .38 * rebote(min(1, max(0, r - o["abre"]) / .5))
    return anim


def p_ventana(v, o):
    w, h = o.get("w", 1.0), o.get("h", 1.3); M = mat("madera2"); caja(w, .02, h, mat(o.get("cielo", "#12254A"), "luz", fuerza=o.get("f", .55)), v, (0, .05, 0), bisel=0, abollar=0)
    for x in (-w / 2, 0, w / 2):
        caja(.06, .1, h + .06, M, v, (x, 0, -.03), bisel=.015)
    for z in (0, h * .5, h):
        caja(w + .1, .1, .06, M, v, (0, 0, z - .03), bisel=.015)
    caja(w + .25, .2, .06, M, v, (0, -.04, -.08), bisel=.02)
    if o.get("luna", True):
        bola(.11, mat("#F6EFD2", "luz", fuerza=2.5), v, (w * .24, .02, h * .76), (1, .3, 1), seg=24)
    if o.get("silueta"):
        N = mat("#05070C", "liso"); s = vacio((-w * .22, .015, 0), v); bola(.13, N, s, (0, 0, .62), (1, .25, 1.15)); cilindro(.2, .02, N, s, (0, 0, .71)).scale.y = .2; cilindro(.11, .13, N, s, (0, 0, .72)).scale.y = .25; bola(.3, N, s, (0, 0, .2), (1, .15, 1.1))
    g = [tubo([(0, 0, 0), (-.01, 0, -.1)], .006, mat("#A9C8F0", "luz", fuerza=1), v, res=1) for _ in range(26)] if o.get("lluvia") else []

    def anim(t, r):
        for k, q in enumerate(g):
            rn = random.Random(k); q.location = (rn.uniform(-w / 2, w / 2), -.02, h * (1 - ((t * 1.6 + rn.random() * 3) % 1)))
    return anim


def p_tablero(v, o):
    """Corcho con fotos, notas y un hilo rojo que se va tendiendo."""
    w, h = o.get("w", 1.7), o.get("h", 1.1); caja(w + .12, .06, h + .12, mat("madera2"), v, (0, .03, -.06), bisel=.02); caja(w, .05, h, mat("#B98552"), v, (0, 0, 0), bisel=.01, abollar=.01); rnd = random.Random(o.get("sem", 3)); ps = []
    for k, (x, z) in enumerate([(-.6, .72), (-.12, .84), (.5, .74), (-.45, .24), (.08, .34), (.58, .24)]):
        x *= w / 1.7; z *= h / 1.1; g = vacio((x, -.04, z), v, (0, rnd.uniform(-.12, .12), 0)); caja(.26, .015, .3, mat("papel"), g, (0, 0, -.2), bisel=.004)
        if k % 2 == 0:
            caja(.2, .01, .2, mat(["#5E6B7A", "#7A6A55", "#59705F"][k // 2]), g, (0, -.012, -.12), bisel=.004); bola(.05, mat("piel"), g, (0, -.02, -.03), (1, .3, 1.15), 14); bola(.085, mat("carbon"), g, (0, -.018, -.125), (1, .2, .55), 14)
        else:
            for j in range(4):
                caja(.16 - .03 * (j % 2), .006, .014, mat("carbon"), g, (-.01, -.012, .02 - j * .045), bisel=0, abollar=0)
        bola(.02, mat("rojo"), g, (0, -.025, .085), seg=12); ps.append((x, -.075, z + .085))
    hs = []
    for a, b in zip([0, 1, 2, 4, 3], [1, 2, 4, 3, 0]):
        A, B = Vector(ps[a]), Vector(ps[b]); hs.append((tubo([A, (A + B) / 2 - Vector((0, 0, .02)), B], .008, mat("rojo"), v, res=2), A, B))

    def anim(t, r):
        for k, (q, A, B) in enumerate(hs):
            p = 1 if o.get("hilo") is None else ease((r - o["hilo"] - k * .3) / .3); C = A + (B - A) * max(.01, p); mover_tubo(q, [A, (A + C) / 2 - Vector((0, 0, .02)), C]); q.hide_render = p <= 0
    return anim


def p_librero(v, o):
    w, h = o.get("w", 1.3), o.get("h", 2.2); M = mat("madera2"); caja(w, .04, h, M, v, (0, .16, 0), bisel=.01); rnd = random.Random(o.get("sem", 1)); n = int(h / .42)
    for x in (-w / 2, w / 2):
        caja(.06, .36, h, M, v, (x, 0, 0), bisel=.015)
    for k in range(n + 1):
        z = k * h / n; caja(w, .36, .05, M, v, (0, 0, z - .025), bisel=.012); x = -w / 2 + .08
        while k < n and x < w / 2 - .12:
            a = rnd.uniform(.04, .075); hh = rnd.uniform(.2, .32)
            if rnd.random() < .88:
                caja(a, .22, hh, mat(rnd.choice(["rojo", "azul", "verde", "crema", "naranja", "morado", "teal", "cafe"])), v, (x + a / 2, -.02, z + .025), (0, rnd.uniform(-.06, .06), 0), bisel=.01)
            x += a + .012


def p_matraces(v, o):
    for k, (x, c, t) in enumerate([(-.3, "#39C2A0", 0), (-.05, "naranja", 1), (.2, "#5C8DF0", 0), (.42, "#D9587C", 1)]):
        per = suave([(.02, 0), (.11, .01), (.11, .06), (.04, .18), (.035, .27)], 16) if t else suave([(.02, 0), (.09, .02), (.11, .1), (.07, .18), (.035, .22), (.035, .32)], 18)
        objeto("m", torno(per, 24, abollar=.004), mat("#CFE3E6", "vidrio", alfa=.35), v, (x, 0, 0)); objeto("l", torno([(r * .9, z) for r, z in per if z < .13], 24, abollar=0), mat(c, "luz", fuerza=1.3), v, (x, 0, .006))


def p_eeg(v, o):
    """Electroencefalógrafo: caja con papel que sale y ondas que se mueven (dos ondas con "par")."""
    c = mat("#6F7F7A"); caja(1.0, .5, .5, c, v, bisel=.05); caja(.8, .03, .34, mat("#07130F", "liso"), v, (0, -.25, .1), bisel=.02, abollar=0); L = [tubo([(0, 0, 0)] * 15, .011, mat(q, "luz", fuerza=5), v, res=2) for q in ("#FF9F43", "#57E0B5")]
    for k in range(5):
        cilindro(.03, .03, mat("crema"), v, (-.38 + k * .19, -.2, .5), seg=14)

    def anim(t, r):
        s = ease((r - o.get("sincroniza", 99)) / 1.0)
        for j, q in enumerate(L):
            f = 1 + (0 if j == 0 else .7 * (1 - s)); a = 0 if j == 0 else 1.9 * (1 - s)
            mover_tubo(q, [(-.36 + k * .0515, -.275, .36 - j * .17 + math.sin(k * 1.15 * f + t * 7 + a) * .05 * (1 + .5 * math.sin(k * .6 + t * 2))) for k in range(15)])
    return anim


def p_vela(v, o):
    h = o.get("h", .22); cilindro(.045, h, mat(o.get("c", "crema")), v); f = bola(.032, mat("#FFB347", "luz", fuerza=14), v, (0, 0, h + .05), (.8, .8, 1.7), 14, 0); l = luz((0, 0, 0), (0, 0, -1), 9, .05, "#FF9A3C", "POINT"); l.parent = v; l.location = (0, -.05, h + .12)

    def anim(t, r):
        q = 1 + .15 * math.sin(t * 17 + v.location.x * 9); f.scale = (1, 1, q); l.data.energy = 9 * q
    return anim


def p_maceta(v, o):
    cilindro(.11, .18, mat("#B5562E"), v, r2=.14)
    for k in range(7):
        a = k * .9; tubo([(0, 0, .16), (math.cos(a) * .08, math.sin(a) * .08, .38), (math.cos(a) * .2, math.sin(a) * .2, .42 + .05 * (k % 3))], [.02, .045, .006], mat("verde"), v, res=3)


def p_cohete(v, o):
    """Cohete genérico de dos etapas (no es réplica de ningún modelo). fuego: intensidad 0–1 o {"desde": s}; separa: s en que se aparta la nave."""
    M = mat(o.get("c", "#B9BEC4"), "metal" if o.get("metal", True) else "arcilla"); N = mat("#24262C"); B = vacio((0, 0, 0), v); A = vacio((0, 0, 2.45), v)
    objeto("b", torno([(.28, .0), (.30, .05), (.30, 1.2), (.30, 2.3), (.285, 2.42), (.02, 2.43)], 40, abollar=.008), M, B)
    for z in (.45, .95, 1.45, 1.95):
        objeto("an", torno([(.302, z), (.31, z + .015), (.302, z + .03)], 40, abollar=.003), mat("#8F959C"), B)
    for k in range(4):
        a = k * PI / 2 + PI / 4; caja(.2, .035, .17, N, B, (math.cos(a) * .37, math.sin(a) * .37, 2.2), (0, 0, a), bisel=.01)
    for k in range(9):
        a = k * .698; cilindro(.05, .09, N, B, (math.cos(a) * .2, math.sin(a) * .2, -.07), r2=.035, seg=16)
    if not o.get("solo_propulsor"):
        objeto("n", torno(suave([(.29, .0), (.30, .1), (.30, 1.0), (.27, 1.35), (.17, 1.68), (.02, 1.86)], 34), 40, abollar=.008), M, A)
        objeto("e", torno(suave([(.304, .02), (.306, .1), (.306, 1.0), (.278, 1.35), (.176, 1.69), (.02, 1.87)], 34), 40, abollar=.004, fn=lambda p: Vector((p.x, p.y if p.y < -.02 else -.02, p.z))), N, A)
        for z, w, h in ((.08, .24, .42), (1.18, .16, .26)):
            for q in (-1, 1):
                caja(w, .05, h, N, A, (q * (.29 + w * .35), 0, z), (0, -q * .22, 0), bisel=.02)
    if o.get("solo_nave"):  # solo la etapa de arriba, con el origen en su base
        for q in list(B.children):
            q.hide_render = True
        A.location.z = 0
    FU = vacio((0, 0, -.08), v); fl = [bola(.16, mat(c, "luz", fuerza=f), FU, (0, 0, -.2 - k * .16), (1, 1, 1.5), 18, .03, k) for k, (c, f) in enumerate([("#FFF1B8", 14), ("#FFC94A", 10), ("#FF8A1F", 8), ("#FF5A10", 6), ("#E33A0A", 4)])]
    hu = [bola(.22, mat("#D8D2C8"), v.parent or None, (0, 0, -50), seg=30, abollar=.035, semilla=k) for k in range(34)] if o.get("humo") else []
    lz = luz((0, 0, -.6), (0, 0, -2), 0, .3, "#FF9A3C", "POINT"); lz.parent = v

    def anim(t, r):
        f = o.get("fuego", 0); f = ease((r - f.get("desde", -9)) / .5) * (1 - ease((r - f.get("hasta", 99)) / .4)) if isinstance(f, dict) else f; FU.scale = (max(.001, f),) * 3; FU.hide_render = f <= 0; lz.data.energy = 260 * f
        for k, b in enumerate(fl):
            q = 1 + .22 * math.sin(t * 23 + k * 2); b.scale = ((1.05 - k * .14) * q, (1.05 - k * .14) * q, 1.5 * q); b.hide_render = f <= 0
        if o.get("separa") is not None:
            A.location.z = 2.45 + 1.6 * ease((r - o["separa"]) / 2.2)
        for k, b in enumerate(hu):
            rn = random.Random(k); ed = r - (o["fuego"].get("desde", 0) if isinstance(o.get("fuego"), dict) else 0) - rn.random() * 1.2; a = rn.random() * 6.283
            if ed < 0:
                b.location = (0, 0, -50); continue
            d = min(1, ed / 2.0); R = .25 + d * rn.uniform(.6, 1.9); b.location = (o["x"] + math.cos(a) * R, o["y"] + math.sin(a) * R * .8, o.get("zh", .1) + d * rn.uniform(.05, .5)); b.scale = (.5 + d * 1.6,) * 3
    return anim


def p_torre(v, o):
    """Torre de lanzamiento con dos brazos que cierran ("cierra": s)."""
    M = mat("#59606B", "metal"); h = o.get("h", 5.2)
    for x in (-.25, .25):
        for y in (-.25, .25):
            caja(.07, .07, h, M, v, (x, y, 0), bisel=.015)
    n = int(h / .5)
    for k in range(n):
        z = k * .5
        for y in (-.25, .25):
            tubo([(-.25 if k % 2 else .25, y, z), (0, y, z + .25), (.25 if k % 2 else -.25, y, z + .5)], .022, M, v, res=2)
        caja(.56, .56, .035, M, v, (0, 0, z + .48), bisel=.008)
    bz = []
    for q in (-1, 1):
        g = vacio((.3, q * .2, o.get("zb", 2.0)), v); bz.append(g); caja(1.3, .09, .16, mat("#3B4048", "metal"), g, (.65, 0, 0), bisel=.02); caja(1.2, .05, .04, mat("naranja"), g, (.65, 0, .16), bisel=.01)

    def anim(t, r):
        p = ease((r - o["cierra"]) / .8) if o.get("cierra") is not None else o.get("cerrado", 0)
        for q, g in zip((-1, 1), bz):
            g.rotation_euler = (0, 0, q * (.62 - .52 * p))
    return anim


def p_reflector(v, o):
    N = mat("#1C1E22")
    for a in (0, 2.1, 4.2):
        tubo([(0, 0, 1.0), (math.cos(a) * .16, math.sin(a) * .16, .5), (math.cos(a) * .3, math.sin(a) * .3, 0)], .018, N, v, res=2)
    g = vacio((0, 0, 1.15), v, (-.15, 0, o.get("giro", 0))); caja(.5, .12, .42, N, g, (0, 0, -.15), bisel=.03)
    for x in range(3):
        for z in range(3):
            bola(.055, mat("#FFF3CF", "luz", fuerza=o.get("f", 9)), g, (-.15 + x * .15, -.07, -.06 + z * .12), (1, .5, 1), 12, 0)


def p_chip(v, o):
    c = o.get("c", "negro"); e = o.get("e", 1.0); g = vacio((0, 0, 0), v); caja(1 * e, 1 * e, .12 * e, mat("#1F5A3D"), g, bisel=.03); caja(.66 * e, .66 * e, .1 * e, mat(c), g, (0, 0, .11 * e), bisel=.03); caja(.4 * e, .4 * e, .03 * e, mat("acero", "metal"), g, (0, 0, .2 * e), bisel=.01)
    for k in range(7):
        for q in (-1, 1):
            for ej in (0, 1):
                a = -.36 + k * .12; pos = (a * e, q * .54 * e, 0) if ej else (q * .54 * e, a * e, 0); caja(.05 * e, .05 * e, .07 * e, mat("amarillo", "metal"), g, pos, bisel=.01, abollar=0)
    if o.get("t"):
        letras(o["t"], .2 * e, mat("naranja", "luz", fuerza=1.5), g, (0, -.07 * e, .235 * e), (0, 0, 0), .15)
    if o.get("parado"):
        g.rotation_euler = (PI / 2 - .25, 0, 0); g.location.z = .5 * e


def p_tarjeta(v, o):
    """Tarjeta gráfica genérica con ventiladores que giran."""
    caja(1.5, .16, .62, mat("#1F5A3D"), v, bisel=.02); caja(1.46, .12, .56, mat("#26282E"), v, (0, -.13, .04), bisel=.05); gs = []
    for x in (-.42, .42):
        cilindro(.24, .03, mat("#0D0E11"), v, (x, -.19, .32), (PI / 2, 0, 0)); g = vacio((x, -.225, .32), v); gs.append(g); bola(.06, mat("naranja"), g, seg=14)
        for k in range(7):
            a = k * .8976; caja(.17, .015, .07, mat("#4A4E57"), g, (math.cos(a) * .12, 0, math.sin(a) * .12 - .035), (0, -a, 0), bisel=.008)
    for k in range(14):
        caja(.05, .05, .07, mat("amarillo", "metal"), v, (-.5 + k * .07, 0, -.06), bisel=.006, abollar=0)

    def anim(t, r):
        for g in gs:
            g.rotation_euler = (0, t * 5, 0)
    return anim


def p_servidor(v, o):
    h = o.get("h", 2.1); caja(.62, .6, h, mat("#17181C"), v, bisel=.03); rnd = random.Random(o.get("sem", 1)); L = []
    for k in range(int(h / .16) - 1):
        z = .08 + k * .16; caja(.52, .04, .12, mat("#2B2D34"), v, (0, -.3, z), bisel=.012)
        for j in range(4):
            L.append((bola(.013, mat(rnd.choice(["#FF6B00", "#3DE08A", "#FF6B00", "#4FB2FF"]), "luz", fuerza=9), v, (-.2 + j * .05, -.33, z + .06), seg=8, abollar=0), rnd.random() * 6))

    def anim(t, r):
        for b, f in L:
            b.scale = (1,) * 3 if math.sin(t * 6 + f * 3) > -.3 else (.2,) * 3
    return anim


def p_calendario(v, o):
    caja(.9, .06, 1.0, mat("papel"), v, bisel=.02); caja(.9, .075, .26, mat("rojo"), v, (0, -.005, .76), bisel=.02); letras(o.get("mes", "DIC"), .15, mat("blanco"), v, (0, -.05, .83), grosor=.12); d = letras(str(o.get("dia", 8)), .46, mat("negro"), v, (0, -.045, .2), grosor=.1); letras(str(o.get("anio", "")), .11, mat("gris"), v, (0, -.045, .06), grosor=.1)
    for x in (-.3, 0, .3):
        tubo([(x, .03, .98), (x, 0, 1.07), (x, -.05, .98)], .016, mat("acero", "metal"), v, res=3)


def p_barras(v, o):
    """Gráfica física: barras que crecen. datos [{"l","v","n","c"}]; "d" = segundo en que arranca."""
    D = o["datos"]; mx = max(d["v"] for d in D); H = o.get("h", 1.5); n = len(D); w = o.get("w", 1.5) / n; bs = []; caja(o.get("w", 1.5) + .2, .5, .06, mat("carbon"), v, (0, 0, -.06), bisel=.02)
    for k, d in enumerate(D):
        x = (k - (n - 1) / 2) * w; g = vacio((x, 0, 0), v); hh = max(.05, H * d["v"] / mx); caja(w * .68, .34, hh, mat(d.get("c", "naranja")), g, bisel=.04); e = letras(str(d.get("n", d["v"])), o.get("tn", .15), mat("blanco"), v, (x, -.1, hh + .05), grosor=.2); letras(d["l"], o.get("tl", .085), mat("blanco"), v, (x, -.28, -.03), grosor=.15); bs.append((g, e, hh))

    def anim(t, r):
        for k, (g, e, hh) in enumerate(bs):
            p = rebote((r - o.get("d", .2) - k * .35) / .6); g.scale = (1, 1, max(.01, p)); e.location.z = hh * p + .05; e.scale = (max(.001, min(1, p)),) * 3
    return anim


def p_flecha(v, o):
    """Línea de tendencia de plastilina. pts [[x,z]…]."""
    P = o["pts"]; q = tubo([(x, 0, z) for x, z in P], .05, mat(o.get("c", "rojo")), v); pu = cilindro(.14, .22, mat(o.get("c", "rojo")), v, r2=.01, seg=20, borde=.01)

    def anim(t, r):
        p = ease((r - o.get("d", .1)) / o.get("dur", 1.4)) * (len(P) - 1); i = min(len(P) - 2, int(p)); f = p - i; c = [P[i][0] + (P[i + 1][0] - P[i][0]) * f, P[i][1] + (P[i + 1][1] - P[i][1]) * f]
        mover_tubo(q, [(*[a if k <= i else c[0] for a in [P[k][0]]], 0, P[k][1] if k <= i else c[1]) for k in range(len(P))]); d = Vector((P[i + 1][0] - P[i][0], 0, P[i + 1][1] - P[i][1])).normalized(); pu.location = (c[0], 0, c[1]); pu.rotation_mode = "QUATERNION"; pu.rotation_quaternion = d.to_track_quat("Z", "Y")
    return anim


def p_moneda(v, o):
    g = vacio((0, 0, .2), v); cilindro(.2, .05, mat("amarillo", "metal"), g, (0, .025, 0), (PI / 2, 0, 0)); letras("$", .26, mat("#B97E12"), g, (0, -.03, -.09), grosor=.12)

    def anim(t, r):
        g.rotation_euler = (0, 0, math.sin(t * 2 + v.location.x * 3) * .4)
    return anim


def p_pila(v, o):
    rnd = random.Random(2)
    for k in range(o.get("n", 8)):
        cilindro(.2, .05, mat("amarillo", "metal"), v, (rnd.uniform(-.02, .02), rnd.uniform(-.02, .02), k * .05))


def p_maletin(v, o):
    caja(.7, .2, .46, mat("cafe"), v, bisel=.04); tubo([(-.12, 0, .45), (0, 0, .55), (.12, 0, .45)], .024, mat("negro"), v, res=3)
    for x in (-.2, .2):
        caja(.07, .03, .09, mat("amarillo", "metal"), v, (x, -.1, .34), bisel=.01)


def p_silla(v, o):
    M = mat(o.get("c", "madera")); caja(.5, .48, .07, M, v, (0, 0, .50), bisel=.02); caja(.5, .07, .62, M, v, (0, .22, .55), bisel=.03)
    for x in (-.2, .2):
        for y in (-.18, .18):
            cilindro(.03, .5, M, v, (x, y, 0), seg=12)


def p_gabinete(v, o):  # asiento de cafetería
    M = mat(o.get("c", "rojo")); caja(1.5, .55, .46, M, v, bisel=.08); caja(1.5, .2, 1.15, M, v, (0, .3, .1), bisel=.08)
    for x in (-.5, 0, .5):
        tubo([(x, .19, .5), (x, .175, .8), (x, .19, 1.15)], .012, mat("crema"), v, res=2)


def p_letras(v, o):
    """Texto en relieve que cae letra por letra."""
    tx = o["t"].split("\n"); tam = o.get("tam", .4); M = mat(o.get("c", "naranja"), o.get("m", "arcilla")); gs = []
    import bpy
    for j, ln in enumerate(tx):
        xs = []; x = 0
        for ch in ln:
            if ch == " ":
                xs.append((None, x)); x += tam * .32; continue
            e = letras(ch, tam, M, v); e.data.align_x = "LEFT"; bpy.context.view_layer.update(); w = e.dimensions.x; xs.append((e, x)); x += w + tam * .06
        for e, xx in xs:
            if e:
                e.location = (xx - x / 2, 0, (len(tx) - 1 - j) * tam * 1.12); gs.append((e, e.location.copy()))

    def anim(t, r):
        for k, (e, l) in enumerate(gs):
            p = (r - k * o.get("paso", .05)) / .28; e.hide_render = p <= 0; q = rebote(p); e.location = (l.x, l.y, l.z + (1 - q) * .5); e.rotation_euler = (PI / 2 + (1 - q) * .5, math.sin(t * 1.5 + k) * .015, 0)
    return anim


def p_mapa(v, o):
    """Mapa en relieve: pais mexico|eua|japon|china|taiwan; marca [lon, lat] con alfiler."""
    import bpy
    P = json.load(open(os.path.join(AQUI, "paises.json")))[o.get("pais", "mexico")]; xs = [a for q in P for a, _ in q]; ys = [b for q in P for _, b in q]; cx, cy = (min(xs) + max(xs)) / 2, (min(ys) + max(ys)) / 2; k = math.cos(math.radians(cy)); e = o.get("w", 2.0) / ((max(xs) - min(xs)) * k); g = vacio((0, 0, o.get("alto", .9)), v, (math.radians(o.get("incl", 62)), 0, 0))
    cu = bpy.data.curves.new("mapa", "CURVE"); cu.dimensions = "2D"; cu.fill_mode = "BOTH"; cu.extrude = .05; cu.bevel_depth = .015; cu.bevel_resolution = 2
    for q in P:
        sp = cu.splines.new("POLY"); sp.points.add(len(q) - 1); sp.use_cyclic_u = True
        for pt, (a, b) in zip(sp.points, q):
            pt.co = ((a - cx) * k * e, (b - cy) * e, 0, 1)
    objeto("mapa", cu, mat(o.get("c", "verde")), g); al = []
    for m in ([o["marca"]] if o.get("marca") and not isinstance(o["marca"][0], list) else o.get("marca", [])):
        a = vacio(((m[0] - cx) * k * e, (m[1] - cy) * e, .06), g); tubo([(0, 0, 0), (0, 0, .25)], .014, mat("acero", "metal"), a, res=2); bola(.075, mat("rojo"), a, (0, 0, .3), seg=18); al.append(a)

    def anim(t, r):
        for j, a in enumerate(al):
            p = rebote((r - o.get("d", .5) - j * .4) / .35); a.scale = (max(.001, p),) * 3; a.location.z = .06 + (1 - p) * .8
    return anim


def p_tierra(v, o):
    R = o.get("r", 1.0); g = vacio((0, 0, 0), v); bola(R, mat("#1F5FA6"), g, seg=56, abollar=R * .01); P = json.load(open(os.path.join(AQUI, "paises.json"))); rnd = random.Random(4)
    for k in range(46):
        la, lo = rnd.choice([(40, -100), (20, -100), (-15, -58), (5, 20), (-20, 25), (50, 20), (55, 90), (30, 100), (-25, 135), (60, -110), (45, 60)]); la += rnd.uniform(-13, 13); lo += rnd.uniform(-15, 15); a, b = math.radians(la), math.radians(lo); p = Vector((math.cos(a) * math.sin(b), -math.cos(a) * math.cos(b), math.sin(a))) * R
        q = bola(R * .2, mat(rnd.choice(["verde", "#5B8A3E", "#8A7A45"])), g, p * .985, (1, 1, .22), 16, semilla=k); q.rotation_mode = "QUATERNION"; q.rotation_quaternion = p.to_track_quat("Z", "Y")
    for k in range(22):
        a, b = rnd.uniform(-1.1, 1.1), rnd.random() * 6.283; p = Vector((math.cos(a) * math.sin(b), -math.cos(a) * math.cos(b), math.sin(a))) * R * 1.05; q = bola(R * .12, mat("blanco"), g, p, (1.5, .8, .35), 14, semilla=k); q.rotation_mode = "QUATERNION"; q.rotation_quaternion = p.to_track_quat("Z", "Y")

    def anim(t, r):
        g.rotation_euler = (.35, 0, o.get("giro", 1.6) + t * .12)
    return anim


def p_consola(v, o):
    c = mat("#3A4450"); caja(1.5, .6, .72, c, v, bisel=.04); caja(1.5, .5, .06, c, v, (0, -.02, .72), (-.25, 0, 0), bisel=.02); rnd = random.Random(o.get("sem", 2))
    for k in range(22):
        bola(.025, mat(rnd.choice(["naranja", "menta", "amarillo", "rojo"]), "luz", fuerza=2.5), v, (-.62 + (k % 11) * .124, -.16 + (k // 11) * .14, .80 + (k // 11) * .035), (1, 1, .5), 10, 0)


def p_pantalla(v, o):
    """Pantalla grande. t = texto; onda/linea opcional."""
    w, h = o.get("w", 1.8), o.get("h", 1.05); caja(w + .12, .08, h + .12, mat("#22252B"), v, (0, .04, -.06), bisel=.03); caja(w, .03, h, mat(o.get("fondo", "#0B2036"), "luz", fuerza=o.get("f", .7)), v, (0, -.01, 0), bisel=.01, abollar=0)
    for j, ln in enumerate((o.get("t") or "").split("\n")):
        letras(ln, o.get("tam", .22), mat(o.get("c", "#FFB066"), "luz", fuerza=3), v, (0, -.035, h * .5 + (len(o["t"].split("\n")) / 2 - 1 - j + .15) * o.get("tam", .22) * 1.15), grosor=.06)


def p_puerta(v, o):
    caja(1.0, .08, 2.15, mat("madera2"), v, (0, .06, 0), bisel=.02); g = vacio((-.44, 0, .02), v); caja(.88, .06, 2.05, mat(o.get("c", "#3E5C56")), g, (.44, 0, 0), bisel=.02); bola(.04, mat("amarillo", "metal"), g, (.8, -.05, .98), seg=14)
    caja(.86, .02, 2.05, mat("#FFD27A", "luz", fuerza=o.get("f", 5)) if o.get("brilla") else mat("#020304", "liso"), v, (0, .012, .02), bisel=0, abollar=0)
    if o.get("num"):  # número en relieve pegado a la hoja (y "no": true = letrero rojo)
        caja(.46, .025, .36, mat("crema"), g, (.44, -.045, 1.38), bisel=.02);
        for k, ch in enumerate(str(o["num"])):  # dígito por dígito: juntos no se leen
            letras(ch, .27, mat("#1B1512", "liso"), g, (.44 + (k - (len(str(o["num"])) - 1) / 2) * .205, -.064, 1.465), grosor=.03)
    if o.get("no"):
        caja(.62, .03, .36, mat("rojo"), g, (.44, -.05, .72), (0, -.12, 0), bisel=.03); letras("NO", .30, mat("blanco"), g, (.44, -.075, .79), (PI / 2, -.12, 0), grosor=.12)

    def anim(t, r):
        if o.get("abre") is not None:
            g.rotation_euler = (0, 0, -1.35 * ease((r - o["abre"]) / 1.4))
    return anim


def p_estrella_cine(v, o):
    for q in range(5):
        a = q * 2 * PI / 5 + PI / 2; tubo([(0, 0, 0), (math.cos(a) * .12, 0, math.sin(a) * .12), (math.cos(a) * .24, 0, math.sin(a) * .24)], [.09, .06, .01], mat("amarillo"), v, res=3)


def p_consola_juego(v, o):
    caja(.8, .6, .17, mat("#D9D6CE"), v, bisel=.04); cilindro(.2, .02, mat("#BFBBB1"), v, (0, 0, .165)); bola(.02, mat("naranja", "luz", fuerza=6), v, (.3, -.31, .09), seg=10)
    for q in (-1, 1):
        g = vacio((q * .34, -.62, 0), v, (0, 0, q * .2)); caja(.34, .22, .07, mat("#D9D6CE"), g, bisel=.03); bola(.035, mat("carbon"), g, (-.09, 0, .08), seg=12)
        for a in range(4):
            bola(.02, mat(["rojo", "azul", "amarillo", "verde"][a]), g, (.09 + .04 * math.cos(a * PI / 2), .04 * math.sin(a * PI / 2), .075), seg=10)
        tubo([(0, .1, .03), (-q * .12, .25, .02), (-q * .16, .36, .05)], .012, mat("carbon"), g, res=2)


def p_curva3d(v, o):
    """Figura hecha de curvas suaves."""
    g = vacio((0, 0, .35), v); bola(.34, mat("menta"), g, seg=36)
    for a in (0, 1.05, 2.1):
        tubo([(math.cos(k * PI / 4) * .36 * math.cos(a), math.cos(k * PI / 4) * .36 * math.sin(a), math.sin(k * PI / 4) * .36) for k in range(8)], .012, mat("blanco"), g, cerrado=True, res=2)

    def anim(t, r):
        g.rotation_euler = (.3, 0, t * .7)
    return anim


def p_triangulos3d(v, o):
    """La misma figura hecha de triángulos."""
    import bmesh, bpy
    g = vacio((0, 0, .45), v); bm = bmesh.new(); bmesh.ops.create_icosphere(bm, subdivisions=2, radius=.36); me = bpy.data.meshes.new("t"); bm.to_mesh(me)
    for c, w in (("naranja", 0), ("blanco", 1)):
        ob = objeto("t", me.copy(), mat(c), g)
        if w:
            m = ob.modifiers.new("w", "WIREFRAME"); m.thickness = .022; m.use_replace = True
    bm.free()

    def anim(t, r):
        g.rotation_euler = (.3, 0, -t * .7)
    return anim


def p_pilalibros(v, o):
    rnd = random.Random(5); L = []; z = 0
    for k in range(o.get("n", 12)):
        h = rnd.uniform(.07, .11); w = rnd.uniform(.42, .56); b = vacio((rnd.uniform(-.05, .05), 0, z), v, (0, 0, rnd.uniform(-.35, .35))); caja(w, .36, h, mat(rnd.choice(["rojo", "azul", "naranja", "verde", "morado", "teal", "amarillo", "cafe"])), b, bisel=.018, semilla=k); caja(w * .96, .33, h * .7, mat("papel"), b, (.025, -.022, h * .15), bisel=.005); L.append((b, z)); z += h

    def anim(t, r):
        for k, (b, zz) in enumerate(L):
            p = (r - k * .09) / .22; b.scale = (1,) * 3 if p > 0 else (.001,) * 3; b.location.z = zz + (1 - min(1, max(0, p)) ** 2) * 1.6
    return anim


def p_sobre(v, o):
    """Carta con sello: t = texto (NO / SÍ), ct = color del sello."""
    caja(.62, .03, .42, mat(o.get("c", "papel")), v, (0, 0, 0), bisel=.015); L = mat("#B9A98A", "liso")
    for q in (-1, 1):
        tubo([(q * .30, -.02, .40), (q * .15, -.022, .31), (0, -.022, .22)], .008, L, v, res=2)
    if o.get("t"):
        letras(o["t"], o.get("tam", .24), mat(o.get("ct", "rojo")), v, (0, -.035, .07), (PI / 2, o.get("ladea", -.14), 0), grosor=.12)


def p_manuscrito(v, o):
    """Montón de hojas escritas; parado (para leer) con "parado": true."""
    g = vacio((0, 0, 0), v, (PI / 2 - .25, 0, 0) if o.get("parado") else (0, 0, 0)); n = o.get("n", 7); T = mat("#6E6A66", "liso"); rnd = random.Random(4)
    for k in range(n):
        caja(.30, .40, .012, mat("papel" if k % 2 else "blanco"), g, (rnd.uniform(-.008, .008), rnd.uniform(-.008, .008), k * .012), (0, 0, rnd.uniform(-.04, .04)), bisel=.003, abollar=.003, semilla=k)
    for k in range(9):
        w = .24 if k % 4 != 3 else .15; caja(w, .010, .003, T, g, (-.12 + w / 2, .15 - k * .036, n * .012), bisel=0, abollar=0)


def p_carriola(v, o):
    c = mat(o.get("c", "azul")); M = mat("acero", "metal"); caja(.62, .40, .24, c, v, (0, 0, .42), bisel=.10)
    caja(.54, .32, .05, mat("crema"), v, (0, 0, .64), bisel=.05); bola(.10, mat("piel"), v, (-.17, -.02, .74), (1, .95, 1), 20); bola(.16, mat("blanco"), v, (.10, 0, .68), (1.35, .9, .55), 20)
    for k in range(9):  # capota
        a = PI * .52 + k * .19; q = (-.02 + math.cos(a) * .31, .60 + math.sin(a) * .34); tubo([(q[0], -.20, q[1]), (q[0] - .01, 0, q[1] + .02), (q[0], .20, q[1])], .048, c, v, res=3)
    tubo([(.30, .16, .52), (.46, .16, .72), (.60, .16, .92)], .016, M, v, res=2); tubo([(.30, -.16, .52), (.46, -.16, .72), (.60, -.16, .92)], .016, M, v, res=2); tubo([(.60, -.18, .92), (.61, 0, .925), (.60, .18, .92)], .026, mat("negro"), v, res=2)
    for x in (-.22, .22):
        for y in (-.20, .20):
            cilindro(.12, .04, mat("carbon"), v, (x, y + .02, .12), (PI / 2, 0, 0)); cilindro(.04, .05, mat("crema"), v, (x, y + .025, .12), (PI / 2, 0, 0)); tubo([(x, y * .8, .12), (x * .8, y * .7, .28), (x * .5, y * .6, .44)], .014, M, v, res=2)


def p_lampara(v, o):
    cilindro(.10, .03, mat("cafe"), v); cilindro(.018, .34, mat("amarillo", "metal"), v); cilindro(.17, .20, mat("#FFC873", "luz", fuerza=o.get("f", 2.2)), v, (0, 0, .30), r2=.10)


def p_oveja(v, o):
    """Oveja parada, mirando a −X (o +X con rot 180)."""
    W, N = mat(o.get("c", "blanco")), mat("carbon"); rnd = random.Random(o.get("sem", 1)); bola(.22, W, v, (0, 0, .40), (1.35, .95, .95), 22)
    for k in range(34):
        a, b = rnd.random() * 6.283, rnd.uniform(-.75, 1.2); bola(rnd.uniform(.07, .10), W, v, (math.cos(a) * math.cos(b) * .29, math.sin(a) * math.cos(b) * .20, .40 + math.sin(b) * .20), seg=12, semilla=k)
    c = vacio((-.36, 0, .50), v); bola(.10, N, c, (0, 0, 0), (1.25, .85, .95), 18); bola(.075, W, c, (.06, 0, .09), (1, 1.1, .7), 14)
    for q in (-1, 1):
        bola(.045, N, c, (.05, q * .11, .02), (.6, 1.3, .5), 12); bola(.022, mat("blanco", "liso"), c, (-.075, q * .055, .04), seg=10, abollar=0); bola(.011, mat("negro", "liso"), c, (-.093, q * .06, .04), seg=8, abollar=0)
        for x in (-.17, .17):
            cilindro(.032, .24, N, v, (x, q * .10, 0))

    def anim(t, r):
        c.rotation_euler = (0, math.sin(t * 1.7 + o.get("sem", 1)) * .16, 0)
    return anim


def p_casita(v, o):
    """Casa antigua de adobe con techo plano. cae {"r"/"s"…} no: se tira con mov (ry)."""
    A = mat(o.get("c", "#C98B55")); caja(1.5, 1.0, 1.15, A, v, bisel=.07); caja(1.62, 1.12, .12, mat("#A86C3C"), v, (0, 0, 1.15), bisel=.04); caja(.40, .06, .72, mat("#3A2114"), v, (-.25, -.50, 0), bisel=.03); caja(.26, .06, .24, mat("#FFD27A", "luz", fuerza=o.get("f", 1.6)), v, (.38, -.50, .62), bisel=.02)
    for k in range(5):
        cilindro(.04, .16, mat("madera2"), v, (-.6 + k * .3, -.46, 1.06), (PI / 2, 0, 0))


def p_torbellino(v, o):
    """Remolino de viento que gira, con piedritas y brillo adentro. h = altura."""
    h = o.get("h", 3.0); G = []; C = ["#8FA6C8", "#C9D6EA", "#6E86B0", "#E7EDF7"]
    for k in range(11):
        u = k / 10; R = .14 + u ** 1.25 * 1.05; g = vacio((math.sin(u * 5) * .10, 0, .08 + u * h), v); pts = [(math.cos(a) * R, math.sin(a) * R, a * .035) for a in [j * 5.2 / 9 for j in range(10)]]; tubo(pts, [.012] + [.075 + u * .06] * 8 + [.012], mat(C[k % 4]), g, res=4); G.append((g, 3.6 - u * 1.9, u))
        for j in range(2):
            bola(.035 + .03 * ((k + j) % 3), mat("#8A6040"), g, (math.cos(j * 3 + k) * R * 1.22, math.sin(j * 3 + k) * R * 1.22, .05), seg=10, semilla=k + j)
    bola(.20, mat("#FFE2A0", "luz", fuerza=o.get("f", 9)), v, (0, 0, h * .62), (1, 1, 1.9), 16, abollar=0)

    def anim(t, r):
        for g, w, u in G:
            g.rotation_euler = (math.sin(t * 2 + u * 4) * .07, math.cos(t * 1.7 + u * 3) * .07, t * w); g.location.x = math.sin(t * 1.6 + u * 4) * .13 * (.3 + u)
    return anim


def p_libro(v, o):
    """Libro antiguo de pie, cerrado, con t en la portada."""
    caja(1.15, .30, 1.55, mat(o.get("c", "#6B2A1E")), v, bisel=.05); caja(1.10, .24, 1.47, mat("papel"), v, (.05, 0, .04), bisel=.02); L = mat("amarillo", "metal")
    for z in (.16, 1.36):
        tubo([(-.46, -.165, z), (.46, -.165, z)], .016, L, v, res=2)
    for x in (-.46, .46):
        tubo([(x, -.165, .16), (x, -.165, 1.36)], .016, L, v, res=2)
    letras(o.get("t", ""), o.get("tam", .42), L, v, (0, -.17, .62), (PI / 2, 0, 0), grosor=.12)


def p_bandera(v, o):
    """Hoyo de golf con banderín que ondea. t = número, c = color."""
    cilindro(.13, .012, mat("#1A1411"), v, (0, 0, .004), abollar=0); cilindro(.016, 1.7, mat("blanco"), v, seg=12, abollar=.002); g = vacio((.02, 0, 1.28), v); caja(.62, .03, .40, mat(o.get("c", "rojo")), g, (.31, 0, 0), bisel=.012)
    if o.get("t"):
        letras(o["t"], .26, mat("blanco"), g, (.30, -.02, .10), grosor=.1)

    def anim(t, r):
        g.rotation_euler = (0, math.sin(t * 2.6) * .05, math.sin(t * 3.1) * .16)
    return anim


def p_pelota(v, o):
    bola(o.get("rad", .055), mat("#FFFFFF", "liso"), v, (0, 0, o.get("rad", .055)), seg=18, abollar=0)


def p_trofeo(v, o):
    """Copa genérica. n = número en la base."""
    M = mat(o.get("c", "amarillo"), "metal"); caja(.30, .30, .14, mat("madera2"), v, bisel=.02); objeto("copa", torno(suave([(.09, .14), (.035, .20), (.035, .28), (.12, .36), (.19, .50), (.20, .64), (.185, .645), (.16, .52), (.02, .40)], 34), 32, abollar=.004), M, v)
    for q in (-1, 1):
        tubo([(q * .185, 0, .60), (q * .30, 0, .57), (q * .27, 0, .44), (q * .14, 0, .40)], .02, M, v, res=3)
    if o.get("n"):
        letras(str(o["n"]), .10, mat("amarillo", "metal"), v, (0, -.155, .035), grosor=.12)


def p_podio(v, o):
    """Escalón de ganadores con el número al frente."""
    h = o.get("h", .6); caja(1.05, .8, h, mat(o.get("c", "naranja")), v, bisel=.05); letras(o.get("t", "1"), o.get("tam", .42), mat("blanco"), v, (0, -.42, h * .5 - .16), grosor=.12)


def p_microfonos(v, o):
    rnd = random.Random(2)
    for k in range(o.get("n", 5)):
        x = (k - (o.get("n", 5) - 1) / 2) * .12; g = vacio((x, 0, 0), v, (.5 + rnd.uniform(-.08, .08), x * 1.2, 0)); cilindro(.012, .26, mat("carbon"), g, seg=10); bola(.045, mat(["rojo", "azul", "carbon", "naranja", "teal"][k % 5]), g, (0, 0, .29), (1, 1, 1.35), 14)


def p_escuela(v, o):
    """Escuela genérica de un piso con letrero y campana."""
    W = mat(o.get("c", "#F0C46A")); caja(3.0, .9, 1.35, W, v, bisel=.05); caja(3.15, 1.02, .12, mat("#B5482E"), v, (0, 0, 1.35), bisel=.03); caja(.9, .95, .55, W, v, (0, 0, 1.40), bisel=.04); caja(1.0, 1.05, .10, mat("#B5482E"), v, (0, 0, 1.95), bisel=.03); caja(.5, .06, .92, mat("teal"), v, (0, -.46, 0), bisel=.03); caja(1.5, .05, .24, mat("blanco"), v, (0, -.47, 1.06), bisel=.02); letras(o.get("t", "ESCUELA"), .17, mat("#24506B"), v, (0, -.505, 1.11), grosor=.1); bola(.11, mat("amarillo", "metal"), v, (0, -.49, 1.70), (1, .6, 1.1), 16)
    for x in (-1.05, 1.05):
        caja(.58, .05, .5, mat("#9FD8EE", "luz", fuerza=.9), v, (x, -.45, .48), bisel=.02); caja(.05, .07, .5, mat("blanco"), v, (x, -.465, .48), bisel=.01); caja(.58, .07, .05, mat("blanco"), v, (x, -.465, .70), bisel=.01)


def _color(m, c):
    """Cambia en vivo el color de un material de arcilla (para que algo se marchite)."""
    for n in m.node_tree.nodes:
        if n.type == "HUE_SAT":
            n.inputs["Color"].default_value = (*c, 1)
        elif n.type == "BSDF_PRINCIPLED":
            n.inputs["Base Color"].default_value = (*c, 1)


def p_rosal(v, o):
    """Rosa en maceta que vive o se marchita. vida = número 0–1 o [[segundos desde que aparece, valor], …]; caidos = pétalos que se sueltan;
    brote = segundos en que sale un retoño verde al pie; maceta = color; humeda = segundos en que la tierra se moja."""
    K = o.get("vida", 1.0); K = [[0, K]] if isinstance(K, (int, float)) else K; u = random.Random(str(o.get("sem", 1)) + str(o.get("x")) + str(o.get("k"))).random(); rnd = random.Random(o.get("sem", 1))
    cilindro(.15, .22, mat(o.get("maceta", "#B5562E")), v, r2=.19); cilindro(.205, .05, mat(o.get("maceta", "#B5562E")), v, (0, 0, .20)); T = mat("#6B4A34", id=u); cilindro(.165, .03, T, v, (0, 0, .225))
    MT, MH, MP, MQ = mat("verde", id=u), mat("#3F8A4C", id=u), mat("#D3203C", id=u), mat("#A81531", id=u)
    tallo = tubo([(0, 0, .22), (0, 0, .5), (0, 0, .8), (0, 0, .95)], [.022, .02, .018, .018], MT, v, res=4); H = []
    for k in range(6):
        g = vacio((0, 0, 0), v); a = k * 2.2 + .4; bola(.085, MH, g, (.10, 0, 0), (1.15, .62, .16), 18); tubo([(0, 0, 0), (.04, 0, .004), (.08, 0, 0)], [.009, .009, .006], MT, g, res=2); H.append((g, a, .34 + k * .085))
    F = vacio((0, 0, .95), v); bola(.06, MT, F, (0, 0, -.015), (1, 1, .8), 16); bola(.062, MQ, F, (0, 0, .085), (.9, .9, 1.25), 18); P = []
    for anillo, (n, r0, al, tm) in enumerate([(3, .045, .10, .075), (5, .085, .085, .092), (7, .125, .06, .105)]):
        for j in range(n):
            g = vacio((0, 0, 0), F, (0, 0, j * 2 * PI / n + anillo * .5)); h = vacio((r0 * .35, 0, .01), g); bola(tm, MP if (j + anillo) % 3 else MQ, h, (r0 * .55, 0, al * .62), (.30, .92, 1.0), 18); P.append((h, anillo, j))
    S = []
    for k in range(o.get("caidos", 0)):
        a = rnd.uniform(-2.6, -.5) if k % 3 else rnd.random() * 6.28; R = rnd.uniform(.26, .5); g = bola(.07, MP if k % 2 else MQ, v, (0, 0, -9), (1, .8, .2), 14, semilla=k); S.append((g, a, R, rnd.random() * 3, (k + 1) / (o["caidos"] + 1)))
    B = vacio((.075, -.06, .235), v); tubo([(0, 0, 0), (.015, -.01, .07), (.005, -.015, .14)], [.013, .012, .010], mat("#6CC04A"), B, res=3); bola(.042, mat("#7FD457"), B, (.04, -.015, .13), (1.25, .6, .3), 16, rot=(0, -.5, 0)); bola(.042, mat("#7FD457"), B, (-.035, -.015, .15), (1.25, .6, .3), 16, rot=(0, .5, 0))
    col = lambda a, b, p: tuple(x + (y - x) * p for x, y in zip(rgb(a), rgb(b)))

    def vida(r):
        for (a, x), (b, y) in zip(K, K[1:]):
            if r < b:
                return x + (y - x) * ease((r - a) / max(.01, b - a))
        return K[-1][1]
    # cuándo cae cada pétalo: se calcula de antemano porque GitHub renderiza el video en 18 partes sueltas
    CAE = [next((n / 20 if n else -9 for n in range(int(K[-1][0] * 20) + 2) if 1 - vida(n / 20) >= q[4] * .8), 1e9) for q in S]

    def anim(t, r):
        q = vida(max(0, r)); m = 1 - q; b = math.sin(t * 1.7) * .012 * q; d = m ** 1.2; X = .34 * d; Z = .95 - .40 * d
        mover_tubo(tallo, [(0, 0, .22), (.015 * m, 0, .52), (X * .55 + b, 0, .84 - .06 * d), (X + b, 0, Z)]); F.location = (X + b, 0, Z); F.rotation_euler = (0, 2.3 * d + b, 0)
        for h, an, j in P:
            h.rotation_euler = (0, (.16 + an * .30) * (.55 + .45 * q) + m * (.5 - an * .22), 0); e = 1 - .34 * m; h.scale = (e, e, e)
            if S and an == 2 and m > .25 + j * .09:
                h.scale = (.001,) * 3
        for k, (g, a, z) in enumerate(H):
            zz = z - .05 * m; xx = X * .55 * max(0, (zz - .5) / .34); g.location = (xx, 0, zz); g.rotation_euler = (0, -.35 + 1.25 * m + math.sin(t * 1.3 + k) * .03, a); g.scale = (1, 1 - .35 * m, 1)
        _color(MT, col("verde", "#7A6234", m)); _color(MH, col("#3F8A4C", "#8A6B34", m)); _color(MP, col("#D3203C", "#6E3A2C", m * .92)); _color(MQ, col("#A81531", "#53291F", m * .92)); w = ease((r - o["humeda"]) / 1.2) if o.get("humeda") is not None else q; _color(T, col("#8A6A4C", "#3A2418", w))
        for k, (g, a, R, gi, um) in enumerate(S):
            if r >= CAE[k]:
                f = min(1, (r - CAE[k]) / 1.1); g.location = (X + (math.cos(a) * R - X) * f + math.sin(f * 6.28) * .05, math.sin(a) * R * f, (Z) * (1 - f ** 1.6) + .012); g.rotation_euler = (math.sin(f * 7) * .9 * (1 - f), math.cos(f * 5) * .9 * (1 - f), gi)
        p = ease((r - o["brote"]) / 1.3) if o.get("brote") is not None else 0; B.scale = (max(.001, p * 1.5),) * 3
    return anim


def p_regadera(v, o):
    """Regadera de metal que mira a +X; se inclina con mov ry (≈40). agua = [desde, hasta] en segundos."""
    M = mat(o.get("c", "teal")); cilindro(.17, .30, M, v, r2=.14); tubo([(.13, 0, .08), (.28, 0, .20), (.42, 0, .36)], [.035, .028, .024], M, v, res=4); bola(.06, M, v, (.45, 0, .385), (.6, 1.15, 1.15), 18, rot=(0, .75, 0)); tubo([(-.13, 0, .25), (-.27, 0, .26), (-.27, 0, .10), (-.15, 0, .06)], .022, M, v, res=4); tubo([(-.10, 0, .30), (0, 0, .42), (.10, 0, .30)], .02, M, v, res=4)
    G = [bola(.022, mat("#7CC4F0", "liso", rug=.15), None, (0, 0, -9), (.8, .8, 1.7), 10, abollar=0) for _ in range(26)]; a = o.get("agua")

    def anim(t, r):
        for k, g in enumerate(G):
            f = (t * 1.9 + k / len(G)) % 1; on = a and a[0] + f * .5 < r < a[1] + f * .5
            if not on:
                g.location = (0, 0, -9); continue
            p = Vector(v.location) + v.rotation_euler.to_matrix() @ (Vector((.48, (k % 5 - 2) * .02, .39)) * v.scale[0]); g.location = (p.x + f * .12 + (k % 4) * .012, p.y, p.z - .62 * f * f - .05 * f)
    return anim


def p_celular(v, o):
    """Celular parado o acostado (rx). t = texto corto en la pantalla."""
    caja(.24, .035, .46, mat("#17181B", "liso"), v, bisel=.03, abollar=0); caja(.20, .01, .40, mat(o.get("c", "#BFE3FF"), "luz", fuerza=o.get("f", 2.2)), v, (0, -.02, .03), bisel=.02, abollar=0)
    if o.get("t"):
        letras(o["t"], o.get("tam", .06), mat("#14213A", "liso"), v, (0, -.03, .22), grosor=.02)


def p_elefante(v, o):
    """Elefante genérico que mira a +X (frente a la cámara con rot −60). cria: true = cabezón y orejón. mirada = cabeceo (− baja).
    estaca = [x, y] del mundo: cuerda amarrada a la pata delantera y estaca de madera; jala = [[desde, hasta], …] en segundos (se inclina y tensa la cuerda);
    camina = [[desde, hasta], …] (mueve las patas; el avance va con mov); sale = segundos en que la estaca se zafa; triste = [[s, 0–1], …]."""
    G, G2, N, W = mat(o.get("c", "#8C93A0")), mat("#C98E92"), mat("#17181B", "ojo"), mat("blanco"); cr = o.get("cria"); H = 1.0
    tor = vacio((0, 0, 0), v); bola(.46, G, tor, (-.08, 0, .86), (1.28, .98, 1.0), 30, abollar=.03); bola(.36, G, tor, (.30, 0, .92), (.95, .95, 1.0), 26)
    pat = []
    for i, (x, y) in enumerate([(.34, -.24), (.34, .24), (-.44, -.24), (-.44, .24)]):
        p = vacio((x, y, .72), v); cilindro(.150, .72, G, p, (0, 0, -.72), r2=.165, abollar=.012); bola(.155, G, p, (0, 0, -.02), (1, 1, 1), 18)
        for k in (-1, 0, 1):
            bola(.038, mat("#E9DFC8"), p, (.135, k * .075, -.685), (.6, 1, .8), 10, semilla=k)
        pat.append(p)
    cola = tubo([(-.64, 0, 1.0), (-.76, 0, .82), (-.74, 0, .60)], [.035, .022, .018], G, tor, res=4); bola(.04, mat("carbon"), tor, (-.74, 0, .56), (.8, .8, 1.5), 12)
    e = 1.16 if cr else 1.0; c = vacio((.60, 0, 1.22), v); c.scale = (e, e, e); bola(.34, G, c, (.04, 0, .04), (1.0, .98, 1.04), 30, abollar=.02); bola(.13, G, c, (-.02, -.09, .31), (1, 1, .8), 16); bola(.13, G, c, (-.02, .09, .31), (1, 1, .8), 16)
    OR = []
    for q in (-1, 1):
        h = vacio((-.10, q * .26, .08), c); t = 1.15 if cr else 1.0; bola(.27 * t, G, h, (-.10, q * .20, -.03), (.34, 1.0, 1.12), 26, abollar=.02); bola(.20 * t, G2, h, (-.045, q * .21, -.04), (.28, .95, 1.1), 22, abollar=.01); OR.append((h, q))
        bola(.060, mat("blanco", "liso"), c, (.285, q * .155, .10), (.7, 1, 1.12), 16, abollar=0); bola(.037, N, c, (.322, q * .160, .098), (.7, 1, 1.1), 14, abollar=0); bola(.010, mat("#FFFFFF", "luz", fuerza=3), c, (.350, q * .150, .118), seg=8, abollar=0)
    PAR = []
    for q in (-1, 1):
        h = vacio((.285, q * .155, .10), c); bola(.072, G, h, (0, 0, .045), (.75, 1.05, .55), 16, abollar=0); PAR.append(h); tubo([(.295, q * .085, .250), (.30, q * .155, .232), (.27, q * .225, .185)], [.012, .018, .010], mat("#5F6673"), c, res=3)
        if not cr:
            tubo([(.27, q * .14, -.12), (.40, q * .17, -.22), (.52, q * .165, -.19)], [.036, .030, .010], mat("hueso"), c, res=4)
    tr = tubo([(.30, 0, -.02), (.46, 0, -.12), (.52, 0, -.34), (.50, 0, -.56), (.56, 0, -.68)], [.125, .105, .085, .068, .060], G, c, res=6); cu = es = None; am = None
    if o.get("estaca"):
        cu = tubo([(0, 0, 0)] * 4, .020, mat("#D9B26A"), None, res=4); es = vacio((*o["estaca"], 0)); M = mat("madera"); cilindro(.052, .40, M, es, (0, 0, -.12), r2=.060, seg=14); cilindro(.068, .035, mat("#C49A63"), es, (0, 0, .27), seg=14); nudo = objeto("nudo", torno([(.07, .13), (.095, .155), (.07, .18)], 18, abollar=.004), mat("#D9B26A"), es); am = objeto("aro", torno([(.16, -.60), (.195, -.565), (.16, -.53)], 24, abollar=.005), mat("#D9B26A"), pat[0])
    en = lambda L, r, s=.3: max([ease((r - a) / s) * (1 - ease((r - b) / s)) for a, b in (L or [])] or [0])

    def tri(r):
        K = o.get("triste", 0)
        if isinstance(K, (int, float)):
            return K
        for (a, x), (b, y) in zip(K, K[1:]):
            if r < b:
                return x + (y - x) * ease((r - a) / max(.01, b - a))
        return K[-1][1]

    def anim(t, r):
        j = en(o.get("jala"), r); w = en(o.get("camina"), r, .25); d = tri(r); jj = j * (.8 + .2 * math.sin(t * 9)); tor.location = (.07 * jj, 0, .012 * math.sin(t * 2) + .02 * abs(math.sin(t * 5)) * w); tor.rotation_euler = (0, .07 * jj, 0)
        for i, p in enumerate(pat):
            f = math.sin(t * 5 + (0 if i in (0, 3) else math.pi)) * .34 * w; p.rotation_euler = (0, -f + (-.20 if i > 1 else (.30 if i == 0 else -.12)) * jj, 0)
        c.location = (.60 + .10 * jj, 0, 1.22 - .12 * d + .012 * math.sin(t * 2 + .5)); c.rotation_euler = (math.sin(t * 1.1) * .03 + math.sin(t * 11) * .03 * j, .34 * d - .10 * jj + o.get("cabeza", 0), math.sin(t * .8) * .06 * (1 - j) + math.radians(o.get("gira", 0)))
        for h, q in OR:
            h.rotation_euler = (0, .10 * d, q * (.30 + .22 * math.sin(t * 2.3 + q * .3) * (1 - .6 * d) - .25 * d))
        pa = 1 if (t * .33) % 1 < .04 else .30 * d + .35 * j
        for h in PAR:
            h.location = (.285 + .012, h.location.y, .10 + .045 * (1 - pa) - .02); h.scale = (1, 1, .5 + .9 * pa)
        s = math.sin(t * 1.6); a = o.get("trompa", 0); up = en([a], r, .5) if a else 0; mover_tubo(tr, [(.30, 0, -.02), (.46 + .03 * up, 0, -.12 + .06 * up), (.52 + .16 * up - .06 * d, .03 * s, -.34 + .36 * up), (.50 + .26 * up - .04 * d, .06 * s, -.56 + .78 * up), (.56 + .14 * up + .05 * s, .07 * s, -.68 + 1.08 * up)])
        mover_tubo(cola, [(-.64, 0, 1.0), (-.76, .05 * math.sin(t * 2.6), .82), (-.74, .11 * math.sin(t * 2.6), .60)])
        if cu:
            R = v.rotation_euler.to_matrix(); sc = v.scale[0]; vis = v.location.y > -50 and sc > .01; P = Vector(v.location) + R @ ((Vector((.34, -.24, .72)) + pat[0].rotation_euler.to_matrix() @ Vector((-.17, 0, -.565))) * sc)
            z = o.get("sale"); u = max(0, r - z) if z is not None else 0; B = Vector((*o["estaca"], 0)); es.scale = (o.get("eesc", 1),) * 3 if vis else (.001,) * 3
            if u > 0:  # la estaca salta, cae y se queda arrastrada detrás de la pata
                f = min(1, u / .75); D = (B - P); D.z = 0; D = D.normalized() * .75 if D.length > .01 else Vector((-1, 0, 0)); q = P + D; es.location = (B.x + (q.x - B.x) * f, B.y + (q.y - B.y) * f, .55 * math.sin(f * math.pi) + .06); es.rotation_euler = (0, f * 1.45 + math.sin(min(1, f) * 9) * .3 * (1 - f), math.atan2(D.y, D.x)); A = Vector(es.location) + Vector((0, 0, .02))
            else:
                es.location = (B.x, B.y, 0); es.rotation_euler = (math.sin(t * 30) * .015 * j, .10 * jj, math.atan2(P.y - B.y, P.x - B.x)); A = B + Vector((0, 0, .155 * o.get("eesc", 1)))
            caid = (1 - j) * .9; m1, m2 = A.lerp(P, .33), A.lerp(P, .67); m1.z = max(.05, m1.z * (1 - caid)); m2.z = max(.05, m2.z * (1 - caid)); lat = Vector((-(P - A).y, (P - A).x, 0)) * .16 * caid; mover_tubo(cu, [A, m1 + lat, m2 - lat, P] if vis else [(0, 0, -9)] * 4)
    return anim


def p_arbol(v, o):
    """Árbol de copa redonda. h = alto del tronco; cae: se tira con mov (ry)."""
    h = o.get("h", 1.5); cilindro(.13, h, mat("madera"), v, r2=.09, seg=16); rnd = random.Random(o.get("sem", 3))
    for k in range(6):
        bola(rnd.uniform(.34, .48), mat(["#2F7D3A", "#3E8F3F", "#27693A"][k % 3]), v, (math.cos(k * 1.1) * .34, math.sin(k * 1.1) * .30, h + .12 + (k % 3) * .22), seg=18, semilla=k)


def p_carpa(v, o):
    """Carpa de circo genérica a rayas."""
    for k in range(16):
        a0, a1 = k * PI / 8, (k + 1) * PI / 8; M = mat("rojo" if k % 2 else "crema"); R, h1, h2 = 1.9, 1.5, 2.9; q = lambda a, r, z: (math.cos(a) * r, math.sin(a) * r, z)
        objeto("gajo", malla([q(a0, R, 0), q(a1, R, 0), q(a1, R, h1), q(a0, R, h1), q(a1, R * 1.1, h1), q(a0, R * 1.1, h1), q(a1, .05, h2), q(a0, .05, h2)], [(0, 1, 2, 3), (5, 4, 6, 7)], .02), M, v)
    cilindro(.03, .7, mat("madera2"), v, (0, 0, 2.85)); caja(.5, .03, .26, mat("amarillo"), v, (.26, 0, 3.25), bisel=.01); caja(.8, .1, 1.15, mat("#3A2114"), v, (0, -1.88, 0), bisel=.04)


PROPS = {k[2:]: f for k, f in list(globals().items()) if k.startswith("p_")}


# ---------- escenarios ----------
def _cuarto(pared, piso, prof=2.2, ancho=14, zocalo=None, lado=None):
    caja(ancho, .3, 7, mat(pared), None, (0, prof + .15, -.02), bisel=0, abollar=.03); caja(ancho, 14, .2, mat(piso), None, (0, -3, -.2), bisel=0, abollar=.012)
    if zocalo:
        caja(ancho, .06, .16, mat(zocalo), None, (0, prof - .02, 0), bisel=.02)
    if lado:
        for q in (-1, 1):
            caja(.3, 12, 7, mat(pared), None, (q * lado, -3, -.02), bisel=0, abollar=.03)


def s_estudio_noche(o):
    _cuarto("#3A2A22", "#2E1D13", 1.9, zocalo="madera2"); mundo("#16223A", .35)
    luz((-1.6, -1.4, 2.6), (0, 0, 1.0), 95, .35, "#FFB367"); luz((2.6, 1.2, 2.8), (0, 0, 1.2), 150, .7, "#5E8FE8"); luz((0, -5, 2.2), (0, 0, 1.1), 26, 2.5, "#FFD9B0")


def s_laboratorio(o):
    _cuarto("#14595A", "#22303A", 2.0); mundo("#17323A", .45)
    for z in (1.5, 2.15):
        caja(5, .34, .05, mat("#2E3F45"), None, (0, 1.75, z), bisel=.015)
    for x, z in ((-1.5, 1.55), (.1, 2.2), (1.4, 1.55)):
        p_matraces(vacio((x, 1.7, z)), {})
    luz((-2.8, -3, 3.4), (0, 0, 1.1), 230, 1.2, "#FFC690"); luz((3, .8, 2.6), (0, 0, 1.3), 210, .8, "#4FD8D0"); luz((0, -5, 2), (0, 0, 1.1), 40, 3, "#FFFFFF")


def s_casa_adobe(o):
    _cuarto("#A35A34", "#5A3422", 1.9); mundo("#3A2030", .4); p_librero(vacio((1.7, 1.6, 0)), {"w": .9, "h": 1.7, "sem": 7}); p_maceta(vacio((-1.5, 1.3, 0)), {})
    luz((-2, -2.4, 3), (0, 0, 1.1), 120, .8, "#FFA85C"); luz((2.8, .5, 2.2), (0, 0, 1.2), 90, .8, "#B06BFF"); luz((0, -5, 2), (0, 0, 1), 34, 3, "#FFE0C0")


def s_oficina90(o):
    _cuarto("#C9B48A", "#6E7B6A", 2.0, zocalo="#8E7A52"); mundo("#8FA3B8", .5); p_ventana(vacio((-1.25, 1.95, 1.0)), {"w": 1.2, "h": 1.2, "cielo": "#9CC7E8", "f": 1.4, "luna": False}); p_archivero(vacio((1.75, 1.6, 0)), {})
    luz((-3, -2.6, 3.4), (0, 0, 1), 260, 1.4, "#FFE0B4"); luz((3, -.5, 2.6), (0, 0, 1.2), 100, 1, "#8FB8FF"); luz((0, -5, 2.2), (0, 0, 1.1), 50, 3, "#FFFFFF")


def s_cafeteria(o):
    _cuarto("#1F5F63", "#E2D2B0", 2.1, zocalo="rojo"); mundo("#20304A", .5); p_ventana(vacio((0, 2.0, 1.15)), {"w": 2.3, "h": 1.0, "cielo": "#1B2E5C", "f": .9}); letras(o.get("letrero", "CAFÉ 24 H"), .22, mat("#FF7A2E", "luz", fuerza=5), None, (0, 1.86, 2.36), grosor=.1)
    for x in (-3, 3):
        p_gabinete(vacio((x, 1.2, 0)), {})
    cilindro(.22, .2, mat("naranja"), None, (0, .2, 2.75), r2=.06); luz((0, .1, 2.68), (0, .2, 0), 60, .25, "#FFC27A"); luz((-2.8, -3, 3), (0, 0, 1.1), 170, 1.2, "#FFD0A0"); luz((3, -.5, 2.4), (0, 0, 1.2), 120, .8, "#4FA8FF"); luz((0, -5, 2), (0, 0, 1.1), 35, 3, "#FFFFFF")


def s_sala_juntas(o):
    _cuarto("#2A2F3A", "#3A2A22", 2.2); mundo("#26324A", .5); caja(4.6, .06, 2.2, mat(o.get("cielo", "#F08A4A"), "luz", fuerza=.8), None, (0, 2.0, .75), bisel=0, abollar=0); rnd = random.Random(8)
    for k in range(17):
        h = rnd.uniform(.5, 1.6); caja(rnd.uniform(.2, .34), .1, h, mat("#1B2233"), None, (-2.2 + k * .275, 1.9, .75), bisel=.01)
        for j in range(int(h / .16)):
            if rnd.random() < .6:
                caja(.045, .02, .05, mat("#FFD27A", "luz", fuerza=3), None, (-2.2 + k * .275 + rnd.choice((-.06, .05)), 1.84, .85 + j * .15), bisel=0, abollar=0)
    for x in (-2.3, -.77, .77, 2.3):
        caja(.07, .12, 2.3, mat("#14161B"), None, (x, 1.8, .7), bisel=.01)
    luz((-2.6, -2.8, 3), (0, 0, 1.1), 190, 1.1, "#FFC998"); luz((2.8, 1.2, 2.4), (0, 0, 1.3), 190, .8, "#FF8A4A"); luz((0, -5, 2.2), (0, 0, 1.1), 42, 3, "#DDE8FF")


def s_servidores(o):
    _cuarto("#101218", "#191B22", 4.2); mundo("#101830", .5)
    for k in range(5):
        for q in (-1, 1):
            p = vacio((q * 1.35, 3.4 - k * .75, 0), None, (0, 0, -q * 1.25 + (0))); a = p_servidor(p, {"sem": k * 2 + (q > 0)}); o.setdefault("_an", []).append(a)
    luz((0, 3.6, 3.2), (0, 0, .8), 260, .8, "#FF7A2E"); luz((-2.6, -3, 2.8), (0, 0, 1.1), 160, 1, "#8FC0FF"); luz((0, -5, 2), (0, 0, 1.1), 40, 3, "#FFFFFF")


def s_plataforma(o):
    noche = o.get("hora", "noche") == "noche"; mundo("#0A1024" if noche else "#E79A5E", .4 if noche else .8); rnd = random.Random(3)
    caja(60, .3, 30, mat("#0C1430" if noche else "#E98A4A", "luz", fuerza=.35 if noche else .75), None, (0, 16, -4), bisel=0, abollar=0)
    vs = malla([(x * .5 - 12, y * .5 - 6, 0) for y in range(44) for x in range(49)], [(y * 49 + x, y * 49 + x + 1, (y + 1) * 49 + x + 1, (y + 1) * 49 + x) for y in range(43) for x in range(48)], .16, .5, 3); objeto("piso", vs, mat("#A8744A" if noche else "arena"), None, (0, 0, -.08))
    for k in range(26):
        a = rnd.random() * 6.283; d = rnd.uniform(2.2, 6); bola(rnd.uniform(.05, .3), mat("#8A6040"), None, (math.cos(a) * d, abs(math.sin(a)) * d * .9 - .3, .0), (1, 1, .7), 16, semilla=k)
    cilindro(1.05, .14, mat("#5A5E66"), None, (0, .6, -.04)); caja(1.9, .5, .05, mat("#4B4F57"), None, (0, -.6, -.03), bisel=.01)
    if noche:
        for k in range(70):
            bola(rnd.uniform(.02, .05), mat("#FFF6DC", "luz", fuerza=4), None, (rnd.uniform(-9, 9), 15.5, rnd.uniform(1, 14)), seg=6, abollar=0)
    luz((-4, -3.5, 5), (0, .6, 2), 620 if noche else 500, 1.0, "#FFE0B0" if noche else "#FFB070"); luz((4.5, -.5, 3.5), (0, .6, 2.4), 520 if noche else 260, .8, "#FF4A5A" if noche else "#7FB0FF"); luz((0, -8, 3), (0, .6, 1.6), 90, 3, "#DCE6FF"); luz((-3, 5, 5), (0, .6, 3), 420, 1, "#5E8FFF")


def s_mar(o):
    mundo("#22406A", .6); caja(60, .3, 30, mat("#F2A25E", "luz", fuerza=.8), None, (0, 16, -4), bisel=0, abollar=0); bola(1.1, mat("#FFE3A0", "luz", fuerza=3), None, (2.2, 15, 1.4), (1, .2, 1)); N, K = 60, 46
    me = malla([(x * .42 - 12.4, y * .4 - 5, 0) for y in range(K) for x in range(N)], [(y * N + x, y * N + x + 1, (y + 1) * N + x + 1, (y + 1) * N + x) for y in range(K - 1) for x in range(N - 1)]); ob = objeto("mar", me, mat("#1E6C9E", "arcilla", rug=.3)); es = [bola(.1, mat("blanco"), None, (0, 0, 0), (1.6, .7, .5), 12, semilla=k) for k in range(26)]; B = [v.co.copy() for v in me.vertices]

    def z(x, y, t):
        return .13 * math.sin(x * 1.5 + t * 1.6) + .11 * math.sin(y * 1.9 - t * 1.2 + x * .5) + .05 * math.sin(x * 4 + y * 3 + t * 2)

    def anim(t, r):
        for v, b in zip(me.vertices, B):
            v.co.z = z(b.x, b.y, t)
        me.update()
        for k, e in enumerate(es):
            rn = random.Random(k); x, y = rn.uniform(-4, 4), rn.uniform(-2, 6); e.location = (x, y, z(x, y, t) + .04)
    o.setdefault("_an", []).append(anim)
    luz((4, 5, 4), (0, 0, 0), 700, 1.4, "#FFB060"); luz((-4, -4, 4), (0, 0, 1), 420, 1.5, "#BFD8FF")


def s_espacio(o):
    mundo("#05070F", .5); rnd = random.Random(6); caja(80, .3, 60, mat("#04060E", "luz", fuerza=.3), None, (0, 30, -30), bisel=0, abollar=0)
    for k in range(150):
        bola(rnd.uniform(.03, .09), mat("#FFF4D8", "luz", fuerza=5), None, (rnd.uniform(-14, 14), 28, rnd.uniform(-16, 18)), seg=6, abollar=0)
    luz((-5, -4, 4), (0, 0, 0), 900, 1, "#FFE6C0"); luz((5, 2, -1), (0, 0, 0), 380, 1, "#4F7BFF")


def s_control(o):
    _cuarto("#1B2430", "#222A33", 2.3); mundo("#1A2A44", .5); p_pantalla(vacio((0, 2.1, 1.45)), {"w": 2.4, "h": 1.25, "t": o.get("t", ""), "tam": o.get("tam", .3)})
    for k, x in enumerate((-1.75, 1.75)):
        p_consola(vacio((x, 1.1, 0), None, (0, 0, -.35 * (1 if x > 0 else -1))), {"sem": k})
    luz((-2.6, -2.8, 3), (0, 0, 1.1), 170, 1.1, "#FFC998"); luz((2.8, .6, 2.6), (0, 0, 1.3), 170, .8, "#4F9BFF"); luz((0, -5, 2.2), (0, 0, 1.1), 40, 3, "#FFFFFF")


def s_mesa(o):
    """Fondo continuo de plastilina para gráficas, objetos y letras. c = color del fondo."""
    c = mat(o.get("c", "#16202E")); pf = [(-7, 0), (-1, 0), (1.4, 0), (2.2, .2), (2.7, .8), (2.8, 2), (2.8, 7)]; N = 40; vs = []; fs = []
    q = [(y, z) for y, z in suave([(a + 10, b) for a, b in pf], 48)]
    for y, z in q:
        for k in range(N + 1):
            vs.append(((k / N - .5) * 14, y - 10, z))
    for j in range(len(q) - 1):
        for k in range(N):
            a = j * (N + 1) + k; fs.append((a, a + 1, a + N + 2, a + N + 1))
    objeto("ciclo", malla(vs, fs, .03, 1.2, 2), c); mundo(o.get("mundo", "#1C2A44"), .5)
    luz((-2.8, -3, 4), (0, 0, .8), 290, 1.1, o.get("key", "#FFD2A0")); luz((3.2, .2, 2.8), (0, 0, .9), 220, .8, o.get("rim", "#5E93FF")); luz((0, -5.5, 2.4), (0, 0, .9), 46, 3, "#FFFFFF")


def s_calle_mexico(o):
    mundo("#2A3A66", .6); caja(40, .3, 20, mat("#F0743A", "luz", fuerza=.6), None, (0, 9, -2), bisel=0, abollar=0); caja(14, 14, .2, mat("#8A6A58"), None, (0, -2, -.2), bisel=0, abollar=.02); x = -3.6
    for k, (w, h, c) in enumerate([(1.3, 2.6, "rojo"), (1.4, 3.1, "#E8A21E"), (1.3, 2.4, "teal"), (1.5, 3.0, "#D1477A"), (1.4, 2.6, "#2E7FB8"), (1.2, 3.2, "naranja")]):
        g = vacio((x + w / 2, 2.2, 0)); caja(w, 1, h, mat(c), g, bisel=.04); caja(w + .08, 1.05, .12, mat("crema"), g, (0, 0, h), bisel=.03); caja(.42, .06, .95, mat("madera2"), g, (-w * .18, -.5, 0), bisel=.02); caja(.36, .06, .42, mat("#FFD27A", "luz", fuerza=2), g, (w * .2, -.5, h * .55), bisel=.02); x += w + .02
    for j in range(2):
        y = .9 - j * .8; z0 = 2.75 + j * .12; tubo([(-3.4, y, z0 + .3), (0, y, z0), (3.4, y, z0 + .3)], .01, mat("negro"), None, res=1)
        for k in range(15):
            xx = -3.1 + k * .44; caja(.3, .012, .24, mat(["rosa", "amarillo", "menta", "naranja", "morado", "azul"][(k + j) % 6]), None, (xx, y, z0 + .3 * (xx / 3.4) ** 2 - .25), (0, math.sin(k * 2) * .1, 0), bisel=.004)
    luz((-3, -3, 4), (0, 0, 1), 280, 1, "#FFC080"); luz((3, 1, 3), (0, 0, 1.3), 180, .8, "#FF5A8A"); luz((0, -6, 2.5), (0, 0, 1), 60, 3, "#FFFFFF")


def s_desierto(o):
    """Desierto antiguo con dunas y piedras. hora: atardecer | noche | tormenta."""
    h = o.get("hora", "atardecer"); cie, f, pi, mu = {"atardecer": ("#F0914A", .8, "arena", "#E79A5E"), "noche": ("#101A3C", .4, "#7A5A48", "#0E1734"), "tormenta": ("#3A4560", .45, "#8A7058", "#26304A")}[h]; mundo(mu, .7 if h == "atardecer" else .45); rnd = random.Random(7)
    caja(60, .3, 30, mat(cie, "luz", fuerza=f), None, (0, 16, -4), bisel=0, abollar=0); N, K = 50, 46
    vs = malla([(x * .6 - 15, y * .45 - 7, max(0, y * .45 - 9) * .16 * (1 + math.sin(x * .33 + y * .12))) for y in range(K) for x in range(N)], [(y * N + x, y * N + x + 1, (y + 1) * N + x + 1, (y + 1) * N + x) for y in range(K - 1) for x in range(N - 1)], .10, .5, 3); objeto("arena", vs, mat(pi), None, (0, 0, -.06))
    for k in range(20):
        a = rnd.random() * 3.14; d = rnd.uniform(2.6, 7); bola(rnd.uniform(.06, .30), mat("#8A6040" if h == "atardecer" else "#5A4A48"), None, (math.cos(a) * d, math.sin(a) * d * .9 + .4, .0), (1, 1, .7), 16, semilla=k)
    if h == "atardecer":
        bola(1.2, mat("#FFE3A0", "luz", fuerza=2.4), None, (-2.6, 15, 3.4), (1, .2, 1))
        luz((-4, -3.5, 4.5), (0, 0, 1), 430, 1.1, "#FFC07A"); luz((4, 1, 3), (0, 0, 1.2), 190, .9, "#FF7A50"); luz((0, -7, 2.6), (0, 0, 1), 80, 3, "#FFEBD0")
    elif h == "noche":
        for k in range(60):
            bola(rnd.uniform(.02, .05), mat("#FFF6DC", "luz", fuerza=4), None, (rnd.uniform(-8, 8), 15.5, rnd.uniform(2, 13)), seg=6, abollar=0)
        bola(.7, mat("#FFF3CF", "luz", fuerza=2.2), None, (2.4, 15.2, 7.4), (1, .2, 1)); luz((-3, -3.2, 3.6), (0, 0, 1), 190, .9, "#FFB777"); luz((4, 1.5, 4), (0, 0, 1.1), 300, .9, "#6E93FF"); luz((0, -7, 2.4), (0, 0, 1), 60, 3, "#BFD0FF")
    else:
        luz((-3.6, -3.4, 3.8), (0, 0, 1), 250, 1, "#FFD9A8"); luz((2.2, 3.4, 4.2), (0, 0, 1.3), 560, .8, "#FFE2A0"); luz((0, -7, 2.4), (0, 0, 1), 70, 3, "#C8D6F5")


def s_golf(o):
    """Campo de golf: lomas de pasto, árboles redondos y arena. hora: dia | atardecer."""
    d = o.get("hora", "dia") == "dia"; mundo("#A9D3EE" if d else "#E79A5E", .75 if d else .6); rnd = random.Random(o.get("sem", 5)); caja(60, .3, 30, mat("#7CC3EA" if d else "#F0914A", "luz", fuerza=.85), None, (0, 16, -4), bisel=0, abollar=0); N, K = 50, 46
    vs = malla([(x * .6 - 15, y * .45 - 7, max(0, y * .45 - 8.4) * .15 * (1.1 + math.sin(x * .38 + y * .1))) for y in range(K) for x in range(N)], [(y * N + x, y * N + x + 1, (y + 1) * N + x + 1, (y + 1) * N + x) for y in range(K - 1) for x in range(N - 1)], .05, .5, 3); objeto("pasto", vs, mat("#5FA53C" if d else "#5C8A38"), None, (0, 0, -.03))
    cilindro(1.7, .03, mat("#7CC24C" if d else "#739F40"), None, (0, .1, -.012), abollar=.01); bola(1.0, mat("#EBD49A"), None, (2.5, 3.2, .02), (1.25, .7, .06), 24)
    for k in range(13):
        x = rnd.uniform(-5.6, 5.6); y = rnd.uniform(4.2, 8.5); z = max(0, y - 1.4) * .10; e = rnd.uniform(.8, 1.25); cilindro(.09 * e, .7 * e, mat("madera"), None, (x, y, z), seg=12)
        for j in range(3):
            bola(rnd.uniform(.42, .58) * e, mat(rnd.choice(["#2F7D3A", "#3E8F3F", "#27693A"])), None, (x + (j - 1) * .34 * e, y - .1 * j, z + (.95 + .24 * (j % 2)) * e), seg=18, semilla=k * 3 + j)
    for k in range(4 if d else 2):
        x = -4.5 + k * 3.1
        for j in range(4):
            bola(.5 - .07 * abs(j - 1.5), mat("#FFFFFF" if d else "#FFD2A6", "luz", fuerza=.9), None, (x + j * .5, 15, 6.1 + (k % 2) * 1.3 + .12 * (j % 2)), (1, .3, .75), 14, semilla=k + j)
    if d:
        luz((-4, -3.6, 5), (0, 0, 1), 520, 1.1, "#FFE9C4"); luz((4.2, 1, 3.4), (0, 0, 1.2), 210, .9, "#9AD0FF"); luz((0, -7, 2.6), (0, 0, 1), 110, 3, "#FFFFFF")
    else:
        bola(1.2, mat("#FFE3A0", "luz", fuerza=2.4), None, (-2.4, 15, 3.6), (1, .2, 1)); luz((-4, -3.5, 4.5), (0, 0, 1), 420, 1.1, "#FFC07A"); luz((4, 1, 3), (0, 0, 1.2), 200, .9, "#FF7A50"); luz((0, -7, 2.6), (0, 0, 1), 85, 3, "#FFEBD0")


SETS = {k[2:]: f for k, f in list(globals().items()) if k.startswith("s_")}
