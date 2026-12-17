"""The Impossible Lab #42 - running saves your dad's heartbeats (V12, W-lane, E25 r5).
Usage: python3 scene.py [start end [step]] | [f1,f2,...] | [f]  [--force]   (no args = all frames)
"""
import bpy, addon_utils, math, random, sys, os, json, time
from mathutils import Vector
from config import FPS, FRAMES as N, DUR

random.seed(42)
bpy.ops.wm.read_factory_settings(use_empty=True)
addon_utils.enable("cycles", default_set=True)
S = bpy.context.scene
S.render.engine = "CYCLES"; S.cycles.device = "CPU"
S.cycles.samples = int(os.environ.get("SPP", 6)); S.cycles.use_denoising = True
S.cycles.max_bounces = 6; S.cycles.glossy_bounces = 2; S.cycles.diffuse_bounces = 1
S.cycles.transmission_bounces = 2; S.cycles.transparent_max_bounces = 8
S.render.resolution_x, S.render.resolution_y = 540, 960
S.render.use_persistent_data = True; S.render.fps = FPS; S.frame_start, S.frame_end = 0, N - 1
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


# ================= episode 42: running saves your dad's heartbeats (V12, W-lane, E25 r5) =================
# Hook: dad runs, hearts drop from his chest into the savings jar in YOUR hand (E22). L2: big heart + day counter. L3: eight decade
# jars fill, life counter. L4: run spends extra beats. L5: armchair, clock races round, calm heart. L6-7: two jars to scale, gap 11,520.
M_WALL = mat("wall", (0.30, 0.42, 0.50), 0.85); M_FLOOR = mat("floor", (0.30, 0.19, 0.11), 0.6)
M_CAB = mat("cab", (0.10, 0.22, 0.27), 0.55); M_TOP = mat("top", (0.72, 0.68, 0.60), 0.35)
M_KNOB = mat("knob", (0.75, 0.55, 0.22), 0.3, 0.8); M_DKG = mat("dkg", (0.03, 0.035, 0.045), 0.5); M_BELT = mat("belt", (0.07, 0.075, 0.085), 0.8)
M_STEEL = mat("steel", (0.55, 0.57, 0.60), 0.3, 0.85); M_FRAME = mat("frame", (0.85, 0.83, 0.78), 0.5)
M_SKIN = mat("skin", (0.62, 0.40, 0.27), 0.55); M_SKIN2 = mat("skin2", (0.50, 0.30, 0.19), 0.55)
M_SHIRT = mat("shirt", (0.80, 0.50, 0.05), 0.75); M_SHORT = mat("short", (0.04, 0.09, 0.20), 0.75); M_SHOE = mat("shoe", (0.85, 0.85, 0.88), 0.5)
M_HAIR = mat("hair", (0.16, 0.13, 0.11), 0.6); M_EYE = mat("eye", (0.02, 0.02, 0.02), 0.3); M_SLEEVE = mat("sleeve", (0.05, 0.16, 0.42), 0.7)
M_CHAIR = mat("chair", (0.10, 0.26, 0.20), 0.85); M_SKY = mat("sky", (0.3, 0.6, 0.9), 0.9, 0, (0.30, 0.62, 1.0), 1.2)
M_HEART = mat("heart", (0.70, 0.0, 0.005), 0.28, 0, (1.0, 0.0, 0.005), 0.60); M_RED = mat("red", (0.62, 0.0, 0.005), 0.45, 0, (1.0, 0.0, 0.005), 0.40)
M_DARK = mat("dark", (0.010, 0.016, 0.034), 0.95); M_WHITE = mat("lblw", (1, 1, 1), 0.4, 0, (1, 1, 1), 2.5); M_AMB = mat("lbla", (1.0, 0.36, 0.01), 0.4, 0, (1.0, 0.30, 0.0), 1.0)
M_PLATE = mat("plate", (0.012, 0.016, 0.028), 0.9); M_FACE = mat("face", (0.92, 0.90, 0.84), 0.5)
M_GLASS = liquid("glass", (0.96, 0.98, 1.0), (0.45, 0.55, 0.65), -0.10)

