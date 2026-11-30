# The truck HQ - 3 options. An old Heartbeat News truck turned into the pair's drone headquarters.
#   blender -b --python truck.py -- A [front rear inside]  -> sets/renders/truck_<O>_<view>.png
# Built procedurally (our own design): step van (A, C) or cutaway box truck (B), worn paint, Heartbeat News livery
# (decals.py) + their additions: roof landing pad, mast/antennas, side hatch. Interior: control room + workbench + box.
import sys, os, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *
import box as BX

T = os.path.join(TEX, "%s")
CFG = {
    "A": dict(kind="stepvan", paint="#ddd3bc", top=None, livery=("livery_A.png", 0.0, 7.1, 0.45, 3.0), wheel=CREAM, bumper="#1b1a19",
              pad="pad_A.png", mast="stowed", hatch="flap", box="A", inside="cream",
              name="Cream walk-in", sun=(62, 0, 35)),
    "B": dict(kind="boxtruck", paint="#f1eee6", cab=NAVY, livery=("livery_B.png", -0.05, 6.0, 0.85, 3.40), wheel="#c9c7c2", bumper="#b9b7b2",
              pad="pad_B.png", mast="up", hatch="awning", box="B", inside="alu",
              name="Navy news box truck", sun=(62, 0, 35)),
    "C": dict(kind="stepvan", paint=WARMDARK2, top=CREAM, livery=("livery_C.png", 0.0, 7.1, 0.45, 3.0), wheel="#2a2622", bumper="#1b1a19",
              pad="pad_C.png", mast="lattice", hatch="drawer", box="C", inside="dark",
              name="Warm-dark field unit", sun=(62, 0, 35)),
}

def bake(name, size, center, mat=None, bevel=0.0, segs=3, angle=40):
    """box with verts in world coords (object at origin) so object-space livery/wear lines up across parts"""
    bm = bmesh.new(); bmesh.ops.create_cube(bm, size=1.0)
    for v in bm.verts: v.co = Vector((v.co.x * size[0] + center[0], v.co.y * size[1] + center[1], v.co.z * size[2] + center[2]))
    o = mesh_from_bm(bm, name, mat)
    if bevel: add_bevel(o, bevel, segs, angle)
    return o

# ---------------------------------------------------------------- shared parts
MATS = {}
def mats(c):
    MATS["paint"] = grungy("Paint", c["paint"], livery=(T % c["livery"][0],) + c["livery"][1:], dirt_amt=0.5, rust=0.3)
    MATS["paint_plain"] = grungy("PaintPlain", c["paint"], dirt_amt=0.35, rust=0.15)
    if c.get("cab"): MATS["cab"] = grungy("CabPaint", c["cab"], dirt_amt=0.3, rust=0.08, chips=0.25, scratch=0.2)
    if c.get("top"): MATS["top"] = grungy("TopPaint", c["top"], dirt_amt=0.6, rust=0.1, streaks=0.7)
    MATS["black"] = simple("BlackTrim", "#121212", rough=0.6)
    MATS["rubber"] = rubber()
    MATS["liner"] = simple("Liner", "#0c0c0c", rough=0.95)
    MATS["chrome"] = simple("Chrome", "#d8d8d8", rough=0.12, metal=1.0)
    MATS["alu"] = brushed("Alu")
    MATS["glass"] = glass("Glass", "#3d474c", 0.03)
    MATS["darkglass"] = simple("DarkGlass", "#05070a", rough=0.05, coat=1.0)
    MATS["lens_w"] = simple("LensW", "#e8e8e0", rough=0.1, trans=0.6, coat=1)
    MATS["lens_a"] = simple("LensA", "#e07a10", rough=0.15, trans=0.5, coat=1, emit="#ff8a10", emit_s=0.0)
    MATS["lens_r"] = simple("LensR", "#8a0c0c", rough=0.15, trans=0.5, coat=1)
    MATS["wheelpaint"] = grungy("WheelPaint", c["wheel"], dirt_amt=0.7, rust=0.35, chips=0.4, ground_z=-0.2, coat=0.2)
    MATS["bumper"] = grungy("Bumper", c["bumper"], dirt_amt=0.5, rust=0.4, chips=0.7, coat=0.3) if c["bumper"] != "#b9b7b2" else MATS["chrome"]
    MATS["chassis"] = simple("Chassis", "#16130f", rough=0.8)
    MATS["whitefg"] = simple("Fiberglass", "#e9e6dc", rough=0.4)

def tire(name, loc, side, r=0.45, w=0.255):
    prof = [(0.27, -w / 2 + 0.01), (0.37, -w / 2), (0.425, -w / 2 + 0.015), (r, -w / 2 + 0.04), (r, w / 2 - 0.04), (0.425, w / 2 - 0.015), (0.37, w / 2), (0.27, w / 2 - 0.01)]
    t = lathe(name, prof, loc, (90 * side, 0, 0), None, 96)
    m = M("Tire_" + name); b = m.bsdf; oc = m.coords("Object"); sep = m.n("ShaderNodeSeparateXYZ"); m.link(oc, sep.inputs[0])
    # 4 circumferential rib grooves (highway rib tread) + sidewall dust
    gz = m.math("ABSOLUTE", m.math("SINE", m.math("MULTIPLY", sep.outputs["Z"], 70.0)))
    vl = m.n("ShaderNodeVectorMath"); vl.operation = "LENGTH"; m.link(oc, vl.inputs[0])
    rad = vl.outputs["Value"]; tread = m.math("GREATER_THAN", rad, r - 0.012)
    groove = m.math("MULTIPLY", m.mrange(gz, 0.15, 0.0), tread)
    m.link(m.bump(m.math("SUBTRACT", 1.0, groove), 0.6, 0.01), b.inputs["Normal"])
    dust = m.math("MULTIPLY", m.mrange(rad, r - 0.03, 0.3, 0.0, 1.0), m.mrange(m.noise(oc, scale=12, detail=6), 0.35, 0.7, 0.2, 0.7))
    m.link(m.mix(dust, hexc("#121110"), hexc("#6a6050")), b.inputs["Base Color"])
    b.inputs["Roughness"].default_value = 0.82
    t.data.materials.append(m.mat); return t

def wheel(name, loc, side, dual=False):
    """side=+1 for +Y side (outer face +Y), -1 for -Y side"""
    parts = []; x, y, z = loc
    ys = [y] + ([y - side * 0.27] if dual else [])
    for k, yy in enumerate(ys):
        parts.append(tire("%s_t%d" % (name, k), (x, yy, z), -side))
    # rim disc (outer face): lathe in local Z = outward
    prof = [(0.0, 0.035 if dual else 0.06), (0.075, 0.035 if dual else 0.06), (0.09, 0.03 if dual else 0.05), (0.17, 0.0 if dual else 0.02), (0.235, -0.01), (0.272, 0.02), (0.285, 0.075 if not dual else 0.06),
            (0.29, 0.07 if not dual else 0.055), (0.29, -0.10)]
    rim = lathe(name + "_rim", prof, (x, y, z), (-90 * side, 0, 0), MATS["wheelpaint"], 64)
    parts.append(rim)
    hub = cyl(name + "_hub", 0.07, 0.07, (x, y + side * (0.06 if not dual else 0.05), z), (90, 0, 0), MATS["chassis"], 32)
    parts.append(hub)
    # lug nuts + hand holes
    for k in range(10 if dual else 8):
        a = 2 * math.pi * k / (10 if dual else 8)
        parts.append(cyl(name + "_nut", 0.013, 0.03, (x + 0.14 * math.cos(a), y + side * (0.03 if dual else 0.045), z + 0.14 * math.sin(a)), (90, 0, 0), MATS["chrome"], 6))
    for k in range(5):
        a = 2 * math.pi * (k + 0.5) / 5
        parts.append(cyl(name + "_hole", 0.035, 0.004, (x + 0.205 * math.cos(a), y + side * 0.002, z + 0.205 * math.sin(a)), (90, 0, 0), MATS["liner"], 24))
    return parts

def light_block(name, center, size, lens, bezel=True):
    p = [bake(name, size, center, lens, bevel=min(size) * 0.25)]
    if bezel: p.append(bake(name + "_bz", (size[0] * 0.8, size[1] + 0.02, size[2] + 0.02), (center[0] - 0.01, center[1], center[2]), MATS["black"], bevel=0.005))
    return p

