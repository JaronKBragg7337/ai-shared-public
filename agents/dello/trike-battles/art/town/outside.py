# everything in the open that never moves: boardwalks, lamps, fountain, pumps, rails, box cars, water tower, trees, and the broken country round the town
from ground import *
from layout import LAMPS as POSTS, FOUNTAIN, PUMPS, TOWER, CARS, CARL, CARW, CARH, BENCHES, TREES, MASTS, RAILZ, WALK
R = math.radians
q4 = lambda x, z: ('n' if z < 0 else 's') + ('w' if x < 0 else 'e')
def post(k, x, z, r):
    y = -z; k.ch = 'street_' + q4(x, z); a = 0 if abs(z) < 12 else math.pi / 2; k.push(x, y, 0, a=(0 if z > 0 else math.pi) if abs(z) < 12 else (math.pi / 2 if x > 0 else -math.pi / 2), rx=r.normal(0, .012), ry=r.normal(0, .012)); IR = (.055, .075, .065); k.use('paint', IR, 1).lathe([(.19, 0), (.19, .10), (.13, .18), (.12, .62), (.15, .68), (.09, .80), (.065, 1.0), (.050, 4.7), (.085, 4.74), (.085, 4.82), (.04, 4.9), (.02, 5.3), (.045, 5.36), (.004, 5.5)], 9)
    L_ = .78; k.tubeP([(0, 0, 4.45), (0, L_ * .4, 4.95), (0, L_ * .8, 5.02), (0, L_, 4.86)], .026, 6); k.push(0, L_, 4.52); k.lathe([(.03, .34), (.07, .28), (.20, .12), (.26, .0)], 11); k.use('porc', (.62, .61, .57), .7).lathe([(.06, .26), (.25, .005)], 11, inside=True)
    if r.random() < .75: k.use('porc', (.62, .60, .52), .8).lathe([(.10, .10), (.13, .0), (.10, -.10), (.004, -.14)], 9)
    k.pop()
    if (x, z) in ((27, -9), (-29.6, 9)): [k.front_pic(n, 0, zz, 1.2, y=-.07, q=2.2) for n, zz in (('mainst', 3.4),)]; k.pic('mainst', [(.6, -.045, 3.4), (-.6, -.045, 3.4), (-.6, -.045, 3.62), (.6, -.045, 3.62)], n=(0, 1, 0)) if False else None
    k.pop()
def boardwalk(k, b, r):
    """planks laid across, in panels; some gone, some sprung"""
    p = BP[b]; w, d = p['w'], p['d']; dep = dict(mill=3.3, saw=5.0, water=6.2, depot=4.8).get(b, 1.95); k.ch = 'street_' + q4(p['x'], p['z']); k.push(p['x'], -p['z'], 0, a=R(p['a'])); y1 = -d / 2 - .03; y0 = y1 - dep; x = -w / 2 - .4; col = (.34, .27, .19)
    if b in ('garage', 'bank', 'diner', 'shop', 'power', 'water'): k.pop(); return
    while x < w / 2 + .3:
        L = min(r.uniform(1.3, 2.4), w / 2 + .4 - x)
        if r.random() > .07: z = WALK + r.uniform(-.006, .008); t = r.normal(0, .004); u0, u1 = x + .012, x + L - .012; ys = np.linspace(y0 + r.uniform(0, .06), y1, 2 if dep < 3 else 3); P = [(u0, ys[0], z - t), (u1, ys[0], z + t), (u1, ys[-1], z + t), (u0, ys[-1], z - t)]; k.use('floorb', tuple(v * r.uniform(.85, 1.1) for v in col), 1.0).quad(P, n=(0, 0, 1), loc=[(q[0], q[1], 0) for q in P]); k.use('wood', (.30, .23, .15), .6).quad([(u0, ys[0], -.01), (u1, ys[0], -.01), (u1, ys[0], z + t), (u0, ys[0], z - t)], n=(0, -1, 0))
        else: [k.use('wood', (.31, .24, .16), .8).box((x + L / 2 + r.normal(0, .1), y0 + dep * (.2 + .3 * i), .022), (L * r.uniform(.6, 1.1), .17, .03), rot=(0, 0, r.normal(0, .5)), no='-z') for i in range(3)]
        x += L
    k.pop()
