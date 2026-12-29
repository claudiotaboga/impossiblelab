"""The Impossible Lab #55 - a teaspoon of neutron star vs a mountain: a tie; it drops through the table; 1 m away it pulls 17x Earth.
Sets: table with eggs A (raw, left) and B (boiled, right); CUT set (x = 10): raw egg cut in half, flecks keep turning;
rise: the boiled egg spun fast stands on its end. Last ~0.4 s returns to the hook.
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
fill2.data.energy = 300; fill2.data.size = 4; fill2.location = (10, -5, 5); fill2.rotation_euler = (math.radians(65), 0, 0)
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
# ======================= TIL-55: a teaspoon of neutron star =======================
# UIUC Physics Van (Q&A 16748): average neutron-star density ~5e17 kg/m^3 -> 5 mL ~ 2.5e12 kg (2.5 billion t).
# NASA Imagine/GSFC: one sugar cube of neutron-star material ~1e12 kg, "about as much as a mountain".
# Pull at 1 m: G*m/r^2 = 6.674e-11 * 2.5e12 = 167 m/s^2 ~ 17 g (our estimate).
import bmesh
def ease(x): x = max(0.0, min(1.0, x)); return 1 - (1 - x) ** 3
t2, t3, t4, t5, t6 = (L[i]["start"] for i in range(2, 7))
tc = CARD_START
T_TIE = t4 + 0.25; T_DROP = t5 + 0.45; T_LOOP = tc + 0.95
TILT0 = math.radians(14)          # hook: mountain end down (what you'd expect)

M_WOOD = noise_mat("wood", (0.42, 0.25, 0.12), (0.62, 0.40, 0.20), 6, 0.6)
M_BEAM = mat("beam", (0.86, 0.86, 0.88), 0.25, 0.9)
M_DARK = mat("dark", (0.08, 0.08, 0.09), 0.6)
M_STEEL = mat("steel", (0.9, 0.9, 0.92), 0.18, 1.0)
M_STAR = mat("star", (0.02, 0.08, 0.5), 0.3, 0.0, (0.0, 0.18, 1.0), 1.6)
M_ROCK = noise_mat("rock", (0.30, 0.28, 0.27), (0.52, 0.48, 0.44), 9, 0.95)
M_SNOW = mat("snow", (0.95, 0.96, 1.0), 0.5)
M_FLOOR = tiles("floor", (0.80, 0.78, 0.74), (0.45, 0.43, 0.40), 3)
M_WALL = mat("wall", (0.78, 0.84, 0.88), 0.8)
M_ATOM = liquid("atomshell", (0.75, 0.87, 1.0), (0.3, 0.6, 1.0), 0.02)
M_NUC = mat("nuc", (1.0, 0.3, 0.1), 0.4, 0, (1.0, 0.16, 0.0), 1.0)
M_NEU = mat("neu", (0.55, 0.62, 0.75), 0.35, 0, (0.3, 0.55, 1.0), 0.5)
M_SKIN = mat("mann", (0.86, 0.80, 0.72), 0.55)
M_SHIRT = mat("shirt", (0.95, 0.55, 0.10), 0.6)
M_RED = mat("arrowred", (0.9, 0.05, 0.02), 0.4, 0, (1.0, 0.04, 0.0), 1.0)
M_YEL = mat("arrowyel", (1.0, 0.75, 0.1), 0.4, 0, (1.0, 0.6, 0.0), 0.8)
M_WHITE = mat("white", (1, 1, 1), 0.5, 0, (1, 1, 1), 1.0)

# ---------- set A: kitchen table + seesaw (origin) ----------
box((0, 0.6, -0.9 - 0.02), (8, 8, 0.04), M_FLOOR, "floor")
box((0, 2.2, 1.0), (8, 0.1, 6), M_WALL, "wall")
TOP_Z = 0.0
box((0.75, 0, -0.03), (1.9, 1.4, 0.06), M_WOOD, "topR")          # right part of the table top
box((-1.25, 0, -0.03), (0.7, 1.4, 0.06), M_WOOD, "topL")         # far-left strip
box((-0.55, 0.465, -0.03), (0.7, 0.47, 0.06), M_WOOD, "topB")      # behind the trapdoor
box((-0.55, -0.465, -0.03), (0.7, 0.47, 0.06), M_WOOD, "topF")    # in front of the trapdoor
# trapdoor halves under the spoon (hinged at their outer edges)
HL = empty("hingeL", (-0.90, 0.0, -0.03)); HR = empty("hingeR", (-0.20, 0.0, -0.03))
box((0.175, 0, 0), (0.35, 0.46, 0.06), M_WOOD, "doorL", HL); box((-0.175, 0, 0), (0.35, 0.46, 0.06), M_WOOD, "doorR", HR)
for x in (-1.45, 1.55):
    for y in (-0.6, 0.6): box((x, y, -0.48), (0.08, 0.08, 0.84), M_WOOD, "leg")
# fulcrum
bpy.ops.mesh.primitive_cone_add(vertices=4, radius1=0.16, radius2=0.02, depth=0.40, location=(0, 0, 0.20))
fulc = bpy.context.object; fulc.rotation_euler = (0, 0, math.radians(45)); link(fulc, M_STEEL)
PIV = empty("piv", (0, 0, 0.42))
box((0, 0, 0), (1.36, 0.16, 0.035), M_BEAM, "beam", PIV)
# spoon on the left end
SP = empty("spoon", (-0.55, 0, 0.02), PIV); SP.scale = (1.7, 1.7, 1.7)
sphere((0, 0, 0.0), 0.10, M_STEEL, "bowl", SP).scale = (1.0, 0.72, 0.32)
cyl_between((0.07, 0, 0.02), (0.36, 0, 0.06), 0.014, M_STEEL, SP, "handle")
STAR = sphere((0, 0, 0.022), 0.082, M_STAR, "blob", SP); STAR.scale = (1.0, 0.72, 0.30)
glow = bpy.data.objects.new("glow", bpy.data.lights.new("glow", "POINT")); glow.data.energy = 25
glow.data.color = (0.45, 0.65, 1.0); glow.data.shadow_soft_size = 0.05; glow.parent = SP; glow.location = (0, 0, 0.10)
S.collection.objects.link(glow)
# mountain on the right end
MT = empty("mount", (0.50, 0, 0.018), PIV); MT.scale = (1.25, 1.25, 1.25)
bpy.ops.mesh.primitive_cone_add(vertices=7, radius1=0.20, radius2=0.0, depth=0.36, location=(0, 0, 0.18))
m1 = bpy.context.object; m1.rotation_euler = (0, 0, 0.3); link(m1, M_ROCK, MT)
bpy.ops.mesh.primitive_cone_add(vertices=7, radius1=0.135, radius2=0.0, depth=0.24, location=(0.13, 0.03, 0.12))
m2 = bpy.context.object; link(m2, M_ROCK, MT)
bpy.ops.mesh.primitive_cone_add(vertices=7, radius1=0.075, radius2=0.0, depth=0.135, location=(0, 0, 0.293))
m3 = bpy.context.object; m3.rotation_euler = (0, 0, 0.3); link(m3, M_SNOW, MT)
# splinters for the trapdoor break
SPL = []
for k in range(10):
    o = box((0, 0, 0), (random.uniform(0.02, 0.05), random.uniform(0.006, 0.012), 0.008), M_WOOD, "spl")
    SPL.append((o, V((random.uniform(-0.6, 0.6), random.uniform(-0.6, 0.3), random.uniform(0.6, 1.4))), random.uniform(5, 15)))

# ---------- set B (x = 10): atoms crushed into neutrons ----------
BX = 10
box((BX, 1.2, 0.5), (6, 0.1, 5), M_DARK, "backB")
ATOMS = []
grid = [(-0.36, 0.36), (0, 0.36), (0.36, 0.36), (-0.36, 0), (0, 0), (0.36, 0), (-0.36, -0.36), (0, -0.36), (0.36, -0.36)]
pack = [(0, 0), (0.06, 0), (-0.06, 0), (0.03, 0.052), (-0.03, 0.052), (0.03, -0.052), (-0.03, -0.052), (0.09, 0.052), (-0.09, -0.052)]
for (gx, gz), (px, pz) in zip(grid, pack):
    sh = sphere((0, 0, 0), 0.16, M_ATOM, "shell", seg=20)
    nu = sphere((0, 0, 0), 0.04, M_NUC, "nuc", seg=14)
    ne = sphere((0, 0, 0), 0.032, M_NEU, "neu", seg=14)
    ATOMS.append((sh, nu, ne, V((BX + gx, 0, 0.55 + gz)), V((BX + px, 0, 0.55 + pz))))

# ---------- set C (x = 20): you, 1 m from the spoon ----------
CX = 20
box((CX, 0.6, -0.02), (6, 6, 0.04), M_FLOOR, "floorC"); box((CX, 2.0, 3.0), (6, 0.1, 6), M_WALL, "wallC")
SPC = empty("spoonC", (CX - 0.5, 0, 0.02)); SPC.scale = (1.7, 1.7, 1.7)
sphere((0, 0, 0), 0.10, M_STEEL, "bowlC", SPC).scale = (1.0, 0.72, 0.32)
cyl_between((0.07, 0, 0.02), (0.36, 0, 0.06), 0.014, M_STEEL, SPC, "handleC")
sphere((0, 0, 0.022), 0.082, M_STAR, "blobC", SPC).scale = (1.0, 0.72, 0.30)
glc = bpy.data.objects.new("glowC", bpy.data.lights.new("glowC", "POINT")); glc.data.energy = 30
glc.data.color = (0.45, 0.65, 1.0); glc.location = (CX - 0.5, 0, 0.15); S.collection.objects.link(glc)
bpy.ops.mesh.primitive_cylinder_add(vertices=32, radius=0.28, depth=0.01, location=(CX - 0.5, 0, 0.003))
link(bpy.context.object, M_DARK)    # dent in the floor
MAN = empty("man", (CX + 0.5, 0, 0))   # feet at x = CX + 0.5 -> 1 m from the spoon
HIP = empty("hip", (0, 0, 0.92), MAN)
cyl_between((0, -0.09, -0.92), (0, -0.09, 0), 0.06, M_SKIN, HIP, "legL")
cyl_between((0, 0.09, -0.92), (0, 0.09, 0), 0.06, M_SKIN, HIP, "legR")
cyl_between((0, 0, 0.0), (0, 0, 0.52), 0.15, M_SHIRT, HIP, "torso")
sphere((0, 0, 0.72), 0.12, M_SKIN, "head", HIP)
cyl_between((0, -0.19, 0.48), (-0.30, -0.24, 0.62), 0.045, M_SKIN, HIP, "armL")
cyl_between((0, 0.19, 0.48), (-0.30, 0.24, 0.62), 0.045, M_SKIN, HIP, "armR")
def arrow(name, a, b, r, m):
    a, b = V(a), V(b); d = (b - a); u = d.normalized(); g = empty(name)
    cyl_between(a, b - u * 0.10, r, m, g, name + "s", caps=False)
    bpy.ops.mesh.primitive_cone_add(vertices=16, radius1=r * 2.6, radius2=0, depth=0.12, location=b - u * 0.06)
    cn = bpy.context.object; cn.rotation_mode = "QUATERNION"; cn.rotation_quaternion = u.to_track_quat("Z", "Y"); link(cn, m, g)
    return g
A_PULL = arrow("pull", (CX + 0.35, -0.25, 1.10), (CX - 0.30, -0.25, 1.10), 0.025, M_RED)   # toward the spoon
A_EAR = arrow("earth", (CX + 0.62, -0.25, 1.30), (CX + 0.62, -0.25, 1.20), 0.012, M_YEL)  # Earth's pull, 1/17 as long (~0.04 m shaft)
cyl_between((CX - 0.5, -0.35, 0.02), (CX + 0.5, -0.35, 0.02), 0.008, M_WHITE, None, "dim")
for x in (CX - 0.5, CX + 0.5): cyl_between((x, -0.35, 0.0), (x, -0.35, 0.08), 0.008, M_WHITE, None, "dimt")
text("1 m", (CX, -0.36, 0.10), TR, 0.12, M_WHITE)

f3 = bpy.data.objects.new("fill3", bpy.data.lights.new("fill3", "AREA"))
f3.data.energy = 500; f3.data.size = 5; f3.location = (CX + 1, -5, 4); f3.rotation_euler = (math.radians(60), 0, 0)
S.collection.objects.link(f3)
# ---------- animation ----------
def mode_of(t):
    if t >= T_LOOP or t < t2: return "hook"
    if t < t3: return "fill"
    if t < t4: return "atoms"
    if t < t5: return "tie"
    if t < t6: return "drop"
    if t < tc + 0.0: return "you"
    return "you"
def tilt_at(t):
    if t >= T_LOOP: return TILT0
    if t < T_TIE: return TILT0 + math.radians(1.2) * math.sin(t * 7) * (1 - ease((t - 0.0) / 0.8)) * 0
    k = (t - T_TIE) / 0.5
    return TILT0 * (1 - ease(k)) + math.radians(2.0) * math.sin(max(0, t - T_TIE) * 11) * math.exp(-max(0, t - T_TIE) * 3) * (k > 0)
for f in range(0, N + 1):
    t = f / FPS
    PIV.rotation_euler = (0, tilt_at(t), 0); PIV.keyframe_insert("rotation_euler", frame=f)
    pulse = 1 + 0.06 * math.sin(t * 9)
    STAR.scale = (1.0 * pulse, 0.72 * pulse, 0.30 * pulse); STAR.keyframe_insert("scale", frame=f)
    # spoon drop through the table (set A); spoon world pos fixed via parenting until T_DROP
    if T_DROP <= t < T_LOOP:
        u = t - T_DROP; SP.parent = None if False else SP.parent
        SP.location = (-0.55, 0, 0.02 - 1.3 * u * u)   # in beam space: falls quickly
        SP.keyframe_insert("location", frame=f)
        a = ease((u - 0.52) / 0.22) * math.radians(80)
        HL.rotation_euler = (0, a, 0); HR.rotation_euler = (0, -a, 0)
    else:
        SP.location = (-0.55, 0, 0.02); SP.keyframe_insert("location", frame=f)
        HL.rotation_euler = (0, 0, 0); HR.rotation_euler = (0, 0, 0)
    HL.keyframe_insert("rotation_euler", frame=f); HR.keyframe_insert("rotation_euler", frame=f)
    for o, v, sp in SPL:
        if T_DROP + 0.55 <= t < T_LOOP:
            u = t - T_DROP - 0.55; o.location = (-0.55 + v.x * u, v.y * u, -0.02 + v.z * u - 4.9 * u * u)
            o.rotation_euler = (sp * u, sp * 0.7 * u, 0); o.scale = (1, 1, 1)
        else: o.location = (-0.55, 0, -0.05); o.scale = (0.0001,) * 3
        o.keyframe_insert("location", frame=f); o.keyframe_insert("rotation_euler", frame=f); o.keyframe_insert("scale", frame=f)
    # atoms
    k = ease((t - (t3 + 0.6)) / 0.9)
    for sh, nu, ne, a, b in ATOMS:
        p = a.lerp(b, k)
        sh.location = p; nu.location = p; ne.location = p
        sh.scale = (max(1 - k, 0.0001),) * 3
        r = 1 + 0.9 * k
        nu.scale = (r if k < 0.5 else 0.0001,) * 3; ne.scale = (r if k >= 0.5 else 0.0001,) * 3
        for o in (sh, nu, ne): o.keyframe_insert("location", frame=f); o.keyframe_insert("scale", frame=f)
    # you: lean toward the spoon, arrows grow
    kk = ease((t - (t6 + 0.4)) / 1.2) if t6 <= t < T_LOOP else 0.0
    MAN.rotation_euler = (0, -math.radians(13) * kk, 0); MAN.keyframe_insert("rotation_euler", frame=f)
    vis(A_PULL, kk > 0.02, f, (1, 1, 1)); vis(A_EAR, kk > 0.02, f, (1, 1, 1))
# the spoon's world drop: spoon is a child of the beam; at T_DROP the beam is level, so beam-space z ~ world z

# ---------- camera ----------
cam = bpy.data.objects.new("cam", bpy.data.cameras.new("cam")); S.collection.objects.link(cam); S.camera = cam
cam.data.sensor_fit = "VERTICAL"; cam.data.sensor_height = 24; cam.data.clip_end = 300; cam.data.clip_start = 0.02
tgt = empty("tgt"); c = cam.constraints.new("TRACK_TO"); c.target = tgt
c.track_axis = "TRACK_NEGATIVE_Z"; c.up_axis = "UP_Y"
HOOK = (V((0, -3.55, 1.05)), V((0, 0, 0.32)), 30)
def cam_for(t, m):
    if m == "hook": return HOOK
    if m == "fill":
        k = ease((t - t2) / 1.4)
        return HOOK[0].lerp(V((-0.55, -1.15, 0.95)), k), HOOK[1].lerp(V((-0.55, 0, 0.42)), k), 30 + 8 * k
    if m == "atoms":
        k = ease((t - t3) / 1.6)
        return V((BX, -3.0 + 0.3 * k, 0.6)), V((BX, 0, 0.55)), 34
    if m == "tie":
        k = ease((t - t4) / 2.0)
        return V((0, -3.55 + 0.25 * k, 1.05)), V((0, 0, 0.32)), 30
    if m == "drop":
        k = ease((t - t5) / 1.5)
        return V((-0.55, -1.9 + 0.1 * k, 0.95)), V((-0.55, 0, 0.05)), 28
    k = ease((t - t6) / 3.0)
    return V((CX, -4.25 + 0.25 * k, 1.1)), V((CX, 0, 0.98)), 30
for f in range(0, N + 1):
    t = f / FPS; m = mode_of(t)
    p, q, lens = cam_for(t, m)
    cam.location = p; tgt.location = q; cam.data.lens = lens
    cam.keyframe_insert("location", frame=f); tgt.keyframe_insert("location", frame=f); cam.data.keyframe_insert("lens", frame=f)
for o in bpy.data.objects:
    ad = o.animation_data
    if ad and ad.action and hasattr(ad.action, "fcurves"):
        for fc in ad.action.fcurves:
            for kp in fc.keyframe_points: kp.interpolation = "CONSTANT"

json.dump({"t": [L[i]["start"] for i in range(1, 7)], "t_tie": T_TIE, "t_drop": T_DROP, "t_loop": T_LOOP, "t_card": tc},
          open("/home/claude/reel/beats.json", "w"), indent=1)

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
