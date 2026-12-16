"""The Impossible Lab #41 - your mom's kitchen air outruns a jet (W-lane, E25 r4).
Usage: python3 scene.py [start end [step]] | [f1,f2,...] | [f]  [--force]   (no args = all frames)
"""
import bpy, addon_utils, math, random, sys, os, json, time
from mathutils import Vector
from config import FPS, FRAMES as N, DUR

random.seed(41)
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


# ================= episode 41: your mom's kitchen air outruns a jet (W-lane, E25 r4) =================
# Hook: N2 molecules launch off YOUR palm (E22) and overtake a toy airliner in front of mom. L2: two-lane race, trails 1 : 1.9.
# L3: mom holds up a finger, curtain limp, WIND 0. L4: macro box, one amber molecule zig-zags with sparks. L5: arrows in all
# directions shrink to 0. L6-7: smell of the pot hugs the lid, then the curtain billows and a draft streams it to the camera.
M_WALL = mat("wall", (0.42, 0.55, 0.52), 0.85)
M_FLOOR = mat("floor", (0.30, 0.19, 0.11), 0.6)
M_CAB = mat("cab", (0.10, 0.22, 0.27), 0.55)
M_TOP = mat("top", (0.72, 0.68, 0.60), 0.35)
M_KNOB = mat("knob", (0.75, 0.55, 0.22), 0.3, 0.8)
M_STEEL = mat("steel", (0.55, 0.57, 0.60), 0.3, 0.85)
M_POT = mat("pot", (0.70, 0.10, 0.04), 0.3)
M_HOB = mat("hob", (0.02, 0.02, 0.025), 0.3)
M_SKIN = mat("skin", (0.62, 0.40, 0.27), 0.55)
M_SKIN2 = mat("skin2", (0.50, 0.30, 0.19), 0.55)
M_DRESS = mat("dress", (0.45, 0.06, 0.16), 0.75)
M_APRON = mat("apron", (0.88, 0.84, 0.74), 0.8)
M_HAIR = mat("hair", (0.10, 0.045, 0.02), 0.6)
M_EYE = mat("eye", (0.02, 0.02, 0.02), 0.3)
M_SLEEVE = mat("sleeve", (0.05, 0.16, 0.42), 0.7)
M_CURT = mat("curt", (0.90, 0.78, 0.50), 0.85)
M_FRAME = mat("frame", (0.85, 0.83, 0.78), 0.5)
M_SKY = mat("sky", (0.3, 0.6, 0.9), 0.9, 0, (0.30, 0.62, 1.0), 1.3)
M_JET = mat("jet", (0.88, 0.89, 0.92), 0.25)
M_JETA = mat("jeta", (0.85, 0.16, 0.03), 0.35)
M_N2 = mat("n2", (0.01, 0.25, 0.85), 0.25, 0, (0.0, 0.22, 1.0), 0.95)
M_HOT = mat("hot", (0.95, 0.20, 0.01), 0.3, 0, (1.0, 0.14, 0.0), 0.85)
M_DIM = mat("dim", (0.03, 0.22, 0.42), 0.35, 0, (0.02, 0.25, 0.55), 0.45)
M_DARK = mat("dark", (0.006, 0.012, 0.030), 0.95)
M_SPARK = mat("spark", (1, 1, 1), 0.4, 0, (1.0, 0.85, 0.5), 7.0)
M_SMELL = mat("smell", (0.95, 0.24, 0.01), 0.5, 0, (1.0, 0.16, 0.0), 0.55)
M_WHITE = mat("lblw", (1, 1, 1), 0.4, 0, (1, 1, 1), 3.0)
M_AMB = mat("lbla", (1.0, 0.36, 0.01), 0.4, 0, (1.0, 0.30, 0.0), 1.0)
M_BLUEL = mat("bluel", (0.05, 0.45, 1.0), 0.4, 0, (0.03, 0.42, 1.0), 1.4)
def glow_mat(name, col, strength, mixv):
    m = bpy.data.materials.new(name); m.use_nodes = True; nt = m.node_tree
    for n in list(nt.nodes):
        if n.type != "OUTPUT_MATERIAL": nt.nodes.remove(n)
    o = next(n for n in nt.nodes if n.type == "OUTPUT_MATERIAL")
    em = nt.nodes.new("ShaderNodeEmission"); em.inputs[0].default_value = (*col, 1); em.inputs[1].default_value = strength
    tr = nt.nodes.new("ShaderNodeBsdfTransparent"); mx = nt.nodes.new("ShaderNodeMixShader"); mx.inputs[0].default_value = mixv
    nt.links.new(tr.outputs[0], mx.inputs[1]); nt.links.new(em.outputs[0], mx.inputs[2]); nt.links.new(mx.outputs[0], o.inputs[0])
    return m
