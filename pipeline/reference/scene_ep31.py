"""The Impossible Lab TIL-31 - the microwave myth: same soup, plate vs mug (EXPLORE X1-d, lane C, E27 r1).
Usage: python3 scene.py [start end [step]] | [f1,f2,...] | [f]  [--force]   (no args = all frames)
"""
import bpy, addon_utils, math, random, sys, os, json, time
from mathutils import Vector
from config import FPS, FRAMES as N, DUR

random.seed(31)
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


# ================= TIL-31: the microwave myth (EXPLORE X1-d in the E27 "same ___, one change" frame, lane C) =================
# Hook (t = 0): looking into an open microwave, the SAME tomato soup in a wide shallow plate (left) and a deep mug (right),
# a "?" over each: which one is still cold inside? L2: wider, timer 2:00 -> 0:00, amber wave dashes enter both. L3: cut-away
# thermal view: the hot shell grows to about 3 cm from every surface (bracket "3 cm"). L4: push in on the plate: hot all
# through. L5: push in on the mug: blue middle, heat seeps in slowly. L6/L7: a spoon stirs, the mug evens out; STAND 3 MIN.
# Last ~1 s: back to the hook framing (loop).
PX, MX = -0.095, 0.105          # plate / mug centres (x); both at y = 0
Z0 = 0.010                      # base on the glass tray
R_PS, H_PS = 0.110, 0.020       # plate soup radius / depth
R_MS, H_MS = 0.045, 0.085       # mug soup radius / depth (9 cm wide)
R_MO, MB = 0.051, 0.006         # mug outer radius, mug bottom thickness
PD = 0.008                      # plate slab thickness
Z_PS = Z0 + PD + H_PS / 2       # plate soup centre z
Z_MS = Z0 + MB + H_MS / 2       # mug soup centre z
REACH = 0.03                    # ~3 cm (USDA FSIS: 1-1.5 in)

M_BODY = mat("mwbody", (0.06, 0.06, 0.07), 0.4, 0.3)
M_CAV = mat("cavity", (0.78, 0.76, 0.70), 0.45, 0.2)
M_TRAY = mat("tray", (0.75, 0.85, 0.85), 0.05, 0.0)
M_CER = mat("ceramic", (0.92, 0.92, 0.90), 0.25)
M_MUGC = mat("mugcer", (0.10, 0.32, 0.55), 0.3)
M_STEEL = mat("steel", (0.8, 0.8, 0.82), 0.18, 1.0)
M_COUNT = noise_mat("counter", (0.55, 0.50, 0.44), (0.66, 0.62, 0.55), 12.0, 0.4)
M_KWALL = tiles("kwall", (0.80, 0.78, 0.72), (0.55, 0.53, 0.50), 6.0)
M_RAY = mat("ray", (1.0, 0.6, 0.1), 0.4, 0, (1.0, 0.55, 0.08), 9.0)
M_AMB = mat("lbla", (1.0, 0.55, 0.08), 0.4, 0, (1.0, 0.5, 0.06), 4.0)
M_WHITE = mat("lblw", (1, 1, 1), 0.4, 0, (1, 1, 1), 3.0)
M_BLUE = mat("lblb", (0.35, 0.6, 1.0), 0.4, 0, (0.35, 0.6, 1.0), 4.0)
M_RED = mat("lblr", (1.0, 0.3, 0.15), 0.4, 0, (1.0, 0.3, 0.15), 4.0)
M_PLATE = mat("lplate", (0.02, 0.02, 0.03), 0.6)
M_GLOWP = mat("panelglow", (0.1, 1.0, 0.4), 0.4, 0, (0.1, 1.0, 0.4), 3.0)

world = bpy.data.worlds.new("w"); S.world = world; world.use_nodes = True
WBG = world.node_tree.nodes["Background"]; WBG.inputs[0].default_value = (0.45, 0.42, 0.38, 1); WBG.inputs[1].default_value = 0.4
S.view_settings.exposure = -0.2

