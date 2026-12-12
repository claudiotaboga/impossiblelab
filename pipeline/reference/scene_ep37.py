"""The Impossible Lab #37 - hot water does not freeze faster (W-lane myth-buster, winner family).
Usage: python3 scene.py [start end [step]] | [f1,f2,...] | [f]  [--force]   (no args = all frames)
"""
import bpy, addon_utils, math, random, sys, os, json, time
from mathutils import Vector
from config import FPS, FRAMES as N, DUR

random.seed(37)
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



# ================= episode 37: hot water doesn't freeze faster (W-lane myth-buster) =================
# Inside a freezer (-18 C). Hook: YOUR hand (bottom right, E22) sets a steaming hot cup next to a cold cup.
# Readouts above each cup: temperature + elapsed time. L3-L4 time-lapse: cold hits 0 C at 1 h 47 (ice), hot at 3 h 00.
# L5: amber "heat to lose" columns 22 vs 85. L6-L7: thermometer probes; moving the hot cup's probe 1 cm up into the
# colder top layer reads 0 C first -> the myth appears. After the card: hand lifts the hot cup back to the hook pose (loop).
M_WALL = noise_mat("wall", (0.20, 0.27, 0.36), (0.42, 0.50, 0.60), 9.0, 0.45)
M_SHELF = mat("shelf", (0.55, 0.60, 0.66), 0.35)
M_WIRE = mat("wire", (0.75, 0.78, 0.82), 0.25, 0.8)
M_GLASS = liquid("glass", (0.95, 0.97, 1.0), (0.9, 0.95, 1.0), 0.10)
M_SKIN = mat("skin", (0.55, 0.40, 0.30), 0.55)
M_SLEEVE = mat("sleeve", (0.05, 0.16, 0.42), 0.6)
M_ICE = mat("ice", (0.85, 0.93, 1.0), 0.15, 0, (0.75, 0.90, 1.0), 2.5)
M_PLATE = mat("plate", (0.02, 0.02, 0.03), 0.5)
M_WHITE = mat("lblw", (1, 1, 1), 0.4, 0, (1, 1, 1), 3.0)
M_AMB = mat("lbla", (1.0, 0.55, 0.08), 0.4, 0, (1.0, 0.5, 0.06), 3.0)
M_BLUEL = mat("bluel", (0.4, 0.8, 1.0), 0.4, 0, (0.4, 0.8, 1.0), 3.0)
M_PROBE = mat("probe", (0.7, 0.7, 0.72), 0.3, 0.9)
M_TIP = mat("tip", (0.9, 0.1, 0.05), 0.4, 0, (1.0, 0.1, 0.03), 2.0)
def glow_mat(name, col, strength, mixv):
    m = bpy.data.materials.new(name); m.use_nodes = True; nt = m.node_tree
    for n in list(nt.nodes):
        if n.type != "OUTPUT_MATERIAL": nt.nodes.remove(n)
    o = next(n for n in nt.nodes if n.type == "OUTPUT_MATERIAL")
    em = nt.nodes.new("ShaderNodeEmission"); em.inputs[0].default_value = (*col, 1); em.inputs[1].default_value = strength
    tr = nt.nodes.new("ShaderNodeBsdfTransparent"); mx = nt.nodes.new("ShaderNodeMixShader"); mx.inputs[0].default_value = mixv
    nt.links.new(tr.outputs[0], mx.inputs[1]); nt.links.new(em.outputs[0], mx.inputs[2]); nt.links.new(mx.outputs[0], o.inputs[0])
    return m, em.inputs[1]
M_HOTW, E_HOT = glow_mat("hotwater", (1.0, 0.25, 0.02), 2.0, 0.85)
E_HOTC = next(n for n in M_HOTW.node_tree.nodes if n.type == "EMISSION").inputs[0]
M_COLDW, _ = glow_mat("coldwater", (0.20, 0.55, 1.0), 1.2, 0.8)
M_STEAM, _ = glow_mat("steam", (0.95, 0.97, 1.0), 1.6, 0.22)
M_COL, _ = glow_mat("column", (1.0, 0.45, 0.05), 3.0, 0.6)