world = bpy.data.worlds.new("w"); S.world = world; world.use_nodes = True
WBG = world.node_tree.nodes["Background"]; WBG.inputs[0].default_value = (0.55, 0.62, 0.75, 1); WBG.inputs[1].default_value = 0.55
S.view_settings.exposure = 0.62

# ---------- timing ----------
t2, t3, t4, t5, t6, t7 = (L[i]["start"] for i in range(2, 8)); tc = CARD_START; T_LOOP = tc + 0.45
C2, C3, C4, C5, C6 = t2 - 0.08, t3 - 0.08, t4 - 0.08, t5 - 0.08, t6 - 0.08

# ---------- heart mesh (one datablock, facing -y, 1 unit wide) ----------
def heart_data():
    bm = bmesh.new(); n = 40; rings = []
    for y, k in ((-0.20, 0.0), (-0.19, 0.45), (-0.13, 0.80), (0.0, 1.0), (0.13, 0.80), (0.19, 0.45), (0.20, 0.0)):
        if k == 0: rings.append([bm.verts.new((0, y, 0.0))]); continue
        ring = []
        for i in range(n):
            a = 2 * math.pi * i / n
            ring.append(bm.verts.new((16 * math.sin(a) ** 3 / 32 * k, y, (13 * math.cos(a) - 5 * math.cos(2 * a) - 2 * math.cos(3 * a) - math.cos(4 * a) + 2.5) / 32 * k)))
        rings.append(ring)
    for r0, r1 in zip(rings, rings[1:]):
        for i in range(n):
            j = (i + 1) % n
            if len(r0) == 1: bm.faces.new((r0[0], r1[i], r1[j]))
            elif len(r1) == 1: bm.faces.new((r0[i], r1[0], r0[j]))
            else: bm.faces.new((r0[i], r1[i], r1[j], r0[j]))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    me = bpy.data.meshes.new("heart"); bm.to_mesh(me); bm.free()
    for p in me.polygons: p.use_smooth = True
    me.materials.append(M_HEART); return me
HME = heart_data()
def heart(name="ht", parent=None, loc=(0, 0, 0)):
    o = bpy.data.objects.new(name, HME); o.location = loc; S.collection.objects.link(o); noshadow(o)
    if parent: o.parent = parent
    return o
def beat(t, bpm): u = (t * bpm / 60) % 1.0; return 1 + 0.16 * math.exp(-((u - 0.10) / 0.07) ** 2) + 0.08 * math.exp(-((u - 0.32) / 0.07) ** 2)

# ---------- room ----------
KIT = empty("kit")
box((0, 1.65, 1.6), (9, 0.06, 3.8), M_WALL, "wall", KIT); box((0, 0, -0.02), (9, 7, 0.04), M_FLOOR, "floor", KIT)
box((0, 1.60, 0.06), (9, 0.04, 0.12), M_FRAME, "skirt", KIT)
box((-0.95, 1.36, 0.43), (1.15, 0.50, 0.86), M_CAB, "cab", KIT); box((-0.95, 1.34, 0.885), (1.20, 0.56, 0.05), M_TOP, "ctop", KIT)
for x, m, h in ((-0.75, M_SHIRT, 0.20), (-0.60, M_CAB, 0.15), (-0.90, M_FRAME, 0.24)): cyl((x, 1.34, 0.91 + h / 2), 0.06, h, m, "jar", parent=KIT)
WX, WZ = 0.56, 1.62
box((WX, 1.605, WZ), (0.74, 0.03, 0.72), M_FRAME, "wframe", KIT); box((WX, 1.585, WZ), (0.64, 0.02, 0.62), M_SKY, "wsky", KIT)
box((WX, 1.57, WZ), (0.025, 0.02, 0.62), M_FRAME, "wbar", KIT); box((WX, 1.57, WZ), (0.64, 0.02, 0.025), M_FRAME, "wbar", KIT)
# clock
CLK = empty("clk", (-0.36, 1.58, 1.60))
cyl((0, 0.02, 0), 0.205, 0.03, M_DKG, "crim", (math.radians(90), 0, 0), 40, CLK); cyl((0, 0.0, 0), 0.185, 0.03, M_FACE, "cface", (math.radians(90), 0, 0), 40, CLK)
for k in range(12):
    a = math.radians(30 * k); sphere((0.155 * math.sin(a), -0.016, 0.155 * math.cos(a)), 0.010, M_EYE, "tick", CLK, 8)
