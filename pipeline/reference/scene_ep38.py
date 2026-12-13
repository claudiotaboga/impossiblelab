"""The Impossible Lab #38 - your ice cube is 92 % hidden (W-lane, E25 named second person).
Usage: python3 scene.py [start end [step]] | [f1,f2,...] | [f]  [--force]   (no args = all frames)
"""
import bpy, addon_utils, math, random, sys, os, json, time
from mathutils import Vector
from config import FPS, FRAMES as N, DUR

random.seed(38)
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


# ================= episode 38: your friend's ice is 92 % hidden (W-lane, E25) =================
# Kitchen counter, brim-full glass of water (your friend's). Hook: YOUR hand (E22) holds an ice cube above the glass,
# drops it at ~0.9 s; it floats with only ~8 % above the surface; the hidden 92 % glows blue. L4 brackets 8 % / 92 %.
# L5: camera pans to a small sea tank with an iceberg (~89 % under). L6-L7: time-lapse melt, level line stays put.
# After the card: hand returns with a fresh cube to the hook pose (loop).
M_WALL = noise_mat("wall", (0.55, 0.47, 0.38), (0.68, 0.60, 0.50), 6.0, 0.6)
M_TOP = noise_mat("counter", (0.22, 0.15, 0.10), (0.36, 0.25, 0.16), 14.0, 0.35)
M_GLASS = liquid("glass", (0.96, 0.98, 1.0), (0.9, 0.95, 1.0), 0.08)
M_WATER = liquid("water", (0.80, 0.92, 1.0), (0.85, 0.93, 1.0), 0.04)
M_SKIN = mat("skin", (0.55, 0.40, 0.30), 0.55)
M_SLEEVE = mat("sleeve", (0.05, 0.16, 0.42), 0.6)
M_ICE = mat("ice", (0.88, 0.95, 1.0), 0.12, 0, (0.85, 0.93, 1.0), 1.6)
M_WHITE = mat("lblw", (1, 1, 1), 0.4, 0, (1, 1, 1), 3.0)
M_AMB = mat("lbla", (1.0, 0.55, 0.08), 0.4, 0, (1.0, 0.5, 0.06), 3.0)
M_BLUEL = mat("bluel", (0.4, 0.8, 1.0), 0.4, 0, (0.4, 0.8, 1.0), 3.0)
M_SEA = liquid("sea", (0.30, 0.62, 0.78), (0.2, 0.3, 0.4), 0.0)
M_DARK = noise_mat("tankfloor", (0.03, 0.08, 0.12), (0.06, 0.14, 0.20), 8.0, 0.8)
def glow_mat(name, col, strength, mixv):
    m = bpy.data.materials.new(name); m.use_nodes = True; nt = m.node_tree
    for n in list(nt.nodes):
        if n.type != "OUTPUT_MATERIAL": nt.nodes.remove(n)
    o = next(n for n in nt.nodes if n.type == "OUTPUT_MATERIAL")
    em = nt.nodes.new("ShaderNodeEmission"); em.inputs[0].default_value = (*col, 1); em.inputs[1].default_value = strength
    tr = nt.nodes.new("ShaderNodeBsdfTransparent"); mx = nt.nodes.new("ShaderNodeMixShader"); mx.inputs[0].default_value = mixv
    nt.links.new(tr.outputs[0], mx.inputs[1]); nt.links.new(em.outputs[0], mx.inputs[2]); nt.links.new(mx.outputs[0], o.inputs[0])
    return m, em.inputs[1], em.inputs[0]
M_HID, E_HID, C_HID = glow_mat("hidden", (0.10, 0.50, 1.0), 2.5, 0.85)
M_HIDB, _, _ = glow_mat("hiddenberg", (0.10, 0.50, 1.0), 2.2, 0.85)
M_LINE, _, _ = glow_mat("line", (1.0, 0.55, 0.05), 4.0, 0.95)

