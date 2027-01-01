"""The Impossible Lab #58 - salty water melts ice slower (Playbook v5 answer-first, B3, HYBRID slot)
Frames 0-47 and the loop tail come from the realistic Higgsfield hook clip (two glasses, tap cube almost gone, salt cube still big);
this Blender scene renders the explanation (frames 48-349): GLASSES set (origin) TAP (left) vs SALT (right) with blue-dyed ice,
tap meltwater sinking in blue streams + warm orange water rising (convection); salt meltwater stays as a blue lid on top;
ROAD set (x=100): salt grains on an icy road melt holes into the ice (kicker).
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

# ======================= TIL-58: ice in salt water vs tap water =======================
M_GLASSW = liquid("tapw", (0.80, 0.92, 1.0), (0.85, 0.95, 1.0), 0.16)
M_SALTW = liquid("saltw", (0.86, 0.95, 0.98), (0.90, 0.97, 1.0), 0.16)
M_ICE = mat("ice", (0.30, 0.55, 1.0), 0.12, 0, (0.25, 0.5, 1.0), 0.8)
M_DYE = mat("dye", (0.0, 0.12, 0.85), 0.3, 0, (0.0, 0.14, 1.0), 0.9)
M_LID = mat("lid", (0.0, 0.18, 0.95), 0.3, 0, (0.0, 0.2, 1.0), 0.7)
M_WARM = mat("warm", (1.0, 0.35, 0.05), 0.4, 0, (1.0, 0.22, 0.0), 1.0)
M_COUNTER = noise_mat("counter", (0.30, 0.18, 0.09), (0.42, 0.26, 0.13), 3.0, 0.45)
M_WALL = mat("wall", (0.07, 0.10, 0.16), 0.9)
M_ROAD = noise_mat("road", (0.05, 0.05, 0.06), (0.13, 0.13, 0.14), 18.0, 0.85)
M_WET = mat("wet", (0.02, 0.025, 0.03), 0.08)
M_RICE = mat("roadice", (0.78, 0.88, 0.97), 0.25, 0, (0.6, 0.75, 0.95), 0.15)
M_GRAIN = mat("grain", (0.97, 0.97, 0.95), 0.35)
M_LINE = mat("rline", (0.95, 0.80, 0.15), 0.6)
def ease(x): x = max(0.0, min(1.0, x)); return 1 - (1 - x) ** 3
t2, t3, t4, t5, t6 = (L[i]["start"] for i in range(2, 7))
tc = CARD_START
T_LOOP = DUR - 0.42
F_A, F_B = int(round(t2 * FPS)), int(T_LOOP * FPS) - 1     # Blender window; the rest is the realistic clip

# ---------- GLASSES set ----------
bpy.ops.mesh.primitive_plane_add(size=60, location=(0, 0, -0.1)); link(bpy.context.object, M_COUNTER)
box((0, 1.6, 2.0), (8, 0.1, 5), M_WALL, "wall")
GR, GH, WL = 0.30, 0.90, 0.78       # glass radius, height, water level
XT, XS = -0.42, 0.42
for gx, wm in ((XT, M_GLASSW), (XS, M_SALTW)):
    bpy.ops.mesh.primitive_cylinder_add(vertices=48, radius=GR - 0.01, depth=WL, location=(gx, 0, WL / 2))
    o = bpy.context.object; bpy.ops.object.shade_smooth(); link(o, wm); noshadow(o)
    bpy.ops.mesh.primitive_torus_add(major_radius=GR, minor_radius=0.012, location=(gx, 0, GH)); link(bpy.context.object, M_RIM)
    bpy.ops.mesh.primitive_cylinder_add(vertices=48, radius=GR + 0.005, depth=0.04, location=(gx, 0, 0.0)); link(bpy.context.object, M_RIM)
    for s in (-1, 1):   # glass edges
        noshadow(box((gx + s * GR, -0.0, GH / 2), (0.012, 0.012, GH), M_RIM, "edge"))
LBL = [text("TAP", (XT, -0.4, 1.12), TR, 0.14, M_LBLB), text("SALT", (XS, -0.4, 1.12), TR, 0.14, M_LBL)]
ICE_T = box((0, 0, 0), (0.2, 0.2, 0.2), M_ICE, "iceT")
ICE_S = box((0, 0, 0), (0.2, 0.2, 0.2), M_ICE, "iceS")
# tap: blue drops sink from the cube to a growing blue pool at the bottom; warm orange blobs rise along the walls
random.seed(58)
DROPS = [(sphere((0, 0, -20), 0.022, M_DYE, "drop", seg=10), random.uniform(0, 1), random.uniform(-0.07, 0.07)) for _ in range(22)]

bpy.ops.mesh.primitive_cylinder_add(vertices=40, radius=GR - 0.03, depth=1.0, location=(XT, 0, 0.02)); POOL_T = link(bpy.context.object, M_DYE)
WARM = [(sphere((0, 0, -20), 0.03, M_WARM, "warm", seg=10), random.uniform(0, 1), s) for s in (-1, 1) for _ in range(5)]
# salt: the blue lid stays at the top around the cube
bpy.ops.mesh.primitive_cylinder_add(vertices=40, radius=GR - 0.03, depth=1.0, location=(XS, 0, WL - 0.04)); LID = link(bpy.context.object, M_LID)
TIMER = [text("≈ 10 MIN", (XT, -0.4, 0.99), TR, 0.09, M_LBLB), text("≈ 2× LONGER", (XS, -0.4, 0.99), TR, 0.09, M_LBL)]
ARROW_T = text("COLD SINKS", (XT, -0.36, 0.42), TR, 0.075, M_LBLB)
ARROW_S = text("COLD LID", (XS, -0.36, WL - 0.2), TR, 0.075, M_LBL)
for o in (ARROW_T, ARROW_S): noshadow(o)

# ---------- ROAD set (x = 100) ----------
RX = 100.0
box((RX, 0, -0.05), (4, 3, 0.1), M_ROAD, "road")
box((RX, 0.9, 0.002), (3.6, 0.08, 0.004), M_LINE, "line")
ICEP, GRAINS = [], []
random.seed(7)
for i in range(5):
    for j in range(4):
        x, y = RX - 1.0 + i * 0.5, -0.6 + j * 0.42
        p = box((0, 0, 0), (0.46, 0.38, 0.04), M_RICE, "rice"); p.location = (x, y, 0.02); ICEP.append((p, V((x, y, 0.02)), (i + j) % 2 == 0))
        if (i + j) % 2 == 0:
            for k in range(3):
                g = box((0, 0, 0), (0.035, 0.035, 0.035), M_GRAIN, "grain")
                GRAINS.append((g, V((x + random.uniform(-0.1, 0.1), y + random.uniform(-0.08, 0.08), 0.06)), random.uniform(0, 0.35)))
WET = []
for (p, c, salted) in ICEP:
    if salted:
        bpy.ops.mesh.primitive_cylinder_add(vertices=24, radius=0.2, depth=0.004, location=(c.x, c.y, 0.004)); WET.append(link(bpy.context.object, M_WET))
RLBL = text("SALT + ROAD ICE", (RX, -0.2, 1.05), TR, 0.12, M_LBL)
fl = bpy.data.objects.new("fl1", bpy.data.lights.new("fl1", "AREA")); fl.data.energy = 600; fl.data.size = 4
fl.location = (RX, -3, 3.5); fl.rotation_euler = (math.radians(45), 0, 0); S.collection.objects.link(fl)

def mode_of(t):
    if t < t6 - 0.05: return "glass"
    return "road"

for f in range(0, N + 1):
    t = f / FPS; m = mode_of(t)
    # tap cube: 1.0 -> 0.12 by t4; salt cube: 1.0 -> 0.82
    kt = 1 - 0.88 * ease((t - t2 + 0.3) / (t4 - t2 + 0.3)); ks = 1 - 0.18 * ease((t - t2) / (t6 - t2))
    ICE_T.scale = (kt, kt, kt); ICE_S.scale = (ks, ks, ks)
    ICE_T.location = (XT, 0, WL - 0.072 * kt); ICE_S.location = (XS, 0, WL - 0.072 * ks)
    for o in (ICE_T, ICE_S): o.keyframe_insert("scale", frame=f); o.keyframe_insert("location", frame=f)
    # sinking drops (tap): loop of 1.3 s, from the cube bottom to the pool
    for (d, ph, dx) in DROPS:
        on = m == "glass" and t2 <= t < t6
        u = ((t * 0.75 + ph) % 1.0)
        z = WL - 0.12 - (WL - 0.14) * u ** 1.4
        d.location = (XT + dx * (1 + 0.6 * u), -0.02, z) if on else (0, 0, -20); d.keyframe_insert("location", frame=f)
    pool = 0.01 + 0.13 * ease((t - t2) / (t4 - t2))
    POOL_T.scale = (1, 1, pool); POOL_T.location = (XT, 0, 0.01 + pool / 2)
    POOL_T.keyframe_insert("scale", frame=f); POOL_T.location = (XT, 0, 0.012 + pool / 2); POOL_T.keyframe_insert("location", frame=f)
    for (w, ph, s) in WARM:
        on = m == "glass" and t3 - 0.1 <= t < t6
        u = ((t * 0.55 + ph) % 1.0)
        w.location = (XT + s * (GR - 0.07), -0.05, 0.08 + (WL - 0.25) * u) if on else (0, 0, -20); w.keyframe_insert("location", frame=f)
    lid = 0.02 + 0.07 * ease((t - t2) / (t4 - t2))
    LID.scale = (1, 1, lid); LID.location = (XS, 0, WL - 0.005 - lid / 2)
    LID.keyframe_insert("scale", frame=f); LID.keyframe_insert("location", frame=f)
    close = t3 + 0.1 <= t < t5 + 0.6          # close-ups: top labels would sit in the title band
    for o in LBL: vis(o, not close, f)
    vis(ARROW_T, t3 + 0.2 <= t < t4, f); vis(ARROW_S, t4 + 0.3 <= t < t6, f)
    vis(TIMER[0], t2 + 0.9 <= t < t6 and not close, f); vis(TIMER[1], t5 + 0.5 <= t < t6, f)
    # road: grains drop, salted tiles melt into wet patches
    for (g, pos, dl) in GRAINS:
        td = t6 + 0.25 + dl
        z = pos.z + max(0.0, 1.0 - 4.9 * max(0.0, t - td + 0.45) ** 2) if t < td else pos.z
        g.location = (pos.x, pos.y, z if t >= td - 0.45 else 5.0); g.keyframe_insert("location", frame=f)
    melt = ease((t - t6 - 0.8) / 1.2)
    for (p, c, salted) in ICEP:
        k = 1 - 0.85 * melt if salted else 1.0
        p.scale = (k, k, 1); p.keyframe_insert("scale", frame=f)
    vis(RLBL, False, f)   # replaced by an overlay chip (3D label hit the title band)

# ---------- camera ----------
cam = bpy.data.objects.new("cam", bpy.data.cameras.new("cam")); S.collection.objects.link(cam); S.camera = cam
cam.data.sensor_fit = "VERTICAL"; cam.data.sensor_height = 24; cam.data.clip_end = 3000; cam.data.clip_start = 0.02
tgt = empty("tgt"); c = cam.constraints.new("TRACK_TO"); c.target = tgt
c.track_axis = "TRACK_NEGATIVE_Z"; c.up_axis = "UP_Y"
BOTH = (V((0, -3.6, 1.05)), V((0, 0, 0.62)), 30)
TAPC = (V((XT, -2.3, 0.9)), V((XT, 0, 0.48)), 30)
SALTC = (V((XS, -2.3, 1.0)), V((XS, 0, 0.62)), 30)
def lerp(a, b, k): return (a[0].lerp(b[0], k), a[1].lerp(b[1], k), a[2] + (b[2] - a[2]) * k)
def cam_for(t, m):
    if m == "road":
        k = ease((t - t6) / 2.0)
        return V((RX, -3.6 + 0.4 * k, 2.4 - 0.2 * k)), V((RX, 0, 0.05)), 30
    if t < t3 - 0.2: return BOTH
    if t < t4 - 0.2: return lerp(BOTH, TAPC, ease((t - t3 + 0.2) / 0.8))
    if t < t5 - 0.2: return lerp(TAPC, SALTC, ease((t - t4 + 0.2) / 0.8))
    return lerp(SALTC, BOTH, ease((t - t5 + 0.2) / 0.9))
for f in range(0, N + 1):
    t = f / FPS; p, q, lens = cam_for(t, mode_of(t))
    cam.location = p; tgt.location = q; cam.data.lens = lens
    cam.keyframe_insert("location", frame=f); tgt.keyframe_insert("location", frame=f); cam.data.keyframe_insert("lens", frame=f)
for o in bpy.data.objects:
    ad = o.animation_data
    if ad and ad.action and hasattr(ad.action, "fcurves"):
        for fc in ad.action.fcurves:
            for kp in fc.keyframe_points: kp.interpolation = "CONSTANT"

json.dump({"t": [t2, t3, t4, t5, t6], "t_card": tc, "t_loop": T_LOOP, "blender": [F_A, F_B],
           "cuts": [t2, t6 - 0.05, T_LOOP]}, open("/home/claude/reel/beats.json", "w"), indent=1)

args = [a for a in (sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else sys.argv[1:]) if a != "--force"]
if args and ("," in args[0] or len(args) == 1): frames = [int(x) for x in args[0].split(",") if x]
else:
    f_a, f_b = (int(args[0]), int(args[1])) if len(args) >= 2 else (F_A, F_B)
    step = int(args[2]) if len(args) >= 3 else 1
    frames = range(f_a, f_b + 1, step)
for f in frames:
    out = f"/home/claude/reel/frames/{f:04d}.png"
    if os.path.exists(out) and "--force" not in sys.argv: continue
    S.frame_set(f); S.render.filepath = out
    t0 = time.time(); bpy.ops.render.render(write_still=True)
    print(f"frame {f} {time.time() - t0:.1f}s", flush=True)
