"""The Impossible Lab #46 - others hear your recorded voice (N17, W-lane, E29 care-stake r2).
Usage: python3 scene.py [start end [step]] | [f1,f2,...] | [f]  [--force]   (no args = all frames)
"""
import bpy, addon_utils, math, random, sys, os, json, time
from mathutils import Vector
from config import FPS, FRAMES as N, DUR

random.seed(42)
bpy.ops.wm.read_factory_settings(use_empty=True)
addon_utils.enable("cycles", default_set=True)
S = bpy.context.scene
S.render.engine = "CYCLES"; S.cycles.device = "CPU"
S.cycles.samples = int(os.environ.get("SPP", 6)); S.cycles.use_denoising = True
S.cycles.max_bounces = 6; S.cycles.glossy_bounces = 2; S.cycles.diffuse_bounces = 1
S.cycles.transmission_bounces = 2; S.cycles.transparent_max_bounces = 8
S.render.resolution_x, S.render.resolution_y = 540, 960
S.render.use_persistent_data = True; S.render.fps = FPS; S.frame_start, S.frame_end = 0, N - 1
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


# ================= episode 42: running saves your dad's heartbeats (V12, W-lane, E25 r5) =================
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
def alpha(m, a): bsdf(m).inputs["Alpha"].default_value = a; return m
def alpha(m, a): bsdf(m).inputs["Alpha"].default_value = a; return m

# ================= episode 46: others hear your recorded voice (N17, W-lane, E29 r2) =================
# Hook: living room, mom on the sofa; YOUR hand holds a phone playing your voice (E22, camera-space).
# L2-L3: coronal head cut-away, two paths to the inner ear: AIR (amber, around the outside into the ear canal) and BONE (blue, through the skull).
# L4: bar chart low -> high notes, blue bone part boosts only the low bars ("deeper"). L5: amber rings travel to mom's ear, "AIR ONLY".
# L6-L7: back to the hook framing, "THE VOICE SHE KNOWS". Loop to frame 0.
M_KWALL = mat("kwall", (0.42, 0.36, 0.30), 0.85); M_SOFA = mat("sofa", (0.20, 0.28, 0.45), 0.8); M_FLOOR = mat("floor", (0.30, 0.20, 0.12), 0.5)
M_NWIN = mat("nwin", (0.10, 0.18, 0.40), 0.5, 0, (0.08, 0.16, 0.45), 1.0); M_LAMP = mat("lamp", (1.0, 0.8, 0.5), 0.5, 0, (1.0, 0.7, 0.35), 3.0)
M_DKG = mat("dkg", (0.03, 0.035, 0.045), 0.5); M_PANTS = mat("pants", (0.16, 0.14, 0.12), 0.8)
M_SKIN = mat("skin", (0.62, 0.40, 0.27), 0.55); M_SKIN2 = mat("skin2", (0.50, 0.30, 0.19), 0.55)
M_TOP = mat("top", (0.55, 0.20, 0.32), 0.7); M_HAIR = mat("hair", (0.18, 0.10, 0.06), 0.3); M_EYE = mat("eye", (0.02, 0.02, 0.02), 0.3)
M_SLEEVE = mat("sleeve", (0.10, 0.30, 0.55), 0.7); M_PHONE = mat("phone", (0.02, 0.02, 0.025), 0.3, 0.6)
M_SCREEN = mat("screen", (0.02, 0.04, 0.08), 0.3, 0, (0.03, 0.06, 0.14), 1.0)
M_WHITE = mat("lblw", (1, 1, 1), 0.4, 0, (1, 1, 1), 2.5); M_AMB = mat("lbla", (1.0, 0.36, 0.01), 0.4, 0, (1.0, 0.30, 0.0), 1.0)
M_BLU = mat("lblb", (0.4, 0.7, 1.0), 0.4, 0, (0.0, 0.22, 1.0), 1.0); M_PLATE = mat("plate", (0.012, 0.016, 0.028), 0.9)
M_COLD = mat("cold", (0.02, 0.05, 0.12), 0.9)
M_SEC = mat("sec", (0.80, 0.50, 0.42), 0.6); M_BONE = mat("bonem", (0.92, 0.86, 0.72), 0.5); M_BRAIN = mat("brain", (0.70, 0.45, 0.52), 0.6)
M_CANAL = mat("canal", (0.10, 0.04, 0.04), 0.8); M_COCH = mat("coch", (0.95, 0.80, 0.80), 0.4, 0, (1.0, 0.75, 0.75), 0.4)
M_SRC = mat("src", (1.0, 0.9, 0.6), 0.4, 0, (1.0, 0.85, 0.5), 2.0)
M_FLAKE = mat("flake", (0.95, 0.97, 1.0), 0.4, 0, (0.9, 0.95, 1.0), 0.8)