world = bpy.data.worlds.new("w"); S.world = world; world.use_nodes = True
WBG = world.node_tree.nodes["Background"]; WBG.inputs[0].default_value = (0.20, 0.28, 0.40, 1); WBG.inputs[1].default_value = 0.25
S.view_settings.exposure = -0.3

# ---------- timing ----------
t2, t3, t4, t5, t6, t7 = (L[i]["start"] for i in range(2, 8))
tc = CARD_START
T_LOOP = tc + 0.25
def clamp01(x): return max(0.0, min(1.0, x))
CX, CY, CR, CH = 0.062, 0.0, 0.036, 0.095   # cup centre x (+/-), radius, height
WH = 0.075                                    # water height
COLD_HOME = V((-CX, CY, 0.0)); HOT_HOME = V((CX, CY, 0.0))

# ---------- freezer interior ----------
box((0, 0.20, 0.15), (0.70, 0.02, 0.60), M_WALL, "back")
for sx in (-1, 1): box((sx * 0.30, 0.0, 0.15), (0.02, 0.50, 0.60), M_WALL, "side")
box((0, 0.0, -0.008), (0.62, 0.50, 0.016), M_SHELF, "shelf")
box((0, 0.0, 0.42), (0.62, 0.50, 0.02), M_WALL, "ceil")
for k in range(9):   # wire rail of the shelf above
    cyl_between((-0.29, -0.20 + 0.05 * k, 0.30), (0.29, -0.20 + 0.05 * k, 0.30), 0.003, M_WIRE, None, "wire", False, 6)
for k in range(10):  # frost lumps on the back corners
    o = sphere((random.choice((-0.27, 0.27)) + random.uniform(-0.02, 0.02), 0.18, random.uniform(0.0, 0.35)), random.uniform(0.01, 0.025), M_ICE, "frost", seg=10)

# ---------- cups ----------
def cup(name, home, wmat):
    E = empty(name, home)
    g = open_cyl(home + V((0, 0, CH / 2 + 0.003)), CR, CH, M_GLASS, name + "_glass", thick=0.0)
    g.parent = E; g.location = (0, 0, CH / 2 + 0.003)
    b = cyl(home + V((0, 0, 0.0015)), CR, 0.003, M_GLASS, name + "_base", verts=40); b.parent = E; b.location = (0, 0, 0.0015)
    w = cyl(home, CR * 0.94, WH, wmat, name + "_water", verts=40); w.parent = E; w.location = (0, 0, 0.004 + WH / 2)
    noshadow(w)
    ice = cyl(home, CR * 0.95, 0.012, M_ICE, name + "_ice", verts=40); ice.parent = E; ice.location = (0, 0, 0.004 + WH - 0.004)
    return E, ice
COLD, ICE_C = cup("cold", COLD_HOME, M_COLDW)
HOT, ICE_H = cup("hot", HOT_HOME, M_HOTW)

# ---------- your hand (E22) gripping the hot cup ----------
HAND = empty("hand")
B0 = V((CX + CR + 0.012, -0.005, 0.055))
PALM = B0 + V((0.012, 0.0, 0.0))
pm = sphere(PALM, 1.0, M_SKIN, "palm", HAND, 18); pm.scale = (0.022, 0.045, 0.055)
for k, dz in enumerate((0.030, 0.010, -0.010, -0.028)):   # fingers curl round the front of the cup
    a = B0 + V((0.0, -0.030, dz)); b = B0 + V((-0.040, -0.038, dz * 0.9))
    cyl_between(a, b, 0.0105, M_SKIN, HAND, "finger", True, 10)
