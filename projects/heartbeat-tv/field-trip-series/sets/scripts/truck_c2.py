# The truck HQ, option C v2 "Warm-dark field unit" (picked by Jaron 11/29). Real-film rebuild.
#   blender -b --python truck_c2.py -- [front side rear inside desk boxtruck]  -> sets/renders/truckC2_<view>.png
# Env: SAMPLES (default 320), RES (default 1600x900).
#
# What changed from v1 (truck.py, option C):
# - no food-truck window / launch drawer: the curb side now has a plain hinged CREW DOOR (seal, hinges, paddle
#   handle, grab bar, fold-down step).
# - the body is a hollow shell (cargo room + cab cut out) with real apertures: every door is its own panel sitting
#   in its opening with a ~5 mm gap and black rubber seal behind it; rounded roof edges; glass with a cab behind it.
# - wheels: 225/70R19.5 tyres at true size (0.83 m) with shoulder, grooves, sipes, sidewall lettering, the contact
#   patch flattened; steel disc wheels with real hand holes and brake drums behind; liners in the wheel arches.
# - wear: road grime that rises from the ground and sprays behind the wheels, fine tar specks, light rain streaks,
#   dust on the roof - no big blotches. Vinyl has light edge chips only.
# - inside is built IN the truck (same model for every view): diamond-plate floor, plywood lining, ribs, roof bows,
#   LED fixtures, control desk with screens + rack, workbench with pegboard, shelving with cases + chargers, cable
#   tray and sagging cables, the box bolted down at the back, things people leave lying around.
import sys, os, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *
import box_c2 as BX

T = lambda n: os.path.join(TEX, n)
HW = 1.18; WALL = 0.05; IHW = HW - WALL          # half width outside / inside
ROOF = 2.96; CEIL = 2.88; FL = 0.78              # roof top, cargo ceiling, cargo floor
BULK = 4.72                                     # bulkhead (cargo room front wall)
FAX, RAX, RT, WZ = 6.08, 1.92, 0.415, 0.404      # axles, tyre radius, wheel centre height (loaded)
CREW = (3.55, 4.40, 0.82, 2.62)                  # curb-side crew door x0 x1 z0 z1
CABD = (4.84, 5.48, 0.62, 2.70)                  # cab doors
REAR = (-1.0, 1.0, 0.80, 2.70)                   # rear door aperture y0 y1 z0 z1
GAP = 0.005
MATS = {}
OBJS = {}

# ---------------------------------------------------------------- helpers
def bake(name, size, center, mat=None, bevel=0.0, segs=3, angle=40):
    bm = bmesh.new(); bmesh.ops.create_cube(bm, size=1.0)
    for v in bm.verts: v.co = Vector((v.co.x * size[0] + center[0], v.co.y * size[1] + center[1], v.co.z * size[2] + center[2]))
    o = mesh_from_bm(bm, name, mat)
    if bevel: add_bevel(o, bevel, segs, angle)
    return o

def apply_tf(o):
    o.data.transform(o.matrix_basis); o.matrix_basis = Matrix.Identity(4); return o

def bdiff(target, cutter, op="DIFFERENCE"):
    m = target.modifiers.new("Bool", "BOOLEAN"); m.object = cutter; m.operation = op; m.solver = "EXACT"; m.material_mode = "TRANSFER"
    bpy.context.view_layer.objects.active = target
    while target.modifiers[0].name != m.name: bpy.ops.object.modifier_move_up(modifier=m.name)
    bpy.ops.object.modifier_apply(modifier=m.name); bpy.data.objects.remove(cutter); return target

def autosmooth(o, deg=35):
    bm = bmesh.new(); bm.from_mesh(o.data); thr = math.radians(deg)
    for f in bm.faces: f.smooth = True
    for e in bm.edges:
        if len(e.link_faces) == 2 and e.calc_face_angle(0) > thr: e.smooth = False
    bm.to_mesh(o.data); bm.free()

def fillet(pts, radii, n=6):
    """round the corners of a closed 2D polygon; radii = {index: r}"""
    out = []; N = len(pts)
    for i, p in enumerate(pts):
        r = radii.get(i, 0)
        if not r: out.append(p); continue
        a = Vector(pts[i - 1]) - Vector(p); b = Vector(pts[(i + 1) % N]) - Vector(p)
        la, lb = a.length, b.length; a.normalize(); b.normalize()
        ang = math.acos(max(-1, min(1, a.dot(b)))); t = r / math.tan(ang / 2); t = min(t, la * 0.45, lb * 0.45)
        p0 = Vector(p) + a * t; p1 = Vector(p) + b * t
        for k in range(n + 1):   # quadratic bezier through the corner
            s = k / n; q = (1 - s) ** 2 * p0 + 2 * (1 - s) * s * Vector(p) + s * s * p1; out.append((q.x, q.y))
    return out

def rrect(a0, a1, b0, b1, r, n=5):
    return fillet([(a0, b0), (a1, b0), (a1, b1), (a0, b1)], {0: r, 1: r, 2: r, 3: r}, n)

def prism(name, pts, plane, d0, d1, mat=None):
    """2D polygon extruded between d0..d1. plane 'XZ' (pts=(x,z), extrude Y), 'YZ' (pts=(y,z), extrude X), 'XY'."""
    bm = bmesh.new()
    def P(u, v, d):
        return (u, d, v) if plane == "XZ" else (d, u, v) if plane == "YZ" else (u, v, d)
    vs0 = [bm.verts.new(P(u, v, d0)) for u, v in pts]; vs1 = [bm.verts.new(P(u, v, d1)) for u, v in pts]
    bm.faces.new(vs0); bm.faces.new(vs1[::-1])
    for i in range(len(pts)): bm.faces.new((vs0[i], vs0[(i + 1) % len(pts)], vs1[(i + 1) % len(pts)], vs1[i]))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    return mesh_from_bm(bm, name, mat)

def tube(name, pts, r, mat, res=3, nurbs=True):
    cu = bpy.data.curves.new(name, "CURVE"); cu.dimensions = "3D"; cu.bevel_depth = r; cu.bevel_resolution = res
    cu.use_fill_caps = True
    sp = cu.splines.new("NURBS" if nurbs else "POLY"); sp.points.add(len(pts) - 1)
    for p, q in zip(sp.points, pts): p.co = (q[0], q[1], q[2], 1)
    if nurbs: sp.order_u = min(4, len(pts)); sp.use_endpoint_u = True
    o = bpy.data.objects.new(name, cu); link(o); cu.materials.append(mat); return o

def cable(name, a, b, sag=0.1, r=0.006, mat=None, n=10, side=(0, 0, 0)):
    a, b = Vector(a), Vector(b); pts = []
    for k in range(n + 1):
        t = k / n; p = a.lerp(b, t); p.z -= sag * 4 * t * (1 - t); p += Vector(side) * math.sin(math.pi * t); pts.append(p)
    return tube(name, pts, r, mat or MATS["cable"])

def lathe_w(name, prof, loc, rot, mat=None, steps=96):
    return apply_tf(lathe(name, prof, loc, rot, mat, steps))

def img_mat(name, path, emit=0.0, rough=0.5, alpha=False, uvgen=False):
    m = M(name); im = m.image(path, m.coords("Generated" if uvgen else "UV"), ext="EXTEND")
    if emit:
        e = m.n("ShaderNodeEmission", Strength=emit); m.link(im.outputs["Color"], e.inputs["Color"])
        gl = m.n("ShaderNodeBsdfGlossy", Roughness=0.04); mx = m.n("ShaderNodeMixShader"); mx.inputs[0].default_value = 0.06
        m.link(e.outputs[0], mx.inputs[1]); m.link(gl.outputs[0], mx.inputs[2]); m.link(mx.outputs[0], m.out.inputs["Surface"])
    else:
        m.link(im.outputs["Color"], m.bsdf.inputs["Base Color"]); m.bsdf.inputs["Roughness"].default_value = rough
        if alpha: m.link(im.outputs["Alpha"], m.bsdf.inputs["Alpha"])
    return m.mat

def quad(name, center, size, normal_axis, mat, flip=False):
    """flat rectangle with 0..1 UVs; normal_axis '+X','-X','+Y','-Y','+Z'"""
    cx, cy, cz = center; a, b = size[0] / 2, size[1] / 2
    # vertex order = counter-clockwise seen from the side the normal points to; u runs to the viewer's right
    if normal_axis in ("+Y", "-Y"):
        s = -1 if normal_axis == "+Y" else 1
        vs = [(cx - a * s, cy, cz - b), (cx + a * s, cy, cz - b), (cx + a * s, cy, cz + b), (cx - a * s, cy, cz + b)]
    elif normal_axis in ("+X", "-X"):
        s = 1 if normal_axis == "+X" else -1
        vs = [(cx, cy - a * s, cz - b), (cx, cy + a * s, cz - b), (cx, cy + a * s, cz + b), (cx, cy - a * s, cz + b)]
    else:
        vs = [(cx - a, cy - b, cz), (cx + a, cy - b, cz), (cx + a, cy + b, cz), (cx - a, cy + b, cz)]
    me = bpy.data.meshes.new(name); me.from_pydata(vs, [], [(0, 1, 2, 3)]); me.update()
    uv = me.uv_layers.new();
    for i, l in enumerate(me.loops): uv.data[i].uv = [(0, 0), (1, 0), (1, 1), (0, 1)][l.vertex_index]
    o = bpy.data.objects.new(name, me); link(o); me.materials.append(mat); return o

# ---------------------------------------------------------------- materials
def paint2(name, base, livery=True, cap=True, chips=0.25):
    """worn fleet paint: clear-coated warm dark, cream cap, vinyl livery, road grime from the ground up + wheel
    spray, fine tar specks, light rain streaks, roof dust. Object coords = world metres for baked parts."""
    m = M(name); b = m.bsdf; oc = m.coords("Object")
    sep = m.n("ShaderNodeSeparateXYZ"); m.link(oc, sep.inputs[0]); X, Y, Z = sep.outputs["X"], sep.outputs["Y"], sep.outputs["Z"]
    geo = m.n("ShaderNodeNewGeometry"); ns = m.n("ShaderNodeSeparateXYZ"); m.link(geo.outputs["Normal"], ns.inputs[0])
    col = hexc(base)
    tone = m.mrange(m.noise(m.scale_vec(oc, (0.4, 0.4, 0.4)), scale=1.0, detail=3), 0.3, 0.7, 0.0, 1.0)
    col = m.mix(m.math("MULTIPLY", tone, 0.05), col, hexc("#3a3129"))                      # sun-fade, very low
    if cap:
        cm = m.mrange(Z, 2.538, 2.542)
        capc = m.mix(m.math("MULTIPLY", tone, 0.15), hexc(CREAM), hexc("#d6ccb4"))
        col = m.mix(cm, col, capc)
    side_any = m.mrange(m.math("ABSOLUTE", ns.outputs["Y"]), 0.55, 0.7)
    if livery:
        x0, x1, z0, z1 = 0.0, 7.1, 0.45, 3.0
        u = m.mrange(X, x0, x1); v = m.mrange(Z, z0, z1)
        uc = m.n("ShaderNodeCombineXYZ"); m.link(u, uc.inputs[0]); m.link(v, uc.inputs[1])
        us = m.n("ShaderNodeCombineXYZ"); m.link(m.math("SUBTRACT", 1.0, u), us.inputs[0]); m.link(v, us.inputs[1])
        ic = m.image(T("livery_C2_curb.png"), uc.outputs[0]); ist = m.image(T("livery_C2_street.png"), us.outputs[0])
        street = m.math("GREATER_THAN", ns.outputs["Y"], 0.0)
        lc = m.mix(street, ic.outputs["Color"], ist.outputs["Color"])
        la = m.math("MULTIPLY", m.mix(street, ic.outputs["Alpha"], ist.outputs["Alpha"], kind="FLOAT"), side_any)
        col = m.mix(la, col, lc)
    # --- road grime: from the ground up, heavier behind/around the wheel arches
    low = m.math("POWER", m.mrange(Z, 1.15, 0.35), 1.5)
    def arch(xc, reach):
        dx = m.math("MULTIPLY", m.math("SUBTRACT", X, xc - 0.25), 0.75)
        d = m.n("ShaderNodeVectorMath"); d.operation = "LENGTH"
        cv = m.n("ShaderNodeCombineXYZ"); m.link(dx, cv.inputs[0]); m.link(m.math("SUBTRACT", Z, WZ), cv.inputs[2]); m.link(cv.outputs[0], d.inputs[0])
        return m.math("POWER", m.mrange(d.outputs["Value"], reach, 0.52), 1.3)
    spray = m.math("MAXIMUM", arch(FAX, 1.25), arch(RAX, 1.45))
    brk = m.mrange(m.noise(m.scale_vec(oc, (0.25, 1.0, 3.0)), scale=22, detail=8, rough=0.6), 0.3, 0.7, 0.62, 1.0)
    grime = m.math("MULTIPLY", m.math("MAXIMUM", low, m.math("MULTIPLY", spray, 0.85)), brk, clamp=True)
    grime = m.math("MULTIPLY", grime, 0.62)
    col = m.mix(grime, col, hexc("#5f5747"))
    # tar / mud specks, low on the body
    vs = m.n("ShaderNodeTexVoronoi", Scale=120.0); m.link(oc, vs.inputs["Vector"])
    spk = m.math("MULTIPLY", m.mrange(vs.outputs["Distance"], 0.16, 0.08), m.math("MAXIMUM", m.mrange(Z, 1.0, 0.4), m.math("MULTIPLY", spray, 0.7)))
    spk = m.math("MULTIPLY", spk, m.mrange(m.noise(oc, scale=7, detail=2), 0.4, 0.6), clamp=True)
    col = m.mix(spk, col, hexc("#2a241d"))
    # rain streaks on the sides, starting under the drip rail, faint
    st = m.noise(m.scale_vec(oc, (34, 34, 0.9)), scale=1.0, detail=4, rough=0.6)
    stm = m.math("MULTIPLY", m.math("MULTIPLY", m.mrange(st, 0.56, 0.72, 0.0, 1.0), m.mrange(Z, 2.9, 1.4, 0.18, 0.02)), side_any)
    col = m.mix(stm, col, hexc("#7a705f"))
    # dust on up-facing panels (roof, hood)
    up = m.math("MULTIPLY", m.mrange(ns.outputs["Z"], 0.55, 0.9), m.mrange(m.noise(oc, scale=40, detail=4), 0.3, 0.7, 0.4, 0.6))
    col = m.mix(up, col, hexc("#9a917f"))
    # edge chips - only a few, on edges
    bev = m.n("ShaderNodeBevel", Radius=0.012); bev.samples = 6
    dot = m.n("ShaderNodeVectorMath"); dot.operation = "DOT_PRODUCT"; m.link(bev.outputs[0], dot.inputs[0]); m.link(geo.outputs["Normal"], dot.inputs[1])
    edge = m.mrange(dot.outputs["Value"], 0.99, 0.9)
    chip = m.math("MULTIPLY", m.math("MULTIPLY", edge, m.mrange(m.noise(oc, scale=40, detail=8, rough=0.7), 0.6, 0.66)), chips, clamp=True)
    col = m.mix(chip, col, hexc("#9c9a94"))
    m.link(col, b.inputs["Base Color"])
    dirt = m.math("MAXIMUM", m.math("MAXIMUM", grime, up), spk)
    m.link(m.math("ADD", 0.3, m.math("MULTIPLY", dirt, 0.5)), b.inputs["Roughness"])
    m.link(m.math("MULTIPLY", m.math("SUBTRACT", 1.0, m.math("MULTIPLY", dirt, 0.85), clamp=True), 0.9), b.inputs["Coat Weight"])
    m.link(m.math("ADD", 0.05, m.math("MULTIPLY", dirt, 0.35)), b.inputs["Coat Roughness"])
    h = m.math("ADD", m.math("MULTIPLY", m.noise(oc, scale=260, detail=2), 0.12), m.math("MULTIPLY", m.noise(m.scale_vec(oc, (1, 1, 1)), scale=0.7, detail=2), 1.0))
    nrm = m.bump(h, strength=0.02, dist=0.02); m.link(nrm, b.inputs["Normal"]); m.link(nrm, b.inputs["Coat Normal"])
    return m.mat

