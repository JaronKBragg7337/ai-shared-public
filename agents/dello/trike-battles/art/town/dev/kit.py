# the town's building kit: flat charts in metres (k.py) + walls with holes, windows, doors, roofs, and fronts that break into ragged pieces
from surf import *
import layout as Y
from layout import T, FLOOR, S, BP
from mathutils.geometry import delaunay_2d_cdt
class TK(K):
    """grp: b shell and furniture, r roof and ceiling, w the front wall (cut up later), d door leaf, c broken edges, o outside. lod 1 = left out of the small file"""
    def __init__(s, name, M, size=2048): super().__init__(name, size); s.M = M; s.g = 'b'; s.lod = 0; s.rng = np.random.default_rng(sum(map(ord, name)) * 7)
    def patch(s, *a, **k): super().patch(*a, **k); nu, nv = np.shape(a[0])[:2]; s.P[-1]['gr'] = (nu, nv, 1 if s.P[-1]['sm'] else 2); s.P[-1]['g'] = s.g; s.P[-1]['lod'] = s.lod; return s
    def lathe(s, prof, seg=16, a0=0, a1=math.tau, smooth=True, c=None, inside=False):
        i = len(s.P); super().lathe(prof, seg, a0, a1, smooth, c, inside); p = np.asarray(prof, float); a = np.linspace(a0, a1, seg + 1); r = max(p[:, 0].max(), .01); l = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(p, axis=0), axis=1))]); n = s.mats[s.m].name; u, v = np.broadcast_arrays((a - a0)[None] * r, l[:, None]); s.P[i]['L'] = np.stack([u, v, u * 0] if any(q in n for q in ('brick', 'ashlar', 'barn', 'go', 'stucco')) else [v, u, u * 0], -1).reshape(-1, 3); return s   # brick runs round, wood grain runs along
    def disc(s, c, n, r, r0=0.0, seg=12, loc=None):
        if r0 > 0: s.P and None; i = len(s.P); super().disc(c, n, r, r0, seg, loc); s.P[i]['gr'] = (seg + 1, 2, 0); return s
        n = Vector(n).normalized(); x = n.cross(Vector((0, 0, 1))); x = (Vector((1, 0, 0)) if x.length < .01 else x).normalized(); y = n.cross(x); a = np.linspace(0, math.tau, seg + 1)[:-1]; cs = np.stack([np.cos(a), np.sin(a)], 1); V = np.asarray(c, float) + np.concatenate([np.zeros((1, 3)), (np.array(x)[None] * cs[:, :1] + np.array(y)[None] * cs[:, 1:]) * r]); F = np.array([(0, i + 1, (i + 1) % seg + 1) for i in range(seg)]); nn = np.cross(V[1] - V[0], V[2] - V[0]); F = F[:, ::-1] if nn @ np.array(n) < 0 else F; UV = np.concatenate([np.zeros((1, 2)), cs * r]); W = V @ s.T[:3, :3].T + s.T[:3, 3]; s.P.append(dict(V=W, F=F, UV=UV - UV.min(0), L=V, X=None, m=s.m, col=s.col, q=s.q, sm=False, ch=s.ch, cap=s.cap, g=s.g, lod=s.lod, fan=seg)); return s
    def mesh_(s, *a, **k): n = len(s.P); super().mesh_(*a, **k); [p.update(g=s.g, lod=s.lod) for p in s.P[n:]]; return s
    def use(s, m, col=None, q=None): return s.mat(s.M[m], col, q)
    def pic(s, name, p, n=None, q=2.2, m='sign', part=(0, 0, 1, 1), c=None):
        """a drawn picture on four corners, bottom left first as you look at it"""
        x0, y0, x1, y1 = SG[name][:4]; a, b, e, d = part; u0, u1 = x0 + (x1 - x0) * a, x0 + (x1 - x0) * e; v0, v1 = y0 + (y1 - y0) * b, y0 + (y1 - y0) * d; s.use(m, (.5, .5, .5), q); return s.quad(p, n=n, c=c, uvx=[(u0, v0), (u1, v0), (u1, v1), (u0, v1)])
    def front_pic(s, name, x, z, w, h=None, y=0, q=2.2, m='sign', part=(0, 0, 1, 1)):   # on a plane facing -y, x = middle, z = bottom
        h = h or w / (SG[name][4] * (part[2] - part[0]) / (part[3] - part[1])); return s.pic(name, [(x - w / 2, y, z), (x + w / 2, y, z), (x + w / 2, y, z + h), (x - w / 2, y, z + h)], n=(0, -1, 0), q=q, m=m, part=part)
    def bx(s, x, y, z, w, d, h, no='-z', rz=0, **k):   # z = bottom
        return s.box((x, y, z + h / 2), (w, d, h), rot=(0, 0, rz) if rz else None, no=no, **k)