M_TRAILB = glow_mat("trailb", (0.0, 0.28, 1.0), 1.5, 0.62)
M_TRAILW = glow_mat("trailw", (1.0, 0.95, 0.88), 1.3, 0.55)
M_STEAM = glow_mat("steam", (1.0, 1.0, 1.0), 0.8, 0.10)
M_DRAFT = glow_mat("draft", (0.0, 0.35, 1.0), 1.4, 0.50)

world = bpy.data.worlds.new("w"); S.world = world; world.use_nodes = True
WBG = world.node_tree.nodes["Background"]; WBG.inputs[0].default_value = (0.55, 0.62, 0.75, 1); WBG.inputs[1].default_value = 0.55
S.view_settings.exposure = 0.50

# ---------- timing ----------
t2, t3, t4, t5, t6, t7 = (L[i]["start"] for i in range(2, 8))
tc = CARD_START
T_LOOP = tc + 0.45
C2, C3, C4, C5, C6 = t2 - 0.08, t3 - 0.08, t4 - 0.08, t5 - 0.08, t6 - 0.08
T_DR = next(w["t"] for w in L[7]["words"] if w["w"].startswith("Draft")) - 0.08

# ---------- kitchen ----------
KIT = empty("kit")
box((0, 1.25, 1.5), (8, 0.06, 3.4), M_WALL, "wall", KIT)
box((0, 0, -0.02), (8, 6, 0.04), M_FLOOR, "floor", KIT)
box((0, 0.88, 0.43), (5, 0.60, 0.86), M_CAB, "cab", KIT)
box((0, 0.86, 0.885), (5.04, 0.68, 0.05), M_TOP, "ctop", KIT)
for x in (-1.5, -1.0, -0.5, 0.0, 0.5, 1.0, 1.5):
    box((x, 0.575, 0.43), (0.012, 0.012, 0.80), M_HOB, "gap", KIT)
    sphere((x + 0.06, 0.56, 0.70), 0.018, M_KNOB, "knob", KIT, 10)
PX, PY = 0.36, 0.76
box((PX, PY, 0.918), (0.50, 0.44, 0.018), M_HOB, "hob", KIT)
cyl((PX, PY, 1.005), 0.125, 0.155, M_POT, "potb", parent=KIT)
cyl((PX, PY, 1.086), 0.131, 0.012, M_STEEL, "rim", parent=KIT)
cyl((PX, PY, 1.0935), 0.116, 0.004, M_HOT, "soup", parent=KIT)
for sx in (-1, 1): cyl_between((PX + sx * 0.12, PY, 1.045), (PX + sx * 0.175, PY, 1.045), 0.014, M_STEEL, KIT, "handle", True, 10)
# window + curtain strips (hinged at the rail)
WX, WZ = 0.50, 1.62
box((WX, 1.205, WZ), (0.70, 0.03, 0.62), M_FRAME, "wframe", KIT)
box((WX, 1.185, WZ), (0.62, 0.02, 0.54), M_SKY, "wsky", KIT)
box((WX, 1.17, WZ), (0.02, 0.02, 0.54), M_FRAME, "wbar", KIT)
cyl_between((WX - 0.42, 1.12, WZ + 0.34), (WX + 0.42, 1.12, WZ + 0.34), 0.011, M_KNOB, KIT, "rail", True, 10)
CUR = []
for k in range(14):
    side = -1 if k < 7 else 1; j = k % 7
    x = WX + side * (0.40 - j * 0.032)
    h = empty("hinge", (x, 1.12, WZ + 0.335), KIT)
    cyl((0, 0, -0.33), 0.021, 0.66, M_CURT, "curt", verts=12, parent=h); CUR.append((h, j, side))
# shelf + jars on the left
box((-0.80, 1.12, 1.50), (0.62, 0.20, 0.025), M_FRAME, "shelf", KIT)
for x, m, h in ((-1.02, M_POT, 0.15), (-0.86, M_TOP, 0.19), (-0.70, M_CAB, 0.13), (-0.57, M_KNOB, 0.16)):
    cyl((x, 1.10, 1.5125 + h / 2), 0.055, h, m, "jar", parent=KIT)

