"""The Impossible Lab #09 - a pool of olive oil.
Units: metres. Mannequin 1.75 m (pelvis origin, standing pelvis height 0.915).
Sets: (hook, x = 30) two narrow glass-front tanks: WATER (figure floats, head out) vs OLIVE OIL (figure sinks);
(story, origin) a 5 m cutaway pool of olive oil with a deck on the right: jump in, full breath but still sinking,
lands on the floor with a "≈4 kg" down arrow, kicks upward through thick oil (drag trails), a 1 m block of
pure fat drops in and floats with only ~11 mm above the surface (0.9007 / 0.911). Last ~1 s returns to the hook.
Oil and water are tinted Transparent/Glossy mixes with shadow visibility off (no refraction): readable and noise-free.
Usage: python3 scene.py [start end [step]] | [f1,f2,...] | [f]  [--force]   (no args = all frames)
"""
import bpy, addon_utils, math, random, sys, os, json, time
from mathutils import Vector
from config import FPS, FRAMES as N, DUR

random.seed(9)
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

M_TILE = tiles("tile", (0.80, 0.88, 0.92), (0.35, 0.42, 0.48), 4.0)
M_DECK = noise_mat("deck", (0.55, 0.52, 0.48), (0.70, 0.67, 0.62), 1.5)
M_RIM = mat("rim", (0.92, 0.92, 0.90), 0.4)
M_PLINTH = mat("plinth", (0.10, 0.11, 0.13), 0.5)
M_OIL = liquid("oil", (1.0, 0.70, 0.12), (0.95, 0.70, 0.18), 0.18)
M_WATER = liquid("water", (0.55, 0.85, 1.0), (0.7, 0.9, 1.0), 0.10)
M_OILDROP = mat("oildrop", (0.95, 0.68, 0.10), 0.1, 0, (0.9, 0.6, 0.1), 0.6)
M_FAT = mat("fat", (0.96, 0.92, 0.74), 0.55)
M_SKIN = mat("skin", (0.62, 0.45, 0.32), 0.55)
M_SHIRT = mat("shirt", (0.95, 0.18, 0.08), 0.6)
M_PANTS = mat("pants", (0.06, 0.10, 0.28), 0.6)
M_SHOE = mat("shoe", (0.95, 0.95, 0.95), 0.5)
M_LBL = mat("lbl", (1.0, 0.7, 0.2), 0.4, 0, (1.0, 0.65, 0.15), 5.0)
M_LBLB = mat("lblb", (0.4, 0.7, 1.0), 0.4, 0, (0.4, 0.7, 1.0), 5.0)
M_RED = mat("red", (1.0, 0.25, 0.15), 0.4, 0, (1.0, 0.25, 0.12), 6.0)
M_TRAIL = mat("trail", (1.0, 0.85, 0.45), 0.2, 0, (1.0, 0.8, 0.35), 1.5)

world = bpy.data.worlds.new("w"); S.world = world; world.use_nodes = True
nt = world.node_tree; bg = nt.nodes["Background"]
tcw = nt.nodes.new("ShaderNodeTexCoord"); sep = nt.nodes.new("ShaderNodeSeparateXYZ")
nt.links.new(tcw.outputs["Generated"], sep.inputs[0])
rpw = nt.nodes.new("ShaderNodeValToRGB"); e = rpw.color_ramp.elements
e[0].position = 0.45; e[0].color = (0.62, 0.70, 0.80, 1); e[1].position = 0.85; e[1].color = (0.25, 0.45, 0.75, 1)
nt.links.new(sep.outputs["Z"], rpw.inputs[0]); nt.links.new(rpw.outputs[0], bg.inputs[0]); bg.inputs[1].default_value = 1.1
sun = bpy.data.objects.new("sun", bpy.data.lights.new("sun", "SUN"))
sun.data.energy = 3.4; sun.data.angle = math.radians(6); sun.data.color = (1.0, 0.96, 0.90)
sun.rotation_euler = (math.radians(35), 0, math.radians(-25)); S.collection.objects.link(sun)
fill = bpy.data.objects.new("fill", bpy.data.lights.new("fill", "AREA"))
fill.data.energy = 900; fill.data.size = 8; fill.location = (2, -9, 5); fill.rotation_euler = (math.radians(65), 0, 0)
S.collection.objects.link(fill)
fill2 = bpy.data.objects.new("fill2", bpy.data.lights.new("fill2", "AREA"))
fill2.data.energy = 600; fill2.data.size = 5; fill2.location = (30, -7, 4); fill2.rotation_euler = (math.radians(65), 0, 0)
S.collection.objects.link(fill2)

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

