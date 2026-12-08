"""The Impossible Lab #32 - paper boat vs cargo ship: why both float (CORE V13, lane D, E22 hand constant).
Usage: python3 scene.py [start end [step]] | [f1,f2,...] | [f]  [--force]   (no args = all frames)
"""
import bpy, addon_utils, math, random, sys, os, json, time
from mathutils import Vector
from config import FPS, FRAMES as N, DUR

random.seed(32)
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


# ================= episode 32: paper boat vs cargo ship (CORE V13, lane D) =================
# Hook (t = 0): raised 3/4 view of a glass tank of water on a kitchen counter. A CARGO SHIP model (container stacks) floats
# at the back left; YOUR hand (from the bottom edge) holds a white PAPER BOAT above the water on the right and lets go at
# 0.10 s -> it lands and bobs. L2: low view through the front pane, a steel bolt drops and sinks to the floor. L3: set B,
# giant cut-away of a steel hull floating in water, "AIR" inside. L4: three crates drop in, the hull settles deeper and the
# volume below the waterline glows blue ("WATER PUSHED ASIDE"). L5: back at the tank, a teaspoon of water beside the paper
# boat. L6: on the cargo ship, extra container tiers stack up, it settles a little. L7: the paper boat turns grey (wet),
# sags and sinks lower. After the card: hook state again, boat drops at 14.70 s (loop).
def loft(name, bot, z0, top, z1, m, parent=None):
    me = bpy.data.meshes.new(name); bm = bmesh.new()
    vb = [bm.verts.new((x, y, z0)) for x, y in bot]; vt = [bm.verts.new((x, y, z1)) for x, y in top]
    n = len(bot)
    for i in range(n):
        j = (i + 1) % n; bm.faces.new((vb[i], vb[j], vt[j], vt[i]))
    bm.faces.new(list(reversed(vb))); bm.faces.new(vt)
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces); bm.to_mesh(me); bm.free()
    o = bpy.data.objects.new(name, me); S.collection.objects.link(o); return link(o, m, parent)

M_WALL = mat("wall", (0.30, 0.26, 0.22), 0.9)
M_FLOOR = noise_mat("floor", (0.10, 0.06, 0.035), (0.16, 0.10, 0.06), 3.0, 0.5)
M_CTR = noise_mat("counter", (0.06, 0.06, 0.065), (0.12, 0.12, 0.13), 40.0, 0.35)
M_CAB = mat("cab", (0.12, 0.18, 0.22), 0.5)
M_FRAME = mat("frame", (0.02, 0.02, 0.022), 0.35)
def pane_mat(name):
    m = bpy.data.materials.new(name); m.use_nodes = True; nt = m.node_tree
    for n in list(nt.nodes):
        if n.type != "OUTPUT_MATERIAL": nt.nodes.remove(n)
    out = next(n for n in nt.nodes if n.type == "OUTPUT_MATERIAL")
    tr = nt.nodes.new("ShaderNodeBsdfTransparent"); tr.inputs[0].default_value = (0.95, 0.98, 0.99, 1)
    gl = nt.nodes.new("ShaderNodeBsdfGlossy"); gl.inputs["Roughness"].default_value = 0.05; gl.inputs["Color"].default_value = (0.8, 0.85, 0.9, 1)
    fr = nt.nodes.new("ShaderNodeLayerWeight"); fr.inputs["Blend"].default_value = 0.2
    pw = nt.nodes.new("ShaderNodeMath"); pw.operation = "POWER"; pw.inputs[1].default_value = 4.0
    ml = nt.nodes.new("ShaderNodeMath"); ml.operation = "MULTIPLY"; ml.inputs[1].default_value = 0.35
    nt.links.new(fr.outputs["Facing"], pw.inputs[0]); nt.links.new(pw.outputs[0], ml.inputs[0])
    mx = nt.nodes.new("ShaderNodeMixShader"); nt.links.new(ml.outputs[0], mx.inputs[0])
    nt.links.new(tr.outputs[0], mx.inputs[1]); nt.links.new(gl.outputs[0], mx.inputs[2]); nt.links.new(mx.outputs[0], out.inputs[0])
    return m
