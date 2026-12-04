"""The Impossible Lab TIL-28 - could you outrun an avalanche? (EXPLORE X2-a, lane E).
Usage: python3 scene.py [start end [step]] | [f1,f2,...] | [f]  [--force]   (no args = all frames)
"""
import bpy, addon_utils, math, random, sys, os, json, time
from mathutils import Vector
from config import FPS, FRAMES as N, DUR

random.seed(28)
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



# ================= TIL-28: could you outrun an avalanche? (EXPLORE X2-a, lane E) =================
# A (L1, hook): low view from below a snow slope; a lone hiker (mannequin) stands below a slab; at 0.15 s a red crack
#   zips round the slab and it starts sliding toward camera/hiker. Cut before it arrives.
# B (L2): wide oblique view, replay of the release; HUD speedometer 0 -> 100 km/h in 5.0 s.
# C (L3-L4): chase cam retreating in front of the runner (12.4 m/s); the avalanche (27.8 m/s) closes from 38 m to ~3 m;
#   HUD bars: fastest human 45 km/h vs avalanche 100+ km/h ("2x"). Cut before contact (no burial shown).
# D (L5): replay from below; the hiker runs SIDEWAYS (green arrow) out of the slab's path; the slide passes beside him.
# E (L6-L7): at the crown, a group of three crosses the slab leaving tracks; the crack opens under their weight.
# F (loop): back to the hook framing, slab intact with the crack.

A = math.radians(32); CA, SA = math.cos(A), math.sin(A)
def P(u, v, h=0.0): return V((u, v * CA - h * SA, v * SA + h * CA))
SNOWTOP = 0.8

M_SNOW = noise_mat("snow", (0.80, 0.84, 0.92), (0.95, 0.97, 1.0), 0.15, 0.55)
M_SLAB = noise_mat("slab", (0.84, 0.88, 0.95), (0.97, 0.98, 1.0), 0.6, 0.5)
M_POWDER = noise_mat("powder", (0.62, 0.68, 0.80), (0.96, 0.97, 1.0), 0.9, 1.0)
M_TREE = mat("tree", (0.03, 0.12, 0.06), 0.8)
M_ROCK = mat("rock", (0.16, 0.15, 0.15), 0.9)
M_CRACK = mat("crack", (1, 0.05, 0.02), 0.4, 0, (1.0, 0.08, 0.03), 6.0)
M_TRACK = mat("track", (0.35, 0.45, 0.65), 0.8)
M_JACKET = mat("jacket", (0.85, 0.10, 0.04), 0.6)
M_JACKET2 = mat("jacket2", (0.10, 0.35, 0.85), 0.6)
M_JACKET3 = mat("jacket3", (0.95, 0.55, 0.05), 0.6)
M_PANTS = mat("pants", (0.04, 0.05, 0.10), 0.8)
M_SKIN = mat("skin", (0.42, 0.26, 0.17), 0.55)
M_HAT = mat("hat", (1.0, 0.78, 0.05), 0.7)
M_WHITE = mat("lblw", (1, 1, 1), 0.4, 0, (1, 1, 1), 3.0)
M_AMB = mat("lbla", (1.0, 0.55, 0.08), 0.4, 0, (1.0, 0.5, 0.06), 3.0)
M_BLUE = mat("lblb", (0.2, 0.55, 1.0), 0.4, 0, (0.25, 0.6, 1.0), 3.0)
M_GREEN = mat("lblg", (0.1, 0.9, 0.3), 0.4, 0, (0.15, 1.0, 0.35), 3.5)
M_PLATE = mat("lplate", (0.02, 0.02, 0.03), 0.6)

