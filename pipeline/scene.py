"""The Impossible Lab #25 - a mantis shrimp punch vs your aquarium glass (CORE V4, lane B, E22 r1).
Usage: python3 scene.py [start end [step]] | [f1,f2,...] | [f]  [--force]   (no args = all frames)
"""
import bpy, addon_utils, math, random, sys, os, json, time
from mathutils import Vector
from config import FPS, FRAMES as N, DUR

random.seed(25)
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



# ================= episode 25: mantis shrimp vs your aquarium glass (CORE V4, E22 POV hand) =================
# Hook (t = 0): POV at a home aquarium split by a glass divider: left section a small fish (control, glass untouched),
# right section a peacock mantis shrimp. YOUR fingertip rests on the right front pane; at 0.25 s the club strikes the
# glass right under it -> spark + crack star; the hand flinches away. L2: side close-up, three fast strikes with motion
# ghosts. L3: wide + camera-locked board STRIKE sliver vs YOUR BLINK bar (50x). L4/L5: slow-motion macro at the glass:
# HIT 1 (club, spark) -> cavitation bubble grows -> collapses with a flash = HIT 2. L6/L7: wide; final strike, cracks
# run across the pane, the pane shatters, water spills. After the card: hook state again, strike at 14.7 s (loop).
M_WALL = mat("wall", (0.30, 0.27, 0.24), 0.9)
M_FLOOR = noise_mat("floor", (0.10, 0.06, 0.035), (0.16, 0.10, 0.06), 3.0, 0.5)
M_CAB = mat("cab", (0.06, 0.045, 0.035), 0.5)
M_FRAME = mat("frame", (0.012, 0.012, 0.014), 0.35)
M_GLASS = liquid("glass", (0.90, 0.95, 0.97), (0.85, 0.92, 0.96), 0.02)
def pane_mat(name):
    """front panes: almost pure transmission; gloss only at grazing angles (a plain liquid() veiled the close-ups)"""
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
M_WATER = liquid("water", (0.62, 0.86, 0.90), (0.70, 0.88, 0.95), 0.04)
M_BACK = noise_mat("back", (0.01, 0.05, 0.10), (0.03, 0.12, 0.20), 1.5, 0.9)
bb = bsdf(M_BACK); M_BACK.node_tree.links.new(M_BACK.node_tree.nodes["Color Ramp"].outputs[0], bb.inputs["Emission Color"]); bb.inputs["Emission Strength"].default_value = 0.6
M_SAND = noise_mat("sand", (0.55, 0.47, 0.34), (0.80, 0.72, 0.55), 60.0, 0.9)
M_ROCK = noise_mat("rock", (0.20, 0.19, 0.18), (0.40, 0.38, 0.35), 25.0, 0.8)
M_PLANT = mat("plant", (0.05, 0.40, 0.10), 0.6)
M_FISH = mat("fish", (1.0, 0.38, 0.04), 0.35, 0, (1.0, 0.35, 0.03), 0.3)
M_SHR1 = mat("shr1", (0.05, 0.42, 0.28), 0.35)
M_SHR2 = mat("shr2", (0.10, 0.55, 0.38), 0.35)
M_SHRL = mat("shrl", (0.90, 0.25, 0.10), 0.4)
M_CLUB = mat("club", (0.95, 0.20, 0.25), 0.3, 0, (0.9, 0.15, 0.2), 0.4)
M_EYE = mat("eye", (0.20, 0.85, 0.35), 0.2, 0, (0.15, 0.8, 0.3), 1.0)
M_TAILB = mat("tailb", (0.10, 0.25, 0.85), 0.4)
M_SKIN = mat("skin", (0.42, 0.26, 0.17), 0.55)
M_NAIL = mat("nail", (0.85, 0.70, 0.64), 0.3)
M_CRACK = mat("crack", (0.95, 0.97, 1.0), 0.2, 0, (0.95, 0.97, 1.0), 1.0)
M_SPARK = mat("spark", (1.0, 0.95, 0.8), 0.3, 0, (1.0, 0.95, 0.8), 5.0)
M_BUB = liquid("bubble", (0.95, 0.98, 1.0), (1.0, 1.0, 1.0), 0.25)
M_GHOST = mat("ghost", (0.95, 0.30, 0.30), 0.4, 0, (1.0, 0.35, 0.3), 2.0)
M_WHITE = mat("lblw", (1, 1, 1), 0.4, 0, (1, 1, 1), 3.0)
M_AMB = mat("lbla", (1.0, 0.55, 0.08), 0.4, 0, (1.0, 0.5, 0.06), 3.0)
M_RED = mat("redl", (0.9, 0.04, 0.02), 0.4, 0, (1.0, 0.06, 0.03), 3.0)
M_BOARD = mat("board", (0.015, 0.015, 0.02), 0.6)