M_PANE = pane_mat("pane")
M_WATER = liquid("water", (0.30, 0.62, 0.72), (0.25, 0.40, 0.48), 0.0)
M_TFLOOR = noise_mat("tfloor", (0.02, 0.06, 0.10), (0.05, 0.12, 0.18), 20.0, 0.9)
M_STEEL = mat("steel", (0.40, 0.42, 0.45), 0.35, 0.85)
M_STEELD = mat("steeld", (0.16, 0.17, 0.19), 0.45, 0.6)
M_HULL = mat("hullred", (0.45, 0.05, 0.04), 0.45, 0.2)
M_HULLB = mat("hullblk", (0.04, 0.045, 0.05), 0.5, 0.2)
M_BRIDGE = mat("bridge", (0.85, 0.86, 0.84), 0.5)
CCOL = [(0.55, 0.08, 0.05), (0.05, 0.20, 0.50), (0.08, 0.35, 0.18), (0.75, 0.38, 0.05), (0.35, 0.36, 0.38), (0.70, 0.62, 0.10)]
M_CONT = [mat(f"cont{i}", c, 0.6) for i, c in enumerate(CCOL)]
M_SKIN = mat("skin", (0.42, 0.26, 0.17), 0.55)
M_NAIL = mat("nail", (0.85, 0.70, 0.64), 0.3)
M_CRATE = mat("crate", (0.80, 0.42, 0.06), 0.6)
M_FROST = liquid("frost", (0.97, 0.99, 1.0), (1.0, 1.0, 1.0), 0.15)
M_WHITE = mat("lblw", (1, 1, 1), 0.4, 0, (1, 1, 1), 3.0)
M_AMB = mat("lbla", (1.0, 0.55, 0.08), 0.4, 0, (1.0, 0.5, 0.06), 3.0)
M_RED = mat("redl", (0.9, 0.04, 0.02), 0.4, 0, (1.0, 0.06, 0.03), 3.0)
M_BLUEL = mat("bluel", (0.4, 0.8, 1.0), 0.4, 0, (0.4, 0.8, 1.0), 3.0)
# displaced-water glow (blue, semi-transparent emissive)
M_DISP = bpy.data.materials.new("disp"); M_DISP.use_nodes = True
_nt = M_DISP.node_tree
for n in list(_nt.nodes):
    if n.type != "OUTPUT_MATERIAL": _nt.nodes.remove(n)
_o = next(n for n in _nt.nodes if n.type == "OUTPUT_MATERIAL")
_em = _nt.nodes.new("ShaderNodeEmission"); _em.inputs[0].default_value = (0.15, 0.55, 1.0, 1); _em.inputs[1].default_value = 2.5
_tr = _nt.nodes.new("ShaderNodeBsdfTransparent"); _mx = _nt.nodes.new("ShaderNodeMixShader"); _mx.inputs[0].default_value = 0.35
_nt.links.new(_tr.outputs[0], _mx.inputs[1]); _nt.links.new(_em.outputs[0], _mx.inputs[2]); _nt.links.new(_mx.outputs[0], _o.inputs[0])
# paper: dry white -> wet grey, keyed factor
M_PAPER = bpy.data.materials.new("paper"); M_PAPER.use_nodes = True
_nt = M_PAPER.node_tree; _b = _nt.nodes["Principled BSDF"]; _b.inputs["Roughness"].default_value = 0.85
_mx2 = _nt.nodes.new("ShaderNodeMix"); _mx2.data_type = "RGBA"
_mx2.inputs["A"].default_value = (0.92, 0.92, 0.90, 1); _mx2.inputs["B"].default_value = (0.16, 0.19, 0.22, 1)
_nt.links.new(_mx2.outputs["Result"], _b.inputs["Base Color"]); WET = _mx2.inputs["Factor"]
_b.inputs["Emission Color"].default_value = (1, 1, 1, 1); PEM = _b.inputs["Emission Strength"]

