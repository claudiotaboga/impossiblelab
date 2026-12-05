"""The Impossible Lab #29 - your heart at a hummingbird's pace (CORE V6, lane A, E22 r3).
Usage: python3 scene.py [start end [step]] | [f1,f2,...] | [f]  [--force]   (no args = all frames)
"""
import bpy, addon_utils, math, random, sys, os, json, time
from mathutils import Vector
from config import FPS, FRAMES as N, DUR

random.seed(29)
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
    return o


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

# ================= episode 29: your heart vs a hummingbird's (CORE V6, lane A, E22 r3 hand on chest) =================
# Hook (t = 0): a see-through anatomy bust on a lab counter, YOUR hand flat on its chest over a slowly thumping red heart;
# a hummingbird hovers beside it, its tiny heart strobing. L2 close on the bird (1,200/min). L3 close on your chest (70).
# L4 set B: two tubes of the same 100,800 beats: the bird's fills in 1.5 s ("84 MIN"), yours barely starts ("24 H").
# L5 close on the bird at a flower, orange heat sparks leaving its body. L6 night falls (blue), bird perches on a twig,
# frost. L7 wide: its heart now thumps slower than yours (≈ 50 vs 70). After the card: day hook framing again (loop).
M_WALL = mat("wall", (0.10, 0.12, 0.15), 0.9)
M_FLOOR = noise_mat("floor", (0.05, 0.05, 0.06), (0.09, 0.09, 0.10), 3.0, 0.6)
M_CTR = noise_mat("counter", (0.05, 0.05, 0.055), (0.11, 0.11, 0.12), 40.0, 0.35)
M_CAB = mat("cab", (0.10, 0.16, 0.20), 0.5)
M_STAND = mat("stand", (0.03, 0.03, 0.035), 0.3, 0.6)
def body_mat(name):
    m = bpy.data.materials.new(name); m.use_nodes = True; nt = m.node_tree
    for n in list(nt.nodes):
        if n.type != "OUTPUT_MATERIAL": nt.nodes.remove(n)
    out = next(n for n in nt.nodes if n.type == "OUTPUT_MATERIAL")
    tr = nt.nodes.new("ShaderNodeBsdfTransparent"); tr.inputs[0].default_value = (0.90, 0.95, 1.0, 1)
    em = nt.nodes.new("ShaderNodeEmission"); em.inputs[0].default_value = (0.55, 0.80, 1.0, 1); em.inputs[1].default_value = 1.2
    fr = nt.nodes.new("ShaderNodeLayerWeight"); fr.inputs["Blend"].default_value = 0.3
    pw = nt.nodes.new("ShaderNodeMath"); pw.operation = "POWER"; pw.inputs[1].default_value = 2.5
    ml = nt.nodes.new("ShaderNodeMath"); ml.operation = "MULTIPLY"; ml.inputs[1].default_value = 0.75
    nt.links.new(fr.outputs["Facing"], pw.inputs[0]); nt.links.new(pw.outputs[0], ml.inputs[0])
    mx = nt.nodes.new("ShaderNodeMixShader"); nt.links.new(ml.outputs[0], mx.inputs[0])
    nt.links.new(tr.outputs[0], mx.inputs[1]); nt.links.new(em.outputs[0], mx.inputs[2]); nt.links.new(mx.outputs[0], out.inputs[0])
    return m
