"""The Impossible Lab #40 - quicksand can't swallow your brother (W-lane, E25 r3).
Usage: python3 scene.py [start end [step]] | [f1,f2,...] | [f]  [--force]   (no args = all frames)
"""
import bpy, addon_utils, math, random, sys, os, json, time
from mathutils import Vector
from config import FPS, FRAMES as N, DUR

random.seed(40)
bpy.ops.wm.read_factory_settings(use_empty=True)
addon_utils.enable("cycles", default_set=True)
S = bpy.context.scene
S.render.engine = "CYCLES"; S.cycles.device = "CPU"
S.cycles.samples = 8; S.cycles.use_denoising = True
S.cycles.max_bounces = 6; S.cycles.glossy_bounces = 2; S.cycles.diffuse_bounces = 1
S.cycles.transmission_bounces = 2; S.cycles.transparent_max_bounces = 8
S.render.resolution_x, S.render.resolution_y = 540, 960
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
    return o



# ================= episode 40: quicksand can't swallow your brother (W-lane, E25 r3) =================
# Tank-like cut-away of a quicksand pool. Hook: he is waist-deep, YOUR hand (E22) holds his. L2: rewind, he stands at shin depth,
# density labels. L3: he sinks, bobs and stops at the waist. L4: close on one packed-in foot + rope. L5: rope over a pulley to a
# hanging car, foot does not move. L6: shrug. L7: legs wiggle slowly, blue water seeps in, grains spread, he rises. Loop = hook.
M_SAND = noise_mat("sand", (0.30, 0.17, 0.07), (0.50, 0.31, 0.15), 70.0, 0.45)
M_SANDD = noise_mat("sandd", (0.20, 0.11, 0.045), (0.42, 0.26, 0.12), 110.0, 0.8)
M_DUNE = noise_mat("dune", (0.50, 0.34, 0.18), (0.62, 0.44, 0.25), 3.0, 0.9)
M_SKIN = mat("skin", (0.62, 0.40, 0.27), 0.55)
M_SKIN2 = mat("skin2", (0.50, 0.30, 0.19), 0.55)
M_TEE = mat("tee", (0.85, 0.16, 0.05), 0.75)
M_SHORT = mat("short", (0.05, 0.14, 0.35), 0.75)
M_CAP = mat("cap", (0.03, 0.30, 0.34), 0.6)
M_EYE = mat("eye", (0.02, 0.02, 0.02), 0.3)
M_SLEEVE = mat("sleeve", (0.05, 0.16, 0.42), 0.7)
M_WOOD = mat("wood", (0.32, 0.18, 0.08), 0.8)
M_STEEL = mat("steel", (0.35, 0.37, 0.40), 0.4, 0.8)
M_ROPE = mat("rope", (0.90, 0.80, 0.55), 0.8, 0, (0.9, 0.75, 0.45), 0.35)
M_CAR = mat("car", (0.75, 0.04, 0.03), 0.25)
M_WIN = mat("win", (0.04, 0.07, 0.10), 0.1)
M_TYRE = mat("tyre", (0.02, 0.02, 0.02), 0.8)
M_REED = mat("reed", (0.10, 0.20, 0.05), 0.8)
M_GRAIN = mat("grain", (0.80, 0.50, 0.20), 0.6, 0, (0.8, 0.42, 0.12), 0.25)
M_WHITE = mat("lblw", (1, 1, 1), 0.4, 0, (1, 1, 1), 3.0)
M_AMB = mat("lbla", (1.0, 0.40, 0.02), 0.4, 0, (1.0, 0.36, 0.01), 1.7)
M_BLUEL = mat("bluel", (0.15, 0.6, 1.0), 0.4, 0, (0.15, 0.6, 1.0), 2.0)
M_INK = mat("ink", (0.04, 0.02, 0.01), 0.7)
def glow_mat(name, col, strength, mixv):
    m = bpy.data.materials.new(name); m.use_nodes = True; nt = m.node_tree
    for n in list(nt.nodes):
        if n.type != "OUTPUT_MATERIAL": nt.nodes.remove(n)
    o = next(n for n in nt.nodes if n.type == "OUTPUT_MATERIAL")
    em = nt.nodes.new("ShaderNodeEmission"); em.inputs[0].default_value = (*col, 1); em.inputs[1].default_value = strength
    tr = nt.nodes.new("ShaderNodeBsdfTransparent"); mx = nt.nodes.new("ShaderNodeMixShader"); mx.inputs[0].default_value = mixv
    nt.links.new(tr.outputs[0], mx.inputs[1]); nt.links.new(em.outputs[0], mx.inputs[2]); nt.links.new(mx.outputs[0], o.inputs[0])
    return m, em.inputs[1], em.inputs[0]
