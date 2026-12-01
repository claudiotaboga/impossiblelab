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




# ================= TIL-26: could you catch your phone? (EXPLORE X3-a, lane A, E24 ruler self-test) =================
# Hook (t = 0): raised POV over YOUR hand at waist height; the phone slips at 0.15 s and hits the floor 0.45 s later
# (real time), screen cracks; a wall timer reads 0.45 s. L2: wide side view with a 1 m height scale, slow-motion replay
# (timer 0.00 -> 0.45 s). L3: replay again, freezes at 0.25 s when your brain finally reacts (amber burst on the hand).
# L4: a yellow 30 cm ruler slides in beside the frozen phone: it has already fallen a ruler's length. L5: resume, your
# hand lunges but the phone lands first. L6: the ruler-drop test: a friend's hand lets a ruler go, your fingers pinch
# it at the 20 cm mark (0.20 s). After the card: back to the hook framing, phone in hand (loop).
M_WALL = mat("wall", (0.55, 0.52, 0.47), 0.9)
M_FLOOR = noise_mat("floor", (0.20, 0.12, 0.06), (0.32, 0.20, 0.10), 4.0, 0.45)
M_SKIN = mat("skin", (0.42, 0.26, 0.17), 0.55)
M_SKIN2 = mat("skin2", (0.62, 0.42, 0.30), 0.55)
M_SLEEVE = mat("sleeve", (0.08, 0.16, 0.32), 0.8)
M_SLEEVE2 = mat("sleeve2", (0.45, 0.10, 0.10), 0.8)
M_PHONE = mat("phone", (0.02, 0.02, 0.025), 0.3)
M_CASE = mat("case", (1.0, 0.35, 0.05), 0.45)
M_SCREEN = mat("screen", (0.05, 0.25, 0.55), 0.15, 0, (0.15, 0.45, 1.0), 1.2)
M_CRACK = mat("crack", (1, 1, 1), 0.2, 0, (1, 1, 1), 2.5)
M_POST = mat("post", (0.04, 0.04, 0.05), 0.5)
M_TICK = mat("tick", (1, 1, 1), 0.4, 0, (1, 1, 1), 1.5)
M_RULER = mat("ruler", (1.0, 0.78, 0.05), 0.4, 0, (1.0, 0.7, 0.05), 0.25)
M_RTICK = mat("rtick", (0.02, 0.02, 0.02), 0.6)
M_WHITE = mat("lblw", (1, 1, 1), 0.4, 0, (1, 1, 1), 3.0)
M_AMB = mat("lbla", (1.0, 0.55, 0.08), 0.4, 0, (1.0, 0.5, 0.06), 3.0)
M_RED = mat("redl", (0.9, 0.04, 0.02), 0.4, 0, (1.0, 0.06, 0.03), 3.0)
M_BURST = mat("burst", (1.0, 0.6, 0.1), 0.4, 0, (1.0, 0.55, 0.08), 4.0)
M_TABLE = mat("table", (0.85, 0.85, 0.82), 0.5)
M_PLATE = mat("lplate", (0.02, 0.02, 0.03), 0.6)

world = bpy.data.worlds.new("w"); S.world = world; world.use_nodes = True
WBG = world.node_tree.nodes["Background"]; WBG.inputs[0].default_value = (0.35, 0.36, 0.40, 1); WBG.inputs[1].default_value = 0.5
S.view_settings.exposure = -0.4