HH = empty("hh", (0, 0, 0), CLK); MH = empty("mh", (0, 0, 0), CLK)
cyl_between((0, -0.022, 0), (0, -0.022, 0.095), 0.010, M_EYE, HH, "hhand", True, 8); cyl_between((0, -0.028, 0), (0, -0.028, 0.145), 0.006, M_EYE, MH, "mhand", True, 8)

# ---------- dad (origin = soles, faces -y) ----------
DAD = empty("dad"); TOR = empty("tor", (0, 0, 0.90), DAD)
def el_(loc, sc, m, name, parent, seg=24): o = sphere(loc, 1.0, m, name, parent, seg); o.scale = sc; return o
el_((0, 0, 0.02), (0.150, 0.115, 0.12), M_SHORT, "pelvis", TOR)
el_((0, 0, 0.27), (0.178, 0.128, 0.285), M_SHIRT, "torso", TOR, 28)
cyl_between((-0.145, 0, 0.455), (0.145, 0, 0.455), 0.066, M_SHIRT, TOR, "shoulders", True, 16)
cyl_between((0, 0, 0.48), (0, 0, 0.58), 0.046, M_SKIN, TOR, "neck", False, 14)
HED = empty("hed", (0, 0, 0.675), TOR)
el_((0, 0, 0), (0.096, 0.106, 0.124), M_SKIN, "headd", HED, 28); el_((0, 0.030, 0.034), (0.104, 0.108, 0.106), M_HAIR, "hair", HED, 28)
for sx in (-1, 1):
    sphere((sx * 0.036, -0.098, 0.008), 0.0130, M_EYE, "eyed", HED, 12)
    cyl_between((sx * 0.020, -0.103, 0.042), (sx * 0.054, -0.092, 0.038), 0.0055, M_HAIR, HED, "brow", True, 8)
    el_((sx * 0.099, 0.0, -0.005), (0.014, 0.022, 0.030), M_SKIN, "ear", HED, 12)
    cyl_between((0, -0.112, -0.034), (sx * 0.036, -0.101, -0.044), 0.0095, M_HAIR, HED, "stache", True, 8)
sphere((0, -0.112, -0.014), 0.0165, M_SKIN, "nosed", HED, 12)
for k in range(5):
    a, b = -0.026 + k * 0.0104, -0.026 + (k + 1) * 0.0104; zf = lambda x: -0.068 + 9.0 * x * x
    cyl_between((a, -0.092, zf(a)), (b, -0.092, zf(b)), 0.0045, M_EYE, HED, "mouth", False, 6)
CH = heart("chest", TOR, (0.0, -0.142, 0.335))
LEG, ARM = [], []
for sx in (-1, 1):
    h = empty("hip", (sx * 0.085, 0, 0), TOR); k = empty("knee", (0, 0, -0.42), h); LEG.append((h, k))
    cyl_between((0, 0, 0), (0, 0, -0.42), 0.058, M_SKIN, h, "thigh", True, 14); cyl_between((0, 0, 0), (0, 0, -0.24), 0.080, M_SHORT, h, "shorts", True, 16)
    cyl_between((0, 0, 0), (0, 0, -0.40), 0.044, M_SKIN, k, "shin", True, 14); el_((0, -0.045, -0.435), (0.048, 0.115, 0.045), M_SHOE, "shoe", k, 16)
    s = empty("sh", (sx * 0.190, 0, 0.455), TOR); e = empty("el", (0, 0, -0.27), s); ARM.append((s, e))
    cyl_between((0, 0, 0), (0, 0, -0.14), 0.056, M_SHIRT, s, "slv", True, 14); cyl_between((0, 0, -0.12), (0, 0, -0.27), 0.038, M_SKIN, s, "uarm", True, 14)
    cyl_between((0, 0, 0), (0, 0, -0.23), 0.033, M_SKIN, e, "farm", True, 14); el_((0, 0, -0.275), (0.036, 0.036, 0.048), M_SKIN, "handd", e, 14)