t2, t3, t4, t5, t6, t7 = (L[i]["start"] for i in range(2, 8))
tc = CARD_START
T_LOOP = 14.0
def clamp01(x): return max(0.0, min(1.0, x))

# ---------- heat material: plain soup -> thermal map (distance to the nearest surface / delta) -> stirred ----------
HEATNODES = []
def heat_mat(name, R, H, C):
    m = bpy.data.materials.new(name); m.use_nodes = True; nt = m.node_tree; nd = nt.nodes; ln = nt.links.new
    b = nd["Principled BSDF"]; b.inputs["Roughness"].default_value = 0.35
    # NOTE: TexCoord "Object" returned 0 in this bpy build -> world Position minus the container centre
    geo = nd.new("ShaderNodeNewGeometry"); sub = nd.new("ShaderNodeVectorMath"); sub.operation = "SUBTRACT"
    ln(geo.outputs["Position"], sub.inputs[0]); sub.inputs[1].default_value = C
    sep = nd.new("ShaderNodeSeparateXYZ"); ln(sub.outputs[0], sep.inputs[0])
    cmb = nd.new("ShaderNodeCombineXYZ"); ln(sep.outputs[0], cmb.inputs[0]); ln(sep.outputs[1], cmb.inputs[1])
    vl = nd.new("ShaderNodeVectorMath"); vl.operation = "LENGTH"; ln(cmb.outputs[0], vl.inputs[0])
    def op(o, a, b_=None, va=None, vb=None):
        n = nd.new("ShaderNodeMath"); n.operation = o
        if a is not None: ln(a, n.inputs[0])
        else: n.inputs[0].default_value = va
        if b_ is not None: ln(b_, n.inputs[1])
        elif vb is not None: n.inputs[1].default_value = vb
        return n.outputs[0]
    dr = op("SUBTRACT", None, vl.outputs["Value"], va=R)              # R - r
    az = op("ABSOLUTE", sep.outputs[2])
    dz = op("SUBTRACT", None, az, va=H / 2)                            # H/2 - |z|
    d = op("MINIMUM", dr, dz)
    dv = nd.new("ShaderNodeValue"); dv.outputs[0].default_value = 0.001
    h = op("DIVIDE", d, dv.outputs[0])
    rp = nd.new("ShaderNodeValToRGB"); el = rp.color_ramp.elements
    el[0].position = 0.0; el[0].color = (1.0, 0.05, 0.02, 1); el[1].position = 1.0; el[1].color = (0.03, 0.12, 1.0, 1)
    e = el.new(0.35); e.color = (1.0, 0.50, 0.03, 1)
    e = el.new(0.68); e.color = (0.15, 0.55, 0.95, 1)
    ln(h, rp.inputs[0])
    m1 = nd.new("ShaderNodeMix"); m1.data_type = "RGBA"; m1.inputs[6].default_value = (0.62, 0.16, 0.05, 1)
    ln(rp.outputs[0], m1.inputs[7])
    m2 = nd.new("ShaderNodeMix"); m2.data_type = "RGBA"; ln(m1.outputs[2], m2.inputs[6]); m2.inputs[7].default_value = (1.0, 0.36, 0.03, 1)
    ln(m2.outputs[2], b.inputs["Base Color"]); ln(m2.outputs[2], b.inputs["Emission Color"])
    HEATNODES.append((dv, m1, m2, b))
    return m
M_HP = heat_mat("heatplate", R_PS, H_PS, (PX, 0, Z_PS))
M_HM = heat_mat("heatmug", R_MS, H_MS, (MX, 0, Z_MS))
def key_heat(f, delta, thermal, stir):
    for dv, m1, m2, b in HEATNODES:
        dv.outputs[0].default_value = max(delta, 0.0005); dv.outputs[0].keyframe_insert("default_value", frame=f)
        m1.inputs[0].default_value = thermal; m1.inputs[0].keyframe_insert("default_value", frame=f)
        m2.inputs[0].default_value = stir; m2.inputs[0].keyframe_insert("default_value", frame=f)
        b.inputs["Emission Strength"].default_value = 0.55 * thermal; b.inputs["Emission Strength"].keyframe_insert("default_value", frame=f)

