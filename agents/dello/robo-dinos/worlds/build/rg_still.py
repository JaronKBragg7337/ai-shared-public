# everything in the yard that never moves. K builders: hall (shell), gear (inside and close by), yard (containers, blocks, tower...), rock (berm, edge). vc = small and leafy things
from rg_k import *
from rg_truck import truck
from rg_layout import *
import rg_layout as Y
COL = dict(rust=(.20, .085, .045), blue=(.045, .115, .20), green=(.075, .145, .085), sand=(.42, .32, .19), red=(.30, .050, .035), grey=(.27, .285, .28), steel=(.15, .20, .215), yel=(.58, .35, .035), white=(.55, .54, .50), dark=(.035, .036, .038), hall=(.27, .33, .33), hall2=(.20, .25, .255))
def mats():
    Mt = dict(paint=m_metal('paint', .35), rusty=m_metal('rusty', .95, chalk=.45, edge=.9), clean=m_metal('clean', .10, .38, chalk=.12, edge=.55, dirt=.35, streak=.6), ribH=m_metal('ribH', .47, ribs=.25, depth=.035, chalk=.5, edge=0, dirt=.9), ribI=m_metal('ribI', .16, ribs=.25, depth=.035, chalk=.2, edge=0, dirt=.45, streak=.7), ribC=m_metal('ribC', .42, ribs=.28, depth=.034, chalk=.45, edge=0, dirt=.9), ribN=m_metal('ribN', .42, ribs=.28, depth=.034, chalk=.45, edge=0, dirt=.9, nums=EXR + '/rg_nums.png'), bare=m_bare('bare'), bareR=m_bare('bareR', .5, .9), conc=m_conc('conc'), wood=m_wood('wood'), rubber=m_rubber('rubber'), glass=flat('glassd', (.018, .024, .028), .12), sign=m_mask('sign', EXR + '/rg_sign.png', (.040, .105, .165), (.62, .60, .54), .35), tower=m_mask('towertxt', EXR + '/rg_tower.png', None, (.055, .10, .15), .45), nums=m_mask('nums', EXR + '/rg_nums.png', None, (.60, .58, .52), .5, ribs=.28), plan=m_mask('plan', EXR + '/rg_plan.png', (.030, .085, .190), (.62, .66, .70), .1), numflat=m_mask('numflat', EXR + '/rg_nums.png', None, (.60, .58, .52), .3), fibre=mat('fibre', lambda g: g.bsdf(col=g.mix(g.mr(g.noise(g.pos(), .8, 6, .65), .4, .65), (.46, .47, .42), (.27, .24, .18)), rough=.5)), pane=mat('pane', lambda g: g.emis((1.0, .97, .88), g.mul(3.6, g.add(.45, g.mul(g.noise(g.map(g.pos(), scale=(.6, 1.5, .6)), 1.1, 6, .68), 1.0))))), lamp=glow('lampf', (1, .88, .70), 260))
    Mt['cloth'] = mat('cloth', lambda g: g.bsdf(col=g.vm('SCALE', g.attr('col', 'Color'), scale=g.add(.6, g.mul(g.noise(g.pos(), 2, 6, .65), .8))), rough=.9, normal=g.bump(g.noise(g.pos(), 1.6, 5, .6), .12, .8)))
    return Mt
