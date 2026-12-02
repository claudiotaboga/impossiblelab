"""The Impossible Lab #27 - a warship made of ice (CORE V7, lane D, E22 r2).
Usage: python3 scene.py [start end [step]] | [f1,f2,...] | [f]  [--force]   (no args = all frames)
"""
import bpy, addon_utils, math, random, sys, os, json, time
from mathutils import Vector
from config import FPS, FRAMES as N, DUR

random.seed(27)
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


# ================= episode 27: a warship made of ice (CORE V7, lane D, E22 r2 POV hand) =================
# Hook (t = 0): raised 3/4 view of a glass tank of water on a kitchen counter. A long ICE WARSHIP model floats on the
# left; YOUR hand (from the bottom edge) holds a freezer ice cube above the water on the right and drops it at 0.10 s ->
# splash, the cube bobs and floats with ~90 % under water (same physics as the ship). L2: low close-up over the deck
# (runway stripes, tiny planes). L3: second counter, two blocks: ICE vs ICE + SAWDUST (flecks rain in, block turns tan).
# L4: a hammer smashes the ice block into shards, then hits the pykrete block -> small dent only. L5: back at the tank,
# a steel carrier appears beside the ice ship; dimension line "600 m". L6: frost puffs rise off the ice deck (it must
# stay frozen). L7: steel cooling pipes + fridge units cover the ice hull until it looks like a steel ship.
# After the card: hook state again (hand + cube above the water), cube drops at 14.70 s (loop).
M_WALL = mat("wall", (0.30, 0.26, 0.22), 0.9)
M_FLOOR = noise_mat("floor", (0.10, 0.06, 0.035), (0.16, 0.10, 0.06), 3.0, 0.5)
M_CTR = noise_mat("counter", (0.06, 0.06, 0.065), (0.12, 0.12, 0.13), 40.0, 0.35)
M_CAB = mat("cab", (0.12, 0.18, 0.22), 0.5)
M_FRAME = mat("frame", (0.02, 0.02, 0.022), 0.35)
M_GLASS = liquid("glass", (0.92, 0.96, 0.98), (0.85, 0.92, 0.96), 0.02)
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
def ice_mat(name, emit=0.25):
    m = mat(name, (0.62, 0.86, 1.0), 0.10, 0, (0.50, 0.80, 1.0), emit)
    return m
M_ICE = ice_mat("ice", 0.55)
M_DECK = ice_mat("deck", 0.8)
M_STRIPE = mat("stripe", (1, 1, 1), 0.4, 0, (1, 1, 1), 1.2)
M_PLANE = mat("plane", (0.30, 0.33, 0.36), 0.5)
M_STEEL = mat("steel", (0.38, 0.40, 0.43), 0.35, 0.8)
M_STEELD = mat("steeld", (0.16, 0.17, 0.19), 0.45, 0.6)
M_SKIN = mat("skin", (0.42, 0.26, 0.17), 0.55)
M_NAIL = mat("nail", (0.85, 0.70, 0.64), 0.3)
M_WOOD = mat("wood", (0.45, 0.28, 0.13), 0.6)
M_SAW = mat("saw", (0.80, 0.58, 0.30), 0.8)
M_DENT = mat("dent", (0.25, 0.17, 0.09), 0.9)
M_FROST = liquid("frost", (0.97, 0.99, 1.0), (1.0, 1.0, 1.0), 0.15)
M_WHITE = mat("lblw", (1, 1, 1), 0.4, 0, (1, 1, 1), 3.0)
M_AMB = mat("lbla", (1.0, 0.55, 0.08), 0.4, 0, (1.0, 0.5, 0.06), 3.0)
M_RED = mat("redl", (0.9, 0.04, 0.02), 0.4, 0, (1.0, 0.06, 0.03), 3.0)
# pykrete block: ice colour -> tan noise, mixed by a keyed factor
M_PYK = bpy.data.materials.new("pyk"); M_PYK.use_nodes = True
_nt = M_PYK.node_tree; _b = _nt.nodes["Principled BSDF"]; _b.inputs["Roughness"].default_value = 0.45
_nz = _nt.nodes.new("ShaderNodeTexNoise"); _nz.inputs["Scale"].default_value = 60; _nz.inputs["Detail"].default_value = 4
_rp = _nt.nodes.new("ShaderNodeValToRGB"); _rp.color_ramp.elements[0].color = (0.62, 0.45, 0.24, 1); _rp.color_ramp.elements[1].color = (0.90, 0.80, 0.62, 1)
_nt.links.new(_nz.outputs["Fac"], _rp.inputs[0])
_mx = _nt.nodes.new("ShaderNodeMix"); _mx.data_type = "RGBA"
_mx.inputs["A"].default_value = (0.70, 0.88, 1.0, 1)
_nt.links.new(_rp.outputs[0], _mx.inputs["B"]); _nt.links.new(_mx.outputs["Result"], _b.inputs["Base Color"])
PYK_FAC = _mx.inputs["Factor"]
_b.inputs["Emission Color"].default_value = (0.55, 0.80, 1.0, 1)
PYK_EM = _b.inputs["Emission Strength"]

