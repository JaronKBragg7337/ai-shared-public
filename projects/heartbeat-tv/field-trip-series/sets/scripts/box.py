# The black box printer - 3 looks x (closed / glowing "done" / door rolled up with the printed quad inside).
#   blender -b --python box.py -- [A B C] [closed glow open]      -> sets/renders/box_<S>_<state>.png
# Also imported by truck.py (build_box, build_drone) for the truck's control room.
import sys, os, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *

STYLES = {
    # A: plain monolith, satin black, seam glow (amber) + a light line across the top
    "A": dict(W=1.30, D=1.00, H=1.80, glow=AMBER, label="Monolith"),
    # B: black powder-coated steel cabinet, round corner posts, roll housing drum, vents + under-glow (cream white)
    "B": dict(W=1.40, D=1.05, H=1.75, glow="#fff1d6", label="Workshop cabinet"),
    # C: deep gloss black, slightly tapered; the whole shell glows faintly through a hidden hex pattern (teal)
    "C": dict(W=1.25, D=1.00, H=1.85, glow="#5fd6c6", label="Smoked kiln"),
}

# ---------------------------------------------------------------- materials
def mat_black(style, glow_on):
    m = M("Black_" + style); b = m.bsdf; oc = m.coords("Object")
    if style == "A":
        b.inputs["Base Color"].default_value = hexc("#0b0b0c"); b.inputs["Roughness"].default_value = 0.42
        b.inputs["Coat Weight"].default_value = 0.15; b.inputs["Coat Roughness"].default_value = 0.35
        n = m.noise(oc, scale=60, detail=3); m.link(m.mrange(n, 0.3, 0.7, 0.36, 0.5), b.inputs["Roughness"])
        sm = m.mrange(m.noise(oc, scale=4, detail=5), 0.6, 0.8, 0, 0.3)  # faint fingerprints / smudges
        m.link(m.mix(sm, hexc("#0b0b0c"), hexc("#17171a")), b.inputs["Base Color"])
    elif style == "B":
        b.inputs["Base Color"].default_value = hexc("#101011"); b.inputs["Roughness"].default_value = 0.55
        pc = m.noise(oc, scale=900, detail=1)    # powder-coat orange peel
        m.link(m.bump(pc, 0.12, 0.002), b.inputs["Normal"])
        sc = m.n("ShaderNodeTexVoronoi", Scale=14.0); sc.feature = "DISTANCE_TO_EDGE"; m.link(m.scale_vec(oc, (1, 1, 7)), sc.inputs["Vector"])
        scr = m.math("MULTIPLY", m.mrange(sc.outputs["Distance"], 0.003, 0.0), m.mrange(m.noise(oc, scale=3), 0.5, 0.62))
        m.link(m.mix(scr, hexc("#101011"), hexc("#4a4844")), b.inputs["Base Color"])
    else:
        b.inputs["Base Color"].default_value = hexc("#050506"); b.inputs["Roughness"].default_value = 0.25
        b.inputs["Coat Weight"].default_value = 1.0; b.inputs["Coat Roughness"].default_value = 0.04
        vo = m.n("ShaderNodeTexVoronoi", Scale=7.0, Randomness=0.9); vo.feature = "DISTANCE_TO_EDGE"; m.link(oc, vo.inputs["Vector"])
        cell = m.mrange(vo.outputs["Distance"], 0.003, 0.012)        # 1 inside a cell, 0 on the hex-ish line
        if glow_on:
            pulse = m.mrange(m.noise(oc, scale=1.2, detail=2), 0.3, 0.7, 0.4, 1.0)
            m.link(m.math("MULTIPLY", m.math("MULTIPLY", m.math("SUBTRACT", 1.0, cell), pulse), 1.6), b.inputs["Emission Strength"])
            b.inputs["Emission Color"].default_value = hexc(STYLES["C"]["glow"])
        m.link(m.bump(cell, 0.03, 0.001), b.inputs["Normal"])
    return m.mat

def mat_glow(color, strength):
    return simple("Glow", "#030303", emit=color, emit_s=strength, rough=0.9, spec=0.1)

def mat_chamber():
    m = M("Chamber"); b = m.bsdf; oc = m.coords("Object")
    b.inputs["Roughness"].default_value = 0.5
    m.link(m.mix(m.mrange(m.noise(oc, scale=30, detail=4), 0.4, 0.8, 0, 0.25), hexc("#8f8a80"), hexc("#6e6a62")), b.inputs["Base Color"])
    return m.mat

