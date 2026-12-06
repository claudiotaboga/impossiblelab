"""The Impossible Lab TIL-26 - could you catch your phone before it hits the floor? (EXPLORE X3-a, lane A, E24 self-test).
Usage: python3 scene.py [start end [step]] | [f1,f2,...] | [f]  [--force]   (no args = all frames)
"""
import bpy, addon_utils, math, random, sys, os, json, time
from mathutils import Vector
from config import FPS, FRAMES as N, DUR

random.seed(26)
bpy.ops.wm.read_factory_settings(use_empty=True)
addon_utils.enable("cycles", default_set=True)
S = bpy.context.scene
S.render.engine = "CYCLES"; S.cycles.device = "CPU"
S.cycles.samples = 8; S.cycles.use_denoising = True
S.cycles.max_bounces = 6; S.cycles.glossy_bounces = 2; S.cycles.diffuse_bounces = 1
S.cycles.transmission_bounces = 2; S.cycles.transparent_max_bounces = 8
S.render.resolution_x, S.render.resolution_y = 486, 864
S.render.fps = FPS; S.frame_start, S.frame_end = 0, N - 1
S.render.image_settings.file_format = "PNG"
S.view_settings.view_transform = "AgX"; S.view_settings.look = "AgX - Punchy"

from timeline import LINES, CARD_START
L = {l["i"]: l for l in LINES}
V = Vector

def mat(name, base=(0.5, 0.5, 0.5), rough=0.5, metal=0.0, emit=None, estr=0.0):
    m = bpy.data.materials.new(name); m.use_nodes = True
    b = m.node_tree.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value = (*base, 1)
    b.inputs["Roughness"].default_value = rough
    b.inputs["Metallic"].default_value = metal
    if emit:
        b.inputs["Emission Color"].default_value = (*emit, 1)
        b.inputs["Emission Strength"].default_value = estr
    return m
def liquid(name, tint, gloss_col, mixf=0.22):
    m = bpy.data.materials.new(name); m.use_nodes = True; nt = m.node_tree
    for n in list(nt.nodes):
        if n.type != "OUTPUT_MATERIAL": nt.nodes.remove(n)
    out = next(n for n in nt.nodes if n.type == "OUTPUT_MATERIAL")
    tr = nt.nodes.new("ShaderNodeBsdfTransparent"); tr.inputs[0].default_value = (*tint, 1)
    gl = nt.nodes.new("ShaderNodeBsdfPrincipled"); gl.inputs["Base Color"].default_value = (*gloss_col, 1)
    gl.inputs["Roughness"].default_value = 0.08
    fr = nt.nodes.new("ShaderNodeLayerWeight"); fr.inputs["Blend"].default_value = 0.35
    mx = nt.nodes.new("ShaderNodeMixShader")
    mth = nt.nodes.new("ShaderNodeMath"); mth.operation = "ADD"; mth.inputs[1].default_value = mixf
    nt.links.new(fr.outputs["Facing"], mth.inputs[0])
    clamp = nt.nodes.new("ShaderNodeClamp"); nt.links.new(mth.outputs[0], clamp.inputs[0])
    nt.links.new(clamp.outputs[0], mx.inputs[0])
    nt.links.new(tr.outputs[0], mx.inputs[1]); nt.links.new(gl.outputs[0], mx.inputs[2])
    nt.links.new(mx.outputs[0], out.inputs[0])
    return m
def tiles(name, c_tile, c_grout, scale):
    m = bpy.data.materials.new(name); m.use_nodes = True; nt = m.node_tree
    b = nt.nodes["Principled BSDF"]; b.inputs["Roughness"].default_value = 0.25
    br = nt.nodes.new("ShaderNodeTexBrick"); br.offset = 0.0
    br.inputs["Color1"].default_value = (*c_tile, 1); br.inputs["Color2"].default_value = (*[c * 0.93 for c in c_tile], 1)
    br.inputs["Mortar"].default_value = (*c_grout, 1); br.inputs["Scale"].default_value = scale
    br.inputs["Mortar Size"].default_value = 0.02; br.inputs["Brick Width"].default_value = 0.5; br.inputs["Row Height"].default_value = 0.5
    tc = nt.nodes.new("ShaderNodeTexCoord"); nt.links.new(tc.outputs["Object"], br.inputs["Vector"])
    nt.links.new(br.outputs["Color"], b.inputs["Base Color"])
    return m