def mirror(side, x, zb, yout):
    s = side; p = []
    p.append(cyl("MirArmU", 0.012, abs(yout) - 1.12, (x, s * (1.12 + (abs(yout) - 1.12) / 2), zb + 0.55), (90, 0, 0), MATS["chrome"], 12))
    p.append(cyl("MirArmL", 0.012, abs(yout) - 1.12, (x, s * (1.12 + (abs(yout) - 1.12) / 2), zb), (90, 0, 0), MATS["chrome"], 12))
    p.append(cyl("MirPost", 0.012, 0.62, (x, s * abs(yout), zb + 0.27), (0, 0, 0), MATS["chrome"], 12))
    p.append(bake("MirHead", (0.05, 0.2, 0.42), (x - 0.03, s * abs(yout), zb + 0.28), MATS["black"], bevel=0.015))
    p.append(bake("MirGlass", (0.004, 0.18, 0.39), (x + 0.0, s * abs(yout), zb + 0.28), MATS["chrome"]))
    p.append(sphere("MirConvex", 0.07, (x - 0.02, s * abs(yout), zb - 0.12), MATS["black"], 16, (0.5, 1, 1)))
    return p

def groove_rect(name, x0, x1, z0, z1, y, t=0.007):
    """panel gap outline on a side face at y (sign = side)"""
    s = 1 if y > 0 else -1; yy = y + s * 0.0015
    return [bake(name, (x1 - x0, 0.004, t), ((x0 + x1) / 2, yy, z0), MATS["liner"]), bake(name, (x1 - x0, 0.004, t), ((x0 + x1) / 2, yy, z1), MATS["liner"]),
            bake(name, (t, 0.004, z1 - z0), (x0, yy, (z0 + z1) / 2), MATS["liner"]), bake(name, (t, 0.004, z1 - z0), (x1, yy, (z0 + z1) / 2), MATS["liner"])]

def window(name, x0, x1, z0, z1, y, mat=None):
    s = 1 if y > 0 else -1
    return [bake(name + "_gk", (x1 - x0 + 0.03, 0.01, z1 - z0 + 0.03), ((x0 + x1) / 2, y + s * 0.003, (z0 + z1) / 2), MATS["black"], bevel=0.012),
            bake(name, (x1 - x0, 0.01, z1 - z0), ((x0 + x1) / 2, y + s * 0.007, (z0 + z1) / 2), mat or MATS["darkglass"], bevel=0.01)]

def slanted_glass(name, a, b, half_w, inset=0.04, mat=None):
    """quad on the sloped windshield face between profile points a=(x,z) top and b bottom, y in +-half_w"""
    ax, az = a; bx, bz = b; dx, dz = bx - ax, bz - az; ln = math.hypot(dx, dz); nx, nz = dz / ln * -1, dx / ln  # outward normal
    nx, nz = (-nx, -nz) if nx < 0 else (nx, nz)
    off = 0.006; bm = bmesh.new()
    t0 = inset / ln; t1 = 1 - inset / ln
    pts = []
    for t in (t0, t1):
        px, pz = ax + dx * t + nx * off, az + dz * t + nz * off
        pts.append((px, pz))
    v = [bm.verts.new((pts[0][0], -half_w, pts[0][1])), bm.verts.new((pts[0][0], half_w, pts[0][1])),
         bm.verts.new((pts[1][0], half_w, pts[1][1])), bm.verts.new((pts[1][0], -half_w, pts[1][1]))]
    bm.faces.new(v); bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    r = bmesh.ops.extrude_face_region(bm, geom=bm.faces[:]); nv = [g for g in r["geom"] if isinstance(g, bmesh.types.BMVert)]
    bmesh.ops.translate(bm, verts=nv, vec=(nx * 0.008, 0, nz * 0.008))
    o = mesh_from_bm(bm, name, mat or MATS["darkglass"]); add_bevel(o, 0.02, 3, 30); return o, (nx, nz)

# ---------------------------------------------------------------- step van (A, C)
def stepvan(c):
    W = 2.36; hw = W / 2; P = []
    prof = [(0, 0.52), (0, 2.96), (5.5, 2.96), (5.85, 2.925), (6.08, 2.81), (6.18, 2.64), (6.58, 1.74), (6.98, 1.58), (7.06, 1.42), (7.06, 0.55), (6.7, 0.52)]
    body = extrude_profile("Body", prof, W, MATS["paint"])
    if c.get("top"): body.data.materials.append(MATS["top"])
    # roof top faces -> top paint (slot 1)
    if c.get("top"):
        for p in body.data.polygons:
            if p.normal.z > 0.6: p.material_index = 1
    # wheel wells (leave the middle: wheel house liner faces at |y| = 0.9)
    for ax in (1.92, 6.08):
        for s in (-1, 1):
            cu = cyl("WW", 0.56, 0.6, (ax, s * (hw - 0.3 + 0.3 + 0.0), 0.47), (90, 0, 0), MATS["liner"], 64)
            cu.location.y = s * (0.92 + 0.3)
            m = body.modifiers.new("Bool", "BOOLEAN"); m.object = cu; m.operation = "DIFFERENCE"; m.solver = "EXACT"; m.material_mode = "TRANSFER"
            bpy.context.view_layer.objects.active = body; bpy.ops.object.modifier_apply(modifier="Bool"); bpy.data.objects.remove(cu)
    hatch_cut(c, body, hw)
    add_bevel(body, 0.055, 5, 35); P.append(body)
    # roof drip rails + rub rails + rivet posts
    for s in (-1, 1):
        P.append(bake("DripRail", (5.5, 0.03, 0.025), (2.75, s * (hw + 0.004), 2.86), MATS["paint_plain"], bevel=0.008))
        P.append(bake("RubRail", (5.0, 0.035, 0.07), (2.55, s * (hw + 0.012), 0.98), MATS["black"], bevel=0.012))
        for xp in (0.62, 1.30, 3.1, 4.95):
            if s < 0 and HATCH[c["hatch"]][0] - 0.1 < xp < HATCH[c["hatch"]][1] + 0.1: continue
            rv = sphere("Rivet", 0.007, (xp, s * (hw + 0.001), 1.1), MATS["paint_plain"], 8)
            array_lin(rv, 24, (0, 0, 0.075)); P.append(rv)
    # cab doors (grooves) + windows
    for s in (-1, 1):
        P += groove_rect("DoorGap", 5.18, 5.98, 0.62, 2.66, s * hw)
        P += window("DoorWin", 5.28, 5.9, 1.78, 2.5, s * hw)
        P.append(bake("Handle", (0.14, 0.03, 0.035), (5.3, s * (hw + 0.015), 1.5), MATS["chrome"], bevel=0.01))
    # windshield (two panes) + centre post + wipers
    for s in (-1, 1):
        g, n = slanted_glass("Windshield", (6.18, 2.64), (6.58, 1.74), 1.0);
        bm_shift(g, s * 0.505, 0.485)
        P.append(g)
    wz = (6.18 + 6.58) / 2
    P.append(slanted_glass("CentrePost", (6.18, 2.64), (6.58, 1.74), 0.035, 0.0, MATS["black"])[0])
    for s in (-0.5, 0.45):
        P.append(bake("Wiper", (0.03, 0.75, 0.012), (6.6, s, 1.77), MATS["black"]))
    # front: grille, lamps, bumper, plate
    P.append(bake("Grille", (0.03, 1.25, 0.5), (7.065, 0, 1.08), MATS["black"], bevel=0.01))
    for k in range(7): P.append(bake("GrilleBar", (0.02, 1.2, 0.018), (7.08, 0, 0.88 + k * 0.065), MATS["chrome"]))
    for s in (-1, 1):
        P.append(bake("LampBox", (0.04, 0.3, 0.3), (7.07, s * 0.86, 1.15), MATS["chrome"], bevel=0.02))
        P.append(cyl("Headlamp", 0.1, 0.03, (7.09, s * 0.86, 1.15), (0, 90, 0), MATS["lens_w"], 48))
        P += light_block("Turn", (7.08, s * 0.86, 0.86), (0.03, 0.22, 0.1), MATS["lens_a"])
        P += light_block("SideMarker", (6.95, s * (hw + 0.005), 1.0), (0.1, 0.02, 0.05), MATS["lens_a"], bezel=False)
    P.append(bake("FBumper", (0.18, 2.42, 0.24), (7.13, 0, 0.6), MATS["bumper"], bevel=0.03))
    P.append(bake("FPlate", (0.01, 0.3, 0.15), (7.225, 0, 0.62), simple("Plate", "#e8e4d4", rough=0.4)))
    # roof ID lights
    for yy in (-1.08, -0.12, 0, 0.12, 1.08):
        P.append(bake("IDLight", (0.06, 0.09, 0.04), (6.0, yy, 2.83), MATS["lens_a"], bevel=0.01))
    # rear: doors, lamps, bumper, step, plate
    P += [bake("RearGap", (0.004, 0.007, 2.2), (-0.0015, 0, 1.65), MATS["liner"])]
    for s in (-1, 1):
        P.append(bake("RearWin", (0.012, 0.5, 0.45), (-0.006, s * 0.42, 2.35), MATS["darkglass"], bevel=0.01))
        P.append(bake("RearWinG", (0.008, 0.53, 0.48), (-0.002, s * 0.42, 2.35), MATS["black"], bevel=0.012))
        P += light_block("Tail", (-0.01, s * 1.04, 1.05), (0.04, 0.16, 0.42), MATS["lens_r"])
        P.append(bake("Hinge", (0.03, 0.05, 0.12), (-0.01, s * 1.13, 2.4), MATS["chrome"]))
        P.append(bake("Hinge", (0.03, 0.05, 0.12), (-0.01, s * 1.13, 1.0), MATS["chrome"]))
        P.append(bake("MudFlap", (0.01, 0.5, 0.45), (1.25, s * 0.95, 0.38), MATS["rubber"]))
    P.append(bake("RHandle", (0.03, 0.05, 0.3), (-0.02, 0.1, 1.55), MATS["chrome"], bevel=0.01))
    P.append(bake("RBumper", (0.25, 2.3, 0.18), (-0.1, 0, 0.5), MATS["bumper"], bevel=0.02))
    P.append(bake("RPlate", (0.01, 0.3, 0.15), (-0.23, 0, 0.5), simple("Plate", "#e8e4d4", rough=0.4)))
    # roof ladder (rear, driver side)
    for yy in (0.6, 0.98):
        P.append(cyl("LadRail", 0.016, 2.1, (-0.08, yy, 1.95), (0, 0, 0), MATS["alu"], 16))
    for k in range(7): P.append(cyl("LadRung", 0.012, 0.38, (-0.08, 0.79, 1.05 + k * 0.28), (90, 0, 0), MATS["alu"], 12))
    # side step under cab door, fuel tank, chassis
    for s in (-1, 1): P.append(bake("Step", (0.6, 0.22, 0.04), (5.58, s * (hw - 0.05), 0.36), MATS["alu"], bevel=0.008))
    P.append(cyl("Tank", 0.25, 0.9, (4.7, 0.72, 0.42), (0, 90, 0), MATS["alu"], 32, bevel=0.03))
    for s in (-1, 1): P.append(bake("Rail", (6.2, 0.08, 0.22), (3.6, s * 0.45, 0.42), MATS["chassis"]))
    P.append(cyl("Axle", 0.07, 1.6, (1.92, 0, 0.45), (90, 0, 0), MATS["chassis"], 16)); P.append(sphere("Diff", 0.17, (1.92, 0, 0.45), MATS["chassis"]))
    P.append(cyl("Exhaust", 0.04, 1.0, (0.5, -0.7, 0.36), (0, 90, 0), simple("Rust", "#4a2a18", rough=0.8), 16))
    # wheels
    for s in (-1, 1):
        P += wheel("FW%d" % s, (6.08, s * 1.06, 0.45), s)
        P += wheel("RW%d" % s, (1.92, s * 1.03, 0.45), s, dual=True)
    # mirrors
    for s in (-1, 1): P += mirror(s, 6.35, 1.95, 1.42)
    roof = 2.96
    return P, roof, (0.25, 5.4), hw

