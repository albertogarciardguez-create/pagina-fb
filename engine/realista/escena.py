#!/usr/bin/env python3
"""Toma cinematográfica realista en Blender/Cycles (nivel N3/N4 del estándar: agentes/ESTANDAR-REALISMO-3D.md).

  python3 engine/realista/escena.py engine/realista/tomas/<id>.json --cuadros 1,60,120 --res 50   # fotos de revisión
  python3 engine/realista/escena.py engine/realista/tomas/<id>.json --parte K/N                   # render de una parte (GitHub)

Toma = set (control1981), personaje (engine/elenco3d/<id>.blend), duración, fps, cámara (dolly), actuación:
mira [{t, a: papel|lejos|camara}], parpadeos automáticos, respiración, microgestos; IK en brazos hacia el escritorio.
"""
import sys, os, json, math, random
import bpy
from mathutils import Vector, Euler
from PIL import Image, ImageDraw, ImageFont

RAIZ = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
T = json.load(open(sys.argv[1], encoding="utf-8")); ID = T["id"]; A = sys.argv[2:]
arg = lambda k, d=None: A[A.index(k) + 1] if k in A else d
SAL = os.path.join(RAIZ, "salida", ID); os.makedirs(SAL, exist_ok=True)
FPS = T.get("fps", 24); NF = int(T["duracion"] * FPS)

bpy.ops.wm.open_mainfile(filepath=os.path.join(RAIZ, "engine", "elenco3d", T["personaje"] + ".blend"))
sc = bpy.context.scene; sc.render.fps = FPS; sc.frame_start = 1; sc.frame_end = NF
rig = bpy.data.objects[[o.name for o in bpy.data.objects if o.type == 'ARMATURE'][0]]
def lin(c): return [x ** 2.2 for x in c]
def mat(n, c, r=.5, metal=0.0, emis=None, tex=None, bump=0.0, esc=80):
    m = bpy.data.materials.new(n); m.use_nodes = True; nt = m.node_tree; b = nt.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value = (*lin(c), 1); b.inputs["Roughness"].default_value = r; b.inputs["Metallic"].default_value = metal
    if tex:
        t = nt.nodes.new("ShaderNodeTexImage"); t.image = bpy.data.images.load(tex); nt.links.new(t.outputs[0], b.inputs["Base Color"])
    if emis:
        b.inputs["Emission Color"].default_value = (*lin(emis[0]), 1); b.inputs["Emission Strength"].default_value = emis[1]
    if bump:
        n = nt.nodes.new("ShaderNodeTexNoise"); n.inputs["Scale"].default_value = esc; n.inputs["Detail"].default_value = 10
        bu = nt.nodes.new("ShaderNodeBump"); bu.inputs["Strength"].default_value = bump; nt.links.new(n.outputs["Fac"], bu.inputs["Height"]); nt.links.new(bu.outputs[0], b.inputs["Normal"])
        mr = nt.nodes.new("ShaderNodeMapRange"); mr.inputs["To Min"].default_value = r - .12; mr.inputs["To Max"].default_value = r + .12; nt.links.new(n.outputs["Fac"], mr.inputs["Value"]); nt.links.new(mr.outputs[0], b.inputs["Roughness"])
    return m
def caja(nombre, loc, dim, m, rot=(0, 0, 0), bisel=0.004):
    bpy.ops.mesh.primitive_cube_add(location=loc, rotation=rot); o = bpy.context.object; o.name = nombre; o.scale = [d / 2 for d in dim]
    bpy.ops.object.transform_apply(scale=True)
    if bisel: b = o.modifiers.new("b", 'BEVEL'); b.width = bisel; b.segments = 3
    o.data.materials.append(m); return o