world = bpy.data.worlds.new("w"); S.world = world; world.use_nodes = True
WBG = world.node_tree.nodes["Background"]; WBG.inputs[0].default_value = (0.42, 0.62, 0.95, 1); WBG.inputs[1].default_value = 0.8
sun = bpy.data.objects.new("sun", bpy.data.lights.new("sun", "SUN")); S.collection.objects.link(sun)
sun.data.energy = 3.2; sun.data.angle = math.radians(3); sun.data.color = (1.0, 0.95, 0.88)
sun.rotation_euler = (math.radians(50), math.radians(-25), math.radians(-30))

# ---------- slope ----------
def slope_box(u0, u1, v0, v1, h0, h1, m, name):
    o = box((0, 0, 0), ((u1 - u0), (v1 - v0), (h1 - h0)), m, name)
    o.rotation_euler = (A, 0, 0); o.location = P((u0 + u1) / 2, (v0 + v1) / 2, (h0 + h1) / 2); return o
slope_box(-150, 150, -260, 260, -1.0, 0.0, M_SNOW, "bed")
SX = 11.0; V0, V1 = 20.0, 40.0                                   # slab footprint
slope_box(-150, 150, V1, 200, 0.0, SNOWTOP, M_SNOW, "above")     # snowpack above the crown (its face = crown wall)
slope_box(-150, -SX, V0, V1, 0.0, SNOWTOP, M_SNOW, "flankL")
slope_box(SX, 150, V0, V1, 0.0, SNOWTOP, M_SNOW, "flankR")
for k in range(4):                                               # ridge rocks for depth
    o = sphere(P(-70 + 46 * k, 230 + 10 * (k % 2), 0), 1.0, M_ROCK, "ridge", seg=8); o.scale = (16, 10, 20 + 6 * (k % 3))
trees = []
for side in (-1, 1):
    for k in range(34):
        u = side * random.uniform(15, 45); v = random.uniform(-230, 15)
        if abs(u) < 17 and v > -5: continue
        hgt = random.uniform(6, 11)
        bpy.ops.mesh.primitive_cone_add(vertices=8, radius1=hgt * 0.28, depth=hgt, location=P(u, v, hgt / 2))
        o = bpy.context.object; o.name = "tree"; link(o, M_TREE)

# slab blocks (4 rows x 6 columns, 3.67 m x 5 m x 0.8 m)
BLOCKS = []
NU, NV = 6, 4
for i in range(NU):
    for j in range(NV):
        bw, bl = 2 * SX / NU, (V1 - V0) / NV
        o = box((0, 0, 0), (bw - 0.06, bl - 0.06, SNOWTOP), M_SLAB, "block")
        o.rotation_mode = "XYZ"
        BLOCKS.append((o, -SX + bw * (i + 0.5), V0 + bl * (j + 0.5), random.uniform(-1, 1), random.uniform(-1, 1), random.random()))
DEBRIS = []
for k in range(36):
    s_ = random.uniform(0.4, 1.2)
    o = box((0, 0, 0), (s_, s_ * 0.8, s_ * 0.6), M_SLAB, "debris"); o.rotation_mode = "XYZ"
    DEBRIS.append((o, random.uniform(-SX, SX), random.uniform(-2, 6), random.uniform(0.3, 3.5), random.uniform(0, 6.28)))
POWDER = []
for k in range(26):
    o = sphere((0, 0, 0), 1.0, M_POWDER, "powder", seg=14)
    POWDER.append((o, random.uniform(-SX - 1, SX + 1), random.uniform(-1, 12), random.uniform(1.8, 4.5), random.uniform(0.2, 1.0)))

# crack lines (crown + flanks)
CRACKS = []
def crack_seg(a, b, name="crack"):
    o = cyl_between(a, b, 0.18, M_CRACK, None, name, caps=False, verts=8); noshadow(o); CRACKS.append(o); return o
crack_seg(P(-SX, V1, SNOWTOP + 0.05), P(SX, V1, SNOWTOP + 0.05), "crackC")
crack_seg(P(-SX, V0 + 2, SNOWTOP + 0.05), P(-SX, V1, SNOWTOP + 0.05), "crackL")
crack_seg(P(SX, V0 + 2, SNOWTOP + 0.05), P(SX, V1, SNOWTOP + 0.05), "crackR")