def noise_mat(name, c1, c2, scale, rough=0.9):
    m = bpy.data.materials.new(name); m.use_nodes = True; nt = m.node_tree
    b = nt.nodes["Principled BSDF"]; b.inputs["Roughness"].default_value = rough
    nz = nt.nodes.new("ShaderNodeTexNoise"); nz.inputs["Scale"].default_value = scale; nz.inputs["Detail"].default_value = 5
    rp = nt.nodes.new("ShaderNodeValToRGB")
    rp.color_ramp.elements[0].color = (*c1, 1); rp.color_ramp.elements[1].color = (*c2, 1)
    nt.links.new(nz.outputs["Fac"], rp.inputs[0]); nt.links.new(rp.outputs[0], b.inputs["Base Color"])
    return m

def link(o, m=None, parent=None):
    if m: o.data.materials.append(m)
    if parent: o.parent = parent
    return o
def box(loc, size, m, name="box", parent=None):
    bpy.ops.mesh.primitive_cube_add(size=1, location=loc); o = bpy.context.object
    o.scale = size; o.name = name; bpy.ops.object.transform_apply(scale=True); return link(o, m, parent)
def cyl_between(a, b, r, m, parent=None, name="limb", caps=True, verts=16):
    a, b = V(a), V(b); d = b - a
    bpy.ops.mesh.primitive_cylinder_add(vertices=verts, radius=r, depth=d.length, location=(a + b) / 2)
    o = bpy.context.object; o.name = name
    o.rotation_mode = "QUATERNION"; o.rotation_quaternion = d.to_track_quat("Z", "Y")
    bpy.ops.object.shade_smooth(); link(o, m, parent)
    if caps:
        for p in (a, b):
            bpy.ops.mesh.primitive_uv_sphere_add(segments=12, ring_count=6, radius=r, location=p)
            e = bpy.context.object; bpy.ops.object.shade_smooth(); link(e, m, parent)
    return o
def empty(name, loc=(0, 0, 0), parent=None):
    e = bpy.data.objects.new(name, None); e.location = loc; S.collection.objects.link(e)
    if parent: e.parent = parent
    return e
def text(body, loc, rot, size, m, align="CENTER", parent=None):
    bpy.ops.object.text_add(location=loc, rotation=rot); t = bpy.context.object
    t.data.body = body; t.data.size = size; t.data.extrude = 0.005; t.data.align_x = align; t.data.align_y = "CENTER"
    return link(t, m, parent)
def sphere(loc, r, m, name="sph", parent=None, seg=24):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=seg, ring_count=seg // 2, radius=r, location=loc)
    o = bpy.context.object; o.name = name; bpy.ops.object.shade_smooth(); return link(o, m, parent)
def smooth(x): x = max(0.0, min(1.0, x)); return x * x * (3 - 2 * x)
def vis(o, on, f, base=(1, 1, 1)):
    o.scale = base if on else (0.0001,) * 3; o.keyframe_insert("scale", frame=f)
def noshadow(o):
    o.visible_shadow = False
    return o
TR = (math.radians(90), 0, 0)

def wave_mat(name, cols, scale, rough=0.7, distort=4.0, estr=0.0):
    """Banded planet: wave texture along z -> colour ramp."""
    m = bpy.data.materials.new(name); m.use_nodes = True; nt = m.node_tree
    b = nt.nodes["Principled BSDF"]; b.inputs["Roughness"].default_value = rough
    wv = nt.nodes.new("ShaderNodeTexWave"); wv.wave_type = "BANDS"; wv.bands_direction = "Z"
    wv.inputs["Scale"].default_value = scale; wv.inputs["Distortion"].default_value = distort
    wv.inputs["Detail"].default_value = 3
    rp = nt.nodes.new("ShaderNodeValToRGB"); el = rp.color_ramp.elements
    el[0].position = 0.0; el[0].color = (*cols[0], 1); el[1].position = 1.0; el[1].color = (*cols[-1], 1)
    for i, c in enumerate(cols[1:-1], 1):
        e = el.new(i / (len(cols) - 1)); e.color = (*c, 1)
    tc = nt.nodes.new("ShaderNodeTexCoord"); nt.links.new(tc.outputs["Object"], wv.inputs["Vector"])
    nt.links.new(wv.outputs["Color"], rp.inputs[0]); nt.links.new(rp.outputs[0], b.inputs["Base Color"])
    if estr:
        nt.links.new(rp.outputs[0], b.inputs["Emission Color"]); b.inputs["Emission Strength"].default_value = estr
    return m