# ---------- timing ----------
t2, t3, t4, t5, t6 = (L[i]["start"] for i in range(2, 7))
tc = CARD_START
T_LOOP = tc + 0.25
G = 9.81
Z_HOLD = 1.0                       # phone centre in your hand (waist height ~1 m)
S_LAND = math.sqrt(2 * (Z_HOLD - 0.006) / G)   # ~0.450 s
S_REACT = 0.25
B0 = t2 + 0.15; B1 = t3 - 0.40      # slow replay (L2) maps s 0 -> S_LAND + 0.1
C0 = t3 + 0.10; C1 = t3 + 1.55      # replay to the reaction freeze (L3)
E0 = t5 + 0.02; E1 = t6 - 0.25      # resume (L5): s S_REACT -> S_LAND + 0.08
def sim(t):
    """simulated seconds since the slip (None = phone still in hand); also returns 'frozen' flag"""
    if t < t2 - 0.05: return t - 0.15, False
    if t < t3 - 0.05: return (t - B0) / (B1 - B0) * (S_LAND + 0.08), False
    if t < t4 - 0.05:
        if t < C1: return (t - C0) / (C1 - C0) * S_REACT, False
        return S_REACT, True
    if t < t5 - 0.05: return S_REACT, True
    if t < t6 - 0.05:
        if t < E0: return S_REACT, True
        return S_REACT + (t - E0) / (E1 - E0) * (S_LAND + 0.10 - S_REACT), False
    if t < T_LOOP: return None, False   # ruler test set
    return -1.0, False                   # loop: phone back in hand
def clamp01(x): return max(0.0, min(1.0, x))

def phone_pose(s):
    if s is None or s <= 0: return V((0.0, 0.0, Z_HOLD)), (math.radians(-8), 0, math.radians(4)), 0.0
    if s < S_LAND:
        z = Z_HOLD - 0.5 * G * s * s
        u = s / S_LAND
        return V((0.0, 0.0, z)), (math.radians(-8 - 70 * u), math.radians(25 * u), math.radians(4 + 30 * u)), 0.0
    # landed: small bounce, settles flat, screen up
    d = s - S_LAND
    zb = 0.006 + max(0.0, 0.05 * math.sin(math.pi * min(d / 0.18, 1.0))) * (1 if d < 0.18 else 0)
    return V((0.02 * clamp01(d / 0.2), 0.0, zb)), (math.radians(-90), 0, math.radians(34)), 1.0
def hand_drop(s):
    """your hand: open after the slip, starts to lunge only after the reaction time"""
    if s is None or s <= S_REACT: return 0.0
    return min(0.55, 11.0 * (s - S_REACT) ** 2 + 0.6 * (s - S_REACT))

# ---------- room ----------
bpy.ops.mesh.primitive_plane_add(size=1, location=(0, 0, 0)); g = bpy.context.object; g.scale = (30, 30, 1); link(g, M_FLOOR)
box((0, 0.9, 1.5), (12, 0.05, 3), M_WALL, "wall")
box((-1.6, 0.55, 0.45), (1.2, 0.6, 0.9), M_TABLE, "cabinet")
box((-1.6, 0.55, 0.915), (1.24, 0.64, 0.03), M_POST, "worktop")

# ---------- phone ----------
PH = empty("phone")
body = box((0, 0, 0), (0.075, 0.010, 0.155), M_CASE, "phbody", PH)
PH.scale = (1.15, 1.15, 1.15)
bv = body.modifiers.new("bev", "BEVEL"); bv.width = 0.008; bv.segments = 3
scr = box((0, -0.0055, 0.0), (0.066, 0.002, 0.143), M_SCREEN, "screen", PH); noshadow(scr)
CRACKS = []
random.seed(7)
c0 = V((0.012, -0.0068, 0.03))
for k in range(9):
    a = k * 2 * math.pi / 9 + random.uniform(-0.25, 0.25); p = c0.copy()
    for j in range(3):
        a2 = a + random.uniform(-0.4, 0.4); q = p + V((math.cos(a2), 0, math.sin(a2))) * random.uniform(0.015, 0.03)
        q.x = min(max(q.x, -0.032), 0.032); q.z = min(max(q.z, -0.07), 0.07)
        o = cyl_between(p, q, 0.0007, M_CRACK, PH, "crack", caps=False, verts=5); noshadow(o); CRACKS.append(o); p = q