world = bpy.data.worlds.new("w"); S.world = world; world.use_nodes = True
WBG = world.node_tree.nodes["Background"]; WBG.inputs[0].default_value = (0.05, 0.055, 0.07, 1); WBG.inputs[1].default_value = 0.6
S.view_settings.exposure = -0.2

# ---------- timing ----------
t2, t3, t4, t5, t6, t7 = (L[i]["start"] for i in range(2, 8))
tc = CARD_START
T_LOOP = tc + 0.25
H0 = 0.25                                     # hook strike
FAST = [H0, t2 + 0.55, t2 + 1.35, t2 + 2.05, t3 + 0.40, 14.70]
TH1 = t5 + 0.10                               # slow-motion HIT 1 (club)
TCOL = t5 + 1.45                              # bubble collapse = HIT 2 (flash)
TF = t7 + 0.30                                # final strike: cracks across the pane
TS = t7 + 0.72                                # pane shatters
SPARKS = [(x, x + 0.09) for x in FAST] + [(TH1, TH1 + 0.12), (TCOL, TCOL + 0.12), (TF, TF + 0.10)]
def clamp01(x): return max(0.0, min(1.0, x))
TH_REST, TH_COCK, TH_HIT = 25.0, 5.0, 100.0
def club_angle(t):
    # slow-motion strike (L4 -> HIT 1) then slow recoil
    if t4 - 0.05 <= t < t6 - 0.05:
        if t < TH1: return TH_COCK + (TH_HIT - TH_COCK) * smooth((t - t4) / (TH1 - t4)) ** 1.6
        if t < TH1 + 0.15: return TH_HIT
        return TH_HIT - 18 * smooth((t - TH1 - 0.15) / 0.8)
    for th in FAST + [TF]:
        if th - 0.05 <= t < th: return TH_COCK
        if th <= t < th + 0.08: return TH_HIT
        if th + 0.08 <= t < th + 0.40: return TH_HIT + (TH_REST - TH_HIT) * smooth((t - th - 0.08) / 0.32)
    return TH_REST

# ---------- room ----------
bpy.ops.mesh.primitive_plane_add(size=1, location=(0, 0, 0)); g = bpy.context.object; g.scale = (20, 20, 1); link(g, M_FLOOR)
box((0, 0.70, 1.5), (6, 0.05, 3), M_WALL, "wall")
box((0, 0.0, 0.39), (0.86, 0.50, 0.78), M_CAB, "cabinet")
box((0, -0.252, 0.39), (0.004, 0.004, 0.70), M_FRAME, "cabgap")
# ---------- tank: x -0.32..0.32, y -0.20..0.20, z 0.80..1.20; divider x = 0 ----------
TX, TY, Z0, Z1 = 0.32, 0.20, 0.80, 1.20
box((0, 0, 0.79), (0.68, 0.44, 0.02), M_FRAME, "base")
box((0, 0, 1.205), (0.68, 0.44, 0.012), M_FRAME, "toprim")
box((0, -TY - 0.006, 1.185), (0.66, 0.012, 0.035), M_FRAME, "toprail")
box((0, -TY - 0.006, 0.815), (0.66, 0.012, 0.03), M_FRAME, "botrail")
for sx in (-1, 0, 1):
    box((sx * TX, -TY - 0.006, 1.0), (0.014, 0.014, 0.40), M_FRAME, "post")
