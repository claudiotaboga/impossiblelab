"""The Impossible Lab #24 - lightning hits your car: it is not the tyres (EXPLORE X1 myth-buster, lane C).
Usage: python3 scene.py [start end [step]] | [f1,f2,...] | [f]  [--force]   (no args = all frames)
"""
import bpy, addon_utils, math, random, sys, os, json, time
from mathutils import Vector
from config import FPS, FRAMES as N, DUR

random.seed(24)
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


# ================= episode 24: lightning hits your car — it's not the tyres (EXPLORE X1 myth-buster) =================
# Hook (t = 0): a bolt is already hitting the roof of a red hard-top car on a wet road at dusk; blue current lines race
# over the roof, down the pillars and the sides to the ground; labels "METAL ✓" over the roof, "TYRES ✗" at a tyre.
# L2: low wide, the whole bolt from the storm cloud to the car, second return stroke. L3: camera tilts up the bolt
# ("KILOMETRES OF AIR"), then a tyre close-up "RUBBER ✗". L4: elevated 3/4, current spreads over the metal shell around
# the seated mannequin ("METAL SHELL"). L5: side close-up through the window: mannequin, hands in lap ("HANDS IN LAP ✓").
# L6/L7: low on the rear tyre: an arc jumps from the rim to the road, the tyre blows ("TYRE BLOWN"), rubber chunks + smoke.
# After the card: hook framing, the bolt hits again at 14.7 s (loop).
M_ROAD = noise_mat("road", (0.025, 0.027, 0.03), (0.06, 0.062, 0.068), 6.0, 0.28)
M_GRASS = noise_mat("grass", (0.03, 0.07, 0.03), (0.06, 0.12, 0.05), 2.0, 0.9)
M_LINE = mat("line", (0.85, 0.85, 0.80), 0.5)
M_PAINT = mat("paint", (0.50, 0.035, 0.03), 0.28, 0.55)
M_CHROME = mat("chrome", (0.75, 0.76, 0.78), 0.2, 0.9)
M_TYRE = mat("tyre", (0.025, 0.025, 0.028), 0.75)
M_DARK = mat("int", (0.03, 0.03, 0.035), 0.8)
M_MANN = mat("mann", (0.78, 0.74, 0.68), 0.6)
M_GLASS = liquid("glass", (0.62, 0.70, 0.80), (0.75, 0.82, 0.90), 0.04)
M_BOLT = mat("bolt", (0.75, 0.85, 1.0), 0.4, 0, (0.70, 0.82, 1.0), 9.0)
M_CUR = mat("cur", (0.45, 0.70, 1.0), 0.4, 0, (0.40, 0.68, 1.0), 6.0)
M_ARC = mat("arc", (0.85, 0.90, 1.0), 0.4, 0, (0.80, 0.88, 1.0), 10.0)
M_CLOUD = noise_mat("cloud", (0.16, 0.17, 0.21), (0.30, 0.32, 0.38), 0.05, 1.0)
M_SMOKE = mat("smoke", (0.22, 0.22, 0.23), 1.0)
bc = bsdf(M_CLOUD); M_CLOUD.node_tree.links.new(M_CLOUD.node_tree.nodes["Color Ramp"].outputs[0], bc.inputs["Emission Color"]); bc.inputs["Emission Strength"].default_value = 0.35
M_WHITE = mat("lblw", (1, 1, 1), 0.4, 0, (1, 1, 1), 3.0)
M_AMB = mat("lbla", (1.0, 0.55, 0.08), 0.4, 0, (1.0, 0.5, 0.06), 3.0)
M_RED = mat("redl", (0.9, 0.04, 0.02), 0.4, 0, (1.0, 0.06, 0.03), 3.0)
M_GRN = mat("grnl", (0.05, 0.8, 0.15), 0.4, 0, (0.08, 1.0, 0.25), 2.4)
M_HEAD = mat("headl", (1.0, 0.95, 0.8), 0.3, 0, (1.0, 0.92, 0.75), 4.0)
M_TAIL = mat("taill", (0.8, 0.02, 0.02), 0.3, 0, (1.0, 0.05, 0.03), 3.0)