# ---------- a hand (built along -x from the wrist at the origin) ----------
def make_hand(name, mskin, msleeve, mirror=1):
    root = empty(name)
    palm = sphere((-0.045 * mirror, 0, 0), 1.0, mskin, name + "palm", root, 18); palm.scale = (0.050, 0.022, 0.042)
    fingers = []
    for k, dz in enumerate((0.028, 0.010, -0.008, -0.025)):
        piv = empty(name + f"fp{k}", (-0.088 * mirror, 0, dz), root)
        ln = 0.075 if k in (1, 2) else 0.065
        cyl_between((0, 0, 0), (-ln * mirror, 0, 0), 0.0085, mskin, piv, name + "finger", caps=True, verts=10)
        fingers.append(piv)
    tp = empty(name + "tp", (-0.05 * mirror, -0.018, -0.03), root)
    cyl_between((0, 0, 0), (-0.05 * mirror, -0.01, -0.012), 0.0095, mskin, tp, name + "thumb", caps=True, verts=10)
    cyl_between((0.0, 0, 0), (0.42 * mirror, 0.05, 0.10), 0.034, msleeve, root, name + "arm", caps=True, verts=16)
    return root, fingers, tp
def pose_hand(fingers, tp, grip, f, mirror=1):
    for piv in fingers:
        piv.rotation_euler = (0, math.radians(-85 * grip) * mirror, 0); piv.keyframe_insert("rotation_euler", frame=f)
    tp.rotation_euler = (0, math.radians(40 * grip) * mirror, 0); tp.keyframe_insert("rotation_euler", frame=f)

YOU, YF, YT = make_hand("you", M_SKIN, M_SLEEVE)
HAND0 = V((0.135, -0.005, Z_HOLD + 0.01))

# ---------- height scale + timer (main set) ----------
SC_X = -0.30
POST = box((SC_X, 0.10, 0.5), (0.025, 0.02, 1.0), M_POST, "post")
SCALE_OBJS = [POST]
for k in range(11):
    w_ = 0.07 if k % 5 == 0 else 0.04
    o = box((SC_X + 0.0125 + w_ / 2, 0.095, k * 0.1), (w_, 0.012, 0.008), M_TICK, "tick"); noshadow(o); SCALE_OBJS.append(o)
for z, s_ in ((1.0, "1 m"), (0.5, "50 cm"), (0.0, "0")):
    o = label(s_, (SC_X - 0.045, 0.09, z + 0.0), 0.055, M_WHITE, "RIGHT"); SCALE_OBJS.append(o)
HUD = empty("hud")   # camera-locked timer; parented to the camera below, scaled by the lens each frame
TIMER = text("0.00 s", (0.33, 0.10, 0), (0, 0, 0), 0.10, M_AMB, "CENTER", HUD); TIMER.data.font = FNT; noshadow(TIMER)
TIMER_PL = box((0.33, 0.112, -0.003), (0.36, 0.175, 0.002), M_PLATE, "timerbg", HUD); noshadow(TIMER_PL)
TIMER_LB = text("SINCE IT SLIPPED", (0.33, 0.168, 0), (0, 0, 0), 0.034, M_WHITE, "CENTER", HUD); TIMER_LB.data.font = FNT; noshadow(TIMER_LB)
REACT = label("REACT!", (-0.11, -0.02, 0.87), 0.06, M_AMB)
BURST = []
for k in range(10):
    a = k * 2 * math.pi / 10
    o = cyl_between((0, 0, 0), (math.cos(a) * 0.05, 0, math.sin(a) * 0.05), 0.004, M_BURST, None, "burst", caps=False, verts=6)
    noshadow(o); BURST.append((o, a))
# yellow 30 cm ruler beside the frozen phone (L4)
RUL = empty("rul")
rb = box((0, 0, -0.15), (0.032, 0.004, 0.30), M_RULER, "rulbody", RUL)
for k in range(31):
    w_ = 0.014 if k % 10 == 0 else (0.009 if k % 5 == 0 else 0.005)
    o = box((-0.016 + w_ / 2, -0.0025, -k * 0.01), (w_, 0.0015, 0.0012), M_RTICK, "rtick", RUL); noshadow(o)