def bench_(k, x, z, t, r): k.ch = 'street_' + q4(x, z); k.push(x, -z, 0, a=R(t)); F_['bench'](k, 2.0, .62, .9, r); k.pop()
def yardthing(k, n, x, z, t, w, d, h): k.ch = 'street_' + q4(x, z); k.push(x, -z, 0, a=R(t)); F_[n](k, w, d, h, R_(int(abs(x * 31 + z * 17)))); k.lod = 0; k.pop()
def fountain(k, r):
    x, z, R0, H_ = FOUNTAIN; k.ch = 'street_mid'; k.push(x, -z, 0); st = (.42, .37, .30); n = 8; a = np.linspace(0, math.tau, n + 1) + math.pi / 8; ring = lambda q, zz: np.stack([np.cos(a) * q, np.sin(a) * q, a * 0 + zz], 1); k.use('ashlar', st, 1.3); L = 2 * R0 * math.sin(math.pi / 8)
    prof = [(R0, 0), (R0, .14), (R0 - .10, .18), (R0 - .10, .52), (R0 - .02, .58), (R0 - .02, .70), (R0 - .34, .72), (R0 - .36, .30)]
    for (q0, z0), (q1, z1) in zip(prof, prof[1:]):
        A, B_ = ring(q0 / math.cos(math.pi / 8) * .985, z0), ring(q1 / math.cos(math.pi / 8) * .985, z1)
        for i in range(n): m_ = (A[i] + A[i + 1]) / 2; nn = (m_[0], m_[1], 0) if q1 >= q0 - .15 and z1 > z0 else (0, 0, 1) if abs(z1 - z0) < .1 else (-m_[0], -m_[1], 0); k.quad([A[i], A[i + 1], B_[i + 1], B_[i]], n=nn, loc=[(i * L, z0, 0), ((i + 1) * L, z0, 0), ((i + 1) * L, z0 + max(.1, math.hypot(q1 - q0, z1 - z0)), 0), (i * L, z0 + max(.1, math.hypot(q1 - q0, z1 - z0)), 0)])
    k.use('cfloor', (.26, .235, .195), 1).disc((0, 0, .30), (0, 0, 1), R0 - .30, .3, 24); k.use('ashlar', st, 1.4); k.lathe([(.62, .28), (.62, .42), (.46, .50), (.34, .62), (.28, .95), (.36, 1.06), (.52, 1.12), (.95, 1.24), (1.16, 1.36), (1.18, 1.43), (1.08, 1.43), (.80, 1.34), (.30, 1.30)], 20); k.lathe([(.20, 1.28), (.18, 1.60), (.25, 1.68), (.46, 1.78), (.52, 1.86), (.44, 1.87), (.16, 1.80), (.12, 1.96), (.17, 2.05), (.12, 2.16), (.004, 2.22)], 16); k.use('bareR', (.30, .25, .16), 1); [k.tube((math.cos(q) * 1.12, math.sin(q) * 1.12, 1.38), (math.cos(q) * 1.27, math.sin(q) * 1.27, 1.34), .035, 6) for q in np.linspace(0, math.tau, 9)[:-1]]
    k.use('cloth', (.34, .22, .09), .9); [k.box((math.cos(q) * s, math.sin(q) * s, .315), (.10, .07, .008), rot=(r.normal(0, .3), r.normal(0, .3), r.uniform(0, 3))) for q, s in zip(r.uniform(0, 6.3, 60), r.uniform(.7, 2.55, 60))]; k.pop()