M_VEIL, _, _ = glow_mat("veil", (0.36, 0.21, 0.09), 0.55, 0.30)
M_WATER, _, _ = glow_mat("water", (0.05, 0.42, 1.0), 1.2, 0.42)

world = bpy.data.worlds.new("w"); S.world = world; world.use_nodes = True
WBG = world.node_tree.nodes["Background"]; WBG.inputs[0].default_value = (0.22, 0.48, 0.70, 1); WBG.inputs[1].default_value = 0.75
S.view_settings.exposure = 0.28

# ---------- timing ----------
t2, t3, t4, t5, t6, t7 = (L[i]["start"] for i in range(2, 8))
tc = CARD_START
T_LOOP = tc + 0.45
C2, C4, C5, C7 = t2 - 0.08, t4 - 0.08, t5 - 0.08, t7 - 0.10
WAIST = 0.95

# ---------- set ----------
noshadow(box((0, 3.89, -0.01), (14, 8.22, 0.02), M_SAND, "top"))          # surface, front edge at y = -0.22
box((0, 0.36, -1.8), (14, 0.02, 3.6), M_SANDD, "back")
noshadow(box((0, -0.225, -1.8), (14, 0.004, 3.6), M_VEIL, "veil"))
noshadow(box((0, -0.228, -0.008), (14, 0.010, 0.020), M_DUNE, "edge"))
for x, y, r in ((-3.0, 9, 2.2), (0.6, 10.5, 2.6), (3.8, 9, 2.0)):
    d = sphere((x, y, -0.55), 1.0, M_DUNE, "dune", seg=32); d.scale = (r * 1.7, 1.6, r * 0.75)
for k in range(26):
    x = random.choice((-1, 1)) * random.uniform(1.0, 3.2); y = random.uniform(2.2, 5.0); h = random.uniform(0.5, 1.15)
    cyl_between((x, y, 0), (x + random.uniform(-0.15, 0.15), y, h), 0.014, M_REED, None, "reed", False, 6)
SIGN = empty("sign")
box((-0.52, 1.2, 0.36), (0.05, 0.04, 0.90), M_WOOD, "post", SIGN)
box((-0.52, 1.16, 0.64), (0.56, 0.03, 0.21), M_WOOD, "board", SIGN)
s1 = text("QUICKSAND", (-0.52, 1.135, 0.64), TR, 0.080, M_WHITE, "CENTER", SIGN); s1.data.font = FNT

# ---------- brother (origin = soles) ----------
BRO = empty("bro")
LEGS = []
for sx in (-1, 1):
    hip = empty("hip", (sx * 0.095, 0, 0.92), BRO); LEGS.append(hip)
    cyl_between((0, 0, -0.02), (0, 0, -0.34), 0.085, M_SHORT, hip, "thigh", True, 18)
    cyl_between((0, 0, -0.34), (0, 0, -0.84), 0.056, M_SKIN, hip, "shin", True, 16)
    ft = sphere((0, -0.05, -0.875), 1.0, M_SKIN, "foot", hip, 16); ft.scale = (0.055, 0.125, 0.045)
tr = sphere((0, 0, 1.20), 1.0, M_TEE, "torso", BRO, 28); tr.scale = (0.185, 0.125, 0.30)
wa = sphere((0, 0, 0.95), 1.0, M_SHORT, "waist", BRO, 24); wa.scale = (0.165, 0.118, 0.12)
cyl_between((-0.15, 0, 1.40), (0.15, 0, 1.40), 0.068, M_TEE, BRO, "shoulders", True, 16)
cyl_between((0, 0, 1.42), (0, 0, 1.52), 0.048, M_SKIN, BRO, "neck", False, 14)
hd = sphere((0, 0, 1.615), 1.0, M_SKIN, "headb", BRO, 28); hd.scale = (0.098, 0.108, 0.128)
cp = sphere((0, 0.008, 1.655), 1.0, M_CAP, "capb", BRO, 24); cp.scale = (0.106, 0.114, 0.100)
bx = cyl((0, -0.115, 1.668), 0.085, 0.012, M_CAP, "brim", verts=24, parent=BRO); bx.scale = (1, 0.9, 1)
for sx in (-1, 1):
    sphere((sx * 0.037, -0.098, 1.618), 0.0135, M_EYE, "eyeb", BRO, 12)
    e = sphere((sx * 0.100, 0, 1.610), 1.0, M_SKIN, "ear", BRO, 10); e.scale = (0.014, 0.024, 0.032)
