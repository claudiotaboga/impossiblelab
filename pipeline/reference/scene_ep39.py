"""The Impossible Lab #39 - ice doesn't burst your dad's pipes: the trapped water does (W-lane, E25 r2).
Usage: python3 scene.py [start end [step]] | [f1,f2,...] | [f]  [--force]   (no args = all frames)
"""
import bpy, addon_utils, math, random, sys, os, json, time
from mathutils import Vector
from config import FPS, FRAMES as N, DUR

random.seed(39)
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


# ================= episode 39: ice doesn't burst your dad's pipes (W-lane, E25 r2) =================
# Garage wall, a see-through section of your dad's water pipe (copper both sides, closed tap on the right).
# Hook: YOUR hand (E22) grips the pipe; verdict in the first line. L2: cold spot + ice starts; L3: ice plug seals;
# L4-L5: ice keeps growing, trapped water between ice and closed tap turns red, readout +0 -> +4,000 psi;
# L6: pipe bulges near the tap; L7: it splits THERE (spray), ice plug intact. Loop: reset + hand returns.
M_WALL = noise_mat("wall", (0.16, 0.13, 0.11), (0.26, 0.21, 0.17), 5.0, 0.8)
M_GLASS = liquid("glass", (0.97, 0.99, 1.0), (0.35, 0.38, 0.42), 0.0)
M_COP = mat("copper", (0.80, 0.42, 0.25), 0.30, 1.0)
M_BRASS = mat("brass", (0.80, 0.62, 0.30), 0.30, 1.0)
M_RED = mat("handle", (0.75, 0.05, 0.03), 0.4)
M_SKIN = mat("skin", (0.55, 0.40, 0.30), 0.55)
M_SLEEVE = mat("sleeve", (0.30, 0.10, 0.06), 0.7)
M_ICE = mat("ice", (0.90, 0.96, 1.0), 0.15, 0, (0.80, 0.92, 1.0), 1.2)
M_WHITE = mat("lblw", (1, 1, 1), 0.4, 0, (1, 1, 1), 3.0)
M_AMB = mat("lbla", (1.0, 0.55, 0.08), 0.4, 0, (1.0, 0.5, 0.06), 3.0)
M_REDL = mat("lblr", (1.0, 0.25, 0.15), 0.4, 0, (1.0, 0.2, 0.1), 3.5)
M_BLUEL = mat("bluel", (0.4, 0.8, 1.0), 0.4, 0, (0.4, 0.8, 1.0), 3.0)
M_CRACK = mat("crack", (0.05, 0.02, 0.02), 0.6)
def glow_mat(name, col, strength, mixv):
    m = bpy.data.materials.new(name); m.use_nodes = True; nt = m.node_tree
    for n in list(nt.nodes):
        if n.type != "OUTPUT_MATERIAL": nt.nodes.remove(n)
    o = next(n for n in nt.nodes if n.type == "OUTPUT_MATERIAL")
    em = nt.nodes.new("ShaderNodeEmission"); em.inputs[0].default_value = (*col, 1); em.inputs[1].default_value = strength
    tr = nt.nodes.new("ShaderNodeBsdfTransparent"); mx = nt.nodes.new("ShaderNodeMixShader"); mx.inputs[0].default_value = mixv
    nt.links.new(tr.outputs[0], mx.inputs[1]); nt.links.new(em.outputs[0], mx.inputs[2]); nt.links.new(mx.outputs[0], o.inputs[0])
    return m, em.inputs[1], em.inputs[0]
BLUE = (0.10, 0.45, 1.0); REDW = (1.0, 0.12, 0.03)
M_WL, _, _ = glow_mat("waterL", BLUE, 1.3, 0.65)
M_WR, E_WR, C_WR = glow_mat("waterR", BLUE, 1.3, 0.65)
M_FROST, _, _ = glow_mat("frost", (0.85, 0.95, 1.0), 1.0, 0.22)
M_SPRAY, _, _ = glow_mat("spray", (0.55, 0.80, 1.0), 2.0, 0.9)

world = bpy.data.worlds.new("w"); S.world = world; world.use_nodes = True
WBG = world.node_tree.nodes["Background"]; WBG.inputs[0].default_value = (0.30, 0.28, 0.26, 1); WBG.inputs[1].default_value = 0.25
S.view_settings.exposure = -0.2

