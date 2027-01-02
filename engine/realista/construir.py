#!/usr/bin/env python3
"""Construye un personaje humano realista (MPFB2/MakeHuman, activos CC0) y lo guarda en engine/elenco3d/<id>.blend.

  python3 engine/realista/construir.py engine/realista/elenco/<id>.json

Requiere bpy (pip install bpy) y MPFB2 instalado como extensión de Blender (ver engine/realista/LEEME.md).
El JSON define: macros (gender, age, muscle, weight, height, proportions, african, asian, caucasian), piel [r,g,b],
camisa, pantalon, zapatos, pelo [r,g,b], cejas, barba (0–1). Ropa, pelo, cejas y barba se generan a partir de la
malla del propio cuerpo (mismas influencias de huesos: se deforman con el esqueleto). Sin texturas de terceros.
"""
import sys, os, json, math, importlib, random
import bpy, bmesh, addon_utils
from mathutils import Vector
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

RAIZ = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
MH_DATA = os.environ.get("MH_DATA", "/tmp/claude-0/ir/mh/makehuman/data")
cfg = json.load(open(sys.argv[1], encoding="utf-8")); ID = cfg["id"]
SAL = os.path.join(RAIZ, "engine", "elenco3d"); os.makedirs(SAL, exist_ok=True)

bpy.ops.wm.read_factory_settings(use_empty=True)
addon_utils.enable("bl_ext.user_default.mpfb", default_set=True)
def imp(p, k):
    for a in list(sys.modules):
        if a.endswith(p): return getattr(importlib.import_module(a), k)
HS = imp("mpfb.services.humanservice", "HumanService"); HP = imp("mpfb.entities.objectproperties", "HumanObjectProperties"); TS = imp("mpfb.services.targetservice", "TargetService")

h = HS.create_human()
for k, v in cfg["macros"].items(): HP.set_value(k, v, entity_reference=h)
TS.reapply_macro_details(h)
ojos = HS.add_mhclo_asset(MH_DATA + "/eyes/high-poly/high-poly.mhclo", h, asset_type="Eyes", subdiv_levels=0, material_type="PROCEDURAL_EYES")
rig = HS.add_builtin_rig(h, "default")
# ojos: cada globo ocular va emparentado a su hueso (eye.L / eye.R) para que la mirada los gire
bpy.ops.object.select_all(action='DESELECT'); bpy.context.view_layer.objects.active = ojos; ojos.select_set(True)
for m in list(ojos.modifiers): ojos.modifiers.remove(m)
bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT'); bpy.ops.mesh.separate(type='LOOSE'); bpy.ops.object.mode_set(mode='OBJECT')
globos = list(bpy.context.selected_objects)
for g in globos:
    cx = sum((g.matrix_world @ v.co).x for v in g.data.vertices) / len(g.data.vertices); lado = "L" if cx > 0 else "R"
    mw = g.matrix_world.copy(); g.parent = rig; g.parent_type = 'BONE'; g.parent_bone = "eye." + lado; bpy.context.view_layer.update(); g.matrix_world = mw
ojos = globos[0]
bpy.context.view_layer.update()
for m in list(h.modifiers):
    if m.type == 'MASK': h.modifiers.remove(m)
# hornear las formas (targets) en la malla para poder cortarla
bpy.context.view_layer.objects.active = h
if h.data.shape_keys:
    h.shape_key_add(name="mix", from_mix=True)
    kb = h.data.shape_keys.key_blocks; mix = [v.co.copy() for v in kb["mix"].data]
    for k in list(kb)[::-1]: h.shape_key_remove(k)
    for v, c in zip(h.data.vertices, mix): v.co = c

EYE = rig.matrix_world @ rig.data.bones["eye.L"].head_local; EZ = EYE.z
VG = {g.index: g.name for g in h.vertex_groups}; HUESOS = {b.name for b in rig.data.bones}
def dominante(v):
    best, bw = None, 0
    for g in v.groups:
        n = VG[g.group]
        if n not in HUESOS or g.weight <= bw: continue
        best, bw = n, g.weight
    return best or ""
def es_helper(v):
    return any(VG[g.group].startswith(("helper", "joint")) or VG[g.group] in ("HelperGeometry", "JointCubes") for g in v.groups if g.weight > .5)

