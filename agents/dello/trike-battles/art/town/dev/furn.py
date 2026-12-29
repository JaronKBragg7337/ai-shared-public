# what stands in the rooms. Each thing is drawn in its own frame: front toward -y, x along its width, z = 0 is the floor. w, d, h = its size in layout.py
from kit import *
OAK, DOAK, PINE, GREY, CREAM, RED, GRN, BLU, IRON, STEEL, TEAL = (.30, .165, .075), (.17, .085, .040), (.42, .29, .165), (.33, .33, .31), (.60, .55, .44), (.33, .055, .038), (.075, .16, .105), (.06, .125, .21), (.055, .056, .058), (.42, .43, .43), (.10, .27, .26)
F_ = {}
def thing(f): F_[f.__name__] = f; return f
def goodsrow(k, x0, x1, y, z, hmax, dp, r, q=1.25, full=.86, set_='goods'):
    """tins, boxes and jars on one shelf, front edge at y, standing on z; some gone, some fallen over"""
    x = x0 + .03
    while x < x1 - .16:
        w = min(r.uniform(.22, .62), x1 - x - .02); h = r.uniform(.45, .95) * hmax
        if r.random() > full: x += w * r.uniform(.6, 1.2); continue
        c = [(.30, .08, .05), (.07, .16, .10), (.42, .30, .09), (.07, .12, .21), (.42, .38, .30), (.22, .11, .055)][r.integers(6)]; dd = dp * r.uniform(.5, .95); u = r.uniform(0, .5); k.use('pwood', c, q * .6).box((x + w / 2, y + .02 + dd / 2, z + h / 2), (w - .015, dd, h), no='-y-z+y'); k.front_pic('goods%d' % r.integers(6), x + w / 2, z, w - .015, h, y=y + .02, q=q, m='clean_', part=(u, 0, u + min(.5, w * .55), 1)); x += w + r.uniform(0, .05)
def tin(k, x, y, z, r_, h, c, seg=8, lid=None, m='pwood'): k.use(m, c, .9).lathe([(r_, z), (r_, z + h)], seg) if (x == 0 and y == 0) else (k.push(x, y, 0), k.use(m, c, .9).lathe([(r_, z), (r_, z + h)], seg), k.use('bare', lid or (.45, .45, .44)).disc((0, 0, z + h), (0, 0, 1), r_ * .98, 0, seg), k.pop())
def sackpile(k, w, d, h, r, col=(1, 1, 1), n=None, sz=(.78, .46, .20)):
    lv = max(1, int(h / sz[2])); k.use('sack', (.4, .33, .22), .8)
    for l in range(lv):
        nx = max(1, int((w - l * .28) / sz[0])); ny = max(1, int((d - l * .14) / sz[1]))
        for i in range(nx):
            for j in range(ny):
                if l == lv - 1 and r.random() < .3: continue
                if 0 < l < lv - 1 and j == ny - 1 and ny > 1 and l < lv - 2: continue
                x = (i - (nx - 1) / 2) * sz[0] + r.normal(0, .025); y = (j - (ny - 1) / 2) * sz[1] + r.normal(0, .02); a, b, c = sz[0] * .52, sz[1] * .52, sz[2] * .60; z = l * sz[2] * .96 + c * .85; u = np.linspace(0, 1, 7); v = np.linspace(0, math.tau, 9); pr = np.array([.05, .62, .92, 1.0, .92, .62, .05]); X_ = (u * 2 - 1) * a; V = np.stack([np.repeat(X_[:, None], 9, 1), np.sign(np.cos(v))[None] * np.abs(np.cos(v))[None] ** .7 * b * pr[:, None], np.sign(np.sin(v))[None] * np.abs(np.sin(v))[None] ** .75 * c * (pr[:, None] ** .8)], -1); k.push(x, y, z, a=r.normal(0, .07), rx=r.normal(0, .05), ry=r.normal(0, .06)); cc = np.stack([X_ * .8, X_ * 0, X_ * 0], 1); k.patch(V, np.stack(np.broadcast_arrays((u * 2 * a)[:, None], (v / math.tau * (b + c) * 3)[None]), -1), c=cc, smooth=True); k.pop()
def drum(k, x, y, c, z=0, m='paint'): k.push(x, y, z); k.use(m, c, .9).lathe([(.285, .0), (.285, .27), (.30, .29), (.285, .31), (.285, .57), (.30, .59), (.285, .61), (.285, .87)], 12); k.disc((0, 0, .85), (0, 0, 1), .285, 0, 12); k.pop()
def tyre(k, x, y, z, r=.36, w=.22, seg=14, up=0, a=0, rx=0):
    k.push(x, y, z, a=a, rx=math.pi / 2 if up else rx); k.use('rubber', (.036, .035, .035), .8).lathe([(r * .58, .03), (r * .72, 0), (r * .94, .02), (r, .06), (r, w - .06), (r * .94, w - .02), (r * .72, w), (r * .58, w - .03)], seg); k.lathe([(r * .58, .03), (r * .58, w - .03)], seg, inside=True); k.pop()
def wheel(k, c, r_, t, spokes=6, m='paint', col=RED, axis='x', rim=.05, seg=16, hub=.12):
    k.push(*c, ry=math.pi / 2 if axis == 'x' else 0, rx=math.pi / 2 if axis == 'y' else 0); k.use(m, col, .9); k.lathe([(r_ - rim, -t / 2), (r_, -t / 2), (r_, t / 2), (r_ - rim, t / 2), (r_ - rim, -t / 2)], seg); k.tube((0, 0, -t * .8), (0, 0, t * .8), r_ * hub, 8)
    for i in range(spokes): a = i / spokes * math.tau; k.tube((0, 0, 0), (math.cos(a) * (r_ - rim * .5), math.sin(a) * (r_ - rim * .5), 0), rim * .38, 4, caps=False)
    k.pop()
def tools(k, w, z0, z1, y, n, r):   # hanging on a wall
    lod = k.lod; k.lod = 1
    for i in range(n):
        x = -w / 2 + w * (i + .5) / n + r.normal(0, .03); z = r.uniform(z0 + .3, z1); L = r.uniform(.22, .5); c = [(.40, .40, .40), (.10, .10, .10), (.35, .06, .04)][r.integers(3)]; t = r.integers(4); k.use('bare' if c[0] > .3 and c[1] > .3 else 'paint', c, 1.1); k.box((x, y, z - L / 2), (r.uniform(.025, .05), .025, L), rot=(0, r.normal(0, .06), 0), no='+y')
        if t == 0: k.box((x, y - .01, z), (.16, .04, .06), no='+y')
        if t == 1: k.disc((x, y - .015, z), (0, -1, 0), .06, .03, 8)
        if t == 2: k.use('wood', PINE).box((x, y - .005, z - L), (.045, .035, .16), no='+y')
    k.lod = lod
def drawerfront(k, w, h, nx, nz, y, z0, x0=0, col=OAK, m='oak', knob=1, q=1.0):
    for i in range(nx):
        for j in range(nz): x = x0 - w / 2 + w * (i + .5) / nx; z = z0 + h * (j + .5) / nz; k.use(m, tuple(v * k.rng.uniform(.8, 1.15) for v in col), q).box((x, y - .008, z), (w / nx - .025, .022, h / nz - .025), no='+y'); knob and k.use('brass', (.5, .34, .13), 1).box((x, y - .03, z), (min(.10, w / nx * .4), .025, .025), no='+y')
@thing
def counter(k, w, d, h, r, o='plain'):
    k.use('oak', OAK, 1.0).bx(0, .03, 0, w - .06, d - .14, h - .06); k.use('oak', DOAK, 1.1).box((0, 0, h - .03), (w, d, .06)); k.use('oak', DOAK, .9).bx(0, -.0, 0, w - .02, d - .06, .12); n = max(2, int(w / .85))
    for i in range(n): x = -w / 2 + w * (i + .5) / n; k.use('oak', tuple(v * .8 for v in OAK), 1).box((x, -d / 2 + .085, h * .52), (w / n - .22, .03, h * .56), no='+y')
    for i in range(n + 1): x = -w / 2 + .05 + (w - .1) * i / n; k.use('oak', OAK, 1).box((x, -d / 2 + .08, h * .5), (.10, .05, h - .10), no='+y-z+z')
    k.lod = 1; k.use('oak', DOAK).box((0, .1, h * .5), (w - .2, d - .28, .03)) if False else None
    if o in ('till', 'plain'): x = w * (.34 if o == 'till' else -.30); k.use('brass', (.42, .30, .13), 1.2).bx(x, .02, h, .46, .44, .20).box((x, .10, h + .34), (.42, .26, .30), rot=(.35, 0, 0)); k.use('porc', q=1).box((x, .02, h + .52), (.36, .05, .11)); [k.use('porc').box((x - .14 + i * .07, -.10 - j * .055, h + .22 + (2 - j) * .035), (.045, .04, .03)) for i in range(5) for j in range(3)]; k.use('oak', DOAK, 1).box((x, -.225, h + .09), (.40, .02, .12))
    if o == 'plain': k.use('bare', (.40, .40, .40)).bx(w * .30, 0, h, .34, .30, .08); k.push(w * .30, 0, h + .3); k.lathe([(.20, .0), (.17, -.05), (.02, -.08)], 12); k.pop(); k.use('bare').tube((w * .3, 0, h + .08), (w * .3, 0, h + .24), .03, 6); k.use('wood', PINE).bx(-.05, .06, h, .42, .3, .16, rz=.2)
    for i in range(3): tin(k, r.uniform(-.1, .22) * w, r.uniform(-.12, .2), h, r.uniform(.04, .07), r.uniform(.10, .2), [RED, CREAM, GRN][i])
    k.lod = 0
@thing
def shelf(k, w, d, h, r, o='food'):
    """a shop island, goods on both sides"""
    c = (.40, .36, .28) if o != 'tools' else (.22, .27, .24); k.use('pwoodw', c, .9)
    for s in (-1, 1): k.bx(s * (w / 2 - .03), 0, 0, .06, d, h)
    k.bx(0, 0, .0, w - .12, .05, h - .02); k.bx(0, 0, 0, w - .12, d - .06, .14); k.box((0, 0, h - .03), (w - .1, d * .62, .05)); L = 3; 
    for sd in (-1, 1):
        k.push(0, 0, 0, a=0 if sd < 0 else math.pi)
        for l in range(L): z = .14 + (h - .2) * l / L; dp = d / 2 - .04 - l * .035; l and k.use('pwoodw', c, .9).box((0, -.03 - dp / 2, z - .0125), (w - .12, dp, .03)); k.use('pwoodw', (.5, .44, .32), 1).box((0, -dp - .035, z - .01), (w - .12, .018, .06)) if l else None; (paintrow if o == 'paint' else goodsrow)(k, -w / 2 + .08, w / 2 - .08, -dp - .02, z + .003, (h - .2) / L - .06, dp - .05, r)
        k.pop()
    k.lod = 1; [k.use('pwood', [RED, GRN, CREAM, BLU][r.integers(4)]).bx(r.uniform(-.42, .42) * w, r.uniform(-.05, .05), h - .005, r.uniform(.16, .4), .24, r.uniform(.12, .3), rz=r.normal(0, .15)) for _ in range(4)]; k.lod = 0
def paintrow(k, x0, x1, y, z, hmax, dp, r, **kw):
    x = x0 + .1; C = [(.40, .07, .05), (.07, .17, .11), (.48, .36, .09), (.07, .14, .26), (.52, .49, .42), (.30, .14, .07)]
    while x < x1 - .1:
        if r.random() < .82: k.push(x, y + .11, z); c = C[r.integers(6)]; hh = min(.19, hmax * .8); k.use('pwood', c, .9).lathe([(.082, 0), (.082, hh)], 6); k.use('bare', (.42, .42, .41), .8).disc((0, 0, hh), (0, 0, 1), .08, 0, 6); k.lod = 1; k.lathe([(.085, 0), (.085, .025)], 6); k.lathe([(.085, hh - .03), (.085, hh)], 6); k.pop(); k.__setattr__('lod', 1); r.random() < .45 and hmax > .40 and (k.push(x + .01, y + .11, z + hh), k.use('bare', (.42, .42, .41), .8).lathe([(.08, 0), (.08, hh)], 7), k.disc((0, 0, hh), (0, 0, 1), .08, 0, 7), k.use('pwood', C[r.integers(6)], .9).lathe([(.082, .03), (.082, hh - .04)], 7), k.pop())
        k.lod = 0; x += r.uniform(.17, .24)
@thing
def wallshelf(k, w, d, h, r, o='jars'):
    c = (.36, .30, .21); k.use('pwoodw', c, .8); k.box((0, d / 2 - .015, h / 2 + .1), (w, .03, h - .2), no='+y'); n = max(2, int(w / 2.0))
    for i in range(n + 1): k.use('pwoodw', c, .9).bx(-w / 2 + .03 + (w - .06) * i / n, 0, 0, .05, d, h)
    k.bx(0, 0, 0, w - .1, d, .12); k.box((0, 0, h), (w + .06, d + .06, .06)); L = 5
    for l in range(L):
        z = .12 + (h - .2) * l / L; l and k.use('pwoodw', c, .9).box((0, 0, z - .015), (w - .1, d - .03, .03), no='+y')
        for i in range(n): (paintrow if o == 'paint' and l % 2 else goodsrow)(k, -w / 2 + .06 + (w - .06) * i / n, -w / 2 - .0 + (w - .06) * (i + 1) / n, -d / 2 + .05, z + .003, (h - .2) / L - .07, d - .14, r, full=.72, q=1.1)
@thing
def binwall(k, w, d, h, r):
    k.use('oak', DOAK, .7).bx(0, .03, 0, w, d - .06, h); drawerfront(k, w - .1, 1.5, int(w / .30), 7, -d / 2 + .06, .95, col=(.26, .145, .07), q=1.0, knob=0); k.front_pic('drawers', 0, .95, w - .1, 1.5, y=-d / 2 + .045, q=1.6, m='clean_') if False else None
    n = int(w / 1.7); L = (w - .1) / n
    for i in range(n): k.front_pic('drawers', -w / 2 + .05 + L * (i + .5), .95, L - .02, 1.5, y=-d / 2 + .034, q=1.8, m='clean_')
    for i in range(int(w / .9)): x = -w / 2 + .1 + (w - .2) * (i + .5) / int(w / .9); k.use('oak', OAK, .9).box((x, -d / 2 - .02 + .06, .48), (.84, .1, .78), rot=(-.12, 0, 0), no='+y')
    k.use('oak', OAK).box((0, 0, .92), (w + .04, d + .04, .05)); k.box((0, 0, h + .02), (w + .08, d + .06, .08)); k.lod = 1; [k.use('wood', PINE).bx(r.uniform(-.45, .45) * w, .02, h + .06, r.uniform(.3, .6), .32, r.uniform(.15, .35)) for _ in range(5)]; k.lod = 0
