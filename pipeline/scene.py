"""The Impossible Lab #47 - your stomach lining is days old (N18, W-lane, E29 care-stake r3).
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

# ================= episode 47: your stomach lining is days old (N18, W-lane, E29 r3) =================
# Hook: kitchen, dad eating stew at the table; YOUR hand holds a bowl of stew (E22, camera-space).
# L2-L3: stomach cut-away: green acid pool dissolving meat cubes; acid dots bounce off the white mucus layer.
# L4-L5: macro of the surface lining: worn cells shed upward, new cells grow from the base, DAY 1..6 counter.
# L6: open fridge, pot of stew labelled 7 DAYS. L7: back to the hook framing, "LINING: 3-6 DAYS OLD". Loop to frame 0.
M_KWALL = mat("kwall", (0.50, 0.42, 0.32), 0.85); M_FLOOR = mat("floor", (0.30, 0.20, 0.12), 0.5)
M_WOOD = mat("wood", (0.36, 0.22, 0.11), 0.55); M_DKG = mat("dkg", (0.03, 0.035, 0.045), 0.5); M_PANTS = mat("pants", (0.16, 0.14, 0.12), 0.8)
M_SKIN = mat("skin", (0.62, 0.40, 0.27), 0.55); M_SKIN2 = mat("skin2", (0.50, 0.30, 0.19), 0.55)
M_TOP = mat("top", (0.12, 0.32, 0.30), 0.7); M_HAIR = mat("hair", (0.14, 0.10, 0.08), 0.4); M_EYE = mat("eye", (0.02, 0.02, 0.02), 0.3)
M_SLEEVE = mat("sleeve", (0.10, 0.30, 0.55), 0.7)
M_BOWL = mat("bowl", (0.85, 0.82, 0.76), 0.3); M_STEW = mat("stew", (0.42, 0.18, 0.06), 0.35); M_CARROT = mat("carrot", (0.95, 0.38, 0.05), 0.4)
M_FRIDGE = mat("fridge", (0.88, 0.89, 0.90), 0.3); M_FIN = mat("fin", (0.9, 0.95, 1.0), 0.5, 0, (0.85, 0.92, 1.0), 1.2)
M_POT = mat("pot", (0.55, 0.57, 0.60), 0.25, 0.9)
M_WHITE = mat("lblw", (1, 1, 1), 0.4, 0, (1, 1, 1), 2.5); M_AMB = mat("lbla", (1.0, 0.36, 0.01), 0.4, 0, (1.0, 0.30, 0.0), 1.0)
M_PINKL = mat("lblp", (1.0, 0.6, 0.7), 0.4, 0, (1.0, 0.25, 0.40), 1.0); M_GRAYL = mat("lblg", (0.6, 0.6, 0.6), 0.4, 0, (0.45, 0.45, 0.45), 1.0)
M_PLATE = mat("plate", (0.012, 0.016, 0.028), 0.9); M_COLD = mat("cold", (0.05, 0.03, 0.04), 0.9)
M_WALL = mat("swall", (0.45, 0.08, 0.10), 0.6); M_LIN = mat("lining", (0.85, 0.42, 0.48), 0.5)
M_MUC = mat("mucus", (0.92, 0.94, 0.96), 0.3, 0, (0.75, 0.85, 0.95), 0.35); M_CAV = mat("cav", (0.10, 0.03, 0.04), 0.8)
M_ACID = mat("acid", (0.45, 0.85, 0.10), 0.2, 0, (0.30, 0.85, 0.0), 0.6); M_ADOT = mat("adot", (0.5, 1.0, 0.2), 0.3, 0, (0.35, 1.0, 0.0), 1.0)
M_ACIDL = mat("acidl", (0.5, 1.0, 0.2), 0.4, 0, (0.25, 0.9, 0.0), 1.0)
M_MEAT = mat("meat", (0.40, 0.16, 0.08), 0.6); M_CELL = mat("cell", (0.88, 0.45, 0.52), 0.5); M_NUC = mat("nuc", (0.35, 0.10, 0.30), 0.5)
M_WORN = mat("worn", (0.45, 0.40, 0.40), 0.8); M_BASE = mat("basem", (0.40, 0.07, 0.09), 0.6)
M_NEW = mat("newc", (1.0, 0.55, 0.62), 0.45, 0, (1.0, 0.35, 0.45), 0.25)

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

# ---------- kitchen (x = 0) ----------
KT = empty("kt")
box((0, 0.75, 1.5), (4, 0.06, 3.0), M_KWALL, "kwall", KT); box((0, 0, -0.02), (4, 3, 0.04), M_FLOOR, "kfloor", KT)
box((-0.55, 0.71, 1.55), (0.50, 0.04, 0.45), mat("kwin", (0.55, 0.70, 0.85), 0.5, 0, (0.55, 0.72, 0.95), 0.8), "kwin", KT)
box((0, -0.05, 0.74), (1.0, 0.55, 0.04), M_WOOD, "ttop", KT)
for sx in (-1, 1):
    for sy in (-1, 1): box((sx * 0.44, -0.05 + sy * 0.22, 0.36), (0.04, 0.04, 0.72), M_WOOD, "tleg", KT)
MX = -0.10
box((MX, 0.55, 0.75), (0.42, 0.05, 0.70), M_WOOD, "chairbk", KT); box((MX, 0.40, 0.44), (0.42, 0.36, 0.04), M_WOOD, "chairs", KT)
DAD = empty("dad", (MX, 0.38, 0.50), KT)
el_((0, 0, 0.26), (0.18, 0.13, 0.27), M_TOP, "dtor", DAD, 20); el_((0, 0, 0.64), (0.10, 0.11, 0.12), M_SKIN, "dhead", DAD, 24)
el_((0, 0.02, 0.69), (0.104, 0.108, 0.085), M_HAIR, "dhair", DAD, 24)
for sx in (-1, 1):
    sphere((sx * 0.036, -0.10, 0.655), 0.012, M_EYE, "deye", DAD, 8)
    cyl_between((sx * 0.060, -0.101, 0.690), (sx * 0.018, -0.104, 0.693), 0.005, M_HAIR, DAD, "brow", False, 6)
    el_((sx * 0.100, 0.0, 0.635), (0.014, 0.020, 0.028), M_SKIN, "dear", DAD, 12)
    cyl_between((sx * 0.19, 0, 0.44), (sx * 0.22, -0.16, 0.25), 0.045, M_TOP, DAD, "darm", True, 10)
    cyl_between((sx * 0.22, -0.16, 0.25), (sx * 0.10, -0.33, 0.27), 0.036, M_SKIN, DAD, "dfarm", True, 10)
for k in range(5):
    a, b = -0.026 + k * 0.0104, -0.026 + (k + 1) * 0.0104; zf = lambda x: 0.585 + 9.0 * x * x
    cyl_between((a, -0.098, zf(a)), (b, -0.098, zf(b)), 0.0045, M_EYE, DAD, "mouth", False, 6)
open_cyl((MX, -0.12, 0.79), 0.085, 0.07, M_BOWL, "dbowl", 0.006, 32).parent = KT
cyl((MX, -0.12, 0.805), 0.078, 0.01, M_STEW, "dstew", parent=KT)
for k in range(4): box((MX - 0.04 + 0.027 * k, -0.12 + 0.02 * math.sin(k * 2), 0.815), (0.018, 0.018, 0.012), M_CARROT, "dcar", KT)
cyl_between((MX + 0.05, -0.14, 0.81), (MX + 0.12, -0.22, 0.88), 0.006, M_POT, KT, "spoon", True, 8)
# fridge (open shell) to the right, out of the hook frame
FX, FY = 0.98, 0.38; FW, FD, FH = 0.62, 0.60, 1.75
box((FX, FY + FD / 2 - 0.02, FH / 2), (FW, 0.04, FH), M_FIN, "fback", KT)
for sx in (-1, 1): box((FX + sx * (FW / 2 - 0.02), FY, FH / 2), (0.04, FD, FH), M_FRIDGE, "fside", KT)
box((FX, FY, FH - 0.02), (FW, FD, 0.04), M_FRIDGE, "ftop", KT); box((FX, FY, 0.06), (FW, FD, 0.12), M_FRIDGE, "fbot", KT)
for z in (0.75, 1.15): box((FX, FY, z), (FW - 0.06, FD - 0.06, 0.015), mat("shelf", (0.8, 0.9, 1.0), 0.1, 0, (0.7, 0.85, 1.0), 0.4), "shelf", KT)
DOOR = empty("door", (FX + FW / 2, FY - FD / 2, 0), KT); DOOR.rotation_euler = (0, 0, math.radians(-105))
box((-FW / 2, -0.03, FH / 2), (FW, 0.05, FH), M_FRIDGE, "fdoor", DOOR)
POTC = V((FX - 0.02, FY - 0.08, 1.16))
cyl(POTC + V((0, 0, 0.075)), 0.12, 0.15, M_POT, "pot", parent=KT); cyl(POTC + V((0, 0, 0.155)), 0.125, 0.012, M_POT, "lid", parent=KT)
sphere(POTC + V((0, 0, 0.17)), 0.015, M_DKG, "knob", KT, 10)
box((FX + 0.17, FY - 0.10, 0.95), (0.08, 0.08, 0.38), mat("jug", (0.95, 0.95, 0.92), 0.4), "jug", KT)
L_STEW = label("STEW · 7 DAYS", (POTC.x, POTC.y - 0.14, POTC.z + 0.075), 0.040, M_AMB)
L_LIN = label("STOMACH LINING: 3–6 DAYS", (MX, -0.10, 1.38), 0.068, M_PINKL)

# ---------- stomach cut-away (x = 20) ----------
SX, SZ = 20.0, 1.22
ROT = math.radians(28)
def half_ell(name, c, r, m, zcut=None, seg=48):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=seg, ring_count=seg // 2, radius=1.0, location=(0, 0, 0)); o = bpy.context.object; o.name = name
    o.scale = r; bpy.ops.object.transform_apply(scale=True)
    bm = bmesh.new(); bm.from_mesh(o.data)
    from mathutils import Matrix
    bmesh.ops.rotate(bm, verts=bm.verts, cent=(0, 0, 0), matrix=Matrix.Rotation(ROT, 3, "Y"))
    res = bmesh.ops.bisect_plane(bm, geom=bm.verts[:] + bm.edges[:] + bm.faces[:], plane_co=(0, 0, 0), plane_no=(0, 1, 0), clear_inner=True)
    cut = [e for e in res["geom_cut"] if isinstance(e, bmesh.types.BMEdge)]
    bmesh.ops.contextual_create(bm, geom=cut)
    if zcut is not None:
        bmesh.ops.bisect_plane(bm, geom=bm.verts[:] + bm.edges[:] + bm.faces[:], plane_co=(0, 0, zcut), plane_no=(0, 0, 1), clear_outer=True)
    bm.to_mesh(o.data); bm.free()
    o.location = c; return link(o, m)
SR = V((0.40, 0.30, 0.56))
ST = empty("st")
for nm, k, dy, m in (("wall", 1.0, 0.0, M_WALL), ("lin", 0.88, -0.003, M_LIN), ("muc", 0.82, -0.006, M_MUC), ("cav", 0.77, -0.009, M_CAV)):
    half_ell(nm, (SX, dy, SZ), tuple(SR * k), m).parent = ST
ACIDZ = -0.12
half_ell("acid", (SX, -0.012, SZ), tuple(SR * 0.77), M_ACID, zcut=ACIDZ).parent = ST
cyl_between((SX - 0.12, 0.0, SZ + 0.50), (SX - 0.30, 0.0, SZ + 0.85), 0.07, M_WALL, ST, "esoph", False, 16)
cyl_between((SX + 0.22, 0.0, SZ - 0.40), (SX + 0.42, 0.0, SZ - 0.55), 0.06, M_WALL, ST, "duod", False, 16)
noshadow(box((SX, 0.5, 1.3), (6, 0.05, 6), M_COLD, "sback", ST))
MEAT = []
for k in range(5):
    p = V((SX - 0.16 + 0.08 * k, -0.04, SZ + ACIDZ - 0.05 - 0.05 * math.sin(k * 1.7)))
    o = box((0, 0, 0), (1, 1, 1), M_MEAT, "meat"); o.location = p; o.rotation_euler = (0.3 * k, 0.5, 0.2 * k); MEAT.append((o, p, 0.055 - 0.004 * k))
# acid dots: from inside the acid towards the wall, bounced back at the mucus
DIRS = [V((math.cos(a), 0, math.sin(a))) for a in [math.radians(x) for x in (200, 225, 250, 275, 300, 325, 345, 185, 160)]]
def ell_r(d):  # radius of the cavity ellipse (rotated) along direction d in the xz plane
    c, s = math.cos(-ROT), math.sin(-ROT); x, z = d.x * c + d.z * s, -d.x * s + d.z * c
    return 1.0 / math.sqrt((x / (SR.x * 0.77)) ** 2 + (z / (SR.z * 0.77)) ** 2)
ADOT = [(sphere((0, 0, 0), 1.0, M_ADOT, "adot", None, 10), d, k / 9) for k, d in enumerate(DIRS)]
for o, *_ in ADOT: noshadow(o)
L_ACID = label("ACID", (SX + 0.05, -0.12, SZ + 0.12), 0.075, M_ACIDL)
L_MUC = label("MUCUS", (SX - 0.02, -0.12, SZ + 0.30), 0.065, M_WHITE)

# ---------- lining macro (x = 40) ----------
CZ0 = 1.08; CH = 0.30; NC = 9; CW = 0.072
CL = empty("cl")
noshadow(box((40, 0.40, 1.3), (6, 0.05, 6), mat("lumen", (0.10, 0.22, 0.04), 0.9, 0, (0.10, 0.30, 0.02), 0.15), "lback", CL))
box((40, 0, CZ0 - 0.03), (NC * CW + 0.10, 0.12, 0.06), M_BASE, "basem", CL)
box((40, 0, CZ0 - 0.30), (NC * CW + 0.10, 0.12, 0.48), M_WALL, "subm", CL)
MUCB = bar((40, 0, CZ0 + CH + 0.005), (NC * CW + 0.10, 0.11, 0.06), M_MUC, "mucb", CL)
OLD, WORN, NEW = [], [], []
order = [4, 1, 7, 2, 6, 0, 8, 3, 5]
for k in range(NC):
    x = 40 - (NC - 1) / 2 * CW + k * CW
    o = bar((x, 0, CZ0), (CW - 0.006, 0.09, CH), M_CELL, "cell", CL); sphere((0, -0.046, 0.07), 0.016, M_NUC, "nuc", o, 10)
    w = bar((x, 0, CZ0), (CW - 0.006, 0.09, CH), M_WORN, "worn")
    n = bar((x, 0, CZ0), (CW - 0.006, 0.09, 1.0), M_NEW, "newc")
    OLD.append(o); WORN.append(w); NEW.append(n)
GDOT = [sphere((40 - 0.30 + 0.6 * random.random(), -0.06, CZ0 + CH + 0.10 + 0.18 * random.random()), 0.010, M_ADOT, "gdot", CL, 8) for _ in range(14)]
L_WORN = label("WORN OUT", (40, -0.08, 1.56), 0.060, M_GRAYL)
L_DAY = label("DAY 1", (40, -0.08, 1.56), 0.075, M_PINKL)
L_NEWC = label("NEW CELLS", (40, -0.08, 1.47), 0.050, M_WHITE)
L_MUC2 = label("MUCUS", (40 + 0.27, -0.08, CZ0 + CH + 0.035), 0.030, M_DKG)
for o in (L_STEW, L_LIN, L_ACID, L_MUC, L_WORN, L_DAY, L_NEWC): plate(o)

def _day(scene, *a):
    t = scene.frame_current / FPS
    d = 1 + int(5.999 * max(0.0, min(1.0, (t - t5 - 0.15) / (t6 - 0.35 - t5 - 0.15))))
    L_DAY.data.body = f"DAY {d}"
bpy.app.handlers.frame_change_pre.append(_day)

# ---------- lights ----------
def area(name, loc, rot, e, size, col):
    o = bpy.data.objects.new(name, bpy.data.lights.new(name, "AREA")); o.data.energy = e; o.data.size = size; o.data.color = col
    o.location = loc; o.rotation_euler = [math.radians(a) for a in rot]; S.collection.objects.link(o); return o
area("lkey", (-0.8, -2.2, 2.6), (55, 0, -25), 150, 1.8, (1.0, 0.88, 0.72)); area("lfill", (1.4, -2.0, 1.4), (80, 0, 30), 55, 1.6, (0.8, 0.88, 1.0))
area("skey", (19.4, -2.2, 2.6), (50, 0, -15), 80, 1.8, (1.0, 0.96, 0.92)); area("ckey", (39.4, -2.0, 2.6), (50, 0, -15), 70, 1.6, (1.0, 0.96, 0.92))

# ---------- camera + your hand holding a bowl of stew (camera space, E22) ----------
cam = bpy.data.objects.new("cam", bpy.data.cameras.new("cam")); S.collection.objects.link(cam); S.camera = cam
cam.data.sensor_fit = "VERTICAL"; cam.data.sensor_height = 24; cam.data.clip_end = 60; cam.data.clip_start = 0.05; cam.data.lens = 35
tgt = empty("tgt"); c = cam.constraints.new("TRACK_TO"); c.target = tgt; c.track_axis = "TRACK_NEGATIVE_Z"; c.up_axis = "UP_Y"
HAND = empty("hand", (0, 0, 0), cam)
BW = empty("bw", (0.105, -0.150, -0.85), HAND); BW.rotation_euler = (math.radians(-58), 0, math.radians(8))
open_cyl((0, 0, 0), 0.068, 0.050, M_BOWL, "pbowl", 0.005, 32).parent = BW
cyl((0, 0, 0.012), 0.063, 0.008, M_STEW, "pstew", parent=BW)
for k in range(5): box((-0.03 + 0.016 * k, 0.015 * math.sin(k * 2.3), 0.018), (0.013, 0.013, 0.008), M_CARROT, "pcar", BW)
el_((0.0, 0.0, -0.036), (0.060, 0.050, 0.016), M_SKIN2, "palm", BW, 20)
for k in range(3):
    xk = -0.030 + 0.030 * k
    cyl_between((xk, -0.045, -0.032), (xk + 0.004, -0.066, 0.004), 0.0105, M_SKIN2, BW, "fing", True, 10)
cyl_between((-0.060, 0.010, -0.025), (-0.070, 0.020, 0.020), 0.0115, M_SKIN2, BW, "thumb", True, 12)
FA0, FA1 = V((0.115, -0.170, -0.88)), V((0.36, -0.52, -0.80))
cyl_between(FA0, FA1, 0.030, M_SKIN2, HAND, "forearm", True, 16); cyl_between(FA0 + (FA1 - FA0) * 0.35, FA1, 0.044, M_SLEEVE, HAND, "cuff", True, 16)

# ---------- animation ----------
for f in range(0, N + 1):
    t = f / FPS
    hook = t < C2 or t >= C7; stom = C2 <= t < C4; cells = C4 <= t < C6; fridge = C6 <= t < C7
    vis(KT, hook or fridge, f); vis(HAND, hook, f)
    vis(L_STEW, fridge and t >= t6 + 0.35, f); vis(L_LIN, hook and t >= t7 + 0.25 and t < tc, f)
    # stomach
    vis(ST, stom, f)
    g = smooth((t - t2 - 0.2) / 1.3)
    for o, p, s0 in MEAT:
        o.location = p + V((0, 0, 0.012 * math.sin(t * 3 + p.x * 40))); o.keyframe_insert("location", frame=f)
        vis(o, stom, f, (s0 * (1 - 0.6 * g),) * 3)
    for o, d, ph in ADOT:
        q = ((t - C2) * 0.9 + ph) % 1.0; tri = 1 - abs(2 * q - 1)   # out to the mucus and back
        rr = ell_r(d) * (0.25 + 0.72 * tri)
        o.location = V((SX, -0.05, SZ)) + d * rr; o.keyframe_insert("location", frame=f)
        vis(o, stom and t >= t3 - 0.1, f, (0.016,) * 3)
    vis(L_ACID, stom and t >= t2 + 0.25, f); vis(L_MUC, stom and t >= t3 + 0.30, f)
    # lining macro
    vis(CL, cells, f); vis(MUCB, cells, f, (1, 1, 1.0))
    for rank, k in enumerate(order):
        ts = t4 + 0.35 + rank * (t5 - t4 - 0.4) / NC          # shed time
        tn = t5 + 0.15 + rank * (t6 - 0.35 - t5 - 0.15) / NC   # regrow time
        o, w, n = OLD[k], WORN[k], NEW[k]
        vis(o, cells and t < ts - 0.25, f)
        u = (t - ts) / 0.9
        w.location = V((o.location.x, 0, CZ0 + 0.45 * smooth(u))); w.keyframe_insert("location", frame=f)
        vis(w, cells and ts - 0.25 <= t < ts + 0.9, f, (1, 1, max(0.0001, 1 - 0.7 * smooth(u))))
        hgt = CH * smooth((t - tn) / 0.45)
        vis(n, cells and t >= tn, f, (1, 1, max(hgt, 0.0001)))
    vis(L_WORN, cells and t4 + 0.3 <= t < t5 - 0.05, f); vis(L_DAY, cells and t >= t5 + 0.05, f); vis(L_NEWC, cells and t >= t5 + 0.35, f)
    vis(L_MUC2, cells, f)
    for k, o in enumerate(GDOT):
        o.location = V((o.location.x, -0.06, CZ0 + CH + 0.09 + 0.06 * abs(math.sin(t * 4 + k)))); o.keyframe_insert("location", frame=f)

def shot(x, zc, height, lift=0.12, y=0.0): return (V((x, y - height / 0.6857, zc + lift)), V((x, y, zc)))
H0 = shot(0.0, 1.00, 2.10, 0.15); H1 = shot(0.0, 1.02, 1.98, 0.15)
K0, K1 = shot(20.0, 1.36, 1.95, 0.0), shot(20.0, 1.34, 1.85, 0.0)
B0, B1 = shot(40.0, 1.30, 1.50, 0.0), shot(40.0, 1.31, 1.40, 0.0)
F0 = (V((0.62, -1.25, 1.40)), V((0.96, 0.25, 1.18))); F1 = (V((0.68, -1.05, 1.38)), V((0.96, 0.25, 1.19)))
SEG = [(0.0, C2, H0, H1), (C2, C4, K0, K1), (C4, C6, B0, B1), (C6, C7, F0, F1), (C7, T_LOOP, H1, H0), (T_LOOP, DUR + 0.01, H0, H0)]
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
