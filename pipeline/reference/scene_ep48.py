"""The Impossible Lab #48 - your skeleton is rebuilding right now (N19, W-lane, E29 care-stake r4).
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
def alpha(m, a): bsdf(m).inputs["Alpha"].default_value = a; return m

# ================= episode 48: your skeleton is rebuilding right now (N19, W-lane, E29 r4) =================
# Hook: kitchen at Christmas, mom at the table with a mug; YOUR hand holds a glass of milk (E22, camera-space).
# L2-L3: bone-surface macro: an osteoclast digs a pit in old bone, osteoblasts refill it with new bone.
# L4-L5: vertical femur cut-away: pink = new bone, ~10 % a year; spongy ends ~28 %, solid shaft ~4 %.
# L6: close on mom + tree. L7: back to the hook framing, "~1/10 REBUILT IN A YEAR". Loop to frame 0.
M_KWALL = mat("kwall", (0.50, 0.42, 0.32), 0.85); M_FLOOR = mat("floor", (0.30, 0.20, 0.12), 0.5)
M_WOOD = mat("wood", (0.36, 0.22, 0.11), 0.55); M_DKG = mat("dkg", (0.03, 0.035, 0.045), 0.5)
M_SKIN = mat("skin", (0.62, 0.40, 0.27), 0.55); M_SKIN2 = mat("skin2", (0.50, 0.30, 0.19), 0.55)
M_TOP = mat("top", (0.42, 0.10, 0.30), 0.7); M_HAIR = mat("hair", (0.20, 0.11, 0.06), 0.4); M_EYE = mat("eye", (0.02, 0.02, 0.02), 0.3)
M_LIP = mat("lip", (0.45, 0.10, 0.12), 0.5); M_SLEEVE = mat("sleeve", (0.10, 0.30, 0.55), 0.7)
M_MUG = mat("mug", (0.75, 0.06, 0.06), 0.35); M_GLASS = liquid("glass", (0.92, 0.95, 1.0), (0.9, 0.95, 1.0), 0.12)
M_MILK = mat("milk", (0.95, 0.95, 0.92), 0.35)
M_TREE = mat("tree", (0.04, 0.30, 0.10), 0.7); M_TRUNK = mat("trunk", (0.25, 0.13, 0.05), 0.8)
M_STAR = mat("star", (1.0, 0.8, 0.2), 0.4, 0, (1.0, 0.62, 0.05), 3.0)
M_ORN = [mat("orn%d" % i, c, 0.3, 0, c, 1.0) for i, c in enumerate(((1.0, 0.05, 0.03), (1.0, 0.55, 0.0), (0.1, 0.35, 1.0)))]
M_WHITE = mat("lblw", (1, 1, 1), 0.4, 0, (1, 1, 1), 2.5); M_AMB = mat("lbla", (1.0, 0.36, 0.01), 0.4, 0, (1.0, 0.30, 0.0), 1.0)
M_PINKL = mat("lblp", (1.0, 0.6, 0.7), 0.4, 0, (1.0, 0.25, 0.40), 1.0); M_PURL = mat("lblv", (0.8, 0.6, 1.0), 0.4, 0, (0.55, 0.25, 1.0), 1.0)
M_BLUEL = mat("lblb", (0.6, 0.8, 1.0), 0.4, 0, (0.15, 0.45, 1.0), 1.0)
M_PLATE = mat("plate", (0.012, 0.016, 0.028), 0.9); M_COLD = mat("cold", (0.05, 0.03, 0.04), 0.9)
M_BONE = mat("bone", (0.86, 0.80, 0.66), 0.6); M_BONED = mat("boned", (0.40, 0.33, 0.24), 0.8)
M_NEWB = mat("newb", (1.0, 0.50, 0.62), 0.45, 0, (1.0, 0.22, 0.40), 0.7)
M_OCL = mat("ocl", (0.45, 0.20, 0.75), 0.5, 0, (0.40, 0.10, 0.85), 0.25); M_NUC = mat("nuc", (0.18, 0.05, 0.30), 0.5)
M_OBL = mat("obl", (0.20, 0.45, 0.95), 0.5, 0, (0.05, 0.25, 1.0), 0.30)
M_RMAR = mat("rmar", (0.45, 0.07, 0.08), 0.6); M_YMAR = mat("ymar", (0.85, 0.62, 0.22), 0.6)

world = bpy.data.worlds.new("w"); S.world = world; world.use_nodes = True
WBG = world.node_tree.nodes["Background"]; WBG.inputs[0].default_value = (0.33, 0.33, 0.36, 1); WBG.inputs[1].default_value = 0.45
S.view_settings.exposure = 0.55

# ---------- timing ----------
t2, t3, t4, t5, t6, t7 = (L[i]["start"] for i in range(2, 8)); tc = CARD_START; T_LOOP = tc + 0.45
C2, C4, C6, C7 = t2 - 0.08, t4 - 0.08, t6 - 0.08, t7 - 0.08

def el_(loc, sc, m, name, parent, seg=24): o = sphere(loc, 1.0, m, name, parent, seg); o.scale = sc; return o
def bar(loc, size, m, name, parent=None, centered=False):   # x/y baked, z unit-height from the origin: vis(o, on, f, (1, 1, h)) sets the height
    sx, sy, sz = size[0] / 2, size[1] / 2, size[2]; z0 = -0.5 * sz if centered else 0.0
    vs = [(x, y, z) for z in (z0, z0 + sz) for y in (-sy, sy) for x in (-sx, sx)]
    fs = [(0, 1, 3, 2), (4, 6, 7, 5), (0, 4, 5, 1), (2, 3, 7, 6), (0, 2, 6, 4), (1, 5, 7, 3)]
    me = bpy.data.meshes.new(name); me.from_pydata(vs, [], fs); me.update()
    o = bpy.data.objects.new(name, me); S.collection.objects.link(o); o.location = loc; return link(o, m, parent)
def plate(o):
    bpy.context.view_layer.update(); bb = [V(c) for c in o.bound_box]; x0, x1 = min(b.x for b in bb), max(b.x for b in bb); y0, y1 = min(b.y for b in bb), max(b.y for b in bb); p = o.data.size * 0.30
    noshadow(box(((x0 + x1) / 2, (y0 + y1) / 2, -0.012), (x1 - x0 + 2 * p, y1 - y0 + 2 * p, 0.004), M_PLATE, "plate", o))
def half_ell(name, c, r, m, seg=48):   # ellipsoid, front half (y < 0) removed, cut face filled
    bpy.ops.mesh.primitive_uv_sphere_add(segments=seg, ring_count=seg // 2, radius=1.0, location=(0, 0, 0)); o = bpy.context.object; o.name = name
    o.scale = r; bpy.ops.object.transform_apply(scale=True)
    bm = bmesh.new(); bm.from_mesh(o.data)
    res = bmesh.ops.bisect_plane(bm, geom=bm.verts[:] + bm.edges[:] + bm.faces[:], plane_co=(0, 0, 0), plane_no=(0, 1, 0), clear_inner=True)
    cut = [e for e in res["geom_cut"] if isinstance(e, bmesh.types.BMEdge)]
    bmesh.ops.contextual_create(bm, geom=cut); bm.to_mesh(o.data); bm.free()
    o.location = c; return link(o, m)

# ---------- kitchen (x = 0) ----------
KT = empty("kt")
box((0, 0.75, 1.5), (4, 0.06, 3.0), M_KWALL, "kwall", KT); box((0, 0, -0.02), (4, 3, 0.04), M_FLOOR, "kfloor", KT)
box((-0.55, 0.71, 1.55), (0.50, 0.04, 0.45), mat("kwin", (0.55, 0.70, 0.85), 0.5, 0, (0.55, 0.72, 0.95), 0.8), "kwin", KT)
box((0, -0.05, 0.74), (1.0, 0.55, 0.04), M_WOOD, "ttop", KT)
for sx in (-1, 1):
    for sy in (-1, 1): box((sx * 0.44, -0.05 + sy * 0.22, 0.36), (0.04, 0.04, 0.72), M_WOOD, "tleg", KT)
MX = -0.10
box((MX, 0.55, 0.75), (0.42, 0.05, 0.70), M_WOOD, "chairbk", KT); box((MX, 0.40, 0.44), (0.42, 0.36, 0.04), M_WOOD, "chairs", KT)
MOM = empty("mom", (MX, 0.38, 0.50), KT)
el_((0, 0, 0.26), (0.17, 0.12, 0.27), M_TOP, "mtor", MOM, 20); el_((0, 0, 0.64), (0.095, 0.105, 0.115), M_SKIN, "mhead", MOM, 24)
el_((0, 0.015, 0.685), (0.104, 0.112, 0.090), M_HAIR, "mhair", MOM, 24)
el_((0, 0.045, 0.60), (0.112, 0.075, 0.15), M_HAIR, "mhairb", MOM, 20); sphere((0, 0.10, 0.73), 0.050, M_HAIR, "bun", MOM, 16)
for sx in (-1, 1):
    sphere((sx * 0.034, -0.096, 0.655), 0.011, M_EYE, "meye", MOM, 8)
    cyl_between((sx * 0.056, -0.098, 0.688), (sx * 0.018, -0.101, 0.692), 0.0042, M_HAIR, MOM, "brow", False, 6)
    cyl_between((sx * 0.18, 0, 0.44), (sx * 0.21, -0.16, 0.25), 0.042, M_TOP, MOM, "marm", True, 10)
    cyl_between((sx * 0.21, -0.16, 0.25), (sx * 0.07, -0.33, 0.30), 0.032, M_SKIN, MOM, "mfarm", True, 10)
for k in range(5):
    a, b = -0.024 + k * 0.0096, -0.024 + (k + 1) * 0.0096; zf = lambda x: 0.585 + 9.0 * x * x
    cyl_between((a, -0.096, zf(a)), (b, -0.096, zf(b)), 0.0048, M_LIP, MOM, "mouth", False, 6)
MUG = V((MX, -0.06, 0.76))
open_cyl(MUG + V((0, 0, 0.05)), 0.042, 0.10, M_MUG, "mug", 0.005, 32).parent = KT
cyl(MUG + V((0, 0, 0.085)), 0.038, 0.01, M_MILK, "mugmilk", parent=KT)
# Christmas tree, back right
TX, TY = 0.42, 0.50
box((TX, TY, 0.12), (0.06, 0.06, 0.24), M_TRUNK, "trunk", KT)
for k, (r, z) in enumerate(((0.26, 0.42), (0.20, 0.70), (0.13, 0.95))):
    bpy.ops.mesh.primitive_cone_add(vertices=24, radius1=r, radius2=0, depth=0.42 - 0.06 * k, location=(TX, TY, z)); o = bpy.context.object; o.name = "tree"; link(o, M_TREE, KT)
sphere((TX, TY, 1.18), 0.035, M_STAR, "star", KT, 12)
random.seed(7)
for k in range(14):
    z = 0.30 + 0.78 * random.random(); r = max(0.03, 0.26 * (1.17 - z) / 0.95) ; a = math.radians(-90 + random.uniform(-70, 70))
    sphere((TX + r * 0.9 * math.cos(a), TY + r * 0.9 * math.sin(a), z), 0.018, M_ORN[k % 3], "orn", KT, 10)
L_REB = label("≈ 1/10 REBUILT IN A YEAR", (MX + 0.05, -0.12, 1.40), 0.060, M_PINKL)

# ---------- bone-surface macro (x = 20) ----------
NC = 11; CW = 0.060; CZ0 = 1.06; CH = 0.30
RM = empty("rm")
noshadow(box((20, 0.40, 1.3), (6, 0.05, 6), mat("marrowbg", (0.20, 0.04, 0.05), 0.9, 0, (0.25, 0.03, 0.05), 0.12), "rback", RM))
box((20, 0, CZ0 - 0.25), (NC * CW + 0.10, 0.12, 0.50), M_BONED, "bbase", RM)
PIT = {3: 0.10, 4: 0.17, 5: 0.20, 6: 0.17, 7: 0.10}
COLS, NEWS = [], {}
for k in range(NC):
    x = 20 - (NC - 1) / 2 * CW + k * CW
    o = bar((x, 0, CZ0), (CW - 0.004, 0.09, 1.0), M_BONE, "bcol"); COLS.append(o)
    if k in PIT: NEWS[k] = bar((x, 0, CZ0 + CH - PIT[k]), (CW - 0.004, 0.09, 1.0), M_NEWB, "ncol")
OCL = empty("ocl", (20, -0.01, CZ0 + CH + 0.04))
el_((0, 0, 0), (0.17, 0.065, 0.060), M_OCL, "oclb", OCL, 24)
for dx in (-0.07, 0.0, 0.07): sphere((dx, -0.055, 0.01), 0.016, M_NUC, "ocn", OCL, 10)
OBL = [sphere((20 + (k - 5) * CW, -0.02, 0), 1.0, M_OBL, "obl", None, 12) for k in PIT]
L_OLD = label("OLD BONE", (20 - 0.20, -0.08, CZ0 + 0.14), 0.045, M_WHITE)
L_OCL = label("OSTEOCLAST", (20, -0.08, 1.50), 0.060, M_PURL)
L_OBL = label("OSTEOBLASTS", (20, -0.08, 1.50), 0.060, M_BLUEL)
L_NEWB = label("NEW BONE", (20, -0.08, 1.43), 0.050, M_PINKL)

# ---------- femur cut-away (x = 40), vertical ----------
BX, BZ = 40.0, 1.10; EZ = 0.36
FM = empty("fm")
noshadow(box((BX, 0.5, 1.3), (6, 0.05, 6), M_COLD, "fback", FM))
half_ell("shaft", (BX, 0.0, BZ), (0.075, 0.075, 0.40), M_BONE).parent = FM
half_ell("ymar", (BX, -0.004, BZ), (0.045, 0.045, 0.27), M_YMAR).parent = FM
TRAB, TRABN = [], []
random.seed(11)
for s in (1, -1):
    zc = BZ + s * EZ
    half_ell("epi", (BX, -0.002, zc), (0.125, 0.10, 0.115), M_BONE).parent = FM
    half_ell("rmar", (BX, -0.006, zc), (0.108, 0.088, 0.098), M_RMAR).parent = FM
    for k in range(28):
        def pt():
            while True:
                u, w = random.uniform(-1, 1), random.uniform(-1, 1)
                if u * u + w * w < 0.8: return V((BX + 0.105 * u, -0.012, zc + 0.095 * w))
        a = pt(); d = V((random.uniform(-1, 1), 0, random.uniform(-1, 1))).normalized() * random.uniform(0.04, 0.07); b = a + d
        bb = V((BX + max(-0.1, min(0.1, b.x - BX)), -0.012, zc + max(-0.09, min(0.09, b.z - zc))))
        TRAB.append(cyl_between(a, bb, 0.0055, M_BONE, FM, "trab", False, 6))
        if k % 7 in (0, 3): TRABN.append(cyl_between(a + V((0, -0.002, 0)), bb + V((0, -0.002, 0)), 0.0062, M_NEWB, None, "trabn", False, 6))
PATCH = [bar((BX + sx * 0.060, -0.009, BZ + z), (0.022, 0.004, 0.05), M_NEWB, "patch") for sx, z in ((-1, 0.20), (1, 0.08), (-1, -0.04))]
L_TENTH = label("≈ 1/10 NEW EACH YEAR", (BX, -0.08, BZ + 0.21), 0.034, M_PINKL)
L_SPONGY = label("SPONGY ≈ 28 %/YR", (BX, -0.08, BZ + 0.225), 0.036, M_PINKL)
L_SOLID = label("SOLID ≈ 4 %/YR", (BX, -0.08, BZ + 0.172), 0.032, M_WHITE)
for o in (L_REB, L_OLD, L_OCL, L_OBL, L_NEWB, L_TENTH, L_SPONGY, L_SOLID): plate(o)

# ---------- lights ----------
def area(name, loc, rot, e, size, col):
    o = bpy.data.objects.new(name, bpy.data.lights.new(name, "AREA")); o.data.energy = e; o.data.size = size; o.data.color = col
    o.location = loc; o.rotation_euler = [math.radians(a) for a in rot]; S.collection.objects.link(o); return o
area("lkey", (-0.8, -2.2, 2.6), (55, 0, -25), 150, 1.8, (1.0, 0.88, 0.72)); area("lfill", (1.4, -2.0, 1.4), (80, 0, 30), 55, 1.6, (0.8, 0.88, 1.0))
area("skey", (19.4, -2.2, 2.6), (50, 0, -15), 75, 1.8, (1.0, 0.96, 0.92)); area("ckey", (39.4, -2.0, 2.6), (50, 0, -15), 75, 1.6, (1.0, 0.96, 0.92))

# ---------- camera + your hand holding a glass of milk (camera space, E22) ----------
cam = bpy.data.objects.new("cam", bpy.data.cameras.new("cam")); S.collection.objects.link(cam); S.camera = cam
cam.data.sensor_fit = "VERTICAL"; cam.data.sensor_height = 24; cam.data.clip_end = 60; cam.data.clip_start = 0.05; cam.data.lens = 35
tgt = empty("tgt"); c = cam.constraints.new("TRACK_TO"); c.target = tgt; c.track_axis = "TRACK_NEGATIVE_Z"; c.up_axis = "UP_Y"
HAND = empty("hand", (0, 0, 0), cam)
BW = empty("bw", (0.105, -0.165, -0.85), HAND); BW.rotation_euler = (math.radians(-72), 0, math.radians(8))
open_cyl((0, 0, 0.045), 0.036, 0.11, M_GLASS, "pglass", 0.0, 32).parent = BW
cyl((0, 0, 0.032), 0.033, 0.075, M_MILK, "pmilk", parent=BW)
el_((0.0, 0.0, -0.022), (0.055, 0.048, 0.016), M_SKIN2, "palm", BW, 20)
for k in range(3):
    xk = -0.028 + 0.028 * k
    cyl_between((xk, -0.042, -0.018), (xk + 0.004, -0.044, 0.045), 0.0105, M_SKIN2, BW, "fing", True, 10)
cyl_between((-0.050, 0.020, -0.012), (-0.040, 0.034, 0.040), 0.0115, M_SKIN2, BW, "thumb", True, 12)
FA0, FA1 = V((0.115, -0.185, -0.88)), V((0.36, -0.54, -0.80))
cyl_between(FA0, FA1, 0.030, M_SKIN2, HAND, "forearm", True, 16); cyl_between(FA0 + (FA1 - FA0) * 0.35, FA1, 0.044, M_SLEEVE, HAND, "cuff", True, 16)

# ---------- animation ----------
for f in range(0, N + 1):
    t = f / FPS
    hook = t < C2 or t >= C7; macro = C2 <= t < C4; femur = C4 <= t < C6; momc = C6 <= t < C7
    vis(KT, hook or momc, f); vis(HAND, hook, f)
    vis(L_REB, hook and t >= t7 + 0.35 and t < tc, f)
    # macro: dig (L2), refill (L3)
    vis(RM, macro, f)
    dig = smooth((t - t2 - 0.25) / (t3 - t2 - 0.35)); fill = smooth((t - t3 - 0.20) / (t4 - t3 - 0.45))
    for k, o in enumerate(COLS):
        h = CH - PIT.get(k, 0) * dig
        vis(o, macro, f, (1, 1, max(h, 0.0001)))
    for j, (k, n) in enumerate(NEWS.items()):
        vis(n, macro and fill > 0.001, f, (1, 1, max(PIT[k] * fill, 0.0001)))
        ob = OBL[j]; ob.location = V((COLS[k].location.x, -0.03, CZ0 + CH - PIT[k] * (1 - fill) + 0.02)); ob.keyframe_insert("location", frame=f)
        vis(ob, macro and t >= t3 + 0.05, f, (0.022,) * 3)
    lv = smooth((t - t3 + 0.10) / 0.5)
    OCL.location = V((20 + 0.45 * lv, -0.01, CZ0 + CH + 0.045 - 0.15 * dig * (1 - lv) + 0.25 * lv)); OCL.keyframe_insert("location", frame=f)
    vis(OCL, macro and t < t3 + 0.40, f)
    vis(L_OLD, macro and t < t3, f); vis(L_OCL, macro and t2 + 0.25 <= t < t3 - 0.05, f)
    vis(L_OBL, macro and t >= t3 + 0.10, f); vis(L_NEWB, macro and t >= t3 + 0.50, f)
    # femur: pink new bone fills in (L4), spongy pulses (L5)
    vis(FM, femur, f)
    g = smooth((t - t4 - 0.3) / 1.2)
    for k, o in enumerate(TRABN):
        on = femur and (t >= t4 + 0.3 + 0.12 * k)
        vis(o, on, f, (1.0 + 0.25 * (t >= t5) * abs(math.sin(t * 7 + k)),) * 3)
    for k, o in enumerate(PATCH): vis(o, femur and t >= t4 + 0.6 + 0.4 * k, f, (1, 1, 1))
    vis(L_TENTH, femur and t4 + 0.25 <= t < t5 - 0.05, f)
    vis(L_SPONGY, femur and t >= t5 + 0.05, f); vis(L_SOLID, femur and t >= t5 + 0.45, f)

def shot(x, zc, height, lift=0.12, y=0.0): return (V((x, y - height / 0.6857, zc + lift)), V((x, y, zc)))
H0 = shot(0.0, 1.00, 2.10, 0.15); H1 = shot(0.0, 1.02, 1.98, 0.15)
K0, K1 = shot(20.0, 1.24, 1.42, 0.0), shot(20.0, 1.24, 1.34, 0.0)
B0, B1 = shot(40.0, BZ + 0.28, 0.98, 0.0), shot(40.0, BZ + 0.28, 0.92, 0.0)
M0, M1 = shot(MX + 0.18, 1.02, 1.15, 0.06), shot(MX + 0.16, 1.03, 1.05, 0.06)
SEG = [(0.0, C2, H0, H1), (C2, C4, K0, K1), (C4, C6, B0, B1), (C6, C7, M0, M1), (C7, T_LOOP, H1, H0), (T_LOOP, DUR + 0.01, H0, H0)]
for f in range(0, N + 1):
    t = f / FPS; sg = next((s for s in SEG if s[0] <= t < s[1]), SEG[-1]); u = smooth((t - sg[0]) / (sg[1] - sg[0]))
    cam.location = sg[2][0].lerp(sg[3][0], u); cam.keyframe_insert("location", frame=f); tgt.location = sg[2][1].lerp(sg[3][1], u); tgt.keyframe_insert("location", frame=f)

json.dump({"t_loop": T_LOOP, "t_card": tc, "cuts": [C2, C4, C6, C7], "t": [t2, t3, t4, t5, t6, t7], "tb": t5}, open("/home/claude/reel/beats.json", "w"), indent=1)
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