world = bpy.data.worlds.new("w"); S.world = world; world.use_nodes = True
WBG = world.node_tree.nodes["Background"]; WBG.inputs[0].default_value = (0.40, 0.36, 0.32, 1); WBG.inputs[1].default_value = 0.3
S.view_settings.exposure = -0.2

# ---------- timing ----------
t2, t3, t4, t5, t6, t7 = (L[i]["start"] for i in range(2, 8))
tc = CARD_START
T_LOOP = tc + 0.25
def clamp01(x): return max(0.0, min(1.0, x))
GR, CH = 0.046, 0.120          # glass radius / height
ZW = CH - 0.003                # brim-full water level
S0 = 0.042                     # ice cube side
FR = 0.917                     # fraction under water (917 / 1000)

# ---------- kitchen ----------
box((0, 0.30, 0.25), (1.6, 0.02, 0.6), M_WALL, "back")
box((0.25, 0.05, -0.01), (1.6, 0.6, 0.02), M_TOP, "counter")

# ---------- glass + water ----------
g = open_cyl((0, 0, CH / 2 + 0.004), GR, CH, M_GLASS, "glass", thick=0.0)
cyl((0, 0, 0.002), GR, 0.004, M_GLASS, "gbase", verts=48)
WAT = cyl((0, 0, 0.004 + (ZW - 0.004) / 2), GR * 0.965, ZW - 0.004, M_WATER, "water", verts=48); noshadow(WAT)
RING = cyl((0, 0, ZW), GR + 0.0025, 0.0016, M_LINE, "ring", verts=48); noshadow(RING)
# dashed level line to the right (labels side) + left side for the melt beat
DASH = [noshadow(box((GR + 0.010 + 0.012 * k, 0, ZW), (0.007, 0.0015, 0.0015), M_LINE, "dash")) for k in range(5)]

# ---------- ice cube: hidden part (blue glow) + visible part (white) ----------
CUBE = empty("cube")
C_LO = box((0, 0, 0), (1, 1, 1), M_HID, "c_lo"); C_LO.parent = CUBE; noshadow(C_LO)
C_HI = box((0, 0, 0), (1, 1, 1), M_ICE, "c_hi"); C_HI.parent = CUBE
def place_cube(f, centre_bottom, s, rotz):
    """centre_bottom = location of the cube's bottom face centre; parts scaled to FR / 1-FR of side s."""
    CUBE.location = centre_bottom; CUBE.rotation_euler = (0, 0, rotz)
    C_LO.location = (0, 0, FR * s / 2); C_LO.scale = (s, s, FR * s)
    C_HI.location = (0, 0, FR * s + (1 - FR) * s / 2); C_HI.scale = (s, s, (1 - FR) * s)
    for o in (C_LO, C_HI): o.keyframe_insert("location", frame=f); o.keyframe_insert("scale", frame=f)
    CUBE.keyframe_insert("location", frame=f); CUBE.keyframe_insert("rotation_euler", frame=f)

# ---------- labels (L4) ----------
LX = GR + 0.020
L_TOP = label("8 % above", (LX, -0.03, ZW + 0.010), 0.0105, M_WHITE, align="LEFT")
L_BOT = label("92 %", (LX, -0.03, ZW - 0.021), 0.0200, M_BLUEL, align="LEFT")
L_BOT2 = label("hidden", (LX, -0.03, ZW - 0.038), 0.0110, M_BLUEL, align="LEFT")
BRK = [noshadow(box((GR + 0.012, -0.03, ZW - S0 * FR / 2), (0.0018, 0.002, S0 * FR), M_BLUEL, "brk"))]
L_SAME = label("LEVEL: SAME ✓", (-GR - 0.010, -0.03, ZW + 0.011), 0.0105, M_AMB, align="RIGHT")
L_MELT = label("", (-GR - 0.010, -0.03, ZW - 0.012), 0.0090, M_WHITE, align="RIGHT")