me = h.data; MW = h.matrix_world
def es_pelo(c, margen=0.0):
    dz = c.z - EZ
    if c.z < EZ - 0.1 or (c - Vector((0, -0.045, EZ))).length > 0.135: return False
    t = (c.y + 0.13) / 0.16; thr = 0.058 - 0.13 * min(max(t, 0), 1) + margen   # línea del pelo: alta al frente, baja en la nuca
    oreja = abs(c.x) > 0.062 and -0.085 < c.y < 0.0 and dz < 0.03
    return dz > thr and not oreja
zona = {}  # índice de cara -> camisa | pantalon | zapatos | pelo
for p in me.polygons:
    vs = [me.vertices[i] for i in p.vertices]
    if any(es_helper(v) for v in vs): zona[p.index] = "helper"; continue
    c = MW @ p.center; dom = [dominante(v) for v in vs]; d = max(set(dom), key=dom.count)
    if d.startswith(("foot", "toe")) or (c.z < 0.085 and d.startswith("lowerleg")): zona[p.index] = "zapatos"
    elif d.startswith(("upperleg", "lowerleg", "pelvis")) or (d in ("root", "spine05") and c.z < 1.0): zona[p.index] = "pantalon"
    elif d.startswith(("spine", "clavicle", "shoulder", "upperarm", "lowerarm", "breast")) or (d.startswith("neck") and c.z < 1.445):
        zona[p.index] = "camisa"
    if es_pelo(c) and d.startswith(("head", "neck", "temporalis", "oculi", "special")): zona[p.index] = "pelo"

import collections
print("zonas:", collections.Counter(zona.values()), "grupos:", list(VG.values())[:12])
def piezas(nombre, zonas, empuje, grosor, suaviza=0, afila=False, voxel=0):
    bpy.ops.object.select_all(action='DESELECT'); bpy.context.view_layer.objects.active = h; h.select_set(True)
    bpy.ops.object.mode_set(mode='EDIT'); bm = bmesh.from_edit_mesh(h.data); bm.faces.ensure_lookup_table()
    for f in bm.faces: f.select = zona.get(f.index) in zonas
    bmesh.update_edit_mesh(h.data); bpy.ops.mesh.duplicate(); bpy.ops.mesh.separate(type='SELECTED'); bpy.ops.object.mode_set(mode='OBJECT')
    o = [x for x in bpy.context.selected_objects if x != h][0]; o.name = o.data.name = nombre
    borde = set()
    if afila:
        import collections as _c; cnt = _c.Counter(k for p in o.data.polygons for k in p.edge_keys)
        borde = {i for k, n in cnt.items() if n == 1 for i in k}
    for v in o.data.vertices: v.co += v.normal * (0 if v.index in borde else empuje)
    s = o.modifiers.new("grosor", 'SOLIDIFY'); s.thickness = grosor; s.offset = 1
    arm = o.modifiers.get("Armature") or o.modifiers.new("Armature", 'ARMATURE'); arm.object = rig
    # el armature debe ir antes del solidify
    while o.modifiers[0].name != arm.name: bpy.ops.object.modifier_move_up({"object": o}, modifier=arm.name) if False else o.modifiers.move(o.modifiers.find(arm.name), 0)
    if voxel:
        rm = o.modifiers.new("forma", 'REMESH'); rm.mode = 'VOXEL'; rm.voxel_size = voxel; rm.use_smooth_shade = True
    if suaviza:
        sm = o.modifiers.new("alisa", 'SMOOTH'); sm.factor = 1.0; sm.iterations = suaviza
    sub = o.modifiers.new("suave", 'SUBSURF'); sub.levels = sub.render_levels = 1
    return o