def grimy(name, color, rough=0.5, metal=0.0, coat=0.0, dirt="#5e5546", amt=0.6, zlo=0.0, zhi=1.0, scale=10):
    m = M(name); b = m.bsdf; oc = m.coords("Object"); sep = m.n("ShaderNodeSeparateXYZ"); m.link(oc, sep.inputs[0])
    d = m.math("MULTIPLY", m.mrange(sep.outputs["Z"], zhi, zlo, 0.2, 1.0), m.mrange(m.noise(oc, scale=scale, detail=8, rough=0.65), 0.35, 0.7, 0.2, 1.0))
    d = m.math("MULTIPLY", d, amt, clamp=True)
    m.link(m.mix(d, hexc(color), hexc(dirt)), b.inputs["Base Color"])
    m.link(m.math("ADD", rough, m.math("MULTIPLY", d, 0.4)), b.inputs["Roughness"])
    b.inputs["Metallic"].default_value = metal; b.inputs["Coat Weight"].default_value = coat
    return m.mat

def tire_mat(name, center, side):
    m = M(name); b = m.bsdf; oc = m.coords("Object")
    rel = m.n("ShaderNodeVectorMath"); rel.operation = "SUBTRACT"; m.link(oc, rel.inputs[0]); rel.inputs[1].default_value = center
    sep = m.n("ShaderNodeSeparateXYZ"); m.link(rel.outputs[0], sep.inputs[0]); X, Y, Z = sep.outputs["X"], sep.outputs["Y"], sep.outputs["Z"]
    ang = m.math("ARCTAN2", Z, X)
    r = m.math("SQRT", m.math("ADD", m.math("MULTIPLY", X, X), m.math("MULTIPLY", Z, Z)))
    tread = m.mrange(r, RT - 0.016, RT - 0.008)
    sipe = m.mrange(m.math("ABSOLUTE", m.math("SINE", m.math("ADD", m.math("MULTIPLY", ang, 62.0), m.math("MULTIPLY", Y, 26.0)))), 0.0, 0.1, 1.0, 0.0)
    u = m.math("ADD", m.math("MULTIPLY", ang, side / (2 * math.pi)), 0.5); v = m.mrange(r, 0.306, 0.342)
    cv = m.n("ShaderNodeCombineXYZ"); m.link(u, cv.inputs[0]); m.link(v, cv.inputs[1])
    txt = m.image(T("tire_text.png"), cv.outputs[0], ext="CLIP", noncolor=True)
    outer = m.math("GREATER_THAN", m.math("MULTIPLY", Y, side), 0.06)
    letters = m.math("MULTIPLY", txt.outputs["Color"], outer)
    h = m.math("ADD", m.math("MULTIPLY", m.math("MULTIPLY", sipe, tread), -1.0), m.math("MULTIPLY", letters, 0.6))
    h = m.math("ADD", h, m.math("MULTIPLY", m.noise(oc, scale=400, detail=2), 0.05))
    m.link(m.bump(h, 0.5, 0.004), b.inputs["Normal"])
    dust = m.math("MULTIPLY", m.mrange(r, RT - 0.005, 0.26, 0.85, 0.25), m.mrange(m.noise(oc, scale=14, detail=6), 0.3, 0.7, 0.4, 1.0))
    dust = m.math("MAXIMUM", dust, m.math("MULTIPLY", m.mrange(Z, -0.25, -0.42), 0.6))
    col = m.mix(dust, hexc("#121110"), hexc("#5e5649"))
    col = m.mix(m.math("MULTIPLY", letters, 0.5), col, hexc("#2a2826"))
    m.link(col, b.inputs["Base Color"])
    m.link(m.math("ADD", 0.72, m.math("MULTIPLY", dust, 0.2)), b.inputs["Roughness"])
    return m.mat

def asphalt2(lines):
    m = M("Asphalt2"); b = m.bsdf; oc = m.coords("Object"); sep = m.n("ShaderNodeSeparateXYZ"); m.link(oc, sep.inputs[0])
    X, Y = sep.outputs["X"], sep.outputs["Y"]
    agg = m.n("ShaderNodeTexVoronoi", Scale=260.0); m.link(oc, agg.inputs["Vector"])
    agg2 = m.n("ShaderNodeTexVoronoi", Scale=70.0); m.link(oc, agg2.inputs["Vector"])
    big = m.noise(oc, scale=0.25, detail=6)
    base = m.ramp(m.math("ADD", m.math("MULTIPLY", agg.outputs["Distance"], 0.35), m.math("MULTIPLY", big, 0.65)),
                  [(0.25, hexc("#2b2a28")), (0.5, hexc("#403e3a")), (0.75, hexc("#57534d"))])
    stones = m.mrange(agg2.outputs["Distance"], 0.08, 0.02, 0.0, 0.35)
    base = m.mix(stones, base, hexc("#77726a"))
    # oil drips where vehicles park (under the engine of a parked truck = x~5.5..6.5) + general tyre-track darkening
    oil = m.math("MULTIPLY", m.mrange(m.noise(m.scale_vec(oc, (1.3, 2.0, 1)), scale=1.2, detail=6), 0.6, 0.72), m.mrange(m.math("ABSOLUTE", Y), 1.4, 0.4))
    oil = m.math("MULTIPLY", oil, m.mrange(m.math("ABSOLUTE", m.math("SUBTRACT", X, 5.8)), 1.6, 0.3), clamp=True)
    base = m.mix(m.math("MULTIPLY", oil, 0.45), base, hexc("#1a1917"))
    trk = m.math("MULTIPLY", m.mrange(m.noise(m.scale_vec(oc, (0.15, 3.0, 1)), scale=1.0, detail=3), 0.45, 0.65, 0.0, 0.25), 1.0)
    base = m.mix(trk, base, hexc("#252422"))
    # sealed cracks ("tar snakes"): wiggly glossy black lines
    cr = m.n("ShaderNodeTexVoronoi", Scale=0.35, Randomness=1.0); cr.feature = "DISTANCE_TO_EDGE"
    wv = m.noise(oc, scale=1.6, detail=4, out="Color"); wp = m.n("ShaderNodeVectorMath"); wp.operation = "MULTIPLY_ADD"
    m.link(wv, wp.inputs[0]); wp.inputs[1].default_value = (0.5, 0.5, 0.5); m.link(oc, wp.inputs[2]); m.link(wp.outputs[0], cr.inputs["Vector"])
    snake = m.math("MULTIPLY", m.mrange(cr.outputs["Distance"], 0.012, 0.006), m.mrange(m.noise(oc, scale=0.9, detail=2), 0.5, 0.58))
    hair = m.n("ShaderNodeTexVoronoi", Scale=1.3, Randomness=1.0); hair.feature = "DISTANCE_TO_EDGE"; m.link(oc, hair.inputs["Vector"])
    crack = m.math("MULTIPLY", m.mrange(hair.outputs["Distance"], 0.006, 0.0), m.mrange(m.noise(oc, scale=2.5, detail=3), 0.55, 0.62))
    base = m.mix(snake, base, hexc("#0d0d0c")); base = m.mix(crack, base, hexc("#111110"))
    # painted stall lines, worn
    tot = None
    for x0, x1, y0, y1 in lines:
        a = m.math("MULTIPLY", m.math("MULTIPLY", m.math("GREATER_THAN", X, x0), m.math("LESS_THAN", X, x1)),
                   m.math("MULTIPLY", m.math("GREATER_THAN", Y, y0), m.math("LESS_THAN", Y, y1)))
        tot = a if tot is None else m.math("MAXIMUM", tot, a)
    worn = m.math("MULTIPLY", tot, m.mrange(m.math("ADD", m.noise(oc, scale=14, detail=8), m.math("MULTIPLY", agg.outputs["Distance"], 0.3)), 0.42, 0.62), clamp=True)
    base = m.mix(worn, base, hexc("#cfc6a4"))
    m.link(base, b.inputs["Base Color"])
    rough = m.math("SUBTRACT", m.mrange(agg.outputs["Distance"], 0, 1, 0.78, 0.95), m.math("ADD", m.math("MULTIPLY", snake, 0.45), m.math("MULTIPLY", oil, 0.35)))
    m.link(rough, b.inputs["Roughness"])
    hgt = m.math("ADD", m.math("MULTIPLY", agg.outputs["Distance"], 1.0), m.math("ADD", m.math("MULTIPLY", stones, -1.0), m.math("MULTIPLY", crack, -1.5)))
    m.link(m.bump(hgt, 0.35, 0.006), b.inputs["Normal"])
    return m.mat

def concrete2(name="Concrete2", joints=1.5):
    m = M(name); b = m.bsdf; oc = m.coords("Object"); sep = m.n("ShaderNodeSeparateXYZ"); m.link(oc, sep.inputs[0])
    n1 = m.noise(oc, scale=0.8, detail=8); n2 = m.noise(oc, scale=18, detail=6)
    c = m.ramp(m.math("ADD", m.math("MULTIPLY", n1, 0.7), m.math("MULTIPLY", n2, 0.3)), [(0.3, hexc("#6d6a63")), (0.55, hexc("#8b877e")), (0.8, hexc("#a29d92"))])
    jx = m.mrange(m.math("ABSOLUTE", m.math("SUBTRACT", m.math("FRACT", m.math("DIVIDE", sep.outputs["X"], joints)), 0.5)), 0.497, 0.5)
    c = m.mix(m.math("MULTIPLY", jx, 0.8), c, hexc("#3b3934"))
    st = m.mrange(m.noise(oc, scale=1.2, detail=5), 0.6, 0.75, 0, 0.5); c = m.mix(st, c, hexc("#4f4b44"))
    m.link(c, b.inputs["Base Color"]); m.link(m.mrange(n2, 0.2, 0.8, 0.7, 0.9), b.inputs["Roughness"])
    m.link(m.bump(m.math("SUBTRACT", n2, jx), 0.25, 0.005), b.inputs["Normal"]); return m.mat

def brick2():
    m = M("Brick2"); b = m.bsdf; oc = m.coords("Object"); sep = m.n("ShaderNodeSeparateXYZ"); m.link(oc, sep.inputs[0])
    cv = m.n("ShaderNodeCombineXYZ"); m.link(sep.outputs["X"], cv.inputs[0]); m.link(sep.outputs["Z"], cv.inputs[1])
    br = m.n("ShaderNodeTexBrick", Scale=1.0, **{"Mortar Size": 0.011, "Mortar Smooth": 0.3, "Brick Width": 0.205, "Row Height": 0.068, "Bias": 0.0}); br.offset = 0.5
    m.link(cv.outputs[0], br.inputs["Vector"]); br.inputs["Color1"].default_value = hexc("#7d3f2b"); br.inputs["Color2"].default_value = hexc("#5a2d20"); br.inputs["Mortar"].default_value = hexc("#9a9184")
    vn = m.noise(oc, scale=40, detail=6); fine = m.noise(oc, scale=300, detail=2)
    c = m.mix(m.mrange(vn, 0.4, 0.75, 0, 0.3), br.outputs["Color"], hexc("#3a2a22"))
    stain = m.math("MULTIPLY", m.mrange(m.noise(m.scale_vec(oc, (8, 8, 0.5)), scale=1.0, detail=4), 0.55, 0.75), m.mrange(sep.outputs["Z"], 7.5, 3.0, 0.5, 0.1))
    c = m.mix(stain, c, hexc("#2b2622"))
    c = m.mix(m.mrange(sep.outputs["Z"], 0.9, 0.0, 0.0, 0.5), c, hexc("#4a4038"))
    m.link(c, b.inputs["Base Color"]); b.inputs["Roughness"].default_value = 0.88
    m.link(m.bump(m.math("ADD", m.math("MULTIPLY", br.outputs["Factor"], -1.0), m.math("ADD", m.math("MULTIPLY", vn, 0.2), m.math("MULTIPLY", fine, 0.15))), 0.6, 0.01), b.inputs["Normal"])
    return m.mat