# ---------- sea tank with iceberg (L5), set B at x = 0.60 ----------
BX = 0.60; SZ = 0.10   # sea surface height in the tank
box((BX, 0.0, SZ / 2), (0.30, 0.14, SZ), M_SEA, "seabox")
box((BX, 0.075, 0.09), (0.30, 0.005, 0.18), M_DARK, "tankback")
box((BX, 0.0, 0.002), (0.30, 0.14, 0.004), M_DARK, "tankfloor")
SEA_TOP = noshadow(box((BX, 0.0, SZ), (0.30, 0.14, 0.0012), M_LINE, "seasurf")); SEA_TOP.scale = (1, 1, 1)
def berg(z_top, h, w, m, name, invert=False):
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=1, radius=1, location=(BX, 0, z_top))
    o = bpy.context.object; o.name = name; o.scale = (w, w * 0.6, h); bpy.ops.object.transform_apply(scale=True)
    return link(o, m)
B_LO = berg(SZ - 0.040, 0.040, 0.060, M_HIDB, "berg_lo"); noshadow(B_LO)   # bulk below the surface (~89 %)
bpy.ops.mesh.primitive_cone_add(vertices=6, radius1=0.035, radius2=0.004, depth=0.030, location=(BX + 0.006, 0, SZ + 0.015))
B_HI = link(bpy.context.object, M_ICE); B_HI.name = "berg_hi"
L_BERG = label("≈ 89 % under", (BX, -0.075, SZ - 0.040), 0.0105, M_WHITE)
L_SEAW = label("seawater", (BX + 0.048, -0.075, SZ + 0.009), 0.0085, M_WHITE)

# ---------- your hand (E22) holding the cube from the right ----------
HAND = empty("hand")
HOOK_CUBE = V((0.0, -0.010, CH + 0.012))     # cube bottom-centre in the hook pose
B0 = HOOK_CUBE + V((S0 / 2 + 0.010, 0.0, S0 / 2))
pm = sphere(B0 + V((0.012, 0.004, 0)), 1.0, M_SKIN, "palm", HAND, 18); pm.scale = (0.020, 0.040, 0.048)
for k, dz in enumerate((0.016, 0.004, -0.008)):     # fingers wrap the front face of the cube
    a = B0 + V((0.0, -0.026, dz)); b = B0 + V((-0.034, -0.030, dz * 0.9))
    cyl_between(a, b, 0.0085, M_SKIN, HAND, "finger", True, 10)
cyl_between(B0 + V((0.0, 0.018, 0.012)), B0 + V((-0.030, 0.026, 0.014)), 0.0095, M_SKIN, HAND, "thumb", True, 10)
FA_END = B0 + V((0.30, -0.42, -0.38))
cyl_between(B0 + V((0.02, -0.01, -0.03)), FA_END, 0.036, M_SKIN, HAND, "forearm", True, 16)
cyl_between(B0 + V((0.13, -0.18, -0.17)), FA_END + V((0.05, -0.08, -0.07)), 0.050, M_SLEEVE, HAND, "cuff", True, 16)
HAND_AWAY = V((0.14, -0.18, -0.16))
T_DROP, T_LAND = 0.85, 1.25
T_BACK0, T_BACK1 = T_LOOP + 0.05, DUR - 0.12
def hand_off(t):
    if t >= T_LOOP: return HAND_AWAY * (1 - smooth((t - T_BACK0) / (T_BACK1 - T_BACK0)))
    return HAND_AWAY * smooth((t - (T_DROP + 0.05)) / 0.6)

# splash drops
DROPS = [noshadow(sphere((0, 0, -1), 0.0025, M_WATER, "drop", seg=8)) for _ in range(8)]
DV = [(random.uniform(-0.25, 0.25), random.uniform(-0.25, 0.1), random.uniform(0.35, 0.6)) for _ in DROPS]