world = bpy.data.worlds.new("w"); S.world = world; world.use_nodes = True
WBG = world.node_tree.nodes["Background"]; WBG.inputs[0].default_value = (0.20, 0.22, 0.26, 1); WBG.inputs[1].default_value = 0.6
S.view_settings.exposure = -0.4

# ---------- timing ----------
t2, t3, t4, t5, t6, t7 = (L[i]["start"] for i in range(2, 8))
tc = CARD_START
T_LOOP = tc + 0.25
TREL = [0.10, 14.70]
WL = 1.12
G = 9.81
def clamp01(x): return max(0.0, min(1.0, x))

# ---------- kitchen + tank (set A) ----------
bpy.ops.mesh.primitive_plane_add(size=1, location=(0, 0, 0)); g = bpy.context.object; g.scale = (30, 30, 1); link(g, M_FLOOR)
box((1.5, 0.75, 1.5), (8, 0.05, 3), M_WALL, "wall")
box((0, 0.10, 0.45), (1.6, 0.9, 0.86), M_CAB, "cabA")
box((0, 0.10, 0.88), (1.66, 0.94, 0.04), M_CTR, "ctrA")
TX, TY, Z0, Z1 = 0.36, 0.19, 0.90, 1.20
box((0, 0, Z0 + 0.008), (0.74, 0.40, 0.016), M_FRAME, "tbase")
for (x, y) in ((-TX, -TY), (TX, -TY), (-TX, TY), (TX, TY)):
    box((x, y, (Z0 + Z1) / 2), (0.012, 0.012, Z1 - Z0), M_FRAME, "tpost")
box((0, -TY, Z1), (0.74, 0.012, 0.012), M_FRAME, "trim"); box((0, TY, Z1), (0.74, 0.012, 0.012), M_FRAME, "trim")
for sx in (-1, 1): box((sx * TX, 0, Z1), (0.012, 0.40, 0.012), M_FRAME, "trim")
for y_ in (-TY, TY):
    o = box((0, y_, (Z0 + Z1) / 2), (0.71, 0.004, Z1 - Z0), M_PANE, "pane"); o.visible_shadow = False
for sx in (-1, 1):
    o = box((sx * TX, 0, (Z0 + Z1) / 2), (0.004, 0.37, Z1 - Z0), M_PANE, "pane"); o.visible_shadow = False
box((0, 0, Z0 + 0.02), (0.70, 0.36, 0.008), M_TFLOOR, "tankfloor")
box((0, TY - 0.006, (Z0 + Z1) / 2), (0.70, 0.006, Z1 - Z0 - 0.02), M_TFLOOR, "tankback")
WATER = box((0, 0, (Z0 + 0.016 + WL) / 2), (0.70, 0.36, WL - Z0 - 0.016), M_WATER, "water"); WATER.visible_shadow = False

# ---------- cargo ship model (length 0.36, back left) ----------
SX0, SY0 = -0.10, 0.065
SHIP = empty("ship", (SX0, SY0, WL))
SW = 0.030
outline = [(-0.18, -SW), (0.12, -SW), (0.18, 0.0), (0.12, SW), (-0.18, SW)]
loft("hullB", [(x * 0.97, y * 0.85) for x, y in outline], -0.028, outline, -0.004, M_HULL, SHIP)
loft("hullT", outline, -0.004, outline, 0.016, M_HULLB, SHIP)
box((-0.15, 0, 0.040), (0.035, 0.056, 0.048), M_BRIDGE, "bridge", SHIP)
box((-0.15, 0, 0.066), (0.030, 0.066, 0.004), M_BRIDGE, "bwing", SHIP)
box((-0.165, 0, 0.040), (0.010, 0.012, 0.03), M_STEELD, "funnel", SHIP)
CONT = []   # (tier, object)
CL, CW, CH = 0.034, 0.017, 0.013
for tier in range(4):
    for bx in range(7):
        for by in range(3):
            x = -0.11 + bx * (CL + 0.004); y = (by - 1) * (CW + 0.002)
            o = box((x, y, 0.016 + CH / 2 + tier * CH), (CL, CW, CH * 0.96), random.choice(M_CONT), "cont", SHIP)
            CONT.append((tier, bx, by, o))