def half(o, keep_back=True):
    """cut a mesh at local y = 0, keep y > 0, fill the cut face"""
    bpy.context.view_layer.objects.active = o; bpy.ops.object.mode_set(mode="EDIT")
    bm = bmesh.from_edit_mesh(o.data)
    res = bmesh.ops.bisect_plane(bm, geom=bm.verts[:] + bm.edges[:] + bm.faces[:], plane_co=(0, 0, 0), plane_no=(0, 1, 0), clear_inner=True)
    cut = [g for g in res["geom_cut"] if isinstance(g, bmesh.types.BMEdge)]
    bmesh.ops.contextual_create(bm, geom=cut)
    bmesh.update_edit_mesh(o.data); bpy.ops.object.mode_set(mode="OBJECT")
    return o
def ring_shell(loc, r, h, m, name, thick, cut):
    o = open_cyl(loc, r, h, m, name, thick=0, verts=64)
    if cut:
        bpy.context.view_layer.objects.active = o; bpy.ops.object.mode_set(mode="EDIT")
        bm = bmesh.from_edit_mesh(o.data)
        bmesh.ops.bisect_plane(bm, geom=bm.verts[:] + bm.edges[:] + bm.faces[:], plane_co=(0, 0, 0), plane_no=(0, 1, 0), clear_inner=True)
        bmesh.update_edit_mesh(o.data); bpy.ops.object.mode_set(mode="OBJECT")
    sol = o.modifiers.new("shell", "SOLIDIFY"); sol.thickness = thick; sol.offset = 1.0
    return o

# ---------- kitchen + microwave ----------
box((0, 0.2, -0.33), (2.4, 1.4, 0.60), M_COUNT, "counter")          # top at z = -0.03
box((0, 0.75, 0.6), (2.4, 0.05, 1.6), M_KWALL, "kwall")
# microwave: cavity x -0.29..0.25, y -0.20..0.22, z 0..0.28 ; panel on the right
box((-0.02, 0.24, 0.14), (0.62, 0.04, 0.34), M_CAV, "cavback")
box((-0.31, 0.02, 0.14), (0.04, 0.48, 0.34), M_CAV, "cavL")
box((0.27, 0.02, 0.14), (0.04, 0.48, 0.34), M_CAV, "cavR")
box((-0.02, 0.02, 0.30), (0.62, 0.48, 0.04), M_CAV, "cavTop")
box((-0.02, 0.02, -0.015), (0.62, 0.48, 0.03), M_CAV, "cavFloor")
box((-0.02, 0.03, 0.34), (0.72, 0.52, 0.04), M_BODY, "bodyTop")
box((-0.345, 0.03, 0.14), (0.03, 0.52, 0.44), M_BODY, "bodyL")
box((0.36, 0.03, 0.14), (0.18, 0.52, 0.44), M_BODY, "panel")
box((0.36, -0.215, 0.24), (0.11, 0.01, 0.045), M_GLOWP, "display")
for k in range(3):
    cyl((0.36, -0.215, 0.13 - k * 0.055), 0.016, 0.01, M_STEEL, "knob", rot=(math.pi / 2, 0, 0))
DOOR = empty("door", (-0.36, -0.215, 0.14))
box((0.30, -0.012, 0), (0.60, 0.024, 0.42), M_BODY, "doorbody", DOOR)
box((0.27, -0.026, 0), (0.42, 0.006, 0.28), M_GLASS := mat("glass", (0.05, 0.07, 0.08), 0.08), "doorglass", DOOR)
DOOR.rotation_euler = (0, 0, math.radians(-118))
TRAY = cyl((-0.01, 0.0, 0.004), 0.20, 0.006, M_TRAY, "tray", verts=64)