@thing
def ladders(k, w, d, h, r):
    for i in range(3):
        x = -w / 2 + .3 + i * (w - .6) / 2; L = h * r.uniform(.86, 1.04); a = math.asin(min(.9, (d - .12 - i * .1) / L)); k.push(x, -d / 2 + .06, 0, rx=-a, a=r.normal(0, .03)); k.use(['wood', 'pwoodw', 'wood'][i], [PINE, (.40, .30, .10), (.36, .27, .17)][i], .9); [k.bx(s * .21, 0, 0, .035, .07, L) for s in (-1, 1)]; [k.box((0, 0, z), (.40, .03, .045), no='-x+x') for z in np.arange(.3, L, .31)]; k.pop()
@thing
def bins(k, w, d, h, r):
    n = max(2, int(w / .86))
    for i in range(n):
        x = -w / 2 + w * (i + .5) / n; b = w / n - .06; k.use('wood', tuple(v * r.uniform(.8, 1.1) for v in PINE), .9); zt = h * r.uniform(.74, .95); [k.bx(x + s * b / 2, 0, 0, .03, d - .06, zt) for s in (-1, 1)]; k.bx(x, -d / 2 + .05, 0, b, .03, zt * .78); k.bx(x, d / 2 - .05, 0, b, .03, zt); m, c = [('bareR', (.30, .29, .28)), ('bare', (.46, .46, .45)), ('bareR', (.24, .16, .12)), ('brass', (.40, .28, .12)), ('bareR', (.2, .2, .2))][i % 5]
        u = np.linspace(-1, 1, 5); X_, Y_ = np.meshgrid(u, u, indexing='ij'); Z_ = zt * .56 + .15 * (1 - X_ ** 2) * (1 - (Y_ - .2) ** 2 * .5) + r.normal(0, .02, X_.shape) + Y_ * .08; k.use(m, c, .8).patch(np.stack([x + X_ * b / 2, Y_ * (d / 2 - .06), Z_], -1), np.stack([(X_ + 1) * b / 2, (Y_ + 1) * d / 2], -1), n=(0, 0, 1)); k.lod = 1; [k.box((x + r.uniform(-.3, .3) * b, r.uniform(-.25, .25) * d, zt * .56 + .17), (r.uniform(.05, .12), .025, .025), rot=(r.uniform(-.5, .5), r.uniform(-.5, .5), r.uniform(0, 3))) for _ in range(6)]; k.lod = 0
    k.front_pic('nails', 0, h + .25, min(w * .6, 2.2), y=d / 2 - .03, q=2)
@thing
def spools(k, w, d, h, r):
    k.use('paint', (.18, .22, .20), .9)
    for s in (-1, 1): k.bx(s * (w / 2 - .04), 0, 0, .06, .5, h)
    for j in range(2):
        z = h * (.36 + .46 * j); k.use('bare', (.4, .4, .4)).tube((-w / 2 + .05, 0, z), (w / 2 - .05, 0, z), .025, 6); n = 4
        for i in range(n):
            x = -w / 2 + .18 + (w - .36) * (i + .5) / n; R_c = h * .19 * r.uniform(.8, 1); c = [(.36, .24, .13), (.45, .40, .30), (.06, .06, .06), (.30, .08, .05)][(i + j) % 4]; k.push(x, 0, z, ry=math.pi / 2); hw = (w - .4) / n / 2 - .03; k.use('bareR', c, .9).lathe([(R_c, -hw), (R_c * 1.03, 0), (R_c, hw)], 10); k.use('wood', PINE, .8); [k.tube((0, 0, s * hw - .012), (0, 0, s * hw + .012), R_c * 1.25, 12) for s in (-1, 1)]; k.pop()
@thing
def desk(k, w, d, h, r):
    k.use('oak', OAK, 1.0).box((0, 0, h - .025), (w, d, .05)); 
    for s in (-1, 1): k.use('oak', OAK, 1).bx(s * (w / 2 - .24), .02, .05, .42, d - .1, h - .10); drawerfront(k, .40, h - .2, 1, 3, d / 2 - .035 if False else -d / 2 + .07, .10, x0=s * (w / 2 - .24), q=1.1)
    k.box((0, d / 2 - .1, h * .6), (w - .9, .03, h * .55)); k.lod = 1; k.use('clean_').pic('news', [(-.36, -.22, h + .004), (-.05, -.28, h + .004), (.02, .13, h + .004), (-.29, .19, h + .004)], n=(0, 0, 1), q=2.2, m='clean_'); k.use('paint', IRON).bx(w * .28, .1, h, .34, .30, .12).box((w * .28, .18, h + .17), (.36, .10, .12)); [k.use('porc').box((w * .28 - .12 + i * .06, .02 - j * .05, h + .13 - j * .02), (.035, .035, .015)) for i in range(5) for j in range(2)]; k.push(-w * .38, .22, h); k.use('brass', (.45, .32, .13), 1).lathe([(.09, 0), (.08, .03), (.012, .05), (.012, .3)], 8); k.use('paint', GRN).lathe([(.13, .28), (.06, .40)], 8); k.pop()
    k.push(r.uniform(-.1, .2), d / 2 + .32 if d < 0 else -d / 2 - .34 if False else 0, 0); k.pop(); k.lod = 0
@thing
def writestand(k, w, d, h, r): k.use('oak', DOAK, 1).box((0, 0, h - .04), (w, d, .06)); k.bx(0, 0, .1, w * .7, d * .5, h - .16); k.bx(0, 0, 0, w * .82, d * .7, .1); k.use('brass', (.5, .35, .14)).tube((-w / 2 + .1, 0, h + .16), (w / 2 - .1, 0, h + .16), .015, 5); [k.tube((x, 0, h), (x, 0, h + .16), .012, 5) for x in (-w / 2 + .15, 0, w / 2 - .15)]; k.lod = 1; [k.use('porc').box((x, -.18, h - .005), (.22, .3, .008), rot=(0, 0, r.normal(0, .3))) for x in (-.6, .2, .5)]; k.lod = 0
@thing
def bench(k, w, d, h, r):
    k.use('oak', OAK, .95); [k.box((0, -d / 2 + .08 + i * .13, .45), (w, .11, .035)) for i in range(4)]; [k.box((0, d / 2 - .06 + i * .02, .58 + i * .13), (w, .03, .10)) for i in range(3)]
    for s in (-1, 1): k.use('paint', IRON).bx(s * (w / 2 - .12), 0, 0, .06, d - .06, .43).box((s * (w / 2 - .12), d / 2 - .02, .66), (.06, .05, .5)); k.box((s * (w / 2 - .05), -.02, .66), (.07, d - .08, .05))
@thing
def chairs(k, w, d, h, r):
    n = max(2, int(w / .62))
    for i in range(n):
        x = -w / 2 + w * (i + .5) / n; k.push(x, 0, 0, a=r.normal(0, .06)); c = TEAL if i != 1 else (.40, .14, .08); k.use('bare', (.5, .5, .5), .9); [k.tube((sx * .22, -.22, 0), (sx * .22, -.22, .44), .014, 5, caps=False).tube((sx * .22, .22, 0), (sx * .22, .27, .88), .014, 5, caps=False) for sx in (-1, 1)]; k.use('cloth', c, 1).box((0, 0, .45), (.46, .46, .07)); k.box((0, .25, .72), (.44, .05, .30), rot=(-.12, 0, 0)); k.pop()
@thing
def teller(k, w, d, h, r):
    H_ = 1.12; k.use('oak', DOAK, 1).bx(0, .04, 0, w - .04, d - .16, H_ - .06); n = 5; L = w / n
    k.use('conc', (.46, .43, .38), 1).box((0, 0, H_ - .03), (w, d, .06)); k.use('conc', (.20, .19, .18), .8).bx(0, 0, 0, w, d - .06, .16)
    for i in range(n): x = -w / 2 + L * (i + .5); k.use('oak', OAK, 1).box((x, -d / 2 + .10, .60), (L - .34, .035, .62), no='+y'); k.use('oak', DOAK).box((x, -d / 2 + .085, .60), (L - .6, .03, .36), no='+y')
    for i in range(n + 1): x = -w / 2 + .07 + (w - .14) * i / n; k.use('oak', DOAK, 1).box((x, 0, H_ + .60), (.13, .16, 1.2), no='-z'); k.box((x, -d / 2 + .09, .56), (.16, .06, 1.0), no='+y')
    k.use('oak', DOAK, 1).box((0, 0, h - .06), (w, .24, .14)); k.box((0, 0, h + .03), (w + .06, .32, .05))
    for i in range(n):
        x0 = -w / 2 + L * i + .14; x1 = x0 + L - .28; k.use('brass', (.55, .38, .14), 1.0); z0 = H_ + (.30 if i in (1, 3) else .02); [k.box((x, 0, (z0 + h - .13) / 2), (.016, .016, h - .13 - z0), no='-z+z') for x in np.linspace(x0, x1, 12)]; [k.box(((x0 + x1) / 2, 0, z), (x1 - x0, .02, .022), no='-x+x') for z in (z0, H_ + .62, h - .2)]; i in (1, 3) and k.front_pic('tellers', (x0 + x1) / 2, h - .10, .62, y=-.125, q=2.2)
    k.lod = 1; [k.use('porc').box((r.uniform(-.45, .45) * w, r.uniform(-.2, .2), H_ + .012), (.2, .14, r.uniform(.01, .05)), rot=(0, 0, r.uniform(0, 3))) for _ in range(9)]; k.lod = 0
@thing
def vault(k, w, d, h, r):
    """a strong room with its round door swung open"""
    a, b = -.62, .72; t = .4; CW_ = (.36, .33, .28); k.use('conc', CW_, .8); y0, y1 = -d / 2, d / 2; ch = 3.0; dz = 2.25
    o = [(a, b, 0, dz)]; k.push(-w / 2, y0, 0); skin(k, 0, w, 0, h, [(a + w / 2, b + w / 2, 0, dz)], 0, -1, 3); skin(k, t, w - .2, 0, ch, [(a + w / 2, b + w / 2, 0, dz)], t, 1, 4); k.use('bare', (.42, .42, .41), 1); reveals(k, [(a + w / 2, b + w / 2, 0, dz)], 0, t); k.pop()
    k.use('conc', CW_, .7).quad([(-w / 2, y1, 0), (-w / 2, y0, 0), (-w / 2, y0, h), (-w / 2, y1, h)], n=(-1, 0, 0)); k.quad([(-w / 2, y0, h), (w / 2, y0, h), (w / 2, y1, h), (-w / 2, y1, h)], n=(0, 0, 1)); k.use('steel', (.36, .37, .37), .8); X0, X1, Y0, Y1 = -w / 2 + t, w / 2 - .2, y0 + t, y1 - .3
    for p, n in (([(X0, Y0), (X0, Y1)], (1, 0, 0)), ([(X1, Y0), (X1, Y1)], (-1, 0, 0)), ([(X0, Y1), (X1, Y1)], (0, -1, 0))): k.quad([(*p[0], 0), (*p[1], 0), (*p[1], ch), (*p[0], ch)], n=n, loc=[(p[0][0] + p[0][1], 0, 0), (p[1][0] + p[1][1], 0, 0), (p[1][0] + p[1][1], ch, 0), (p[0][0] + p[0][1], ch, 0)])
    k.quad([(X0, Y0, ch), (X1, Y0, ch), (X1, Y1, ch), (X0, Y1, ch)], n=(0, 0, -1), loc=[(X0, Y0, 0), (X1, Y0, 0), (X1, Y1, 0), (X0, Y1, 0)])
    k.use('oak', DOAK, 1); drawerfront(k, X1 - X0 - 1.3, 1.6, 6, 6, Y1 - .02, 1.15, x0=-.55, col=(.40, .29, .13), m='brass', knob=0, q=.9) if False else drawerfront(k, 1.15, 2.2, 4, 9, Y1 - .02, .3, x0=X0 + .62, col=(.42, .31, .15), m='brass', q=1.0)
    k.use('bare', (.46, .46, .45), 1); m_ = (a + b) / 2; [k.box((x, y0 - .03, dz / 2), (.16, .10, dz + .2), no='-z') for x in (a - .08, b + .08)]; k.box((m_, y0 - .03, dz + .1), (b - a, .10, .2)); k.front_pic('vaultn', m_, dz + .26, .9, y=y0 - .012, q=2.2)
    k.push(a - .12, y0 - .06, 0, a=math.radians(-97)); L = b - a + .06; cz = dz / 2 + .02; k.use('bare', (.50, .50, .49), 1.1); k.push(L / 2, 0, cz, rx=math.pi / 2); k.lathe([(.02, -.14), (.52, -.14), (.60, -.10), (.60, .02), (.66, .02), (.66, .12), (.02, .12)], 24); k.pop(); wheel(k, (L / 2, -.26, cz), .27, .035, 5, 'brass', (.55, .38, .14), 'y', .035, 18); k.use('bare', (.42, .42, .42)); [k.box((L / 2, -.17, cz + z), (1.0, .05, .07)) for z in (-.34, .34)]; [k.tube((L / 2 + math.cos(q) * .62, .0, cz + math.sin(q) * .62), (L / 2 + math.cos(q) * .73, .0, cz + math.sin(q) * .73), .035, 6) for q in np.linspace(0, math.tau, 13)[:-1]]; [k.box((-.02, .02, cz + z), (.28, .12, .14)) for z in (-.45, .45)]; k.pop()
@thing
def filing(k, w, d, h, r):
    n = max(1, int(w / .5)); L = w / n
    for i in range(n): x = -w / 2 + L * (i + .5); c = tuple(v * r.uniform(.8, 1.15) for v in (.20, .235, .20)); k.use('clean', c, .8).bx(x, .02, 0, L - .02, d - .05, h); [k.box((x, -d / 2 + .035, h * (j + .5) / 4), (L - .07, .03 + (.30 if (i, j) == (1, 2) else 0), h / 4 - .035), no='+y') for j in range(4)]; k.lod = 1; [k.use('bare', (.5, .5, .5)).box((x, -d / 2 + .01, h * (j + .62) / 4), (.12, .025, .025)) for j in range(4)]; k.lod = 0
    k.lod = 1; [k.use('clean_').front_pic('books', r.uniform(-.3, .3) * w, h, .5, .2, y=-.05 + i * .02, q=1.4, m='clean_') for i in range(1)]; k.use('wood', PINE).bx(w * .2, 0, h, .4, .3, .22, rz=.1); k.lod = 0