box((0, TY - 0.004, 1.0), (0.64, 0.008, 0.40), M_BACK, "backpanel")
box((0, 0, 0.83), (0.64, 0.40, 0.04), M_SAND, "sand")
for sx in (-1, 1):
    bpy.ops.mesh.primitive_plane_add(size=1); p = bpy.context.object; p.name = "side"
    p.scale = (0.40, 0.40, 1); p.rotation_euler = (0, math.radians(90), 0); p.location = (sx * TX, 0, 1.0); link(p, M_GLASS); p.visible_shadow = False
bpy.ops.mesh.primitive_plane_add(size=1); p = bpy.context.object; p.name = "divider"
p.scale = (0.40, 0.38, 1); p.rotation_euler = (0, math.radians(90), 0); p.location = (0, 0, 1.0); link(p, M_GLASS); p.visible_shadow = False
def pane(x0, x1, name):
    o = box(((x0 + x1) / 2, -TY, 1.0), (x1 - x0, 0.006, 0.40), M_PANE, name); o.visible_shadow = False; return o
PANE_L = pane(-TX + 0.007, -0.007, "paneL")
PANE_R = pane(0.007, TX - 0.007, "paneR")
WATER_L = box((-0.16, 0, 0.98), (0.312, 0.392, 0.27), M_WATER, "waterL"); WATER_L.visible_shadow = False
WATER_R = box((0.16, 0, 0.98), (0.312, 0.392, 0.27), M_WATER, "waterR"); WATER_R.visible_shadow = False
# decor: rocks (right = the shrimp's burrow), plants left
for (x, y, r) in ((0.25, 0.10, 0.045), (0.08, 0.13, 0.035), (0.28, -0.06, 0.022), (-0.26, 0.12, 0.04), (-0.05, 0.10, 0.025)):
    s = sphere((x, y, 0.85), 1.0, M_ROCK, "rock", seg=14); s.scale = (r * 1.3, r, r * 0.8)
for k in range(9):
    x, y = random.uniform(-0.29, -0.05), random.uniform(0.02, 0.16); h = random.uniform(0.10, 0.25)
    cyl_between((x, y, 0.85), (x + random.uniform(-0.02, 0.02), y, 0.85 + h), 0.004, M_PLANT, None, "plant", caps=False, verts=6)
# ---------- fish (control) ----------
FISH = empty("fish")
fb = sphere((0, 0, 0), 1.0, M_FISH, "fishbody", FISH, 18); fb.scale = (0.030, 0.011, 0.018)
bpy.ops.mesh.primitive_cone_add(vertices=12, radius1=0.014, radius2=0.0, depth=0.022, location=(-0.035, 0, 0), rotation=(0, math.radians(-90), 0))
ft = link(bpy.context.object, M_FISH, FISH); ft.scale = (1, 0.3, 1)
sphere((0.020, -0.008, 0.005), 0.0035, M_FRAME, "fisheye", FISH, 8); sphere((0.020, 0.008, 0.005), 0.0035, M_FRAME, "fisheye", FISH, 8)
def fish_pos(t):
    w = 0.9; return V((-0.07 + 0.035 * math.cos(w * t), -0.09 + 0.03 * math.sin(2 * w * t), 0.93 + 0.02 * math.sin(0.7 * t)))
# ---------- mantis shrimp (faces -y; head at y = -0.15) ----------
SX, SZ = 0.16, 0.868
SHR = empty("shrimp")
for i in range(7):
    y = -0.125 + i * 0.024; r = 1.0 - 0.06 * i
    seg = sphere((SX, y, SZ - 0.004 * i), 1.0, M_SHR1 if i % 2 else M_SHR2, "seg", SHR, 18); seg.scale = (0.024 * r, 0.015, 0.017 * r)
    for sxx in (-1, 1):
        cyl_between((SX + sxx * 0.016 * r, y, SZ - 0.01), (SX + sxx * 0.03 * r, y + 0.004, 0.851), 0.0022, M_SHRL, SHR, "leg", caps=False, verts=6)