M_BODY = body_mat("body")
M_PANE = pane_mat("pane")
M_SKIN = mat("skin", (0.55, 0.36, 0.25), 0.55)
M_NAIL = mat("nail", (0.85, 0.70, 0.64), 0.3)
M_HEART = mat("heart", (0.8, 0.02, 0.03), 0.4, 0, (1.0, 0.05, 0.04), 3.0)
M_HEARTB = mat("heartb", (0.8, 0.02, 0.03), 0.4, 0, (1.0, 0.05, 0.04), 3.0)
HEM, HEMB = bsdf(M_HEART).inputs["Emission Strength"], bsdf(M_HEARTB).inputs["Emission Strength"]
M_GREEN = mat("bgreen", (0.05, 0.45, 0.22), 0.25, 0.55)
M_BELLY = mat("bbelly", (0.80, 0.80, 0.76), 0.6)
M_THROAT = mat("throat", (0.75, 0.04, 0.20), 0.2, 0.6)
M_BEAK = mat("beak", (0.03, 0.03, 0.03), 0.4)
M_WING = mat("wing", (0.10, 0.18, 0.14), 0.5)
M_WINGB = liquid("wingblur", (0.92, 0.96, 0.94), (0.3, 0.4, 0.35), 0.06)
M_EYE = mat("eye", (0.01, 0.01, 0.01), 0.1)
M_PETAL = mat("petal", (0.85, 0.10, 0.45), 0.5)
M_STEM = mat("stem", (0.10, 0.35, 0.10), 0.6)
M_TWIG = mat("twig", (0.25, 0.15, 0.08), 0.8)
M_FIRE = mat("spark", (1.0, 0.45, 0.05), 0.5, 0, (1.0, 0.45, 0.05), 6.0)
M_FROST = mat("frostp", (0.9, 0.95, 1.0), 0.3, 0, (0.8, 0.9, 1.0), 2.0)
M_RED = mat("redfill", (0.7, 0.02, 0.03), 0.3, 0, (1.0, 0.05, 0.04), 1.6)
M_WHITE = mat("lblw", (1, 1, 1), 0.4, 0, (1, 1, 1), 3.0)
M_AMB = mat("lbla", (1.0, 0.55, 0.08), 0.4, 0, (1.0, 0.5, 0.06), 3.0)
M_CYAN = mat("lblc", (0.4, 0.8, 1.0), 0.4, 0, (0.4, 0.8, 1.0), 3.0)

world = bpy.data.worlds.new("w"); S.world = world; world.use_nodes = True
WBG = world.node_tree.nodes["Background"]; WBG.inputs[0].default_value = (0.20, 0.22, 0.26, 1); WBG.inputs[1].default_value = 0.5
S.view_settings.exposure = -0.3

# ---------- timing ----------
t2, t3, t4, t5, t6, t7 = (L[i]["start"] for i in range(2, 8))
tc = CARD_START
T_LOOP = tc + 0.25
def clamp01(x): return max(0.0, min(1.0, x))
def night(t): return t6 - 0.05 <= t < T_LOOP

# ---------- set A: lab counter, bust, bird ----------
bpy.ops.mesh.primitive_plane_add(size=1, location=(0, 0, 0)); g = bpy.context.object; g.scale = (30, 30, 1); link(g, M_FLOOR)
box((1.5, 0.85, 1.5), (9, 0.05, 3), M_WALL, "wall")
box((0, 0.15, 0.45), (1.6, 0.9, 0.86), M_CAB, "cabA")
box((0, 0.15, 0.88), (1.66, 0.94, 0.04), M_CTR, "ctrA")
TC = V((-0.22, 0.0, 1.28))                                   # torso centre
cyl((TC.x, 0, 0.94), 0.10, 0.04, M_STAND, "base")
cyl((TC.x, 0, 0.99), 0.025, 0.10, M_STAND, "post")
tor = sphere(TC, 1.0, M_BODY, "torso", seg=40); tor.scale = (0.19, 0.115, 0.29); noshadow(tor)
for sx in (-1, 1):
    sh = sphere(TC + V((sx * 0.17, 0, 0.21)), 0.075, M_BODY, "shoulder", seg=24); noshadow(sh)
nk = cyl(TC + V((0, 0, 0.33)), 0.05, 0.10, M_BODY, "neck"); noshadow(nk)
hd = sphere(TC + V((0, 0, 0.47)), 1.0, M_BODY, "head", seg=32); hd.scale = (0.085, 0.095, 0.11); noshadow(hd)
def heart_obj(name, m, size):
    e = empty(name)
    for sx in (-1, 1):
        sphere((sx * 0.28, 0, 0.18), 0.36, m, name + "_lobe", e, 20)
    bpy.ops.mesh.primitive_cone_add(vertices=24, radius1=0.62, radius2=0.02, depth=0.85, location=(0, 0, -0.25), rotation=(math.pi, 0, 0))
    c = bpy.context.object; bpy.ops.object.shade_smooth(); link(c, m, e)
    e["size"] = size
    return e