# ---------- timing ----------
t2, t3, t4, t5, t6, t7 = (L[i]["start"] for i in range(2, 8))
tc = CARD_START
T_LOOP = tc + 0.25
T_B = t6 + 0.55                 # burst
def clamp01(x): return max(0.0, min(1.0, x))
PZ, R_O, R_I = 0.30, 0.027, 0.0235
XL, XV = -0.15, 0.15
XC = 0.100                      # crack position (between ice front and closed tap)
ROT = (0, math.radians(90), 0)

# ---------- wall + pipe ----------
box((0, 0.06, 0.30), (2.0, 0.02, 1.4), M_WALL, "wall")
noshadow(cyl((0, 0, PZ), R_O, XV - XL, M_GLASS, "tube", rot=ROT, verts=48))
cyl((-0.40, 0, PZ), R_O, 0.50, M_COP, "copL", rot=ROT, verts=32)
cyl((0.42, 0, PZ), R_O, 0.50, M_COP, "copR", rot=ROT, verts=32)
cyl((XL, 0, PZ), R_O + 0.004, 0.018, M_COP, "coupL", rot=ROT, verts=32)
sphere((XV + 0.014, 0, PZ), 0.030, M_BRASS, "valve", seg=24)
cyl((XV + 0.014, 0, PZ + 0.040), 0.006, 0.030, M_BRASS, "stem", verts=16)
box((XV + 0.014, 0, PZ + 0.058), (0.012, 0.060, 0.008), M_RED, "handle")   # handle across the pipe = closed
for bx in (-0.26, 0.30):
    box((bx, 0.03, PZ), (0.012, 0.04, 0.050), M_BRASS, "bracket")

def seg(name, m, r):
    o = cyl((0, 0, PZ), r, 1.0, m, name, rot=ROT, verts=40); noshadow(o); return o
WL = seg("wl", M_WL, R_I); WR = seg("wr", M_WR, R_I); ICE = seg("ice", M_ICE, R_I - 0.0003)
FROST = noshadow(cyl((-0.07, 0, PZ), R_O + 0.0018, 0.075, M_FROST, "frost", rot=ROT, verts=40))
BULGE = sphere((XC, 0, PZ), 1.0, M_GLASS, "bulge", seg=24); noshadow(BULGE)
CRACK = empty("crack")
zz = [(XC - 0.016, 0.002), (XC - 0.008, -0.003), (XC, 0.003), (XC + 0.008, -0.002), (XC + 0.016, 0.002)]
for (xa, za), (xb, zb) in zip(zz, zz[1:]):
    cyl_between((xa, -R_O - 0.003, PZ + za), (xb, -R_O - 0.003, PZ + zb), 0.0026, M_CRACK, CRACK, "crk", False, 8)
DROPS = [noshadow(sphere((0, 0, -1), 0.0042, M_SPRAY, "drop", seg=8)) for _ in range(26)]
DV = [(random.uniform(-0.12, 0.12), random.uniform(-0.40, -0.20), random.uniform(0.55, 0.95), random.uniform(0, 0.35)) for _ in DROPS]

# ---------- labels ----------
L_COLD = label("COLD SPOT", (-0.07, -0.04, PZ + 0.055), 0.0170, M_BLUEL)
L_PLUG = label("ICE PLUG", (-0.07, -0.04, PZ + 0.055), 0.0170, M_WHITE)
L_PH = label("TRAPPED WATER", (0.080, -0.04, PZ + 0.092), 0.0130, M_WHITE)
L_P = label("+0 psi", (0.080, -0.04, PZ + 0.060), 0.0240, M_AMB)
L_TAP = label("TAP CLOSED", (XV - 0.018, -0.045, PZ - 0.060), 0.0165, M_WHITE)
L_SPLIT = label("SPLITS HERE", (XC, -0.04, PZ + 0.060), 0.0170, M_REDL)
L_FINE = label("ICE: INTACT", (0.012, -0.04, PZ + 0.055), 0.0140, M_BLUEL)

# ---------- your hand (E22) gripping the pipe ----------
HAND = empty("hand")
HX = 0.065
for k, dx in enumerate((-0.021, -0.007, 0.007, 0.021)):
    a = V((HX + dx, -R_O - 0.010, PZ - 0.012)); b = V((HX + dx * 1.1, -R_O + 0.004, PZ + R_O + 0.004))
    cyl_between(a, b, 0.0078, M_SKIN, HAND, "finger", True, 10)