# ---------- lights ----------
key = bpy.data.objects.new("key", bpy.data.lights.new("key", "AREA")); key.data.energy = 9; key.data.size = 0.6
key.data.color = (1.0, 0.94, 0.86); key.location = (0.30, -0.55, 0.50); key.rotation_euler = (math.radians(50), 0, math.radians(28)); S.collection.objects.link(key)
fill = bpy.data.objects.new("fill", bpy.data.lights.new("fill", "AREA")); fill.data.energy = 4; fill.data.size = 0.7
fill.data.color = (0.85, 0.90, 1.0); fill.location = (-0.35, -0.5, 0.30); fill.rotation_euler = (math.radians(60), 0, math.radians(-40)); S.collection.objects.link(fill)
rim = bpy.data.objects.new("rim", bpy.data.lights.new("rim", "AREA")); rim.data.energy = 4; rim.data.size = 0.5
rim.location = (0.30, 0.25, 0.35); rim.rotation_euler = (math.radians(-60), 0, math.radians(150)); S.collection.objects.link(rim)

# ---------- per-frame text / glow (handler: socket keyframes don't render in this build) ----------
BODY = {}
def _upd(scene, *a):
    v = BODY.get(scene.frame_current)
    if v:
        L_MELT.data.body = v[0]; k = v[1]
        E_HID.default_value = 1.6 + 0.9 * k
        C_HID.default_value = (0.85 - 0.75 * k, 0.93 - 0.43 * k, 1.0, 1)
bpy.app.handlers.frame_change_pre.append(_upd)

M0, M1 = t6 - 0.05, t7 + 0.95     # melt time-lapse
def melt(t): return clamp01((t - M0) / (M1 - M0)) if t < T_LOOP else 0.0

for f in range(0, N + 1):
    t = f / FPS
    loop = t >= T_LOOP
    # cube
    if loop:
        s = S0; cb = HOOK_CUBE + hand_off(t) - HAND_AWAY * 0 ; cb = HOOK_CUBE + hand_off(t)
        rz = 0.0; on = True
    elif t < T_DROP:
        s = S0; cb = HOOK_CUBE; rz = 0.0; on = True
    else:
        u = clamp01((t - T_DROP) / (T_LAND - T_DROP))
        z_float = ZW - FR * S0
        bob = 0.004 * math.exp(-(t - T_LAND) * 5) * math.sin((t - T_LAND) * 18) if t > T_LAND else 0
        z = HOOK_CUBE.z + (z_float - HOOK_CUBE.z) * (u * u) + bob
        k = 1 - melt(t)
        s = S0 * max(k, 0.0001) ** (1 / 3)
        zf = ZW - FR * s
        cb = V((0.0, -0.010 + 0.004 * smooth(u), zf if u >= 1 else z)); rz = 0.25 * smooth(u) + 0.15 * melt(t)
        on = k > 0.02
    place_cube(f, cb, s, rz); vis(CUBE, on, f)
    # hand
    HAND.location = hand_off(t); HAND.keyframe_insert("location", frame=f)
    vis(HAND, t < T_DROP + 0.7 or loop, f)
    # splash
    for d, (vx, vy, vz) in zip(DROPS, DV):
        dt = t - T_LAND
        if 0 <= dt < 0.35 and not loop:
            d.location = (vx * 0.15 * dt * 4, vy * 0.15 * dt * 4, ZW + vz * dt - 4.9 * dt * dt); vis(d, True, f)
        else:
            d.location = (0, 0, -1); vis(d, False, f)
        d.keyframe_insert("location", frame=f)
    # glow of hidden part: dim in hand, bright once floating
    glow = 0.0 if (t < T_LAND + 0.1 or loop) else smooth((t - T_LAND - 0.1) / 0.4)
    # melt readout
    mm = melt(t)
    txt = f"melting… {int(round(mm * 40))} min" if (t >= M0 and not loop and mm < 1) else ("melted ✓" if (mm >= 1 and not loop) else "")
    BODY[f] = (txt, glow)
    # waterline ring + dashes
    lvl = (t >= t2 - 0.1 and not loop)
    vis(RING, lvl, f)
    for k_, dsh in enumerate(DASH): vis(dsh, lvl and (t5 - 0.1 > t >= t4 - 0.1), f)
    show4 = (t4 - 0.05 <= t < t5 - 0.05)
    for o in (L_TOP, L_BOT, L_BOT2): vis(o, show4, f)
    for o in BRK: vis(o, show4, f)
    vis(L_SAME, t >= t7 + 0.25 and not loop, f)
    vis(L_MELT, t >= M0 and not loop, f)
    vis(L_BERG, t5 + 0.4 <= t < t6 - 0.05, f); vis(L_SEAW, t5 + 0.4 <= t < t6 - 0.05, f)