world = bpy.data.worlds.new("w"); S.world = world; world.use_nodes = True
WBG = world.node_tree.nodes["Background"]; WBG.inputs[0].default_value = (0.20, 0.22, 0.26, 1); WBG.inputs[1].default_value = 0.6
S.view_settings.exposure = -0.4

# ---------- timing ----------
t2, t3, t4, t5, t6, t7 = (L[i]["start"] for i in range(2, 8))
tc = CARD_START
T_LOOP = tc + 0.25
TREL = [0.10, 14.70]          # cube released (hook, loop)
WL = 1.12                     # water level
G = 9.81
def clamp01(x): return max(0.0, min(1.0, x))

# ---------- kitchen + tank (set A, origin) ----------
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
M_TFLOOR = noise_mat("tfloor", (0.02, 0.06, 0.10), (0.05, 0.12, 0.18), 20.0, 0.9)
box((0, 0, Z0 + 0.02), (0.70, 0.36, 0.008), M_TFLOOR, "tankfloor")
box((0, TY - 0.006, (Z0 + Z1) / 2), (0.70, 0.006, Z1 - Z0 - 0.02), M_TFLOOR, "tankback")
WATER = box((0, 0, (Z0 + 0.016 + WL) / 2), (0.70, 0.36, WL - Z0 - 0.016), M_WATER, "water"); WATER.visible_shadow = False
# ---------- the ice warship (model, length 0.44) ----------
SXC = -0.08
SHIP = empty("ship", (SXC, -0.035, WL))
SL, SW = 0.34, 0.09
hull = box((0, 0, -0.025), (SL, SW, 0.07), M_ICE, "hull", SHIP)
bev = hull.modifiers.new("bev", "BEVEL"); bev.width = 0.012; bev.segments = 3
deck = box((0, 0, 0.0115), (SL - 0.004, SW - 0.004, 0.004), M_DECK, "deck", SHIP)
for k in range(8):
    box((-0.16 + k * 0.045, 0, 0.0142), (0.022, 0.003, 0.001), M_STRIPE, "stripe", SHIP)
box((0.05, SW / 2 - 0.012, 0.030), (0.05, 0.016, 0.035), M_ICE, "island", SHIP)
def plane_model(p, yaw, parent):
    e = empty("plane", p, parent); e.rotation_euler = (0, 0, yaw)
    box((0, 0, 0.003), (0.030, 0.005, 0.004), M_PLANE, "fus", e)
    box((0.004, 0, 0.004), (0.008, 0.032, 0.0015), M_PLANE, "wing", e)
    box((-0.013, 0, 0.004), (0.004, 0.012, 0.0012), M_PLANE, "tail", e)
    return e
for (x, y) in ((-0.15, -0.020), (-0.10, -0.022), (-0.05, -0.020), (0.11, -0.018), (0.155, -0.020)):
    plane_model((x, y, 0.0135), math.radians(8), SHIP)