pm = sphere((HX, -R_O - 0.022, PZ - 0.030), 1.0, M_SKIN, "palm", HAND, 18); pm.scale = (0.036, 0.016, 0.030)
cyl_between((HX - 0.030, -R_O - 0.014, PZ - 0.030), (HX - 0.030, -R_O + 0.002, PZ - R_O - 0.004), 0.0090, M_SKIN, HAND, "thumb", True, 10)
FA0 = V((HX + 0.010, -R_O - 0.030, PZ - 0.050)); FA1 = FA0 + V((0.20, -0.30, -0.42))
cyl_between(FA0, FA1, 0.034, M_SKIN, HAND, "forearm", True, 16)
cyl_between(FA0 + V((0.08, -0.12, -0.17)), FA1 + V((0.05, -0.08, -0.10)), 0.047, M_SLEEVE, HAND, "cuff", True, 16)
HAND_AWAY = V((0.10, -0.12, -0.28))
T_H0, T_H1 = 1.25, 1.95
T_BACK0, T_BACK1 = T_LOOP + 0.05, DUR - 0.10
def hand_off(t):
    if t >= T_LOOP: return HAND_AWAY * (1 - smooth((t - T_BACK0) / (T_BACK1 - T_BACK0)))
    return HAND_AWAY * smooth((t - T_H0) / (T_H1 - T_H0))

# ---------- lights ----------
key = bpy.data.objects.new("key", bpy.data.lights.new("key", "AREA")); key.data.energy = 14; key.data.size = 0.7
key.data.color = (1.0, 0.94, 0.86); key.location = (0.30, -0.55, 0.75); key.rotation_euler = (math.radians(45), 0, math.radians(28)); S.collection.objects.link(key)
fill = bpy.data.objects.new("fill", bpy.data.lights.new("fill", "AREA")); fill.data.energy = 6; fill.data.size = 0.7
fill.data.color = (0.80, 0.88, 1.0); fill.location = (-0.40, -0.5, 0.45); fill.rotation_euler = (math.radians(60), 0, math.radians(-40)); S.collection.objects.link(fill)
cold = bpy.data.objects.new("cold", bpy.data.lights.new("cold", "POINT")); cold.data.energy = 0.0; cold.data.color = (0.4, 0.7, 1.0)
cold.location = (-0.07, -0.06, PZ + 0.03); S.collection.objects.link(cold)

# ---------- per-frame material values (handler) ----------
BODY = {}
def _upd(scene, *a):
    v = BODY.get(scene.frame_current)
    if v:
        L_P.data.body = v[0]; k = v[1]
        C_WR.default_value = (BLUE[0] + (REDW[0] - BLUE[0]) * k, BLUE[1] + (REDW[1] - BLUE[1]) * k, BLUE[2] + (REDW[2] - BLUE[2]) * k, 1)
        E_WR.default_value = 1.3 + 1.2 * k
bpy.app.handlers.frame_change_pre.append(_upd)

def place(o, x0, x1, f):
    ln = max(x1 - x0, 0.0001); o.location = ((x0 + x1) / 2, 0, PZ); o.scale = (1, 1, ln)
    o.keyframe_insert("location", frame=f); o.keyframe_insert("scale", frame=f)

P0, P1 = t4 + 0.1, t5 + 1.2       # pressure ramp
for f in range(0, N + 1):
    t = f / FPS
    loop = t >= T_LOOP
    # ice extent
    if loop or t < t2: iL = iR = -0.07; ice_on = False
    else:
        u = smooth((t - t2 - 0.2) / (t3 + 0.9 - t2 - 0.2)); iL = -0.07 - 0.03 * u; iR = -0.07 + 0.03 * u
        iR += 0.08 * smooth((t - t4) / (t5 + 0.9 - t4)); ice_on = u > 0.01
    place(WL, XL + 0.002, iL, f); place(WR, iR, XV - 0.002, f); place(ICE, iL, iR, f)
    if not ice_on: vis(ICE, False, f)
    vis(FROST, (t >= t2 and not loop), f)
    cold.data.energy = 0.0 if (loop or t < t2) else 0.6 * smooth((t - t2) / 0.5); cold.data.keyframe_insert("energy", frame=f)
    # pressure
    burst = (t >= T_B and not loop)
    pk = 0.0 if (loop or burst) else smooth((t - P0) / (P1 - P0))
    p = 4000 * pk
    txt = ("0 psi · split" if burst else f"+{int(round(p / 10) * 10):,} psi")
    BODY[f] = (txt, pk if not burst else 0.0)
    # bulge (pressure peak, before the split) + crack + spray
    bq = 0.0 if loop else (smooth((t - t6 + 0.1) / 0.55) if not burst else 1.0)
    vis(BULGE, bq > 0.01, f, base=(0.012 + 0.006 * bq, R_O + 0.003 * bq, R_O + 0.003 * bq))
    vis(CRACK, burst, f)
    for d, (vx, vy, vz, ph) in zip(DROPS, DV):
        if burst:
            tau = (t - T_B + ph) % 0.35
            d.location = (XC + vx * tau, -R_O - 0.004 + vy * tau, PZ + 0.002 + vz * tau - 4.9 * tau * tau); vis(d, True, f)
        else:
            d.location = (XC, 0, -1); vis(d, False, f)
        d.keyframe_insert("location", frame=f)
    # hand
    HAND.location = hand_off(t); HAND.keyframe_insert("location", frame=f)
    vis(HAND, t < T_H1 + 0.05 or loop, f)
    # labels
    vis(L_COLD, t2 + 0.2 <= t < t3, f)
    vis(L_PLUG, t3 + 0.3 <= t < t4 + 0.1, f)
    vis(L_PH, P0 - 0.1 <= t < T_B + 0.4 and not loop, f); vis(L_P, P0 - 0.1 <= t < T_B + 0.4 and not loop, f)
    vis(L_TAP, t4 <= t < t6 and not loop, f)
    vis(L_SPLIT, t7 - 0.1 <= t and not loop, f); vis(L_FINE, t7 + 0.4 <= t and not loop, f)

