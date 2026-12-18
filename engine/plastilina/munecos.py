"""Plastilina · personajes articulados: cabeza con cara expresiva, brazos y manos con IK, piernas, ropa y pelo."""
import math, random
from mathutils import Vector
from base import *

# cara: (ceja_int, ceja_ext, párpado 0 abierto–1 cerrado, boca_ancho, boca_curva (+ sonríe), boca_abre)
CARAS = {"neutral": (0, 0, .22, .10, .0, 0), "feliz": (.02, .01, .2, .14, .05, .0), "muyfeliz": (.04, .02, .12, .15, .05, .07), "triste": (.055, -.03, .42, .10, -.045, 0),
         "sorpresa": (.07, .06, .0, .07, 0, .085), "miedo": (.085, .0, .0, .13, -.03, .075), "preocupado": (.06, -.015, .18, .10, -.03, .012), "enojado": (-.055, .035, .3, .12, -.03, .0),
         "grito": (-.04, .04, .05, .15, -.01, .11), "determinado": (-.035, .012, .3, .11, .008, 0), "sospecha": (-.04, .03, .45, .10, -.012, 0), "cansado": (.02, -.02, .55, .10, -.015, 0),
         "concentrado": (-.02, .005, .35, .07, -.005, 0), "dormido": (.0, -.01, 1.0, .08, .0, .01), "habla": (.015, .01, .18, .10, .01, .045), "curioso": (.05, .01, .08, .08, .012, .012)}

# pose: manos (izq, der) relativas al cuerpo en unidades: x afuera, y al frente (−y mundo), z altura; + inclinación del torso y cabeceo
POSES = {"reposo": ((.34, .05, .62), (.34, .05, .62), 0, 0), "pensar": ((.30, .22, .72), (.06, .30, 1.20), .03, .06), "senalar": ((.34, .05, .62), (.46, .62, 1.22), .05, 0),
         "manos_cabeza": ((.36, .10, 1.66), (.36, .10, 1.66), -.03, .02), "celebrar": ((.50, .10, 1.82), (.50, .10, 1.82), -.05, -.08), "teclear": ((.17, .52, .86), (.17, .52, .86), .1, .12),
         "sostener": ((.16, .46, 1.0), (.16, .46, 1.0), .03, .12), "explicar": ((.44, .40, 1.02), (.44, .40, 1.08), .04, 0), "encoger": ((.50, .28, 1.08), (.50, .28, 1.08), -.02, 0),
         "saludar": ((.34, .05, .62), (.48, .18, 1.62), 0, 0), "brazo_alto": ((.34, .05, .62), (.30, .18, 1.86), -.03, -.1), "cadera": ((.36, .10, .72), (.36, .10, .72), 0, 0),
         "lupa": ((.24, .36, .80), (.10, .50, 1.22), .10, .05), "pecho": ((.34, .05, .62), (.10, .28, 1.02), .02, .05), "telefono": ((.34, .05, .62), (.30, .12, 1.36), 0, .03), "apoyado": ((.30, .50, .84), (.30, .50, .84), .16, .08),
         # golf (18 dic 2026): las dos manos van juntas; con "palo": true en "cambia" el palo sigue a la mano derecha
         "golf_listo": ((.03, .38, .80), (.03, .40, .76), .14, .12), "golf_atras": ((-.30, .26, 1.42), (.40, .16, 1.50), -.02, .0), "golf_fin": ((.42, .12, 1.56), (-.30, .24, 1.46), -.05, -.05), "copa": ((.30, .14, 1.86), (.30, .14, 1.86), -.04, -.08)}

ELENCO = {
    "cientifico": dict(piel="piel", pelo="rizado", pelocol="#3A3434", barba="corta", lentes=True, ropa="bata", c="hueso", c2="#4F6F86", pant="carbon"),
    "chamana": dict(piel="piel3", pelo="trenzas", pelocol="#4A4340", ropa="rebozo", c="#8E2F3C", c2="amarillo", pant="#5B2430", mujer=True, edad=1),
    "detective": dict(piel="piel", pelo="corto", pelocol="#3B2416", ropa="camisa", c="#A58A63", c2="#4A3A2A", pant="cafe", gordo=1.28, ceja=1.25),
    "agente": dict(piel="piel2", pelo="peinado", pelocol="#15120F", ropa="abrigo", c="#22262E", c2="#3A3F49", pant="negro", sombrero="fedora"),
    "ejecutivo": dict(piel="piel", pelo="copete", pelocol="#8A3F1E", ropa="traje", c="azul", c2="naranja", pant="azulnoche"),
    "fundador": dict(piel="piel", pelo="peinado", pelocol="#1A1716", ropa="chamarra", c="#1E1F23", c2="#6E7278", pant="#23283A", lentes=True),
    "fundadora": dict(piel="piel2", pelo="largo", pelocol="#23150F", ropa="traje", c="#7A2E4A", c2="crema", pant="carbon", mujer=True),
    "japones": dict(piel="#DDA47C", pelo="calvo", pelocol="#B9B4AC", ceja=1.2, ropa="traje", c="#3A3E48", c2="rojo", pant="#2A2D35", lentes=True, edad=1),
    "ingeniera": dict(piel="piel2", pelo="chongo", pelocol="#2A1710", ropa="chaleco", c="naranja", c2="azulnoche", pant="#33425E", mujer=True, casco="blanco"),
    "ingeniero": dict(piel="piel3", pelo="corto", pelocol="#17110E", ropa="chaleco", c="amarillo", c2="#34495E", pant="#2A3346", casco="amarillo", barba="corta"),
    "trabajador": dict(piel="piel2", pelo="corto", pelocol="#1E1511", ropa="camisa", c="#4B76A8", c2="blanco", pant="#2C3448"),
    "periodista": dict(piel="#E3AE88", pelo="largo", pelocol="#6A3418", ropa="abrigo", c="#B87F3A", c2="crema", pant="carbon", mujer=True),
}