HEART = heart_obj("hheart", M_HEART, 0.075); HEART.location = TC + V((0.065, -0.01, 0.06)); HEART.rotation_euler = (0, math.radians(-15), 0)
# your hand flat on the chest, just above-left of the heart (person's right hand crossing over)
HAND = empty("hand")
PALM = TC + V((0.025, -0.118, 0.15))
pm = sphere(PALM, 1.0, M_SKIN, "palm", HAND, 20); pm.scale = (0.048, 0.016, 0.055); pm.rotation_euler = (0, math.radians(-35), 0)
for k, (dx, dz, ln) in enumerate(((-0.030, 0.045, 0.060), (-0.010, 0.055, 0.070), (0.012, 0.058, 0.068), (0.032, 0.050, 0.055))):
    a = PALM + V((dx, -0.004, dz)); b = a + V((0.40, 0, 0.92)).normalized() * ln
    cyl_between(a, b, 0.0085, M_SKIN, HAND, "finger", True, 10)
    nl = sphere(b + V((0, -0.006, -0.004)), 1.0, M_NAIL, "nail", HAND, 8); nl.scale = (0.006, 0.002, 0.007)
cyl_between(PALM + V((-0.035, -0.006, -0.035)), PALM + V((-0.005, -0.012, 0.0)), 0.010, M_SKIN, HAND, "thumb", True, 10)
WRIST = PALM + V((-0.06, -0.012, -0.05))
cyl_between(PALM + V((-0.02, -0.006, -0.02)), WRIST, 0.024, M_SKIN, HAND, "wrist", True, 14)
ELB = TC + V((-0.27, -0.12, -0.10))
cyl_between(WRIST, ELB, 0.033, M_SKIN, HAND, "forearm", True, 16)
cyl_between(ELB, TC + V((-0.19, -0.01, 0.20)), 0.040, M_SKIN, HAND, "upperarm", True, 16)
# hummingbird (~1.5x life size for readability)
B0 = V((0.17, -0.08, 1.40))
BIRD = empty("bird", B0); BIRD.scale = (1.6, 1.6, 1.6)
bd = sphere((0, 0, 0), 1.0, M_GREEN, "bbody", BIRD, 24); bd.scale = (0.050, 0.026, 0.026); bd.rotation_euler = (0, math.radians(30), 0)
bl = sphere((-0.002, -0.010, -0.010), 1.0, M_BELLY, "belly", BIRD, 16); bl.scale = (0.036, 0.018, 0.016); bl.rotation_euler = (0, math.radians(30), 0)
hb = sphere((-0.045, 0, 0.032), 0.022, M_GREEN, "bhead", BIRD, 20)
th = sphere((-0.040, -0.010, 0.018), 1.0, M_THROAT, "throat", BIRD, 12); th.scale = (0.016, 0.012, 0.010)
for sy in (-1, 1): sphere((-0.055, sy * 0.016, 0.040), 0.0045, M_EYE, "eye", BIRD, 8)
cyl_between((-0.065, 0, 0.032), (-0.135, 0, 0.022), 0.0025, M_BEAK, BIRD, "beak", False, 8)
tl = box((0.058, 0, -0.032), (0.040, 0.020, 0.004), M_GREEN, "tail", BIRD); tl.parent = BIRD; tl.rotation_euler = (0, math.radians(35), 0)
WINGS = []
for sy in (-1, 1):
    piv = empty("wpiv", (0.005, sy * 0.022, 0.020), BIRD)
    w = sphere((0, 0, 0.045), 1.0, M_WING, "wing", piv, 12); w.scale = (0.018, 0.003, 0.048)
    wb = sphere((0, 0, 0.040), 1.0, M_WINGB, "wingblur", piv, 12); wb.scale = (0.045, 0.002, 0.042); noshadow(wb)
    WINGS.append((piv, sy, w, wb))