L_30 = label("30 cm", (0, 0, 0), 0.06, M_AMB, "LEFT")
L_LAND = label("0.45 s", (0, 0, 0), 0.06, M_RED)

# ---------- ruler-drop test set (L6), at x = 3 ----------
RX = 3.0
box((RX, 0.6, 0.45), (1.4, 0.5, 0.9), M_TABLE, "rtable")
R2 = empty("r2")
r2b = box((0, 0, -0.15), (0.034, 0.004, 0.30), M_RULER, "r2body", R2)
for k in range(31):
    w_ = 0.016 if k % 10 == 0 else (0.010 if k % 5 == 0 else 0.006)
    o = box((-0.017 + w_ / 2, -0.0026, -0.30 + k * 0.01), (w_, 0.0015, 0.0012), M_RTICK, "r2tick", R2); noshadow(o)
for k in (0, 10, 20, 30):
    o = label(str(k), (0.004, -0.004, -0.30 + k * 0.01), 0.011, mat("r2n", (0.02, 0.02, 0.02), 0.6), "LEFT", TR); o.parent = R2
FRIEND, FF, FT = make_hand("friend", M_SKIN2, M_SLEEVE2, mirror=-1)
ME, MF, MT = make_hand("me", M_SKIN, M_SLEEVE)
R_TOP = 1.27; R_FING = 0.95
FRIEND_POS = V((RX - 0.105, -0.005, R_TOP - 0.005))
ME_POS = V((RX + 0.125, -0.005, R_FING + 0.008))
L_20 = label("20 cm = 0.20 s", (RX + 0.07, -0.03, 0.80), 0.032, M_AMB, "LEFT")
TR_DROP = t6 + 0.45; TR_SLOW = 2.0
def ruler_drop(t):
    if t < TR_DROP: return 0.0, 0.0
    s = (t - TR_DROP) / TR_SLOW
    s_catch = math.sqrt(2 * 0.20 / G)        # 0.202 s
    if s < s_catch: return 0.5 * G * s * s, clamp01((s - s_catch + 0.06) / 0.06)
    return 0.20, 1.0

# ---------- lights ----------
key = bpy.data.objects.new("key", bpy.data.lights.new("key", "AREA")); key.data.energy = 220; key.data.size = 2.0
key.data.color = (1.0, 0.93, 0.85); key.location = (0.8, -1.6, 2.4); key.rotation_euler = (math.radians(40), 0, math.radians(25)); S.collection.objects.link(key)
fill = bpy.data.objects.new("fill", bpy.data.lights.new("fill", "AREA")); fill.data.energy = 90; fill.data.size = 2.5
fill.data.color = (0.8, 0.88, 1.0); fill.location = (-1.0, -1.8, 1.2); fill.rotation_euler = (math.radians(70), 0, math.radians(-30)); S.collection.objects.link(fill)
key2 = bpy.data.objects.new("key2", bpy.data.lights.new("key2", "AREA")); key2.data.energy = 120; key2.data.size = 1.5
key2.data.color = (1.0, 0.93, 0.85); key2.location = (RX + 0.6, -1.4, 1.9); key2.rotation_euler = (math.radians(45), 0, math.radians(20)); S.collection.objects.link(key2)