def bm_shift(o, dy, half):
    """move a windshield pane sideways (it was built +-1.0 wide) and narrow it to +-half"""
    for v in o.data.vertices:
        v.co.y = v.co.y * half / 1.0 + dy

# ---------------------------------------------------------------- box truck (B)
def boxtruck(c):
    P = []; bw = 2.48; hw = bw / 2
    body = bake("Box", (5.3, bw, 2.42), (2.65, 0, 0.94 + 1.21), MATS["paint"])
    hatch_cut(c, body, hw); add_bevel(body, 0.02, 3, 35); P.append(body)
    # aluminium corner posts + top/bottom rails
    for s in (-1, 1):
        for xx in (0.02, 5.28):
            P.append(bake("Post", (0.07, 0.07, 2.44), (xx, s * (hw - 0.0), 2.15), MATS["alu"], bevel=0.01))
        P.append(bake("TopRail", (5.3, 0.06, 0.09), (2.65, s * hw, 3.34), MATS["alu"], bevel=0.01))
        P.append(bake("BotRail", (5.3, 0.08, 0.16), (2.65, s * hw, 0.98), MATS["alu"], bevel=0.01))
        for xx in (0.95, 1.9, 2.85, 3.8, 4.75):
            if c["hatch"] == "awning" and s < 0 and 1.4 < xx < 3.9: continue
            rv = sphere("Rivet", 0.007, (xx, s * (hw + 0.001), 1.12), MATS["alu"], 8); array_lin(rv, 30, (0, 0, 0.073)); P.append(rv)
        P += light_block("BoxMarker", (2.65, s * (hw + 0.01), 3.2), (0.1, 0.02, 0.05), MATS["lens_a"], bezel=False)
    # rear roll-up door
    P.append(bake("RearFrame", (0.06, bw, 2.42), (-0.03, 0, 2.15), MATS["alu"]))
    rd = bake("RearDoor", (0.03, bw - 0.24, 0.29), (-0.065, 0, 1.12), MATS["alu"], bevel=0.008); array_lin(rd, 7, (0, 0, 0.3)); P.append(rd)
    P.append(bake("RearHandle", (0.05, 0.3, 0.04), (-0.09, 0, 1.15), MATS["chrome"]))
    for s in (-1, 1):
        P += light_block("Tail", (-0.06, s * 1.0, 0.82), (0.04, 0.3, 0.12), MATS["lens_r"])
        P.append(bake("MudFlap", (0.01, 0.55, 0.5), (1.05, s * 0.95, 0.4), MATS["rubber"]))
        P.append(bake("Fender", (1.4, 0.4, 0.04), (1.75, s * 0.98, 0.95), MATS["black"], bevel=0.015))
    P.append(bake("RBumper", (0.2, 2.2, 0.14), (-0.12, 0, 0.6), MATS["bumper"]))
    P.append(bake("RPlate", (0.01, 0.3, 0.15), (-0.225, 0.6, 0.62), simple("Plate", "#e8e4d4", rough=0.4)))
    # cab + cab-over nose of the box
    prof = [(5.0, 0.55), (5.0, 2.45), (5.75, 2.45), (6.0, 2.38), (6.45, 1.62), (7.1, 1.42), (7.22, 1.25), (7.22, 0.55), (6.9, 0.52)]
    cab = extrude_profile("Cab", prof, 2.1, MATS["cab"])
    cu = cyl("WW", 0.53, 0.55, (6.45, 0, 0.47), (90, 0, 0), MATS["liner"], 64)
    for s in (-1, 1):
        cu2 = cu.copy(); cu2.data = cu.data.copy(); link(cu2); cu2.location = (6.45, s * (0.8 + 0.275), 0.47)
        m = cab.modifiers.new("Bool", "BOOLEAN"); m.object = cu2; m.operation = "DIFFERENCE"; m.solver = "EXACT"; m.material_mode = "TRANSFER"
        bpy.context.view_layer.objects.active = cab; bpy.ops.object.modifier_apply(modifier="Bool"); bpy.data.objects.remove(cu2)
    bpy.data.objects.remove(cu)
    add_bevel(cab, 0.05, 5, 35); P.append(cab)
    nose = bake("BoxNose", (0.7, bw, 0.86), (5.62, 0, 2.93), MATS["paint"], bevel=0.035, segs=4); P.append(nose)
    nose.data.materials.append(MATS["cab"])
    for p in nose.data.polygons: p.material_index = 1 if p.normal.x > 0.5 else 0
    P.append(bake("NoseRail", (0.06, bw, 0.06), (5.97, 0, 2.52), MATS["alu"], bevel=0.01))
    for s in (-1, 1):
        P += groove_rect("DoorGap", 5.1, 5.95, 0.65, 2.38, s * 1.05)
        P += window("DoorWin", 5.2, 5.88, 1.72, 2.3, s * 1.05)
        P.append(bake("Handle", (0.14, 0.03, 0.035), (5.25, s * 1.065, 1.5), MATS["chrome"], bevel=0.01))
        P.append(bake("Step", (0.5, 0.2, 0.04), (5.5, s * 0.98, 0.36), MATS["alu"], bevel=0.008))
        P.append(bake("CabStripe", (1.25, 0.004, 0.08), (5.55, s * 1.052, 1.25), simple("RedStripe", NEWSRED, rough=0.35, coat=0.6)))
    for s in (-1, 1):
        g, n = slanted_glass("Windshield", (6.0, 2.38), (6.45, 1.62), 1.0); bm_shift(g, s * 0.47, 0.46); P.append(g)
    P.append(slanted_glass("CentrePost", (6.0, 2.38), (6.45, 1.62), 0.035, 0.0, MATS["black"])[0])
    P.append(bake("Grille", (0.03, 1.05, 0.42), (7.225, 0, 1.0), MATS["black"], bevel=0.01))
    for k in range(6): P.append(bake("GrilleBar", (0.02, 1.0, 0.02), (7.24, 0, 0.83 + k * 0.07), MATS["chrome"]))
    for s in (-1, 1):
        P.append(bake("Headlamp", (0.04, 0.32, 0.16), (7.22, s * 0.78, 1.17), MATS["lens_w"], bevel=0.02))
        P += light_block("Turn", (7.22, s * 0.78, 0.98), (0.03, 0.2, 0.08), MATS["lens_a"])
    P.append(bake("FBumper", (0.18, 2.2, 0.22), (7.3, 0, 0.6), MATS["bumper"], bevel=0.03))
    P.append(bake("FPlate", (0.01, 0.3, 0.15), (7.395, 0, 0.62), simple("Plate", "#e8e4d4", rough=0.4)))
    for yy in (-1.0, -0.12, 0, 0.12, 1.0): P.append(bake("IDLight", (0.05, 0.09, 0.04), (5.93, yy, 3.3), MATS["lens_a"], bevel=0.01))
    # chassis, tanks, wheels, mirrors
    for s in (-1, 1): P.append(bake("Rail", (6.4, 0.08, 0.24), (3.6, s * 0.45, 0.72), MATS["chassis"]))
    for xx in (0.6, 1.6, 2.6, 3.6, 4.6): P.append(bake("Cross", (0.08, bw - 0.1, 0.1), (xx, 0, 0.89), MATS["chassis"]))
    P.append(cyl("Tank", 0.25, 0.9, (4.3, 0.75, 0.55), (0, 90, 0), MATS["alu"], 32, bevel=0.03))
    P.append(bake("Battery", (0.6, 0.35, 0.4), (4.3, -0.85, 0.6), MATS["black"], bevel=0.02))
    P.append(cyl("Axle", 0.07, 1.6, (1.75, 0, 0.45), (90, 0, 0), MATS["chassis"], 16)); P.append(sphere("Diff", 0.17, (1.75, 0, 0.45), MATS["chassis"]))
    for s in (-1, 1):
        P += wheel("FW%d" % s, (6.45, s * 0.98, 0.45), s)
        P += wheel("RW%d" % s, (1.75, s * 1.03, 0.45), s, dual=True)
        P += mirror(s, 6.15, 1.75, 1.36)
    return P, 3.36, (0.25, 5.0), hw