# ---------- camera ----------
cam = bpy.data.objects.new("cam", bpy.data.cameras.new("cam")); S.collection.objects.link(cam); S.camera = cam
cam.data.sensor_fit = "VERTICAL"; cam.data.sensor_height = 24; cam.data.clip_end = 20; cam.data.clip_start = 0.005
tgt = empty("tgt"); c = cam.constraints.new("TRACK_TO"); c.target = tgt
c.track_axis = "TRACK_NEGATIVE_Z"; c.up_axis = "UP_Y"
def fixed(pa, ta, pb=None, tb=None):
    pb = pb or pa; tb = tb or ta
    return (V(pa), V(ta), V(pb), V(tb))
HOOKP, HOOKT = (0.040, -0.80, PZ + 0.080), (0.040, 0.0, PZ + 0.002)
HOOK2 = (0.040, -0.77, PZ + 0.078)
PLP, PLT = (-0.035, -0.64, PZ + 0.065), (-0.045, 0.0, PZ + 0.006)
WP, WT = (0.050, -0.80, PZ + 0.080), (0.050, 0.0, PZ + 0.008)
CP, CT = (0.060, -0.68, PZ + 0.068), (0.060, 0.0, PZ + 0.008)
SEG = [
    (0.0, t2 - 0.05, fixed(HOOKP, HOOKT, HOOK2, HOOKT)),
    (t2 - 0.05, t2 + 0.55, fixed(HOOK2, HOOKT, PLP, PLT)),
    (t2 + 0.55, t4 - 0.05, fixed(PLP, PLT, (-0.035, -0.61, PZ + 0.063), PLT)),
    (t4 - 0.05, t4 + 0.50, fixed((-0.035, -0.61, PZ + 0.063), PLT, WP, WT)),
    (t4 + 0.50, t6 - 0.05, fixed(WP, WT, (0.050, -0.77, PZ + 0.078), WT)),
    (t6 - 0.05, t6 + 0.45, fixed((0.050, -0.77, PZ + 0.078), WT, CP, CT)),
    (t6 + 0.45, T_LOOP, fixed(CP, CT, (0.060, -0.65, PZ + 0.066), CT)),
    (T_LOOP, DUR + 0.01, fixed((0.060, -0.65, PZ + 0.066), CT, HOOKP, HOOKT)),
]
for f in range(0, N + 1):
    t = f / FPS
    sg = next((s for s in SEG if s[0] <= t < s[1]), SEG[-1])
    u = smooth((t - sg[0]) / (sg[1] - sg[0]))
    pa, ta, pb, tb = sg[2]; cam.location = pa.lerp(pb, u); cam.keyframe_insert("location", frame=f)
    tgt.location = ta.lerp(tb, u); tgt.keyframe_insert("location", frame=f)
    cam.data.lens = 35; cam.data.keyframe_insert("lens", frame=f)

json.dump({"t_loop": T_LOOP, "t_card": tc, "burst": T_B, "p0": P0, "p1": P1, "cuts": [s[0] for s in SEG[1:]]},
          open("/home/claude/reel/beats.json", "w"), indent=1)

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