@thing
def planter(k, w, d, h, r): k.use('stucco', (.42, .36, .28), .9).lathe([(w * .34, 0), (w * .5, .42), (w * .46, .46), (w * .40, .40)], 12); k.use('dirtf', q=.5).disc((0, 0, .39), (0, 0, 1), w * .42, 0, 10); k.use('wood', (.24, .18, .11)); [k.tubeP(wander((r.normal(0, .06), r.normal(0, .06), .38), (r.normal(0, .3), r.normal(0, .3), 1), h - .45, 4, .16, r)[0], [.018, .014, .010, .007, .003], 4) for _ in range(6)]
@thing
def reception(k, w, d, h, r): counter(k, w, d, h, r, 'none'); k.front_pic('front', 0, h * .36, 1.6, y=-d / 2 + .05, q=2.2); k.lod = 1; k.push(w * .12, -.1, h); k.use('brass', (.6, .42, .15), 1.2).lathe([(.07, 0), (.075, .02), (.05, .05), (.004, .07)], 10); k.pop(); k.use('clean_').pic('news', [(-w * .3, -.2, h + .02), (-w * .3 + .5, -.16, h + .02), (-w * .3 + .47, .2, h + .02), (-w * .3 - .03, .16, h + .02)], n=(0, 0, 1), m='clean_'); k.lod = 0
@thing
def keyrack(k, w, d, h, r): k.use('oak', DOAK, 1).box((0, .06, 1.65), (w, .08, 1.5), no='+y'); k.front_pic('keys', 0, 1.0, w * .62, 1.24, y=.0, q=2.2, m='clean_'); k.use('oak', OAK).box((0, .0, 2.42), (w + .12, .18, .07)); k.front_pic('clock', w * .40, 1.55, .5, .5, y=.0, q=2.4, m='clean_'); k.front_pic('calendar', -w * .40, 1.35, .36, .48, y=.0, q=2.2, m='clean_')
@thing
def stairs(k, w, d, h, r):
    """goes up along the wall to the closed floor above; a rope across the foot"""
    n = 17; run = d / n; k.use('oak', OAK, .9)
    for i in range(n): z = h * (i + 1) / n; y = -d / 2 + run * i; k.box((0, y + run / 2, z - .02), (w, run + .03, .045)); k.box((0, y + .01, z - h / n / 2), (w - .02, .02, h / n), no='+y'); 
    k.use('checkr' if False else 'cloth', (.24, .045, .045), .9); [k.box((.05, -d / 2 + run * i + run / 2 - .01, h * (i + 1) / n + .008), (w * .55, run + .02, .012)) for i in range(n - 1)]
    V = [(-w / 2 + .02, -d / 2, 0), (-w / 2 + .02, d / 2, 0), (-w / 2 + .02, d / 2, h), (-w / 2 + .02, -d / 2, .22)]; k.use('oak', DOAK, .9).quad(V, n=(-1, 0, 0), loc=[(p[1], p[2] * .3, 0) for p in V]); k.use('oak', DOAK, 1); [k.box((-w / 2 + .06, -d / 2 + run * (i + .5), h * (i + 1) / n + .42), (.035, .035, .84), no='-z+z') for i in range(0, n - 3)]; p, q = Vector((-w / 2 + .06, -d / 2 + run * .3, h / n + .88)), Vector((-w / 2 + .06, d / 2 - run * 3, h * (n - 2.6) / n + .88)); k.box((p + q) / 2, (.07, (q - p).length, .06), rot=(math.atan2(q.z - p.z, q.y - p.y), 0, 0)); k.box((-w / 2 + .06, -d / 2 - .02, .62), (.13, .13, 1.24)); k.push(-w / 2 + .06, -d / 2 - .02, 1.30); k.lathe([(.02, .09), (.075, .04), (.075, -.03), (.03, -.06)], 8); k.pop(); k.use('cloth', (.34, .05, .05), 1).tubeP(hang((-w / 2 + .1, -d / 2 - .03, .9), (w / 2 - .05, -d / 2 - .03, .9), .16, 9), .025, 6)
@thing
def sofa(k, w, d, h, r):
    c = (.26, .075, .06) if r.random() < .5 else (.09, .15, .13); k.use('cloth', c, 1).bx(0, .02, .12, w - .1, d - .1, .26); n = 3; [k.box((-w / 2 + .2 + (w - .4) * (i + .5) / n, -.06, .44), ((w - .4) / n - .02, d - .28, .16), rot=(r.normal(0, .02), r.normal(0, .03), 0)) for i in range(n)]; k.box((0, d / 2 - .13, .58), (w - .1, .22, .66), rot=(-.10, 0, 0)); [k.bx(s * (w / 2 - .10), 0, .1, .20, d - .06, .56) for s in (-1, 1)]; [k.push(s * (w / 2 - .10), 0, .66, rx=math.pi / 2) and (k.lathe([(.12, -d / 2 + .04), (.12, d / 2 - .04)], 10), k.pop()) for s in (-1, 1)]; k.use('oak', DOAK); [k.bx(sx * (w / 2 - .12), sy * (d / 2 - .12), 0, .06, .06, .13) for sx in (-1, 1) for sy in (-1, 1)]
@thing
def lowtable(k, w, d, h, r): k.use('oak', DOAK, 1).box((0, 0, h - .02), (w, d, .045)); [k.bx(sx * (w / 2 - .08), sy * (d / 2 - .08), 0, .05, .05, h - .04) for sx in (-1, 1) for sy in (-1, 1)]; k.pic('news', [(-.35, -.2, h + .012), (.02, -.24, h + .012), (.07, .2, h + .012), (-.3, .24, h + .012)], n=(0, 0, 1), m='clean_'); k.push(.36, .05, h); k.use('porc', q=1).lathe([(.10, 0), (.13, .03), (.11, .03), (.08, .008)], 10); k.pop()
@thing
def palm(k, w, d, h, r):   # a dead one
    k.use('brass', (.42, .29, .12), .9).lathe([(w * .30, 0), (w * .44, .40), (w * .47, .42), (w * .40, .36)], 12); k.use('dirtf', q=.5).disc((0, 0, .37), (0, 0, 1), w * .42, 0, 10); P, D = wander((0, 0, .35), (.06, .03, 1), h - 1.0, 5, .05, r); k.use('wood', (.24, .17, .10), .8).tubeP(P, .05 * np.linspace(1.3, .9, 6), 7)
    for i in range(9):
        a = i * 2.4 + r.uniform(-.2, .2); L = r.uniform(.7, 1.05); u = np.linspace(0, 1, 6); el = .9 - 2.6 * u ** .8; x = np.concatenate([[0], np.cumsum(np.cos(el[1:]) * L / 5)]); z = np.concatenate([[0], np.cumsum(np.sin(el[1:]) * L / 5)]); wd = .13 * np.sin(np.clip(u + .12, 0, 1) * math.pi) + .01; ca, sa = math.cos(a), math.sin(a); V = np.stack([np.stack([ca * x - sa * s * wd, sa * x + ca * s * wd, z - np.abs(s) * wd * .8], -1) for s in (-1, 0, 1)], 1) + P[-1]; k.use('cloth', (.36, .27, .12), .9).patch(V, np.stack(np.broadcast_arrays((u * L)[:, None], np.array([0, .13, .26])[None]), -1), n=(0, 0, 1))
@thing
def piano(k, w, d, h, r): k.use('oak', (.13, .062, .032), 1).bx(0, .1, 0, w, d - .22, h); k.box((0, -.1, .66), (w, d - .12, .09)); [k.bx(s * (w / 2 - .05), -d / 2 + .1, 0, .08, .12, .62) for s in (-1, 1)]; k.use('porc', q=1.2).box((0, -.24, .715), (w - .16, .16, .02)); k.use('dark', q=1.2); [k.box((-w / 2 + .12 + i * (w - .24) / 24, -.20, .735), (.022, .09, .022)) for i in range(25) if i % 7 not in (2, 6)]; k.use('oak', (.13, .062, .032)).box((0, -d / 2 + .20, .95), (w - .1, .03, .3), rot=(-.2, 0, 0)); k.lod = 1; k.use('clean_').front_pic('news', .1, .84, .26, .32, y=-d / 2 + .16, m='clean_'); k.use('oak', DOAK).bx(0, 0, h, w + .06, d - .18, .05); k.push(-.4, .1, h + .05); k.use('porc').lathe([(.05, 0), (.08, .1), (.04, .2), (.05, .24)], 8); k.pop(); k.lod = 0
@thing
def bagcart(k, w, d, h, r):
    k.use('cloth', (.20, .05, .045), 1).box((0, 0, .26), (w, d, .05)); k.use('brass', (.55, .38, .14), 1); 
    for sx in (-1, 1):
        for sy in (-1, 1): x, y = sx * (w / 2 - .05), sy * (d / 2 - .05); k.tubeP([(x, y, .28), (x, y, h * .78), (x * .6, y * .6, h * .95), (0, 0, h)], .018, 6); k.push(x, y, .10, rx=math.pi / 2); k.use('rubber', (.04, .04, .04)).lathe([(.02, -.02), (.09, -.02), (.09, .02), (.02, .02)], 10); k.pop(); k.use('brass', (.55, .38, .14))
    for i, (x, y, z, ww, dd, hh, c) in enumerate(((-.2, 0, .29, .8, .42, .26, (.22, .115, .05)), (-.16, .02, .55, .66, .38, .2, (.10, .13, .10)), (.45, 0, .29, .3, .45, .5, (.28, .10, .06)))): suitcase(k, x, y, z, ww, dd, hh, c, r.normal(0, .05))
def suitcase(k, x, y, z, w, d, h, c, a=0): k.push(x, y, z, a=a); k.use('pwood', c, 1).bx(0, 0, 0, w, d, h); k.use('oak', tuple(v * .5 for v in c)); [k.box((s * w * .3, 0, h / 2), (.05, d + .012, h + .012), no='-z') for s in (-1, 1)]; k.lod = 1; k.use('brass', (.55, .38, .14)).box((0, -d / 2 - .01, h * .62), (.14, .025, .05)); k.lod = 0; k.pop()
@thing
def phonebox(k, w, d, h, r):
    k.use('oak', OAK, .9); [k.bx(s * (w / 2 - .03), 0, 0, .05, d, h) for s in (-1, 1)]; k.bx(0, d / 2 - .03, 0, w - .1, .05, h); k.box((0, 0, h - .06), (w, d, .12)); k.front_pic('phone', 0, h - .17, .95, y=-d / 2 - .012, q=2.2); k.use('oak', DOAK); [k.box((s * (w / 2 - .06), -d / 2 + .03, h / 2), (.10, .06, h), no='-z') for s in (-1, 1)]; k.use('paint', IRON, 1.1).box((0, d / 2 - .12, 1.35), (.24, .14, .34)); k.use('brass', (.5, .35, .14)).disc((0, d / 2 - .195, 1.40), (0, -1, 0), .07, .02, 10); k.use('paint', IRON).tubeP(hang((-.12, d / 2 - .14, 1.3), (-.02, d / 2 - .2, .62), .1, 7), .012, 4); k.box((-.02, d / 2 - .2, .55), (.06, .06, .2)); k.use('oak', OAK).box((0, d / 2 - .2, .95), (w - .2, .3, .04))
@thing
def coldcase(k, w, d, h, r):
    k.use('clean', (.56, .56, .52), .9).bx(0, .06, 0, w, d - .12, .55); k.box((0, d / 2 - .06, h / 2), (w, .1, h)); k.box((0, 0, h - .12), (w, d, .24)); [k.box((s * (w / 2 - .03), .04, h / 2), (.06, d - .1, h - .2)) for s in (-1, 1)]; k.front_pic('cold', 0, h - .23, min(w * .6, 2.6), .20, y=-d / 2 - .008, q=2)
    for z in (.62, 1.0, 1.36): k.use('bare', (.5, .5, .5), .8).box((0, .1, z), (w - .14, d - .3, .025)); goodsrow(k, -w / 2 + .1, w / 2 - .1, -.22, z + .015, .30, .3, r, full=.55, q=1.1)
    n = 4; k.use('clean', (.42, .43, .42), 1); [k.box((-w / 2 + .03 + (w - .06) * i / n, -d / 2 + .10, 1.17), (.05, .05, 1.18), no='-z+z') for i in range(n + 1)]; k.box((0, -d / 2 + .10, .58), (w, .06, .05))
@thing
def sacks(k, w, d, h, r): k.use('wood', (.34, .26, .17), .6).box((0, 0, .06), (w, d, .10), no='-z'); k.push(0, 0, .10); sackpile(k, w - .1, d - .1, h - .12, r); k.pop()
@thing
def produce(k, w, d, h, r):
    n = max(2, int(w / .85)); k.use('pwoodw', (.12, .24, .13), .9).bx(0, .08, 0, w, d - .2, .42)
    for i in range(n):
        x = -w / 2 + w * (i + .5) / n; b = w / n - .06; k.push(x, 0, .52, rx=.32); k.use('wood', PINE, .9); [k.box((s * b / 2, 0, .1), (.025, d - .1, .2)) for s in (-1, 1)]; [k.box((0, s * (d / 2 - .06), .1), (b, .025, .2)) for s in (-1, 1)]; k.box((0, 0, 0), (b, d - .1, .025)); c = [(.36, .07, .045), (.42, .30, .07), None, (.16, .22, .06), (.34, .20, .10)][i % 5]; k.lod = 1
        if c: [k.push(r.uniform(-.38, .38) * b, r.uniform(-.38, .38) * d, .06) and (k.use('pwood', tuple(v * r.uniform(.45, .9) for v in c), .8).lathe([(.004, .045), (.04, .03), (.047, 0), (.035, -.035)], 6), k.pop()) for _ in range(12)]
        k.lod = 0; k.pop()
    k.front_pic('fresh', 0, h + .15, 1.8, y=d / 2 - .02, q=2)
@thing
def carlift(k, w, d, h, r):
    for s in (-1, 1): k.use('paint', (.40, .30, .05), .9).bx(s * 1.62, 0, 0, .34, .34, h); k.bx(s * 1.62, 0, 0, .55, .9, .05); k.use('paint', IRON); [k.beam((s * 1.5, .0, 1.86), (s * .55, y, 1.86), .10, .10, .03) for y in (-1.25, 1.2)]; k.use('bare', (.5, .5, .5)).box((s * 1.44, 0, 1.9), (.06, .5, .5))
    k.use('paint', (.40, .30, .05), .8).box((0, 0, h - .06), (3.3, .2, .16)); k.push(0, 0, 1.97); car(k, (.09, .20, .22), r); k.pop()