BHEART = heart_obj("bheart", M_HEARTB, 0.018); BHEART.parent = BIRD; BHEART.location = (-0.015, -0.040, 0.002)
# flower (L5) and twig (night)
FLW = empty("flower", B0 + V((-0.245, 0.0, 0.02)))
bpy.ops.mesh.primitive_cone_add(vertices=24, radius1=0.022, radius2=0.004, depth=0.06, location=(0, 0, 0), rotation=(0, math.radians(-90), 0))
fc = bpy.context.object; bpy.ops.object.shade_smooth(); link(fc, M_PETAL, FLW)
cyl_between((0.02, 0, -0.01), (0.06, 0.02, -0.40), 0.004, M_STEM, FLW, "stem", False, 8)
TWIG = empty("twig")
cyl_between(B0 + V((0.50, 0.03, -0.075)), B0 + V((-0.06, 0.01, -0.052)), 0.007, M_TWIG, TWIG, "twig", True, 10)
cyl_between(B0 + V((0.24, 0.02, -0.065)), B0 + V((0.30, 0.02, 0.05)), 0.005, M_TWIG, TWIG, "twig2", True, 8)
SPARKS = []
for k in range(16):
    s_ = sphere((0, 0, 0), 1.0, M_FIRE, "spark", seg=8); noshadow(s_)
    a = random.uniform(0, 2 * math.pi); e_ = random.uniform(-0.6, 0.9)
    SPARKS.append((s_, V((math.cos(a) * math.cos(e_), -abs(math.sin(a)) * 0.5 * math.cos(e_), math.sin(e_))) * 1.6, random.uniform(0, 0.8)))
FROST = []
for k in range(40):
    p = sphere((0, 0, 0), random.uniform(0.0015, 0.003), M_FROST, "frost", seg=6); noshadow(p)
    FROST.append((p, V((random.uniform(-0.45, 0.45), random.uniform(-0.25, 0.10), random.uniform(1.15, 1.70))), random.uniform(0, 3)))

# ---------- set B: same 100,800 beats in two tubes (x = 3) ----------
BX = 3.0
box((BX, 0.15, 0.45), (1.2, 0.9, 0.86), M_CAB, "cabB")
box((BX, 0.15, 0.88), (1.26, 0.94, 0.04), M_CTR, "ctrB")
TUB_H, TUB_R, TZ0 = 0.30, 0.05, 0.92
XY, XB = BX - 0.13, BX + 0.13
FILLS = []
for x in (XY, XB):
    o = open_cyl((x, 0, TZ0 + TUB_H / 2), TUB_R, TUB_H, M_PANE, "tube", 0.0); o.visible_shadow = False
    cyl((x, 0, TZ0 - 0.005), TUB_R + 0.01, 0.01, M_STAND, "tbase")
    cyl((x, 0, TZ0 + TUB_H + 0.002), TUB_R + 0.004, 0.004, M_WHITE, "fullmark")
    fl = cyl((x, 0, TZ0), TUB_R - 0.006, 1.0, M_RED, "fill"); fl.data.transform(__import__("mathutils").Matrix.Translation((0, 0, 0.5)))
    FILLS.append(fl)
HY = heart_obj("tubeheartY", M_HEART, 0.030); HY.location = (XY, -0.02, TZ0 + TUB_H + 0.045)
HB = heart_obj("tubeheartB", M_HEARTB, 0.030); HB.location = (XB, -0.02, TZ0 + TUB_H + 0.045)
T_FILL0, T_FILL1 = t4 + 0.25, t4 + 1.55            # the bird's tube: 84 min of beats
def fill_frac(t, who):
    u = clamp01((t - T_FILL0) / (T_FILL1 - T_FILL0))
    return u if who == "B" else u * 84 / 1440        # yours: same clock time, 5.8 % of a day