import bmesh
FNT = bpy.data.fonts.load("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf")
def bsdf(m): return m.node_tree.nodes["Principled BSDF"]
def label(body, loc, size, m, align="CENTER", rot=TR):
    o = text(body, loc, rot, size, m, align); o.data.font = FNT; noshadow(o); o.visible_glossy = False; return o
def cyl(loc, r, d, m, name="cyl", rot=(0, 0, 0), verts=32, parent=None):
    bpy.ops.mesh.primitive_cylinder_add(vertices=verts, radius=r, depth=d, location=loc, rotation=rot)
    o = bpy.context.object; o.name = name; bpy.ops.object.shade_smooth(); return link(o, m, parent)
def open_cyl(loc, r, d, m, name, thick=0.006, verts=40):
    o = cyl(loc, r, d, m, name, verts=verts)
    bpy.ops.object.mode_set(mode="EDIT"); bm = bmesh.from_edit_mesh(o.data)
    bmesh.ops.delete(bm, geom=[fc for fc in bm.faces if fc.normal.z > 0.9], context="FACES"); bmesh.update_edit_mesh(o.data)
    bpy.ops.object.mode_set(mode="OBJECT")
    if thick > 0.0045:
        sol = o.modifiers.new("shell", "SOLIDIFY"); sol.thickness = thick


# ================= TIL-30: if sound travelled at walking speed (CORE V5, lane E, E22 POV hand constant) =================
# Hook (t = 0): POV in a kitchen, YOUR hand waves at a friend 5 m away; an amber "HELLO" leaves you and crawls across the
# floor at 1.4 m/s (floor rings = the wavefront), a camera-locked timer counts. L2: raised 3/4 view from behind you:
# the word is barely 2 m out. L3: it reaches the friend at 3.6 s, she waves back, timer freezes. L4: street set: a car
# honks, drives past a pedestrian (you) and is gone while "HONK" is still crawling 3 m away. L5/L6: back in the kitchen,
# you walk toward the friend while saying "HI": the word rides in front of your face and arrives with you. Loop: POV hook.
SOUND = 1.4
M_WALL = mat("wall", (0.62, 0.58, 0.50), 0.9)
M_FLOOR = noise_mat("floor", (0.42, 0.30, 0.19), (0.56, 0.42, 0.28), 3.0, 0.5)
M_CAB = mat("cab", (0.16, 0.30, 0.30), 0.6)
M_TOP = mat("top", (0.85, 0.83, 0.78), 0.35)
M_FRIDGE = mat("fridge", (0.80, 0.82, 0.84), 0.3, 0.3)
M_SKIN = mat("skin", (0.42, 0.26, 0.17), 0.55)
M_SKIN2 = mat("skin2", (0.62, 0.42, 0.30), 0.55)
M_SLEEVE = mat("sleeve", (0.08, 0.16, 0.32), 0.8)
M_SLEEVE2 = mat("sleeve2", (0.55, 0.12, 0.12), 0.8)
M_PANTS = mat("pants", (0.10, 0.10, 0.12), 0.8)
M_RING = mat("ring", (1.0, 0.55, 0.08), 0.4, 0, (1.0, 0.55, 0.08), 6.0)
M_AMB = mat("lbla", (1.0, 0.55, 0.08), 0.4, 0, (1.0, 0.5, 0.06), 4.0)
M_WHITE = mat("lblw", (1, 1, 1), 0.4, 0, (1, 1, 1), 3.0)
M_PLATE = mat("lplate", (0.02, 0.02, 0.03), 0.6)
M_TAPE = mat("tape", (1, 1, 1), 0.5, 0, (1, 1, 1), 1.2)
M_ROAD = noise_mat("road", (0.07, 0.07, 0.08), (0.12, 0.12, 0.13), 6.0, 0.8)
M_WALK = mat("walk", (0.45, 0.44, 0.42), 0.8)
M_GRASS = noise_mat("grass", (0.10, 0.25, 0.06), (0.18, 0.36, 0.10), 3.0, 0.9)
M_CAR = mat("car", (0.85, 0.12, 0.08), 0.3, 0.4)
M_GLASS = mat("glass", (0.05, 0.08, 0.12), 0.1)
M_TYRE = mat("tyre", (0.02, 0.02, 0.02), 0.8)
M_LINE = mat("rline", (0.9, 0.9, 0.85), 0.6)
M_TABLE = mat("table", (0.45, 0.30, 0.18), 0.5)