def diamond_plate():
    m = M("DiamondPlate"); b = m.bsdf; oc = m.coords("Object"); sep = m.n("ShaderNodeSeparateXYZ"); m.link(m.scale_vec(oc, (30, 30, 30)), sep.inputs[0])
    fx = m.math("FRACT", sep.outputs["X"]); fy = m.math("FRACT", sep.outputs["Y"])
    par = m.math("MODULO", m.math("ADD", m.math("FLOOR", sep.outputs["X"]), m.math("FLOOR", sep.outputs["Y"])), 2.0)
    a = m.math("SUBTRACT", fx, 0.5); c = m.math("SUBTRACT", fy, 0.5)
    u1 = m.math("ADD", a, c); v1 = m.math("SUBTRACT", a, c)
    u = m.mix(par, u1, v1, kind="FLOAT"); v = m.mix(par, v1, u1, kind="FLOAT")
    lozenge = m.math("ADD", m.math("MULTIPLY", m.math("MULTIPLY", u, u), 12.0), m.math("MULTIPLY", m.math("MULTIPLY", v, v), 0.9))
    bumpv = m.mrange(lozenge, 0.35, 0.2)
    scuff = m.mrange(m.noise(m.scale_vec(oc, (1, 4, 1)), scale=6, detail=8), 0.45, 0.7, 0, 1)
    dirt = m.mrange(m.noise(oc, scale=2.5, detail=6), 0.4, 0.75, 0.1, 0.7)
    col = m.mix(dirt, hexc("#a6a6a2"), hexc("#4c463c"))
    col = m.mix(m.math("MULTIPLY", bumpv, m.math("SUBTRACT", 1.0, dirt)), col, hexc("#c9c9c4"))
    m.link(col, b.inputs["Base Color"]); b.inputs["Metallic"].default_value = 0.9
    m.link(m.math("ADD", m.math("MULTIPLY", scuff, 0.25), m.math("MULTIPLY", dirt, 0.4)), b.inputs["Roughness"])
    m.link(m.bump(bumpv, 0.5, 0.002), b.inputs["Normal"]); return m.mat

def plywood(name="Plywood", color="#c9a678"):
    m = M(name); b = m.bsdf; oc = m.coords("Object")
    wv = m.n("ShaderNodeTexWave", Scale=3.0, Distortion=6.0, Detail=4.0); wv.wave_type = "BANDS"; wv.bands_direction = "X"
    m.link(m.scale_vec(oc, (0.6, 4, 4)), wv.inputs["Vector"])
    g = m.mrange(wv.outputs["Color"], 0.2, 0.9, 0, 1)
    col = m.mix(m.math("MULTIPLY", g, 0.35), hexc(color), hexc("#8f6d45"))
    col = m.mix(m.mrange(m.noise(oc, scale=3, detail=5), 0.5, 0.8, 0, 0.35), col, hexc("#5f4b36"))
    m.link(col, b.inputs["Base Color"]); b.inputs["Roughness"].default_value = 0.55; b.inputs["Coat Weight"].default_value = 0.2
    m.link(m.bump(g, 0.05, 0.001), b.inputs["Normal"]); return m.mat

def stripes_mat(name, axis="X", period=0.3):
    m = M(name); b = m.bsdf; oc = m.coords("Object"); sep = m.n("ShaderNodeSeparateXYZ"); m.link(oc, sep.inputs[0])
    s = m.math("GREATER_THAN", m.math("FRACT", m.math("DIVIDE", sep.outputs[axis], period)), 0.5)
    m.link(m.mix(s, hexc("#c7121c"), hexc("#e9e7df")), b.inputs["Base Color"]); b.inputs["Roughness"].default_value = 0.3
    b.inputs["Coat Weight"].default_value = 0.5; return m.mat

def mats():
    MATS["paint"] = paint2("Paint", "#1f1913")
    MATS["paint_plain"] = paint2("PaintPlain", "#1f1913", livery=False)
    MATS["black"] = simple("BlackTrim", "#141414", rough=0.55)
    MATS["plastic"] = grimy("BlackPlastic", "#161616", rough=0.6, amt=0.5, zhi=1.2)
    MATS["rubber"] = simple("Rubber", "#0b0b0b", rough=0.85)
    MATS["seal"] = simple("Seal", "#070707", rough=0.75)
    MATS["liner"] = grimy("ArchLiner", "#0f0f0f", rough=0.9, dirt="#4d4538", amt=0.8, zhi=1.0, scale=14)
    MATS["chrome"] = simple("Chrome", "#d5d5d5", rough=0.1, metal=1.0)
    MATS["alu"] = brushed("Alu", "#b7b6b1", 0.32, 0.35)
    MATS["steel"] = simple("Steel", "#8a8a86", rough=0.35, metal=1.0)
    MATS["glass"] = glass("Glass", "#a9b8b6", 0.0)
    MATS["lens_w"] = simple("LensW", "#f2f2ee", rough=0.03, trans=0.95, coat=1)
    MATS["lens_a"] = simple("LensA", "#e07a10", rough=0.05, trans=0.9, coat=1)
    MATS["lens_r"] = simple("LensR", "#a00c0c", rough=0.05, trans=0.9, coat=1)
    MATS["reflector"] = simple("Reflector", "#e0e0e0", rough=0.15, metal=1.0)
    MATS["chassis"] = grimy("Chassis", "#141210", rough=0.75, dirt="#5a5143", amt=0.9, zhi=0.8, scale=8)
    MATS["rust"] = grimy("RustPipe", "#4d2b18", rough=0.85, dirt="#2a1a10", amt=0.6)
    MATS["rim"] = grimy("RimPaint", "#a9a8a2", rough=0.4, coat=0.3, dirt="#5b4630", amt=0.65, zlo=0.0, zhi=0.9, scale=12)
    MATS["drum"] = grimy("Drum", "#3a3029", rough=0.7, metal=0.5, dirt="#5b3a22", amt=0.7)
    MATS["cable"] = simple("CableBlack", "#101010", rough=0.5)
    MATS["fabric"] = simple("SeatVinyl", "#1c1b1a", rough=0.6, coat=0.15)
    MATS["dash"] = simple("Dash", "#1e1e1e", rough=0.7)

# ---------------------------------------------------------------- body
def body_shell():
    side = [(0, 0.52), (0, ROOF), (5.5, ROOF), (5.85, 2.925), (6.08, 2.81), (6.18, 2.64), (6.58, 1.74), (6.98, 1.58), (7.06, 1.42), (7.06, 0.55), (6.7, 0.52)]
    side = fillet(side, {0: 0.02, 1: 0.11, 4: 0.08, 5: 0.06, 6: 0.05, 7: 0.06, 8: 0.05, 9: 0.03})
    body = prism("Body", side, "XZ", -HW, HW, MATS["paint"])
    sec = fillet([(-HW, 0.3), (HW, 0.3), (HW, ROOF), (-HW, ROOF)], {2: 0.15, 3: 0.15}, 8)
    secp = prism("Sec", sec, "YZ", -0.3, 7.4); bdiff(body, secp, "INTERSECT")
    # hollow: cargo room, cab, the space behind the windshield
    bdiff(body, bake("cutCargo", (BULK - 0.035, 2 * IHW, CEIL - FL), ((BULK + 0.035) / 2, 0, (CEIL + FL) / 2)))
    bdiff(body, bake("cutCab", (5.98 - (BULK + 0.06), 2 * IHW, 2.74 - 0.62), ((5.98 + BULK + 0.06) / 2, 0, (2.74 + 0.62) / 2)))
    bdiff(body, bake("cutDash", (6.52 - 5.9, 2 * IHW, 1.62 - 0.62), ((6.52 + 5.9) / 2, 0, (1.62 + 0.62) / 2)))
    sl = bake("cutSlope", (0.3, 2 * IHW, 0.86), (0, 0, 0)); sl.location = (6.38 - 0.914 * 0.19, 0, 2.19 - 0.406 * 0.19); sl.rotation_euler[1] = math.radians(-24); apply_tf(sl); bdiff(body, sl)
    bdiff(body, bake("cutWalk", (0.3, 0.75, 1.9), (BULK + 0.03, -0.1, FL + 0.95)))
    # windshield panes
    for s in (-1, 1):
        w = Vector((6.38, s * 0.53, 2.19)); c = bake("cutWS", (0.2, 0.92, 0.80), (0, 0, 0)); c.location = w; c.rotation_euler[1] = math.radians(-24); apply_tf(c); bdiff(body, c)
    # apertures: rear doors, crew door, cab doors (rounded corners), wheel arches
    bdiff(body, prism("cutRear", rrect(REAR[0], REAR[1], REAR[2], REAR[3], 0.06), "YZ", -0.1, 0.1))
    x0, x1, z0, z1 = CREW; bdiff(body, prism("cutCrew", rrect(x0, x1, z0, z1, 0.06), "XZ", -HW - 0.1, -IHW + 0.01))
    x0, x1, z0, z1 = CABD
    for s in (-1, 1): bdiff(body, prism("cutCab", rrect(x0, x1, z0, z1, 0.07), "XZ", s * (IHW - 0.01), s * (HW + 0.1)))
    for ax, r, yi in ((FAX, 0.53, 0.86), (RAX, 0.55, 0.66)):
        for s in (-1, 1):
            c = cyl("cutArch", r, HW + 0.2 - yi, (ax, s * (yi + (HW + 0.2 - yi) / 2), WZ), (90, 0, 0), None, 96); apply_tf(c); bdiff(body, c)
    autosmooth(body, 30)
    bv = body.modifiers.new("Bevel", "BEVEL"); bv.width = 0.006; bv.segments = 2; bv.limit_method = "ANGLE"; bv.angle_limit = math.radians(30)
    body.modifiers.new("WN", "WEIGHTED_NORMAL").keep_sharp = True
    OBJS["body"] = body
    P = [body]
    # wheel-house liners (inside the arches) + boxes over the rear wheels inside the cargo room
    for ax, r, yi in ((FAX, 0.53, 0.86), (RAX, 0.55, 0.66)):
        for s in (-1, 1):
            prof = [(r, -0.0), (r + 0.015, 0.0)]
            ln = lathe_w("ArchLiner", [(r - 0.004, yi - 0.001), (r + 0.01, yi - 0.001), (r + 0.01, HW - 0.004), (r - 0.004, HW - 0.004)], (ax, 0, WZ), (90 if s > 0 else -90, 0, 0), MATS["liner"], 96)
            # keep only the upper part (z > body bottom)
            bm = bmesh.new(); bm.from_mesh(ln.data)
            for v in bm.verts:
                v.co.y = abs(v.co.y) * s
            bmesh.ops.delete(bm, geom=[v for v in bm.verts if v.co.z < 0.5], context="VERTS"); bm.to_mesh(ln.data); bm.free(); P.append(ln)
            P.append(bake("ArchCap", (2 * r + 0.02, 0.01, WZ + r + 0.01 - 0.5), (ax, s * (yi - 0.004), (0.5 + WZ + r + 0.01) / 2), MATS["liner"]))
    return P

def door_leaf(name, pts, plane, d_out, d_in, mat, seal_pad=0.012):
    """an outer skin panel + a rubber seal frame visible in the gap behind it + an inner lining."""
    P = [prism(name, pts, plane, d_in, d_out, mat)]
    return P

def side_door(name, rect, s, mat, win=None, lining=None):
    """panel in an aperture on side s (+1/-1): skin 2.5 cm, gap 5 mm all round, seal behind, inner trim."""
    x0, x1, z0, z1 = rect; r = 0.07 if name.startswith("Cab") else 0.06
    pts = rrect(x0 + GAP, x1 - GAP, z0 + GAP, z1 - GAP, r - GAP)
    o = prism(name, pts, "XZ", s * (HW - 0.025), s * (HW - 0.0005), mat)
    if win:
        wx0, wx1, wz0, wz1 = win; bdiff(o, prism("cutW", rrect(wx0, wx1, wz0, wz1, 0.04), "XZ", s * (HW - 0.1), s * (HW + 0.1)))
    autosmooth(o, 30); bv = o.modifiers.new("Bevel", "BEVEL"); bv.width = 0.004; bv.segments = 2; bv.limit_method = "ANGLE"; bv.angle_limit = math.radians(30)
    o.modifiers.new("WN", "WEIGHTED_NORMAL").keep_sharp = True
    P = [o]
    seal = prism(name + "Seal", rrect(x0 - 0.01, x1 + 0.01, z0 - 0.01, z1 + 0.01, r), "XZ", s * (HW - 0.034), s * (HW - 0.025), MATS["seal"])
    if win: bdiff(seal, prism("cutW", rrect(win[0] - 0.01, win[1] + 0.01, win[2] - 0.01, win[3] + 0.01, 0.05), "XZ", s * (HW - 0.2), s * (HW + 0.1)))
    P.append(seal)
    if win:
        wx0, wx1, wz0, wz1 = win
        P.append(prism(name + "Gasket", rrect(wx0 - 0.012, wx1 + 0.012, wz0 - 0.012, wz1 + 0.012, 0.05), "XZ", s * (HW - 0.012), s * (HW + 0.002), MATS["rubber"]))
        bdiff(P[-1], prism("cutG", rrect(wx0 + 0.006, wx1 - 0.006, wz0 + 0.006, wz1 - 0.006, 0.035), "XZ", s * (HW - 0.2), s * (HW + 0.1)))
        P.append(bake(name + "Glass", (wx1 - wx0, 0.006, wz1 - wz0), ((wx0 + wx1) / 2, s * (HW - 0.008), (wz0 + wz1) / 2), MATS["glass"]))
    if lining:
        li = prism(name + "Lining", rrect(x0 + 0.02, x1 - 0.02, z0 + 0.02, z1 - 0.02, 0.05), "XZ", s * (IHW - 0.0), s * (HW - 0.034), lining)
        if win: bdiff(li, prism("cutW", rrect(win[0], win[1], win[2], win[3], 0.04), "XZ", s * (HW - 0.3), s * (HW + 0.1)))
        P.append(li)
    return P