def _mano(piel, padre, lado):
    v = vacio((0, 0, 0), padre); M = mat(piel)
    bola(.072, M, v, (0, 0, .03), (1.0, .62, 1.15), 20)
    ab, pu, se = vacio((0, 0, 0), v), vacio((0, 0, 0), v), vacio((0, 0, 0), v)
    for k, (x, l) in enumerate([(-.048, .085), (-.017, .10), (.016, .10), (.047, .08)]):
        tubo([(x, 0, .07), (x * 1.25, -.008, .07 + l * .6), (x * 1.4, -.03, .07 + l)], [.021, .02, .017], M, ab, res=3)
        tubo([(x, 0, .07), (x * 1.05, -.06, .105), (x, -.072, .045)], [.022, .022, .019], M, pu, res=3)
        if k:
            tubo([(x * lado, 0, .07), (x * 1.05 * lado, -.06, .105), (x * lado, -.072, .045)], [.022, .022, .019], M, se, res=3)
        else:
            tubo([(x * lado, 0, .07), (x * lado, -.005, .14), (x * lado, -.005, .205)], [.022, .021, .018], M, se, res=3)
    for g in (ab, pu, se):
        tubo([(-.06 * lado, -.005, .0), (-.095 * lado, -.03, .045), (-.092 * lado, -.05, .085)], [.024, .023, .019], M, g, res=3)
    return v, {"abierta": ab, "puno": pu, "senala": se}