# ---------- steel pipes + fridge units (L7) ----------
PIPES = []
for k, zz in enumerate((-0.045, -0.015, 0.002)):     # long pipes along the front face (above + below water)
    o = cyl_between((-SL / 2 + 0.01, -SW / 2 - 0.004, zz), (SL / 2 - 0.01, -SW / 2 - 0.004, zz), 0.0035, M_STEEL, SHIP, "pipe", caps=False, verts=8)
    PIPES.append((0.10 + 0.12 * k, o))
for k in range(10):                                  # vertical ribs
    x = -SL / 2 + 0.02 + k * (SL - 0.04) / 9
    o = cyl_between((x, -SW / 2 - 0.005, -0.058), (x, -SW / 2 - 0.005, 0.012), 0.0028, M_STEEL, SHIP, "rib", caps=False, verts=8)
    PIPES.append((0.45 + 0.07 * k, o))
for k in range(6):                                   # deck pipes
    y = -0.035 + k * 0.014
    o = cyl_between((-SL / 2 + 0.01, y, 0.016), (SL / 2 - 0.01, y, 0.016), 0.0025, M_STEEL, SHIP, "dpipe", caps=False, verts=8)
    PIPES.append((0.95 + 0.08 * k, o))
for k in range(4):
    x = (-0.15, -0.08, -0.01, 0.12)[k]
    u = box((x, 0.015, 0.030), (0.040, 0.030, 0.030), M_STEELD, "fridge", SHIP)
    PIPES.append((1.30 + 0.10 * k, u))
L_STL = label("STEEL TO KEEP IT FROZEN", (0, 0, 0), 0.018, M_RED)
# ---------- steel carrier (normal-world control, from L5) ----------
STL = empty("steelship", (0.16, 0.11, WL))
h2 = box((0, 0, -0.012), (0.20, 0.040, 0.034), M_STEEL, "shull", STL)
b2 = h2.modifiers.new("bev", "BEVEL"); b2.width = 0.006; b2.segments = 2
box((0, 0, 0.0055), (0.198, 0.038, 0.002), M_STEELD, "sdeck", STL)
box((0.03, 0.012, 0.016), (0.03, 0.010, 0.022), M_STEEL, "sisland", STL)
# ---------- your ice cube + hand ----------
CS = 0.026
CUBE = box((0, 0, 0), (CS, CS, CS), M_ICE, "cube"); cbv = CUBE.modifiers.new("bev", "BEVEL"); cbv.width = 0.003; cbv.segments = 2
CX, CY, CZ0 = 0.14, -0.05, 1.29
Z_EQ = WL - 0.92 * CS + CS / 2                        # floats with ~92 % under water (ice 917 kg/m3)
def cube_z(t):
    if t < TREL[0] or T_LOOP <= t < TREL[1]: return CZ0
    rel = TREL[0] if t < T_LOOP else TREL[1]
    s = t - rel; t_hit = math.sqrt(2 * (CZ0 - (WL + CS / 2)) / G)
    if s < t_hit: return CZ0 - 0.5 * G * s * s
    v = G * t_hit; u = s - t_hit; w = 2 * math.pi * 2.2; dmp = 3.5
    return Z_EQ - (v / w) * math.exp(-dmp * u) * math.sin(w * u)
T_SPL = [r + math.sqrt(2 * (CZ0 - (WL + CS / 2)) / G) for r in TREL]
DROPS = []
for k in range(12):
    d = sphere((0, 0, 0), random.uniform(0.003, 0.006), M_WATER, "drop", seg=8); noshadow(d)
    a = k * 2 * math.pi / 12; sp = random.uniform(0.25, 0.45)
    DROPS.append((d, V((math.cos(a) * sp, math.sin(a) * sp, random.uniform(0.6, 1.0)))))