for sxx in (-1, 0, 1):   # tail fan
    t_ = sphere((SX + sxx * 0.016, 0.055, SZ - 0.02), 1.0, M_TAILB if sxx else M_SHRL, "fan", SHR, 12); t_.scale = (0.012, 0.022, 0.004)
hd = sphere((SX, -0.148, SZ + 0.004), 1.0, M_SHR2, "head", SHR, 18); hd.scale = (0.020, 0.018, 0.016)
for sxx in (-1, 1):
    cyl_between((SX + sxx * 0.006, -0.158, SZ + 0.012), (SX + sxx * 0.012, -0.166, SZ + 0.034), 0.0022, M_SHR2, SHR, "stalk", caps=False, verts=6)
    sphere((SX + sxx * 0.012, -0.166, SZ + 0.036), 0.0062, M_EYE, "eye", SHR, 12)
    a0 = V((SX + sxx * 0.008, -0.162, SZ + 0.006))
    cyl_between(a0, a0 + V((sxx * 0.03, -0.012, 0.045)), 0.0012, M_SHRL, SHR, "antenna", caps=False, verts=5)
    sc = sphere(a0 + V((sxx * 0.012, -0.008, 0.004)), 1.0, M_SHRL, "scale", SHR, 10); sc.scale = (0.008, 0.003, 0.002)
ARMS = []
ARM_L = 0.040
for sxx in (-1, 1):
    piv = empty("piv", (SX + sxx * 0.011, -0.150, 0.875))
    cyl_between((0, 0, 0), (0, 0, -ARM_L), 0.0045, M_SHR2, piv, "merus", caps=True, verts=10)
    sphere((0, 0, -ARM_L), 0.011, M_CLUB, "club", piv, 16)
    ARMS.append(piv)
IMP = V((SX, -TY + 0.004, 0.875 + ARM_L * math.cos(math.radians(TH_HIT))))   # impact point on the inner glass face
def club_world(th):
    r = math.radians(th); return V((SX, -0.150 - ARM_L * math.sin(r), 0.875 - ARM_L * math.cos(r)))
GHOSTS = []
for k in range(5):
    gq = sphere((0, 0, 0), 0.010, M_GHOST, "ghost", seg=10); noshadow(gq); GHOSTS.append(gq)
# ---------- cracks on the right pane (outer face y = -0.204) ----------
YC = -TY - 0.0035
CR_SMALL, CR_BIG = [], []
for k in range(9):
    ang = k * 2 * math.pi / 9 + random.uniform(-0.2, 0.2)
    p = V((IMP.x, YC, IMP.z)); ln = random.uniform(0.018, 0.04)
    for j in range(3):
        a2 = ang + random.uniform(-0.35, 0.35); q = p + V((math.cos(a2), 0, math.sin(a2))) * ln / 3
        o = cyl_between(p, q, 0.00055, M_CRACK, None, "crack", caps=False, verts=5); noshadow(o); CR_SMALL.append(o); p = q
    # long extension for the final strike, clipped to the pane
    for j in range(5):
        a2 = ang + random.uniform(-0.3, 0.3); q = p + V((math.cos(a2), 0, math.sin(a2))) * random.uniform(0.025, 0.045)
        q.x = min(max(q.x, 0.012), TX - 0.012); q.z = min(max(q.z, Z0 + 0.005), Z1 - 0.005)
        o = cyl_between(p, q, 0.0010, M_CRACK, None, "crack", caps=False, verts=5); noshadow(o); CR_BIG.append((j, o)); p = q