# ---------- people (mannequins, built facing -y, feet at the origin) ----------
def make_person(name, mj):
    root = empty(name)
    body = empty(name + "body", (0, 0, 0), root)
    legs, arms = [], []
    for sx in (-1, 1):
        hp_ = empty(name + "hip", (0.11 * sx, 0, 0.92), body)
        cyl_between((0, 0, 0), (0, 0, -0.88), 0.075, M_PANTS, hp_, name + "leg", caps=True, verts=10)
        box((0, -0.06, -0.90), (0.13, 0.26, 0.09), M_PANTS, name + "boot", hp_)
        legs.append(hp_)
        sh = empty(name + "sh", (0.24 * sx, 0, 1.45), body)
        cyl_between((0, 0, 0), (0.03 * sx, 0, -0.62), 0.058, mj, sh, name + "arm", caps=True, verts=10)
        arms.append(sh)
    t = cyl_between((0, 0, 0.92), (0, 0, 1.45), 0.19, mj, body, name + "torso", caps=True, verts=14)
    sphere((0, 0, 1.70), 0.13, M_SKIN, name + "head", body, 16)
    sphere((0, 0, 1.76), 0.125, M_HAT, name + "hat", body, 14).scale = (1, 1, 0.8)
    return root, body, legs, arms
def pose(person, loc, yaw, phase, amp, lean, f):
    root, body, legs, arms = person
    root.location = loc; root.rotation_euler = (0, 0, yaw)
    root.keyframe_insert("location", frame=f); root.keyframe_insert("rotation_euler", frame=f)
    body.rotation_euler = (lean, 0, 0); body.keyframe_insert("rotation_euler", frame=f)
    for k, (lg, am) in enumerate(zip(legs, arms)):
        a_ = amp * math.sin(phase + k * math.pi)
        lg.rotation_euler = (a_, 0, 0); lg.keyframe_insert("rotation_euler", frame=f)
        am.rotation_euler = (-a_ * 1.2, 0, 0); am.keyframe_insert("rotation_euler", frame=f)
HIKER = make_person("hiker", M_JACKET)
GROUP = [make_person("g1", M_JACKET2), make_person("g2", M_JACKET3), make_person("g3", M_JACKET)]
TRACKS = []
for k, (u1, v_) in enumerate(((-5.5, 33.0), (-1.5, 31.0), (2.5, 29.5))):
    o = slope_box(-SX - 6, u1 - 0.4, v_ - 0.15, v_ + 0.15, SNOWTOP - 0.02, SNOWTOP + 0.03, M_TRACK, "track"); TRACKS.append((o, u1, v_))

# green "sideways" arrow on the snow (segment D)
ARROW = []
ARROW.append(slope_box(4.5, 12.5, -2.8, -1.6, SNOWTOP, SNOWTOP + 0.08, M_GREEN, "arrow"))
bpy.ops.mesh.primitive_cone_add(vertices=3, radius1=1.6, depth=0.1, location=(0, 0, 0)); ah = bpy.context.object; link(ah, M_GREEN)
ah.rotation_euler = (A, 0, math.radians(-90)); ah.location = P(13.6, -2.2, SNOWTOP + 0.05); ah.name = "arrowhead"
ah.rotation_mode = "XYZ"; ARROW.append(ah)
for o in ARROW: noshadow(o)

# ---------- HUD (camera-locked; 1 unit = half frame height; x within +-0.56) ----------
HUD = empty("hud")
def hud_text(body, x, y, size, m, align="CENTER"):
    o = text(body, (x, y, 0), (0, 0, 0), size, m, align, HUD); o.data.font = FNT; noshadow(o); return o