class Muneco:
    """Mide ~2 unidades. Mira hacia −Y (la cámara). Raíz en el piso."""
    def __init__(s, p, loc=(0, 0), rot=0.0, esc=1.0, **cambia):
        d = dict(ELENCO[p]) if isinstance(p, str) else dict(p); d.update(cambia); s.d = d; rnd = random.Random(str(p))
        s.raiz = vacio((loc[0], loc[1], 0), None, (0, 0, rot)); s.raiz.scale = (esc,) * 3
        g = d.get("gordo", 1.0); s.g = g; P = mat(d["piel"]); C = mat(d["c"]); C2 = mat(d["c2"]); PT = mat(d["pant"]); s.P = P
        s.torso = vacio((0, 0, .78), s.raiz); T = s.torso  # pivote en la cadera
        # torso
        largo = d["ropa"] in ("bata", "abrigo", "rebozo"); z0 = -.42 if largo else -.06
        per = suave([(.16, z0), (.27 if largo else .22, z0 + .02), (.25, .0), (.245 * (1.0 if g < 1.1 else 1.12), .22), (.25, .42), (.20, .56), (.10, .63)], 30)
        dentro = largo and d["ropa"] != "rebozo"
        objeto("torso", torno(per, 44, g, .74 * g, .02, 3), C, T)
        if d["ropa"] in ("bata", "abrigo", "traje", "chamarra", "chaleco"):  # pechera en V, solapas, corbata o botones
            F = lambda z, r=.0: -(.198 * g + r) if z < .42 else -(.198 * g + r - (z - .42) * .45)
            me = malla([(0, F(.1, .012), .12), (-.085, F(.4, .006), .5), (-.07, F(.56, -.01), .60), (.07, F(.56, -.01), .60), (.085, F(.4, .006), .5)], [(0, 4, 3, 2, 1)], 0)
            o = objeto("pechera", me, C2 if d["ropa"] != "traje" else mat("blanco"), T); m = o.modifiers.new("s", "SOLIDIFY"); m.thickness = .03; m = o.modifiers.new("b", "BEVEL"); m.width = .012; m.segments = 3
            for q in (-1, 1):
                tubo([(q * .075, F(.56, -.01), .61), (q * .10, F(.42, .012), .44), (q * .015, F(.12, .02), .10)], [.02, .034, .02], mat(d["c"], "arcilla", rug=.5), T)
            if d["ropa"] == "traje":
                tubo([(0, F(.5, .012), .565), (0, F(.4, .03), .45), (0, F(.2, .035), .22)], [.026, .022, .034], C2, T)
            if d["ropa"] == "chamarra":
                tubo([(0, F(.1, .02), .10), (0, F(.0, .03), -.05)], [.009, .009], mat("acero"), T)
            for zb in ((.02, -.14, -.28) if largo else (.02,)):
                bola(.02, mat("negro"), T, (.05, F(.0, .045), zb), (1, .6, 1), 12)
        elif d["ropa"] == "camisa":
            for zb in (.46, .33, .2, .07):
                bola(.016, C2, T, (0, -.192 * g, zb), (1, .6, 1), 12)
            for q in (-1, 1):
                o = caja(.10, .03, .07, C, T, (q * .06, -.135 * g, .56), (.6, q * .35, q * .3))
            o = caja(.10, .02, .11, C, T, (.11 * g, -.175 * g, .30), (0, 0, .25))
        elif d["ropa"] == "rebozo":
            tubo([(-.26, -.02, .50), (-.12, -.22, .36), (.16, -.24, .14), (.27, -.08, -.02)], [.07, .075, .07, .06], C2, T)
            tubo([(.26, -.02, .50), (.10, -.21, .42), (-.10, -.23, .24)], [.065, .07, .05], C2, T)
        if d["ropa"] == "chaleco":
            for zb in (.12, .34):
                objeto("cinta", torno([(.262, zb), (.268, zb + .02), (.262, zb + .04)], 44, g, .745 * g, .006), mat("blanco"), T)
        # brazos y manos
        s.hombro = [Vector((-.235 * g, 0, .50)), Vector((.235 * g, 0, .50))]; s.manga = []; s.mano = []
        for k in (0, 1):
            s.manga.append(tubo([(0, 0, 0)] * 3, [.085, .072, .062], C, T)); s.mano.append(_mano(d["piel"], T, -1 if k else 1))
            bola(.095, C, T, s.hombro[k] - Vector((0, 0, .015)), (1, .95, 1), 20)
        s.punos = [cilindro(.068, .035, C2 if d["ropa"] in ("traje", "camisa") else C, T) for _ in (0, 1)]
        # piernas
        s.pierna = []; s.zapato = []
        for k in (-1, 1):
            s.pierna.append(tubo([(0, 0, 0)] * 3, [.105, .085, .075], PT, s.raiz)); z = vacio((0, 0, 0), s.raiz); s.zapato.append(z)
            objeto("zap", torno(suave([(.02, 0), (.1, .004), (.105, .05), (.07, .11), (.01, .125)], 16), 24, .85, 1.45, .008), mat(d.get("zap", "#1B1512")), z, (0, -.05, 0))
        bola(.2, PT, s.raiz, (0, 0, .79), (1.05 * g, .78 * g, .6), 28)
        # cabeza
        tubo([(0, 0, .58), (0, -.005, .68), (0, 0, .78)], [.075, .068, .075], P, T)
        s.cab = vacio((0, -.01, .73), T); H = s.cab; s.H = H
        ch = 1.1 if g > 1.1 else 1.0
        per = suave([(.02, 0), (.13 * ch, .02), (.215 * ch, .13), (.235, .27), (.225, .40), (.16, .51), (.03, .555)], 36)
        objeto("cabeza", torno(per, 48, 1.0, .95, .012, rnd.randint(1, 99)), P, H)
        for q in (-1, 1):
            bola(.06, P, H, (q * .235, .02, .25), (.5, .8, 1.15), 20); bola(.03, mat(d["piel"], "arcilla", rug=.7), H, (q * .256, -.005, .25), (.5, .7, 1.1), 12)
            bola(.075, P, H, (q * .118, -.135, .16), (1.0, .72, .85), 22)
        bola(.052 if d.get("mujer") else .064, P, H, (0, -.25, .225), (.82, 1.1, 1.05), 24); tubo([(0, -.205, .33), (0, -.232, .28), (0, -.25, .235)], [.022, .03, .04], P, H)
        s.ojos = []; s.pup = []; s.par = []
        for q in (-1, 1):
            e = vacio((q * .092, -.172, .305), H); bola(.068, mat("#F6F1E8", "ojo"), e, (0, 0, 0), (1, .8, 1.06), 24, 0)
            pv = vacio((0, 0, 0), e); bola(.03, mat(d.get("iris", "#4A2E1C"), "ojo"), pv, (0, -.046, 0), (1, .45, 1), 18, 0); bola(.017, mat("#070707", "ojo"), pv, (0, -.0565, 0), (1, .45, 1), 14, 0); bola(.006, mat("#FFFFFF", "luz", fuerza=1.5), pv, (.009, -.064, .010), (1, 1, 1), 8, 0)
            cap = [(.0745 * math.sin(a), .0745 * math.cos(a)) for a in [math.pi * .5 * k / 10 for k in range(10, -1, -1)]]
            cap = [(max(.0004, r), z) for r, z in cap]
            l = objeto("parp", torno(cap, 24, 1, .84, .0), P, vacio((0, 0, 0), e)); s.par.append(l.parent); s.ojos.append(e); s.pup.append(pv)
        g2 = .019 * d.get("ceja", 1.0) * (.75 if d.get("mujer") else 1)
        s.cejas = [tubo([(0, 0, 0)] * 3, [g2 * .8, g2 * 1.15, g2 * .6], mat(d["pelocol"]), H, res=3) for _ in (0, 1)]
        s.labio = tubo([(0, 0, 0)] * 5, .0125, mat("#8E3B2E" if not d.get("mujer") else "#B0382F"), H, res=3)
        s.hueco = bola(1, mat("#2A0A08", "liso"), H, (0, -.2, .1), (1, 1, 1), 24, 0); s.dientes = caja(1, 1, 1, mat("#F2EBDD", "liso"), H, bisel=.2, abollar=0); s.lengua = bola(1, mat("#B8443C", "liso"), H, (0, 0, 0), (1, 1, 1), 16, 0)
        s._pelo(rnd)
        if d.get("lentes"):
            G = mat("#15130F", "liso")
            for q in (-1, 1):
                tubo([(q * .092 + math.cos(a) * .088, -.262 + abs(math.cos(a)) * .006, .30 + math.sin(a) * .08) for a in [k * math.pi / 4 for k in range(8)]], .0105, G, H, cerrado=True, res=3)
                tubo([(q * .178, -.25, .315), (q * .232, -.1, .31), (q * .245, .04, .29)], .009, G, H, res=2)
            tubo([(-.012, -.268, .315), (0, -.272, .325), (.012, -.268, .315)], .009, G, H, res=2)
        s.palo = None
        if d.get("palo"):
            s.palo = vacio((0, 0, 0), T); cilindro(.024, .24, mat("carbon"), s.palo, (0, 0, -.08), seg=14); cilindro(.013, .72, mat("acero", "metal"), s.palo, (0, 0, .14), seg=12); bola(.075, mat(d["palo"] if isinstance(d["palo"], str) else "acero", "metal"), s.palo, (.0, -.03, .87), (.75, 1.35, .62), 18)
        s.est = {"pose": POSES["reposo"], "cara": CARAS["neutral"], "mira": (0, 0), "gira": 0.0, "manos": ("abierta", "abierta")}; s.sentado = False

    def _pelo(s, rnd):
        d, H = s.d, s.H; e = d["pelo"]; M = mat(d["pelocol"])

        def casco_pelo(zf=.40, zb=.12, sal=.018):
            vs, fs = [], []; N, K = 40, 14
            for j in range(K + 1):
                for k in range(N):
                    a = 2 * math.pi * k / N; fr = .5 - .5 * math.sin(a)  # fr=1 al frente (−Y)
                    zb0 = zb + (zf - zb) * min(1, fr * 1.35) ** 1.5; z = zb0 + (.57 - zb0) * (j / K) ** .85; q = min(1, max(0, (z - .0) / .555))
                    r = .24 * math.sqrt(max(0, 1 - max(0, (z - .27) / .30) ** 2.3)) if z > .27 else .238
                    w = (1 + .05 * math.sin(a * 14 + z * 20)); vs.append((math.cos(a) * (r + sal) * w, math.sin(a) * (r * .96 + sal) * w + .006, z + .004))
            for j in range(K):
                for k in range(N):
                    a, b = j * N + k, j * N + (k + 1) % N; fs.append((a, b, b + N, a + N))
            fs.append(tuple(K * N + k for k in range(N)))
            o = objeto("pelo", malla(vs, fs, .012, 6, 4), M, H); m = o.modifiers.new("s", "SOLIDIFY"); m.thickness = .02; return o
        if e == "rizado":
            for k in range(78):
                a = rnd.random() * 6.283; z = .36 + rnd.random() ** .8 * .22; fr = -math.sin(a)
                if fr > .45 and z < .46:
                    continue
                r = .232 * math.sqrt(max(.02, 1 - max(0, (z - .30) / .30) ** 2.2)); bola(rnd.uniform(.042, .062), M, H, (math.cos(a) * r * 1.04, math.sin(a) * r + .012, z + .01), (1, 1, .9), 14, None, k)
        elif e == "calvo":
            for k in range(14):
                a = math.pi * k / 13; bola(.045, M, H, (math.cos(a) * .235, math.sin(a) * .2 + .03, .22 + .05 * math.sin(a)), (.8, .8, 1.2), 12)
        else:
            casco_pelo(.415 if e != "largo" else .43, .08 if e in ("largo", "trenzas", "chongo") else .16)
        if e in ("peinado", "copete"):
            n = 9
            for k in range(n):
                x = -.16 + .32 * k / (n - 1); al = .05 if e == "peinado" else .13
                tubo([(x, -.19 + abs(x) * .35, .43), (x * .9 + .03, -.20 + abs(x) * .3, .50 + al * .6), (x * .8 + .06, -.04, .55 + al * .35), (x * .7 + .05, .12, .50)], [.022, .036, .036, .02], M, H, res=3)
        elif e == "corto":
            for k in range(46):
                a = rnd.random() * 6.283; r = .05 + rnd.random() * .17; z = .58 - (r / .235) ** 2 * .15; y = math.sin(a) * r
                tubo([(math.cos(a) * r, y, z - .02), (math.cos(a) * r * 1.08, y - .02, z + .025), (math.cos(a) * r * 1.2, y - .05, z + .03)], [.025, .02, .008], M, H, res=2)
        elif e == "largo":
            for k in range(13):
                a = math.pi * (-.12 + 1.24 * k / 12); x, y = math.cos(a), math.sin(a)
                tubo([(x * .20, y * .2, .48), (x * .262, y * .25 + .01, .28), (x * .27, y * .25 + .02, .06), (x * .235, y * .2 + .03, -.12)], [.04, .055, .05, .022], M, H, res=3)
            for q in (() if d.get("gorra") else (-1, 1)):
                tubo([(0, -.16, .50), (q * .12, -.215, .46), (q * .225, -.10, .33)], [.03, .042, .025], M, H, res=3)
        elif e == "trenzas":
            for q in (-1, 1):
                for k in range(8):
                    bola(.042 - k * .0025, M, H, (q * (.235 - k * .004) + (.012 if k % 2 else -.012), -.06 - k * .012, .16 - k * .062), (1, .9, 1.05), 14)
                tubo([(0, -.14, .51), (q * .12, -.205, .46), (q * .222, -.08, .30)], [.03, .045, .03], M, H, res=3)
        elif e == "chongo":
            bola(.09, M, H, (0, .17, .50), (1, 1, 1), 24)
        if d.get("barba"):
            for k in range(60):
                a = math.radians(-90 + rnd.uniform(-82, 82)); z = rnd.uniform(.0, .15) + abs(math.sin((a + math.pi / 2))) * .10
                if z > .075 and abs(math.cos(a)) < .42:
                    continue
                r = (.13 + .7 * max(0, z)) if z < .13 else .222; bola(rnd.uniform(.024, .034), M, H, (math.cos(a) * r, math.sin(a) * r * .97 - .004, z + .012), (1, 1, 1), 10, None, k)
            for q in (-1, 1):
                tubo([(q * .006, -.243, .155), (q * .05, -.236, .15), (q * .092, -.205, .115)], [.015, .018, .01], M, H, res=3)
        if d.get("sombrero") == "fedora":
            F = mat("#1B1D22"); cilindro(.36, .025, F, H, (0, .0, .43), (-.06, 0, 0)); objeto("copa", torno(suave([(.25, .44), (.245, .52), (.22, .62), (.15, .66), (.02, .64)], 20), 40, 1, .95, .012), F, H); objeto("cinta", torno([(.254, .455), (.256, .48), (.25, .505)], 40, 1, .95, .003), mat("naranja"), H)
        if d.get("casco"):
            K = mat(d["casco"]); objeto("casco", torno(suave([(.262, .37), (.268, .44), (.24, .55), (.15, .63), (.01, .655)], 22), 44, 1, 1.0, .006), K, H); tubo([(math.cos(a) * .275, math.sin(a) * .285 - .03, .375) for a in [k * math.pi / 6 for k in range(12)]], .018, K, H, cerrado=True, res=3); tubo([(0, -.25, .44), (0, -.1, .645), (0, .16, .60)], [.02, .028, .02], K, H, res=3)

        if d.get("gorra"):  # gorra lisa con visera, sin marcas
            K = mat(d["gorra"]); objeto("gorra", torno(suave([(.262, .40), (.266, .46), (.235, .56), (.14, .63), (.01, .645)], 22), 44, 1, 1.0, .006), K, H); bola(.2, K, H, (0, -.27, .415), (.98, .95, .13), 24, .004, rot=(.16, 0, 0)); bola(.022, K, H, (0, 0, .655), (1, 1, .7), 12)

    # ---------- animación ----------
    def poner(s, pose=None, cara=None, mira=None, gira=None, manos=None, camina=None, t=0.0, vivo=1.0, parp=0.0):
        """Todo en valores ya interpolados. camina = fase (rad) o None. Se llama en cada pose de stop-motion."""
        P, C = pose, cara; T = s.torso; incl, cab = P[2], P[3]; resp = math.sin(t * 2.1) * .006 * vivo
        T.location.z = (.78 if not s.sentado else .56) + resp + (abs(math.sin(camina)) * .03 if camina is not None else 0)
        T.rotation_euler = (incl, math.sin(t * 1.3) * .012 * vivo + (math.sin(camina) * .05 if camina is not None else 0), 0)
        for k in (0, 1):
            q = -1 if k == 0 else 1; h = P[k]; g = 1 + (s.g - 1) * .8
            m = Vector((q * h[0] * g, -h[1] * (1 + (s.g - 1) * .6), h[2] - .78 + math.sin(t * 2.3 + k) * .008 * vivo))
            if camina is not None:
                m.y += math.sin(camina + (0 if k else math.pi)) * .16
            a = s.hombro[k]; v = m - a; L = v.length; l1, l2 = .30, .30
            if L > .585:
                m = a + v * (.585 / L); v = m - a; L = .585
            h2 = math.sqrt(max(0, l1 * l1 - (L / 2) ** 2)); eje = v.normalized(); abajo = Vector((q * .55, .35, -1)); abajo = (abajo - eje * abajo.dot(eje)).normalized(); codo = a + v / 2 + abajo * h2
            mover_tubo(s.manga[k], [a, codo, m]); dr = (m - codo).normalized(); rq = dr.to_track_quat("Z", "Y"); s.mano[k][0].location = m; s.mano[k][0].rotation_mode = "QUATERNION"; s.mano[k][0].rotation_quaternion = rq
            s.punos[k].location = m - dr * .03; s.punos[k].rotation_mode = "QUATERNION"; s.punos[k].rotation_quaternion = rq
            for n, o in s.mano[k][1].items():
                for c in o.children:
                    c.hide_render = n != (manos or ("abierta", "abierta"))[k]
            # piernas
            cad = Vector((q * .115 * s.g, 0, T.location.z + .0)); pie = Vector((q * .13 * s.g, -.0, .10)); zr = 0
            if s.sentado:
                pie = Vector((q * .14 * s.g, -.46, .10)); rod = Vector((q * .14 * s.g, -.44, .58))
            else:
                if camina is not None:
                    f = camina + (math.pi if k else 0); pie.y = -math.sin(f) * .22; pie.z += max(0, math.cos(f)) * .12; zr = -max(0, math.cos(f)) * .35
                rod = (cad + pie) / 2 + Vector((0, -.05 - abs(pie.y) * .25, .0))
            mover_tubo(s.pierna[k], [cad, rod, pie]); s.zapato[k].location = pie - Vector((0, 0, .10)); s.zapato[k].rotation_euler = (zr, 0, q * .18)
        if s.palo:
            m = s.mano[1][0].location; dr = Vector((m.x, m.y, m.z - .75 + abs(m.x) * 1.7)).normalized(); s.palo.location = m; s.palo.rotation_mode = "QUATERNION"; s.palo.rotation_quaternion = dr.to_track_quat("Z", "Y")
        s.cab.rotation_euler = (cab + math.sin(t * 1.1) * .012 * vivo, math.sin(t * .8 + 1) * .015 * vivo, gira or 0)
        ci, ce, pa, ba, bc, bo = C; pa = max(pa, parp); mx, my = mira or (0, 0)
        for k in (0, 1):
            q = -1 if k == 0 else 1; s.pup[k].rotation_euler = (-my * .42, 0, mx * .5)
            s.par[k].rotation_euler = (math.radians(-62 + 118 * pa), 0, 0); s.par[k].scale = (1.02, 1.02, 1.02)
            y = -.232; mover_tubo(s.cejas[k], [(q * .035, y - .006, .392 + ci), (q * .095, y - .004, .41 + (ci + ce) * .6), (q * .158, y + .045, .39 + ce)])
        yb = -.214; zb = .105; w, n = ba, 5; ab = bo
        mover_tubo(s.labio, [(w * x, yb + abs(x) ** 2 * .045 - (.006 if ab < .01 else 0), zb + bc * (abs(x) ** 2 - .35)) for x in (-1, -.5, 0, .5, 1)], .0125 if ab < .012 else .0001)
        for o in (s.hueco, s.dientes, s.lengua):
            o.hide_render = ab < .012
        if ab >= .012:
            zc = zb - ab * .18; s.hueco.location = (0, yb + .012, zc); s.hueco.scale = (w * .82, .032, ab * .72); s.dientes.location = (0, yb - .012, zc + ab * .30); s.dientes.scale = (w * 1.05, .02, ab * .28); s.lengua.location = (0, yb - .004, zc - ab * .42); s.lengua.scale = (w * .45, .022, ab * .22)


