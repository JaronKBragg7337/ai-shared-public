# The black box printer, look C v2 "Smoked kiln" (picked by Jaron 11/29). Real-film rebuild.
#   blender -b --python box_c2.py -- [closed glow open]      -> sets/renders/boxC2_<state>.png
# Env: SAMPLES (default 384), RES (default 1000x1250).
# Also imported by truck_c2.py (build_box_c2, build_drone2) for the box mounted in the truck.
#
# What changed from v1: the "veins" were a voronoi crackle drawn ON the surface. Now the shell is a deep gloss
# black with a clear coat on top, and the light sits UNDER that coat: soft flowing lines (iso-lines of smooth
# noise, a sharp core plus a wide halo), brighter near the base, broken up so they fade in and out. The door is a
# real tambour (profiled slats in side tracks); "done" lights two seams where the door meets the frame (light
# leaking out of the gap, lighting the slat ends and the track). Door up: slats rolled into the head, matte
# ceramic-grey chamber, a lit print pad, a faint mist, and a more real quad drone.
import sys, os, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *

W, D, H = 1.25, 1.00, 1.85          # cabinet (metres)
TX, TY = 0.95, 0.965                # top scale (slight taper)
PLINTH = 0.05                       # recessed toe
HEAD = 0.30                         # head space the door rolls into
DW = 1.03                           # door opening width
DZ0 = PLINTH + 0.07                 # opening bottom
DH = H - DZ0 - HEAD                 # opening height
TEALG = "#3fd3c0"                   # the glow
SEAMC = "#a8fff2"

def taper_y(z):
    """front plane y at height z (front faces -Y)"""
    t = (z - PLINTH) / (H - PLINTH); return -D / 2 * (1 - (1 - TY) * t)

# ---------------------------------------------------------------- materials
def mat_shell(glow=0.0, name="KilnShell"):
    """deep gloss black under a clear coat; glow>0 = light under the coat (soft veins, brighter low)."""
    m = M(name); b = m.bsdf; oc = m.coords("Object")
    b.inputs["Base Color"].default_value = hexc("#030304"); b.inputs["Roughness"].default_value = 0.32
    b.inputs["Coat Weight"].default_value = 1.0; b.inputs["Coat IOR"].default_value = 1.55
    b.inputs["Coat Tint"].default_value = hexc("#b9c2c0")             # smoked
    # coat: near-mirror, a few faint smudges + dust specks (gloss black always shows them)
    sm = m.mrange(m.noise(m.scale_vec(oc, (3, 3, 3)), scale=1.0, detail=5, rough=0.6), 0.62, 0.78, 0.0, 1.0)
    vd = m.n("ShaderNodeTexVoronoi", Scale=260.0); m.link(oc, vd.inputs["Vector"])
    dust = m.math("MULTIPLY", m.mrange(vd.outputs["Distance"], 0.07, 0.03), m.mrange(m.noise(oc, scale=2, detail=2), 0.45, 0.7))
    m.link(m.math("ADD", 0.012, m.math("ADD", m.math("MULTIPLY", sm, 0.05), m.math("MULTIPLY", dust, 0.5))), b.inputs["Coat Roughness"])
    # very long, low waviness in the coat (real lacquer is never perfectly flat)
    m.link(m.bump(m.noise(oc, scale=0.9, detail=2), 0.012, 0.05), b.inputs["Coat Normal"])
    if glow > 0:
        vm = m.n("ShaderNodeVectorMath"); vm.operation = "ADD"
        wn = m.noise(oc, scale=0.8, detail=2, out="Color")
        wofs = m.n("ShaderNodeVectorMath"); wofs.operation = "MULTIPLY_ADD"
        m.link(wn, wofs.inputs[0]); wofs.inputs[1].default_value = (0.45, 0.45, 0.45); wofs.inputs[2].default_value = (-0.225, -0.225, -0.225)
        m.link(oc, vm.inputs[0]); m.link(wofs.outputs[0], vm.inputs[1]); p = vm.outputs[0]
        def vein(vec, sc, core_w, halo_w, ofs):
            vv = m.n("ShaderNodeVectorMath"); vv.operation = "ADD"; m.link(vec, vv.inputs[0]); vv.inputs[1].default_value = ofs
            n = m.noise(m.scale_vec(vv.outputs[0], sc), scale=1.0, detail=1.2, rough=0.45)
            v = m.math("ABSOLUTE", m.math("SUBTRACT", n, 0.5))
            core = m.mrange(v, 0.0, core_w, 1.0, 0.0)
            halo = m.math("POWER", m.mrange(v, 0.0, halo_w, 1.0, 0.0), 2.2)
            return core, halo
        c1, h1 = vein(p, (1.5, 1.5, 0.55), 0.009, 0.06, (0, 0, 0))
        c2, h2 = vein(p, (2.8, 2.8, 1.1), 0.006, 0.04, (7.3, 2.1, 5.7))
        mk1 = m.mrange(m.noise(m.scale_vec(oc, (0.9, 0.9, 0.6)), scale=1.0, detail=1), 0.36, 0.6, 0.0, 1.0)
        mk2 = m.mrange(m.noise(m.scale_vec(oc, (1.4, 1.4, 1.0)), scale=1.0, detail=1, ), 0.45, 0.65, 0.0, 1.0)
        sep = m.n("ShaderNodeSeparateXYZ"); m.link(oc, sep.inputs[0])
        grad = m.mrange(sep.outputs["Z"], 0.05, H, 1.0, 0.3)
        e1 = m.math("MULTIPLY", m.math("ADD", m.math("MULTIPLY", c1, 0.7), m.math("MULTIPLY", h1, 0.22)), mk1)
        e2 = m.math("MULTIPLY", m.math("ADD", m.math("MULTIPLY", c2, 0.35), m.math("MULTIPLY", h2, 0.1)), mk2)
        broad = m.math("MULTIPLY", m.mrange(m.noise(m.scale_vec(oc, (1.1, 1.1, 0.7)), scale=1.0, detail=2), 0.42, 0.72, 0.0, 1.0), 0.06)
        e = m.math("MULTIPLY", m.math("ADD", m.math("ADD", e1, e2), m.math("ADD", broad, 0.025)), grad)
        b.inputs["Emission Color"].default_value = hexc(TEALG)
        m.link(m.math("MULTIPLY", e, glow), b.inputs["Emission Strength"])
    return m.mat