def hud_plate(x, y, w, h, name):
    o = box((x, y, -0.004), (w, h, 0.002), M_PLATE, name, HUD); noshadow(o); return o
SPD = hud_text("0 KM/H", 0.0, 0.365, 0.10, M_AMB); SPD_LB = hud_text("0.0 S AFTER RELEASE", 0.0, 0.265, 0.04, M_WHITE)
SPD_PL = hud_plate(0.0, 0.33, 0.62, 0.20, "spdbg")
SPD_SET = [SPD, SPD_LB, SPD_PL]
BAR_SET = []
BAR_SET.append(hud_plate(0.0, 0.30, 0.98, 0.27, "barbg"))
BAR_SET.append(hud_text("FASTEST HUMAN", -0.44, 0.405, 0.04, M_WHITE, "LEFT"))
BAR_SET.append(hud_text("45 KM/H", 0.44, 0.405, 0.045, M_BLUE, "RIGHT"))
BAR_H = empty("barH", (-0.44, 0.355, 0), HUD)
box((0.5, 0, 0), (1.0, 0.045, 0.002), M_BLUE, "barHbox", BAR_H); BAR_SET.append(BAR_H)
AV_SET = []
AV_SET.append(hud_text("AVALANCHE", -0.44, 0.29, 0.04, M_WHITE, "LEFT"))
AV_SET.append(hud_text("100+ KM/H", 0.44, 0.29, 0.045, M_AMB, "RIGHT"))
BAR_A = empty("barA", (-0.44, 0.24, 0), HUD)
box((0.5, 0, 0), (1.0, 0.045, 0.002), M_AMB, "barAbox", BAR_A); AV_SET.append(BAR_A)
X2 = hud_text("MORE THAN 2×", 0.0, 0.192, 0.04, M_AMB)
SIDE = hud_text("GO SIDEWAYS →", 0.0, 0.28, 0.085, M_GREEN); SIDE_PL = hud_plate(0.0, 0.282, 0.86, 0.14, "sidebg")

# ---------- timing ----------
t1, t2, t3, t4, t5, t6, t7 = (L[i]["start"] for i in range(1, 8))
tc = CARD_START
CA_ = t2 - 0.07            # cut A -> B
CB_ = t3 - 0.10            # cut B -> C
CC_ = t5 - 0.08            # cut C -> D
CD_ = t6 - 0.10            # cut D -> E
CE_ = tc - 0.70            # cut E -> F (loop framing)
REL_A = 0.08
B0, B1 = CA_ + 0.10, t3 - 0.20          # speedometer 0 -> 5 s
CRACK_E = t7 + 0.10
RATE_C = 2.27 / (CC_ - CB_)
T_SLOW = 7.80   # chase slows to 12 % speed: the powder front stays >= ~9 m behind the runner (no contact shown)
def sc_of(t):
    r = (min(t, T_SLOW) - CB_) * RATE_C
    return r + max(0.0, t - T_SLOW) * RATE_C * 0.12
def d_of(s): return 2.78 * s * s if s <= 5 else 69.5 + 27.8 * (s - 5)
def spd_of(s): return min(s, 5) * 20.0     # km/h
def clamp01(x): return max(0.0, min(1.0, x))

def state(t):
    """-> (segment, sim seconds since release or None for intact, crack visible)"""
    if t < CA_: return "A", (t - REL_A) * 1.3 if t >= REL_A else None, True
    if t < CB_: return "B", max(0.0, (t - B0) / (B1 - B0) * 5.0), True
    if t < CC_: return "C", 5.45 + sc_of(t), True
    if t < CD_: return "D", 0.6 + (t - CC_) * 1.33, True
    if t < CE_: return "E", None, t >= CRACK_E
    return "F", None, True

