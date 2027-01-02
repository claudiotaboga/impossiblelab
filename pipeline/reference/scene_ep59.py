"""The Impossible Lab #59 (built from the ep57 helpers) — ep57 header follows:
#57 - what if you swam in the Dead Sea? (recovery r6, V5 OUTLIER, all-Blender control)
Sets: HOOK (origin) two tall cut-away tanks side by side, FRESH WATER (left) vs DEAD SEA (right), same upright mannequin;
both start at the same height (the bet), the fresh one settles to nose level (0.985 / 1.00 -> ~1.5 % out), the Dead Sea one
pops up to mid-chest (0.985 / 1.24 -> ~21 % out). v2 (Playbook v5, answer-first): both already at their float heights in frame 0; line 3 dunks the Dead Sea float and it pops back. SALT (x=100): ocean glass + 1 salt cube vs Dead Sea glass + 10 cubes.
SCALE (x=200): balance with two 1 L bottles, Dead Sea side drops (1.24 vs 1.00 kg). KICKER: close on the Dead Sea float,
a tiny cut on the forearm flashes with sting rays. Last ~0.4 s returns to the hook framing (loop).
Usage: python3 scene.py [start end [step]] | [f1,f2,...] | [f]  [--force]
"""
import bpy, addon_utils, math, random, sys, os, json, time
from mathutils import Vector
from config import FPS, FRAMES as N, DUR

random.seed(59)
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

# ======================= TIL-59: a penny from a skyscraper =======================
# Sets: FACE (origin) a physicist mannequin looking up, tower behind; the penny bounces off his forehead (frame 0 = the result)
# FALL (x=100): follow-cam down a 120 m glass tower; penny flutters, red 15 m band, speed capped at ~40 km/h
# BARS (x=200): WITH AIR 40 vs NO AIR 335 km/h columns.  KICKER: back to FACE, the penny lands on his face and bounces off.
from bpy_extras.object_utils import world_to_camera_view
def ease(x): x = max(0.0, min(1.0, x)); return 1 - (1 - x) ** 3
t2, t3, t4, t5, t6, t7 = (L[i]["start"] for i in range(2, 8))
tc = CARD_START
T_LOOP = DUR - 0.42
VT = 11.18; G = 9.81          # 25 mph terminal speed (Bloomfield, Virginia Tech wind tunnel)
def fall(s): return VT * VT / G * math.log(math.cosh(G * s / VT))
def speed(s): return VT * math.tanh(G * s / VT)
M_COPPER = mat("copper", (0.90, 0.46, 0.26), 0.28, 1.0, (0.9, 0.35, 0.12), 0.35)
M_GHOST = mat("ghost", (1.0, 0.2, 0.1), 0.3, 0.0, (1.0, 0.12, 0.04), 3.0)
M_BLUEE = mat("bluee", (0.1, 0.4, 1.0), 0.3, 0.0, (0.05, 0.3, 1.0), 2.0)
M_COAT = mat("coat", (0.93, 0.94, 0.96), 0.6)
M_DARK = mat("dark", (0.02, 0.02, 0.03), 0.4)
M_ROAD = mat("road", (0.12, 0.12, 0.13), 0.8)
M_LINE = mat("lline", (0.95, 0.9, 0.6), 0.6)
M_RING = mat("ring", (1.0, 0.85, 0.3), 0.3, 0, (1.0, 0.75, 0.2), 4.0)
def facade_mat(name):
    m = bpy.data.materials.new(name); m.use_nodes = True; nt = m.node_tree
    b = nt.nodes["Principled BSDF"]; b.inputs["Roughness"].default_value = 0.4; b.inputs["Metallic"].default_value = 0.15
    br = nt.nodes.new("ShaderNodeTexBrick"); br.offset = 0.0
    br.inputs["Color1"].default_value = (0.22, 0.38, 0.55, 1); br.inputs["Color2"].default_value = (0.30, 0.48, 0.66, 1)
    br.inputs["Mortar"].default_value = (0.72, 0.72, 0.70, 1); br.inputs["Scale"].default_value = 1.0
    br.inputs["Mortar Size"].default_value = 0.18; br.inputs["Brick Width"].default_value = 1.6; br.inputs["Row Height"].default_value = 1.75
    mp = nt.nodes.new("ShaderNodeMapping"); mp.inputs["Rotation"].default_value = (math.radians(90), 0, 0)
    tcn = nt.nodes.new("ShaderNodeTexCoord"); nt.links.new(tcn.outputs["Object"], mp.inputs["Vector"])
    nt.links.new(mp.outputs[0], br.inputs["Vector"]); nt.links.new(br.outputs["Color"], b.inputs["Base Color"])
    return m