world = bpy.data.worlds.new("w"); S.world = world; world.use_nodes = True
S.view_settings.exposure = 0.0
WBG = world.node_tree.nodes["Background"]; WBG.inputs[0].default_value = (0.10, 0.13, 0.19, 1)
WB0 = 0.55

# ---------- timing ----------
t2, t3, t4, t5, t6, t7 = (L[i]["start"] for i in range(2, 8))
tc = CARD_START
T_LOOP = tc + 0.25
T3B = t3 + 1.35                      # L3 second half: tyre close-up ("Rubber is nothing")
TB = t7 + 0.55                       # arc + tyre blow
STROKES = [(0.0, 0.30), (0.40, 0.62), (t2 + 0.10, t2 + 0.34), (t2 + 0.44, t2 + 0.70), (14.70, DUR + 1)]   # real return strokes (flash)
BOLT_ON = STROKES + [(t2 + 0.70, T3B - 0.05)]   # L2 + L3: bolt held on screen (no flash) so the viewer can follow it
def bolt_on(t): return any(a <= t < b for a, b in BOLT_ON)
def stroke(t): return any(a <= t < b for a, b in STROKES)
def clamp01(x): return max(0.0, min(1.0, x))
def cur_prog(t):
    """current spreading over the shell: 0..1, None = hidden"""
    if t < 0.92: return clamp01((t + 0.04) / 0.30) if (t < 0.30 or 0.40 <= t) else 1.0
    if t4 - 0.05 <= t < t5 - 0.05: return clamp01((t - t4 - 0.10) / 1.5)
    if t >= 14.70: return clamp01((t - 14.70) / 0.25)
    return None

# ---------- ground ----------
bpy.ops.mesh.primitive_plane_add(size=1, location=(0, 0, 0)); g = bpy.context.object; g.scale = (2000, 2000, 1); link(g, M_GRASS)
box((0, 0, 0.004), (2000, 8.0, 0.008), M_ROAD, "road")
for k in range(-60, 61):
    box((k * 6.0, 2.0, 0.009), (3.0, 0.12, 0.004), M_LINE, "dash")
box((0, -3.9, 0.009), (2000, 0.12, 0.004), M_LINE, "edge")
for k in range(-30, 31):   # roadside posts
    cyl((k * 25.0 + 7, -5.0, 0.5), 0.05, 1.0, M_LINE, "post", verts=8)
# storm cloud
for k in range(26):
    cx, cy = random.uniform(-150, 120), random.uniform(-40, 260)
    s = sphere((cx, cy, random.uniform(88, 100)), 1.0, M_CLOUD, "cloud", seg=16); s.scale = (random.uniform(35, 60), random.uniform(25, 45), random.uniform(6, 10))
    noshadow(s)

# ---------- car (forward = +x; near side = -y) ----------
CAR = empty("car")
XW, YW, RW = 1.35, 0.80, 0.33
box((0, 0, 0.625), (4.3, 1.76, 0.65), M_PAINT, "body", CAR)
box((1.55, 0, 0.955), (1.2, 1.70, 0.02), M_PAINT, "hood", CAR)
box((0, 0, 1.475), (1.70, 1.52, 0.05), M_PAINT, "roof", CAR)
PIL = []
for sx in (-1, 1):
    for sy in (-1, 1):
        PIL.append(cyl_between((sx * 1.12, sy * 0.80, 0.95), (sx * 0.84, sy * 0.75, 1.46), 0.045, M_PAINT, CAR, "pillar", caps=False, verts=8))
# glass (side + front + rear panes)
for sy in (-1, 1):
    bpy.ops.mesh.primitive_plane_add(size=1); p = bpy.context.object; p.name = "side_glass"
    p.data.vertices[0].co = (-1.10, 0, 0.97); p.data.vertices[1].co = (1.10, 0, 0.97)
    p.data.vertices[2].co = (-0.83, 0, 1.45); p.data.vertices[3].co = (0.83, 0, 1.45)
    p.location = (0, sy * 0.775, 0); link(p, M_GLASS, CAR); p.visible_shadow = False
for sx in (-1, 1):
    bpy.ops.mesh.primitive_plane_add(size=1); p = bpy.context.object; p.name = "wind"
    p.data.vertices[0].co = (sx * 1.12, -0.78, 0.97); p.data.vertices[1].co = (sx * 1.12, 0.78, 0.97)
    p.data.vertices[2].co = (sx * 0.84, -0.73, 1.45); p.data.vertices[3].co = (sx * 0.84, 0.73, 1.45)
    link(p, M_GLASS, CAR); p.visible_shadow = False
