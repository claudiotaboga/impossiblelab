"""The Impossible Lab #53 - fall through a hole through the Earth (side cut-away, half-sphere layers).
Old header (ep52 template):
Units: metres. Mannequin 1.75 m (pelvis origin, standing pelvis height 0.915).
Sets: (hook, x = 30) two narrow glass-front tanks: WATER (figure floats, head out) vs OLIVE OIL (figure sinks);
(story, origin) a 5 m cutaway pool of olive oil with a deck on the right: jump in, full breath but still sinking,
lands on the floor with a "≈4 kg" down arrow, kicks upward through thick oil (drag trails), a 1 m block of
pure fat drops in and floats with only ~11 mm above the surface (0.9007 / 0.911). Last ~1 s returns to the hook.
Oil and water are tinted Transparent/Glossy mixes with shadow visibility off (no refraction): readable and noise-free.
Usage: python3 scene.py [start end [step]] | [f1,f2,...] | [f]  [--force]   (no args = all frames)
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
e[0].position = 0.35; e[0].color = (0.30, 0.33, 0.38, 1); e[1].position = 0.80; e[1].color = (0.10, 0.12, 0.16, 1)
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


# ======================= TIL-53: fall through a hole through the Earth =======================
# Klotz 2015 (Am J Phys 83:231): frictionless tunnel, real (PREM) density 38 min 11 s end to end; uniform 42 min 12 s.
# Concannon & Giordano 2016 (arXiv:1606.01852): with air, terminal speed is reached quickly and the traveller
# ends up oscillating with small amplitude about the centre (stuck in the middle).
import bmesh
R = 3.0                     # Earth radius in scene units (6,371 km)
R_CMB = R * 3480 / 6371     # core-mantle boundary
R_IC = R * 1220 / 6371      # inner core
M_CRUST = mat("crust", (0.30, 0.20, 0.12), 0.8)
M_MANTLE = mat("mantle", (0.62, 0.12, 0.03), 0.7)
M_OCORE = mat("ocore", (1.0, 0.32, 0.02), 0.5, 0, (1.0, 0.16, 0.0), 0.5)
M_ICORE = mat("icore", (1.0, 0.72, 0.10), 0.4, 0, (1.0, 0.55, 0.02), 0.8)
M_EARTH = noise_mat("earth", (0.05, 0.25, 0.62), (0.16, 0.48, 0.20), 2.2, 0.6)
M_SHAFT = mat("shaft", (0.02, 0.02, 0.025), 0.9)
M_AIR = liquid("air", (0.35, 0.65, 1.0), (0.3, 0.6, 1.0), 0.25)
M_RINGR = mat("ringr", (1.0, 0.1, 0.05), 0.4, 0, (1.0, 0.06, 0.02), 1.0)
M_RINGG = mat("ringg", (0.05, 1.0, 0.2), 0.4, 0, (0.02, 0.9, 0.12), 1.0)
M_TRAIL2 = mat("trail2", (1.0, 0.85, 0.45), 0.2, 0, (1.0, 0.8, 0.35), 1.2)

def half_sphere(name, r, yoff, m_shell, m_cut, seg=64):
    """Back half (y > 0) of a sphere with its flat cut face filled, shifted by yoff toward the camera."""
    me = bpy.data.meshes.new(name); bm = bmesh.new()
    bmesh.ops.create_uvsphere(bm, u_segments=seg, v_segments=seg // 2, radius=r)
    res = bmesh.ops.bisect_plane(bm, geom=bm.verts[:] + bm.edges[:] + bm.faces[:], plane_co=(0, 0, 0), plane_no=(0, 1, 0), clear_inner=True)
    cut = [e for e in res["geom_cut"] if isinstance(e, bmesh.types.BMEdge)]
    for fc in bm.faces: fc.smooth = True; fc.material_index = 0
    new = bmesh.ops.contextual_create(bm, geom=cut)
    for fc in new["faces"]: fc.smooth = False; fc.material_index = 1
    bm.to_mesh(me); bm.free()
    o = bpy.data.objects.new(name, me); S.collection.objects.link(o)
    o.data.materials.append(m_shell); o.data.materials.append(m_cut); o.location = (0, yoff, 0)
    return o
half_sphere("earth", R, 0.0, M_EARTH, M_EARTH)
half_sphere("mantle", R - 0.11, -0.004, M_MANTLE, M_MANTLE)
half_sphere("ocore", R_CMB, -0.008, M_OCORE, M_OCORE)
half_sphere("icore", R_IC, -0.012, M_ICORE, M_ICORE)
TW = 0.56
box((0, 0.20, 0), (TW, 0.52, 2 * R + 0.02), M_SHAFT, "shaft")
AIR = box((0, -0.10, 0), (TW * 0.96, 0.08, 2 * R - 0.05), M_AIR, "air"); noshadow(AIR)

def ring(loc, m, name):
    bpy.ops.mesh.primitive_torus_add(major_radius=0.46, minor_radius=0.045, location=loc, rotation=(math.radians(90), 0, 0))
    o = bpy.context.object; o.name = name; bpy.ops.object.shade_smooth(); link(o, m); return o
PY = -0.45                 # traveller plane, in front of the cut face
RING_C = ring((0, PY, 0), M_RINGR, "ringC")
RING_B = ring((0, PY, -R - 0.05), M_RINGG, "ringB")
Q_C = text("?", (0, PY - 0.02, -0.02), TR, 0.55, M_RINGR)
Q_B = text("?", (0, PY - 0.02, -R - 0.07), TR, 0.55, M_RINGG)

SC = 0.60                  # mannequin scale (schematic: 1.75 m figure drawn 0.8 units tall)
P = person("you", M_SHIRT)
P["body"].scale = (SC,) * 3
PELV = STAND * SC
TRAIL = [sphere((0, 0, -50), 0.07 * (1 - k / 12), M_TRAIL2, "trail", None, 10) for k in range(10)]
GARROW = empty("garrow")   # red gravity arrow, points toward the centre (local -z)
cyl_between((0, 0, 0), (0, 0, -0.55), 0.05, M_RINGR, GARROW, "gshaft", caps=False)
M_RED2 = mat("red2", (1.0, 0.1, 0.05), 0.4, 0, (1.0, 0.06, 0.02), 1.2)
bpy.ops.mesh.primitive_cone_add(vertices=16, radius1=0.10, depth=0.22, location=(0, 0, -0.64), rotation=(math.pi, 0, 0))
link(bpy.context.object, M_RED2, GARROW); GARROW.rotation_mode = "XYZ"
DARROW = empty("darrow")   # blue air-drag arrow, points up (opposes the fall)
M_BL2 = mat("bl2", (0.1, 0.4, 1.0), 0.4, 0, (0.05, 0.3, 1.0), 1.2)
cyl_between((0, 0, 0), (0, 0, 0.55), 0.05, M_BL2, DARROW, "dshaft", caps=False)
bpy.ops.mesh.primitive_cone_add(vertices=16, radius1=0.10, depth=0.22, location=(0, 0, 0.64))
link(bpy.context.object, M_BL2, DARROW)

def ease(x): x = max(0.0, min(1.0, x)); return 1 - (1 - x) ** 3
t2, t3, t4, t5, t6, t7 = (L[i]["start"] for i in range(2, 8))
tc = CARD_START
T_JUMP = t2 + 0.30          # leaves the rim
T_IN = T_JUMP + 0.35        # in the shaft at the top
T_OUT = t4 + 1.55           # reaches the far side (reveal during line 4)
T_MID = (T_IN + T_OUT) / 2  # centre crossing
T_AJ = t6 + 0.10            # air run: drops in again
T_AC = t7 + 1.15            # reaches the centre at terminal speed
T_LOOP = DUR - 0.42         # last frames replay the hook

def z_free(u):              # vacuum fall: simple harmonic, centre at T_MID
    s = (u - T_IN) / (T_OUT - T_IN)
    return (R + 0.1) * math.cos(math.pi * max(0.0, min(1.0, s)))
def state(t):
    """-> (x, z, upside_down, mode)"""
    if t >= T_LOOP or t < T_JUMP: return (-0.75, R + PELV - 0.02, False, "stand")
    if t < T_IN:
        k = (t - T_JUMP) / (T_IN - T_JUMP)
        return (-0.75 + 0.75 * ease(k), R + PELV + 0.35 * math.sin(math.pi * k), False, "jump")
    if t < T_AJ - 0.05:
        if t <= T_OUT: return (0, z_free(t) + (PELV - 0.1) * 0, False, "fall")
        return (0, -(R + 0.1) - 0.02 * math.sin((t - T_OUT) * 4), False, "out")
    # air run
    if t < T_AJ + 0.25: return (0, R + PELV - 0.4 * ease((t - T_AJ + 0.05) / 0.3), False, "air")
    if t < T_AC:
        k = (t - T_AJ - 0.25) / (T_AC - T_AJ - 0.25)
        return (0, (R + PELV - 0.4) * (1 - k), False, "air")
    d = t - T_AC
    return (0, 0.32 * math.exp(-d * 2.2) * -math.sin(d * 7.5), False, "stuck")

def mode_of(t):
    return state(t)[3]

hist = []
for f in range(0, N + 1):
    t = f / FPS; x, z, up, m = state(t)
    b = P["body"]; b.location = (x, PY - 0.05, z); b.rotation_euler = (0, 0, 0)
    b.keyframe_insert("location", frame=f); b.keyframe_insert("rotation_euler", frame=f)
    P["torso"].scale = (0.20, 0.12, 0.32); P["torso"].keyframe_insert("scale", frame=f)
    arm = 0.15 if m == "stand" else (2.7 + 0.15 * math.sin(t * 11) if m in ("fall", "air", "jump") else 2.2)
    for k, sh in enumerate(P["arms"]):
        side = -1 if k == 0 else 1
        sh.rotation_euler = (0, -side * arm, 0); sh.keyframe_insert("rotation_euler", frame=f)
    for k, hp in enumerate(P["legs"]):
        hp.rotation_euler = ((0.25 * math.sin(t * 9 + k * math.pi) if m in ("fall", "air") else 0), 0, 0); hp.keyframe_insert("rotation_euler", frame=f)
    # trail (fast parts of the vacuum fall only)
    hist.append((x, z, m))
    for k, s in enumerate(TRAIL):
        j = len(hist) - 2 - k
        if m == "fall" and j >= 0 and hist[j][2] == "fall":
            s.location = (0, PY + 0.02, hist[j][1] + 0.0)
        else: s.location = (0, 0, -50)
        s.keyframe_insert("location", frame=f)
    # gravity arrow: toward the centre, length ∝ distance from it (inside a uniform ball g ∝ r)
    r_rel = abs(z) / (R + 0.1)
    if m in ("fall", "out") and r_rel > 0.12:
        sg = 1 if z > 0 else -1
        GARROW.location = (0.72, PY - 0.05, z); GARROW.rotation_euler = (0, 0, 0) if sg > 0 else (math.pi, 0, 0)
        GARROW.scale = (1.4, 1.4, 1.9 * max(r_rel, 0.25))
    else: GARROW.scale = (0.0001,) * 3
    GARROW.keyframe_insert("location", frame=f); GARROW.keyframe_insert("rotation_euler", frame=f); GARROW.keyframe_insert("scale", frame=f)
    if m == "air" and t > T_AJ + 0.3:
        DARROW.location = (0.72, PY - 0.05, z - 0.2); DARROW.scale = (1.4, 1.4, 1.4)
    else: DARROW.scale = (0.0001,) * 3
    DARROW.keyframe_insert("location", frame=f); DARROW.keyframe_insert("scale", frame=f)
    vis(AIR, m in ("air", "stuck"), f)
    # bet rings: both shown for the hook; green pulses at the exit, red returns for the air run
    hook = t < T_JUMP + 0.2 or t >= T_LOOP
    pg = 1 + 0.25 * max(0, 1 - abs(t - T_OUT - 0.25) / 0.35)
    vis(RING_B, hook or (T_OUT - 0.6 < t < T_AJ - 0.05), f, (pg,) * 3)
    vis(Q_B, hook, f)
    pr = 1 + 0.25 * max(0, 1 - abs(t - T_AC - 0.6) / 0.4)
    vis(RING_C, hook or (m == "stuck") or (t > t6 - 0.1 and m == "air"), f, (pr,) * 3)
    vis(Q_C, hook, f)

# ---------- camera: one wide side view, gentle pushes ----------
cam = bpy.data.objects.new("cam", bpy.data.cameras.new("cam")); S.collection.objects.link(cam); S.camera = cam
cam.data.sensor_fit = "VERTICAL"; cam.data.sensor_height = 24; cam.data.clip_end = 3000; cam.data.clip_start = 0.02
tgt = empty("tgt"); c = cam.constraints.new("TRACK_TO"); c.target = tgt
c.track_axis = "TRACK_NEGATIVE_Z"; c.up_axis = "UP_Y"
CZ = -0.75   # Earth centre at ~47 % of the height (900 px): rim + head clear the bet pills, exit clears the captions
def cam_for(t):
    m = mode_of(t)
    if t < t2 - 0.05 or t >= T_LOOP:
        return V((-2.2, -16.5, 2.6)), V((0, 0, CZ)), 21.5
    if T_OUT - 0.55 <= t < T_AJ - 0.05:      # close-up: you pop out of the far side
        k = ease((t - T_OUT + 0.55) / 0.5)
        return V((-1.6, -11.0, -R + 1.9)), V((0, 0, -R + 0.15)), 30 + 4 * k
    k = ease((t - t2) / 2.0)
    return V((-2.2 + 0.6 * k, -16.5 + 0.5 * k, 2.6 - 0.5 * k)), V((0, 0, CZ)), 21.5 + 0.5 * k
for f in range(0, N + 1):
    t = f / FPS
    p, q, lens = cam_for(t)
    cam.location = p; tgt.location = q; cam.data.lens = lens
    cam.keyframe_insert("location", frame=f); tgt.keyframe_insert("location", frame=f); cam.data.keyframe_insert("lens", frame=f)
for o in bpy.data.objects:
    ad = o.animation_data
    if ad and ad.action and hasattr(ad.action, "fcurves"):
        for fc in ad.action.fcurves:
            for kp in fc.keyframe_points: kp.interpolation = "CONSTANT"

json.dump({"t": [L[i]["start"] for i in range(1, 8)], "t_jump": T_JUMP, "t_in": T_IN, "t_mid": T_MID, "t_out": T_OUT,
           "t_aj": T_AJ, "t_ac": T_AC, "t_loop": T_LOOP, "t_card": tc, "cuts": []},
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