M_FAC = facade_mat("fac"); M_FAC2 = facade_mat("fac2")

def penny(name, m=M_COPPER, r=0.0133):    # 19 mm US cent shown x1.4 for legibility
    bpy.ops.mesh.primitive_cylinder_add(vertices=40, radius=r, depth=0.0021, location=(0, 0, -50))
    o = bpy.context.object; o.name = name; link(o, m); o.rotation_mode = "XYZ"
    bpy.ops.mesh.primitive_torus_add(major_radius=r * 0.82, minor_radius=0.0011, location=(0, 0, 0.0011)); rim = bpy.context.object
    link(rim, m, o); rim.location = (0, 0, 0.0011)
    return o

# ---------- FACE set ----------
bpy.ops.mesh.primitive_plane_add(size=120, location=(0, 0, 0)); link(bpy.context.object, M_DECK)
box((0, 8, -0.001), (60, 7, 0.002), M_ROAD, "road")
for k in range(-6, 7): box((k * 4.0, 8, 0.002), (1.8, 0.15, 0.003), M_LINE, "lane")
box((0, 18, 45), (16, 8, 90), M_FAC, "towerA")          # tower the penny fell from (behind him)
box((-17, 24, 32), (10, 8, 64), M_FAC2, "towerB"); box((16, 26, 38), (10, 8, 76), M_FAC2, "towerC")
PP = person("pp", M_COAT)
PP["body"].location = (0, 0, STAND)
# replace the plain head with a tilt-able head: eyes, nose, glasses
for o in list(PP["body"].children):
    if o.name.startswith("head"): bpy.data.objects.remove(o)
HEAD = empty("headE", (0, 0, 0.66), PP["body"]); HEAD.rotation_mode = "XYZ"
sphere((0, 0, 0.10), 0.105, M_SKIN, "headS", HEAD, 24)
hair = sphere((0, 0.02, 0.135), 0.1, M_DARK, "hair", HEAD, 20); hair.scale = (1.02, 1.0, 0.8)
for sx in (-1, 1):
    sphere((sx * 0.036, -0.094, 0.115), 0.012, M_DARK, "eye", HEAD, 10)
    bpy.ops.mesh.primitive_torus_add(major_radius=0.024, minor_radius=0.0032, location=(sx * 0.036, -0.108, 0.115),
                                     rotation=(math.radians(90), 0, 0)); link(bpy.context.object, M_DARK, HEAD)
cyl_between((-0.012, -0.108, 0.117), (0.012, -0.108, 0.117), 0.003, M_DARK, HEAD, "bridge", caps=False)
nose = sphere((0, -0.106, 0.085), 0.016, M_SKIN, "nose", HEAD, 12); nose.scale = (0.8, 1.2, 1.2)
pose(PP, 0, (0, 0, STAND), arm=0.12)
TILT = -math.radians(46)
from mathutils import Matrix
def forehead():
    c = V((0, 0, STAND + 0.66)); R = Matrix.Rotation(TILT, 3, "X")
    return c + R @ V((0, 0, 0.10)) + R @ (V((0, -0.62, 0.78)).normalized() * 0.107)
FH = forehead()
IMPACT = bpy.data.objects.new("impact", None); S.collection.objects.link(IMPACT)
bpy.ops.mesh.primitive_torus_add(major_radius=1.0, minor_radius=0.05, location=FH + V((0, 0, 0.004))); RINGO = bpy.context.object
link(RINGO, M_RING); RINGO.rotation_euler = (TILT * 0.4, 0, 0)
P1 = penny("penny")