# ---------- mom (origin = soles) ----------
MX, MY = -0.19, 0.22
MOM = empty("mom", (MX, MY, 0))
for sx in (-1, 1): cyl_between((sx * 0.08, 0, 0.05), (sx * 0.08, 0, 0.60), 0.05, M_SKIN, MOM, "leg", True, 14)
bpy.ops.mesh.primitive_cone_add(vertices=32, radius1=0.25, radius2=0.14, depth=0.58, location=(0, 0, 0.72)); sk = bpy.context.object
sk.name = "skirt"; sk.scale = (1, 0.8, 1); bpy.ops.object.shade_smooth(); link(sk, M_DRESS, MOM)
tr = sphere((0, 0, 1.17), 1.0, M_DRESS, "torso", MOM, 28); tr.scale = (0.168, 0.122, 0.27)
ap = sphere((0, -0.028, 1.10), 1.0, M_APRON, "apron", MOM, 28); ap.scale = (0.128, 0.112, 0.20)
bpy.ops.mesh.primitive_cone_add(vertices=32, radius1=0.20, radius2=0.12, depth=0.46, location=(0, -0.055, 0.78)); sk = bpy.context.object
sk.name = "apronb"; sk.scale = (1, 0.8, 1); bpy.ops.object.shade_smooth(); link(sk, M_APRON, MOM)
cyl_between((-0.125, 0, 1.345), (0.125, 0, 1.345), 0.060, M_DRESS, MOM, "shoulders", True, 16)
cyl_between((0, 0, 1.36), (0, 0, 1.46), 0.042, M_SKIN, MOM, "neck", False, 14)
hd = sphere((0, 0, 1.555), 1.0, M_SKIN, "headm", MOM, 28); hd.scale = (0.094, 0.104, 0.122)
hr = sphere((0, 0.028, 1.585), 1.0, M_HAIR, "hair", MOM, 28); hr.scale = (0.112, 0.112, 0.118)
sphere((0, 0.035, 1.735), 0.055, M_HAIR, "bun", MOM, 18)
for sx in (-1, 1):
    sphere((sx * 0.036, -0.096, 1.560), 0.0130, M_EYE, "eyem", MOM, 12)
    cyl_between((sx * 0.020, -0.099, 1.594), (sx * 0.052, -0.090, 1.589), 0.0045, M_HAIR, MOM, "brow", True, 8)
sphere((0, -0.108, 1.535), 0.0150, M_SKIN, "nosem", MOM, 12)
for k in range(5):
    a, b = -0.030 + k * 0.012, -0.030 + (k + 1) * 0.012
    zf = lambda x: 1.492 + 9.0 * x * x
    cyl_between((a, -0.092, zf(a)), (b, -0.092, zf(b)), 0.0045, M_EYE, MOM, "mouth", False, 6)
ARMS = []
for sx in (-1, 1):
    sh = empty("sh", (sx * 0.165, 0, 1.345), MOM); sh.rotation_mode = "QUATERNION"
    el = empty("el", (0, 0, 0.25), sh); el.rotation_mode = "QUATERNION"; ARMS.append((sh, el))
    cyl_between((0, 0, 0), (0, 0, 0.13), 0.052, M_DRESS, sh, "slv", True, 14)
    cyl_between((0, 0, 0.12), (0, 0, 0.25), 0.036, M_SKIN, sh, "uarm", True, 14)
    cyl_between((0, 0, 0), (0, 0, 0.22), 0.032, M_SKIN, el, "farm", True, 14)
    h = sphere((0, 0, 0.265), 1.0, M_SKIN, "handm", el, 14); h.scale = (0.040, 0.026, 0.050)
    if sx == 1: FING = empty("fing1", (0, 0, 0), el); cyl_between((0, 0, 0.29), (0, 0, 0.375), 0.0115, M_SKIN, FING, "ptr", True, 10)
Z = V((0, 0, 1))
# pose = (upper-arm dir, forearm dir) in mom space, per side
HIP = [(V((-0.62, -0.10, -0.78)), V((0.62, -0.45, -0.62))), (V((0.62, -0.10, -0.78)), V((-0.62, -0.45, -0.62)))]
POINT = [HIP[0], (V((0.75, -0.35, -0.55)), V((0.10, -0.25, 1.0)))]
WELC = [(V((-0.70, -0.25, -0.65)), V((-0.55, -0.75, 0.30))), (V((0.70, -0.25, -0.65)), V((0.55, -0.75, 0.30)))]
def pose(p, q, u, f):
    for (sh, el), a, b in zip(ARMS, p, q):
        d = a[0].normalized().lerp(b[0].normalized(), u).normalized(); e = a[1].normalized().lerp(b[1].normalized(), u).normalized()
        qs = d.to_track_quat("Z", "Y"); sh.rotation_quaternion = qs; sh.keyframe_insert("rotation_quaternion", frame=f)
        el.rotation_quaternion = qs.inverted() @ e.to_track_quat("Z", "Y"); el.keyframe_insert("rotation_quaternion", frame=f)

# ---------- airliner (points +x) ----------
JET = empty("jet")
fu = sphere((0, 0, 0), 1.0, M_JET, "fus", JET, 28); fu.scale = (0.20, 0.028, 0.028)
def wing(p, parent, m=M_JET, th=0.006):
    me = bpy.data.meshes.new("wing"); n = len(p); ax = V((0, 0, 1)) if abs(p[0][2] - p[2][2]) < 0.03 else V((0, 1, 0))
    vs = [V(q) + ax * th / 2 for q in p] + [V(q) - ax * th / 2 for q in p]
    me.from_pydata([tuple(v) for v in vs], [], [tuple(range(n)), tuple(range(2 * n - 1, n - 1, -1))] + [(i, (i + 1) % n, (i + 1) % n + n, i + n) for i in range(n)])
    o = bpy.data.objects.new("wing", me); S.collection.objects.link(o); return link(o, m, parent)
