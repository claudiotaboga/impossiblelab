"""The Impossible Lab #54 - raw egg or boiled egg? Two eggs spun, stopped, released: the raw one restarts.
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
# ======================= TIL-54: raw egg or boiled egg? =======================
# Exploratorium "Spinning eggs": stop both and release -> the hard-cooked egg stays still, the raw one starts spinning again
# (the liquid inside never stopped). U. Illinois Extension: shell 11 %, white 58 %, yolk 31 % of the egg's weight.
# Moffatt & Shimomura 2002 (Nature 416:385): a hard-boiled egg spun at about 10 rev/s rises onto its end; a raw one doesn't.
from mathutils import Matrix, Quaternion
import bmesh
def ease(x): x = max(0.0, min(1.0, x)); return 1 - (1 - x) ** 3
t2, t3, t4, t5, t6, t7 = (L[i]["start"] for i in range(2, 8))
tc = CARD_START
W2 = L[2]["words"]   # Spin both. Stop them. Let go.
T_SPIN = W2[0]["t"] - 0.05; T_STOP = W2[2]["t"] + 0.05; T_LET = W2[4]["t"] + 0.05
T_RISE = t7 + 0.55; T_LOOP = tc + 0.9

M_SHELL = mat("shell", (0.93, 0.86, 0.74), 0.45)
M_SHELLB = mat("shellb", (0.92, 0.88, 0.80), 0.45)
M_DOT = mat("dot", (0.30, 0.14, 0.06), 0.6)
M_WOOD = noise_mat("wood", (0.26, 0.13, 0.05), (0.42, 0.22, 0.09), 3.0, 0.55)
M_WALL = tiles("wall", (0.16, 0.30, 0.42), (0.08, 0.14, 0.20), 3.0)
M_SKIN2 = mat("skin2", (0.80, 0.56, 0.42), 0.5)
M_NAIL = mat("nail", (0.95, 0.80, 0.75), 0.3)
M_AMB = mat("amb", (1.0, 0.4, 0.0), 0.4, 0, (1.0, 0.30, 0.0), 1.0)
M_GRN = mat("grn", (0.0, 0.8, 0.15), 0.4, 0, (0.0, 0.75, 0.10), 1.0)
M_WHITE_IN = mat("albumen", (0.96, 0.95, 0.86), 0.25, 0, (0.95, 0.93, 0.80), 0.25)
M_YOLK = mat("yolk", (1.0, 0.33, 0.0), 0.3, 0, (1.0, 0.25, 0.0), 0.5)
M_FLECK = mat("fleck", (0.0, 0.12, 1.0), 0.4, 0, (0.0, 0.10, 1.0), 1.0)
M_LET = mat("letter", (0.98, 0.96, 0.92), 0.4, 0, (1, 1, 1), 0.6)

A_LEN, A_R = 0.30, 0.23          # egg semi-axes (scaled ×10: a 6 cm egg is 0.6 m here)
XA, XB = -0.44, 0.44
# table + wall
bpy.ops.mesh.primitive_plane_add(size=60, location=(0, 0, 0)); link(bpy.context.object, M_WOOD)
box((0, 2.2, 1.5), (30, 0.1, 6), M_WALL, "wall")

def egg(name, m, dot=True):
    e = empty(name)
    s = sphere((0, 0, 0), 1.0, m, name + "s", e, 40); s.scale = (A_LEN, A_R, A_R)
    if dot:   # brown speckles show the spin
        for (x, y, z) in [(0.22, 0.0, 0.15), (0.12, -0.12, 0.17), (-0.18, 0.08, 0.17)]:
            d = sphere((x, y, z), 0.022, M_DOT, "spk", e, 10); d.scale = (1, 1, 0.5)
    e.rotation_mode = "QUATERNION"
    return e
EA, EB = egg("eggA", M_SHELL), egg("eggB", M_SHELLB)
def ring(x, m, name):
    bpy.ops.mesh.primitive_torus_add(major_radius=0.36, minor_radius=0.018, location=(x, 0, 0.012))
    o = bpy.context.object; o.name = name; o.scale = (1.0, 0.75, 1.0); return link(o, m)
RA, RB, RG = ring(XA, M_AMB, "ringA"), ring(XB, M_AMB, "ringB"), ring(XA, M_GRN, "ringG")
LA = text("A", (XA, 0.05, 0.66), (math.radians(78), 0, 0), 0.20, M_LET); LB = text("B", (XB, 0.05, 0.66), (math.radians(78), 0, 0), 0.20, M_LET)

def finger(name):
    f = empty(name)
    cyl_between((0, 0, 0.07), (0.10, 0.45, 2.6), 0.075, M_SKIN2, f, "fing")
    n = sphere((0.005, -0.03, 0.10), 1.0, M_NAIL, "nail", f, 12); n.scale = (0.05, 0.02, 0.06)
    return f
FA, FB = finger("fA"), finger("fB")

# ---------- CUT set (x = 10): raw egg cut in half, seen from above ----------
CX = 10.0
def half(name, sx, sy, sz, m, cap=True, z0=A_R):
    me = bpy.data.meshes.new(name); bm = bmesh.new()
    bmesh.ops.create_uvsphere(bm, u_segments=48, v_segments=24, radius=1.0)
    bmesh.ops.scale(bm, vec=(sx, sy, sz), verts=bm.verts)
    r = bmesh.ops.bisect_plane(bm, geom=bm.verts[:] + bm.edges[:] + bm.faces[:], plane_co=(0, 0, 0), plane_no=(0, 0, 1), clear_outer=True)
    if cap:
        edges = [e for e in r["geom_cut"] if isinstance(e, bmesh.types.BMEdge)]
        bmesh.ops.contextual_create(bm, geom=edges)
    bm.to_mesh(me); bm.free()
    o = bpy.data.objects.new(name, me); S.collection.objects.link(o); o.location = (CX, 0, z0)
    for p in me.polygons: p.use_smooth = True
    return link(o, m)
half("cshell", A_LEN, A_R, A_R, M_SHELL, cap=False)
half("calb", A_LEN - 0.012, A_R - 0.012, A_R - 0.012, M_WHITE_IN)
YK = half("cyolk", 0.11, 0.11, 0.11, M_YOLK, z0=A_R + 0.003)
YDOT = sphere((0, 0, 0), 0.016, M_DOT, "ydot"); YDOT.scale = (1, 1, 0.3)
FLECKS = []
for k in range(22):
    rr = random.uniform(0.40, 0.92); ph = random.uniform(0, 2 * math.pi)
    o = sphere((0, 0, 0), random.uniform(0.010, 0.016), M_FLECK, "fl", None, 10); o.scale = (1.6, 1, 0.4)
    FLECKS.append((o, rr, ph))

# ---------- spin kinematics (integrated per frame) ----------
def omegaA(u):   # rev/s of the raw egg shell
    if u < T_SPIN: return 0.0
    if u < T_STOP: return 1.15 - 0.35 * (u - T_SPIN)           # sluggish, slowing
    if u < T_LET + 0.1: return 0.0
    return 0.75 * ease((u - T_LET - 0.1) / 0.9)                 # restarts on its own
def omegaB(u):
    if u < T_SPIN: return 0.0
    if u < T_STOP: return 2.6
    if u < t7 + 0.15: return 0.0
    return 2.9                                                  # fast spin -> rises
def mode_of(t):
    if t < t2 - 0.05: return "hook"
    if t < t3 - 0.05: return "spin"
    if t < t4 - 0.05: return "boiled"
    if t < t5 - 0.05: return "raw"
    if t < t7 - 0.05: return "cut"
    if t < T_LOOP: return "rise"
    return "hook"

thA = thB = 0.0; prev = 0.0
for f in range(0, N + 1):
    t = f / FPS; m = mode_of(t)
    loop = (m == "hook" and t > 1.0)
    dt = 1 / FPS
    if f > 0: thA += 2 * math.pi * omegaA(t) * dt; thB += 2 * math.pi * omegaB(t) * dt
    a_ang = 0.0 if loop else thA; b_ang = 0.0 if loop else thB
    # raw egg: wobble while it spins (liquid sloshing)
    wob = 0.07 * math.sin(2 * math.pi * 2.6 * t) * min(1, omegaA(t) / 0.5) if not loop else 0
    EA.location = (XA, 0, A_R); EA.rotation_quaternion = (Matrix.Rotation(a_ang, 4, "Z") @ Matrix.Rotation(wob, 4, "X")).to_quaternion()
    # boiled egg: rises onto its end in "rise"
    phi = 0.0 if loop or m != "rise" else (math.pi / 2) * smooth((t - T_RISE) / 1.1)
    EB.location = (XB, 0, A_R + (A_LEN - A_R) * math.sin(phi))
    EB.rotation_quaternion = (Matrix.Rotation(b_ang, 4, "Z") @ Matrix.Rotation(-phi, 4, "Y")).to_quaternion()
    for e in (EA, EB): e.keyframe_insert("location", frame=f); e.keyframe_insert("rotation_quaternion", frame=f)
    # rings: amber bet rings; green on the raw egg after the reveal
    reveal = (t >= t4 + 0.25) and not loop
    vis(RA, not reveal, f, (1.0, 0.75, 1.0)); vis(RG, reveal and m in ("raw",), f, (1.0, 0.75, 1.0))
    vis(RB, m in ("hook", "spin", "boiled"), f, (1.0, 0.75, 1.0))
    # fingers press down at "Stop", lift at "Let go"
    for fg, x in ((FA, XA), (FB, XB)):
        if m == "spin" and T_STOP - 0.25 <= t < T_LET + 0.35:
            down = ease((t - (T_STOP - 0.25)) / 0.25) * (1 - ease((t - T_LET) / 0.35))
            fg.location = (x + 0.02, -0.05, 2 * A_R + 0.01 + 1.6 * (1 - down))
        else: fg.location = (x, 0, 30)
        fg.keyframe_insert("location", frame=f)
    # cut set: shell still, inside keeps turning
    w_in = 2 * math.pi * 0.55 * (t - t5)
    for k, (o, rr, ph) in enumerate(FLECKS):
        a = ph + w_in * (1.15 - 0.4 * rr)
        o.location = (CX + rr * (A_LEN - 0.03) * math.cos(a), rr * (A_R - 0.03) * math.sin(a), A_R + 0.004)
        o.rotation_euler = (0, 0, a + math.pi / 2)
        o.keyframe_insert("location", frame=f); o.keyframe_insert("rotation_euler", frame=f)
    YDOT.location = (CX + 0.06 * math.cos(w_in * 0.8), 0.06 * math.sin(w_in * 0.8), A_R + 0.006); YDOT.keyframe_insert("location", frame=f)

# ---------- camera ----------
cam = bpy.data.objects.new("cam", bpy.data.cameras.new("cam")); S.collection.objects.link(cam); S.camera = cam
cam.data.sensor_fit = "VERTICAL"; cam.data.sensor_height = 24; cam.data.clip_end = 300; cam.data.clip_start = 0.02
tgt = empty("tgt"); c = cam.constraints.new("TRACK_TO"); c.target = tgt
c.track_axis = "TRACK_NEGATIVE_Z"; c.up_axis = "UP_Y"
def cam_for(t, m):
    if m == "hook": return V((0, -3.6, 1.7)), V((0, 0, 0.36)), 31
    if m == "spin":
        k = ease((t - t2) / 2.0)
        return V((0, -3.6 + 0.3 * k, 1.7 - 0.1 * k)), V((0, 0, 0.36)), 31
    if m == "boiled":
        k = ease((t - t3) / 1.5)
        return V((XB, -2.3 + 0.2 * k, 1.15)), V((XB, 0, 0.16)), 36
    if m == "raw":
        k = ease((t - t4) / 1.8)
        return V((XA, -2.3 + 0.25 * k, 1.15)), V((XA, 0, 0.16)), 36
    if m == "cut":
        k = ease((t - t5) / 3.5)
        return V((CX, -1.05 + 0.12 * k, 2.3 - 0.1 * k)), V((CX, 0.0, A_R + 0.10)), 40
    k = ease((t - t7) / 2.0)
    return V((XB, -2.5 + 0.2 * k, 1.05)), V((XB, 0, 0.28)), 34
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

json.dump({"t": [L[i]["start"] for i in range(1, 8)], "t_spin": T_SPIN, "t_stop": T_STOP, "t_let": T_LET,
           "t_rise": T_RISE, "t_loop": T_LOOP, "t_card": tc}, open("/home/claude/reel/beats.json", "w"), indent=1)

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