bpy.ops.mesh.primitive_torus_add(major_radius=1.0, minor_radius=0.04, location=(CX, CY, WL + 0.001)); RING = bpy.context.object
link(RING, M_FROST); noshadow(RING)
HAND = empty("hand")
GP = V((CX, CY, CZ0))
TH_TIP = GP + V((-0.004, -CS / 2 - 0.006, 0.004)); IX_TIP = GP + V((0.006, CS / 2 + 0.004, 0.006))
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
cyl_between(PALM + V((0.01, -0.03, -0.01)), (0.16, -0.48, 1.22), 0.030, M_SKIN, HAND, "forearm", True, 16)
def hand_off(t):
    for rel in TREL:
        if rel - 0.5 <= t < rel + 0.9:
            if t < rel: return V((0, 0, 0))
            u = clamp01((t - rel) / 0.35); return V((0.01, -0.06, 0.05)) * (u ** 0.7) + V((0.02, -0.30, -0.05)) * clamp01((t - rel - 0.45) / 0.4)
    return V((0, 0, 0)) if T_LOOP <= t < TREL[1] else V((0.15, -0.5, -0.3))
# ---------- frost puffs (L6) ----------
PUFFS = []
for k in range(9):
    p = sphere((0, 0, 0), 1.0, M_FROST, "puff", seg=12); noshadow(p)
    PUFFS.append((p, V((SXC - SL / 2 + 0.03 + k * 0.04, -0.035 + random.uniform(-0.03, 0.03), WL + 0.02)), random.uniform(0, 0.4)))

# ---------- set B: ice vs pykrete + hammer (x = 3) ----------
BX = 3.0
box((BX, 0.10, 0.45), (1.2, 0.9, 0.86), M_CAB, "cabB")
box((BX, 0.10, 0.88), (1.26, 0.94, 0.04), M_CTR, "ctrB")
BS = 0.09; BZ = 0.90 + BS / 2
XI, XP = BX - 0.12, BX + 0.12
ICEB = box((XI, 0, BZ), (BS, BS, BS), M_ICE, "iceblock"); ib = ICEB.modifiers.new("bev", "BEVEL"); ib.width = 0.005; ib.segments = 2
PYKB = box((XP, 0, BZ), (BS, BS, BS), M_PYK, "pykblock"); pb = PYKB.modifiers.new("bev", "BEVEL"); pb.width = 0.005; pb.segments = 2
DENT = sphere((XP, -0.005, 0.90 + BS + 0.0005), 1.0, M_DENT, "dent", seg=16); DENT.scale = (0.016, 0.012, 0.003); noshadow(DENT)
L_ICE = label("ICE", (XI, -0.075, 0.925), 0.022, M_WHITE)
L_PYK = label("ICE + SAWDUST", (XP, -0.075, 0.925), 0.018, M_AMB)
FLECKS = []
for k in range(45):
    f_ = sphere((0, 0, 0), random.uniform(0.0018, 0.0032), M_SAW, "fleck", seg=6); noshadow(f_)
    FLECKS.append((f_, V((XP + random.uniform(-0.04, 0.04), random.uniform(-0.04, 0.04), 1.16 + random.uniform(0, 0.10))), random.uniform(0.0, 0.6)))
SHARDS = []
for k in range(28):
    s_ = box((0, 0, 0), (random.uniform(0.012, 0.03), random.uniform(0.012, 0.03), random.uniform(0.015, 0.035)), M_ICE, "shard"); s_.visible_shadow = False
    a = random.uniform(0, 2 * math.pi)
    SHARDS.append((s_, V((XI + random.uniform(-0.03, 0.03), random.uniform(-0.03, 0.03), BZ + random.uniform(-0.03, 0.03))),
                   V((math.cos(a) * random.uniform(0.2, 0.6), math.sin(a) * random.uniform(0.1, 0.4) + 0.1, random.uniform(0.4, 1.1))),
                   V((random.uniform(-12, 12), random.uniform(-12, 12), random.uniform(-12, 12)))))
CRUMBS = []
for k in range(8):
    c_ = sphere((0, 0, 0), random.uniform(0.002, 0.004), M_PYK, "crumb", seg=6); noshadow(c_)
    a = random.uniform(0, 2 * math.pi); CRUMBS.append((c_, V((math.cos(a) * 0.25, math.sin(a) * 0.25 - 0.1, random.uniform(0.4, 0.8)))))