def ckey(p): v = np.round(p['V'] * 200).astype(np.int64); return hash((len(p['F']), p['g'], tuple(v[0]), tuple(v[len(v) // 2]), tuple(v[-1]), tuple(v.sum(0)))) & ((1 << 62) - 1)
def pack2(k):
    """charts the last bake found in the dark (backs of shelves, undersides) get almost no room, the rest gets it"""
    f = '%s/vis_%s.npz' % (EXR, k.name); 
    if os.path.exists(f):
        z = np.load(f); d = dict(zip(z['key'].tolist(), z['mx'].tolist())); n = 0; k.gone = set()
        for i, p in enumerate(k.P):
            m = d.get(ckey(p))
            if m is not None and p['g'] != 'c' and m < .0025: p['q'] *= .07 if m < .0008 else .3; n += 1
        print('NOTE', k.name, n, 'dark charts of', len(k.P), 'known', sum(ckey(p) in d for p in k.P), flush=True)
    k.pack(); return k
def thinner(p):
    """round things with half as many sides, for phones"""
    if p.get('fan', 0) >= 10 and p['fan'] % 2 == 0: i = [0] + list(range(1, p['fan'] + 1, 2)); n = len(i) - 1; fl = p['F'][0][1] != 1; F = np.array([(0, j + 1, (j + 1) % n + 1) for j in range(n)]); return dict(p, V=p['V'][i], BK=p['BK'][i], F=F[:, ::-1] if fl else F)
    g = p.get('gr')
    if not g or g[0] * g[1] != len(p['V']) or g[2] == 2: return p
    nu, nv, k = g; ax = 1 if k == 1 else 0; m = (nv if ax else nu) - 1
    if m < 10 or m % 2: return p
    f = (lambda a: a.reshape(nu, nv, -1)[:, ::2].reshape(-1, a.shape[1])) if ax else (lambda a: a.reshape(nu, nv, -1)[::2].reshape(-1, a.shape[1])); V = f(p['V']); nu, nv = (nu, m // 2 + 1) if ax else (m // 2 + 1, nv); F = grid(nu, nv); F = F[:, ::-1] if p['F'][0][1] != nv else F; return dict(p, V=V, BK=f(p['BK']), F=F)
def ntri(P, lod=0): return sum(sum(len(f) - 2 for f in q['F']) for q in (thinner(p) if lod else p for p in P if not (lod and p['lod'])))
def rects(L0, L1, z0, z1, holes):
    """the solid parts of a wall as rectangles, joined where they can be"""
    xs = sorted({L0, L1, *[min(max(h[i], L0), L1) for h in holes for i in (0, 1)]}); zs = sorted({z0, z1, *[min(max(h[i], z0), z1) for h in holes for i in (2, 3)]}); out = []
    for c, e in zip(zs, zs[1:]):
        run = None
        for a, b in list(zip(xs, xs[1:])) + [(None, None)]:
            ok = a is not None and not any(h[0] < (a + b) / 2 < h[1] and h[2] < (c + e) / 2 < h[3] for h in holes)
            if ok: run = (run[0], b) if run else (a, b)
            elif run: out.append([run[0], run[1], c, e]); run = None
    done = True
    while done:   # join upwards
        done = False
        for i in range(len(out)):
            for j in range(len(out)):
                if i != j and out[i][:2] == out[j][:2] and abs(out[i][3] - out[j][2]) < 1e-6: out[i][3] = out[j][3]; out.pop(j); done = True; break
            if done: break
    return out
def skin(k, L0, L1, z0, z1, holes, y, sg, wid=0, ghost=None, top=None):
    """one face of a wall. y = where, sg = -1 faces out (-y), 1 faces in. top(u) = height of a slanting top edge above z1"""
    for a, b, c, e in rects(L0, L1, z0, z1, holes):
        n_ = max(1, int((b - a) / 7.5)); xs = np.linspace(a, b, n_ + 1)
        for a_, b_ in zip(xs, xs[1:]):
            p = [(a_, y, c), (b_, y, c), (b_, y, e), (a_, y, e)]; loc = [(q[0] + wid * 31.7, q[2], wid) for q in p]; ux = None if ghost is None else [((q[0] - ghost[0]) / (ghost[1] - ghost[0]), (q[2] - ghost[2]) / (ghost[3] - ghost[2])) for q in p]; k.quad(p, n=(0, sg, 0), loc=loc, uvx=ux)
def poly_top(k, pts, y, sg, wid=0):
    """extra wall over a straight top: pts = [(u, zlow, zhigh)...] along the wall"""
    for (a, l0, h0), (b, l1, h1) in zip(pts, pts[1:]): p = [(a, y, l0), (b, y, l1), (b, y, max(h1, l1 + 1e-3)), (a, y, max(h0, l0 + 1e-3))]; k.quad(p, n=(0, sg, 0), loc=[(q[0] + wid * 31.7, q[2], wid) for q in p])
def reveals(k, holes, y0=0, y1=T, floor=False):
    for a, b, c, e in holes:
        for p, n in (([(a, y0, c), (a, y1, c), (a, y1, e), (a, y0, e)], (1, 0, 0)), ([(b, y0, c), (b, y1, c), (b, y1, e), (b, y0, e)], (-1, 0, 0)), ([(a, y0, e), (b, y0, e), (b, y1, e), (a, y1, e)], (0, 0, -1)), ([(a, y0, c), (b, y0, c), (b, y1, c), (a, y1, c)], (0, 0, 1))):
            if c < .1 and n == (0, 0, 1) and not floor: continue
            k.quad(p, n=n, loc=[(q[0] + q[1], q[2], 9) for q in p])
SIDE = lambda w, d: dict(f=(-w / 2, -d / 2, 0, w), k=(w / 2, d / 2, math.pi, w), l=(-w / 2, d / 2, -math.pi / 2, d), r=(w / 2, -d / 2, math.pi / 2, d))
class side:
    """go into the frame of one wall: x along it (left to right seen from outside), y = 0 outer face .. T inner face, z up"""
    def __init__(s, k, b, sd, w=None, d=None): p = BP[b]; s.k = k; s.v = SIDE(w or p['w'], d or p['d'])[sd]
    def __enter__(s): s.k.push(s.v[0], s.v[1], 0, a=s.v[2]); return s.v[3]
    def __exit__(s, *a): s.k.pop()
# ---------- windows and doors, in a wall's frame
def shard(k, a, b, c, e, y, r):
    """what is left in a broken pane: teeth of glass round the edge"""
    w, h = b - a, e - c; o = []
    if r.random() < .8: o.append([(a, c), (a + w * r.uniform(.4, .95), c), (a + w * r.uniform(.05, .3), c + h * r.uniform(.25, .7))])
    if r.random() < .7: o.append([(b, e), (b - w * r.uniform(.3, .8), e), (b - w * r.uniform(.02, .2), e - h * r.uniform(.3, .75))])
    if r.random() < .5: o.append([(b, c), (b, c + h * r.uniform(.2, .6)), (b - w * r.uniform(.2, .5), c)])
    for t in o:
        for m, sg in (('glO', -1), ('glI', 1)): q = [(p[0], y + sg * .004, p[1]) for p in t]; k.use(m, (.5, .5, .5), .7).quad([q[0], q[1], q[2], q[0]], n=(0, sg, 0), loc=[(p[0], p[2], 0) for p in (q[0], q[1], q[2], q[0])])
def window(k, a, b, c, e, nx=2, nz=2, col=(.55, .52, .45), gone=.25, y=.13, fr=.07, trim=0, sill=1, blind=False, boards=0, m='pwood', bar=.035, tcol=None, deep=.09, q=1.0):
    """frame, bars and single panes; some whole, some cracked out. blind = nothing behind it (upper floors)"""
    r = k.rng; k.use(m, col, q); mid = (a + b) / 2
    for x in (a + fr / 2, b - fr / 2): k.box((x, y, (c + e) / 2), (fr, deep, e - c), no='-z+z')
    for z in (c + fr / 2, e - fr / 2): k.box((mid, y, z), (b - a - 2 * fr, deep, fr), no='-x+x')
    A, B, C_, E_ = a + fr, b - fr, c + fr, e - fr; lod = k.lod; 
    xs = np.linspace(A, B, nx + 1); zs = np.linspace(C_, E_, nz + 1)
    for x in xs[1:-1]: k.box((x, y, (C_ + E_) / 2), (bar, .05, E_ - C_), no='-z+z')
    for z in zs[1:-1]: k.box((mid, y, z), (B - A, .055, bar * 1.15), no='-x+x')
    for i in range(nx):
        for j in range(nz):
            x0, x1, z0, z1 = xs[i], xs[i + 1], zs[j], zs[j + 1]; t = r.random()
            if t > gone:
                for g_, sg in (('glO', -1), ('glI', 1)):
                    if blind and sg > 0: continue
                    gg = k.g; k.g = 'i' if sg > 0 and gg in 'br' else gg; k.use(g_, (.5, .5, .5), .8); p = [(x0, y + sg * .004, z0), (x1, y + sg * .004, z0), (x1, y + sg * .004, z1), (x0, y + sg * .004, z1)]; k.quad(p, n=(0, sg, 0), loc=[(v[0], v[2], 0) for v in p]); k.g = gg
            elif t > gone * .35: shard(k, x0, x1, z0, z1, y, r)
    if blind: k.use('dark', q=.2).quad([(A, y + .10, C_), (B, y + .10, C_), (B, y + .10, E_), (A, y + .10, E_)], n=(0, -1, 0))
    if trim:
        k.use(m, tcol or col, q)
        for x in (a - trim / 2, b + trim / 2): k.box((x, -.018, (c + e) / 2 + .01), (trim, .045, e - c + .02), no='+y-z')
        k.box((mid, -.024, e + trim * .6), (b - a + 2 * trim + .08, .058, trim * 1.2), no='+y')
    if sill: k.use(m, tcol or col, q).box((mid, -.045, c - .035), (b - a + 2 * trim + .10, .15, .07), no='+y')
    for i in range(boards): zz = c + (e - c) * (i + .5) / boards + r.normal(0, .05); k.use('wood', (.34, .26, .17), .9).box((mid + r.normal(0, .04), -.035 - trim * .3, zz), (b - a + r.uniform(.15, .4), .03, r.uniform(.15, .22)), rot=(0, r.normal(0, .06), 0))
def doorleaf(k, x0, x1, z0, z1, y, col, glass=1, panels=2, m='pwood', brass=1, closed=None, th=.05, q=1.3):
    """a door leaf, both faces. x0 = hinge side"""
    w = x1 - x0; f = .12; k.use(m, col, q); mid = (x0 + x1) / 2; g0 = z0 + (z1 - z0) * .46
    for x in (x0 + f / 2, x1 - f / 2): k.box((x, y, (z0 + z1) / 2), (f, th, z1 - z0))
    rails = [(z0, .22), (g0 - .07, .14), (z1 - .13, .13)]
    for z, h in rails: k.box((mid, y, z + h / 2), (w - 2 * f, th, h), no='-x+x')
    c2 = tuple(v * .82 for v in col); k.use(m, c2, q).box((mid, y, (z0 + .22 + g0 - .07) / 2), (w - 2 * f, th * .5, g0 - .07 - z0 - .22), no='-x+x-z+z')
    if panels > 1: k.use(m, col, q).box((mid, y, (z0 + .22 + g0 - .07) / 2), (.07, th * .8, g0 - .07 - z0 - .22), no='-z+z')
    if glass:
        for g_, sg in (('glO', -1), ('glI', 1)): p = [(x0 + f, y + sg * .006, g0 + .07), (x1 - f, y + sg * .006, g0 + .07), (x1 - f, y + sg * .006, z1 - .13), (x0 + f, y + sg * .006, z1 - .13)]; k.use(g_, (.5, .5, .5), 1.0).quad(p, n=(0, sg, 0), loc=[(v[0], v[2], 0) for v in p])
    else: k.use(m, c2, q).box((mid, y, (g0 + .07 + z1 - .13) / 2), (w - 2 * f, th * .5, z1 - .13 - g0 - .07), no='-x+x-z+z')
    if closed: k.front_pic(closed, mid, z1 - .13 - .42, min(w - 2 * f - .06, .5), y=y - .032, q=2.4)
    if brass:
        for sg in (-1, 1): k.use('brass', (.50, .34, .13), 1.2).box((x1 - f * .55, y + sg * (th / 2 + .008), z0 + 1.02), (.06, .016, .24), no='+y' if sg < 0 else '-y').tube((x1 - f * .55, y + sg * th / 2, z0 + 1.05), (x1 - f * .55, y + sg * (th / 2 + .07), z0 + 1.05), .022, 6)
def casing(k, a, b, e, col, w=.11, m='pwood', y0=-.03, y1=T + .03):   # door frame through the wall, on both faces
    k.use(m, col, 1.0)
    for x, s in ((a, 1), (b, -1)): k.box((x + s * .025, T / 2, e / 2), (.05, T, e), no='-z'); [k.box((x - s * w * .35, yy, e / 2 + .02), (w, .035, e + .04), no='-z') for yy in (y0 + .012, y1 - .012)]
    k.box(((a + b) / 2, T / 2, e - .025), (b - a - .1, T, .05), no='-x+x'); [k.box(((a + b) / 2, yy, e + w * .45), (b - a + w * 1.5, .04, w), ) for yy in (y0 + .012, y1 - .012)]
def signboard(k, name, x, z, w, y=-.05, col=(.25, .18, .11), deep=.06, h=None, m='sign', q=2.4):
    h = h or w / SG[name][4]; k.use('pwoodw', col, .8).box((x, y + deep / 2, z + h / 2), (w + .08, deep, h + .08), no='-y+y'); k.front_pic(name, x, z, w, h, y=y - .002, q=q, m=m)
    k.use('pwoodw', col, .9)
    for zz in (z - .02, z + h + .02): k.box((x, y + .005, zz), (w + .10, .05, .05), no='+y')
    for xx in (x - w / 2 - .02, x + w / 2 + .02): k.box((xx, y + .005, z + h / 2), (.05, .05, h), no='+y-z+z')
def gooseneck(k, x, z, y=0, out=.62, col=(.05, .09, .07), lit=1):
    lod = k.lod; k.lod = 1; k.use('paint', col, 1).tubeP([(x, y, z), (x, y - out * .6, z + .26), (x, y - out, z + .20), (x, y - out, z + .08)], .016, 5); k.push(x, y - out, z - .06, rx=-.25); k.lathe([(.04, .15), (.08, .10), (.19, 0)], 10); k.use('porc', q=.8).lathe([(.035, .14), (.18, .003)], 10, inside=True); k.pop(); k.lod = lod
def wallpic(k, b, sd, u, z, name, w, frame=(.16, .085, .04), q=2.0, m='clean_'):
    """a framed thing on the inside of wall sd; u = x or y in the building"""
    p = BP[b]; W_, D_ = p['w'], p['d']; x = dict(l=D_ / 2 - u, r=u + D_ / 2, k=W_ / 2 - u, f=u + W_ / 2)[sd]; h = w / SG[name][4]; y = T + .02
    with side(k, b, sd):
        k.pic(name, [(x + w / 2, y + .012, z), (x - w / 2, y + .012, z), (x - w / 2, y + .012, z + h), (x + w / 2, y + .012, z + h)], n=(0, 1, 0), q=q, m=m)
        if frame: k.use('oak', frame, 1); [k.box((x, y, zz), (w + .12, .05, .06), no='-y') for zz in (z - .02, z + h + .02)]; [k.box((x + s * (w / 2 + .03), y, z + h / 2), (.06, .05, h), no='-y-z+z') for s in (-1, 1)]
def hooks(k, b, sd, u, r, n=4):   # a row of pegs, a coat or two nobody came back for
    p = BP[b]; x = dict(l=p['d'] / 2 - u, r=u + p['d'] / 2, k=p['w'] / 2 - u, f=u + p['w'] / 2)[sd]
    with side(k, b, sd):
        k.use('oak', (.18, .10, .05), 1).box((x, T + .02, 1.78), (n * .28, .04, .12), no='-y')
        for i in range(n):
            xx = x + (i - (n - 1) / 2) * .28; k.use('brass', (.4, .3, .13), 1).box((xx, T + .07, 1.78), (.02, .08, .03))
            if r.random() < .5: c = [(.12, .13, .10), (.20, .12, .07), (.09, .11, .16)][r.integers(3)]; L = r.uniform(.6, 1.0); u_ = np.linspace(-1, 1, 6); V = np.stack([np.stack([xx + u_ * (.07 + .13 * t), T + .06 + .05 * np.cos(u_ * 5 + i) + .05 * t, u_ * 0 + 1.80 - L * t - .05 * np.abs(u_) * (1 - t)], -1) for t in (0, .35, 1)], 1); k.use('cloth', c, 1).patch(V, np.stack(np.broadcast_arrays((u_ * .2)[:, None], np.array([0, .35, 1])[None] * L), -1), n=(0, 1, 0))
def awning(k, a, b, z, out, drop, c0, c1, n=None, torn=.0, val=.20):
    """striped cloth on an iron frame, held by the wall only"""
    n = n or max(4, int((b - a) / .42)); r = k.rng; y1 = -out
    for i in range(n):
        if r.random() < torn: continue
        p, q = a + (b - a) * i / n, a + (b - a) * (i + 1) / n; sg = .05 * math.sin(i * 1.7); c = c0 if i % 2 else c1; k.use('cloth', c, .75); V = np.array([[(x, -.03, z), (x, -out * .5, z - drop * .5 - .05 - sg), (x, y1, z - drop)] for x in (p, q)]); k.patch(V, [[(0, 0), (0, out * .55), (0, out * 1.1)], [(q - p, 0), (q - p, out * .55), (q - p, out * 1.1)]], n=(0, -.3, 1)); V2 = V - (0, 0, .012); k.patch(V2, [[(0, 0), (0, out * .55), (0, out * 1.1)], [(q - p, 0), (q - p, out * .55), (q - p, out * 1.1)]], n=(0, .3, -1)); k.quad([(p, y1 - .004, z - drop - val * (.8 + .4 * r.random())), (q, y1 - .004, z - drop - val * (.8 + .4 * r.random())), (q, y1 - .004, z - drop), (p, y1 - .004, z - drop)], n=(0, -1, 0))
    k.use('paint', (.06, .06, .06), .8).tube((a, y1, z - drop), (b, y1, z - drop), .018, 5); [k.tube((x, -.02, z - drop * .9 - .25), (x, y1, z - drop), .014, 5, caps=False) for x in (a + .05, b - .05)]
def boardrow(k, pts, m, col, w, h, **kw):
    k.use(m, col, kw.pop('q', .8)); [k.box(tuple((np.array(p) + q) / 2), tuple(np.maximum(np.abs(np.array(q) - p), (w, w, h))), **kw) for p, q in zip(pts, pts[1:])]
def cornice(k, L, z, col, m='pwood', out=.32, h=.55, q=.8, br=.8, x0=0):
    """a shopkeeper's proud top: steps, brackets, a cap"""
    k.use(m, col, q); mid = x0 + L / 2; k.box((mid, -.03, z + h * .16), (L + .04, .08, h * .32), no='+y'); k.box((mid, -out * .42, z + h * .80), (L + .16, out * .84 + .04, h * .16), no='+y'); k.box((mid, -out * .5, z + h * .95), (L + .30, out + .04, h * .12), no='+y'); n = max(2, int(L / br))
    for i in range(n + 1): x = x0 + .14 + (L - .28) * i / n; k.box((x, -out * .33, z + h * .50), (.11, out * .66, h * .46), no='+y+z')
def rooflet(k, x, y, z, kind, s=1.0):
    k.lod = int(kind in ('pipe', 'antenna', 'planks', 'tyre', 'hatch')); rooflet_(k, x, y, z, kind, s); k.lod = 0
def rooflet_(k, x, y, z, kind, s):
    r = k.rng
    if kind == 'vent': k.push(x, y, z); k.use('bareR', (.42, .43, .43), .8).lathe([(.20 * s, 0), (.20 * s, .35), (.34 * s, .42), (.38 * s, .62), (.32 * s, .80), (.08, .90), (.01, .91)], 10); k.pop()
    if kind == 'pipe': k.use('rusty', (.30, .28, .26), .8).tube((x, y, z), (x, y, z + 1.3 * s), .07, 7); k.push(x, y, z + 1.36 * s); k.lathe([(.15, 0), (.02, .14)], 8); k.pop()
    if kind == 'chimney': k.use('brick', (.34, .15, .10), .8).bx(x, y, z, .62 * s, .5 * s, 1.5 * s); k.use('conc', (.34, .32, .29)).bx(x, y, z + 1.5 * s, .76 * s, .64 * s, .12, no=''); k.use('bareR', (.2, .1, .06)).tube((x, y, z + 1.6 * s), (x, y, z + 1.95 * s), .1, 8)
    if kind == 'tank':
        for sx in (-1, 1): [k.use('wood', (.32, .25, .18), .7).bx(x + sx * .7 * s, y + sy * .7 * s, z, .12, .12, 1.0) for sy in (-1, 1)]
        k.push(x, y, z + 1.0); k.use('wood', (.36, .28, .19), .8).lathe([(1.05 * s, 0), (1.0 * s, 1.7 * s)], 14); k.use('bareR', (.2, .16, .13)); [k.lathe([(1.07 * s - q * .02, q * s), (1.065 * s - q * .02, q * s + .06)], 14) for q in (.25, .85, 1.45)]; k.use('shingle', (.24, .19, .14)).lathe([(1.18 * s, 1.68 * s), (.02, 2.3 * s)], 14); k.disc((0, 0, .01), (0, 0, -1), 1.05 * s, 0, 14); k.pop()
    if kind == 'hatch': k.use('tin', (.32, .32, .30), .7).bx(x, y, z, 1.2 * s, 1.0 * s, .35); k.box((x, y, z + .38), (1.3 * s, 1.1 * s, .07), rot=(0, .06, 0))
    if kind == 'fan': k.use('paint', (.36, .38, .36), .8).bx(x, y, z, 1.4 * s, 1.1 * s, .85 * s); k.use('dark').disc((x, y - .56 * s, z + .43 * s), (0, -1, 0), .33 * s, 0, 14); k.use('bare', (.4, .4, .4)); [k.box((x, y - .58 * s, z + .43 * s), (.62 * s, .02, .10), rot=(0, a, 0)) for a in (.4, 1.97)]
    if kind == 'antenna': k.use('bare', (.45, .45, .45), .8).tube((x, y, z), (x, y, z + 2.6 * s), .02, 4); [k.tube((x - .5 + i * .06, y, z + (2.5 - i * .22) * s), (x + .5 - i * .06, y, z + (2.5 - i * .22) * s), .010, 4) for i in range(4)]
    if kind == 'planks': [k.use('wood', (.36, .28, .19), .7).box((x + r.normal(0, .25), y + r.normal(0, .3), z + .03 + i * .03), (2.4 * s, .2, .03), rot=(0, 0, r.normal(.3, .25))) for i in range(4)]
    if kind == 'tyre': k.push(x, y, z); k.use('rubber', (.035, .034, .034), .7).lathe([(.20, .02), (.33, 0), (.36, .1), (.33, .2), (.20, .18)], 12); k.pop()
def coping(k, w, d, h, col, m='conc', t=T + .08, th=.10, q=.7):
    k.use(m, col, q); [k.box((0, s * (d / 2 - T / 2), h + th / 2 - .01), (w + .08, t, th)) for s in (-1, 1)]; [k.box((s * (w / 2 - T / 2), 0, h + th / 2 - .01), (t, d - 2 * T - .04, th), no='-y+y') for s in (-1, 1)]
def flatplane(k, x0, x1, y0, y1, z, up, holes=(), wid=0, zf=None):
    """a level sheet with holes; zf(x, y) = height if it slopes"""
    for a, b, c, e in rects(x0, x1, y0, y1, list(holes)):
        p = [(a, c), (b, c), (b, e), (a, e)]; k.quad([(x, y, z if zf is None else zf(x, y)) for x, y in p], n=(0, 0, up), loc=[(x, y, wid) for x, y in p])
def holeedge(k, H, z0, z1, r, m='wood', col=(.30, .22, .14)):
    """the sides of a hole through roof and ceiling, with broken boards sticking in"""
    a, b, c, e = H; k.use(m, col, .6)
    for p, n in (([(a, c), (b, c)], (0, 1, 0)), ([(a, e), (b, e)], (0, -1, 0)), ([(a, c), (a, e)], (1, 0, 0)), ([(b, c), (b, e)], (-1, 0, 0))): k.quad([(*p[0], z0), (*p[1], z0), (*p[1], z1), (*p[0], z1)], n=n)
    for i in range(int((b - a) / .45) + 1): x = a + .2 + i * .45; L = r.uniform(.2, .9); s = 1 if r.random() < .5 else -1; y = c if s > 0 else e; x < b - .1 and k.box((x, y + s * L / 2, z1 - .06 - r.random() * .06), (.13, L, .03), rot=(-s * r.uniform(0, .25), 0, r.normal(0, .1)))
    for x in np.arange(a + .3, b, .9): k.box((x, (c + e) / 2, (z0 + z1) / 2 + .02), (.06, e - c, .16), no='-y+y')
# ---------- lamps
LIGHTS = []
def lamp(k, x, y, z, top, kind='shade', col=(.05, .10, .08), pw=260, r_=.07):
    g = k.g; k.g = 'i'; k.lod = 1; k.use('dark', q=.5).tube((x, y, z + .26), (x, y, top), .010, 4, caps=False); k.lod = 0; k.push(x, y, z)
    if kind == 'shade': k.use('clean', col, .9).lathe([(.04, .28), (.07, .22), (.24, .04), (.26, 0)], 12); k.use('porc', (.62, .61, .57), .8).lathe([(.05, .22), (.25, .005)], 12, inside=True); k.use('lamp', q=.5).lathe([(.02, .16), (.06, .08), (.045, .01), (.004, -.015)], 8)
    if kind == 'globe': k.use('brass', (.45, .32, .13), .9).lathe([(.05, .30), (.09, .22), (.10, .17)], 10); k.use('lamp', q=.6).lathe([(.09, .18), (.155, .11), (.18, .02), (.155, -.07), (.09, -.13), (.004, -.15)], 18)
    if kind == 'cage': k.use('clean', (.20, .20, .20), .9).lathe([(.05, .28), (.10, .20), (.32, .02)], 12); k.use('porc', q=.8).lathe([(.08, .19), (.31, .01)], 12, inside=True); k.use('lamp', q=.5).lathe([(.02, .14), (.07, .06), (.05, -.02), (.004, -.04)], 8)
    if kind == 'arm': k.use('brass', (.45, .32, .13), .9).lathe([(.03, .2), (.13, .12), (.15, 0)], 10); k.use('lamp', q=.5).lathe([(.02, .14), (.08, .05), (.004, -.02)], 8)
    k.pop(); k.g = g; W = k.T if k.stack else I4; p = W @ np.array([x, y, z - .22, 1.0]); LIGHTS.append((tuple(p[:3]), pw, r_))
def lights():
    for i, (p, w, r_) in enumerate(LIGHTS): l = bpy.data.lights.new('L%d' % i, 'POINT'); l.energy = w; l.color = (1, .72, .42); l.shadow_soft_size = r_; o = bpy.data.objects.new('L%d' % i, l); o.location = p; bpy.context.scene.collection.objects.link(o)
    for p, sz, w, a in FILLS: o = fill(p, sz, w); o.rotation_euler = (0, 0, a)
FILLS = []
def soft(k, x, y, z, sx, sy, w): p = k.T @ np.array([x, y, z, 1.0]); FILLS.append((tuple(p[:3]), (sx, sy), w, math.atan2(k.T[1, 0], k.T[0, 0])))
def fill(p, size, w, col=(1, .93, .82)):   # soft light no lamp explains: the sky that would find its way in if every bounce were followed
    l = bpy.data.lights.new('F', 'AREA'); l.shape = 'RECTANGLE'; l.size, l.size_y = size; l.energy = w; l.color = col; o = bpy.data.objects.new('F', l); o.location = p; o.visible_camera = o.visible_glossy = False; bpy.context.scene.collection.objects.link(o); return o
# ---------- fronts that break
def shards(k, b, holes, kind='brick', n=8, col=(.30, .15, .10)):
    """cuts the middle of the front into n ragged pieces. Works in the front's own frame (x 0..w, z up). Adds the raw broken edges as charts"""
    s = S[b]; w = BP[b]['w']; fw, fh = s['fw'], s['fh']; c = w / 2; r = np.random.default_rng(sum(map(ord, b)) + 3); sx, sz = dict(brick=(.44, .30), board=(.34, .62), stone=(.6, .42), tin=(.50, .75))[kind]; x0, x1 = c - fw / 2 - .7, c + fw / 2 + .7; nx, nz = int((x1 - x0) / sx), int((fh + .7) / sz); P = []; top = min(fh + .7, BP[b]['h'] - .02); B_ = []
    for j in range(nz + 1):
        for i in range(nx + 1):
            e = i in (0, nx) or j in (0, nz); x = x0 + (x1 - x0) * i / nx + (0 if e else (r.uniform(-.36, .36) + (.25 if j % 2 else -.25)) * sx); z = top * j / nz + (0 if e else r.uniform(-.38, .38) * sz); P.append((x, z))
    tv, _, tf, *_ = delaunay_2d_cdt([Vector(p) for p in P], [], [], 0, 1e-5); TV = np.array([tuple(v) for v in tv]); TF = np.array([f for f in tf if len(f) == 3]); C_ = TV[TF].mean(1); inside = (np.abs(C_[:, 0] - c) < fw / 2 - .10) & (C_[:, 1] < fh - .10)
    dx, dw, dh = s['door']; dx += c; seeds = []; cand = C_[inside]; cand = cand[~((np.abs(cand[:, 0] - dx) < dw / 2 + .15) & (cand[:, 1] < dh + .1))]; seeds = [cand[np.argmin(cand[:, 0] - cand[:, 1])]]
    while len(seeds) < n: d = np.min([np.hypot(cand[:, 0] - q[0], (cand[:, 1] - q[1]) * 1.15) for q in seeds], 0); seeds.append(cand[np.argmax(d * r.uniform(.8, 1, len(d)))])
    for _ in range(3): lab = np.argmin([np.hypot(cand[:, 0] - q[0], (cand[:, 1] - q[1]) * 1.15) for q in seeds], 0); seeds = [cand[lab == i].mean(0) if (lab == i).any() else seeds[i] for i in range(n)]
    G_ = np.where(inside, np.argmin([np.hypot(C_[:, 0] - q[0], (C_[:, 1] - q[1]) * 1.15) for q in seeds], 0), -1); E = {}
    for i, f in enumerate(TF):
        for a, b_ in ((0, 1), (1, 2), (2, 0)): E.setdefault(tuple(sorted((int(f[a]), int(f[b_])))), []).append(i)
    k.g = 'c'; k.use('brk', col, .5)
    for (a, b_), t in E.items():
        if len(t) != 2 or G_[t[0]] == G_[t[1]]: continue
        p, q = TV[a], TV[b_]; m = [0., 1.]
        for h in holes:
            for ax, v in ((0, h[0]), (0, h[1]), (1, h[2]), (1, h[3])): dd = q[ax] - p[ax]; u = (v - p[ax]) / dd if abs(dd) > 1e-6 else -1; 0 < u < 1 and m.append(float(u))
        m = sorted(m)
        for u0, u1 in zip(m, m[1:]):
            mm = p + (q - p) * (u0 + u1) / 2
            if u1 - u0 < .02 or any(h[0] < mm[0] < h[1] and h[2] < mm[1] < h[3] for h in holes) or not (0 < mm[1] < BP[b]['h']): continue
            A, B2 = p + (q - p) * u0, p + (q - p) * u1; j1, j2 = r.uniform(-.0, .0, 2); k.quad([(A[0], .012, A[1]), (B2[0], .012, B2[1]), (B2[0], T - .012, B2[1]), (A[0], T - .012, A[1])], n=(q[1] - p[1], 0, p[0] - q[0])); k.P[-1]['ab'] = (int(G_[t[0]]), int(G_[t[1]]))
    k.cut = dict(V=TV, F=TF, G=G_, M=k.T.copy(), n=n); k.g = 'b'
def cutfront(k):
    """front charts -> {group: [(verts world (m,3), uv (m,2))...]}; -1 = stays with the shell"""
    c = k.cut; iM = np.linalg.inv(c['M']); TV, TF, G_ = c['V'], c['F'], c['G']; TP = TV[TF]; lo, hi = TP.min(1), TP.max(1); out = {i: [] for i in range(-1, c['n'])}
    a2 = np.cross(TP[:, 1] - TP[:, 0], TP[:, 2] - TP[:, 0]); TP[a2 < 0] = TP[a2 < 0][:, ::-1]
    for p in k.P:
        if p['g'] == 'c': [out[i].append((p['V'][f], p['BK'][f], p['lod'])) for i in set(p['ab']) for f in p['F']]; continue
        if p['g'] != 'w': continue
        L = p['V'] @ iM[:3, :3].T + iM[:3, 3]; XZ = L[:, [0, 2]]
        for f in p['F']:
            q = XZ[f]; a, b = q.min(0), q.max(0); m = np.where((lo[:, 0] < b[0] - 1e-6) & (hi[:, 0] > a[0] + 1e-6) & (lo[:, 1] < b[1] - 1e-6) & (hi[:, 1] > a[1] + 1e-6))[0] if (b - a).max() > 1e-6 else np.array([], int); W = np.concatenate([p['V'][f], p['BK'][f]], 1); full = a[0] >= TV[:, 0].min() - 1e-6 and b[0] <= TV[:, 0].max() + 1e-6 and b[1] <= TV[:, 1].max() + 1e-6
            if (b - a).min() < 1e-6 and (b - a).max() > .4: # a face seen edge-on: widen it a hair so it still finds its triangles
                a2_, b2_ = a - 1e-4, b + 1e-4; m = np.where((lo[:, 0] < b2_[0]) & (hi[:, 0] > a2_[0]) & (lo[:, 1] < b2_[1]) & (hi[:, 1] > a2_[1]))[0]
            if not len(m) and (b - a).max() > .4: out[-1].append((W[:, :3], W[:, 3:], p['lod'])); continue
            if np.hypot(*(b - a)) < .42 or not len(m):   # small things go whole to the piece their middle is in
                ce = q.mean(0); d_ = np.hypot(*(TP.mean(1) - ce).T); i = int(np.argmin(d_)); g = int(G_[i]) if (ce[0] > TV[:, 0].min() and ce[0] < TV[:, 0].max() and ce[1] < TV[:, 1].max()) else -1; out[g].append((W[:, :3], W[:, 3:], p['lod'])); continue
            gs = set(G_[m].tolist())
            if len(gs) == 1 and (full or gs == {-1}): out[gs.pop()].append((W[:, :3], W[:, 3:], p['lod'])); continue
            D = np.concatenate([q, W], 1); used = []
            for t in m:
                Q = D
                for i in range(3):
                    p0, p1 = TP[t, i], TP[t, (i + 1) % 3]; nrm = np.array([-(p1[1] - p0[1]), p1[0] - p0[0]]); dd = (Q[:, :2] - p0) @ nrm
                    if (dd >= -1e-9).all(): continue
                    R_ = []; n_ = len(Q)
                    for j in range(n_):
                        A, B_ = Q[j], Q[(j + 1) % n_]; da, db = dd[j], dd[(j + 1) % n_]
                        if da >= 0: R_.append(A)
                        if (da >= 0) != (db >= 0): R_.append(A + (B_ - A) * da / (da - db))
                    Q = np.array(R_)
                    if len(Q) < 3: break
                if len(Q) >= 3: out[int(G_[t])].append((Q[:, 2:5], Q[:, 5:7], p['lod']))
            if not full:   # what sticks out past the cut-up field stays with the shell: clip against the field's outer box
                X0, X1, Z1 = TV[:, 0].min(), TV[:, 0].max(), TV[:, 1].max()
                for ax, v, sg in ((0, X0, -1), (0, X1, 1), (1, Z1, 1)):
                    Q = D; dd = (Q[:, ax] - v) * sg; R_ = []; n_ = len(Q)
                    if ax == 1: # keep only the part between X0 and X1 over the top
                        for v2, s2 in ((X0, 1), (X1, -1)):
                            d2 = (Q[:, 0] - v2) * s2; R2 = []; n2 = len(Q)
                            for j in range(n2):
                                A, B_ = Q[j], Q[(j + 1) % n2]; da, db = d2[j], d2[(j + 1) % n2]
                                if da >= 0: R2.append(A)
                                if (da >= 0) != (db >= 0): R2.append(A + (B_ - A) * da / (da - db))
                            Q = np.array(R2) if len(R2) > 2 else np.zeros((0, D.shape[1]))
                            if not len(Q): break
                        if not len(Q): continue
                        dd = (Q[:, ax] - v) * sg; n_ = len(Q)
                    for j in range(n_):
                        A, B_ = Q[j], Q[(j + 1) % n_]; da, db = dd[j], dd[(j + 1) % n_]
                        if da >= 0: R_.append(A)
                        if (da >= 0) != (db >= 0): R_.append(A + (B_ - A) * da / (da - db))
                    if len(R_) >= 3: R_ = np.array(R_); out[-1].append((R_[:, 2:5], R_[:, 5:7], p['lod']))
    return out