# ---------- paper boat (origin = bottom centre, bow +x) ----------
BX0, BY0 = 0.15, -0.065
BOAT = empty("boat", (BX0, BY0, WL))
bot = [(-0.030, -0.011), (0.030, -0.011), (0.030, 0.011), (-0.030, 0.011)]
top = [(-0.056, -0.017), (0.056, -0.017), (0.056, 0.017), (-0.056, 0.017)]
loft("bhull", bot, 0.0, top, 0.022, M_PAPER, BOAT)
loft("bsail", [(-0.030, -0.006), (0.030, -0.006), (0.030, 0.006), (-0.030, 0.006)], 0.020,
     [(-0.002, -0.0015), (0.002, -0.0015), (0.002, 0.0015), (-0.002, 0.0015)], 0.062, M_PAPER, BOAT)
B_FLOAT = WL - 0.004
CZ0 = WL + 0.055
def boat_state(t):
    """(z, tilt_deg, wet)"""
    if t >= T_LOOP:
        if t < TREL[1]: return CZ0, 0, 0
        rel = TREL[1]
    else:
        rel = TREL[0]
    s = t - rel
    if s < 0: return CZ0, 0, 0
    ge = 3.5; th = math.sqrt(2 * (CZ0 - B_FLOAT) / ge)
    if s < th: return CZ0 - 0.5 * ge * s * s, 4 * s / th, 0
    u = s - th; w = 2 * math.pi * 2.0
    z = B_FLOAT - 0.006 * math.exp(-3.0 * u) * math.sin(w * u); tilt = 4 * math.exp(-2.5 * u) * math.cos(w * u)
    if t < T_LOOP and t >= t7:
        k = smooth((t - t7 - 0.15) / 1.35); return z - 0.030 * k, tilt + 12 * k, k
    return z, tilt, 0

# ---------- your hand (E22 constant) ----------
HAND = empty("hand")
GP = V((BX0, BY0, CZ0 + 0.062))
TH_TIP = GP + V((-0.004, -0.008, 0.002)); IX_TIP = GP + V((0.004, 0.008, 0.004))
PALM = GP + V((0.012, -0.050, 0.060))
cyl_between(TH_TIP, TH_TIP + V((0.016, -0.020, 0.040)), 0.0085, M_SKIN, HAND, "thumb", True, 12)
cyl_between(TH_TIP + V((0.016, -0.020, 0.040)), PALM + V((-0.01, -0.02, -0.01)), 0.0095, M_SKIN, HAND, "thumb2", True, 12)
K1 = IX_TIP + V((0.004, -0.002, 0.030)); K2 = K1 + V((0.010, -0.020, 0.025))
cyl_between(IX_TIP, K1, 0.0080, M_SKIN, HAND, "index1", True, 12)
cyl_between(K1, K2, 0.0088, M_SKIN, HAND, "index2", True, 12)
for dx in (0.014, 0.026, 0.037):
    b0 = K2 + V((dx, -0.004, -0.004))
    cyl_between(b0, b0 + V((0.003, 0.010, -0.024)), 0.0082, M_SKIN, HAND, "curl", True, 10)
pm = sphere(PALM, 1.0, M_SKIN, "palm", HAND, 18); pm.scale = (0.040, 0.050, 0.026); pm.rotation_euler = (math.radians(-40), 0, math.radians(-20))
nl = sphere(TH_TIP + V((0, -0.006, 0.003)), 1.0, M_NAIL, "nail", HAND, 10); nl.scale = (0.006, 0.003, 0.007)
cyl_between(PALM + V((0.01, -0.03, -0.01)), (0.17, -0.50, 1.24), 0.030, M_SKIN, HAND, "forearm", True, 16)
def hand_off(t):
    for rel in TREL:
        if rel - 0.5 <= t < rel + 0.9:
            if t < rel: return V((0, 0, 0))
            u = clamp01((t - rel) / 0.35); return V((0.01, -0.06, 0.05)) * (u ** 0.7) + V((0.02, -0.30, -0.05)) * clamp01((t - rel - 0.45) / 0.4)
    return V((0, 0, 0)) if T_LOOP <= t < TREL[1] else V((0.15, -0.5, -0.3))
