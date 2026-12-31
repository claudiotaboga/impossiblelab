"""The Impossible Lab #57 - what if you swam in the Dead Sea? (recovery r6, V5 OUTLIER, all-Blender control)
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

# ======================= TIL-57: the Dead Sea =======================
M_DS = liquid("deadsea", (0.30, 0.88, 0.70), (0.55, 0.95, 0.80), 0.30)
M_WATER = liquid("water2", (0.40, 0.75, 1.0), (0.55, 0.80, 1.0), 0.26)
M_SURF = mat("surf", (0.9, 1.0, 1.0), 0.1, 0, (0.75, 0.95, 1.0), 1.2)
M_SALT = mat("salt", (0.97, 0.97, 0.95), 0.35)
M_BLUE2 = mat("shirt2", (0.10, 0.45, 0.95), 0.6)
M_BOT = mat("bottlecap", (0.9, 0.9, 0.9), 0.3)
M_STEEL = mat("steel", (0.75, 0.76, 0.78), 0.25, 1.0)
M_CUT = mat("cut", (1.0, 0.1, 0.05), 0.4, 0, (1.0, 0.08, 0.02), 4.0)
M_RAY = mat("ray", (1.0, 0.55, 0.1), 0.4, 0, (1.0, 0.45, 0.05), 5.0)
def ease(x): x = max(0.0, min(1.0, x)); return 1 - (1 - x) ** 3
t2, t3, t4, t5, t6, t7 = (L[i]["start"] for i in range(2, 8))
tc = CARD_START
T_LOOP = DUR - 0.42

# ---------- HOOK set: two tanks ----------
TW, TD, TH, LEV = 1.15, 0.9, 2.75, 2.45
XF, XD = -0.75, 0.75
tank(XF, TW, TD, TH, LEV, M_WATER, "tf")
tank(XD, TW, TD, TH, LEV, M_DS, "td")
bpy.ops.mesh.primitive_plane_add(size=200, location=(0, 0, -0.16)); link(bpy.context.object, M_DECK)
box((0, 3.0, 2.5), (12, 0.2, 5), M_PLINTH, "bgwall")
random.seed(57)
for k in range(26):   # salt crust on the Dead Sea tank floor
    s = box((XD + random.uniform(-0.5, 0.5), random.uniform(-0.35, 0.35), 0.03), (0.07, 0.07, 0.06), M_SALT, "crust")
    s.rotation_euler = (random.uniform(0, 1), random.uniform(0, 1), random.uniform(0, 3))
LBLS = [text("FRESH", (XF + 0.1, -TD / 2 - 0.1, TH + 0.25), TR, 0.18, M_LBLB), text("DEAD SEA", (XD - 0.1, -TD / 2 - 0.1, TH + 0.25), TR, 0.18, M_LBL)]
for xx in (XF, XD): noshadow(box((xx, -TD / 2 - 0.006, LEV), (TW, 0.01, 0.03), M_SURF, "surfline"))
PF = person("pf", M_BLUE2); PD = person("pd", M_SHIRT)
P_NEUT = LEV - 0.66        # hook: water at the neck for both
P_FRESH = LEV - 0.76       # ~1.5 % out: only the top of the head
P_DEAD = LEV - 0.32        # ~21 % out: head, shoulders, upper chest
CUT = box((0, 0, 0), (0.022, 0.05, 0.08), M_CUT, "cut")
RAYS = [cyl_between((0, 0, 0), (0, 0, 1), 0.006, M_RAY, None, "ray", caps=False) for _ in range(6)]
for r in RAYS: r.rotation_mode = "QUATERNION"

# ---------- SALT set (x = 100) ----------
SX = 100.0
box((SX, 0.2, -0.05), (2.6, 1.6, 0.1), M_PLINTH, "sbench")
GL = {}
for k, (gx, lm, lbl, tl) in enumerate([(SX - 0.55, M_WATER, "OCEAN", M_LBLB), (SX + 0.55, M_DS, "DEAD SEA", M_LBL)]):
    bpy.ops.mesh.primitive_cylinder_add(vertices=40, radius=0.26, depth=0.62, location=(gx, 0.15, 0.31))
    lq = bpy.context.object; bpy.ops.object.shade_smooth(); link(lq, lm); noshadow(lq)
    bpy.ops.mesh.primitive_torus_add(major_radius=0.27, minor_radius=0.012, location=(gx, 0.15, 0.64)); link(bpy.context.object, M_RIM)
    text(lbl, (gx, -0.2, 0.86), TR, 0.11, tl)
    GL[k] = gx
CUBES = []   # 1 cube in front of the ocean glass, 10 (pyramid 4-3-2-1) in front of the Dead Sea glass
CUBES.append((box((0, 0, 0), (0.1, 0.1, 0.1), M_SALT, "sc"), V((GL[0], -0.35, 0.05)), 0))
k = 0
for row, n in enumerate([4, 3, 2, 1]):
    for j in range(n):
        x = GL[1] + (j - (n - 1) / 2) * 0.11
        CUBES.append((box((0, 0, 0), (0.1, 0.1, 0.1), M_SALT, "sc"), V((x, -0.35, 0.05 + row * 0.103)), k + 1)); k += 1
text("1×", (GL[0], -0.42, 0.45), TR, 0.13, M_LBLB)
TEN = text("≈10×", (GL[1], -0.42, 0.52), TR, 0.13, M_LBL)

# ---------- SCALE set (x = 200) ----------
CX = 200.0
box((CX, 0.2, -0.05), (3.0, 1.6, 0.1), M_PLINTH, "cbench")
bpy.ops.mesh.primitive_cone_add(vertices=4, radius1=0.16, depth=0.45, location=(CX, 0, 0.225)); link(bpy.context.object, M_STEEL)
BEAM = empty("beam", (CX, 0, 0.47)); BEAM.rotation_mode = "XYZ"
box((0, 0, 0), (1.9, 0.14, 0.04), M_STEEL, "plank", BEAM)
for s, lm, lbl, tl in [(-1, M_WATER, "WATER", M_LBLB), (1, M_DS, "DEAD SEA", M_LBL)]:
    pan = empty(f"pan{s}", (s * 0.72, 0, 0.02), BEAM)
    bpy.ops.mesh.primitive_cylinder_add(vertices=32, radius=0.15, depth=0.48, location=(0, 0, 0.24)); b = bpy.context.object
    bpy.ops.object.shade_smooth(); link(b, lm, pan); noshadow(b)
    bpy.ops.mesh.primitive_cylinder_add(vertices=24, radius=0.06, depth=0.07, location=(0, 0, 0.515)); link(bpy.context.object, M_BOT, pan)
    text(lbl, (-s * 0.05, -0.18, 0.72), TR, 0.085, tl, parent=pan)
KG = [text("1.00 kg", (CX - 0.6, -0.3, 1.6), TR, 0.13, M_LBLB), text("1.24 kg", (CX + 0.6, -0.3, 1.6), TR, 0.13, M_LBL)]
fl = bpy.data.objects.new("fl1", bpy.data.lights.new("fl1", "AREA")); fl.data.energy = 500; fl.data.size = 4
fl.location = (SX, -4, 3); fl.rotation_euler = (math.radians(60), 0, 0); S.collection.objects.link(fl)
fl = bpy.data.objects.new("fl2", bpy.data.lights.new("fl2", "AREA")); fl.data.energy = 500; fl.data.size = 4
fl.location = (CX, -4, 3); fl.rotation_euler = (math.radians(60), 0, 0); S.collection.objects.link(fl)

def mode_of(t):
    if t < t4 - 0.05: return "hook"
    if t < t5 - 0.05: return "salt"
    if t < t6 - 0.05: return "scale"
    if t < T_LOOP: return "kick"
    return "hook"

def float_pose(P, f, x, z, t, ph, arm_up=0.0):
    b = P["body"]; b.location = (x, 0.05, z + 0.015 * math.sin(t * 3.2 + ph)); b.rotation_euler = (0, 0, 0)
    b.keyframe_insert("location", frame=f); b.keyframe_insert("rotation_euler", frame=f)
    P["torso"].scale = (0.20, 0.12, 0.32); P["torso"].keyframe_insert("scale", frame=f)
    for k, sh in enumerate(P["arms"]):
        side = -1 if k == 0 else 1
        a = 1.05 + 0.12 * math.sin(t * 2.4 + ph + k)          # arms out, sculling
        if k == 1 and arm_up: a = a + (2.35 - a) * arm_up       # right arm raised out of the water (kicker)
        sh.rotation_euler = (0, -side * a, 0); sh.keyframe_insert("rotation_euler", frame=f)
    for k, hp in enumerate(P["legs"]):
        hp.rotation_euler = (0.25 * math.sin(t * 2.0 + k * math.pi + ph), 0, 0); hp.keyframe_insert("rotation_euler", frame=f)

for f in range(0, N + 1):
    t = f / FPS; m = mode_of(t)
    u = 0.0 if t >= T_LOOP else t            # loop: final frames reset to the opening state
    # answer-first (Playbook v5): frame 0 already shows the result; line 3 dunks the Dead Sea float and it pops back up
    d = (u - t3 + 0.05)
    if 0 <= d < 0.3: dunk = -0.34 * ease(d / 0.3)
    elif 0.3 <= d < 1.3: dunk = -0.34 * (1 - ease((d - 0.3) / 0.6)) + 0.07 * math.sin(min((d - 0.3) / 1.0, 1) * math.pi)
    else: dunk = 0.0
    zf = P_FRESH
    zd = P_DEAD + dunk
    up = ease((u - t6 - 0.1) / 0.6) if m == "kick" else 0.0
    float_pose(PF, f, XF, zf, t, 0.0)
    float_pose(PD, f, XD, zd, t, 1.3, up)
    # cut on the raised right forearm (shoulder at +0.21 x, 0.5 z; forearm mid ~0.45 from shoulder)
    a = 1.05 + (2.35 - 1.05) * up
    sx, sz = XD + 0.21, zd + 0.5
    cx, cz = sx + 0.44 * math.sin(a), sz - 0.44 * math.cos(a)
    on = m == "kick" and t > t7 - 0.05
    CUT.location = (cx, 0.05 - 0.045, cz) if on else (0, 0, -20); CUT.rotation_euler = (0, -a, 0)
    CUT.keyframe_insert("location", frame=f); CUT.keyframe_insert("rotation_euler", frame=f)
    pulse = 0.5 + 0.5 * math.sin((t - t7) * 14)
    for j, r in enumerate(RAYS):
        ang = j * math.pi / 3 + 0.3
        if on:
            d0 = 0.05; d1 = 0.05 + 0.07 + 0.05 * pulse
            pa = V((cx + d0 * math.cos(ang), 0.0, cz + d0 * math.sin(ang))); pb = V((cx + d1 * math.cos(ang), 0.0, cz + d1 * math.sin(ang)))
            r.location = (pa + pb) / 2; dd = pb - pa; r.scale = (1, 1, dd.length); r.rotation_quaternion = dd.to_track_quat("Z", "Y")
        else: r.location = (0, 0, -20); r.scale = (1, 1, 0.01)
        r.keyframe_insert("location", frame=f); r.keyframe_insert("scale", frame=f); r.keyframe_insert("rotation_quaternion", frame=f)
    # salt cubes drop in one by one
    for (c, pos, idx) in CUBES:
        td = t4 + 0.15 + (0.0 if idx == 0 else 0.35 + idx * 0.12)
        z = pos.z + max(0.0, 1.2 - 4.9 * max(0.0, t - td + 0.5) ** 2 * 1.0) if t < td else pos.z
        c.location = (pos.x, pos.y, z if t >= td - 0.5 else 3.0); c.keyframe_insert("location", frame=f)
    vis(TEN, t > t4 + 1.6, f)
    for o in LBLS: vis(o, m != "kick", f)
    # balance tips toward the Dead Sea bottle
    tip = ease((t - t5 - 0.3) / 0.9)
    BEAM.rotation_euler = (0, math.radians(9) * tip - math.radians(2) * math.sin(min(tip, 1) * math.pi * 2) * (1 - tip), 0)
    BEAM.keyframe_insert("rotation_euler", frame=f)
    for kk, o in enumerate(KG): vis(o, t > t5 + 0.9 + 0.3 * kk, f)

# ---------- camera ----------
cam = bpy.data.objects.new("cam", bpy.data.cameras.new("cam")); S.collection.objects.link(cam); S.camera = cam
cam.data.sensor_fit = "VERTICAL"; cam.data.sensor_height = 24; cam.data.clip_end = 3000; cam.data.clip_start = 0.02
tgt = empty("tgt"); c = cam.constraints.new("TRACK_TO"); c.target = tgt
c.track_axis = "TRACK_NEGATIVE_Z"; c.up_axis = "UP_Y"
HOOKCAM = (V((0, -6.4, 2.3)), V((0, 0, 1.95)), 30)
def cam_for(f, t, m):
    if m == "hook":
        if t >= T_LOOP or t < t2: return HOOKCAM
        k = ease((t - t2) / 2.4)
        return V((0, -6.4 + 1.4 * k, 2.3 + 0.2 * k)), V((0, 0, 1.95 + 0.3 * k)), 30 - 3 * k
    if m == "salt":
        k = ease((t - t4) / 2.0)
        return V((SX, -4.4 + 0.3 * k, 1.5)), V((SX, 0, 0.45)), 30
    if m == "scale":
        k = ease((t - t5) / 2.0)
        return V((CX, -4.4 + 0.3 * k, 1.5)), V((CX, 0, 0.8)), 23
    k = ease((t - t6) / 1.0)
    return V((XD + 0.25, -3.3 + 0.4 * k, LEV + 0.45)), V((XD + 0.3, 0, LEV + 0.35)), 36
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

json.dump({"t": [t2, t3, t4, t5, t6, t7], "t_card": tc, "t_loop": T_LOOP,
           "cuts": [t4 - 0.05, t5 - 0.05, t6 - 0.05, T_LOOP]}, open("/home/claude/reel/beats.json", "w"), indent=1)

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