world = bpy.data.worlds.new("w"); S.world = world; world.use_nodes = True
WBG = world.node_tree.nodes["Background"]; WBG.inputs[0].default_value = (0.30, 0.33, 0.40, 1); WBG.inputs[1].default_value = 0.45
S.view_settings.exposure = 0.55

# ---------- timing ----------
t2, t3, t4, t5, t6, t7 = (L[i]["start"] for i in range(2, 8)); tc = CARD_START; T_LOOP = tc + 0.45
C2, C4, C5, C6 = t2 - 0.08, t4 - 0.08, t5 - 0.08, t6 - 0.08
TB = t3 + 0.72   # "...and through your skull"

def el_(loc, sc, m, name, parent, seg=24): o = sphere(loc, 1.0, m, name, parent, seg); o.scale = sc; return o
def bar(loc, size, m, name, parent=None, centered=False):   # x/y baked, z unit-height from the origin: vis(o, on, f, (1, 1, h)) sets the height
    sx, sy, sz = size[0] / 2, size[1] / 2, size[2]; z0 = -0.5 * sz if centered else 0.0
    vs = [(x, y, z) for z in (z0, z0 + sz) for y in (-sy, sy) for x in (-sx, sx)]
    fs = [(0, 1, 3, 2), (4, 6, 7, 5), (0, 4, 5, 1), (2, 3, 7, 6), (0, 2, 6, 4), (1, 5, 7, 3)]
    me = bpy.data.meshes.new(name); me.from_pydata(vs, [], fs); me.update()
    o = bpy.data.objects.new(name, me); S.collection.objects.link(o); o.location = loc; return link(o, m, parent)