bpy.ops.mesh.primitive_torus_add(major_radius=1.0, minor_radius=0.04, location=(BX0, BY0, WL + 0.001)); RING = bpy.context.object
link(RING, M_FROST); noshadow(RING)

# ---------- steel bolt (L2) ----------
BOLT = empty("bolt")
cyl((0, 0, 0.004), 0.010, 0.008, M_STEEL, "bhead", verts=6, parent=BOLT)
cyl((0, 0, -0.022), 0.0045, 0.045, M_STEEL, "bshank", verts=12, parent=BOLT)
BXB, BYB = 0.00, -0.08
T_BOLT = t2 + 0.15
BZ_TOP, BZ_FLOOR = 1.19, Z0 + 0.024 + 0.045
def bolt_z(t):
    s = t - T_BOLT
    if s < 0: return BZ_TOP
    th = math.sqrt(2 * (BZ_TOP - WL) / G)
    if s < th: return BZ_TOP - 0.5 * G * s * s
    return max(WL - 0.35 * (s - th) - 0.4 * (s - th) ** 2, BZ_FLOOR)
T_BSPL = T_BOLT + math.sqrt(2 * (BZ_TOP - WL) / G)
DROPS = []
for k in range(10):
    d = sphere((0, 0, 0), random.uniform(0.003, 0.005), M_WATER, "drop", seg=8); noshadow(d)
    a = k * 2 * math.pi / 10; sp = random.uniform(0.2, 0.35)
    DROPS.append((d, V((math.cos(a) * sp, math.sin(a) * sp, random.uniform(0.5, 0.9)))))

# ---------- teaspoon of water (L5) ----------
SPOON = empty("spoon", (BX0 + 0.005, BY0 - 0.005, WL + 0.105))
bw = sphere((0, 0, 0), 1.0, M_STEEL, "bowl", SPOON, 24); bw.scale = (0.024, 0.016, 0.007)
wv = sphere((0, 0, 0.0035), 1.0, M_BLUEL, "spoonwater", SPOON, 20); wv.scale = (0.020, 0.013, 0.0035)
cyl_between((-0.022, 0, 0.002), (-0.085, 0, 0.012), 0.0032, M_STEEL, SPOON, "handle", caps=True, verts=10)
SPOON.rotation_euler = (0, 0, math.radians(-15))

# ---------- set B: giant hull cut-away (x = 4) ----------
XB = 4.0; WLB = 1.00
box((XB, 0.30, 1.0), (2.4, 0.04, 2.0), M_TFLOOR, "backB")
box((XB, 0.0, 0.30), (2.4, 0.6, 0.04), M_TFLOOR, "floorB")
WB = box((XB, 0.0, (0.32 + WLB) / 2), (2.4, 0.56, WLB - 0.32), M_WATER, "waterB"); WB.visible_shadow = False
HW, HH, HT, HD = 0.50, 0.30, 0.014, 0.30
HULLB = empty("hullB", (XB, 0, WLB))
box((0, 0, HT / 2), (HW, HD, HT), M_STEEL, "hb_bottom", HULLB)
for sx in (-1, 1): box((sx * (HW / 2 - HT / 2), 0, HH / 2), (HT, HD, HH), M_STEEL, "hb_wall", HULLB)
box((0, HD / 2 - HT / 2, HH / 2), (HW, HT, HH), M_STEELD, "hb_back", HULLB)
DISP = box((0, 0, 0.5), (HW + 0.01, HD + 0.01, 1.0), M_DISP, "disp"); noshadow(DISP); DISP.visible_glossy = False
CRATES = []
for k in range(3):
    o = box((0, 0, 0), (0.13, 0.20, 0.07), M_CRATE, "crate"); CRATES.append((t4 + 0.15 + 0.45 * k, -0.15 + 0.15 * k, o))