class Robot:
    """Robot de plastilina naranja con pantalla por cara."""
    def __init__(s, p=None, loc=(0, 0), rot=0.0, esc=1.0, c="naranja", **k):
        s.raiz = vacio((loc[0], loc[1], 0), None, (0, 0, rot)); s.raiz.scale = (esc,) * 3; R = s.raiz; C = mat(c); G = mat("#4A4D55"); s.sentado = False
        s.torso = vacio((0, 0, .62), R); T = s.torso; caja(.5, .36, .52, C, T, (0, 0, .02), bisel=.09); cilindro(.09, .03, G, T, (0, -.175, .30), (math.pi / 2, 0, 0)); cilindro(.06, .045, mat("naranja2", "luz", fuerza=3), T, (0, -.175, .30), (math.pi / 2, 0, 0)); caja(.4, .3, .1, G, T, (0, 0, -.08), bisel=.03)
        s.cab = vacio((0, 0, .60), T); H = s.cab; cilindro(.07, .1, G, H, (0, 0, -.05)); caja(.52, .42, .42, C, H, (0, 0, .04), bisel=.12); caja(.42, .05, .28, mat("#0B0D12", "ojo"), H, (0, -.205, .11), bisel=.02, abollar=0)
        s.ojo = [bola(.045, mat("#63E0FF", "luz", fuerza=6), H, (q * .1, -.232, .27), (1, .3, 1.15), 20, 0) for q in (-1, 1)]; s.boca = tubo([(0, 0, 0)] * 3, .010, mat("#63E0FF", "luz", fuerza=6), H, res=2)
        for q in (-1, 1):
            cilindro(.085, .06, G, H, (q * .25, 0, .25), (0, q * math.pi / 2, 0))
        tubo([(0, 0, .45), (0, 0, .58)], .012, G, H); bola(.035, mat("rojo", "luz", fuerza=3), H, (0, 0, .60), seg=16)
        s.br = [tubo([(0, 0, 0)] * 3, [.055, .05, .05], G, T) for _ in (0, 1)]; s.ma = [vacio((0, 0, 0), T) for _ in (0, 1)]
        for k, m in enumerate(s.ma):
            bola(.085, C, m, (0, 0, .02), seg=20)
            for a in (-.5, .5, 2.6):
                tubo([(math.sin(a) * .04, math.cos(a) * .04, .06), (math.sin(a) * .085, math.cos(a) * .085, .12), (math.sin(a) * .05, math.cos(a) * .05, .18)], [.022, .022, .014], G, m, res=3)
            bola(.1, C, T, ((-.3 if k == 0 else .3), 0, .42), seg=20)
        s.pi = [tubo([(0, 0, 0)] * 3, [.07, .06, .06], G, R) for _ in (0, 1)]; s.za = [caja(.2, .32, .13, C, R, bisel=.04) for _ in (0, 1)]; s.hombro = [Vector((-.3, 0, .42)), Vector((.3, 0, .42))]; s.g = 1

    def poner(s, pose, cara, mira=None, gira=None, manos=None, camina=None, t=0.0, vivo=1.0, parp=0.0):
        T = s.torso; T.location.z = .62 + math.sin(t * 2) * .004 + (abs(math.sin(camina)) * .03 if camina is not None else 0); T.rotation_euler = (pose[2], 0, math.sin(t * 1.2) * .02)
        for k in (0, 1):
            q = -1 if k == 0 else 1; h = pose[k]; m = Vector((q * (h[0] + .06), -h[1], h[2] - .70)); a = s.hombro[k]
            if camina is not None:
                m.y += math.sin(camina + (0 if k else math.pi)) * .14
            v = m - a; L = min(.57, v.length); m = a + v.normalized() * L; v = m - a; h2 = math.sqrt(max(0, .09 - (L / 2) ** 2)); e = v.normalized(); ab = Vector((q * .6, .3, -1)); ab = (ab - e * ab.dot(e)).normalized(); c = a + v / 2 + ab * h2; mover_tubo(s.br[k], [a, c, m])
            s.ma[k].location = m; s.ma[k].rotation_mode = "QUATERNION"; s.ma[k].rotation_quaternion = (m - c).normalized().to_track_quat("Z", "Y"); pie = Vector((q * .14, 0, .12))
            if camina is not None:
                f = camina + (math.pi if k else 0); pie.y = -math.sin(f) * .18; pie.z += max(0, math.cos(f)) * .09
            mover_tubo(s.pi[k], [Vector((q * .14, 0, T.location.z - .04)), Vector((q * .15, -.03, (T.location.z + pie.z) / 2)), pie]); s.za[k].location = pie - Vector((0, .04, .12))
        s.cab.rotation_euler = (pose[3], 0, gira or 0); mx, my = mira or (0, 0); pa = max(cara[2] * .7, parp)
        for k, o in enumerate(s.ojo):
            o.location.x = (-.1 if k == 0 else .1) + mx * .05; o.location.z = .27 + my * .03; o.scale.z = max(.12, 1 - pa)
        mover_tubo(s.boca, [(x * .07, -.236, .165 + cara[4] * (abs(x) - .4) * 1.2) for x in (-1, 0, 1)])