# ---------- living room (x = 0) ----------
LR = empty("lr")
box((0, 0.75, 1.5), (4, 0.06, 3.0), M_KWALL, "lwall", LR); box((0, 0, -0.02), (4, 3, 0.04), M_FLOOR, "lfloor", LR)
box((0.62, 0.70, 1.45), (0.60, 0.04, 0.55), M_NWIN, "lwin", LR); box((0.62, 0.68, 1.45), (0.03, 0.03, 0.55), M_DKG, "lwb", LR); box((0.62, 0.68, 1.45), (0.60, 0.03, 0.03), M_DKG, "lwb", LR)
for k in range(10): sphere((0.37 + 0.5 * random.random(), 0.66, 1.20 + 0.5 * random.random()), 0.010, M_FLAKE, "wflake", LR, 6)
box((0, 0.42, 0.25), (1.50, 0.40, 0.50), M_SOFA, "sofab", LR); box((0, 0.62, 0.62), (1.50, 0.12, 0.55), M_SOFA, "sofabk", LR)
for sx in (-1, 1): box((sx * 0.80, 0.40, 0.42), (0.12, 0.46, 0.34), M_SOFA, "arm", LR)
cyl((-0.95, 0.45, 0.75), 0.015, 1.5, M_DKG, "lampst", parent=LR); sphere((-0.95, 0.45, 1.55), 0.12, M_LAMP, "lampsh", LR, 16)
MX = -0.12
MOM = empty("mom", (MX, 0.30, 0.50), LR)
el_((0, 0, 0.26), (0.16, 0.12, 0.26), M_TOP, "ptor", MOM, 20); el_((0, 0, 0.64), (0.10, 0.11, 0.12), M_SKIN, "phead", MOM, 24)
el_((0, 0.035, 0.68), (0.108, 0.112, 0.108), M_HAIR, "phair", MOM, 24); el_((0, 0.06, 0.58), (0.10, 0.06, 0.12), M_HAIR, "phair2", MOM, 16)
for sx in (-1, 1):
    sphere((sx * 0.036, -0.10, 0.655), 0.012, M_EYE, "peye", MOM, 8)
    el_((sx * 0.100, 0.0, 0.635), (0.014, 0.020, 0.028), M_SKIN, "pear", MOM, 12)
    cyl_between((sx * 0.08, -0.02, 0.0), (sx * 0.08, -0.36, 0.0), 0.055, M_PANTS, MOM, "pleg", True, 10)
    cyl_between((sx * 0.08, -0.36, 0.0), (sx * 0.08, -0.38, -0.42), 0.045, M_PANTS, MOM, "pshin", True, 10)
    cyl_between((sx * 0.17, 0, 0.44), (sx * 0.19, -0.10, 0.20), 0.042, M_TOP, MOM, "parm", True, 10)
    cyl_between((sx * 0.19, -0.10, 0.20), (sx * 0.08, -0.26, 0.10), 0.034, M_SKIN, MOM, "pfarm", True, 10)
for k in range(5):
    a, b = -0.026 + k * 0.0104, -0.026 + (k + 1) * 0.0104; zf = lambda x: 0.585 + 9.0 * x * x
    cyl_between((a, -0.098, zf(a)), (b, -0.098, zf(b)), 0.0045, M_EYE, MOM, "mouth", False, 6)
RINGS = []
for k in range(5):
    bpy.ops.mesh.primitive_torus_add(major_radius=1.0, minor_radius=0.07, major_segments=32, minor_segments=8, location=(0, 0, -50))
    o = bpy.context.object; o.name = "ring"; bpy.ops.object.shade_smooth(); link(o, M_AMB); noshadow(o); RINGS.append((o, k / 5))
R_A, R_B = V((0.75, -1.40, 1.12)), V((MX + 0.09, 0.28, 1.14))
for o, _ in RINGS: o.rotation_mode = "QUATERNION"; o.rotation_quaternion = (R_B - R_A).to_track_quat("Z", "Y")
L_AIR2 = label("AIR ONLY", (MX + 0.02, 0.05, 1.37), 0.062, M_AMB)
L_KNOW = label("THE VOICE SHE KNOWS", (MX, 0.05, 1.45), 0.060, M_AMB)

# ---------- head cut-away (x = 20), coronal section through the ears ----------
HX, HY = 20.0, 0.0
def half_ell(name, c, r, m, seg=48):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=seg, ring_count=seg // 2, radius=1.0, location=(0, 0, 0)); o = bpy.context.object; o.name = name
    o.scale = r; bpy.ops.object.transform_apply(scale=True)
    bm = bmesh.new(); bm.from_mesh(o.data)
    res = bmesh.ops.bisect_plane(bm, geom=bm.verts[:] + bm.edges[:] + bm.faces[:], plane_co=(0, 0, 0), plane_no=(0, 1, 0), clear_inner=True)
    cut = [e for e in res["geom_cut"] if isinstance(e, bmesh.types.BMEdge)]
    bmesh.ops.contextual_create(bm, geom=cut); bm.to_mesh(o.data); bm.free()
    o.location = c; return link(o, m)