def mat_slat(name="Slat"):
    m = M(name); b = m.bsdf; oc = m.coords("Object")
    b.inputs["Base Color"].default_value = hexc("#060607"); b.inputs["Roughness"].default_value = 0.4
    b.inputs["Coat Weight"].default_value = 0.6; b.inputs["Coat Roughness"].default_value = 0.2   # satin, not mirror
    m.link(m.bump(m.noise(m.scale_vec(oc, (1, 40, 40)), scale=4, detail=3), 0.02, 0.002), b.inputs["Normal"])
    return m.mat

def mat_chamber():
    m = M("ChamberCeramic"); b = m.bsdf; oc = m.coords("Object")
    n = m.noise(oc, scale=40, detail=6, rough=0.6)
    m.link(m.mix(m.mrange(n, 0.3, 0.7, 0, 1), hexc("#2a2b2b"), hexc("#353636")), b.inputs["Base Color"])
    b.inputs["Roughness"].default_value = 0.62
    m.link(m.bump(n, 0.08, 0.002), b.inputs["Normal"])
    return m.mat

def glow_mat(color, s, name="Glow"):
    return simple(name, "#050505", emit=color, emit_s=s, rough=0.6)

# ---------------------------------------------------------------- the drone (our own design)
def blade_mesh(name, R=0.1, root=0.013, pitch=0.11, mat=None, n=12):
    """one two-blade prop as a single mesh: lofted thin airfoil sections with twist, root at the hub."""
    bm = bmesh.new(); rings = []
    sec = [(1.0, 0.0), (0.6, 0.55), (0.0, 0.8), (-0.6, 0.5), (-1.0, 0.0), (-0.6, -0.15), (0.0, -0.2), (0.6, -0.12)]
    for side in (1, -1):
        rings = []
        for i in range(n):
            t = i / (n - 1); r = root + (R - root) * t
            chord = 0.016 + 0.012 * math.sin(math.pi * min(1, t * 1.6)) - 0.012 * t ** 2
            chord = max(0.006, chord); thick = 0.0022 * (1 - 0.6 * t)
            th = math.atan(pitch / (2 * math.pi * max(r, 0.02)))
            ring = []
            for (cx, cz) in sec:
                lx = cx * chord / 2; lz = cz * thick
                x = lx * math.cos(th) - lz * math.sin(th); z = lx * math.sin(th) + lz * math.cos(th)
                ring.append(bm.verts.new((side * r, side * x, z)))
            rings.append(ring)
        for a, bb in zip(rings[:-1], rings[1:]):
            for k in range(len(sec)):
                bm.faces.new((a[k], a[(k + 1) % len(sec)], bb[(k + 1) % len(sec)], bb[k]))
        bm.faces.new(rings[-1][::-1]); bm.faces.new(rings[0])
    o = mesh_from_bm(bm, name, mat, smooth=True); return o