TIMES = {}
for f in range(0, N + 1):
    t = f / FPS
    s, frozen = sim(t)
    main = s is not None
    p, r, landed = phone_pose(s)
    PH.location = p; PH.rotation_euler = r; PH.keyframe_insert("location", frame=f); PH.keyframe_insert("rotation_euler", frame=f)
    vis(PH, main, f)
    for o in CRACKS: vis(o, main and s >= S_LAND, f)
    # your hand: holds, opens at the slip, lunges after the reaction time
    dz = hand_drop(s if main else None)
    YOU.location = HAND0 + V((-0.05 * clamp01(dz / 0.3), 0, -dz)); YOU.keyframe_insert("location", frame=f)
    if not main or s <= 0: grip = 0.55
    elif s < 0.06: grip = 0.55 * (1 - s / 0.06)
    elif s < S_REACT: grip = 0.0
    else: grip = 0.9 * clamp01((s - S_REACT) / 0.12)
    pose_hand(YF, YT, grip, f)
    vis(YOU, main, f)
    TIMES[f] = None if not main else max(0.0, min(s, S_LAND))
    show_scale = main and (t2 - 0.05 <= t < t6 - 0.05)
    for o in SCALE_OBJS: vis(o, show_scale, f)
    tm_on = main and t < t6 - 0.05 and not (t >= T_LOOP)
    hh = 0.5 * 12 / (27 if (t < t2 - 0.05 or t >= T_LOOP) else 21)
    vis(HUD, tm_on, f, base=(hh,) * 3)
    # reaction burst (L3 freeze)
    bon = main and frozen and (t3 - 0.05 <= t < t4 - 0.05)
    hp_ = YOU.location + V((-0.07, -0.03, 0.0))
    k_ = clamp01((t - C1) / 0.35)
    for o, a in BURST:
        o.location = hp_ + V((math.cos(a), 0, math.sin(a))) * (0.07 + 0.05 * k_); o.keyframe_insert("location", frame=f); vis(o, bon, f)
    vis(REACT, bon, f)
    # 30 cm ruler beside the frozen phone (L4) + landing label (L5)
    ron = main and (t4 - 0.05 <= t < t5 - 0.05)
    slide = smooth((t - t4) / 0.45)
    RUL.location = V((-0.11 - 0.6 * (1 - slide), -0.03, Z_HOLD)); RUL.keyframe_insert("location", frame=f); vis(RUL, ron, f)
    L_30.location = V((-0.62 - 0.6 * (1 - slide), -0.04, Z_HOLD - 0.15)); L_30.keyframe_insert("location", frame=f); vis(L_30, ron, f)
    L_LAND.location = V((0.05, -0.05, 0.15)); L_LAND.keyframe_insert("location", frame=f)
    vis(L_LAND, main and (t5 - 0.05 <= t < t6 - 0.05) and s >= S_LAND, f)
    # ruler test
    rt = t6 - 0.05 <= t < T_LOOP
    drop, pinch = ruler_drop(t)
    R2.location = V((RX, -0.01, R_TOP - drop)); R2.keyframe_insert("location", frame=f); vis(R2, rt, f)
    FRIEND.location = FRIEND_POS + V((-0.25, 0, 0.30)) * smooth((t - TR_DROP - 0.15) / 0.45); FRIEND.keyframe_insert("location", frame=f); vis(FRIEND, rt, f)
    pose_hand(FF, FT, 0.75 if t < TR_DROP else 0.0, f, mirror=-1)
    ME.location = ME_POS; ME.keyframe_insert("location", frame=f); vis(ME, rt, f)
    pose_hand(MF, MT, 0.15 + 0.65 * pinch, f)
    vis(L_20, rt and drop >= 0.199, f)

def upd(scene, depsgraph=None):
    v = TIMES.get(scene.frame_current)
    TIMER.data.body = "0.00 s" if v is None else f"{v:.2f} s"
bpy.app.handlers.frame_change_pre.append(upd)

# ---------- camera ----------
cam = bpy.data.objects.new("cam", bpy.data.cameras.new("cam")); S.collection.objects.link(cam); S.camera = cam
cam.data.sensor_fit = "VERTICAL"; cam.data.sensor_height = 24; cam.data.clip_end = 100; cam.data.clip_start = 0.01
tgt = empty("tgt"); c = cam.constraints.new("TRACK_TO"); c.target = tgt
c.track_axis = "TRACK_NEGATIVE_Z"; c.up_axis = "UP_Y"
def fixed(pa, ta, pb=None, tb=None):
    pb = pb or pa; tb = tb or ta
    return (V(pa), V(ta), V(pb), V(tb))