ns = sphere((0, -0.112, 1.592), 0.016, M_SKIN, "nose", BRO, 12)
for k in range(5):                                                         # calm half-smile
    a, b = -0.028 + k * 0.0112, -0.028 + (k + 1) * 0.0112
    zf = lambda x: 1.552 + 5.0 * x * x
    cyl_between((a, -0.099, zf(a)), (b, -0.099, zf(b)), 0.0042, M_EYE, BRO, "mouth", False, 6)
ARMS = []
for sx in (-1, 1):
    sh = empty("sh", (sx * 0.185, 0, 1.40), BRO); sh.rotation_mode = "QUATERNION"; ARMS.append(sh)
    cyl_between((0, 0, 0), (0, 0, 0.20), 0.058, M_TEE, sh, "slv", True, 14)
    cyl_between((0, 0, 0.18), (0, 0, 0.52), 0.038, M_SKIN, sh, "arm", True, 14)
    h = sphere((0, 0, 0.575), 1.0, M_SKIN, "handb", sh, 14); h.scale = (0.045, 0.028, 0.060)
REST = [V((-0.66, -0.22, -0.60)), V((0.66, -0.22, -0.60))]
REACH = [V((-0.42, -0.30, -0.72)), V((0.34, -0.86, 0.06))]
SHRUG = [V((-0.55, -0.62, 0.10)), V((0.55, -0.62, 0.10))]
PULL = [V((-0.70, -0.20, -0.42)), V((0.70, -0.20, -0.42))]
def arms(p, q, u, f):
    for sh, a, b in zip(ARMS, p, q):
        d = a.normalized().lerp(b.normalized(), u).normalized()
        sh.rotation_quaternion = d.to_track_quat("Z", "Y"); sh.keyframe_insert("rotation_quaternion", frame=f)

# ---------- your hand (E22) holding his ----------
HP = V((0.185, 0, 1.40 - WAIST)) + REACH[1].normalized() * 0.585          # his hand in the hook pose
HAND = empty("hand")
pm = sphere(HP + V((0.035, -0.060, -0.030)), 1.0, M_SKIN2, "palm", HAND, 18); pm.scale = (0.055, 0.034, 0.058)
for k in range(4):
    z = HP.z + 0.030 - k * 0.026
    cyl_between((HP.x + 0.030, HP.y - 0.078, z), (HP.x - 0.048, HP.y - 0.058, z + 0.006), 0.0135, M_SKIN2, HAND, "finger", True, 12)
    cyl_between((HP.x - 0.048, HP.y - 0.058, z + 0.006), (HP.x - 0.058, HP.y - 0.010, z + 0.008), 0.0125, M_SKIN2, HAND, "fingert", True, 12)
cyl_between(HP + V((0.045, -0.055, 0.005)), HP + V((0.010, -0.045, 0.072)), 0.0155, M_SKIN2, HAND, "thumb", True, 12)
FA0 = HP + V((0.050, -0.085, -0.075)); FA1 = FA0 + V((0.22, -0.62, -0.62))
cyl_between(FA0, FA1, 0.040, M_SKIN2, HAND, "forearm", True, 18)
cyl_between(FA0 + (FA1 - FA0) * 0.28, FA1, 0.056, M_SLEEVE, HAND, "cuff", True, 18)
AWAY = V((0.45, -0.35, -0.75))
T_BACK0, T_BACK1 = T_LOOP, DUR - 0.12

# ---------- packed grains around the feet, water, rope, pulley, car ----------
GR = []
for sx in (-1, 1):
    for k in range(46):
        th, ph = random.uniform(0, 2 * math.pi), random.uniform(-0.9, 1.35)
        n = V((math.cos(th) * math.cos(ph) * 0.085, math.sin(th) * math.cos(ph) * 0.15 - 0.03, math.sin(ph) * 0.10))
        GR.append((sphere((0, 0, 0), random.uniform(0.012, 0.021), M_GRAIN, "grain", seg=8), sx, n, random.uniform(0.6, 1.5)))