cyl_between(B0 + V((0.0, 0.02, 0.035)), B0 + V((-0.03, 0.035, 0.05)), 0.012, M_SKIN, HAND, "thumb", True, 10)
FA_END = PALM + V((0.28, -0.45, -0.40))
cyl_between(PALM + V((0.02, -0.01, -0.03)), FA_END, 0.040, M_SKIN, HAND, "forearm", True, 16)
cyl_between(PALM + V((0.12, -0.17, -0.17)), FA_END + V((0.05, -0.08, -0.07)), 0.055, M_SLEEVE, HAND, "cuff", True, 16)
LIFT = V((0.015, -0.06, 0.055))       # hook pose: cup held up and toward you
T_SET0, T_SET1 = 0.15, 1.30          # cup moves down onto the shelf
T_OFF0, T_OFF1 = 1.45, 2.05          # hand leaves
T_BACK0, T_BACK1, T_UP1 = T_LOOP + 0.05, T_LOOP + 0.45, DUR - 0.12
def hot_off(t):
    if t >= T_LOOP:
        return LIFT * smooth((t - T_BACK1) / (T_UP1 - T_BACK1))
    return LIFT * (1 - smooth((t - T_SET0) / (T_SET1 - T_SET0)))
def hand_off(t):
    away = V((0.12, -0.20, -0.22))
    if t >= T_LOOP:
        return away * (1 - smooth((t - T_BACK0) / (T_BACK1 - T_BACK0))) + hot_off(t)
    return hot_off(t) + away * smooth((t - T_OFF0) / (T_OFF1 - T_OFF0))

# ---------- steam over the hot cup ----------
STEAM = [noshadow(sphere((0, 0, 0), 0.0065, M_STEAM, "steam", seg=8)) for _ in range(20)]

# ---------- readouts (temperature + elapsed time) ----------
RZ = 0.150
def readout(x, mtxt):
    pl = box((x, -0.02, RZ), (0.090, 0.004, 0.040), M_PLATE, "rplate"); noshadow(pl)
    t_ = label("", (x, -0.025, RZ), 0.0135, mtxt); return pl, t_
RP_C, RT_C = readout(-CX, M_BLUEL)
RP_H, RT_H = readout(CX, M_AMB)
for o in (RT_C, RT_H): o.data.align_y = "CENTER"; o.data.space_line = 1.05

# ---------- heat-to-lose columns (L5) ----------
COLS = []
for x, h, txt in ((-CX, 0.022, "22°"), (CX, 0.085, "85°")):
    c_ = cyl((x, CY, 0.0), 0.026, 1.0, M_COL, "column", verts=28); noshadow(c_)
    lb = label(txt, (x, -0.04, 0.0), 0.020, M_AMB)
    COLS.append((c_, lb, h))
L_LOSE = label("HEAT TO LOSE", (-CX, -0.05, 0.178), 0.0125, M_WHITE)

# ---------- probes (L6-L7) ----------
def probe(x, name):
    E = empty(name)
    cyl((x, 0.008, 0.17), 0.0028, 0.20, M_PROBE, name + "_rod", verts=10).parent = E
    sphere((x, 0.008, 0.07), 0.0045, M_TIP, name + "_tip", E, 10)
    return E
PR_C = probe(-CX, "probec"); PR_H = probe(CX, "probeh")
TIP0 = 0.045        # tip z, both probes; hot probe moves up 1 cm at L7
BR = [box((0, 0, 0), (0.016, 0.003, 0.0015), M_WHITE, "brk") for _ in range(2)]
L_CM = label("1 cm", (CX - CR - 0.013, -0.045, TIP0 + 0.005), 0.0115, M_WHITE, align="RIGHT")

# ---------- lights ----------
key = bpy.data.objects.new("key", bpy.data.lights.new("key", "AREA")); key.data.energy = 7; key.data.size = 0.5
key.data.color = (1.0, 0.95, 0.90); key.location = (0.25, -0.55, 0.45); key.rotation_euler = (math.radians(50), 0, math.radians(25)); S.collection.objects.link(key)
top = bpy.data.objects.new("top", bpy.data.lights.new("top", "AREA")); top.data.energy = 5; top.data.size = 0.4
top.data.color = (0.80, 0.90, 1.0); top.location = (0.0, 0.0, 0.40); S.collection.objects.link(top)
fill = bpy.data.objects.new("fill", bpy.data.lights.new("fill", "AREA")); fill.data.energy = 3; fill.data.size = 0.6
fill.data.color = (0.75, 0.85, 1.0); fill.location = (-0.35, -0.5, 0.25); fill.rotation_euler = (math.radians(60), 0, math.radians(-40)); S.collection.objects.link(fill)