def place_avalanche(s, f):
    d = 0.0 if s is None else d_of(s)
    for o, u, v, ru, rv, ph in BLOCKS:
        k = clamp01(d / 25.0)
        vv = v - d * (1 + 0.08 * ru * k)
        h = SNOWTOP / 2 + k * (0.4 + 0.6 * abs(math.sin(d * 0.15 + ph * 6)))
        o.location = P(u + 1.5 * rv * k, vv, h); o.keyframe_insert("location", frame=f)
        o.rotation_euler = (A + k * ru * 0.5 + 0.02 * d * ru * k, k * rv * 0.4, k * ru * 0.3); o.keyframe_insert("rotation_euler", frame=f)
        vis(o, True, f)
    front = V0 - d
    on = s is not None and d > 1.5
    for o, u, dv, h0, ph in DEBRIS:
        o.location = P(u, front + dv, SNOWTOP + h0 * (0.5 + 0.5 * abs(math.sin(d * 0.3 + ph)))); o.keyframe_insert("location", frame=f)
        o.rotation_euler = (d * 0.2 + ph, d * 0.13, ph); o.keyframe_insert("rotation_euler", frame=f)
        vis(o, on, f)
    g = clamp01(d / 50.0)
    for o, u, dv, r0, ph in POWDER:
        r = r0 * (0.35 + 1.1 * g) * (0.9 + 0.1 * math.sin(d * 0.2 + ph * 5))
        o.location = P(u * (1 + 0.15 * g), front + dv * (0.6 + 0.8 * g) - 1.0, SNOWTOP + r * 0.65 + ph * 3 * g); o.keyframe_insert("location", frame=f)
        o.scale = (r, r, r * 0.85) if on else (0.0001,) * 3; o.keyframe_insert("scale", frame=f)
    return front

RUN0 = -100.0
TIMES = {}
for f in range(0, N + 1):
    t = f / FPS
    seg, s, crack = state(t)
    front = place_avalanche(s, f)
    for o in CRACKS: vis(o, crack and seg in ("A", "B", "C", "D", "E", "F"), f)
    # hiker
    if seg in ("A", "F"):
        turn = smooth((t - 0.35) / 0.6) if seg == "A" else 1.0
        pose(HIKER, P(0.3, 0.0, SNOWTOP), math.radians(180 * turn), 0, 0.05, 0, f); vis(HIKER[0], True, f)
    elif seg == "C":
        sc = sc_of(t); vr = RUN0 - 12.4 * sc
        pose(HIKER, P(0.0, vr, SNOWTOP), 0.0, sc * 12.4 / 1.25, 0.65, math.radians(-12), f); vis(HIKER[0], True, f)
    elif seg == "D":
        k = smooth((t - CC_ - 0.15) / 1.15); u = 3.0 + 13.0 * k
        pose(HIKER, P(u, 0.0, SNOWTOP), math.radians(90), u / 0.6, 0.6 * (1 if 0 < k < 1 else 0.1), math.radians(-8), f); vis(HIKER[0], True, f)
    else:
        vis(HIKER[0], False, f)
    for o in ARROW: vis(o, seg == "D", f)
    # the group (E)
    for k, (pp, (o, u1, v_)) in enumerate(zip(GROUP, TRACKS)):
        e = seg == "E"
        walk = (t - CD_) * 0.8 if e else 0
        pose(pp, P(u1 + walk, v_, SNOWTOP), math.radians(90), walk * 4, 0.35, 0, f); vis(pp[0], e, f)
        vis(o, e, f)
    # HUD
    hud_on = seg in ("B", "C", "D")
    TIMES[f] = (s if seg == "B" else None)
    for o in SPD_SET: vis(o, seg == "B", f)
    for o in BAR_SET:
        if o is BAR_H:
            k = smooth((t - t3 - 0.1) / 0.6); o.scale = (max(0.378 * k, 0.0001), 1, 1) if seg == "C" else (0.0001,) * 3
            o.keyframe_insert("scale", frame=f)
        else: vis(o, seg == "C", f)
    for o in AV_SET:
        if o is BAR_A:
            k = smooth((t - t4 - 0.05) / 0.55); o.scale = (max(0.84 * k, 0.0001), 1, 1) if seg == "C" and t >= t4 - 0.05 else (0.0001,) * 3
            o.keyframe_insert("scale", frame=f)
        else: vis(o, seg == "C" and t >= t4 - 0.05, f)
    vis(X2, seg == "C" and t >= t4 + 0.45, f)
    vis(SIDE, seg == "D", f); vis(SIDE_PL, seg == "D", f)