for rr in (0.012, 0.03):   # concentric ring cracks (final strike)
    pts_ = [V((IMP.x + rr * math.cos(a), YC, IMP.z + rr * math.sin(a) * 1.1)) for a in [i * 2 * math.pi / 14 for i in range(15)]]
    for a, b in zip(pts_, pts_[1:]):
        o = cyl_between(a, b, 0.0009, M_CRACK, None, "ring", caps=False, verts=5); noshadow(o); CR_BIG.append((1 if rr < 0.02 else 3, o))
SPK = sphere(IMP + V((0, -0.002, 0)), 0.006, M_SPARK, "spark", seg=12); noshadow(SPK)
BUB = sphere(IMP + V((0, 0.012, 0)), 1.0, M_BUB, "bubble", seg=20); noshadow(BUB)
# shards + spilled water (final strike)
SHARDS = []
for i in range(6):
    for j in range(5):
        x = 0.02 + i * 0.05 + random.uniform(-0.01, 0.01); z = Z0 + 0.03 + j * 0.08 + random.uniform(-0.01, 0.01)
        o = box((0, 0, 0), (random.uniform(0.03, 0.05), 0.005, random.uniform(0.04, 0.07)), M_GLASS, "shard"); o.visible_shadow = False
        SHARDS.append((o, V((x, -TY, z)), V((random.uniform(-0.3, 0.3), -random.uniform(0.5, 1.1), random.uniform(0.0, 0.6))), V((random.uniform(-9, 9), random.uniform(-9, 9), random.uniform(-9, 9)))))
SPILL = box((0.16, -0.30, 0.79), (0.30, 0.22, 0.02), M_WATER, "spill"); SPILL.visible_shadow = False
FALL = box((0.16, -0.225, 0.60), (0.28, 0.04, 0.40), M_WATER, "fall"); FALL.visible_shadow = False
DROPS = []
for k in range(14):
    d = sphere((0, 0, 0), random.uniform(0.006, 0.012), M_WATER, "drop", seg=10); noshadow(d)
    DROPS.append((d, V((random.uniform(0.03, 0.29), -TY, random.uniform(0.85, 1.1))), V((random.uniform(-0.2, 0.2), -random.uniform(0.6, 1.3), random.uniform(0.0, 0.8)))))
# ---------- your hand (first-person, enters from the bottom edge) ----------
HAND = empty("hand")
TIP = V((IMP.x, -TY - 0.016, IMP.z + 0.004))            # fingertip resting on the outer glass, right over the strike
K1 = TIP + V((0.004, -0.032, -0.012)); K2 = K1 + V((0.006, -0.030, -0.018))
cyl_between(TIP, K1, 0.0085, M_SKIN, HAND, "finger1", caps=True, verts=12)
cyl_between(K1, K2, 0.0092, M_SKIN, HAND, "finger2", caps=True, verts=12)
nail = sphere(TIP + V((0, -0.004, 0.006)), 1.0, M_NAIL, "nail", HAND, 10); nail.scale = (0.006, 0.008, 0.002)
palm = sphere(K2 + V((0.025, -0.045, -0.03)), 1.0, M_SKIN, "palm", HAND, 18); palm.scale = (0.042, 0.055, 0.024); palm.rotation_euler = (math.radians(35), 0, math.radians(-12))
for dx in (0.018, 0.034, 0.048):   # curled fingers
    b0 = K2 + V((dx, -0.012, -0.012))
    cyl_between(b0, b0 + V((0.004, 0.012, -0.03)), 0.0085, M_SKIN, HAND, "curl", caps=True, verts=10)
cyl_between((0.20, -0.36, 0.42), (K2.x + 0.03, K2.y - 0.07, K2.z - 0.05), 0.030, M_SKIN, HAND, "forearm", caps=True, verts=16)
cyl_between(TIP + V((-0.012, -0.02, -0.03)), K2 + V((-0.01, -0.03, -0.035)), 0.009, M_SKIN, HAND, "thumb", caps=True, verts=10)
def hand_off(t):
    """offset of the hand: 0 = touching; flinch after the hook strike; returns for the loop"""
    if t < H0 + 0.04: return V((0, 0, 0))
    if t < T_LOOP:
        u = clamp01((t - H0 - 0.04) / 0.30); return V((0.02, -0.10, -0.16)) * (u ** 0.7) + V((0, 0, -0.5)) * clamp01((t - 0.9) / 0.4)
    u = clamp01((t - T_LOOP) / 0.6); v = clamp01((t - 14.74) / 0.25)
    return V((0.02, -0.10, -0.30)) * (1 - smooth(u)) + V((0.02, -0.10, -0.16)) * (v ** 0.7)