world = bpy.data.worlds.new("w"); S.world = world; world.use_nodes = True
WBG = world.node_tree.nodes["Background"]; WBG.inputs[0].default_value = (0.55, 0.65, 0.80, 1); WBG.inputs[1].default_value = 0.6
S.view_settings.exposure = -0.3

t2, t3, t4, t5, t6 = (L[i]["start"] for i in range(2, 7))
tc = CARD_START
T_LOOP = 14.0
T_HELLO = 0.55                      # the word leaves you
D = 5.0                             # you -> friend
T_ARR = T_HELLO + D / SOUND         # 4.12 s
def clamp01(x): return max(0.0, min(1.0, x))

# ---------- kitchen (you at y = 0, friend at y = 5) ----------
bpy.ops.mesh.primitive_plane_add(size=1, location=(0, 2.5, 0)); g = bpy.context.object; g.scale = (6, 12, 1); link(g, M_FLOOR)
box((0, 7.0, 1.5), (6, 0.1, 3), M_WALL, "wallB")
box((-2.3, 2.5, 1.5), (0.1, 12, 3), M_WALL, "wallL")
box((2.3, 2.5, 1.5), (0.1, 12, 3), M_WALL, "wallR")
for k in range(6):
    box((-1.95, 0.6 + k * 0.95, 0.45), (0.6, 0.9, 0.9), M_CAB, "cab")
box((-1.93, 3.0, 0.915), (0.66, 5.8, 0.04), M_TOP, "worktop")
box((-1.95, 6.4, 0.95), (0.7, 0.7, 1.9), M_FRIDGE, "fridge")
for k in range(4):
    box((-2.2, 0.8 + k * 1.3, 1.85), (0.15, 1.15, 0.6), M_CAB, "wallcab")
box((1.7, 3.0, 0.38), (0.8, 1.6, 0.04), M_TABLE, "tabletop"); box((1.7, 3.0, 0.18), (0.08, 0.08, 0.36), M_TABLE, "tleg")
# 5 m tape on the floor
TAPE = [box((0.35, D / 2, 0.003), (0.03, D, 0.004), M_TAPE, "tape")]
for k in range(6):
    TAPE.append(box((0.35, k * 1.0, 0.003), (0.16, 0.03, 0.004), M_TAPE, "tapetick"))
L_5M = label("5 m", (0.55, 2.5, 0.02), 0.22, M_WHITE, "LEFT", rot=(0, 0, math.radians(90)))

# ---------- people ----------
def person(name, mskin, mshirt, face=1):
    root = empty(name)
    torso = cyl((0, 0, 1.10), 0.17, 0.62, mshirt, name + "torso", parent=root); torso.scale = (1.0, 0.65, 1.0)
    sphere((0, 0, 1.56), 0.115, mskin, name + "head", root)
    sphere((0, 0, 1.41), 0.05, mskin, name + "neck", root)
    legs, arms = [], []
    for sx in (-0.08, 0.08):
        hp_ = empty(name + "hip", (sx, 0, 0.80), root)
        cyl_between((0, 0, 0), (0, 0, -0.78), 0.065, M_PANTS, hp_, name + "leg", verts=10)
        legs.append(hp_)
    for sx in (-0.21, 0.21):
        sh = empty(name + "sh", (sx, 0, 1.36), root)
        cyl_between((0, 0, 0), (0, 0, -0.55), 0.05, mshirt, sh, name + "arm", verts=10)
        sphere((0, 0, -0.60), 0.055, mskin, name + "hand", sh)
        arms.append(sh)
    return root, legs, arms