def exterior_trim():
    P = []
    # crew door (curb side, -Y): panel, hinges at the rear edge, paddle handle, grab bar, fold-down step
    x0, x1, z0, z1 = CREW; s = -1
    P += side_door("CrewDoor", CREW, s, MATS["paint"], lining=MATS["alu"])
    for zz in (z0 + 0.25, (z0 + z1) / 2, z1 - 0.25):
        P.append(bake("Hinge", (0.05, 0.016, 0.11), (x0 - 0.012, s * (HW + 0.006), zz), MATS["steel"], bevel=0.004))
        P.append(cyl("HingePin", 0.009, 0.13, (x0 - 0.012, s * (HW + 0.014), zz), (0, 0, 0), MATS["steel"], 16))
    P.append(bake("PaddleRecess", (0.06, 0.012, 0.16), (x1 - 0.09, s * (HW + 0.002), 1.62), MATS["black"], bevel=0.008))
    P.append(bake("Paddle", (0.035, 0.016, 0.12), (x1 - 0.09, s * (HW + 0.009), 1.6), MATS["chrome"], bevel=0.006))
    P.append(cyl("LockCyl", 0.011, 0.012, (x1 - 0.09, s * (HW + 0.008), 1.75), (90, 0, 0), MATS["chrome"], 24))
    for zz in (1.15, 2.0): P.append(cyl("GrabStand", 0.014, 0.05, (x1 + 0.1, s * (HW + 0.025), zz), (90, 0, 0), MATS["chrome"], 16))
    P.append(cyl("GrabBar", 0.016, 0.9, (x1 + 0.1, s * (HW + 0.05), 1.575), (0, 0, 0), MATS["chrome"], 20))
    P.append(bake("StepTread", (0.82, 0.24, 0.03), ((x0 + x1) / 2, s * (HW - 0.06), 0.44), diamond_plate(), bevel=0.005))
    for xx in (x0 + 0.08, x1 - 0.08): P.append(bake("StepBracket", (0.03, 0.2, 0.12), (xx, s * (HW - 0.1), 0.5), MATS["chassis"]))
    # cab doors (both sides) with drop windows, handles
    x0, x1, z0, z1 = CABD; win = (x0 + 0.08, x1 - 0.08, 1.78, 2.55)
    for s in (-1, 1):
        P += side_door("CabDoor%d" % s, CABD, s, MATS["paint"], win=win)
        P.append(bake("CabHandle", (0.16, 0.025, 0.035), (x0 + 0.13, s * (HW + 0.012), 1.5), MATS["chrome"], bevel=0.008))
        P.append(bake("CabStep", (0.6, 0.28, 0.035), ((x0 + x1) / 2, s * (HW - 0.12), 0.42), diamond_plate(), bevel=0.005))
        P.append(bake("CabStepWell", (0.62, 0.3, 0.2), ((x0 + x1) / 2, s * (HW - 0.17), 0.55), MATS["liner"]))
    # rub rail + drip rails + conspicuity tape + rivet lines on the cargo body
    for s in (-1, 1):
        P.append(bake("DripRail", (5.5, 0.026, 0.022), (2.75, s * (HW + 0.006), 2.80), MATS["paint_plain"], bevel=0.006))
        for (a, b) in ((0.05, CREW[0] - 0.03) if s < 0 else (0.05, BULK - 0.05), (CREW[1] + 0.03, BULK - 0.05) if s < 0 else (0, 0)):
            if b - a < 0.1: continue
            P.append(bake("Tape", (b - a, 0.003, 0.05), ((a + b) / 2, s * (HW + 0.0016), 1.0), stripes_mat("TapeM", "X", 0.3)))
        for xp in (0.6, 1.25, 1.9, 2.55, 3.25, 4.62):
            if s < 0 and CREW[0] - 0.08 < xp < CREW[1] + 0.08: continue
            P.append(bake("Seam", (0.032, 0.003, 1.72), (xp, s * (HW + 0.0012), 1.94), MATS["paint"], bevel=0.0012, segs=1))
        for xp in (0.6, 1.25, 2.55, 3.25, 4.62):
            if s < 0 and CREW[0] - 0.08 < xp < CREW[1] + 0.08: continue
            rv = sphere("Rivet", 0.0055, (xp, s * (HW + 0.0005), 1.08), MATS["paint_plain"], 8); array_lin(rv, 24, (0, 0, 0.068)); P.append(rv)
    # windshield: glass, rubber gaskets, centre post, wipers
    for s in (-1, 1):
        g = bake("WS", (0.006, 0.92, 0.80), (0, 0, 0), MATS["glass"]); g.location = (6.38 - 0.914 * 0.012, s * 0.53, 2.19 - 0.406 * 0.012); g.rotation_euler[1] = math.radians(-24); apply_tf(g); P.append(g)
        fr = prism("WSGasket", rrect(-0.475, 0.475, -0.415, 0.415, 0.05), "YZ", -0.012, 0.012, MATS["rubber"])
        bdiff(fr, prism("cutG", rrect(-0.455, 0.455, -0.395, 0.395, 0.04), "YZ", -0.1, 0.1))
        fr.location = (6.38, s * 0.53, 2.19); fr.rotation_euler[1] = math.radians(-24); apply_tf(fr); P.append(fr)
    for yy in (-0.52, 0.42):
        wp = bake("Wiper", (0.012, 0.78, 0.01), (0, 0, 0), MATS["black"]); wp.location = (6.53, yy, 1.86); wp.rotation_euler = (math.radians(8), math.radians(-24), 0); apply_tf(wp); P.append(wp)
        P.append(cyl("WiperPivot", 0.015, 0.03, (6.56, yy - 0.33, 1.8), (0, 66, 0), MATS["black"], 16))
    # front: grille, lamps, bumper, plate, ID lights
    P.append(bake("GrilleSurround", (0.03, 1.32, 0.56), (7.07, 0, 1.08), MATS["black"], bevel=0.012))
    P.append(bake("GrilleBack", (0.02, 1.2, 0.46), (7.06, 0, 1.08), simple("GrilleVoid", "#020202", rough=0.9)))
    for k in range(8): P.append(bake("GrilleBar", (0.035, 1.22, 0.022), (7.085, 0, 0.88 + k * 0.057), MATS["plastic"], bevel=0.005))
    for s in (-1, 1):
        cx, cy, cz = 7.07, s * 0.86, 1.15
        P.append(bake("LampBezel", (0.05, 0.3, 0.3), (cx, cy, cz), MATS["chrome"], bevel=0.03))
        P.append(lathe_w("Reflector", [(0.0, -0.05), (0.04, -0.045), (0.08, -0.025), (0.095, 0.0)], (cx + 0.03, cy, cz), (0, 90, 0), MATS["reflector"], 48))
        P.append(lathe_w("HeadLens", [(0.0, 0.012), (0.06, 0.01), (0.095, 0.0), (0.097, -0.005)], (cx + 0.03, cy, cz), (0, 90, 0), MATS["lens_w"], 48))
        P.append(bake("TurnBox", (0.04, 0.24, 0.1), (7.075, cy, 0.86), MATS["lens_a"], bevel=0.015))
        P.append(bake("TurnRefl", (0.02, 0.22, 0.08), (7.05, cy, 0.86), MATS["reflector"]))
        P.append(bake("SideMarker", (0.1, 0.02, 0.05), (6.95, s * (HW + 0.004), 1.0), MATS["lens_a"], bevel=0.008))
        P.append(bake("SideMarkerR", (0.1, 0.02, 0.05), (0.12, s * (HW + 0.004), 1.0), MATS["lens_r"], bevel=0.008))
    P.append(bake("FBumper", (0.2, 2.44, 0.26), (7.15, 0, 0.6), grimy("BumperPaint", "#1b1a19", rough=0.45, coat=0.3, amt=0.8, zhi=0.9), bevel=0.035))
    P.append(bake("FPlate", (0.006, 0.305, 0.152), (7.253, 0, 0.62), img_mat("PlateM", T("plate_C2.png"), rough=0.35)))
    for yy in (-1.02, -0.12, 0, 0.12, 1.02): P.append(bake("IDLight", (0.06, 0.08, 0.035), (5.98, yy, 2.85), MATS["lens_a"], bevel=0.01))
    # rear: hinges, tails, ID lights, step bumper, plate, tape, ladder on the street-side corner
    for s in (-1, 1):
        P.append(bake("TailHousing", (0.05, 0.2, 0.55), (-0.02, s * 1.075, 1.12), MATS["black"], bevel=0.015))
        for k, (mm, zz) in enumerate(((MATS["lens_r"], 1.3), (MATS["lens_a"], 1.12), (MATS["lens_w"], 0.95))):
            P.append(bake("TailLens", (0.02, 0.16, 0.15), (-0.048, s * 1.075, zz), mm, bevel=0.01))
            P.append(bake("TailRefl", (0.01, 0.15, 0.14), (-0.036, s * 1.075, zz), MATS["reflector"]))
        P.append(bake("MudFlap", (0.012, 0.52, 0.48), (RAX - 0.68, s * 0.92, 0.33), MATS["rubber"]))
    for yy in (-0.16, 0, 0.16): P.append(bake("RearID", (0.035, 0.07, 0.035), (-0.012, yy, 2.86), MATS["lens_r"], bevel=0.008))
    P.append(bake("RBumper", (0.3, 2.3, 0.16), (-0.13, 0, 0.5), grimy("RBumperPaint", "#1b1a19", rough=0.5, amt=0.9, zhi=0.9), bevel=0.02))
    P.append(bake("RStep", (0.26, 1.6, 0.025), (-0.13, 0, 0.59), diamond_plate(), bevel=0.004))
    P.append(bake("RPlate", (0.006, 0.305, 0.152), (-0.283, 0.55, 0.5), img_mat("PlateM2", T("plate_C2.png"), rough=0.35)))
    for yy in (0.97, 1.13):
        P.append(cyl("LadRail", 0.016, 2.0, (0.12 if yy > 1 else 0.45, HW + 0.08, 1.85), (0, 0, 0), MATS["alu"], 16))
    for k in range(7): P.append(cyl("LadRung", 0.013, 0.33, (0.285, HW + 0.08, 1.0 + k * 0.28), (0, 90, 0), MATS["alu"], 12))
    for zz in (1.0, 2.7):
        for xx in (0.12, 0.45): P.append(bake("LadStand", (0.03, 0.08, 0.03), (xx, HW + 0.04, zz), MATS["alu"]))
    # mirrors (west-coast style) on the cab
    for s in (-1, 1):
        x = 6.12; zb = 1.9; yo = 1.45
        for zz in (zb, zb + 0.55): P.append(cyl("MirArm", 0.011, yo - HW + 0.04, (x, s * (HW + (yo - HW) / 2), zz), (90, 0, 0), MATS["black"], 12))
        P.append(cyl("MirPost", 0.011, 0.64, (x, s * yo, zb + 0.27), (0, 0, 0), MATS["black"], 12))
        P.append(bake("MirHead", (0.05, 0.2, 0.42), (x - 0.03, s * yo, zb + 0.28), MATS["black"], bevel=0.02))
        P.append(bake("MirGlass", (0.004, 0.18, 0.39), (x + 0.0, s * yo, zb + 0.28), MATS["chrome"]))
        P.append(sphere("MirConvex", 0.075, (x - 0.02, s * yo, zb - 0.1), MATS["black"], 20, (0.45, 1, 1)))
    return P