for sy in (-1, 1):
    wing([(0.055, 0, -0.008), (-0.020, 0, -0.008), (-0.105, sy * 0.19, 0.012), (-0.070, sy * 0.19, 0.012)], JET)
    wing([(-0.135, 0, 0.008), (-0.175, 0, 0.008), (-0.205, sy * 0.075, 0.012), (-0.185, sy * 0.075, 0.012)], JET)
    e = sphere((0.005, sy * 0.075, -0.026), 1.0, M_JETA, "eng", JET, 14); e.scale = (0.030, 0.013, 0.013)
wing([(-0.115, 0, 0.018), (-0.180, 0, 0.018), (-0.215, 0, 0.100), (-0.180, 0, 0.100)], JET, M_JETA)
for k in range(7): sphere((0.10 - k * 0.032, -0.0265 + 0.0006 * k, 0.007), 0.0045, M_EYE, "winj", JET, 8)
JET.rotation_euler = (math.radians(28), 0, 0)

def n2(name, m, r=0.040, parent=None):
    e = empty(name, (0, 0, 0), parent)
    for s in (-1, 1): noshadow(sphere((s * r * 0.72, 0, 0), r, m, name + "a", e, 16))
    return e
HN = [n2("hn%d" % k, M_N2, 0.036) for k in range(3)]
HT = [noshadow(cyl((0, 0, 0), 0.016, 1.0, M_TRAILB, "ht", (0, math.radians(90), 0), 12)) for _ in range(3)]

# ---------- your hand (E22), palm up ----------
HAND = empty("hand")
PALM = V((-0.25, -0.62, 1.13))
pm = sphere(PALM, 1.0, M_SKIN2, "palm", HAND, 20); pm.scale = (0.075, 0.062, 0.026)
for k, ln in enumerate((0.085, 0.100, 0.095, 0.072)):
    a = PALM + V((0.052, 0.042 - k * 0.029, 0.004)); b = a + V((ln * 0.62, 0.012 - k * 0.008, 0.008)); c_ = b + V((ln * 0.42, 0.004, 0.026))
    cyl_between(a, b, 0.0145, M_SKIN2, HAND, "fing", True, 12); cyl_between(b, c_, 0.0130, M_SKIN2, HAND, "fing", True, 12)
cyl_between(PALM + V((-0.010, 0.050, 0.004)), PALM + V((0.050, 0.092, 0.040)), 0.0155, M_SKIN2, HAND, "thumb", True, 12)
FA0 = PALM + V((-0.060, -0.030, -0.012)); FA1 = FA0 + V((-0.16, -0.42, -0.56))
cyl_between(FA0, FA1, 0.034, M_SKIN2, HAND, "forearm", True, 18)
cyl_between(FA0 + (FA1 - FA0) * 0.25, FA1, 0.048, M_SLEEVE, HAND, "cuff", True, 18)
AWAY = V((-0.45, -0.25, -0.55))

# ---------- race (L2) ----------
RACE = empty("race")
RY, RX0 = -0.35, -0.48
ZN, ZJ = 1.57, 1.17
RT = noshadow(cyl((0, 0, 0), 0.020, 1.0, M_TRAILB, "rtn", (0, math.radians(90), 0), 14))
RJ = noshadow(cyl((0, 0, 0), 0.014, 1.0, M_TRAILW, "rtj", (0, math.radians(90), 0), 14))
RN = n2("rn", M_N2, 0.050)
for z in (ZN, ZJ): noshadow(box((0, RY + 0.06, z - 0.10), (1.3, 0.01, 0.008), M_WHITE, "lane", RACE))
noshadow(box((RX0 - 0.0, RY + 0.06, (ZN + ZJ) / 2), (0.010, 0.01, 0.72), M_WHITE, "start", RACE))

# ---------- macro set (x = 20) ----------
MC = V((20, 0, 1.25))
MAC = empty("mac")
noshadow(box((20, 1.6, 1.25), (9, 0.05, 9), M_DARK, "mback", MAC))
pts = [V((-0.36, 0, 0.40))]
ang = -0.6
for k in range(13):
    for _ in range(60):
        a = random.uniform(0, 2 * math.pi); ln = random.uniform(0.24, 0.42)
        p = pts[-1] + V((math.cos(a) * ln, 0, math.sin(a) * ln))
        turn = 1.0 if k == 0 else (pts[-1] - pts[-2]).normalized().dot((p - pts[-1]).normalized())
        if abs(p.x) < 0.44 and -0.22 < p.z < 0.46 and turn < 0.45 or k == 0 and abs(p.x) < 0.44 and -0.22 < p.z < 0.46: break
    pts.append(p)