# ---------- full containers (hook + wide shot) ----------
FULL = []
FULL.append(cyl((PX, 0, Z0 + PD / 2), R_PS + 0.008, PD, M_CER, "plateslab", verts=64))
FULL.append(ring_shell((PX, 0, Z0 + PD + 0.012), R_PS + 0.008, 0.024, M_CER, "platerim", 0.004, False))
FULL.append(cyl((PX, 0, Z_PS), R_PS, H_PS, M_HP, "platesoup", verts=64))
FULL.append(cyl((MX, 0, Z0 + MB / 2), R_MO, MB, M_MUGC, "mugbot", verts=48))
FULL.append(ring_shell((MX, 0, Z0 + 0.05), R_MO - 0.004, 0.10, M_MUGC, "mugwall", 0.005, False))
FULL.append(cyl((MX, 0, Z_MS), R_MS + 0.001, H_MS, M_HM, "mugsoup", verts=48))
# ---------- cut-away containers (thermal view) ----------
CUT = []
CUT.append(half(cyl((PX, 0, Z0 + PD / 2), R_PS + 0.008, PD, M_CER, "c_plateslab", verts=64)))
CUT.append(ring_shell((PX, 0, Z0 + PD + 0.012), R_PS + 0.008, 0.024, M_CER, "c_platerim", 0.004, True))
CUT.append(half(cyl((PX, 0, Z_PS), R_PS, H_PS, M_HP, "c_platesoup", verts=64)))
CUT.append(half(cyl((MX, 0, Z0 + MB / 2), R_MO, MB, M_MUGC, "c_mugbot", verts=48)))
CUT.append(ring_shell((MX, 0, Z0 + 0.05), R_MO - 0.005, 0.10, M_MUGC, "c_mugwall", 0.005, True))
CUT.append(half(cyl((MX, 0, Z_MS), R_MS, H_MS, M_HM, "c_mugsoup", verts=48)))
for sx in (-1, 1):   # cut faces of the mug wall
    CUT.append(box((MX + sx * (R_MO - 0.0028), 0.0006, Z0 + 0.05), (0.0056, 0.0012, 0.10), M_MUGC, "c_mugedge"))
    CUT.append(box((PX + sx * (R_PS + 0.006), 0.0006, Z0 + PD + 0.012), (0.004, 0.0012, 0.024), M_CER, "c_plateedge"))
CUT.append(box((MX, 0.0006, Z0 + MB / 2), (2 * R_MO, 0.0012, MB), M_MUGC, "c_mugbase"))
HANDLE = empty("handle", (MX + R_MO + 0.012, 0, Z0 + 0.055))
bpy.ops.mesh.primitive_torus_add(major_radius=0.026, minor_radius=0.0065, major_segments=40, minor_segments=10, location=(0, 0, 0), rotation=(math.pi / 2, 0, 0))
h_ = bpy.context.object; link(h_, M_MUGC, HANDLE); bpy.ops.object.shade_smooth()

# ---------- spoon ----------
SPOON = empty("spoon")
sb = sphere((0, 0, 0), 1.0, M_STEEL, "spoonbowl", SPOON, 20); sb.scale = (0.012, 0.018, 0.005)
cyl_between((0, 0.012, 0.002), (0, 0.02, 0.17), 0.0035, M_STEEL, SPOON, "spoonhandle", caps=False, verts=12)

# ---------- wave dashes ----------
RAYS = []   # (obj, start, end, phase)
def ray(s, e, ph):
    bpy.ops.mesh.primitive_cylinder_add(vertices=10, radius=0.0028, depth=0.026); o = bpy.context.object; o.name = "ray"
    link(o, M_RAY); noshadow(o); o.rotation_mode = "QUATERNION"; o.rotation_quaternion = (V(e) - V(s)).to_track_quat("Z", "Y")
    RAYS.append((o, V(s), V(e), ph))