# ---------------------------------------------------------------- side hatch (curb side, -Y)
HATCH = {"flap": (2.55, 4.15, 1.28, 2.30, 0.55), "awning": (1.55, 3.75, 1.65, 2.62, 0.7), "drawer": (2.35, 4.45, 1.06, 1.46, 0.75)}
def hatch_cut(c, body, hw):
    x0, x1, z0, z1, d = HATCH[c["hatch"]]
    pm = simple("PocketM", "#cfc8b8" if c["inside"] == "cream" else "#9ea3a6" if c["inside"] == "alu" else "#3a3029", rough=0.7)
    cu = bake("HatchCut", (x1 - x0, d + 0.2, z1 - z0), ((x0 + x1) / 2, -hw - 0.1 + (d + 0.2) / 2, (z0 + z1) / 2), pm)
    m = body.modifiers.new("Bool", "BOOLEAN"); m.object = cu; m.operation = "DIFFERENCE"; m.solver = "EXACT"; m.material_mode = "TRANSFER"
    bpy.context.view_layer.objects.active = body; bpy.ops.object.modifier_apply(modifier="Bool"); bpy.data.objects.remove(cu)

def hatch_parts(c, hw):
    x0, x1, z0, z1, d = HATCH[c["hatch"]]; P = []; y = -hw; cx = (x0 + x1) / 2
    inner = simple("HatchInner", "#8d8a84", rough=0.5, metal=0.3)
    led = simple("HatchLED", "#fff3dc", emit="#fff3dc", emit_s=18)
    P.append(bake("HatchLED", (x1 - x0 - 0.1, 0.03, 0.015), (cx, y + d * 0.5, z1 - 0.012), led))
    P.append(area((cx, y + d * 0.45, z1 - 0.03), (0, 0, 0), (x1 - x0 - 0.2, d * 0.6), 40, (1, 0.95, 0.86), "HatchLight"))
    P += [bake("HatchTrim", (x1 - x0 + 0.06, 0.02, 0.03), (cx, y - 0.008, zz), MATS["black"], bevel=0.008) for zz in (z0, z1)]
    P += [bake("HatchTrim", (0.03, 0.02, z1 - z0 + 0.06), (xx, y - 0.008, (z0 + z1) / 2), MATS["black"], bevel=0.008) for xx in (x0, x1)]
    if c["hatch"] in ("flap", "awning"):
        hgt = z1 - z0; ang = math.radians(78 if c["hatch"] == "flap" else 88)
        pivot = empty("HatchPivot", (cx, y - 0.02, z1 + 0.02))
        lid = box("HatchLid", (x1 - x0 + 0.02, 0.045, hgt + 0.02), (0, -0.0, -hgt / 2), MATS["paint_plain"], bevel=0.012)
        lid_in = box("HatchLidIn", (x1 - x0 - 0.12, 0.01, hgt - 0.12), (0, 0.028, -hgt / 2), inner, bevel=0.01)
        lid.parent = pivot; lid_in.parent = pivot; pivot.rotation_euler[0] = -ang
        P += [pivot, lid, lid_in]
        # gas struts
        for xx in (x0 + 0.06, x1 - 0.06):
            a = Vector((xx, y + 0.05, z0 + 0.2)); tip = Vector((xx, y - math.sin(ang) * hgt * 0.6, z1 + 0.02 - math.cos(ang) * hgt * 0.6))
            mid = (a + tip) / 2; L = (tip - a).length
            st = cyl("Strut", 0.009, L, mid, (0, 0, 0), MATS["chrome"], 12); st.rotation_euler = (tip - a).to_track_quat("Z", "Y").to_euler(); P.append(st)
        # launch shelf / counter
        shelf_d = 0.38 if c["hatch"] == "flap" else 0.42
        P.append(bake("Shelf", (x1 - x0 - 0.1, shelf_d + d * 0.6, 0.035), (cx, y - shelf_d / 2 + d * 0.3 - 0.0, z0 + 0.02), MATS["alu"], bevel=0.006))
        for xx in (x0 + 0.15, x1 - 0.15):
            br = cyl("ShelfBrace", 0.01, 0.45, (xx, y - shelf_d * 0.45, z0 - 0.2), (35, 0, 0), MATS["alu"], 10); P.append(br)
        if c["hatch"] == "flap":
            P.append(BX.build_drone((cx - 0.25, y - 0.12, z0 + 0.04), 1.2, 160))
            P.append(bake("Pad", (0.5, 0.4, 0.008), (cx - 0.25, y - 0.12, z0 + 0.04), simple("Mat", "#2a2a2a", rough=0.9)))
            P.append(bake("CaseOpen", (0.5, 0.35, 0.18), (cx + 0.45, y + 0.15, z0 + 0.13), simple("Case", "#c08a2c", rough=0.5), bevel=0.02))
        else:
            # awning: rack of battery packs + spare props inside, a tablet on the counter
            for k in range(6): P.append(bake("Pack", (0.12, 0.2, 0.06), (x0 + 0.3 + k * 0.17, y + d * 0.55, z0 + 0.35), simple("PackM", "#1b1b1d", rough=0.5), bevel=0.01))
            for k in range(6): P.append(bake("PackLED", (0.02, 0.005, 0.01), (x0 + 0.3 + k * 0.17, y + d * 0.55 - 0.103, z0 + 0.35), simple("PL", "#5fd6c6", emit="#5fd6c6", emit_s=10)))
            P.append(BX.build_drone((cx + 0.5, y - 0.1, z0 + 0.04), 1.2, 200))
            P.append(bake("Tablet", (0.26, 0.18, 0.012), (cx - 0.4, y - 0.15, z0 + 0.045), MATS["black"], bevel=0.008))
    else:
        # drawer: a launch tray slid out sideways, flip lid standing up, guide rails
        tray_out = 0.62; P.append(bake("Tray", (x1 - x0 - 0.06, d + tray_out - 0.1, 0.06), ((x0 + x1) / 2, y - tray_out / 2 + d / 2 - 0.05, z0 + 0.06), MATS["alu"], bevel=0.008))
        P.append(bake("TrayLip", (x1 - x0 - 0.04, 0.05, z1 - z0 - 0.05), ((x0 + x1) / 2, y - tray_out + 0.02, z0 + (z1 - z0) / 2), MATS["paint_plain"], bevel=0.01))
        P.append(bake("PadMark", (0.62, 0.42, 0.004), (cx - 0.3, y - 0.28, z0 + 0.092), simple("PadM", TEAL, rough=0.7)))
        P.append(BX.build_drone((cx - 0.3, y - 0.28, z0 + 0.094), 1.2, 30))
        for xx in (x0 + 0.05, x1 - 0.05): P.append(bake("Rail", (0.025, tray_out, 0.025), (xx, y - tray_out / 2, z0 + 0.03), MATS["chrome"]))
        P.append(bake("ChargePort", (0.25, 0.08, 0.1), (cx + 0.55, y - 0.15, z0 + 0.14), MATS["black"], bevel=0.01))
    return P

