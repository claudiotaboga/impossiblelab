"""The Impossible Lab #36 - you do not lose most heat through your head (W-lane myth-buster, winner family).
Usage: python3 scene.py [start end [step]] | [f1,f2,...] | [f]  [--force]   (no args = all frames)
"""
import bpy, addon_utils, math, random, sys, os, json, time
from mathutils import Vector
from config import FPS, FRAMES as N, DUR

random.seed(36)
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



# ================= episode 36: you don't lose most of your heat through your head (W-lane myth-buster) =================
# Hook (t = 0): snowy dusk, YOU (a simple mannequin) in a winter coat and jeans, bare head, waist-up; YOUR hand (bottom
# right, E22) holds a beanie. L2: the hand tosses the beanie away; snow falls; faint heat wisps rise off the bare head.
# L3: full body in shorts, all bare skin glows the same amber; a 10-block HEAT meter beside you, the top block = HEAD.
# L4: a red overlay claims 4.5 blocks for the head ("ARMY: 40-45 %"), then a red X. L5: waist-up, a puffy arctic suit
# covers everything but the head -> every wisp now leaves the head. L6: T-shirt and shorts, wisps leave arms, legs, head.
# L7: coat, trousers, gloves and the beanie pop on; wisps stop. After the card: hook state again (loop).
M_SNOW = noise_mat("snow", (0.80, 0.84, 0.90), (0.95, 0.97, 1.0), 6.0, 0.7)
M_TREE = mat("tree", (0.03, 0.10, 0.07), 0.8)
M_TRUNK = mat("trunk", (0.12, 0.07, 0.04), 0.9)
M_WHITE = mat("lblw", (1, 1, 1), 0.4, 0, (1, 1, 1), 3.0)
M_AMB = mat("lbla", (1.0, 0.55, 0.08), 0.4, 0, (1.0, 0.5, 0.06), 3.0)
M_RED = mat("redl", (0.9, 0.04, 0.02), 0.4, 0, (1.0, 0.06, 0.03), 3.0)
M_BLUEL = mat("bluel", (0.4, 0.8, 1.0), 0.4, 0, (0.4, 0.8, 1.0), 3.0)
M_FLAKE = mat("flake", (1, 1, 1), 0.5, 0, (0.9, 0.95, 1.0), 1.2)
def heat_skin(name, base):
    m = mat(name, base, 0.55, 0, (1.0, 0.16, 0.0), 0.0)
    return m, bsdf(m).inputs["Emission Strength"]
M_HEAD, EH = heat_skin("head", (0.55, 0.40, 0.30))
M_BODY, EB = heat_skin("bodyskin", (0.55, 0.40, 0.30))
M_ARM, EA = heat_skin("armskin", (0.55, 0.40, 0.30))
M_LEG, EL = heat_skin("legskin", (0.55, 0.40, 0.30))
M_EYE = mat("eye", (0.02, 0.02, 0.02), 0.3)
M_COAT = mat("coat", (0.05, 0.16, 0.42), 0.6)
M_JEANS = mat("jeans", (0.06, 0.08, 0.14), 0.8)
M_BOOT = mat("boot", (0.10, 0.06, 0.04), 0.7)
M_GLOVE = mat("glove", (0.10, 0.10, 0.11), 0.7)
M_ARCTIC = mat("arctic", (0.20, 0.26, 0.10), 0.85)
M_TEE = mat("tee", (0.85, 0.85, 0.82), 0.8)
M_SHORTS = mat("shorts", (0.50, 0.08, 0.06), 0.8)
M_BEAN = mat("beanie", (0.75, 0.10, 0.06), 0.9)
M_BEANW = mat("beaniew", (0.92, 0.90, 0.86), 0.9)
M_BLK = mat("blk", (0.35, 0.15, 0.03), 0.5, 0, (1.0, 0.40, 0.06), 0.8)
M_REDT = bpy.data.materials.new("redt"); M_REDT.use_nodes = True
_nt = M_REDT.node_tree
for n in list(_nt.nodes):
    if n.type != "OUTPUT_MATERIAL": _nt.nodes.remove(n)