# ---------- labels ----------
L_FISH = label("FISH", (-0.16, -TY - 0.0125, 1.185), 0.022, M_WHITE)
L_MANT = label("MANTIS SHRIMP", (0.16, -TY - 0.0125, 1.185), 0.022, M_AMB)
L_HIT1 = label("HIT 1 · CLUB", (0, 0, 0), 0.0042, M_AMB)
L_HIT2 = label("HIT 2 · BUBBLE", (0, 0, 0), 0.0042, M_WHITE)
TRACKED = ((L_HIT1, 12), (L_HIT2, 14))
# ---------- lights ----------
top = bpy.data.objects.new("top", bpy.data.lights.new("top", "AREA")); top.data.energy = 45; top.data.size = 0.6
top.data.color = (0.80, 0.92, 1.0); top.location = (0, -0.02, 1.45); S.collection.objects.link(top)
fill = bpy.data.objects.new("fill", bpy.data.lights.new("fill", "AREA")); fill.data.energy = 70; fill.data.size = 1.5
fill.data.color = (1.0, 0.88, 0.75); fill.location = (0.5, -1.7, 1.6); fill.rotation_euler = (math.radians(62), 0, math.radians(15)); S.collection.objects.link(fill)
FL = bpy.data.objects.new("flash", bpy.data.lights.new("flash", "POINT")); FL.data.color = (1.0, 0.95, 0.85); FL.data.shadow_soft_size = 0.01
FL.location = IMP + V((0, -0.03, 0.01)); S.collection.objects.link(FL)