def build_drone2(loc, s=1.0, rotz=0.0, name="Quad2"):
    """camera quad, ~0.42 m motor to motor (diagonal) at s=1. Cream shell, teal line, carbon arms."""
    root = empty(name, loc); root.rotation_euler[2] = math.radians(rotz); root.scale = (s, s, s); K = []
    shell = M("DShell"); sb = shell.bsdf; soc = shell.coords("Object")
    sb.inputs["Base Color"].default_value = hexc("#e6e0cf"); sb.inputs["Roughness"].default_value = 0.42
    sb.inputs["Coat Weight"].default_value = 0.25; sb.inputs["Coat Roughness"].default_value = 0.2
    shell.link(shell.bump(shell.noise(soc, scale=900, detail=2), 0.05, 0.0005), sb.inputs["Normal"]); shell = shell.mat
    dark = simple("DDark", "#1a1b1d", rough=0.45)
    carbon = M("DCarbon"); cb = carbon.bsdf; cb.inputs["Roughness"].default_value = 0.28; cb.inputs["Coat Weight"].default_value = 0.6
    ch = carbon.n("ShaderNodeTexChecker", Scale=900.0); carbon.link(carbon.coords("Object"), ch.inputs["Vector"])
    ch.inputs["Color1"].default_value = hexc("#121315"); ch.inputs["Color2"].default_value = hexc("#202226")
    carbon.link(ch.outputs["Color"], cb.inputs["Base Color"]); carbon = carbon.mat
    bell = simple("DBell", "#2c2a27", rough=0.25, metal=1.0)
    stator = simple("DStator", "#8a6b3a", rough=0.3, metal=1.0)
    teal = simple("DTeal", TEAL, rough=0.35, coat=0.4)
    prop = simple("DProp", "#141416", rough=0.35, coat=0.3)
    lens = glass("DLens", "#0a1018", 0.02)
    rubber_ = simple("DRub", "#0e0e0e", rough=0.8)
    # body: lower hull + top cover + nose sensor window + battery
    K.append(box("D_hull", (0.21, 0.115, 0.045), (0, 0, 0.075), shell, bevel=0.02, segs=5))
    K.append(box("D_top", (0.17, 0.095, 0.03), (-0.008, 0, 0.105), shell, bevel=0.013, segs=4))
    K.append(box("D_line", (0.212, 0.117, 0.004), (0, 0, 0.084), teal, bevel=0.002))
    K.append(box("D_nose", (0.02, 0.07, 0.022), (0.1, 0, 0.08), simple("DSensor", "#050608", rough=0.05, coat=1.0), bevel=0.008))
    K.append(box("D_batt", (0.1, 0.075, 0.028), (-0.035, 0, 0.128), dark, bevel=0.008))
    for k in range(5): K.append(box("D_grip", (0.004, 0.077, 0.004), (-0.07 + k * 0.012, 0, 0.142), dark))
    for sy in (-1, 1):
        for k in range(4): K.append(box("D_vent", (0.024, 0.002, 0.003), (-0.03 + k * 0.028 * 0 + 0.0, sy * 0.058, 0.068 + k * 0.007), dark))
    # arms, motors, props, legs
    for k in range(4):
        a = math.radians(45 + 90 * k); ca, sa = math.cos(a), math.sin(a); R0, R1 = 0.06, 0.15
        mid = ((R0 + R1) / 2 * ca, (R0 + R1) / 2 * sa, 0.078)
        arm = cyl("D_arm%d" % k, 0.0085, R1 - R0, mid, (0, 90, math.degrees(a)), carbon, 16, r2=0.0068); K.append(arm)
        mx, my = ca * R1, sa * R1
        K.append(cyl("D_mount%d" % k, 0.016, 0.01, (mx, my, 0.078), mat=shell, verts=32))
        K.append(cyl("D_stator%d" % k, 0.0145, 0.008, (mx, my, 0.088), mat=stator, verts=32))
        K.append(cyl("D_bell%d" % k, 0.0155, 0.014, (mx, my, 0.099), mat=bell, verts=40, bevel=0.002))
        K.append(cyl("D_shaft%d" % k, 0.004, 0.012, (mx, my, 0.111), mat=bell, verts=12))
        pr = blade_mesh("D_prop%d" % k, 0.1, 0.012, 0.11 if k % 2 else -0.11, prop)
        pr.location = (mx, my, 0.114); pr.rotation_euler[2] = math.radians(25 + 47 * k); K.append(pr)
        K.append(cyl("D_hubc%d" % k, 0.008, 0.008, (mx, my, 0.117), mat=bell, verts=16))
        K.append(cyl("D_leg%d" % k, 0.0045, 0.07, (mx * 0.92, my * 0.92, 0.04), mat=carbon, verts=12))
        K.append(sphere("D_foot%d" % k, 0.008, (mx * 0.92, my * 0.92, 0.006), rubber_, 12, (1, 1, 0.7)))
        c = "#f4f4f0" if k in (0, 3) else "#e0453a"
        K.append(sphere("D_led%d" % k, 0.004, (mx * 0.8, my * 0.8, 0.07), simple("DLed%d" % k, c, emit=c, emit_s=6), 10))
    # gimbal + camera under the nose
    K.append(box("D_yoke", (0.012, 0.05, 0.03), (0.085, 0, 0.045), dark, bevel=0.004))
    K.append(sphere("D_cam", 0.019, (0.095, 0, 0.032), dark, 24))
    K.append(cyl("D_lens", 0.011, 0.01, (0.113, 0, 0.032), (0, 90, 0), lens, verts=32))
    for sy in (-1, 1): K.append(cyl("D_ant", 0.0025, 0.05, (-0.1, sy * 0.04, 0.09), (0, -60, 0), dark, 8))
    parent(K, root); return root