def rear_doors(open_deg=0.0):
    """two leaves in the rear aperture, hinged at the outer edges; open_deg swings them out to the sides."""
    P = []; y0, y1, z0, z1 = REAR
    dec = img_mat("RearDecal", T("rear_C2.png"), rough=0.4, alpha=True)
    HX = -0.015          # hinge axis x (just outside the rear face at x=0); leaf local x = world x - HX
    for s in (-1, 1):
        hy = s * (y1 + 0.01); hinge = empty("RearHinge%d" % s, (HX, hy, 0.0))
        lx = lambda wx: wx - HX
        ya, yb = (s * (GAP / 2), s * (y1 - GAP))
        pts = [(y - hy, z) for y, z in rrect(min(ya, yb), max(ya, yb), z0 + GAP, z1 - GAP, 0.055)]
        leaf = prism("RearLeaf%d" % s, pts, "YZ", lx(0.0), lx(0.025), MATS["paint_plain"])
        wy0, wy1 = sorted((s * 0.2, s * 0.75)); wz0, wz1 = 2.0, 2.45
        bdiff(leaf, prism("cutW", rrect(wy0 - hy, wy1 - hy, wz0, wz1, 0.04), "YZ", -0.2, 0.2))
        autosmooth(leaf, 30); bv = leaf.modifiers.new("Bevel", "BEVEL"); bv.width = 0.004; bv.segments = 2; bv.limit_method = "ANGLE"; bv.angle_limit = math.radians(30)
        leaf.modifiers.new("WN", "WEIGHTED_NORMAL").keep_sharp = True
        g = prism("RearGasket", rrect(wy0 - hy - 0.012, wy1 - hy + 0.012, wz0 - 0.012, wz1 + 0.012, 0.05), "YZ", lx(-0.003), lx(0.012), MATS["rubber"])
        bdiff(g, prism("cutG", rrect(wy0 - hy + 0.006, wy1 - hy - 0.006, wz0 + 0.006, wz1 - 0.006, 0.035), "YZ", -0.2, 0.2))
        gl = bake("RearGlass", (0.006, wy1 - wy0, wz1 - wz0), (lx(0.008), (wy0 + wy1) / 2 - hy, (wz0 + wz1) / 2), MATS["glass"])
        lin = prism("RearLining", rrect(min(ya, yb) - hy + 0.02, max(ya, yb) - hy - 0.02, z0 + 0.04, z1 - 0.04, 0.04), "YZ", lx(0.025), lx(0.031), MATS["alu"])
        bdiff(lin, prism("cutW", rrect(wy0 - hy, wy1 - hy, wz0, wz1, 0.04), "YZ", -0.2, 0.2))
        kids = [leaf, g, gl, lin]
        for zz in (z0 + 0.25, (z0 + z1) / 2, z1 - 0.25):
            kids.append(bake("RHinge", (0.012, 0.16, 0.09), (lx(-0.006), -s * 0.07, zz), MATS["steel"], bevel=0.004))
            kids.append(cyl("RHingePin", 0.012, 0.11, (0.0, 0.0, zz), (0, 0, 0), MATS["steel"], 16))
        # decal: seen from behind -Y is on the viewer's right, so the image's left half goes on the +Y leaf
        dq = quad("RearDec%d" % s, (lx(-0.0012), s * 0.5 - hy, 1.55), (0.9, 0.9), "-X", dec)
        uvl = dq.data.uv_layers[0]
        for i, l in enumerate(dq.data.loops):
            u, v = uvl.data[i].uv; uvl.data[i].uv = ((u * 0.5 + (0.5 if s < 0 else 0.0)), v)
        kids.append(dq)
        kids.append(bake("RearTape", (0.003, 0.9, 0.05), (lx(-0.0015), s * 0.5 - hy, 0.9), stripes_mat("TapeR", "Y", 0.3)))
        if s < 0:   # lock rods + handle on the curb leaf (it opens first)
            for yy in (0.2, 0.75):
                kids.append(cyl("LockRod", 0.012, z1 - z0 - 0.1, (lx(-0.014), s * yy - hy, (z0 + z1) / 2), (0, 0, 0), MATS["steel"], 16))
                kids.append(bake("RodGuide", (0.016, 0.05, 0.04), (lx(-0.008), s * yy - hy, z0 + 0.4), MATS["steel"]))
            kids.append(bake("RHandle", (0.03, 0.24, 0.035), (lx(-0.03), s * 0.48 - hy, 1.3), MATS["chrome"], bevel=0.01))
        for k in kids: k.parent = hinge
        hinge.rotation_euler[2] = math.radians(-open_deg * s)
        P += [hinge] + kids
    # seal frame in the rear aperture, behind the leaves
    sf = prism("RearSeal", rrect(y0 - 0.012, y1 + 0.012, z0 - 0.012, z1 + 0.012, 0.06), "YZ", 0.025, 0.034, MATS["seal"])
    bdiff(sf, prism("cutS", rrect(y0 + 0.02, y1 - 0.02, z0 + 0.02, z1 - 0.02, 0.05), "YZ", -0.1, 0.1)); P.append(sf)
    return P

# ---------------------------------------------------------------- wheels + underbody
def tire(name, center, side):
    w = 0.226; prof = [(0.25, -0.083), (0.27, -0.094), (0.33, -0.113), (0.385, -0.107), (0.405, -0.097), (RT, -0.08), (RT, -0.05),
                       (RT - 0.012, -0.046), (RT - 0.012, -0.036), (RT, -0.032), (RT, 0.032), (RT - 0.012, 0.036), (RT - 0.012, 0.046), (RT, 0.05),
                       (RT, 0.08), (0.405, 0.097), (0.385, 0.107), (0.33, 0.113), (0.27, 0.094), (0.25, 0.083)]
    prof = [(r, z) for r, z in prof]
    t = lathe(name, prof, center, (90, 0, 0), None, 128); apply_tf(t)
    for v in t.data.vertices:
        if v.co.z < 0.004: v.co.z = 0.004 - (0.004 - v.co.z) * 0.08
    t.data.materials.append(tire_mat("Tyre_" + name, center, side)); return t

def wheel(name, x, y, side, dual=False):
    """side=+1 outer face +Y. y = centre of the (outer) tyre."""
    P = []; c = (x, y, WZ)
    ys = [y] + ([y - side * 0.255] if dual else [])
    for k, yy in enumerate(ys): P.append(tire("%s_t%d" % (name, k), (x, yy, WZ), side))
    # steel disc wheel: rim barrel + dished disc with 5 hand holes; lathe axis = outward (side)
    dish = 0.05 if not dual else 0.0
    prof = [(0.0, dish + 0.02), (0.09, dish + 0.02), (0.11, dish + 0.012), (0.2, dish - 0.005), (0.226, dish - 0.012),
            (0.243, 0.07), (0.252, 0.085), (0.244, 0.09), (0.236, 0.075), (0.236, -0.09), (0.244, -0.105), (0.252, -0.1)]
    rim = lathe("Rim_" + name, prof, c, (-90 * side, 0, 0), MATS["rim"], 96); apply_tf(rim)
    so = rim.modifiers.new("Solid", "SOLIDIFY"); so.thickness = 0.006; bpy.context.view_layer.objects.active = rim; bpy.ops.object.modifier_apply(modifier="Solid")
    for k in range(5):
        a = 2 * math.pi * (k + 0.5) / 5
        cu = cyl("cutHole", 0.04, 0.2, (x + 0.165 * math.cos(a), y, WZ + 0.165 * math.sin(a)), (90, 0, 0), None, 32); apply_tf(cu)
        cu.scale = (1, 1, 1); bdiff(rim, cu)
    for p in rim.data.polygons: p.use_smooth = True
    P.append(rim)
    P.append(cyl("Drum", 0.205, 0.16, (x, y - side * (0.09 if not dual else 0.2), WZ), (90, 0, 0), MATS["drum"], 48))
    hub = cyl("Hub", 0.075, 0.07, (x, y + side * (0.065 if not dual else 0.03), WZ), (90, 0, 0), MATS["chassis"], 32, bevel=0.01); P.append(hub)
    nn = 10 if dual else 8
    for k in range(nn):
        a = 2 * math.pi * k / nn
        P.append(cyl("Nut", 0.013, 0.03, (x + 0.112 * math.cos(a), y + side * (0.05 if not dual else 0.025), WZ + 0.112 * math.sin(a)), (90, 0, 0), MATS["steel"], 6))
    return P

def underbody():
    P = []; ch = MATS["chassis"]
    for s in (-1, 1):
        P.append(bake("Rail", (6.6, 0.075, 0.1), (3.55, s * 0.46, 0.53), ch))
        for (ax, ln) in ((RAX, 1.4), (FAX, 1.1)):
            for k in range(4): P.append(bake("Leaf", (ln - k * 0.25, 0.07, 0.013), (ax, s * 0.46, 0.476 + k * 0.014), ch))
            P.append(cyl("Shock", 0.03, 0.32, (ax + 0.2, s * 0.62, 0.43), (12, 0, 0), ch, 16))
    P.append(cyl("RAxle", 0.065, 1.55, (RAX, 0, WZ), (90, 0, 0), ch, 24)); P.append(sphere("Diff", 0.17, (RAX, 0, WZ - 0.02), ch, 24, (1, 0.8, 1)))
    P.append(cyl("FAxle", 0.06, 1.75, (FAX, 0, WZ), (90, 0, 0), ch, 24))
    P.append(cyl("Driveshaft", 0.04, 3.3, (3.75, 0, 0.42), (0, 90, 0), ch, 16))
    P.append(cyl("Tank", 0.22, 0.78, (3.0, -0.78, 0.33), (0, 90, 0), grimy("TankM", "#2a2a2a", rough=0.5, amt=0.8), 40, bevel=0.03))
    for xx in (2.75, 3.25): P.append(cyl("TankStrap", 0.225, 0.03, (xx, -0.78, 0.33), (0, 90, 0), ch, 40))
    P.append(bake("BattBox", (0.55, 0.32, 0.3), (3.4, 0.82, 0.37), grimy("BattM", "#222222", rough=0.6, amt=0.8), bevel=0.02))
    P.append(cyl("Exhaust", 0.038, 2.6, (4.0, 0.62, 0.3), (0, 90, 0), MATS["rust"], 16))
    P.append(cyl("Muffler", 0.11, 0.7, (4.4, 0.62, 0.3), (0, 90, 0), MATS["rust"], 32, bevel=0.02))
    P.append(cyl("Tail", 0.038, 0.25, (2.7, 0.62, 0.2), (0, 0, 0), MATS["rust"], 16))
    for s in (-1, 1):
        P += wheel("FW%d" % s, FAX, s * 1.04, s)
        P += wheel("RW%d" % s, RAX, s * 1.035, s, dual=True)
    return P

# ---------------------------------------------------------------- cab inside (seen through the glass)
def cab_inside():
    P = []; d = MATS["dash"]
    P.append(bake("CabFloor", (1.75, 2 * IHW, 0.03), (5.6, 0, 0.77), simple("CabMat", "#1a1918", rough=0.9)))
    P.append(bake("Dash", (0.5, 2 * IHW - 0.02, 0.45), (6.2, 0, 1.42), d, bevel=0.04))
    P.append(bake("DashTop", (0.35, 2 * IHW - 0.04, 0.05), (6.25, 0, 1.66), simple("DashTopM", "#151515", rough=0.85), bevel=0.02))
    P.append(bake("Cluster", (0.05, 0.4, 0.18), (5.96, 0.6, 1.58), simple("ClusterM", "#0a0a0a", rough=0.3)))
    P.append(bake("Doghouse", (0.8, 0.6, 0.45), (5.95, 0, 1.0), simple("DogM", "#2a2724", rough=0.8), bevel=0.06))
    P.append(lathe_w("Steering", [(0.205, -0.014), (0.22, -0.016), (0.235, -0.012), (0.24, 0.0), (0.235, 0.012), (0.22, 0.016), (0.205, 0.014), (0.2, 0.0), (0.205, -0.014)], (5.85, 0.6, 1.75), (0, -60, 0), d, 64))
    P.append(cyl("Column", 0.03, 0.5, (6.0, 0.6, 1.6), (0, -60, 0), d, 16))
    for yy, nm in ((0.6, "Driver"), (-0.62, "Jump")):
        P.append(bake("Seat" + nm, (0.5, 0.5, 0.12), (5.35, yy, 1.28), MATS["fabric"], bevel=0.04))
        P.append(bake("Back" + nm, (0.1, 0.5, 0.62), (5.08, yy, 1.62), MATS["fabric"], bevel=0.04))
        P.append(cyl("Pedestal" + nm, 0.06, 0.45, (5.35, yy, 1.0), (0, 0, 0), MATS["chassis"], 16))
    P.append(bake("Clipboard", (0.25, 0.32, 0.01), (6.3, -0.55, 1.7), simple("ClipM", "#8a6a3a", rough=0.6), bevel=0.003))
    return P

