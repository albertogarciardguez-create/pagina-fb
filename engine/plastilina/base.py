"""Plastilina · base: materiales de arcilla, geometría hecha a mano, luces y cámara (Blender/bpy, Cycles)."""
import math, random
import bpy
from mathutils import Vector, Matrix, noise

COL = {"naranja": "#FF6B00", "negro": "#17181B", "blanco": "#F4EFE6", "carbon": "#2A2B30", "naranja2": "#FF9F43", "piel": "#D99A72",
       "piel2": "#B9744C", "piel3": "#8A5232", "rojo": "#C5281C", "azul": "#2B5FA8", "azulnoche": "#18263F", "verde": "#3E7D4A", "menta": "#57B59A",
       "teal": "#0F5A5C", "amarillo": "#F0B429", "crema": "#E6D3AE", "madera": "#7A4A28", "madera2": "#4B2B18", "gris": "#8B9098", "acero": "#A9B0B8",
       "arena": "#C08A55", "luna": "#9A928A", "rosa": "#D9587C", "morado": "#5B3E8C", "papel": "#E9DFC8", "cafe": "#4A2C1A", "hueso": "#EFE3CC"}


def rgb(c):
    c = COL.get(c, c).lstrip("#")
    v = [int(c[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    return tuple(x / 12.92 if x <= .04045 else ((x + .055) / 1.055) ** 2.4 for x in v)


_M = {}


def limpiar_materiales():
    _M.clear()


def mat(col, tipo="arcilla", **k):
    """tipo: arcilla (huellas y poros) | liso | luz (emite) | vidrio | metal"""
    key = (col, tipo, tuple(sorted(k.items())))
    if key in _M:
        return _M[key]
    m = bpy.data.materials.new(str(key)[:50]); m.use_nodes = True
    nt = m.node_tree; L = nt.links; b = nt.nodes["Principled BSDF"]; c = rgb(col)
    _M[key] = m
    if tipo == "luz":
        b.inputs["Base Color"].default_value = (0, 0, 0, 1); b.inputs["Emission Color"].default_value = (*c, 1); b.inputs["Emission Strength"].default_value = k.get("fuerza", 4)
        return m
    b.inputs["Base Color"].default_value = (*c, 1)
    if tipo == "vidrio":
        b.inputs["Roughness"].default_value = .12; b.inputs["Alpha"].default_value = k.get("alfa", .25)
        return m
    b.inputs["Roughness"].default_value = k.get("rug", .58 if tipo == "arcilla" else .4)
    if tipo == "metal":
        b.inputs["Metallic"].default_value = .55; b.inputs["Roughness"].default_value = .42
    if tipo == "ojo":
        b.inputs["Roughness"].default_value = .18; b.inputs["Coat Weight"].default_value = .6
        return m
    N = nt.nodes.new
    tc = N("ShaderNodeTexCoord"); mp = N("ShaderNodeMapping"); mp.name = "BOIL"
    n1 = N("ShaderNodeTexNoise"); n1.inputs["Scale"].default_value = 7; n1.inputs["Detail"].default_value = 4
    w = N("ShaderNodeTexWave"); w.wave_type = "RINGS"; w.inputs["Scale"].default_value = 34; w.inputs["Distortion"].default_value = 7; w.inputs["Detail"].default_value = 1; w.inputs["Detail Scale"].default_value = .6
    mk = N("ShaderNodeTexNoise"); mk.inputs["Scale"].default_value = 6.5
    r = N("ShaderNodeValToRGB"); r.color_ramp.elements[0].position = .53; r.color_ramp.elements[1].position = .62
    mu = N("ShaderNodeMath"); mu.operation = "MULTIPLY"
    b1 = N("ShaderNodeBump"); b1.inputs["Strength"].default_value = .5; b1.inputs["Distance"].default_value = .035
    b2 = N("ShaderNodeBump"); b2.inputs["Strength"].default_value = .22 if tipo == "arcilla" else .08; b2.inputs["Distance"].default_value = .008
    L.new(tc.outputs["Object"], mp.inputs[0])
    for n in (n1, w, mk):
        L.new(mp.outputs[0], n.inputs["Vector"])
    L.new(mk.outputs[0], r.inputs[0]); L.new(r.outputs[0], mu.inputs[0]); L.new(w.outputs[0], mu.inputs[1])
    L.new(n1.outputs[0], b1.inputs["Height"]); L.new(mu.outputs[0], b2.inputs["Height"]); L.new(b1.outputs[0], b2.inputs["Normal"]); L.new(b2.outputs[0], b.inputs["Normal"])
    hs = N("ShaderNodeHueSaturation"); hs.inputs["Color"].default_value = (*c, 1)
    mr = N("ShaderNodeMapRange"); mr.inputs["From Min"].default_value = .3; mr.inputs["From Max"].default_value = .7; mr.inputs["To Min"].default_value = .8; mr.inputs["To Max"].default_value = 1.14
    L.new(n1.outputs[0], mr.inputs[0]); L.new(mr.outputs[0], hs.inputs["Value"]); L.new(hs.outputs[0], b.inputs["Base Color"])
    return m


def hervir(k):
    """Boil de stop-motion: las huellas cambian de lugar como si alguien hubiera vuelto a tocar la plastilina."""
    rnd = random.Random(k)
    v = (rnd.uniform(-.02, .02), rnd.uniform(-.02, .02), rnd.uniform(-.02, .02))
    for m in _M.values():
        n = m.node_tree.nodes.get("BOIL")
        if n:
            n.inputs["Location"].default_value = v


# ---------- geometría ----------
def objeto(nombre, me, material=None, padre=None, loc=(0, 0, 0), rot=(0, 0, 0)):
    o = bpy.data.objects.new(nombre, me); bpy.context.scene.collection.objects.link(o)
    o.location = loc; o.rotation_euler = rot
    if material is not None:
        o.data.materials.append(material)
    if padre:
        o.parent = padre
    return o


def vacio(loc=(0, 0, 0), padre=None, rot=(0, 0, 0)):
    return objeto("v", None, None, padre, loc, rot)


def malla(verts, caras, abollar=0.0, esc=2.2, semilla=0, liso=True):
    if abollar:
        of = Vector((semilla * 3.7, semilla * 1.3, semilla * 7.1)); out = []
        for v in verts:
            v = Vector(v); n = noise.noise_vector(v * esc + of); out.append(v + n * abollar)
        verts = out
    me = bpy.data.meshes.new("m"); me.from_pydata([tuple(v) for v in verts], [], caras)
    if liso:
        me.polygons.foreach_set("use_smooth", [True] * len(me.polygons))
    me.update()
    return me


def torno(perfil, seg=40, sx=1.0, sy=1.0, abollar=.012, semilla=0, esc=2.6, fn=None):
    """Sólido de revolución: perfil [(radio, z)...] de abajo hacia arriba; fn(v) deforma cada vértice."""
    vs, fs = [], []
    for r, z in perfil:
        for k in range(seg):
            a = 2 * math.pi * k / seg; v = Vector((math.cos(a) * r * sx, math.sin(a) * r * sy, z)); vs.append(fn(v) if fn else v)
    n = len(perfil)
    for j in range(n - 1):
        for k in range(seg):
            a, b = j * seg + k, j * seg + (k + 1) % seg; fs.append((a, b, b + seg, a + seg))
    fs.append(tuple(reversed(range(seg)))); fs.append(tuple((n - 1) * seg + k for k in range(seg)))
    return malla(vs, fs, abollar, esc, semilla)


def suave(puntos, n=24):
    """Interpola un perfil con Catmull-Rom para que las formas salgan redondas."""
    P = [puntos[0]] + list(puntos) + [puntos[-1]]; out = []; tr = len(puntos) - 1; por = max(2, n // tr)
    for i in range(1, len(P) - 2):
        for j in range(por):
            t = j / por; q = []
            for c in (0, 1):
                a, b, d, e = P[i - 1][c], P[i][c], P[i + 1][c], P[i + 2][c]
                q.append(.5 * (2 * b + (d - a) * t + (2 * a - 5 * b + 4 * d - e) * t * t + (3 * b - a - 3 * d + e) * t ** 3))
            out.append((max(.0005, q[0]), q[1]))
    out.append(puntos[-1])
    return out


def bola(r, material, padre=None, loc=(0, 0, 0), sc=(1, 1, 1), seg=28, abollar=None, semilla=0, rot=(0, 0, 0)):
    per = [(max(.0004, r * math.sin(math.pi * k / (seg // 2))), -r * math.cos(math.pi * k / (seg // 2))) for k in range(seg // 2 + 1)]
    me = torno(per, seg, abollar=0)
    ab = r * .06 if abollar is None else abollar; of = Vector((semilla * 3.1, semilla * 1.7, semilla)); q = 1.6 / max(r, .001)
    for v in me.vertices:
        c = v.co.copy(); n = noise.noise_vector(c * q + of) * ab; v.co = Vector(((c.x + n.x) * sc[0], (c.y + n.y) * sc[1], (c.z + n.z) * sc[2]))
    return objeto("bola", me, material, padre, loc, rot)


def caja(w, d, h, material, padre=None, loc=(0, 0, 0), rot=(0, 0, 0), bisel=None, abollar=None, semilla=0):
    """Bloque de plastilina con cantos redondos; el origen está en el centro de la base."""
    import bmesh
    bm = bmesh.new(); bmesh.ops.create_cube(bm, size=1)
    for v in bm.verts:
        v.co = Vector((v.co.x * w, v.co.y * d, (v.co.z + .5) * h))
    bi = min(w, d, h) * .18 if bisel is None else bisel
    if bi > 0:
        bmesh.ops.bevel(bm, geom=list(bm.edges), offset=bi, segments=4, profile=.6, affect="EDGES")
    long = [e for e in bm.edges if e.calc_length() > max(w, d, h) / 5]
    if long:
        bmesh.ops.subdivide_edges(bm, edges=long, cuts=5, use_grid_fill=True)
    ab = min(.02, min(w, d, h) * .07) if abollar is None else abollar; of = Vector((semilla * 2.3 + w, d, h * 3))
    for v in bm.verts:
        v.co += noise.noise_vector(v.co * 2.4 + of) * ab
    me = bpy.data.meshes.new("caja"); bm.to_mesh(me); bm.free(); me.polygons.foreach_set("use_smooth", [True] * len(me.polygons)); me.update()
    return objeto("caja", me, material, padre, loc, rot)


def cilindro(r, h, material, padre=None, loc=(0, 0, 0), rot=(0, 0, 0), r2=None, seg=32, abollar=None, borde=None):
    r2 = r if r2 is None else r2; b = min(r, r2, h / 2) * .3 if borde is None else borde
    per = [(.0004, 0), (max(.001, r - b), 0), (r - b * .3, b * .3), (r, b)] + [(r + (r2 - r) * k / 5, b + (h - 2 * b) * k / 5) for k in range(1, 5)] + [(r2, h - b), (r2 - b * .3, h - b * .3), (max(.001, r2 - b), h), (.0004, h)]
    return objeto("cil", torno(per, seg, abollar=min(.015, min(r, r2) * .08) if abollar is None else abollar), material, padre, loc, rot)


def tubo(pts, radios, material, padre=None, cerrado=False, res=6):
    """Churro de plastilina sobre una curva; se puede mover en cada cuadro con mover_tubo."""
    cu = bpy.data.curves.new("tubo", "CURVE"); cu.dimensions = "3D"; cu.bevel_depth = 1; cu.bevel_resolution = res; cu.resolution_u = 8; cu.use_fill_caps = True
    sp = cu.splines.new("BEZIER"); sp.bezier_points.add(len(pts) - 1); sp.use_cyclic_u = cerrado
    o = objeto("tubo", cu, material, padre); mover_tubo(o, pts, radios)
    return o


def mover_tubo(o, pts, radios=None):
    sp = o.data.splines[0]
    for k, (bp, p) in enumerate(zip(sp.bezier_points, pts)):
        bp.co = p; bp.handle_left_type = bp.handle_right_type = "AUTO"
        if radios is not None:
            bp.radius = radios[k] if isinstance(radios, (list, tuple)) else radios


_FUENTE = {}


def letras(t, tam, material, padre=None, loc=(0, 0, 0), rot=(math.pi / 2, 0, 0), grosor=.22, fuente=None):
    """Letras de plastilina en relieve (de pie, mirando a la cámara)."""
    import os
    f = fuente or os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "fonts", "Montserrat-ExtraBold.ttf")
    cu = bpy.data.curves.new("txt", "FONT"); cu.body = t; cu.font = bpy.data.fonts.load(f, check_existing=True); cu.size = tam; cu.align_x = "CENTER"; cu.align_y = "BOTTOM_BASELINE"
    cu.extrude = tam * grosor * .5; cu.bevel_depth = tam * .035; cu.bevel_resolution = 3; cu.resolution_u = 6
    return objeto("letras", cu, material, padre, loc, rot)


# ---------- luz y cámara ----------
def mirar(o, de, a):
    o.location = de; o.rotation_euler = (Vector(a) - Vector(de)).to_track_quat("-Z", "Y").to_euler()


def luz(de, a, energia, tam, col, tipo="AREA", cono=40):
    l = bpy.data.lights.new("luz", tipo); l.energy = energia; l.color = rgb(col)
    if tipo == "AREA":
        l.size = tam
    else:
        l.shadow_soft_size = tam
        if tipo == "SPOT":
            l.spot_size = math.radians(cono); l.spot_blend = .5
    o = bpy.data.objects.new("luz", l); bpy.context.scene.collection.objects.link(o); mirar(o, de, a)
    return o


def mundo(col, f=1.0):
    w = bpy.data.worlds.new("w"); bpy.context.scene.world = w; w.use_nodes = True
    w.node_tree.nodes["Background"].inputs[0].default_value = (*rgb(col), 1); w.node_tree.nodes["Background"].inputs[1].default_value = f


def camara():
    c = bpy.data.cameras.new("cam"); o = bpy.data.objects.new("cam", c); bpy.context.scene.collection.objects.link(o); bpy.context.scene.camera = o
    c.sensor_fit = "VERTICAL"; c.sensor_height = 32; c.dof.use_dof = True; c.dof.aperture_blades = 7; c.clip_end = 400
    return o


def ease(x):
    x = min(1, max(0, x)); return x * x * (3 - 2 * x)


def rebote(x):
    if x <= 0:
        return 0.0
    if x >= 1:
        return 1.0
    return 1 + 2.2 * (x - 1) ** 3 + 1.2 * (x - 1) ** 2


def lerp(a, b, p):
    return [x + (y - x) * p for x, y in zip(a, b)] if isinstance(a, (list, tuple)) else a + (b - a) * p