def pumps(k, r):
    x, z = PUMPS; k.ch = 'street_nw'; k.push(x, -z, 0); k.use('conc', (.34, .32, .28), 1).bx(0, 0, 0, 3.0, 1.0, .16)
    for s in (-1, 1):
        k.push(s * .8, 0, .16); k.use('clean', (.36, .055, .042), 1.2).bx(0, 0, 0, .58, .42, 1.35); k.push(0, .21, 1.35, rx=math.pi / 2); k.lathe([(.29, 0), (.29, .42)], 12, a0=0, a1=math.pi); [k.disc((0, 0, zz), (0, 0, nn), .29, 0, 12) for zz, nn in ((0, -1), (.42, 1))]; k.pop()
        for sg in (-1, 1): p = [(-.26 * sg, sg * -.215 if False else -.0, 0)]; Q = [(-.26, -.216, .30), (.26, -.216, .30), (.26, -.216, 1.14), (-.26, -.216, 1.14)] if sg > 0 else [(.26, .216, .30), (-.26, .216, .30), (-.26, .216, 1.14), (.26, .216, 1.14)]; k.pic('pump', Q, n=(0, -sg, 0), q=2.2)
        k.use('porc', (.6, .58, .5), 1).lathe([(.05, 1.66), (.10, 1.70)], 10); k.push(0, 0, 1.92, rx=math.pi / 2); k.lathe([(.004, -.09), (.17, -.07), (.21, 0), (.17, .07), (.004, .09)], 14); k.pop(); k.use('rubber', (.035, .034, .034), 1).tubeP([(.30, 0, 1.05), (.44, 0, .95), (.46, .02, .40), (.38, .04, .25), (.33, .02, .55), (.31, 0, .82)], .022, 6); k.use('bare', (.5, .5, .48)).box((.33, 0, .92), (.05, .06, .24), rot=(0, .3, 0)); k.pop()
    k.use('paint', (.30, .30, .27)); [k.tube((s * 1.42, 0, 0), (s * 1.42, 0, .95), .07, 8) for s in (-1, 1)]; k.push(.0, 0, .16); k.use('clean', (.10, .14, .17), 1).lathe([(.17, 0), (.17, .62), (.12, .66), (.004, .68)], 10); k.pop(); k.pop()
def masts(k, r):
    H_ = 13.6
    for i, (x, z) in enumerate(MASTS):
        k.ch = 'street_' + q4(x, z); k.push(x, -z, 0, rx=r.normal(0, .010), ry=r.normal(0, .010), a=dict({0: .3, 1: .3, 3: -.4, 4: -.4}).get(i, 0)); k.use('wood', (.22, .165, .115), .6).lathe([(.17, 0), (.15, 4), (.13, 9), (.11, H_)], 8); k.disc((0, 0, H_), (0, 0, 1), .11, 0, 8); [k.box((0, 0, zz), (2.0 - .3 * j, .10, .13)) for j, zz in enumerate((H_ - .4, H_ - 1.1))]; k.use('glO', q=.8); [k.tube((u, 0, zz), (u, 0, zz + .15), .035, 5, .025) for zz in (H_ - .33, H_ - 1.03) for u in (-.85, -.4, .4, .85)]; k.use('bareR', (.3, .29, .27)); k.lod = 1; [k.tube((s * .12, 0, zz), (s * .26, 0, zz + .02), .012, 4) for j, zz in enumerate(np.arange(2.4, H_ - 1.4, .4)) for s in ((-1,) if j % 2 else (1,))]; k.lod = 0; k.pop()
    k.use('dark', q=.12)
    for i, j in ((0, 1), (3, 4)):
        (x0, z0), (x1, z1) = MASTS[i], MASTS[j]; d = np.array([x1 - x0, -(z1 - z0)]); d /= np.linalg.norm(d); n = np.array([-d[1], d[0]]); k.ch = 'street_' + q4(x1, z1)
        for u in (-.85, .85, .4): k.tubeP(hang((x0 + n[0] * u, -z0 + n[1] * u, H_ - .18), (x1 + n[0] * u, -z1 + n[1] * u, H_ - .18), .75, 13), .014, 3)
    for i, (x1, y1, z1) in ((1, (-34, 24, 8.2)), (2, (40, 25, 10.9)), (4, (42, -30, 9.3)), (5, (-36, -23.4, 5.4))): x, z = MASTS[i]; k.ch = 'street_' + q4(x, z); k.tubeP(hang((x, -z, H_ - 1.0), (x1, y1, z1), .35, 7), .013, 3)