def tank(cx, w, d, h, level, liq_m, name):
    """Cutaway tank: tiled floor/back/sides, open front, liquid block. Interior x in cx±w/2, y in ±d/2, z 0..h."""
    T = 0.15
    box((cx, 0, -T / 2), (w + 2 * T, d + 2 * T, T), M_TILE, name + "floor")
    box((cx, d / 2 + T / 2, h / 2), (w + 2 * T, T, h), M_TILE, name + "back")
    for s in (-1, 1):
        box((cx + s * (w / 2 + T / 2), 0, h / 2), (T, d + 2 * T, h), M_TILE, name + "side")
        box((cx + s * (w / 2 + T / 2), 0, h + 0.04), (T + 0.06, d + 2 * T + 0.06, 0.08), M_RIM, name + "rimS")
    box((cx, d / 2 + T / 2, h + 0.04), (w + 2 * T + 0.06, T + 0.06, 0.08), M_RIM, name + "rimB")
    liq = box((cx, 0, level / 2), (w, d, level), liq_m, name + "liq"); noshadow(liq)
    return liq
# ---------- person mannequin (pelvis at origin, faces -y, shoulders along x) ----------
STAND = 0.915
def person(name, shirt):
    body = empty(name)
    torso = sphere((0, 0, 0.30), 1.0, shirt, "torso", body, 22); torso.scale = (0.20, 0.12, 0.32)
    o = sphere((0, 0, 0.02), 1.0, M_PANTS, "hips", body, 22); o.scale = (0.18, 0.13, 0.13)
    cyl_between((0, 0, 0.58), (0, 0, 0.66), 0.045, M_SKIN, body, "neck")
    sphere((0, 0, 0.76), 0.105, M_SKIN, "head", body, 20)
    arms, legs = [], []
    for side in (-1, 1):
        sh = empty(f"{name}sh{side}", (side * 0.21, 0, 0.5), body)
        cyl_between((0, 0, 0), (side * 0.03, 0, -0.30), 0.045, M_SKIN, sh, "upperarm")
        cyl_between((side * 0.03, 0, -0.30), (side * 0.04, 0, -0.58), 0.04, M_SKIN, sh, "forearm")
        sh.rotation_mode = "XYZ"; arms.append(sh)
    for side in (-1, 1):
        hp = empty(f"{name}hp{side}", (side * 0.09, 0, 0), body)
        cyl_between((0, 0, 0), (side * 0.01, 0, -0.45), 0.068, M_PANTS, hp, "thigh")
        cyl_between((side * 0.01, 0, -0.45), (side * 0.01, 0, -0.86), 0.05, M_SKIN, hp, "shin")
        ft = sphere((side * 0.01, -0.05, -0.88), 1.0, M_SHOE, "foot", hp, 12); ft.scale = (0.05, 0.12, 0.04)
        hp.rotation_mode = "XYZ"; legs.append(hp)
    body.rotation_mode = "XYZ"
    return {"body": body, "torso": torso, "arms": arms, "legs": legs}
def pose(P, f, loc, rot=(0, 0, 0), arm=0.15, leg=(0.0, 0.0), chest=1.0, arm_fwd=0.0):
    b = P["body"]; b.location = loc; b.rotation_euler = rot
    b.keyframe_insert("location", frame=f); b.keyframe_insert("rotation_euler", frame=f)
    P["torso"].scale = (0.20 * chest, 0.12 * chest ** 1.6, 0.32); P["torso"].keyframe_insert("scale", frame=f)
    for k, sh in enumerate(P["arms"]):
        side = -1 if k == 0 else 1
        sh.rotation_euler = (arm_fwd, -side * arm, 0); sh.keyframe_insert("rotation_euler", frame=f)
    for k, hp in enumerate(P["legs"]):
        hp.rotation_euler = (leg[k], 0, 0); hp.keyframe_insert("rotation_euler", frame=f)