FR, FR_LEGS, FR_ARMS = person("friend", M_SKIN2, M_SLEEVE2)
FR.location = (0, D, 0); FR.rotation_euler = (0, 0, math.pi)
ME, ME_LEGS, ME_ARMS = person("me", M_SKIN, M_SLEEVE)

# ---------- POV hand (E22) ----------
def make_hand(name, mskin, msleeve):
    root = empty(name)
    palm = sphere((-0.045, 0, 0), 1.0, mskin, name + "palm", root, 18); palm.scale = (0.050, 0.022, 0.042)
    for k, dz in enumerate((0.030, 0.010, -0.010, -0.028)):
        ln = 0.075 if k in (1, 2) else 0.062
        cyl_between((-0.088, 0, dz), (-0.088 - ln, 0, dz * 1.3), 0.0085, mskin, root, name + "finger", verts=10)
    cyl_between((-0.04, -0.01, -0.035), (-0.075, -0.012, -0.075), 0.0095, mskin, root, name + "thumb", verts=10)
    cyl_between((0.0, 0, 0), (0.42, 0.0, 0.0), 0.036, msleeve, root, name + "arm", verts=16)
    return root
HAND = make_hand("hand", M_SKIN, M_SLEEVE)

# ---------- sound: floor rings + the word ----------
def torus(name, r_minor, m):
    bpy.ops.mesh.primitive_torus_add(major_radius=1.0, minor_radius=r_minor, major_segments=96, minor_segments=8)
    o = bpy.context.object; o.name = name; link(o, m); noshadow(o); return o
RINGS = [torus("ring", 0.012, M_RING) for _ in range(3)]
HELLO = label("HELLO", (0, 0, 0), 0.30, M_AMB)
HI = label("HI", (0, 0, 0), 0.26, M_AMB)
L_ARR = label("3.6 s", (0, 0, 0), 0.30, M_AMB)
L_SAME = label("1.4 m/s", (0, 0, 0), 0.20, M_WHITE)
L_WALK = label("1.4 m/s", (0, 0, 0), 0.20, M_WHITE)

# ---------- street set (x offset 40) ----------
X0 = 40.0
bpy.ops.mesh.primitive_plane_add(size=1, location=(X0, 0, 0.0)); o = bpy.context.object; o.scale = (40, 7, 1); link(o, M_ROAD)
bpy.ops.mesh.primitive_plane_add(size=1, location=(X0, 5.0, 0.06)); o = bpy.context.object; o.scale = (40, 3, 1); link(o, M_WALK)
bpy.ops.mesh.primitive_plane_add(size=1, location=(X0, 12.0, 0.02)); o = bpy.context.object; o.scale = (40, 11, 1); link(o, M_GRASS)
bpy.ops.mesh.primitive_plane_add(size=1, location=(X0, -5.0, 0.06)); o = bpy.context.object; o.scale = (40, 3, 1); link(o, M_WALK)
bpy.ops.mesh.primitive_plane_add(size=1, location=(X0, -14.0, 0.02)); o = bpy.context.object; o.scale = (40, 15, 1); link(o, M_GRASS)
for k in range(-6, 7):
    box((X0 + k * 3.0, 0.0, 0.005), (1.5, 0.12, 0.01), M_LINE, "dash")
for k in range(-4, 5):
    box((X0 + k * 4.0 + 1, 9.5, 1.0), (2.6, 2.0, 2.0), M_CAB if k % 2 else M_WALL, "house")
CAR = empty("car")
box((0, 0, 0.55), (4.2, 1.8, 0.7), M_CAR, "carbody", CAR)
box((-0.2, 0, 1.15), (2.2, 1.6, 0.6), M_GLASS, "carcab", CAR)
for sx in (-1.35, 1.35):
    for sy in (-0.9, 0.9):
        cyl((sx, sy, 0.34), 0.34, 0.25, M_TYRE, "tyre", rot=(math.pi / 2, 0, 0), parent=CAR)
