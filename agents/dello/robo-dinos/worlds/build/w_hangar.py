from nat import *
def build(C):
    C.name = 'Repair hangar'; C.target = .15; C.dome = 35; C.lift = [30, 60]; C.wet = .12; C.cut = .4; C.q = 91; C.note = 'Big door light on one side and rows of lamps above. This is where a machine belongs, so scale mistakes and toy-like parts are easy to spot.'
    rng = R_(61); LX, HX, WY, EH = -46.0, 50.0, 37.0, 15.5; RH = 22.5; sd = sun(284, 27, 16.0, (1, .90, .76), .53); C.sun['page_strength'] = 0; C.nosunmid = 1; DW, DH = 21.0, 12.5
    world(lambda g, d, D: g.vm('SCALE', g.mix(g.mr(g.sep(d)[2], .02, .6), (1.0, 1.06, 1.12), (.34, .58, 1.0)), scale=g.add(2.3, g.mul(g.mr(g.noise(g.vm('MULTIPLY', d, (1, 1, 3)), 2.2, 6, .6), .45, .7), 1.6))))
    # ---- floor
    def floor(g):
        P = g.pos(); x, y, z = g.sep(P); f = g.com(x, y, 0); big = g.noise(f, .075, 5, .6); md = g.noise(f, .6, 6, .65); fn = g.noise(f, 9, 6, .7); gr = g.noise(f, 110, 2, .8); c = g.mix(g.mr(g.add(g.mul(big, .40), g.mul(md, .60)), .26, .74), (.088, .086, .082), (.182, .177, .168)); slab_ = g.sep(g.voro(g.com(g.m('FLOOR', g.m('DIVIDE', g.add(x, 3), 6)), g.m('FLOOR', g.m('DIVIDE', g.add(y, 3), 6)), 0), 1.37, 'F1', out='Color'))[0]; c = g.vm('SCALE', c, scale=g.add(.90, g.mul(slab_, .18))); c = g.vm('SCALE', c, scale=g.add(.80, g.mul(fn, .40)))
        oil = g.mul(g.mr(g.noise(f, .33, 5, .62), .60, .70), g.mr(g.noise(f, 2.2, 4, .6), .35, .6)); sq_ = g.sep(g.voro(g.vm('ADD', f, g.vm('SCALE', g.noise(f, .8, 3, .6, out=1), scale=.5)), .55, 'F1', out='Color', dims='2D')); sd2 = g.voro(g.vm('ADD', f, g.vm('SCALE', g.noise(f, .8, 3, .6, out=1), scale=.5)), .55, 'F1', dims='2D'); rd_ = g.mul(g.m('POWER', sq_[0], 3), .16); spots = g.mul(g.mul(g.mr(g.sub(g.add(sd2, g.mul(g.noise(f, 5, 4, .7), .05)), rd_), .0, .05, 1, 0), g.mr(sq_[1], .68, .74)), g.add(.35, g.mul(sq_[2], .6))); stn = g.m('MAXIMUM', g.mul(oil, .55), g.mul(spots, .8)); c = g.mix(stn, c, (.045, .040, .034)); tr = 0
        for sd_, o in ((0, 0), (0, 1.75), (60, 0), (60, 1.75), (130, 0)): ln = g.m('ABSOLUTE', g.sub(g.add(g.mul(y, 1), g.mul(g.sub(g.noise(g.com(x, sd_, 0), .035, 2, .4), .5), 34)), o + sd_ * .09 - 6)); tr = g.add(tr, g.mul(g.mr(ln, .10, .19, 1, 0), g.mr(g.noise(g.vm('ADD', f, (sd_, 0, 0)), .16, 4, .6), .40, .66)))
        c = g.mix(g.mul(g.m('MINIMUM', tr, 1), .42), c, (.05, .048, .046)); jx = g.m('ABSOLUTE', g.sub(g.m('FRACT', g.m('DIVIDE', g.add(x, 3), 6)), .5)); jy = g.m('ABSOLUTE', g.sub(g.m('FRACT', g.m('DIVIDE', g.add(y, 3), 6)), .5)); jt = g.m('MAXIMUM', g.mr(jx, .4988, .4994), g.mr(jy, .4988, .4994)); ck = g.voro(g.vm('ADD', f, g.vm('SCALE', g.noise(f, .7, 5, .65, out=1), scale=1.1)), .16, 'DISTANCE_TO_EDGE', dims='2D'); crk = g.mul(g.mr(ck, .0005, .0022, 1, 0), g.mr(g.noise(f, .12, 2), .50, .56)); dark = g.m('MAXIMUM', jt, g.mul(crk, .8)); c = g.mix(g.mul(dark, .85), c, (.03, .028, .026))
        # paint: work bay box, walkway lines, hazard band, worn away where wheels go
        wear = g.mr(g.add(g.noise(f, 3.2, 7, .75), g.mul(g.m('MINIMUM', tr, 1), .16)), .60, .68, 1, 0); wear = g.mul(wear, g.add(.80, g.mul(fn, .2))); ax, ay = g.m('ABSOLUTE', x), g.m('ABSOLUTE', y); box = lambda v, a, b: g.mul(g.m('GREATER_THAN', v, a), g.m('LESS_THAN', v, b)); bx, by = 7.0, 10.5; hz = g.m('MAXIMUM', g.mul(box(ax, bx, bx + .45), g.m('LESS_THAN', ay, by + .45)), g.mul(box(ay, by, by + .45), g.m('LESS_THAN', ax, bx + .45))); st = g.m('GREATER_THAN', g.m('FRACT', g.mul(g.add(x, y), .95)), .5); yel = g.m('MAXIMUM', box(g.m('ABSOLUTE', g.sub(y, 16.5)), 1.25, 1.37), box(g.m('ABSOLUTE', g.add(y, 18.5)), 1.25, 1.37)); wht = g.mul(box(ax, 15.0, 15.10), g.m('LESS_THAN', ay, 14.0)); c = g.mix(g.mul(g.mul(hz, wear), .95), c, g.mix(st, (.035, .034, .033), (.62, .40, .035))); c = g.mix(g.mul(g.mul(yel, wear), .95), c, (.62, .40, .035)); c = g.mix(g.mul(g.mul(wht, wear), .9), c, (.60, .60, .57)); pt = g.mul(wear, g.m('MAXIMUM', hz, g.m('MAXIMUM', yel, wht)))
        ro = g.add(g.mixf(g.mr(md, .35, .7), .20, .38), g.mul(fn, .10)); ro = g.mixf(stn, ro, .16); ro = g.mixf(pt, ro, .33); h = g.add(g.mul(fn, .25), g.add(g.mul(dark, -2.0), g.add(g.mul(gr, .06), g.mul(pt, .25)))); return g.bsdf(col=c, rough=ro, spec=.5, normal=g.bump(h, .003, .7))
    mesh('floor', [(LX, -WY, 0), (HX, -WY, 0), (HX, WY, 0), (LX, WY, 0)], [(0, 1, 2, 3)], mat('floor', floor), 'GROUND'); pw = mat('stencil', lambda g: g.bsdf(col=(.62, .40, .035), rough=.4, alpha=g.mr(g.noise(g.pos(), 5, 7, .78), .56, .60, 1, 0)))
    for txt, x, y, s, a in (('BAY 2', -4.6, -13.6, 2.1, 0), ('KEEP CLEAR', 8.6, 6.5, .95, -math.pi / 2)):
        cu = bpy.data.curves.new(txt, 'FONT'); cu.body = txt; cu.size = s; cu.space_character = 1.12; o = bpy.data.objects.new(txt, cu); coll('GROUND').objects.link(o); o.location = (x, y, .0015); o.rotation_euler = (0, 0, a); cu.materials.append(pw)
    # ---- outside: apron, grass, far trees
    def apron(g): P = g.pos(); n = g.noise(P, .15, 6, .6); m_ = g.noise(P, 4, 5, .7); c = g.mix(n, (.27, .265, .25), (.40, .39, .37)); c = g.vm('SCALE', c, scale=g.add(.8, g.mul(m_, .4))); gx = g.mr(g.sep(P)[0], -118, -121); return g.bsdf(col=g.mix(gx, c, g.mix(n, (.07, .10, .03), (.16, .17, .07))), rough=.8)
    mesh('apron', [(-900, -900, -.02), (LX - .01, -900, -.02), (LX - .01, 900, -.02), (-900, 900, -.02)], [(0, 1, 2, 3)], mat('apron', apron), 'FAR'); lf = m_leaf('tree', (.030, .050, .014), (.075, .10, .028), .6, .2, 0, 0, 0); ft = []
    for i in range(4):
        b = MB()
        for j in range(500): v = rng.normal(size=3); v /= np.linalg.norm(v); r = .5 * rng.uniform(.6, 1.1) * (1 + .35 * perlin(v[None] * 2.2, i)[0]); p = v * r * (1, 1, .85) + (0, 0, .72); b.add(*leaf(.12, .09, 'ovate', 3, 2), r=rng.random(), X=aim(p, rng.normal(size=3), rng.normal(size=3)))
        ft.append(b.obj('ft%d' % i, [lf], 'KIT'))
    n = 260; y = rng.uniform(-420, 420, n); x = -200 - 60 * rng.random(n); s = rng.uniform(9, 17, n); scatter('ftrees', ft, np.stack([x, y, 0 * x - .5], 1), S=s, where='FAR')
    # ---- shell
    sheetm = mat('sheet', lambda g: g.bsdf(col=g.mix(g.mul(g.mr(g.noise(g.map(g.pos(), scale=(.9, .9, .07)), 1, 6, .66), .50, .72), .75), g.mix(g.mul(g.mr(g.noise(g.map(g.pos(), scale=(2.6, 2.6, .10)), 1, 5, .7), .60, .74), .6), g.mix(g.mr(g.noise(g.pos(), .10, 4, .6), .35, .65), (.165, .185, .185), (.285, .300, .290)), (.16, .085, .045)), (.075, .078, .075)), rough=.5, metal=.2)); steel = mat('steelp', lambda g: g.bsdf(col=g.mix(g.mr(g.noise(g.pos(), .9, 6, .65), .4, .7), (.130, .165, .180), (.085, .110, .125)), rough=.48)); gal = mat('gal', lambda g: g.bsdf(col=g.mix(g.noise(g.pos(), 3, 5, .6), (.42, .43, .44), (.60, .61, .62)), rough=.42, metal=.9)); blk = flat('blk', (.022, .022, .024), .45); yel = mat('yel', lambda g: g.bsdf(col=g.vm('SCALE', (.66, .40, .025), scale=g.add(.72, g.mul(g.noise(g.pos(), 1.6, 6, .65), .5))), rough=.38, coat=.2)); red = mat('red', lambda g: g.bsdf(col=g.vm('SCALE', (.48, .030, .022), scale=g.add(.75, g.mul(g.noise(g.pos(), 2, 5, .6), .4))), rough=.30, coat=.4)); blu = mat('blu', lambda g: g.bsdf(col=g.vm('SCALE', (.028, .075, .17), scale=g.add(.6, g.mul(g.noise(g.pos(), 1.3, 5, .65), .8))), rough=.42)); wood = mat('wood', lambda g: g.bsdf(col=g.mix(g.noise(g.map(g.pos(), scale=(1, 9, 9)), 1.6, 5, .6), (.20, .13, .07), (.40, .29, .17)), rough=.65)); conc = mat('kerb', lambda g: g.bsdf(col=g.mix(g.noise(g.pos(), .8, 6, .65), (.20, .195, .185), (.33, .32, .305)), rough=.8))
    def corr(nm, a, b, z0, z1, m=sheetm, pitch=.30, dep=.045, z1b=None):  # ribbed wall from a to b
        a, b = np.array(a, float), np.array(b, float); L = np.linalg.norm(b - a); d = (b - a) / L; nrm = np.array([-d[1], d[0]]); k = int(L / pitch); u = []; o = []
        for i in range(k): u += [i * pitch, i * pitch + .11, i * pitch + .15, i * pitch + .26]; o += [0, 0, dep, dep]
        u = np.clip(np.array(u), 0, L); o = np.array(o); p = a[None] + d[None] * u[:, None] + nrm[None] * o[:, None]; zt = z1 if z1b is None else z1 + (z1b - z1) * u / L; V = np.concatenate([np.column_stack([p, np.full(len(p), z0)]), np.column_stack([p, np.broadcast_to(zt, len(p))])]); n = len(p); return mesh(nm, V, np.stack([np.arange(n - 1), np.arange(1, n), np.arange(1, n) + n, np.arange(n - 1) + n], 1), m, 'FAR')
    for s in (-1, 1): corr('side%d' % s, (LX, s * WY), (HX, s * WY), 2.4, 10.4); corr('sideb%d' % s, (LX, s * WY), (HX, s * WY), 12.4, EH + .3)
    corr('endR1', (HX, -WY), (HX, 0), 2.4, EH, z1b=RH); corr('endR2', (HX, 0), (HX, WY), 2.4, RH, z1b=EH); corr('endL1', (LX, -WY), (LX, -DW), 0, EH, z1b=EH + (RH - EH) * (1 - DW / WY)); corr('endL2', (LX, DW), (LX, WY), 0, EH + (RH - EH) * (1 - DW / WY), z1b=EH); corr('endL3', (LX, -DW), (LX, 0), DH, EH + (RH - EH) * (1 - DW / WY), z1b=RH); corr('endL4', (LX, 0), (LX, DW), DH, RH, z1b=EH + (RH - EH) * (1 - DW / WY))
    k = B('kerb').mat(conc)
    for s in (-1, 1): k.box(((LX + HX) / 2, s * WY, 1.2), (HX - LX, .35, 2.4))
    k.box((HX, 0, 1.2), (.35, 2 * WY, 2.4)); k.out('FAR')
    # window band and roof with light panels
    pane = mat('pane', lambda g: g.emis((.86, .95, 1.0), g.mul(1.35, g.add(.65, g.mul(g.noise(g.pos(), .35, 5, .6), .7))))); w = B('panes').mat(pane); fr = B('frames').mat(steel)
    for s in (-1, 1):
        w.box(((LX + HX) / 2, s * (WY + .05), 11.4), (HX - LX, .04, 2.0)); fr.box(((LX + HX) / 2, s * (WY - .03), 10.4), (HX - LX, .14, .16)).box(((LX + HX) / 2, s * (WY - .03), 12.4), (HX - LX, .14, .16)).box(((LX + HX) / 2, s * (WY - .03), 11.4), (HX - LX, .06, .05))
        for x in np.arange(LX, HX, 1.5): fr.box((x, s * (WY - .03), 11.4), (.05, .08, 2.0))
    sl = (RH - EH) / WY; ang = math.atan(sl); roof = mat('roof', lambda g: g.bsdf(col=g.mix(g.noise(g.pos(), .5, 5, .6), (.15, .155, .155), (.25, .255, .25)), rough=.55, metal=.2)); r_ = B('roof').mat(roof)
    for s in (-1, 1):
        for x in np.arange(LX, HX, 1.0): 
            lit_ = int((x - LX) // 8) % 2 == 1 and int(x - LX) % 8 in (3, 4); 
            for y0, y1 in ((0, 8), (8, 24), (24, WY)): m = pane if lit_ and y0 == 8 else roof; r_.mat(m).add([(x, s * y0, RH - sl * y0 + .25), (x + 1, s * y0, RH - sl * y0 + .25 + 0), (x + 1, s * y1, RH - sl * y1 + .25), (x, s * y1, RH - sl * y1 + .25)], [(0, 1, 2, 3)]); 
            r_.mat(roof).box((x, s * WY / 2, (RH + EH) / 2 + .28), (.07, WY / math.cos(ang), .06), (-s * ang, 0, 0))
    r_.out('FAR')
    sk_ = B('skin').mat(flat('skin', (.05, .055, .055), .8)); LL = HX - LX
    sk_.box((HX + .4, 0, RH / 2 + .3), (.1, 2 * WY + 3, RH + 1.4))
    for s in (-1, 1): sk_.box(((LX + HX) / 2, s * (WY + .45), 5.1), (LL + 1, .1, 10.6)).box(((LX + HX) / 2, s * (WY + .45), 14.6), (LL + 1, .1, 4.4)).box(((LX + HX) / 2, s * (WY + .1), EH + .45), (LL + 1, .9, .5)).box((HX - .1, s * (WY - .1), 8), (.9, .9, 16.5)).box((LX + .1, s * (WY - .1), 8), (.9, .9, 16.5)).box((LX - .25, s * (DW + WY) / 2, 7.5), (.1, WY - DW, 15))
    sk_.out('FAR')
    def ibeam(b, p, q, h=.4, w=.2, t=.03, up=(0, 0, 1)):
        p, q = Vector(p), Vector(q); d = (q - p); L = d.length; d.normalize(); u = Vector(up); s = d.cross(u).normalized(); u = s.cross(d); c = (p + q) / 2; R = Matrix((d, s, u)).transposed(); 
        for oy, oz, dy, dz in ((0, 0, t, h), (0, h / 2, w, t), (0, -h / 2, w, t)): V = [c + R @ Vector((sx * L / 2, oy + sy * dy / 2, oz + sz * dz / 2)) for sx in (-1, 1) for sy in (-1, 1) for sz in (-1, 1)]; b.add(V, [(0, 1, 3, 2), (4, 6, 7, 5), (0, 4, 5, 1), (2, 3, 7, 6), (0, 2, 6, 4), (1, 5, 7, 3)])
    s_ = B('frame').mat(steel); XS = np.arange(LX + .4, HX, 8.0)
    for x in XS:
        for s in (-1, 1): ibeam(s_, (x, s * (WY - .45), 0), (x, s * (WY - .45), EH), .55, .32, .035, (0, 1, 0)); ibeam(s_, (x, s * (WY - .45), EH - .1), (x, 0, RH - .1), .28, .22, .03); s_.box((x, s * (WY - .45), .06), (.6, .85, .12))
        ibeam(s_, (x, -(WY - .45), EH - 1.1), (x, WY - .45, EH - 1.1), .24, .2, .03); N = 18
        for i in range(N): y0, y1 = -WY + .45 + (2 * WY - .9) * i / N, -WY + .45 + (2 * WY - .9) * (i + 1) / N; t0, t1 = [RH - .1 - sl * abs(v) for v in (y0, y1)]; s_.tube((x, y0, EH - 1.1), (x, y0, t0), .045, 6); s_.tube(*(((x, y0, EH - 1.1), (x, y1, t1)) if i < N / 2 else ((x, y0, t0), (x, y1, EH - 1.1))), .04, 6)
    for s in (-1, 1):
        for y in np.arange(2, WY, 3.5): ibeam(s_, (LX, s * y, RH - sl * y + .05), (HX, s * y, RH - sl * y + .05), .2, .1, .02)
        for x in XS[:-1][::3]: s_.tube((x, s * (WY - .5), .5), (x + 8, s * (WY - .5), EH - 1.5), .03, 6); s_.tube((x + 8, s * (WY - .5), .5), (x, s * (WY - .5), EH - 1.5), .03, 6)
        for z in (4.4, 6.6, 8.6): s_.box(((LX + HX) / 2, s * (WY - .12), z), (HX - LX, .12, .16))
        ibeam(s_, (LX + .4, s * (WY - 1.25), 11.0), (HX, s * (WY - 1.25), 11.0), .6, .3, .04)
    s_.out('FAR')
    # doors slid open, hazard edge
    dr = B('door').mat(sheetm)
    for s in (-1, 1):
        for i in range(3): dr.mat(sheetm).box((LX + .5 + .28 * i, s * (DW + 3.2 + 3.4 * i * .55), DH / 2), (.16, 6.6, DH)); dr.mat(steel); [dr.box((LX + .62 + .28 * i, s * (DW + 3.2 + 3.4 * i * .55), zz), (.1, 6.6, .16)) for zz in (.2, 3.2, 6.3, 9.4, DH - .2)]
        for j in range(16): dr.mat(yel if j % 2 else blk).box((LX + .2, s * (DW + .12), j * .3 + .15), (.4, .25, .3))
    dr.mat(steel).box((LX + .5, 0, DH + .35), (.9, 2 * DW + 14, .7)); dr.out('FAR')
    # lamps: round high bays
    hb = B('bays'); lm = glow('lampface', (1, .925, .80), 40)
    for x in XS[:-1] + 4:
        for y in (-27, -13.5, 0, 13.5, 27): z = 14.0; hb.mat(gal).tube((x, y, z + .10), (x, y, z + .34), .34, 16, .16).tube((x, y, z + .34), (x, y, z + .55), .10, 10); hb.mat(blk).tube((x, y, z + .55), (x, y, RH - sl * abs(y)), .012, 5); hb.mat(lm).tube((x, y, z + .085), (x, y, z + .095), .31, 16)
    hb.out('FAR')
    # bridge crane high up on the right
    cr = B('crane').mat(yel); cx = 25.0
    for o in (-1.1, 1.1): ibeam(cr, (cx + o, -(WY - 1.25), 12.0), (cx + o, WY - 1.25, 12.0), 1.15, .42, .05)
    for s in (-1, 1): cr.box((cx, s * (WY - 1.25), 11.75), (3.8, .5, .55))
    cr.box((cx, 8.5, 12.95), (2.9, 1.7, .5)).mat(gal).tube((cx - .8, 8.5, 13.4), (cx + .8, 8.5, 13.4), .33, 14).mat(blk).box((cx + 1.6, 8.9, 13.3), (.6, .5, .5)); [cr.tube((cx + o, 8.5 + e, 13.2), (cx + o * .4, 8.5 + e, 6.6), .014, 5) for o in (-.35, .35) for e in (-.1, .1)]; cr.mat(yel).box((cx, 8.5, 6.4), (.42, .3, .6)).mat(blk); cr.path([(cx, 8.5, 6.1), (cx, 8.5, 5.85), (cx + .16, 8.5, 5.62), (cx + .05, 8.5, 5.42), (cx - .15, 8.5, 5.5)], .045, 8); cr.out('FAR')
    card = mat('card', lambda g: g.bsdf(col=g.vm('SCALE', (.30, .20, .115), scale=g.add(.6, g.mul(g.noise(g.pos(), .9, 5, .6), .8))), rough=.85)); bin_ = flat('bin', (.10, .13, .10), .5)
    # ---- the working edge of the room, beyond 30 m: benches, shelves, drums, pallets, ducts
    f = B('gear'); 
    def shelf(b, x, y, w, h, a, d=.9):
        R = Euler((0, 0, a)).to_matrix(); T = lambda p: Vector((x, y, 0)) + R @ Vector(p); b.mat(blu)
        for sx in (-1, 1):
            for sy in (-1, 1): b.box(T((sx * w / 2, sy * d / 2, h / 2)), (.09, .07, h), (0, 0, a))
        for z in np.arange(.35, h, 1.25):
            b.mat(yel); [b.box(T((0, sy * d / 2, z)), (w, .05, .12), (0, 0, a)) for sy in (-1, 1)]; b.mat(wood).box(T((0, 0, z + .07)), (w, d, .03), (0, 0, a)); u = -w / 2 + .3
            while u < w / 2 - .3: ww = rng.uniform(.3, .8); hh = rng.uniform(.2, .85); b.mat([card, card, blk, gal, blk, blu, red, sheetm, wood, card, steel, gal, card, bin_][rng.integers(14)]); (b.box(T((u + ww / 2, rng.uniform(-.1, .1), z + .085 + hh / 2)), (ww, rng.uniform(.4, .8), hh), (0, 0, a + rng.normal(0, .05))) if rng.random() < .8 else b.tube(T((u + ww / 2, 0, z + .085)), T((u + ww / 2, 0, z + .085 + hh)), ww / 2.2, 14)); u += ww + rng.uniform(.03, .35)
    for x in np.arange(-24, 46, 5.6): shelf(f, x, WY - 1.7, 5.0, rng.uniform(3.8, 6.4), 0) if rng.random() < .75 else None
    for y in np.arange(-30, 32, 5.6): shelf(f, HX - 1.4, y, 5.0, rng.uniform(3.6, 5.2), math.pi / 2) if abs(y - 2) > 5 else None
    def bench(b, x, y, w, a):
        R = Euler((0, 0, a)).to_matrix(); T = lambda p: Vector((x, y, 0)) + R @ Vector(p); b.mat(wood).box(T((0, 0, .92)), (w, .8, .07), (0, 0, a)); b.mat(steel)
        for sx in (-1, 1):
            for sy in (-1, 1): b.box(T((sx * (w / 2 - .1), sy * .33, .45)), (.08, .08, .9), (0, 0, a))
        b.box(T((0, .38, 1.6)), (w, .04, 1.2), (0, 0, a)).mat(red).box(T((-w / 4, 0, .55)), (.7, .65, .6), (0, 0, a))
        for i in range(12): b.mat([gal, blk, red, yel][rng.integers(4)]).box(T((rng.uniform(-w / 2, w / 2) * .9, rng.uniform(-.3, .25), 1.02)), (rng.uniform(.06, .4), rng.uniform(.05, .25), rng.uniform(.05, .25)), (0, 0, rng.uniform(0, 3)))
        for i in range(14): b.mat([gal, blk][rng.integers(2)]).box(T((rng.uniform(-w / 2, w / 2) * .92, .345, rng.uniform(1.15, 2.1))), (.05, .02, rng.uniform(.12, .4)), (0, rng.normal(0, .1), a))
    for x in (-34, -26, -12, -4, 6, 30): bench(f, x, -WY + 1.6, 4.0, math.pi)
    def drum(b, x, y, m, z=0): b.mat(m).tube((x, y, z), (x, y, z + .88), .29, 18).tube((x, y, z + .28), (x, y, z + .31), .302, 18).tube((x, y, z + .57), (x, y, z + .60), .302, 18).mat(blk).tube((x + .16, y, z + .88), (x + .16, y, z + .895), .04, 8)
    def pallet(b, x, y, a, h=.8, m=wood):
        R = Euler((0, 0, a)).to_matrix(); T = lambda p: Vector((x, y, 0)) + R @ Vector(p); b.mat(wood); [b.box(T((0, v, .13)), (1.2, .1, .022), (0, 0, a)) for v in np.linspace(-.45, .45, 7)]; [b.box(T((v, 0, .06)), (.1, 1.0, .1), (0, 0, a)) for v in (-.52, 0, .52)]; b.mat(m).box(T((0, 0, .15 + h / 2)), (1.08, .9, h), (0, 0, a))
    for i in range(16): a = rng.uniform(0, 6.28); r = rng.uniform(31, 44); x, y = np.clip(math.sin(a) * r, 8, 46), np.clip(math.cos(a) * r, -33, 33); (drum(f, x, y, [blu, red, blk, gal][rng.integers(4)]) if math.hypot(x, y) > 30.5 else None)
    for i in range(18):
        x, y = rng.uniform(-30, 46), rng.choice([-1, 1]) * rng.uniform(30.6, 33.5); pallet(f, x, y, rng.normal(0, .15), rng.uniform(.3, 1.3), [wood, blk, sheetm, blu][rng.integers(4)])
    for s in (-1, 1): f.mat(gal).tube((LX + 4, s * (WY - 2.6), 13.2), (HX - 1, s * (WY - 2.6), 13.2), .42, 18); [f.tube((x, s * (WY - 2.6), 13.2), (x, s * (WY - 2.6) - s * .9, 12.7), .22, 12) for x in np.arange(-38, 46, 8)]
    for x, y in ((HX - .3, 2.0),): f.mat(steel).box((x, y, 2.6), (.15, 5.2, 5.2)).mat(gal); [f.box((x - .08, y, z), (.05, 5.0, .04)) for z in np.arange(.3, 5.2, .28)]
    f.mat(red).box((-20, -WY + .5, 1.5), (.5, .25, .8)); f.mat(gal); [f.tube((LX + 3, s * (WY - .35), z), (HX, s * (WY - .35), z), .035, 6) for s in (-1, 1) for z in (3.1, 3.25, 9.6)]; f.out('FAR', bevel=.012); B('exit').mat(glow('exit', (.03, .9, .3), 3)).box((HX - .5, 2, 5.7), (.06, .9, .32)).box((10, -WY + .4, 3.3), (.9, .06, .32)).out('FAR')
    # ---- near things: tool chest, wheeled gantry, steps, drums, cones, parts on a pallet
    n_ = B('nstuff')
    def chest(x, y, a, h=1.35, w=1.25, m=red):
        R = Euler((0, 0, a)).to_matrix(); T = lambda p: Vector((x, y, 0)) + R @ Vector(p); n_.mat(m).box(T((0, 0, .16 + h / 2)), (w, .55, h), (0, 0, a)); z = .22
        for q in (.30, .26, .22, .18, .14, .12): 
            if z + q > .16 + h: break
            n_.mat(m).box(T((0, -.285, z + q / 2)), (w - .08, .02, q - .02), (0, 0, a)).mat(gal).box(T((0, -.31, z + q - .035)), (w - .16, .025, .022), (0, 0, a)); z += q
        n_.mat(blk).box(T((0, 0, .17 + h)), (w + .02, .57, .03), (0, 0, a)); [n_.tube(T((sx * (w / 2 - .1), sy * .2 - .02, .07)), T((sx * (w / 2 - .1), sy * .2 + .02, .07)), .07, 12) for sx in (-1, 1) for sy in (-1, 1)]
        for i in range(7): n_.mat([gal, blk, yel, blu][rng.integers(4)]).box(T((rng.uniform(-w / 2, w / 2) * .85, rng.uniform(-.2, .2), .24 + h)), (rng.uniform(.08, .35), rng.uniform(.04, .16), rng.uniform(.04, .12)), (0, 0, rng.uniform(0, 3)))
    chest(14.6, 12.4, .5); chest(16.2, 11.6, .42, 1.05, .9, blk); chest(-13.4, 17.8, -.35, 1.45, 1.4)
    gx, gy = -3.0, 21.0; gw, gh = 11.0, 8.2; n_.mat(yel)  # wheeled gantry behind the dinosaur
    for s in (-1, 1):
        for e in (-1, 1): n_.tube((gx + s * gw / 2, gy + e * 1.7, .35), (gx + s * gw / 2, gy + e * .25, gh), .10, 8)
        n_.box((gx + s * gw / 2, gy, .35), (.2, 3.9, .2)).box((gx + s * gw / 2, gy, 2.9), (.12, 2.6, .12)); n_.mat(blk); [n_.tube((gx + s * gw / 2 - .06, gy + e * 1.75, .18), (gx + s * gw / 2 + .06, gy + e * 1.75, .18), .18, 14) for e in (-1, 1)]; n_.mat(yel)
    ibeam(n_, (gx - gw / 2 - .6, gy, gh + .28), (gx + gw / 2 + .6, gy, gh + .28), .55, .3, .05); n_.mat(blk).box((gx + 2.2, gy, gh - .25), (.6, .45, .5)).mat(gal).tube((gx + 2.2, gy, gh - .5), (gx + 2.2, gy, 4.4), .018, 6).mat(yel).box((gx + 2.2, gy, 4.25), (.2, .16, .3)).mat(gal).path([(gx + 2.2, gy, 4.1), (gx + 2.3, gy, 3.95), (gx + 2.2, gy, 3.82), (gx + 2.1, gy, 3.9)], .025, 6)
    sx_, sy_ = 19.8, 3.0  # rolling steps
    for i in range(9): n_.mat(gal).box((sx_ + i * .27, sy_, .3 + i * .30), (.30, 1.1, .04)); 
    n_.box((sx_ + 3.0, sy_, 2.98), (1.3, 1.1, .05)).mat(yel)
    for e in (-1, 1):
        n_.tube((sx_ - .1, sy_ + e * .55, .15), (sx_ + 2.35, sy_ + e * .55, 2.95), .035, 8).tube((sx_ + .1, sy_ + e * .55, 1.25), (sx_ + 2.4, sy_ + e * .55, 3.95), .025, 8).tube((sx_ + 2.4, sy_ + e * .55, 3.95), (sx_ + 3.65, sy_ + e * .55, 3.95), .025, 8); [n_.tube((sx_ + v, sy_ + e * .55, .05 + max(0, 0)), (sx_ + v, sy_ + e * .55, 3.95 if v > 2.3 else 2.0 + (v - .9) * 1.15), .025, 8) for v in (.95, 2.4, 3.65)]; n_.tube((sx_ + .1, sy_ + e * .55, .1), (sx_ + 3.65, sy_ + e * .55, .1), .03, 8)
    for x, y, m in ((18.6, 14.8, blu), (19.3, 14.5, blu), (18.9, 15.5, red), (-19.8, 13.8, blk), (-20.4, 14.4, blu)): drum(n_, x, y, m)
    pallet(n_, 11.6, 18.6, .25, .55, wood); pallet(n_, -17.4, 15.6, -.3, .9, sheetm); n_.mat(gal).tube((11.6, 18.6, .75), (11.6, 18.6, 1.05), .42, 20).tube((11.6, 18.6, 1.05), (11.6, 18.6, 1.4), .2, 16)
    cone = flat('cone', (.75, .13, .02), .5); wh = flat('wh', (.7, .7, .68), .5)
    for x, y in ((13.6, 8.6), (13.9, -9.2), (-14.2, 9.8), (-13.7, -8.0)): n_.mat(blk).box((x, y, .02), (.36, .36, .04)).mat(cone).tube((x, y, .04), (x, y, .34), .13, 12, .075).mat(wh).tube((x, y, .34), (x, y, .46), .075, 12, .055).mat(cone).tube((x, y, .46), (x, y, .68), .055, 12, .022)
    n_.out('NEAR'); C.free_rect = (0, 0, 1, 1); C.near_size = 2048
    hz = B('hose').mat(flat('hose', (.03, .06, .20), .4)); P, D = wander((13.4, 11.4, .02), (-1, -.3, 0), 11, 60, .22, rng); P[:, 2] = .02; hz.path([tuple(p) for p in P], .014, 6); P, D = wander((-13.2, 16.2, .02), (.4, -1, 0), 12, 60, .2, rng); P[:, 2] = .02; hz.mat(flat('cord', (.55, .22, .02), .5)).path([tuple(p) for p in P], .011, 6); hz.out('GROUND'); c = bpy.context.scene.cycles; c.diffuse_bounces = 6; c.max_bounces = 10