T_H0, T_H1 = C4 + 0.05, C5 - 0.12
pts = [V((max(-0.42, min(0.42, p.x)), 0, max(-0.27, p.z - 0.085))) for p in pts]                                    # keep the path clear of the chip band
pts[-1] = V((-0.06, 0, -0.13))                                              # last leg stays above the captions
hits = [T_H0 + (T_H1 - T_H0) * k / (len(pts) - 1) for k in range(len(pts))]
HERO = n2("hero", M_HOT, 0.058)
SEGS = [noshadow(cyl_between(MC + pts[k], MC + pts[k + 1], 0.0085, M_AMB, None, "seg", False, 8)) for k in range(len(pts) - 1)]
TG = []                                                                     # target molecule at each turn
for k in range(1, len(pts)):
    out = ((pts[k] - pts[k - 1]).normalized() - ((pts[k + 1] - pts[k]).normalized() if k + 1 < len(pts) else V((0, 0, 0)))).normalized()
    o = n2("tg", M_N2, 0.044); TG.append((o, MC + pts[k] + out * 0.095, out, hits[k]))
SPK = [noshadow(sphere(MC + pts[k] + TG[k - 1][2] * 0.045, 0.050, M_SPARK, "spk", seg=12)) for k in range(1, len(pts))]
BG = []
for k in range(46):
    p = MC + V((random.uniform(-0.75, 0.75), random.uniform(0.35, 1.2), random.uniform(-1.05, 1.15)))
    BG.append((n2("bgm", M_DIM, 0.036), p, V((random.uniform(-1, 1), 0, random.uniform(-1, 1))) * 0.35, random.uniform(0, 6.28)))
# all directions: 12 spokes
SPO = []
for k in range(12):
    a = math.radians(30 * k + 15); e = empty("spoke", MC + V((0, 0, 0.13))); e.rotation_euler = (0, -a, 0)
    noshadow(cyl((0.20, 0, 0), 0.011, 0.30, M_BLUEL, "shaft", (0, math.radians(90), 0), 12, e))
    bpy.ops.mesh.primitive_cone_add(vertices=20, radius1=0.032, radius2=0.0, depth=0.075, location=(0.385, 0, 0), rotation=(0, math.radians(90), 0))
    c0 = bpy.context.object; c0.name = "tip"; link(c0, M_BLUEL, e); noshadow(c0); SPO.append(e)

# ---------- smell + draft + steam ----------
SM = []
for k in range(84):
    r, a = 0.10 * math.sqrt(random.random()), random.uniform(0, 6.283)
    SM.append((noshadow(sphere((0, 0, 0), random.uniform(0.0070, 0.0125), M_SMELL, "smell", seg=10)), r * math.cos(a), r * math.sin(a), random.random(), random.random(), random.uniform(-1, 1), random.uniform(-1, 1)))
def bez(u, dx, dz):
    P = [V((PX, PY, 1.20)), V((PX - 0.10, PY - 0.35, 1.62)), V((0.30 + dx * 0.12, -0.40, 1.48 + dz * 0.08)), V((0.16 + dx * 0.17, -1.80, 1.31 + dz * 0.12))]
    v = 1 - u; return P[0] * v ** 3 + P[1] * 3 * v * v * u + P[2] * 3 * v * u * u + P[3] * u ** 3
STM = [(noshadow(sphere((0, 0, 0), 1.0, M_STEAM, "steam", seg=12)), random.uniform(-0.05, 0.05), k / 9) for k in range(9)]
DRF = []
for k in range(4):                                                          # blue draft ribbons from the window over the pot
    cv = bpy.data.curves.new("drc", "CURVE"); cv.dimensions = "3D"; cv.bevel_depth = 0.0045; sp = cv.splines.new("POLY"); n = 26; sp.points.add(n - 1)
    for i in range(n):
        u = i / (n - 1); v = 1 - u; kk = k - 1.5
        Q = [V((WX - 0.06 + 0.06 * kk, 1.08, 1.50)), V((PX + 0.07 * kk, 0.55, 1.50 + 0.03 * kk)), V((0.14 + 0.08 * kk, -0.30, 1.50)), V((0.06 + 0.14 * kk, -1.70, 1.35))]
        p = Q[0] * v ** 3 + Q[1] * 3 * v * v * u + Q[2] * 3 * v * u * u + Q[3] * u ** 3 + V((0, 0, 0.012 * math.sin(u * 8 + k)))
        sp.points[i].co = (*p, 1)
    o = bpy.data.objects.new("draft", cv); S.collection.objects.link(o); link(o, M_DRAFT); noshadow(o)
    cv.use_fill_caps = True; DRF.append((o, cv, k))