WAT = []
for hip in LEGS:
    WAT.append(noshadow(cyl((0, -0.01, -0.62), 1.0, 1.0, M_WATER, "water", verts=28, parent=hip)))
DROPS = [(noshadow(sphere((0, 0, 0), 0.020, M_WATER, "bub", seg=8)), random.choice((-1, 1)), random.uniform(-0.09, 0.09), random.random()) for _ in range(22)]

RIG = empty("rig")
XB, XC, ZT = -0.40, 0.62, 1.12                                             # brother x, car x, beam height
XF = XB + 0.095                                                            # his right-hand foot (viewer)
XP0, XP1 = XF + 0.22, XC
box(((XP0 + XP1) / 2, 0.06, ZT + 0.10), (XP1 - XP0 + 0.40, 0.06, 0.06), M_STEEL, "beam", RIG)
box((1.18, 0.5, 0.60), (0.07, 0.07, 1.20), M_STEEL, "mast", RIG)
box((1.00, 0.30, ZT + 0.10), (0.40, 0.50, 0.06), M_STEEL, "arm2", RIG)
for x in (XP0, XP1):
    cyl((x, -0.0, ZT + 0.02), 0.070, 0.035, M_STEEL, "pulley", (math.radians(90), 0, 0), 24, RIG)
cyl_between((XF + 0.02, -0.12, -0.84), (XP0 - 0.02, -0.03, ZT + 0.03), 0.013, M_ROPE, RIG, "rope", True, 10)
cyl_between((XP0, -0.03, ZT + 0.09), (XP1, -0.03, ZT + 0.09), 0.013, M_ROPE, RIG, "rope", True, 10)
CAR = empty("car", (XC, 0, 0.56), RIG)
cyl_between((0.03, -0.03, 0.22), (0.03, -0.03, ZT - 0.54), 0.013, M_ROPE, CAR, "rope", True, 10)
b1 = box((0, 0, 0), (0.86, 0.36, 0.17), M_CAR, "cbody", CAR); bv = b1.modifiers.new("b", "BEVEL"); bv.width = 0.05; bv.segments = 4
b2 = box((0.02, 0, 0.145), (0.46, 0.32, 0.16), M_CAR, "ccab", CAR); bv = b2.modifiers.new("b", "BEVEL"); bv.width = 0.055; bv.segments = 4
for x in (-0.085, 0.125): box((x, -0.158, 0.145), (0.16, 0.012, 0.085), M_WIN, "cwin", CAR)
for x in (-0.27, 0.27):
    cyl((x, -0.165, -0.085), 0.090, 0.07, M_TYRE, "wheel", (math.radians(90), 0, 0), 28, CAR)
    cyl((x, -0.203, -0.085), 0.045, 0.01, M_STEEL, "hub", (math.radians(90), 0, 0), 20, CAR)
sphere((-0.425, -0.12, 0.02), 0.028, M_WHITE, "lamp", CAR, 10)

# ---------- labels ----------
L_QS = label("QUICKSAND", (0.80, -0.26, -0.13), 0.140, M_WHITE); L_QS2 = label("≈ 2 g/cm³", (0.80, -0.26, -0.345), 0.165, M_AMB)
L_HM = label("HIM", (0.88, -0.26, 1.22), 0.165, M_WHITE); L_HM2 = label("≈ 1 g/cm³", (0.88, -0.26, 0.97), 0.170, M_BLUEL)
LINE = noshadow(box((0, -0.262, 0.0), (1.9, 0.004, 0.022), M_AMB, "line"))
L_ST = label("FLOATS HERE", (0.66, -0.30, -0.14), 0.120, M_AMB)
L_N = label("≈ 10,000 N", (XC + 0.02, -0.28, 0.16), 0.160, M_AMB)
L_STK = label("PACKED\nSAND", (XB + 0.40, -0.28, -0.82), 0.066, M_AMB)
L_WI = label("WATER IN", (0.66, -0.28, -0.34), 0.135, M_BLUEL)