# ---------------------------------------------------------------- the printed quad
def build_drone(loc, s=1.0, rotz=0.0, name="Quad"):
    root = empty(name, loc); root.rotation_euler[2] = math.radians(rotz); root.scale = (s, s, s); kids = []
    shell = simple("DroneShell", PAPER, rough=0.35, coat=0.4)
    carbon = M("Carbon"); cb = carbon.bsdf; cb.inputs["Base Color"].default_value = hexc("#141416"); cb.inputs["Roughness"].default_value = 0.35
    wv = carbon.n("ShaderNodeTexWave", Scale=180.0); carbon.link(carbon.coords("Object"), wv.inputs["Vector"])
    carbon.link(carbon.mix(wv.outputs["Factor"], hexc("#141416"), hexc("#26272a")), cb.inputs["Base Color"]); carbon = carbon.mat
    motor = simple("Motor", "#9a7a3c", rough=0.3, metal=1.0)
    teal = simple("TealTrim", TEAL, rough=0.4)
    prop = simple("Prop", "#1a1a1c", rough=0.3)
    lens = glass("Lens", "#101820", 0.05)
    kids.append(box("D_body", (0.17, 0.11, 0.045), (0, 0, 0.065), shell, bevel=0.018, segs=4))
    kids.append(box("D_batt", (0.11, 0.07, 0.03), (-0.01, 0, 0.1), carbon, bevel=0.008))
    kids.append(box("D_stripe", (0.171, 0.02, 0.046), (0, 0, 0.065), teal, bevel=0.005))
    for k in range(4):
        a = math.radians(45 + 90 * k); ca, sa = math.cos(a), math.sin(a); r = 0.16
        kids.append(box("D_arm%d" % k, (0.16, 0.022, 0.012), (ca * r / 2 + ca * 0.04, sa * r / 2 + sa * 0.04, 0.062), carbon, bevel=0.004, rot=(0, 0, math.degrees(a))))
        mx, my = ca * (r + 0.03), sa * (r + 0.03)
        kids.append(cyl("D_mot%d" % k, 0.019, 0.026, (mx, my, 0.08), mat=motor, verts=32))
        kids.append(cyl("D_bell%d" % k, 0.006, 0.012, (mx, my, 0.098), mat=motor, verts=16))
        pr = box("D_prop%d" % k, (0.135, 0.016, 0.003), (mx, my, 0.103), prop, bevel=0.0015, rot=(0, 3 if k % 2 else -3, 20 + 55 * k))
        kids.append(pr)
        kids.append(cyl("D_leg%d" % k, 0.004, 0.06, (mx * 0.75, my * 0.75, 0.03), mat=carbon, verts=12))
    kids.append(sphere("D_cam", 0.022, (0.085, 0, 0.04), carbon))
    kids.append(cyl("D_lens", 0.012, 0.01, (0.104, 0, 0.04), (0, 90, 0), lens, verts=24))
    for k, c in enumerate(("#ffffff", "#e0564a")):
        kids.append(sphere("D_led%d" % k, 0.004, (-0.086, 0.03 if k else -0.03, 0.07), simple("Led%d" % k, c, emit=c, emit_s=8)))
    parent(kids, root); return root

# ---------------------------------------------------------------- the box
def slat_door(name, w, h, y, z0, mat, pitch=0.075, rib=False):
    """garage-style roll-up door: n horizontal slats with rounded faces, one object (array)."""
    n = max(1, int(round(h / pitch))); pitch = h / n
    o = box(name, (w, 0.03, pitch * 0.93), (0, y, z0 + pitch / 2), mat, bevel=0.012 if not rib else 0.006, segs=3)
    array_lin(o, n, (0, 0, pitch)); return o