def jset(o, ax, ay, f): o.rotation_euler = (math.radians(ax), math.radians(ay), 0); o.keyframe_insert("rotation_euler", frame=f)
def pose(f, legs, arms, pz=0.90, lean=0.0):
    """legs/arms: per side (forward angle of upper part, bend of lower part, sideways angle)."""
    for i, ((h, k), (a, b, s)) in enumerate(zip(LEG, legs)): sx = -1 if i == 0 else 1; jset(h, -a + lean, -sx * s, f); jset(k, b, 0, f)
    for i, ((h, k), A) in enumerate(zip(ARM, arms)): sx = -1 if i == 0 else 1; a, b, s = A[:3]; jset(h, -a, -sx * s, f); jset(k, -b, -sx * (A[3] if len(A) > 3 else 0), f)
    TOR.location = (0, 0, pz); TOR.keyframe_insert("location", frame=f); jset(TOR, lean, 0, f)
def run_pose(f, t, hz=1.4):
    p = 2 * math.pi * hz * t; legs, arms = [], []
    for q in (p, p + math.pi): legs.append((12 + 36 * math.sin(q), 15 + 78 * max(0.0, math.cos(q)) ** 1.4, 1)); arms.append((-5 - 34 * math.sin(q), 92, 7))
    pose(f, legs, arms, 0.905 + 0.028 * math.cos(2 * p), 7.0)

# ---------- treadmill (belongs to dad's heading) ----------
TM = empty("tm")
box((0, 0.10, 0.075), (0.56, 1.45, 0.11), M_DKG, "deck", TM); box((0, 0.10, 0.133), (0.44, 1.40, 0.012), M_BELT, "belt", TM)
for sx in (-1, 1):
    box((sx * 0.255, 0.10, 0.145), (0.05, 1.45, 0.03), M_STEEL, "rail", TM)
    cyl_between((sx * 0.255, -0.55, 0.12), (sx * 0.255, -0.70, 1.02), 0.022, M_STEEL, TM, "post", True, 12)
    cyl_between((sx * 0.255, -0.70, 1.00), (sx * 0.255, -0.38, 0.98), 0.018, M_DKG, TM, "grip", True, 12)
box((0, -0.71, 1.05), (0.56, 0.06, 0.16), M_DKG, "console", TM)
STR = [box((0, 0, 0.1405), (0.44, 0.035, 0.004), M_STEEL, "stripe", TM) for _ in range(5)]

# ---------- armchair ----------
ARMC = empty("armc")
box((0, 0.06, 0.24), (0.66, 0.62, 0.32), M_CHAIR, "seat", ARMC); box((0, 0.40, 0.62), (0.72, 0.20, 0.96), M_CHAIR, "back", ARMC)
for sx in (-1, 1): box((sx * 0.39, 0.10, 0.32), (0.15, 0.74, 0.56), M_CHAIR, "armr", ARMC); cyl_between((sx * 0.39, -0.26, 0.60), (sx * 0.39, 0.44, 0.60), 0.078, M_CHAIR, ARMC, "armt", True, 16)

# ---------- your hand + savings jar (E22) ----------
HAND = empty("hand"); JP = V((0.30, -0.98, 1.17))
def jar(loc, r, h, name, parent=None, lid=False):
    g = open_cyl((0, 0, h / 2), r, h, M_GLASS, name + "g", 0.004, 32); g.parent = parent; noshadow(g); g.location = V(loc) + V((0, 0, h / 2))
    for z in (0.004, h - 0.006):
        bpy.ops.mesh.primitive_torus_add(major_radius=r, minor_radius=r * 0.045, major_segments=40, minor_segments=8, location=V(loc) + V((0, 0, z))); o = bpy.context.object; o.name = name + "rim"; bpy.ops.object.shade_smooth(); link(o, M_STEEL, parent); noshadow(o)
    return g