box((0, -0.79, 0.955), (2.3, 0.04, 0.03), M_CHROME, "beltL", CAR); box((0, 0.79, 0.955), (2.3, 0.04, 0.03), M_CHROME, "beltR", CAR)
box((0.2, -0.886, 0.62), (0.02, 0.005, 0.5), M_DARK, "doorgap", CAR)
box((0.55, -0.89, 0.80), (0.16, 0.03, 0.04), M_CHROME, "handle", CAR)
for sy in (-1, 1):
    box((2.151, sy * 0.62, 0.78), (0.02, 0.34, 0.12), M_HEAD, "headlight", CAR)
    box((-2.151, sy * 0.62, 0.80), (0.02, 0.34, 0.10), M_TAIL, "taillight", CAR)
box((2.16, 0, 0.42), (0.04, 1.6, 0.14), M_DARK, "bumperF", CAR); box((-2.16, 0, 0.42), (0.04, 1.6, 0.14), M_DARK, "bumperR", CAR)
box((0.1, 0, 0.32), (4.0, 1.6, 0.04), M_DARK, "floor", CAR)
# interior: seats, steering wheel, mannequin (hands in lap the whole time)
for sy in (-0.38, 0.38):
    box((-0.05, sy, 0.62), (0.50, 0.50, 0.12), M_DARK, "seat", CAR)
    box((-0.32, sy, 0.95), (0.10, 0.48, 0.65), M_DARK, "seatback", CAR)
bpy.ops.mesh.primitive_torus_add(major_radius=0.17, minor_radius=0.022, location=(0.62, -0.38, 1.02), rotation=(0, math.radians(70), 0))
link(bpy.context.object, M_DARK, CAR)
MY = -0.38
tor = sphere((-0.12, MY, 0.95), 1.0, M_MANN, "torso", CAR, 20); tor.scale = (0.12, 0.19, 0.26)
sphere((-0.10, MY, 1.30), 0.105, M_MANN, "head", CAR, 18)
cyl_between((-0.11, MY, 1.15), (-0.11, MY, 1.21), 0.04, M_MANN, CAR, "neck")
for sy in (-1, 1):
    y = MY + sy * 0.19
    cyl_between((-0.10, y, 1.12), (0.08, y, 0.86), 0.04, M_MANN, CAR, "uarm")
    cyl_between((0.08, y, 0.86), (0.30, MY + sy * 0.07, 0.76), 0.035, M_MANN, CAR, "farm")
    yl = MY + sy * 0.09
    cyl_between((-0.05, yl, 0.72), (0.40, yl, 0.74), 0.06, M_MANN, CAR, "thigh")
    cyl_between((0.40, yl, 0.74), (0.55, yl, 0.38), 0.05, M_MANN, CAR, "shin")
# wheels: tyre + rim; WB = the rear near-side tyre that blows (own object, not parented)
WHEELS = {}
for sx in (-1, 1):
    for sy in (-1, 1):
        par = None if (sx, sy) == (-1, -1) else CAR
        ty = cyl((sx * XW, sy * YW, RW), RW, 0.22, M_TYRE, f"tyre{sx}{sy}", rot=(math.radians(90), 0, 0), verts=32, parent=par)
        rim = cyl((sx * XW, sy * (YW + 0.005), RW), 0.19, 0.225, M_CHROME, "rim", rot=(math.radians(90), 0, 0), verts=24, parent=par)
        WHEELS[(sx, sy)] = (ty, rim)
TB_TYRE, TB_RIM = WHEELS[(-1, -1)]