def madera(n, c):  # vetas de madera procedurales
    m = mat(n, c, .45); nt = m.node_tree; b = nt.nodes["Principled BSDF"]
    w = nt.nodes.new("ShaderNodeTexWave"); w.inputs["Scale"].default_value = 3; w.inputs["Distortion"].default_value = 9; w.inputs["Detail"].default_value = 6; w.bands_direction = 'X'
    cr = nt.nodes.new("ShaderNodeValToRGB"); cr.color_ramp.elements[0].color = (*lin([x * .62 for x in c]), 1); cr.color_ramp.elements[1].color = (*lin(c), 1)
    nt.links.new(w.outputs["Fac"], cr.inputs[0]); nt.links.new(cr.outputs[0], b.inputs["Base Color"])
    bu = nt.nodes.new("ShaderNodeBump"); bu.inputs["Strength"].default_value = .15; nt.links.new(w.outputs["Fac"], bu.inputs["Height"]); nt.links.new(bu.outputs[0], b.inputs["Normal"]); return m

# ---------------- set: control de misión, 1981 ----------------
Y0 = T.get("y_escritorio", -0.26)   # borde frontal del escritorio (el personaje mira hacia −Y)
m_esc = madera("escritorio", [0.42, 0.27, 0.15]); m_metal = mat("metal", [0.55, 0.55, 0.56], .32, 1.0, bump=.05, esc=400)
m_muro = mat("muro", [0.2, 0.22, 0.21], .85, bump=.2, esc=30); m_piso = mat("piso", [0.22, 0.2, 0.18], .6, bump=.15, esc=60)
caja("cubierta", (0, Y0 - 0.38, 0.75), (1.6, 0.76, 0.04), m_esc)
for sx in (-0.74, 0.74): caja("pata", (sx, Y0 - 0.38, 0.37), (0.06, 0.7, 0.74), m_metal)
caja("piso", (0, 0, -0.01), (12, 12, 0.02), m_piso, bisel=0); caja("muro", (0, 2.2, 1.6), (12, 0.1, 3.2), m_muro, bisel=0)
caja("muro2", (-2.6, 0, 1.6), (0.1, 8, 3.2), m_muro, bisel=0)
# impreso de 1981: papel pautado con perforaciones y líneas de caracteres
W, H = 1400, 1800; im = Image.new("RGB", (W, H), (244, 240, 226)); d = ImageDraw.Draw(im)
for k in range(0, H, 120): d.rectangle([90, k, W - 90, k + 60], fill=(214, 232, 212))
for k in range(30, H, 60):
    for x in (40, W - 40): d.ellipse([x - 14, k - 14, x + 14, k + 14], fill=(200, 196, 184))
try: f = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf", 30)
except Exception: f = ImageFont.load_default()
rnd = random.Random(4); lineas = T.get("impreso", [])
for i, y in enumerate(range(80, H - 60, 44)):
    tx = lineas[i] if i < len(lineas) else "".join(rnd.choice("0123456789ABCDEF  ") for _ in range(38))
    d.text((130, y), tx, fill=(48, 48, 60), font=f)