def car(k, c, r, wheels=1):
    """a round-shouldered old family car, nose to -y, 4.4 m long"""
    ys = np.array([-2.2, -2.12, -1.7, -1.0, -.62, -.2, .5, 1.05, 1.6, 2.05, 2.2]); top = np.array([.62, .78, .86, .92, .98, 1.40, 1.45, 1.36, 1.02, .88, .60]); hw = np.array([.55, .70, .78, .82, .83, .70, .70, .70, .80, .72, .58]); lo = np.array([.36, .28, .24, .22, .22, .22, .22, .22, .24, .28, .36]); bw = np.array([.60, .76, .84, .87, .88, .88, .88, .88, .86, .78, .62]); v = np.array([(-1, 0), (-1, .42), (-.97, .62), (-.80, .97), (-.4, 1.0), (.4, 1.0), (.80, .97), (.97, .62), (1, .42), (1, 0)]); V = np.zeros((11, 10, 3))
    for i in range(11):
        for j, (a, b) in enumerate(v): z = lo[i] + (top[i] - lo[i]) * b; belt = min(top[i], .90); V[i, j] = ((a * bw[i] if z <= belt + .02 else np.sign(a) * (bw[i] + (hw[i] * .92 - bw[i]) * min(1, (z - belt) / .45)) * (abs(a) / .97 if abs(a) > .5 else abs(a) / .8)), ys[i], z)
    L = np.concatenate([[0], np.cumsum(np.abs(np.diff(ys)))]); k.use('paint', c, 1).patch(V, np.stack(np.broadcast_arrays(L[:, None], np.linspace(0, 3.4, 10)[None]), -1), c=(0, 0, .6), smooth=True); k.use('paint', tuple(v_ * .8 for v_ in c)); [k.quad([(-bw[i], ys[i], lo[i]), (bw[i], ys[i], lo[i]), (bw[i] * .8, ys[i] - s * .02, top[i] - .02), (-bw[i] * .8, ys[i] - s * .02, top[i] - .02)], n=(0, s, 0)) for i, s in ((0, -1), (10, 1))]; k.use('dark', q=.5).quad([(-.8, -2.1, .24), (.8, -2.1, .24), (.8, 2.1, .24), (-.8, 2.1, .24)], n=(0, 0, -1)); k.use('bareR', (.2, .2, .2)).box((0, .1, .22), (.3, 3.6, .1)); [k.box((0, y, .26), (1.5, .12, .12)) for y in (-1.35, 1.35)]
    for s in (-1, 1): k.use('glass', q=1); k.quad([(s * .87, -.45, .93), (s * .87, .18, .93), (s * .72, .18, 1.33), (s * .73, -.12, 1.33)], n=(s, 0, .3)); k.quad([(s * .87, .26, .93), (s * .87, .98, .93), (s * .73, .85, 1.31), (s * .72, .26, 1.33)], n=(s, 0, .3)); k.use('bare', (.6, .6, .58)); k.push(s * .62, -2.17, .66, rx=math.pi / 2); k.lathe([(.14, -.03), (.14, .02), (.02, .05)], 10); k.pop(); k.use('paint', c); [k.push(s * .74, y, .40, ry=math.pi / 2) and (k.lathe([(.44, -.10), (.46, .02), (.40, .16), (.36, .17)], 14, a0=math.pi / 2, a1=math.pi * 1.5), k.pop()) for y in (-1.35, 1.35)]
    k.use('glass').quad([(-.70, -.64, .985), (.70, -.64, .985), (.58, -.25, 1.37), (-.58, -.25, 1.37)], n=(0, -1, 1)); k.quad([(-.60, 1.14, 1.32), (.60, 1.14, 1.32), (.68, 1.55, 1.05), (-.68, 1.55, 1.05)], n=(0, 1, 1)); k.use('bare', (.34, .34, .33)); [k.tubeP([(-.86, s * 2.10, .45), (-.70, s * 2.25, .45), (0, s * 2.31, .45), (.70, s * 2.25, .45), (.86, s * 2.10, .45)], .055, 6) for s in (-1, 1)]; [k.box((u, s * 2.29, .50), (.06, .07, .16)) for u in (-.42, .42) for s in (-1, 1)]; [k.box((0, -2.205, .50 + i * .05), (.62, .02, .02)) for i in range(5)]
    if wheels: [tyre(k, s * .74 - (.10 if s > 0 else -.10) - .10, y, .33, .33, .2, 14, 0) if False else (k.push(s * .66, y, .33, ry=math.pi / 2), k.use('rubber', (.036, .035, .035), .8).lathe([(.19, -.10), (.31, -.10), (.33, -.06), (.33, .06), (.31, .10), (.19, .10)], 14), k.use('bareR', (.32, .31, .30)).disc((0, 0, .08), (0, 0, 1), .2, 0, 12), k.disc((0, 0, -.08), (0, 0, -1), .2, 0, 12), k.pop()) for s in (-1, 1) for y in (-1.35, 1.35)]
@thing
def tyrerack(k, w, d, h, r):
    k.use('paint', (.14, .20, .25), .8); [k.bx(x, sy * (d / 2 - .04), 0, .06, .06, h) for x in (-w / 2 + .04, 0, w / 2 - .04) for sy in (-1, 1)]
    for z in (.25, 1.0, 1.75):
        k.use('paint', (.14, .20, .25), .8); [k.box((0, sy * .22, z), (w, .05, .06)) for sy in (-1, 1)]; x = -w / 2 + .22
        while x < w / 2 - .2:
            if r.random() < .85: k.push(x, 0, z + .34, ry=math.pi / 2 + r.normal(0, .05)); k.use('rubber', (.036, .035, .035), .7).lathe([(.20, .02), (.34, 0), (.36, .06), (.36, .16), (.34, .22), (.20, .20)], 12); k.lod = 1; k.lathe([(.20, .02), (.20, .20)], 12, inside=True); k.lod = 0; k.pop()
            x += .27
@thing
def toolbench(k, w, d, h, r):
    k.use('wood', (.36, .26, .16), 1).box((0, 0, h - .04), (w, d, .08)); k.use('paint', (.15, .19, .20), .9); [k.bx(sx * (w / 2 - .08), sy * (d / 2 - .07), 0, .08, .08, h - .08) for sx in (-1, 1) for sy in (-1, 1)]; k.box((0, .05, .25), (w - .1, d - .2, .04)); k.use('clean', RED, 1).bx(-w * .3, -.02, .27, .62, .6, h - .36); drawerfront(k, .58, h - .42, 1, 3, -.33, .30, x0=-w * .3, col=RED, m='clean', q=1); k.use('wood', (.26, .19, .12), .8).box((0, d / 2 - .015, h + .72), (w, .03, 1.15), no='+y'); tools(k, w - .3, h + .25, h + 1.2, d / 2 - .045, int(w * 4), r); k.lod = 1
    for i in range(int(w * 1.6)): c = [IRON, (.42, .30, .05), RED, BLU, (.38, .38, .38)][r.integers(5)]; k.use('clean' if r.random() < .6 else 'bare', c, 1.1).bx(r.uniform(-.20, .46) * w, r.uniform(-.1, .28) * d, h, r.uniform(.08, .32), r.uniform(.06, .2), r.uniform(.04, .16), rz=r.uniform(0, 3))
    k.lod = 0; k.use('paint', BLU, 1.1).bx(w * .38, -d * .22, h, .2, .28, .14).box((w * .38, -d * .42, h + .16), (.16, .06, .10)); k.box((w * .38, -d * .02, h + .16), (.16, .06, .10)); k.use('bare', (.5, .5, .5)).tube((w * .38, -d * .56, h + .1), (w * .38, -d * .2, h + .1), .02, 6)
@thing
def toolchest(k, w, d, h, r): k.use('clean', RED, 1).bx(0, 0, .12, w, d, h - .12); drawerfront(k, w - .06, h - .5, 1, 5, -d / 2, .18, col=RED, m='clean'); k.use('bare', (.5, .5, .5)); [k.box((0, -d / 2 - .03, .28 + i * (h - .5) / 5), (w - .3, .02, .025)) for i in range(5)]; k.use('rubber', (.04, .04, .04)); [k.push(sx * (w / 2 - .1), sy * (d / 2 - .1), .06, rx=math.pi / 2) and (k.lathe([(.01, -.02), (.06, -.02), (.06, .02), (.01, .02)], 8), k.pop()) for sx in (-1, 1) for sy in (-1, 1)]
@thing
def drums(k, w, d, h, r): [drum(k, x, y, c) for (x, y), c in zip(((-w / 2 + .32, d / 2 - .34), (.02, d / 2 - .32), (w / 2 - .32, d / 2 - .36), (w / 2 - .34, -d / 2 + .38), (-.18, -d / 2 + .52)), (BLU, (.22, .10, .05), (.36, .30, .08), BLU, RED))]
@thing
def engine(k, w, d, h, r):
    k.use('paint', (.36, .27, .05), .9); [k.bx(s * .42, 0, 0, .08, d, .08) for s in (-1, 1)]; k.bx(0, .3, 0, .84, .08, .08); k.bx(0, .3, .08, .1, .1, .62); k.use('bareR', (.20, .205, .205), 1).bx(0, -.05, .48, .56, .72, .40); [k.box((s * .2, -.05, .96), (.18, .68, .18), rot=(0, s * .5, 0)) for s in (-1, 1)]; k.use('bare', (.42, .42, .41)); k.bx(0, -.05, .9, .16, .3, .16); [k.tube((s * .3, y, .8), (s * .44, y, .7), .03, 5) for s in (-1, 1) for y in (-.3, -.12, .06, .22)]; k.push(0, -.44, .66, rx=math.pi / 2); k.lathe([(.02, .06), (.14, .06), (.14, 0), (.02, 0)], 12); k.pop(); k.push(.05, -.05, 1.06); k.use('paint', IRON).lathe([(.15, 0), (.17, .03), (.17, .09), (.02, .11)], 12); k.pop()
@thing
def compressor(k, w, d, h, r): k.use('clean', (.32, .07, .045), 1).tube((-w / 2 + .1, 0, .46), (w / 2 - .1, 0, .46), .28, 14); k.use('paint', IRON); [k.bx(sx * .5, 0, 0, .08, .5, .2) for sx in (-1, 1)]; k.bx(.25, 0, .74, .4, .36, .34); k.push(-.32, 0, .98, rx=math.pi / 2); k.lathe([(.02, -.05), (.26, -.05), (.26, .05), (.02, .05)], 14); k.pop(); k.use('bareR', (.3, .3, .3)).bx(.25, 0, 1.08, .22, .26, .22); k.front_pic('dial1', .0, .72, .16, .16, y=-.27, q=2, m='clean_')
@thing
def generator(k, w, d, h, r):
    """a big old steam-age dynamo: ribbed barrel, flywheel, copper bands. axis along x"""
    k.use('conc', (.30, .28, .25), .8).bx(0, 0, 0, w, d, .42); R_c = min(d / 2 - .14, (h - .42) / 2); cz = .42 + R_c + .02; k.push(.5, 0, cz, ry=math.pi / 2); L = w * .27; k.use('clean', (.10, .19, .15), 1).lathe([(R_c * .55, -L - .16), (R_c * .86, -L - .1), (R_c, -L), (R_c, L), (R_c * .86, L + .1), (R_c * .55, L + .16)], 28); [k.lathe([(R_c, z - .04), (R_c + .06, z - .04), (R_c + .06, z + .04), (R_c, z + .04)], 28) for z in np.linspace(-L * .9, L * .9, 6)]; k.use('brass', (.42, .20, .08), 1).lathe([(R_c * .5, -L - .42), (R_c * .5, -L - .16)], 20); k.disc((0, 0, -L - .42), (0, 0, -1), R_c * .5, 0, 20); k.use('bare', (.42, .42, .42)).tube((0, 0, -L - 1.4), (0, 0, L + .7), .13, 10); k.pop()
    wheel(k, (-w / 2 + .62, 0, cz), R_c * 1.02, .26, 6, 'clean', (.33, .06, .04), 'x', .16, 28, .16); k.use('paint', IRON, .9); [k.bx(x, 0, .42, .32, .7, cz - .42 - .08) for x in (-w / 2 + 1.15, w / 2 - .32)]; [k.box((x, 0, cz), (.36, .42, .34)) for x in (-w / 2 + 1.15, w / 2 - .32)]; [k.bx(.5 + sx * L * .8, sy * R_c * .72, .42, .3, .34, R_c * .55) for sx in (-1, 1) for sy in (-1, 1)]; k.use('brass', (.45, .32, .13)); k.front_pic('dial2', .5, cz - .16, .34, .34, y=-R_c - .07, q=2, m='clean_'); k.use('rubber', (.03, .03, .03)).tubeP([(w / 2 - .4, d / 2 - .2, .5), (w / 2 - .2, d / 2 - .1, .46), (w / 2 - .02, d / 2 - .05, .1)], .05, 6)
@thing
def switchboard(k, w, d, h, r):
    n = int(w / 1.4); L = w / n; k.use('paint', IRON, .8).bx(0, .16, 0, w, d - .36, .3)
    for i in range(n):
        x = -w / 2 + L * (i + .5); k.use('conc', (.075, .080, .082), 1).box((x, .06, h * .55 + .1), (L - .05, .08, h * .9 - .2)); [k.front_pic('dial%d' % r.integers(4), x + s * L * .23, h * .74, .36, .36, y=.012, q=2.2, m='clean_') for s in (-1, 1)]; k.use('brass', (.58, .36, .15), 1.1); [k.box((x - L * .3 + j * L * .2, -.02, h * .55), (.05, .05, .32)) for j in range(4)]; [k.box((x - L * .3 + j * L * .2, -.12, h * .55 - .02), (.03, .24, .03), rot=(.6 if r.random() < .6 else -.5, 0, 0)) for j in range(4)]; k.use('clean', RED); [k.tube((x - L * .3 + j * L * .2, -.22, h * .55 + .1), (x - L * .3 + j * L * .2, -.24, h * .55 + .2), .02, 5) for j in range(4)]; wheel(k, (x, -.06, h * .30), .17, .025, 4, 'paint', IRON, 'y', .025, 14); k.lod = 1; [k.use('lamp' if (i + j) % 5 == 2 else 'porc', q=.8).disc((x - .3 + j * .15, .012, h * .92), (0, -1, 0), .03, 0, 8) for j in range(5)]; k.lod = 0
    k.use('paint', IRON); [k.bx(-w / 2 + L * i, .1, 0, .07, .16, h) for i in range(n + 1)]; k.box((0, .1, h), (w + .1, .2, .1)); k.front_pic('danger', 0, h + .14, 1.5, y=.0, q=2); k.use('brass', (.45, .24, .10)); [k.tube((-w / 2, .2 + j * .1, h + .2 + j * .12), (w / 2, .2 + j * .1, h + .2 + j * .12), .025, 5) for j in range(3)]
@thing
def boiler(k, w, d, h, r): k.use('rusty', (.22, .20, .18), .9).lathe([(w / 2 - .02, .15), (w / 2, .3), (w / 2, h * .72), (w * .36, h * .82), (.12, h * .86), (.12, h + 3.0)], 18); k.use('brick', (.33, .15, .10), .8).lathe([(w / 2 + .06, 0), (w / 2 + .06, .2)], 18); k.use('paint', IRON, 1.1).box((0, -w / 2 - .01, .62), (.42, .10, .36)); k.use('bare', (.4, .4, .4)).box((.12, -w / 2 - .08, .62), (.14, .04, .04)); k.front_pic('dial0', 0, 1.4, .3, .3, y=-w / 2 - .02, q=2, m='clean_')
@thing
def stalls(k, w, d, h, r):
    n = 3; s = w / n; k.use('wood', (.33, .24, .15), .85)
    for i in range(n + 1):
        x = -w / 2 + s * i; [k.box((x, 0, .18 + j * .30), (.05, d - .1, .26), no='') for j in range(int(h / .30))]; [k.bx(x, yy, 0, .14, .14, h + .15) for yy in (-d / 2 + .06, d / 2 - .1)]
        if i < n: [k.box((x + .45, -d / 2 + .06, .18 + j * .30), (.80, .05, .25)) for j in range(int(h / .30))]; k.bx(x + .9, -d / 2 + .06, 0, .10, .10, h); k.use('wood', (.29, .21, .13), .8).bx(x + s / 2 + .1, d / 2 - .28, .45, s - .7, .42, .35); k.use('hay', q=.5).box((x + s / 2 + .1, d / 2 - .28, .82), (s - .8, .36, .08)); k.use('wood', (.33, .24, .15), .85)
    k.use('hay', q=.6); [k.box((-w / 2 + s * (i + .5) + r.normal(0, .2), r.uniform(-.2, .7), .035), (s * .6, 1.3, .07), rot=(0, 0, r.normal(0, .3))) for i in range(n)]