for f in range(0, N + 1):
    t = f / FPS
    th = club_angle(t)
    for piv in ARMS:
        piv.rotation_euler = (math.radians(-th), 0, 0); piv.keyframe_insert("rotation_euler", frame=f)
    # motion ghosts on the fast strikes (L2 close-up)
    gon = any(x - 0.05 <= t < x + 0.01 for x in FAST[1:4])
    for k, gq in enumerate(GHOSTS):
        gq.location = club_world(TH_COCK + (TH_HIT - TH_COCK) * (k + 0.5) / 5); gq.keyframe_insert("location", frame=f); vis(gq, gon, f)
    spk = next((a for a, b in SPARKS if a <= t < b), None)
    vis(SPK, spk is not None, f, base=(1.0 + (1.2 if spk in (TCOL,) else 0),) * 3)
    FL.data.energy = (3.0 if spk == TCOL else 1.5) if spk is not None else 0; FL.data.keyframe_insert("energy", frame=f)
    # bubble: grows after HIT 1, collapses at TCOL (slow motion)
    if TH1 + 0.05 <= t < TCOL: r = 0.004 + 0.009 * smooth((t - TH1 - 0.05) / 0.9)
    elif TCOL <= t < TCOL + 0.10: r = 0.013 * (1 - (t - TCOL) / 0.10)
    else: r = 0.0
    BUB.scale = (max(r, 0.0001),) * 3; BUB.keyframe_insert("scale", frame=f)
    # cracks
    small = (H0 <= t < T_LOOP) or t >= 14.70
    for o in CR_SMALL: vis(o, small and t < TS, f)
    for j, o in CR_BIG: vis(o, TF + j * 0.05 <= t < TS, f)
    broken = TS <= t < T_LOOP
    vis(PANE_R, not broken, f, base=(1, 1, 1))
    ts = t - TS
    for o, p0, v0, w in SHARDS:
        if broken and ts < 1.2:
            pos = p0 + v0 * ts + V((0, 0, -4.9 * ts * ts)); pos.z = max(pos.z, 0.005)
            o.location = pos; o.rotation_euler = w * min(ts, 0.35); vis(o, True, f)
        else:
            o.location = p0; vis(o, False, f)
        o.keyframe_insert("location", frame=f); o.keyframe_insert("rotation_euler", frame=f)
    for d, p0, v0 in DROPS:
        if broken and ts < 0.9:
            pos = p0 + v0 * ts + V((0, 0, -4.9 * ts * ts)); pos.z = max(pos.z, 0.005); d.location = pos; vis(d, True, f)
        else:
            d.location = p0; vis(d, False, f)
        d.keyframe_insert("location", frame=f)
    lvl = 1.0 - 0.75 * smooth(ts / 1.1) if broken else 1.0
    WATER_R.scale = (1, 1, lvl); WATER_R.location = (0.16, 0, 0.845 + 0.135 * lvl); WATER_R.keyframe_insert("scale", frame=f); WATER_R.keyframe_insert("location", frame=f)
    fl_on = broken and ts < 1.3
    vis(FALL, fl_on, f, base=(1, 1, max(0.05, 1 - smooth((ts - 0.6) / 0.7))) if fl_on else (1, 1, 1))
    vis(SPILL, broken, f, base=(min(1, 0.3 + ts * 1.5), min(1, 0.2 + ts * 2.0), 1) if broken else (1, 1, 1))
    # fish: calm, never reacts (control)
    p = fish_pos(t); p2 = fish_pos(t + 0.05); FISH.location = p
    FISH.rotation_euler = (0, 0, math.atan2(p2.y - p.y, p2.x - p.x)); FISH.keyframe_insert("location", frame=f); FISH.keyframe_insert("rotation_euler", frame=f)
    # hand (E22)
    HAND.location = hand_off(t); HAND.keyframe_insert("location", frame=f)
    vis(HAND, t < 1.4 or t >= T_LOOP, f)
    # labels
    for lo in (L_FISH, L_MANT): vis(lo, t3 - 0.05 <= t < T_LOOP, f)
    L_HIT1.location = IMP + V((0.0, -0.012, 0.030)); vis(L_HIT1, TH1 <= t < TCOL, f)
    L_HIT2.location = IMP + V((0.0, -0.012, 0.030)); vis(L_HIT2, TCOL <= t < t6 - 0.05, f)
    for o, _ in TRACKED: o.keyframe_insert("location", frame=f)

# ---------- camera ----------
cam = bpy.data.objects.new("cam", bpy.data.cameras.new("cam")); S.collection.objects.link(cam); S.camera = cam
cam.data.sensor_fit = "VERTICAL"; cam.data.sensor_height = 24; cam.data.clip_end = 100; cam.data.clip_start = 0.01
tgt = empty("tgt"); c = cam.constraints.new("TRACK_TO"); c.target = tgt
c.track_axis = "TRACK_NEGATIVE_Z"; c.up_axis = "UP_Y"
def fixed(pa, ta, pb=None, tb=None):
    pb = pb or pa; tb = tb or ta
    return (V(pa), V(ta), V(pb), V(tb))