# ---------------------------------------------------------------- roof kit: pad, mast, antennas
def roof_kit(c, roof, xr, hw):
    P = []; x0, x1 = xr
    # landing pad (rear end of the roof) on a low frame, folding rails
    px0, px1 = 0.25, 1.95; pw = 1.7; zc = roof + 0.16
    pm = M("PadTop"); b = pm.bsdf; img = pm.image(T % c["pad"], pm.coords("Generated")); pm.link(img.outputs["Color"], b.inputs["Base Color"])
    b.inputs["Roughness"].default_value = 0.8; pm.link(pm.bump(pm.noise(pm.coords("Object"), scale=400, detail=1), 0.3, 0.002), b.inputs["Normal"])
    pad = bake("Pad", (px1 - px0, pw, 0.05), ((px0 + px1) / 2, 0, zc), None)
    # generated coords over the top face map the image once
    pad.data.materials.append(simple("PadEdge", "#2c2b29", rough=0.7)); pad.data.materials.append(pm.mat)
    for p in pad.data.polygons: p.material_index = 1 if p.normal.z > 0.5 else 0
    P.append(pad)
    for xx in (px0 + 0.1, px1 - 0.1):
        for s in (-1, 1): P.append(bake("PadLeg", (0.05, 0.05, 0.14), (xx, s * (pw / 2 - 0.1), roof + 0.07), MATS["alu"]))
    for (xx, yy) in ((px0, -pw / 2), (px0, pw / 2), (px1, -pw / 2), (px1, pw / 2)):
        P.append(sphere("PadLight", 0.025, (xx, yy, zc + 0.04), simple("PadLED", "#ffd27a", emit="#ffd27a", emit_s=6), 12))
    # low safety rail round the pad end only (fold-down type), 0.35 m
    rx1 = px1 + 0.45
    for s in (-1, 1):
        for xx in [x0 + k * (rx1 - x0) / 3 for k in range(4)]:
            P.append(cyl("RailPost", 0.015, 0.35, (xx, s * (hw - 0.07), roof + 0.175), (0, 0, 0), MATS["alu"], 12))
        P.append(cyl("RailTop", 0.017, rx1 - x0, ((x0 + rx1) / 2, s * (hw - 0.07), roof + 0.35), (0, 90, 0), MATS["alu"], 12))
    for yy in [-(hw - 0.07) + k * (2 * hw - 0.14) / 3 for k in range(1, 3)]:
        P.append(cyl("RailPost", 0.015, 0.35, (x0, yy, roof + 0.175), (0, 0, 0), MATS["alu"], 12))
    P.append(cyl("RailRear", 0.017, 2 * hw - 0.14, (x0, 0, roof + 0.35), (90, 0, 0), MATS["alu"], 12))
    # non-slip walkway between pad and mast
    P.append(bake("Walk", (x1 - px1 - 0.3, 0.7, 0.02), ((px1 + x1) / 2, 0.25, roof + 0.01), simple("Grip", "#3a3936", rough=0.95)))
    # mast
    mx = x1 - 0.35; my = -0.45
    if c["mast"] == "stowed":
        P.append(bake("MastBase", (0.4, 0.4, 0.12), (mx, my, roof + 0.06), MATS["alu"], bevel=0.02))
        for k, (r, h) in enumerate(((0.09, 0.9), (0.07, 0.35), (0.055, 0.25))):
            P.append(cyl("Mast%d" % k, r, h, (mx, my, roof + 0.12 + sum(hh for _, hh in ((0.09, 0.9), (0.07, 0.35), (0.055, 0.25))[:k]) + h / 2), (0, 0, 0), MATS["alu"], 32))
        top = roof + 1.62
        P.append(bake("PanTilt", (0.25, 0.25, 0.22), (mx, my, top + 0.11), MATS["black"], bevel=0.03))
        dish = lathe("Dish", [(0.0, 0.0), (0.15, 0.012), (0.26, 0.045), (0.3, 0.068), (0.304, 0.075)], (mx - 0.05, my + 0.0, top + 0.42), (0, -55, 20), MATS["whitefg"], 64)
        P.append(dish); P.append(cyl("Feed", 0.01, 0.4, (mx + 0.12, my, top + 0.55), (0, 20, 0), MATS["black"], 8))
        P.append(bake("PanelAnt", (0.06, 0.3, 0.45), (mx + 0.1, my + 0.3, top + 0.2), MATS["whitefg"], bevel=0.02))
    elif c["mast"] == "up":
        P.append(bake("MastBase", (0.45, 0.45, 0.14), (mx, my, roof + 0.07), MATS["alu"], bevel=0.02))
        z = roof + 0.14; rr = [0.11, 0.09, 0.072]
        for k, r in enumerate(rr):
            h = 0.78; P.append(cyl("Mast%d" % k, r, h, (mx, my, z + h / 2), (0, 0, 0), MATS["alu"], 32)); P.append(cyl("Collar", r + 0.012, 0.05, (mx, my, z + h - 0.02), (0, 0, 0), MATS["black"], 32)); z += h - 0.1
        P.append(bake("PanTilt", (0.3, 0.3, 0.25), (mx, my, z + 0.12), MATS["black"], bevel=0.03))
        P.append(lathe("Dish", [(0.0, 0.0), (0.25, 0.02), (0.45, 0.08), (0.52, 0.12), (0.525, 0.13)], (mx + 0.05, my, z + 0.6), (0, 75, 0), MATS["whitefg"], 64))
        P.append(cyl("Feed", 0.012, 0.5, (mx + 0.32, my, z + 0.62), (0, 90, 0), MATS["black"], 8))
        for k in range(3): P.append(bake("Panel", (0.05, 0.22, 0.6), (mx + 0.16 * math.cos(k * 2.1), my + 0.16 * math.sin(k * 2.1), z - 0.6), MATS["whitefg"], bevel=0.02))
        # guy cable look-alikes? (real pneumatic masts are free-standing) - none
    else:  # lattice mast with yagis
        h = 2.0; s = 0.22
        for (dx, dy) in ((-1, -1), (1, -1), (0, 1)):
            P.append(cyl("Lat", 0.012, h, (mx + dx * s / 2, my + dy * s / 2, roof + h / 2), (0, 0, 0), MATS["alu"], 8))
        for k in range(10):
            zz = roof + 0.0 + k * 0.2
            for (a, b2) in (((-1, -1), (1, -1)), ((1, -1), (0, 1)), ((0, 1), (-1, -1))):
                A = Vector((mx + a[0] * s / 2, my + a[1] * s / 2, zz)); B2 = Vector((mx + b2[0] * s / 2, my + b2[1] * s / 2, zz + 0.2))
                cc = cyl("LatX", 0.006, (B2 - A).length, (A + B2) / 2, (0, 0, 0), MATS["alu"], 6); cc.rotation_euler = (B2 - A).to_track_quat("Z", "Y").to_euler(); P.append(cc)
        for k, zz in enumerate((roof + h - 0.1, roof + h - 0.55)):
            ang = 0.4 if k else -0.3
            boom = cyl("Boom", 0.012, 1.4, (mx, my, zz), (0, 90, math.degrees(ang)), MATS["alu"], 8); P.append(boom)
            for j in range(7):
                t = -0.6 + j * 0.2; ex = mx + t * math.cos(ang); ey = my + t * math.sin(ang)
                P.append(cyl("El", 0.005, 0.42 - j * 0.03, (ex, ey, zz), (90, 0, math.degrees(ang)), MATS["alu"], 6))
        P.append(cyl("Whip", 0.01, 1.2, (mx, my, roof + h + 0.6), (0, 0, 0), MATS["whitefg"], 8))
        # solar panel (their own addition) on the front half
        sp = bake("Solar", (1.5, 1.0, 0.04), ((px1 + x1) / 2 - 0.3, 0.45, roof + 0.18), None, bevel=0.005)
        smm = M("SolarM"); sb = smm.bsdf; br = smm.n("ShaderNodeTexBrick", Scale=1.0, **{"Mortar Size": 0.004, "Brick Width": 0.156, "Row Height": 0.156}); br.offset = 0.0
        smm.link(smm.coords("Object"), br.inputs["Vector"]); br.inputs["Color1"].default_value = hexc("#141a2e"); br.inputs["Color2"].default_value = hexc("#18203a"); br.inputs["Mortar"].default_value = hexc("#b8b8b8")
        smm.link(br.outputs["Color"], sb.inputs["Base Color"]); sb.inputs["Roughness"].default_value = 0.08; sb.inputs["Coat Weight"].default_value = 1.0
        sp.data.materials.append(smm.mat); P.append(sp)
        P.append(bake("SolarFrame", (1.52, 1.02, 0.035), ((px1 + x1) / 2 - 0.3, 0.45, roof + 0.165), MATS["alu"]))
    # whips + GPS pucks + weather vane (their own) near the cab end
    for k, (xx, yy, hh) in enumerate(((x1 - 0.2, 0.8, 1.3), (x1 - 0.6, 0.85, 0.9))):
        P.append(cyl("WhipB", 0.02, 0.08, (xx, yy, roof + 0.04), (0, 0, 0), MATS["black"], 12))
        P.append(cyl("Whip", 0.007, hh, (xx, yy, roof + 0.08 + hh / 2), (0, 0, 0), MATS["whitefg"], 8))
    for k in range(3): P.append(sphere("Puck", 0.07, (x1 - 1.1 - k * 0.25, -0.75, roof + 0.0), MATS["whitefg"], 24, (1, 1, 0.35)))
    P.append(cyl("VanePost", 0.012, 0.5, (x1 - 1.6, 0.85, roof + 0.25), (0, 0, 0), MATS["alu"], 8))
    for k in range(3):
        a = k * 2.094; P.append(sphere("Cup", 0.03, (x1 - 1.6 + 0.12 * math.cos(a), 0.85 + 0.12 * math.sin(a), roof + 0.52), MATS["whitefg"], 12))
    # roof cable tray from mast to the pad
    P.append(bake("CableTray", (x1 - px1 - 0.5, 0.12, 0.05), ((px1 + x1) / 2 - 0.1, -0.85, roof + 0.03), MATS["alu"]))
    return P