def rails(k, r):
    for x in np.arange(-150, 150, .66):
        if abs(x) < 8.2: continue
        k.ch = 'rail_w' if x < 0 else 'rail_e'; c_ = tuple(v * r.uniform(.7, 1.15) for v in (.20, .155, .115)); k.push(x + r.normal(0, .04), -RAILZ + r.normal(0, .05), 0, a=r.normal(0, .03)); L_ = 1.25 + r.normal(0, .04); k.use('wood', c_, .5).quad([(-.12, -L_, .06), (.12, -L_, .06), (.12, L_, .06), (-.12, L_, .06)], n=(0, 0, 1), loc=[(-L_, -.12, x), (-L_, .12, x), (L_, .12, x), (L_, -.12, x)]); k.lod = 1; [k.quad([(s_ * .12, -L_, 0), (s_ * .12, L_, 0), (s_ * .12, L_, .06), (s_ * .12, -L_, .06)], n=(s_, 0, 0)) for s_ in (-1, 1)]; k.lod = 0; k.pop()
    for s in (-1, 1):
        for a in np.arange(-150, 150, 12.0): k.ch = 'rail_w' if a < 0 else 'rail_e'; x0, x1 = a + .01, a + 11.99; k.use('bareR', (.22, .125, .080), .6).box(((x0 + x1) / 2, -RAILZ + s * .74, .115), (x1 - x0, .035, .11), no='-z+z-x+x'); k.use('bare', (.40, .36, .32), .8).box(((x0 + x1) / 2, -RAILZ + s * .74, .178), (x1 - x0, .07, .035), no='-z'); k.use('bareR', (.22, .125, .080), .5).box(((x0 + x1) / 2, -RAILZ + s * .74, .062), (x1 - x0, .13, .02), no='-z')
    k.ch = 'rail_e'; k.use('wood', (.24, .185, .13), .8); [k.box((x, 86, .05), (.24 if abs(x) < 7.6 else .3, 2.9, .10), no='-z') for x in np.arange(-7.8, 7.9, .26)] if False else None
    for x, z, sg in ((12.2, -82.2, 1), (-12.2, -89.8, -1)): k.ch = 'rail_e' if x > 0 else 'rail_w'; k.push(x, -z, 0, a=math.pi / 2 if x > 0 else -math.pi / 2); k.use('pwoodw', (.55, .53, .47), 1).bx(0, 0, 0, .13, .13, 3.6); [k.box((0, -.09, 3.0), (1.7, .04, .20), rot=(0, a, 0)) for a in (.78, -.78)]; k.pop()