M_PLATE = mat("plate", (0.012, 0.016, 0.028), 0.9)
bpy.context.view_layer.update()
for o in (L_QS, L_QS2, L_HM, L_HM2, L_ST, L_N, L_STK, L_WI):
    bb = [V(c) for c in o.bound_box]; x0, x1 = min(b.x for b in bb), max(b.x for b in bb); y0, y1 = min(b.y for b in bb), max(b.y for b in bb)
    p = o.data.size * 0.30
    pl = noshadow(box(((x0 + x1) / 2, (y0 + y1) / 2, -0.012), (x1 - x0 + 2 * p, y1 - y0 + 2 * p, 0.004), M_PLATE, "plate", o))

# ---------- lights ----------
sun = bpy.data.objects.new("sun", bpy.data.lights.new("sun", "SUN")); sun.data.energy = 3.6; sun.data.angle = 0.10
sun.data.color = (1.0, 0.88, 0.72); sun.rotation_euler = (math.radians(48), 0, math.radians(-32)); S.collection.objects.link(sun)
fill = bpy.data.objects.new("fill", bpy.data.lights.new("fill", "AREA")); fill.data.energy = 55; fill.data.size = 3
fill.data.color = (0.95, 0.92, 1.0); fill.location = (1.2, -5.0, -0.2); fill.rotation_euler = (math.radians(92), 0, math.radians(13)); S.collection.objects.link(fill)

# ---------- animation ----------
def depth(t):
    if t < C2 or t >= T_LOOP: return WAIST
    if t < t3: return 0.26
    if t < C7:
        u = (t - t3) / 1.15
        if u < 1: return 0.26 + (WAIST - 0.26) * (1 - (1 - u) ** 2.0) if u > 0 else 0.26
        return WAIST + 0.030 * math.sin((u - 1) * 7.0) * math.exp(-(u - 1) * 1.8)
    return WAIST - 0.28 * smooth((t - t7 - 0.25) / (T_LOOP - t7 - 0.25))
for f in range(0, N + 1):
    t = f / FPS
    hook = t < C2 or t >= T_LOOP
    rig = C4 <= t < C7
    wig = C7 <= t < T_LOOP
    bx0 = XB if rig else 0.0
    dz = depth(t)
    strain = 0.010 * math.sin(t * 38) if (C4 <= t < t6) else 0.0
    BRO.location = (bx0 + (strain * 0.35 if rig else 0), 0, -dz); BRO.keyframe_insert("location", frame=f)
    BRO.rotation_euler = (math.radians(-9) * smooth((t - t7) / 1.4) if wig else 0, math.radians(1.2) * math.sin(t * 2.1), 0); BRO.keyframe_insert("rotation_euler", frame=f)
    # arms
    if hook:
        if t < C2: arms(REACH, REACH, 0, f)
        else: arms(REST, REACH, smooth((t - T_BACK0) / 0.6), f)
    elif t < t3: arms(REST, REST, 0, f)
    elif t < C4: arms(REST, SHRUG, 0.55 * math.sin(math.pi * min(1, max(0, (t - t3) / 1.5))), f)
    elif t < t6: arms(PULL, REST, 0.12 + 0.12 * math.sin(t * 20), f)
    elif t < C7: arms(PULL, SHRUG, smooth((t - t6) / 0.35), f)
    else: arms(SHRUG, REST, smooth((t - C7) / 0.5), f)
    # legs
    for k, lg in enumerate(LEGS):
        a = 0.0
        if wig: a = math.radians(13) * math.sin((t - t7) * 5.2 + k * math.pi) * smooth((t - t7) / 0.4)
        lg.rotation_euler = (a * 0.5, a, 0); lg.keyframe_insert("rotation_euler", frame=f)
    # hand
    if t >= T_LOOP: off = AWAY * (1 - smooth((t - T_BACK0) / (T_BACK1 - T_BACK0)))
    else: off = AWAY * smooth((t - 1.45) / 0.45)
    HAND.location = off; HAND.keyframe_insert("location", frame=f); vis(HAND, hook, f)
    # grains: packed on the feet, then loosened
    gon = C4 <= t < T_LOOP; sp = smooth((t - t7) / 1.6) if wig else 0.0
    for o, sx, n, q in GR:
        o.location = (bx0 + sx * 0.095 + n.x * (1 + 1.6 * sp * q), n.y, -WAIST + 0.055 + n.z * (1 + 1.6 * sp * q) - 0.10 * sp)
        o.keyframe_insert("location", frame=f); vis(o, gon, f)
    # water
    for w in WAT:
        wu = smooth((t - t7 - 0.1) / 1.0) if wig else 0.0
        w.location = (0, -0.01, -0.36 - 0.28 * wu); w.keyframe_insert("location", frame=f)
        vis(w, wu > 0.02, f, (0.066 + 0.034 * wu, 0.066 + 0.034 * wu, 0.56 * wu + 0.01))
    for o, sx, dx, ph in DROPS:
        u = ((t - t7) / 1.1 + ph) % 1.0
        o.location = (sx * 0.095 + dx * 1.6, -0.14, -0.03 - 0.85 * u); o.keyframe_insert("location", frame=f)
        vis(o, wig and t > t7 + 0.15, f)
    # rig + car
    vis(RIG, rig, f)
    vis(SIGN, not rig, f)
    CAR.rotation_euler = (0, math.radians(3.0) * math.sin((t - C5) * 3.0), 0); CAR.keyframe_insert("rotation_euler", frame=f)
    # labels
    d_on = t2 + 0.10 <= t < t3 + 0.10
    for o in (L_QS, L_QS2): vis(o, d_on, f)
    for o in (L_HM, L_HM2): vis(o, t2 + 0.75 <= t < t3 + 0.10, f)
    st = t3 + 1.05 <= t < C4
    vis(LINE, st, f); vis(L_ST, st, f)
    vis(L_STK, C4 + 0.25 <= t < C5, f)
    vis(L_N, t5 + 0.35 <= t < t6 + 0.2, f)
    vis(L_WI, t7 + 0.75 <= t < tc, f)