# ---------------------------------------------------------------- environment
def environment(c):
    lines = [(-6 + k * 3.2, -6 + k * 3.2 + 0.1, -9.0, -3.2) for k in range(6)]
    g = bake("Ground", (80, 80, 0.02), (0, 0, -0.01), asphalt(lines=lines))
    wall = bake("Wall", (90, 0.4, 7.5), (3, 7.5, 3.75), brick())
    door = bake("GarageDoor", (4.2, 0.08, 4.0), (4.5, 7.29, 2.0), None)
    gm = M("GarageM"); gb = gm.bsdf; wv = gm.n("ShaderNodeTexWave", Scale=5.0); wv.wave_type = "BANDS"; wv.bands_direction = "Z"
    gm.link(gm.coords("Object"), wv.inputs["Vector"]); gm.link(gm.bump(wv.outputs["Factor"], 0.4, 0.02), gb.inputs["Normal"])
    gm.link(gm.mix(gm.mrange(gm.noise(gm.coords("Object"), scale=3, detail=6), 0.5, 0.8, 0, 0.5), hexc("#8b8e8c"), hexc("#5b4a3a")), gb.inputs["Base Color"])
    gb.inputs["Metallic"].default_value = 0.6; gb.inputs["Roughness"].default_value = 0.45; door.data.materials.append(gm.mat)
    bake("DoorFrame", (4.5, 0.12, 0.25), (4.5, 7.28, 4.1), simple("Steel", "#2b2b2a", rough=0.6))
    bake("ManDoor", (1.0, 0.08, 2.1), (9.0, 7.29, 1.05), simple("Door", TEAL, rough=0.5))
    for xx in (-3.0, 12.5):
        bake("WinFrame", (2.3, 0.06, 1.5), (xx, 7.29, 2.6), simple("WinFr", "#b9b3a6", rough=0.6))
        for (dx, dz2) in ((-0.55, -0.35), (0.55, -0.35), (-0.55, 0.35), (0.55, 0.35)):
            bake("Pane", (1.0, 0.06, 0.62), (xx + dx, 7.27, 2.6 + dz2), simple("WinDark", "#20262a", rough=0.05, metal=0.3))
        bake("Sill", (2.4, 0.2, 0.08), (xx, 7.24, 1.86), simple("Sill", "#a39b8c", rough=0.8))
    cyl("Downspout", 0.06, 7.0, (7.2, 7.22, 3.5), (0, 0, 0), simple("Spout", "#6b6f6e", rough=0.4, metal=0.6), 16)
    bake("Lamp", (0.3, 0.3, 0.18), (6.8, 7.15, 4.8), MATS["black"]);
    # a few honest props: cones + a rolling tool chest by the hatch
    for (xx, yy) in ((8.6, -2.2), (9.3, -1.7)):
        lathe("Cone", [(0.0, 0.7), (0.03, 0.7), (0.17, 0.03), (0.2, 0.03), (0.2, 0.0), (0.0, 0.0)], (xx, yy, 0.0), (0, 0, 0), simple("ConeM", "#e5541b", rough=0.5), 32)
    bake("ToolChest", (0.7, 0.45, 1.0), (4.2 if c["kind"] == "stepvan" else 4.4, -2.3, 0.58), simple("Chest", "#8a1d1a", rough=0.35, metal=0.3, coat=0.5), bevel=0.02)
    for k in range(5): bake("Drawer", (0.6, 0.01, 0.005), (4.2 if c["kind"] == "stepvan" else 4.4, -2.53, 0.3 + k * 0.17), MATS["chrome"])
    for (xx, yy) in ((-0.3, -0.18), (0.3, -0.18), (-0.3, 0.18), (0.3, 0.18)):
        cyl("Caster", 0.04, 0.03, ((4.2 if c["kind"] == "stepvan" else 4.4) + xx, -2.3 + yy, 0.04), (90, 0, 0), MATS["rubber"], 16)