def build_box(style, state, origin=(0, 0, 0), rotz=0.0):
    """state: closed | glow | open. Front faces -Y. Returns root empty."""
    S = STYLES[style]; W, D, H = S["W"], S["D"], S["H"]; glow_on = state in ("glow", "open")
    root = empty("Box_" + style, origin); root.rotation_euler[2] = math.radians(rotz); kids = []
    blk = mat_black(style, glow_on); gl = mat_glow(S["glow"], 140.0 if glow_on else 0.0)
    fr = 0.07 if style != "B" else 0.10           # frame around the door
    plinth = 0.06 if style == "A" else 0.12 if style == "B" else 0.04
    head = 0.26 if style != "C" else 0.30         # head space for the rolled door
    dw = W - 2 * fr; dz0 = plinth + 0.05; dh = H - dz0 - head
    # ---- shell with chamber
    if style == "C":
        bm = bmesh.new(); bmesh.ops.create_cube(bm, size=1.0)
        for v in bm.verts:
            t = 0.94 if v.co.z > 0 else 1.0
            v.co = Vector((v.co.x * W * t, v.co.y * D * t, v.co.z * (H - plinth) + (H - plinth) / 2 + plinth))
        shell = mesh_from_bm(bm, "BoxShell", blk)
    else:
        shell = box("BoxShell", (W, D, H - plinth), (0, 0, plinth + (H - plinth) / 2), blk)
    cut = box("ChamberCut", (dw, D - 0.12, dh), (0, -0.07, dz0 + dh / 2), mat_chamber())
    m = shell.modifiers.new("Bool", "BOOLEAN"); m.object = cut; m.operation = "DIFFERENCE"; m.solver = "EXACT"; m.material_mode = "TRANSFER"
    bpy.context.view_layer.objects.active = shell; bpy.ops.object.modifier_apply(modifier="Bool"); bpy.data.objects.remove(cut)
    add_bevel(shell, 0.025 if style != "B" else 0.012, 4, 50); kids.append(shell)
    fy = -D / 2   # front plane y
    # ---- plinth / feet
    if style == "A":
        kids.append(box("Plinth", (W - 0.1, D - 0.1, plinth), (0, 0, plinth / 2), simple("PlinthM", "#050505", rough=0.8)))
    elif style == "B":
        for sx in (-1, 1):
            for sy in (-1, 1):
                kids.append(cyl("Foot", 0.04, plinth, (sx * (W / 2 - 0.08), sy * (D / 2 - 0.08), plinth / 2), mat=brushed("FootM", "#8a8780"), verts=24))
        for sx in (-1, 1):
            for sy in (-1, 1):
                kids.append(cyl("Post", 0.045, H - plinth, (sx * (W / 2 - 0.01), sy * (D / 2 - 0.01), plinth + (H - plinth) / 2), mat=blk, verts=32))
        kids.append(cyl("Drum", 0.13, W - 0.04, (0, fy - 0.03, H - head / 2 - 0.02), (0, 90, 0), blk, verts=48))
        for k in range(9):   # side vents
            for sx in (-1, 1):
                kids.append(box("Vent", (0.012, 0.42, 0.018), (sx * (W / 2 + 0.002), 0.05, 0.5 + k * 0.06), gl if glow_on else simple("VentDark", "#020202", rough=0.9)))
        kids.append(box("Kick", (W - 0.1, D - 0.1, 0.02), (0, 0, plinth - 0.01), simple("Kick", "#060606", rough=0.8)))
    else:
        kids.append(box("Plinth", (W - 0.06, D - 0.06, plinth), (0, 0, plinth / 2), simple("PlinthM", "#030303", rough=0.6)))
    # ---- door (slats) : closed = fills opening; open = rolled into the head, last 2 slats + bottom bar showing
    slat_mat = blk
    dy = fy + 0.035
    if state == "open":
        vis = 0.11
        door = slat_door("Door", dw - 0.035, vis, dy, dz0 + dh - vis, slat_mat, rib=(style == "B"))
        bar = box("DoorBar", (dw - 0.01, 0.045, 0.035), (0, dy, dz0 + dh - vis - 0.017), brushed("Bar", "#3a3a3c", 0.4) if style == "B" else blk, bevel=0.008)
    else:
        door = slat_door("Door", dw - 0.035, dh, dy, dz0, slat_mat, rib=(style == "B"))
        bar = box("DoorBar", (dw - 0.01, 0.045, 0.035), (0, dy, dz0 + 0.017), brushed("Bar", "#3a3a3c", 0.4) if style == "B" else blk, bevel=0.008)
    kids += [door, bar]
    # side guide tracks (real roll-up doors run in channels) - also hide the chamber walls in the gap
    trk = simple("Track", "#0a0a0b", rough=0.5, metal=0.6)
    for sx in (-1, 1):
        kids.append(box("Track", (0.03, 0.06, dh + 0.02), (sx * (dw / 2 - 0.012), dy, dz0 + dh / 2), trk))
    kids.append(box("Lintel", (dw, 0.06, 0.03), (0, dy, dz0 + dh), trk))
    # ---- glow: a thin light-pipe line inlaid in the front face (dark glass when off)
    def ring(margin, t, sides=("t", "b", "l", "r")):
        x0, x1, z0, z1 = -dw / 2 - margin, dw / 2 + margin, dz0 - margin, dz0 + dh + margin
        for sd in sides:
            if sd in "tb": kids.append(box("Seam", (x1 - x0 + t, 0.006, t), (0, fy - 0.001, z1 if sd == "t" else z0), gl))
            else: kids.append(box("Seam", (t, 0.006, z1 - z0 + t), (x0 if sd == "l" else x1, fy - 0.001, (z0 + z1) / 2), gl))
    if style == "A":
        ring(0.022, 0.008)
        kids.append(box("TopLine", (W * 0.7, 0.004, 0.012), (0, fy - 0.001, H - 0.11), gl))
    if style == "B":
        kids.append(box("Band", (W - 0.04, 0.006, 0.02), (0, fy - 0.16, H - head / 2 - 0.02), gl))
    if style == "C":
        ring(0.02, 0.006, ("l", "r"))
    # status led (dim when printing)
    led = simple("Status", S["glow"], emit=S["glow"], emit_s=(25 if glow_on else 2.5))
    kids.append(cyl("StatusLed", 0.012, 0.006, (W / 2 - 0.12, fy - 0.003, H - 0.08), (90, 0, 0), led, verts=24))
    # ---- inside: pedestal + printed quad + chamber light
    if state == "open":
        kids.append(cyl("Pedestal", 0.36, 0.06, (0, -0.05, dz0 + 0.03), mat=simple("Ped", "#c9c3b5", rough=0.45), verts=64, bevel=0.01))
        kids.append(cyl("PedRing", 0.362, 0.008, (0, -0.05, dz0 + 0.056), mat=mat_glow(S["glow"], 12), verts=64))
        hz = box("Haze", (dw - 0.06, D - 0.2, dh - 0.04), (0, -0.07, dz0 + dh / 2), None)
        hm = M("HazeM"); hm.N.remove(hm.bsdf); pv = hm.n("ShaderNodeVolumePrincipled", Density=0.35)
        pv.inputs["Color"].default_value = hexc(S["glow"]); hm.link(pv.outputs[0], hm.out.inputs["Volume"]); hz.data.materials.append(hm.mat); kids.append(hz)
        q = build_drone((0, -0.05, dz0 + 0.06), 1.7, -20); kids.append(q)
        L1 = area((0, -0.05, dz0 + dh - 0.03), (0, 0, 0), (dw * 0.8, 0.5), 14, (1, 0.96, 0.9), "ChamberLight"); kids.append(L1)
        L2 = area((0, fy - 0.5, dz0 + 0.3), (100, 0, 0), (dw, 0.3), 5, hexc(S["glow"])[:3], "Spill"); kids.append(L2)
    elif state == "glow":
        if style == "B":
            kids.append(area((0, 0, 0.03), (180, 0, 0), (W - 0.2, D - 0.2), 90, hexc(S["glow"])[:3], "UnderGlow"))
        kids.append(area((0, fy - 0.08, 0.25), (95, 0, 0), (dw, 0.2), 10 if style == "A" else 6, hexc(S["glow"])[:3], "Spill"))
    parent(kids, root); return root