_o = next(n for n in _nt.nodes if n.type == "OUTPUT_MATERIAL")
_em = _nt.nodes.new("ShaderNodeEmission"); _em.inputs[0].default_value = (1.0, 0.05, 0.03, 1); _em.inputs[1].default_value = 3.0
_tr = _nt.nodes.new("ShaderNodeBsdfTransparent"); _mx = _nt.nodes.new("ShaderNodeMixShader"); _mx.inputs[0].default_value = 0.55
_nt.links.new(_tr.outputs[0], _mx.inputs[1]); _nt.links.new(_em.outputs[0], _mx.inputs[2]); _nt.links.new(_mx.outputs[0], _o.inputs[0])
M_WISP = bpy.data.materials.new("wisp"); M_WISP.use_nodes = True
_nt = M_WISP.node_tree
for n in list(_nt.nodes):
    if n.type != "OUTPUT_MATERIAL": _nt.nodes.remove(n)
_o = next(n for n in _nt.nodes if n.type == "OUTPUT_MATERIAL")
_em = _nt.nodes.new("ShaderNodeEmission"); _em.inputs[0].default_value = (1.0, 0.22, 0.0, 1); _em.inputs[1].default_value = 6.0
_tr = _nt.nodes.new("ShaderNodeBsdfTransparent"); _mx = _nt.nodes.new("ShaderNodeMixShader"); _mx.inputs[0].default_value = 0.6
_nt.links.new(_tr.outputs[0], _mx.inputs[1]); _nt.links.new(_em.outputs[0], _mx.inputs[2]); _nt.links.new(_mx.outputs[0], _o.inputs[0])

world = bpy.data.worlds.new("w"); S.world = world; world.use_nodes = True
WBG = world.node_tree.nodes["Background"]; WBG.inputs[0].default_value = (0.10, 0.14, 0.24, 1); WBG.inputs[1].default_value = 0.9
S.view_settings.exposure = -0.2

# ---------- timing ----------
t2, t3, t4, t5, t6, t7 = (L[i]["start"] for i in range(2, 8))
tc = CARD_START
T_LOOP = tc + 0.25
def clamp01(x): return max(0.0, min(1.0, x))
def mode(t):
    if t >= T_LOOP: return "hook"
    if t < t3 - 0.05: return "hook"
    if t < t5 - 0.05: return "skin"
    if t < t6 - 0.05: return "arctic"
    if t < t7 - 0.05: return "summer"
    return "cover"

# ---------- ground + trees ----------
bpy.ops.mesh.primitive_plane_add(size=1, location=(0, 0, 0)); g = bpy.context.object; g.scale = (60, 60, 1); link(g, M_SNOW)
for k in range(14):
    x = random.uniform(-7, 7); y = random.uniform(5, 14); h = random.uniform(2.2, 4.0)
    bpy.ops.mesh.primitive_cone_add(vertices=10, radius1=h * 0.32, depth=h, location=(x, y, 0.3 + h / 2)); link(bpy.context.object, M_TREE)
    cyl((x, y, 0.2), 0.08, 0.4, M_TRUNK, "trunk", verts=8)
for k in range(5):  # snow banks
    o = sphere((random.uniform(-4, 4), random.uniform(2, 5), -0.3), 1.0, M_SNOW, "bank", seg=16); o.scale = (random.uniform(1, 2), 0.8, 0.6)

# ---------- you (origin at the feet, facing -y) ----------
HX, HZ = 0.0, 1.66
def capsule(a, b, r, m, name): return cyl_between(a, b, r, m, None, name, True, 16)
SKIN = []
for sx in (-1, 1):
    SKIN.append(capsule((sx * 0.10, 0, 0.12), (sx * 0.10, 0, 0.90), 0.062, M_LEG, "leg"))
    SKIN.append(capsule((sx * 0.235, 0, 1.40), (sx * 0.30, -0.02, 0.88), 0.044, M_ARM, "arm"))
    sphere((sx * 0.31, -0.02, 0.83), 0.050, M_ARM, "hand", seg=14)
    box((sx * 0.10, -0.04, 0.04), (0.11, 0.24, 0.08), M_BOOT, "boot")
o = sphere((0, 0, 1.18), 1.0, M_BODY, "torso", seg=24); o.scale = (0.20, 0.12, 0.29)
o = sphere((0, 0, 0.93), 1.0, M_BODY, "hips", seg=20); o.scale = (0.18, 0.11, 0.12)
capsule((0, 0, 1.44), (0, 0, 1.56), 0.050, M_HEAD, "neck")
HEAD = sphere((HX, 0, HZ), 1.0, M_HEAD, "head", seg=28); HEAD.scale = (0.105, 0.11, 0.125)
for sx in (-1, 1):
    sphere((sx * 0.038, -0.098, HZ + 0.015), 0.012, M_EYE, "eye", seg=10)

