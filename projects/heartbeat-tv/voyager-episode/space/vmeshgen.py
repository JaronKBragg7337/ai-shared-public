# Voyager 1 + Canberra dish + effect meshes -> GLB (one mesh per material). Uses the Pioneer episode's Bank (meshgen.py, copied here).
# Geometry in Unreal cm; Voyager local +X = high-gain dish axis. See geom.py for sizes and sources.
import math, numpy as np
from meshgen import Bank, nrm, basis, RX
from geom import *
rng = np.random.default_rng(1977)

def voyager():
    b = Bank()
    # ---- high-gain dish 3.7 m: front, back, rim, back ribs, hub
    rs = np.linspace(0, DISH_R, 48)
    b.revolve("VOY_DishFront", [(dish_x(r), r) for r in rs], seg=120, nrmprof=[(1, -r / (2 * DISH_F)) for r in rs])
    b.revolve("VOY_DishBack", [(dish_x(r) - DISH_T, r) for r in rs], seg=120, nrmprof=[(-1, r / (2 * DISH_F)) for r in rs])
    b.revolve("VOY_DishBack", [(dish_x(DISH_R) - DISH_T, DISH_R), (dish_x(DISH_R) + 0.6, DISH_R)], seg=120, nrmprof=[(0, 1), (0, 1)])
    for k in range(16):      # radial ribs on the back
        phi = k * 22.5; pts = [np.array(local(dish_x(r) - DISH_T - 2.5, phi, r)) for r in np.linspace(40, DISH_R - 6, 8)]
        for a_, c_ in zip(pts[:-1], pts[1:]): b.rod("VOY_Struct", a_, c_, 1.6, seg=6)
    b.torus("VOY_Struct", (dish_x(120) - DISH_T - 2.5, 0, 0), (1, 0, 0), 120, 1.4, seg=72, seg2=6)
    b.cyl("VOY_Metal", (DISH_X0 - 4, 0, 0), (DISH_X0 + 6, 0, 0), 30, 26, seg=40)
    # Cassegrain subreflector on three struts, feed horn in the middle (X/S-band feed)
    b.revolve("VOY_DishFront", [(SUB_X + 4 - 6 * (r / SUB_R) ** 2, r) for r in np.linspace(0, SUB_R, 10)], seg=48)
    b.revolve("VOY_Metal", [(SUB_X + 4, 0.1), (SUB_X + 7, SUB_R * 0.3), (SUB_X + 7, SUB_R)], seg=48)
    for phi in (90, 210, 330):
        p = np.array(local(dish_x(128), phi, 128)); b.rod("VOY_Struct", p, (SUB_X + 2, *[v * (SUB_R - 3) for v in ydir(phi)[1:]]), 1.8)
    b.cyl("VOY_Metal", (DISH_X0 + 4, 0, 0), (DISH_X0 + 52, 0, 0), 11, 16, seg=24)
    b.cyl("VOY_Feed", (DISH_X0 + 52, 0, 0), (DISH_X0 + 56, 0, 0), 16, seg=24)
    # dish support: a cone of struts from the bus top to the dish back
    xd = dish_x(70) - DISH_T
    for k in range(10):
        a = BAY_PHI[k] + 18
        b.rod("VOY_Struct", local(BUS_X1, a, BUS_R - 4), local(xd, a, 70), 2.0)
        b.rod("VOY_Struct", local(BUS_X1, a, BUS_R - 4), local(xd, a + 36, 70), 1.2)
    b.cyl("VOY_Dark", (BUS_X1, 0, 0), (DISH_X0 - 3, 0, 0), 46, 40, seg=40)
    # ---- the ten-sided bus: bay faces, top and bottom decks
    va = [k * 36.0 for k in range(10)]           # corners at 0, 36, ... (faces centred on 18 + 36k)
    for k in range(10):
        p0 = np.array(local(0, va[k], BUS_R)); p1 = np.array(local(0, va[(k + 1) % 10], BUS_R)); n = nrm((p0 + p1) / 2); side = np.linalg.norm(p1 - p0)
        P = [p0 + [BUS_X0, 0, 0], p1 + [BUS_X0, 0, 0], p1 + [BUS_X1, 0, 0], p0 + [BUS_X1, 0, 0]]
        mat = "VOY_Bay" if k % 3 else "VOY_MLI"
        b.add(mat, P, [n] * 4, [(0, 0), (side / 60, 0), (side / 60, 47 / 60), (0, 47 / 60)], [(0, 1, 2), (0, 2, 3)])
        c = (p0 + p1) / 2 + [BUS_XM, 0, 0]; t = nrm(p1 - p0); M = np.stack([np.array([1.0, 0, 0]), t, n], 1)
        if k % 3 == 1 and abs(((BAY_PHI[k] - RECORD_PHI + 180) % 360) - 180) > 30:      # louver banks (silver blades) on some bays
            b.box("VOY_Dark", c + n * 0.6, (36, side * 0.8, 1.0), M=M)
            for i in range(7):
                yy = (i - 3) * side * 0.11; b.box("VOY_Louver", c + n * 1.8 + t * yy, (33, side * 0.085, 1.0), M=M)
        for sgn in (-1, 1):   # corner posts
            b.rod("VOY_Metal", p0 + [BUS_X0 - 0.5, 0, 0], p0 + [BUS_X1 + 0.5, 0, 0], 1.6)
    for x, sgn in ((BUS_X1, 1), (BUS_X0, -1)):
        b.poly("VOY_Deck" if sgn > 0 else "VOY_Dark", [np.array(local(x, a, BUS_R)) for a in va], (sgn, 0, 0), lambda q: (q[1] / 200 + 0.5, q[2] / 200 + 0.5))
    # aft: the propulsion section (thrusters and the tank cover) under the bus
    b.cyl("VOY_MLI", (BUS_X0, 0, 0), (BUS_X0 - 34, 0, 0), 58, 46, seg=40)
    b.cyl("VOY_Dark", (BUS_X0 - 34, 0, 0), (BUS_X0 - 40, 0, 0), 46, 30, seg=40)
    for phi in (45, 135, 225, 315):
        b.cyl("VOY_Metal", local(BUS_X0 - 30, phi, 50), local(BUS_X0 - 44, phi, 56), 3.5, 5.5, seg=12)
    # ---- the Golden Record in its cover, on the +Z bay (the bay faces outward; the disc sits just proud of it)
    d = np.array(ydir(RECORD_PHI)); t = nrm(np.cross([1.0, 0, 0], d)); rc = np.array(RECORD_C)
    b.revolve("VOY_Record", [(0.0, 0.01), (0.0, RECORD_R)], origin=rc + d * 0.6, M=np.stack([d, t, np.array([1.0, 0, 0])], 1), seg=64, nrmprof=[(1, 0), (1, 0)])
    b.revolve("VOY_RecordRim", [(-1.2, RECORD_R + 0.8), (0.4, RECORD_R + 0.8), (0.4, RECORD_R)], origin=rc + d * 0.4, M=np.stack([d, t, np.array([1.0, 0, 0])], 1), seg=64)
    for sgn in (-1, 1):
        for sg2 in (-1, 1): b.box("VOY_Metal", rc + t * sgn * 14 + np.array([sg2 * 14.0, 0, 0]) - d * 0.8, (2.5, 2.5, 2.0), M=np.stack([np.array([1.0, 0, 0]), t, d], 1))
    # ---- RTG boom: truss out from the bus, three RTGs end to end
    d, t = RX(RTG_PHI); ax = np.array([1.0, 0, 0]); base = np.array([BUS_XM - 30, 0, 0])
    offs = [ax * 6, -ax * 3 + t * 5.5, -ax * 3 - t * 5.5]
    for o in offs: b.rod("VOY_Boom", base + d * (BUS_R - 4) + o, base + d * (RTG_CENTERS[2] + RTG_LEN / 2 + 6) + o, 1.1)
    for k in range(10):
        f0 = BUS_R + k * 24; f1 = f0 + 24
        for i in range(3): b.rod("VOY_Boom", base + d * f0 + offs[i], base + d * f1 + offs[(i + 1) % 3], 0.6, seg=6)
    b.rod("VOY_Boom", local(BUS_X0 + 4, RTG_PHI, BUS_R - 6), base + d * 170, 1.3)     # brace from the bus bottom
    for rc_ in RTG_CENTERS:
        c0 = base + d * (rc_ - RTG_LEN / 2); c1 = base + d * (rc_ + RTG_LEN / 2)
        b.cyl("VOY_RTGCore", c0, c1, RTG_RC, seg=24)
        b.cyl("VOY_RTGCore", c0 - d * 1.5, c0 + d * 2.5, RTG_RF + 1.0, seg=24); b.cyl("VOY_RTGCore", c1 - d * 2.5, c1 + d * 1.5, RTG_RF + 1.0, seg=24)
        for k in range(8):
            a = math.radians(k * 45 + 22.5); rdir = ax * math.cos(a) + t * math.sin(a); M = np.stack([d, np.cross(rdir, d), rdir], 1)
            b.box("VOY_RTG", base + d * rc_ + rdir * (RTG_RC + RTG_RF) / 2, (RTG_LEN - 6, 1.2, RTG_RF - RTG_RC), M=M, uvs=30)
    # ---- science boom with the scan platform (cameras OFF since 1990; the platform is fixed in our shots)
    d, t = RX(SCI_PHI); base = np.array([BUS_XM - 25, 0, 0])
    offs = [ax * 7, -ax * 3.5 + t * 6.5, -ax * 3.5 - t * 6.5]
    for o in offs: b.rod("VOY_Boom", base + d * (BUS_R - 4) + o, base + d * (SCI_END - 30) + o, 1.3)
    for k in range(9):
        f0 = BUS_R + k * 16.5; f1 = f0 + 16.5
        for i in range(3): b.rod("VOY_Boom", base + d * f0 + offs[i], base + d * f1 + offs[(i + 1) % 3], 0.7, seg=6)
    M = np.stack([d, t, ax], 1)
    b.box("VOY_MLI", base + d * 150 + ax * 16, (34, 26, 22), M=M, uvs=60)          # mid-boom instrument boxes (cosmic ray, LECP)
    b.cyl("VOY_Metal", base + d * 150 + ax * 27, base + d * 150 + ax * 40, 9, 11, seg=20)
    b.box("VOY_MLI", base + d * 205 - ax * 14, (28, 24, 20), M=M, uvs=60)
    pc = base + d * SCI_END
    b.box("VOY_MLI", pc, (70, 48, 40), M=M, uvs=60)                                  # scan platform body
    b.box("VOY_Dark", pc + ax * 21, (64, 44, 2), M=M)
    b.cyl("VOY_Bay", pc + ax * 20 + t * 8, pc + ax * 72 + t * 8, 25, 25, seg=32)       # IRIS (the big 51 cm telescope)
    b.cyl("VOY_Dark", pc + ax * 72 + t * 8, pc + ax * 73 + t * 8, 23, seg=32)
    b.cyl("VOY_Metal", pc + ax * 20 - t * 21 + d * 10, pc + ax * 110 - t * 21 + d * 10, 9, 9, seg=24)   # narrow-angle camera
    b.cyl("VOY_Dark", pc + ax * 110 - t * 21 + d * 10, pc + ax * 111 - t * 21 + d * 10, 8, seg=24)
    b.cyl("VOY_Metal", pc + ax * 20 - t * 21 - d * 14, pc + ax * 62 - t * 21 - d * 14, 7, 7, seg=24)    # wide-angle camera
    b.box("VOY_Bay", pc + ax * 34 - d * 34 + t * 10, (26, 22, 28), M=M)                                 # UVS / PPS boxes
    # ---- magnetometer boom: 13 m, very thin lattice (drawn as a thin rod + battens), sensors at 7 m and at the tip
    d, t = RX(MAG_PHI); base = np.array([BUS_XM, 0, 0])
    b.box("VOY_Dark", base + d * (BUS_R + 2), (26, 22, 18), M=np.stack([ax, t, d], 1))     # the boom canister
    p0 = base + d * MAG_START; p1 = base + d * (MAG_START + MAG_LEN)
    for o in (ax * 2.2, -ax * 1.1 + t * 1.9, -ax * 1.1 - t * 1.9): b.rod("VOY_MagBoom", p0 + o, p1 + o * 0.7, 0.45, seg=5)
    for k in range(0, int(MAG_LEN), 40): b.torus("VOY_MagBoom", base + d * (MAG_START + k), d, 2.4 * (1 - 0.3 * k / MAG_LEN), 0.35, seg=8, seg2=4)
    for sx in (MAG_S1, MAG_LEN):
        c = base + d * (MAG_START + sx); b.cyl("VOY_Metal", c - d * 9, c + d * 9, 4.2, seg=16)
    # ---- plasma wave / radio antennas: two ~10 m whips in a right-angle "V", from the aft edge of the bus
    root = np.array(local(BUS_X0 - 8, 270.0, BUS_R * 0.55))
    for phi in PWS_PHI:
        dd = nrm(np.array(ydir(phi)) * 1.0 + np.array([-0.62, 0, 0]))
        b.rod("VOY_MagBoom", root, root + dd * PWS_LEN, 0.9, seg=6)
    b.box("VOY_Dark", root, (14, 14, 14))
    # ---- low-gain antenna on the subreflector, and the sun sensor on the dish rim
    b.cyl("VOY_Feed", (SUB_X + 7, 0, 0), (SUB_X + 18, 0, 0), 6, 9, seg=20)
    b.write("voyager.glb")