HOOK = fixed((0.42, -2.15, 1.30), (0.03, 0.0, 0.50), (0.40, -2.08, 1.29), (0.03, 0.0, 0.50))
WIDE = fixed((-0.08, -2.60, 0.62), (-0.08, 0.0, 0.50), (-0.08, -2.50, 0.62), (-0.08, 0.0, 0.50))
SEG = [
    (0.0, t2 - 0.05, HOOK, 27, 27),
    (t2 - 0.05, t3 - 0.05, WIDE, 21, 21),
    (t3 - 0.05, t4 - 0.05, fixed((-0.05, -2.45, 0.66), (-0.05, 0.0, 0.52), (0.0, -2.20, 0.70), (0.0, 0.0, 0.56)), 21, 21),
    (t4 - 0.05, t5 - 0.05, fixed((-0.05, -2.10, 0.70), (-0.05, 0.0, 0.58), (-0.05, -2.00, 0.70), (-0.05, 0.0, 0.58)), 21, 21),
    (t5 - 0.05, t6 - 0.05, WIDE, 21, 21),
    (t6 - 0.05, T_LOOP, fixed((RX + 0.05, -1.60, 1.00), (RX + 0.05, 0.0, 0.93), (RX + 0.05, -1.50, 1.00), (RX + 0.05, 0.0, 0.93)), 30, 30),
    (T_LOOP, DUR + 0.01, HOOK, 27, 27),
]
for f in range(0, N + 1):
    t = f / FPS
    seg = next((s for s in SEG if s[0] <= t < s[1]), SEG[-1])
    u = smooth((t - seg[0]) / (seg[1] - seg[0]))
    pa, ta, pb, tb = seg[2]; p = pa.lerp(pb, u); q = ta.lerp(tb, u)
    cam.location = p; cam.keyframe_insert("location", frame=f)
    tgt.location = q; tgt.keyframe_insert("location", frame=f)
    cam.data.lens = seg[3] + (seg[4] - seg[3]) * u; cam.data.keyframe_insert("lens", frame=f)

HUD.parent = cam; HUD.location = (0, 0, -0.5)
for o, nch in ((REACT, 6), (L_30, 5), (L_LAND, 6), (L_20, 14)):
    o.rotation_euler = (0, 0, 0); cc = o.constraints.new("TRACK_TO"); cc.target = cam
    cc.track_axis = "TRACK_Z"; cc.up_axis = "UP_Y"
    sz = o.data.size; w = nch * sz * 0.72 + sz * 0.5
    bpy.ops.mesh.primitive_plane_add(size=1); pl = bpy.context.object; pl.name = o.name + "_bg"
    pl.data.materials.append(M_PLATE); noshadow(pl); pl.visible_glossy = False
    off = 0 if o.data.align_x == "CENTER" else (w / 2 - sz * 0.25 if o.data.align_x == "LEFT" else -w / 2)
    for v in pl.data.vertices: v.co.x = v.co.x * w + off; v.co.y = v.co.y * sz * 1.35; v.co.z = -0.002
    pl.parent = o
json.dump({"t_loop": T_LOOP, "t_card": tc, "cuts": [s[0] for s in SEG[1:]], "slip": 0.15, "land_hook": 0.15 + S_LAND,
           "land_replay": B0 + S_LAND / (S_LAND + 0.08) * (B1 - B0), "react": C1,
           "land_resume": E0 + (S_LAND - S_REACT) / (S_LAND + 0.10 - S_REACT) * (E1 - E0),
           "ruler_drop": TR_DROP, "ruler_catch": TR_DROP + math.sqrt(0.4 / G) * TR_SLOW, "loop_slip": None}, open("/home/claude/reel/beats.json", "w"), indent=1)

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