# ---------------------------------------------------------------- interior (control room)
def interior(c, ox=100.0):
    """room along X: front (cab end) at x=L, the black box at the back (x~0). ox = offset so it doesn't touch the exterior set."""
    L = 4.7 if c["kind"] == "stepvan" else 5.1; Wd = 2.2 if c["kind"] == "stepvan" else 2.32; H = 2.05 if c["kind"] == "stepvan" else 2.2
    hw = Wd / 2; P = []
    if c["inside"] == "cream":
        wallm = M("WallCream"); wb = wallm.bsdf; oc = wallm.coords("Object")
        wallm.link(wallm.mix(wallm.mrange(wallm.noise(oc, scale=3, detail=6), 0.4, 0.8, 0, 0.3), hexc("#e4dcc8"), hexc("#b8a688")), wb.inputs["Base Color"])
        wb.inputs["Roughness"].default_value = 0.55; wallm = wallm.mat
        bench = simple("Butcher", "#a0723f", rough=0.45, coat=0.4); desk = bench; accent = TEAL
    elif c["inside"] == "alu":
        wallm = brushed("WallAlu", "#a9adb0", 0.35, 0.15); bench = simple("BenchTop", "#2e2f31", rough=0.5); desk = simple("Desk", "#3a3c40", rough=0.4); accent = NEWSRED
    else:
        wallm = simple("WallDark", "#2b221a", rough=0.75); bench = simple("Butcher", "#8a5f33", rough=0.45, coat=0.4); desk = bench; accent = AMBER
    floor = M("CoinFloor"); fb = floor.bsdf; oc = floor.coords("Object")
    sep = floor.n("ShaderNodeSeparateXYZ"); floor.link(floor.scale_vec(oc, (16, 16, 16)), sep.inputs[0])
    fx = floor.math("SUBTRACT", floor.math("FRACT", sep.outputs["X"]), 0.5); fy = floor.math("SUBTRACT", floor.math("FRACT", sep.outputs["Y"]), 0.5)
    rr = floor.math("SQRT", floor.math("ADD", floor.math("MULTIPLY", fx, fx), floor.math("MULTIPLY", fy, fy)))
    coin = floor.mrange(rr, 0.27, 0.24)
    floor.link(floor.bump(coin, 0.5, 0.003), fb.inputs["Normal"])
    floor.link(floor.mix(floor.mrange(floor.noise(oc, scale=2, detail=6), 0.45, 0.75, 0, 0.6), hexc("#1d1c1b"), hexc("#4b4437")), fb.inputs["Base Color"]); fb.inputs["Roughness"].default_value = 0.7
    P.append(bake("Floor", (L, Wd, 0.04), (ox + L / 2, 0, -0.02), floor.mat))
    P.append(bake("Ceil", (L, Wd, 0.04), (ox + L / 2, 0, H + 0.02), simple("Ceil", "#d8d2c4" if c["inside"] != "dark" else "#3a3029", rough=0.7)))
    for s in (-1, 1): P.append(bake("WallS", (L, 0.04, H), (ox + L / 2, s * (hw + 0.02), H / 2), wallm))
    P.append(bake("WallBack", (0.04, Wd, H), (ox - 0.02, 0, H / 2), simple("RearDoorsIn", "#3a332c", rough=0.6)))
    P.append(bake("RearGapIn", (0.01, 0.01, H - 0.1), (ox + 0.001, 0, H / 2), MATS["liner"]))
    for s in (-1, 1): P.append(bake("RearWinIn", (0.01, 0.45, 0.4), (ox + 0.002, s * 0.55, 1.75), simple("Dusk", "#c9b89a", emit="#d8c8a8", emit_s=1.5)))
    for k in range(1, 4):
        for s in (-1, 1): P.append(bake("PanelSeam", (0.006, 0.004, H), (ox + k * L / 4, s * (hw - 0.001), H / 2), MATS["liner"]))
    # ribs (ceiling bows) + LED strips
    for k in range(6):
        xx = ox + 0.4 + k * (L - 0.6) / 5
        P.append(bake("Bow", (0.05, Wd, 0.05), (xx, 0, H - 0.025), MATS["alu"]))
    for s in (-1, 1):
        P.append(bake("LEDStrip", (L - 0.4, 0.04, 0.012), (ox + L / 2, s * 0.6, H - 0.06), simple("LEDI", "#fff1d8", emit="#fff1d8", emit_s=6)))
        P.append(area((ox + L / 2, s * 0.6, H - 0.08), (0, 0, 0), (L - 0.4, 0.08), 35, (1, 0.9, 0.78), "LEDLight"))
    # LEFT (+Y): control desk with 3 screens on arms + 1 above
    dz = 0.76; P.append(bake("Desk", (2.3, 0.62, 0.04), (ox + 2.75, hw - 0.31, dz), desk, bevel=0.006))
    P.append(bake("DeskCab", (2.3, 0.55, dz - 0.04), (ox + 2.75, hw - 0.29, (dz - 0.04) / 2), simple("Cab", WARMDARK if c["inside"] != "alu" else "#55585c", rough=0.6), bevel=0.01))
    scr = [("scr_map.png", 2.05), ("scr_cam.png", 2.75), ("scr_tele.png", 3.45)]
    for img, xx in scr:
        sm = M("Scr_" + img); im = sm.image(T % img, sm.coords("UV")); e = sm.n("ShaderNodeEmission", Strength=2.2); sm.link(im.outputs["Color"], e.inputs["Color"])
        mix = sm.n("ShaderNodeMixShader"); mix.inputs[0].default_value = 0.08; gl = sm.n("ShaderNodeBsdfGlossy", Roughness=0.05)
        sm.link(e.outputs[0], mix.inputs[1]); sm.link(gl.outputs[0], mix.inputs[2]); sm.link(mix.outputs[0], sm.out.inputs["Surface"])
        bpy.ops.mesh.primitive_plane_add(size=1.0, location=(ox + xx, hw - 0.36, dz + 0.42), rotation=(math.radians(90), 0, 0))
        pl = bpy.context.object; pl.scale = (0.62, 0.35, 1); pl.data.materials.append(sm.mat); P.append(pl)
        P.append(bake("Bezel", (0.64, 0.03, 0.37), (ox + xx, hw - 0.34, dz + 0.42), MATS["black"], bevel=0.008))
        P.append(bake("Arm", (0.04, 0.2, 0.04), (ox + xx, hw - 0.23, dz + 0.42), MATS["black"]))
        P.append(bake("Kbd", (0.42, 0.14, 0.02), (ox + xx, hw - 0.5, dz + 0.03), MATS["black"], bevel=0.005))
    # box status screen above the desk
    sm = M("ScrBox"); im = sm.image(T % "scr_box.png", sm.coords("UV")); e = sm.n("ShaderNodeEmission", Strength=2.0); sm.link(im.outputs["Color"], e.inputs["Color"]); sm.link(e.outputs[0], sm.out.inputs["Surface"])
    bpy.ops.mesh.primitive_plane_add(size=1.0, location=(ox + 1.45, hw - 0.04, 1.62), rotation=(math.radians(90), 0, 0))
    pl = bpy.context.object; pl.scale = (0.5, 0.28, 1); pl.data.materials.append(sm.mat); P.append(pl)
    P.append(bake("Bezel", (0.52, 0.02, 0.3), (ox + 1.45, hw - 0.025, 1.62), MATS["black"]))
    # joystick controller + headset + mug on the desk
    P.append(bake("Ctrl", (0.2, 0.12, 0.04), (ox + 2.4, hw - 0.42, dz + 0.04), MATS["black"], bevel=0.02))
    for s in (-1, 1): P.append(cyl("Stick", 0.008, 0.06, (ox + 2.4 + s * 0.06, hw - 0.42, dz + 0.09), (0, 0, 0), MATS["black"], 8))
    P.append(cyl("Mug", 0.04, 0.1, (ox + 3.75, hw - 0.2, dz + 0.07), (0, 0, 0), simple("MugM", accent, rough=0.3, coat=0.8), 24))
    # chairs
    for xx in (2.4, 3.2):
        P.append(cyl("ChairBase", 0.28, 0.03, (ox + xx, hw - 0.95, 0.07), (0, 0, 0), MATS["black"], 5))
        P.append(cyl("Gas", 0.025, 0.38, (ox + xx, hw - 0.95, 0.27), (0, 0, 0), MATS["chrome"], 12))
        P.append(bake("Seat", (0.48, 0.46, 0.08), (ox + xx, hw - 0.95, 0.5), simple("Fabric", "#2d2a27", rough=0.95), bevel=0.03))
        P.append(bake("Back", (0.44, 0.07, 0.55), (ox + xx, hw - 1.17, 0.85), simple("Fabric", "#2d2a27", rough=0.95), bevel=0.03))
    # RIGHT (-Y): workbench, pegboard with tools, parts bins, vise, drone frame + soldering
    P.append(bake("Bench", (2.6, 0.62, 0.05), (ox + 2.55, -hw + 0.31, 0.9), bench, bevel=0.008))
    for xx in (1.35, 3.75): P.append(bake("BenchLeg", (0.05, 0.55, 0.88), (ox + xx, -hw + 0.3, 0.44), MATS["alu"]))
    peg = M("Peg"); pb = peg.bsdf; poc = peg.coords("Object"); psep = peg.n("ShaderNodeSeparateXYZ"); peg.link(peg.scale_vec(poc, (40, 40, 40)), psep.inputs[0])
    hx = peg.math("SUBTRACT", peg.math("FRACT", psep.outputs["X"]), 0.5); hz = peg.math("SUBTRACT", peg.math("FRACT", psep.outputs["Z"]), 0.5)
    hole = peg.mrange(peg.math("SQRT", peg.math("ADD", peg.math("MULTIPLY", hx, hx), peg.math("MULTIPLY", hz, hz))), 0.2, 0.17)
    peg.link(peg.mix(hole, hexc("#c8a979" if c["inside"] != "alu" else "#d0d0cc"), hexc("#1a1612")), pb.inputs["Base Color"]); pb.inputs["Roughness"].default_value = 0.8
    P.append(bake("Pegboard", (2.5, 0.015, 0.85), (ox + 2.55, -hw + 0.01, 1.43), peg.mat))
    steel = simple("Tool", "#9a9a98", rough=0.3, metal=1)
    for k in range(7):
        P.append(bake("Wrench", (0.025, 0.01, 0.16 + k * 0.02), (ox + 1.5 + k * 0.07, -hw + 0.03, 1.55), steel, bevel=0.005))
    for k in range(6):
        P.append(cyl("Driver", 0.012, 0.18, (ox + 2.15 + k * 0.06, -hw + 0.04, 1.5), (0, 0, 0), simple("Handle%d" % k, ["#c23b22", "#e0a020", "#205c54", "#c23b22", "#2a2a2a", "#e0a020"][k], rough=0.4), 12))
    P.append(bake("Pliers", (0.05, 0.01, 0.2), (ox + 2.65, -hw + 0.03, 1.5), steel)); P.append(bake("Saw", (0.35, 0.01, 0.12), (ox + 3.0, -hw + 0.03, 1.65), steel))
    P.append(bake("BinShelf", (1.05, 0.2, 0.02), (ox + 3.35, -hw + 0.1, 1.6), MATS["alu"]))
    for r in range(1):
        for k in range(8):
            P.append(bake("Bin", (0.11, 0.15, 0.08), (ox + 2.9 + k * 0.125, -hw + 0.09, 1.65 + r * 0.11), simple("BinC", ["#c08a2c", "#205c54", "#b85e4d", "#3c5c8c"][(k + r) % 4], rough=0.5), bevel=0.01))
    P.append(bake("Vise", (0.18, 0.14, 0.12), (ox + 1.55, -hw + 0.45, 0.99), simple("ViseM", "#2c4c6c", rough=0.4, metal=0.5), bevel=0.01))
    P.append(BX.build_drone((ox + 2.1, -hw + 0.38, 0.925), 1.1, 70))
    P.append(bake("Solder", (0.16, 0.12, 0.08), (ox + 2.6, -hw + 0.4, 0.965), MATS["black"], bevel=0.01))
    P.append(cyl("Iron", 0.008, 0.2, (ox + 2.6, -hw + 0.47, 1.06), (40, 0, 0), MATS["chrome"], 8))
    P.append(bake("Mat", (0.6, 0.4, 0.004), (ox + 2.25, -hw + 0.36, 0.927), simple("CutMat", "#2f5e4a", rough=0.8)))
    for k in range(3): P.append(cyl("Spool%d" % k, 0.1, 0.07, (ox + 1.45 + k * 0.1, -hw + 0.2, 1.03), (0, 90, 0), simple("SpoolM%d" % k, ["#c08a2c", "#205c54", "#b85e4d"][k], rough=0.4), 32))
    # cables / clutter: coiled extension lead + laptop on the bench, a cable along the floor to the box
    P.append(lathe("Coil", [(0.09, -0.012), (0.11, 0.0), (0.09, 0.012), (0.07, 0.0), (0.09, -0.012)], (ox + 3.05, -hw + 0.38, 0.94), (0, 0, 0), simple("CableO", "#c47a1a", rough=0.5), 32))
    P.append(bake("Laptop", (0.34, 0.24, 0.015), (ox + 3.9, -hw + 0.33, 0.932), simple("LapM", "#3a3a3c", rough=0.4, metal=0.5), bevel=0.006))
    P.append(cyl("FloorCable", 0.012, 3.5, (ox + 2.3, 0.55, 0.012), (0, 90, 0), MATS["black"], 8))
    lampbase = bake("LampBase", (0.12, 0.12, 0.02), (ox + 1.8, -hw + 0.15, 0.935), MATS["black"])
    P += [lampbase, cyl("LampArm", 0.008, 0.5, (ox + 1.8, -hw + 0.2, 1.17), (-12, 0, 0), MATS["black"], 8),
          bake("LampHead", (0.14, 0.1, 0.05), (ox + 1.8, -hw + 0.3, 1.42), MATS["black"], bevel=0.015),
          area((ox + 1.8, -hw + 0.32, 1.39), (0, 0, 0), (0.1, 0.06), 12, (1, 0.85, 0.65), "TaskLamp")]
    P.append(cyl("Extinguisher", 0.07, 0.45, (ox + 4.3, -hw + 0.12, 0.35), (0, 0, 0), simple("Red", "#b01010", rough=0.3, coat=1), 24))
    # cable tray up the back corner to the box
    for s in (-1, 1): P.append(bake("Conduit", (0.06, 0.06, H), (ox + 0.05, s * (hw - 0.05), H / 2), MATS["alu"]))
    # the black box at the back, door facing the room (+X)
    S = BX.STYLES[c["box"]]
    bx = BX.build_box(c["box"], "closed", (ox + S["D"] / 2 + 0.3, 0, 0), rotz=90)
    P.append(bx)
    for s in (-1, 1): P.append(cyl("BoxCable", 0.02, H - S["H"], (ox + 0.55, s * 0.35, S["H"] + (H - S["H"]) / 2), (0, 0, 0), MATS["black"], 12))
    # hatch light leaking in from the right wall
    P.append(area((ox + 3.4, 0.0, H - 0.3), (0, 0, 0), (1.0, 1.0), 30, (1, 0.95, 0.9), "Fill"))
    return P, (ox, L, Wd, H)