def canberra():
    """an illustration of a 70 m dish at Canberra, at night (shapes only, not a survey of the real antenna)"""
    b = Bank(); R = 3500.0; Dp = 760.0; F = R * R / (4 * Dp)
    b.quad("CDS_Ground", (0, 0, 0), (1, 0, 0), (0, 1, 0), 400000, 400000, n=(0, 0, 1), uv=((0, 0), (200, 200)))
    # pedestal (concrete) + alidade + elevation axle; the dish tilted up toward the sky
    b.cyl("CDS_Concrete", (0, 0, 0), (0, 0, 1600), 1300, 1150, seg=48)
    b.box("CDS_Concrete", (0, 0, 1700), (2000, 2000, 220))
    for sgn in (-1, 1):
        b.extrude("CDS_Steel", [(-900, 1800), (900, 1800), (300, 4300), (-300, 4300)], sgn * 1500 - 150, sgn * 1500 + 150)
    b.cyl("CDS_Steel", (0, -1700, 4200), (0, 1700, 4200), 160, seg=24)
    el = math.radians(52); aim = np.array([math.cos(el), 0, math.sin(el)]); M = basis(aim, (0, 0, 1)); o = np.array([0, 0, 4200.0]) + aim * 400
    rs = np.linspace(0, R, 40)
    b.revolve("CDS_Dish", [(q * q / (4 * F), q) for q in rs], origin=o, M=M, seg=96, nrmprof=[(1, -q / (2 * F)) for q in rs])
    b.revolve("CDS_DishBack", [(q * q / (4 * F) - 30, q) for q in rs], origin=o, M=M, seg=96, nrmprof=[(-1, q / (2 * F)) for q in rs])
    for k in range(24):    # back truss
        phi = k * 15; pts = [o + M @ np.array([q * q / (4 * F) - 60 - 300 * (1 - q / R), *[v * q for v in ydir(phi)[1:]]]) for q in np.linspace(600, R, 6)]
        for a_, c_ in zip(pts[:-1], pts[1:]): b.rod("CDS_Steel", a_, c_, 28, seg=6)
    b.cyl("CDS_Steel", o - M @ np.array([500.0, 0, 0]), o + M @ np.array([10.0, 0, 0]), 700, 900, seg=32)
    sub = o + M @ np.array([F * 0.86, 0, 0])
    for phi in (45, 135, 225, 315):
        p = o + M @ np.array([(R * 0.62) ** 2 / (4 * F), *[v * R * 0.62 for v in ydir(phi)[1:]]]); b.rod("CDS_Steel", p, sub, 45, seg=8)
    b.revolve("CDS_Dish", [(F * 0.86 + 40 - 120 * (q / 400) ** 2, q) for q in np.linspace(0, 400, 10)], origin=o, M=M, seg=48)
    b.cyl("CDS_Steel", o + M @ np.array([10.0, 0, 0]), o + M @ np.array([900.0, 0, 0]), 260, 200, seg=24)      # the feed cone
    # a control building with lit windows, far hills
    b.box("CDS_Building", (-9000, 6000, 600), (5000, 2600, 1200), uvs=400)
    b.quad("CDS_Windows", (-9000, 6000 - 1302, 650), (1, 0, 0), (0, 0, -1), 4200, 260, n=(0, -1, 0), uv=((0, 0), (10, 1)))
    for k in range(70):
        a = rng.uniform(-0.6, 3.8); r = rng.uniform(60000, 120000); x, y = r * math.cos(a), r * math.sin(a); h = rng.uniform(3000, 9000)
        b.cyl("CDS_Hill", (x, y, -200), (x, y, h), rng.uniform(9000, 20000), 0.0, seg=12)
    b.write("canberra.glb")

def props():
    b = Bank()
    b.torus("FX_Ring", (0, 0, 0), (1, 0, 0), 100, 2.0, seg=72, seg2=8)
    b.cyl("FX_Beam", (0, 0, 0), (100, 0, 0), 1.0, seg=12, caps=False)       # the steady carrier tone: a thin line, scaled along X
    ts = np.linspace(0, 1, 24)
    b.revolve("FX_Flame", [(-420 * t, 34 * (1 - t) ** 0.8 * (1 + 0.35 * math.sin(math.pi * t))) for t in ts], seg=32)
    b.revolve("FX_FlameCore", [(-200 * t, 22 * (1 - t) ** 0.9) for t in ts], seg=24)
    b.quad("FX_Quad", (0, 0, 0), (0, 1, 0), (0, 0, -1), 100, 100, n=(-1, 0, 0))
    b.write("vprops.glb")

if __name__ == "__main__":
    voyager(); canberra(); props()