# ---------------------------------------------------------------- studio for the box sheets
def concrete(name="Concrete"):
    m = M(name); b = m.bsdf; oc = m.coords("Object")
    n1 = m.noise(oc, scale=0.6, detail=8); n2 = m.noise(oc, scale=14, detail=6)
    c = m.ramp(m.math("ADD", m.math("MULTIPLY", n1, 0.7), m.math("MULTIPLY", n2, 0.3)),
               [(0.3, hexc("#4b4741")), (0.55, hexc("#6b665d")), (0.8, hexc("#837d72"))])
    st = m.mrange(m.noise(oc, scale=1.5, detail=5), 0.62, 0.72, 0, 0.6)
    c = m.mix(st, c, hexc("#2c2a26"))
    m.link(c, b.inputs["Base Color"])
    m.link(m.mrange(n2, 0.2, 0.8, 0.45, 0.8), b.inputs["Roughness"])
    m.link(m.bump(n2, 0.15, 0.005), b.inputs["Normal"])
    return m.mat

def studio(dark):
    fl = box("Floor", (30, 30, 0.02), (0, 0, -0.01), concrete())
    wall = box("Wall", (30, 0.1, 8), (0, 3.2, 4), simple("WallM", WARMDARK, rough=0.9))
    world_color(WARMDARK, 0.15 if dark else 0.35)
    k = 1.0 if not dark else 0.18
    area((-2.4, -2.6, 3.2), (55, 0, -40), (2.5, 2.5), 900 * k, (1, 0.93, 0.84), "Key")
    area((2.8, 1.5, 2.6), (65, 0, 130), (1.2, 2.5), 500 * k, (0.85, 0.9, 1.0), "Rim")
    area((2.5, -3.0, 1.0), (85, 0, 40), (3, 1.5), 140 * k, (1, 1, 1), "Fill")

def shoot(style, state):
    reset(); s = bpy.context.scene; s.render.resolution_x, s.render.resolution_y = 1000, 1250
    studio(dark=(state != "closed"))
    build_box(style, state)
    H = STYLES[style]["H"]
    if state == "open":
        camera((0.55, -3.3, 1.05), (0.0, 0, 0.62), lens=42, dof=3.2, fstop=4)
    else:
        camera((1.7, -3.5, 1.35), (0.0, 0, H * 0.48), lens=40, dof=3.9, fstop=5.6)
    return render("box_%s_%s" % (style, state), samples=256)

if __name__ == "__main__":
    argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
    styles = [a for a in argv if a in STYLES] or list(STYLES)
    states = [a for a in argv if a in ("closed", "glow", "open")] or ["closed", "glow", "open"]
    for st in styles:
        for sv in states: shoot(st, sv)