# ---------- labels ----------
L_N1 = label("AIR MOLECULE ≈ 470 m/s", (0.0, RY - 0.02, ZN + 0.130), 0.056, M_BLUEL); L_N2 = label("≈ 470 m/s", (-0.16, RY - 0.02, ZN - 0.175), 0.092, M_BLUEL)
L_J1 = label("AIRLINER ≈ 250 m/s", (0.0, RY - 0.02, ZJ + 0.145), 0.056, M_WHITE); L_J2 = label("≈ 250 m/s", (-0.16, RY - 0.02, ZJ - 0.150), 0.076, M_WHITE)
L_W = label("WIND: 0", (0.29, -0.10, 1.33), 0.090, M_AMB)
L_C = label("HITS", (20, 3, 0), 0.05, M_AMB)
L_Z = label("NET WIND ≈ 0", tuple(MC + V((0, -0.35, 0.13))), 0.095, M_AMB)
L_S = label("ON ITS OWN: A CRAWL", (PX - 0.03, 0.42, 1.30), 0.046, M_AMB)
M_PLATE = mat("plate", (0.012, 0.016, 0.028), 0.9)
bpy.context.view_layer.update()
for o in (L_N1, L_N2, L_J1, L_J2, L_W, L_C, L_Z, L_S):
    bb = [V(c) for c in o.bound_box]; x0, x1 = min(b.x for b in bb), max(b.x for b in bb); y0, y1 = min(b.y for b in bb), max(b.y for b in bb)
    p = o.data.size * 0.30
    noshadow(box(((x0 + x1) / 2, (y0 + y1) / 2, -0.012), (x1 - x0 + 2 * p, y1 - y0 + 2 * p, 0.004), M_PLATE, "plate", o))

# ---------- lights ----------
def area(name, loc, rot, e, size, col):
    o = bpy.data.objects.new(name, bpy.data.lights.new(name, "AREA")); o.data.energy = e; o.data.size = size; o.data.color = col
    o.location = loc; o.rotation_euler = [math.radians(a) for a in rot]; S.collection.objects.link(o); return o
area("key", (-1.6, -2.2, 2.7), (50, 0, -35), 75, 1.6, (1.0, 0.88, 0.74))
area("fill", (1.8, -2.6, 1.4), (82, 0, 35), 28, 1.8, (0.75, 0.86, 1.0))
area("mkey", (19.2, -2.0, 2.8), (50, 0, -22), 45, 1.6, (0.85, 0.92, 1.0))