def boxcar(k, x, z, t, kind, c, r):
    k.ch = 'rail_w' if x < 0 else 'cars_e'; k.push(x, -z, 0, a=R(t)); L, W_ = CARL, CARW; fz = 1.12 if kind == 'closed' else .12; H_ = 4.05 if kind == 'closed' else CARH - .35; g = 1.5
    def side_(s):
        k.push(0, s * W_ / 2, 0, a=0 if s < 0 else math.pi); m = 'barn'; holes = [(L / 2 - g, L / 2 + g, fz, fz + 2.55)] if kind == 'open' else []; k.push(-L / 2, 0, 0); k.use(m, c, 1.0); skin(k, 0, L, fz, H_, holes, 0, -1, 40 + s); 
        if kind == 'open': k.use('barnI', (.3, .2, .1), .9); skin(k, .1, L - .1, fz, H_, holes, .13, 1, 44 + s); k.use('rusty', (.22, .14, .10), .8); reveals(k, holes, 0, .13)
        k.pop(); k.use('rusty', tuple(v * .7 for v in c), .8); [k.box((u, -.035, (fz + H_) / 2), (.09, .07, H_ - fz), no='+y') for u in np.linspace(-L / 2 + .06, L / 2 - .06, 9) if abs(u) > g + .1 or kind == 'closed' and False]; [k.box((0, -.04, zz), (L, .08, .16), no='+y') for zz in (fz + .02, H_ - .02)]; dx = 0 if kind == 'closed' else (g * 2 + .1) * (1 if s < 0 else -1); k.use(m, tuple(v * .85 for v in c), 1.0); D = [(dx - 1.42, -.10, fz + .12), (dx + 1.42, -.10, fz + .12), (dx + 1.42, -.10, fz + 2.6), (dx - 1.42, -.10, fz + 2.6)]; k.quad(D, n=(0, -1, 0), loc=[(q[0], q[2], 3) for q in D]); k.use('rusty', tuple(v * .7 for v in c), .8); [k.box((dx + u, -.12, fz + 1.36), (.08, .05, 2.5), no='+y') for u in (-1.4, 0, 1.4)]; [k.box((dx, -.12, fz + zz), (2.8, .05, .08), no='+y') for zz in (.14, 1.3, 2.58)]; k.box((0, -.12, fz + 2.68), (L * .86, .05, .07)); k.use('bareR', (.3, .28, .26)).box((dx + 1.1, -.17, fz + 1.2), (.05, .05, .5)); k.lod = 1; [k.use('rusty', (.25, .2, .17)).box((-L / 2 + .45, -.09, fz + .35 + i * .42), (.44, .035, .035)) for i in range(6)]; k.lod = 0; k.pop()
    [side_(s) for s in (-1, 1)]
    for s in (-1, 1): k.push(s * L / 2, 0, 0, a=s * math.pi / 2); k.push(-W_ / 2, 0, 0); k.use('barn', c, .9); skin(k, 0, W_, fz, H_, [], 0, -1, 50 + s); k.use('barn', c, .9); poly_top(k, [(0, H_, H_), (W_ / 2, H_, H_ + .42), (W_, H_, H_)], 0, -1, 50 + s); kind == 'open' and (k.use('barnI', (.3, .2, .1), .9), skin(k, .1, W_ - .1, fz, H_, [], .13, 1, 54 + s), poly_top(k, [(.1, H_, H_), (W_ / 2, H_, H_ + .40), (W_ - .1, H_, H_)], .13, 1, 54)); k.use('rusty', tuple(v * .7 for v in c), .8); [k.box((u, -.035, (fz + H_) / 2), (.10, .07, H_ - fz), no='+y') for u in (.05, W_ * .33, W_ * .67, W_ - .05)]; k.lod = 1; [k.box((W_ - .55, -.09, fz + .35 + i * .42), (.44, .035, .035)) for i in range(7)]; k.lod = 0; k.pop(); k.pop()
    hs = [(-4.6, -2.4, .2, 1.25)] if kind == 'open' else []
    for s in (-1, 1):
        for a, b_, c0, e in rects(-L / 2 - .1, L / 2 + .1, 0, W_ / 2 + .12, hs if s > 0 else []): f = lambda v: H_ + .45 - v * .42 / (W_ / 2); P = [(a, s * c0, f(c0)), (b_, s * c0, f(c0)), (b_, s * e, f(e)), (a, s * e, f(e))]; k.use('tinR', (.24, .20, .17), .8).quad(P, n=(0, 0, 1), loc=[(q[0], abs(q[1]), s) for q in P]); kind == 'open' and k.use('barnI', (.3, .2, .1), .7).quad([(q[0], q[1], q[2] - .05) for q in P], n=(0, 0, -1), loc=[(abs(q[1]), q[0], s) for q in P])
    k.use('wood', (.33, .26, .18), .8); [k.box((0, y, H_ + .53), (L, .18, .035)) for y in (-.2, 0, .2)]
    if kind == 'closed':
        k.use('rusty', (.10, .085, .075), .7).box((0, 0, 1.0), (L, W_ - .3, .24)); [k.box((0, s * .3, .82), (L * .55, .1, .2)) for s in (-1, 1)]
        for sx in (-1, 1):
            k.use('rusty', (.10, .085, .075), .8).box((sx * L * .34, 0, .72), (.5, 2.0, .26)); [k.box((sx * L * .34, s * .98, .56), (2.2, .14, .26)) for s in (-1, 1)]
            k.lod = 0
            for ax in (-.8, .8): k.use('bareR', (.17, .12, .095), .8); [k.push(sx * L * .34 + ax, s * .74, .62, rx=math.pi / 2) and (k.lathe([(.05, -.06), (.40, -.06), (.44, -.05), (.44, .05), (.40, .06), (.05, .06)], 16), k.pop()) for s in (-1, 1)]; k.tube((sx * L * .34 + ax, -.9, .62), (sx * L * .34 + ax, .9, .62), .07, 7)
            k.use('bareR', (.2, .14, .11)).box((sx * (L / 2 + .25), 0, .92), (.6, .24, .26))
    else:
        soft(k, 0, 0, H_ - .1, L - 1.5, 1.8, 90); k.use('floorb', (.30, .22, .15), .9).quad([(-L / 2 + .13, -W_ / 2 + .13, fz), (L / 2 - .13, -W_ / 2 + .13, fz), (L / 2 - .13, W_ / 2 - .13, fz), (-L / 2 + .13, W_ / 2 - .13, fz)], n=(0, 0, 1), loc=[(0, 0, 0), (0, L, 0), (W_, L, 0), (W_, 0, 0)]); k.use('rusty', (.12, .095, .08), .7); [k.box((0, s * (W_ / 2 - .08), .06), (L, .16, .12), no='-z') for s in (-1, 1)]; k.use('wood', (.36, .28, .19), .9); [k.box((u * .7, s * (W_ / 2 + .55), .06), (.24, 1.25, .04), rot=(-s * .05, 0, 0)) for s in (-1, 1) for u in (-1.6, -.9, -.3, .5, 1.2)]; k.use('hay', q=.6); [k.box((r.uniform(-4, 4), r.uniform(-.8, .8), fz + .01), (r.uniform(.5, 1.3), r.uniform(.3, .8), .02), rot=(0, 0, r.uniform(0, 3))) for _ in range(5)]
    k.pop()