@thing
def hay(k, w, d, h, r):
    a, b, c = .95, .48, .40; lv = max(1, int(h / c + .2))
    for l in range(lv):
        nx = max(1, int((w - (l * .45 if lv > 3 else 0)) / a)); ny = max(1, int((d - (l * .30 if lv > 3 else 0)) / b))
        for i in range(nx):
            for j in range(ny):
                edge = i in (0, nx - 1) or j in (0, ny - 1) or l == lv - 1
                if not edge or (l == lv - 1 and r.random() < .3): continue
                x = w / 2 - a * (i + .5) - .02; y = d / 2 - b * (j + .5) - .02; k.use('hay', q=.7).box((x + r.normal(0, .02), y + r.normal(0, .02), c * (l + .5)), (a - .02, b - .02, c - .01), rot=(0, 0, r.normal(0, .025)), no='-z')
@thing
def scale(k, w, d, h, r): k.use('paint', (.30, .30, .28), 1).bx(0, -.05, 0, w * .9, d * .8, .14); k.use('bare', (.42, .42, .41)).box((0, -.05, .16), (w * .8, d * .7, .03)); k.use('paint', (.30, .30, .28)).bx(0, d / 2 - .1, 0, .12, .10, h); k.use('brass', (.5, .35, .14)).box((0, d / 2 - .1, h - .12), (w * .8, .05, .05)); k.front_pic('dial1', 0, h - .1, .3, .3, y=d / 2 - .16, q=2, m='clean_')
@thing
def loftpost(k, w, d, h, r): k.use('wood', (.33, .24, .15), .9).box((0, 0, h / 2), (w, d, h), no='-z'); [k.box((s * .42, 0, h - .42), (.10, .12, 1.15), rot=(0, s * .8, 0)) for s in (-1, 1)]
@thing
def dinercounter(k, w, d, h, r):
    cy = .30; cd = .70; k.use('checkr', q=1.0); k.quad([(-w / 2, cy - cd / 2 + .06, .14), (w / 2, cy - cd / 2 + .06, .14), (w / 2, cy - cd / 2 + .06, h - .08), (-w / 2, cy - cd / 2 + .06, h - .08)], n=(0, -1, 0), loc=[(-w / 2, 0, 0), (w / 2, 0, 0), (w / 2, h - .2, 0), (-w / 2, h - .2, 0)]); k.use('clean', (.40, .41, .40), .8).bx(0, cy + .06, 0, w - .02, cd - .2, h - .08); k.use('bare', (.55, .55, .54), .9).box((0, cy, h - .05), (w + .04, cd + .04, .07)); k.use('clean', (.34, .055, .045), 1).box((0, cy, h - .008), (w, cd, .035)); k.use('bare', (.5, .5, .5)).tube((-w / 2 + .1, cy - cd / 2 - .06, .2), (w / 2 - .1, cy - cd / 2 - .06, .2), .025, 6)
    n = 9
    for i in range(n): x = -w / 2 + .6 + (w - 1.2) * i / (n - 1); k.push(x, -d / 2 + .26, 0); k.use('bare', (.55, .55, .54), .9).lathe([(.17, 0), (.16, .03), (.04, .05), (.035, .62)], 8); k.use('cloth', (.36, .05, .04) if i != 5 else (.20, .16, .12), 1).lathe([(.18, .62), (.19, .68), (.16, .73), (.01, .74)], 10); k.pop()
    k.lod = 1
    for i in range(9): x = r.uniform(-.46, .46) * w; y = cy + r.uniform(-.2, .1); k.push(x, y, h + .01); k.use('porc', q=1.1).lathe([(.035, 0), (.045, .09), (.04, .09), (.032, .02)], 8); k.lathe([(.08, .012), (.03, 0)], 8); k.pop()
    for i in range(4): x = -w / 2 + 1 + i * (w - 2) / 3; k.push(x, cy + .24, h + .01); k.use('clean', RED).lathe([(.03, 0), (.03, .16), (.01, .2)], 7); k.pop(); k.push(x + .09, cy + .24, h + .01); k.use('clean', (.5, .36, .06)).lathe([(.03, 0), (.03, .16), (.01, .2)], 7); k.pop()
    k.use('bare', (.55, .55, .54)).bx(w * .30, cy + .1, h, .5, .36, .4); k.use('glass').box((w * .3, cy - .085, h + .2), (.4, .01, .28)); k.lod = 0
@thing
def kitchenline(k, w, d, h, r):
    k.use('bare', (.50, .50, .49), .9).bx(0, .02, 0, w, d - .06, .90); k.box((0, 0, .92), (w, d, .05)); k.use('paint', IRON, 1).bx(-w * .28, -.02, .1, 2.2, d - .04, .82); k.box((-w * .28, 0, .96), (2.2, d - .1, .05)); [k.push(-w * .28 - .8 + i * .53, -.1, .985) and (k.use('bareR', (.10, .10, .10)).lathe([(.14, 0), (.14, .02), (.02, .02)], 10), k.pop()) for i in range(4)]; k.use('bare', (.52, .52, .51)).box((-w * .28, -d / 2 + .0, .55), (.8, .05, .5)); k.box((-w * .28, .05, h + .35), (2.6, d - .1, .5)); k.quad([(-w * .28 - 1.3, -d / 2, h + .1), (-w * .28 + 1.3, -d / 2, h + .1), (-w * .28 + 1.0, .1, h + .6), (-w * .28 - 1.0, .1, h + .6)], n=(0, -1, .4))
    for z in (1.42, 1.84): k.use('bare', (.46, .46, .45), .9).box((w * .16, d / 2 - .20, z), (w * .62, .34, .035)); k.lod = 1; [k.push(w * .16 + r.uniform(-.29, .29) * w, d / 2 - .2, z + .018) and (k.use(*[('porc', None), ('bare', (.5, .5, .5)), ('clean', RED)][r.integers(3)], .9).lathe([(.07, 0), (.09, r.uniform(.06, .2)), (.01, .2)], 8), k.pop()) for _ in range(9)]; k.lod = 0
    k.front_pic('menu', w * .16, 2.12, 2.1, y=d / 2 - .03, q=1.8, m='clean_'); k.lod = 1; [k.push(-w * .28 + x, -.05, .99) and (k.use('bareR', c, 1).lathe([(.13, 0), (.15, .02), (.15, hh), (.13, hh - .01), (.12, .02)], 10), k.pop()) for x, hh, c in ((-.8, .16, (.20, .2, .2)), (.27, .06, (.08, .08, .08)), (.8, .24, (.4, .4, .4)))]; k.lod = 0; k.use('bare', (.46, .46, .45)).bx(w * .3, -.05, .945, .9, .5, .02); k.tubeP([(w * .3, .25, .95), (w * .3, .25, 1.22), (w * .3, .08, 1.26), (w * .3, .02, 1.16)], .018, 6)
@thing
def booth(k, w, d, h, r):
    k.use('clean', (.56, .53, .46), 1).box((0, 0, .75), (.72, d - .2, .045)); k.use('bare', (.55, .55, .54)).box((0, 0, .75), (.74, d - .18, .03)); k.tube((0, -.2, 0), (0, -.2, .73), .04, 8)
    for s in (-1, 1): k.use('cloth', (.36, .05, .042), 1).bx(s * .72, 0, .12, .50, d - .06, .30); k.box((s * .72, 0, .45), (.48, d - .08, .09)); k.box((s * (w / 2 - .06), 0, .76), (.12, d - .06, .72), rot=(0, s * .05, 0)); k.use('clean', (.50, .47, .40), .9).bx(s * (w / 2 - .02), 0, 0, .04, d, h); n = 4; k.use('cloth', (.30, .04, .036)); k.lod = 1; [k.box((s * (w / 2 - .14), -d / 2 + d * (i + .5) / n, .78), (.05, d / n - .05, .6)) for i in range(n)]; k.lod = 0
    k.lod = 1; k.push(-.12, .1, .775); k.use('porc').lathe([(.12, .012), (.05, 0)], 10); k.pop(); k.push(.15, -.3, .775); k.use('porc').lathe([(.035, 0), (.045, .09), (.04, .09), (.032, .02)], 8); k.pop(); k.push(.1, .6, .775); k.use('clean', RED).lathe([(.03, 0), (.03, .16), (.01, .2)], 7); k.pop(); k.lod = 0
@thing
def jukebox(k, w, d, h, r): k.use('oak', (.22, .10, .045), 1).bx(0, .03, 0, w, d - .06, h * .62); k.push(0, d / 2, h * .62, rx=math.pi / 2); k.lathe([(w / 2, .0), (w / 2, d - .06)], 14, a0=0, a1=math.pi); k.pop(); k.front_pic('juke', 0, .06, w * .94, h + w * .06, y=-d / 2 - .002, q=2.2, m='signg')
@thing
def curtainbed(k, w, d, h, r):
    k.use('clean', (.56, .56, .53), 1); [k.tubeP([(s * (w / 2 - .03), -d / 2 + .05, 0), (s * (w / 2 - .03), -d / 2 + .05, h), (s * (w / 2 - .03), d / 2 - .05, h), (s * (w / 2 - .03), d / 2 - .05, 0)], .02, 6) for s in (-1, 1)]; [k.tube((s * (w / 2 - .03), y, .5), (s * (w / 2 - .03), y, h), .01, 4, caps=False) for s in (-1, 1) for y in (-.25, 0, .25)]; k.box((0, 0, .46), (w - .08, d - .1, .06)); k.use('cloth', (.56, .54, .48), 1).box((0, 0, .57), (w - .12, d - .1, .16)); k.use('cloth', (.60, .59, .55)).box((-w / 2 + .3, 0, .69), (.42, d - .3, .11), rot=(0, .1, 0)); k.use('cloth', (.17, .28, .27)).box((.3, 0, .66), (w * .55, d - .04, .05)); [k.quad([(.3 - w * .27, s * (d / 2 - .02), .68), (.3 + w * .27, s * (d / 2 - .02), .68), (.3 + w * .27, s * (d / 2 + .02), .30), (.3 - w * .27, s * (d / 2 + .02), .36)], n=(0, s, 0)) for s in (-1, 1)]
    R_, z = [(-w / 2 - .1, -d / 2 - .55), (w / 2 + .35, -d / 2 - .55), (w / 2 + .35, d / 2 + .1)], 2.35; k.use('bare', (.5, .5, .5)).tubeP([(*p, z) for p in R_], .014, 5); u = np.linspace(0, 1, 13); x = w / 2 + .35 + .05 * np.sin(u * 30); y = -d / 2 - .5 + u * .62; V = np.stack([np.stack([x + (.05 * np.sin(u * 30) if j else 0), y, u * 0 + zz], -1) for j, zz in enumerate((.35, 1.3, z - .03))], 1); k.use('cloth', (.40, .47, .42), .9).patch(V, np.stack(np.broadcast_arrays((u * 1.4)[:, None], np.array([0, .95, 1.97])[None]), -1), n=(1, 0, 0))
@thing
def cabinets(k, w, d, h, r):
    n = int(w / .78); L = w / n; k.use('clean', (.58, .58, .54), .8).bx(0, .03, 0, w, d - .06, .88); k.use('bare', (.46, .46, .45)).box((0, 0, .90), (w + .02, d, .04)); k.use('clean', (.58, .58, .54), .8).box((0, d / 2 - .02, 1.62), (w, .04, h - 1.0)); [k.box((0, .12, z), (w, .34, .04)) for z in (1.22, h)]
    for i in range(n): x = -w / 2 + L * (i + .5); k.use('clean', (.52, .53, .49), 1).box((x, -d / 2 + .05, .46), (L - .04, .03, .76)); k.use('bare', (.5, .5, .5)).box((x + L * .3, -d / 2 + .02, .52), (.03, .03, .14)); [k.box((x - L / 2, .12, 1.74), (.035, .34, 1.02), no='-z+z')]; k.box((x, .12, 1.74), (L - .04, .3, .02)); [goodsrow(k, x - L / 2 + .03, x + L / 2 - .03, .02, z, .30, .2, r, full=.7, q=1.1) for z in (1.245, 1.755)]
    k.lod = 1; [k.push(r.uniform(-.45, .45) * w, -.05, .92) and (k.use('porc' if i % 2 else 'glO', None, 1).lathe([(.05, 0), (.06, .14), (.02, .18), (.02, .24)], 8), k.pop()) for i in range(8)]; k.lod = 0
@thing
def trolley(k, w, d, h, r): k.use('bare', (.52, .52, .51), 1); [k.box((0, 0, z), (w - .06, d - .06, .03)) for z in (.3, h - .02)]; [k.tube((sx * (w / 2 - .05), sy * (d / 2 - .05), .06), (sx * (w / 2 - .05), sy * (d / 2 - .05), h), .014, 5) for sx in (-1, 1) for sy in (-1, 1)]; k.lod = 1; [k.use('porc').bx(-.3 + i * .3, 0, .315, .22, .3, .1) for i in range(3)]; k.lod = 0
@thing
def lightbox(k, w, d, h, r): k.use('clean', (.50, .50, .47), 1).box((0, 0, 1.75), (w, d, h), no='+y'); k.front_pic('xray', 0, 1.30, w - .14, h - .1, y=-d / 2 - .003, q=2.2, m='signg'); k.front_pic('eyes', w / 2 + .55, 1.2, .62, .9, y=.05, q=2.2, m='clean_')
@thing
def ticketbooth(k, w, d, h, r):
    k.use('oak', DOAK, 1).bx(0, 0, 0, w, d, 1.05); k.box((0, 0, h - .12), (w + .1, d + .1, .26)); [k.bx(sx * (w / 2 - .06), sy * (d / 2 - .06), 1.05, .12, .12, h - 1.2) for sx in (-1, 1) for sy in (-1, 1)]; k.box((0, 0, 1.07), (w + .12, d + .12, .05)); k.front_pic('tickets', 0, h - .23, 1.2, y=-d / 2 - .055, q=2.2); k.use('brass', (.55, .38, .14)); [k.box((0, s * (d / 2 - .04), 1.6), (w - .2, .02, .03)) for s in (-1, 1)]; k.front_pic('seats25', 0, .42, .95, y=-d / 2 - .004, q=2.2); k.use('cloth', (.30, .05, .05), .8); [k.box((s * (w / 2 - .3), d / 2 - .09, 1.6), (.4, .05, 1.0)) for s in (-1, 1)]; k.use('oak', OAK).bx(0, .1, 1.05, .5, .4, .3)