camisa = piezas("Camisa", {"camisa"}, 0.011, 0.004, 14)
bpy.context.view_layer.objects.active = camisa; bpy.ops.object.select_all(action='DESELECT'); camisa.select_set(True)
bpy.ops.object.mode_set(mode='EDIT'); bm = bmesh.from_edit_mesh(camisa.data)
bordes = [e for e in bm.edges if e.is_boundary and all((camisa.matrix_world @ v.co).z > 1.36 for v in e.verts)]
for _ in range(2):
    r = bmesh.ops.extrude_edge_only(bm, edges=bordes); nv = [x for x in r["geom"] if isinstance(x, bmesh.types.BMVert)]
    cen = sum((v.co for v in nv), Vector()) / max(1, len(nv))
    for v in nv:
        fuera = (v.co - Vector((cen.x, cen.y, v.co.z))).normalized(); v.co += fuera * 0.004 + Vector((0, 0, 0.011))
    bordes = [x for x in r["geom"] if isinstance(x, bmesh.types.BMEdge) and x.is_boundary]
bmesh.update_edit_mesh(camisa.data); bpy.ops.object.mode_set(mode='OBJECT')
pantalon = piezas("Pantalon", {"pantalon"}, 0.008, 0.003, 3)
zapatos = piezas("Zapatos", {"zapatos"}, 0.011, 0.003, 30)
# quitar del cuerpo lo que queda cubierto y los helpers
bpy.ops.object.select_all(action='DESELECT'); bpy.context.view_layer.objects.active = h; h.select_set(True)
bpy.ops.object.mode_set(mode='EDIT'); bm = bmesh.from_edit_mesh(h.data); bm.faces.ensure_lookup_table()
borrar = [f for f in bm.faces if zona.get(f.index) in ("helper", "camisa", "pantalon", "zapatos")]
bmesh.ops.delete(bm, geom=borrar, context='FACES'); bmesh.update_edit_mesh(h.data); bpy.ops.object.mode_set(mode='OBJECT')
h.modifiers.new("suave", 'SUBSURF').levels = 1; h.modifiers["suave"].render_levels = 2

# ---------- textura de piel pintada en UV (cejas y sombra de barba) ----------
N = 2048; piel = np.array(cfg.get("piel", [0.62, 0.42, 0.32]))
rng = np.random.default_rng(7)
base = np.ones((N, N, 3)) * piel
ruido = np.array(Image.fromarray((rng.random((64, 64)) * 255).astype(np.uint8)).resize((N, N), Image.BICUBIC)) / 255 - .5
base *= (1 + ruido[..., None] * 0.08)
labios = np.array(Image.open(os.path.join(os.path.dirname(imp("mpfb.services.humanservice", "__file__") or ""), "") if False else
                  "/root/.config/blender/5.3/extensions/user_default/mpfb/data/textures/mpfb_lips.jpg").convert("L").resize((N, N))) / 255
base = base * (1 - labios[..., None] * .35) + np.array([0.62, 0.30, 0.30]) * labios[..., None] * .35
img = Image.fromarray((np.clip(base, 0, 1) * 255).astype(np.uint8)); cap = Image.new("L", (N, N), 0); barba = Image.new("L", (N, N), 0)
rojo = Image.new("L", (N, N), 0); dr = ImageDraw.Draw(rojo)
dc, db = ImageDraw.Draw(cap), ImageDraw.Draw(barba); uv = me.uv_layers.active.data
for p in me.polygons:
    c = MW @ p.center; ax = abs(c.x); dz = c.z - EZ
    pts = [(uv[li].uv.x * N, (1 - uv[li].uv.y) * N) for li in p.loop_indices]
    if c.y < -0.105 and 0.010 < ax < 0.058:                      # cejas
        cz = 0.027 - 0.010 * ((ax - 0.030) / 0.028) ** 2; grosor = 0.0062 * (1 - 0.45 * max(0, (ax - 0.03) / 0.028))
        if abs(dz - cz) < grosor: dc.polygon(pts, fill=int(255 * min(1, 1.2 - abs(dz - cz) / grosor)))
    if es_pelo(c, 0.006): dc.polygon(pts, fill=200)
    if c.y < -0.1 and abs(ax - 0.035) < 0.03 and EZ - 0.045 < c.z < EZ - 0.01: dr.polygon(pts, fill=150)   # mejillas
    if c.y < -0.13 and ax < 0.02 and EZ - 0.055 < c.z < EZ - 0.005: dr.polygon(pts, fill=110)            # nariz
    if ax > 0.065 and -0.08 < c.y < 0.0 and abs(c.z - EZ) < 0.035: dr.polygon(pts, fill=170)              # orejas
    if c.y < -0.05 and EZ - 0.15 < c.z < EZ - 0.045:               # sombra de barba
        labio = ax < 0.027 and EZ - 0.092 < c.z < EZ - 0.062 and c.y < -0.125
        if not labio and not (c.y > -0.075 and c.z > EZ - 0.09): db.polygon(pts, fill=255)
