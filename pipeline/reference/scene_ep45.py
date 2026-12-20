"""The Impossible Lab #45 - cold alone can't give you colds (N2, W-lane, E29 care-stake r1).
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

# ================= episode 45: cold alone can't give you colds (N2, W-lane, E29 r1) =================
# Hook: dad in the snow, cold but healthy, "NO VIRUS, NO COLD"; YOUR hand holds out a scarf (E22).
# L2: virus zoo (200+ kinds). L3: living room, family on a sofa, viruses drift between them, snow outside.
# L4: nose-lining macro, blue antiviral vesicles stream out to meet red viruses. L5a: thermometer 37 -> 32 C, lining chills blue.
# L5b: almost half the vesicles vanish (-42 %), viruses reach the wall. L6: dad wears the scarf, "HALF RIGHT". Loop to the hook framing.
M_WALL = mat("wall", (0.16, 0.20, 0.26), 0.85); M_SNOW = noise_mat("snow", (0.80, 0.85, 0.95), (0.62, 0.70, 0.84), 25, 0.7)
M_DOOR = mat("door", (0.35, 0.12, 0.06), 0.6); M_WIN = mat("win", (1.0, 0.7, 0.35), 0.5, 0, (1.0, 0.62, 0.25), 2.2)
M_SKIN = mat("skin", (0.62, 0.40, 0.27), 0.55); M_SKIN2 = mat("skin2", (0.50, 0.30, 0.19), 0.55)
M_SHIRT = mat("shirt", (0.08, 0.30, 0.22), 0.7); M_SHIRT2 = mat("shirt2", (0.55, 0.20, 0.32), 0.7); M_SHIRT3 = mat("shirt3", (0.70, 0.55, 0.15), 0.7)
M_PANTS = mat("pants", (0.16, 0.14, 0.12), 0.8); M_SHOE = mat("shoe", (0.08, 0.06, 0.05), 0.5)
M_HAIR = mat("hair", (0.10, 0.08, 0.07), 0.25); M_EYE = mat("eye", (0.02, 0.02, 0.02), 0.3); M_SLEEVE = mat("sleeve", (0.62, 0.20, 0.10), 0.7)
M_SCARF = noise_mat("scarf", (0.85, 0.06, 0.05), (0.55, 0.02, 0.03), 40, 0.95)
M_FLAKE = mat("flake", (0.95, 0.97, 1.0), 0.4, 0, (0.9, 0.95, 1.0), 0.8)
M_VG = mat("vg", (0.10, 0.75, 0.25), 0.5, 0, (0.05, 0.6, 0.15), 0.35); M_VR = mat("vr", (0.95, 0.12, 0.06), 0.5, 0, (0.9, 0.08, 0.02), 0.35)
M_VP = mat("vp", (0.55, 0.20, 0.95), 0.5, 0, (0.45, 0.1, 0.9), 0.35); M_SPK = mat("spk", (0.95, 0.85, 0.55), 0.5)
M_TIS = noise_mat("tis", (0.85, 0.36, 0.38), (0.62, 0.20, 0.24), 14, 0.45); M_TISC = noise_mat("tisc", (0.45, 0.50, 0.75), (0.28, 0.32, 0.55), 14, 0.45)
M_VES = mat("ves", (0.25, 0.65, 1.0), 0.3, 0, (0.15, 0.55, 1.0), 1.2)
M_COLD = mat("cold", (0.02, 0.05, 0.12), 0.9)
M_WHITE = mat("lblw", (1, 1, 1), 0.4, 0, (1, 1, 1), 2.5); M_AMB = mat("lbla", (1.0, 0.36, 0.01), 0.4, 0, (1.0, 0.30, 0.0), 1.0)
M_BLU = mat("lblb", (0.4, 0.7, 1.0), 0.4, 0, (0.35, 0.70, 1.0), 2.0); M_GRN = mat("lblg", (0.3, 1.0, 0.4), 0.4, 0, (0.2, 1.0, 0.3), 1.5)
M_PLATE = mat("plate", (0.012, 0.016, 0.028), 0.9); M_DKG = mat("dkg", (0.03, 0.035, 0.045), 0.5)
M_KWALL = mat("kwall", (0.42, 0.36, 0.30), 0.85); M_SOFA = mat("sofa", (0.20, 0.28, 0.45), 0.8); M_FLOOR = mat("floor", (0.30, 0.20, 0.12), 0.5)
M_NWIN = mat("nwin", (0.10, 0.18, 0.40), 0.5, 0, (0.08, 0.16, 0.45), 1.0); M_LAMP = mat("lamp", (1.0, 0.8, 0.5), 0.5, 0, (1.0, 0.7, 0.35), 3.0)
M_GLASS = liquid("glass", (0.96, 0.98, 1.0), (0.45, 0.55, 0.65), -0.10); M_MERC = mat("merc", (0.9, 0.05, 0.03), 0.3, 0, (0.9, 0.05, 0.02), 1.2)

world = bpy.data.worlds.new("w"); S.world = world; world.use_nodes = True
WBG = world.node_tree.nodes["Background"]; WBG.inputs[0].default_value = (0.30, 0.36, 0.48, 1); WBG.inputs[1].default_value = 0.45
S.view_settings.exposure = 0.55

# ---------- timing ----------
t2, t3, t4, t5, t6 = (L[i]["start"] for i in range(2, 7)); tc = CARD_START; T_LOOP = tc + 0.45
C2, C3, C4, C5, C6 = t2 - 0.08, t3 - 0.08, t4 - 0.08, t5 - 0.08, t6 - 0.08
T5B = t5 + 1.75   # "cut almost half its virus fighters"

# ---------- snowy street (hook + L6) ----------
ST = empty("st")
box((0, 1.4, 1.8), (8, 0.1, 3.8), M_WALL, "hwall", ST); box((0, 0, -0.02), (8, 7, 0.04), M_SNOW, "ground", ST)
box((0.95, 1.34, 1.05), (0.80, 0.04, 2.1), M_DOOR, "door", ST); box((-1.10, 1.34, 1.55), (0.80, 0.04, 0.70), M_WIN, "window", ST)
box((-1.10, 1.32, 1.55), (0.04, 0.03, 0.70), M_DKG, "wbar", ST); box((-1.10, 1.32, 1.55), (0.80, 0.03, 0.04), M_DKG, "wbar", ST)
box((0.95, 1.10, 2.22), (1.10, 0.55, 0.05), M_DKG, "awning", ST); box((0.95, 1.10, 2.26), (1.10, 0.55, 0.04), M_SNOW, "awsnow", ST)
for k in range(4): box((-1.6 + 0.9 * k, 1.30, 0.06), (0.7, 0.15, 0.12), M_SNOW, "drift", ST)

# ---------- dad (origin = soles, faces -y) ----------
def el_(loc, sc, m, name, parent, seg=24): o = sphere(loc, 1.0, m, name, parent, seg); o.scale = sc; return o
DAD = empty("dad"); TOR = empty("tor", (0, 0, 0.90), DAD)
el_((0, 0, 0.02), (0.150, 0.115, 0.12), M_PANTS, "pelvis", TOR)
el_((0, 0, 0.27), (0.178, 0.128, 0.285), M_SHIRT, "torso", TOR, 28)
cyl_between((-0.145, 0, 0.455), (0.145, 0, 0.455), 0.066, M_SHIRT, TOR, "shoulders", True, 16)
cyl_between((0, 0, 0.48), (0, 0, 0.58), 0.046, M_SKIN, TOR, "neck", False, 14)
HED = empty("hed", (0, 0, 0.675), TOR)
el_((0, 0, 0), (0.096, 0.106, 0.124), M_SKIN, "headd", HED, 28); el_((0, 0.030, 0.034), (0.104, 0.108, 0.106), M_HAIR, "hair", HED, 28)
for sx in (-1, 1):
    sphere((sx * 0.036, -0.098, 0.008), 0.0130, M_EYE, "eyed", HED, 12)
    cyl_between((sx * 0.018, -0.103, 0.040), (sx * 0.054, -0.096, 0.040), 0.0055, M_HAIR, HED, "brow", True, 8)
    el_((sx * 0.099, 0.0, -0.005), (0.014, 0.022, 0.030), M_SKIN, "ear", HED, 12)
    cyl_between((0, -0.112, -0.034), (sx * 0.036, -0.101, -0.044), 0.0095, M_HAIR, HED, "stache", True, 8)
NOSE = sphere((0, -0.112, -0.014), 0.0165, mat("nosered", (0.80, 0.30, 0.25), 0.5), "nosed", HED, 12)
for k in range(5):
    a, b = -0.024 + k * 0.0096, -0.024 + (k + 1) * 0.0096; zf = lambda x: -0.078 + 9.0 * x * x   # smile
    cyl_between((a, -0.092, zf(a) - 0.006), (b, -0.092, zf(b) - 0.006), 0.0045, M_EYE, HED, "mouth", False, 6)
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
# scarf worn in L6 (child of the torso)
SCARF = empty("scarf", (0, 0, 0.50), TOR)
bpy.ops.mesh.primitive_torus_add(major_radius=0.070, minor_radius=0.032, location=(0, 0, 0)); o = bpy.context.object; o.name = "scarfring"; bpy.ops.object.shade_smooth(); link(o, M_SCARF, SCARF)
box((0.05, -0.085, -0.16), (0.07, 0.025, 0.26), M_SCARF, "scarftail", SCARF)
FLAKES = [(sphere((0, 0, 0), 1.0, M_FLAKE, "flake", None, 8), random.uniform(-1.4, 1.4), random.uniform(-1.3, 1.0), random.random(), random.uniform(0.008, 0.016)) for _ in range(70)]
for o, *_ in FLAKES: noshadow(o)
BREATH = [sphere((0, 0, 0), 1.0, alpha(mat("breath", (0.95, 0.97, 1.0), 0.6, 0, (0.95, 0.97, 1.0), 0.4), 0.18), "breath", None, 12) for _ in range(6)]
for o in BREATH: noshadow(o)

# ---------- your hand holding out a scarf (E22) ----------
HAND = empty("hand"); TP = V((0.15, -2.30, 1.22))
box(tuple(TP + V((0, 0, -0.01))), (0.22, 0.09, 0.05), M_SCARF, "hscarf", HAND); box(tuple(TP + V((0, -0.002, -0.06))), (0.21, 0.085, 0.05), M_SCARF, "hscarf2", HAND)
PLM = TP + V((0.05, 0.0, -0.115)); el_(PLM, (0.075, 0.060, 0.024), M_SKIN2, "palm", HAND, 20)
for k in range(4):
    x = PLM.x - 0.055 + 0.032 * k; p0 = V((x, PLM.y - 0.040, PLM.z)); p1 = V((x, TP.y - 0.058, TP.z - 0.05)); p2 = V((x, TP.y - 0.058, TP.z - 0.005))
    cyl_between(p0, p1, 0.0145, M_SKIN2, HAND, "fing", True, 12); cyl_between(p1, p2, 0.0130, M_SKIN2, HAND, "fing", True, 12)
FA0 = PLM + V((0.03, -0.01, -0.01)); FA1 = FA0 + V((0.30, -0.35, -0.45)); cyl_between(FA0, FA1, 0.034, M_SKIN2, HAND, "forearm", True, 18); cyl_between(FA0 + (FA1 - FA0) * 0.30, FA1, 0.050, M_SLEEVE, HAND, "cuff", True, 18)
AWAY = V((0.55, -0.10, -0.55))

# ---------- virus meshes (one joined mesh per colour, instanced by copy) ----------
def fib(n):
    pts = []
    for i in range(n):
        y = 1 - 2 * (i + 0.5) / n; r = math.sqrt(1 - y * y); a = i * 2.39996
        pts.append(V((r * math.cos(a), y, r * math.sin(a))))
    return pts
def virus_mesh(name, mb):
    bpy.ops.object.select_all(action="DESELECT")
    core = sphere((0, 0, 0), 1.0, mb, name, None, 20); parts = [core]
    for p in fib(26):
        parts.append(cyl_between(p * 0.95, p * 1.32, 0.07, M_SPK, None, "spk", False, 6))
        parts.append(sphere(p * 1.36, 0.13, M_SPK, "tip", None, 8))
    bpy.ops.object.select_all(action="DESELECT")
    for o in parts: o.select_set(True)
    bpy.context.view_layer.objects.active = core; bpy.ops.object.join(); return core
VMESH = [virus_mesh("vg", M_VG), virus_mesh("vr", M_VR), virus_mesh("vp", M_VP)]
for o in VMESH: o.location = (0, 0, -50)
def vcopy(i, name="vir"):
    o = VMESH[i % 3].copy(); o.name = name; S.collection.objects.link(o); return o

# ---------- virus zoo (x = 20) ----------
VZ = empty("vz"); noshadow(box((20, 1.2, 1.3), (6, 0.05, 6), M_COLD, "vback", VZ))
ZOO = []
for k in range(19):
    i = k % 3; r = 0.05 + 0.03 * random.random() if k else 0.16
    p = V((20, 0, 1.05)) if k == 0 else V((20 + random.uniform(-0.62, 0.62), random.uniform(-0.1, 0.6), 1.06 + random.uniform(-0.38, 0.36)))
    o = vcopy(1 if k == 0 else i, "zoo"); ZOO.append((o, p, r, random.uniform(0, 6.28)))
L_200 = label("200+ KINDS", (20, -0.35, 1.58), 0.085, M_AMB); L_RH = label("RHINOVIRUS", (20, -0.35, 0.80), 0.050, M_WHITE)

# ---------- living room (x = 40) ----------
LR = empty("lr")
box((40, 0.75, 1.5), (4, 0.06, 3.0), M_KWALL, "lwall", LR); box((40, 0, -0.02), (4, 3, 0.04), M_FLOOR, "lfloor", LR)
box((40.75, 0.70, 1.45), (0.60, 0.04, 0.55), M_NWIN, "lwin", LR); box((40.75, 0.68, 1.45), (0.03, 0.03, 0.55), M_DKG, "lwb", LR); box((40.75, 0.68, 1.45), (0.60, 0.03, 0.03), M_DKG, "lwb", LR)
for k in range(10): sphere((40.50 + 0.5 * random.random(), 0.66, 1.20 + 0.5 * random.random()), 0.010, M_FLAKE, "wflake", LR, 6)
box((40, 0.42, 0.25), (1.50, 0.40, 0.50), M_SOFA, "sofab", LR); box((40, 0.62, 0.62), (1.50, 0.12, 0.55), M_SOFA, "sofabk", LR)
for sx in (-1, 1): box((40 + sx * 0.80, 0.40, 0.42), (0.12, 0.46, 0.34), M_SOFA, "arm", LR)
cyl((39.05, 0.45, 0.75), 0.015, 1.5, M_DKG, "lampst", parent=LR); sphere((39.05, 0.45, 1.55), 0.12, M_LAMP, "lampsh", LR, 16)
PEOPLE = []
for k, (x, m, hc) in enumerate([(39.55, M_SHIRT2, M_HAIR), (40.0, M_SHIRT, M_HAIR), (40.45, M_SHIRT3, mat("hair2", (0.45, 0.28, 0.12), 0.3))]):
    P = empty("pp", (x, 0.30, 0.50), LR)
    el_((0, 0, 0.26), (0.16, 0.12, 0.26), m, "ptor", P, 20); el_((0, 0, 0.64), (0.10, 0.11, 0.12), M_SKIN if k != 2 else M_SKIN2, "phead", P, 20)
    el_((0, 0.03, 0.68), (0.106, 0.112, 0.105), hc, "phair", P, 20)
    for sx in (-1, 1):
        sphere((sx * 0.036, -0.10, 0.645), 0.012, M_EYE, "peye", P, 8)
        cyl_between((sx * 0.08, -0.02, 0.0), (sx * 0.08, -0.36, 0.0), 0.055, M_PANTS, P, "pleg", True, 10)
        cyl_between((sx * 0.08, -0.36, 0.0), (sx * 0.08, -0.38, -0.42), 0.045, M_PANTS, P, "pshin", True, 10)
    PEOPLE.append(P)
DRIFT = [(vcopy(k, "drift"), random.random(), k) for k in range(9)]
L_IN = label("SHARED AIR", (40, -0.30, 1.40), 0.075, M_WHITE)

# ---------- nose lining macro (x = 60) ----------
NZ = empty("nz"); noshadow(box((60, 1.0, 1.3), (6, 0.05, 6), M_COLD, "nback", NZ))
TIS = box((59.45, 0.2, 1.25), (0.50, 0.8, 2.2), M_TIS, "tis", NZ); TISC = box((59.45, 0.2, 1.25), (0.50, 0.8, 2.2), M_TISC, "tisc", NZ)
for k in range(7): sphere((59.70, 0.0, 0.70 + 0.18 * k), 0.06, M_TIS, "bump", NZ, 12)
VES = [(sphere((0, 0, 0), 1.0, M_VES, "ves", None, 10), random.uniform(0.66, 1.44), random.random(), k) for k in range(40)]
for o, *_ in VES: noshadow(o)
NV = [(vcopy(1, "nv"), 0.72 + 0.135 * k, random.random()) for k in range(6)]
TH = empty("th", (60.48, -0.10, 1.05))
o = open_cyl((0, 0, 0.0), 0.030, 0.62, M_GLASS, "tube", 0.004, 24); o.location = (60.48, -0.10, 1.05); o.parent = TH; noshadow(o)
sphere((60.48, -0.10, 0.73), 0.045, M_MERC, "bulb", TH, 16)
COL = empty("col", (60.48, -0.10, 0.75)); cyl((0, 0, 0.5), 0.016, 1.0, M_MERC, "colm", verts=16, parent=COL)
L_FIGHT = label("VIRUS FIGHTERS", (60.0, -0.45, 1.60), 0.060, M_BLU)
L_37 = label("NOSE 37 °C", (60.0, -0.45, 1.60), 0.060, M_WHITE); L_32 = label("NOSE 32 °C", (60.0, -0.45, 1.60), 0.060, M_BLU)
L_42 = label("−42 %", (60.05, -0.45, 1.60), 0.090, M_AMB)
L_HALF = label("HALF RIGHT", (0.24, -0.45, 1.56), 0.055, M_AMB); L_NOV = label("NO VIRUS = NO COLD", (-0.62, -0.45, 1.52), 0.060, M_GRN)
def plate(o):
    bpy.context.view_layer.update(); bb = [V(c) for c in o.bound_box]; x0, x1 = min(b.x for b in bb), max(b.x for b in bb); y0, y1 = min(b.y for b in bb), max(b.y for b in bb); p = o.data.size * 0.30
    noshadow(box(((x0 + x1) / 2, (y0 + y1) / 2, -0.012), (x1 - x0 + 2 * p, y1 - y0 + 2 * p, 0.004), M_PLATE, "plate", o))
for o in (L_200, L_RH, L_IN, L_FIGHT, L_37, L_32, L_42, L_HALF, L_NOV): plate(o)

# ---------- lights ----------
def area(name, loc, rot, e, size, col):
    o = bpy.data.objects.new(name, bpy.data.lights.new(name, "AREA")); o.data.energy = e; o.data.size = size; o.data.color = col
    o.location = loc; o.rotation_euler = [math.radians(a) for a in rot]; S.collection.objects.link(o); return o
area("key", (-1.6, -2.6, 3.0), (50, 0, -35), 170, 1.6, (0.85, 0.90, 1.0)); area("fill", (1.9, -2.9, 1.5), (82, 0, 35), 50, 1.8, (1.0, 0.82, 0.62))
area("rim", (0.6, 1.0, 2.6), (-40, 0, 160), 60, 1.0, (0.7, 0.85, 1.0))
area("vkey", (19.2, -2.0, 2.8), (50, 0, -22), 70, 1.6, (1.0, 0.95, 0.90))
area("lkey", (39.2, -2.2, 2.6), (55, 0, -25), 140, 1.8, (1.0, 0.88, 0.72)); area("lfill", (41.2, -2.0, 1.4), (80, 0, 30), 40, 1.6, (0.8, 0.88, 1.0))
area("nkey", (59.4, -2.0, 2.6), (50, 0, -15), 70, 1.6, (1.0, 0.95, 0.92))

# ---------- animation ----------
DX = -0.10
for f in range(0, N + 1):
    t = f / FPS
    hook = t < C2 or t >= T_LOOP; th = t if t < C2 else t - DUR
    zoo = C2 <= t < C3; room = C3 <= t < C4; nose = C4 <= t < C6; half = C6 <= t < T_LOOP
    street = hook or half
    vis(ST, street, f); vis(DAD, street, f); vis(SCARF, half, f)
    DAD.location = (DX, 0, 0); DAD.keyframe_insert("location", frame=f)
    sh = 1.2 * math.sin(t * 47) * (1 if hook else 0)
    if half: pose(f, [(0, 0, 3), (0, 0, 3)], [(8, 10, 10), (8, 10, 10)], 0.90, 0.0)
    else: pose(f, [(0, 0, 3), (0, 0, 3)], [(22 + sh, 95, 22, 40), (22 - sh, 95, 22, 40)], 0.90, 1.5)
    for o, x, y, ph, r in FLAKES:
        z = 3.0 - ((ph + 0.32 * t) % 1.0) * 3.2; o.location = (x + 0.06 * math.sin(2 * t + ph * 9), y, z); o.keyframe_insert("location", frame=f); vis(o, street, f, (r,) * 3)
    for k, o in enumerate(BREATH):
        q = ((th if hook else t) * 0.9 + k / 6) % 1.0
        o.location = (DX + 0.01 * k, -0.17 - 0.16 * q, 1.50 + 0.05 * q); o.keyframe_insert("location", frame=f); vis(o, False, f, (0.006 + 0.018 * q,) * 3)
    off = AWAY * (1 - smooth((t - T_LOOP) / (DUR - 0.12 - T_LOOP))) if t >= T_LOOP else AWAY * smooth((t - 1.75) / 0.30)
    HAND.location = off; HAND.keyframe_insert("location", frame=f); vis(HAND, hook, f)
    vis(L_NOV, False, f); vis(L_HALF, half and t6 + 1.05 <= t < tc, f)
    # virus zoo
    vis(VZ, zoo, f)
    for k, (o, p, r, ph) in enumerate(ZOO):
        u = t - C2
        o.location = p + V((0.03 * math.sin(1.3 * u + ph), 0, 0.03 * math.cos(1.1 * u + ph))) if k else p
        o.rotation_euler = (0.6 * u + ph, 0.4 * u, 0); o.keyframe_insert("location", frame=f); o.keyframe_insert("rotation_euler", frame=f)
        vis(o, zoo and (k == 0 or u > 0.03 * k), f, (r,) * 3)
    vis(L_200, zoo and t >= t2 + 0.4, f); vis(L_RH, zoo, f)
    # living room
    vis(LR, room, f)
    for o, ph, k in DRIFT:
        q = ((t - C3) * 0.35 + ph) % 1.0; x = 39.45 + 1.1 * q
        o.location = (x, 0.12, 1.22 + 0.10 * math.sin(6.28 * q * 2 + k)); o.rotation_euler = (t * 0.8 + k, t * 0.5, 0)
        o.keyframe_insert("location", frame=f); o.keyframe_insert("rotation_euler", frame=f); vis(o, room, f, (0.028,) * 3)
    vis(L_IN, room and t >= t3 + 0.3, f)
    # nose
    vis(NZ, nose, f); vis(TH, False, f)
    chill = smooth((t - t5 - 0.25) / 1.2) if nose else 0.0
    vis(TIS, nose and chill < 0.5, f); vis(TISC, nose and chill >= 0.5, f)
    COL.scale = (1, 1, max(0.002, 0.50 - 0.18 * chill)); COL.keyframe_insert("scale", frame=f); vis(COL, False, f, (1, 1, max(0.002, 0.50 - 0.18 * chill)))
    cut = nose and t >= T5B
    for o, zz, ph, k in VES:
        q = ((t - C4) * 0.55 + ph) % 1.0; x = 59.72 + 0.62 * q
        o.location = (x, -0.05 + 0.08 * math.sin(k), zz + 0.04 * math.sin(6 * q + k)); o.keyframe_insert("location", frame=f)
        gone = cut and (k % 12) in (0, 2, 4, 6, 9) and smooth((t - T5B - 0.02 * k) / 0.25) > 0.5   # 5 of 12 = 42 %
        vis(o, nose and not gone, f, (0.022 * math.sin(math.pi * q) ** 0.4 + 0.001,) * 3)
    for o, zz, ph in NV:
        reach = 0.30 if not cut else 0.30 - 0.22 * smooth((t - T5B) / 1.2)
        x = 59.72 + reach + 0.36 + 0.05 * math.sin(2 * t + ph * 6); o.location = (x, -0.05, zz); o.rotation_euler = (t + ph, t * 0.7, 0)
        o.keyframe_insert("location", frame=f); o.keyframe_insert("rotation_euler", frame=f); vis(o, nose, f, (0.045,) * 3)
    vis(L_FIGHT, nose and t < t5, f); vis(L_37, nose and t5 <= t < t5 + 0.6, f); vis(L_32, nose and t5 + 0.6 <= t < T5B + 0.3, f); vis(L_42, cut and t >= T5B + 0.3, f)

# ---------- camera ----------
cam = bpy.data.objects.new("cam", bpy.data.cameras.new("cam")); S.collection.objects.link(cam); S.camera = cam
cam.data.sensor_fit = "VERTICAL"; cam.data.sensor_height = 24; cam.data.clip_end = 60; cam.data.clip_start = 0.05; cam.data.lens = 35
tgt = empty("tgt"); c = cam.constraints.new("TRACK_TO"); c.target = tgt; c.track_axis = "TRACK_NEGATIVE_Z"; c.up_axis = "UP_Y"
def shot(x, zc, height, lift=0.12, y=0.0): return (V((x, y - height / 0.6857, zc + lift)), V((x, y, zc)))
H0, H1 = shot(0.0, 1.20, 2.50), shot(0.0, 1.22, 2.40)
Z0, Z1 = shot(20, 1.25, 1.95, 0.0), shot(20, 1.25, 1.75, 0.0)
R0, R1 = shot(40.0, 1.00, 2.10, 0.15), shot(40.0, 1.00, 1.95, 0.15)
N0, N1 = shot(60.0, 1.25, 1.95, 0.0), shot(60.0, 1.25, 1.80, 0.0)
D0, D1 = shot(-0.10, 1.30, 2.10), shot(-0.10, 1.32, 2.00)
SEG = [(0.0, C2, H0, H1), (C2, C3, Z0, Z1), (C3, C4, R0, R1), (C4, C6, N0, N1), (C6, T_LOOP, D0, D1), (T_LOOP, DUR + 0.01, H0, H0)]
for f in range(0, N + 1):
    t = f / FPS; sg = next((s for s in SEG if s[0] <= t < s[1]), SEG[-1]); u = smooth((t - sg[0]) / (sg[1] - sg[0]))
    cam.location = sg[2][0].lerp(sg[3][0], u); cam.keyframe_insert("location", frame=f); tgt.location = sg[2][1].lerp(sg[3][1], u); tgt.keyframe_insert("location", frame=f)

json.dump({"t_loop": T_LOOP, "t_card": tc, "cuts": [C2, C3, C4, C5, C6], "t": [t2, t3, t4, t5, t6], "t5b": T5B}, open("/home/claude/reel/beats.json", "w"), indent=1)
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