# ---------------------------------------------------------------- roof kit
def roof_kit():
    P = []; roof = ROOF; alu = MATS["alu"]
    px0, px1, pw = 0.25, 1.95, 1.7; zc = roof + 0.16
    pm = M("PadTop"); b = pm.bsdf; img = pm.image(T("pad_C.png"), pm.coords("Generated")); pm.link(img.outputs["Color"], b.inputs["Base Color"])
    b.inputs["Roughness"].default_value = 0.85; pm.link(pm.bump(pm.noise(pm.coords("Object"), scale=500, detail=1), 0.3, 0.002), b.inputs["Normal"])
    pad = bake("Pad", (px1 - px0, pw, 0.05), ((px0 + px1) / 2, 0, zc), None)
    pad.data.materials.append(simple("PadEdge", "#2c2b29", rough=0.7)); pad.data.materials.append(pm.mat)
    for p in pad.data.polygons: p.material_index = 1 if p.normal.z > 0.5 else 0
    P.append(pad)
    for xx in (px0 + 0.1, (px0 + px1) / 2, px1 - 0.1):
        for s in (-1, 1): P.append(bake("PadLeg", (0.05, 0.05, 0.14), (xx, s * (pw / 2 - 0.1), roof + 0.07), alu))
    for s in (-1, 1): P.append(bake("PadRail", (px1 - px0, 0.05, 0.05), ((px0 + px1) / 2, s * (pw / 2 - 0.1), roof + 0.025), alu))
    for (xx, yy) in ((px0, -pw / 2), (px0, pw / 2), (px1, -pw / 2), (px1, pw / 2)):
        P.append(sphere("PadLight", 0.022, (xx, yy, zc + 0.035), simple("PadLED", "#ffd27a", emit="#ffd27a", emit_s=3), 12, (1, 1, 0.6)))
    x0, x1 = 0.25, 5.4; rx1 = px1 + 0.45
    for s in (-1, 1):
        for xx in [x0 + k * (rx1 - x0) / 3 for k in range(4)]:
            P.append(cyl("RailPost", 0.015, 0.35, (xx, s * (HW - 0.09), roof + 0.175), (0, 0, 0), alu, 12))
        P.append(cyl("RailTop", 0.017, rx1 - x0, ((x0 + rx1) / 2, s * (HW - 0.09), roof + 0.35), (0, 90, 0), alu, 12))
    P.append(cyl("RailRear", 0.017, 2 * HW - 0.18, (x0, 0, roof + 0.35), (90, 0, 0), alu, 12))
    P.append(bake("Walk", (x1 - px1 - 0.3, 0.7, 0.012), ((px1 + x1) / 2, 0.25, roof + 0.006), simple("Grip", "#2f2e2b", rough=0.95)))
    # lattice mast with two yagis + whip, on a hinged base plate
    mx, my, h, s_ = x1 - 0.35, -0.45, 2.0, 0.22
    P.append(bake("MastPlate", (0.42, 0.42, 0.02), (mx, my, roof + 0.01), MATS["steel"], bevel=0.005))
    P.append(cyl("MastHinge", 0.025, 0.4, (mx, my - 0.18, roof + 0.05), (0, 90, 0), MATS["steel"], 16))
    for (dx, dy) in ((-1, -1), (1, -1), (0, 1)):
        P.append(cyl("Lat", 0.012, h, (mx + dx * s_ / 2, my + dy * s_ / 2, roof + h / 2), (0, 0, 0), alu, 8))
    for k in range(10):
        zz = roof + k * 0.2
        for (a, b2) in (((-1, -1), (1, -1)), ((1, -1), (0, 1)), ((0, 1), (-1, -1))):
            A = Vector((mx + a[0] * s_ / 2, my + a[1] * s_ / 2, zz)); B2 = Vector((mx + b2[0] * s_ / 2, my + b2[1] * s_ / 2, zz + 0.2))
            cc = cyl("LatX", 0.006, (B2 - A).length, (A + B2) / 2, (0, 0, 0), alu, 6); cc.rotation_euler = (B2 - A).to_track_quat("Z", "Y").to_euler(); P.append(cc)
    for k, zz in enumerate((roof + h - 0.1, roof + h - 0.55)):
        ang = 0.4 if k else -0.3
        P.append(cyl("Boom", 0.012, 1.4, (mx, my, zz), (0, 90, math.degrees(ang)), alu, 8))
        for j in range(7):
            t = -0.6 + j * 0.2; ex = mx + t * math.cos(ang); ey = my + t * math.sin(ang)
            P.append(cyl("El", 0.005, 0.42 - j * 0.03, (ex, ey, zz), (90, 0, math.degrees(ang)), alu, 6))
    P.append(cyl("Whip", 0.01, 1.2, (mx, my, roof + h + 0.6), (0, 0, 0), MATS["black"], 8))
    P.append(cable("MastCable", (mx + 0.1, my, roof + 1.2), (mx + 0.25, my + 0.1, roof + 0.03), 0.05, 0.009, MATS["cable"]))
    # solar panel
    sp = bake("Solar", (1.5, 1.0, 0.035), ((px1 + x1) / 2 - 0.3, 0.45, roof + 0.18), None, bevel=0.004)
    smm = M("SolarM"); sb = smm.bsdf; br = smm.n("ShaderNodeTexBrick", Scale=1.0, **{"Mortar Size": 0.004, "Brick Width": 0.156, "Row Height": 0.156}); br.offset = 0.0
    smm.link(smm.coords("Object"), br.inputs["Vector"]); br.inputs["Color1"].default_value = hexc("#141a2e"); br.inputs["Color2"].default_value = hexc("#18203a"); br.inputs["Mortar"].default_value = hexc("#b8b8b8")
    smm.link(br.outputs["Color"], sb.inputs["Base Color"]); sb.inputs["Roughness"].default_value = 0.06; sb.inputs["Coat Weight"].default_value = 1.0
    sp.data.materials.append(smm.mat); P.append(sp)
    P.append(bake("SolarFrame", (1.53, 1.03, 0.03), ((px1 + x1) / 2 - 0.3, 0.45, roof + 0.168), alu))
    for xx in ((px1 + x1) / 2 - 0.95, (px1 + x1) / 2 + 0.35):
        for yy in (0.02, 0.88): P.append(bake("SolarFoot", (0.05, 0.05, 0.16), (xx, yy, roof + 0.08), alu))
    for xx, yy, hh in ((x1 - 0.2, 0.8, 1.3), (x1 - 0.6, 0.85, 0.9)):
        P.append(cyl("WhipB", 0.02, 0.08, (xx, yy, roof + 0.04), (0, 0, 0), MATS["black"], 12))
        P.append(cyl("Whip", 0.007, hh, (xx, yy, roof + 0.08 + hh / 2), (0, 0, 0), MATS["black"], 8))
    for k in range(3): P.append(sphere("Puck", 0.07, (x1 - 1.1 - k * 0.25, -0.75, roof), simple("PuckM", "#e9e6dc", rough=0.4), 24, (1, 1, 0.35)))
    P.append(bake("RoofVent", (0.42, 0.42, 0.09), (2.7, -0.3, roof + 0.045), MATS["plastic"], bevel=0.02))
    return P