HD = empty("hd")
half_ell("skin", (HX, 0.0, 1.28), (0.33, 0.36, 0.42), M_SEC).parent = HD
half_ell("skull", (HX, -0.003, 1.29), (0.28, 0.32, 0.36), M_BONE).parent = HD
half_ell("brain", (HX, -0.006, 1.41), (0.22, 0.27, 0.24), M_BRAIN).parent = HD
box((HX, 0.105, 0.78), (0.26, 0.20, 0.44), M_SEC, "neck", HD)
for sx in (-1, 1):
    el_((HX + sx * 0.345, 0.03, 1.16), (0.035, 0.05, 0.075), M_SEC, "outear", HD, 16)
    box((HX + sx * 0.275, -0.009, 1.16), (0.12, 0.004, 0.032), M_CANAL, "canal", HD)
    for j, rr in enumerate((0.030, 0.019, 0.009)):
        bpy.ops.mesh.primitive_torus_add(major_radius=rr, minor_radius=0.0055, location=(HX + sx * 0.195, -0.012, 1.16), rotation=(math.radians(90), 0, 0))
        o = bpy.context.object; o.name = "coch"; link(o, M_COCH, HD)
SRC = sphere((HX, -0.015, 0.98), 0.030, M_SRC, "src", HD, 16); noshadow(SRC)
def bez(p0, p1, p2, s): return p0 * (1 - s) ** 2 + p1 * 2 * s * (1 - s) + p2 * s * s
def air_path(sx, s):
    if s < 0.78: return bez(V((HX + sx * 0.05, -0.07, 0.96)), V((HX + sx * 0.62, -0.07, 0.86)), V((HX + sx * 0.40, -0.07, 1.16)), s / 0.78)
    return V((HX + sx * 0.40, -0.012, 1.16)).lerp(V((HX + sx * 0.215, -0.012, 1.16)), (s - 0.78) / 0.22)
def bone_path(sx, s): return bez(V((HX + sx * 0.03, -0.014, 0.99)), V((HX + sx * 0.24, -0.014, 0.98)), V((HX + sx * 0.195, -0.014, 1.16)), s)
ADOT = [(sphere((0, 0, 0), 1.0, M_AMB, "adot", None, 10), sx, k / 9) for sx in (-1, 1) for k in range(9)]
BDOT = [(sphere((0, 0, 0), 1.0, M_BLU, "bdot", None, 10), sx, k / 7) for sx in (-1, 1) for k in range(7)]
for o, *_ in ADOT + BDOT: noshadow(o)
L_AIR = label("AIR", (HX - 0.47, -0.10, 1.50), 0.080, M_AMB); L_BONE = label("BONE", (HX + 0.45, -0.10, 1.50), 0.080, M_BLU)
noshadow(box((HX, 0.6, 1.3), (6, 0.05, 6), M_COLD, "hback", HD))

# ---------- low/high bars (x = 40) ----------
BZ = empty("bz"); noshadow(box((40, 0.5, 1.3), (6, 0.05, 6), M_COLD, "bback", BZ))
AIRH = [0.30, 0.32, 0.34, 0.34, 0.32, 0.30]; BONEH = [0.34, 0.27, 0.18, 0.08, 0.03, 0.0]
BARS = []
for k in range(6):
    x = 39.65 + 0.14 * k
    a = bar((x, 0, 0.80), (0.10, 0.10, AIRH[k]), M_AMB, "abar", BZ); b = bar((x, 0, 0.80 + AIRH[k]), (0.10, 0.10, 1.0), M_BLU, "bbar")
    BARS.append((b, BONEH[k]))
L_LOW = label("LOW", (39.72, -0.10, 0.90), 0.055, M_WHITE); L_HIGH = label("HIGH", (40.28, -0.10, 0.90), 0.055, M_WHITE)
L_AIRB = label("AIR", (40.32, -0.10, 1.24), 0.050, M_AMB); L_BONEB = label("+ BONE", (40.30, -0.10, 1.36), 0.050, M_BLU)
def plate(o):
    bpy.context.view_layer.update(); bb = [V(c) for c in o.bound_box]; x0, x1 = min(b.x for b in bb), max(b.x for b in bb); y0, y1 = min(b.y for b in bb), max(b.y for b in bb); p = o.data.size * 0.30
    noshadow(box(((x0 + x1) / 2, (y0 + y1) / 2, -0.012), (x1 - x0 + 2 * p, y1 - y0 + 2 * p, 0.004), M_PLATE, "plate", o))
