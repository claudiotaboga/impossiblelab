"""The Impossible Lab #44 - your dad's wet shirt steals his heat (N1, W-lane, E25 r7).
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
def alpha(m, a): bsdf(m).inputs["Alpha"].default_value = a; return m

# ================= episode 44: your dad's wet shirt steals his heat (N1, W-lane, E25 r7) =================
# Hook: dad in the rain, soaked shirt, orange heat wisps leave his chest; YOUR hand holds out a dry towel (E22).
# L2: fabric cross-section, fibres + still-air pockets, heat dots stall. L3: water floods the gaps. L4: heat dots race through, x23.
# L5: dad under shelter, steam rising off the shirt. L6: glass of water + wet shirt on a table, glass drains as steam rises.
# L7: wall clock races 2 hours, "UP TO 2 h". Loop back to the hook framing.
M_WALL = mat("wall", (0.16, 0.20, 0.26), 0.85); M_GROUND = mat("ground", (0.05, 0.055, 0.065), 0.18)
M_DOOR = mat("door", (0.35, 0.12, 0.06), 0.6); M_WIN = mat("win", (1.0, 0.7, 0.35), 0.5, 0, (1.0, 0.62, 0.25), 2.2)
M_SKIN = mat("skin", (0.62, 0.40, 0.27), 0.55); M_SKIN2 = mat("skin2", (0.50, 0.30, 0.19), 0.55)
M_SHIRT = mat("shirt", (0.020, 0.055, 0.14), 0.22)            # soaked: dark + glossy
M_PANTS = mat("pants", (0.16, 0.14, 0.12), 0.8); M_SHOE = mat("shoe", (0.08, 0.06, 0.05), 0.5)
M_HAIR = mat("hair", (0.10, 0.08, 0.07), 0.25); M_EYE = mat("eye", (0.02, 0.02, 0.02), 0.3); M_SLEEVE = mat("sleeve", (0.62, 0.20, 0.10), 0.7)
M_TOWEL = noise_mat("towel", (0.95, 0.80, 0.35), (0.85, 0.62, 0.20), 60, 0.95)
M_RAIN = alpha(mat("rain", (0.7, 0.8, 1.0), 0.2, 0, (0.75, 0.85, 1.0), 1.2), 0.55)
M_HOT = mat("hot", (1.0, 0.35, 0.02), 0.4, 0, (1.0, 0.30, 0.0), 4.0)
M_STEAM = alpha(mat("steam", (0.95, 0.97, 1.0), 0.6, 0, (0.95, 0.97, 1.0), 0.45), 0.16)
M_FIB = mat("fib", (0.88, 0.84, 0.74), 0.8); M_FIB2 = mat("fib2", (0.70, 0.66, 0.58), 0.8)
M_AIR = alpha(mat("air", (0.85, 0.93, 1.0), 0.3, 0, (0.80, 0.92, 1.0), 0.9), 0.45)
M_WAT = alpha(mat("wat", (0.05, 0.35, 0.85), 0.12, 0, (0.08, 0.42, 1.0), 0.7), 0.80)
M_SKINL = mat("skinl", (0.75, 0.40, 0.30), 0.6, 0, (1.0, 0.35, 0.10), 0.9); M_COLD = mat("cold", (0.02, 0.05, 0.12), 0.9)
M_DARK = mat("dark", (0.010, 0.016, 0.034), 0.95); M_WHITE = mat("lblw", (1, 1, 1), 0.4, 0, (1, 1, 1), 2.5); M_AMB = mat("lbla", (1.0, 0.36, 0.01), 0.4, 0, (1.0, 0.30, 0.0), 1.0)
M_BLU = mat("lblb", (0.4, 0.7, 1.0), 0.4, 0, (0.35, 0.70, 1.0), 2.0)
M_PLATE = mat("plate", (0.012, 0.016, 0.028), 0.9); M_FACE = mat("face", (0.92, 0.90, 0.84), 0.5); M_DKG = mat("dkg", (0.03, 0.035, 0.045), 0.5)
M_TOP = mat("top", (0.55, 0.36, 0.20), 0.45); M_KWALL = mat("kwall", (0.32, 0.42, 0.48), 0.85); M_STEEL = mat("steel", (0.55, 0.57, 0.60), 0.3, 0.85)
M_GLASS = liquid("glass", (0.96, 0.98, 1.0), (0.45, 0.55, 0.65), -0.10); M_WATG = liquid("watg", (0.55, 0.80, 1.0), (0.4, 0.6, 0.9), 0.05)

world = bpy.data.worlds.new("w"); S.world = world; world.use_nodes = True
WBG = world.node_tree.nodes["Background"]; WBG.inputs[0].default_value = (0.30, 0.36, 0.48, 1); WBG.inputs[1].default_value = 0.45
S.view_settings.exposure = 0.55

# ---------- timing ----------
t2, t3, t4, t5, t6, t7 = (L[i]["start"] for i in range(2, 8)); tc = CARD_START; T_LOOP = tc + 0.45
C2, C3, C4, C5, C6 = t2 - 0.08, t3 - 0.08, t4 - 0.08, t5 - 0.08, t6 - 0.08

# ---------- street at night (hook) ----------
ST = empty("st")
box((0, 1.4, 1.8), (8, 0.1, 3.8), M_WALL, "hwall", ST); box((0, 0, -0.02), (8, 7, 0.04), M_GROUND, "ground", ST)
box((0.95, 1.34, 1.05), (0.80, 0.04, 2.1), M_DOOR, "door", ST); box((-1.10, 1.34, 1.55), (0.80, 0.04, 0.70), M_WIN, "window", ST)
box((-1.10, 1.32, 1.55), (0.04, 0.03, 0.70), M_DKG, "wbar", ST); box((-1.10, 1.32, 1.55), (0.80, 0.03, 0.04), M_DKG, "wbar", ST)
box((0.95, 1.10, 2.22), (1.10, 0.55, 0.05), M_DKG, "awning", ST)
for k in range(5): noshadow(box((-0.9 + 0.45 * k, -0.4 + 0.25 * (k % 3), 0.0005), (0.35, 0.22, 0.001), M_RAIN, "puddle", ST))

# ---------- dad (origin = soles, faces -y) ----------
DAD = empty("dad"); TOR = empty("tor", (0, 0, 0.90), DAD)
def el_(loc, sc, m, name, parent, seg=24): o = sphere(loc, 1.0, m, name, parent, seg); o.scale = sc; return o
el_((0, 0, 0.02), (0.150, 0.115, 0.12), M_PANTS, "pelvis", TOR)
el_((0, 0, 0.27), (0.178, 0.128, 0.285), M_SHIRT, "torso", TOR, 28)
cyl_between((-0.145, 0, 0.455), (0.145, 0, 0.455), 0.066, M_SHIRT, TOR, "shoulders", True, 16)
cyl_between((0, 0, 0.48), (0, 0, 0.58), 0.046, M_SKIN, TOR, "neck", False, 14)
HED = empty("hed", (0, 0, 0.675), TOR)
el_((0, 0, 0), (0.096, 0.106, 0.124), M_SKIN, "headd", HED, 28); el_((0, 0.030, 0.034), (0.104, 0.108, 0.106), M_HAIR, "hair", HED, 28)
for sx in (-1, 1):
    sphere((sx * 0.036, -0.098, 0.008), 0.0130, M_EYE, "eyed", HED, 12)
    cyl_between((sx * 0.016, -0.103, 0.036), (sx * 0.054, -0.094, 0.046), 0.0055, M_HAIR, HED, "brow", True, 8)   # worried brows
    el_((sx * 0.099, 0.0, -0.005), (0.014, 0.022, 0.030), M_SKIN, "ear", HED, 12)
    cyl_between((0, -0.112, -0.034), (sx * 0.036, -0.101, -0.044), 0.0095, M_HAIR, HED, "stache", True, 8)
sphere((0, -0.112, -0.014), 0.0165, M_SKIN, "nosed", HED, 12)
for k in range(5):
    a, b = -0.024 + k * 0.0096, -0.024 + (k + 1) * 0.0096; zf = lambda x: -0.080 - 9.0 * x * x            # frown
    cyl_between((a, -0.092, zf(a)), (b, -0.092, zf(b)), 0.0045, M_EYE, HED, "mouth", False, 6)
LEG, ARM = [], []
for sx in (-1, 1):
    h = empty("hip", (sx * 0.085, 0, 0), TOR); k = empty("knee", (0, 0, -0.42), h); LEG.append((h, k))
    cyl_between((0, 0, 0), (0, 0, -0.42), 0.064, M_PANTS, h, "thigh", True, 14)
    cyl_between((0, 0, 0), (0, 0, -0.40), 0.052, M_PANTS, k, "shin", True, 14); el_((0, -0.045, -0.435), (0.050, 0.115, 0.045), M_SHOE, "shoe", k, 16)
    s = empty("sh", (sx * 0.190, 0, 0.455), TOR); e = empty("el", (0, 0, -0.27), s); ARM.append((s, e))
    cyl_between((0, 0, 0), (0, 0, -0.27), 0.052, M_SHIRT, s, "slv", True, 14)
    cyl_between((0, 0, 0), (0, 0, -0.23), 0.036, M_SKIN, e, "farm", True, 14); el_((0, 0, -0.275), (0.036, 0.036, 0.048), M_SKIN, "handd", e, 14)
def jset(o, ax, ay, f): o.rotation_euler = (math.radians(ax), math.radians(ay), 0); o.keyframe_insert("rotation_euler", frame=f)
def pose(f, legs, arms, pz=0.90, lean=0.0):
    for i, ((h, k), (a, b, s)) in enumerate(zip(LEG, legs)): sx = -1 if i == 0 else 1; jset(h, -a + lean, -sx * s, f); jset(k, b, 0, f)
    for i, ((h, k), A) in enumerate(zip(ARM, arms)): sx = -1 if i == 0 else 1; a, b, s = A[:3]; jset(h, -a, -sx * s, f); jset(k, -b, -sx * (A[3] if len(A) > 3 else 0), f)
    TOR.location = (0, 0, pz); TOR.keyframe_insert("location", frame=f); jset(TOR, lean, 0, f)
WISP = [sphere((0, 0, 0), 1.0, M_HOT, "wisp", None, 12) for _ in range(14)]
for o in WISP: noshadow(o)
STEAM = [sphere((0, 0, 0), 1.0, M_STEAM, "steam", None, 14) for _ in range(16)]
for o in STEAM: noshadow(o)
RAIN = [(cyl_between((0, 0, 0), (0, 0, 0.22), 0.0035, M_RAIN, None, "rain", False, 6), random.uniform(-1.3, 1.3), random.uniform(-1.2, 1.0), random.random()) for _ in range(80)]
for o, *_ in RAIN: noshadow(o)

# ---------- your hand holding out a dry towel (E22) ----------
HAND = empty("hand"); TP = V((0.15, -2.30, 1.22))
box(tuple(TP), (0.24, 0.10, 0.09), M_TOWEL, "towel", HAND)
box(tuple(TP + V((0, -0.002, -0.07))), (0.22, 0.09, 0.06), M_TOWEL, "towel2", HAND)
PLM = TP + V((0.05, 0.0, -0.115)); el_(PLM, (0.075, 0.060, 0.024), M_SKIN2, "palm", HAND, 20)
for k in range(4):
    x = PLM.x - 0.055 + 0.032 * k; p0 = V((x, PLM.y - 0.040, PLM.z)); p1 = V((x, TP.y - 0.058, TP.z - 0.05)); p2 = V((x, TP.y - 0.058, TP.z - 0.005))
    cyl_between(p0, p1, 0.0145, M_SKIN2, HAND, "fing", True, 12); cyl_between(p1, p2, 0.0130, M_SKIN2, HAND, "fing", True, 12)
FA0 = PLM + V((0.03, -0.01, -0.01)); FA1 = FA0 + V((0.30, -0.35, -0.45)); cyl_between(FA0, FA1, 0.034, M_SKIN2, HAND, "forearm", True, 18); cyl_between(FA0 + (FA1 - FA0) * 0.30, FA1, 0.050, M_SLEEVE, HAND, "cuff", True, 18)
AWAY = V((0.55, -0.10, -0.55))

# ---------- fabric cross-section (x = 20) ----------
MC = V((20, 0, 1.25)); MAC = empty("mac")
noshadow(box((20, 0.6, 1.40), (6, 0.05, 6), M_COLD, "mback", MAC))
box((20, 0.0, 0.93), (1.6, 0.9, 0.16), M_SKINL, "skinl", MAC)
FIB = []
for r in range(3):
    for c in range(8):
        x = 20 - 0.56 + 0.16 * c + (0.08 if r % 2 else 0); z = 1.11 + 0.135 * r
        if x > 20.62: continue
        FIB.append(cyl((x, 0, z), 0.066, 0.30, M_FIB if (r + c) % 2 else M_FIB2, "fib", (math.radians(90), 0, 0), 20, MAC))
POCK = []
for r in range(2):
    for c in range(7):
        x = 20 - 0.48 + 0.16 * c + (0.08 if r % 2 else 0) - 0.08 * (r % 2) * 0 ; z = 1.11 + 0.0675 + 0.135 * r
        x = 20 - 0.56 + 0.16 * c + 0.08 if r == 0 else 20 - 0.56 + 0.16 * c + 0.08
        xs = x if r == 0 else x
        POCK.append((sphere((xs, -0.16, z), 1.0, M_AIR, "air", None, 16), V((xs, -0.16, z))))
for o, _ in POCK: noshadow(o)
WFILL = empty("wfill", (20, 0.0, 1.03)); noshadow(box((0, 0, 0.5), (1.32, 0.28, 1.0), M_WAT, "wbox", WFILL))   # local unit box, scaled in z
DOTS = [(sphere((0, 0, 0), 1.0, M_HOT, "dot", None, 10), random.uniform(-0.55, 0.55), random.random()) for _ in range(22)]
for o, *_ in DOTS: noshadow(o)
L_AIR = label("STILL AIR", (20, -0.35, 1.56), 0.085, M_WHITE); L_WAT = label("WATER", (20, -0.35, 1.56), 0.085, M_BLU)
L_X = label("≈ 23× AIR", (20, -0.35, 1.56), 0.095, M_AMB); L_SK = label("WARM SKIN", (20, -0.50, 0.80), 0.060, M_WHITE)

# ---------- table set (x = 40): glass + wet shirt + clock ----------
TB = empty("tb"); TZ = 0.95
box((40, 0.55, 1.4), (4, 0.06, 3.2), M_KWALL, "kwall", TB); box((40, 0, -0.02), (4, 3, 0.04), M_GROUND, "kfloor", TB)
box((40, 0.0, TZ - 0.02), (1.3, 0.70, 0.04), M_TOP, "table", TB); box((40, 0.0, (TZ - 0.04) / 2), (1.15, 0.55, TZ - 0.04), M_DKG, "tcab", TB)
GP = V((39.84, -0.10, TZ)); GH = 0.17; GR = 0.058
g = open_cyl((0, 0, GH / 2), GR, GH, M_GLASS, "glass", 0.004, 36); g.location = GP + V((0, 0, GH / 2)); g.parent = TB; noshadow(g)
GW = empty("gw", GP + V((0, 0, 0.006))); noshadow(cyl((0, 0, 0.5), GR * 0.90, 1.0, M_WAT, "gwat", verts=32, parent=GW))
SP = V((40.13, -0.06, TZ))
box(tuple(SP + V((0, 0, 0.025))), (0.24, 0.22, 0.05), M_SHIRT, "fshirt", TB); box(tuple(SP + V((0, -0.06, 0.055))), (0.20, 0.08, 0.012), M_SHIRT, "fcollar", TB)
CLK = empty("clk", (40.0, 0.50, 1.30))
cyl((0, -0.01, 0), 0.125, 0.03, M_DKG, "crim", (math.radians(90), 0, 0), 40, CLK); cyl((0, -0.02, 0), 0.112, 0.03, M_FACE, "cface", (math.radians(90), 0, 0), 40, CLK)
for k in range(12):
    a = math.radians(30 * k); sphere((0.094 * math.sin(a), -0.037, 0.094 * math.cos(a)), 0.0065, M_EYE, "tick", CLK, 8)
HH = empty("hh", (0, 0, 0), CLK); MH = empty("mh", (0, 0, 0), CLK)
cyl_between((0, -0.040, 0), (0, -0.040, 0.058), 0.0065, M_EYE, HH, "hhand", True, 8); cyl_between((0, -0.046, 0), (0, -0.046, 0.088), 0.004, M_EYE, MH, "mhand", True, 8)
L_ML = label("250 ML", (39.84, -0.30, 1.19), 0.050, M_WHITE); L_2H = label("UP TO ≈ 2 h", (40.0, -0.22, 1.13), 0.042, M_AMB)
def plate(o):
    bpy.context.view_layer.update(); bb = [V(c) for c in o.bound_box]; x0, x1 = min(b.x for b in bb), max(b.x for b in bb); y0, y1 = min(b.y for b in bb), max(b.y for b in bb); p = o.data.size * 0.30
    noshadow(box(((x0 + x1) / 2, (y0 + y1) / 2, -0.012), (x1 - x0 + 2 * p, y1 - y0 + 2 * p, 0.004), M_PLATE, "plate", o))
for o in (L_AIR, L_WAT, L_X, L_SK, L_ML, L_2H): plate(o)

# ---------- lights ----------
def area(name, loc, rot, e, size, col):
    o = bpy.data.objects.new(name, bpy.data.lights.new(name, "AREA")); o.data.energy = e; o.data.size = size; o.data.color = col
    o.location = loc; o.rotation_euler = [math.radians(a) for a in rot]; S.collection.objects.link(o); return o
area("key", (-1.6, -2.6, 3.0), (50, 0, -35), 150, 1.6, (0.80, 0.88, 1.0)); area("fill", (1.9, -2.9, 1.5), (82, 0, 35), 45, 1.8, (1.0, 0.80, 0.60))
area("rim", (0.6, 1.0, 2.6), (-40, 0, 160), 60, 1.0, (0.7, 0.85, 1.0))
area("mkey", (19.2, -2.0, 2.8), (50, 0, -22), 50, 1.6, (1.0, 0.92, 0.88))
area("tkey", (39.2, -2.0, 2.6), (50, 0, -25), 120, 1.6, (1.0, 0.90, 0.78)); area("tfill", (41.2, -2.0, 1.6), (80, 0, 30), 35, 1.6, (0.8, 0.88, 1.0))

# ---------- animation ----------
DX = -0.16
for f in range(0, N + 1):
    t = f / FPS
    hook = t < C2 or t >= T_LOOP; th = t if t < C2 else t - DUR
    dry = C2 <= t < C3; flood = C3 <= t < C4; fast = C4 <= t < C5; drying = C5 <= t < C6; table = C6 <= t < T_LOOP
    street = hook or drying; macro = dry or flood or fast
    vis(ST, street, f); vis(DAD, street, f)
    DAD.location = (DX, 0, 0); DAD.keyframe_insert("location", frame=f)
    sh = 1.6 * math.sin(t * 47) * (1 if street else 0)                    # shiver
    pose(f, [(0, 0, 3), (0, 0, 3)], [(22 + sh, 95, 22, 40), (22 - sh, 95, 22, 40)], 0.90, 2.0 + 0.4 * math.sin(t * 31))
    # rain (hook only)
    for o, x, y, ph in RAIN:
        z = 3.0 - ((ph + 1.9 * t) % 1.0) * 3.2; o.location = (x, y, z); o.keyframe_insert("location", frame=f); vis(o, hook, f)
    # heat wisps leave the chest (hook) / steam (drying)
    for k, o in enumerate(WISP):
        q = ((th if hook else t) * 0.75 + k / 14) % 1.0; sx = (k % 4 - 1.5) * 0.07
        p = V((DX + sx * (1 + 3.0 * q) + 0.10 * q * math.sin(k), -0.16 - 0.45 * q, 1.02 + 0.08 * (k % 3) + 0.30 * q))
        o.location = p; o.keyframe_insert("location", frame=f); vis(o, hook, f, (0.022 * math.sin(math.pi * q) + 0.002,) * 3)
    for k, o in enumerate(STEAM):
        q = ((t - C5) * 0.9 + k / 16) % 1.0; sx = (k % 5 - 2) * 0.07
        p = V((DX + sx * (1 + 2.2 * q) + 0.05 * math.sin(4 * q + k), -0.20 - 0.10 * q, 0.98 + 0.07 * (k % 4) + 0.42 * q))
        if table: p = SP + V(((k % 5 - 2) * 0.04 + 0.04 * math.sin(4 * q + k), -0.02, 0.07 + 0.42 * q))
        o.location = p; o.keyframe_insert("location", frame=f); vis(o, drying or table, f, ((0.042 if drying else 0.026) * (0.4 + q) * math.sin(math.pi * q) ** 0.5 + 0.001,) * 3)
    # hand + towel
    off = AWAY * (1 - smooth((t - T_LOOP) / (DUR - 0.12 - T_LOOP))) if t >= T_LOOP else AWAY * smooth((t - 1.75) / 0.30)
    HAND.location = off; HAND.keyframe_insert("location", frame=f); vis(HAND, hook, f)
    # macro
    vis(MAC, macro, f)
    wl = 0.0 if dry else (smooth((t - C3 - 0.15) / 1.0) if flood else 1.0)
    WFILL.scale = (1, 1, max(0.001, 0.42 * wl)); WFILL.keyframe_insert("scale", frame=f); vis(WFILL, (flood or fast), f, (1, 1, max(0.001, 0.42 * wl)))
    for k, (o, p) in enumerate(POCK):
        s = 0.047 * (1 - smooth((t - C3 - 0.10 - 0.04 * (k % 7)) / 0.6)) if not dry else 0.047 * (1 + 0.06 * math.sin(t * 6 + k))
        o.location = p; o.keyframe_insert("location", frame=f); vis(o, macro and s > 0.002, f, (max(s, 0.0001),) * 3)
    for k, (o, x, ph) in enumerate(DOTS):
        if fast: q = ((t - C4) * 1.6 + ph) % 1.0; z = 1.00 + 0.95 * q; sc = 0.020
        else: q = ((t - C2) * 0.45 + ph) % 1.0; z = 1.00 + 0.22 * q; sc = 0.020 * (1 - q) ** 0.7
        o.location = (20 + x, -0.32, z); o.keyframe_insert("location", frame=f); vis(o, macro and k < (22 if fast else 10), f, (max(sc, 0.0001),) * 3)
    vis(L_AIR, dry, f); vis(L_WAT, flood, f); vis(L_X, fast and t >= t4 + 0.9, f); vis(L_SK, False, f)
    # table
    vis(TB, table, f); vis(CLK, table, f)
    lev = 0.86 - 0.80 * smooth((t - t6 - 0.3) / 2.6) if table else 0.86
    GW.scale = (1, 1, max(0.002, GH * lev)); GW.keyframe_insert("scale", frame=f); vis(GW, table, f, (1, 1, max(0.002, GH * lev)))
    hrs = 10.0 + 2.0 * smooth((t - t7 - 0.1) / 1.5) if table else 10.0
    HH.rotation_euler = (0, math.radians(30 * hrs), 0); MH.rotation_euler = (0, math.radians(360 * (hrs % 1.0)), 0); HH.keyframe_insert("rotation_euler", frame=f); MH.keyframe_insert("rotation_euler", frame=f)
    vis(L_ML, table and t < t7 + 0.1, f); vis(L_2H, table and t >= t7 + 0.55, f)

# ---------- camera ----------
cam = bpy.data.objects.new("cam", bpy.data.cameras.new("cam")); S.collection.objects.link(cam); S.camera = cam
cam.data.sensor_fit = "VERTICAL"; cam.data.sensor_height = 24; cam.data.clip_end = 60; cam.data.clip_start = 0.05; cam.data.lens = 35
tgt = empty("tgt"); c = cam.constraints.new("TRACK_TO"); c.target = tgt; c.track_axis = "TRACK_NEGATIVE_Z"; c.up_axis = "UP_Y"
def shot(x, zc, height, lift=0.12, y=0.0): return (V((x, y - height / 0.6857, zc + lift)), V((x, y, zc)))
H0, H1 = shot(0.0, 1.20, 2.50), shot(0.0, 1.22, 2.40)
A0, A1 = shot(20, 1.26, 1.95, 0.0), shot(20, 1.26, 1.85, 0.0)
D0, D1 = shot(-0.12, 1.38, 1.95), shot(-0.12, 1.40, 1.85)
T0, T1 = shot(40.0, 1.10, 1.30, 0.10), shot(40.0, 1.10, 1.24, 0.10)
SEG = [(0.0, C2, H0, H1), (C2, C3, A0, A1), (C3, C5, A1, A0), (C5, C6, D0, D1), (C6, T_LOOP, T0, T1), (T_LOOP, DUR + 0.01, H0, H0)]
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