class Carnero:
    """La mascota de Impulso Real en plastilina: lana de bolitas, cuernos enrollados y bufanda naranja."""
    def __init__(s, p=None, loc=(0, 0), rot=0.0, esc=1.0, **k):
        s.raiz = vacio((loc[0], loc[1], 0), None, (0, 0, rot)); s.raiz.scale = (esc,) * 3; R = s.raiz; W = mat("blanco"); N = mat("#2B2422"); rnd = random.Random(5); s.sentado = False; s.g = 1
        s.torso = vacio((0, 0, .45), R); T = s.torso
        for k in range(120):
            u = rnd.uniform(-1, 1); a = rnd.random() * 6.283; r = math.sqrt(1 - u * u); bola(rnd.uniform(.085, .12), W, T, (math.cos(a) * r * .40, math.sin(a) * r * .34, .30 + u * .36), seg=14, semilla=k)
        s.cab = vacio((0, -.18, .78), T); H = s.cab; objeto("cara", torno(suave([(.02, -.14), (.12, -.12), (.15, .0), (.185, .16), (.17, .30), (.04, .38)], 28), 36, 1, .9, .01), N, H); bola(.12, N, H, (0, -.09, -.05), (1, .9, .75), 24)
        for k in range(34):
            a = rnd.random() * 6.283; r = rnd.random() * .16; bola(rnd.uniform(.055, .08), W, H, (math.cos(a) * r, math.sin(a) * r * .9 + .02, .37 + rnd.random() * .08), seg=14, semilla=k)
        for q in (-1, 1):
            K = mat("#C89248"); pts = []; rad = []
            for k in range(13):
                a = 1.2 - k * .52; rr = .20 - k * .0115; pts.append((q * (.20 + k * .012 + math.cos(a) * rr * .55), .05 + k * .002, .26 + math.sin(a) * rr)); rad.append(.062 - k * .0042)
            tubo(pts, rad, K, H); bola(.06, N, H, (q * .22, -.02, .12), (1.4, .4, .7), 16, rot=(0, q * .4, 0)); bola(.014, mat("#0A0707"), H, (q * .035, -.195, -.04), seg=10)
        s.ojos, s.pup, s.par = [], [], []
        for q in (-1, 1):
            e = vacio((q * .07, -.135, .20), H); bola(.052, mat("#F6F1E8", "ojo"), e, seg=20, abollar=0); p2 = vacio((0, 0, 0), e); bola(.026, mat("#0A0707", "ojo"), p2, (0, -.047, 0), (1, .5, 1), 14, 0); cap = [(max(.0004, .057 * math.sin(a)), .057 * math.cos(a)) for a in [math.pi * .5 * k / 8 for k in range(8, -1, -1)]]
            l = objeto("p", torno(cap, 20, 1, 1, 0), N, vacio((0, 0, 0), e)); s.par.append(l.parent); s.pup.append(p2)
        s.labio = tubo([(0, 0, 0)] * 3, .009, mat("#8A5A50"), H, res=2); O = mat("naranja")
        tubo([(math.cos(a) * .25, math.sin(a) * .24 - .10, .60 + .02 * math.sin(a * 3)) for a in [k * math.pi / 5 for k in range(10)]], .065, O, T, cerrado=True); tubo([(.10, -.33, .58), (.15, -.40, .40), (.13, -.40, .20)], [.05, .06, .055], O, T)
        for x in (-.2, .2):
            for y in (-.12, .16):
                cilindro(.065, .42, N, R, (x, y, 0), r2=.075)

    def poner(s, pose, cara, mira=None, gira=None, manos=None, camina=None, t=0.0, vivo=1.0, parp=0.0):
        s.torso.location.z = .45 + math.sin(t * 2.2) * .006; s.cab.rotation_euler = (pose[3] + math.sin(t * 1.4) * .03, math.sin(t * .9) * .05, gira or 0); mx, my = mira or (0, 0)
        for k in (0, 1):
            s.pup[k].rotation_euler = (-my * .5, 0, mx * .5); s.par[k].rotation_euler = (math.radians(-62 + 118 * max(cara[2], parp)), 0, 0)
        mover_tubo(s.labio, [(x * .06, -.19 + abs(x) * .02, -.085 + cara[4] * (abs(x) - .4)) for x in (-1, 0, 1)])


def crear(p, **k):
    return {"robot": Robot, "carnero": Carnero}.get(p, Muneco)(p, **k)