def outfit(spec):
    """spec: list of (kind, args) -> created objects"""
    objs = []
    for kind, a in spec:
        if kind == "cap":
            p, q, r, m = a; objs.append(capsule(p, q, r, m, "cloth")); objs += [o for o in bpy.context.selected_objects if o not in objs]
        elif kind == "ell":
            c, s, m = a; o = sphere(c, 1.0, m, "cloth", seg=24); o.scale = s; objs.append(o)
    return objs
def clothes(name, spec):
    E = empty(name)
    before = set(o.name for o in bpy.data.objects)
    for kind, a in spec:
        if kind == "cap":
            p, q, r, m = a; capsule(p, q, r, m, name)
        elif kind == "ell":
            c, s, m = a; o = sphere(c, 1.0, m, name, seg=24); o.scale = s
    for o in [o for o in bpy.data.objects if o.name not in before]:
        if o.parent is None and o is not E:
            o.parent = E
    return E
COAT = clothes("coat", [("ell", ((0, 0, 1.17), (0.235, 0.15, 0.32), M_COAT)), ("ell", ((0, 0, 0.93), (0.205, 0.135, 0.15), M_JEANS)),
                       ("cap", ((-0.235, 0, 1.40), (-0.30, -0.02, 0.92), 0.062, M_COAT)), ("cap", ((0.235, 0, 1.40), (0.30, -0.02, 0.92), 0.062, M_COAT)),
                       ("cap", ((-0.10, 0, 0.14), (-0.10, 0, 0.92), 0.080, M_JEANS)), ("cap", ((0.10, 0, 0.14), (0.10, 0, 0.92), 0.080, M_JEANS)),
                       ("ell", ((-0.31, -0.02, 0.83), (0.06, 0.06, 0.065), M_GLOVE)), ("ell", ((0.31, -0.02, 0.83), (0.06, 0.06, 0.065), M_GLOVE)),
                       ("cap", ((0, 0, 1.45), (0, 0, 1.51), 0.070, M_BEAN))])
ARCT = clothes("arctic", [("ell", ((0, 0, 1.16), (0.29, 0.20, 0.36), M_ARCTIC)), ("ell", ((0, 0, 0.92), (0.24, 0.17, 0.18), M_ARCTIC)),
                         ("cap", ((-0.25, 0, 1.40), (-0.33, -0.02, 0.92), 0.090, M_ARCTIC)), ("cap", ((0.25, 0, 1.40), (0.33, -0.02, 0.92), 0.090, M_ARCTIC)),
                         ("cap", ((-0.11, 0, 0.14), (-0.11, 0, 0.92), 0.105, M_ARCTIC)), ("cap", ((0.11, 0, 0.14), (0.11, 0, 0.92), 0.105, M_ARCTIC)),
                         ("ell", ((-0.34, -0.02, 0.82), (0.075, 0.075, 0.08), M_GLOVE)), ("ell", ((0.34, -0.02, 0.82), (0.075, 0.075, 0.08), M_GLOVE)),
                         ("cap", ((0, 0, 1.44), (0, 0, 1.52), 0.085, M_ARCTIC))])
SHORTS = clothes("shorts", [("ell", ((0, 0, 0.93), (0.195, 0.125, 0.14), M_SHORTS)),
                           ("cap", ((-0.10, 0, 0.66), (-0.10, 0, 0.92), 0.075, M_SHORTS)), ("cap", ((0.10, 0, 0.66), (0.10, 0, 0.92), 0.075, M_SHORTS))])
TEE = clothes("tee", [("ell", ((0, 0, 1.18), (0.215, 0.135, 0.30), M_TEE)),
                     ("cap", ((-0.235, 0, 1.40), (-0.255, -0.005, 1.24), 0.056, M_TEE)), ("cap", ((0.235, 0, 1.40), (0.255, -0.005, 1.24), 0.056, M_TEE))])

# ---------- beanie (in your hand, then on the head at L7) ----------
def beanie(name):
    E = empty(name)
    o = sphere((0, 0, 0.0), 1.0, M_BEAN, name + "_c", E, 24); o.scale = (0.098, 0.102, 0.095)
    bpy.ops.mesh.primitive_torus_add(major_radius=0.092, minor_radius=0.024, location=(0, 0, 0.0)); t_ = bpy.context.object; t_.parent = E; link(t_, M_BEANW)
    sphere((0, 0, 0.105), 0.032, M_BEANW, name + "_p", E, 14)
    return E