FIG = person("fig", M_SHIRT)
FW = person("figw", M_SHIRT)
FO = person("figo", M_SHIRT)

# ======================= TIL-52: swimming in syrup =======================
# Gettelfinger & Cussler 2004 (AIChE J. 50:2646): 25 m pool, ~310 kg guar gum, viscosity 1.92 mPa·s (~2× water),
# 16 swimmers, times differed by no more than ~4 %, neither fluid consistently faster. Cussler: "it looked like snot".
M_SYRUP = liquid("syrup", (1.0, 0.62, 0.10), (0.98, 0.70, 0.20), 0.30)
M_GOO = mat("goo", (0.95, 0.66, 0.14), 0.08, 0, (0.9, 0.55, 0.08), 0.5)
M_SACK = mat("sack", (0.86, 0.80, 0.66), 0.9)
M_SACKTXT = mat("sacktxt", (0.12, 0.10, 0.08), 0.6)
M_GREEN = mat("green", (0.2, 1.0, 0.35), 0.4, 0, (0.2, 1.0, 0.35), 6.0)
M_BLUE2 = mat("shirt2", (0.10, 0.45, 0.95), 0.6)
M_ROPE_R = mat("roper", (0.95, 0.15, 0.12), 0.5)
M_ROPE_W = mat("ropew", (0.95, 0.95, 0.95), 0.5)
M_GLASS = mat("glass", (0.85, 0.92, 1.0), 0.05)

def ease(x): x = max(0.0, min(1.0, x)); return 1 - (1 - x) ** 3
t2, t3, t4, t5, t6, t7 = (L[i]["start"] for i in range(2, 8))
tc = CARD_START