def upd(scene, depsgraph=None):
    v = TIMES.get(scene.frame_current)
    if v is None: return
    SPD.data.body = f"{int(round(spd_of(v)))} KM/H"
    SPD_LB.data.body = f"{min(v, 5.0):.1f} S AFTER RELEASE"
bpy.app.handlers.frame_change_pre.append(upd)

# ---------- camera ----------
cam = bpy.data.objects.new("cam", bpy.data.cameras.new("cam")); S.collection.objects.link(cam); S.camera = cam
cam.data.sensor_fit = "VERTICAL"; cam.data.sensor_height = 24; cam.data.clip_end = 1500; cam.data.clip_start = 0.1
tgt = empty("tgt"); c = cam.constraints.new("TRACK_TO"); c.target = tgt
c.track_axis = "TRACK_NEGATIVE_Z"; c.up_axis = "UP_Y"
HOOK = (P(-0.8, -10.5, 4.6), P(0.0, 22.0, 0.0), P(-0.7, -9.8, 4.5), P(0.0, 22.0, 0.0), 24)
CAMS = {
    "A": HOOK,
    "B": (P(70, -75, 65), P(-2, 2, 0), P(66, -72, 62), P(-2, 0, 0), 24),
    "D": (P(6.0, -24.0, 9.0), P(6.0, 10.0, -1.0), P(11.5, -23.5, 9.0), P(11.5, 10.0, -1.0), 24),
    "E": (P(-2.0, 19.0, 3.2), P(-1.0, 36.0, 1.6), P(-1.5, 20.5, 3.1), P(-0.5, 36.0, 1.6), 24),
    "F": HOOK,
}
SEGT = {"A": (0, CA_), "B": (CA_, CB_), "C": (CB_, CC_), "D": (CC_, CD_), "E": (CD_, CE_), "F": (CE_, DUR + 0.01)}
for f in range(0, N + 1):
    t = f / FPS
    seg = state(t)[0]
    a_, b_ = SEGT[seg]; u = smooth((t - a_) / (b_ - a_))
    if seg == "C":
        sc = sc_of(t); base = P(0.0, RUN0 - 12.4 * sc, SNOWTOP)
        p = base + P(1.2, -12.0, 1.7); q = base + P(0.0, 30.0, 4.5); lens = 24
    else:
        pa, ta, pb, tb, lens = CAMS[seg]; p = pa.lerp(pb, u); q = ta.lerp(tb, u)
    cam.location = p; cam.keyframe_insert("location", frame=f)
    tgt.location = q; tgt.keyframe_insert("location", frame=f)
    cam.data.lens = lens; cam.data.keyframe_insert("lens", frame=f)
    HUD.scale = (0.5 * 12 / lens,) * 3; HUD.keyframe_insert("scale", frame=f)

HUD.parent = cam; HUD.location = (0, 0, -0.5)
json.dump({"t_card": tc, "cuts": [CA_, CB_, CC_, CD_, CE_], "release_a": REL_A, "release_b": B0, "speed_end": B1,
           "chase": [CB_, CC_], "bar_h": t3 + 0.1, "bar_a": t4, "sideways": CC_ + 0.15, "pass_d": CC_ + (math.sqrt(20 / 2.78) - 0.6) / 1.33,
           "crack_e": CRACK_E}, open("/home/claude/reel/beats.json", "w"), indent=1)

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