CAR.rotation_euler = (0, 0, 0)
PED, PED_LEGS, PED_ARMS = person("ped", M_SKIN, M_SLEEVE)
PED.location = (X0, -4.4, 0.06); PED.rotation_euler = (0, 0, 0)
HONK = label("HONK", (0, 0, 0), 0.9, M_AMB)
SRINGS = [torus("sring", 0.06, M_RING) for _ in range(3)]
V_CAR = 13.9                        # 50 km/h
X_HONK = -6.0; T_HONK = t4 + 0.15
def car_x(t): return X_HONK + V_CAR * (t - T_HONK)

# ---------- lights ----------
def area(name, e, size, col, loc, rot):
    o = bpy.data.objects.new(name, bpy.data.lights.new(name, "AREA")); o.data.energy = e; o.data.size = size
    o.data.color = col; o.location = loc; o.rotation_euler = rot; S.collection.objects.link(o); return o
area("k1", 260, 2.0, (1.0, 0.92, 0.80), (0.0, 1.0, 2.9), (0, 0, 0))
area("k2", 260, 2.0, (1.0, 0.92, 0.80), (0.0, 4.0, 2.9), (0, 0, 0))
area("kf", 90, 2.5, (0.8, 0.88, 1.0), (1.5, -1.5, 2.0), (math.radians(60), 0, math.radians(30)))
sun = bpy.data.objects.new("sun", bpy.data.lights.new("sun", "SUN")); sun.data.energy = 3.5; sun.data.angle = 0.1
sun.rotation_euler = (math.radians(40), math.radians(15), math.radians(30)); S.collection.objects.link(sun)

# ---------- animation ----------
def walk(legs, arms, ph, amp=1.0):
    s_ = math.sin(ph) * 0.45 * amp
    for k, o in enumerate(legs): o.rotation_euler = (s_ if k else -s_, 0, 0)
    for k, o in enumerate(arms): o.rotation_euler = (-s_ * 0.8 if k else s_ * 0.8, 0, 0)
def key_rot(objs, f):
    for o in objs: o.keyframe_insert("rotation_euler", frame=f)