# ---------------------------------------------------------------- inside the cargo room (control room + shop)
def interior(night=False):
    P = []; s_ = 1
    floor = diamond_plate(); ply = plywood(); alu = MATS["alu"]; blk = MATS["black"]
    ceilm = simple("CeilPanel", "#d9d4c8", rough=0.6)
    P.append(bake("Floor", (BULK - 0.04, 2 * IHW, 0.012), ((BULK + 0.04) / 2, 0, FL + 0.006), floor))
    for s in (-1, 1):   # wheel boxes
        P.append(bake("WheelBox", (1.25, IHW - 0.66, 0.26), (RAX, s * (0.66 + (IHW - 0.66) / 2), FL + 0.13), ply, bevel=0.005))
    # walls: plywood lower lining, aluminium upper with ribs, ceiling panels + bows
    for s in (-1, 1):
        y = s * (IHW - 0.006)
        segs = [(0.04, BULK)] if s > 0 else [(0.04, CREW[0] - 0.01), (CREW[1] + 0.01, BULK)]
        for a, b in segs:
            P.append(bake("PlyLining", (b - a, 0.012, 1.2), ((a + b) / 2, y, FL + 0.6), ply))
            P.append(bake("AluUpper", (b - a, 0.004, CEIL - FL - 1.2), ((a + b) / 2, s * (IHW - 0.002), FL + 1.2 + (CEIL - FL - 1.2) / 2), alu))
        for xx in (0.6, 1.2, 1.8, 2.4, 3.0, 3.6, 4.2):
            if s < 0 and CREW[0] - 0.05 < xx < CREW[1] + 0.05: continue
            P.append(bake("Rib", (0.05, 0.03, CEIL - FL - 1.2), (xx, s * (IHW - 0.015), FL + 1.2 + (CEIL - FL - 1.2) / 2), alu))
        for k in range(14):
            xx = 0.15 + k * 0.33
            if s < 0 and CREW[0] - 0.02 < xx < CREW[1] + 0.02: continue
            for zz in (FL + 0.1, FL + 0.6, FL + 1.1): P.append(sphere("Screw", 0.005, (xx, s * (IHW - 0.012), zz), MATS["steel"], 8))
    P.append(bake("Ceiling", (BULK - 0.04, 2 * IHW, 0.01), ((BULK + 0.04) / 2, 0, CEIL - 0.005), ceilm))
    for xx in [0.35 + k * 0.6 for k in range(8)]: P.append(bake("Bow", (0.045, 2 * IHW, 0.04), (xx, 0, CEIL - 0.03), alu))
    # bulkhead with a walk-through into the cab
    bh = bake("Bulkhead", (0.04, 2 * IHW, CEIL - FL), (BULK + 0.02, 0, (CEIL + FL) / 2), ply)
    bdiff(bh, bake("cutBH", (0.2, 0.75, 1.9), (BULK + 0.02, -0.1, FL + 0.95))); P.append(bh)
    P.append(bake("BHFrame", (0.05, 0.8, 0.04), (BULK, -0.1, FL + 1.92), alu))
    # LED fixtures (2 rows) + soft area lights
    k_ = 0.2 if night else 1.0
    led = simple("LEDDiff", "#fff4e2", emit="#fff1dc", emit_s=9 * k_, rough=0.5)
    for s in (-1, 1):
        for xx in (0.9, 2.3, 3.7):
            P.append(bake("LEDHousing", (1.0, 0.09, 0.025), (xx, s * 0.42, CEIL - 0.06), alu, bevel=0.004))
            P.append(bake("LEDLens", (0.96, 0.07, 0.004), (xx, s * 0.42, CEIL - 0.074), led))
            P.append(area((xx, s * 0.42, CEIL - 0.085), (0, 0, 0), (0.95, 0.07), 32 * k_, (1, 0.9, 0.78), "LED"))
    # cable tray along the ceiling (street side) + drops
    P.append(bake("Tray", (4.2, 0.15, 0.04), (2.45, 0.72, CEIL - 0.08), alu))
    for xx in (0.8, 1.8, 2.8, 3.8): P.append(bake("TrayHanger", (0.02, 0.17, 0.06), (xx, 0.72, CEIL - 0.04), alu))
    cols = ["#101010", "#101010", "#1d3d66", "#7a1a14", "#101010", "#c9c2b0"]
    for k, c in enumerate(cols):
        P.append(tube("TrayCable%d" % k, [(0.4, 0.67 + k * 0.02, CEIL - 0.058), (4.5, 0.67 + k * 0.02, CEIL - 0.058)], 0.006, simple("CabC%d" % k, c, rough=0.5), nurbs=False))
    # ---- the black box, bolted down at the back on the street side, door facing forward (+X)
    bxx, bxy = 0.62, IHW - 0.625 - 0.04
    P.append(bake("BoxBase", (1.08, 1.33, 0.012), (bxx, bxy, FL + 0.018), MATS["steel"], bevel=0.003))
    for (dx, dy) in ((-0.5, -0.62), (0.5, -0.62), (-0.5, 0.62), (0.5, 0.62)):
        P.append(bake("Bracket", (0.06, 0.06, 0.08), (bxx + dx, bxy + dy, FL + 0.06), MATS["steel"], bevel=0.004))
        P.append(cyl("Bolt", 0.009, 0.01, (bxx + dx, bxy + dy, FL + 0.03), (0, 0, 0), MATS["steel"], 6))
    OBJS["box_at"] = (bxx, bxy, FL + 0.024)
    # anti-tip bracket to the wall + power/data cables up into the tray
    P.append(bake("TieBar", (0.04, 0.12, 0.03), (bxx - 0.3, IHW - 0.06, FL + 1.75), MATS["steel"]))
    P.append(cable("BoxPower", (bxx - 0.5, bxy - 0.14, FL + 0.27), (bxx - 0.2, 0.7, CEIL - 0.07), 0.06, 0.012, MATS["cable"], side=(-0.08, 0, 0)))
    P.append(cable("BoxData", (bxx - 0.5, bxy + 0.14, FL + 0.27), (bxx + 0.1, 0.74, CEIL - 0.07), 0.05, 0.008, simple("DataC", "#1d3d66", rough=0.5), side=(-0.1, 0, 0)))
    # ---- control desk (street side)
    dx0, dx1, dd = 1.45, 3.95, 0.66; dz = FL + 0.74; dy = IHW - dd / 2
    top = grimy("DeskLaminate", "#2f2d2a", rough=0.45, coat=0.2, dirt="#4a453c", amt=0.3, zlo=dz - 1, zhi=dz + 1, scale=6); P.append(bake("Desk", (dx1 - dx0, dd, 0.035), ((dx0 + dx1) / 2, dy, dz), top, bevel=0.004))
    P.append(bake("DeskEdge", (dx1 - dx0, 0.02, 0.04), ((dx0 + dx1) / 2, IHW - dd - 0.0, dz - 0.002), blk, bevel=0.004))
    P.append(bake("Rack", (0.5, 0.55, 0.62), (dx0 + 0.3, IHW - 0.3, FL + 0.31), simple("RackM", "#1a1a1b", rough=0.5, metal=0.4), bevel=0.006))
    for k, (hh, c) in enumerate(((0.088, "#202022"), (0.088, "#26262a"), (0.176, "#1c1c1e"), (0.088, "#2a2a2e"))):
        zz = FL + 0.08 + sum(x for x, _ in ((0.088, 0), (0.088, 0), (0.176, 0), (0.088, 0))[:k]) + hh / 2 + k * 0.01
        P.append(bake("RackUnit", (0.012, 0.48, hh - 0.006), (dx0 + 0.555 - 0.002, IHW - 0.3, zz), simple("RU%d" % k, c, rough=0.4, metal=0.5), bevel=0.002))
        for j in range(4 + k):
            P.append(bake("RackLED", (0.004, 0.006, 0.006), (dx0 + 0.563, IHW - 0.5 + j * 0.03, zz + 0.02), simple("RL%d" % ((j + k) % 3), ["#4fe06a", "#f0c36b", "#4fe06a"][(j + k) % 3], emit=["#4fe06a", "#f0c36b", "#4fe06a"][(j + k) % 3], emit_s=8)))
    P.append(bake("Drawers", (0.5, 0.55, 0.66), (dx1 - 0.28, IHW - 0.3, FL + 0.33), simple("DrawM", "#3a3836", rough=0.5, metal=0.3), bevel=0.006))
    for k in range(3): P.append(bake("DrawerPull", (0.012, 0.12, 0.015), (dx1 - 0.025, IHW - 0.3, FL + 0.18 + k * 0.2), MATS["chrome"]))
    # monitors on a wall bar: three 24" (slight wrap) + status screen above
    P.append(bake("MonBar", (2.0, 0.04, 0.04), ((dx0 + dx1) / 2, IHW - 0.03, dz + 0.42), MATS["steel"]))
    for img, xx, yaw in (("scr_map.png", 2.08, 12), ("scr_cam.png", 2.7, 0), ("scr_tele.png", 3.32, -12)):
        sm = img_mat("Scr_" + img, T(img), emit=2.0 if not night else 1.4)
        yy = IHW - 0.2
        q = quad("Screen", (xx, yy, dz + 0.4), (0.53, 0.3), "-Y", sm); q.rotation_euler[2] = 0
        bz = bake("Bezel", (0.56, 0.025, 0.33), (xx, yy + 0.014, dz + 0.4), blk, bevel=0.006)
        for o in (q, bz):
            o.data.transform(Matrix.Translation(Vector((-xx, -yy, 0)))); o.location = (xx, yy, 0); o.rotation_euler[2] = math.radians(yaw)
        P += [q, bz, bake("Arm", (0.04, 0.16, 0.04), (xx, IHW - 0.1, dz + 0.42), MATS["steel"])]
    P.append(quad("StatusScr", (1.75, IHW - 0.0155, dz + 0.98), (0.46, 0.26), "-Y", img_mat("ScrBox", T("scr_box.png"), emit=1.8)))
    P.append(bake("StatusBezel", (0.49, 0.02, 0.29), (1.75, IHW - 0.004, dz + 0.98), blk))
    # sticky notes on the bezels, checklist on the desk
    for k, (xx, zz) in enumerate(((2.93, dz + 0.52), (2.47, dz + 0.27))):
        P.append(quad("Sticky%d" % k, (xx, IHW - 0.2 - 0.003, zz), (0.07, 0.07), "-Y", img_mat("StickyM%d" % k, T("sticky_%d.png" % k), rough=0.8)))
    P.append(quad("Checklist", (3.6, IHW - 0.45, dz + 0.019), (0.21, 0.28), "+Z", img_mat("CheckM", T("note_checklist.png"), rough=0.85)))
    # on the desk: keyboards, mice, RC transmitter, headset, mug, can, notebook
    for xx in (2.1, 3.0): P.append(bake("Kbd", (0.44, 0.14, 0.022), (xx, IHW - 0.45, dz + 0.029), simple("KbdM", "#1c1c1d", rough=0.5), bevel=0.006))
    P.append(bake("Mouse", (0.11, 0.065, 0.035), (3.38, IHW - 0.42, dz + 0.035), blk, bevel=0.015))
    tx = (2.6, IHW - 0.5, dz + 0.05)
    P.append(bake("RCBody", (0.2, 0.13, 0.05), tx, simple("RCM", "#2a2a2c", rough=0.4), bevel=0.02))
    for k in (-1, 1):
        P.append(cyl("RCStick", 0.006, 0.04, (tx[0] + k * 0.055, tx[1], tx[2] + 0.04), (0, 0, 0), blk, 8))
        P.append(cyl("RCAnt", 0.007, 0.12, (tx[0] + k * 0.08, tx[1] + 0.05, tx[2] + 0.07), (-20, 0, 0), blk, 8))
    P.append(lathe_w("Headset", [(0.085, -0.012), (0.095, -0.012), (0.095, 0.012), (0.085, 0.012)], (1.95, IHW - 0.05, dz + 0.25), (90, 0, 90), blk, 32))
    P.append(cyl("Mug", 0.042, 0.1, (3.75, IHW - 0.2, dz + 0.068), (0, 0, 0), simple("MugM", AMBER, rough=0.25, coat=0.8), 32))
    P.append(cyl("Coffee", 0.038, 0.002, (3.75, IHW - 0.2, dz + 0.11), (0, 0, 0), simple("CoffeeM", "#2a170c", rough=0.1), 32))
    P.append(cyl("Can", 0.033, 0.12, (1.72, IHW - 0.5, dz + 0.078), (0, 0, 0), simple("CanM", "#c0c4c8", rough=0.25, metal=1.0), 32))
    P.append(bake("Notebook", (0.15, 0.21, 0.015), (3.62, IHW - 0.18, dz + 0.026), simple("NoteM", TEAL, rough=0.6), bevel=0.003))
    # chair at the desk with a hoodie over the back
    cx, cy = 2.75, IHW - 0.95
    P.append(cyl("ChairStar", 0.29, 0.03, (cx, cy, FL + 0.07), (0, 0, 0), blk, 5))
    for k in range(5):
        a = k * 2 * math.pi / 5; P.append(sphere("Caster", 0.028, (cx + 0.27 * math.cos(a), cy + 0.27 * math.sin(a), FL + 0.03), blk, 12))
    P.append(cyl("Gas", 0.025, 0.36, (cx, cy, FL + 0.26), (0, 0, 0), MATS["chrome"], 12))
    P.append(bake("Seat", (0.48, 0.46, 0.08), (cx, cy, FL + 0.48), MATS["fabric"], bevel=0.03))
    P.append(bake("ChairBack", (0.44, 0.07, 0.5), (cx, cy - 0.24, FL + 0.82), MATS["fabric"], bevel=0.03))
    # cables: monitors + keyboards down to the rack, a zip-tied bundle from the ceiling tray down the corner
    for k, xx in enumerate((2.08, 2.7, 3.32)):
        P.append(cable("MonCable%d" % k, (xx, IHW - 0.18, dz + 0.26), (dx0 + 0.45, IHW - 0.12, dz - 0.02), 0.12, 0.004, MATS["cable"], side=(0, 0.03, 0)))
    for xx in (2.1, 3.0):
        P.append(cable("KbdCord", (xx, IHW - 0.38, dz + 0.03), (xx + 0.1, IHW - 0.06, dz + 0.02), 0.0, 0.0025, MATS["cable"], side=(0.05, 0, 0.01)))
    P.append(bake("Grommet", (0.08, 0.06, 0.005), (2.55, IHW - 0.06, dz + 0.019), MATS["black"]))
    for k in range(4):
        P.append(tube("Bundle%d" % k, [(1.3 + k * 0.012, IHW - 0.03, CEIL - 0.06), (1.3 + k * 0.012, IHW - 0.03, dz + 0.5), (1.32 + k * 0.012, IHW - 0.1, dz + 0.1), (1.4 + k * 0.01, IHW - 0.2, FL + 0.62)], 0.005, MATS["cable"]))
    for zz in (dz + 0.6, dz + 0.95, dz + 1.3): P.append(cyl("ZipTie", 0.016, 0.006, (1.318, IHW - 0.03, zz), (0, 0, 0), simple("Zip", "#e8e6dc", rough=0.5), 12))
    P.append(bake("Laptop", (0.33, 0.23, 0.014), (1.72, IHW - 0.28, dz + 0.025), simple("LapM", "#3a3a3c", rough=0.35, metal=0.6), bevel=0.005))
    lid = bake("LaptopLid", (0.33, 0.012, 0.22), (1.72, IHW - 0.17, dz + 0.13), simple("LapM2", "#3a3a3c", rough=0.35, metal=0.6), bevel=0.005); P.append(lid)
    P.append(quad("LapScr", (1.72, IHW - 0.177, dz + 0.13), (0.3, 0.19), "-Y", img_mat("LapScrM", T("scr_tele.png"), emit=1.2)))
    P.append(bake("DeskStrip", (0.36, 0.06, 0.04), (3.55, IHW - 0.06, dz + 0.04), simple("PS2", "#d8d4cc", rough=0.5), bevel=0.008))
    for k in range(3): P.append(bake("Plug", (0.03, 0.04, 0.05), (3.42 + k * 0.08, IHW - 0.06, dz + 0.075), MATS["black"], bevel=0.006))
    # ---- workbench (curb side, between the wheel box and the crew door)
    bx0, bx1, bd = 1.2, 3.45, 0.62; bz = FL + 0.9; by = -IHW + bd / 2
    P.append(bake("Bench", (bx1 - bx0, bd, 0.045), ((bx0 + bx1) / 2, by, bz), plywood("Butcher", "#9b7448"), bevel=0.005))
    for xx in (bx0 + 0.05, bx1 - 0.05): P.append(bake("BenchLeg", (0.05, bd - 0.05, 0.88), (xx, by, FL + 0.44), alu))
    P.append(bake("UnderCab", (0.55, 0.5, 0.6), (bx1 - 0.35, by + 0.02, FL + 0.3), simple("UCab", "#8a1d1a", rough=0.35, metal=0.4, coat=0.4), bevel=0.01))
    for k in range(4): P.append(bake("UCPull", (0.4, 0.012, 0.01), (bx1 - 0.35, by + 0.27, FL + 0.12 + k * 0.14), MATS["chrome"]))
    peg = M("Peg"); pb = peg.bsdf; poc = peg.coords("Object"); psep = peg.n("ShaderNodeSeparateXYZ"); peg.link(peg.scale_vec(poc, (40, 40, 40)), psep.inputs[0])
    hx = peg.math("SUBTRACT", peg.math("FRACT", psep.outputs["X"]), 0.5); hz = peg.math("SUBTRACT", peg.math("FRACT", psep.outputs["Z"]), 0.5)
    hole = peg.mrange(peg.math("SQRT", peg.math("ADD", peg.math("MULTIPLY", hx, hx), peg.math("MULTIPLY", hz, hz))), 0.2, 0.17)
    peg.link(peg.mix(hole, hexc("#b9a27c"), hexc("#14110d")), pb.inputs["Base Color"]); pb.inputs["Roughness"].default_value = 0.8
    P.append(bake("Pegboard", (bx1 - bx0 - 0.1, 0.012, 0.75), ((bx0 + bx1) / 2, -IHW + 0.02, bz + 0.45), peg.mat))
    steel = simple("Tool", "#9a9a98", rough=0.3, metal=1)
    for k in range(7): P.append(bake("Wrench", (0.022, 0.008, 0.15 + k * 0.018), (1.4 + k * 0.06, -IHW + 0.03, bz + 0.5), steel, bevel=0.004))
    hcols = ["#c23b22", "#e0a020", "#205c54", "#c23b22", "#2a2a2a", "#e0a020"]
    for k in range(6): P.append(cyl("Driver", 0.011, 0.17, (1.95 + k * 0.055, -IHW + 0.04, bz + 0.45), (0, 0, 0), simple("Hd%d" % k, hcols[k], rough=0.4), 12))
    P.append(bake("Pliers", (0.05, 0.01, 0.19), (2.38, -IHW + 0.03, bz + 0.46), steel)); P.append(bake("Saw", (0.34, 0.01, 0.11), (2.75, -IHW + 0.03, bz + 0.62), steel))
    P.append(lathe_w("TapeRoll", [(0.03, -0.012), (0.05, -0.012), (0.05, 0.012), (0.03, 0.012)], (3.1, -IHW + 0.06, bz + 0.55), (90, 0, 0), simple("TapeY", "#e0b020", rough=0.4), 32))
    # shelf over the bench with labelled bins
    P.append(bake("BinShelf", (bx1 - bx0 - 0.1, 0.24, 0.02), ((bx0 + bx1) / 2, -IHW + 0.12, bz + 0.88), alu))
    lbl = img_mat("BinLbl", T("bin_labels.png"), rough=0.6)
    for k in range(12):
        xx = bx0 + 0.15 + k * 0.17; c = ["#c08a2c", "#205c54", "#b85e4d", "#3c5c8c"][k % 4]
        P.append(bake("Bin", (0.15, 0.2, 0.1), (xx, -IHW + 0.12, bz + 0.94), simple("BinC%d" % (k % 4), c, rough=0.5), bevel=0.008))
        q = quad("BinLabel", (xx, -IHW + 0.221, bz + 0.94), (0.11, 0.03), "+Y", lbl)
        uvl = q.data.uv_layers[0]
        for i, l in enumerate(q.data.loops):
            u, v = uvl.data[i].uv; uvl.data[i].uv = ((k % 8) / 8 + u / 8, v)
        P.append(q)
    # on the bench: drone half built, cutting mat, vise, soldering station, spools, props, multimeter, lamp
    P.append(bake("CutMat", (0.6, 0.42, 0.003), (1.85, by + 0.04, bz + 0.024), simple("CutMatM", "#2f5e4a", rough=0.8)))
    P.append(BX.build_drone2((1.8, by + 0.06, bz + 0.026), 1.0, 70, "BenchQuad"))
    P.append(bake("Vise", (0.18, 0.14, 0.12), (1.35, by + 0.15, bz + 0.08), simple("ViseM", "#2c4c6c", rough=0.4, metal=0.5), bevel=0.01))
    P.append(bake("Solder", (0.16, 0.12, 0.08), (2.45, by - 0.08, bz + 0.062), blk, bevel=0.01))
    P.append(cyl("Iron", 0.008, 0.2, (2.45, by + 0.02, bz + 0.14), (40, 0, 0), MATS["chrome"], 8))
    for k in range(3): P.append(cyl("Spool%d" % k, 0.05, 0.035, (2.7 + k * 0.05, by - 0.12, bz + 0.072), (0, 90, 0), simple("SpoolM%d" % k, ["#c08a2c", "#7a1a14", "#101010"][k], rough=0.4), 32))
    P.append(bake("Meter", (0.09, 0.17, 0.04), (2.95, by + 0.12, bz + 0.042), simple("MeterM", "#e0a020", rough=0.5), bevel=0.01))
    for k in range(4):
        pr = BX.blade_mesh("LooseProp%d" % k, 0.1, 0.012, 0.11, simple("PropL", "#141416", rough=0.35))
        pr.location = (2.2 + k * 0.08, by + 0.15, bz + 0.026); pr.rotation_euler[2] = k * 0.7; P.append(pr)
    lampx = 1.55; P += [bake("LampBase", (0.12, 0.12, 0.02), (lampx, -IHW + 0.12, bz + 0.032), blk),
                       cyl("LampArm", 0.008, 0.5, (lampx, -IHW + 0.16, bz + 0.27), (-12, 0, 0), blk, 8),
                       bake("LampHead", (0.15, 0.1, 0.05), (lampx, -IHW + 0.26, bz + 0.52), blk, bevel=0.015),
                       area((lampx, -IHW + 0.27, bz + 0.49), (0, 0, 0), (0.12, 0.07), 10 * (1 if not night else 0.4), (1, 0.85, 0.65), "TaskLamp")]
    P.append(cable("BenchCord", (bx0 + 0.2, -IHW + 0.05, bz + 0.03), (bx0 + 0.2, -IHW + 0.04, FL + 0.35), 0.0, 0.005, MATS["cable"], side=(0.0, 0.08, 0)))
    P.append(bake("PowerStrip", (0.4, 0.05, 0.04), (2.2, -IHW + 0.03, bz + 0.09), simple("PS", "#d8d4cc", rough=0.5), bevel=0.008))
    P.append(quad("Paper1", (2.95, by - 0.08, bz + 0.0235), (0.21, 0.297), "+Z", img_mat("PaperM", T("note_checklist.png"), rough=0.85)))
    pp = quad("Paper2", (3.15, by + 0.02, bz + 0.024), (0.21, 0.297), "+Z", simple("PaperW", "#ece8dc", rough=0.85)); pp.rotation_euler[2] = 0.4; P.append(pp)
    P.append(bake("PartsBox", (0.24, 0.17, 0.09), (1.3, by - 0.12, bz + 0.067), simple("CardB", "#a07d55", rough=0.9), bevel=0.003))
    P.append(bake("ZipBag", (0.12, 0.18, 0.012), (2.6, by + 0.17, bz + 0.028), simple("Bag", "#d8dcd8", rough=0.2, trans=0.5), bevel=0.004))
    # whiteboard on the bulkhead (curb side of the walk-through)
    P.append(bake("WBFrame", (0.012, 0.6, 0.45), (BULK - 0.006, -0.8, FL + 1.45), MATS["alu"]))
    P.append(quad("WB", (BULK - 0.013, -0.8, FL + 1.45), (0.57, 0.42), "-X", img_mat("WBM", T("whiteboard_C2.png"), rough=0.2)))
    # anti-fatigue mat in the aisle
    P.append(bake("Mat", (1.6, 0.5, 0.012), (2.3, -0.25, FL + 0.018), simple("MatM", "#141414", rough=0.9), bevel=0.004))
    # ---- shelving (street side, next to the bulkhead): cases, battery chargers, a cargo bar
    sx0, sx1, sdp = 4.02, 4.68, 0.42; sy = IHW - sdp / 2
    for xx in (sx0, sx1):
        for yy in (IHW - 0.02, IHW - sdp + 0.02): P.append(bake("ShelfPost", (0.03, 0.03, 1.95), (xx, yy, FL + 0.975), alu))
    for k, zz in enumerate((0.15, 0.62, 1.1, 1.55, 1.92)):
        P.append(bake("Shelf", (sx1 - sx0 + 0.02, sdp, 0.02), ((sx0 + sx1) / 2, sy, FL + zz), alu))
    P.append(bake("Case1", (0.55, 0.36, 0.22), ((sx0 + sx1) / 2, sy, FL + 0.27), simple("CaseBlk", "#1b1b1c", rough=0.55), bevel=0.02))
    P.append(bake("Case2", (0.5, 0.34, 0.18), ((sx0 + sx1) / 2 - 0.02, sy, FL + 0.73), simple("CaseOr", "#c8641c", rough=0.5), bevel=0.02))
    for k in range(6):
        P.append(bake("Pack", (0.07, 0.14, 0.05), (sx0 + 0.08 + k * 0.095, sy + 0.04, FL + 1.14), simple("PackM", "#1c1c1e", rough=0.5), bevel=0.006))
        P.append(bake("PackLED", (0.01, 0.004, 0.008), (sx0 + 0.08 + k * 0.095, sy - 0.032, FL + 1.15), simple("PLed", "#4fe06a" if k < 4 else "#e0453a", emit="#4fe06a" if k < 4 else "#e0453a", emit_s=8)))
    P.append(bake("Charger", (0.3, 0.2, 0.08), ((sx0 + sx1) / 2, sy, FL + 1.6), simple("ChgM", "#2a2a2c", rough=0.4), bevel=0.01))
    P.append(bake("Box3", (0.4, 0.32, 0.25), ((sx0 + sx1) / 2, sy, FL + 1.68 + 0.37), simple("Card", "#a07d55", rough=0.9), bevel=0.004))
    P.append(cyl("CargoBar", 0.015, sx1 - sx0, ((sx0 + sx1) / 2, IHW - sdp - 0.01, FL + 0.95), (0, 90, 0), simple("Strap", "#c8641c", rough=0.6), 12))
    P.append(cyl("Jug", 0.1, 0.32, (sx0 + 0.2, sy, FL + 0.17), (0, 0, 0), simple("JugM", "#7fa6b8", rough=0.2, trans=0.6), 24))
    # ---- by the crew door: extinguisher, first aid, hooks with hi-vis vest + jacket, backpack on the floor
    P.append(cyl("Extinguisher", 0.065, 0.42, (4.6, -IHW + 0.09, FL + 0.32), (0, 0, 0), simple("ExtM", "#a80f0f", rough=0.3, coat=1), 24))
    P.append(bake("FirstAid", (0.25, 0.08, 0.18), (4.58, -IHW + 0.05, FL + 1.3), simple("FA", "#f2f2ee", rough=0.4), bevel=0.01))
    P.append(bake("FACross", (0.06, 0.005, 0.06), (4.58, -IHW + 0.092, FL + 1.3), simple("FAC", "#c01818", rough=0.4)))
    hh = sphere("HardHat", 0.14, (4.35, IHW - sdp / 2, FL + 1.94 + 0.0), simple("HatM", "#e8e2d0", rough=0.35, coat=0.5), 32, (1.1, 0.95, 0.75))
    P.append(hh); P.append(cyl("HatBrim", 0.17, 0.01, (4.35, IHW - sdp / 2, FL + 1.935), (0, 0, 0), simple("HatM2", "#e8e2d0", rough=0.35), 32))
    P.append(bake("Hook", (0.02, 0.06, 0.02), (4.6, -IHW + 0.03, FL + 1.62), MATS["steel"]))
    P.append(lathe_w("CordCoil", [(0.13, -0.008), (0.15, -0.008), (0.15, 0.008), (0.13, 0.008), (0.13, -0.008)], (4.6, -IHW + 0.07, FL + 1.48), (90, 0, 0), simple("Cord", "#d0701a", rough=0.5), 48))
    bp = bake("Backpack", (0.3, 0.2, 0.42), (4.3, 0.15, FL + 0.21), simple("BPM", "#3c4a3a", rough=0.85), bevel=0.06)
    bp.modifiers.new("Sub", "SUBSURF").levels = 2; P.append(bp)
    # cable cover across the aisle floor (box cable to the bench side)
    P.append(bake("CableCover", (0.1, 1.0, 0.012), (1.25, -0.4, FL + 0.018), simple("CCov", "#d8b020", rough=0.6), bevel=0.004))
    return P