def tower_(k, r):
    x, z = TOWER; k.ch = 'tower'; k.push(x, -z, 0); hh = 10.6; c = (.36, .37, .35); f = lambda zz: 2.1 - .35 * zz / hh
    for i in range(4):
        a = math.pi / 4 + i * math.pi / 2; b = a + math.pi / 2; p = lambda an, zz: np.array([math.cos(an) * f(zz) * math.sqrt(2), math.sin(an) * f(zz) * math.sqrt(2), zz]); k.use('paint', c, .8).tube(p(a, 0), p(a, hh), .14, 9, .12, caps=False); k.use('conc', (.30, .29, .27)).box((*(p(a, 0)[:2]), .14), (.75, .75, .4), rot=(0, 0, a), no='-z'); k.use('paint', c, .8)
        for z0, z1 in ((.6, 3.8), (3.8, 7.1), (7.1, 10.4)): k.tube(p(a, z1), p(b, z1), .055, 6, caps=False).tube(p(a, z0), p(b, z1), .022, 4, caps=False).tube(p(b, z0), p(a, z1), .022, 4, caps=False)
    k.tube((0, 0, .1), (0, 0, hh), .18, 10, caps=False); k.use('wood', (.33, .26, .18), .8).tube((0, 0, hh - .02), (0, 0, hh + .12), 3.55, 24, smooth=False); T0 = hh + .12; rr = 2.8; H3 = 3.9; k.use('rusty', (.44, .45, .41), .9); k.lathe([(rr, T0), (rr, T0 + .9)], 32); k.lathe([(rr, T0 + 2.8), (rr, T0 + H3)], 32); a = np.linspace(0, math.tau, 33); ring = lambda q, zz: np.stack([np.cos(a) * q, np.sin(a) * q, a * 0 + zz], 1); V = np.stack([ring(rr, T0 + .9), ring(rr, T0 + 2.8)], 1); uvx = np.stack(np.broadcast_arrays((a / math.tau * 2 % 1.00001)[:, None], np.array([0., 1.])[None]), -1); uvx = np.stack(np.broadcast_arrays((a / math.tau)[:, None], np.array([0., 1.])[None]), -1); k.use('gotw', (.44, .45, .41), 1.9).patch(V, np.stack(np.broadcast_arrays((a * rr)[:, None], np.array([0, 1.9])[None]), -1), c=(0, 0, T0 + 1.8), smooth=True, uvx=uvx)
    k.use('paint', (.36, .20, .13), .9).lathe([(rr + .16, T0 + H3), (rr * .55, T0 + H3 + .85), (.25, T0 + H3 + 1.45), (.02, T0 + H3 + 1.5)], 24); k.use('bareR', (.30, .28, .26), .8); [k.lathe([(rr + .025, T0 + q), (rr + .025, T0 + q + .08)], 32) for q in (.05, .84, 2.8, H3 - .12)]; k.use('paint', c, .7); [k.tube((math.cos(q) * 3.45, math.sin(q) * 3.45, T0), (math.cos(q) * 3.45, math.sin(q) * 3.45, T0 + 1.05), .018, 4, caps=False) for q in np.linspace(0, math.tau, 21)[:-1]]; b = np.linspace(0, math.tau, 25); [k.tubeP(np.stack([np.cos(b) * 3.45, np.sin(b) * 3.45, b * 0 + T0 + q], 1), .02, 4) for q in (.55, 1.05)]; [k.tube((-3.0, s * .2, 0), (-3.0, s * .2, T0 + 1.0), .025, 5, caps=False) for s in (-1, 1)]; k.lod = 1; [k.tube((-3.0, -.2, q), (-3.0, .2, q), .014, 4, caps=False) for q in np.arange(.4, T0 + .9, .40)]; k.lod = 0; k.use('rusty', (.3, .28, .25)).tubeP([(0, 0, 1.0), (-.5, 0, .5), (-1.0, 0, .03), (-TOWER[0] + 29.0 + .2, 0, .03)], .12, 8); k.pop()