d.ellipse([120, 720, 820, 860], outline=(190, 40, 40), width=8)
ruta = os.path.join(SAL, "impreso.png"); im.save(ruta)
m_pap = mat("papel", [1, 1, 1], .8, tex=ruta, bump=.05, esc=300)
bpy.ops.mesh.primitive_plane_add(size=1, location=(0.02, Y0 - 0.22, 0.772), rotation=(0, 0, math.radians(-8))); pap = bpy.context.object
pap.scale = (0.32, 0.42, 1); pap.data.materials.append(m_pap)
sub = pap.modifiers.new("s", 'SUBSURF'); sub.subdivision_type = 'SIMPLE'; sub.levels = sub.render_levels = 4
dsp = pap.modifiers.new("curva", 'SIMPLE_DEFORM'); dsp.deform_method = 'BEND'; dsp.angle = math.radians(12); dsp.deform_axis = 'X'
for k in range(5): caja(f"pila{k}", (0.42, Y0 - 0.2, 0.776 + k * 0.008), (0.34, 0.42, 0.007), m_pap, rot=(0, 0, math.radians(4 + k * 2)), bisel=0.001)
# lámpara de escritorio (metal) con foco cálido
caja("base_lamp", (-0.62, Y0 - 0.5, 0.78), (0.16, 0.16, 0.02), m_metal)
bpy.ops.mesh.primitive_cylinder_add(radius=0.01, depth=0.42, location=(-0.62, Y0 - 0.5, 0.99)); bpy.context.object.data.materials.append(m_metal)
bpy.ops.mesh.primitive_cone_add(radius1=0.08, radius2=0.025, depth=0.12, location=(-0.5, Y0 - 0.38, 1.16), rotation=(math.radians(-40), math.radians(35), 0))
bpy.context.object.data.materials.append(mat("pantalla", [0.15, 0.32, 0.24], .35, .6))
# monitor CRT al fondo con fósforo verde
caja("crt", (1.05, Y0 - 0.45, 1.0), (0.42, 0.38, 0.4), mat("crt_caja", [0.45, 0.42, 0.37], .6, bump=.05))
caja("crt_pantalla", (1.05, Y0 - 0.66, 1.01), (0.34, 0.01, 0.28), mat("fosforo", [0.02, 0.05, 0.03], .15, emis=([0.35, 1.0, 0.55], 2.5)), bisel=0.02)
for k in range(4): caja(f"rack{k}", (-1.4 + k * 0.62, 1.7, 1.1), (0.58, 0.5, 2.2), mat(f"rack{k}", [0.26, 0.28, 0.27], .45, .4, bump=.05))
for k in range(18):
    c = [(1, .25, .15), (.3, 1, .4), (1, .8, .2)][k % 3]
    caja(f"led{k}", (-1.55 + (k % 9) * 0.3, 1.44, 1.2 + (k // 9) * 0.5), (0.02, 0.01, 0.02), mat(f"led{k}", c, .3, emis=(c, 6)), bisel=0)

# ---------------- luz de cine: clave cálida de la lámpara, relleno frío, contraluz, niebla volumétrica ----------------
def luz(tipo, loc, rot, energia, color, tam=0.3, cono=None):
    d = bpy.data.lights.new("l", tipo); d.energy = energia; d.color = color
    if tipo == 'AREA': d.size = tam
    if tipo == 'SPOT': d.spot_size = math.radians(cono or 60); d.spot_blend = .6; d.shadow_soft_size = tam
    o = bpy.data.objects.new("l", d); sc.collection.objects.link(o); o.location = loc; o.rotation_euler = [math.radians(x) for x in rot]; return o
luz('SPOT', (-0.48, Y0 - 0.36, 1.13), (-42, -38, 0), 70, (1.0, 0.72, 0.45), 0.05, 80)
luz('AREA', (0.02, Y0 - 0.3, 0.9), (180, 0, 0), 8, (1.0, 0.78, 0.55), 0.5)        # rebote cálido del papel hacia la cara
luz('AREA', (0.9, Y0 - 1.3, 1.6), (70, 0, 35), 9, (1.0, 0.8, 0.6), 0.6)          # clave suave
luz('AREA', (1.4, Y0 - 1.6, 1.7), (65, 0, 40), 45, (0.55, 0.7, 1.0), 1.4)
luz('AREA', (-0.6, 1.1, 2.1), (-50, 0, 180), 70, (0.8, 0.85, 1.0), 0.8)
luz('SPOT', (1.2, 1.9, 2.9), (-35, 18, 160), 400, (0.75, 0.85, 1.0), 0.2, 35)
w = bpy.data.worlds.new("w"); sc.world = w; w.use_nodes = True; w.node_tree.nodes["Background"].inputs[0].default_value = (0.005, 0.006, 0.008, 1)
bpy.ops.mesh.primitive_cube_add(location=(0, 0, 1.5)); vol = bpy.context.object; vol.scale = (3, 3, 1.5); vol.name = "niebla"
mv = bpy.data.materials.new("niebla"); mv.use_nodes = True; nt = mv.node_tree; nt.nodes.remove(nt.nodes["Principled BSDF"])
vp = nt.nodes.new("ShaderNodeVolumePrincipled"); vp.inputs["Density"].default_value = T.get("niebla", 0.035); nt.links.new(vp.outputs[0], nt.nodes["Material Output"].inputs["Volume"]); vol.data.materials.append(mv)
vol.visible_shadow = False
# polvo en el aire (partículas)
bpy.ops.mesh.primitive_uv_sphere_add(radius=0.0012, segments=6, ring_count=4, location=(0, -5, -5)); mota = bpy.context.object
mota.data.materials.append(mat("polvo", [1, .9, .8], .5, emis=([1, .85, .7], 1.5)))
bpy.ops.mesh.primitive_cube_add(location=(-0.2, Y0 - 0.7, 1.2)); em = bpy.context.object; em.scale = (0.7, 0.5, 0.4); em.hide_render = True
em.modifiers.new("p", 'PARTICLE_SYSTEM'); st = em.particle_systems[0].settings; st.count = 500; st.frame_start = st.frame_end = 1; st.lifetime = 100000
st.emit_from = 'VOLUME'; st.physics_type = 'NEWTON'; st.brownian_factor = 0.02; st.effector_weights.gravity = 0.0; st.render_type = 'OBJECT'; st.instance_object = mota; st.particle_size = 1; st.normal_factor = 0
sc.frame_current = 1

# ---------------- actuación: IK de brazos, miradas, parpadeo, respiración ----------------
def emp(n, loc):
    e = bpy.data.objects.new(n, None); sc.collection.objects.link(e); e.location = loc; return e
pb = rig.pose.bones
manos = {"L": emp("mano_L", (0.19, Y0 - 0.1, 0.80)), "R": emp("mano_R", (-0.21, Y0 - 0.08, 0.80))}
polos = {"L": emp("polo_L", (0.55, 0.5, 1.1)), "R": emp("polo_R", (-0.55, 0.5, 1.1))}
for s in ("L", "R"):
    c = pb["lowerarm02." + s].constraints.new('IK'); c.target = manos[s]; c.pole_target = polos[s]; c.chain_count = 4; c.pole_angle = math.radians(-90 if s == "L" else -90)
mira = emp("mira", (0.05, Y0 - 0.22, 0.78))
for n, inf in (("neck02", .25), ("neck03", .3), ("head", .55)):
    c = pb[n].constraints.new('DAMPED_TRACK'); c.target = mira; c.track_axis = 'TRACK_Z'; c.influence = inf
for s in ("L", "R"):
    c = pb["eye." + s].constraints.new('DAMPED_TRACK'); c.target = mira; c.track_axis = 'TRACK_Y'
# inclinación del torso hacia el escritorio
for n, a in (("spine04", 9), ("spine03", 12), ("spine02", 9)): pb[n].rotation_mode = 'XYZ'; pb[n].rotation_euler = (math.radians(a), 0, 0)
DEST = {"papel": (0.05, Y0 - 0.22, 0.78), "lejos": (-0.9, Y0 - 2.5, 1.55), "camara": None}
cam_d = bpy.data.cameras.new("cam"); cam = bpy.data.objects.new("cam", cam_d); sc.collection.objects.link(cam); sc.camera = cam
C = T["camara"]; cam_d.lens = C.get("lente", 50); cam_d.dof.use_dof = True; cam_d.dof.aperture_fstop = C.get("f", 2.0); cam_d.sensor_width = 36
ojo = emp("foco", (0, 0, 0)); cam_d.dof.focus_object = ojo
ojoL = rig.matrix_world @ rig.data.bones["eye.L"].head_local
def ease(x): x = min(max(x, 0), 1); return x * x * (3 - 2 * x)
rng = random.Random(11)
for f in range(1, NF + 1):
    t = (f - 1) / FPS; u = ease(t / T["duracion"])
    # cámara: dolly in con leve cámara en mano
    p0, p1 = Vector(C["de"]), Vector(C["a"]); cam.location = p0.lerp(p1, u) + Vector((math.sin(t * 1.3) * .004, 0, math.sin(t * 1.7 + 1) * .003))
    obj = Vector(C["mira"]); cam.rotation_euler = (obj - cam.location).to_track_quat('-Z', 'Y').to_euler(); cam.keyframe_insert("location", frame=f); cam.keyframe_insert("rotation_euler", frame=f)
    ojo.location = Vector(ojoL) + Vector((0, -0.02, 0)); ojo.keyframe_insert("location", frame=f)
    # mirada por tramos con transición suave y micro-sacádicos
    tr = T["mira"]; k = max(i for i, m in enumerate(tr) if m["t"] <= t); a = tr[k]; b = tr[min(k + 1, len(tr) - 1)]
    def dest(m): return Vector(DEST[m["a"]] or (cam.location + (obj - cam.location) * 0.0)) + Vector(m.get("off", (0, 0, 0)))
    dur = b["t"] - a["t"] if b is not a else 1; w_ = ease((t - (b["t"] - 0.45)) / 0.45) if b is not a and t > b["t"] - 0.45 else 0
    base = dest(a).lerp(dest(b), w_); sac = Vector((rng.uniform(-1, 1), 0, rng.uniform(-1, 1))) * 0.006 if f % 9 == 0 else Vector()
    mira.location = base + Vector((math.sin(t * 0.7) * 0.01, 0, math.sin(t * 0.9) * 0.006)) + sac; mira.keyframe_insert("location", frame=f)
    # respiración y cambio de peso
    r_ = math.sin(t * 2 * math.pi / 4.2)
    pb["spine02"].rotation_euler = (math.radians(9 + 0.8 * r_), 0, math.radians(0.6 * math.sin(t * 0.5))); pb["spine02"].keyframe_insert("rotation_euler", frame=f)
    for s, m in manos.items():
        m.location.z = 0.79 + 0.002 * r_; m.keyframe_insert("location", frame=f)
# parpadeos: párpados (orbicularis03 = superior) cada 2.5–4.5 s
# (el eje y el ángulo se calibraron con cuadros de revisión)
BL = T.get("parpadeo", {"hueso": "orbicularis03", "eje": 0, "ang": 28})
t = 0.8
for s in ("L", "R"): pb[f'{BL["hueso"]}.{s}'].rotation_mode = 'XYZ'
while t < T["duracion"]:
    for s in ("L", "R"):
        bone = pb[f'{BL["hueso"]}.{s}']
        for dt, v in ((0, 0), (0.06, 1), (0.13, 1), (0.22, 0)):
            e = [0, 0, 0]; e[BL["eje"]] = math.radians(BL["ang"] * v); bone.rotation_euler = e; bone.keyframe_insert("rotation_euler", frame=1 + int((t + dt) * FPS))
    t += rng.uniform(2.5, 4.5)
# microexpresión: leve alza de cejas y media sonrisa al levantar la vista
for ev in T.get("gestos", []):
    for hueso, eje, ang in ev["huesos"]:
        for s in ("L", "R"):
            bone = pb[f"{hueso}.{s}"]; bone.rotation_mode = 'XYZ'
            for dt, v in ((-0.3, 0), (0.25, 1), (ev.get("dura", 1.5), 1), (ev.get("dura", 1.5) + 0.6, 0)):
                e = [0, 0, 0]; e[eje] = math.radians(ang * v); bone.rotation_euler = e; bone.keyframe_insert("rotation_euler", frame=max(1, 1 + int((ev["t"] + dt) * FPS)))

# ---------------- render: Cycles con iluminación global, DOF, motion blur y grading ----------------
sc.render.engine = 'CYCLES'; sc.cycles.device = 'CPU'; sc.cycles.samples = int(arg("--muestras", T.get("muestras", 24))); sc.cycles.use_denoising = True
sc.cycles.volume_step_rate = 4; sc.cycles.max_bounces = 6; sc.render.use_motion_blur = True; sc.render.motion_blur_shutter = 0.5
sc.view_settings.view_transform = 'AgX'; sc.view_settings.look = 'AgX - Medium High Contrast'; sc.view_settings.exposure = T.get("exposicion", 0.3)
sc.render.resolution_x, sc.render.resolution_y = T.get("res", [1920, 1080]); sc.render.resolution_percentage = int(arg("--res", 100))
sc.render.film_transparent = False; sc.render.image_settings.file_format = 'PNG'
if "--cuadros" in A:
    for f in [int(x) for x in arg("--cuadros").split(",")]:
        sc.frame_set(f); sc.render.filepath = os.path.join(SAL, f"rev_{f:04d}.png"); bpy.ops.render.render(write_still=True)
else:
    k, n = [int(x) for x in arg("--parte", "1/1").split("/")]; tramo = math.ceil(NF / n)
    sc.frame_start, sc.frame_end = 1 + (k - 1) * tramo, min(NF, k * tramo); sc.render.filepath = os.path.join(SAL, "cuadros", "c_")
    bpy.ops.render.render(animation=True)
print("listo", ID)