def hall(M):
    k = K('hall'); H = HALL; x0, x1, y0, y1, E, RH = H['x0'], H['x1'], H['y0'], H['y1'], H['eave'], H['ridge']; cx = (x0 + x1) / 2; hw = (x1 - x0) / 2; dx0, dx1 = H['door']; DH = H['dh']; D = y1 - y0; cy = (y0 + y1) / 2; sl = (RH - E) / hw; ang = math.atan(sl)
    byY = lambda V: np.stack([V[..., 1], V[..., 2], V[..., 0] * 0], -1); byX = lambda V: np.stack([V[..., 0], V[..., 2], V[..., 1] * 0], -1); hc, hi = COL['hall'], (.46, .48, .44)
    def wall(p, q, za, zb, nrm):  # two skins, each its own colour and light. p,q on the floor plan; za,zb = top heights
        p = np.array(p, float); q = np.array(q, float); L = np.linalg.norm(q - p); n = np.array(nrm, float); n_ = max(1, int(L / 6)); u = np.linspace(0, 1, n_ + 1); base = lambda off: [(p + (q - p) * t + n * off) for t in u]; zb0 = wall.z0
        for off, sg, m_, c_ in ((.06, 1, 'ribH', hc), (-.06, -1, 'ribI', hi)):
            k.mat(M[m_], c_, q=1.0 if sg > 0 else .95); b = base(off); V = np.zeros((n_ + 1, 2, 3)); 
            for i, t in enumerate(u): V[i, 0] = (*b[i], zb0); V[i, 1] = (*b[i], za + (zb - za) * t)
            k.patch(V, np.stack([np.repeat(u[:, None] * L, 2, 1), V[..., 2]], -1), n=(*(n * sg), 0), loc=np.stack([np.repeat((u * L)[:, None], 2, 1) + p.sum(), V[..., 2], V[..., 2] * 0], -1))
    wall.z0 = 1.0; wall((x0, y0), (x0, y1), E, E, (-1, 0)); wall((x1, y0), (x1, y1), E, E, (1, 0)); wall((x0, y1), (cx, y1), E, RH, (0, 1)); wall((cx, y1), (x1, y1), RH, E, (0, 1)); wall((x0, y0), (dx0, y0), E, E + sl * (dx0 - x0), (0, -1)); wall((dx1, y0), (x1, y0), E + sl * (x1 - dx1), E, (0, -1)); wall.z0 = DH + .25; wall((dx0, y0), (cx, y0), E + sl * (dx0 - x0), RH, (0, -1)); wall((cx, y0), (dx1, y0), RH, E + sl * (x1 - dx1), (0, -1))
    k.mat(M['conc'], (.21, .20, .185), q=.9); k.box((x0, cy, .5), (.34, D + .3, 1.0), no='-z'); k.box((x1, cy, .5), (.34, D + .3, 1.0), no='-z'); k.box((cx, y1, .5), (x1 - x0 - .3, .34, 1.0), no='-z'); k.box(((x0 + dx0) / 2, y0, .5), (dx0 - x0 - .3, .34, 1.0), no='-z'); k.box(((x1 + dx1) / 2, y0, .5), (x1 - dx1 - .3, .34, 1.0), no='-z')
    # roof: ribbed steel with rows of light panels
    ys = [y0 - .5]; 
    for i in range(5): c = y0 + D * (i + .5) / 5; ys += [c - .62, c + .62]
    ys += [y1 + .5]; ov = .55
    for s in (-1, 1):
        for i in range(len(ys) - 1):
            pane = i % 2 == 1; a, b = ys[i], ys[i + 1]; X_ = [0, .9, hw - 1.2, hw + ov] if pane else [0, hw + ov]
            for j in range(len(X_) - 1):
                u0, u1 = X_[j], X_[j + 1]; lit = pane and j == 1; pt = lambda u, y, o: (cx + s * u, y, RH - sl * u + o); lc = lambda pts: [(p[1], p[0], 0) for p in pts]
                top = [pt(u0, a, .17), pt(u1, a, .17), pt(u1, b, .17), pt(u0, b, .17)]; bot = [pt(u0, a, .05), pt(u1, a, .05), pt(u1, b, .05), pt(u0, b, .05)]
                k.mat(M['fibre'] if lit else M['ribH'], COL['hall2'], q=.62).quad(top, n=(0, 0, 1), loc=lc(top)); k.mat(M['pane'] if lit else M['ribI'], hi, q=.7).quad(bot, n=(0, 0, -1), loc=lc(bot))
        k.mat(M['paint'], COL['hall2'], q=.8); e_ = (cx + s * (hw + ov), RH - sl * (hw + ov)); k.box((e_[0], cy, e_[1] + .08), (.10, D + 1.1, .22)); k.box((e_[0] + s * .10, cy, e_[1] + .04), (.18, D + 1.1, .16), no='+z')
        for y in (y0 - .5, y1 + .5): p, q = Vector((cx, y, RH + .10)), Vector((e_[0], y, e_[1] + .10)); m_ = (p + q) / 2; k.box(m_, ((q - p).length, .06, .30), rot=(0, s * ang, 0))
        k.tube((e_[0] + s * .02, y0 + .2, E - .4), (e_[0] - s * .42, y0 + .2, E - .9), .06, 7, caps=False).tube((e_[0] - s * .42, y0 + .2, E - .9), (e_[0] - s * .42, y0 + .2, .25), .06, 7, caps=False)
    k.mat(M['paint'], COL['hall2']).box((cx, cy, RH + .20), (.55, D + 1.0, .10))
    for y in (35, 42, 49): k.mat(M['bareR'], (.45, .46, .46), q=1.0).lathe([(.30, 0), (.30, .35), (.42, .42), (.46, .62), (.40, .82), (.12, .95), (0, .97)], 12) if False else (k.push(cx, y, RH + .22), k.lathe([(.28, 0), (.28, .35), (.42, .42), (.46, .62), (.40, .82), (.12, .95), (.01, .97)], 12), k.pop())
    # steel: portal frames, purlins, girts, bracing, crane rails
    k.mat(M['paint'], COL['steel'], q=.62)
    for y in (y0 + .35, 36, 42, 48, y1 - .35):
        for s in (-1, 1): X0 = cx + s * (hw - .28); k.beam((X0, y, 0), (X0, y, E - .05), .36, .2, .03, up=(1, 0, 0)); k.beam((X0, y, E - .30), (cx, y, RH - .30), .30, .18, .03); k.box((X0, y, .05), (.6, .45, .1), no='-z'); k.beam((cx + s * (hw - 2.0), y, E - .30 + 2.0 * sl - .1), (cx + s * (hw - .35), y, E - 1.7), .16, .12, .02)
    for s in (-1, 1):
        for u in (1.6, 3.7, 5.8, 7.9): k.box((cx + s * u, cy, RH - sl * u - .10), (.09, D - .3, .18), rot=(0, s * ang, 0))
        for z in (3.2, 5.6, 8.0): k.box((cx + s * (hw - .10), cy, z), (.07, D - .3, .13))
        k.beam((cx + s * (hw - .95), y0 + .3, 8.6), (cx + s * (hw - .95), y1 - .3, 8.6), .42, .22, .035)
        for y in (y0 + .35, 36, 42, 48, y1 - .35): k.box((cx + s * (hw - .7), y, 8.30), (.7, .16, .18))
        for a, b in ((36, 42), (48, y1 - .35)): k.tube((cx + s * (hw - .16), a, .6), (cx + s * (hw - .16), b, 8.0), .03, 5, caps=False).tube((cx + s * (hw - .16), b, .6), (cx + s * (hw - .16), a, 8.0), .03, 5, caps=False)
    for x in (cx - 5, cx, cx + 5): k.beam((x, y1 - .3, 0), (x, y1 - .3, E + 1.0), .24, .16, .025, up=(0, 1, 0))
    for z in (3.2, 5.6, 8.0): k.box((cx, y1 - .12, z), (2 * hw - .5, .07, .13))
    # door frame, rolled-up door, posts, sign
    k.mat(M['paint'], COL['yel'], q=.8)
    for x, s in ((dx0, 1), (dx1, -1)):
        for j in range(12): k.mat(M['paint'], COL['yel'] if j % 2 else COL['dark']).box((x - s * .02, y0, .42 + j * .84), (.26, .42, .84), caps=j in (0, 11))
        k.push(x - s * .55, y0 - .75); [k.mat(M['paint'], COL['yel'] if j % 2 else COL['dark'], q=1).tube((0, 0, j * .24), (0, 0, j * .24 + .24), .11, 10, caps=False) for j in range(5)]; k.disc((0, 0, 1.2), (0, 0, 1), .11, 0, 10); k.pop()
    k.mat(M['paint'], COL['steel'], q=.9).box((cx, y0 + .02, DH + .16), (dx1 - dx0 + .5, .40, .34)); k.mat(M['ribI'], (.33, .35, .34)).tube((dx0 + .1, y0 + .72, DH + .55), (dx1 - .1, y0 + .72, DH + .55), .42, 14); k.mat(M['paint'], COL['dark']).box((dx0 - .15, y0 + .7, DH + .5), (.12, .9, 1.0)).box((dx1 + .15, y0 + .7, DH + .5), (.12, .9, 1.0))
    k.mat(M['sign'], q=2.2); w = 9.6; h = 1.2; z = 11.55; p = [(cx - w / 2, y0 - .17, z - h / 2), (cx + w / 2, y0 - .17, z - h / 2), (cx + w / 2, y0 - .17, z + h / 2), (cx - w / 2, y0 - .17, z + h / 2)]; k.quad(p, n=(0, -1, 0), uvx=[(0, 0), (1, 0), (1, 1), (0, 1)]); k.mat(M['paint'], COL['steel'], q=.8).box((cx, y0 - .13, z), (w + .12, .06, h + .12), no='-y')
    for x in (cx - 3.4, cx, cx + 3.4): k.tubeP([(x, y0 - .15, z + .75), (x, y0 - .75, z + 1.0), (x, y0 - .95, z + .86)], .022, 6); k.push(x, y0 - .98, z + .74, rx=.35); k.mat(M['paint'], COL['green']).lathe([(.05, .14), (.09, .10), (.21, 0)], 10); k.lathe([(.05, .13), (.20, 0)], 10, inside=True); k.pop(); k.mat(M['paint'], COL['steel'])
    k.mat(M['numflat'], (.27, .33, .33), q=1.6); n = 1; u0, v0 = (n % 8) / 8, 1 - (n // 8 + 1) / 8
    return k
def gearwheel(k, c, r, t, teeth=16, hub=.25, tilt=(0, 0, 0)):
    k.push(*c, a=tilt[2], rx=tilt[0], ry=tilt[1]); a = np.linspace(0, math.tau, teeth * 4 + 1); rr = np.where((np.arange(len(a)) % 4) < 2, r, r * .86); O = np.stack([np.cos(a) * rr, np.sin(a) * rr], 1); I_ = np.stack([np.cos(a), np.sin(a)], 1) * r * hub; Z = lambda P, z: np.concatenate([P, np.full((len(P), 1), z)], 1); l = np.linspace(0, math.tau * r, len(a))
    k.patch(np.stack([Z(O, 0), Z(O, t)], 1), np.stack(np.broadcast_arrays(l[:, None], np.array([0, t])[None]), -1), c=(0, 0, t / 2))
    for z, s in ((0, -1), (t, 1)): k.patch(np.stack([Z(I_, z), Z(O, z)], 1), np.stack([I_, O], 1), n=(0, 0, s))
    k.tube((0, 0, -t * .25), (0, 0, t * 1.25), r * hub * 1.05, 10); k.pop()
def claw(k, p, a, s=1.0, m=None):
    k.push(*p, a=a, sc=s); u = np.linspace(0, 1, 7); k.tubeP(np.stack([u * .9, 0 * u, .16 + .30 * np.sin(u * 2.4) - .1 * u], 1), .13 * (1 - u) ** .7 + .012, 8); k.tube((-.12, -.16, .16), (-.12, .16, .16), .13, 10); k.box((-.3, 0, .13), (.35, .22, .24)); k.pop()
def legpart(k, M, p, a, L=1.9, c=(.30, .05, .035), up=False):
    k.push(*p, a=a, ry=(-math.pi / 2 if up else 0)); k.mat(M['bare'], (.42, .42, .43)).tube((0, 0, .32), (L, 0, .32), .11, 10).tube((0, -.24, .32), (0, .24, .32), .25, 14).tube((L, -.2, .32), (L, .2, .32), .19, 12); k.mat(M['clean'], c).box((L * .5, 0, .42), (L * .62, .44, .30)).box((L * .42, 0, .60), (L * .40, .34, .14)); k.mat(M['bare'], (.6, .6, .6)).tube((.15, .19, .16), (L * .8, .19, .16), .035, 6).mat(M['paint'], COL['dark']).tube((.15, .19, .16), (L * .45, .19, .16), .06, 8); k.pop()
def tyre(k, z, r=.55, w=.25, j=(0, 0), seg=12):
    k.push(j[0], j[1], z); k.lathe([(r * .58, .03), (r * .72, 0), (r * .94, .02), (r, .06), (r, w - .06), (r * .94, w - .02), (r * .72, w), (r * .58, w - .03)], seg); k.lathe([(r * .58, .03), (r * .58, w - .03)], seg, inside=True); k.pop()
def drum(k, M, x, y, c, z=0): k.push(x, y, z); k.mat(M['paint'], c).lathe([(.285, .0), (.285, .27), (.30, .29), (.285, .31), (.285, .57), (.30, .59), (.285, .61), (.285, .87)], 14); k.disc((0, 0, .85), (0, 0, 1), .285, 0, 14); k.pop()
def gear(M):
    k = K('gear'); H = HALL; r = R_(17); cx, cy = 7, 42; x0, x1, y1 = H['x0'], H['x1'], H['y1']; wd = (.42, .31, .19)
    # crane high up, parked over the back half
    k.mat(M['clean'], COL['yel'], q=.8); yc = 48.6
    for o in (-.75, .75): k.box((cx, yc + o, 9.25), (15.6, .34, .62))
    for s in (-1, 1): k.box((cx + s * 8.05, yc, 9.0), (.34, 2.6, .36)); [k.mat(M['bareR'], (.3, .3, .3)).tube((cx + s * 7.97, yc + o, 8.92), (cx + s * 8.13, yc + o, 8.92), .15, 10) for o in (-1.0, 1.0)]; k.mat(M['clean'], COL['yel'])
    tx = 9.6; k.box((tx, yc, 9.72), (1.5, 1.9, .28)).mat(M['paint'], COL['blue']).tube((tx - .55, yc, 10.1), (tx + .55, yc, 10.1), .27, 12).mat(M['paint'], COL['dark']).box((tx + .3, yc + .6, 10.0), (.5, .4, .4))
    for o in (-.16, .16): k.mat(M['bareR'], (.2, .2, .2), q=1).tube((tx + o, yc, 9.0), (tx + o * .7, yc, 7.15), .014, 4, caps=False)
    k.mat(M['clean'], COL['yel'], q=1.2).box((tx, yc, 6.98), (.42, .24, .42)); k.mat(M['bareR'], (.22, .22, .22)).tubeP([(tx, yc, 6.8), (tx, yc, 6.6), (tx + .17, yc, 6.44), (tx + .10, yc, 6.25), (tx - .10, yc, 6.27), (tx - .15, yc, 6.40)], .045, 7)
    # lamps on the frames
    for x in (3.0, 11.0):
        for y in (33.0, 39.0, 45.0, 51.5): k.push(x, y, 11.0); k.mat(M['paint'], COL['dark'], q=.8).lathe([(.10, .42), (.14, .22), (.30, .02)], 12).tube((0, 0, .42), (0, 0, 1.4), .012, 4, caps=False).mat(M['lamp']).disc((0, 0, .03), (0, 0, -1), .28, 0, 12); k.pop()
    def bench(x, y, w, a):
        k.push(x, y, 0, a=a); k.mat(M['wood'], wd, q=1.1).box((0, 0, .90), (w, .82, .08)); k.mat(M['paint'], COL['steel'], q=.9)
        for sx in (-1, 1): [k.box((sx * (w / 2 - .08), sy * .33, .43), (.08, .08, .86), no='-z') for sy in (-1, 1)]; k.box((sx * (w / 2 - .08), 0, .2), (.06, .6, .06))
        k.box((0, .1, .28), (w - .1, .55, .04)); k.mat(M['wood'], (.30, .22, .14)).box((0, .43, 1.55), (w, .03, 1.15), no='+y'); k.mat(M['clean'], COL['red']).box((-w * .28, -.02, .58), (.62, .62, .52)); [k.mat(M['bare'], (.5, .5, .5), q=1.2).box((-w * .28, -.35, .42 + i * .16), (.4, .03, .02), no='+y') for i in range(3)]
        for i in range(11): c = [COL['dark'], COL['yel'], COL['red'], COL['blue'], (.4, .4, .4)][r.integers(5)]; k.mat(M['clean'] if r.random() < .6 else M['bare'], c, q=1.1).box((r.uniform(-.46, .46) * w, r.uniform(-.28, .24), .94 + .07), (r.uniform(.08, .38), r.uniform(.06, .24), r.uniform(.05, .22)), rot=(0, 0, r.uniform(0, 3)), no='-z')
        for i in range(12): k.mat(M['bare'], [(.45, .45, .45), (.10, .10, .10), (.4, .06, .04)][r.integers(3)], q=1.2).box((r.uniform(-.46, .46) * w, .40, r.uniform(1.2, 1.95)), (r.uniform(.03, .06), .03, r.uniform(.14, .42)), rot=(0, r.normal(0, .06), 0), no='+y')
        k.mat(M['paint'], COL['dark']).box((w * .3, .1, 1.06), (.26, .2, .22), no='-z').tube((w * .3 - .22, .1, 1.1), (w * .3 + .25, .1, 1.1), .05, 7); k.pop()
    for y in (33.2, 37.0, 40.8): bench(x0 + .85, y, 3.2, math.pi / 2)
    # tall press and lockers on the left, near the back
    k.push(x0 + .8, 44.4, 0, a=math.pi / 2)
    for i in range(5): k.mat(M['clean'], COL['blue'], q=.9).box((-1.2 + i * .56, 0, .98), (.54, .5, 1.92), no='-z'); k.mat(M['bare'], (.5, .5, .5)).box((-1.2 + i * .56 + .18, -.27, 1.05), (.03, .03, .16), no='+y')
    k.pop(); k.push(x0 + 1.0, 47.6, 0); k.mat(M['clean'], COL['green'], q=.9).box((0, 0, .35), (1.1, 1.6, .7), no='-z').box((-.35, 0, 1.6), (.35, 1.5, 1.8)).box((0, 0, 2.6), (1.05, 1.5, .4)).mat(M['bare'], (.55, .55, .55)).tube((.15, 0, 1.4), (.15, 0, 2.4), .14, 12).box((.12, 0, .74), (.7, 1.2, .1)); k.pop()
    # spares: shelves on the right with robot parts, big pieces on the floor in front of the back wall
    def rack(y, w=3.4, h=4.4):
        k.push(x1 - .95, y, 0, a=-math.pi / 2); k.mat(M['paint'], COL['blue'], q=.8)
        for sx in (-1, 1): [k.box((sx * w / 2, sy * .5, h / 2), (.09, .08, h), no='-z') for sy in (-1, 1)]; [k.box((sx * w / 2, 0, z), (.05, .95, .06)) for z in (.7, 2.0, 3.3)]
        for iz, z in enumerate((.18, 1.62, 3.06)):
            k.mat(M['clean'], COL['yel'], q=.8); [k.box((0, sy * .5, z), (w - .1, .05, .13)) for sy in (-1, 1)]; k.mat(M['wood'], wd).box((0, 0, z + .08), (w - .1, .95, .03)); z += .10; u = -w / 2 + .15
            while u < w / 2 - .55:
                t = r.random(); q_ = r.uniform(.45, 1.0)
                if t < .20: gearwheel(k.mat(M['bareR'], (.33, .32, .31), q=1), (u + .45, .28, z + .46), .45, .14, 14, tilt=(math.pi / 2 - .12, 0, 0)); u += .95
                elif t < .36: claw(k.mat(M['bare'], (.46, .45, .43), q=1), (u + .3, r.uniform(-.2, .1), z), r.uniform(-.4, .4), .8); u += .95
                elif t < .55 and u < w / 2 - 1.6: legpart(k, M, (u + .2, -.05, z), r.normal(0, .05), 1.25, [COL['red'], COL['sand'], COL['green']][r.integers(3)]); u += 1.75
                elif t < .72: k.mat(M['wood'], (.38, .28, .17), q=.9).box((u + q_ / 2, 0, z + .28), (q_, .8, .56), rot=(0, 0, r.normal(0, .04)), no='-z'); u += q_ + .08
                elif t < .86: k.mat(M['clean'], [COL['red'], COL['blue'], COL['sand']][r.integers(3)], q=1).push(u + .36, 0, z); k.lathe([(.30, 0), (.34, .10), (.34, .34), (.22, .46), (.10, .50), (.10, .60)], 12); k.pop(); u += .78
                else: k.mat(M['clean'], [COL['dark'], COL['green'], COL['grey']][r.integers(3)], q=.9).box((u + q_ / 2, .05, z + .22), (q_, .7, .44), no='-z'); u += q_ + .1
        k.pop()
    for y in (33.0, 36.8, 41.6, 45.4): rack(y)
    # back wall: a spare robot head, a row of tail rings, legs that lean, gas bottles, compressor
    k.push(3.1, 52.3, 0, a=.0); k.mat(M['paint'], COL['steel'], q=.9); [k.box((sx * 1.0, sy * .4, .35), (.1, .1, .7), no='-z') for sx in (-1, 1) for sy in (-1, 1)]; k.box((0, 0, .72), (2.4, 1.0, .1)); k.mat(M['clean'], COL['red'], q=1.2).box((-.5, 0, 1.35), (1.1, .95, .95)).box((.62, 0, 1.30), (1.3, .72, .5)).box((.62, 0, 1.62), (1.1, .5, .16), rot=(0, .08, 0)); k.mat(M['bare'], (.40, .40, .41)).box((.45, 0, .93), (1.6, .62, .22)).tube((-.55, -.56, 1.1), (-.55, .56, 1.1), .2, 12); k.mat(M['glass']).box((.02, -.40, 1.62), (.26, .16, .14)); [k.mat(M['bare'], (.62, .60, .54)).tube((1.2 - i * .17, -.34, 1.08), (1.2 - i * .17, -.36, .93), .045, 6, .006) for i in range(7)]; k.pop()
    for i in range(6): s_ = .62 - i * .06; k.push(5.6 + i * .52, 52.9, s_ * .98, ry=math.pi / 2 - .08); k.mat(M['clean'], COL['sand'] if i % 3 else COL['red'], q=1).lathe([(s_ * .7, 0), (s_, .05), (s_, .28), (s_ * .7, .33)], 14); k.mat(M['bareR'], (.3, .3, .3)).lathe([(s_ * .7, .33), (s_ * .7, 0)], 14, inside=True); k.pop()
    legpart(k, M, (9.6, 52.9, .1), 0, 2.4, COL['red'], up=True); legpart(k, M, (10.6, 53.0, .1), .2, 2.6, COL['sand'], up=True); gearwheel(k.mat(M['bareR'], (.35, .34, .33), q=1), (12.0, 53.3, 1.05), 1.0, .22, 22, tilt=(math.pi / 2 + .12, 0, 0)); gearwheel(k, (12.9, 52.6, .70), .66, .2, 16, tilt=(math.pi / 2 + .25, 0, .3))
    for i in range(4): k.push(.2 + i * .33, 53.3, 0); k.mat(M['clean'], [COL['green'], COL['dark'], COL['red'], COL['dark']][i], q=1).lathe([(.13, 0), (.13, 1.25), (.09, 1.40), (.04, 1.45), (.04, 1.6)], 10); k.pop()
    k.mat(M['paint'], COL['steel']).box((.7, 53.45, .9), (1.6, .04, .06)); k.push(-.6, 51.4, 0); k.mat(M['clean'], COL['blue'], q=1).tube((0, -.8, .75), (0, .8, .75), .32, 14).mat(M['paint'], COL['dark']).box((0, .1, 1.25), (.4, .7, .4)).box((0, 0, .2), (.5, 1.3, .1)); k.pop()
    k.mat(M['wood'], (.26, .18, .11), q=1).box((4.50, 53.80, 2.75), (3.1, .05, 1.8), no='+y'); k.mat(M['plan'], q=2.0).quad([(3.03, 53.765, 1.92), (5.97, 53.765, 1.92), (5.97, 53.765, 3.58), (3.03, 53.765, 3.58)], n=(0, -1, 0), uvx=[(0, 0), (1, 0), (1, 1), (0, 1)])
    k.mat(M['clean'], COL['red'], q=1).box((x0 + .35, 31.2, 1.35), (.25, .5, .8)).mat(M['paint'], COL['grey']).box((x1 - .3, 30.95, 1.5), (.25, .7, 1.1))
    # ---- outside, close to the hall: office box, generator, fuel tank, spools
    x, y, a = CABIN; k.push(x, y, 0, a=R(a)); c = (.50, .50, .46); k.mat(M['paint'], c, q=.85).box((0, 0, 1.50), (6.06, 2.44, 2.5)); [k.mat(M['paint'], COL['hall2']).box((sx * 2.95, sy * 1.15, 1.48), (.18, .18, 2.62)) for sx in (-1, 1) for sy in (-1, 1)]; k.box((0, 0, .16), (6.0, 2.3, .16)); [k.mat(M['conc'], (.3, .29, .27)).box((sx * 2.5, sy * .8, .05), (.4, .4, .2), no='-z') for sx in (-1, 1) for sy in (-1, 1)]; k.mat(M['ribH'], COL['hall2']).box((0, 0, 2.82), (6.3, 2.7, .10), lf=lambda V: V)
    for s in (-1, 1):   # both long sides get windows; the side facing the yard gets the door
        for wx in ((-1.6, 1.7) if s > 0 else (-1.9, .2)): k.mat(M['paint'], (.6, .6, .57), q=1.3).box((wx, s * 1.24, 1.75), (1.35, .07, 1.0)).mat(M['glass'], q=1).box((wx - .31, s * 1.262, 1.75), (.56, .05, .84)).box((wx + .31, s * 1.262, 1.75), (.56, .05, .84)); k.mat(M['paint'], COL['steel']); [k.tube((wx - .62 + i * .155, s * 1.33, 1.22), (wx - .62 + i * .155, s * 1.33, 2.28), .010, 4, caps=False) for i in range(9)]
    k.mat(M['paint'], COL['blue'], q=1.3).box((1.95, -1.25, 1.35), (.95, .07, 2.05)).mat(M['bare'], (.6, .6, .6)).box((1.6, -1.31, 1.3), (.05, .06, .18)); k.mat(M['wood'], wd).box((1.95, -1.75, .14), (1.5, .9, .16)); k.mat(M['paint'], (.55, .55, .52)).box((3.25, .3, 2.1), (.42, .9, .62)).mat(M['paint'], COL['dark']).push(3.475, .3, 2.1, ry=math.pi / 2); k.disc((0, 0, 0), (0, 0, 1), .25, 0, 12); k.pop(); k.pop()
    x, y, a = GEN; k.push(x, y, 0, a=R(a)); k.mat(M['paint'], COL['yel'], q=.9).box((0, 0, 1.12), (3.4, 1.45, 1.5)).mat(M['paint'], COL['dark']).box((0, 0, .25), (3.7, 1.5, .26)); [k.box((-1.1 + i * .16, -.735, 1.2), (.05, .03, .9), no='+y') for i in range(8)]; k.tube((1.1, .2, 1.85), (1.1, .2, 2.5), .07, 8).tubeP([(1.1, .2, 2.45), (1.1, .2, 2.62), (1.25, .2, 2.7)], .08, 8); k.mat(M['bare'], (.4, .4, .4)).box((.7, -.745, 1.3), (.6, .03, .5), no='+y'); k.pop()
    x, y, a = FUEL; k.push(x, y, 0, a=R(a)); k.mat(M['rusty'], (.42, .40, .35), q=.9).tube((-1.7, 0, 1.15), (1.7, 0, 1.15), .68, 18).mat(M['paint'], COL['steel']); [k.box((sx * 1.1, 0, .33), (.16, 1.2, .66), no='-z') for sx in (-1, 1)]; k.tube((.2, 0, 1.8), (.2, 0, 1.98), .14, 9).tube((-1.75, 0, .7), (-2.0, 0, .7), .05, 6); k.pop()
    for x, y, a in SPOOLS:
        k.push(x, y, 0, a=a); k.mat(M['wood'], (.40, .30, .19), q=.9)
        if a: k.push(0, 0, .85, rx=math.pi / 2); k.lathe([(.42, -.42), (.42, .42)], 14); [k.tube((0, 0, s * .45 - .04), (0, 0, s * .45 + .04), .85, 18, smooth=False) for s in (-1, 1)]; k.pop()
        else: k.lathe([(.42, .08), (.42, .9)], 14); k.tube((0, 0, 0), (0, 0, .08), .85, 18, smooth=False).tube((0, 0, .9), (0, 0, .98), .85, 18, smooth=False); k.mat(M['rubber'], (.03, .03, .032)).lathe([(.42, .1), (.66, .14), (.70, .45), (.66, .84), (.42, .88)], 14)
        k.pop()
    for x, y, a, c in ((-1.0, 28.6, 0, COL['blue']), (-1.65, 28.8, 0, COL['rust']), (-1.3, 28.1, 0, COL['blue']), (15.3, 28.6, 0, COL['red'])): drum(k, M, x, y, c)
    return k
def container(k, M, x, y, l, a, L, c, n, r):
    H_ = CH; W = CW; col = np.array(COL[c]) * r.uniform(.85, 1.15); k.push(x, y, l * H_, a=R(a) + (math.pi if r.random() < .5 else 0)); hl, hw = L / 2 - .05, W / 2 - .05; P = [(-hl, -hw), (hl, -hw), (hl, hw), (-hl, hw)]; k.mat(M['ribC'], col, q=1.0); 
    for i in (0, 2, 3): p, q = np.array(P[i]), np.array(P[(i + 1) % 4]); w = np.linalg.norm(q - p); m_ = (p + q) / 2; s0 = w - 2.32 if i == 0 else 1.08; uv = lambda s_, z: ((s_ - s0) / 1.24, (z - 1.52) / .62); k.mat(M['ribN' if i != 3 else 'ribC'], col, q=1.0); k.quad([(*p, .12), (*q, .12), (*q, H_ - .10), (*p, H_ - .10)], n=(*m_, 0), loc=[(.03, 0, n), (w, 0, n), (w, 2.4, n), (.03, 2.4, n)], uvx=[uv(0, .12), uv(w, .12), uv(w, H_ - .10), uv(0, H_ - .10)])
    top = [(-hl, -hw, H_ - .05), (hl, -hw, H_ - .05), (hl, hw, H_ - .05), (-hl, hw, H_ - .05)]; k.mat(M['ribC'], col, q=.55).quad(top, n=(0, 0, 1), loc=[(p[0] + 30, p[1], 0) for p in top]); d = col * .8; k.mat(M['paint'], d, q=.9)
    if l: b = [(p[0], p[1], .06) for p in top]; k.mat(M['paint'], COL['dark'], q=.3).quad(b, n=(0, 0, -1)); k.mat(M['paint'], d, q=.9)
    for sx in (-1, 1): [k.box((sx * (L / 2 - .08), sy * (W / 2 - .08), H_ / 2), (.16, .16, H_), no='-z' if not l else '') for sy in (-1, 1)]; k.box((sx * (L / 2 - .05), 0, .07), (.10, W - .3, .14)); k.box((sx * (L / 2 - .05), 0, H_ - .06), (.10, W - .3, .12))
    for sy in (-1, 1): k.box((0, sy * (W / 2 - .05), .07), (L - .3, .10, .14)); k.box((0, sy * (W / 2 - .04), H_ - .05), (L - .3, .08, .10))
    k.mat(M['paint'], col, q=1.0)
    for sy in (-1, 1): k.box((L / 2 - .06, sy * .56, H_ / 2), (.07, 1.08, H_ - .30), no='-x'); k.mat(M['paint'], (.24, .24, .235), q=1.0); [k.tube((L / 2 + .01, sy * o, .12), (L / 2 + .01, sy * o, H_ - .12), .018, 5, caps=False) for o in (.26, .84)]; [k.box((L / 2 + .035, sy * (o + .12), 1.15), (.02, .28, .04)) for o in (.26, .80)]; k.mat(M['paint'], col, q=1.0)
    k.pop()
def block(k, M, x, y, z, a, r, stud=True, no='-z'):
    s = r.uniform(.8, 1.15); k.push(x, y, z, a=a); k.mat(M['conc'], (.25 * s, .24 * s, .218 * s), q=1.0).box((0, 0, .45), (1.78, .88, .895), no=no)
    if stud: [k.tube((sx * .45, 0, .89), (sx * .45, 0, .98), .15, 9, .12) for sx in (-1, 1)]
    k.pop()
def yard(M, k2):
    k = K('yard'); ky = k; r = R_(23)
    for q in CONT: container(k, M, *q, r)
    k = k2; k.stack = []; k.T = I4   # everything else shares the picture of the gear
    for x, y, a, n, lv in BLK:
        c, s = math.cos(R(a)), math.sin(R(a))
        for z in range(lv):
            m = n - z if lv > 1 else n
            for i in range(m): u = (i - (m - 1) / 2) * 1.80; block(k, M, x + c * u + r.normal(0, .03), y + s * u + r.normal(0, .03), z * .9, R(a) + r.normal(0, .022), r, z == lv - 1 or r.random() < .0)
    # water tower
    x, y = TOWER; k.push(x, y); hh = 10.0; k.mat(M['paint'], (.36, .37, .35), q=.8); f = lambda z: 2.35 - .55 * z / hh
    for i in range(4):
        a = math.pi / 4 + i * math.pi / 2; b = a + math.pi / 2; p = lambda an, z: np.array([math.cos(an) * f(z) * 1.2, math.sin(an) * f(z) * 1.2, z]); k.tube(p(a, 0), p(a, hh), .13, 9, .11, caps=False); k.mat(M['conc'], (.3, .29, .27)).box((*(p(a, 0)[:2]), .15), (.8, .8, .5), rot=(0, 0, a), no='-z'); k.mat(M['paint'], (.36, .37, .35), q=.8)
        for z0, z1 in ((.6, 3.6), (3.6, 6.7), (6.7, 9.8)): k.tube(p(a, z1), p(b, z1), .055, 6, caps=False).tube(p(a, z0), p(b, z1), .022, 4, caps=False).tube(p(b, z0), p(a, z1), .022, 4, caps=False)
    k.tube((0, 0, .2), (0, 0, hh), .16, 10, caps=False); k.mat(M['rusty'], (.36, .37, .35), q=.8).tube((0, 0, hh - .02), (0, 0, hh + .10), 3.45, 24, smooth=False); T0 = hh + .10; k.mat(M['paint'], (.50, .52, .49), q=.95); rr = 2.75; H3 = 3.5; a = np.linspace(0, math.tau, 33)
    ring = lambda q, z: np.stack([np.cos(a) * q, np.sin(a) * q, a * 0 + z], 1); l = a * rr; zz = [0, .30, 2.4, H3]; 
    for (z0, z1, m_) in ((0, .75, 'paint'), (2.55, H3, 'paint')): V = np.stack([ring(rr, T0 + z0), ring(rr, T0 + z1)], 1); k.mat(M[m_], (.50, .52, .49), q=.95).patch(V, np.stack(np.broadcast_arrays(l[:, None], np.array([z0, z1])[None]), -1), c=V.mean(0), smooth=True) if False else k.lathe([(rr, T0 + z0), (rr, T0 + z1)], 32)
    V = np.stack([ring(rr, T0 + .75), ring(rr, T0 + 2.55)], 1); uvx = np.stack(np.broadcast_arrays((a / math.tau)[:, None], np.array([0., 1.])[None]), -1); k.mat(M['tower'], (.50, .52, .49), q=1.9); C0 = np.array([[0, 0, T0 + .75]] * 33); N_ = len(k.P); k.patch(V, np.stack(np.broadcast_arrays(l[:, None], np.array([0, 1.8])[None]), -1), c=(0, 0, T0 + 1.6), smooth=True, uvx=uvx); k.P[N_]['q'] = 1.9
    k.mat(M['paint'], (.44, .46, .44), q=.9).lathe([(rr + .12, T0 + H3), (rr * .55, T0 + H3 + .75), (.25, T0 + H3 + 1.25), (.02, T0 + H3 + 1.3)], 24); k.lathe([(rr + .12, T0 + H3 + .0), (rr - .05, T0 + H3 - .02)], 24); [k.mat(M['bareR'], (.36, .36, .35)).lathe([(rr + .025, T0 + z), (rr + .025, T0 + z + .07)], 32) for z in (.68, 2.56)]
    k.mat(M['paint'], COL['steel'], q=.7); n = 20
    for i in range(n): b = i / n * math.tau; k.tube((math.cos(b) * 3.38, math.sin(b) * 3.38, T0), (math.cos(b) * 3.38, math.sin(b) * 3.38, T0 + 1.05), .018, 4, caps=False)
    b = np.linspace(0, math.tau, 25); [k.tubeP(np.stack([np.cos(b) * 3.38, np.sin(b) * 3.38, b * 0 + T0 + z], 1), .02, 4) for z in (.55, 1.05)]; lx = -2.05
    [k.tube((-3.05 + .0, s * .2 , 0), (-3.05, s * .2, T0 + 1.0), .025, 5, caps=False) for s in (-1, 1)]; [k.tube((-3.05, -.2, z), (-3.05, .2, z), .014, 4, caps=False) for z in np.arange(.4, T0 + .9, .38)]; k.pop()
    # loading platform and its ramp
    x, y, a = PLAT; k.push(x, y, a=R(a)); k.mat(M['conc'], (.245, .235, .213), q=.9).box((0, 0, .65), (9, 6, 1.3), no='-z'); V = np.array([[(-4.5, -2, 1.3), (-4.5, 2, 1.3)], [(-12, -2, .02), (-12, 2, .02)]]); k.patch(V, [[(0, 0), (0, 4)], [(7.6, 0), (7.6, 4)]], n=(0, 0, 1)); [k.quad([(-4.5, s * 2, 0), (-12, s * 2, 0), (-12, s * 2, .02), (-4.5, s * 2, 1.3)], n=(0, s, 0)) for s in (-1, 1)]; k.mat(M['paint'], COL['yel'], q=.8)
    for s in (-1, 1): p, q = Vector((-4.5, s * 1.93, 1.42)), Vector((-12, s * 1.93, .14)); k.box((p + q) / 2, ((q - p).length, .14, .22), rot=(0, -math.atan2(1.28, 7.5), 0))
    for i in range(14): k.mat(M['paint'], COL['yel'] if i % 2 else COL['dark']).box((4.42, -2.8 + i * .43, 1.31), (.16, .43, .06), caps=False)
    for yy in (-2, 0, 2): k.mat(M['rubber'], (.03, .03, .03)).box((4.62, yy, .8), (.22, .5, .6))
    k.mat(M['paint'], COL['yel'], q=.7)
    for yy in (-2.9, 2.9): [k.tube((xx, yy, 1.3), (xx, yy, 2.35), .03, 6, caps=False) for xx in np.linspace(-4.2, 3.0, 5)]; [k.tube((-4.2, yy, z), (3.0, yy, z), .03, 6, caps=False) for z in (1.85, 2.35)]
    k.mat(M['wood'], (.36, .27, .17), q=.9)
    for px, py in ((-1.5, 1.4), (-1.55, 1.38)): pass
    for lv in range(3): [k.box((-1.6, .9 + j * .26, 1.31 + lv * .15 + .11), (1.2, .1, .025)) for j in range(5)]; [k.box((-1.6 + o, 1.42, 1.31 + lv * .15 + .05), (.1, 1.1, .1)) for o in (-.52, 0, .52)]
    k.mat(M['cloth'], (.19, .22, .16), q=1).box((1.4, .9, 1.95), (2.0, 1.6, 1.25), rot=(0, 0, .12), no='-z'); k.mat(M['wood'], (.36, .27, .17)).box((1.4, .9, 1.36), (2.1, 1.7, .10), rot=(0, 0, .12)); k.pop()
    # pipes
    x, y, a = PIPES; k.push(x, y, a=R(a)); rr = .46
    for lv, (n, o) in enumerate(((4, 0), (3, .5), (2, 1))):
        for i in range(n): yy = (o + i - 1.5) * .95; z = rr + lv * .82; j = r.normal(0, .12); k.push(j, yy, z, ry=math.pi / 2); c = (.25, .24, .22) if (i + lv) % 4 else (.26, .13, .08); k.mat(M['conc'] if (i + lv) % 4 else M['rusty'], c, q=.85).lathe([(rr, -3), (rr, 3)], 16); k.lathe([(rr - .08, -3), (rr - .08, 3)], 14, inside=True); [k.disc((0, 0, s * 3), (0, 0, s), rr, rr - .08, 16) for s in (-1, 1)]; k.pop()
    k.mat(M['wood'], (.36, .27, .17)); [k.box((xx, s * 2.0, .16), (.25, .4, .32), no='-z') for xx in (-2, 2) for s in (-1, 1)]; k.pop()
    # two dead trucks sunk in the dust: one still has its bed, one a van box
    for i, (x, y, a) in enumerate(WRECKS):
        k.push(x, y, -.42, a=R(a), ry=r.normal(0, .02), rx=r.normal(0, .03)); c = ((.33, .30, .24), (.06, .115, .13))[i]; k.q = .9; truck(k, M, r, c, bed=i == 1, wheels=False)
        if i == 0: k.mat(M['ribC'], (.30, .29, .25), q=.9); c0 = (-1.6, 0, 1.98); k.box(c0, (3.7, 2.25, 2.0), lf=lambda V: np.stack([V[..., 0] + V[..., 1], V[..., 2], V[..., 1]], -1)); k.mat(M['rusty'], (.20, .19, .17)); [k.box((-1.6 + sx * 1.85, sy * 1.12, 1.98), (.09, .09, 2.06)) for sx in (-1, 1) for sy in (-1, 1)]; [k.box((-1.6, sy * 1.12, 2.98), (3.75, .09, .08)) for sy in (-1, 1)]
        k.ch = 0; k.pop()
    for x, y, n in TYRES:
        k.push(x, y, 0); k.mat(M['rubber'], (.035, .034, .034), q=.9); [tyre(k, i * .26, .55, .25, tuple(r.normal(0, .045, 2))) for i in range(n)]; k.pop()
    # number boards along the top of the range bank
    for i, yy in enumerate((9.5, 0.5, -8.5, -17.5)):
        k.push(88.2, yy, 0, a=-math.pi / 2 + r.normal(0, .05), rx=r.normal(0, .02)); k.mat(M['wood'], (.26, .19, .12), q=.9); [k.box((s * .7, .06, 3.9), (.11, .09, 3.2), no='-z') for s in (-1, 1)]; k.mat(M['numflat'], (.055, .10, .15), q=1.5); u0, v0 = ((i + 1) % 8) / 8 + .125 * .17, 1 - 1 / 8; du = .125 * .66; k.quad([(-.95, -.01, 4.15), (.95, -.01, 4.15), (.95, -.01, 5.45), (-.95, -.01, 5.45)], n=(0, -1, 0), uvx=[(u0, v0), (u0 + du, v0), (u0 + du, v0 + .125), (u0, v0 + .125)]); k.mat(M['paint'], COL['steel'], q=.7).box((0, .015, 4.8), (1.96, .04, 1.36), no='-y'); k.pop()
    # gate across the road, and posts
    x, y = GATE; k.push(x, y); k.mat(M['paint'], COL['grey'], q=.9)
    for s in (-1, 1): k.mat(M['paint'], COL['grey']).box((s * 5.6, 0, 1.7), (.28, .28, 3.4), no='-z'); k.mat(M['conc'], (.3, .29, .27)).box((s * 5.6, 0, .2), (.9, .9, .5), no='-z'); k.mat(M['paint'], COL['yel'], q=.7)
    for s in (-1, 1):
        for z in (.25, 1.4, 2.7): k.tube((s * .08, 0, z), (s * 5.4, 0, z), .045, 7, caps=False)
        [k.tube((s * u, 0, .25), (s * u, 0, 2.7), .035 if j in (0, 13) else .016, 5, caps=False) for j, u in enumerate(np.linspace(.08, 5.4, 14))]; k.tube((s * .08, 0, .25), (s * 5.4, 0, 2.7), .03, 5, caps=False)
    k.mat(M['paint'], COL['red'], q=1.4).box((0, -.02, 1.75), (1.3, .05, .8)); k.pop(); return ky
def edgerock(g):
    """the dirt's own stone: pale, dusty on top, faces chipped off and cracked, only a hint of layers. loc.z = height above the sand it stands in"""
    P = g.pos(); lz = g.sep(g.attr('loc', 'Vector'))[2]; a = g.noise(P, .30, 6, .62); b = g.noise(P, 1.9, 7, .70); f = g.noise(P, 9, 6, .74); up = g.sep(g.nor())[2]; w = g.vm('ADD', P, g.vm('SCALE', g.noise(P, .8, 5, .65, out=1), scale=1.5))
    w1 = g.vm('ADD', P, g.vm('SCALE', g.vm('SUBTRACT', g.noise(P, 1.1, 5, .7, out=1), (.5, .5, .5)), scale=.42))
    def facet(sc, zz):   # broken faces: every cell is its own small tilted plane
        n = g.n('ShaderNodeTexVoronoi', feature='F1', voronoi_dimensions='3D'); q = g.map(w1, scale=(1, 1, zz)); g.put(n.inputs['Vector'], q); g.put(n.inputs['Scale'], sc); return g.vm('DOT_PRODUCT', g.vm('SUBTRACT', q, n.outputs['Position']), g.vm('SUBTRACT', n.outputs['Color'], (.5, .5, .5))), g.sep(n.outputs['Color'])
    F1, i1 = facet(.62, 1.25); F2, i2 = facet(1.7, 1.2); F3, i3 = facet(5.0, 1.0); e1 = g.voro(g.map(w1, scale=(1, 1, 1.25)), .62, 'DISTANCE_TO_EDGE'); e2 = g.voro(g.map(w1, scale=(1, 1, 1.2)), 1.7, 'DISTANCE_TO_EDGE'); ck = g.mul(g.mr(e1, 0, .016, 1, 0), g.mr(g.noise(P, .42, 3), .50, .60)); ck2 = g.mul(g.mr(e2, 0, .020, 1, 0), g.mr(g.noise(P, .8, 4), .54, .64)); lk = g.mr(g.noise(P, .55, 4, .6), .50, .66); l = g.noise(g.map(g.vm('ADD', P, g.vm('SCALE', g.noise(P, .5, 5, .65, out=1), scale=2.2)), rot=(.13, .07, 0), scale=(.25, .25, 1)), 1.2, 6, .72)
    c = g.mix(g.mr(g.add(g.mul(a, .45), g.mul(b, .55)), .32, .68), (.158, .100, .061), (.310, .216, .138)); c = g.vm('SCALE', c, scale=g.add(.84, g.mul(i1[0], .26))); c = g.vm('SCALE', c, scale=g.add(.90, g.mul(i2[1], .18))); c = g.mix(g.mul(g.mul(g.mr(l, .46, .60), lk), .28), c, (.17, .108, .066)); c = g.mix(g.mul(g.mr(g.noise(g.map(P, scale=(1, 1, .3)), .9, 6, .7), .54, .70), .34), c, (.160, .102, .065)); c = g.vm('SCALE', c, scale=g.add(.70, g.mul(f, .60)))
    c = g.mix(g.mul(g.m('MAXIMUM', ck, g.mul(ck2, .6)), .62), c, (.062, .039, .025)); dust = g.mr(g.add(up, g.add(g.mul(g.sub(b, .5), .9), g.mul(g.sub(f, .5), .5))), .30, 1.0); c = g.mix(g.mul(dust, .52), c, g.vm('SCALE', (.370, .268, .172), scale=g.add(.78, g.mul(f, .45)))); foot = g.mr(g.sub(lz, g.mul(g.sub(b, .22), 1.7)), -.05, .60, 1, 0); c = g.mix(g.mul(foot, .88), c, g.vm('SCALE', (.335, .236, .146), scale=g.add(.72, g.mul(f, .5))))
    h = g.add(g.add(g.mul(F1, 1.7), g.add(g.mul(F2, 1.25), g.mul(F3, .8))), g.add(g.add(g.mul(b, .30), g.mul(f, .16)), g.add(g.mul(ck, -.22), g.mul(ck2, -.10)))); return g.bsdf(col=c, rough=.93, spec=.2, normal=g.bump(g.mixf(foot, h, g.mul(f, .2)), .34, .9))
def bankdirt(g):
    """dug-up dirt: lumps, clods, washed lines, and where shots hit, scuffed bowls with pale crumbs round them (only where loc.x says so)"""
    P = g.pos(); hitz = g.sep(g.attr('loc', 'Vector'))[0]; a = g.noise(P, .35, 6, .65); b = g.noise(P, 2.2, 7, .74); c_ = g.noise(P, 13, 5, .75); up = g.sep(g.nor())[2]; w = g.vm('ADD', P, g.vm('SCALE', g.noise(P, 2.4, 5, .7, out=1), scale=.42)); cl = g.voro(w, 4.2, 'F1'); ci = g.sep(g.voro(w, 4.2, 'F1', out='Color')); clod = g.mul(g.mr(cl, .22, .48, 1, 0), g.mr(ci[0], .62, .68)); wash = g.noise(g.map(P, scale=(1, 1, .22)), 1.5, 6, .70)
    c = g.vm('SCALE', g.mix(g.mr(a, .32, .68), (.205, .128, .074), (.345, .243, .148)), scale=g.add(.55, g.add(g.mul(b, .55), g.mul(c_, .34)))); c = g.mix(g.mul(g.mul(g.mr(wash, .50, .66), g.mr(up, .80, .97, 1, 0)), .45), c, (.135, .084, .050)); c = g.mix(g.mul(clod, .55), c, g.mix(ci[1], (.17, .108, .065), (.40, .295, .19))); st = g.voro(w, 9.5, 'F1'); si = g.sep(g.voro(w, 9.5, 'F1', out='Color')); stn = g.mul(g.mr(st, .18, .30, 1, 0), g.mr(si[0], .80, .84)); c = g.mix(g.mul(stn, .8), c, g.mix(si[1], (.18, .14, .105), (.44, .36, .27)))
    v = g.voro(g.vm('ADD', P, g.vm('SCALE', g.noise(P, 3, 4, .6, out=1), scale=.28)), .95, 'F1'); vi = g.sep(g.voro(g.vm('ADD', P, g.vm('SCALE', g.noise(P, 3, 4, .6, out=1), scale=.28)), .95, 'F1', out='Color')); on = g.mul(g.m('GREATER_THAN', vi[0], .35), hitz); sz = g.add(.16, g.mul(vi[1], .20)); bowl = g.mul(on, g.mr(g.m('DIVIDE', v, sz), .35, 1.0, 1, 0)); rim = g.mul(on, g.mul(g.mr(g.m('DIVIDE', v, sz), .8, 1.15), g.mr(g.m('DIVIDE', v, sz), 1.2, 2.3, 1, 0))); c = g.mix(g.mul(bowl, .72), c, (.095, .060, .038)); c = g.mix(g.mul(rim, g.mul(g.mr(b, .35, .6), .75)), c, (.42, .315, .205))
    lz = g.sep(g.attr('loc', 'Vector'))[2]; c = g.mix(g.mul(g.mr(g.sub(lz, g.mul(b, .7)), -.30, .55, 1, 0), .8), c, g.vm('SCALE', (.325, .232, .147), scale=g.add(.70, g.mul(c_, .55))))
    h = g.add(g.add(g.mul(b, 1.0), g.mul(c_, .30)), g.add(g.add(g.mul(clod, .55), g.mul(stn, .25)), g.add(g.mul(bowl, -1.4), g.mul(rim, .35)))); return g.bsdf(col=c, rough=.94, spec=.2, normal=g.bump(h, .15, .95))
def thin(V, F, k):
    """the same stone with fewer triangles: flat broken faces need very few"""
    me = bpy.data.meshes.new('t'); me.from_pydata(V.tolist(), [], F.tolist()); o = bpy.data.objects.new('t', me); bpy.context.scene.collection.objects.link(o); m = o.modifiers.new('d', 'DECIMATE'); m.ratio = k; e = o.evaluated_get(bpy.context.evaluated_depsgraph_get()); q = e.to_mesh(); q.calc_loop_triangles(); V2 = np.array([v.co for v in q.vertices]); F2 = np.array([t.vertices for t in q.loop_triangles]); e.to_mesh_clear(); bpy.data.objects.remove(o); bpy.data.meshes.remove(me); return V2, F2
def rocks(M):
    k = K('rock'); r = R_(41); DB = mat('bermdirt', bankdirt); RK = mat('edgerock', edgerock); k.mat(DB, q=1.15); stones = []
    for pts, h, hw in BERM:
        P = np.array(pts, float); out = []
        for i in range(len(P) - 1):
            p0, p1, p2, p3 = P[max(i - 1, 0)], P[i], P[i + 1], P[min(i + 2, len(P) - 1)]; n = int(np.linalg.norm(p2 - p1) / .80)
            for t in np.linspace(0, 1, n, endpoint=False): out.append(.5 * ((2 * p1) + (-p0 + p2) * t + (2 * p0 - 5 * p1 + 4 * p2 - p3) * t * t + (-p0 + 3 * p1 - 3 * p2 + p3) * t ** 3))
        P = np.array(out + [P[-1]]); T = np.gradient(P, axis=0); T /= np.linalg.norm(T, axis=1, keepdims=True); N = np.stack([-T[:, 1], T[:, 0]], 1); s = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]); v = np.linspace(-1, 1, 19); foot = (1 + .16 * fbm(np.stack([s, s * 0, s * 0 + 7], 1), .22, 3, seed=31))[:, None]; X = P[:, None] + N[:, None] * (v[None] * hw * 1.15 * foot)[..., None]; pr = np.clip(1.12 * np.cos(np.clip(np.abs(v), 0, 1) * math.pi / 2) ** 1.25, 0, .92) / .92; e = np.minimum(s, s[-1] - s); en = sm(e, 0, 5.5); Q = P2(X[..., 0], X[..., 1]); side = np.sin(np.clip(np.abs(v), 0, 1) * math.pi)[None]
        gul = np.maximum(fbm(np.stack([s * 0 + 3.3, s, s * 0], 1), .55, 3, seed=33), 0)[:, None]; z = h * pr[None] * en[:, None] * (1 + .30 * fbm(Q, .16, 3, seed=4)) - 1.0 * gul * side * en[:, None] + (.42 * fbm(Q, .55, 4, seed=6) + .26 * fbm(Q, 1.5, 3, seed=8)) * np.maximum(pr[None], .12) ** .5 * en[:, None] - .08; V = np.concatenate([X, z[..., None]], -1); m = len(s) // 3; inner = (np.sum(N * (np.array([72, -6]) - P), 1) > 0); hitk = np.exp(-((X[..., 1] + 5) / 13) ** 2) * (X[..., 0] > 82) * sm(z, .25, .9) * (np.hypot(X[..., 0], X[..., 1] + 5) < np.hypot(P[:, 0], P[:, 1] + 5)[:, None] + .6); loc = np.stack([hitk, z * 0, z], -1)
        si = 1 if inner.mean() > .5 else -1; halves = ((0, 11), (10, 19)) if si < 0 else ((8, 19), (0, 9))
        for a, b in ((0, m), (m, 2 * m), (2 * m, len(s) - 1)):
            for (j0, j1), q_ in zip(halves, (1.25, .5)): k.q = q_; k.patch(V[a:b + 1, j0:j1], np.stack(np.broadcast_arrays(s[a:b + 1, None], (v[j0:j1] * hw * 1.35)[None]), -1), n=(0, 0, 1), smooth=True, loc=loc[a:b + 1, j0:j1])
        for i in range(95): a_ = r.integers(2, len(s) - 3); j = r.integers(1, 18) if r.random() < .6 else r.choice([1, 2, 16, 17]); stones.append((V[a_, j] + (r.normal(0, .3), r.normal(0, .3), .02), .08 + .34 * r.random() ** 2.5))
        k.bank = [V[r.integers(3, len(s) - 4), r.choice([1, 2, 3, 8, 9, 10, 15, 16, 17])] for _ in range(34)]
    # where the big rocks go, then the sand that has blown up against them, then the rocks standing in it. The road goes out through a gap
    gate = math.atan2(GATE[0], GATE[1]); pl = []
    def want(rad_, a, sz, sq, sub, rz, sink, tilt=.12):
        if abs(math.atan2(math.sin(a - gate), math.cos(a - gate))) * rad_ < 7.5 + sz * max(sq[:2]) * .7: return
        pl.append((math.sin(a) * rad_, math.cos(a) * rad_, sz, sq, sub, rz, sink, (r.normal(0, tilt), r.normal(0, tilt))))
    # outcrops: every few metres a knot of rock with its own lie, some low and near, some tall and set back, so from the air it is broken country and not a ring. No gap wide enough to walk through
    a = .0
    while a < math.tau - .03:
        g_ = .5 + .5 * math.sin(a * 5.0 + 1.0) * math.cos(a * 2.0 + .4); mid_ = 111.5 + 6.5 * math.sin(a * 3.1 + .7) * math.sin(a * 7.3 + 2.0) + r.normal(0, 1.8); lie = -a + r.normal(0, .65); n = int(r.integers(2, 5)); S0 = 1.9 + 2.2 * g_ + r.uniform(-.2, .8); cx, cy = math.sin(a) * mid_, math.cos(a) * mid_; L = 0
        for i in range(n):
            s = S0 * (1.0 if i == 0 else r.uniform(.38, .85)) * r.uniform(.85, 1.2); o = (0 if i == 0 else (1 if i % 2 else -1) * (S0 * 1.15 + s * .9) * ((i + 1) // 2) * .8); x = cx + math.cos(lie) * o + r.normal(0, .5 * S0 if i else 0); y = cy + math.sin(lie) * o + r.normal(0, .5 * S0 if i else 0); rd = max(math.hypot(x, y), 103.2 + s * .95); L = max(L, abs(o) + s); want(min(rd, 125), math.atan2(x, y) % math.tau, s, (r.uniform(1.2, 2.0), r.uniform(.7, 1.05), r.uniform(1.05, 1.75)), 3 if s > 1.5 else 2, lie + r.normal(0, .3), .02)
        a += (S0 * 1.7 + r.uniform(.8, 5.0)) / 111
    a = .01
    while a < math.tau: want(105.2 + 2.2 * abs(r.normal(0, 1)), a, r.uniform(.7, 1.35), (r.uniform(1.0, 1.7), r.uniform(.75, 1.1), r.uniform(.7, 1.1)), 2, r.uniform(0, 6.3), .05, .25); a += r.uniform(3.4, 8.5) / 106   # knee-high ones in front that close the holes
    big = len(pl)
    for i in range(44): a = r.uniform(0, math.tau); rd = 101.8 + abs(r.normal(0, 1)) * 5.0; s = .35 + 1.45 * r.random() ** 2.4; want(rd, a, s, (r.uniform(.9, 1.6), r.uniform(.75, 1.1), r.uniform(.65, 1.05)), 2, r.uniform(0, 6.3), .05, .28)
    mid = len(pl)
    for i in range(230): a = r.uniform(0, math.tau); rd = 100.6 + abs(r.normal(0, 1)) * 5.5; want(rd, a, .12 + .42 * r.random() ** 2, (r.uniform(.9, 1.5), 1, r.uniform(.6, .95)), 1, r.uniform(0, 6.3), .25, .3)
    B_ = np.array([(p[0], p[1], p[2]) for p in pl[:mid]])
    def H(x, y):
        x, y = np.asarray(x, float), np.asarray(y, float); rr = np.hypot(x, y); th = np.arctan2(x, y); d = np.abs(np.angle(np.exp(1j * (th - gate)))) * 105; gap = sm(d, 6.5, 13); prof = sm(rr, 100, 108) * (1 - sm(rr, 114, 125)); Q = P2(x, y); z = prof * gap * (1.35 + 1.7 * fbm(Q, .055, 4, seed=15) + .8 * fbm(Q, .22, 4, seed=16)); m_ = np.zeros_like(z)
        for bx, by, bs in B_: m_ = np.maximum(m_, .42 * bs * np.exp(-((x - bx) ** 2 + (y - by) ** 2) / (1.75 * bs) ** 2))
        return np.maximum(z, 0) + m_ * sm(rr, 99.6, 103.5) * (1 - sm(rr, 118, 125)) * gap - .10 * (1 - gap) - .10 * (1 - sm(rr, 100.5, 102.5)) - .22 * sm(rr, 119, 125.5)
    k.H = H; k.mat(bpy.data.materials['dirt'], q=.46); nt = 336; rad = np.array([99.3, 100.8, 102.4, 104.2, 106.2, 108.4, 110.8, 113.4, 116.4, 119.4, 122.6, 126]); th = np.linspace(0, math.tau, nt + 1); Rr, Th = np.meshgrid(rad, th); wb = (2.6 * fbm(P2(np.cos(Th) * 9, np.sin(Th) * 9), .6, 3, seed=14) + 2.0 * fbm(P2(np.cos(Th) * 105, np.sin(Th) * 105), .12, 3, seed=19)) * (1 - sm(Rr, 99, 107)); Rw = Rr + np.maximum(wb, -.2); X_, Y_ = np.sin(Th) * Rw, np.cos(Th) * Rw; z = H(X_, Y_); z[:, 0] = -.10; V = np.stack([X_, Y_, z], -1); step = nt // 14
    for i in range(14):
        a, b = i * step, (i + 1) * step   # the near strip sharp, the far one soft
        for j0, j1, q_ in ((0, 4, .60), (4, 11, .28)): k.q = q_; k.patch(V[a:b + 1, j0:j1 + 1], np.stack([Th[a:b + 1, j0:j1 + 1] * 112, Rr[a:b + 1, j0:j1 + 1]], -1), n=(0, 0, 1), smooth=True, loc=V[a:b + 1, j0:j1 + 1] * 0)
    import rg_more; rg_more.drifts(k); k.sheet = {k.mats.index(DB), k.mats.index(bpy.data.materials['dirt'])}; k.mat(RK, q=.55); cullf = lambda fc, N, T: ~((T[..., 2] < H(T[..., 0], T[..., 1]) - .45).all(1) | ((N[:, 0] * fc[:, 0] + N[:, 1] * fc[:, 1]) / np.hypot(fc[:, 0], fc[:, 1]) > .45) & (N[:, 2] < .55)); cullt = lambda fc, N, T: N[:, 2] > -.55; base = H([p[0] for p in pl], [p[1] for p in pl])
    def stand(V, F, x, y, z0, cull, fs=1.0): n0 = len(k.P); k.mesh_(V + np.array([x, y, z0]), F, cull=cull); [p.__setitem__('L', (p['V'] - np.array([0, 0, 1.0]) * H(p['V'][:, 0], p['V'][:, 1])[:, None]) * (1, 1, fs)) for p in k.P[n0:]]
    for (x, y, sz, sq, sub, rz, sink, tl), z0 in zip(pl, base): V, F = rock(r, sub, sq, .30, 24, .010); V, F = thin(V, F, .48 if sub == 3 else .50 if sub == 2 else 1.0); V = V @ np.array(Euler((*tl, rz)).to_matrix()).T * sz; V[:, 2] += sz * sq[2] * sink; rd_ = math.hypot(x, y) - sz; k.q = 1.15 if rd_ < 106 else .70 if rd_ < 110 else .42; stand(V, F, x, y, z0 * .55, cullf if sz > 1.2 else cullt, max(1.0, 2.0 / sz))
    k.q = .8
    for p, sz in stones: V, F = rock(r, 1, (r.uniform(.9, 1.4), 1, r.uniform(.6, .9)), .5, 9, .02); V = V @ np.array(Euler((0, 0, r.uniform(0, 6))).to_matrix()).T * sz; n0 = len(k.P); k.mesh_(V + p, F, cull=lambda fc, N, T: N[:, 2] > -.8); [q.__setitem__('L', q['V'] * 0 + (0, 0, .35)) for q in k.P[n0:]]
    k.places = pl; return k
def plants(gm, lm, tw, H, bank=()):
    """dry trees, bushes and grass light enough for a phone; light goes on the corners"""
    r = R_(52); b = MB(); gate = math.atan2(GATE[0], GATE[1])
    def bush(s, m=1, n=28): 
        o = MB()
        for i in range(7): a = i * .9 + r.uniform(-.3, .3); P, D = wander((0, 0, 0), (math.cos(a) * .7, math.sin(a) * .7, 1), r.uniform(.6, 1.05), 3, .16, r); o.add(*tube(P, np.array([.018, .012, .007, .003]), 3), r=.4, m=2); [o.add(*leaf(r.uniform(.14, .26), r.uniform(.045, .08), 'lance', 3, 2, 0, r.uniform(.1, .7)), r=r.random(), m=m, X=aim(P[r.integers(1, 4)] + r.normal(0, .05, 3), r.normal(0, .6, 3) + D[-1])) for _ in range(n // 7)]
        return o
    def tree(H=4.6):
        o = MB(); tips = []; P, D = wander((0, 0, -.2), (r.normal(0, .14), r.normal(0, .14), 1), H * .55, 5, .10, r); o.add(*tube(P, .19 * np.linspace(1.4, .75, 6), 7), m=2)
        for j in range(5): a = j * 1.26 + r.uniform(-.3, .3); limbs(o, P[-1 - (j % 2)], (math.cos(a), math.sin(a), r.uniform(.5, .95)), r.uniform(1.8, 2.6), .10, r, 1, .10, -.02, seg=(5, 4, 4, 3), kids=(3, 3, 3), split=.62, m=2, tips=tips, flat_=.7)
        for t, d, _ in tips:
            for q in range(6): p = t + r.normal(0, .42, 3) * (1, 1, .28) + (0, 0, .1); o.add(*leaf(r.uniform(.28, .55), r.uniform(.14, .26), 'ovate', 3, 2, 0, r.uniform(-.3, .4)), r=r.random(), m=1, X=aim(p, (*r.normal(0, 1, 2), r.normal(0, .25)), (r.normal(0, .3), r.normal(0, .3), 1)))
        return o
    ok = lambda a, rd, w=8: abs(math.atan2(math.sin(a - gate), math.cos(a - gate))) * rd > w
    for i in range(9): a = i * math.tau / 9 + r.uniform(-.28, .28); rd = r.uniform(101.5, 118); ok(a, rd, 10) and b.put(tree(r.uniform(3.8, 5.6)), X((math.sin(a) * rd, math.cos(a) * rd, float(H(math.sin(a) * rd, math.cos(a) * rd)) - .05), (0, 0, r.uniform(0, 6.3)), r.uniform(.9, 1.35)), r=r.random())
    for i in range(36): a = r.uniform(0, math.tau); rd = 99.8 + abs(r.normal(0, 1)) * 7; ok(a, rd) and b.put(bush(1, 1 if r.random() < .6 else 0), X((math.sin(a) * rd, math.cos(a) * rd, float(H(math.sin(a) * rd, math.cos(a) * rd)) - .04), (0, 0, r.uniform(0, 6.3)), r.uniform(.8, 1.9)), r=r.random())
    def tuft_(n=15): return tuft(r, n, r.uniform(.35, .65), .013, .8, 1.0, .08, 3)
    for i in range(84): a = r.uniform(0, math.tau); rd = r.uniform(98.5, 109); ok(a, rd, 6) and b.put(tuft_(), X((math.sin(a) * rd, math.cos(a) * rd, float(H(math.sin(a) * rd, math.cos(a) * rd)) - .03), (0, 0, 0), r.uniform(.8, 1.5)), r=r.random())
    spots = [(TOWER[0] + 3.4, TOWER[1] - 1.5), (TOWER[0] - 2, TOWER[1] + 3.6), (-31, 48.3), (-28.5, 52.4), (-33.8, 49.5), (-40.6, 58.4), (-36.8, 61.6), (-4.4, 37.6), (-4.7, 42.8), (-9.0, 36.8), (17.0, 45.0), (17.2, 50.5), (4, 55.0), (12, 54.9), (-1, 55.1), (-2.7, 47), (23, 53), (27.0, 42), (-43.8, 21), (-43.9, 13), (-40.3, -15.6), (-54.2, -26.6), (-57.8, -20.9), (-72, 8.6), (-68.4, 21.6), (-71.8, -5), (-58, -41.3), (-70.2, -38.2), (-62, 44.1), (-70.2, 47.6), (-9.0, -41.7), (-19.0, -48.4), (13.2, -60.4), (20.2, -64.4), (52.8, -66), (41.8, -60.4), (-45.6, -66.4), (-34.6, -57.5), (47.4, 28.6), (40.6, 25.2), (38.4, -32), (40.5, 19.8), (-83, 9.6), (-85, -3.4), (31, -57), (27, -59.6)]
    for x, y in spots: [b.put(tuft_(13), X((x + r.normal(0, .5), y + r.normal(0, .5), 0), (0, 0, 0), r.uniform(.7, 1.25)), r=r.random()) for _ in range(2)]
    for (x, y, s) in ((-27.6, 53.5, 1.0), (-37, 64, 1.3), (49, -58.5, 1.1), (26.8, 54.8, .9), (-74, 2, 1.2), (-20.6, -41, .8)): b.put(bush(1, 1), X((x, y, 0), (0, 0, r.uniform(0, 6)), s), r=r.random())
    for p in bank: b.put(tuft_(13), X((float(p[0]), float(p[1]), float(p[2]) - .04), (0, 0, 0), r.uniform(.7, 1.3)), r=r.random())
    return b