# ---------- physics of the readouts (Burridge & Linden 2016: 21.8 C -> 0 C in 107 min, 84.7 C -> 0 C in 180 min, -18 C freezer) ----------
TC0, TH0, TF = 22.0, 85.0, -18.0
MC, MH = 107.0, 180.0
KC = math.log((TC0 - TF) / -TF) / MC; KH = math.log((TH0 - TF) / -TF) / MH
TL0, TL1, TL2 = t3 + 0.1, t3 + 2.05, t4 + 1.35   # time-lapse: 0 -> 107 min -> 180 min
def minutes(t):
    if t >= T_LOOP or t < TL0: return 0.0
    if t < TL1: return MC * smooth((t - TL0) / (TL1 - TL0)) if False else MC * ((t - TL0) / (TL1 - TL0))
    if t < TL2: return MC + (MH - MC) * ((t - TL1) / (TL2 - TL1))
    return MH
def temp(t0, k, m): return max(0.0, TF + (t0 - TF) * math.exp(-k * m))
def hm(m): m = int(round(m)); return f"{m // 60} h {m % 60:02d}"

BODY = {}
def _upd(scene, *a):
    v = BODY.get(scene.frame_current)
    if v:
        RT_C.data.body, RT_H.data.body = v[0], v[1]; E_HOT.default_value = v[2]
        k = v[3]; E_HOTC.default_value = (0.20 + 0.80 * k, 0.55 - 0.30 * k, 1.0 - 0.98 * k, 1)
bpy.app.handlers.frame_change_pre.append(_upd)

def phase(t):
    if t >= T_LOOP: return "hook"
    if t < t5 - 0.05: return "race"
    if t < t6 - 0.05: return "cols"
    return "probe"
for f in range(0, N + 1):
    t = f / FPS; ph = phase(t); m = minutes(t)
    tcd, thd = temp(TC0, KC, m), temp(TH0, KH, m)
    if ph == "probe":
        moved = smooth((t - (t7 + 0.9)) / 0.5)
        bc = "4°C"
        bh = "0°C ✓" if moved > 0.6 else "4°C"
        BODY[f] = (bc, bh, 1.2, 0.0)
    else:
        bc = (f"0°C ✓\n{hm(MC)}" if m >= MC else f"{tcd:.0f}°C\n{hm(m)}")
        bh = (f"0°C ✓\n{hm(MH)}" if m >= MH else f"{thd:.0f}°C\n{hm(m)}")
        kk = clamp01(thd / 40); BODY[f] = (bc, bh, 1.2 + 1.2 * kk, kk)
    # hot cup + hand
    HOT.location = HOT_HOME + hot_off(t); HOT.keyframe_insert("location", frame=f)
    HAND.location = hand_off(t); HAND.keyframe_insert("location", frame=f)
    vis(HAND, t < T_OFF1 + 0.05 or t >= T_LOOP, f)
    # ice
    ic = ph in ("race", "cols") and m >= MC
    ih = ph in ("race", "cols") and m >= MH
    vis(ICE_C, ic, f); vis(ICE_H, ih, f)
    # readouts
    show_r = ph in ("hook", "race", "probe")
    for o in (RP_C, RT_C): vis(o, show_r, f)
    for o in (RP_H, RT_H): vis(o, show_r and not (t < T_SET1 - 0.1 or t >= T_LOOP + 0.05), f)
    # steam (fades as the hot cup cools)
    ns = int(round(20 * clamp01((thd - 25) / 60))) if ph in ("hook", "race") else 0
    hp = HOT_HOME + hot_off(t)
    for i, s in enumerate(STEAM):
        if i < ns:
            u = (t * 0.6 + i / 20 + 0.17 * i) % 1.0
            s.location = hp + V((0.018 * math.sin(i * 2.3) + 0.012 * math.sin(5 * u + i), 0.012 * math.cos(i * 1.7), WH + 0.01 + 0.10 * u))
            k = (1 - u) * min(1, u * 5) * 1.2; vis(s, True, f, base=(k, k, k * 1.5))
        else:
            s.location = (0, 0, -1); vis(s, False, f)
        s.keyframe_insert("location", frame=f)
    # columns
    gr = smooth((t - (t5 + 0.0)) / 0.45)
    for c_, lb, h in COLS:
        hh = max(h * gr, 0.0005)
        c_.location = (c_.location.x, CY, CH + 0.004 + hh / 2); c_.keyframe_insert("location", frame=f)
        vis(c_, ph == "cols", f, base=(1, 1, hh))
        lb.location = (lb.location.x, -0.04, CH + 0.004 + hh + 0.016); lb.keyframe_insert("location", frame=f)
        vis(lb, ph == "cols" and gr > 0.5, f)
    vis(L_LOSE, ph == "cols" and gr > 0.5, f)
    # probes
    moved = smooth((t - (t7 + 0.4)) / 0.5) if ph == "probe" else 0.0
    PR_C.location = (0, 0, TIP0 - 0.07); PR_H.location = (0, 0, TIP0 - 0.07 + 0.010 * moved)
    PR_C.keyframe_insert("location", frame=f); PR_H.keyframe_insert("location", frame=f)
    vis(PR_C, ph == "probe", f); vis(PR_H, ph == "probe", f)
    for j, b in enumerate(BR):
        b.location = (CX - CR - 0.004, -0.04, TIP0 + 0.010 * j); b.keyframe_insert("location", frame=f)
        vis(b, ph == "probe" and t >= t7 + 0.9, f)
    vis(L_CM, ph == "probe" and t >= t7 + 0.9, f)
    for o in (L_CM,): o.keyframe_insert("location", frame=f)