ZPT, ZMT = Z0 + PD + H_PS, Z0 + MB + H_MS
for k, x in enumerate((PX - 0.065, PX, PX + 0.065)):
    ray((x, -0.004, 0.27), (x, -0.004, Z0 + PD + 0.002), 0.3 * k)
ray((-0.28, -0.004, Z_PS), (PX - R_PS + REACH, -0.004, Z_PS), 0.45)
for k, x in enumerate((MX - 0.022, MX + 0.022)):
    ray((x, -0.004, 0.27), (x, -0.004, ZMT - REACH), 0.15 + 0.35 * k)
for k, z in enumerate((Z_MS - 0.022, Z_MS + 0.02)):
    ray((0.25, -0.004, z), (MX + R_MS - REACH, -0.004, z), 0.6 * k + 0.1)

# ---------- labels ----------
L_PLATE = label("PLATE", (PX, -0.02, 0.135), 0.024, M_WHITE)
L_MUG = label("MUG", (MX, -0.02, 0.150), 0.024, M_WHITE)
Q1 = label("?", (PX, -0.02, 0.180), 0.040, M_AMB)
Q2 = label("?", (MX, -0.02, 0.195), 0.040, M_AMB)
L_HOT = label("HOT ALL THROUGH", (PX, -0.02, 0.085), 0.016, M_RED)
L_COLD = label("COLD MIDDLE", (MX, -0.03, 0.128), 0.011, M_BLUE)
L_3CM = label("3 cm", (MX + R_MS - REACH / 2, -0.012, Z_MS + 0.012), 0.0085, M_WHITE)
BR = [box((MX + R_MS - REACH / 2, -0.008, Z_MS), (REACH, 0.0015, 0.0015), M_WHITE, "brk"),
      box((MX + R_MS, -0.008, Z_MS), (0.0015, 0.0015, 0.008), M_WHITE, "brk"),
      box((MX + R_MS - REACH, -0.008, Z_MS), (0.0015, 0.0015, 0.008), M_WHITE, "brk")]
for o in BR: noshadow(o)
L_STAND = label("STAND 3 MIN", (MX, -0.03, 0.150), 0.012, M_AMB)
L_STIR = label("STIR", (MX, -0.03, 0.150), 0.012, M_WHITE)

# ---------- lights ----------
def area(name, e, size, col, loc, rot):
    o = bpy.data.objects.new(name, bpy.data.lights.new(name, "AREA")); o.data.energy = e; o.data.size = size
    o.data.color = col; o.location = loc; o.rotation_euler = rot; S.collection.objects.link(o); return o
CAVL = area("cavlight", 6, 0.25, (1.0, 0.86, 0.62), (0.0, 0.0, 0.275), (0, 0, 0))
area("key", 40, 0.8, (1.0, 0.95, 0.88), (-0.25, -0.9, 0.55), (math.radians(60), 0, math.radians(-15)))
area("fill", 14, 0.8, (0.8, 0.88, 1.0), (0.5, -0.7, 0.3), (math.radians(70), 0, math.radians(35)))
area("room", 60, 2.0, (1.0, 0.95, 0.9), (0, -0.4, 1.4), (0, 0, 0))