# ---------------------------------------------------------------- the box
def slat_profile_obj(name, w, p, mat):
    """one tambour slat (extruded along X): shallow convex face, hinge lip behind."""
    pts = [(0.0, 0.0012), (-0.002, 0.004), (-0.003, p * 0.5), (-0.002, p - 0.004), (0.0, p - 0.0012),
           (0.006, p - 0.0015), (0.01, p - 0.006), (0.01, 0.006), (0.006, 0.0015)]
    bm = bmesh.new(); vs = [bm.verts.new((-w / 2, y, z)) for y, z in pts]
    f = bm.faces.new(vs); r = bmesh.ops.extrude_face_region(bm, geom=[f])
    nv = [g for g in r["geom"] if isinstance(g, bmesh.types.BMVert)]
    bmesh.ops.translate(bm, verts=nv, vec=(w, 0, 0)); bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    o = mesh_from_bm(bm, name, mat, smooth=True)
    for poly in o.data.polygons:
        if abs(poly.normal.x) > 0.9: poly.use_smooth = False
    return o

def build_box_c2(state, origin=(0, 0, 0), rotz=0.0, glow=None, name="BoxC2"):
    """state: closed | glow | open. Front faces -Y. Origin at floor centre."""
    glow_on = state in ("glow", "open"); gs = (1.6 if glow is None else glow) if glow_on else 0.0
    root = empty(name, origin); root.rotation_euler[2] = math.radians(rotz); K = []
    shellm = mat_shell(gs); slatm = mat_slat()
    trackm = simple("TrackM", "#0b0b0c", rough=0.45, metal=0.7)
    # ---- shell: tapered rounded block, then the chamber cut
    bm = bmesh.new(); bmesh.ops.create_cube(bm, size=1.0)
    for v in bm.verts:
        up = v.co.z > 0
        v.co = Vector((v.co.x * W * (TX if up else 1.0), v.co.y * D * (TY if up else 1.0), PLINTH + (v.co.z + 0.5) * (H - PLINTH)))
    bmesh.ops.bevel(bm, geom=list(bm.edges) + list(bm.verts), offset=0.03, segments=6, profile=0.5, affect="EDGES")
    shell = mesh_from_bm(bm, "KilnShell", shellm)
    cut = box("ChamberCut", (DW, D, DH), (0, -0.5 * D - 0.02 + D / 2 - 0.06, DZ0 + DH / 2), mat_chamber())
    m = shell.modifiers.new("Bool", "BOOLEAN"); m.object = cut; m.operation = "DIFFERENCE"; m.solver = "EXACT"; m.material_mode = "TRANSFER"
    bpy.context.view_layer.objects.active = shell; bpy.ops.object.modifier_apply(modifier="Bool"); bpy.data.objects.remove(cut)
    bv = shell.modifiers.new("Bevel", "BEVEL"); bv.width = 0.004; bv.segments = 2; bv.limit_method = "ANGLE"; bv.angle_limit = math.radians(35)
    for p in shell.data.polygons: p.use_smooth = True
    shell.modifiers.new("WN", "WEIGHTED_NORMAL").keep_sharp = True
    K.append(shell)
    K.append(box("Toe", (W - 0.08, D - 0.08, PLINTH + 0.01), (0, 0, PLINTH / 2), simple("ToeM", "#020202", rough=0.7)))
    # ---- the tambour door, leaning with the front face
    lean = math.atan((taper_y(DZ0 + DH) - taper_y(DZ0)) / DH)
    dp = empty("DoorPivot", (0, taper_y(DZ0) + 0.03, DZ0)); dp.rotation_euler[0] = -lean; K.append(dp)
    gap = 0.007; sw = DW - 2 * gap; pitch = 0.056
    nsl = int(DH // pitch); vis = nsl if state != "open" else 2
    z0 = (DH - vis * pitch) if state == "open" else 0.0
    sl = slat_profile_obj("Slats", sw, pitch, slatm); sl.location = (0, 0, z0 + 0.03); array_lin(sl, vis if state == "open" else nsl + 1, (0, 0, pitch))
    sl.parent = dp
    bar = box("DoorBar", (sw, 0.03, 0.03), (0, 0.004, z0 + 0.015), simple("BarM", "#0a0a0b", rough=0.35, metal=0.8), bevel=0.006)
    seal = box("DoorSeal", (sw - 0.01, 0.018, 0.008), (0, 0.004, z0 - 0.002 if state != "open" else z0 - 0.002), simple("SealM", "#070707", rough=0.85), bevel=0.003)
    bar.parent = dp; seal.parent = dp
    # side tracks (U channel behind the gap) + the lit seams inside the gap
    for sx in (-1, 1):
        xe = sx * (DW / 2)
        tr = box("Track", (0.024, 0.032, DH), (xe - sx * 0.006, 0.034, DH / 2), trackm); tr.parent = dp
        sm = glow_mat(SEAMC, 80.0 if glow_on else 0.0, "SeamGlow")
        se = box("Seam", (0.0055, 0.004, DH - 0.02), (xe - sx * 0.0035, 0.006, DH / 2), sm if glow_on else simple("SeamOff", "#020202", rough=0.8)); se.parent = dp
        K += [tr, se]
    K += [sl, bar, seal]
    # ---- status light on the head (amber-white dot while printing, teal when done)
    zled = H - 0.1; yled = taper_y(zled) - 0.002
    K.append(cyl("StatusRing", 0.011, 0.004, (W * TX / 2 - 0.11, yled, zled), (90, 0, 0), simple("LedRing", "#1a1a1a", rough=0.3, metal=1.0), 32))
    K.append(cyl("StatusLed", 0.0065, 0.005, (W * TX / 2 - 0.11, yled - 0.001, zled), (90, 0, 0),
                 simple("LedC", TEALG if glow_on else "#f0c36b", emit=TEALG if glow_on else "#f0c36b", emit_s=30 if glow_on else 4), 24))
    # ---- back: service panel, vent slots, two cable glands with cables going down
    yb = D / 2 - 0.004
    K.append(box("SvcPanel", (0.5, 0.006, 0.36), (0, yb + 0.002, 0.5), simple("SvcM", "#08080a", rough=0.5, metal=0.5), bevel=0.004))
    for k in range(12): K.append(box("Vent", (0.36, 0.008, 0.007), (0, yb + 0.004, 0.36 + k * 0.024), simple("VentIn", "#010101", rough=0.9)))
    for k, xx in enumerate((-0.14, 0.14)):
        K.append(cyl("Gland", 0.022, 0.03, (xx, yb + 0.015, 0.25), (90, 0, 0), simple("GlandM", "#111111", rough=0.4), 24))
    # ---- chamber inside (seen when the door is up)
    if state == "open":
        cy = -D / 2 + 0.06 + (D - 0.12) / 2 - 0.04
        K.append(box("Diffuser", (DW - 0.12, D - 0.3, 0.012), (0, cy, DZ0 + DH - 0.012), glow_mat("#eafffb", 5.0, "DiffuserM"), bevel=0.004))
        K.append(box("DiffFrame", (DW - 0.08, D - 0.26, 0.01), (0, cy, DZ0 + DH - 0.004), trackm))
        ped = lathe("Pad", [(0.0, 0.0), (0.33, 0.0), (0.335, 0.006), (0.335, 0.05), (0.325, 0.058), (0.30, 0.058), (0.0, 0.058)],
                    (0, cy, DZ0), (0, 0, 0), None, 96)
        alu = M("PadAlu"); ab = alu.bsdf; ab.inputs["Metallic"].default_value = 1.0; ab.inputs["Base Color"].default_value = hexc("#b9b8b4")
        aoc = alu.coords("Object"); vl = alu.n("ShaderNodeVectorMath"); vl.operation = "LENGTH"; alu.link(aoc, vl.inputs[0])
        alu.link(alu.bump(alu.math("SINE", alu.math("MULTIPLY", vl.outputs["Value"], 3000.0)), 0.04, 0.0003), ab.inputs["Normal"])
        ab.inputs["Roughness"].default_value = 0.28; ped.data.materials.append(alu.mat); K.append(ped)
        K.append(cyl("PadTop", 0.295, 0.004, (0, cy, DZ0 + 0.059), mat=glow_mat("#e8fffa", 2.2, "PadTopM"), verts=96))
        K.append(cyl("PadRing", 0.305, 0.003, (0, cy, DZ0 + 0.0595), mat=glow_mat(TEALG, 14, "PadRingM"), verts=96, r2=0.305))
        K.append(cyl("PadRingIn", 0.296, 0.0035, (0, cy, DZ0 + 0.0596), mat=simple("PadRingGap", "#1a1a1a", rough=0.5), verts=96))
        hz = box("Mist", (DW - 0.04, D - 0.2, DH - 0.04), (0, cy, DZ0 + DH / 2), None)
        hm = M("MistM"); hm.N.remove(hm.bsdf); pv = hm.n("ShaderNodeVolumePrincipled", Density=0.06, Anisotropy=0.35)
        pv.inputs["Color"].default_value = hexc("#bff5ee"); hm.link(pv.outputs[0], hm.out.inputs["Volume"]); hz.data.materials.append(hm.mat); K.append(hz)
        K.append(build_drone2((0, cy, DZ0 + 0.063), 1.55, -25))
        K.append(area((0, cy, DZ0 + DH - 0.03), (0, 0, 0), (DW - 0.2, D - 0.4), 22, (0.9, 1.0, 0.98), "ChamberKey"))
    parent([k for k in K if k.parent is None], root); return root

# ---------------------------------------------------------------- product studio for the sheet
def studio(level):
    """dark warm cyclorama + polished concrete floor; level 1 = lit (closed), ~0.15 = glow shots."""
    fl = M("PolishedConcrete"); fb = fl.bsdf; oc = fl.coords("Object")
    n1 = fl.noise(oc, scale=0.5, detail=8); n2 = fl.noise(oc, scale=9, detail=8, rough=0.65)
    vo = fl.n("ShaderNodeTexVoronoi", Scale=90.0); fl.link(oc, vo.inputs["Vector"])
    agg = fl.mrange(vo.outputs["Distance"], 0.0, 0.25, 1.0, 0.0)
    c = fl.ramp(fl.math("ADD", fl.math("MULTIPLY", n1, 0.6), fl.math("MULTIPLY", n2, 0.4)), [(0.3, hexc("#3a3631")), (0.55, hexc("#4c4740")), (0.8, hexc("#5d574e"))])
    c = fl.mix(fl.math("MULTIPLY", agg, 0.25), c, hexc("#6e685e"))
    fl.link(c, fb.inputs["Base Color"]); fl.link(fl.mrange(n2, 0.3, 0.7, 0.18, 0.38), fb.inputs["Roughness"])
    fl.link(fl.bump(n2, 0.04, 0.003), fb.inputs["Normal"])
    box("Floor", (40, 40, 0.02), (0, 0, -0.01), fl.mat)
    # cyc wall with a cove
    cv = bmesh.new()
    pts = [(3.0, 8.0), (3.0, 1.0)] + [(2.0 + math.cos(math.radians(t)), 1.0 - math.sin(math.radians(t))) for t in range(10, 91, 10)]
    vs = []
    for x in (-20, 20):
        vs.append([cv.verts.new((x, y, z)) for y, z in pts])
    for i in range(len(pts) - 1): cv.faces.new((vs[0][i], vs[0][i + 1], vs[1][i + 1], vs[1][i]))
    mesh_from_bm(cv, "Cyc", simple("CycM", "#1f1914", rough=0.85), smooth=True)
    world_color("#16110d", 0.12 * level + 0.02)
    k = level
    area((-2.6, -2.4, 3.0), (52, 0, -48), (2.4, 1.6), 700 * k, (1, 0.94, 0.86), "Key")            # big soft key
    area((2.4, 0.9, 2.2), (70, 0, 115), (0.35, 2.6), 520 * k, (0.86, 0.92, 1.0), "StripR")       # strip rim (long edge highlight)
    area((-1.6, 1.4, 2.4), (65, 0, -130), (0.35, 2.6), 300 * k, (1, 0.95, 0.9), "StripL")
    area((0.2, -0.4, 3.6), (0, 0, 0), (1.6, 0.4), 260 * k, (1, 0.97, 0.92), "Top")               # top strip (reads on the lid)
    area((2.2, -3.2, 0.9), (88, 0, 34), (2.5, 1.2), 70 * k, (1, 1, 1), "Fill")

def shoot(state):
    reset(); s = bpy.context.scene
    rx, ry = (int(v) for v in os.environ.get("RES", "1000x1250").split("x")); s.render.resolution_x, s.render.resolution_y = rx, ry
    s.cycles.volume_step_rate = 2.0
    studio(1.0 if state == "closed" else 0.07 if state == "glow" else 0.06)
    build_box_c2(state)
    if state == "open": camera((0.45, -3.4, 1.0), (0.0, 0, 0.78), lens=48, dof=3.3, fstop=4.5)
    else: camera((1.75, -3.55, 1.3), (0.02, 0, 0.9), lens=45, dof=3.95, fstop=5.6)
    return render("boxC2_%s" % state, samples=int(os.environ.get("SAMPLES", "384")))

if __name__ == "__main__":
    argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
    states = [a for a in argv if a in ("closed", "glow", "open")] or ["closed", "glow", "open"]
    for sv in states: shoot(sv)