# ---------------------------------------------------------------- the lot
def environment(night=False):
    lines = [(-6 + k * 3.2, -6 + k * 3.2 + 0.1, -9.0, -3.4) for k in range(7)] + [(-6, 16, -9.05, -8.95)]
    bake("Ground", (90, 90, 0.02), (0, 0, -0.01), asphalt2(lines))
    bake("Sidewalk", (90, 1.8, 0.15), (3, 6.4, 0.075), concrete2())
    bake("Curb", (90, 0.15, 0.16), (3, 5.45, 0.08), concrete2("Curb", 3.0))
    bake("Wall", (90, 0.4, 7.5), (3, 7.5, 3.75), brick2())
    bake("Foundation", (90, 0.06, 0.45), (3, 7.29, 0.225 + 0.15), concrete2("Found", 6.0))
    door = bake("GarageDoor", (4.2, 0.08, 4.0), (4.5, 7.29, 2.15), None)
    gm = M("GarageM"); gb = gm.bsdf; wv = gm.n("ShaderNodeTexWave", Scale=5.0); wv.wave_type = "BANDS"; wv.bands_direction = "Z"
    gm.link(gm.coords("Object"), wv.inputs["Vector"]); gm.link(gm.bump(wv.outputs["Factor"], 0.4, 0.02), gb.inputs["Normal"])
    gm.link(gm.mix(gm.mrange(gm.noise(gm.coords("Object"), scale=3, detail=6), 0.5, 0.8, 0, 0.5), hexc("#8b8e8c"), hexc("#5b4a3a")), gb.inputs["Base Color"])
    gb.inputs["Metallic"].default_value = 0.6; gb.inputs["Roughness"].default_value = 0.45; door.data.materials.append(gm.mat)
    bake("DoorFrame", (4.5, 0.12, 0.25), (4.5, 7.28, 4.25), simple("SteelF", "#2b2b2a", rough=0.6))
    for xx in (2.3, 6.7): bake("DoorJamb", (0.12, 0.14, 4.1), (xx, 7.27, 2.2), simple("Jamb", "#c9a227", rough=0.5))
    bake("ManDoor", (1.0, 0.08, 2.1), (9.0, 7.29, 1.2), simple("Door", TEAL, rough=0.5))
    bake("ManDoorKnob", (0.04, 0.06, 0.04), (8.6, 7.23, 1.2), MATS["steel"])
    for xx in (-3.0, 12.5):
        bake("WinFrame", (2.3, 0.06, 1.5), (xx, 7.29, 2.7), simple("WinFr", "#b9b3a6", rough=0.6))
        for (dx, dz2) in ((-0.55, -0.35), (0.55, -0.35), (-0.55, 0.35), (0.55, 0.35)):
            bake("Pane", (1.0, 0.06, 0.62), (xx + dx, 7.27, 2.7 + dz2), simple("WinDark", "#1a2024", rough=0.04, metal=0.4))
        bake("Sill", (2.4, 0.2, 0.08), (xx, 7.24, 1.96), simple("Sill", "#a39b8c", rough=0.8))
    cyl("Downspout", 0.06, 7.0, (7.2, 7.22, 3.5), (0, 0, 0), simple("Spout", "#6b6f6e", rough=0.4, metal=0.6), 16)
    bake("Meter", (0.35, 0.15, 0.5), (10.6, 7.22, 1.6), simple("MeterBox", "#7d807c", rough=0.4, metal=0.6), bevel=0.01)
    cyl("Conduit", 0.02, 3.0, (10.75, 7.25, 3.35), (0, 0, 0), simple("Cond", "#8e908c", rough=0.4, metal=0.7), 12)
    bake("WallLamp", (0.32, 0.25, 0.2), (6.8, 7.18, 5.0), MATS["black"], bevel=0.02)
    if night: area((6.8, 7.0, 4.85), (0, 0, 0), (0.25, 0.15), 120, (1, 0.8, 0.55), "Sodium")
    for k, xx in enumerate((-4.5, 11.8)): bake("WheelStop", (1.8, 0.15, 0.12), (xx, -8.5, 0.06), concrete2("Stop%d" % k, 9.0), bevel=0.02)
    for (xx, yy) in ((8.7, -2.6), (9.4, -2.0)):
        lathe("Cone", [(0.0, 0.7), (0.025, 0.7), (0.035, 0.66), (0.16, 0.05), (0.2, 0.05), (0.2, 0.0), (0.0, 0.0)], (xx, yy, 0.0), (0, 0, 0), grimy("ConeM", "#e5541b", rough=0.5, dirt="#4a3a2a", amt=0.5, zhi=0.4), 48)
        bake("ConeBase", (0.4, 0.4, 0.03), (xx, yy, 0.015), simple("ConeB", "#141414", rough=0.8))
    bake("Wall2", (0.4, 40, 6.0), (24.0, -12.5, 3.0), concrete2("Block", 0.4))
    bake("Wall2Cap", (0.5, 40, 0.2), (24.0, -12.5, 6.05), simple("Cap2", "#5d5a55", rough=0.7))
    for k in range(5): bake("Wall2Win", (0.06, 2.2, 1.2), (23.79, -26 + k * 6.5, 2.8), simple("WinDark2", "#1a2024", rough=0.04, metal=0.4))
    bake("Wall3", (60, 0.4, 5.0), (-6.0, -34.0, 2.5), brick2())

# ---------------------------------------------------------------- views
def build(view):
    reset(); s = bpy.context.scene; mats()
    night = view == "boxtruck"
    body_shell(); exterior_trim(); rear_doors(105.0 if view == "rear" else 0.0)
    underbody(); cab_inside(); roof_kit(); interior(night); environment(night)
    bxx, bxy, bz = OBJS["box_at"]
    state = "glow" if view == "boxtruck" else "closed"
    BX.build_box_c2(state, (bxx, bxy, bz), rotz=90, glow=2.1 if view == "boxtruck" else None)
    if night:
        world_hdri(0.02, math.radians(200))
    else:
        world_hdri(1.0, math.radians(200)); sun((58, 0, 35), 4.2, (1.0, 0.85, 0.68), 1.0)
    s.cycles.light_sampling_threshold = 0.01
    return s

CAMS = {
    "front": dict(loc=(11.2, -7.9, 1.55), tgt=(3.5, 0, 1.55), lens=36, dof=11.0, f=8),
    "side": dict(loc=(3.45, -15.5, 1.5), tgt=(3.45, 0, 1.55), lens=50, dof=15.5, f=8),
    "rear": dict(loc=(-6.0, -3.6, 1.7), tgt=(1.4, 0.15, 1.55), lens=30, dof=6.5, f=5.6),
    "inside": dict(loc=(4.55, -0.42, FL + 1.58), tgt=(0.5, 0.25, FL + 0.95), lens=17, dof=3.4, f=4),
    "desk": dict(loc=(1.3, -0.35, FL + 1.55), tgt=(3.1, 0.85, FL + 1.05), lens=20, dof=2.0, f=4),
    "boxtruck": dict(loc=(3.15, -0.7, FL + 1.45), tgt=(0.62, 0.42, FL + 0.95), lens=26, dof=2.75, f=3.5),
}

def main(views):
    for v in views:
        if not gpu_time_ok(): print("GPU window closed - stop"); return
        build(v); c = CAMS[v]
        camera(c["loc"], c["tgt"], lens=c["lens"], dof=c["dof"], fstop=c["f"])
        render("truckC2_%s" % v, samples=int(os.environ.get("SAMPLES", "320")),
               res=tuple(int(x) for x in os.environ.get("RES", "1600x900").split("x")))

if __name__ == "__main__":
    argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
    views = [a for a in argv if a in CAMS] or list(CAMS)
    main(views)