# ---------- animation ----------
def hookt(t): return t if t < C2 else t - DUR                              # loop phase
for f in range(0, N + 1):
    t = f / FPS
    hook = t < C2 or t >= T_LOOP; race = C2 <= t < C3; calm = C3 <= t < C4; mac1 = C4 <= t < C5; mac2 = C5 <= t < C6; sml = C6 <= t < T_LOOP
    kitchen = not (mac1 or mac2)
    draft = smooth((t - T_DR) / 0.35) if sml else 0.0
    vis(MOM, kitchen and not race, f); vis(KIT, True, f)
    MOM.location = (MX - (0.30 * (1 - smooth((t - T_DR + 0.05) / 0.5)) if sml else 0), MY, 0); MOM.keyframe_insert("location", frame=f)
    # mom
    if calm: pose(HIP, POINT, smooth((t - C3) / 0.30), f)
    elif sml: pose(HIP, WELC, draft, f)
    else: pose(HIP, HIP, 0, f)
    vis(FING, calm, f)
    MOM.rotation_euler = (math.radians(1.0) * math.sin(t * 2 * math.pi * 6 / 15), 0, math.radians(8 + 12 * draft)); MOM.keyframe_insert("rotation_euler", frame=f)
    # curtain
    for h, j, side in CUR:
        b = draft * (math.radians(38) + math.radians(15) * math.sin(t * 9 - j * 0.55 + side))
        h.rotation_euler = (-b, side * draft * math.radians(5), 0); h.keyframe_insert("rotation_euler", frame=f)
    # hook objects
    th = hookt(t)
    JET.scale = (1, 1, 1)
    if hook:
        u = max(-0.08, min(1.0, th / C2))
        JET.location = (0.00 + 0.34 * u, -0.60, 1.335 + 0.008 * math.sin(t * 5)); vis(JET, True, f)
        JET.rotation_euler = (math.radians(28), math.radians(-5), 0)
        if t >= T_LOOP:
            g = smooth((t - T_LOOP) / 0.7); JET.location = V((-0.60, -0.60, 1.335)).lerp(V((0.0, -0.60, 1.335 + 0.0)), g)
    elif race:
        u = max(0.0, min(1.0, (t - C2 - 0.10) / 1.70))
        JET.location = (RX0 + 0.20 + 0.30 * u * 1.0, RY, ZJ); vis(JET, True, f); JET.rotation_euler = (math.radians(24), 0, 0)
    else: vis(JET, False, f)
    JET.keyframe_insert("location", frame=f); JET.keyframe_insert("rotation_euler", frame=f)
    for k, (o, tl) in enumerate(zip(HN, HT)):
        s0 = 0.12 + 0.62 * k; q = (th - s0) / 0.52                         # launch off the palm, overtake the jet
        if hook:
            x0 = -0.22
            if k == 0 and q < 0: pos, on, ln = V((x0, -0.62, 1.215)), True, 0.0
            else:
                on = 0 <= q < 1.0; uu = max(0, min(1, q)); x = x0 + 0.95 * uu ** 1.25; pos = V((x, -0.64, 1.215 + 0.045 * min(1, uu * 3) + (0.02 * k))); ln = min(0.42, max(0.0, x - x0))
            if t >= T_LOOP: on = k == 0 and t > T_LOOP + 0.75
        else: pos, on, ln = V((0, 0, -5)), False, 0.0
        o.location = pos; o.rotation_euler = (0, (t * 14 + k) if ln else 0.5, 0.4); o.keyframe_insert("location", frame=f); o.keyframe_insert("rotation_euler", frame=f); vis(o, on, f)
        tl.location = pos - V((ln / 2, 0, 0)); tl.keyframe_insert("location", frame=f); vis(tl, on and ln > 0.03, f, (1, 1, max(ln, 0.001)))
    if t >= T_LOOP: off = AWAY * (1 - smooth((t - T_LOOP) / (DUR - 0.12 - T_LOOP)))
    else: off = AWAY * smooth((t - 1.85) / 0.45)
    HAND.location = off; HAND.keyframe_insert("location", frame=f); vis(HAND, hook, f)
    # race
    vis(RACE, race, f)
    u = max(0.0, min(1.0, (t - C2 - 0.10) / 1.70)) if race else 0.0
    dj, dn = 0.30 * u, 0.30 * 1.88 * u
    xj, xn = RX0 + 0.20 + dj, RX0 + 0.09 + dn * 1.3 * 0.97                  # drawn at 1.88 x with the same scale below
    k_ = 1.40; JET.location = (RX0 - 0.18 + dj * k_, RY, ZJ) if race else JET.location; JET.keyframe_insert("location", frame=f)
    xn = RX0 + 0.08 + dn * k_
    RN.location = (xn, RY, ZN); RN.rotation_euler = (0, t * 16, 0.3); RN.keyframe_insert("location", frame=f); RN.keyframe_insert("rotation_euler", frame=f); vis(RN, race, f)
    for o, x1, z in ((RT, xn, ZN), (RJ, RX0 + 0.0001, ZJ)):
        ln = max(0.001, x1 - RX0); o.location = (RX0 + ln / 2, RY + 0.02, z); o.keyframe_insert("location", frame=f); vis(o, race and ln > 0.02, f, (1, 1, ln))
    # macro: hero zig-zag
    if mac1:
        i = max(0, min(len(pts) - 2, int((t - T_H0) / (T_H1 - T_H0) * (len(pts) - 1)))); uu = max(0, min(1, (t - hits[i]) / (hits[i + 1] - hits[i])))
        HERO.location = MC + pts[i].lerp(pts[i + 1], uu)
    else: HERO.location = (20, 0, -9)
    HERO.rotation_euler = (0, t * 11, 0.3); HERO.keyframe_insert("location", frame=f); HERO.keyframe_insert("rotation_euler", frame=f); vis(HERO, mac1, f)
    for k, o in enumerate(SEGS): vis(o, mac1 and t >= hits[k + 1], f)
    for o, p, d, h in TG:
        q = t - h; o.location = p + d * (0.9 * -q * 0.35 if q < 0 else 0.8 * q * 0.45); o.rotation_euler = (0, h * 5 + t * 4, 0.4)
        o.keyframe_insert("location", frame=f); o.keyframe_insert("rotation_euler", frame=f); vis(o, mac1 and -0.35 < q < 0.28, f)
    for o, k in zip(SPK, range(1, len(pts))):
        q = t - hits[k]; vis(o, mac1 and 0 <= q < 0.10, f, (1.0 - 5 * max(0, q),) * 3)
    for o, p, v, ph in BG:
        o.location = p + V((math.sin(t * 2.3 + ph) * 0.16 * v.x / 0.35, 0, math.cos(t * 2.0 + ph) * 0.16 * v.z / 0.35)); o.rotation_euler = (0, t * 5 + ph, 0.4)
        o.keyframe_insert("location", frame=f); o.keyframe_insert("rotation_euler", frame=f); vis(o, mac1 or mac2, f)
    g = smooth((t - C5) / 0.45) * (1 - smooth((t - (t5 + 1.15)) / 0.40)) if mac2 else 0.0
    for o in SPO: vis(o, g > 0.02, f, (max(g, 0.001) * 0.86,) * 3)
    # smell + steam + draft
    for o, dx, dy, u0, sp, jx, jz in SM:
        w = max(0.0, t - C6); z = 1.115 + 0.13 * u0 * min(1.0, 0.45 + 0.30 * w)
        p = V((PX + dx + 0.012 * math.sin(t * 7 + u0 * 20), PY + dy, z + 0.008 * math.sin(t * 9 + sp * 20)))
        if draft > 0:
            q = max(0.0, min(1.0, (t - T_DR - 0.45 * sp) / 0.85)); q = q ** 1.15
            if q > 0: p = p.lerp(bez(q, jx, jz), min(1, q * 4))
            on = q < 0.97
        else: on = True
        o.location = p; o.keyframe_insert("location", frame=f); vis(o, sml and on, f)
    for o, dx, ph in STM:
        u = (t / 2.5 + ph) % 1.0; r = 0.028 + 0.065 * u
        o.location = (PX + dx + 0.03 * math.sin(u * 5 + ph * 9) - 0.25 * draft * u, PY - 0.35 * draft * u, 1.11 + 0.36 * u); o.keyframe_insert("location", frame=f)
        vis(o, kitchen and not race, f, (r * min(1, (1 - u) * 4),) * 3)
    for o, cv, k in DRF:
        q = (t - T_DR - 0.06 * k) / 0.8
        cv.bevel_factor_end = max(0.0, min(1.0, q)); cv.keyframe_insert("bevel_factor_end", frame=f); vis(o, False, f)   # ribbons crossed her face: the curtain + smell stream carry the idea
    # labels
    for o in (L_N1, L_J1): vis(o, race, f)
    for o in (L_N2, L_J2): vis(o, False, f)
    vis(L_W, calm and t >= t3 + 0.35, f)
    vis(L_C, False, f)
    vis(L_Z, mac2 and t >= t5 + 1.15, f)
    vis(L_S, sml and t7 + 0.15 <= t < T_DR, f)