# ---------- labels ----------
L_YOU = label("YOU ≈ 70/MIN", (-0.13, -0.16, 1.62), 0.030, M_WHITE)
L_BIRD = label("HUMMINGBIRD ≈ 1,200/MIN", (0.14, -0.12, 1.30), 0.020, M_AMB)
L_SAME = label("SAME 100,800 BEATS", (BX, -0.02, TZ0 + TUB_H + 0.11), 0.026, M_WHITE)
L_TY = label("YOU: 24 H", (XY, -0.08, TZ0 + 0.14), 0.022, M_WHITE)
L_TB = label("IT: 84 MIN", (XB, -0.08, TZ0 + 0.14), 0.022, M_AMB)
L_HEAT = label("TINY BODY = LOSES HEAT FAST", (0.06, -0.14, 1.53), 0.014, M_AMB)
L_BN = label("IT ≈ 50/MIN", (0.16, -0.12, 1.30), 0.030, M_CYAN)
L_YN = label("YOU ≈ 70/MIN", (-0.13, -0.16, 1.62), 0.030, M_WHITE)
TRACKED = ((L_YOU, 12), (L_BIRD, 22), (L_SAME, 18), (L_TY, 9), (L_TB, 10), (L_HEAT, 27), (L_BN, 11), (L_YN, 12))
# ---------- lights ----------
key = bpy.data.objects.new("key", bpy.data.lights.new("key", "AREA")); key.data.energy = 200; key.data.size = 1.5
key.data.color = (1.0, 0.95, 0.88); key.location = (0.8, -1.4, 2.3); key.rotation_euler = (math.radians(40), 0, math.radians(30)); S.collection.objects.link(key)
fill = bpy.data.objects.new("fill", bpy.data.lights.new("fill", "AREA")); fill.data.energy = 80; fill.data.size = 2.0
fill.data.color = (0.80, 0.88, 1.0); fill.location = (-1.0, -1.2, 1.8); fill.rotation_euler = (math.radians(55), 0, math.radians(-40)); S.collection.objects.link(fill)
moon = bpy.data.objects.new("moon", bpy.data.lights.new("moon", "AREA")); moon.data.energy = 0; moon.data.size = 2.0
moon.data.color = (0.45, 0.60, 1.0); moon.location = (0.6, -1.3, 2.2); moon.rotation_euler = (math.radians(40), 0, math.radians(20)); S.collection.objects.link(moon)
keyB = bpy.data.objects.new("keyB", bpy.data.lights.new("keyB", "AREA")); keyB.data.energy = 150; keyB.data.size = 1.2
keyB.data.color = (1.0, 0.95, 0.88); keyB.location = (BX + 0.5, -1.0, 2.0); keyB.rotation_euler = (math.radians(35), 0, math.radians(25)); S.collection.objects.link(keyB)

def thump(t, bpm):
    ph = (t * bpm / 60.0) % 1.0
    return 1 + 0.22 * math.exp(-ph * 9) + 0.10 * math.exp(-max(ph - 0.18, 0) * 12) * (ph > 0.18)
for f in range(0, N + 1):
    t = f / FPS; nt_ = night(t)
    # hearts
    sY = thump(t, 70); HEART.scale = (HEART["size"] * sY,) * 3; HEART.keyframe_insert("scale", frame=f)
    HEM.default_value = 2.0 + 6.0 * (sY - 1); HEM.keyframe_insert("default_value", frame=f)
    if nt_ and t >= t6 + 0.30: sB = thump(t + 0.4, 48)
    else: sB = 1.32 if f % 2 else 1.0                            # 1,200/min = 20 Hz -> strobe at the frame limit
    BHEART.scale = (BHEART["size"] * sB,) * 3; BHEART.keyframe_insert("scale", frame=f)
    HEMB.default_value = 2.0 + 6.0 * (sB - 1); HEMB.keyframe_insert("default_value", frame=f)
    HY.scale = (HY["size"] * sY,) * 3; HY.keyframe_insert("scale", frame=f)
    HB.scale = (HB["size"] * (1.32 if f % 2 else 1.0),) * 3; HB.keyframe_insert("scale", frame=f)
    # bird: hover bob + wing blur by day, perched + folded at night
    perched = nt_ and t >= t6 + 0.15
    bob = 0 if perched else 0.004 * math.sin(2 * math.pi * 1.6 * t)
    BIRD.location = B0 + V((0, 0, bob)); BIRD.keyframe_insert("location", frame=f)
    for piv, sy, w, wb in WINGS:
        if perched:
            piv.rotation_euler = (math.radians(sy * 8), math.radians(78), 0); vis(w, True, f, (0.018, 0.003, 0.048)); vis(wb, False, f)
        else:
            piv.rotation_euler = (math.radians(sy * 20), math.radians(50 if f % 2 else -40), 0)
            vis(w, True, f, (0.018, 0.003, 0.048)); vis(wb, True, f, (0.045, 0.002, 0.042))
        piv.keyframe_insert("rotation_euler", frame=f)
    vis(FLW, t5 - 0.05 <= t < t6 - 0.05, f)
    vis(TWIG, nt_, f)
    for s_, d, d0 in SPARKS:
        s = ((t - t5 - d0) % 0.8)
        on = t5 + d0 <= t < t6 - 0.05
        s_.location = B0 + V((0, -0.01, 0.005)) + d * (0.03 + 0.12 * s); r = 0.004 * (1 - s / 0.8)
        vis(s_, on, f, (r, r, r)); s_.keyframe_insert("location", frame=f)
    for p, p0, d0 in FROST:
        z = p0.z - ((t + d0) * 0.05) % 0.55
        p.location = (p0.x, p0.y, z); vis(p, nt_ and t >= t6 + 0.2, f); p.keyframe_insert("location", frame=f)
    for fl, who in zip(FILLS, "YB"):
        fr_ = max(fill_frac(t, who), 0.0005); fl.scale = (1, 1, TUB_H * fr_); fl.keyframe_insert("scale", frame=f)
    # labels
    day_hook = t < t2 - 0.05 or t >= T_LOOP
    vis(L_YOU, day_hook, f); vis(L_BIRD, day_hook, f)
    vis(L_SAME, t4 - 0.05 <= t < t5 - 0.05, f); vis(L_TY, t4 + 0.20 <= t < t5 - 0.05, f); vis(L_TB, t4 + 0.20 <= t < t5 - 0.05, f)
    vis(L_HEAT, t5 + 0.30 <= t < t6 - 0.05, f)
    vis(L_BN, t7 + 0.40 <= t < T_LOOP, f); vis(L_YN, t7 + 0.40 <= t < T_LOOP, f)
    # lights
    setB = t4 - 0.05 <= t < t5 - 0.05
    key.data.energy = 0 if (nt_ or setB) else 200; key.data.keyframe_insert("energy", frame=f)
    fill.data.energy = 0 if (nt_ or setB) else 80; fill.data.keyframe_insert("energy", frame=f)
    moon.data.energy = 120 if nt_ else 0; moon.data.keyframe_insert("energy", frame=f)
    keyB.data.energy = 150 if setB else 0; keyB.data.keyframe_insert("energy", frame=f)
    WBG.inputs[1].default_value = 0.12 if nt_ else 0.5; WBG.inputs[1].keyframe_insert("default_value", frame=f)
    WBG.inputs[0].default_value = (0.05, 0.08, 0.20, 1) if nt_ else (0.20, 0.22, 0.26, 1); WBG.inputs[0].keyframe_insert("default_value", frame=f)

