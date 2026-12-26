"""The Impossible Lab #51 - swallowed gum doesn't stay 7 years (N13, W-lane, E29 care-stake r7).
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

M_KWALL = mat("kwall", (0.50, 0.42, 0.32), 0.85); M_FLOOR = mat("floor", (0.30, 0.20, 0.12), 0.5)
M_WOOD = mat("wood", (0.36, 0.22, 0.11), 0.55); M_DKG = mat("dkg", (0.03, 0.035, 0.045), 0.5)
M_SKIN = mat("skin", (0.62, 0.40, 0.27), 0.55); M_SKIN2 = mat("skin2", (0.50, 0.30, 0.19), 0.55)
M_TOP = mat("top", (0.42, 0.10, 0.30), 0.7); M_HAIR = mat("hair", (0.20, 0.11, 0.06), 0.4); M_EYE = mat("eye", (0.02, 0.02, 0.02), 0.3)
M_LIP = mat("lip", (0.45, 0.10, 0.12), 0.5); M_SLEEVE = mat("sleeve", (0.10, 0.30, 0.55), 0.7)
M_MUG = mat("mug", (0.75, 0.06, 0.06), 0.35); M_GLASS = liquid("glass", (0.92, 0.95, 1.0), (0.9, 0.95, 1.0), 0.12)
M_MILK = mat("milk", (0.95, 0.95, 0.92), 0.35)
M_TREE = mat("tree", (0.04, 0.30, 0.10), 0.7); M_TRUNK = mat("trunk", (0.25, 0.13, 0.05), 0.8)
M_STAR = mat("star", (1.0, 0.8, 0.2), 0.4, 0, (1.0, 0.62, 0.05), 3.0)
M_ORN = [mat("orn%d" % i, c, 0.3, 0, c, 1.0) for i, c in enumerate(((1.0, 0.05, 0.03), (1.0, 0.55, 0.0), (0.1, 0.35, 1.0)))]
M_WHITE = mat("lblw", (1, 1, 1), 0.4, 0, (1, 1, 1), 2.5); M_AMB = mat("lbla", (1.0, 0.36, 0.01), 0.4, 0, (1.0, 0.30, 0.0), 1.0)
M_PINKL = mat("lblp", (1.0, 0.6, 0.7), 0.4, 0, (1.0, 0.25, 0.40), 1.0); M_PURL = mat("lblv", (0.8, 0.6, 1.0), 0.4, 0, (0.55, 0.25, 1.0), 1.0)
M_BLUEL = mat("lblb", (0.6, 0.8, 1.0), 0.4, 0, (0.15, 0.45, 1.0), 1.0)
M_PLATE = mat("plate", (0.012, 0.016, 0.028), 0.9); M_COLD = mat("cold", (0.05, 0.03, 0.04), 0.9)
M_BONE = mat("bone", (0.86, 0.80, 0.66), 0.6); M_BONED = mat("boned", (0.40, 0.33, 0.24), 0.8)
M_NEWB = mat("newb", (1.0, 0.50, 0.62), 0.45, 0, (1.0, 0.22, 0.40), 0.7)
M_OCL = mat("ocl", (0.45, 0.20, 0.75), 0.5, 0, (0.40, 0.10, 0.85), 0.25); M_NUC = mat("nuc", (0.18, 0.05, 0.30), 0.5)
M_OBL = mat("obl", (0.20, 0.45, 0.95), 0.5, 0, (0.05, 0.25, 1.0), 0.30)
M_RMAR = mat("rmar", (0.45, 0.07, 0.08), 0.6); M_YMAR = mat("ymar", (0.85, 0.62, 0.22), 0.6)

world = bpy.data.worlds.new("w"); S.world = world; world.use_nodes = True
WBG = world.node_tree.nodes["Background"]; WBG.inputs[0].default_value = (0.33, 0.33, 0.36, 1); WBG.inputs[1].default_value = 0.45
S.view_settings.exposure = 0.55

# ---------- timing ----------
t2, t3, t4, t5, t6, t7 = (L[i]["start"] for i in range(2, 8)); tc = CARD_START; T_LOOP = tc + 0.45
C2, C3, C5, C6, C7 = t2 - 0.08, t3 - 0.08, t5 - 0.08, t6 - 0.08, t7 - 0.08

def el_(loc, sc, m, name, parent, seg=24): o = sphere(loc, 1.0, m, name, parent, seg); o.scale = sc; return o
def bar(loc, size, m, name, parent=None, centered=False):   # x/y baked, z unit-height from the origin: vis(o, on, f, (1, 1, h)) sets the height
    sx, sy, sz = size[0] / 2, size[1] / 2, size[2]; z0 = -0.5 * sz if centered else 0.0
    vs = [(x, y, z) for z in (z0, z0 + sz) for y in (-sy, sy) for x in (-sx, sx)]
    fs = [(0, 1, 3, 2), (4, 6, 7, 5), (0, 4, 5, 1), (2, 3, 7, 6), (0, 2, 6, 4), (1, 5, 7, 3)]
    me = bpy.data.meshes.new(name); me.from_pydata(vs, [], fs); me.update()
    o = bpy.data.objects.new(name, me); S.collection.objects.link(o); o.location = loc; return link(o, m, parent)
def plate(o):
    bpy.context.view_layer.update(); bb = [V(c) for c in o.bound_box]; x0, x1 = min(b.x for b in bb), max(b.x for b in bb); y0, y1 = min(b.y for b in bb), max(b.y for b in bb); p = o.data.size * 0.30
    noshadow(box(((x0 + x1) / 2, (y0 + y1) / 2, -0.012), (x1 - x0 + 2 * p, y1 - y0 + 2 * p, 0.004), M_PLATE, "plate", o))
def half_ell(name, c, r, m, seg=48):   # ellipsoid, front half (y < 0) removed, cut face filled
    bpy.ops.mesh.primitive_uv_sphere_add(segments=seg, ring_count=seg // 2, radius=1.0, location=(0, 0, 0)); o = bpy.context.object; o.name = name
    o.scale = r; bpy.ops.object.transform_apply(scale=True)
    bm = bmesh.new(); bm.from_mesh(o.data)
    res = bmesh.ops.bisect_plane(bm, geom=bm.verts[:] + bm.edges[:] + bm.faces[:], plane_co=(0, 0, 0), plane_no=(0, 1, 0), clear_inner=True)
    cut = [e for e in res["geom_cut"] if isinstance(e, bmesh.types.BMEdge)]
    bmesh.ops.contextual_create(bm, geom=cut); bm.to_mesh(o.data); bm.free()
    o.location = c; return link(o, m)


M_SWT = mat("sweater", (0.42, 0.10, 0.30), 0.75); M_MHAIR = mat("mhair", (0.22, 0.12, 0.06), 0.45)
M_KTOP = mat("ktop", (0.95, 0.55, 0.08), 0.7); M_KPANT = mat("kpant", (0.10, 0.18, 0.45), 0.7); M_SHOE = mat("shoe", (0.9, 0.9, 0.9), 0.5)
M_CUP = mat("cupk", (0.20, 0.55, 0.95), 0.5); M_FROST = mat("frost", (1.0, 0.55, 0.70), 0.35); M_CHER = mat("cher", (0.85, 0.02, 0.04), 0.25)
M_CUBE = mat("cube", (0.97, 0.97, 0.97), 0.6); M_PACK = mat("pack", (0.15, 0.45, 1.0), 0.5)
M_REDL = mat("lblr", (1.0, 0.5, 0.45), 0.4, 0, (1.0, 0.06, 0.03), 1.0)
M_GRNL = mat("lblg", (0.6, 1.0, 0.6), 0.4, 0, (0.10, 0.85, 0.20), 1.0)
M_BAR1 = mat("bar1", (1.0, 0.45, 0.05), 0.5, 0, (1.0, 0.25, 0.0), 0.5); M_BAR2 = mat("bar2", (0.15, 0.40, 1.0), 0.5, 0, (0.05, 0.25, 1.0), 0.5)

def kid(name, loc, parent, top=M_KTOP, sc=1.0):
    K = empty(name, loc, parent); K.scale = (sc,) * 3
    for sx in (-1, 1):
        cyl_between((sx * 0.055, 0, 0.05), (sx * 0.055, 0, 0.50), 0.042, M_KPANT, K, "kleg", True, 10)
        el_((sx * 0.055, -0.03, 0.03), (0.045, 0.07, 0.03), M_SHOE, "kshoe", K, 12)
        cyl_between((sx * 0.14, 0, 0.78), (sx * 0.17, -0.04, 0.56), 0.034, top, K, "karm", True, 10)
        sphere((sx * 0.17, -0.05, 0.53), 0.033, M_SKIN, "khand", K, 10)
        sphere((sx * 0.030, -0.088, 0.985), 0.011, M_EYE, "keye", K, 8)
    el_((0, 0, 0.66), (0.15, 0.11, 0.21), top, "ktor", K, 20)
    el_((0, 0, 0.98), (0.095, 0.095, 0.105), M_SKIN, "khead", K, 24)
    el_((0, 0.020, 1.025), (0.100, 0.098, 0.070), M_HAIR, "khair", K, 24)
    for k in range(5):
        a, b = -0.025 + k * 0.01, -0.025 + (k + 1) * 0.01; zf = lambda x: 0.935 + 9.0 * x * x
        cyl_between((a, -0.091, zf(a)), (b, -0.091, zf(b)), 0.0045, M_LIP, K, "kmouth", False, 6)
    return K

def cupcake(loc, parent, s=1.0):
    C = empty("cupcake", loc, parent); C.scale = (s,) * 3
    bpy.ops.mesh.primitive_cone_add(vertices=24, radius1=0.026, radius2=0.034, depth=0.035, location=(0, 0, 0.0175)); o = bpy.context.object; o.name = "ccup"; link(o, M_CUP, C)
    el_((0, 0, 0.042), (0.036, 0.036, 0.022), M_FROST, "cfrost", C, 20); el_((0, 0, 0.060), (0.022, 0.022, 0.014), M_FROST, "cfrost2", C, 16)
    sphere((0, 0, 0.078), 0.009, M_CHER, "ccher", C, 10)
    return C


# ================= episode 51: swallowed gum doesn't stay 7 years (N13, W-lane, E29 r7) =================
# Hook: kitchen, mom at the table, a kid beside it; YOUR hand holds a stick of gum (E22). "7 YEARS?" tag.
# L2: stomach cut-away: food bits shrink, the pink gum ball stays whole ("GUM BASE: NOT DIGESTED").
# L3-L4: the gum ball rides a serpentine gut, DAY 1 / DAY 2 tags, "OUT IN ≈ 2 DAYS".
# L5: a clump of many gum balls stuck at a bend + red zigzag ring, "RARE: LOTS OF GUM".
# L6: close on the kid, "7 YEARS?". L7: back to the hook framing, "JUST A STORY". Loop to frame 0.
M_GUM = mat("gum", (1.0, 0.35, 0.60), 0.35, 0, (1.0, 0.18, 0.45), 0.6)
M_FOIL = mat("foil", (0.85, 0.85, 0.88), 0.25, 1.0)
M_STOM = mat("stom", (0.80, 0.32, 0.30), 0.6); M_STIN = mat("stin", (0.95, 0.62, 0.52), 0.7)
M_GUT = mat("gut", (0.92, 0.55, 0.40), 0.6); M_ACID = mat("acid", (0.75, 0.85, 0.20), 0.3, 0, (0.55, 0.75, 0.05), 0.35)
M_FOOD = [mat("food%d" % i, c, 0.7) for i, c in enumerate(((0.30, 0.65, 0.20), (0.95, 0.55, 0.10), (0.85, 0.75, 0.45)))]

# ---------- kitchen (x = 0), ep50 layout ----------
KT = empty("kt")
box((0, 0.75, 1.5), (4, 0.06, 3.0), M_KWALL, "kwall", KT); box((0, 0, -0.02), (4, 3, 0.04), M_FLOOR, "kfloor", KT)
box((-0.55, 0.71, 1.55), (0.50, 0.04, 0.45), mat("kwin", (0.55, 0.70, 0.85), 0.5, 0, (0.55, 0.72, 0.95), 0.8), "kwin", KT)
box((0, -0.05, 0.74), (1.0, 0.55, 0.04), M_WOOD, "ttop", KT)
for sx in (-1, 1):
    for sy in (-1, 1): box((sx * 0.44, -0.05 + sy * 0.22, 0.36), (0.04, 0.04, 0.72), M_WOOD, "tleg", KT)
MX = -0.18
box((MX, 0.55, 0.75), (0.42, 0.05, 0.70), M_WOOD, "chairbk", KT); box((MX, 0.40, 0.44), (0.42, 0.36, 0.04), M_WOOD, "chairs", KT)
MOM = empty("mom", (MX, 0.38, 0.50), KT)
el_((0, 0, 0.26), (0.18, 0.13, 0.28), M_SWT, "mtor", MOM, 20); el_((0, 0, 0.64), (0.095, 0.105, 0.115), M_SKIN, "mhead", MOM, 24)
el_((0, 0.025, 0.685), (0.108, 0.105, 0.085), M_MHAIR, "mhair", MOM, 24); el_((0, 0.06, 0.55), (0.11, 0.06, 0.13), M_MHAIR, "mhairb", MOM, 20)
for sx in (-1, 1):
    sphere((sx * 0.034, -0.097, 0.655), 0.011, M_EYE, "meye", MOM, 8)
    cyl_between((sx * 0.18, 0, 0.44), (sx * 0.21, -0.15, 0.26), 0.044, M_SWT, MOM, "marm", True, 10)
    cyl_between((sx * 0.21, -0.15, 0.26), (sx * 0.10, -0.36, 0.26), 0.032, M_SKIN, MOM, "mfarm", True, 10)
for k in range(5):
    a, b = -0.022 + k * 0.0088, -0.022 + (k + 1) * 0.0088; zf = lambda x: 0.585 + 6.0 * x * x
    cyl_between((a, -0.099, zf(a)), (b, -0.099, zf(b)), 0.0045, M_LIP, MOM, "mmouth", False, 6)
MUG = V((MX + 0.26, -0.10, 0.76))
open_cyl(MUG + V((0, 0, 0.05)), 0.042, 0.10, M_MUG, "mug", 0.005, 32).parent = KT
cyl(MUG + V((0, 0, 0.085)), 0.038, 0.01, M_MILK, "mugmilk", parent=KT)
# a gum pack on the table
box((0.18, -0.12, 0.775), (0.08, 0.035, 0.025), M_GUM, "gpack", KT); box((0.18, -0.12, 0.789), (0.081, 0.036, 0.003), M_FOIL, "gfoil", KT)
KX, KY = 0.50, -0.42
KID = kid("kid", (KX, KY, 0.0), KT)
sphere((KX + 0.17, KY - 0.05, 0.555), 0.012, M_GUM, "kgum", KT, 10)
TX, TY = 0.72, 0.50
box((TX, TY, 0.12), (0.06, 0.06, 0.24), M_TRUNK, "trunk", KT)
for k, (r, z) in enumerate(((0.26, 0.42), (0.20, 0.70), (0.13, 0.95))):
    bpy.ops.mesh.primitive_cone_add(vertices=24, radius1=r, radius2=0, depth=0.42 - 0.06 * k, location=(TX, TY, z)); o = bpy.context.object; o.name = "tree"; link(o, M_TREE, KT)
sphere((TX, TY, 1.18), 0.035, M_STAR, "star", KT, 12)
random.seed(7)
for k in range(12):
    z = 0.30 + 0.78 * random.random(); r = max(0.03, 0.26 * (1.17 - z) / 0.95); a = math.radians(-90 + random.uniform(-70, 70))
    sphere((TX + r * 0.9 * math.cos(a), TY + r * 0.9 * math.sin(a), z), 0.018, M_ORN[k % 3], "orn", KT, 10)
L_7Y = label("7 YEARS?", (0.10, -0.12, 1.36), 0.075, M_REDL)
L_7K = label("7 YEARS?", (KX, KY - 0.08, 1.19), 0.050, M_REDL)
L_STORY = label("JUST A STORY", (0.10, -0.12, 1.36), 0.070, M_GRNL)

# ---------- gut set (x = 20): stomach cut-away + serpentine gut ----------
GS = empty("gs")
noshadow(box((20, 0.30, 1.0), (6, 0.05, 6), M_COLD, "gback", GS))
SC = V((19.86, 0.0, 1.10))
st = half_ell("stom", SC, (0.24, 0.10, 0.15), M_STOM); st.parent = GS
noshadow(half_ell("stin", SC + V((0, 0.004, 0)), (0.215, 0.09, 0.125), M_STIN)).parent = GS
GUM0 = SC + V((0.02, -0.03, -0.03))
GBALL = sphere(GUM0, 0.034, M_GUM, "gball", None, 24)
random.seed(3); FOOD = []
for k in range(9):
    p = SC + V((random.uniform(-0.15, 0.15), -0.03, random.uniform(-0.09, 0.02)))
    if (p - GUM0).length < 0.07: p.x += 0.09 if p.x > GUM0.x else -0.09
    FOOD.append((sphere(p, 1.0, M_FOOD[k % 3], "food", GS, 12), random.uniform(0.018, 0.028)))
L_NOTD = label("GUM BASE: NOT DIGESTED", (SC.x + 0.02, -0.06, SC.z + 0.095), 0.034, M_WHITE)
# gut path: stomach exit -> 3 serpentine rows -> exit (right)
ROWS = (0.90, 0.78, 0.66); XL, XR = 19.74, 20.24
PATH = [V((SC.x + 0.20, 0, SC.z - 0.06)), V((XR, 0, 1.02)), V((XR, 0, ROWS[0]))]
PATH += [V((XL, 0, ROWS[0])), V((XL, 0, ROWS[1])), V((XR, 0, ROWS[1])), V((XR, 0, ROWS[2])), V((XL + 0.10, 0, ROWS[2])), V((XL + 0.10, 0, 0.56))]
def bend_pts(P, r=0.05, n=4):   # round the corners for a softer tube
    out = [P[0]]
    for i in range(1, len(P) - 1):
        a, b, c = P[i - 1], P[i], P[i + 1]; d1 = (a - b).normalized(); d2 = (c - b).normalized()
        q0, q1 = b + d1 * min(r, (a - b).length / 2), b + d2 * min(r, (c - b).length / 2)
        for k in range(n + 1):
            u = k / n; out.append((q0 * (1 - u) + b * u) * (1 - u) + (b * (1 - u) + q1 * u) * u)
    out.append(P[-1]); return out
GP = bend_pts(PATH)
for a, b in zip(GP[:-1], GP[1:]):
    if (b - a).length > 1e-4: cyl_between(a + V((0, 0.03, 0)), b + V((0, 0.03, 0)), 0.042, M_GUT, GS, "gut", True, 14)
SEGL = [(b - a).length for a, b in zip(GP[:-1], GP[1:])]; TOT = sum(SEGL)
def along(s):
    s = max(0.0, min(1.0, s)) * TOT
    for (a, b), l in zip(zip(GP[:-1], GP[1:]), SEGL):
        if s <= l and l > 0: return a + (b - a) * (s / l)
        s -= l
    return GP[-1]
L_D1 = label("DAY 1", along(0.36) + V((0, -0.085, 0)), 0.030, M_AMB)
L_D2 = label("DAY 2", V((XR - 0.09, -0.085, ROWS[1])), 0.030, M_AMB)
L_OUT = label("OUT IN ≈ 2 DAYS", (20.0, -0.06, 1.06), 0.034, M_GRNL)
# clump: many wads stuck at the right bend of row 2
CL = empty("cl", (XR - 0.03, -0.02, ROWS[1]), GS); random.seed(11)
for k in range(9):
    sphere((random.uniform(-0.06, 0.04), -0.01 * k / 9, random.uniform(-0.03, 0.03)), random.uniform(0.022, 0.032), M_GUM, "wad", CL, 16)
ZZ = empty("zz", (XR - 0.03, -0.07, ROWS[1]), GS)
for k in range(10):
    a = 2 * math.pi * k / 10; p0 = V((0.10 * math.cos(a), 0, 0.075 * math.sin(a))); p1 = p0 * 1.35
    cyl_between(p0, p1, 0.004, M_REDL, ZZ, "zz", False, 6)
L_RARE = label("RARE: LOTS OF GUM", (XR - 0.06, -0.06, ROWS[1] + 0.13), 0.030, M_REDL)
for o in (L_7Y, L_7K, L_STORY, L_NOTD, L_D1, L_D2, L_OUT, L_RARE): plate(o)

# ---------- lights ----------
def area(name, loc, rot, e, size, col):
    o = bpy.data.objects.new(name, bpy.data.lights.new(name, "AREA")); o.data.energy = e; o.data.size = size; o.data.color = col
    o.location = loc; o.rotation_euler = [math.radians(a) for a in rot]; S.collection.objects.link(o); return o
area("lkey", (-0.8, -2.2, 2.6), (55, 0, -25), 150, 1.8, (1.0, 0.88, 0.72)); area("lfill", (1.4, -2.0, 1.4), (80, 0, 30), 55, 1.6, (0.8, 0.88, 1.0))
area("kg", (19.4, -2.0, 2.2), (50, 0, -15), 80, 1.8, (1.0, 0.96, 0.92))

# ---------- camera + your hand holding a gum stick (camera space, E22) ----------
cam = bpy.data.objects.new("cam", bpy.data.cameras.new("cam")); S.collection.objects.link(cam); S.camera = cam
cam.data.sensor_fit = "VERTICAL"; cam.data.sensor_height = 24; cam.data.clip_end = 60; cam.data.clip_start = 0.05; cam.data.lens = 35
tgt = empty("tgt"); c = cam.constraints.new("TRACK_TO"); c.target = tgt; c.track_axis = "TRACK_NEGATIVE_Z"; c.up_axis = "UP_Y"
HAND = empty("hand", (0, 0, 0), cam)
BW = empty("bw", (0.105, -0.165, -0.85), HAND); BW.rotation_euler = (math.radians(-72), 0, math.radians(8))
box((0.0, -0.01, 0.030), (0.024, 0.004, 0.070), M_GUM, "gstick", BW)
box((0.0, -0.01, 0.002), (0.026, 0.006, 0.030), M_FOIL, "gwrap", BW)
el_((0.0, 0.0, -0.022), (0.055, 0.048, 0.016), M_SKIN2, "palm", BW, 20)
for k in range(3):
    xk = -0.028 + 0.028 * k
    cyl_between((xk, -0.042, -0.018), (xk + 0.004, -0.044, 0.010), 0.0105, M_SKIN2, BW, "fing", True, 10)
cyl_between((-0.050, 0.020, -0.012), (-0.040, 0.034, 0.010), 0.0115, M_SKIN2, BW, "thumb", True, 12)
FA0, FA1 = V((0.115, -0.185, -0.88)), V((0.36, -0.54, -0.80))
cyl_between(FA0, FA1, 0.030, M_SKIN2, HAND, "forearm", True, 16); cyl_between(FA0 + (FA1 - FA0) * 0.35, FA1, 0.044, M_SLEEVE, HAND, "cuff", True, 16)

# ---------- timing ----------
t2, t3, t4, t5, t6, t7 = (L[i]["start"] for i in range(2, 8)); tc = CARD_START; T_LOOP = tc + 0.45
C2, C3, C5, C6, C7 = t2 - 0.08, t3 - 0.08, t5 - 0.08, t6 - 0.08, t7 - 0.08
T_END4 = t5 - 0.30   # ball reaches the exit

# ---------- animation ----------
for f in range(0, N + 1):
    t = f / FPS
    hook = t < C2 or t >= C7; stom = C2 <= t < C3; gut = C3 <= t < C5; blk = C5 <= t < C6; kidc = C6 <= t < C7
    vis(KT, hook or kidc, f); vis(HAND, hook, f)
    vis(L_7Y, t < C2 and t >= 0.10, f); vis(L_STORY, hook and t >= t7 + 0.25 and t < tc, f); vis(L_7K, kidc, f)
    KID.location = V((KX, KY, 0.004 * math.sin(2 * math.pi * t / 2.4))); KID.keyframe_insert("location", frame=f)
    vis(GS, stom or gut or blk, f)
    # stomach: food shrinks, gum stays
    for o, r in FOOD:
        k = 1.0 - 0.85 * smooth((t - t2 - 0.2) / 1.4) if stom else 1.0
        vis(o, stom, f, (r * k,) * 3)
    vis(L_NOTD, stom and t >= t2 + 0.25, f)
    # gum ball: stomach -> along the gut -> out
    if stom: p = GUM0
    elif gut: p = along((t - t3) / (T_END4 - t3)) + V((0, -0.045, 0))
    else: p = GP[-1] + V((0, -0.045, 0))
    GBALL.location = p; GBALL.keyframe_insert("location", frame=f)
    vis(GBALL, stom or (gut and t < T_END4 + 0.15), f)
    s_now = (t - t3) / (T_END4 - t3)
    vis(L_D1, gut and s_now >= 0.44, f); vis(L_D2, gut and s_now >= 0.80, f); vis(L_OUT, gut and t >= t4 + 0.30, f)
    vis(CL, blk, f); vis(ZZ, blk and t >= t5 + 0.35, f, (1 + 0.10 * ((f % 4) < 2),) * 3); vis(L_RARE, blk and t >= t5 + 0.20, f)

def shot(x, zc, height, lift=0.12, y=0.0): return (V((x, y - height / 0.6857, zc + lift)), V((x, y, zc)))
H0 = shot(0.24, 1.00, 2.10, 0.15); H1 = shot(0.24, 1.02, 1.98, 0.15)
ST0, ST1 = shot(19.88, 1.12, 0.78, 0.04), shot(19.88, 1.12, 0.72, 0.04)
G0, G1 = shot(19.99, 0.84, 1.18, 0.05), shot(19.99, 0.82, 1.12, 0.05)
B0, B1 = shot(20.12, 0.84, 0.70, 0.04), shot(20.15, 0.84, 0.64, 0.04)
K0, K1_ = shot(KX, 0.98, 1.20, 0.06, KY + 0.1), shot(KX, 1.00, 1.12, 0.06, KY + 0.1)
SEG = [(0.0, C2, H0, H1), (C2, C3, ST0, ST1), (C3, C5, G0, G1), (C5, C6, B0, B1), (C6, C7, K0, K1_), (C7, T_LOOP, H1, H0), (T_LOOP, DUR + 0.01, H0, H0)]
for f in range(0, N + 1):
    t = f / FPS; sg = next((s for s in SEG if s[0] <= t < s[1]), SEG[-1]); u = smooth((t - sg[0]) / (sg[1] - sg[0]))
    cam.location = sg[2][0].lerp(sg[3][0], u); cam.keyframe_insert("location", frame=f); tgt.location = sg[2][1].lerp(sg[3][1], u); tgt.keyframe_insert("location", frame=f)

json.dump({"t_loop": T_LOOP, "t_card": tc, "cuts": [C2, C3, C5, C6, C7], "t": [t2, t3, t4, t5, t6, t7]}, open("/home/claude/reel/beats.json", "w"), indent=1)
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