# ---------- camera ----------
cam = bpy.data.objects.new("cam", bpy.data.cameras.new("cam")); S.collection.objects.link(cam); S.camera = cam
cam.data.sensor_fit = "VERTICAL"; cam.data.sensor_height = 24; cam.data.clip_end = 60; cam.data.clip_start = 0.05
tgt = empty("tgt"); c = cam.constraints.new("TRACK_TO"); c.target = tgt
c.track_axis = "TRACK_NEGATIVE_Z"; c.up_axis = "UP_Y"
def shot(x, zc, height, lift=0.12, y=0.0): return (V((x, y - height / 0.6857, zc + lift)), V((x, y, zc)))
H0, H1 = shot(0.02, 1.16, 1.95), shot(0.02, 1.16, 1.85)
R0, R1 = shot(0.0, 1.22, 1.95, 0.0, RY), shot(0.0, 1.22, 1.86, 0.0, RY)
W0, W1 = shot(0.06, 1.18, 1.85), shot(0.06, 1.18, 1.75)
A0, A1 = shot(20, 1.25, 1.75, 0.0), shot(20, 1.25, 1.60, 0.0)
P0, P1 = shot(PX - 0.03, 1.10, 1.15, 0.16, PY), shot(PX - 0.03, 1.10, 1.08, 0.16, PY)
D0, D1 = shot(0.10, 1.18, 1.95), shot(0.10, 1.18, 1.85)
SEG = [
    (0.0, C2, H0, H1), (C2, C3, R0, R1), (C3, C4, W0, W1),
    (C4, C5, A0, A1), (C5, C6, A1, A0),
    (C6, T_DR - 0.05, P0, P1), (T_DR - 0.05, T_DR + 0.45, P1, D0), (T_DR + 0.45, T_LOOP, D0, D1),
    (T_LOOP, DUR + 0.01, H0, H0),
]
for f in range(0, N + 1):
    t = f / FPS
    sg = next((s for s in SEG if s[0] <= t < s[1]), SEG[-1])
    u = smooth((t - sg[0]) / (sg[1] - sg[0]))
    cam.location = sg[2][0].lerp(sg[3][0], u); cam.keyframe_insert("location", frame=f)
    tgt.location = sg[2][1].lerp(sg[3][1], u); tgt.keyframe_insert("location", frame=f)
cam.data.lens = 35

json.dump({"t_loop": T_LOOP, "t_card": tc, "cuts": [C2, C3, C4, C5, C6], "hits": hits[1:], "t_draft": T_DR, "t": [t2, t3, t4, t5, t6, t7]},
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