# ---------- camera ----------
cam = bpy.data.objects.new("cam", bpy.data.cameras.new("cam")); S.collection.objects.link(cam); S.camera = cam
cam.data.sensor_fit = "VERTICAL"; cam.data.sensor_height = 24; cam.data.clip_end = 20; cam.data.clip_start = 0.005
tgt = empty("tgt"); c = cam.constraints.new("TRACK_TO"); c.target = tgt
c.track_axis = "TRACK_NEGATIVE_Z"; c.up_axis = "UP_Y"
def fixed(pa, ta, pb=None, tb=None):
    pb = pb or pa; tb = tb or ta
    return (V(pa), V(ta), V(pb), V(tb))
HOOKP, HOOKT = (0.030, -0.55, 0.160), (0.030, 0.0, 0.085)
GP0, GT = (0.045, -0.50, 0.130), (0.045, 0.0, 0.045)
GP1 = (0.045, -0.47, 0.125)
BERGP, BERGT = (BX, -0.46, 0.130), (BX, 0.0, 0.055)
MP, MT = (-0.050, -0.49, 0.130), (-0.050, 0.0, 0.045)
SEG = [
    (0.0, t2 - 0.05, fixed(HOOKP, HOOKT, (0.030, -0.54, 0.158), HOOKT), 35, 35),
    (t2 - 0.05, t2 + 0.45, fixed((0.030, -0.54, 0.158), HOOKT, GP0, GT), 35, 35),
    (t2 + 0.45, t5 - 0.05, fixed(GP0, GT, GP1, GT), 35, 35),
    (t5 - 0.05, t5 + 0.45, fixed(GP1, GT, BERGP, BERGT), 35, 35),
    (t5 + 0.45, t6 - 0.10, fixed(BERGP, BERGT, (BX, -0.44, 0.128), BERGT), 35, 35),
    (t6 - 0.10, t6 + 0.35, fixed((BX, -0.44, 0.128), BERGT, MP, MT), 35, 35),
    (t6 + 0.35, T_LOOP, fixed(MP, MT, (-0.050, -0.47, 0.127), MT), 35, 35),
    (T_LOOP, DUR + 0.01, fixed((-0.050, -0.47, 0.127), MT, HOOKP, HOOKT), 35, 35),
]
for f in range(0, N + 1):
    t = f / FPS
    seg = next((s for s in SEG if s[0] <= t < s[1]), SEG[-1])
    u = smooth((t - seg[0]) / (seg[1] - seg[0]))
    pa, ta, pb, tb = seg[2]; p = pa.lerp(pb, u); q = ta.lerp(tb, u)
    cam.location = p; cam.keyframe_insert("location", frame=f)
    tgt.location = q; tgt.keyframe_insert("location", frame=f)
    cam.data.lens = seg[3] + (seg[4] - seg[3]) * u; cam.data.keyframe_insert("lens", frame=f)

json.dump({"t_loop": T_LOOP, "t_card": tc, "cuts": [s[0] for s in SEG[1:]], "drop": T_DROP, "land": T_LAND,
           "melt0": M0, "melt1": M1, "same": t7 + 0.25, "berg": t5}, open("/home/claude/reel/beats.json", "w"), indent=1)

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