for o in (L_AIR2, L_KNOW, L_AIR, L_BONE, L_LOW, L_HIGH, L_AIRB, L_BONEB): plate(o)

# ---------- lights ----------
def area(name, loc, rot, e, size, col):
    o = bpy.data.objects.new(name, bpy.data.lights.new(name, "AREA")); o.data.energy = e; o.data.size = size; o.data.color = col
    o.location = loc; o.rotation_euler = [math.radians(a) for a in rot]; S.collection.objects.link(o); return o
area("lkey", (-0.8, -2.2, 2.6), (55, 0, -25), 150, 1.8, (1.0, 0.88, 0.72)); area("lfill", (1.2, -2.0, 1.4), (80, 0, 30), 45, 1.6, (0.8, 0.88, 1.0))
area("hkey", (19.4, -2.2, 2.6), (50, 0, -15), 90, 1.8, (1.0, 0.96, 0.92)); area("bkey", (39.4, -2.0, 2.6), (50, 0, -15), 60, 1.6, (1.0, 0.96, 0.92))

# ---------- camera + your hand holding the phone (camera space, E22) ----------
cam = bpy.data.objects.new("cam", bpy.data.cameras.new("cam")); S.collection.objects.link(cam); S.camera = cam
cam.data.sensor_fit = "VERTICAL"; cam.data.sensor_height = 24; cam.data.clip_end = 60; cam.data.clip_start = 0.05; cam.data.lens = 35
tgt = empty("tgt"); c = cam.constraints.new("TRACK_TO"); c.target = tgt; c.track_axis = "TRACK_NEGATIVE_Z"; c.up_axis = "UP_Y"
HAND = empty("hand", (0, 0, 0), cam)
PH = empty("ph", (0.100, 0.020, -0.85), HAND); PH.rotation_euler = (math.radians(-6), math.radians(-12), 0)
box((0, 0, 0), (0.076, 0.156, 0.010), M_PHONE, "phbody", PH); box((0, 0, 0.0055), (0.068, 0.144, 0.002), M_SCREEN, "phscr", PH)
WAVE = [bar((-0.028 + 0.007 * k, 0, 0.0068), (0.004, 0.004, 1.0), M_AMB, "wbar", PH, True) for k in range(9)]
for o in WAVE: o.rotation_euler = (math.radians(-90), 0, 0)   # bars grow along the screen's +y
bpy.ops.mesh.primitive_cone_add(vertices=3, radius1=0.010, depth=0.002, location=(0, -0.050, 0.007), rotation=(0, 0, math.radians(-90))); o = bpy.context.object; link(o, M_WHITE, PH)
el_((0.030, -0.030, -0.022), (0.042, 0.062, 0.018), M_SKIN2, "palm", PH, 20)
cyl_between((-0.043, -0.060, 0.000), (-0.044, 0.005, 0.010), 0.0115, M_SKIN2, PH, "thumb", True, 12)
for k in range(3):
    yk = -0.020 + 0.032 * k
    cyl_between((0.045, yk, -0.012), (0.043, yk + 0.004, 0.009), 0.0105, M_SKIN2, PH, "fing", True, 10)
FA0, FA1 = V((0.040, -0.080, -0.025)), V((0.30, -0.42, 0.06))
cyl_between(FA0, FA1, 0.030, M_SKIN2, PH, "forearm", True, 16); cyl_between(FA0 + (FA1 - FA0) * 0.35, FA1, 0.044, M_SLEEVE, PH, "cuff", True, 16)