# ---------- FALL set (x = 100) ----------
FX = 100.0; TOP = 120.0
box((FX, 0.5, TOP / 2), (16, 1.0, TOP), M_FAC, "tower")
box((FX, -0.15, TOP + 0.5), (16, 0.3, 1.0), M_RIM, "parapet")
box((FX, 0.5, TOP + 0.02), (16, 1.0, 0.04), M_PLINTH, "roof")
BAND = box((FX, -0.02, TOP - 15), (16, 0.03, 0.35), M_RED, "band15")
bpy.ops.mesh.primitive_plane_add(size=80, location=(FX, -30, 0)); link(bpy.context.object, M_ROAD)
for k in range(8): box((FX - 6 + k * 1.9, -8 - (k % 3) * 3, 0.6), (1.6, 3.8, 1.2), mat(f"car{k}", [(0.9,0.2,0.1),(0.1,0.3,0.9),(0.95,0.8,0.1)][k % 3], 0.3), "car")
box((FX + 14, 3, 40), (10, 6, 80), M_FAC2, "tower2")
P2 = penny("penny2")
fl = bpy.data.objects.new("flF", bpy.data.lights.new("flF", "AREA")); fl.data.energy = 30; fl.data.size = 2
S.collection.objects.link(fl)

# ---------- BARS set (x = 200) ----------
BX = 200.0
box((BX, 2.5, 3), (12, 0.3, 6), M_FAC2, "barwall")
box((BX, 0.3, -0.05), (5, 3, 0.1), M_PLINTH, "barbase")
BAR_H = {"air": 0.30, "noair": 0.30 * 335 / 40}
COLS = {}
for key, x, m in (("air", BX - 0.7, M_BLUEE), ("noair", BX + 0.7, M_GHOST)):
    bpy.ops.mesh.primitive_cylinder_add(vertices=32, radius=0.22, depth=1.0, location=(x, 0, 0.5)); c = bpy.context.object
    bpy.ops.object.transform_apply(location=False, scale=True)
    link(c, m); c.data.transform(Matrix.Translation((0, 0, 0)));
    COLS[key] = (c, x)
PB = {k: penny("pb" + k, M_COPPER, 0.16) for k in COLS}
fl = bpy.data.objects.new("flB", bpy.data.lights.new("flB", "AREA")); fl.data.energy = 900; fl.data.size = 5
fl.location = (BX, -6, 4); fl.rotation_euler = (math.radians(60), 0, 0); S.collection.objects.link(fl)

def mode_of(t):
    if t < t2 - 0.05: return "face"
    if t < t5 - 0.05: return "fall"
    if t < t6 - 0.05: return "bars"
    if t < T_LOOP: return "kick"
    return "face"

def bounce(f, u, t_hit):
    """penny above the forehead: falls in (slow-mo), hits at t_hit, bounces up/right, tumbles off."""
    d = u - t_hit
    if d < 0:
        p = FH + V((0.01, 0.02, 0.0135 + 0.55 * (-d))); rot = (math.radians(25) + 0.6 * math.sin(u * 9), 0.4 * math.sin(u * 7), 0)
    else:
        p = FH + V((0.0135 + 0.22 * d, -0.06 * d, 0.0135 + 0.75 * d - 1.6 * d * d)); rot = (0.5 + d * 14, d * 9, 0)
    return p, rot

for f in range(0, N + 1):
    t = f / FPS; m = mode_of(t)
    u = 0.0 if t >= T_LOOP else t
    # FACE: hit at 0.14 s in the hook (frame 0 = penny about to land), again on "It bounced off."
    if m == "face": th = 0.06; uu = u
    elif m == "kick": th = t7 + 0.10; uu = t
    else: th, uu = None, None
    flinch = 0.0
    if th is not None:
        p, rot = bounce(f, uu, th)
        if m == "kick" and uu < t6 + 0.6: p = V((0, 0, -50))
        flinch = math.radians(6) * math.exp(-max(0, uu - th) * 6) if uu >= th else 0.0
        on_ring = 0 <= uu - th < 0.35
        rr = 0.02 + 0.12 * ease((uu - th) / 0.35) if on_ring else 0.0001
    else:
        p, rot, rr = V((0, 0, -50)), (0, 0, 0), 0.0001
    P1.location = p; P1.rotation_euler = rot; P1.keyframe_insert("location", frame=f); P1.keyframe_insert("rotation_euler", frame=f)
    RINGO.scale = (rr, rr, rr); RINGO.keyframe_insert("scale", frame=f)
    HEAD.rotation_euler = (TILT - flinch, 0, 0.08 * math.sin(t * 1.3)); HEAD.keyframe_insert("rotation_euler", frame=f)
    # FALL: sim time from the cut
    s = max(0.0, t - (t2 - 0.05)) if m == "fall" else 0.0
    z = TOP + 0.8 - fall(s)
    P2.location = (FX + 0.12 * math.sin(2 * math.pi * 1.1 * s), -6.0 + 0.05 * math.sin(3.1 * s), z)
    P2.rotation_euler = (math.radians(35) * math.sin(2 * math.pi * 1.4 * s) + 0.3, math.radians(40) * math.sin(2 * math.pi * 0.9 * s + 1), s * 2)
    P2.keyframe_insert("location", frame=f); P2.keyframe_insert("rotation_euler", frame=f)
    # BARS: blue present, red shoots up
    gb = ease((t - t5 - 0.15) / 0.35); gr = ease((t - t5 - 0.55) / 0.9)
    for key, g in (("air", gb), ("noair", gr)):
        c, x = COLS[key]; h = max(0.002, BAR_H[key] * g)
        c.scale = (1, 1, h); c.location = (x, 0, h / 2); c.keyframe_insert("scale", frame=f); c.keyframe_insert("location", frame=f)
        pb = PB[key]; pb.location = (x, 0, h + 0.03 + 0.02 * math.sin(t * 5)); pb.rotation_euler = (math.radians(70), 0, t * 3)
        pb.keyframe_insert("location", frame=f); pb.keyframe_insert("rotation_euler", frame=f)