TW = t6 + 0.10                      # twist: you start walking + say HI
Y_W0 = 1.4                          # where you start the walk
TIMES = {}
for f in range(0, N + 1):
    t = f / FPS
    kitchen = not (t4 - 0.05 <= t < t5 - 0.05)
    twist = t5 - 0.05 <= t < T_LOOP
    # you (third person, visible in non-POV kitchen shots) and the POV hand
    pov = t < t2 - 0.05 or t >= T_LOOP
    if twist:
        y_me = Y_W0 + SOUND * clamp01((t - TW) / ((D - 0.55 - Y_W0) / SOUND)) * ((D - 0.55 - Y_W0) / SOUND) if t >= TW else Y_W0
        moving = TW <= t < TW + (D - 0.55 - Y_W0) / SOUND
    else:
        y_me = 0.0; moving = False
    ME.location = (0, y_me, 0); ME.keyframe_insert("location", frame=f)
    walk(ME_LEGS, ME_ARMS, (t - TW) * 2 * math.pi * 0.9 if moving else 0.0)
    if not twist and t < t4:   # waving right arm in L1-L3
        ME_ARMS[1].rotation_euler = (0, math.radians(-150 + 15 * math.sin(t * 9)), 0)
    key_rot(ME_LEGS + ME_ARMS, f)
    vis(ME, kitchen and not pov, f)
    # POV hand: raised, waving, palm toward the friend
    HAND.location = V((0.20, 0.62, 1.40)); HAND.keyframe_insert("location", frame=f)
    HAND.rotation_euler = (math.radians(-35), math.radians(90 + 14 * math.sin(t * 8.5)), math.radians(-12)); HAND.keyframe_insert("rotation_euler", frame=f)
    vis(HAND, pov, f)
    # the HELLO wavefront (L1-L3); after arrival it fades on the friend
    r = SOUND * (t - T_HELLO)
    hello_on = kitchen and not twist and T_HELLO <= t < min(T_ARR + 0.9, t4 - 0.05) and t < T_LOOP
    for k, o in enumerate(RINGS):
        rk = r - 0.18 * k
        o.location = (0, 0, 0.012); o.keyframe_insert("location", frame=f)
        vis(o, hello_on and 0.05 < rk < D + 0.2, f, base=(max(rk, 0.01), max(rk, 0.01), 1))
    yh = min(r, D - 0.35)
    HELLO.location = V((0, yh, (1.45 if pov else 0.75) + 0.08 * clamp01((t - T_ARR) / 0.3))); HELLO.keyframe_insert("location", frame=f)
    vis(HELLO, hello_on, f, base=(0.5,) * 3 if pov else (1, 1, 1))
    L_SAME.location = V((0, yh, 0.35)); L_SAME.keyframe_insert("location", frame=f)
    vis(L_SAME, hello_on and t < T_ARR and not pov, f)
    vis(L_ARR, False, f)
    L_ARR.location = V((0, D - 0.2, 2.12)); L_ARR.keyframe_insert("location", frame=f)
    TIMES[f] = None if not (kitchen and not twist and t < t4) else max(0.0, min(t - T_HELLO, D / SOUND))
    # friend waves back on arrival (and when you arrive in the twist)
    wave_f = (T_ARR <= t < t4) or (twist and t >= TW + (D - 0.55 - Y_W0) / SOUND)
    FR_ARMS[0].rotation_euler = (0, math.radians(150 - 15 * math.sin(t * 9)) if wave_f else 0, 0)
    key_rot(FR_ARMS, f)
    vis(FR, kitchen, f)
    # twist: HI rides in front of your face at your speed
    hi_on = twist and t >= TW
    HI.location = V((0, y_me + 0.45, 1.80)); HI.keyframe_insert("location", frame=f); vis(HI, hi_on, f)
    L_WALK.location = V((0, y_me + 0.45, 1.25)); L_WALK.keyframe_insert("location", frame=f); vis(L_WALK, hi_on and moving, f)
    for o in TAPE + [L_5M]: vis(o, kitchen, f)
    # street (L4)
    street = not kitchen
    CAR.location = V((X0 + car_x(t), -1.6, 0.0)); CAR.keyframe_insert("location", frame=f); vis(CAR, street, f)
    vis(PED, street, f)
    PED_ARMS[0].rotation_euler = (0, 0, 0); key_rot(PED_ARMS, f)
    rs = SOUND * (t - T_HONK)
    for k, o in enumerate(SRINGS):
        rk = rs - 0.35 * k
        o.location = (X0 + X_HONK, -1.6, 0.07); o.keyframe_insert("location", frame=f)
        vis(o, street and rk > 0.05, f, base=(max(rk, 0.01), max(rk, 0.01), 1))
    HONK.location = V((X0 + X_HONK + max(rs, 0.0) + 0.9, -1.6, 1.6)); HONK.keyframe_insert("location", frame=f)
    vis(HONK, street and t >= T_HONK, f)

HUD = empty("hud")
TIMER = text("0.0 s", (-0.28, 0.30, 0), (0, 0, 0), 0.13, M_AMB, "CENTER", HUD); TIMER.data.font = FNT; noshadow(TIMER)
TIMER_PL = box((-0.28, 0.315, -0.003), (0.40, 0.22, 0.002), M_PLATE, "timerbg", HUD); noshadow(TIMER_PL)
TIMER_LB = text("SINCE YOU SAID IT", (-0.28, 0.385, 0), (0, 0, 0), 0.036, M_WHITE, "CENTER", HUD); TIMER_LB.data.font = FNT; noshadow(TIMER_LB)
def upd(scene, depsgraph=None):
    v = TIMES.get(scene.frame_current)
    TIMER.data.body = "0.0 s" if v is None else f"{v:.1f} s"
bpy.app.handlers.frame_change_pre.append(upd)

# ---------- camera ----------
cam = bpy.data.objects.new("cam", bpy.data.cameras.new("cam")); S.collection.objects.link(cam); S.camera = cam
cam.data.sensor_fit = "VERTICAL"; cam.data.sensor_height = 24; cam.data.clip_end = 200; cam.data.clip_start = 0.02
tgt = empty("tgt"); c = cam.constraints.new("TRACK_TO"); c.target = tgt
c.track_axis = "TRACK_NEGATIVE_Z"; c.up_axis = "UP_Y"
def fixed(pa, ta, pb=None, tb=None):
    pb = pb or pa; tb = tb or ta
    return (V(pa), V(ta), V(pb), V(tb))