# ---------- lights ----------
sun = bpy.data.objects.new("moon", bpy.data.lights.new("moon", "SUN")); sun.data.energy = 0.7; sun.data.color = (0.75, 0.85, 1.0)
sun.data.angle = math.radians(8); sun.rotation_euler = (math.radians(55), 0, math.radians(-30)); S.collection.objects.link(sun)
fill = bpy.data.objects.new("fill", bpy.data.lights.new("fill", "AREA")); fill.data.energy = 350; fill.data.size = 6
fill.data.color = (0.8, 0.85, 1.0); fill.location = (4, -6, 5); fill.rotation_euler = (math.radians(50), 0, math.radians(35)); S.collection.objects.link(fill)
FL = bpy.data.objects.new("flash", bpy.data.lights.new("flash", "POINT")); FL.data.color = (0.75, 0.85, 1.0); FL.data.shadow_soft_size = 0.5
FL.location = (0.3, -0.5, 4.5); S.collection.objects.link(FL)
AL = bpy.data.objects.new("arcl", bpy.data.lights.new("arcl", "POINT")); AL.data.color = (0.8, 0.88, 1.0); AL.data.shadow_soft_size = 0.1
AL.location = (-XW, -YW - 0.35, 0.25); S.collection.objects.link(AL)

# ---------- bolt ----------
BOLT = empty("bolt")
pts = [V((0.0, -0.1, 1.50)), V((0.05, -0.1, 3.2))]
z = 3.2; x, y = 0.05, -0.1
while z < 92:
    z += random.uniform(3.0, 6.5); x += random.uniform(-2.4, 1.2) - 0.25; y += random.uniform(-1.0, 2.0) + 0.6
    pts.append(V((x, y, z)))
for a, b in zip(pts, pts[1:]):
    r = 0.07 if a.z < 30 else 0.11
    cyl_between(a, b, r, M_BOLT, BOLT, "seg", caps=True, verts=8)
for k0, n_br in ((6, 4), (11, 5), (15, 3)):
    p = pts[k0].copy(); dirx = random.choice((-1, 1))
    for _ in range(n_br):
        q = p + V((dirx * random.uniform(1.5, 3.5), random.uniform(-1.5, 1.5), -random.uniform(1.5, 3.5)))
        cyl_between(p, q, 0.045, M_BOLT, BOLT, "branch", caps=True, verts=6); p = q
for o in BOLT.children: noshadow(o)

# ---------- current paths over the shell ----------
def poly(points, r, m, name):
    segs = []; tot = sum((V(b) - V(a)).length for a, b in zip(points, points[1:])); acc = 0
    for a, b in zip(points, points[1:]):
        ln = (V(b) - V(a)).length
        o = cyl_between(a, b, r, m, None, name, caps=False, verts=6); noshadow(o)
        segs.append((acc / tot, o)); acc += ln
    return segs
CUR = []
R0 = (0.0, -0.1, 1.51)
for sx in (-1, 1):
    for sy in (-1, 1):
        ys = sy * 0.905
        path = [R0, (sx * 0.80, sy * 0.70, 1.51), (sx * 0.86, sy * 0.785, 1.46), (sx * 1.14, sy * 0.825, 0.95),
                (sx * 1.14, sy * 0.89, 0.93), (sx * (XW + 0.15), ys, 0.72), (sx * XW, sy * 0.93, RW + 0.05), (sx * (XW - 0.03), sy * 0.93, 0.02)]
        CUR += poly(path, 0.024, M_CUR, "cur")
GRING = []
for sx in (-1, 1):
    for sy in (-1, 1):
        bpy.ops.mesh.primitive_torus_add(major_radius=0.35, minor_radius=0.025, location=(sx * XW, sy * 0.93, 0.02))
        o = link(bpy.context.object, M_CUR); noshadow(o); GRING.append(o)
# arc from the rear rim to the road (L7)
ARC = poly([(-XW + 0.05, -0.93, RW), (-XW - 0.10, -1.00, 0.24), (-XW + 0.06, -1.05, 0.14), (-XW - 0.08, -1.08, 0.06), (-XW + 0.02, -1.10, 0.005)], 0.03, M_ARC, "arc")
CHUNKS = []
for k in range(14):
    o = box((0, 0, 0), (random.uniform(0.04, 0.09), random.uniform(0.03, 0.07), random.uniform(0.02, 0.04)), M_TYRE, "chunk")
    ang = random.uniform(0, 2 * math.pi)
    CHUNKS.append((o, V((random.uniform(-1.6, 1.6), -random.uniform(1.0, 3.0), random.uniform(1.5, 3.5))), V((random.uniform(-8, 8), random.uniform(-8, 8), random.uniform(-8, 8)))))