D0, DSTEP = 0.06, 0.035
def hull_draft(t):
    d = D0
    for (tk, _, _) in CRATES:
        land = tk + 0.30
        d += DSTEP * smooth((t - land) / 0.35)
    return d
def crate_z(t, tk, k):
    """crate bottom z in world"""
    draft = hull_draft(t); floor = WLB - draft + HT
    s = t - tk
    if s < 0: return WLB + 0.62
    z = WLB + 0.62 - 0.5 * G * s * s
    return max(z, floor + 0.0)

# ---------- labels ----------
L_BOAT = label("YOUR PAPER BOAT", (0, 0, 0), 0.016, M_WHITE)
L_SHIP = label("CARGO SHIP", (0, 0, 0), 0.020, M_AMB)
L_BOLT = label("STEEL BOLT", (BXB + 0.08, -0.08, 1.06), 0.016, M_WHITE)
L_AIR = label("AIR", (0, 0, 0), 0.075, M_BLUEL)
L_STEELB = label("THIN STEEL SKIN", (0, 0, 0), 0.032, M_WHITE)
L_DISP = label("WATER PUSHED ASIDE", (0, 0, 0), 0.034, M_BLUEL)
L_TSP = label("≈ 1 TEASPOON", (0, 0, 0), 0.014, M_BLUEL)
L_TONS = label("200,000+ TONNES", (0, 0, 0), 0.022, M_AMB)
L_WET = label("SOAKING UP WATER", (0, 0, 0), 0.016, M_RED)
TRACKED = ((L_BOAT, 15), (L_SHIP, 10), (L_BOLT, 10), (L_AIR, 3), (L_STEELB, 15), (L_DISP, 18), (L_TSP, 12), (L_TONS, 15), (L_WET, 16))

# ---------- lights ----------
key = bpy.data.objects.new("key", bpy.data.lights.new("key", "AREA")); key.data.energy = 220; key.data.size = 1.5
key.data.color = (1.0, 0.95, 0.88); key.location = (0.6, -1.2, 2.4); key.rotation_euler = (math.radians(35), 0, math.radians(25)); S.collection.objects.link(key)
fill = bpy.data.objects.new("fill", bpy.data.lights.new("fill", "AREA")); fill.data.energy = 90; fill.data.size = 2.0
fill.data.color = (0.80, 0.88, 1.0); fill.location = (-1.0, -1.0, 1.8); fill.rotation_euler = (math.radians(55), 0, math.radians(-40)); S.collection.objects.link(fill)
keyB = bpy.data.objects.new("keyB", bpy.data.lights.new("keyB", "AREA")); keyB.data.energy = 300; keyB.data.size = 2.0
keyB.data.color = (1.0, 0.95, 0.88); keyB.location = (XB + 0.6, -1.6, 2.2); keyB.rotation_euler = (math.radians(45), 0, math.radians(20)); S.collection.objects.link(keyB)