HOOK = fixed((0.0, -0.05, 1.62), (0.0, 5.0, 0.95), (0.0, 0.05, 1.62), (0.0, 5.0, 0.95))
HIGH = fixed((1.7, -1.6, 5.4), (0.0, 2.9, 0.0), (1.6, -1.4, 5.3), (0.0, 3.0, 0.0))
SEG = [
    (0.0, t2 - 0.05, HOOK, 20, 20),
    (t2 - 0.05, t3 - 0.05, HIGH, 15, 15),
    (t3 - 0.05, t4 - 0.05, fixed((1.4, 1.0, 2.6), (0.0, 4.6, 1.2), (1.3, 1.4, 2.5), (0.0, 4.6, 1.2)), 22, 22),
    (t4 - 0.05, t5 - 0.05, fixed((X0 - 2.8, -16.0, 6.5), (X0 - 2.8, 0.5, -1.2), (X0 - 2.6, -15.2, 6.3), (X0 - 2.6, 0.5, -1.2)), 24, 24),
    (t5 - 0.05, T_LOOP, fixed((1.7, -1.2, 5.2), (0.0, 3.2, 0.0), (1.6, -0.8, 5.1), (0.0, 3.4, 0.0)), 16, 16),
    (T_LOOP, DUR + 0.01, HOOK, 20, 20),
]
for f in range(0, N + 1):
    t = f / FPS
    seg = next((s for s in SEG if s[0] <= t < s[1]), SEG[-1])
    u = smooth((t - seg[0]) / (seg[1] - seg[0]))
    pa, ta, pb, tb = seg[2]; p = pa.lerp(pb, u); q = ta.lerp(tb, u)
    cam.location = p; cam.keyframe_insert("location", frame=f)
    tgt.location = q; tgt.keyframe_insert("location", frame=f)
    cam.data.lens = seg[3] + (seg[4] - seg[3]) * u; cam.data.keyframe_insert("lens", frame=f)
    vis(HUD, (t < t4 - 0.05) and TIMES.get(f) is not None and t < T_LOOP, f, base=(0.5 * 12 / cam.data.lens,) * 3)
HUD.parent = cam; HUD.location = (0, 0, -0.5)
for o, nch in ((HELLO, 5), (HI, 2), (L_ARR, 5), (L_SAME, 7), (L_WALK, 7), (HONK, 4)):
    o.rotation_euler = (0, 0, 0); cc = o.constraints.new("TRACK_TO"); cc.target = cam
    cc.track_axis = "TRACK_Z"; cc.up_axis = "UP_Y"
    sz = o.data.size; w = nch * sz * 0.72 + sz * 0.5
    bpy.ops.mesh.primitive_plane_add(size=1); pl = bpy.context.object; pl.name = o.name + "_bg"
    pl.data.materials.append(M_PLATE); noshadow(pl); pl.visible_glossy = False
    for v in pl.data.vertices: v.co.x = v.co.x * w; v.co.y = v.co.y * sz * 1.35; v.co.z = -0.002
    pl.parent = o
json.dump({"t_loop": T_LOOP, "t_card": tc, "cuts": [s[0] for s in SEG[1:]], "hello": T_HELLO, "arrive": T_ARR,
           "honk": T_HONK, "car_pass": T_HONK + (-X_HONK) / V_CAR, "walk": TW, "walk_end": TW + (D - 0.55 - Y_W0) / SOUND},
          open("/home/claude/reel/beats.json", "w"), indent=1)

for nm in os.environ.get("HIDE", "").split(","):
    for o in bpy.data.objects:
        if nm and o.name.startswith(nm): o.hide_render = True
args = [a for a in (sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else sys.argv[1:]) if a != "--force"]
if args and ("," in args[0] or len(args) == 1): frames = [int(x) for x in args[0].split(",") if x]
else:
    f_a, f_b = (int(args[0]), int(args[1])) if len(args) >= 2 else (0, N - 1)
    step = int(args[2]) if len(args) >= 3 else 1
    frames = range(f_a, f_b + 1, step)
for f in frames:
    out = f"/home/claude/reel/frames/{f:04d}.png"
    if os.path.exists(out) and "--force" not in sys.argv: continue
    S.frame_set(f); S.render.filepath = out
    t0 = time.time(); bpy.ops.render.render(write_still=True)
    print(f"frame {f} {time.time() - t0:.1f}s", flush=True)