@thing
def candy(k, w, d, h, r): k.use('oak', DOAK, 1).bx(0, .03, 0, w, d - .1, .62); k.box((0, d * .28, h * .5 + .1), (w, .05, h - .2)); [k.box((s * (w / 2 - .03), 0, h / 2), (.05, d - .06, h)) for s in (-1, 1)]; k.use('brass', (.5, .35, .14)).box((0, 0, h - .02), (w, d, .05)); [k.box((-w / 2 + .03 + (w - .06) * i / 3, -d / 2 + .04, .86), (.03, .03, .5)) for i in range(4)]; [goodsrow(k, -w / 2 + .1, w / 2 - .1, -d / 2 + .1, z, .2, .3, r, full=.75, q=1.3) for z in (.63, .88)]; k.front_pic('candy', 0, .18, 1.7, y=-d / 2 + .075, q=2.2); k.use('clean', (.34, .05, .045), 1).bx(-w * .3, .05, h, .56, .5, .75); k.use('glO').box((-w * .3, -.205, h + .42), (.44, .01, .46)); k.use('clean', (.5, .38, .10)).box((-w * .3, .05, h + .8), (.64, .58, .1))
@thing
def lobbywall(k, w, d, h, r):
    g = 2.3; hh = 3.0; H_ = [(w / 2 - g, w / 2 + g, 0, hh)]; k.push(-w / 2, -d / 2, 0); k.use('plas', (.36, .10, .08), .8); skin(k, 0, w, .0, h, H_, 0, -1, 7); k.use('plas', (.20, .085, .075), .7); skin(k, 0, w, .0, h, H_, d, 1, 8); k.use('oak', DOAK, .9); reveals(k, H_, 0, d); k.pop(); [k.box((s * (g + .06), 0, hh / 2), (.16, d + .08, hh), no='-z') for s in (-1, 1)]; k.box((0, 0, hh + .08), (2 * g + .3, d + .10, .18)); k.use('cloth', (.34, .045, .045), .9)
    for s in (-1, 1): u = np.linspace(0, 1, 11); x = s * (g - .02 - u * .75); y = .05 * np.sin(u * 26); V = np.stack([np.stack([x * (1 if j != 1 else 1) + s * (.25 * u if j == 1 else 0), y, u * 0 + zz], -1) for j, zz in enumerate((.05, 1.25, hh - .02))], 1); k.patch(V, np.stack(np.broadcast_arrays((u * 1.1)[:, None], np.array([0, 1.2, 2.95])[None]), -1), n=(0, -1, 0))
    [k.front_pic('poster%d' % i, x, 1.0, 1.15, 1.7, y=-d / 2 - .02, q=1.6, m='clean_') for i, x in ((0, -5.9), (1, -3.6), (2, 3.6), (3, 5.9))]; k.use('brass', (.45, .32, .13), .9); [k.box((x, -d / 2 - .01, z), (1.27, .03, .05), no='+y') for x in (-5.9, -3.6, 3.6, 5.9) for z in (.97, 2.73)]; [k.box((x + sx * .61, -d / 2 - .01, 1.85), (.05, .03, 1.75), no='+y') for x in (-5.9, -3.6, 3.6, 5.9) for sx in (-1, 1)]
@thing
def seats(k, w, d, h, r):
    n = int(w / .58); L = w / n
    for i in range(n):
        x = -w / 2 + L * (i + .5); up = r.random() < .6; k.use('cloth', (.33, .045, .045), .9); r.random() < .94 and k.box((x, .14, .70), (L - .09, .08, .54), rot=(-.16, 0, 0)); k.box((x, -.02 if up else -.14, .56 if up else .44), (L - .1, .08 if up else .44, .40 if up else .09), rot=(-.1 if up else 0, 0, 0))
    k.use('paint', IRON, .8); [k.box((-w / 2 + L * i, 0, .33), (.04, .42, .60), no='-z') for i in range(n + 1)]; k.use('oak', OAK, .8); [k.box((-w / 2 + L * i, -.04, .65), (.07, .40, .035)) for i in range(n + 1)]
@thing
def stage(k, w, d, h, r):
    k.use('oak', DOAK, .8).box((0, -d / 2 + .02, h / 2), (w, .04, h), no='-z+y'); k.use('floorb', (.30, .19, .11), .8).quad([(-w / 2, -d / 2 - .04, h), (w / 2, -d / 2 - .04, h), (w / 2, d / 2, h), (-w / 2, d / 2, h)], n=(0, 0, 1), loc=[(-d / 2, -w / 2, 0), (-d / 2, w / 2, 0), (d / 2, w / 2, 0), (d / 2, -w / 2, 0)]); k.use('oak', DOAK).box((0, -d / 2 - .02, h - .03), (w, .06, .07)); [k.use('oak', DOAK).quad([(s * w / 2, -d / 2, 0), (s * w / 2, d / 2, 0), (s * w / 2, d / 2, h), (s * w / 2, -d / 2, h)], n=(s, 0, 0)) for s in (-1, 1)]
    a, b, z0, z1, y = -4.4, 4.4, 1.25, 5.6, d / 2 - .25; r_ = r; xs = np.linspace(a, b, 9); zs = np.linspace(z0, z1, 6); V = np.array([[(x, y, z) for z in zs] for x in xs]); k.use('plas', (.62, .60, .54), .8)
    for i in range(8):
        for j in range(5):
            if (i, j) in ((5, 2), (5, 3), (6, 2), (6, 1), (1, 4)): continue
            P = [V[i, j].copy(), V[i + 1, j].copy(), V[i + 1, j + 1].copy(), V[i, j + 1].copy()]
            if (i, j) in ((5, 1), (4, 3), (7, 2)): P[3 if i == 5 else 1 if i == 4 else 0] += (0, 0, -.3)
            k.quad(P, n=(0, -1, 0))
    k.use('clean', (.05, .05, .055), .9); [k.box((0, y + .03, z), (b - a + .5, .08, .22)) for z in (z0 - .1, z1 + .1)]; [k.box((s * (b + .12), y + .03, (z0 + z1) / 2), (.22, .08, z1 - z0), no='-z+z') for s in (-1, 1)]; k.use('cloth', (.017, .015, .015), .4).quad([(a, y + .2, z0), (b, y + .2, z0), (b, y + .2, z1), (a, y + .2, z1)], n=(0, -1, 0))
    for s in (-1, 1): u = np.linspace(0, 1, 13); x = s * (b + .15 + u * 1.3); yy = y - .12 + .07 * np.sin(u * 34); k.use('cloth', (.33, .045, .045), .8).patch(np.stack([np.stack([x, yy, u * 0 + zz], -1) for zz in (h + .03, 3.2, 6.1)], 1), np.stack(np.broadcast_arrays((u * 1.9)[:, None], np.array([0, 2.3, 5.2])[None]), -1), n=(0, -1, 0))
    k.use('cloth', (.33, .045, .045), .8).box((0, y - .1, 6.15), (w - .3, .16, .55)); k.push(-4.0, -.3, h + .012, a=.5, rx=0); k.use('plas', (.55, .53, .47), .8).quad([(0, 0, 0), (1.1, .1, .02), (1.3, .9, .10), (.2, .8, .03)], n=(0, 0, 1)); k.pop()
@thing
def printpress(k, w, d, h, r):
    """a flatbed press: frames, big rollers, a flywheel, sheets still in it"""
    k.use('clean', (.075, .085, .085), 1); [k.box((0, s * (d / 2 - .28), .72), (w - .5, .13, 1.30), no='-z') for s in (-1, 1)]; [k.box((x, s * (d / 2 - .28), h * .66), (.3, .14, h * .62)) for x in (-w * .12, w * .22) for s in (-1, 1)]; k.box((w * .05, 0, h - .08), (w * .5, d - .3, .16)); D_ = d - .7
    for x, z, R_c, c, m in ((-w * .12, 1.42, .40, (.40, .40, .39), 'bare'), (w * .22, 1.55, .32, (.05, .05, .055), 'rubber'), (w * .05, 2.02, .16, (.40, .40, .39), 'bare'), (-w * .32, 1.20, .15, (.05, .05, .055), 'rubber'), (w * .38, 1.15, .13, (.40, .40, .39), 'bare')): k.push(x, 0, z, rx=math.pi / 2); k.use(m, c, 1).tube((0, 0, -D_ / 2), (0, 0, D_ / 2), R_c, 18); k.pop()
    k.use('bareR', (.30, .30, .29), .9).box((0, 0, .88), (w - .2, D_, .12)); k.use('wood', PINE, .9).box((-w / 2 + .35, 0, 1.12), (.9, D_ + .1, .05), rot=(0, -.28, 0)); k.box((w / 2 - .3, 0, .96), (.7, D_ + .1, .05)); k.pic('news', [(w / 2 - .62, -.36, 1.02), (w / 2 - .62, .36, 1.02), (w / 2 - .06, .36, 1.02), (w / 2 - .06, -.36, 1.02)][::1], n=(0, 0, 1), m='clean_', q=2); k.use('porc').box((w / 2 - .34, 0, .995), (.56, .72, .04)); wheel(k, (-w * .02, -d / 2 + .10, 1.0), .72, .10, 6, 'clean', (.33, .06, .04), 'y', .09, 24, .14); [gear_(k, (x, d / 2 - .14, z), q, .07) for x, z, q in ((-w * .12, 1.42, .40), (w * .22, 1.55, .32), (w * .03, 1.0, .36))]; k.use('brass', (.5, .35, .14)); [k.push(x, -d / 2 + .2, h * .97) and (k.lathe([(.05, 0), (.06, .06), (.01, .1)], 7), k.pop()) for x in (-.4, 0, .5)]
def gear_(k, c, r_, t, teeth=18, axis='y', m='bareR', col=(.30, .29, .28)):
    k.push(*c, rx=math.pi / 2 if axis == 'y' else 0, ry=math.pi / 2 if axis == 'x' else 0); k.use(m, col, .9); a = np.linspace(0, math.tau, teeth * 4 + 1); rr = np.where((np.arange(len(a)) % 4) < 2, r_, r_ * .88); O_ = np.stack([np.cos(a) * rr, np.sin(a) * rr], 1); I_ = O_ / rr[:, None] * r_ * .2; Z = lambda P, z: np.concatenate([P, np.full((len(P), 1), z)], 1); l = np.linspace(0, math.tau * r_, len(a)); k.patch(np.stack([Z(O_, -t / 2), Z(O_, t / 2)], 1), np.stack(np.broadcast_arrays(l[:, None], np.array([0, t])[None]), -1), c=(0, 0, 0)); [k.patch(np.stack([Z(I_, s * t / 2), Z(O_, s * t / 2)], 1), np.stack([I_, O_], 1), n=(0, 0, s)) for s in (-1, 1)]; k.tube((0, 0, -t), (0, 0, t), r_ * .22, 8); k.pop()
@thing
def typecases(k, w, d, h, r):
    n = int(w / 1.3); L = w / n
    for i in range(n): x = -w / 2 + L * (i + .5); k.use('oak', DOAK, 1).bx(x, .05, 0, L - .04, d - .14, h - .55); drawerfront(k, L - .1, h - .72, 1, 8, -d / 2 + .12, .08, x0=x, q=1); p = [(x - L / 2 + .04, -d / 2 + .04, h - .52), (x + L / 2 - .04, -d / 2 + .04, h - .52), (x + L / 2 - .04, d / 2 - .06, h - .05), (x - L / 2 + .04, d / 2 - .06, h - .05)]; k.pic('drawers', p, n=(0, -1, 1), q=2, m='clean_'); k.use('oak', OAK); k.box((x, 0, h - .30), (L - .02, d - .04, .05), rot=(.70, 0, 0)) if False else [k.box((x + s * (L / 2 - .025), 0, h - .28), (.04, d - .0, .10), rot=(math.atan2(.47, d - .1), 0, 0)) for s in (-1, 1)]
    k.lod = 1; [k.use('clean_').front_pic(nn, xx, h + .25, ww, hh, y=d / 2 - .02, q=1.8, m='clean_') for nn, xx, ww, hh in (('news', -w * .33, .62, .84), ('news', -w * .16, .62, .84), ('calendar', w * .1, .4, .54), ('news', w * .32, .62, .84))]; k.lod = 0
@thing
def rolls(k, w, d, h, r):
    n = 3; q = .52
    for l, (m, o) in enumerate(((n, 0), (n - 1, .5))):
        for i in range(m): x = (o + i - (n - 1) / 2) * 1.07; z = q + l * .90; k.push(x, 0, z, rx=math.pi / 2); k.use('plas', (.56, .52, .43), .8).lathe([(q, -d / 2 + .04), (q, d / 2 - .04)], 18); [k.disc((0, 0, s * (d / 2 - .04)), (0, 0, s), q, .08, 18) for s in (-1, 1)]; k.pop()
@thing
def bigtable(k, w, d, h, r): k.use('conc', (.30, .29, .27), 1).box((0, 0, h - .03), (w, d, .06)); k.use('oak', DOAK, .9).bx(0, 0, 0, w - .2, d - .2, h - .06); drawerfront(k, w - .3, h - .3, 4, 4, -d / 2 + .1, .12); k.lod = 1; [k.pic('news', [(x, -.42, h + .006 + i * .004), (x + .42, -.40, h + .006 + i * .004), (x + .40, .16, h + .006 + i * .004), (x - .02, .14, h + .006 + i * .004)], n=(0, 0, 1), m='clean_', q=2) for i, x in enumerate((-1.15, -.55, .72))]; k.lod = 0
@thing
def lathe(k, w, d, h, r):
    g = (.13, .20, .17); k.use('clean', g, 1); [k.bx(s * (w / 2 - .42), 0, 0, .7, d - .4, .62) for s in (-1, 1)]; k.use('bareR', (.38, .38, .37), 1).box((.2, 0, .82), (w - .5, .42, .16)); [k.box((.2, s * .15, .93), (w - .5, .07, .06)) for s in (-1, 1)]; k.use('clean', g).box((0, 0, .68), (w - .1, d - .5, .14)); k.bx(-w / 2 + .44, 0, .74, .78, d - .5, .62); k.push(-w / 2 + .86, 0, 1.12, ry=math.pi / 2); k.use('bare', (.46, .46, .45)).lathe([(.02, .16), (.19, .16), (.20, 0), (.10, 0)], 14); k.pop(); k.tube((-w / 2 + 1.0, 0, 1.12), (w / 2 - .7, 0, 1.12), .06, 9); k.use('clean', g).bx(w / 2 - .5, 0, .92, .4, .3, .3); k.use('bare', (.46, .46, .45)).tube((w / 2 - .8, 0, 1.12), (w / 2 - .1, 0, 1.12), .045, 8); k.use('clean', g).bx(.1, -.08, .96, .42, .66, .12); wheel(k, (.1, -d / 2 + .22, .84), .13, .03, 3, 'bare', (.5, .5, .5), 'y', .025, 12); wheel(k, (w / 2 - .06, 0, 1.12), .13, .03, 3, 'bare', (.5, .5, .5), 'x', .025, 12); k.use('bare', (.42, .42, .41)).box((.1, 0, .30), (w - 1.6, d - .4, .04)); k.lod = 1; k.use('brass', (.48, .36, .16)); [k.box((r.uniform(-.8, .8), r.uniform(-.3, .3), .33), (.1, .02, .02), rot=(r.uniform(-1, 1), 0, r.uniform(0, 3))) for _ in range(14)]; k.lod = 0; k.front_pic('dial2', -w / 2 + .44, 1.08, .2, .2, y=-d / 2 + .245, q=2, m='clean_')