BEAN = beanie("bean")
BEAN2 = beanie("bean2"); BEAN2.location = (HX, 0.0, HZ + 0.055); BEAN2.rotation_euler = (math.radians(-6), 0, 0)
B0 = V((0.15, -1.30, 1.33))
HAND = empty("hand")
PALM = B0 + V((0.035, -0.02, -0.075))
pm = sphere(PALM, 1.0, M_SKIN if False else M_ARM, "palm", HAND, 18); pm.scale = (0.048, 0.035, 0.058); pm.rotation_euler = (0, math.radians(-25), 0)
for k, dx in enumerate((-0.035, -0.012, 0.012, 0.034)):
    a = B0 + V((dx, -0.060, -0.065)); b = B0 + V((dx * 1.1, -0.098, -0.010 + 0.004 * k))
    cyl_between(a, b, 0.0115, M_ARM, HAND, "finger", True, 10)
cyl_between(B0 + V((0.06, 0.00, -0.08)), B0 + V((0.05, 0.06, -0.01)), 0.013, M_ARM, HAND, "thumb", True, 10)
cyl_between(PALM + V((0.02, -0.01, -0.03)), PALM + V((0.30, -0.55, -0.45)), 0.042, M_ARM, HAND, "forearm", True, 16)
cyl_between(PALM + V((0.10, -0.15, -0.16)), PALM + V((0.30, -0.55, -0.45)), 0.058, M_COAT, HAND, "cuff", True, 16)
T_TOSS = t2 + 0.15
def bean_pos(t):
    if t >= T_LOOP or t < T_TOSS: return B0 + hand_off(t), V((0, 0, 0))
    s = t - T_TOSS
    return B0 + V((1.6 * s, 0.6 * s, 1.5 * s - 4.0 * s * s)), V((s * 6, s * 3, s * 8))
def hand_off(t):
    if t >= T_LOOP:
        u = smooth((t - (T_LOOP + 0.55)) / 0.5); return V((0.10, -0.25, -0.35)) * (1 - u)
    if t < T_TOSS: return V((0, 0, 0))
    s = t - T_TOSS
    return V((0.25 * clamp01(s / 0.2), 0, 0.05 * clamp01(s / 0.2))) + V((0.15, -0.3, -0.45)) * clamp01((s - 0.2) / 0.4)

# ---------- heat meter (10 blocks = all your heat loss) ----------
MX = 0.50
BLOCKS = []
for k in range(10):
    o = box((MX, 0.0, 0.58 + k * 0.095), (0.20, 0.14, 0.085), M_AMB if k == 9 else M_BLK, "block"); BLOCKS.append(o)
MET = empty("meter"); [setattr(o, "parent", MET) for o in BLOCKS]
REDO = box((0, 0, 0), (0.23, 0.01, 1.0), M_REDT, "redover"); noshadow(REDO)
XA = box((0, 0, 0), (0.012, 0.01, 0.62), M_RED, "xa"); XA.rotation_euler = (0, math.radians(32), 0)
XB_ = box((0, 0, 0), (0.012, 0.01, 0.62), M_RED, "xb"); XB_.rotation_euler = (0, math.radians(-32), 0)
RED_TOP = 0.58 + 9 * 0.095 + 0.0425; RED_H = 4.5 * 0.095

# ---------- heat wisps ----------
WISPS = [noshadow(sphere((0, 0, 0), 0.020, M_WISP, "wisp", seg=8)) for _ in range(24)]
HEAD_SRC = [V((HX + 0.07 * math.cos(a), -0.04 * abs(math.sin(a)) - 0.02, HZ + 0.10 + 0.03 * math.sin(a))) for a in [i * 2.39 for i in range(24)]]
LIMB_SRC = [V((s * 0.29, -0.06, 1.05)) for s in (-1, 1)] + [V((s * 0.31, -0.06, 0.88)) for s in (-1, 1)] + \
           [V((s * 0.10, -0.08, 0.50)) for s in (-1, 1)] + [V((s * 0.10, -0.08, 0.28)) for s in (-1, 1)] + [V((HX, -0.03, HZ + 0.12))]

# ---------- snow ----------
FLAKES = []
for k in range(70):
    o = noshadow(sphere((0, 0, 0), random.uniform(0.006, 0.012), M_FLAKE, "flake", seg=6))
    FLAKES.append((o, random.uniform(-1.4, 1.4), random.uniform(-1.8, 1.2), random.uniform(0, 2.8), random.uniform(0.35, 0.6), random.uniform(0, 6.28)))