def roadends(k, r):
    for x, y, a in ((139.5, 0, -math.pi / 2), (-139.5, 0, math.pi / 2), (0, 139.5, 0), (0, -139.5, math.pi)):
        k.ch = 'rock_' + q4(x + .1, -y + .1); k.push(x, y, 0, a=a); k.use('pwoodw', (.55, .52, .45), .9); [k.box((u, 0, .75), (.12, .12, 1.5), no='-z') for u in (-3.4, -1.2, 1.2, 3.4)]; [k.box((s * 2.3, -.08, zz), (2.6, .05, .2), rot=(0, r.normal(0, .02), 0)) for s in (-1, 1) for zz in (.65, 1.2)]; k.front_pic('roadout', 0, .75, 2.3, y=-.10, q=2); k.use('wood', (.34, .27, .18)).box((0, -.06, 1.13), (2.34, .06, .82), no='-y'); k.pop()
OBJ = None
def street(M, size=2048):
    k = TK('o_street', M, size); r = R_(71)
    for x, z in POSTS: post(k, x, z, r)
    for b in Y.IDS: boardwalk(k, b, r)
    [bench_(k, *q, r) for q in BENCHES]; [yardthing(k, *q) for q in Y.YARD]; fountain(k, r); pumps(k, r); masts(k, r); return k
def railyard(M, size=2048):
    k = TK('o_rail', M, size); r = R_(72); rails(k, r); [boxcar(k, *q, c, r) for q, c in zip(CARS, ((.26, .085, .050), (.10, .16, .135), (.30, .12, .055)))]; tower_(k, r); return k
