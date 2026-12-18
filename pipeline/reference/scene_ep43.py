"""The Impossible Lab #43 - your sister's skates don't melt ice (I7, W-lane, E25 r6).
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


# ================= episode 43: your sister's skates don't melt ice (I7, W-lane, E25 r6) =================
# Hook: sister glides across a rink, YOUR mittened hand holds a hot cup in the corner (E22). L2-L4 (x = 20): macro blade on ice
# + thermometer: 100 atm, melting point 0 -> -1 C, ice at -9 C (gap). L5 (x = 40): ice lattice, loose top molecules warm under
# the sliding blade. L6-7: back to the rink, -7 C label, speed glide; loop to the hook framing.

world = bpy.data.worlds.new("w"); S.world = world; world.use_nodes = True
WBG = world.node_tree.nodes["Background"]; WBG.inputs[0].default_value = (0.62, 0.70, 0.82, 1); WBG.inputs[1].default_value = 0.65
S.view_settings.exposure = 0.55

t2, t3, t4, t5, t6, t7 = (L[i]["start"] for i in range(2, 8)); tc = CARD_START; T_LOOP = tc + 0.45
C2, C3, C4, C5, C6 = t2 - 0.08, t3 - 0.08, t4 - 0.08, t5 - 0.08, t6 - 0.08

M_ICE = noise_mat("ice", (0.80, 0.88, 0.95), (0.90, 0.95, 0.99), 6.0, 0.12)
M_BOARD = mat("board", (0.88, 0.88, 0.86), 0.45); M_KICK = mat("kick", (0.85, 0.62, 0.05), 0.5); M_RAIL = mat("rail", (0.05, 0.12, 0.35), 0.4)
M_STAND = mat("stand", (0.10, 0.12, 0.16), 0.9); M_LINE_R = mat("liner", (0.75, 0.04, 0.04), 0.3); M_LINE_B = mat("lineb", (0.05, 0.20, 0.70), 0.3)
M_P1 = mat("p1", (0.05, 0.45, 0.55), 0.5); M_P2 = mat("p2", (0.80, 0.25, 0.10), 0.5)
M_STEEL = mat("steel", (0.75, 0.77, 0.80), 0.18, 0.95); M_BOOT = mat("boot", (0.92, 0.92, 0.90), 0.45); M_BOOTD = mat("bootd", (0.06, 0.06, 0.07), 0.5)
M_SKIN = mat("skin", (0.62, 0.40, 0.27), 0.55); M_TOP = mat("top", (0.05, 0.42, 0.50), 0.7); M_LEG = mat("leg", (0.05, 0.05, 0.08), 0.75)
M_HAIR = mat("hair", (0.12, 0.07, 0.04), 0.6); M_MIT = mat("mit", (0.70, 0.08, 0.10), 0.9); M_CUP = mat("cup", (0.92, 0.90, 0.84), 0.5)
M_COFFEE = mat("coffee", (0.10, 0.05, 0.02), 0.2)
M_DARK = mat("dark", (0.010, 0.016, 0.034), 0.95); M_WHITE = mat("lblw", (1, 1, 1), 0.4, 0, (1, 1, 1), 2.5)
M_AMB = mat("lbla", (1.0, 0.36, 0.01), 0.4, 0, (1.0, 0.30, 0.0), 1.0); M_PLATE = mat("plate", (0.012, 0.016, 0.028), 0.9)
M_RED = mat("red", (0.80, 0.02, 0.01), 0.4, 0, (1.0, 0.03, 0.0), 0.8); M_BLUE = mat("blue", (0.0, 0.25, 1.0), 0.4, 0, (0.0, 0.22, 1.0), 0.9)
M_COLD = mat("cold", (0.35, 0.65, 0.95), 0.3, 0, (0.0, 0.30, 1.0), 0.35); M_MOB = mat("mob", (0.55, 0.85, 1.0), 0.3, 0, (0.10, 0.55, 1.0), 0.6)
M_WARM = mat("warm", (1.0, 0.25, 0.02), 0.3, 0, (1.0, 0.14, 0.0), 1.0); M_GLASS = liquid("glass", (0.96, 0.98, 1.0), (0.45, 0.55, 0.65), -0.10)
M_STEAM = mat("steam", (1, 1, 1), 0.9, 0, (1, 1, 1), 0.6)

# ---------- rink (x = 0 set) ----------
RINK = empty("rink")
box((0, 2.0, -0.05), (60, 10, 0.10), M_ICE, "ice", RINK)
box((0, 3.05, 0.55), (60, 0.10, 1.10), M_BOARD, "boards", RINK); box((0, 2.99, 0.10), (60, 0.02, 0.20), M_KICK, "kick", RINK)
box((0, 3.05, 1.12), (60, 0.16, 0.05), M_RAIL, "rail", RINK)
noshadow(box((0, 5.0, 2.2), (60, 0.2, 3.4), M_STAND, "stand", RINK))
for k in range(-12, 13):
    box((k * 2.0, 2.985, 0.62), (0.9, 0.012, 0.42), (M_P1, M_P2)[k % 2], "panel", RINK)
for x, m, w in ((0.0, M_LINE_R, 0.30), (-7.0, M_LINE_B, 0.30), (7.0, M_LINE_B, 0.30)):
    noshadow(box((x, 1.5, 0.002), (w, 7.0, 0.004), m, "line", RINK))
for x in (-3.5, 3.5, 10.5):
    noshadow(cyl((x, 0.6, 0.002), 0.30, 0.004, M_LINE_R, "dot", parent=RINK))

# ---------- sister (origin = blade bottom, faces +x) ----------
SK = empty("sk"); HIP = 0.96
TOR = empty("tor", (0, 0, HIP), SK)
def el_(loc, sc, m, name, parent, seg=24): o = sphere(loc, 1.0, m, name, parent, seg); o.scale = sc; return o
el_((0, 0, 0.24), (0.11, 0.15, 0.27), M_TOP, "torso", TOR); el_((0, 0, 0.02), (0.12, 0.15, 0.10), M_LEG, "pelvis", TOR)
cyl_between((0, 0, 0.50), (0, 0, 0.58), 0.045, M_SKIN, TOR, "neck", False)
HED = empty("hed", (0, 0, 0.66), TOR); sphere((0, 0, 0), 0.105, M_SKIN, "head", HED, 28)
el_((-0.02, 0, 0.03), (0.105, 0.108, 0.095), M_HAIR, "hair", HED); sphere((-0.12, 0, 0.04), 0.05, M_HAIR, "bun", HED, 16)
for s in (-1, 1): sphere((0.095, s * 0.035, 0.015), 0.012, M_LEG, "eye", HED, 10)
LEGS, ARMS = [], []
for s in (-1, 1):
    lg = empty("leg", (0, s * 0.085, HIP), SK)
    cyl_between((0, 0, 0), (0.02, 0, -0.44), 0.062, M_LEG, lg, "thigh", True, 16); cyl_between((0.02, 0, -0.44), (0, 0, -0.80), 0.048, M_LEG, lg, "shin", True, 16)
    box((0.03, 0, -0.85), (0.20, 0.085, 0.13), M_BOOT, "boot", lg); box((0.01, 0, -0.925), (0.24, 0.05, 0.03), M_BOOTD, "sole", lg)
    box((0.02, 0, -0.95), (0.30, 0.008, 0.035), M_STEEL, "blade", lg)
    LEGS.append(lg)
    ar = empty("arm", (0, s * 0.17, 0.44), TOR)
    cyl_between((0, 0, 0), (0.03, 0, -0.27), 0.040, M_TOP, ar, "upper", True, 14); cyl_between((0.03, 0, -0.27), (0.12, 0, -0.50), 0.033, M_SKIN, ar, "fore", True, 14)
    ARMS.append(ar)
def jrot(o, ay, f, ax=0.0): o.rotation_euler = (math.radians(ax), math.radians(ay), 0); o.keyframe_insert("rotation_euler", frame=f)

# ---------- your mitten + hot cup (E22), camera-parented later ----------
HAND = empty("hand")
cyl((0, 0, 0), 0.030, 0.085, M_CUP, "cup", parent=HAND, rot=(math.radians(-90), 0, 0))
el_((0.020, -0.005, 0.016), (0.034, 0.030, 0.024), M_MIT, "mitten", HAND, 20); el_((-0.018, -0.012, 0.020), (0.012, 0.022, 0.012), M_MIT, "thumb", HAND, 14)
cyl_between((0.040, -0.01, 0.02), (0.12, -0.08, 0.06), 0.026, M_MIT, HAND, "cuff", True, 16)
STEAM = [sphere((0, 0, 0), 1.0, M_STEAM, "steam", HAND, 12) for _ in range(5)]

# ---------- macro blade + thermometer (x = 20) ----------
MAC = empty("mac"); MX = 20.0
noshadow(box((MX, 1.4, 1.0), (6, 0.05, 4), M_DARK, "mback", MAC))
box((MX - 0.10, 0.0, 0.85), (1.0, 0.8, 0.30), M_ICE, "slab", MAC)
BL = empty("bl", (MX - 0.30, 0.0, 1.0), MAC)
box((0, 0, 0.035), (0.50, 0.020, 0.070), M_STEEL, "mblade", BL); box((0, 0, 0.085), (0.40, 0.08, 0.04), M_BOOTD, "msole", BL)
box((0.03, 0, 0.21), (0.34, 0.15, 0.22), M_BOOT, "mboot", BL)
ARR = empty("arr", (MX - 0.30, -0.02, 1.43), MAC)
for dx in (-0.14, 0.0, 0.14):
    cyl_between((dx, 0, 0.10), (dx, 0, -0.02), 0.012, M_AMB, ARR, "ash", False, 10)
    bpy.ops.mesh.primitive_cone_add(vertices=16, radius1=0.035, depth=0.06, location=(dx, 0, -0.05), rotation=(math.pi, 0, 0)); link(bpy.context.object, M_AMB, ARR)
CONTACT = noshadow(box((MX - 0.30, 0.0, 1.001), (0.50, 0.03, 0.002), M_WARM, "contact", MAC))
TX = MX + 0.38; TZ0 = 1.75; DZ = 0.050                                     # thermometer: z of 0 C, metres per degree
def tz(c): return TZ0 + c * DZ
TH = empty("th", (0, 0, 0), MAC)
cyl((TX, 0.0, tz(-5.5)), 0.030, 12.5 * DZ, M_GLASS, "tube", parent=TH)
sphere((TX, 0.0, tz(-11.2)), 0.045, M_BLUE, "bulb", TH); box((TX, 0.04, (1.0 + tz(-11.2)) / 2), (0.05, 0.03, tz(-11.2) - 1.0), M_BOOTD, "post", TH)
COL = cyl((TX, 0.0, tz(-11)), 0.018, 1.0, M_BLUE, "col", parent=TH)
for c in range(0, -11, -1):
    noshadow(box((TX - 0.045, -0.01, tz(c)), (0.035 if c % 5 else 0.06, 0.004, 0.005), M_WHITE, "tick", TH))
LT = [label(s, (TX - 0.10, -0.03, tz(c) - 0.012), 0.040, M_WHITE, "RIGHT") for s, c in (("0 °C", 0), ("−5", -5), ("−10", -10))]
for o in LT: o.parent = TH
MP = empty("mp", (TX, -0.01, tz(0)), TH)
noshadow(box((0.0, -0.02, 0), (0.12, 0.006, 0.012), M_RED, "mpbar", MP))
L_MELT = label("MELTS AT", (0.10, -0.03, -0.012), 0.036, M_RED, "LEFT"); L_MELT.parent = MP
L_ICE = label("RINK ICE", (TX + 0.10, -0.04, tz(-9) - 0.012), 0.036, M_BLUE, "LEFT")
L_ATM = label("≈ 100 ATM", (MX - 0.30, -0.12, 1.62), 0.070, M_AMB)
L_GAP = label("8° SHORT", (TX + 0.10, -0.04, tz(-5) - 0.012), 0.040, M_AMB, "LEFT")

# ---------- molecule set (x = 40) ----------
MOL = empty("mol"); OX = 40.0; SP = 0.11
noshadow(box((OX, 1.2, 1.0), (6, 0.05, 4), M_DARK, "mback2", MOL))
for i in range(8):
    for k in range(3):
        for j in range(3):
            sphere((OX - 0.385 + i * SP + (0.055 if k % 2 else 0), 0.06 + j * SP * 0.9, 1.10 + k * SP * 0.9), 0.042, M_COLD, "h2o", MOL, 12)
MOB = []
for i in range(9):
    for j in range(2):
        b = V((OX - 0.44 + i * SP, 0.04 + j * SP, 1.10 + 3 * SP * 0.9 + 0.01))
        c_ = sphere((0, 0, 0), 0.040, M_MOB, "mob", None, 12); w_ = sphere((0, 0, 0), 0.040, M_WARM, "mobw", None, 12)
        MOB.append((b, c_, w_, random.uniform(0, 6.28), random.uniform(0, 6.28)))
BL2 = empty("bl2", (OX, 0.10, 1.20))
box((0, 0, 0.0), (0.70, 0.030, 0.10), M_STEEL, "m2blade", BL2); box((0, 0, 0.07), (0.60, 0.10, 0.05), M_BOOTD, "m2sole", BL2)
L_MOL = label("LOOSE SURFACE MOLECULES", (OX, -0.10, 1.76), 0.050, M_WHITE)

# ---------- rink label (L7) ----------
L_SEVEN = label("−7 °C", (0, -0.6, 1.45), 0.15, M_AMB)
L_SUB = label("LEAST FRICTION", (0, -0.6, 1.30), 0.050, M_WHITE)

def plate(o):
    bpy.context.view_layer.update(); bb = [V(c) for c in o.bound_box]; x0, x1 = min(b.x for b in bb), max(b.x for b in bb); y0, y1 = min(b.y for b in bb), max(b.y for b in bb); p = o.data.size * 0.30
    noshadow(box(((x0 + x1) / 2, (y0 + y1) / 2, -0.012), (x1 - x0 + 2 * p, y1 - y0 + 2 * p, 0.004), M_PLATE, "plate", o))
for o in (L_ATM, L_MOL, L_SEVEN, L_SUB, L_GAP): plate(o)

# ---------- lights ----------
def area(name, loc, rot, e, size, col):
    o = bpy.data.objects.new(name, bpy.data.lights.new(name, "AREA")); o.data.energy = e; o.data.size = size; o.data.color = col
    o.location = loc; o.rotation_euler = [math.radians(a) for a in rot]; S.collection.objects.link(o); return o
KEY = area("key", (-1.5, -2.6, 3.4), (45, 0, -30), 260, 2.5, (1.0, 0.95, 0.88)); FILL = area("fill", (2.0, -3.0, 1.8), (80, 0, 35), 90, 2.5, (0.80, 0.88, 1.0))
area("mkey", (MX - 1.0, -2.0, 2.8), (50, 0, -22), 90, 1.6, (1.0, 0.94, 0.90)); area("ckey", (OX - 0.8, -2.0, 2.8), (50, 0, -20), 70, 1.6, (1.0, 0.94, 0.90))

# ---------- animation ----------
V_SK = 1.25
def sk_x(t, th, hook):
    if hook: return V_SK * th
    return 3.0 + 1.8 * (t - C6)
for f in range(0, N + 1):
    t = f / FPS
    hook = t < C2 or t >= T_LOOP; th = t if t < C2 else t - DUR
    press = C2 <= t < C3; melt = C3 <= t < C4; cold = C4 <= t < C5; mol = C5 <= t < C6; fin = C6 <= t < T_LOOP
    rink = hook or fin
    vis(RINK, rink, f); vis(SK, rink, f); vis(MAC, press or melt or cold, f); vis(MOL, mol, f); vis(BL2, mol, f); vis(L_MOL, mol, f)
    for o in (KEY, FILL): o.location = (sk_x(t, th, hook) - 1.5, -2.6, 3.4) if o is KEY else (sk_x(t, th, hook) + 2.0, -3.0, 1.8); o.keyframe_insert("location", frame=f)
    # sister: glide + push
    x = sk_x(t, th, hook); SK.location = (x, 0.35, 0.0); SK.keyframe_insert("location", frame=f)
    tt = th if hook else t; ph = (tt * 1.1) % 1.0; side = int(tt * 1.1) % 2
    push = 34 * math.sin(math.pi * min(1, ph / 0.7)) if ph < 0.7 else 0.0
    speed = fin and t >= t7
    jrot(LEGS[side], push, f, 0); jrot(LEGS[1 - side], -4, f, 0)
    jrot(TOR, 30 if speed else 14, f)
    if speed: jrot(ARMS[0], 55, f, -12); jrot(ARMS[1], 55, f, 12)
    else:
        a = 28 * math.sin(2 * math.pi * tt * 0.55); jrot(ARMS[0], a, f, -25); jrot(ARMS[1], -a, f, 25)
    # macro: blade presses, thermometer
    BL.location = (MX - 0.30, 0.0, 1.0 - (0.004 * smooth((t - C2 - 0.4) / 0.5) if press else 0)); BL.keyframe_insert("location", frame=f)
    vis(ARR, press, f); vis(L_ATM, press and t >= C2 + 0.5, f); vis(CONTACT, press and t >= C2 + 0.9, f)
    vis(TH, melt or cold, f)
    mc = -1.0 * smooth((t - C3 - 0.35) / 0.9) if melt else (-1.0 if cold else 0.0)
    MP.location = (TX, -0.01, tz(mc)); MP.keyframe_insert("location", frame=f)
    ic = -9.0 * smooth((t - C4 - 0.1) / 0.6) if cold else -11.0
    h = max(0.01, (ic + 11.2) * DZ); COL.scale = (1, 1, h); COL.location = (TX, 0.0, tz(-11.2) + h / 2); COL.keyframe_insert("scale", frame=f); COL.keyframe_insert("location", frame=f)
    vis(L_ICE, cold and t >= C4 + 0.6, f); vis(L_GAP, cold and t >= C4 + 0.8, f)
    # molecules: loose top layer, warmed where the blade passes
    bx = OX + 0.70 - 1.40 * smooth((t - C5 - 0.2) / 2.0) if mol else OX + 0.7
    BL2.location = (bx, 0.10, 1.10 + 3 * SP * 0.9 + 0.11); BL2.keyframe_insert("location", frame=f)
    for b, c_, w_, p1, p2 in MOB:
        warm = mol and abs(b.x - bx) < 0.36
        amp = 0.020 + (0.015 if warm else 0.0)
        p = b + V((amp * math.sin(t * 23 + p1), amp * 0.6 * math.sin(t * 19 + p2), amp * math.cos(t * 17 + p1)))
        for o in (c_, w_): o.location = p; o.keyframe_insert("location", frame=f)
        vis(c_, mol and not warm, f); vis(w_, mol and warm, f)
    vis(L_SEVEN, fin and t >= t7 + 0.1, f); vis(L_SUB, fin and t >= t7 + 0.35, f)
    for o in (L_SEVEN, L_SUB): o.location = (x - 0.30, -0.6, o.location.z); o.keyframe_insert("location", frame=f)
    # hand + cup + steam
    off = -0.16 * (1 - smooth((t - T_LOOP) / (DUR - 0.12 - T_LOOP))) if t >= T_LOOP else -0.16 * smooth((t - 1.70) / 0.34)
    HAND.location = (0.085, -0.170 + off * 1.6, -0.75); HAND.keyframe_insert("location", frame=f); vis(HAND, hook, f)
    for k, o in enumerate(STEAM):
        q = (tt * 0.6 + k / 5) % 1.0; o.location = (0.006 * math.sin(9 * q + k), 0.05 + 0.09 * q, 0.004 * k); o.keyframe_insert("location", frame=f)
        vis(o, hook, f, (0.010 + 0.016 * q,) * 3)

# ---------- camera ----------
cam = bpy.data.objects.new("cam", bpy.data.cameras.new("cam")); S.collection.objects.link(cam); S.camera = cam
cam.data.sensor_fit = "VERTICAL"; cam.data.sensor_height = 24; cam.data.clip_end = 80; cam.data.clip_start = 0.05; cam.data.lens = 35
tgt = empty("tgt"); c = cam.constraints.new("TRACK_TO"); c.target = tgt; c.track_axis = "TRACK_NEGATIVE_Z"; c.up_axis = "UP_Y"
HAND.parent = cam; HAND.rotation_euler = (0, 0, math.radians(-8))
def shot(x, zc, height, lift=0.12, y=0.0): return (V((x, y - height / 0.6857, zc + lift)), V((x, y, zc)))
SEG = [(0.0, C2, "track", 3.3, 3.2), (C2, C3, shot(MX - 0.26, 1.40, 1.30), shot(MX - 0.28, 1.38, 1.18)),
       (C3, C4, shot(TX - 0.02, 1.47, 1.45, 0.06), shot(TX + 0.02, 1.47, 1.40, 0.06)), (C4, C5, shot(TX + 0.04, 1.47, 1.40, 0.06), shot(TX + 0.05, 1.47, 1.34, 0.06)),
       (C5, C6, shot(OX, 1.48, 1.32, 0.20), shot(OX, 1.48, 1.28, 0.20)), (C6, T_LOOP, "track", 3.0, 2.8), (T_LOOP, DUR + 0.01, "track", 3.3, 3.3)]
for f in range(0, N + 1):
    t = f / FPS; sg = next((s for s in SEG if s[0] <= t < s[1]), SEG[-1]); u = smooth((t - sg[0]) / (sg[1] - sg[0]))
    if sg[2] == "track":
        hook = t < C2 or t >= T_LOOP; th = t if t < C2 else t - DUR
        hh = sg[3] + (sg[4] - sg[3]) * u
        if t >= T_LOOP: hh = 3.3
        p, q = shot(sk_x(t, th, hook) + 0.12, 1.02, hh, 0.20, 0.35)
    else:
        p, q = sg[2][0].lerp(sg[3][0], u), sg[2][1].lerp(sg[3][1], u)
    cam.location = p; cam.keyframe_insert("location", frame=f); tgt.location = q; tgt.keyframe_insert("location", frame=f)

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
os.makedirs("/home/claude/reel/frames", exist_ok=True)
for f in frames:
    out = f"/home/claude/reel/frames/{f:04d}.png"
    if os.path.exists(out) and "--force" not in sys.argv: continue
    S.frame_set(f); S.render.filepath = out
    t0 = time.time(); bpy.ops.render.render(write_still=True)
    print(f"frame {f} {time.time() - t0:.1f}s", flush=True)