# ---------- camera ----------
cam = bpy.data.objects.new("cam", bpy.data.cameras.new("cam")); S.collection.objects.link(cam); S.camera = cam
cam.data.sensor_fit = "VERTICAL"; cam.data.sensor_height = 24; cam.data.clip_end = 100; cam.data.clip_start = 0.01
tgt = empty("tgt"); c = cam.constraints.new("TRACK_TO"); c.target = tgt
c.track_axis = "TRACK_NEGATIVE_Z"; c.up_axis = "UP_Y"
def fixed(pa, ta, pb=None, tb=None):
    pb = pb or pa; tb = tb or ta
    return (V(pa), V(ta), V(pb), V(tb))
HOOK = fixed((0.0, -1.66, 1.44), (0.0, 0, 1.42), (0.0, -1.58, 1.44), (0.0, 0, 1.42))
SEG = [
    (0.0, t2 - 0.05, HOOK, 35, 35),
    (t2 - 0.05, t3 - 0.05, fixed((0.16, -0.86, 1.46), (0.12, -0.08, 1.41), (0.15, -0.80, 1.46), (0.12, -0.08, 1.41)), 30, 30),
    (t3 - 0.05, t4 - 0.05, fixed((-0.21, -1.00, 1.44), (-0.20, 0, 1.42), (-0.21, -0.90, 1.44), (-0.20, 0, 1.42)), 35, 35),
    (t4 - 0.05, t5 - 0.05, fixed((BX, -1.75, 1.10), (BX, 0, 1.08), (BX, -1.66, 1.10), (BX, 0, 1.08)), 35, 35),
    (t5 - 0.05, t6 - 0.05, fixed((0.08, -0.84, 1.46), (0.07, -0.08, 1.41), (0.08, -0.78, 1.46), (0.07, -0.08, 1.41)), 30, 30),
    (t6 - 0.05, T_LOOP, fixed((0.0, -1.60, 1.44), (0.0, 0, 1.42), (0.0, -1.70, 1.44), (0.0, 0, 1.42)), 35, 35),
    (T_LOOP, DUR + 0.01, HOOK, 35, 35),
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
json.dump({"t_loop": T_LOOP, "t_card": tc, "cuts": [s[0] for s in SEG[1:]], "fill0": T_FILL0, "fill1": T_FILL1,
           "sparks": t5, "night": t6 - 0.05, "slow_bird": t6 + 0.30},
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
