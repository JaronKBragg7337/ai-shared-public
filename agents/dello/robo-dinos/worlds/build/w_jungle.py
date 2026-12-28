from nat import *
def build(C):
    C.name = 'Old jungle'; C.target = .17; C.fix_ex = 8.0; C.sat = 1.22; C.dome = 34; C.lift = [45, 95]; C.wet = .3; C.cut = .45; C.note = 'Soft green light from above and thick fog. It hides hard edges and flat panels, so almost anything looks better here than it is.'
    rng = R_(21); q = arg('dens', 1.0); SAZ, SEL = 32, 40; sd = sun(SAZ, SEL, 4.2, (1, .86, .66), 1.2)
    C.haze = dict(density=.0115, height=45, color=(.050, .058, .046), up=(-.10, .85, .60, 3.4), glow=(.125, .10, .055), gpow=6, low=.45); C.shaft = 1; C.dapple = 1
    BEAM = [(rng.uniform(-24, 24), rng.uniform(-6, 40), rng.uniform(.5, 1.5)) for i in range(20)] + [(rng.uniform(-60, 60), rng.uniform(-60, 70), rng.uniform(.6, 2.0)) for i in range(50)] + [(1.2, -2.5, 1.5), (-.8, 2.6, 1.2), (.6, -5.6, 1.1), (3.5, 5, .8), (-4, -8, 1.3), (6, -12, 1.4), (-9, -2, 1.0)]
    world(lambda g, d, D: g.vm('ADD', g.vm('SCALE', g.mix(g.noise(d, 2.2, 5, .6), (.80, .88, .95), (1.05, 1.05, 1.0)), scale=3.3), g.vm('SCALE', (8, 6.6, 4.6), scale=g.m('POWER', g.m('MAXIMUM', g.vm('DOT_PRODUCT', d, tuple(sd)), 0), 60))))
    # ---- materials
    lf = m_leaf('fern', (.060, .135, .018), (.16, .235, .034), .42, .32, 0, .15, .35); st = m_plain('stem', (.05, .04, .02), (.12, .095, .045)); bl = m_leaf('big', (.036, .105, .020), (.10, .195, .034), .28, .25, 9, .35, .25); pl = m_leaf('palm', (.045, .11, .018), (.135, .20, .036), .34, .25, 0, .2); cn = m_leaf('canopy', (.045, .100, .014), (.13, .185, .026), .38, .42, 0, .1, .2, sat=.2, val=.4)
    br = m_bark('bark', (.050, .042, .034), (.175, .155, .13), mossy=.42, wet=.6); vb = m_bark('vine', (.045, .035, .024), (.13, .10, .07), mossy=.35, scale=2.2, wet=.3, low=8); rk = m_rock('rock', (.06, .06, .055), (.17, .165, .15), moss=(.035, .06, .012), mossy=.55, wet=.5)
    browns = [(.085, .045, .020), (.13, .075, .033), (.055, .032, .016), (.17, .115, .050), (.040, .028, .017), (.10, .075, .040), (.15, .085, .030), (.065, .040, .022), (.19, .15, .065), (.075, .085, .022)]; lt = m_litter('litter', [tuple(k * .62 for k in c) for c in browns], .55, .25)
    # ---- ground
    hf = lambda x, y, r: .16 * fbm(P2(x, y), .16, 4, seed=2) * 1.4 + sm(r, 30, 90) * (2.6 * fbm(P2(x, y), .035, 4, seed=4) + 1.1) + sm(r, 80, 200) * 13
    def soil(g):
        P = g.pos(); a = g.noise(P, .45, 6, .65); b = g.noise(P, 5, 6, .7); v = g.voro(g.vm('ADD', P, g.vm('SCALE', g.noise(P, 9, 3, .6, out=1), scale=.09)), 13, 'F1', out='Color'); e = g.voro(g.vm('ADD', P, g.vm('SCALE', g.noise(P, 9, 3, .6, out=1), scale=.09)), 13, 'DISTANCE_TO_EDGE'); r = g.sep(v)[0]; c = g.ramp(r, [(0, (.030, .018, .010)), (.3, (.055, .032, .016)), (.55, (.085, .050, .024)), (.8, (.045, .032, .018)), (1, (.10, .068, .032))]); c = g.mix(g.mr(e, 0, .05, .75, 0), c, (.010, .007, .005)); c = g.mix(g.mr(g.add(g.mul(a, .7), g.mul(b, .3)), .5, .62), c, (.022, .015, .010)); mk = g.mr(g.add(g.noise(g.vm('ADD', P, (40, 7, 0)), .33, 6, .7), g.mul(g.sub(b, .5), .25)), .56, .63); c = g.mix(mk, c, g.mix(g.noise(P, 30, 4, .8), (.022, .042, .008), (.075, .105, .020))); w = g.mr(a, .52, .60); return g.bsdf(col=c, rough=g.sub(g.add(.62, g.mul(mk, .3)), g.mul(w, .4)), spec=.5, normal=g.bump(g.add(g.mul(e, 2), b), .02, .8))
    sheet('ground', mat('soil', soil), hf, 420); Z = lambda x, y: height_at(hf, x, y)
    # litter everywhere, thicker in some places
    kit = [litterpatch(rng, 250, 1.1, ('ovate', 'lance', 'oak', 'round'), (.018, .065), .018, 9, .10).obj('lp%d' % i, [lt, st], 'KIT') for i in range(9)] + [litterpatch(rng, 95, 1.2, ('ovate', 'lance', 'ovate'), (.05, .125), .03, 4, .08).obj('lq%d' % i, [lt, st], 'KIT') for i in range(7)]; n = int(15000 * q); x, y = ringpts(rng, n, 0, 47, 1.25); k = fbm(P2(x, y), .3, 3, seed=8) > -.33 + .1 * rng.random(n); x, y = x[k], y[k]; scatter('litter', kit, np.stack([x, y, Z(x, y)], 1), S=rng.uniform(.75, 1.25, len(x)), where='GROUND')
    tw = MB()
    for i in range(420):
        x, y = [float(v[0]) for v in ringpts(rng, 1, 0, 46)]; a = rng.uniform(0, 6.28); L = rng.uniform(.3, 1.9); r = .004 + .011 * L * rng.uniform(.5, 1.2); P, D = wander((x, y, float(Z(np.array([x]), np.array([y]))[0]) + r * .8), (math.cos(a), math.sin(a), 0), L, 9, .13, rng); P[:, 2] = P[0, 2] + np.abs(P[:, 2] - P[0, 2]) * .3; tw.add(*tube(P, r * np.linspace(1, .4, 10), 6), r=rng.random(), m=0)
        for j in range(rng.integers(0, 4)): k = rng.integers(2, 9); d = D[k] + rng.normal(0, .7, 3) * (1, 1, .15); p2, _ = wander(P[k], d, L * .3, 5, .15, rng); p2[:, 2] = np.clip(p2[:, 2], P[0, 2] - .01, P[0, 2] + .1); tw.add(*tube(p2, r * np.linspace(.5, .2, 6), 4), r=rng.random(), m=0)
    tw.obj('twigs', [vb], 'GROUND')
    low = [fern(rng, 7, .30, 1).obj('lf%d' % i, [lf, st], 'KIT') for i in range(4)] + [bigleaf(rng, 5, .22, .13, .09).obj('lb%d' % i, [bl, st], 'KIT') for i in range(3)] + [shrub(rng, .22, 4, 3, .05, .026).obj('ls%d' % i, [cn, st], 'KIT') for i in range(3)] + [tuft(rng, 26, .22, .005, .8, 1.3, .03).obj('lt%d' % i, [pl], 'KIT') for i in range(3)]
    n = int(13000 * q); x, y = ringpts(rng, n, 3, 46); r = np.hypot(x, y); f = fbm(P2(x, y), .13, 4, seed=31); k = (f + .60 * sm(r, 8, 28) - .06 + rng.normal(0, .12, n)) > 0; x, y, r = x[k], y[k], r[k]; scatter('lowgreen', low, np.stack([x, y, Z(x, y)], 1), S=rng.uniform(.5, 1.15, len(x)) * np.where(r < 13, .62, 1.1), where='GROUND')
    peb = [rockobj('pb%d' % i, rng, rk, 'KIT', sub=3, sq=(1, .8, .55)) for i in range(6)]; n = 900; x, y = ringpts(rng, n, 0, 46); scatter('pebbles', peb, np.stack([x, y, Z(x, y)], 1), R=rng.uniform(0, 6, (n, 3)), S=.012 * (1 + 7 * rng.random(n) ** 6), where='GROUND')
    # ---- the big trees
    T = []
    for i in range(5): (V, F, U), ends, top = trunk(rng, 1.0, 28, int(rng.integers(5, 9)), rng.uniform(2.8, 5.2), rng.uniform(1.6, 2.9), 150, 90); T.append((mesh('T%d' % i, V, F, br, 'KIT', True, uv=U).data, ends, top))
    crown = []
    for i in range(4):
        b = MB(); tips = []
        for j in range(8): a = j * 2.4 + rng.uniform(-.4, .4); limbs(b, (0, 0, -rng.uniform(0, 6)), (math.cos(a), math.sin(a), rng.uniform(.25, .75)), rng.uniform(10, 17), .30, rng, 3, .10, .02, tips=tips, kids=(6, 4, 3), split=.6)
        crown.append((b.obj('cr%d' % i, [br], 'KIT').data, np.array([t[0] for t in tips])))
    small = []
    for i in range(5):
        b = MB(); P, D = wander((0, 0, -.2), (rng.normal(0, .06), rng.normal(0, .06), 1), 13, 14, .045, rng); b.add(*tube(P, .13 * np.linspace(1.3, .35, 15), 9)); tips = []
        for j in range(9): k = int(rng.integers(6, 15)); a = rng.uniform(0, 6.28); limbs(b, P[k], (math.cos(a), math.sin(a), rng.uniform(.1, .7)), rng.uniform(2, 3.6), .045, rng, 1, .12, .0, tips=tips, kids=(4, 4, 4), split=.6)
        small.append((b.obj('sm%d' % i, [br], 'KIT').data, np.array([t[0] for t in tips])))
    CL = []; CS = []
    def leaves(tp, M, m, s0, s1, sp):
        W = tp @ np.array(M.to_3x3()).T + np.array(M.translation); W = np.repeat(W, m, 0) + rng.normal(0, sp, (len(W) * m, 3)); al = W @ np.array(sd); gap = np.zeros(len(W), bool); hole = np.hypot(W[:, 0] + 1, W[:, 1] + 4) < 8.5 + 6 * fbm(W, .13, 2, seed=9)
        for bx, by, r_ in BEAM:
            D_ = W - np.array([bx, by, 1.5]); k_ = D_ @ np.array(sd); D_ = D_ - np.outer(k_, np.array(sd)); e_ = np.linalg.norm(D_, axis=1); c_ = np.nonzero(e_ < r_ + 2.6)[0]
            if len(c_): gap[c_] |= e_[c_] < r_ + 1.15 + 1.3 * fbm(D_[c_], .55, 3, seed=int(abs(bx) * 7) % 50)
        W = W[~(gap | hole)]; CL.append(W); CS.append(rng.uniform(s0, s1, len(W)))
    def put(d, M, where='FAR', nm='t'): o = bpy.data.objects.new(nm, d); o.matrix_world = M; coll(where).objects.link(o); return o
    def giant(x, y, s, near=False):
        i = int(rng.integers(5)); a = rng.uniform(0, 6.28); z = float(Z(np.array([x]), np.array([y]))[0]) - .05; M = Matrix.Translation((x, y, z)) @ Matrix.Rotation(a, 4, 'Z') @ Matrix.Diagonal((s, s, s * rng.uniform(.85, 1.05), 1)); d, ends, top = T[i]
        if not near:
            put(d, M); rb = MB()
            for e, l in ends:
                if rng.random() < .8: rb.add(*groot(rng, (math.cos(e) * (l - .45), math.sin(e) * (l - .45), .10), e, rng.uniform(3, 7), .13), X=np.array(M))
            rb.obj('rt', [br], 'FAR')
        c, tp = crown[int(rng.integers(4))]; Mc = Matrix.Translation(M @ Vector(top) if not near else Vector((x, y, 26 * s))) @ Matrix.Rotation(rng.uniform(0, 6.28), 4, 'Z') @ Matrix.Scale(s * 1.05, 4); put(c, Mc); leaves(tp, Mc, 2, .9, 1.7, .7)
    spots = []
    def free(x, y, d): return all((x - a) ** 2 + (y - b) ** 2 > (d + e) ** 2 * .25 for a, b, e in spots)
    for r0, r1, n, sep in ((33, 40, 11, 12), (40, 62, 30, 9), (62, 110, 74, 9)):
        c = 0; t = 0
        while c < n and t < 4000:
            t += 1; x, y = [float(v[0]) for v in ringpts(rng, 1, r0, r1)]
            if free(x, y, sep): spots.append((x, y, sep)); giant(x, y, rng.uniform(.62, 1.25)); c += 1
    for r0, r1, n in ((31.5, 48, 70), (48, 80, 130), (80, 130, 260)):
        for i in range(n):
            x, y = [float(v[0]) for v in ringpts(rng, 1, r0, r1)]
            if not free(x, y, 1.5): continue
            s = rng.uniform(.5, 1.35); d, tp = small[int(rng.integers(5))]; M = Matrix.Translation((x, y, float(Z(np.array([x]), np.array([y]))[0]))) @ Matrix.Rotation(rng.uniform(0, 6.28), 4, 'Z') @ Matrix.Diagonal((s, s, s * rng.uniform(.9, 1.4), 1)); put(d, M); leaves(tp, M, 3, .55, 1.1, .4)
    for i in range(8):
        a = i * 6.283 / 8 + rng.uniform(-.25, .25); r = rng.uniform(19, 29); c, tp = crown[i % 4]; s = rng.uniform(.75, 1.05); M = Matrix.Translation((math.sin(a) * r, math.cos(a) * r, rng.uniform(27, 34))) @ Matrix.Rotation(rng.uniform(0, 6.28), 4, 'Z') @ Matrix.Scale(s, 4); put(c, M); leaves(tp, M, 3, .9, 1.7, .8)
    # ---- near things: real geometry for the page. Behind and to the sides only
    def low_trunk(nm, x, y, s, H, rect, sd_):
        rr = R_(sd_); (V, F, U), ends, top = trunk(rr, 1.0 * s, H, 7, 3.6 * s, 2.1 * s, 64, 36, .02, 2.1); V = V + np.array([x, y, 0]); o = mesh(nm, V, F, br, 'NEAR', True, uv=U); o['rect'] = rect; b = MB()
        for e, l in ends: b.add(*groot(rr, (x + math.cos(e) * (l - .45 * s), y + math.sin(e) * (l - .45 * s), .10), e, rr.uniform(2.5, 5.5), .13 * s, 20, 7), r=0)
        o2 = b.obj(nm + 'r', [br], 'NEAR'); return o
    low_trunk('nA', -15.5, 19.0, 1.0, 27, (0, 0, .36, 1), 5); low_trunk('nB', 19.5, 13.5, .8, 24, (.36, 0, .64, 1), 9); low_trunk('nC', 6.5, 27.0, .42, 20, (.64, 0, .80, 1), 13)
    for x, y, s in ((-15.5, 19, 1.0), (19.5, 13.5, .85), (6.5, 27, .7)): giant(x, y, s, True); spots.append((x, y, 6))
    lg = MB(); nn = 34; tt = np.linspace(0, 1, nn); P = np.stack([-6.4 + 8.6 * tt, 24.4 - 4.6 * tt + .7 * np.sin(tt * 3.4), .26 + .55 * tt ** 2 * (1 - .25 * tt) + .07 * np.sin(tt * 8)], 1); rd = .47 * np.linspace(1.1, .62, nn) * np.clip(np.minimum(tt * 9, (1 - tt) * 14) + .12, .1, 1) ** .4; V, F, U = tube(P, rd, 20, 9.8); V = V + (V - np.repeat(P, 21, 0)) * (.55 * fbm(V, 1.0, 5, seed=7))[:, None]; lg.add(V, F, U)
    for t, a, l in ((.35, .6, .7), (.55, 2.2, .9), (.78, 1.2, .55)): k = int(t * nn); p2, _ = wander(P[k], (.3 + .2 * math.cos(a), -.35 * math.sin(a * 3), 1), l, 5, .15, rng); lg.add(*tube(p2, .085 * np.linspace(1.3, .7, 6), 7), r=.3)
    o = lg.obj('nlog', [m_bark('logb', (.040, .032, .024), (.12, .095, .07), mossy=1.0, wet=.4, low=9)], 'NEAR'); o['rect'] = (.80, 0, 1, .55)
    V, F = rock(rng, 4, (1.5, 1.1, .85), .3); o = mesh('nrock', V + np.array([13.6, 20.6, .35]), F, rk, 'NEAR', True); V, F = rock(rng, 3, (.6, .5, .4), .3); mesh('nrock2', V + np.array([-10.4, 17.0, .15]), F, rk, 'NEAR', True)
    nb = MB(); pls = []
    def near(b, x, y, s=1.0): nb.put(b, X((x, y, -.02), (rng.normal(0, .05), rng.normal(0, .05), rng.uniform(0, 6.28)), s), r=rng.random())
    for x, y, h in ((-21.5, 9.5, 3.6), (12.0, 24.0, 2.6), (-9.0, 26.5, 4.6)): near(treefern(rng, h, 12, 2.3, .12, 2), x, y)
    for x, y, s in ((-4.2, 22.0, .55), (-1.0, 21.0, .5), (1.6, 19.6, .6), (-6.6, 23.2, .7), (-12.6, 16.2, 1.1), (-17.8, 15.6, .9), (-13.4, 21.6, 1.2), (16.9, 11.4, 1.0), (21.6, 11.0, 1.15), (17.2, 15.9, .9), (-3.5, 24.2, 1.1), (22.8, 5.2, 1.0), (-22.5, 13.8, 1.2), (9.6, 21.2, .7)): near(fern(rng, 9, 1.15, 2), x, y, s)
    for x, y, s in ((-19.0, 12.9, 1.0), (18.6, 9.2, .9), (8.2, 23.4, 1.1), (-7.4, 21.0, .8), (23.6, 8.0, 1.1)): near(bigleaf(rng, 9, 1.35, .62, .46), x, y, s)
    ns = nb.obj('nplants', [lf, st, br], 'NEAR'); ns['vc'] = 1
    vn = MB(); Pn = [hang((-15.0, 17.7, 14), (-13.7, 17.1, .05), .3, 26, rng, .03), hang((-16.4, 18.2, 17), (-18.9, 15.3, .05), .6, 26, rng, .04), hang((18.8, 12.6, 15), (17.1, 11.9, .05), .3, 26, rng, .03), hang((-14.6, 19.4, 16), (6.4, 26.8, 13), 5.5, 40, rng, .05)]
    for p in Pn: vn.add(*tube(p, .035 * rng.uniform(.6, 1.3), 6), r=.4)
    vn.obj('nvines', [vb], 'NEAR')['vc'] = 1
    # ---- understorey beyond 31 m
    kf = [fern(rng, int(rng.integers(8, 14)), 1.2, 1).obj('kf%d' % i, [lf, st], 'KIT') for i in range(7)]; kt = [treefern(rng, rng.uniform(1.6, 5.5), 15, 2.5, .13, 1).obj('kt%d' % i, [lf, st, br], 'KIT') for i in range(6)]; kb = [bigleaf(rng, 12, 1.7, .75, .56).obj('kb%d' % i, [bl, st], 'KIT') for i in range(4)] + [bigleaf(rng, 14, 1.9, .95, .24, 'lance', .7).obj('kc%d' % i, [bl, st], 'KIT') for i in range(3)]; kp = [palm(rng, 13, 2.8, rng.uniform(.2, 2.5), .09, leaflet=.6).obj('kp%d' % i, [pl, st, br], 'KIT') for i in range(5)]; ks = [shrub(rng, 2.4, 10, 5, .15, .065).obj('ks%d' % i, [cn, st], 'KIT') for i in range(5)]
    def strew(nm, kit, n, r0, r1, s0, s1, pw=1.3, clump=.0, seed=0):
        n = int(n * q); x, y = ringpts(rng, n, r0, r1, pw); k = fbm(P2(x, y), .07, 3, seed=seed) + rng.normal(0, .15, n) > clump; x, y = x[k], y[k]; n = len(x); R = np.stack([rng.normal(0, .09, n), rng.normal(0, .09, n), rng.uniform(0, 6.28, n)], 1); scatter(nm, kit, np.stack([x, y, Z(x, y) - .03], 1), R, rng.uniform(s0, s1, n), where='FAR')
    strew('ferns', kf, 4200, 30.8, 85, .55, 1.35, 1.5, -.12, 3); strew('tferns', kt, 420, 33, 95, .7, 1.35, 1.4, -.1, 6); strew('bigs', kb, 1900, 31, 80, .5, 1.3, 1.5, -.02, 9); strew('palms', kp, 520, 32.5, 90, .6, 1.3, 1.4, -.05, 12); strew('shrubs', ks, 1700, 31.5, 100, .5, 1.4, 1.3, -.08, 15)
    # ---- canopy leaves, vines
    W = np.concatenate(CL); s = np.concatenate(CS); kc = [cluster(rng, 7, n=13, L=.95, ll=.20, lw=.085, nu=4).obj('cc%d' % i, [cn, st], 'KIT') for i in range(7)]; n = len(W); print('NOTE canopy clusters', n, flush=True); scatter('canopy', kc, W, np.stack([rng.normal(0, .3, n), rng.normal(0, .3, n), rng.uniform(0, 6.28, n)], 1), s, where='FAR')
    v = MB(); lv = []
    for i in range(95):
        a = rng.uniform(0, 6.28); r = rng.uniform(31, 62); x, y = math.sin(a) * r, math.cos(a) * r; h = rng.uniform(12, 24)
        if rng.random() < .6: p = hang((x, y, h), (x + rng.normal(0, 2), y + rng.normal(0, 2), rng.uniform(-.1, 6) if rng.random() < .5 else 0), rng.uniform(0, 1.2), 34, rng, .06)
        else: b = a + rng.normal(0, .25); r2 = r * rng.uniform(.9, 1.2); p = hang((x, y, h), (math.sin(b) * r2, math.cos(b) * r2, rng.uniform(9, 22)), rng.uniform(3, 9), 44, rng, .07)
        v.add(*tube(p, rng.uniform(.012, .05), 6), r=rng.random())
        if rng.random() < .45: k = p[rng.integers(3, len(p), 14)]; lv.append(k)
    for i in range(8): a = rng.uniform(0, 6.28); r = rng.uniform(26, 38); b = a + rng.uniform(1.6, 3.6); p = hang((math.sin(a) * r, math.cos(a) * r, rng.uniform(20, 27)), (math.sin(b) * r, math.cos(b) * r, rng.uniform(20, 27)), rng.uniform(1.5, 6), 60, rng, .16); v.add(*tube(p, rng.uniform(.015, .04), 6), r=rng.random())
    v.obj('vines', [vb], 'FAR'); tt = np.linspace(0, math.tau, 241); zz = np.linspace(-2, 1, 40); T_, Z_ = np.meshgrid(tt, zz, indexing='ij'); H_ = 27 + 9 * fbm(P2(np.cos(tt) * 6, np.sin(tt) * 6), 1, 4, seed=91); hh = np.where(Z_ < 0, Z_ * 3, Z_ * H_[:, None]); R9 = 142 + 9 * fbm(np.stack([np.cos(T_) * 142, np.sin(T_) * 142, hh], -1), .09, 5, seed=92); mesh('backwood', np.stack([np.sin(T_) * R9, np.cos(T_) * R9, hh + 8], -1).reshape(-1, 3), grid(241, 40), mat('backwood', lambda g: g.bsdf(col=g.mix(g.mr(g.noise(g.pos(), .35, 6, .75), .35, .65), (.008, .013, .005), (.055, .078, .022)), rough=.9)), 'FAR', True)
    lv = np.concatenate(lv); scatter('vineleaves', kc, lv, rng.uniform(-1, 1, (len(lv), 3)) * (1, 1, 3), rng.uniform(.3, .6, len(lv)), where='FAR')
    c = bpy.context.scene.cycles; c.diffuse_bounces = 5; c.max_bounces = 8; c.transmission_bounces = 5; c.sample_clamp_indirect = 4