# ---------- labels ----------
L_HEAD = label("HEAD ≈ 1/10 OF YOUR SKIN", (0, 0, 0), 0.068, M_WHITE)
L_MET = label("HEAT LOSS", (MX, -0.10, 1.64), 0.066, M_AMB)
L_HB = label("HEAD", (MX + 0.0, -0.09, 1.437), 0.050, M_WHITE)
L_ARMY = label("ARMY: 40–45 %?", (MX - 0.02, -0.14, 1.26), 0.060, M_RED)
L_SUIT = label("ARCTIC SUIT", (0.0, -0.35, 1.37), 0.050, M_AMB)
L_BARE = label("HEAD BARE", (0.30, -0.15, HZ + 0.03), 0.050, M_RED)
L_LEAK = label("BARE SKIN LEAKS", (0.0, -0.20, 1.90), 0.060, M_AMB)
L_COV = label("COVERED", (0.42, -0.20, 1.50), 0.070, M_BLUEL)
TRACKED = ((L_HEAD, 24), (L_MET, 9), (L_HB, 4), (L_ARMY, 14), (L_SUIT, 11), (L_BARE, 9), (L_LEAK, 15), (L_COV, 7))

# ---------- lights ----------
key = bpy.data.objects.new("key", bpy.data.lights.new("key", "AREA")); key.data.energy = 260; key.data.size = 2.0
key.data.color = (1.0, 0.93, 0.85); key.location = (1.4, -2.4, 3.0); key.rotation_euler = (math.radians(40), 0, math.radians(30)); S.collection.objects.link(key)
fill = bpy.data.objects.new("fill", bpy.data.lights.new("fill", "AREA")); fill.data.energy = 140; fill.data.size = 3.0
fill.data.color = (0.70, 0.80, 1.0); fill.location = (-2.0, -2.0, 2.2); fill.rotation_euler = (math.radians(55), 0, math.radians(-45)); S.collection.objects.link(fill)
rim = bpy.data.objects.new("rim", bpy.data.lights.new("rim", "AREA")); rim.data.energy = 120; rim.data.size = 1.5
rim.data.color = (0.75, 0.85, 1.0); rim.location = (0.0, 1.6, 2.4); rim.rotation_euler = (math.radians(-40), 0, 0); S.collection.objects.link(rim)

HEATV = {}
def _heat(scene, *a):
    v = HEATV.get(scene.frame_current)
    if v:
        EH.default_value, EB.default_value = v[0], v[1]; EA.default_value = EL.default_value = v[2]