HAM = empty("hammer")
box((0, 0, 0.022), (0.10, 0.032, 0.032), M_STEEL, "hhead", HAM)          # head: striking face at local z = 0 (x along head)
cyl_between((0, 0, 0.038), (0, 0, 0.30), 0.010, M_WOOD, HAM, "handle", caps=True, verts=12)
S1 = t4 + 0.40                               # "shatters"
S2 = t4 + 1.30                               # "dents"
def hammer_pose(t):
    """(location, tilt) of the hammer head face"""
    up_i = (V((XI, 0.0, 1.16)), 35); hit_i = (V((XI, 0.0, 0.90 + BS)), 0)
    up_p = (V((XP, 0.0, 1.16)), 35); hit_p = (V((XP, 0.0, 0.90 + BS)), 0)
    if t < S1 - 0.6: return (V((XI + 0.05, 0.05, 1.30)), 50)
    if t < S1 - 0.12: u = smooth((t - S1 + 0.6) / 0.48); return (V((XI + 0.05, 0.05, 1.30)).lerp(up_i[0], u), 50 - 15 * u)
    if t < S1: u = ((t - S1 + 0.12) / 0.12) ** 2; return (up_i[0].lerp(V((XI, 0, 0.92)), u), 35 * (1 - u))
    if t < S1 + 0.10: return (V((XI, 0, 0.92)), 0)
    if t < S2 - 0.12: u = smooth((t - S1 - 0.10) / (S2 - S1 - 0.22)); return (V((XI, 0, 0.92)).lerp(up_p[0], u), 35 * u)
    if t < S2: u = ((t - S2 + 0.12) / 0.12) ** 2; return (up_p[0].lerp(hit_p[0], u), 35 * (1 - u))
    u = smooth((t - S2) / 0.35); return (hit_p[0] + V((0, 0, 0.05 * math.sin(math.pi * min(1, (t - S2) / 0.35)))) + V((0, 0, 0.03)) * u, 10 * u)

# ---------- labels (set A) ----------
L_CUBE = label("YOUR ICE CUBE", (CX - 0.09, -0.03, 1.31), 0.016, M_WHITE)
L_SHIP = label("ICE WARSHIP", (SXC, -0.035, 1.215), 0.022, M_AMB)
L_STEEL = label("STEEL CARRIER", (0.16, 0.11, 1.20), 0.018, M_WHITE)
L_600 = label("600 m", (SXC, -0.035, 1.205), 0.022, M_AMB)
DIM = empty("dim", (SXC, -0.035, WL + 0.058))
cyl_between((-SL / 2, 0, 0), (SL / 2, 0, 0), 0.0018, M_AMB, DIM, "dimline", caps=False, verts=6)
for sx in (-1, 1): cyl_between((sx * SL / 2, 0, -0.012), (sx * SL / 2, 0, 0.012), 0.0018, M_AMB, DIM, "dimtick", caps=False, verts=6)
TRACKED = ((L_CUBE, 13), (L_SHIP, 11), (L_STEEL, 13), (L_600, 5), (L_ICE, 3), (L_PYK, 13), (L_STL, 23))
# ---------- lights ----------
key = bpy.data.objects.new("key", bpy.data.lights.new("key", "AREA")); key.data.energy = 220; key.data.size = 1.5
key.data.color = (1.0, 0.95, 0.88); key.location = (0.6, -1.2, 2.4); key.rotation_euler = (math.radians(35), 0, math.radians(25)); S.collection.objects.link(key)
fill = bpy.data.objects.new("fill", bpy.data.lights.new("fill", "AREA")); fill.data.energy = 90; fill.data.size = 2.0
fill.data.color = (0.80, 0.88, 1.0); fill.location = (-1.0, -1.0, 1.8); fill.rotation_euler = (math.radians(55), 0, math.radians(-40)); S.collection.objects.link(fill)
keyB = bpy.data.objects.new("keyB", bpy.data.lights.new("keyB", "AREA")); keyB.data.energy = 160; keyB.data.size = 1.2
keyB.data.color = (1.0, 0.95, 0.88); keyB.location = (BX + 0.5, -1.0, 2.0); keyB.rotation_euler = (math.radians(35), 0, math.radians(25)); S.collection.objects.link(keyB)