@thing
def millingm(k, w, d, h, r): g = (.17, .22, .24); k.use('clean', g, 1).bx(0, .1, 0, w * .62, d - .3, .28); k.bx(0, d * .24, .28, .56, .52, h - .3); k.box((0, -.10, h - .24), (.46, 1.05, .42)); k.use('bareR', (.4, .4, .39)).box((0, -.22, .98), (w - .06, .38, .12)); k.use('clean', g).bx(0, -.2, .28, .38, .44, .64); k.use('bare', (.48, .48, .47)).tube((0, -.36, h - .45), (0, -.36, 1.22), .07, 9, .03); [wheel(k, c, .13, .03, 3, 'bare', (.5, .5, .5), a, .025, 12) for c, a in (((w / 2 - .05, -.22, .98), 'x'), ((0, -d / 2 + .12, .72), 'y'))]
@thing
def drillpress(k, w, d, h, r): g = (.33, .07, .045); k.use('bareR', (.30, .30, .29), 1).bx(0, 0, 0, w - .2, d - .1, .12); k.use('bare', (.44, .44, .43)).tube((0, .22, .12), (0, .22, h - .1), .09, 10); k.use('clean', g).box((0, 0, h - .35), (.36, .85, .42)); k.push(0, .28, h - .1); k.lathe([(.02, .10), (.20, .10), (.20, 0), (.02, 0)], 12); k.pop(); k.use('bareR', (.4, .4, .39)).box((0, -.1, 1.05), (.5, .5, .06)); k.use('bare', (.5, .5, .5)).tube((0, -.24, h - .55), (0, -.24, 1.25), .05, 8, .012); [k.tube((.18, -.12, h - .4), (.18 + .05, -.12 + math.cos(a) * .3, h - .4 + math.sin(a) * .3), .012, 5) for a in (.3, 2.4, 4.5)]
@thing
def steelrack(k, w, d, h, r):
    k.use('paint', BLU, .8); [k.bx(x, sy * (d / 2 - .05), 0, .08, .08, h) for x in (-w / 2 + .05, 0, w / 2 - .05) for sy in (-1, 1)]
    for z in (.3, .95, 1.6, 2.2):
        k.use('paint', BLU, .8); [k.box((x, 0, z), (.08, d, .07)) for x in (-w / 2 + .05, 0, w / 2 - .05)]
        for i in range(7):
            y = -d / 2 + .12 + (d - .24) * i / 6; t = r.integers(3); L = w * r.uniform(.75, 1.02); x = r.normal(0, .08); k.use('bareR' if r.random() < .6 else 'bare', (.33, .31, .29), .7)
            if t == 0: k.tube((x - L / 2, y, z + .09), (x + L / 2, y, z + .09), .05, 6)
            elif t == 1: k.box((x, y, z + .085), (L, .09, .09))
            else: k.box((x, y, z + .05), (L, .11, .02)).box((x, y + .05, z + .1), (L, .02, .10))
@thing
def gearpallet(k, w, d, h, r): k.use('wood', PINE, .8); [k.box((0, y, .12), (w, .13, .03)) for y in np.linspace(-d / 2 + .08, d / 2 - .08, 8)]; [k.bx(x, 0, 0, .1, d, .1) for x in (-.7, 0, .7)]; k.push(0, 0, .28, rx=.05); gear_(k, (0, 0, 0), .85, .22, 26, 'z'); k.pop(); k.push(.12, .05, .52, rx=-.03, ry=.05); gear_(k, (0, 0, 0), .5, .18, 18, 'z', 'bare', (.40, .39, .38)); k.pop()
@thing
def hopper(k, w, d, h, r):
    k.use('paint', (.36, .36, .33), .9); [k.beam((sx * (w / 2 - .15), sy * (d / 2 - .15), 0), (sx * (w / 2 - .15), sy * (d / 2 - .15), h), .18, .14, .03, up=(1, 0, 0)) for sx in (-1, 1) for sy in (-1, 1)]; [k.box((0, s * (d / 2 - .15), h - .1), (w, .12, .2)) for s in (-1, 1)]; [k.box((s * (w / 2 - .15), 0, h - .1), (.12, d, .2)) for s in (-1, 1)]; k.use('tinI', (.42, .42, .38), .8); a, b, z0, z1 = w / 2 - .2, .32, 1.35, h - .1; sq = lambda q: [(-q, -q), (q, -q), (q, q), (-q, q)]; A, B_ = sq(b), sq(a)
    for i in range(4): j = (i + 1) % 4; m_ = (np.array(B_[i]) + B_[j]) / 2; p = [(*A[i], z0), (*A[j], z0), (*B_[j], z1), (*B_[i], z1)]; k.quad(p, n=(*m_, -.4), loc=[(0, 0, 0), (2 * b, 0, 0), (a + b, 2.6, 0), (b - a, 2.6, 0)]); k.quad([(*B_[i], z1), (*B_[j], z1), (*B_[j], z1 + 1.8), (*B_[i], z1 + 1.8)], n=(*m_, 0), loc=[(0, 0, 0), (2 * a, 0, 0), (2 * a, 1.8, 0), (0, 1.8, 0)])
    k.use('rusty', (.25, .24, .22)).bx(0, 0, 1.0, .5, .5, .4); wheel(k, (0, -.42, 1.18), .24, .03, 5, 'paint', RED, 'y', .03, 14); k.use('wood', PINE, .8).bx(0, 0, 0, 1.5, 1.5, .32); k.use('hay', q=.6).push(0, 0, .3); k.lathe([(.66, 0), (.4, .28), (.12, .52), (.01, .56)], 10); k.pop()
@thing
def beltlift(k, w, d, h, r):
    k.use('wood', (.34, .25, .16), .8); [k.box((s * (w / 2 - .22), 0, h / 2), (.42, d - .16, h), no='-z') for s in (-1, 1)]; k.use('pwoodw', (.30, .07, .045), .9).bx(0, 0, 0, w, d, 1.1); k.use('rubber', (.10, .085, .065), .8).box((0, -.02, h / 2 + .4), (.2, .05, h - 1.0), no='-z+z'); k.use('bare', (.42, .42, .4)); [k.box((0, -.10, z), (.22, .14, .10), rot=(.4, 0, 0)) for z in np.arange(1.35, h - .1, .42)]; wheel(k, (w / 2 + .06, 0, .62), .34, .08, 5, 'paint', IRON, 'x', .06, 16); k.use('wood', (.34, .25, .16)); [k.box((0, 0, z), (w + .06, d - .06, .10)) for z in (2.4, 4.4)]
@thing
def gearbox(k, w, d, h, r): k.use('paint', (.13, .20, .17), 1).bx(-.2, 0, 0, w * .6, d - .2, .8); k.use('bareR', (.3, .3, .3)).tube((-w / 2, 0, 1.05), (w / 2 - .1, 0, 1.05), .06, 8); gear_(k, (-.25, 0, 1.05), .42, .12, 20, 'x'); wheel(k, (w / 2 - .2, 0, 1.05), .44, .14, 5, 'paint', RED, 'x', .07, 18); [k.use('paint', IRON).bx(x, 0, .8, .14, .3, .3) for x in (-.6, .15)]
@thing
def pew(k, w, d, h, r):
    k.use('oak', OAK, 1); k.box((0, 0, h * .64), (w, .05, h * .72)); k.box((0, 0, h), (w, .14, .05)); [k.box((0, s * (d / 4 + .02), .45), (w, d / 2 - .08, .05)) for s in (-1, 1)]; [k.bx(x, 0, 0, .07, d - .04, .45) for x in (-w / 2 + .05, 0, w / 2 - .05)]; [k.box((x, s * d * .27, .68), (.06, d * .42, .05)) for x in (-w / 2 + .05, 0, w / 2 - .05) for s in (-1, 1)]; [k.box((x, s * (d / 2 - .06), .57), (.05, .05, .22)) for x in (-w / 2 + .05, 0, w / 2 - .05) for s in (-1, 1)]; k.lod = 1; suitcase(k, w * .3, -d * .27, .475, .6, .36, .22, (.20, .10, .045), .15); k.lod = 0
@thing
def ticketwall(k, w, d, h, r):
    """a wooden partition with a ticket window"""
    a, b, z0, z1 = w / 2 - 1.55, w / 2 - .05, 1.08, 2.15; H_ = [(a, b, z0, z1)]; k.push(-w / 2, -d / 2, 0); k.use('barnI' if False else 'pwoodw', (.30, .36, .28), .8)
    for y, s in ((0, -1), (d, 1)): skin(k, 0, w, 0, h, H_, y, s, 5 + s); k.use('pwoodw', (.46, .43, .33), .8)
    k.use('oak', DOAK, 1); reveals(k, H_, 0, d, True); k.pop(); k.use('oak', DOAK, 1).box((a + b, 0, z0) if False else ((a + b) / 2 - w / 2, 0, z0 - .02), (1.8, .55, .05)); k.use('brass', (.55, .38, .14)); [k.box((x - w / 2, 0, 1.75), (.016, .016, .8), no='-z+z') for x in np.linspace(a + .05, b - .05, 12)]; k.box(((a + b) / 2 - w / 2, 0, 1.36), (b - a, .02, .025)); k.front_pic('tickets', (a + b) / 2 - w / 2, 2.3, 1.5, y=-d / 2 - .03, q=2.2); k.front_pic('trains', w / 2 - 3.2, 1.35, 2.1, y=-d / 2 - .02, q=1.7, m='clean_') if w > 6 else None; k.front_pic('map', -w / 2 + 1.1, 1.4, 1.3, y=-d / 2 - .02, q=1.8, m='clean_'); k.front_pic('clock', w / 2 - 2.0, 2.62, .5, .5, y=-d / 2 - .03, q=2.2, m='clean_'); k.use('oak', DOAK).box((0, 0, .06), (w, d + .05, .14), no='-z'); k.box((0, 0, 1.0), (w, d + .04, .06)); k.bx(-w / 2 + .05, 0, 0, .12, d + .06, h)
@thing
def stove(k, w, d, h, r): k.use('bareR', (.075, .073, .072), 1).lathe([(.30, .14), (.36, .2), (.40, .5), (.33, .82), (.26, .95), (.30, 1.0), (.27, 1.06), (.02, 1.10)], 14); [k.tube((math.cos(a) * .27, math.sin(a) * .27, 0), (math.cos(a) * .3, math.sin(a) * .3, .2), .03, 5) for a in (.8, 2.4, 3.9, 5.5)]; k.box((0, -.38, .52), (.24, .06, .22)); k.use('bareR', (.14, .13, .125)).tube((0, .05, 1.08), (0, .05, 4.3), .075, 9)
@thing
def bagtrolley(k, w, d, h, r):
    k.use('wood', (.36, .27, .17), .9); [k.box((0, -d / 2 + .1 + i * (d - .2) / 6, .52), (w, .15, .04)) for i in range(7)]; k.use('paint', (.12, .22, .16), .9); [k.box((0, s * (d / 2 - .12), .45), (w, .07, .10)) for s in (-1, 1)]; [k.box((-w / 2 + .05, s * (d / 2 - .1), .85), (.06, .06, .65)) for s in (-1, 1)]; [k.box((-w / 2 + .05, 0, z), (.05, d - .1, .08)) for z in (.8, 1.1)]; [wheel(k, (sx * w * .32, sy * (d / 2 - .02), .24 if sx > 0 else .3), .24 if sx > 0 else .30, .05, 8, 'bareR', (.22, .13, .09), 'y', .035, 16) for sx in (-1, 1) for sy in (-1, 1)]
    suitcase(k, -.55, 0, .54, 1.0, .62, .5, (.10, .13, .10), .05); suitcase(k, .5, .1, .54, .8, .5, .28, (.24, .12, .05), -.12); suitcase(k, .48, .08, .82, .62, .42, .22, (.30, .07, .05), .1); k.use('paint', IRON).tubeP([(w / 2, 0, .42), (w / 2 + .3, 0, .5), (w / 2 + .55, 0, 1.0)], .02, 5)
@thing
def trunks(k, w, d, h, r):
    x = -w / 2; C = [(.13, .15, .12), (.24, .12, .055), (.09, .10, .15), (.30, .08, .05), (.30, .22, .12)]; i = 0
    while x < w / 2 - .45:
        L = min(r.uniform(.8, 1.1), w / 2 - x); z = 0
        while z < h - .35: hh = r.uniform(.36, .56); suitcase(k, x + L / 2, r.normal(0, .04), z, L - .06, d * r.uniform(.6, .9), hh, C[i % 5], r.normal(0, .04)); z += hh + .012; i += 1
        x += L
@thing
def sawbench(k, w, d, h, r):
    k.use('paint', (.20, .24, .22), .9); [k.box((0, s * .42, .52), (w, .10, .14)) for s in (-1, 1)]; [k.bx(x, s * .42, 0, .12, .10, .5) for x in np.linspace(-w / 2 + .2, w / 2 - .2, 6) for s in (-1, 1)]; k.use('bareR', (.36, .36, .35)); [k.box((0, s * .42, .615), (w, .05, .05)) for s in (-1, 1)]; [k.tube((x, -.42, .60), (x, .42, .60), .055, 7) for x in np.linspace(-w / 2 + .5, w / 2 - .5, 9)]; n = 36; a = np.linspace(0, math.tau, n * 2 + 1); rr = np.where(np.arange(n * 2 + 1) % 2, .74, .82); O_ = np.stack([np.cos(a) * rr, a * 0, np.sin(a) * rr + .72], 1); I_ = np.stack([np.cos(a) * .1, a * 0, np.sin(a) * .1 + .72], 1); x0 = .5; k.use('bare', (.55, .55, .54), 1); [k.patch(np.stack([I_, O_], 1) + (x0, -.02 + s * .006, 0), np.stack([np.stack([np.cos(a) * .1, np.sin(a) * .1], 1), np.stack([np.cos(a) * .8, np.sin(a) * .8], 1)], 1), n=(0, s, 0)) for s in (-1, 1)]; k.use('paint', RED).push(x0, -.02, .72, rx=math.pi / 2); k.tube((0, 0, -.12), (0, 0, .12), .12, 10); k.pop(); k.use('wood', (.24, .165, .10), 1).push(-1.9, .28, .88, ry=math.pi / 2); k.lathe([(.27, -1.7), (.28, 0), (.255, 1.7)], 12); k.use('wood', (.55, .40, .24)); [k.disc((0, 0, s * 1.7), (0, 0, s), .265, 0, 12) for s in (-1, 1)]; k.pop(); k.use('wood', (.50, .37, .22), .9); k.box((2.4, .2, .68), (2.9, .24, .06)); k.box((2.3, -.14, .68), (2.7, .2, .06)); k.use('paint', (.20, .24, .22)).box((-3.4, -.62, .8), (.7, .3, 1.0)); [k.use('bare', (.4, .4, .4)).tube((-3.55 + i * .16, -.7, 1.3), (-3.55 + i * .16, -.86, 1.62), .015, 5) for i in range(3)]
    k.use('sack', q=.6).push(x0 + .4, -.35, 0); k.lathe([(.8, .0), (.5, .16), (.2, .3), (.01, .34)], 10); k.pop()
