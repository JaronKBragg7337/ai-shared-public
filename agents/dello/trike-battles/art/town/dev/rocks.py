# the broken country beyond 140 m, and what grows. edgerock() and thin() are the robot yard's own
from outside import *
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
def thin(V, F, k):
    """the same stone with fewer triangles: flat broken faces need very few"""
    me = bpy.data.meshes.new('t'); me.from_pydata(V.tolist(), [], F.tolist()); o = bpy.data.objects.new('t', me); bpy.context.scene.collection.objects.link(o); m = o.modifiers.new('d', 'DECIMATE'); m.ratio = k; e = o.evaluated_get(bpy.context.evaluated_depsgraph_get()); q = e.to_mesh(); q.calc_loop_triangles(); V2 = np.array([v.co for v in q.vertices]); F2 = np.array([t.vertices for t in q.loop_triangles]); e.to_mesh_clear(); bpy.data.objects.remove(o); bpy.data.meshes.remove(me); return V2, F2

MID, NRINGS = 150.0, None
def rocks(M, size=2048):
    k = TK('o_rock', M, size); r = R_(41); RK = mat('edgerock', edgerock); pl = []
    def want(rd, a, sz, sq, sub, rz, sink, tilt=.12): pl.append((math.sin(a) * rd, math.cos(a) * rd, sz, sq, sub, rz, sink, (r.normal(0, tilt), r.normal(0, tilt))))
    a = 0.
    while a < math.tau - .03:   # knots of rock with their own lie; no gap wide enough to walk through
        g_ = .5 + .5 * math.sin(a * 5.0 + 1.0) * math.cos(a * 2.0 + .4); road = min(abs(math.sin(a * 2)), 1) < .10; mid_ = MID + 5.5 * math.sin(a * 3.1 + .7) * math.sin(a * 7.3 + 2.0) + r.normal(0, 1.5); lie = -a + r.normal(0, .55); n = int(r.integers(2, 4)); S0 = (3.0 + 3.6 * g_ + r.uniform(-.3, 1.4)) * (.62 if road else 1); cx, cy = math.sin(a) * mid_, math.cos(a) * mid_
        for i in range(n):
            s = S0 * (1.0 if i == 0 else r.uniform(.38, .8)) * r.uniform(.85, 1.2); o = (0 if i == 0 else (1 if i % 2 else -1) * (S0 * 1.2 + s * .9) * ((i + 1) // 2) * .8); x = cx + math.cos(lie) * o + r.normal(0, .4 * S0 if i else 0); y = cy + math.sin(lie) * o + r.normal(0, .4 * S0 if i else 0); rd = max(math.hypot(x, y), 142.0 + s * .95); want(min(rd, 163), math.atan2(x, y) % math.tau, s, (r.uniform(1.2, 2.0), r.uniform(.7, 1.05), r.uniform(1.0, 1.65)), 2, lie + r.normal(0, .3), .02)
        a += (S0 * 1.75 + r.uniform(1.0, 6.0)) / MID
    a = .01
    while a < math.tau: want(143.5 + 2.2 * abs(r.normal(0, 1)), a, r.uniform(.8, 1.8), (r.uniform(1.0, 1.7), r.uniform(.75, 1.1), r.uniform(.7, 1.1)), 1, r.uniform(0, 6.3), .05, .25); a += r.uniform(6, 15) / 144
    mid = len(pl)
    for i in range(70): a = r.uniform(0, math.tau); want(139.5 + abs(r.normal(0, 1)) * 5.0, a, .25 + .9 * r.random() ** 2.4, (r.uniform(.9, 1.6), r.uniform(.75, 1.1), r.uniform(.65, 1.05)), 1, r.uniform(0, 6.3), .1, .28)
    B_ = np.array([(p[0], p[1], p[2]) for p in pl[:mid]])
    def H(x, y):
        x, y = np.asarray(x, float), np.asarray(y, float); rr = np.hypot(x, y); th = np.arctan2(x, y); road = 1 - .75 * np.exp(-(np.minimum(np.abs(x), np.abs(y)) / 9.0) ** 2); prof = sm(rr, 139, 150) * (1 - .6 * sm(rr, 158, 170)); Q = P2(x, y); z = prof * road * (2.0 + 2.6 * fbm(Q, .045, 4, seed=15) + 1.0 * fbm(Q, .20, 4, seed=16)); m_ = np.zeros_like(z)
        for bx, by, bs in B_: m_ = np.maximum(m_, .36 * bs * np.exp(-((x - bx) ** 2 + (y - by) ** 2) / (1.7 * bs) ** 2))
        return np.maximum(z, 0) + m_ * sm(rr, 138.8, 144) - .10 * (1 - sm(rr, 139.5, 142)) - .5 * sm(rr, 164, 171)
    k.H = H; k.mat(bpy.data.materials['dirt'], q=.40); nt = 256; rad = np.array([137.6, 139.6, 142, 145, 148.6, 152.6, 157, 163, 171]); th = np.linspace(0, math.tau, nt + 1); Rr, Th = np.meshgrid(rad, th); wb = (2.6 * fbm(P2(np.cos(Th) * 9, np.sin(Th) * 9), .6, 3, seed=14) + 2.0 * fbm(P2(np.cos(Th) * 105, np.sin(Th) * 105), .12, 3, seed=19)) * (1 - sm(Rr, 138, 147)); Rw = Rr + np.maximum(wb, -.2); X_, Y_ = np.sin(Th) * Rw, np.cos(Th) * Rw; z = H(X_, Y_); z[:, 0] = -.10; V = np.stack([X_, Y_, z], -1); step = nt // 16
    for i in range(16):
        a, b = i * step, (i + 1) * step; m_ = V[(a + b) // 2, 4]; k.ch = 'rock_' + q4(m_[0], -m_[1])
        for j0, j1, q_ in ((0, 4, .40), (4, 8, .17)): k.q = q_; k.patch(V[a:b + 1, j0:j1 + 1], np.stack([Th[a:b + 1, j0:j1 + 1] * MID, Rr[a:b + 1, j0:j1 + 1]], -1), n=(0, 0, 1), smooth=True, loc=V[a:b + 1, j0:j1 + 1] * 0)
    k.sheet = {k.mats.index(bpy.data.materials['dirt'])}; k.mat(RK, q=.55); cullf = lambda fc, N, T: ~((T[..., 2] < H(T[..., 0], T[..., 1]) - .45).all(1) | ((N[:, 0] * fc[:, 0] + N[:, 1] * fc[:, 1]) / np.hypot(fc[:, 0], fc[:, 1]) > .45) & (N[:, 2] < .55)); base = H([p[0] for p in pl], [p[1] for p in pl]); k.anchor = []
    for (x, y, sz, sq, sub, rz, sink, tl), z0 in zip(pl, base):
        V, F = rock(r, sub, sq, .30, 24, .010); V, F = thin(V, F, .62 if sub == 2 else 1.0); V = V @ np.array(Euler((*tl, rz)).to_matrix()).T * sz; V[:, 2] += sz * sq[2] * sink; rd_ = math.hypot(x, y) - sz; k.q = 1.0 if rd_ < 146 else .66 if rd_ < 150 else .44; k.ch = 'rock_' + q4(x, -y); k.lod = int(sz < 1.15 or (sub == 1 and r.random() < .4)); n0 = len(k.P); k.mesh_(V + np.array([x, y, z0 * .55]), F, cull=cullf); fs = max(1.0, 2.0 / sz)
        for p in k.P[n0:]: p['L'] = (p['V'] - np.array([0, 0, 1.0]) * H(p['V'][:, 0], p['V'][:, 1])[:, None]) * (1, 1, fs)
    k.ch = 0; k.lod = 0; roadends(k, r); return k
def plants(gm, lm, tw, H):
    """trees, bushes and grass for each corner of the town; light goes on the corners of the leaves. Returns {name: buffer}; names ending in + are left out of the small file"""
    r = R_(52); O = {}; at = lambda x, y, x2='': O.setdefault('plants_' + q4(x, -y) + x2, MB()); GZ = lambda x, y: float(H(np.array(x), np.array(y))) if math.hypot(x, y) > 137 else 0.
    def bush(m=1, n=18):
        o = MB()
        for i in range(6): a = i * 1.05 + r.uniform(-.3, .3); P, D = wander((0, 0, 0), (math.cos(a) * .7, math.sin(a) * .7, 1), r.uniform(.6, 1.05), 3, .16, r); o.add(*tube(P, np.array([.018, .012, .007, .003]), 3), r=.4, m=2); [o.add(*leaf(r.uniform(.14, .26), r.uniform(.05, .09), 'lance', 3, 2, 0, r.uniform(.1, .7)), r=r.random(), m=m, X=aim(P[r.integers(1, 4)] + r.normal(0, .05, 3), r.normal(0, .6, 3) + D[-1])) for _ in range(n // 6)]
        return o
    def tree(H_=4.6, leafy=1.0):
        o = MB(); tips = []; P, D = wander((0, 0, -.1), (r.normal(0, .12), r.normal(0, .12), 1), H_ * .55, 5, .10, r); o.add(*tube(P, .19 * np.linspace(1.4, .75, 6), 7), m=2)
        for j in range(5): a = j * 1.26 + r.uniform(-.3, .3); limbs(o, P[-1 - (j % 2)], (math.cos(a), math.sin(a), r.uniform(.6, 1.05)), r.uniform(1.8, 2.6), .10, r, 1, .10, -.02, seg=(5, 4, 3, 3), kids=(3, 3, 3), split=.62, m=2, tips=tips, flat_=.6)
        for t, d, _ in tips:
            for q in range(4):
                if r.random() < leafy: p = t + r.normal(0, .42, 3) * (1, 1, .28) + (0, 0, .1); o.add(*leaf(r.uniform(.34, .66), r.uniform(.18, .32), 'ovate', 3, 2, 0, r.uniform(-.3, .4)), r=r.random(), m=1, X=aim(p, (*r.normal(0, 1, 2), r.normal(0, .25)), (r.normal(0, .3), r.normal(0, .3), 1)))
        return o
    for i, (x, z, s) in enumerate(TREES): at(x, -z).put(tree(r.uniform(5.0, 6.2), .85 if i % 4 else .12), X((x, -z, -.02), (0, 0, r.uniform(0, 6.3)), 1.15 * s), r=r.random())
    for i in range(10): a = i * math.tau / 10 + r.uniform(-.28, .28); rd = r.uniform(142, 154); x, y = math.sin(a) * rd, math.cos(a) * rd; min(abs(x), abs(y)) > 12 and at(x, y).put(tree(r.uniform(4.2, 6), .8), X((x, y, GZ(x, y) - .05), (0, 0, r.uniform(0, 6.3)), r.uniform(1.1, 1.6)), r=r.random())
    T_ = lambda n=11: tuft(r, n, r.uniform(.30, .62), .016, .8, 1.0, .08, 3)
    for i in range(48): a = r.uniform(0, math.tau); rd = 136 + abs(r.normal(0, 1)) * 8; x, y = math.sin(a) * rd, math.cos(a) * rd; min(abs(x), abs(y)) > 6 and at(x, y).put(bush(1 if r.random() < .6 else 0), X((x, y, GZ(x, y) - .04), (0, 0, r.uniform(0, 6.3)), r.uniform(1.0, 2.2)), r=r.random())
    solid = [(s['x'], -s['z'], max(s.get('hw', s.get('r', 0)), s.get('hd', 0)) + .4) for s in Y.solids() if 'b' not in s]; RB = [(BP[b]['x'], -BP[b]['z'], (BP[b]['w'] if BP[b]['a'] in (0, 180) else BP[b]['d']) / 2, (BP[b]['d'] if BP[b]['a'] in (0, 180) else BP[b]['w']) / 2) for b in Y.IDS]; inb = lambda x, y, m_=.05: any(abs(x - a) < c + m_ and abs(y - b) < d + m_ for a, b, c, d in RB); road = lambda x, y: (abs(y) < 11 and abs(x) < 110) or (abs(x) < 10.5 and abs(y) < 98)
    for i in range(34):   # bushes on the open lots
        x, y = r.uniform(-128, 128, 2)
        if math.hypot(x, y) > 134 or road(x, y) or inb(x, y, 1.6) or abs(y - 86) < 3 or min(abs(x - g) for g in (-68, -45, 47.5, 68)) < 5 and abs(y) < 40: continue
        at(x, y).put(bush(1 if r.random() < .5 else 0), X((x, y, -.03), (0, 0, r.uniform(0, 6))), r=r.random())
    for (cx, cy, hx, hy), b in zip(RB, Y.IDS):   # grass along the feet of walls, never in front of the doors
        fa = BP[b]['a']
        for i in range(20):
            s = r.integers(4); u = r.uniform(-1, 1); x, y = [(cx + u * hx, cy + hy + r.uniform(.05, .5)), (cx + u * hx, cy - hy - r.uniform(.05, .5)), (cx + hx + r.uniform(.05, .5), cy + u * hy), (cx - hx - r.uniform(.05, .5), cy + u * hy)][s]; front = {0: 1, 180: 0, 90: 2, -90: 3}[fa]
            if s == front and (abs(u) < .55 or r.random() < .6): continue
            at(x, y, '' if i % 2 else '+').put(T_(10), X((x, y, -.02), (0, 0, 0), r.uniform(.6, 1.35)), r=r.random())
    for x, y, m_ in solid:
        for _ in range(2): a = r.uniform(0, 6.3); X0, Y0 = x + math.cos(a) * m_, y + math.sin(a) * m_; road(X0, Y0) and math.hypot(X0, Y0) > 4 and abs(X0) < 8.2 and abs(Y0) < 8.2 or at(X0, Y0, '+').put(T_(9), X((X0, Y0, -.02), (0, 0, 0), r.uniform(.5, 1.0)), r=r.random())
    for i in range(130):   # and out on the lots, along the rails
        x, y = r.uniform(-132, 132, 2); y = 86 + r.normal(0, 2.4) if i % 5 == 0 else y
        if math.hypot(x, y) > 136 or road(x, y) or inb(x, y): continue
        at(x, y, '' if i % 3 == 0 else '+').put(T_(12), X((x, y, -.02), (0, 0, 0), r.uniform(.7, 1.5)), r=r.random())
    return O