SMOKE = []
for k in range(7):
    s = sphere((0, 0, 0), 1.0, M_SMOKE, "smoke", seg=12); noshadow(s)
    SMOKE.append((s, V((-XW + random.uniform(-0.3, 0.3), -1.0 - random.uniform(0, 0.4), 0.2)), random.uniform(0.0, 0.5), random.uniform(0.16, 0.30)))

# ---------- labels ----------
L_METAL = label("METAL ✓", (0, 0, 0), 0.34, M_GRN)
L_TYRE = label("TYRES ✗", (0, 0, 0), 0.30, M_RED)
L_AIR = label("KILOMETRES OF AIR", (0, 0, 0), 2.2, M_WHITE)
L_RUB = label("RUBBER ✗", (0, 0, 0), 0.13, M_RED)
L_SHELL = label("METAL SHELL", (0, 0, 0), 0.30, M_AMB)
L_LAP = label("HANDS IN LAP ✓", (0, 0, 0), 0.085, M_GRN)
L_BLOWN = label("TYRE BLOWN", (0, 0, 0), 0.16, M_RED)
LABELS = ((L_METAL, 7), (L_TYRE, 7), (L_AIR, 17), (L_RUB, 8), (L_SHELL, 11), (L_LAP, 14), (L_BLOWN, 10))

for f in range(0, N + 1):
    t = f / FPS
    on = bolt_on(t)
    vis(BOLT, on, f)
    hard = stroke(t)
    FL.data.energy = (4500 if hard else (600 if on else 0)); FL.data.keyframe_insert("energy", frame=f)
    WBG.inputs[1].default_value = WB0 * (3.5 if hard else 1.0); WBG.inputs[1].keyframe_insert("default_value", frame=f)
    p = cur_prog(t)
    for frac, o in CUR: vis(o, p is not None and p >= frac and not (0.30 <= t < 0.40), f)
    for o in GRING:
        sh = p is not None and p >= 0.98 and not (0.30 <= t < 0.40)
        o.scale = (1, 1, 1) if sh else (0.0001,) * 3; o.keyframe_insert("scale", frame=f)
    # L7 arc + blow-out
    arc_on = TB <= t < TB + 0.32 and (int(t * 24) % 3 != 2)
    for frac, o in ARC: vis(o, arc_on, f)
    AL.data.energy = 300 if arc_on else 0; AL.data.keyframe_insert("energy", frame=f)
    blown = TB + 0.20 <= t < T_LOOP
    TB_TYRE.scale = (1.06, 0.62, 1.0) if blown else (1, 1, 1); TB_TYRE.location = (-XW, -YW, RW * (0.62 if blown else 1))
    TB_TYRE.keyframe_insert("scale", frame=f); TB_TYRE.keyframe_insert("location", frame=f)
    TB_RIM.location = (-XW, -(YW + 0.005), RW - (0.12 if blown else 0)); TB_RIM.keyframe_insert("location", frame=f)
    CAR.rotation_euler = (0.07 if blown else 0, -0.035 if blown else 0, 0); CAR.location = (0, 0, -0.02 if blown else 0)
    CAR.keyframe_insert("rotation_euler", frame=f); CAR.keyframe_insert("location", frame=f)
    tt = t - (TB + 0.20)
    for o, v0, w in CHUNKS:
        if 0 <= tt < 1.0 and t < T_LOOP:
            pos = V((-XW, -1.0, 0.2)) + v0 * tt + V((0, 0, -4.9 * tt * tt))
            if pos.z < 0.02: pos.z = 0.02
            o.location = pos; o.rotation_euler = w * tt; vis(o, True, f)
        else:
            vis(o, False, f)
        o.keyframe_insert("location", frame=f); o.keyframe_insert("rotation_euler", frame=f)
    for s, p0, d0, rr in SMOKE:
        u = t - (TB + 0.25 + d0)
        if 0 <= u and t < T_LOOP:
            k = min(1.0, u / 0.9); s.location = p0 + V((0, -0.2 * u, 0.5 * u)); s.scale = (rr * (0.3 + k),) * 3
        else:
            s.location = p0; s.scale = (0.0001,) * 3
        s.keyframe_insert("location", frame=f); s.keyframe_insert("scale", frame=f)
    # labels
    L_METAL.location = (0.0, -0.3, 2.05); vis(L_METAL, t < t2 - 0.05, f)
    L_TYRE.location = (XW + 0.2, -1.25, 0.95); vis(L_TYRE, t < t2 - 0.05, f)
    L_AIR.location = (pts[9].x + 4.5, pts[9].y - 2, pts[9].z); vis(L_AIR, t3 + 0.25 <= t < T3B - 0.05, f)
    L_RUB.location = (XW + 0.05, -1.10, 0.86); vis(L_RUB, T3B + 0.1 <= t < t4 - 0.05, f)
    L_SHELL.location = (0.0, -0.2, 2.05); vis(L_SHELL, t4 + 0.3 <= t < t5 - 0.05, f)
    L_LAP.location = (0.25, -1.0, 0.88); vis(L_LAP, t5 + 0.15 <= t < t6 - 0.05, f)
    L_BLOWN.location = (-XW - 0.1, -1.25, 0.95); vis(L_BLOWN, TB + 0.30 <= t < T_LOOP, f)
    for o, _ in LABELS: o.keyframe_insert("location", frame=f)