SETB = (t3 - 0.05, t5 - 0.05)
for f in range(0, N + 1):
    t = f / FPS
    setA = not (SETB[0] <= t < SETB[1])
    z, tilt, wet = boat_state(t)
    BOAT.location = (BX0, BY0, z); BOAT.rotation_euler = (math.radians(tilt), 0, math.radians(-8))
    BOAT.keyframe_insert("location", frame=f); BOAT.keyframe_insert("rotation_euler", frame=f)
    WET.default_value = wet; WET.keyframe_insert("default_value", frame=f)
    PEM.default_value = 0.0; PEM.keyframe_insert("default_value", frame=f)
    HAND.location = hand_off(t); HAND.keyframe_insert("location", frame=f)
    vis(HAND, (t < 1.5) or (t >= T_LOOP), f)
    # landing ring for the boat
    rr = None
    for rel in TREL:
        th = rel + math.sqrt(2 * (CZ0 - B_FLOAT) / 3.5)
        if th <= t < th + 0.8: rr = t - th
    vis(RING, rr is not None, f, base=((0.02 + 0.05 * rr, 0.02 + 0.05 * rr, 0.03) if rr is not None else (1, 1, 1)))
    # ship: bob + settles as containers stack (L6)
    extra = sum(smooth((t - (t6 + 0.15 + 0.35 * (tier - 2))) / 0.3) for tier in (2, 3)) if t < T_LOOP else 0
    bob = 0.0015 * math.sin(2 * math.pi * 0.6 * t)
    SHIP.location = (SX0, SY0, WL + bob - 0.004 * extra); SHIP.keyframe_insert("location", frame=f)
    for tier, bx, by, o in CONT:
        if tier < 2: on = True
        else:
            t_on = t6 + 0.15 + 0.35 * (tier - 2) + 0.03 * (bx + by)
            on = t_on <= t < T_LOOP
        vis(o, on, f)
    # bolt
    BOLT.location = (BXB, BYB, bolt_z(t)); BOLT.rotation_euler = (math.radians(20), math.radians(10), 0)
    BOLT.keyframe_insert("location", frame=f); BOLT.keyframe_insert("rotation_euler", frame=f)
    vis(BOLT, t2 - 0.05 <= t < t3 - 0.05, f)
    for d, v in DROPS:
        s = t - T_BSPL
        if 0 <= s < 0.6:
            pos = V((BXB, BYB, WL)) + V((v.x * s, v.y * s, v.z * s - 4.9 * s * s)); d.location = pos; vis(d, pos.z > WL - 0.004, f)
        else: d.location = (BXB, BYB, WL); vis(d, False, f)
        d.keyframe_insert("location", frame=f)
    # spoon
    vis(SPOON, t5 - 0.05 <= t < t6 - 0.05, f)
    # set B
    dr = hull_draft(t)
    HULLB.location = (XB, 0, WLB - dr); HULLB.keyframe_insert("location", frame=f)
    DISP.location = (XB, -0.003, WLB - dr / 2); vis(DISP, t4 - 0.05 <= t, f, base=(1, 1, dr))
    DISP.keyframe_insert("location", frame=f)
    for tk, cx, o in CRATES:
        o.location = (XB + cx, -0.02, crate_z(t, tk, 0) + 0.035); o.keyframe_insert("location", frame=f)
        vis(o, tk <= t, f)
    # labels
    L_BOAT.location = (BX0 - 0.075, BY0, WL + 0.125); vis(L_BOAT, t < t2 - 0.05, f)
    L_SHIP.location = (SX0, SY0, WL + 0.125); vis(L_SHIP, t < t2 - 0.05, f)
    vis(L_BOLT, T_BSPL <= t < t3 - 0.05, f)
    L_AIR.location = (XB, -0.05, WLB - dr + HH * 0.62); vis(L_AIR, t3 + 0.2 <= t < t4 + 0.15, f)
    L_STEELB.location = (XB, -0.05, WLB - dr + HH + 0.06); vis(L_STEELB, t3 + 0.5 <= t < t4 + 0.15, f)
    L_DISP.location = (XB, -0.20, WLB - dr + 0.035); vis(L_DISP, t4 + 0.9 <= t < t5 - 0.05, f)
    L_TSP.location = (BX0 + 0.005, BY0 - 0.02, WL + 0.145); vis(L_TSP, t5 + 0.2 <= t < t6 - 0.05, f)
    L_TONS.location = (SX0, SY0, WL + 0.135); vis(L_TONS, t6 + 0.6 <= t < t7 - 0.05, f)
    L_WET.location = (BX0 - 0.02, BY0, WL + 0.12); vis(L_WET, t7 + 0.4 <= t < T_LOOP, f)
    for o, _ in TRACKED: o.keyframe_insert("location", frame=f)
    key.data.energy = 220 if setA else 0; key.data.keyframe_insert("energy", frame=f)
    keyB.data.energy = 0 if setA else 300; keyB.data.keyframe_insert("energy", frame=f)