# ---------------------------------------------------------------- shots
def build_ext(c):
    mats(c)
    if c["kind"] == "stepvan": P, roof, xr, hw = stepvan(c)
    else: P, roof, xr, hw = boxtruck(c)
    P += hatch_parts(c, hw); P += roof_kit(c, roof, xr, hw)
    environment(c)
    world_hdri(1.0, math.radians(200)); sun(c["sun"], 4.5, (1.0, 0.84, 0.66), 1.2)
    return roof

def main(opt, views):
    c = CFG[opt]
    for v in views:
        reset(); s = bpy.context.scene
        if v in ("front", "rear"):
            roof = build_ext(c)
            if v == "front": camera((12.6, -9.0, 1.6), (3.6, 0, 2.15), lens=31, dof=14.5, fstop=8)
            else: camera((-5.2, -8.0, 6.6), (3.3, 0, 2.3), lens=30, dof=11.0, fstop=8)
        else:
            mats(c); P, (ox, L, Wd, H) = interior(c)
            world_color("#2a2420", 0.2)
            camera((ox + L - 0.2, -0.12, 1.58), (ox + 0.3, 0.05, 1.02), lens=18, dof=3.9, fstop=4)
        render("truck_%s_%s" % (opt, v), samples=int(os.environ.get("SAMPLES", "256")),
               res=tuple(int(x) for x in os.environ.get("RES", "1600x900").split("x")))

if __name__ == "__main__":
    argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
    opts = [a for a in argv if a in CFG] or list(CFG); views = [a for a in argv if a in ("front", "rear", "inside")] or ["front", "rear", "inside"]
    for o in opts: main(o, views)