for f in range(0, N + 1):
    t = f / FPS
    setA = not (t3 - 0.05 <= t < t5 - 0.05)
    # cube + splash
    CUBE.location = (CX, CY, cube_z(t)); CUBE.rotation_euler = (0, 0, math.radians(12)); CUBE.keyframe_insert("location", frame=f)
    spl = next((s for s in T_SPL if s <= t < s + 0.6), None)
    for d, v in DROPS:
        if spl is not None:
            s = t - spl; pos = V((CX, CY, WL)) + V((v.x * s, v.y * s, v.z * s - 4.9 * s * s))
            d.location = pos; vis(d, pos.z > WL - 0.005, f)
        else: d.location = (CX, CY, WL); vis(d, False, f)
        d.keyframe_insert("location", frame=f)
    rr = next((t - s for s in T_SPL if s <= t < s + 1.0), None)
    vis(RING, rr is not None and rr < 0.7, f, base=((0.008 + 0.045 * rr) if rr else 1, (0.008 + 0.045 * rr) if rr else 1, 0.03) if rr else (1, 1, 1))
    # ship bob (wave from the splash)
    bob = 0.0
    for s in T_SPL:
        if s <= t < s + 2.5: bob += 0.003 * math.exp(-2.0 * (t - s - 0.3)) * math.sin(2 * math.pi * 1.3 * (t - s - 0.3)) * (t > s + 0.3)
    SHIP.location = (SXC, -0.035, WL + bob); SHIP.rotation_euler = (bob * 3, 0, 0)
    SHIP.keyframe_insert("location", frame=f); SHIP.keyframe_insert("rotation_euler", frame=f)
    # hand (E22)
    HAND.location = hand_off(t); HAND.keyframe_insert("location", frame=f)
    vis(HAND, (t < 1.5) or (t >= T_LOOP), f)
    # steel carrier + pipes
    vis(STL, t5 - 0.05 <= t < T_LOOP, f)
    for dt, o in PIPES:
        vis(o, t7 + dt <= t < T_LOOP, f)
    # frost puffs (L6 -> early L7)
    for p, p0, d0 in PUFFS:
        s = t - (t6 - 0.05 + d0)
        if 0 <= s < 1.8 and t < T_LOOP:
            p.location = p0 + V((0, 0, 0.07 * s)); r = 0.006 + 0.008 * min(1, s / 0.8); vis(p, True, f, base=(r, r, r * 0.8))
        else:
            p.location = p0; vis(p, False, f)
        p.keyframe_insert("location", frame=f)
    # set B: flecks, colour, hammer, shards, dent
    for fl, p0, d0 in FLECKS:
        s = t - (t3 + 0.10 + d0)
        if 0 <= s and t < t3 + 1.6:
            z = max(p0.z - 0.5 * G * s * s, 0.90 + BS + 0.002); fl.location = (p0.x, p0.y, z); vis(fl, True, f)
        else: fl.location = p0; vis(fl, False, f)
        fl.keyframe_insert("location", frame=f)
    PYK_FAC.default_value = smooth((t - t3 - 0.6) / 0.9); PYK_FAC.keyframe_insert("default_value", frame=f)
    PYK_EM.default_value = 0.25 * (1 - PYK_FAC.default_value); PYK_EM.keyframe_insert("default_value", frame=f)
    loc, tilt = hammer_pose(t); HAM.location = loc; HAM.rotation_euler = (0, math.radians(-tilt), 0)
    HAM.keyframe_insert("location", frame=f); HAM.keyframe_insert("rotation_euler", frame=f)
    vis(HAM, t4 - 0.30 <= t < t5 - 0.05, f)
    broken = S1 <= t
    vis(ICEB, not broken, f)
    for s_, p0, v0, w in SHARDS:
        s = t - S1
        if broken and s < 1.6:
            pos = p0 + v0 * s + V((0, 0, -4.9 * s * s)); pos.z = max(pos.z, 0.91); s_.location = pos
            s_.rotation_euler = w * min(s, 0.4); vis(s_, True, f)
        else: s_.location = p0; vis(s_, False, f)
        s_.keyframe_insert("location", frame=f); s_.keyframe_insert("rotation_euler", frame=f)
    vis(DENT, t >= S2, f, base=(0.016, 0.012, 0.003))
    for c_, v0 in CRUMBS:
        s = t - S2
        if 0 <= s < 0.6:
            c_.location = V((XP, -0.01, 0.90 + BS + 0.004)) + v0 * s + V((0, 0, -4.9 * s * s)); vis(c_, c_.location.z > 0.905, f)
        else: c_.location = (XP, 0, BZ); vis(c_, False, f)
        c_.keyframe_insert("location", frame=f)
    # labels
    vis(L_CUBE, t < t2 - 0.05, f); vis(L_SHIP, t < t2 - 0.05, f)
    vis(L_STEEL, t5 + 0.10 <= t < T_LOOP, f); vis(L_600, t5 + 0.25 <= t < t6 - 0.05, f); vis(DIM, t5 + 0.15 <= t < t6 - 0.05, f)
    vis(L_ICE, t3 - 0.05 <= t < S1 + 0.3, f); vis(L_PYK, t3 - 0.05 <= t < t5 - 0.05, f)
    L_STL.location = (SXC, -0.035, WL + 0.125); vis(L_STL, t7 + 1.10 <= t < T_LOOP, f)
    for o, _ in TRACKED: o.keyframe_insert("location", frame=f)
    key.data.energy = 220 if setA else 0; key.data.keyframe_insert("energy", frame=f)
    keyB.data.energy = 0 if setA else 160; keyB.data.keyframe_insert("energy", frame=f)