jar(JP, 0.082, 0.19, "hjar", HAND)
PILE = []
for k in range(26):
    lay = k // 7; a = 0.9 * k + lay; r = 0.048 if k % 7 else 0.0
    o = heart("pile", HAND, JP + V((r * math.cos(a), r * math.sin(a), 0.022 + 0.027 * lay))); o.rotation_euler = (random.uniform(-.5, .5), random.uniform(-.6, .6), random.uniform(-.6, .6)); PILE.append(o)
PLM = JP + V((0.01, 0.0, -0.030)); el_(PLM, (0.080, 0.072, 0.028), M_SKIN2, "palm", HAND, 20)
for k in range(4):                                                          # fingers wrap round the left side of the jar
    z = -0.012 + 0.0 * k; a0 = math.radians(150 + 24 * k); R_ = 0.094
    p0 = PLM + V((0.060 * math.cos(a0), 0.060 * math.sin(a0), 0.004)); p1 = JP + V((R_ * math.cos(a0), R_ * math.sin(a0), 0.012)); p2 = JP + V((R_ * math.cos(a0), R_ * math.sin(a0), 0.068 - 0.006 * abs(k - 1.5)))
    cyl_between(p0, p1, 0.0155, M_SKIN2, HAND, "fing", True, 12); cyl_between(p1, p2, 0.0140, M_SKIN2, HAND, "fing", True, 12)
p1 = JP + V((0.092, -0.030, 0.010)); cyl_between(PLM + V((0.05, -0.02, 0)), p1, 0.0175, M_SKIN2, HAND, "thumb", True, 12); cyl_between(p1, p1 + V((0.0, 0.0, 0.065)), 0.0155, M_SKIN2, HAND, "thumb", True, 12)
FA0 = PLM + V((0.030, -0.030, -0.018)); FA1 = FA0 + V((0.12, -0.46, -0.62)); cyl_between(FA0, FA1, 0.036, M_SKIN2, HAND, "forearm", True, 18); cyl_between(FA0 + (FA1 - FA0) * 0.28, FA1, 0.050, M_SLEEVE, HAND, "cuff", True, 18)
AWAY = V((0.55, -0.20, -0.60))
DROP = [heart("drop") for _ in range(11)]
SPR = [(heart("spr"), random.uniform(-1, 1), random.uniform(0.3, 1.0), k) for k in range(16)]

# ---------- counter set (x = 20) ----------
MC = V((20, 0, 1.25)); MAC = empty("mac"); noshadow(box((20, 1.6, 1.25), (9, 0.05, 9), M_DARK, "mback", MAC))
BIG = heart("big", None, MC + V((0, 0, 0.165)))
JR = []
for k in range(8):
    loc = MC + V((-0.285 + 0.19 * (k % 4), 0.0, 0.140 if k < 4 else -0.065)); p = empty("djar")
    jar(loc, 0.072, 0.175, "dj", p); e = empty("fillp", loc + V((0, 0, 0.006)), p); noshadow(cyl((0, 0, 0.5), 0.063, 1.0, M_RED, "fill", verts=28, parent=e)); JR.append((p, e))

# ---------- two big jars (L6-7) ----------
TWO = empty("two"); JY, JZ, JH, JR_ = -0.75, 0.80, 0.50, 0.135
box((0, JY, JZ - 0.03), (1.5, 0.50, 0.06), M_TOP, "table", TWO); box((0, JY, JZ - 0.40), (1.35, 0.40, 0.68), M_CAB, "tcab", TWO)
FL = []
for x in (-0.215, 0.215):
    jar((x, JY, JZ), JR_, JH, "bj", TWO); e = empty("bf", (x, JY, JZ + 0.006), TWO); cyl((0, 0, 0.5), JR_ * 0.90, 1.0, M_RED, "bfill", verts=40, parent=e); FL.append(e)
TOPH = [[heart("top") for _ in range(6)] for _ in range(2)]
FULL = 0.455; LOW = FULL * 97920 / 109440                                    # jar levels are to scale: 10.5 % lower
GAP = empty("gap")
zh, zl = JZ + 0.006 + FULL, JZ + 0.006 + LOW
for z in (zh, zl):
    for x in (-0.215, 0.215): noshadow(box((x, JY - JR_ - 0.02, z), (0.31, 0.004, 0.006), M_AMB, "gl", GAP))

