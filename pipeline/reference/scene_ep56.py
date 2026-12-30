"""The Impossible Lab #56 - ice on wood vs metal: metal feels colder but melts the ice faster (conducts ~1,300x better).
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
nt.links.new(sep.outputs["Z"], rpw.inputs[0]); nt.links.new(rpw.outputs[0], bg.inputs[0]); bg.inputs[1].default_value = 0.6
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
# ======================= TIL-56: ice on wood or metal? =======================
# UCSB lecture demo 52.10: after ~1 min the cube on aluminium is more than half melted, the one on the insulator mostly frozen.
# UCSC demo: k aluminium ~205 W/m.K; Engineering ToolBox: hardwood ~0.16 W/m.K -> ~1,300x.
def ease(x): x = max(0.0, min(1.0, x)); return 1 - (1 - x) ** 3
t2, t3, t4, t5, t6 = (L[i]["start"] for i in range(2, 7))
tc = CARD_START
T_LOOP = tc + 1.05
M_WOOD = noise_mat("wood", (0.40, 0.22, 0.09), (0.66, 0.42, 0.20), 7, 0.6)
M_ALU = mat("alu", (0.80, 0.82, 0.86), 0.30, 1.0)
M_COUNT = noise_mat("counter", (0.10, 0.11, 0.13), (0.20, 0.21, 0.24), 14, 0.45)
M_FLOOR = tiles("floor", (0.80, 0.78, 0.74), (0.45, 0.43, 0.40), 3)
M_WALL = tiles("wall", (0.10, 0.30, 0.38), (0.05, 0.12, 0.15), 5)
M_ICE = bpy.data.materials.new("ice"); M_ICE.use_nodes = True
_b = M_ICE.node_tree.nodes["Principled BSDF"]
_b.inputs["Base Color"].default_value = (0.86, 0.95, 1.0, 1); _b.inputs["Roughness"].default_value = 0.18
_b.inputs["Transmission Weight"].default_value = 1.0; _b.inputs["IOR"].default_value = 1.31
_b.inputs["Emission Color"].default_value = (0.55, 0.8, 1.0, 1); _b.inputs["Emission Strength"].default_value = 0.30
M_WATER = liquid("water", (0.80, 0.92, 1.0), (0.6, 0.8, 1.0), 0.25)
M_HEAT = mat("heat", (1.0, 0.25, 0.0), 0.4, 0, (1.0, 0.16, 0.0), 1.8)
M_COLD = mat("cold", (0.1, 0.4, 1.0), 0.4, 0, (0.0, 0.25, 1.0), 1.6)
M_SKIN = mat("skin", (0.86, 0.66, 0.52), 0.5)
M_WHITE = mat("white", (1, 1, 1), 0.5, 0, (1, 1, 1), 1.0)

# ---------- set A: kitchen counter, wood board (left) + metal plate (right) ----------
box((0, 0.3, -0.95), (6, 6, 0.04), M_FLOOR, "floor")
box((0, 0.95, 0.8), (6, 0.08, 3.6), M_WALL, "wall")
box((0, 0.1, -0.04), (3.2, 1.7, 0.08), M_COUNT, "counter")
box((0, 0.1, -0.5), (3.1, 1.6, 0.84), mat("cab", (0.20, 0.32, 0.40), 0.5), "cabinet")
XW, XM, PZ = -0.33, 0.33, 0.06
box((XW, 0, PZ / 2), (0.5, 0.5, PZ), M_WOOD, "board")
box((XM, 0, PZ / 2), (0.5, 0.5, PZ), M_ALU, "plate")
def ice_cube(name, x):
    bpy.ops.mesh.primitive_cube_add(size=1, location=(x, 0, PZ + 0.1)); o = bpy.context.object; o.name = name
    bv = o.modifiers.new("bv", "BEVEL"); bv.width = 0.12; bv.segments = 3
    o.data.materials.append(M_ICE); o.rotation_euler = (0, 0, math.radians(8 if x > 0 else -6)); return o
ICE_W, ICE_M = ice_cube("iceW", XW), ice_cube("iceM", XM)
def puddle(name, x):
    bpy.ops.mesh.primitive_cylinder_add(vertices=40, radius=1, depth=1, location=(x, 0, PZ + 0.002)); o = bpy.context.object
    o.name = name; bpy.ops.object.shade_smooth(); return link(o, M_WATER)
PUD_W, PUD_M = puddle("pudW", XW), puddle("pudM", XM)
# heat dots flowing from the plate/air into the metal cube (line 5); 3 lazy ones on the wood
random.seed(4)
HEAT_A = []
for i in range(18):
    a = 2 * math.pi * i / 18 + random.uniform(-0.1, 0.1)
    p0 = V((XM + 0.30 * math.cos(a), 0.30 * math.sin(a), PZ + 0.01))
    HEAT_A.append((sphere(p0, 0.013, M_HEAT, "heatA", seg=10), p0, random.random()))
HEAT_W = []
for i in range(3):
    a = 2 * math.pi * i / 3 + 0.5
    p0 = V((XW + 0.30 * math.cos(a), 0.30 * math.sin(a), PZ + 0.01))
    HEAT_W.append((sphere(p0, 0.013, M_HEAT, "heatW", seg=10), p0, random.random()))
# finger (POV hand from the front right), touches the plate's front-right corner
TIP = V((XM + 0.17, -0.17, PZ + 0.018))
HAND = empty("HAND", (0, 0, 0))
DIRF = V((0.35, -0.55, 0.75)).normalized()
cyl_between(TIP + DIRF * 0.018, TIP + DIRF * 0.17, 0.022, M_SKIN, HAND, "finger1")
cyl_between(TIP + DIRF * 0.17, TIP + DIRF * 0.30, 0.025, M_SKIN, HAND, "finger2")
sphere(TIP + DIRF * 0.38 + V((0.02, 0, 0)), 0.075, M_SKIN, "palm", HAND).scale = (1.3, 1.0, 0.8)
cyl_between(TIP + DIRF * 0.40, TIP + DIRF * 1.0, 0.05, M_SKIN, HAND, "wrist")
bpy.ops.mesh.primitive_torus_add(major_radius=1, minor_radius=0.12, location=TIP - V((0, 0, 0.016)))
RING = bpy.context.object; RING.name = "ring"; link(RING, M_COLD)
FLOW = [sphere(TIP, 0.011, M_HEAT, "flow", seg=10) for i in range(10)]

# ---------- set B (x = 10): cut-away blocks, heat crossing metal fast and wood slowly ----------
BX = 10.0
box((BX, 0.8, 0.5), (4, 0.08, 3), mat("bback", (0.10, 0.12, 0.16), 0.8), "bback")
box((BX, 0.2, -0.04), (3, 1.4, 0.08), M_COUNT, "bfloor")
SW, SH = 0.42, 0.55
box((BX - 0.33, 0, SH / 2), (SW, 0.3, SH), M_WOOD, "bwood")
box((BX + 0.33, 0, SH / 2), (SW, 0.3, SH), mat("balu", (0.62, 0.64, 0.68), 0.32, 1.0), "balu")
box((BX - 0.33, 0, -0.005), (SW + 0.04, 0.34, 0.02), M_HEAT, "bwarmW")
box((BX + 0.33, 0, -0.005), (SW + 0.04, 0.34, 0.02), M_HEAT, "bwarmM")
for x, nm in ((BX - 0.33, "bIceW"), (BX + 0.33, "bIceM")):
    bpy.ops.mesh.primitive_cube_add(size=0.16, location=(x, 0, SH + 0.08)); o = bpy.context.object; o.name = nm
    o.modifiers.new("bv", "BEVEL").width = 0.02; o.data.materials.append(M_ICE)
BICE_M = bpy.data.objects["bIceM"]
text("WOOD", (BX - 0.33, -0.16, 0.08), TR, 0.075, M_WHITE)
text("METAL", (BX + 0.33, -0.16, 0.08), TR, 0.075, M_WHITE)
random.seed(7)
DOTS = []
for side, x in (("W", BX - 0.33), ("M", BX + 0.33)):
    for i in range(16):
        p = V((x + random.uniform(-0.17, 0.17), -0.16, 0.02))
        DOTS.append((side, sphere(p, 0.016, M_HEAT, "dot" + side, seg=10), p, random.random()))

# ---------- animation ----------
def melt_m(t):
    if t >= T_LOOP or t < t3: return 1.0
    v = 1.0 - 0.5 * ease((t - (t3 + 0.15)) / 1.5)
    if t >= t5: v -= 0.25 * ease((t - (t5 + 0.1)) / 1.8)
    return v
def melt_w(t):
    if t >= T_LOOP or t < t3: return 1.0
    return 1.0 - 0.05 * ease((t - (t3 + 0.15)) / 6.0)
def cube_at(o, pud, x, v, f):
    h = 0.2 * v ** 0.65; w = 0.2 * v ** 0.18
    o.scale = (w, w, h); o.location = (x, 0, PZ + h / 2)
    o.keyframe_insert("scale", frame=f); o.keyframe_insert("location", frame=f)
    r = 0.08 + 0.18 * (1 - v) ** 0.7 if v < 0.999 else 0.0001
    pud.scale = (r, r, 0.004); pud.keyframe_insert("scale", frame=f)
for f in range(0, N + 1):
    t = f / FPS
    cube_at(ICE_M, PUD_M, XM, melt_m(t), f); cube_at(ICE_W, PUD_W, XW, melt_w(t), f)
    # heat flowing in (line 5): metal fast, wood barely
    on5 = t5 <= t < t6
    for o, p0, ph in HEAT_A:
        u = ((t - t5) * 1.6 + ph) % 1.0
        tgt_ = V((XM, 0, PZ + 0.04))
        o.location = p0.lerp(tgt_, u) + V((0, 0, 0.03 * math.sin(u * math.pi)))
        o.keyframe_insert("location", frame=f); vis(o, on5 and u < 0.92, f)
    for o, p0, ph in HEAT_W:
        u = (ph + (t - t5) * 0.04) % 1.0
        o.location = p0.lerp(V((XW, 0, PZ + 0.04)), u * 0.5); o.keyframe_insert("location", frame=f); vis(o, on5, f)
    # finger: line 2 touch (feels cold) and line 6 touch (your heat leaves)
    touch2 = t2 + 0.25 <= t < t3 - 0.1; touch6 = t6 <= t < T_LOOP
    if touch2: lift = 0.25 * (1 - ease((t - (t2 + 0.25)) / 0.45))
    elif touch6: lift = 0.25 * (1 - ease((t - t6) / 0.45))
    else: lift = 0.0
    HAND.location = DIRF * (lift * 1.6); HAND.keyframe_insert("location", frame=f)
    vis(HAND, touch2 or touch6, f)
    ring_on = touch2 and t > t2 + 0.7
    rr = 0.03 + 0.05 * (((t - t2) * 1.5) % 1.0)
    vis(RING, ring_on, f, (rr, rr, rr * 0.6))
    for i, o in enumerate(FLOW):
        u = ((t - t6) * 0.9 + i / len(FLOW)) % 1.0
        if u < 0.5: p = TIP + DIRF * (0.30 * (1 - 2 * u))
        else:
            a = i * 2.4; s = (u - 0.5) * 2
            p = TIP + V((math.cos(a) * 0.16 * s, math.sin(a) * 0.16 * s, -0.016))
        o.location = p; o.keyframe_insert("location", frame=f)
        vis(o, touch6 and t > t6 + 0.5, f)
    # set B dots: up through the metal in ~0.7 s, the wood ones crawl
    for side, o, p, ph in DOTS:
        sp = 1.4 if side == "M" else 0.03
        u = (ph + (t - t4) * sp) % 1.0 if side == "M" else ph * 0.22 + (t - t4) * sp
        o.location = (p.x, p.y, 0.02 + (SH - 0.03) * u); o.keyframe_insert("location", frame=f)
    k4 = ease((t - (t4 + 0.6)) / 1.5) if t4 <= t < t5 else 0.0
    BICE_M.scale = (1 - 0.25 * k4, 1 - 0.25 * k4, 1 - 0.45 * k4); BICE_M.keyframe_insert("scale", frame=f)

def mode_of(t):
    if t >= T_LOOP or t < t2: return "hook"
    if t < t3: return "touch"
    if t < t4: return "reveal"
    if t < t5: return "cut"
    if t < t6: return "flow"
    return "hand"

# ---------- camera ----------
cam = bpy.data.objects.new("cam", bpy.data.cameras.new("cam")); S.collection.objects.link(cam); S.camera = cam
cam.data.sensor_fit = "VERTICAL"; cam.data.sensor_height = 24; cam.data.clip_end = 300; cam.data.clip_start = 0.02
tgt = empty("tgt"); c = cam.constraints.new("TRACK_TO"); c.target = tgt
c.track_axis = "TRACK_NEGATIVE_Z"; c.up_axis = "UP_Y"
HOOK = (V((0, -2.30, 1.15)), V((0, 0, 0.10)), 24)
def cam_for(t, m):
    if m == "hook": return HOOK
    if m == "touch":
        k = ease((t - t2) / 1.0)
        return HOOK[0].lerp(V((0.36, -1.25, 0.78)), k), HOOK[1].lerp(V((0.40, -0.06, 0.10)), k), 26 + 4 * k
    if m == "reveal":
        k = ease((t - t3) / 1.8)
        return V((0, -2.25 + 0.25 * k, 1.10 - 0.05 * k)), V((0, 0, 0.10)), 24
    if m == "cut":
        k = ease((t - t4) / 2.2)
        return V((BX, -2.75 + 0.2 * k, 0.66)), V((BX, 0, 0.36)), 27
    if m == "flow":
        k = ease((t - t5) / 1.8)
        return V((0.22, -1.55 + 0.15 * k, 0.95)), V((0.20, 0, 0.08)), 27
    k = ease((t - t6) / 2.5)
    return V((0.30, -1.08 + 0.08 * k, 0.64)), V((0.45, -0.12, 0.12)), 28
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

json.dump({"t": [L[i]["start"] for i in range(1, 7)], "t_loop": T_LOOP, "t_card": tc},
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