# ---------- animation ----------
T_TH0 = t3 + 0.05                 # thermal view on
T_DEL = (t3 + 0.35, t3 + 2.0)     # hot shell grows to ~3 cm
T_STIR = (t7 + 0.05, t7 + 1.05)
TIMES = {}
for f in range(0, N + 1):
    t = f / FPS
    cutv = t3 - 0.05 <= t < T_LOOP
    for o in FULL: vis(o, not cutv, f)
    for o in CUT: vis(o, cutv, f)
    # heat
    thermal = clamp01((t - T_TH0) / 0.35) if t < T_LOOP else 0.0
    delta = REACH * smooth((t - T_DEL[0]) / (T_DEL[1] - T_DEL[0])) + 0.006 * smooth((t - t5) / (t6 - t5 + 1.0))
    stir = smooth((t - T_STIR[0]) / (T_STIR[1] - T_STIR[0])) * 0.85 if t < T_LOOP else 0.0
    key_heat(f, delta, thermal, stir)
    # microwave light: warmer while cooking
    cook = t2 - 0.05 <= t < t4
    CAVL.data.energy = 14 if cook else 6; CAVL.data.keyframe_insert("energy", frame=f)
    # waves
    for o, s, e, ph in RAYS:
        on = cook and t >= t2 + 0.1
        L_ = (e - s).length; u = ((t - t2) * 0.55 / L_ + ph) % 1.0 if on else 0.0
        o.location = s.lerp(e, u); o.keyframe_insert("location", frame=f)
        vis(o, on and u < 0.97, f)
    # labels
    hookish = t < t2 - 0.05 or t >= T_LOOP
    for o in (Q1, Q2): vis(o, hookish, f)
    for o in (L_PLATE, L_MUG): vis(o, t < t3 - 0.05 or t >= T_LOOP, f)
    vis(L_HOT, t4 + 0.25 <= t < t5 - 0.05, f)
    vis(L_COLD, t5 + 0.35 <= t < t7, f)
    for o in BR + [L_3CM]: vis(o, T_DEL[1] - 0.6 <= t < t4 - 0.05, f)
    vis(L_STIR, T_STIR[0] <= t < T_STIR[1], f)
    vis(L_STAND, T_STIR[1] <= t < T_LOOP, f)
    # spoon: descends in L6, stirs in L7
    sp_on = t6 - 0.05 <= t < T_LOOP
    if t < t7:
        a_ = smooth((t - t6) / 0.6); pos = V((MX + 0.012, 0.018, ZMT + 0.10 - 0.07 * a_)); ang = 0.0
    else:
        w = (t - t7) * 2 * math.pi * 1.6 if t < T_STIR[1] + 0.2 else (T_STIR[1] + 0.2 - t7) * 2 * math.pi * 1.6
        pos = V((MX + 0.016 * math.cos(w), 0.020 + 0.008 * math.sin(w), ZMT - 0.035)); ang = w
    SPOON.location = pos; SPOON.keyframe_insert("location", frame=f)
    SPOON.rotation_euler = (0, math.radians(12), 0); SPOON.keyframe_insert("rotation_euler", frame=f)
    vis(SPOON, sp_on, f)
    TIMES[f] = None if not cook else 120 * (1 - clamp01((t - t2 - 0.2) / (t4 - t2 - 0.6)))

HUD = empty("hud")
TIMER = text("2:00", (-0.26, 0.30, 0), (0, 0, 0), 0.13, M_GLOWP, "CENTER", HUD); TIMER.data.font = FNT; noshadow(TIMER)
TIMER_PL = box((-0.26, 0.315, -0.003), (0.40, 0.22, 0.002), M_PLATE, "timerbg", HUD); noshadow(TIMER_PL)
TIMER_LB = text("BOTH · SAME POWER", (-0.26, 0.385, 0), (0, 0, 0), 0.036, M_WHITE, "CENTER", HUD); TIMER_LB.data.font = FNT; noshadow(TIMER_LB)
def upd(scene, depsgraph=None):
    v = TIMES.get(scene.frame_current)
    TIMER.data.body = "2:00" if v is None else f"{int(v) // 60}:{int(v) % 60:02d}"
bpy.app.handlers.frame_change_pre.append(upd)

# ---------- camera ----------
cam = bpy.data.objects.new("cam", bpy.data.cameras.new("cam")); S.collection.objects.link(cam); S.camera = cam
cam.data.sensor_fit = "VERTICAL"; cam.data.sensor_height = 24; cam.data.clip_end = 20; cam.data.clip_start = 0.01
tgt = empty("tgt"); c = cam.constraints.new("TRACK_TO"); c.target = tgt
c.track_axis = "TRACK_NEGATIVE_Z"; c.up_axis = "UP_Y"
def fixed(pa, ta, pb=None, tb=None):
    pb = pb or pa; tb = tb or ta
    return (V(pa), V(ta), V(pb), V(tb))