cap = cap.filter(ImageFilter.GaussianBlur(4)); rojo = rojo.filter(ImageFilter.GaussianBlur(25)); barba = barba.filter(ImageFilter.GaussianBlur(12))
pel = np.array(cap)[..., None] / 255 * (0.55 + 0.45 * (rng.random((N, N, 1)) > .35)); bar = np.array(barba)[..., None] / 255 * cfg.get("barba", .35) * (0.6 + 0.4 * rng.random((N, N, 1)))
arr = np.array(img) / 255; ro = np.array(rojo)[..., None] / 255 * .22; arr = arr * (1 - ro) + np.array([0.66, 0.30, 0.26]) * ro; col_pelo = np.array(cfg.get("pelo", [0.03, 0.022, 0.018]))
arr = arr * (1 - pel * .9) + col_pelo * pel * .9; arr = arr * (1 - bar * .55) + np.array([0.16, 0.13, 0.12]) * bar * .55
ruta_tex = os.path.join(SAL, ID + "_piel.png"); Image.fromarray((np.clip(arr, 0, 1) * 255).astype(np.uint8)).save(ruta_tex)

# ---------- materiales ----------
def lin(c): return [x ** 2.2 for x in c]
def pbr(nombre, color, rugosidad, bump=0.0, escala=600, sss=0.0, tex=None, tela=False, brillo=0.0):
    m = bpy.data.materials.new(nombre); m.use_nodes = True; nt = m.node_tree; b = nt.nodes["Principled BSDF"]
    b.inputs["Roughness"].default_value = rugosidad
    if tex:
        t = nt.nodes.new("ShaderNodeTexImage"); t.image = bpy.data.images.load(tex); nt.links.new(t.outputs[0], b.inputs["Base Color"])
    else: b.inputs["Base Color"].default_value = (*lin(color), 1)
    if sss:
        b.inputs["Subsurface Weight"].default_value = sss; b.inputs["Subsurface Radius"].default_value = (1.0, 0.35, 0.2); b.inputs["Subsurface Scale"].default_value = 0.006
    if brillo: b.inputs["Coat Weight"].default_value = brillo
    if bump:
        n = nt.nodes.new("ShaderNodeTexNoise"); n.inputs["Scale"].default_value = escala; n.inputs["Detail"].default_value = 8
        if tela:
            w = nt.nodes.new("ShaderNodeTexWave"); w.inputs["Scale"].default_value = escala; w.wave_type = 'BANDS'
            mx = nt.nodes.new("ShaderNodeMath"); mx.operation = 'ADD'; nt.links.new(w.outputs["Fac"], mx.inputs[0]); nt.links.new(n.outputs["Fac"], mx.inputs[1]); src = mx.outputs[0]
        else: src = n.outputs["Fac"]
        bu = nt.nodes.new("ShaderNodeBump"); bu.inputs["Strength"].default_value = bump; bu.inputs["Distance"].default_value = 0.001
        nt.links.new(src, bu.inputs["Height"]); nt.links.new(bu.outputs[0], b.inputs["Normal"])
        r = nt.nodes.new("ShaderNodeMapRange"); r.inputs["To Min"].default_value = rugosidad - .08; r.inputs["To Max"].default_value = rugosidad + .08
        nt.links.new(n.outputs["Fac"], r.inputs["Value"]); nt.links.new(r.outputs[0], b.inputs["Roughness"])
    return m
def asigna(o, m):
    o.data.materials.clear(); o.data.materials.append(m)
