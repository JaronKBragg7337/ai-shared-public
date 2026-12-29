# K: a builder for hard things where every face already knows its place in the light picture. Flat patches in metres, packed by us into one square.
from nat import *
import wl
I4 = np.eye(4)
def TR(x=0, y=0, z=0, a=0, rx=0, ry=0, sc=1.0): return np.array(Matrix.LocRotScale(Vector((x, y, z)), Euler((rx, ry, a)), Vector((sc, sc, sc))))
class K:
    def __init__(s, name, size=2048): s.name = name; s.size = size; s.P = []; s.mats = []; s.T = I4; s.m = 0; s.col = (.5, .5, .5); s.q = 1.0; s.ch = 0; s.cap = 0; s.stack = []
    def mat(s, m, col=None, q=None):
        if m not in s.mats: s.mats.append(m)
        s.m = s.mats.index(m)
        if col is not None: s.col = tuple(col)
        if q is not None: s.q = q
        return s
    def at(s, *a, **k): s.T = (s.stack[-1] if s.stack else I4) @ TR(*a, **k); return s
    def push(s, *a, **k): s.stack.append((s.stack[-1] if s.stack else I4) @ TR(*a, **k)); s.T = s.stack[-1]; return s
    def pop(s): s.stack.pop(); s.T = s.stack[-1] if s.stack else I4; return s
    def patch(s, V, UV, c=None, n=None, smooth=False, loc=None, uvx=None):
        """V (nu,nv,3) and UV (nu,nv,2) in metres. Faces look away from c (one point, or one per row), or along n"""
        V = np.asarray(V, np.float64); nu, nv = V.shape[:2]; UV = np.asarray(UV, np.float64); F = grid(nu, nv); P = V.reshape(-1, 3); a, b, d, e = [P[F[:, i]] for i in range(4)]; N = np.cross(d - a, e - b); fc = (a + b + d + e) / 4
        if n is not None: k = float((N @ np.asarray(n, float)).sum())
        else: cc = np.asarray(c, float); cc = np.repeat((cc[1:] + cc[:-1]) / 2, nv - 1, 0) if cc.ndim == 2 else cc[None]; k = float((N * (fc - cc)).sum())
        if k < 0: F = F[:, ::-1]
        W = P @ s.T[:3, :3].T + s.T[:3, 3]; s.P.append(dict(V=W, F=F, UV=UV.reshape(-1, 2) - UV.reshape(-1, 2).min(0), L=(V if loc is None else np.asarray(loc, float)).reshape(-1, 3), X=None if uvx is None else np.asarray(uvx, float).reshape(-1, 2), m=s.m, col=s.col, q=s.q, sm=smooth, ch=s.ch, cap=s.cap)); return s
    def quad(s, p, n=None, c=None, loc=None, uvx=None):  # p0 p1 p2 p3 around
        p = np.asarray(p, float); w = np.linalg.norm(p[1] - p[0]); h = np.linalg.norm(p[3] - p[0]); w2 = np.linalg.norm(p[2] - p[3]); G4 = lambda a: np.array([[a[0], a[3]], [a[1], a[2]]]); return s.patch(G4(p), [[(0, 0), (0, h)], [(max(w, w2), 0), (max(w, w2), h)]], n=n, c=c, loc=None if loc is None else G4(np.asarray(loc, float)), uvx=None if uvx is None else G4(np.asarray(uvx, float)))
    def box(s, c, d, rot=None, no='', lf=None, caps=True):
        """no: faces left out, like '-z' or '+x-x'. lf: function from box points to what the surface sees as its own place"""
        c = np.asarray(c, float); h = np.asarray(d, float) / 2; R_m = np.array(Euler(rot).to_matrix()) if rot is not None else np.eye(3); ax = int(np.argmax(h)); b, e = [i for i in range(3) if i != ax]; nm = 'xyz'; ring = [(-1, -1), (1, -1), (1, 1), (-1, 1)]; side = ['-' + nm[e], '+' + nm[b], '+' + nm[e], '-' + nm[b]]; k = next((i for i in range(4) if side[i] in no), None); idx = list(range(5))
        if k is not None: idx = [(k + 1 + i) % 4 for i in range(4)]
        pts = [ring[i % 4] for i in idx]; V = np.zeros((len(pts), 2, 3)); 
        for i, (u, v) in enumerate(pts): V[i, :, b] = u * h[b]; V[i, :, e] = v * h[e]
        V[:, 0, ax] = -h[ax]; V[:, 1, ax] = h[ax]; l = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(V[:, 0], axis=0), axis=1))]); UV = np.stack(np.broadcast_arrays(l[:, None], np.array([0, 2 * h[ax]])[None]), -1); Q = V @ R_m.T + c; lo = lambda W: W[..., [ax, b, e]] + np.array([c.sum() * 3.7, 0, 0]) if lf is None else lf(W); s.patch(Q, UV, c=c, loc=lo(V + c))
        if caps:
            for sg in (-1, 1):
                if ('+' if sg > 0 else '-') + nm[ax] in no: continue
                V = np.zeros((2, 2, 3)); V[..., ax] = sg * h[ax]; V[0, :, b] = -h[b]; V[1, :, b] = h[b]; V[:, 0, e] = -h[e]; V[:, 1, e] = h[e]; s.patch(V @ R_m.T + c, np.stack([V[..., b], V[..., e]], -1), c=c, loc=lo(V + c))
        return s
    def tubeP(s, P, r, seg=8, smooth=True):
        P = np.asarray(P, float); V, F, U = tube(P, r, seg); V = V.reshape(len(P), seg + 1, 3); rr = np.broadcast_to(np.asarray(r, float), (len(P),)); l = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]); UV = np.stack(np.broadcast_arrays(l[:, None], np.linspace(0, 1, seg + 1)[None] * math.tau * rr.max()), -1); return s.patch(V, UV, c=P, smooth=smooth)
    def disc(s, c, n, r, r0=0.0, seg=12, loc=None):
        n = Vector(n).normalized(); x = n.cross(Vector((0, 0, 1))); x = (Vector((1, 0, 0)) if x.length < .01 else x).normalized(); y = n.cross(x); a = np.linspace(0, math.tau, seg + 1); D = np.array(x)[None] * np.cos(a)[:, None] + np.array(y)[None] * np.sin(a)[:, None]; V = np.stack([np.asarray(c, float) + D * r0, np.asarray(c, float) + D * r], 1); cs = np.stack([np.cos(a), np.sin(a)], 1); return s.patch(V, np.stack([cs * r0, cs * r], 1), n=np.array(n))
    def tube(s, a, b, r, seg=8, r2=None, caps=True, smooth=True):
        a = np.asarray(a, float); b = np.asarray(b, float); s.tubeP([a, b], [r, r if r2 is None else r2], seg, smooth); d = b - a
        if caps: s.disc(a, -d, r, 0, seg); s.disc(b, d, r if r2 is None else r2, 0, seg)
        return s
    def lathe(s, prof, seg=16, a0=0, a1=math.tau, smooth=True, c=None, inside=False):
        """profile [(r, z)...] turned round z"""
        p = np.asarray(prof, float); a = np.linspace(a0, a1, seg + 1); V = np.stack([p[:, None, 0] * np.cos(a)[None], p[:, None, 0] * np.sin(a)[None], np.repeat(p[:, 1:2], seg + 1, 1)], -1); l = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(p, axis=0), axis=1))]); UV = np.stack(np.broadcast_arrays(l[:, None], (a - a0)[None] * p[:, 0].max()), -1); cc = np.zeros((len(p), 3)); cc[:, 2] = p[:, 1] if c is None else c; k = len(s.P); s.patch(V, UV, c=cc, smooth=smooth)
        if inside: s.P[k]['F'] = s.P[k]['F'][:, ::-1]
        return s
    def beam(s, p, q, h=.3, w=.18, t=.03, up=(0, 0, 1)):  # an I of steel
        p, q = Vector(p), Vector(q); d = q - p; L = d.length; d.normalize(); u = Vector(up); sd = d.cross(u).normalized(); u = sd.cross(d); M4 = np.eye(4); M4[:3, 0] = d; M4[:3, 1] = -sd; M4[:3, 2] = u; M4[:3, 3] = (p + q) / 2; T = s.T; s.T = T @ M4; s.box((0, 0, 0), (L, t, h - 2 * t), no='-z', caps=False); s.box((0, 0, h / 2 - t / 2), (L, w, t)); s.box((0, 0, -h / 2 + t / 2), (L, w, t)); s.T = T; return s
    def mesh_(s, V, F, dirs=True, q=None, cull=None):
        """loose rock: every side gets its own flat chart"""
        V = np.asarray(V, float); W = V @ s.T[:3, :3].T + s.T[:3, 3]; a, b, c = [W[F[:, i]] for i in range(3)]; N = np.cross(b - a, c - a); A = np.linalg.norm(N, axis=1) + 1e-12; N = N / A[:, None]; fc = (a + b + c) / 3; ok = cull(fc, N, W[F]) if cull is not None else np.ones(len(F), bool); D = np.array([(1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0), (0, 0, 1), (0, 0, -1)], float); k = np.argmax(N @ D.T, 1)
        for i in range(6):
            f = F[ok & (k == i)]
            if not len(f): continue
            u, inv = np.unique(f, return_inverse=True); P = W[u]; ax = [j for j in range(3) if j != i // 2]; UV = P[:, ax]; s.P.append(dict(V=P, F=inv.reshape(f.shape), UV=UV - UV.min(0), L=P, X=None, m=s.m, col=s.col, q=q or s.q, sm=True, ch=s.ch, cap=s.cap))
        return s
    def pack(s, pad=2, lo=2.0, hi=600.0):
        R0 = [(p['UV'].max(0) * p['q']) for p in s.P]; R0 = np.array(R0); fl = R0[:, 1] > R0[:, 0]; W = np.where(fl, R0[:, 1], R0[:, 0]); H = np.where(fl, R0[:, 0], R0[:, 1]); SZ = s.size
        def tryit(den):
            w = np.maximum(np.ceil(W * den), 2) + 2 * pad; h = np.maximum(np.ceil(H * den), 2) + 2 * pad
            if w.max() > SZ or (w * h).sum() > SZ * SZ: return None
            o = np.lexsort((-w, -h)); x = y = sh = 0; pos = np.zeros((len(w), 2)); left = []   # shelves; small ones fill the ends of older shelves
            for i in o:
                done = False
                for t in left[-60:]:
                    if t[0] + w[i] <= SZ and h[i] <= t[2]: pos[i] = (t[0], t[1]); t[0] += w[i]; done = True; break
                if done: continue
                if y + h[i] > SZ: return None
                pos[i] = (0, y); left.append([w[i], y, h[i]]); y += h[i]
            return pos, w - 2 * pad, h - 2 * pad
        best = None
        for _ in range(15):
            mid = math.sqrt(lo * hi); r = tryit(mid)
            if r: best = (mid, r); lo = mid
            else: hi = mid
        s.den, (pos, w, h) = best; s.fill = float(((w + 2 * pad) * (h + 2 * pad)).sum() / SZ ** 2)
        for i, p in enumerate(s.P):
            u = p['UV'] / np.maximum(p['UV'].max(0), 1e-6); u = u[:, ::-1] if fl[i] else u; p['BK'] = (pos[i] + pad + u * (w[i], h[i])) / SZ
        return s
    def tris(s, f=lambda p: True): return sum(len(p['F']) * (p['F'].shape[1] - 2) for p in s.P if f(p))
    def out(s, where='NEAR', f=lambda p: True, name=None, bk=True):
        P = [p for p in s.P if f(p)]; V = np.concatenate([p['V'] for p in P]); o = 0; Fs = []; fm = []; sm_ = []
        for p in P: q = p['F']; Fs += (q + o).tolist(); fm += [p['m']] * len(q); sm_ += [p['sm']] * len(q); o += len(p['V'])
        me = bpy.data.meshes.new(name or s.name); me.from_pydata(V.tolist(), [], Fs); li = np.zeros(len(me.loops), np.int32); me.loops.foreach_get('vertex_index', li)
        for nm, key in (('UV', 'X'), ('bk', 'BK')):
            if key == 'BK' and not bk: continue
            u = np.concatenate([(p[key] if p[key] is not None else p['UV']) for p in P]); l = me.uv_layers.new(name=nm); l.data.foreach_set('uv', u[li].astype(np.float32).ravel())
        a = me.attributes.new('loc', 'FLOAT_VECTOR', 'POINT'); a.data.foreach_set('vector', np.concatenate([p['L'] for p in P]).astype(np.float32).ravel()); a = me.attributes.new('col', 'FLOAT_COLOR', 'POINT'); a.data.foreach_set('color', np.concatenate([np.tile(tuple(p['col'][:3]) + (1.0,), (len(p['V']), 1)) for p in P]).astype(np.float32).ravel()); r = np.random.default_rng(4); a = me.attributes.new('r', 'FLOAT', 'POINT'); a.data.foreach_set('value', np.concatenate([np.full(len(p['V']), r.random()) for p in P]).astype(np.float32))
        for m in s.mats: me.materials.append(m)
        me.polygons.foreach_set('material_index', np.array(fm, np.int32)); me.polygons.foreach_set('use_smooth', np.array(sm_, bool)); me.update(); ob = bpy.data.objects.new(name or s.name, me); coll(where).objects.link(ob); return ob

# ---------- surfaces that read the piece's own colour ----------
RUST = ((.055, .022, .012), (.20, .075, .028)); DUSTC = (.36, .26, .17)
def edges(g, r=.02, a=.06, b=.35):
    bv = g.n('ShaderNodeBevel', samples=4); g.put(bv.inputs[0], r); return g.mr(g.sub(1, g.vm('DOT_PRODUCT', bv.outputs[0], g.nor())), a, b)
def m_metal(name, rust=.35, rough=.5, ribs=0, depth=.03, chalk=.3, edge=.6, dirt=.7, wet=0, streak=1.0, tint=1.0, nums=None):
    """painted steel that has stood outside for years. ribs = distance between the folds, along loc.x"""
    def f(g):
        P = g.pos(); L = g.attr('loc', 'Vector'); x, y, z = g.sep(P); lx, ly, lz = g.sep(L); up = g.sep(g.nor())[2]; c0 = g.attr('col', 'Color'); r = g.attr('r'); sp = g.vm('ADD', P, g.vm('SCALE', (37, 11, 23), scale=g.mul(r, .0))); big = g.noise(P, .45, 5, .62); md = g.noise(P, 2.6, 6, .68); fn = g.noise(P, 26, 4, .7); st = g.noise(g.map(P, scale=(3.2, 3.2, .16)), 1.3, 6, .68); st2 = g.noise(g.map(P, scale=(9, 9, .22)), 1.2, 4, .7)
        c = g.vm('SCALE', c0, scale=g.add(.72, g.mul(big, .55))); pale = g.vm('ADD', g.vm('SCALE', c0, scale=.62), (.16, .15, .135)); c = g.mix(g.mul(g.mr(g.add(g.mul(big, .5), g.mul(md, .5)), .40, .66), chalk), c, pale); c = g.mix(g.mul(g.mr(up, .5, .95), chalk), c, pale); c = g.mix(g.mul(g.mr(st, .50, .72), .45 * streak), c, g.vm('SCALE', c0, scale=.34)); h = g.mul(fn, .02)
        if ribs: t = g.m('FRACT', g.m('DIVIDE', lx, ribs)); rb = g.mul(g.mr(t, .06, .20), g.mr(t, .56, .70, 1, 0)); c = g.vm('SCALE', c, scale=g.add(.70, g.mul(rb, .30))); h = g.add(h, g.mul(rb, depth / .02)); seam = g.mr(g.m('ABSOLUTE', g.sub(g.m('FRACT', g.m('DIVIDE', lx, ribs * 4)), .5)), .492, .499); c = g.vm('SCALE', c, scale=g.sub(1, g.mul(seam, .3)))
        if nums:   # a painted number: the UV says where on the wall (0..1 inside it), loc.z says which one
            im = bpy.data.images.load(nums, check_existing=True); im.colorspace_settings.name = 'Non-Color'; u, v, _ = g.sep(g.n('ShaderNodeUVMap', uv_map='UV').outputs[0]); inn = g.mul(g.mul(g.m('GREATER_THAN', u, 0), g.m('LESS_THAN', u, 1)), g.mul(g.m('GREATER_THAN', v, 0), g.m('LESS_THAN', v, 1))); n_ = g.m('ROUND', lz); cx = g.m('MODULO', n_, 8); cy = g.m('FLOOR', g.m('DIVIDE', n_, 8)); t_ = g.n('ShaderNodeTexImage', image=im); g.put(t_.inputs[0], g.com(g.m('DIVIDE', g.add(cx, u), 8), g.sub(1, g.m('DIVIDE', g.add(cy, g.sub(1, v)), 8)), 0)); kk = g.mul(g.mul(g.sep(t_.outputs[0])[0], inn), g.mr(g.add(g.mul(md, .6), g.mul(fn, .4)), .52, .60, 1, 0)); c = g.mix(g.mul(kk, .85), c, g.vm('SCALE', (.56, .54, .48), scale=g.add(.72, g.mul(fn, .4))))
        rk = g.add(g.add(g.mul(md, .48), g.mul(big, .30)), g.add(g.mul(st, .22 * streak), g.mul(fn, .10))); th = .72 - .26 * rust; ra = g.mr(rk, th, th + .06)
        if edge: e = edges(g); ra = g.m('MAXIMUM', ra, g.mul(g.mul(e, g.mr(md, .36, .60)), edge))
        rc = g.mix(g.mr(g.add(g.mul(fn, .6), g.mul(md, .4)), .32, .68), RUST[0], RUST[1]); halo = g.mr(rk, th - .09, th + .02); c = g.mix(g.mul(halo, .45), c, g.mix(.5, c0, (.17, .075, .035))); c = g.mix(ra, c, rc); run = g.mul(g.mr(st2, .56, .70), g.mr(g.noise(P, .9, 3), .48, .62)); c = g.mix(g.mul(run, .5 * rust + .08), c, (.15, .062, .028))
        dz = g.mul(g.mr(g.sub(z, g.mul(g.add(md, g.sub(fn, .5)), .62)), -.16, .40, 1, 0), dirt); dz = g.m('MAXIMUM', dz, g.mul(g.mul(g.mr(up, .6, .95), g.mr(md, .34, .62)), .62 * dirt)); c = g.mix(dz, c, g.vm('SCALE', DUSTC, scale=g.add(.7, g.mul(fn, .6)))); ro = g.mixf(ra, g.add(rough, g.mul(g.sub(md, .5), .3)), .86); ro = g.mixf(dz, ro, .92); h = g.add(h, g.mul(ra, g.add(-.10, g.mul(fn, .22)))); return g.bsdf(col=c, rough=ro, metal=0, spec=.45, normal=g.bump(h, .02, .85))
    return mat(name, f)
def m_bare(name, rough=.42, rust=.2): return mat(name, lambda g: (lambda P: (lambda n, r: g.bsdf(col=g.mix(r, g.vm('SCALE', g.attr('col', 'Color'), scale=g.add(.7, g.mul(n, .6))), (.12, .05, .024)), rough=g.mixf(r, rough, .85), metal=g.mixf(r, .85, 0)))(g.noise(P, 3, 5, .65), g.mr(g.add(g.mul(g.noise(P, 4.5, 7, .74), .7), g.mul(g.noise(P, 21, 5, .75), .3)), .66 - .20 * rust, .86 - .24 * rust)))(g.pos()))
def m_conc(name):
    def f(g): P = g.pos(); a = g.noise(P, .9, 6, .65); b = g.noise(P, 9, 5, .7); st = g.noise(g.map(P, scale=(3, 3, .2)), 1.2, 6, .68); pit = g.mr(g.voro(P, 16, 'F1'), .07, .14, 1, 0); pit = g.mul(pit, g.mr(g.noise(P, 3, 3), .5, .6)); z = g.sep(P)[2]; c = g.vm('SCALE', g.attr('col', 'Color'), scale=g.add(.62, g.add(g.mul(a, .42), g.mul(b, .30)))); c = g.mix(g.mul(g.mr(st, .50, .70), .5), c, (.09, .08, .068)); c = g.vm('SCALE', c, scale=g.sub(1, g.mul(pit, .5))); e = edges(g, .03); c = g.mix(g.mul(g.mul(e, g.mr(a, .4, .6)), .5), c, (.36, .34, .31)); c = g.mix(g.mul(g.mr(g.sub(z, g.mul(a, .5)), -.2, .35, 1, 0), .8), c, DUSTC); return g.bsdf(col=c, rough=.88, spec=.3, normal=g.bump(g.sub(g.mul(b, .5), g.mul(pit, 1.0)), .012, .8))
    return mat(name, f)
def m_wood(name): return mat(name, lambda g: (lambda L, P: (lambda n, m_: g.bsdf(col=g.vm('SCALE', g.mix(n, g.vm('SCALE', g.attr('col', 'Color'), scale=.45), g.attr('col', 'Color')), scale=g.add(.65, g.mul(m_, .7))), rough=.8, normal=g.bump(n, .004, .6)))(g.noise(g.map(L, scale=(1.2, 14, 14)), 1.5, 6, .65), g.noise(P, 1.7, 5, .65)))(g.attr('loc', 'Vector'), g.pos()))
def m_rubber(name): return mat(name, lambda g: (lambda P: g.bsdf(col=g.mix(g.mul(g.mr(g.noise(P, 3, 6, .7), .42, .62), .7), g.attr('col', 'Color'), (.17, .135, .10)), rough=.85, normal=g.bump(g.noise(P, 30, 3, .7), .006, .6)))(g.pos()))
def m_mask(name, png, board, ink, wear=.5, ribs=0, use='UV'):
    """a board with letters drawn by us (white on black png), worn by weather"""
    im = bpy.data.images.load(png); im.colorspace_settings.name = 'Non-Color'
    def ff(g):
        u = g.n('ShaderNodeUVMap', uv_map='UV').outputs[0]; t = g.n('ShaderNodeTexImage', image=im, extension='CLIP'); g.put(t.inputs[0], u); k = g.sep(t.outputs[0])[0]; P = g.pos(); md = g.noise(P, 2.4, 7, .72); fn = g.noise(P, 14, 5, .7); w = g.mr(g.add(g.mul(md, .6), g.mul(fn, .4)), .66 - .14 * wear, .74 - .14 * wear, 1, 0); b = g.attr('col', 'Color') if board is None else g.com(*board); st = g.noise(g.map(P, scale=(3.2, 3.2, .16)), 1.3, 6, .68); b = g.vm('SCALE', b, scale=g.add(.66, g.mul(md, .6))); c = g.mix(g.mul(g.mul(k, w), .92), b, g.vm('SCALE', ink, scale=g.add(.75, g.mul(fn, .4)))); c = g.mix(g.mul(g.mr(st, .55, .74), .6), c, (.12, .055, .03)); c = g.mix(g.mul(g.mr(md, .60, .68), .8), c, (.13, .055, .028)); nm = None
        if ribs: lx = g.sep(g.attr('loc', 'Vector'))[0]; t_ = g.m('FRACT', g.m('DIVIDE', lx, ribs)); rb = g.mul(g.mr(t_, .06, .20), g.mr(t_, .56, .70, 1, 0)); c = g.vm('SCALE', c, scale=g.add(.70, g.mul(rb, .30))); nm = g.bump(rb, .03, .85)
        return g.bsdf(col=c, rough=.6, spec=.4, normal=nm)
    return mat(name, ff)