# ---------- camera ----------
cam = bpy.data.objects.new("cam", bpy.data.cameras.new("cam")); S.collection.objects.link(cam); S.camera = cam
cam.data.sensor_fit = "VERTICAL"; cam.data.sensor_height = 24; cam.data.clip_end = 60; cam.data.clip_start = 0.05
tgt = empty("tgt"); c = cam.constraints.new("TRACK_TO"); c.target = tgt
c.track_axis = "TRACK_NEGATIVE_Z"; c.up_axis = "UP_Y"
def shot(x, zc, height, lift=0.35): return (V((x, -height / 0.6857, zc + lift)), V((x, 0, zc)))
H0, H1 = shot(0.07, 0.26, 2.45), shot(0.07, 0.26, 2.32)
D0, D1 = shot(0.15, 0.24, 5.2), shot(0.12, 0.23, 5.05)
K0, K1 = shot(0.06, -0.06, 4.2), shot(0.06, -0.06, 4.0)
F0, F1 = shot(XB + 0.14, -0.83, 1.75, 0.10), shot(XB + 0.14, -0.83, 1.60, 0.10)
R0, R1 = shot(0.16, 0.26, 4.7), shot(0.16, 0.26, 4.45)
B0, B1 = shot(0.02, 0.22, 3.9), shot(0.02, 0.22, 3.8)
W0, W1 = shot(0.08, 0.17, 4.05), shot(0.08, 0.17, 3.9)
SEG = [
    (0.0, C2, H0, H1),
    (C2, t3, D0, D1), (t3, t3 + 1.2, D1, K0), (t3 + 1.2, C4, K0, K1),
    (C4, C5, F0, F1),
    (C5, t6 - 0.05, R0, R1), (t6 - 0.05, t6 + 0.5, R1, B0), (t6 + 0.5, C7, B0, B1),
    (C7, T_LOOP, W0, W1),
    (T_LOOP, DUR + 0.01, H0, H0),
]
for f in range(0, N + 1):
    t = f / FPS
    sg = next((s for s in SEG if s[0] <= t < s[1]), SEG[-1])
    u = smooth((t - sg[0]) / (sg[1] - sg[0]))
    cam.location = sg[2][0].lerp(sg[3][0], u); cam.keyframe_insert("location", frame=f)
    tgt.location = sg[2][1].lerp(sg[3][1], u); tgt.keyframe_insert("location", frame=f)
cam.data.lens = 35

json.dump({"t_loop": T_LOOP, "t_card": tc, "cuts": [C2, C4, C5, C7], "t": [t2, t3, t4, t5, t6, t7]},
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