# ---------- camera ----------
cam = bpy.data.objects.new("cam", bpy.data.cameras.new("cam")); S.collection.objects.link(cam); S.camera = cam
cam.data.sensor_fit = "VERTICAL"; cam.data.sensor_height = 24; cam.data.clip_end = 3000; cam.data.clip_start = 0.02
tgt = empty("tgt"); c = cam.constraints.new("TRACK_TO"); c.target = tgt
c.track_axis = "TRACK_NEGATIVE_Z"; c.up_axis = "UP_Y"
FACECAM = (FH + V((0.62, -0.95, 0.10)), FH + V((0.0, 0.05, -0.12)), 34)
def cam_for(f, t, m):
    if m == "face":
        if t >= T_LOOP: return FACECAM
        k = ease(t / 1.6)   # slow push-in over the hook
        a, b, lens = FACECAM; return a + (FH - a) * 0.10 * k, b, lens + 2 * k
    if m == "fall":
        s = max(0.0, t - (t2 - 0.05)); pz = TOP + 0.8 - fall(s)
        k = ease(s / 0.6)
        px = FX + 0.12 * math.sin(2 * math.pi * 1.1 * s)
        return V((px - 0.18, -6.38 - 0.2 * (1 - k), pz + 0.42 + 0.3 * (1 - k))), V((px + 0.05, -5.75, pz - 0.40)), 30 + 4 * k
    if m == "bars":
        k = ease((t - t5) / 2.0)
        return V((BX, -7.6 + 0.3 * k, 1.6)), V((BX, 0, 1.5)), 30
    k = ease((t - t6) / 1.2)
    a, b, lens = FACECAM
    return a + (FH - a) * (0.16 * k), b, lens + 4 * k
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
# screen positions for overlay (penny ring + speed readout, bar labels)
scr = {}
if not os.path.exists("/home/claude/reel/screen.json") or "--pos" in sys.argv:
    for f in range(0, N):
        S.frame_set(f); t = f / FPS; m = mode_of(t)
        pts = {}
        for key, o in (("p1", P1), ("p2", P2)):
            if o.location.z > -10:
                v = world_to_camera_view(S, cam, o.matrix_world.translation); pts[key] = (round(v.x, 4), round(1 - v.y, 4), round(v.z, 3))
        if m == "bars":
            for key in COLS:
                v = world_to_camera_view(S, cam, PB[key].matrix_world.translation); pts[key] = (round(v.x, 4), round(1 - v.y, 4), round(v.z, 3))
        scr[f] = pts
    json.dump(scr, open("/home/claude/reel/screen.json", "w"))
json.dump({"t": [t2, t3, t4, t5, t6, t7], "t_card": tc, "t_loop": T_LOOP, "t_cut": t2 - 0.05, "t_hit": [0.06, t7 + 0.10],
           "cuts": [t2 - 0.05, t5 - 0.05, t6 - 0.05, T_LOOP]}, open("/home/claude/reel/beats.json", "w"), indent=1)

args = [a for a in (sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else sys.argv[1:]) if a not in ("--force", "--pos")]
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