# ---------- camera ----------
cam = bpy.data.objects.new("cam", bpy.data.cameras.new("cam")); S.collection.objects.link(cam); S.camera = cam
cam.data.sensor_fit = "VERTICAL"; cam.data.sensor_height = 24; cam.data.clip_end = 20; cam.data.clip_start = 0.005
tgt = empty("tgt"); c = cam.constraints.new("TRACK_TO"); c.target = tgt
c.track_axis = "TRACK_NEGATIVE_Z"; c.up_axis = "UP_Y"
def fixed(pa, ta, pb=None, tb=None):
    pb = pb or pa; tb = tb or ta
    return (V(pa), V(ta), V(pb), V(tb))
HOOKP, HOOKT = (0.010, -0.74, 0.11), (0.0, 0.0, 0.060)
SEG = [
    (0.0, t3 - 0.05, fixed(HOOKP, HOOKT, (0.010, -0.71, 0.11), HOOKT), 35, 35),
    (t3 - 0.05, t5 - 0.05, fixed((0.0, -0.72, 0.10), (0.0, 0.0, 0.060), (0.0, -0.68, 0.10), (0.0, 0.0, 0.060)), 35, 35),
    (t5 - 0.05, t6 - 0.05, fixed((0.0, -0.76, 0.12), (0.0, 0.0, 0.085), (0.0, -0.74, 0.12), (0.0, 0.0, 0.085)), 35, 35),
    (t6 - 0.05, T_LOOP, fixed((0.0, -0.66, 0.09), (0.0, 0.0, 0.055), (0.0, -0.58, 0.085), (0.0, 0.0, 0.055)), 35, 35),
    (T_LOOP, DUR + 0.01, fixed((0.010, -0.71, 0.11), HOOKT, HOOKP, HOOKT), 35, 35),
]
for f in range(0, N + 1):
    t = f / FPS
    seg = next((s for s in SEG if s[0] <= t < s[1]), SEG[-1])
    u = smooth((t - seg[0]) / (seg[1] - seg[0]))
    pa, ta, pb, tb = seg[2]; p = pa.lerp(pb, u); q = ta.lerp(tb, u)
    cam.location = p; cam.keyframe_insert("location", frame=f)
    tgt.location = q; tgt.keyframe_insert("location", frame=f)
    cam.data.lens = seg[3] + (seg[4] - seg[3]) * u; cam.data.keyframe_insert("lens", frame=f)

json.dump({"t_loop": T_LOOP, "t_card": tc, "cuts": [s[0] for s in SEG[1:]], "cold0": TL0 + (TL1 - TL0) * 1.0, "hot0": TL2,
           "set": T_SET1, "move": t7 + 0.4, "cols": t5}, open("/home/claude/reel/beats.json", "w"), indent=1)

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
