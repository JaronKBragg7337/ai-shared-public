from wl import *
def build(C):
    C.name = 'Photo studio'; C.target = .22; C.dome = 38; C.lift = [24, 50]; C.q = 94; C.wet = .08; C.note = 'Big soft lights and a plain grey room. Nothing hides here, so every flat panel, fake edge and real reflection shows.'
    rng = np.random.default_rng(3)
    # ---- the cove: flat floor, curved up into a wall, open to the dark side of the studio in front
    R0, RC, TOP = 31.0, 7.5, 15.5; prof = [(r, 0) for r in np.linspace(0, R0, 26)] + [(R0 + RC * math.sin(t), RC - RC * math.cos(t)) for t in np.linspace(.06, math.pi / 2, 24)] + [(R0 + RC, z) for z in np.linspace(RC + .8, TOP, 8)]; seg = 288; op = 58  # half the opening, degrees from -Y
    a = np.radians(np.linspace(-180 + op, 180 - op, seg)); V = []; F = []; n = len(prof)
    for t in a:
        for r, z in prof: V.append((math.sin(t) * r, math.cos(t) * r, z))
    F = [(i * n + j, i * n + j + 1, (i + 1) * n + j + 1, (i + 1) * n + j) for i in range(seg - 1) for j in range(n - 1)]
    def paint(g):
        P = g.pos(); x, y, z = g.sep(P); big = g.noise(P, .11, 3, .5); roll = g.noise(g.map(P, rot=(0, 0, .5), scale=(.35, 4.2, 1)), 1.0, 4, .6); fine = g.noise(P, 26, 3, .6)
        c = g.add(.235, g.add(g.mul(g.sub(big, .5), .030), g.mul(g.sub(roll, .5), .014)))
        # scuffs: long faint marks from cart wheels, small smudges
        fl = g.mr(z, .02, .4, 1, 0); tr = 0
        for sc, sd in ((.045, 0), (.05, 40), (.04, 90)):
            for off in (0, .0062): lane = g.m('ABSOLUTE', g.sub(g.noise(g.vm('ADD', P, (sd, sd * 2, 0)), sc, 1, .3), .47 + off)); tr = g.add(tr, g.mul(g.mr(lane, .0002, .0006, 1, 0), g.mr(g.noise(P, .3, 3), .45, .7)))
        sm = g.mul(g.mr(g.noise(P, 2.3, 6, .75), .58, .8), g.mr(g.noise(P, .22, 2), .42, .7)); c = g.mul(c, g.sub(1, g.mul(fl, g.add(g.mul(g.m('MINIMUM', tr, 1), .22), g.mul(sm, .30)))))
        ro = g.add(.42, g.add(g.mul(big, .12), g.mul(fine, .06))); c = g.vm('SCALE', (1.0, .995, .985), scale=c); return g.bsdf(col=c, rough=ro, spec=.35, normal=g.bump(g.add(fine, g.mul(roll, .6)), .0006, .5))
    cove = mat('cove', paint); mesh('cove', V, F, cove, 'GROUND', True)
    # floor sheet under everything so the front half of the cove floor is there too, round front edge
    V = [(0, 0, 0)]; ring = np.linspace(1, 31, 24); th = np.linspace(-math.pi, math.pi, 193)[:-1]
    for r in ring:
        for t in th: V.append((math.sin(t) * r, math.cos(t) * r, -.0004))
    m = len(th); F = [(0, 1 + i, 1 + (i + 1) % m) for i in range(m)] + [(1 + (j - 1) * m + i, 1 + j * m + i, 1 + j * m + (i + 1) % m, 1 + (j - 1) * m + (i + 1) % m) for j in range(1, len(ring)) for i in range(m)]; mesh('floor', V, F, cove, 'GROUND', True)
    # the studio floor outside: old dark painted concrete
    def dark(g):
        P = g.pos(); b = g.noise(P, .35, 5, .6); f = g.noise(P, 7, 5, .7); c = g.mix(g.mr(b, .3, .7), (.020, .021, .023), (.042, .043, .045)); c = g.mix(g.mul(g.mr(f, .55, .75), .5), c, (.075, .074, .07)); return g.bsdf(col=c, rough=g.mr(b, .2, .8, .28, .5), normal=g.bump(f, .002, .4))
    mesh('sfloor', [(-90, -90, -.03), (90, -90, -.03), (90, 90, -.03), (-90, 90, -.03)], [(0, 1, 2, 3)], mat('sfloor', dark), 'GROUND')
    B('lip').mat(flat('lip', (.03, .03, .03))).add([(math.sin(t) * r, math.cos(t) * r, z) for t in np.radians(np.linspace(180 - op, 180 + op, 90)) for r, z in ((31, 0), (31.02, -.03))], [(2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2) for i in range(89)]).out('GROUND')
    # tape marks where the subject stands
    tp = B('tape').mat(mat('tape', lambda g: g.bsdf(col=g.mix(g.noise(g.pos(), 40, 2), (.52, .50, .44), (.62, .60, .54)), rough=.7)))
    for (x, y), q in zip(((-2.2, -6.6), (2.2, -6.6), (-2.2, 6.4), (2.2, 6.4)), (0, 1, 3, 2)):
        sx, sy = (1 if x < 0 else -1), (1 if y < 0 else -1); tp.box((x + sx * .19, y, .0012), (.38, .05, .0016), (0, 0, rng.normal(0, .03))).box((x, y + sy * .19, .0016), (.05, .38, .0016), (0, 0, rng.normal(0, .03)))
    tp.out('GROUND')
    # ---- the big room: black walls, ceiling, steel
    blk = mat('wallk', lambda g: g.bsdf(col=g.mix(g.noise(g.pos(), .6, 5, .6), (.022, .023, .026), (.045, .046, .05)), rough=.75)); H = 27.0; W = 62
    r = B('room').mat(blk); r.box((0, W, H / 2), (2 * W, .3, H)).box((0, -W, H / 2), (2 * W, .3, H)).box((W, 0, H / 2), (.3, 2 * W, H)).box((-W, 0, H / 2), (.3, 2 * W, H)).box((0, 0, H), (2 * W, 2 * W, .3)); r.out('FAR')
    steel = mat('truss', lambda g: g.bsdf(col=g.mix(g.noise(g.pos(), 3, 4), (.32, .33, .35), (.5, .51, .53)), rough=.42, metal=1.0)); black = flat('blackm', (.018, .018, .02), .45); hang = flat('cable', (.012, .012, .012), .6)
    def truss(b, p, q, w=.42, step=.6):
        p, q = Vector(p), Vector(q); d = (q - p); L = d.length; d.normalize(); up = Vector((0, 0, 1)) if abs(d.z) < .9 else Vector((1, 0, 0)); s = d.cross(up).normalized(); up = s.cross(d); cs = [(s * i + up * j) * w / 2 for i, j in ((-1, -1), (1, -1), (1, 1), (-1, 1))]
        for c in cs: b.tube(p + c, q + c, .026, 6, caps=False)
        k = max(2, int(L / step))
        for i in range(k):
            for e in range(4): u, v = cs[e], cs[(e + 1) % 4]; u, v = (u, v) if i % 2 else (v, u); b.tube(p + d * (L * i / k) + u, p + d * (L * (i + 1) / k) + v, .012, 4, caps=False)
        return b
    t = B('truss').mat(steel)
    for y in (-30, -18, -6, 6, 18, 30): truss(t, (-44, y, 23.6), (44, y, 23.6), .5, .9)
    for x in (-26, 0, 26): truss(t, (x, -44, 24.4), (x, 44, 24.4), .5, .9)
    t.out('FAR')
    b = B('beams').mat(flat('beam', (.06, .062, .068), .5))
    for y in range(-60, 61, 6): b.box((0, y, H - .7), (2 * W, .3, .8))
    for x in range(-60, 61, 12): b.box((x, 0, H - 1.5), (.35, 2 * W, .9))
    b.out('FAR')
    # ---- softboxes. fabric brighter over the tubes, seams, black skirt, housing, hung or on stands
    def soft(name, c, w, h, face, st, col=(1, .985, .96), px=3, py=2, stand=False, up=None):
        n = Vector(face).normalized(); u = (Vector((0, 0, 1)).cross(n) if abs(n.z) < .95 else Vector((1, 0, 0))).normalized(); v = n.cross(u); c = Vector(c); Q = lambda x, y, z: c + u * x + v * y + n * z
        def fab(g):
            q = g.uv(); x, y, z = g.sep(q); fx = g.m('FRACT', g.mul(x, px)); fy = g.m('FRACT', g.mul(y, py)); e = g.mul(g.m('MULTIPLY', g.m('MULTIPLY', fx, g.sub(1, fx)), 4), g.m('MULTIPLY', g.m('MULTIPLY', fy, g.sub(1, fy)), 4)); hot = g.add(.72, g.mul(g.m('POWER', e, .5), .34)); sx = g.m('MINIMUM', fx, g.sub(1, fx)); sy = g.m('MINIMUM', fy, g.sub(1, fy)); seam = g.mul(g.mr(sx, 0, .012 * px / 3, .72, 1), g.mr(sy, 0, .016 * py / 2, .72, 1)); wr = g.add(.985, g.mul(g.noise(q, 7, 3), .03)); return g.emis(col, g.mul(g.mul(g.mul(hot, seam), wr), st))
        f = mesh(name, [Q(-w / 2, -h / 2, 0), Q(w / 2, -h / 2, 0), Q(w / 2, h / 2, 0), Q(-w / 2, h / 2, 0)], [(0, 1, 2, 3)], mat(name, fab), 'FAR', uv=[(0, 0), (1, 0), (1, 1), (0, 1)])
        b = B(name + 'b').mat(black); d = .35; D = 1.5 if stand else 1.9; k = .55
        for s in (-1, 1): b.add([Q(s * w / 2, -h / 2, d), Q(s * w / 2, h / 2, d), Q(s * w / 2, h / 2, -.1), Q(s * w / 2, -h / 2, -.1)], [(0, 1, 2, 3)]); b.add([Q(-w / 2, s * h / 2, d), Q(w / 2, s * h / 2, d), Q(w / 2, s * h / 2, -.1), Q(-w / 2, s * h / 2, -.1)], [(0, 1, 2, 3)])
        A = [Q(x * w / 2, y * h / 2, -.1) for x, y in ((-1, -1), (1, -1), (1, 1), (-1, 1))]; Z = [Q(x * w * k / 2, y * h * k / 2, -D) for x, y in ((-1, -1), (1, -1), (1, 1), (-1, 1))]; b.add(A + Z, [(0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7), (4, 5, 6, 7)]).out('FAR')
        g_ = B(name + 'g')
        if stand:
            for s in (-1, 1):
                ft = Q(s * (w / 2 + .5), 0, -.4); g_.mat(steel); truss(g_, (ft.x, ft.y, 0), (ft.x, ft.y, c.z + h / 2 + .8), .4, .55); g_.mat(black).box((ft.x, ft.y, .06), (1.5, 1.5, .12)).tube(ft, Q(s * w / 2, 0, -.4), .05)
                for i in range(3): g_.box((ft.x + rng.uniform(-.4, .4), ft.y + rng.uniform(-.4, .4), .22 + .02 * i), (.5, .28, .2), (0, 0, rng.uniform(0, 3)))
            g_.mat(steel); tr = [Q(s * (w / 2 + .5), h / 2 + .8, -.4) for s in (-1, 1)]; truss(g_, tr[0], tr[1], .4, .6)
        else:
            for x in (-.45, -.15, .15, .45):
                for y in (-.42, .42): g_.mat(hang).tube(Q(x * w, y * h, -.6), (Q(x * w, y * h, 0).x, Q(x * w, y * h, 0).y, 23.4), .02, 5)
        g_.out('FAR')
    [soft('top%d' % k, (x, .5, 18.5), 4.6, 25, (0, 0, -1), st, px=1, py=5) for k, (x, st) in enumerate(((-6.6, 6.2), (6.6, 4.6)))]
    soft('key', (-29.5, -21.5, 8.6), 13, 9, (.80, .60, -.13), 17, px=3, py=2, stand=True)
    soft('fill', (31, -18.5, 7.6), 5.0, 11, (-.86, .5, -.08), 9.0, (.94, .975, 1), px=1, py=3, stand=True)
    # ---- the dark side in front: drape, cases, carts, ladder, stands, a monitor, a door sign
    dr = []; N = 420
    for i in range(N + 1): t = math.radians(180 - 64 + 128 * i / N); w = 46 + .35 * math.sin(i * .62) + .2 * math.sin(i * 1.71 + 1); dr += [(math.sin(t) * w, math.cos(t) * w, 0), (math.sin(t) * (46 + (w - 46) * .5), math.cos(t) * (46 + (w - 46) * .5), 11.5)]
    mesh('drape', dr, [(2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2) for i in range(N)], flat('drape', (.012, .012, .014), .9, sheen=.4), 'FAR', True)
    c = B('cases'); edge = flat('alu', (.6, .61, .63), .35, 1.0); case = mat('case', lambda g: g.bsdf(col=g.mix(g.mr(g.rnd(), 0, 1), (.02, .021, .024), (.03, .032, .045)), rough=.4))
    for x, y, w, d, h, rz in ((-9, -37.5, 1.2, .8, 1.0, .1), (-7.6, -37.8, 1.2, .8, .7, -.05), (-7.5, -37.8, .8, .6, 1.25, .2), (-11, -38.6, 1.6, .8, .9, .3), (6.5, -38.2, 1.2, .7, 1.1, -.2), (8.1, -37.6, 1.2, .8, .8, .15), (15.5, -35, 1.0, .7, .9, .5), (-20, -35, 1.4, .8, 1.0, .6)):
        c.mat(case).box((x, y, h / 2 + .12), (w, d, h), (0, 0, rz)); R = Euler((0, 0, rz)).to_matrix(); c.mat(edge)
        for sx in (-1, 1):
            for sy in (-1, 1): p = R @ Vector((sx * w / 2, sy * d / 2, 0)); c.tube((x + p.x, y + p.y, .12), (x + p.x, y + p.y, h + .12), .018, 6); c.mat(black).tube((x + p.x * .8, y + p.y * .8, 0), (x + p.x * .8, y + p.y * .8, .12), .05, 8); c.mat(edge)
        for sy in (-1, 1): 
            for zz in (.12, h + .12): p, q = R @ Vector((-w / 2, sy * d / 2, 0)), R @ Vector((w / 2, sy * d / 2, 0)); c.tube((x + p.x, y + p.y, zz), (x + q.x, y + q.y, zz), .018, 6)
    c.out('FAR')
    l = B('ladder').mat(flat('ladd', (.55, .30, .05), .45))
    for s in (-1, 1):
        for e in (-1, 1): l.tube((3 + s * .32, -39.5 + e * .95, 0), (3 + s * .22, -39.5 + e * .06, 3.4), .032, 6)
        for i in range(1, 10): f = i / 10; l.tube((3 - (.32 - .1 * f), -39.5 + s * (.95 - .89 * f), 3.4 * f), (3 + (.32 - .1 * f), -39.5 + s * (.95 - .89 * f), 3.4 * f), .02, 6)
    l.out('FAR')
    q = B('kit').mat(black)
    for x, y, h in ((-16, -36.5, 4.2), (-14.2, -37.6, 3.1), (12, -36.4, 4.6), (18.5, -33.5, 3.4), (1, -38, 2.2)):
        for k in range(3): t = k * 2.094 + x; q.tube((x, y, .75), (x + math.cos(t) * .6, y + math.sin(t) * .6, .02), .018, 6)
        q.mat(steel).tube((x, y, .3), (x, y, h), .02, 6).mat(black).tube((x, y, h - .1), (x + .9, y + .3, h + .25), .014, 6).box((x + .5, y + .2, h + .1), (.7, .05, .5), (0, 0, .4))
    q.box((-3.2, -38.5, .95), (1.3, .7, .06)).box((-3.2, -38.5, .35), (1.3, .7, .06))
    for sx in (-1, 1):
        for sy in (-1, 1): q.tube((-3.2 + sx * .6, -38.5 + sy * .3, .06), (-3.2 + sx * .6, -38.5 + sy * .3, 1.0), .022, 6)
    q.box((-3.4, -38.4, 1.32), (.72, .06, .44), (0, 0, .15)).box((-2.7, -38.6, 1.12), (.3, .3, .3)); q.out('FAR')
    mesh('screen', [(-3.4 + sx * .34, -38.362 + sx * .05, 1.32 + sz * .2) for sx, sz in ((-1, -1), (1, -1), (1, 1), (-1, 1))], [(0, 1, 2, 3)], glow('screen', (.25, .4, .6), 1.2), 'FAR')
    cb = B('floorcable').mat(hang)
    for s in range(5):
        p = Vector((-12 + 6 * s, -36 - rng.uniform(0, 1), -.01)); d = rng.uniform(0, 6.28); pts = [p.copy()]
        for i in range(60): d += rng.normal(0, .22); p = p + Vector((math.cos(d) * .3, math.sin(d) * .12, 0)); p.y = min(max(p.y, -44), -33); pts.append(p.copy())
        cb.path(pts, .012, 5)
    cb.out('GROUND')
    e = B('exit').mat(glow('exit', (.02, .9, .35), 2.5)).box((-34, -52, 6.2), (1.3, .08, .5)); e.out('FAR'); C.cut = 1.2
    world(lambda g, d, D: g.com(.0012, .0012, .0014)); bpy.context.scene.cycles.max_bounces = 10; bpy.context.scene.cycles.diffuse_bounces = 6