# ---------- camera ----------
cam = bpy.data.objects.new("cam", bpy.data.cameras.new("cam")); S.collection.objects.link(cam); S.camera = cam
cam.data.sensor_fit = "VERTICAL"; cam.data.sensor_height = 24; cam.data.clip_end = 100; cam.data.clip_start = 0.01
tgt = empty("tgt"); c = cam.constraints.new("TRACK_TO"); c.target = tgt
c.track_axis = "TRACK_NEGATIVE_Z"; c.up_axis = "UP_Y"
def fixed(pa, ta, pb=None, tb=None):
    pb = pb or pa; tb = tb or ta
    return (V(pa), V(ta), V(pb), V(tb))
HOOK = fixed((0.04, -0.82, 1.64), (0.03, 0.0, 1.13), (0.04, -0.79, 1.62), (0.03, 0.0, 1.13))
SEG = [
    (0.0, t2 - 0.05, HOOK, 24, 24),
    (t2 - 0.05, t3 - 0.05, fixed((0.02, -0.78, 1.10), (0.02, 0.0, 1.05), (0.02, -0.72, 1.09), (0.02, 0.0, 1.05)), 28, 28),
    (t3 - 0.05, t4 - 0.05, fixed((XB, -1.85, 1.10), (XB, 0.0, 1.03), (XB, -1.75, 1.09), (XB, 0.0, 1.03)), 30, 30),
    (t4 - 0.05, t5 - 0.05, fixed((XB, -1.80, 1.06), (XB, 0.0, 0.98), (XB, -1.85, 1.05), (XB, 0.0, 0.97)), 30, 30),
    (t5 - 0.05, t6 - 0.05, fixed((BX0 - 0.02, -0.42, 1.36), (BX0 - 0.01, BY0, WL + 0.045), (BX0 - 0.02, -0.40, 1.33), (BX0 - 0.01, BY0, WL + 0.045)), 26, 26),
    (t6 - 0.05, t7 - 0.05, fixed((SX0 + 0.02, -0.50, 1.40), (SX0, SY0, WL + 0.04), (SX0 + 0.02, -0.46, 1.37), (SX0, SY0, WL + 0.04)), 26, 26),
    (t7 - 0.05, T_LOOP, fixed((0.06, -0.52, 1.50), (0.08, 0.0, WL + 0.03), (0.10, -0.46, 1.42), (0.12, -0.03, WL + 0.03)), 24, 26),
    (T_LOOP, DUR + 0.01, HOOK, 24, 24),
]
for f in range(0, N + 1):
    t = f / FPS
    seg = next((s for s in SEG if s[0] <= t < s[1]), SEG[-1])
    u = smooth((t - seg[0]) / (seg[1] - seg[0]))
    pa, ta, pb, tb = seg[2]; p = pa.lerp(pb, u); q = ta.lerp(tb, u)
    cam.location = p; cam.keyframe_insert("location", frame=f)
    tgt.location = q; tgt.keyframe_insert("location", frame=f)
    cam.data.lens = seg[3] + (seg[4] - seg[3]) * u; cam.data.keyframe_insert("lens", frame=f)

M_PLATEL = mat("lplate", (0.02, 0.02, 0.03), 0.6)
for o, nch in TRACKED:
    o.rotation_euler = (0, 0, 0); cc = o.constraints.new("TRACK_TO"); cc.target = cam
    cc.track_axis = "TRACK_Z"; cc.up_axis = "UP_Y"
    sz = o.data.size; w = nch * sz * 0.72 + sz * 0.5
    bpy.ops.mesh.primitive_plane_add(size=1); pl = bpy.context.object; pl.name = o.name + "_bg"
    pl.data.materials.append(M_PLATEL); noshadow(pl); pl.visible_glossy = False
    for v in pl.data.vertices: v.co.x = v.co.x * w; v.co.y = v.co.y * sz * 1.35; v.co.z = -0.002
    pl.parent = o
json.dump({"t_loop": T_LOOP, "t_card": tc, "cuts": [s[0] for s in SEG[1:]], "release": TREL,
           "bolt_splash": T_BSPL, "crates": [c_[0] + 0.30 for c_ in CRATES], "stack": t6 + 0.15, "wet": t7 + 0.15},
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