# ---------- labels ----------
FRONT = JY - 0.27
L_CNT = label("0", tuple(MC + V((0, -0.25, -0.185))), 0.150, M_WHITE); L_UN = label("BEATS A DAY", tuple(MC + V((0, -0.25, -0.185))), 0.062, M_AMB)
L_A = label("ATHLETES", (-0.215, FRONT + 0.11, JZ + 0.065), 0.042, M_WHITE); L_B = label("NON-ATHLETES", (0.215, FRONT + 0.11, JZ + 0.065), 0.034, M_WHITE)
L_G = label("11,520 FEWER", (-0.215, JY - JR_ - 0.06, JZ + 0.30), 0.050, M_AMB)
def plate(o, w=None):
    bpy.context.view_layer.update(); bb = [V(c) for c in o.bound_box]; x0, x1 = min(b.x for b in bb), max(b.x for b in bb); y0, y1 = min(b.y for b in bb), max(b.y for b in bb); p = o.data.size * 0.30
    noshadow(box(((x0 + x1) / 2, (y0 + y1) / 2, -0.012), (x1 - x0 + 2 * p, y1 - y0 + 2 * p, 0.004), M_PLATE, "plate", o))
for o in (L_A, L_B, L_G): plate(o)

# ---------- lights ----------
def area(name, loc, rot, e, size, col):
    o = bpy.data.objects.new(name, bpy.data.lights.new(name, "AREA")); o.data.energy = e; o.data.size = size; o.data.color = col
    o.location = loc; o.rotation_euler = [math.radians(a) for a in rot]; S.collection.objects.link(o); return o
area("key", (-1.7, -2.6, 3.0), (50, 0, -35), 165, 1.6, (1.0, 0.88, 0.74)); area("fill", (1.9, -2.9, 1.5), (82, 0, 35), 48, 1.8, (0.75, 0.86, 1.0))
area("mkey", (19.2, -2.0, 2.8), (50, 0, -22), 60, 1.6, (1.0, 0.92, 0.88))

# ---------- per-frame text + sky colour (keyed sockets don't render in this build) ----------
CNT, SKYC = {}, {}
def _h(sc, dg=None):
    f = sc.frame_current
    if f in CNT: L_CNT.data.body = CNT[f]
    c, s = SKYC.get(f, ((0.30, 0.62, 1.0), 1.2)); b = bsdf(M_SKY); b.inputs["Emission Color"].default_value = (*c, 1); b.inputs["Emission Strength"].default_value = s; b.inputs["Base Color"].default_value = (*c, 1)
bpy.app.handlers.frame_change_pre.append(_h)

