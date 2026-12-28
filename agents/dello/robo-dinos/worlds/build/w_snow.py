from nat import *
def build(C):
    C.name = 'Snow field'; C.target = .20; C.dome = 58; C.wide = 116; C.tall = ('fir', 'farfirs'); C.lift = [48, 110]; C.wet = 0; C.cut = .6; C.q = 92; C.note = 'White ground throws light up from below. Dark metal stands out sharp, and the belly and legs get lit, so there is nowhere to hide weak parts.'
    rng = R_(71); pic_ = skypic('snow'); sd = sun(250, 22, 2.6, (1, .86, .70), 1.6); C.haze = dict(density=.0011, height=260, color=tuple(v * .95 for v in pic_.hor), glow=(.16, .12, .07), gpow=5, nosky=1)
    def sky(g, d, D): z = g.sep(d)[2]; c = pic_(g, d); cc = g.m('MAXIMUM', g.vm('DOT_PRODUCT', d, tuple(sd)), 0); c = g.vm('ADD', c, g.vm('SCALE', (1, .86, .68), scale=g.add(g.mul(g.m('POWER', cc, 90), .55), g.mul(g.m('POWER', cc, 1800), 2.2)))); c = g.vm('ADD', c, g.vm('SCALE', g.vm('SCALE', (30, 26, 20), scale=g.mr(cc, math.cos(math.radians(.9)), math.cos(math.radians(.3)))), scale=D)); return g.mix(g.m('EXPONENT', g.mul(g.m('MAXIMUM', z, 0), -12)), c, haze_color(g, d))
    world(sky)
    hf = lambda x, y, r: .09 * fbm(P2(x * .6, y), .10, 4, seed=2) + sm(r, 34, 150) * 2.4 * (fbm(P2(x, y), .018, 4, seed=4)) + sm(r, 500, 3000) * 260 * np.maximum(fbm(P2(x, y), .0007, 5, seed=6) + .28, 0) + sm(y, 60, 240) * 7
    TR = []  # a line of old boot and animal tracks, as little dents (x, y, heading)
    p = np.array([-31.0, -9.0]); a = 1.15
    for i in range(130): a += rng.normal(0, .035); p = p + np.array([math.sin(a), math.cos(a)]) * .36; TR.append((*p, a, i % 2, .5))
    p = np.array([30.0, -22.0]); a = -.75
    for i in range(150): a += rng.normal(0, .06); p = p + np.array([math.sin(a), math.cos(a)]) * (.75 if i % 4 == 0 else .13); TR.append((*p, a, i % 2, .2))
    N_ = 2048; img = np.zeros((N_, N_), np.float32); px = N_ / 72.0
    for x, y, a, s, sz in TR:
        x += math.cos(a) * .11 * (1 if s else -1) * (sz / .5); y -= math.sin(a) * .11 * (1 if s else -1) * (sz / .5); cx, cy = (x + 36) * px, (y + 36) * px; k = int(.5 * px) + 2; X0, Y0 = int(cx), int(cy)
        if not (k < X0 < N_ - k and k < Y0 < N_ - k): continue
        gx, gy = np.meshgrid(np.arange(-k, k + 1), np.arange(-k, k + 1)); u = (gx * math.cos(a) - gy * math.sin(a)) / px / (.075 * sz / .5 + .02); v = (gx * math.sin(a) + gy * math.cos(a)) / px / (.17 * sz / .5 + .01); q = u * u + v * v; img[Y0 - k:Y0 + k + 1, X0 - k:X0 + k + 1] += np.where(q < 1, -1.0, 0) * (1 - q ** 3).clip(0, 1) + .35 * np.exp(-((np.sqrt(q) - 1.25) / .22) ** 2)
    im = bpy.data.images.new('tracks', N_, N_, float_buffer=True, alpha=False); im.colorspace_settings.name = 'Non-Color'; b4 = np.ones((N_, N_, 4), np.float32); b4[..., :3] = (img[..., None] * .4 + .5); im.pixels.foreach_set(b4.ravel()); im.pack()
    def snow(g):
        P = g.pos(); x, y, z = g.sep(P); f = g.com(x, y, 0); w = g.map(f, rot=(0, 0, .55), scale=(.42, 1.7, 1)); big = g.noise(w, .16, 4, .55, dist=.4); sast = g.noise(w, .95, 5, .6, dist=.5); rip = g.noise(w, 5.0, 3, .5, dist=.3); fn = g.noise(f, 38, 4, .7); t = g.n('ShaderNodeTexImage', image=im, interpolation='Cubic', extension='EXTEND'); g.put(t.inputs[0], g.vm('ADD', g.vm('SCALE', f, scale=1 / 72), (.5, .5, 0))); tk = g.mul(g.sub(g.sep(t.outputs[0])[0], .5), 2.5); crust = g.mr(g.noise(f, .13, 4, .6), .46, .58); c = g.mix(g.mr(big, .3, .7), (.80, .835, .885), (.885, .895, .905)); c = g.mix(g.mul(g.m('MAXIMUM', g.mul(tk, -1), 0), .35), c, (.62, .69, .80)); h = g.add(g.add(g.mul(big, 2.4), g.mul(g.mul(sast, 1.25), g.add(.35, g.mul(crust, .75)))), g.add(g.mul(rip, .22), g.add(g.mul(fn, .045), g.mul(tk, .9)))); sp = g.mr(g.noise(f, 420, 1, .5), .72, .78); s = g.bsdf(col=c, rough=g.mixf(crust, .75, .48), spec=.35, normal=g.bump(h, .13, .85), sss=0); return s
    sheet('ground', mat('snow', snow), hf, 9000); Z = lambda x, y: height_at(hf, x, y)
    # crumbs of snow, dry stalks, needles and bits blown from the trees
    sn = flat('snowbit', (.86, .88, .905), .6); ck = [rockobj('c%d' % i, rng, sn, 'KIT', sub=2, sq=(1, .8, .6), rough=.2, cuts=3, soft=.1) for i in range(4)]; n = 9000; x, y = ringpts(rng, n, 0, 46); kp = fbm(P2(x, y), .2, 3, seed=12) + rng.normal(0, .15, n) > .12; x, y = x[kp], y[kp]; s = .006 + .03 * rng.random(len(x)) ** 4; scatter('crumbs', ck, np.stack([x, y, Z(x, y)], 1), S=s, where='GROUND'); dg = m_leaf('stalk', (.24, .17, .08), (.44, .34, .18), .6, .3, 0, 0, .2, light=(.7, .5, .25)); tw = m_plain('twig', (.07, .05, .035), (.18, .14, .10)); sk = [tuft(rng, 9, .24, .0035, .5, .8, .05, 4).obj('s%d' % i, [dg], 'KIT') for i in range(6)]; n = 2600; x, y = ringpts(rng, n, 5, 46); kp = fbm(P2(x, y), .11, 4, seed=22) + .16 * sm(np.hypot(x, y), 8, 34) + rng.normal(0, .06, n) > .22; x, y = x[kp], y[kp]; scatter('stalks', sk, np.stack([x, y, Z(x, y) - .03], 1), S=rng.uniform(.4, 1.0, len(x)), where='GROUND'); b = MB()
    for i in range(420): x, y = [float(v[0]) for v in ringpts(rng, 1, 2, 46)]; a = rng.uniform(0, 6.28); L = rng.uniform(.03, .28); P, D = wander((x, y, float(Z(np.array([x]), np.array([y]))[0]) + .006), (math.cos(a), math.sin(a), 0), L, 4, .15, rng); P[:, 2] = P[0, 2]; b.add(*tube(P, .0015 + .006 * L, 4), r=rng.random())
    b.obj('bits', [tw], 'GROUND')
    # ---- firs behind, and a far dark line all around
    nd = m_leaf('needle', (.010, .026, .014), (.030, .060, .028), .5, .12, 0, 0, 0); br = m_bark('bark', (.05, .040, .032), (.17, .135, .105), mossy=-1, wet=0, lichen=.3); hz = lambda x, y: float(Z(np.array([x]), np.array([y]))[0]) - .1; edge = lambda t, r: (-86 < t < 98) and r > 57 + 16 * abs(math.sin(t * .05)) * (1 if t > 0 else .6); sp = [(x, y, hz(x, y), rng.uniform(.45, 1.15) * (1 if math.hypot(x, y) > 66 else .85)) for x, y in stand(rng, 105, 57, 88, 3.6, 1.0, edge) + stand(rng, 120, 88, 150, 5.0, 1.0, edge)]; firs('fir', rng, sp, (nd, br, sn), 8, .05, (11, 25), dens=.92)
    fk = []
    for i in range(6):
        b, P, E, S = firpoints(rng, 1.0 * (15 + i * 2), 3.3, .05, .9, .8); q = MB(); V0, F0, U0 = leaf(.62, .55, 'ovate', 4, 3, -.35, .5)
        for p, e, s in zip(P, E, S): q.add(V0, F0, U0, rng.random(), 0 if rng.random() < .62 else 2, X(p, e, s * 1.5))
        q.put(b); fk.append(q.obj('fk%d' % i, [nd, br, sn], 'KIT'))
    n = 9000; x, y = ringpts(rng, n, 120, 2600, 1.6); r = np.hypot(x, y); t = np.degrees(np.arctan2(x, y)); kp = (fbm(P2(x, y), .0035, 4, seed=44) + .10 * sm(r, 300, 1200) + rng.normal(0, .03, n) > .07) | ((np.abs(t - 6) < 88) & (r > 150) & (r < 420)); x, y = x[kp], y[kp]; scatter('farfirs', fk, np.stack([x, y, Z(x, y) - .2], 1), S=rng.uniform(.6, 1.35, len(x)), where='FAR')
    bk = [shrub(rng, 1.3, 11, 5, .02, .006, 'lance', 4).obj('bb%d' % i, [dg, tw], 'KIT') for i in range(4)] + [tuft(rng, 46, .75, .006, .55, .9, .10, 5).obj('bt%d' % i, [dg], 'KIT') for i in range(5)]; n = 900; x, y = ringpts(rng, n, 31, 120, 1.6); kp = fbm(P2(x, y), .05, 3, seed=55) + rng.normal(0, .08, n) > .05; x, y = x[kp], y[kp]; scatter('brush', bk, np.stack([x, y, Z(x, y) - .05], 1), S=rng.uniform(.4, 1.1, len(x)), where='FAR')
    # ---- near: small firs with snow, an old fence line, stones with caps
    nb = MB(); rr = R_(77)
    for x, y, h in ((-14.5, 19.5, 4.6), (-18.6, 16.2, 2.6), (15.8, 21.2, 5.4), (21.8, 14.8, 3.0), (-23.6, 9.6, 3.4)):
        nb.put(nearfir(rr, h, .05), X((x, y, 0)), r=0)
    for i in range(12): a = math.radians(rr.uniform(-85, 95)); d = rr.uniform(17, 29); nb.put(tuft(rr, 22, .7, .010, .55, .9, .1, 4), X((math.sin(a) * d, math.cos(a) * d, 0), (0, 0, 0), rr.uniform(.7, 1.1)), r=rr.random(), m=3)
    nb.obj('nplants', [nd, br, sn, dg], 'NEAR')['vc'] = 1; wd = m_bark('post', (.10, .085, .07), (.32, .29, .25), mossy=-2, wet=0, lichen=.35, low=.1, groove=.015); b = MB(); c = MB(); P0 = np.array([9.5, 25.5]); P1 = np.array([25.5, 1.5]); k = 11; tops = []
    for i in range(k): p = P0 + (P1 - P0) * i / (k - 1) + rr.normal(0, .08, 2); h = rr.uniform(1.15, 1.4); l = rr.normal(0, .05, 2); Q = np.array([[p[0] + l[0] * z, p[1] + l[1] * z, z] for z in np.linspace(-.1, h, 6)]); b.add(*tube(Q, .075 * rr.uniform(.85, 1.15), 9, 1.5)); tops.append(Q); V, F, U = leaf(.24, .24, 'round', 7, 5, 0, 0); V = V.reshape(7, 5, 3); V[..., 0] -= .12; V[..., 2] = .11 * np.sqrt(np.clip(1 - (V[..., 0] ** 2 + V[..., 1] ** 2) / .0150, 0, 1)); c.add(V.reshape(-1, 3), F, U, X=X(Q[-1]))
    for i in range(k - 1):
        for f_ in (.42, .86):
            if rr.random() < .14: continue
            a, d = tops[i][0] * (1 - f_) + tops[i][-1] * f_, tops[i + 1][0] * (1 - f_) + tops[i + 1][-1] * f_; Q = hang(a, d, .03, 5); b.add(*tube(Q, .042, 7, 1.5)); cp = Q + np.array([0, 0, .045]); V, F, U = tube(cp, .040, 7); V[:, 2] = np.maximum(V[:, 2], np.repeat(cp[:, 2], 8) - .012); c.add(V, F, U)
    b.obj('nfence', [wd], 'NEAR'); c.obj('ncaps', [sn], 'NEAR'); rk = m_rock('stone', (.09, .088, .085), (.27, .26, .25), snow=1.0, lich=.2)
    for i, (x, y, s, sq) in enumerate(((-12.0, 20.6, .95, (1.3, .9, .6)), (-20.6, 13.0, .7, (1.1, .9, .6)))): V_, F_ = rock(R_(60 + i), 4, sq, .25, 10, .05); mesh('nrock%d' % i, V_ * s + np.array([x, y, s * .15]), F_, rk, 'NEAR', True)
    C.free_rect = (0, 0, 1, 1); C.near_size = 1024