@thing
def logs(k, w, d, h, r):
    n = int(d / .5); q = .25; k.use('wood', (.20, .145, .095), .7)
    for l in range(4):
        for i in range(n - l):
            y = (i - (n - l - 1) / 2) * .50; z = q + l * .43; L = w * r.uniform(.86, .98); x = r.normal(0, .08); s = q * r.uniform(.85, 1.08); k.push(x, y, z, ry=math.pi / 2); k.use('wood', tuple(v * r.uniform(.8, 1.2) for v in (.20, .145, .095)), .7).lathe([(s, -L / 2), (s * 1.04, 0), (s * .95, L / 2)], 9); k.use('wood', (.46, .33, .20)); [k.disc((0, 0, e * L / 2), (0, 0, e), s, 0, 9) for e in (-1, 1)]; k.pop()
    k.use('wood', (.33, .25, .16)); [k.bx(x, s * (d / 2 - .04), 0, .12, .1, h * .8) for x in (-w * .3, w * .3) for s in (-1, 1)]
@thing
def planks(k, w, d, h, r):
    z = 0
    while z < h - .1:
        n = int(d / .24); [k.use('wood', tuple(v * r.uniform(.75, 1.15) for v in (.46, .34, .205)), .7).box((r.normal(0, .05), -d / 2 + d * (i + .5) / n, z + .10), (w * r.uniform(.94, 1), d / n - .02, .05)) for i in range(n) if z < h - .35 or r.random() < .75]; [k.use('wood', (.36, .27, .17), .6).box((x, 0, z + .04), (.06, d - .04, .06)) for x in (-w * .36, 0, w * .36)]; z += .125
@thing
def sawengine(k, w, d, h, r): k.use('clean', (.10, .17, .14), 1).bx(-.25, 0, .2, 1.3, .7, .75); k.use('paint', IRON).bx(0, 0, 0, w, d - .3, .2); k.push(-.25, 0, 1.05); k.lathe([(.18, 0), (.2, .25), (.05, .32), (.05, .9)], 10); k.pop(); wheel(k, (.62, 0, .8), .58, .12, 5, 'clean', (.33, .06, .04), 'x', .09, 22); k.use('rubber', (.13, .10, .07), .8).beam((.62, -.3, .4), (.62, -2.4, .55), .02, .14, .01) if False else None; k.front_pic('dial0', -.5, .62, .24, .24, y=-.355, q=2, m='clean_')
@thing
def pump(k, w, d, h, r):
    k.use('conc', (.30, .28, .25), .8).bx(0, 0, 0, w, d - .3, .3); k.use('clean', (.06, .15, .22), 1); k.push(-.55, 0, .98, ry=math.pi / 2); k.lathe([(.02, -.58), (.2, -.55), (.48, -.45), (.52, 0), (.48, .45), (.2, .55), (.02, .58)], 20); k.pop(); k.bx(-.55, 0, .3, .8, .6, .3); k.push(.75, 0, .98, rx=math.pi / 2); k.lathe([(.02, -.32), (.3, -.3), (.58, -.24), (.62, 0), (.58, .24), (.3, .3), (.02, .32)], 20); k.pop(); k.use('bare', (.42, .42, .42)).tube((-.1, 0, .98), (.6, 0, .98), .08, 9); k.use('paint', (.30, .32, .30)).tube((.75, 0, 1.4), (.75, 0, h + 2.5), .16, 12); k.tube((.75, -.3, .98), (.75, -d / 2 + .12, .98), .16, 12); [k.push(.75, 0, z) and (k.lathe([(.16, 0), (.25, 0), (.25, .05), (.16, .05)], 12), k.pop()) for z in (1.56, h, 2.6)]; wheel(k, (.75, -.42, 1.62), .30, .04, 6, 'clean', (.36, .055, .04), 'y', .035, 18); k.use('bare', (.42, .42, .42)).tube((.75, -.42, 1.62), (.75, -.05, 1.62), .025, 5); k.front_pic('dial3', -.55, 1.16, .26, .26, y=-.50, q=2, m='clean_')
@thing
def roundtank(k, w, d, h, r):
    R_c = w / 2 - .06; k.use('clean', (.30, .38, .36), .9).lathe([(R_c, .0), (R_c, h)], 28); [k.lathe([(R_c, z), (R_c + .045, z), (R_c + .045, z + .08), (R_c, z + .08)], 28) for z in (.05, 1.05, 2.1, h - .08)]; k.lathe([(R_c, h), (.02, h + .28)], 28); k.use('paint', IRON); [k.tube((s * .18 , -R_c - .10, 0), (s * .18, -R_c - .10, h + .3), .018, 5, caps=False) for s in (-1, 1)]; [k.tube((-.18, -R_c - .10, z), (.18, -R_c - .10, z), .012, 4, caps=False) for z in np.arange(.3, h + .2, .32)]; k.use('paint', (.30, .32, .30)).tubeP([(-R_c * .60, -R_c * .60, .5), (-R_c * .80, -R_c * .80, .5), (-R_c * .80, -R_c * .80, h + 1.2)], .10, 10); a = -2.2; k.front_pic('dial1', -.75, 1.45, .36, .36, y=-R_c * .94, q=2, m='clean_')
@thing
def gaugewall(k, w, d, h, r):
    k.use('oak', DOAK, .9).box((0, .02, 1.75), (w, .10, 1.3), no='+y'); n = 5
    for i in range(n): x = -w / 2 + w * (i + .5) / n; q = .62 if i % 2 == 0 else .42; k.front_pic('dial%d' % (i % 4), x, 1.85 - q / 2 + .1, q, q, y=-.045, q=2.2, m='clean_'); k.use('brass', (.48, .30, .13), 1).tube((x, -.02, 1.9 - q / 2), (x, -.02, .6), .018, 5); wheel(k, (x, -.09, 1.05), .13, .025, 4, 'clean', RED, 'y', .022, 12)
    k.use('brass', (.48, .30, .13)).tube((-w / 2, -.02, .6), (w / 2, -.02, .6), .035, 7)
@thing
def deadcar(k, w, d, h, r): k.push(0, 0, -.17, ry=.02, rx=.012); car(k, [(.30, .11, .06), (.12, .19, .20)][r.integers(2)], r); k.pop()
@thing
def tyrepile(k, w, d, h, r): [tyre(k, x + r.normal(0, .03), y, z * .22, .36, .22) for x, y, n in ((-.36, -.2, 5), (.36, -.25, 3), (0, .36, 4)) for z in range(n)]
@thing
def trough(k, w, d, h, r): k.use('wood', (.30, .23, .15), 1); [k.box((0, s * (d / 2 - .04), h * .6), (w, .06, h * .7), rot=(s * -.12, 0, 0)) for s in (-1, 1)]; [k.box((s * (w / 2 - .05), 0, h * .55), (.06, d - .1, h * .8)) for s in (-1, 1)]; k.box((0, 0, h * .30), (w - .1, d - .2, .05)); [k.bx(sx * (w / 2 - .3), 0, 0, .12, d, .16) for sx in (-1, 1)]; k.use('dirtf', q=.6).quad([(-w / 2 + .1, -d / 2 + .12, h * .42), (w / 2 - .1, -d / 2 + .12, h * .42), (w / 2 - .1, d / 2 - .12, h * .42), (-w / 2 + .1, d / 2 - .12, h * .42)], n=(0, 0, 1))
@thing
def outhouse(k, w, d, h, r):
    k.push(0, 0, 0, rx=.02, ry=-.025); k.use('barn', (.34, .27, .19), .9); a, b = w / 2, d / 2; V = [(-a, -b), (a, -b), (a, b), (-a, b)]; top = [h, h, h - .3, h - .3]
    for i in range(4): j = (i + 1) % 4; L = math.dist(V[i], V[j]); m_ = (np.array(V[i]) + V[j]) / 2; k.quad([(*V[i], 0), (*V[j], 0), (*V[j], top[j]), (*V[i], top[i])], n=(*m_, 0), loc=[(i * 3, 0, 60), (i * 3 + L, 0, 60), (i * 3 + L, top[j], 60), (i * 3, top[i], 60)])
    k.use('tinR', (.30, .27, .24), .8).box((0, 0, h - .10), (w + .3, d + .35, .04), rot=(-.226, 0, 0)); k.use('barn', (.30, .23, .16), 1).quad([(-.36, -b - .03, .1), (.36, -b - .03, .1), (.36, -b - .03, 2.0), (-.36, -b - .03, 2.0)], n=(0, -1, 0), loc=[(0, .1, 61), (.72, .1, 61), (.72, 2, 61), (0, 2, 61)]); k.use('wood', (.30, .23, .15)); [k.box((0, -b - .05, z), (.7, .03, .12)) for z in (.45, 1.55)]; k.use('dark').disc((0, -b - .036, 1.78), (0, -1, 0), .08, 0, 10); k.pop()
@thing
def pipestack(k, w, d, h, r):
    for l, n in enumerate((4, 3, 2)):
        for i in range(n):
            y = (i - (n - 1) / 2) * .46; z = .23 + l * .40; k.push(r.normal(0, .1), y, z, ry=math.pi / 2); k.use('rusty', (.25, .15, .10), .8).lathe([(.21, -w / 2 + .1), (.21, w / 2 - .1)], 12); k.lathe([(.175, -w / 2 + .1), (.175, w / 2 - .1)], 10, inside=True); [k.disc((0, 0, s * (w / 2 - .1)), (0, 0, s), .21, .175, 12) for s in (-1, 1)]; k.pop()
    k.use('wood', PINE); [k.bx(x, s * (d / 2 - .06), 0, .2, .2, .22) for x in (-1.6, 1.6) for s in (-1, 1)]
@thing
def bigspool(k, w, d, h, r): k.push(0, 0, h / 2, rx=math.pi / 2); k.use('wood', (.38, .29, .19), .9); k.lathe([(h * .26, -d / 2 + .05), (h * .26, d / 2 - .05)], 12); [k.tube((0, 0, s * (d / 2 - .05) - .04), (0, 0, s * (d / 2 - .05) + .04), h / 2, 18, smooth=False) for s in (-1, 1)]; k.use('rubber', (.035, .034, .034), .8).lathe([(h * .26, -d / 2 + .1), (h * .37, -d / 2 + .14), (h * .38, 0), (h * .37, d / 2 - .14), (h * .26, d / 2 - .1)], 14); k.pop()
@thing
def wagon(k, w, d, h, r):
    k.use('wood', (.33, .25, .165), .9); k.box((0, 0, .86), (w - .3, d - .55, .08)); [k.box((0, s * (d / 2 - .28), 1.08 + i * .2), (w - .3, .04, .17)) for s in (-1, 1) for i in range(2)]; [k.box((s * (w / 2 - .17), 0, 1.08 + i * .2), (.04, d - .6, .17)) for s in (-1, 1) for i in range(2 if s < 0 else 1)]; [k.box((x, s * (d / 2 - .25), 1.15), (.07, .05, .7)) for x in (-1.3, 0, 1.3) for s in (-1, 1)]; [k.box((x, 0, .66), (.14, d - .3, .14)) for x in (-1.25, 1.25)]; [wheel(k, (sx * 1.25, sy * (d / 2 - .07), .58 if sx < 0 else .48), .58 if sx < 0 else .48, .07, 10, 'wood', (.30, .20, .12), 'y', .07, 20, .16) for sx in (-1, 1) for sy in (-1, 1)]; k.box((w / 2 + .55, .1, .42), (1.6, .09, .09), rot=(0, .32, .1)); k.use('hay', q=.6).box((-.4, 0, .98), (2.2, d - .7, .2))
@thing
def woodpile(k, w, d, h, r):
    n = int(w / .19); m = int(h / .17)
    for j in range(m):
        for i in range(n - (j % 2)):
            if j > m - 2 and r.random() < .4: continue
            q = r.uniform(.075, .10); x = -w / 2 + .1 + (i + .5 * (j % 2)) * .19; z = .09 + j * .165; k.push(x, 0, z, rx=math.pi / 2); L = d / 2 * r.uniform(.8, .98); k.use('wood', (.42, .30, .18), .8).disc((0, 0, L), (0, 0, 1), q, 0, 6); k.disc((0, 0, -L), (0, 0, -1), q, 0, 6); (j == m - 1 or i in (0, n - 2, n - 1) or r.random() < .2) and k.use('wood', (.20, .15, .10), .6).lathe([(q, -L), (q, L)], 6); k.pop()
def clearloot(k, b, n0):
    """small things standing where loot goes are taken away"""
    p = BP[b]; a = math.radians(p['a']); c, s = math.cos(a), math.sin(a); out = set()
    for kd, x, y, z, t in S[b]['loot']:
        hw, hd, hh = dict(crate=(.42, .30, .56), toolbox=(.30, .17, .33), cells=(.22, .2, .33), safe=(.47, .42, 1.2))[kd]; X, Y_ = p['x'] + c * x - s * y, -p['z'] + s * x + c * y; t = a + math.radians(t); C_, S_ = math.cos(t), math.sin(t)
        for i, q in enumerate(k.P[n0:]):
            v = q['V']
            if i in out or np.ptp(v, 0).max() > .75: continue
            d = v.mean(0) - (X, Y_, 0); u, w = C_ * d[0] + S_ * d[1], -S_ * d[0] + C_ * d[1]; e = .5 * np.ptp(v[:, :2], 0).max()
            if abs(u) < hw + e * .6 and abs(w) < hd + e * .6 and FLOOR + z + .02 < v[:, 2].max() and v[:, 2].min() < FLOOR + z + hh and v[:, 2].min() > FLOOR + z - .03: out.add(i)
    k.P[n0:] = [q for i, q in enumerate(k.P[n0:]) if i not in out]; return len(out)
@thing
def block(k, w, d, h, r): pass
def put(k, b):
    """everything layout.py puts in building b"""
    for i, q in enumerate(S[b]['things']):
        n, x, y, t, w, d, h = q[:7]; k.push(x, y, FLOOR, a=math.radians(t)); r = np.random.default_rng(i * 131 + sum(map(ord, b))); k.g = 'i'; k.lod = 0; F_[n](k, w, d, h, r, *q[7:]); k.lod = 0; k.pop()