# ---------- animation ----------
HEAD_R = 52                                                                 # dad's heading while running (deg, 90 = towards +x)
DX = -0.13
for f in range(0, N + 1):
    t = f / FPS
    hook = t < C2 or t >= T_LOOP; th = t if t < C2 else t - DUR
    day = C2 <= t < C3; life = C3 <= t < C4; burn = C4 <= t < C5; idle = C5 <= t < C6; two = C6 <= t < T_LOOP
    running = hook or burn; room = running or idle or two
    for o in (DAD, KIT, CLK): vis(o, room, f)
    vis(TM, running, f); vis(ARMC, idle, f); vis(TWO, two, f)
    rot = math.radians(HEAD_R if running else (20 if idle else 0))
    base = V((DX, 0.10, 0.14)) if running else (V((0.10, 0.50, 0)) if idle else V((0.0, 0.35, -0.24)))
    DAD.location = base; DAD.rotation_euler = (0, 0, rot); DAD.keyframe_insert("location", frame=f); DAD.keyframe_insert("rotation_euler", frame=f)
    for o in (TM, ARMC): o.location = (base.x, base.y, 0); o.rotation_euler = (0, 0, rot); o.keyframe_insert("location", frame=f); o.keyframe_insert("rotation_euler", frame=f)
    if hook: run_pose(f, th * 21 / 21 if t < C2 else th)
    elif burn: run_pose(f, t, 1.7)
    elif idle: pose(f, [(84, 80, 5), (84, 80, 5)], [(26, 50, 14), (26, 50, 14)], 0.47, -10)
    else:
        u = smooth((t - t7 - 0.05) / 0.35); a = 18 * (1 - u)
        pose(f, [(0, 0, 2), (0, 0, 2)], [(a, 100 * (1 - u), 14 + 124 * u, 22 * u)] * 2, 0.90 + 0.03 * u * abs(math.sin((t - t7) * 8)), 0)
    for k, s in enumerate(STR): y = 0.78 - ((k / 5 + 1.15 * (th if hook else t)) % 1.0) * 1.36; s.location = (0, y, 0); s.keyframe_insert("location", frame=f)
    bpm = 165 if running else 68
    vis(CH, room, f, (0.130 * beat(th if hook else t, bpm),) * 3)
    # hand + jar
    off = AWAY * (1 - smooth((t - T_LOOP) / (DUR - 0.12 - T_LOOP))) if t >= T_LOOP else AWAY * smooth((t - 1.72) / 0.34)
    HAND.location = off; HAND.keyframe_insert("location", frame=f); vis(HAND, hook, f)
    c0 = V((DX, 0.10, 0.14)) + V((0.142 * math.sin(rot) + 0.02, -0.142 * math.cos(rot), 1.24))
    tgt_ = JP + V((0, 0, 0.12))
    for k, o in enumerate(DROP):
        q = (th - (-0.35 + 0.20 * k)) / 0.60; on = hook and 0 < q < 1 and (t < 1.75 or t >= T_LOOP + 0.2) and not (t >= T_LOOP and k > 0)
        q = max(0, min(1, q)); p = c0.lerp(tgt_, q) + V((0, 0, 0.30 * 4 * q * (1 - q) * 0.75)); o.location = p; o.rotation_euler = (0, 0.5 * math.sin(6 * q + k), 0.3 * math.sin(5 * q))
        o.keyframe_insert("location", frame=f); o.keyframe_insert("rotation_euler", frame=f); vis(o, on, f, (0.075 * min(1, 0.5 + 2 * q),) * 3)
    for k, o in enumerate(PILE): vis(o, hook and (k < 14 + 5 * max(0, th)), f, (0.058,) * 3)
    for o, dx, dv, k in SPR:
        q = ((t - C4) * 1.25 + k / 16) % 1.0; n_ = (t - C4) * 1.25 + k / 16
        an = math.radians(8 + 42 * dx); R_q = 0.10 + 0.50 * q * (0.5 + 0.5 * dv); p = c0 + V((R_q * math.cos(an), -0.15 * q, R_q * math.sin(an) - 0.10 * q * q)); o.location = p; o.rotation_euler = (0, dx * 3 * q, dx * q); o.keyframe_insert("location", frame=f); o.keyframe_insert("rotation_euler", frame=f)
        vis(o, burn and n_ >= 1.0 - 0.0 or (burn and k / 16 > 0.85), f, (0.085 * min(1, q * 6) * min(1, (1 - q) * 4),) * 3)
    # clock + window
    sp = max(0.0, t - C5); hrs = 10.1 + (12.0 * smooth(sp / 1.75) if idle else 0)
    HH.rotation_euler = (0, math.radians(30 * hrs), 0); MH.rotation_euler = (0, math.radians(360 * (hrs % 1.0)), 0); HH.keyframe_insert("rotation_euler", frame=f); MH.keyframe_insert("rotation_euler", frame=f)
    CLK.location = (-0.50, 1.58, 1.40) if idle else (-0.36, 1.58, 1.60); CLK.keyframe_insert("location", frame=f)
    if idle: vis(CLK, True, f, (0.85,) * 3)
    if idle:
        u = smooth((sp - 0.35) / 0.8); d, n_ = V((0.30, 0.62, 1.0)), V((0.02, 0.05, 0.20)); SKYC[f] = (tuple(d.lerp(n_, u)), 1.2 - 0.7 * u)
    # counter
    vis(BIG, day, f, (0.42 * beat(t - C2, 110),) * 3)
    if day: CNT[f] = f"{int(round(100000 * smooth((t - C2) / 1.65), -1 if (t - C2) < 1.65 else 0)):,}"
    elif life: CNT[f] = f"{2.85 * max(0.0, min(1.0, (t - C3) / 1.35)):.2f} BILLION"
    L_CNT.location = MC + V((0, -0.25, -0.135 if day else -0.130)); L_CNT.data.size = 0.150; L_CNT.keyframe_insert("location", frame=f)
    vis(L_CNT, day or life, f, (1, 1, 1) if day else (0.56, 0.56, 0.56)); vis(L_UN, False, f)
    u = max(0.0, min(1.0, (t - C3) / 1.35)) * 7.75
    for k, (p, e) in enumerate(JR): vis(p, life, f); vis(e, life and u > k + 0.02, f, (1, 1, 0.160 * max(0.001, min(1.0, u - k))))
    # two jars
    v = smooth((t - C6 - 0.05) / 1.25) if two else 0.0
    for i, (e, top) in enumerate(zip(FL, (LOW, FULL))):
        h = max(0.002, min(top, FULL * v)) if t >= t7 + 0.0 or v * FULL < top else top
        e.scale = (1, 1, h); e.keyframe_insert("scale", frame=f)
        x = (-0.215, 0.215)[i]
        for k, o in enumerate(TOPH[i]):
            a = k * 1.2 + i; o.location = (x + 0.068 * math.cos(a), JY + 0.068 * math.sin(a), JZ + 0.02 + h + 0.004 * math.sin(t * 7 + k)); o.rotation_euler = (0.5 * math.sin(k), 0.6 * math.cos(2 * k), k); o.keyframe_insert("location", frame=f); o.keyframe_insert("rotation_euler", frame=f); vis(o, two, f, (0.060,) * 3)
    vis(GAP, two and t >= t7 + 0.55, f); vis(L_A, two, f); vis(L_B, two, f); vis(L_G, two and t >= t7 + 0.62, f)