bpy.app.handlers.frame_change_pre.append(_heat)
for f in range(0, N + 1):
    t = f / FPS; md = mode(t)
    vis(COAT, md in ("hook", "cover") and not (md == "cover" and t < t7 + 0.25), f)
    vis(ARCT, md == "arctic" and t >= t5 + 0.1, f) if False else vis(ARCT, md == "arctic", f)
    vis(SHORTS, md in ("skin", "summer"), f)
    vis(TEE, md == "summer", f)
    vis(BEAN2, md == "cover" and t >= t7 + 0.45, f, base=(1, 1, 1))
    # skin glow
    eh = {"hook": 0.6, "skin": 1.4, "arctic": 2.4, "summer": 1.4, "cover": 0.0}[md]
    if md == "cover" and t < t7 + 0.45: eh = 1.6
    eb = 1.6 if md == "skin" else 0.0
    el = 1.6 if md in ("skin", "summer") or (md == "cover" and t < t7 + 0.25) else 0.0
    HEATV[f] = (eh, eb, el)
    # hand + beanie
    p, r = bean_pos(t); BEAN.location = p; BEAN.rotation_euler = r
    BEAN.keyframe_insert("location", frame=f); BEAN.keyframe_insert("rotation_euler", frame=f)
    vis(BEAN, md == "hook" and (t >= T_LOOP or t < T_TOSS + 0.9), f)
    HAND.location = hand_off(t); HAND.keyframe_insert("location", frame=f)
    vis(HAND, md == "hook" and (t >= T_LOOP or t < T_TOSS + 0.7), f)
    # meter
    vis(MET, md == "skin", f)
    ra = smooth((t - (t4 + 0.15)) / 0.35) if md == "skin" else 0
    REDO.location = (MX, -0.07, RED_TOP - RED_H * ra / 2); vis(REDO, md == "skin" and t >= t4 + 0.1, f, base=(1, 1, max(RED_H * ra, 0.001)))
    REDO.keyframe_insert("location", frame=f)
    xc = RED_TOP - RED_H / 2
    for o in (XA, XB_):
        o.location = (MX, -0.085, xc); o.keyframe_insert("location", frame=f); vis(o, md == "skin" and t >= t4 + 1.0, f)
    # wisps
    if md in ("hook",) and t < t3: nw, src = 9, "head"
    elif md == "hook": nw, src = 9, "head"
    elif md == "arctic": nw, src = 24, "head"
    elif md == "summer": nw, src = 24, "limb"
    else: nw, src = 0, None
    for i, w in enumerate(WISPS):
        if i < nw:
            ph = (t * 0.8 + i / nw * 1.0 + 0.13 * i) % 1.0
            s0 = HEAD_SRC[i] if src == "head" else LIMB_SRC[i % len(LIMB_SRC)] + V((0.02 * math.sin(i), 0, 0))
            w.location = s0 + V((0.04 * math.sin(6 * ph + i), 0, 0.45 * ph))
            k = (1 - ph) * min(1, ph * 6) * (1.3 if src == "head" and nw > 10 else 1.0)
            vis(w, True, f, base=(k, k, k * 1.4))
        else:
            w.location = (0, 0, -1); vis(w, False, f)
        w.keyframe_insert("location", frame=f)
    # snow
    for (o, x, y, z0, sp, ph) in FLAKES:
        z = (z0 - sp * t) % 2.8
        o.location = (x + 0.05 * math.sin(t * 1.3 + ph), y, z); o.keyframe_insert("location", frame=f)
    # labels
    L_HEAD.location = (-0.05, -0.30, HZ + 0.27); vis(L_HEAD, False, f)
    vis(L_MET, md == "skin", f); vis(L_HB, md == "skin", f)
    vis(L_ARMY, md == "skin" and t >= t4 + 0.25, f)
    vis(L_SUIT, md == "arctic" and t >= t5 + 0.3, f); vis(L_BARE, md == "arctic" and t >= t5 + 0.8, f)
    vis(L_LEAK, md == "summer" and t >= t6 + 0.2, f); vis(L_COV, md == "cover" and t >= t7 + 0.5, f)
    for o, _ in TRACKED: o.keyframe_insert("location", frame=f)

# ---------- camera ----------
cam = bpy.data.objects.new("cam", bpy.data.cameras.new("cam")); S.collection.objects.link(cam); S.camera = cam
cam.data.sensor_fit = "VERTICAL"; cam.data.sensor_height = 24; cam.data.clip_end = 100; cam.data.clip_start = 0.01
tgt = empty("tgt"); c = cam.constraints.new("TRACK_TO"); c.target = tgt
c.track_axis = "TRACK_NEGATIVE_Z"; c.up_axis = "UP_Y"
def fixed(pa, ta, pb=None, tb=None):
    pb = pb or pa; tb = tb or ta
    return (V(pa), V(ta), V(pb), V(tb))
HOOK = fixed((0.05, -2.80, 1.70), (0.0, 0.0, 1.50), (0.05, -2.74, 1.70), (0.0, 0.0, 1.50))
FULL = ((0.22, -3.80, 1.25), (0.22, 0.0, 1.25))
SEG = [
    (0.0, t3 - 0.05, HOOK, 35, 35),
    (t3 - 0.05, t5 - 0.05, fixed(FULL[0], FULL[1], (0.22, -3.65, 1.25), FULL[1]), 35, 35),
    (t5 - 0.05, t6 - 0.05, fixed((0.0, -2.95, 1.70), (0.0, 0.0, 1.50), (0.0, -2.75, 1.70), (0.0, 0.0, 1.50)), 35, 35),
    (t6 - 0.05, t7 - 0.05, fixed((0.0, -3.80, 1.25), (0.0, 0.0, 1.25), (0.0, -3.70, 1.25), (0.0, 0.0, 1.25)), 35, 35),
    (t7 - 0.05, T_LOOP, fixed((0.0, -3.70, 1.25), (0.0, 0.0, 1.25), (0.0, -3.40, 1.28), (0.0, 0.0, 1.27)), 35, 35),
    (T_LOOP, DUR + 0.01, fixed((0.05, -2.74, 1.70), (0.0, 0.0, 1.50), (0.05, -2.80, 1.70), (0.0, 0.0, 1.50)), 35, 35),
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
json.dump({"t_loop": T_LOOP, "t_card": tc, "cuts": [s[0] for s in SEG[1:]], "toss": T_TOSS}, open("/home/claude/reel/beats.json", "w"), indent=1)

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