HOOK = fixed((0.09, -0.64, 1.10), (0.08, -0.08, 0.90), (0.09, -0.60, 1.09), (0.08, -0.08, 0.90))
SEG = [
    (0.0, t2 - 0.05, HOOK, 23, 23),
    (t2 - 0.05, t3 - 0.05, fixed((0.25, -0.44, 0.93), (0.15, -0.12, 0.885), (0.23, -0.41, 0.925), (0.15, -0.12, 0.885)), 32, 32),
    (t3 - 0.05, t4 - 0.05, fixed((0.10, -1.10, 1.00), (0.08, 0.0, 0.975), (0.10, -1.14, 1.00), (0.08, 0.0, 0.975)), 26, 26),
    (t4 - 0.05, t6 - 0.05, fixed((0.25, -0.40, 0.925), (0.16, -0.18, 0.885), (0.23, -0.37, 0.92), (0.16, -0.18, 0.885)), 36, 36),
    (t6 - 0.05, T_LOOP, fixed((0.10, -1.05, 1.02), (0.08, 0.0, 0.97), (0.10, -1.12, 1.03), (0.08, 0.0, 0.96)), 25, 25),
    (T_LOOP, DUR + 0.01, HOOK, 23, 23),
]
for f in range(0, N + 1):
    t = f / FPS
    seg = next((s for s in SEG if s[0] <= t < s[1]), SEG[-1])
    u = smooth((t - seg[0]) / (seg[1] - seg[0]))
    pa, ta, pb, tb = seg[2]; p = pa.lerp(pb, u); q = ta.lerp(tb, u)
    cam.location = p; cam.keyframe_insert("location", frame=f)
    tgt.location = q; tgt.keyframe_insert("location", frame=f)
    cam.data.lens = seg[3] + (seg[4] - seg[3]) * u; cam.data.keyframe_insert("lens", frame=f)

# ---------- L3 board (camera-locked): STRIKE sliver vs YOUR BLINK bar (50x) ----------
BOARD = empty("board", (0, -0.035, -0.5), cam)
bp = box((0, 0, -0.002), (0.240, 0.125, 0.002), M_BOARD, "boardbg", BOARD); noshadow(bp)
def ctext(body, loc, size, m):
    o = text(body, loc, (0, 0, 0), size, m, "LEFT", BOARD); o.data.font = FNT; noshadow(o); return o
X0 = -0.100
ctext("MANTIS STRIKE", (X0, 0.040, 0), 0.016, M_RED)
SBAR = box((X0 + 0.0017, 0.019, 0), (0.0034, 0.011, 0.002), M_RED, "sbar", BOARD); noshadow(SBAR)
ctext("YOUR BLINK", (X0, -0.006, 0), 0.016, M_WHITE)
BBAR = empty("bbar", (X0, -0.028, 0), BOARD)
bb_ = box((0.085, 0, 0), (0.17, 0.011, 0.002), M_WHITE, "bbar_m", BBAR); noshadow(bb_)
ctext("50× LONGER", (X0 + 0.105, -0.006, 0), 0.016, M_AMB)
for f in range(0, N + 1):
    t = f / FPS
    on = t3 + 0.05 <= t < t4 - 0.08
    vis(BOARD, on, f)
    BBAR.scale = (max(0.0001, smooth((t - t3 - 0.30) / 1.0)), 1, 1) if on else (0.0001, 1, 1); BBAR.keyframe_insert("scale", frame=f)
    SBAR.scale = (1, 1, 1) if t >= t3 + 0.30 else (0.0001,) * 3; SBAR.keyframe_insert("scale", frame=f)

M_PLATEL = mat("lplate", (0.02, 0.02, 0.03), 0.6)
for o, nch in TRACKED:
    o.rotation_euler = (0, 0, 0); cc = o.constraints.new("TRACK_TO"); cc.target = cam
    cc.track_axis = "TRACK_Z"; cc.up_axis = "UP_Y"
    sz = o.data.size; w = nch * sz * 0.72 + sz * 0.5
    bpy.ops.mesh.primitive_plane_add(size=1); pl = bpy.context.object; pl.name = o.name + "_bg"
    pl.data.materials.append(M_PLATEL); noshadow(pl); pl.visible_glossy = False
    for v in pl.data.vertices: v.co.x = v.co.x * w; v.co.y = v.co.y * sz * 1.35; v.co.z = -0.002
    pl.parent = o
json.dump({"t_loop": T_LOOP, "t_card": tc, "cuts": [s[0] for s in SEG[1:]], "fast_strikes": FAST, "hit1": TH1, "collapse": TCOL,
           "final_strike": TF, "shatter": TS}, open("/home/claude/reel/beats.json", "w"), indent=1)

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