# ---------- camera ----------
cam = bpy.data.objects.new("cam", bpy.data.cameras.new("cam")); S.collection.objects.link(cam); S.camera = cam
cam.data.sensor_fit = "VERTICAL"; cam.data.sensor_height = 24; cam.data.clip_end = 60; cam.data.clip_start = 0.05; cam.data.lens = 35
tgt = empty("tgt"); c = cam.constraints.new("TRACK_TO"); c.target = tgt; c.track_axis = "TRACK_NEGATIVE_Z"; c.up_axis = "UP_Y"
def shot(x, zc, height, lift=0.12, y=0.0): return (V((x, y - height / 0.6857, zc + lift)), V((x, y, zc)))
H0, H1 = shot(0.0, 1.27, 2.35), shot(0.0, 1.28, 2.25)
A0, A1 = shot(20, 1.25, 1.50, 0.0), shot(20, 1.25, 1.42, 0.0)
B0, B1 = shot(0.06, 1.42, 1.95), shot(0.06, 1.43, 1.85)
I0, I1 = shot(0.0, 0.94, 1.95, 0.12, 0.3), shot(0.0, 0.95, 1.80, 0.12, 0.3)
T0, T1 = shot(0.0, 1.02, 1.55, 0.10, JY), shot(0.0, 1.03, 1.46, 0.10, JY)
SEG = [(0.0, C2, H0, H1), (C2, C3, A0, A1), (C3, C4, A0, A1), (C4, C5, B0, B1), (C5, C6, I0, I1), (C6, T_LOOP, T0, T1), (T_LOOP, DUR + 0.01, H0, H0)]
for f in range(0, N + 1):
    t = f / FPS; sg = next((s for s in SEG if s[0] <= t < s[1]), SEG[-1]); u = smooth((t - sg[0]) / (sg[1] - sg[0]))
    cam.location = sg[2][0].lerp(sg[3][0], u); cam.keyframe_insert("location", frame=f); tgt.location = sg[2][1].lerp(sg[3][1], u); tgt.keyframe_insert("location", frame=f)

json.dump({"t_loop": T_LOOP, "t_card": tc, "cuts": [C2, C3, C4, C5, C6], "t": [t2, t3, t4, t5, t6, t7]}, open("/home/claude/reel/beats.json", "w"), indent=1)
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