# ---------- camera ----------
cam = bpy.data.objects.new("cam", bpy.data.cameras.new("cam")); S.collection.objects.link(cam); S.camera = cam
cam.data.sensor_fit = "VERTICAL"; cam.data.sensor_height = 24; cam.data.clip_end = 3000; cam.data.clip_start = 0.02
tgt = empty("tgt"); c = cam.constraints.new("TRACK_TO"); c.target = tgt
c.track_axis = "TRACK_NEGATIVE_Z"; c.up_axis = "UP_Y"
def fixed(pa, ta, pb=None, tb=None):
    pb = pb or pa; tb = tb or ta
    return (V(pa), V(ta), V(pb), V(tb))
HOOK = fixed((6.4, -7.6, 3.0), (0.0, 0.0, 0.75), (6.0, -7.1, 2.9), (0.0, 0.0, 0.75))
SEG = [
    (0.0, t2 - 0.05, HOOK, 24, 24),
    (t2 - 0.05, t3 - 0.05, fixed((22, -34, 1.6), (-2, 6, 19), (20, -32, 1.6), (-2, 6, 21)), 16, 16),
    (t3 - 0.05, T3B - 0.05, fixed((16, -24, 2.0), (0, 0, 6), (16, -24, 2.0), (-4, 6, 48)), 20, 20),
    (T3B - 0.05, t4 - 0.05, fixed((XW + 1.1, -3.0, 0.75), (XW, -0.8, 0.62), (XW + 0.9, -2.7, 0.70), (XW, -0.8, 0.62)), 28, 28),
    (t4 - 0.05, t5 - 0.05, fixed((-6.0, -6.2, 4.4), (0.0, 0.0, 0.55), (-4.8, -7.0, 3.9), (0.0, 0.0, 0.55)), 26, 26),
    (t5 - 0.05, t6 - 0.05, fixed((0.7, -2.7, 1.85), (0.10, -0.35, 0.80), (0.6, -2.5, 1.80), (0.10, -0.35, 0.80)), 28, 28),
    (t6 - 0.05, T_LOOP, fixed((-3.6, -3.9, 0.85), (-XW, -0.8, 0.45), (-3.9, -4.3, 0.95), (-XW, -0.8, 0.45)), 26, 26),
    (T_LOOP, DUR + 0.01, HOOK, 24, 24),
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
for o, nch in LABELS:
    o.rotation_euler = (0, 0, 0); cc = o.constraints.new("TRACK_TO"); cc.target = cam
    cc.track_axis = "TRACK_Z"; cc.up_axis = "UP_Y"
    sz = o.data.size; w = nch * sz * 0.72 + sz * 0.5
    bpy.ops.mesh.primitive_plane_add(size=1); pl = bpy.context.object; pl.name = o.name + "_bg"
    pl.data.materials.append(M_PLATEL); noshadow(pl); pl.visible_glossy = False
    for v in pl.data.vertices: v.co.x = v.co.x * w; v.co.y = v.co.y * sz * 1.35; v.co.z = -0.012
    pl.parent = o
json.dump({"t_loop": T_LOOP, "t_card": tc, "cuts": [s[0] for s in SEG[1:]], "bolt_on": BOLT_ON, "strokes": STROKES, "t3b": T3B, "tyre_blow": TB},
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