# ---------- animation ----------
for f in range(0, N + 1):
    t = f / FPS
    hook = t < C2 or t >= C6; th = t if t < C2 else (t - DUR if t >= T_LOOP else t)
    head = C2 <= t < C4; bars = C4 <= t < C5; air = C5 <= t < C6
    room = hook or air
    vis(LR, room, f); vis(HAND, hook, f)
    for k, o in enumerate(WAVE):
        h = 0.006 + 0.030 * abs(math.sin(th * 7.0 + k * 0.9)) * (0.6 + 0.4 * math.sin(th * 3.1 + k))
        vis(o, hook, f, (1, 1, h))
    for o, ph in RINGS:
        q = ((t - C5) * 0.55 + ph) % 1.0; p = R_A.lerp(R_B, q); o.location = p; o.keyframe_insert("location", frame=f)
        vis(o, air and t >= t5 + 0.05, f, (0.03 + 0.10 * q,) * 3)
    vis(L_AIR2, air and t >= t5 + 0.45, f); vis(L_KNOW, hook and t >= t7 + 0.15 and t < tc, f)
    # head
    vis(HD, head, f); vis(SRC, head, f, (1 + 0.25 * math.sin(t * 25),) * 3)
    for o, sx, ph in ADOT:
        s = ((t - C2) * 0.75 + ph) % 1.0; o.location = air_path(sx, s); o.keyframe_insert("location", frame=f)
        vis(o, head and (t < t3 or t >= t3), f, (0.020 if (t >= t3 and t < TB) or t < t3 else 0.014,) * 3)
    for o, sx, ph in BDOT:
        s = ((t - C2) * 0.75 + ph) % 1.0; o.location = bone_path(sx, s); o.keyframe_insert("location", frame=f)
        vis(o, head, f, (0.024 if (t < t3 or t >= TB) else 0.013,) * 3)
    vis(L_AIR, head and t >= t3, f); vis(L_BONE, head and t >= TB, f)
    # bars
    vis(BZ, bars, f); g = smooth((t - t4 - 0.25) / 0.8)
    for b, hb in BARS: vis(b, bars and hb * g > 0.002, f, (1, 1, max(hb * g, 0.0001)))
    vis(L_LOW, bars, f); vis(L_HIGH, bars, f); vis(L_AIRB, bars, f); vis(L_BONEB, bars and g > 0.3, f)

def shot(x, zc, height, lift=0.12, y=0.0): return (V((x, y - height / 0.6857, zc + lift)), V((x, y, zc)))
H0 = shot(0.0, 1.00, 2.10, 0.15); H1 = shot(0.0, 1.02, 1.98, 0.15)
K0, K1 = shot(20.0, 1.25, 2.30, 0.0), shot(20.0, 1.22, 2.15, 0.0)
B0, B1 = shot(40.0, 1.08, 1.90, 0.0), shot(40.0, 1.10, 1.80, 0.0)
A0 = (V((0.55, -2.55, 1.30)), V((-0.05, 0.10, 1.02))); A1 = (V((0.45, -2.35, 1.28)), V((-0.07, 0.10, 1.04)))
SEG = [(0.0, C2, H0, H1), (C2, C4, K0, K1), (C4, C5, B0, B1), (C5, C6, A0, A1), (C6, T_LOOP, H1, H0), (T_LOOP, DUR + 0.01, H0, H0)]
for f in range(0, N + 1):
    t = f / FPS; sg = next((s for s in SEG if s[0] <= t < s[1]), SEG[-1]); u = smooth((t - sg[0]) / (sg[1] - sg[0]))
    cam.location = sg[2][0].lerp(sg[3][0], u); cam.keyframe_insert("location", frame=f); tgt.location = sg[2][1].lerp(sg[3][1], u); tgt.keyframe_insert("location", frame=f)

json.dump({"t_loop": T_LOOP, "t_card": tc, "cuts": [C2, C4, C5, C6], "t": [t2, t3, t4, t5, t6, t7], "tb": TB}, open("/home/claude/reel/beats.json", "w"), indent=1)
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