# ---------- RACE set (origin): two 25 m lanes side by side, water (front, y=-0.8) and syrup (back, y=+0.8) ----------
LANE_W, DEPTH, LEN = 1.5, 1.3, 25.0
SURF = DEPTH
box((LEN / 2, 0, -0.08), (LEN + 0.6, 2 * LANE_W + 0.6, 0.16), M_TILE, "rfloor")
box((LEN / 2, LANE_W + 0.15, SURF / 2 + 0.1), (LEN + 0.6, 0.3, SURF + 0.2), M_TILE, "rback")
box((LEN + 0.15, 0, SURF / 2 + 0.1), (0.3, 2 * LANE_W + 0.6, SURF + 0.2), M_TILE, "rwall")
box((LEN / 2 - 1.5, LANE_W + 1.6, SURF + 0.05), (LEN + 3, 2.6, 0.12), M_DECK, "rdeckB")
box((LEN + 2.3, 0.6, SURF + 0.06), (4.0, 2 * LANE_W + 6, 0.12), M_DECK, "rdeckE")
bpy.ops.mesh.primitive_plane_add(size=600, location=(0, 0, -0.2)); link(bpy.context.object, M_DECK)
WAT = box((LEN / 2, -LANE_W / 2, SURF / 2), (LEN, LANE_W, SURF), M_WATER, "wlane"); noshadow(WAT)
SYR = box((LEN / 2, LANE_W / 2, SURF / 2), (LEN, LANE_W, SURF), M_SYRUP, "slane"); noshadow(SYR)
# lane rope between them (red/white floats)
for k in range(int(LEN / 0.3)):
    s = sphere((0.15 + k * 0.3, 0, SURF + 0.02), 0.07, M_ROPE_R if (k // 4) % 2 else M_ROPE_W, "float", None, 10)
    s.scale = (1.6, 1, 1)

SW = person("sw", M_BLUE2)     # water swimmer
SS = person("ss", M_SHIRT)     # syrup swimmer
PRONE = (math.radians(90), 0, math.radians(90))   # face down, head +x
V_SWIM = 1.45
T_TOUCH = t4 + 1.05
X_WALL = LEN - 0.98            # pelvis x when the hand reaches the wall
def swim_x(u, lag=0.0):
    return min(X_WALL - lag, X_WALL - V_SWIM * (T_TOUCH - u) - lag) if u < T_TOUCH else X_WALL - lag
def swim_pose(P, f, x, y, u, phase=0.0, stopped=False):
    b = P["body"]; b.location = (x, y, SURF - 0.06 + 0.02 * math.sin(u * 9 + phase)); b.rotation_euler = PRONE
    b.keyframe_insert("location", frame=f); b.keyframe_insert("rotation_euler", frame=f)
    P["torso"].scale = (0.20, 0.12, 0.32); P["torso"].keyframe_insert("scale", frame=f)
    w = 0.0 if stopped else u * 2 * math.pi / 1.1 + phase
    for k, sh in enumerate(P["arms"]):
        a = math.pi if stopped and k == 0 else (w + k * math.pi)
        sh.rotation_euler = (-(a % (2 * math.pi)), 0, 0); sh.keyframe_insert("rotation_euler", frame=f)
    for k, hp in enumerate(P["legs"]):
        hp.rotation_euler = (0 if stopped else 0.35 * math.sin(u * 14 + k * math.pi), 0, 0); hp.keyframe_insert("rotation_euler", frame=f)
LBL_W = text("WATER", (0, 0, 0), (math.radians(55), 0, 0), 0.20, M_LBLB)
LBL_S = text("SYRUP", (0, 0, 0), (math.radians(55), 0, 0), 0.20, M_LBL)
LBL_T = text("TIMES WITHIN 4 %", (LEN - 1.3, 0.0, SURF + 1.05), (math.radians(55), 0, 0), 0.24, M_LBL)
WAKE = [sphere((0, 0, -20), random.uniform(0.06, 0.12), M_GOO, "wake", None, 10) for _ in range(14)]

# ---------- FILL set (x = 200): 25 m pool of goo seen from above, sacks of guar gum dropped in ----------
FX = 200.0
box((FX, 0, -0.1), (14, 8, 0.2), M_TILE, "ffloor")
for sx, sy, w, d in [(FX, 3.6, 14, 0.8), (FX, -3.6, 14, 0.8), (FX - 6.6, 0, 0.8, 8), (FX + 6.6, 0, 0.8, 8)]:
    box((sx, sy, 0.8), (w, d, 1.6), M_DECK, "fdeck")
FPOOL = box((FX, 0, 0.6), (12.4, 6.4, 1.2), M_SYRUP, "fpool"); noshadow(FPOOL)
SACKS = []
for k in range(4):
    sk = box((0, 0, 0), (0.75, 0.5, 0.32), M_SACK, f"sack{k}")
    text("GUAR GUM", (0, -0.251, 0.02), TR, 0.12, M_SACKTXT, parent=sk)
    text("GUAR GUM", (0, 0, 0.161), (0, 0, 0), 0.12, M_SACKTXT, parent=sk)
    SACKS.append(sk)
SACK_X = [FX - 2.6, FX - 0.6, FX + 1.4, FX + 3.2]; SACK_Y = [-0.6, 0.9, -0.9, 0.5]
SACK_T = [t2 + 0.15, t2 + 0.55, t2 + 0.95, t2 + 1.3]
SPLASH = [[sphere((0, 0, -20), random.uniform(0.05, 0.11), M_GOO, "spl", None, 10) for _ in range(7)] for _ in range(4)]
SPLV = [[V((random.uniform(-1.3, 1.3), random.uniform(-1.3, 1.3), random.uniform(2.4, 3.8))) for _ in range(7)] for _ in range(4)]

# ---------- THICK set (x = 300): two beakers, a ball lifted out of each ----------
TX = 300.0
box((TX, 0.3, -0.05), (3.2, 2.0, 0.1), M_PLINTH, "tbench")
BEAK = {}
for k, (bx, liqm, lbl, lm) in enumerate([(TX - 0.6, M_WATER, "WATER  1×", M_LBLB), (TX + 0.6, M_SYRUP, "GOO  2×", M_LBL)]):
    bpy.ops.mesh.primitive_cylinder_add(vertices=40, radius=0.36, depth=0.8, location=(bx, 0, 0.4))
    lq = bpy.context.object; bpy.ops.object.shade_smooth(); link(lq, liqm); noshadow(lq)
    bpy.ops.mesh.primitive_torus_add(major_radius=0.37, minor_radius=0.015, location=(bx, 0, 0.82))
    link(bpy.context.object, M_RIM)
    text(lbl, (bx, -0.45, 1.12), TR, 0.13, lm)
    ball = sphere((bx, 0, 0.6), 0.09, M_RIM, f"ball{k}", None, 20)
    BEAK[k] = (bx, ball)
STRAND = cyl_between((0, 0, 0), (0, 0, 1), 0.022, M_GOO, None, "strand", caps=False)
STRAND.rotation_mode = "XYZ"; STRAND.rotation_euler = (0, 0, 0)
DRIPS = [sphere((0, 0, -20), 0.028, M_WATER, "drip", None, 10) for _ in range(6)]

# ---------- FORCES / SNOT set (x = 400): one swimmer in a short syrup tank, side view ----------
QX = 400.0; QW, QD, QH, QLEV = 4.0, 1.6, 2.0, 1.6
tank(QX, QW, QD, QH, QLEV, M_SYRUP, "q")
box((QX + 3.0, 0, QH / 2), (2.0, QD + 0.3, QH), M_DECK, "qdeck")
SQ = person("sq", M_SHIRT)
ARROWS = {}
for name, col, sgn, lbl in [("drag", M_RED, -1, "DRAG"), ("push", M_GREEN, 1, "PUSH")]:
    a = empty(name)
    cyl_between((0, 0, 0), (sgn * 0.75, 0, 0), 0.045, col, a, "shaft", caps=False)
    bpy.ops.mesh.primitive_cone_add(vertices=16, radius1=0.11, depth=0.24, location=(sgn * 0.85, 0, 0), rotation=(0, sgn * math.pi / 2, 0))
    link(bpy.context.object, col, a)
    text(lbl, (sgn * 0.45, -0.02, 0.24), TR, 0.2, col, parent=a)
    ARROWS[name] = a
GOO_STR = [cyl_between((0, 0, 0), (0, 0, 1), 0.02, M_GOO, None, "gstr", caps=False) for _ in range(3)]
for g in GOO_STR: g.rotation_mode = "QUATERNION"

# ---------- timing / modes ----------
def mode_of(t):
    if t < t2 - 0.05: return "hook"
    if t < t3 - 0.05: return "fill"
    if t < t4 - 0.05: return "thick"
    if t < t5 - 0.05: return "race"
    if t < t6 - 0.05: return "forces"
    if t < tc + 0.9: return "snot"
    return "hook"

def place_strand(o, a, b, r=0.02):
    a, b = V(a), V(b); d = b - a
    o.location = (a + b) / 2; o.scale = (r / 0.02, r / 0.02, max(d.length, 1e-3))
    o.rotation_mode = "QUATERNION"; o.rotation_quaternion = d.to_track_quat("Z", "Y")

HOOK_AT = {}
for f in range(0, N + 1):
    t = f / FPS; m = mode_of(t)
    u = t - DUR if (m == "hook" and t > 1.0) else t          # loop: end frames replay the opening
    # race swimmers (always animated)
    xs = swim_x(u, 0.0); xw = swim_x(u, 0.06)
    swim_pose(SW, f, xw, -LANE_W / 2, u, 0.0, stopped=u >= T_TOUCH)
    swim_pose(SS, f, xs, LANE_W / 2, u, 0.9, stopped=u >= T_TOUCH)
    HOOK_AT[f] = (xs + xw) / 2
    for lb, x, y in [(LBL_W, xw, -LANE_W / 2), (LBL_S, xs, LANE_W / 2)]:
        lb.location = (x - 0.15, y - 0.55, SURF + 0.12); lb.keyframe_insert("location", frame=f)
    vis(LBL_T, m == "race" and t > T_TOUCH - 0.1, f)
    # goo wake behind the syrup swimmer (stretchy blobs lag behind the feet)
    for k, w in enumerate(WAKE):
        lagx = 0.9 + 0.14 * k + 0.05 * math.sin(u * 3 + k)
        on = m in ("hook", "race") and u < T_TOUCH + 0.4
        w.location = (xs - lagx, LANE_W / 2 + 0.12 * math.sin(k * 1.7), SURF + 0.03 + 0.05 * abs(math.sin(u * 6 + k))) if on else (0, 0, -20)
        w.keyframe_insert("location", frame=f)
    # fill: sacks fall and splash
    for k, sk in enumerate(SACKS):
        tt = t - SACK_T[k]
        if tt < -0.6: z = 6.0
        elif tt < 0: z = 1.2 + 4.9 * (tt ** 2) * 2.6
        else: z = 1.2 - min(tt, 1.2) * 0.25
        sk.location = (SACK_X[k], SACK_Y[k], z); sk.rotation_euler = (0.2 * k, 0.15, 0.3 * k + 0.4 * max(tt, -0.6))
        sk.keyframe_insert("location", frame=f); sk.keyframe_insert("rotation_euler", frame=f)
        for j, d in enumerate(SPLASH[k]):
            if 0 <= tt < 0.75:
                vv = SPLV[k][j]; d.location = (SACK_X[k] + vv.x * tt, SACK_Y[k] + vv.y * tt, 1.2 + vv.z * tt - 4.9 * tt * tt)
            else: d.location = (0, 0, -20)
            d.keyframe_insert("location", frame=f)
    # thick: both balls rise; the goo one pulls a long strand, the water one sheds quick drips
    lift = ease((t - t3) / 1.0)
    for k, (bx, ball) in BEAK.items():
        ball.location = (bx, 0, 0.6 + 0.75 * lift); ball.keyframe_insert("location", frame=f)
    bxg, ballg = BEAK[1]; top = 0.6 + 0.75 * lift - 0.07
    if m == "thick" and lift > 0.25:
        place_strand(STRAND, (bxg, 0, 0.8), (bxg, 0, top), 0.02 + 0.03 * (1 - lift))
    else:
        STRAND.location = (0, 0, -20); STRAND.scale = (1, 1, 0.01)
    STRAND.keyframe_insert("location", frame=f); STRAND.keyframe_insert("scale", frame=f); STRAND.keyframe_insert("rotation_quaternion", frame=f)
    bxw, _ = BEAK[0]
    for j, d in enumerate(DRIPS):
        ph = (t - t3 - 0.35 - j * 0.18)
        if m == "thick" and 0 <= ph < 0.45:
            d.location = (bxw, 0, 0.6 + 0.75 * lift - 0.1 - 4.9 * ph * ph * 2)
        else: d.location = (0, 0, -20)
        d.keyframe_insert("location", frame=f)
    # forces: one swimmer swims in place in the short tank; arrows grow in
    qz = QLEV - 0.55
    if m == "snot":
        st = ease((t - t6) / 0.9)
        b = SQ["body"]; b.location = (QX + 1.0, 0, qz + 0.0 + st * 0.95); b.rotation_euler = (0, 0, 0)
        b.keyframe_insert("location", frame=f); b.keyframe_insert("rotation_euler", frame=f)
        SQ["torso"].scale = (0.20, 0.12, 0.32); SQ["torso"].keyframe_insert("scale", frame=f)
        for k, sh in enumerate(SQ["arms"]):
            side = -1 if k == 0 else 1
            ang = (2.6 * st if k == 1 else 0.25)
            sh.rotation_euler = (0, -side * ang, 0); sh.keyframe_insert("rotation_euler", frame=f)
        for k, hp in enumerate(SQ["legs"]):
            hp.rotation_euler = (0, 0, 0); hp.keyframe_insert("rotation_euler", frame=f)
    else:
        b = SQ["body"]; b.location = (QX - 0.2, 0, qz + 0.02 * math.sin(t * 9)); b.rotation_euler = PRONE
        b.keyframe_insert("location", frame=f); b.keyframe_insert("rotation_euler", frame=f)
        SQ["torso"].scale = (0.20, 0.12, 0.32); SQ["torso"].keyframe_insert("scale", frame=f)
        w = t * 2 * math.pi / 1.1
        for k, sh in enumerate(SQ["arms"]):
            sh.rotation_euler = (-((w + k * math.pi) % (2 * math.pi)), 0, 0); sh.keyframe_insert("rotation_euler", frame=f)
        for k, hp in enumerate(SQ["legs"]):
            hp.rotation_euler = (0.35 * math.sin(t * 14 + k * math.pi), 0, 0); hp.keyframe_insert("rotation_euler", frame=f)
    gA = ease((t - t5 - 0.15) / 0.5); gB = ease((t - t5 - 0.9) / 0.5)
    ARROWS["drag"].location = (QX + 0.25, -QD / 2 - 0.15, qz + 0.45); ARROWS["drag"].scale = (gA if m == "forces" else 0.0001,) * 3
    ARROWS["push"].location = (QX - 0.6, -QD / 2 - 0.15, qz - 0.35); ARROWS["push"].scale = (gB if m == "forces" else 0.0001,) * 3
    for a in ARROWS.values(): a.keyframe_insert("location", frame=f); a.keyframe_insert("scale", frame=f)
    # snot: stretchy strands hanging from the raised arm down to the surface
    if m == "snot":
        st = ease((t - t6) / 0.9); hx = QX + 1.0 + 0.21; hz = qz + st * 0.95 + 0.5 + 0.55 * st
        for j, g in enumerate(GOO_STR):
            a = V((hx + 0.04 * (j - 1) + 0.1 * st, -0.02 * j, hz - 0.08 * j)); bb = V((hx + 0.15 * (j - 1), 0.05 * j, QLEV))
            g.location = (a + bb) / 2; d = a - bb; g.scale = (1 - 0.15 * j, 1 - 0.15 * j, max(d.length, 0.01))
            g.rotation_quaternion = d.to_track_quat("Z", "Y")
    else:
        for g in GOO_STR: g.location = (0, 0, -20); g.scale = (1, 1, 0.01)
    for g in GOO_STR:
        g.keyframe_insert("location", frame=f); g.keyframe_insert("scale", frame=f); g.keyframe_insert("rotation_quaternion", frame=f)

# ---------- camera ----------
cam = bpy.data.objects.new("cam", bpy.data.cameras.new("cam")); S.collection.objects.link(cam); S.camera = cam
cam.data.sensor_fit = "VERTICAL"; cam.data.sensor_height = 24; cam.data.clip_end = 3000; cam.data.clip_start = 0.02
tgt = empty("tgt"); c = cam.constraints.new("TRACK_TO"); c.target = tgt
c.track_axis = "TRACK_NEGATIVE_Z"; c.up_axis = "UP_Y"
def cam_for(f, t, m):
    if m in ("hook", "race"):
        x = HOOK_AT[f]
        if m == "race":
            k = ease((t - t4) / 0.8)
            return V((x - 0.2, -5.4, SURF + 4.3)), V((x + 0.5, 0.0, SURF + 0.1)), 27
        return V((x + 0.1, -5.6, SURF + 4.4)), V((x + 0.3, 0.0, SURF + 0.05)), 26
    if m == "fill":
        k = ease((t - t2) / 1.9)
        return V((FX + 0.2, -7.2 + 1.0 * k, 6.8 - 0.6 * k)), V((FX + 0.3, 0.2, 0.9)), 26
    if m == "thick":
        k = ease((t - t3) / 1.3)
        return V((TX, -4.6 + 0.4 * k, 1.5)), V((TX, 0, 0.95)), 28
    if m == "forces":
        k = ease((t - t5) / 2.5)
        return V((QX - 0.15, -5.6 + 0.4 * k, qz + 0.6)), V((QX - 0.15, 0, qz + 0.1)), 28
    k = ease((t - t6) / 1.0)
    return V((QX + 1.0, -4.6 + 0.5 * k, QLEV + 1.0)), V((QX + 1.05, 0, QLEV + 0.75)), 30
for f in range(0, N + 1):
    t = f / FPS; m = mode_of(t)
    p, q, lens = cam_for(f, t, m)
    cam.location = p; tgt.location = q; cam.data.lens = lens
    cam.keyframe_insert("location", frame=f); tgt.keyframe_insert("location", frame=f); cam.data.keyframe_insert("lens", frame=f)
for o in bpy.data.objects:
    ad = o.animation_data
    if ad and ad.action and hasattr(ad.action, "fcurves"):
        for fc in ad.action.fcurves:
            for kp in fc.keyframe_points: kp.interpolation = "CONSTANT"

json.dump({"t_touch": T_TOUCH, "sack_t": SACK_T, "t_card": tc,
           "cuts": [t2 - 0.05, t3 - 0.05, t4 - 0.05, t5 - 0.05, t6 - 0.05, tc + 0.9]},
          open("/home/claude/reel/beats.json", "w"), indent=1)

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