mp = pbr("piel", piel, 0.5, bump=0.1, escala=1400, sss=0.2, tex=ruta_tex); mp.node_tree.nodes["Principled BSDF"].inputs["Specular IOR Level"].default_value = 0.32; asigna(h, mp)
for m in {m for g in globos for m in g.data.materials}:
    for n in m.node_tree.nodes:
        if n.type == 'GROUP' and "IrisMajorColor" in n.inputs:
            n.inputs["IrisMajorColor"].default_value = (*lin(cfg.get("iris", [0.36, 0.22, 0.11])), 1); n.inputs["IrisMinorColor"].default_value = (*lin([0.16, 0.09, 0.05]), 1)
mc = pbr("camisa", cfg.get("camisa", [0.55, 0.62, 0.72]), 0.88, bump=0.35, escala=400, tela=True); asigna(camisa, mc)
for n in mc.node_tree.nodes:
    if n.type == 'TEX_WAVE': n.bands_direction = 'X'; n.inputs["Scale"].default_value = 260; n.inputs["Distortion"].default_value = 1.5
asigna(pantalon, pbr("pantalon", cfg.get("pantalon", [0.10, 0.10, 0.12]), 0.78, bump=0.2, escala=700, tela=True))
asigna(zapatos, pbr("zapatos", cfg.get("zapatos", [0.14, 0.07, 0.04]), 0.35, bump=0.05, escala=300, brillo=0.25))
# ---------- pelo y cejas con hebras (partículas de pelo; Cycles las renderiza como curvas) ----------
gp = h.vertex_groups.new(name="pelo_dens"); gc = h.vertex_groups.new(name="cejas_dens")
for v in me.vertices:
    c = MW @ v.co
    if es_pelo(c, -0.002): gp.add([v.index], 1.0, 'REPLACE')
    ax = abs(c.x); cz = 0.027 - 0.010 * ((ax - 0.030) / 0.028) ** 2
    if c.y < -0.105 and 0.010 < ax < 0.058 and abs(c.z - EZ - cz) < 0.0065: gc.add([v.index], 1.0, 'REPLACE')
mh_ = pbr("hebras", cfg.get("pelo", [0.09, 0.07, 0.06]), 0.5)
nt = mh_.node_tree; b = nt.nodes["Principled BSDF"]; hb = nt.nodes.new("ShaderNodeBsdfHairPrincipled")
hb.parametrization = 'MELANIN'; hb.inputs["Melanin"].default_value = cfg.get("melanina", 0.97); hb.inputs["Melanin Redness"].default_value = 0.25; hb.inputs["Roughness"].default_value = 0.35
nt.links.new(hb.outputs[0], nt.nodes["Material Output"].inputs["Surface"]); h.data.materials.append(mh_); idx = len(h.data.materials)
def hebras(nombre, grupo, n, largo, hijos, rizo=0.0, radio=0.00004):
    bpy.context.view_layer.objects.active = h; h.modifiers.new(nombre, 'PARTICLE_SYSTEM'); ps = h.particle_systems[-1]; st = ps.settings
    st.type = 'HAIR'; st.count = n; st.emit_from = 'FACE'; st.use_advanced_hair = True
    st.tangent_factor = 0.0; st.hair_length = largo; st.material = idx; st.display_step = 3; st.render_step = 4
    st.child_type = 'INTERPOLATED' if hijos else 'NONE'; st.rendered_child_count = hijos; st.child_length = 1.0; st.roughness_1 = 0.0015; st.roughness_endpoint = 0.001; st.clump_factor = 0.15
    st.kink = 'CURL' if rizo else 'NO'; st.kink_amplitude = rizo; st.root_radius = radio; st.tip_radius = radio * 0.2; st.radius_scale = 1.0
    ps.vertex_group_density = grupo; ps.seed = 3
hebras("pelo_hebras", "pelo_dens", 9000, cfg.get("largo_pelo", 0.018), 20, rizo=0.0012)
# los sistemas de partículas deben evaluarse después del armature
mods = h.modifiers
for n in ("pelo_hebras",): mods.move(mods.find(n), len(mods) - 1)
for o in (h, camisa, pantalon, zapatos): o.parent = rig
bpy.ops.file.pack_all(); bpy.ops.wm.save_as_mainfile(filepath=os.path.join(SAL, ID + ".blend"), compress=True)
print("listo:", ID, {k: sum(1 for z in zona.values() if z == k) for k in ("camisa", "pantalon", "zapatos", "pelo")})