# ---------- camera ----------
cam = bpy.data.objects.new("cam", bpy.data.cameras.new("cam")); S.collection.objects.link(cam); S.camera = cam
cam.data.sensor_fit = "VERTICAL"; cam.data.sensor_height = 24; cam.data.clip_end = 100; cam.data.clip_start = 0.01
tgt = empty("tgt"); c = cam.constraints.new("TRACK_TO"); c.target = tgt
c.track_axis = "TRACK_NEGATIVE_Z"; c.up_axis = "UP_Y"
def fixed(pa, ta, pb=None, tb=None):
    pb = pb or pa; tb = tb or ta
    return (V(pa), V(ta), V(pb), V(tb))
HOOK = fixed((-0.03, -0.62, 1.90), (-0.03, 0.0, 1.13), (-0.03, -0.60, 1.86), (-0.03, 0.0, 1.13))
SEG = [
    (0.0, t2 - 0.05, HOOK, 24, 24),
    (t2 - 0.05, t3 - 0.05, fixed((-0.30, -0.38, 1.21), (-0.07, -0.02, 1.13), (-0.26, -0.34, 1.20), (-0.07, -0.02, 1.13)), 30, 30),
    (t3 - 0.05, t4 - 0.05, fixed((BX, -0.80, 1.22), (BX, 0.0, 1.00), (BX, -0.74, 1.20), (BX, 0.0, 1.00)), 26, 26),
    (t4 - 0.05, t5 - 0.05, fixed((BX, -0.82, 1.20), (BX, 0.0, 1.02), (BX, -0.80, 1.20), (BX, 0.0, 1.02)), 26, 26),
    (t5 - 0.05, t6 - 0.05, fixed((-0.03, -0.70, 1.97), (-0.03, 0.02, 1.12), (-0.03, -0.66, 1.92), (-0.03, 0.02, 1.12)), 24, 24),
    (t6 - 0.05, T_LOOP, fixed((-0.03, -0.66, 1.80), (-0.03, 0.0, 1.11), (-0.03, -0.72, 1.90), (-0.03, 0.0, 1.11)), 24, 24),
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
json.dump({"t_loop": T_LOOP, "t_card": tc, "cuts": [s[0] for s in SEG[1:]], "release": TREL, "splash": T_SPL,
           "sawdust": t3 + 0.10, "shatter": S1, "dent": S2, "steel": t5, "pipes": t7 + 0.10, "frost": t6},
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