CX = (PX + MX + 0.012) / 2
HOOK = fixed((CX, -0.52, 0.21), (CX, 0.0, 0.055), (CX, -0.48, 0.20), (CX, 0.0, 0.055))
SEG = [
    (0.0, t2 - 0.05, HOOK, 17, 17),
    (t2 - 0.05, t3 - 0.05, fixed((CX + 0.02, -0.78, 0.17), (CX + 0.03, 0.0, 0.09), (CX + 0.02, -0.72, 0.16), (CX + 0.03, 0.0, 0.09)), 17, 17),
    (t3 - 0.05, t4 - 0.05, fixed((CX, -0.52, 0.075), (CX, 0.0, 0.065), (CX, -0.47, 0.072), (CX, 0.0, 0.065)), 17, 17),
    (t4 - 0.05, t5 - 0.05, fixed((PX, -0.42, 0.10), (PX, 0.0, 0.035), (PX, -0.38, 0.095), (PX, 0.0, 0.035)), 18, 18),
    (t5 - 0.05, t6 - 0.05, fixed((MX + 0.01, -0.31, 0.095), (MX + 0.01, 0.0, 0.075), (MX + 0.01, -0.28, 0.09), (MX + 0.01, 0.0, 0.075)), 18, 18),
    (t6 - 0.05, T_LOOP, fixed((MX + 0.01, -0.34, 0.11), (MX + 0.01, 0.0, 0.075), (MX + 0.01, -0.31, 0.105), (MX + 0.01, 0.0, 0.075)), 18, 18),
    (T_LOOP, DUR + 0.01, HOOK, 17, 17),
]
for f in range(0, N + 1):
    t = f / FPS
    seg = next((s for s in SEG if s[0] <= t < s[1]), SEG[-1])
    u = smooth((t - seg[0]) / (seg[1] - seg[0]))
    pa, ta, pb, tb = seg[2]; p = pa.lerp(pb, u); q = ta.lerp(tb, u)
    cam.location = p; cam.keyframe_insert("location", frame=f)
    tgt.location = q; tgt.keyframe_insert("location", frame=f)
    cam.data.lens = seg[3] + (seg[4] - seg[3]) * u; cam.data.keyframe_insert("lens", frame=f)
    vis(HUD, TIMES.get(f) is not None and t < T_LOOP, f, base=(0.5 * 12 / cam.data.lens,) * 3)
HUD.parent = cam; HUD.location = (0, 0, -0.5)
for o, nch in ((L_PLATE, 5), (L_MUG, 3), (Q1, 1), (Q2, 1), (L_HOT, 15), (L_COLD, 11), (L_3CM, 4), (L_STAND, 11), (L_STIR, 4)):
    o.rotation_euler = (0, 0, 0); cc = o.constraints.new("TRACK_TO"); cc.target = cam
    cc.track_axis = "TRACK_Z"; cc.up_axis = "UP_Y"
    sz = o.data.size; w = nch * sz * 0.72 + sz * 0.5
    bpy.ops.mesh.primitive_plane_add(size=1); pl = bpy.context.object; pl.name = o.name + "_bg"
    pl.data.materials.append(M_PLATE); noshadow(pl); pl.visible_glossy = False
    for v in pl.data.vertices: v.co.x = v.co.x * w; v.co.y = v.co.y * sz * 1.35; v.co.z = -0.002
    pl.parent = o
json.dump({"t_loop": T_LOOP, "t_card": tc, "cuts": [s[0] for s in SEG[1:]], "cook": [t2 - 0.05, t4],
           "thermal": T_TH0, "delta_end": T_DEL[1], "spoon": t6, "stir": list(T_STIR)},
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
