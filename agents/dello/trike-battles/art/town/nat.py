# Natural pieces: noise, trunks, limbs, leaves, ferns, palms, grass, litter, rocks, firs, ground sheets. All grown by small rules, all ours.
from wl import *
import wl
R_ = np.random.default_rng
# ---------- noise on arrays ----------
_p = R_(11).permutation(256).astype(np.int64); _p = np.concatenate([_p, _p, _p]); _g3 = R_(12).normal(size=(256, 3)); _g3 /= np.linalg.norm(_g3, axis=1, keepdims=True); _g3 = _g3.astype(np.float32)
def perlin(P, seed=0):
    P = np.asarray(P, np.float32) + seed * 17.31; I = np.floor(P).astype(np.int64); f = P - I; I &= 255; u = f * f * f * (f * (f * 6 - 15) + 10); out = 0
    for dx in (0, 1):
        for dy in (0, 1):
            for dz in (0, 1):
                h = _p[_p[_p[(I[..., 0] + dx) & 255] + ((I[..., 1] + dy) & 255)] + ((I[..., 2] + dz) & 255)]; g = _g3[h]; d = g[..., 0] * (f[..., 0] - dx) + g[..., 1] * (f[..., 1] - dy) + g[..., 2] * (f[..., 2] - dz)
                w = (u[..., 0] if dx else 1 - u[..., 0]) * (u[..., 1] if dy else 1 - u[..., 1]) * (u[..., 2] if dz else 1 - u[..., 2]); out = out + w * d
    return out * 1.6
def fbm(P, scale=1, octs=5, gain=.5, lac=2.03, seed=0, ridged=False):
    P = np.asarray(P, np.float32) * scale; a = 1; s = 0; t = 0
    for o in range(octs): n = perlin(P, seed + o * 3); n = 1 - 2 * np.abs(n) if ridged else n; s = s + a * n; t += a; a *= gain; P = P * lac
    return s / t
def sm(x, a, b): t = np.clip((x - a) / (b - a), 0, 1); return t * t * (3 - 2 * t)
def P2(x, y, z=0): return np.stack([x, y, np.full_like(x, z)], -1)

# ---------- mesh buffer: many little parts into one mesh ----------
class MB:
    def __init__(s): s.V = []; s.F = []; s.U = []; s.A = []; s.M = []; s.n = 0
    def add(s, V, F, U=None, r=0.0, m=0, X=None):
        V = np.asarray(V, np.float32)
        if X is not None: X = np.array(X, np.float32); V = V @ X[:3, :3].T + X[:3, 3]
        s.V.append(V); s.F.append(np.asarray(F, np.int64) + s.n); s.U.append(np.zeros((len(V), 2), np.float32) if U is None else np.asarray(U, np.float32)); s.A.append(np.full(len(V), r, np.float32) if np.isscalar(r) else np.asarray(r, np.float32)); s.M.append(np.full(len(F), m)); s.n += len(V); return s
    def put(s, o, X=None, r=None, m=0):  # another buffer
        V, F, U, A, Mt = o.arr(); return s._raw(V, F, U, A if r is None else (A + r) % 1, Mt + m, X)
    def _raw(s, V, F, U, A, Mt, X): 
        if X is not None: X = np.array(X, np.float32); V = V @ X[:3, :3].T + X[:3, 3]
        s.V.append(V); s.F.append(F + s.n); s.U.append(U); s.A.append(A); s.M.append(Mt); s.n += len(V); return s
    def arr(s): V, F, U, A, Mt = [np.concatenate(q) for q in (s.V, s.F, s.U, s.A, s.M)]; s.V, s.F, s.U, s.A, s.M = [V], [F], [U], [A], [Mt]; return V, F, U, A, Mt
    def obj(s, name, mats, where='FAR', smooth=True): V, F, U, A, Mt = s.arr(); return mesh(name, V, F, mats, where, smooth, uv=U, attrs={'r': ('FLOAT', A)}, fm=Mt)
def X(p=(0, 0, 0), e=(0, 0, 0), s=1.0): return Matrix.LocRotScale(Vector(p), Euler(e), Vector((s, s, s)) if np.isscalar(s) else Vector(s))
def aim(p, d, up=(0, 0, 1), s=1.0, roll=0):
    """x axis goes along d, z near up"""
    d = Vector(d).normalized(); y = Vector(up).cross(d); y = (Vector((0, 1, 0)) if y.length < 1e-3 else y).normalized(); z = d.cross(y); m = Matrix((d, y, z)).transposed(); m = m @ Matrix.Rotation(roll, 3, 'X'); q = (m * s).to_4x4(); q.translation = Vector(p); return q
def grid(nu, nv): i, j = np.meshgrid(np.arange(nu - 1), np.arange(nv - 1), indexing='ij'); a = (i * nv + j).ravel(); return np.stack([a, a + nv, a + nv + 1, a + 1], 1)

# ---------- leaves (along +x, face up +z) ----------
def leaf(L=.12, W=.05, shape='ovate', nu=7, nv=3, fold=.25, curl=.3, twist=0, wave=0, rng=None, stalk=0.0):
    u = np.linspace(0, 1, nu)
    w = {'ovate': np.sin(np.pi * u ** .72) ** .85, 'lance': np.sin(np.pi * u ** .8) ** 1.1, 'blade': (1 - u) ** .55 * (1 - .35 * np.exp(-u * 14)), 'heart': np.clip(1.25 * np.sqrt(np.clip(1 - (1 - np.clip(u * 3.2, 0, 1)) ** 2, 0, 1)) * (1 - u ** 1.7) ** .9, 0, 2), 'round': np.sqrt(np.clip(1 - (2 * u - 1) ** 2, 0, 1)), 'oak': np.sin(np.pi * u ** .8) ** .7 * (1 + .32 * np.sin(u * 26))}[shape]; w = np.maximum(w, .02) * W / 2
    v = np.linspace(-1, 1, nv); a = curl * u ** 1.3; ds = L / (nu - 1); x = np.concatenate([[0], np.cumsum(np.cos((a[1:] + a[:-1]) / 2) * ds)]); z = np.concatenate([[0], -np.cumsum(np.sin((a[1:] + a[:-1]) / 2) * ds)])
    back = (np.abs(v) * W * .28 if shape == 'heart' else np.zeros(nv)); V = np.zeros((nu, nv, 3), np.float32); V[..., 0] = x[:, None] - back[None] * (1 - u[:, None]) ** 2; V[..., 1] = w[:, None] * v[None] * math.cos(fold); V[..., 2] = z[:, None] + np.abs(w[:, None] * v[None]) * math.sin(fold)
    if wave: V[..., 2] += wave * W * np.sin(u[:, None] * 17 + v[None] * 1.5) * np.abs(v[None]) ** 1.5
    if twist: t = twist * u[:, None]; y, zz = V[..., 1].copy(), V[..., 2] - z[:, None]; V[..., 1] = y * np.cos(t) - zz * np.sin(t); V[..., 2] = z[:, None] + y * np.sin(t) + zz * np.cos(t)
    U = np.stack(np.broadcast_arrays(u[:, None], v[None] * .5 + .5), -1); return V.reshape(-1, 3), grid(nu, nv), U.reshape(-1, 2)
def tube(pts, rad, seg=8, uvl=1.0):
    P = np.asarray(pts, np.float64); r = np.broadcast_to(np.asarray(rad, np.float64), (len(P),)); T = np.gradient(P, axis=0); T /= np.linalg.norm(T, axis=1, keepdims=True) + 1e-9; n0 = np.cross(T[0], [0, 0, 1.0]); n0 = np.array([1.0, 0, 0]) if np.linalg.norm(n0) < .05 else n0; Ns = []
    for t in T: n0 = n0 - t * (n0 @ t); n0 = n0 / (np.linalg.norm(n0) + 1e-9); Ns.append(n0)
    N = np.array(Ns); Bn = np.cross(T, N); a = np.linspace(0, math.tau, seg + 1); V = P[:, None] + (N[:, None] * np.cos(a)[None, :, None] + Bn[:, None] * np.sin(a)[None, :, None]) * r[:, None, None]; l = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]); U = np.stack(np.broadcast_arrays(a[None] / math.tau, l[:, None] / uvl), -1); return V.reshape(-1, 3), grid(len(P), seg + 1)[:, ::-1], U.reshape(-1, 2)
def wander(p, d, L, n, wob, rng, lift=0.0):
    p = np.array(p, float); d = np.array(d, float); d /= np.linalg.norm(d); out = [p.copy()]; D = [d.copy()]
    for i in range(n): d = d + rng.normal(0, wob, 3); d[2] += lift; d /= np.linalg.norm(d); p = p + d * L / n; out.append(p.copy()); D.append(d.copy())
    return np.array(out), np.array(D)

# ---------- fern ----------
def frond(rng, L=1.1, W=.36, pairs=24, droop=1.1, lobes=5, lod=0, vtw=.0):
    """one fern frond along +x rising then arching over"""
    b = MB(); n = 16; u = np.linspace(0, 1, n); a = .95 - droop * u ** 1.15 * 1.55; ds = L / (n - 1); x = np.concatenate([[0], np.cumsum(np.cos(a[:-1]) * ds)]); z = np.concatenate([[0], np.cumsum(np.sin(a[:-1]) * ds)]); y = np.cumsum(rng.normal(0, .004 * L, n)); P = np.stack([x, y, z], 1)
    if lod < 2: b.add(*tube(P, np.linspace(.0055, .0012, n) * L, 5 if lod == 0 else 3), r=.1, m=1)
    for i in range(pairs):
        t = .10 + .90 * (i / (pairs - 1)) ** .95; w = math.sin(math.pi * min(t * .86 + .07, 1) ** .62) ** .9 * W * .5 * rng.uniform(.9, 1.08); w = max(w, .012 * L); k = t * (n - 1); j = min(int(k), n - 2); q = P[j] + (P[j + 1] - P[j]) * (k - j); d = P[j + 1] - P[j]; d /= np.linalg.norm(d); up = np.array([-d[2], 0, d[0]])
        for sd in (-1, 1):
            if rng.random() < .03: continue
            dr = np.array([0, sd, 0]) * .93 + d * rng.uniform(.28, .42) - up * rng.uniform(.05, .22); nu = 2 + lobes * 2 if lod == 0 else 4 if lod == 1 else 3; uu = np.linspace(0, 1, nu); pw = w * .30 * (1 - uu) ** .6 * (1 - .2 * np.exp(-uu * 9))
            if lod == 0: pw = pw * (1 + .42 * np.where(np.arange(nu) % 2 == 1, 1, -.8)); 
            pw = np.maximum(pw, .004); V, F, U = leaf(w, 1, 'blade', nu, 3, .18, rng.uniform(.15, .6)); V = V.reshape(nu, 3, 3); V[..., 1] = pw[:, None] * np.array([-1, 0, 1])[None]; V[..., 2] += -np.abs(V[..., 1]) * .15; b.add(V.reshape(-1, 3), F, U, rng.uniform(0, 1) * .25 + t * .3, 0, aim(q, dr, up))
    return b
def fern(rng, n=11, L=1.1, lod=0, **k):
    b = MB()
    for i in range(n): a = i * 2.39996 + rng.uniform(-.3, .3); f = i / n; b.put(frond(rng, L * rng.uniform(.7, 1.1) * (1 - .35 * f), pairs=(26, 16, 11)[lod], droop=rng.uniform(.75, 1.15) * (1 - .5 * f), lod=lod, **k), X((math.cos(a) * .03, math.sin(a) * .03, 0), (rng.uniform(-.15, .15), -f * .45, a)), r=rng.uniform(0, .3))
    return b
# ---------- palms and cycads: long leaflets on a strong rib ----------
def palmfrond(rng, L=2.6, leaflet=.55, pairs=34, droop=.9, w=.038, vee=.5, start=.18, nu=5):
    b = MB(); n = 14; u = np.linspace(0, 1, n); a = 1.05 - droop * 1.5 * u ** 1.3; ds = L / (n - 1); P = np.stack([np.concatenate([[0], np.cumsum(np.cos(a[:-1]) * ds)]), np.cumsum(rng.normal(0, .006 * L, n)), np.concatenate([[0], np.cumsum(np.sin(a[:-1]) * ds)])], 1); b.add(*tube(P, np.linspace(.013, .002, n) * L, 5), r=.2, m=1)
    for i in range(pairs):
        t = start + (1 - start) * i / (pairs - 1); l = leaflet * math.sin(math.pi * min(.18 + t * .78, 1)) ** .7 * rng.uniform(.88, 1.1); k = t * (n - 1); j = min(int(k), n - 2); q = P[j] + (P[j + 1] - P[j]) * (k - j); d = P[j + 1] - P[j]; d /= np.linalg.norm(d); up = np.array([-d[2], 0, d[0]])
        for sd in (-1, 1): dr = np.array([0, sd, 0]) + d * (.45 + t * .7) + up * (vee * rng.uniform(.5, 1.2) - .1); b.add(*leaf(l, w, 'lance', nu, 3, .5, rng.uniform(.3, 1.1)), r=rng.uniform(0, .5), m=0, X=aim(q, dr, up))
    return b
def palm(rng, n=14, L=2.6, h=.4, r=.12, **k):
    b = MB(); P, D = wander((0, 0, -.1), (rng.normal(0, .05), rng.normal(0, .05), 1), h + .1, 8, .03, rng); b.add(*tube(P, r * (1 + .12 * np.sin(np.arange(9) * 2.3)), 9, 1), r=.5, m=2); c = P[-1]
    for i in range(n): a = i * 2.39996 + rng.uniform(-.2, .2); f = i / n; b.put(palmfrond(rng, L * rng.uniform(.8, 1.08), droop=rng.uniform(.75, 1.15) * (1.25 - .75 * f), **k), X(c, (rng.uniform(-.2, .2), .45 - f * .95, a)), r=rng.uniform(0, .4))
    return b
def treefern(rng, h=4.5, n=16, L=2.4, r=.13, lod=0):
    b = MB(); P, D = wander((0, 0, -.2), (rng.normal(0, .08), rng.normal(0, .08), 1), h + .2, 12, .035, rng); b.add(*tube(P, r * np.linspace(1.5, .8, 13) * (1 + rng.uniform(-.1, .1, 13)), 10, 1), r=.5, m=2); c = P[-1]
    for i in range(n): a = i * 2.39996 + rng.uniform(-.2, .2); f = i / n; b.put(frond(rng, L * rng.uniform(.8, 1.08), W=.8 * L / 2.4, pairs=(44, 26, 15)[lod], droop=rng.uniform(.8, 1.1) * (1.15 - .5 * f), lobes=9, lod=lod), X(c, (rng.uniform(-.15, .15), .38 - f * .8, a)), r=rng.uniform(0, .3))
    for i in range(5): a = rng.uniform(0, 6.28); b.put(frond(rng, L * .7, W=.4, pairs=16, droop=.4, lod=1), X(c - np.array([0, 0, .15]), (0, 1.9, a)), r=.9)
    return b
# ---------- big-leaf plants ----------
def bigleaf(rng, n=9, H=1.2, L=.55, W=.4, shape='heart', spread=.9):
    b = MB()
    for i in range(n):
        a = i * 2.39996 + rng.uniform(-.4, .4); f = rng.uniform(.55, 1.05) * (1 - .3 * i / n); el = 1.35 - spread * rng.uniform(.25, 1); m = 7; u = np.linspace(0, 1, m); h = H * f; P = np.stack([np.cos(el) * h * u ** 1.4, np.zeros(m), h * u * np.sin(el) - .12 * h * u ** 3], 1); R = Matrix.Rotation(a, 4, 'Z'); b.add(*tube(P, np.linspace(.014, .006, m) * (.6 + H * .5), 5), r=.3, m=1, X=R)
        t = R @ Vector(P[-1]); d = R @ Vector((1, rng.uniform(-.3, .3), rng.uniform(-.75, .05))); q = L * rng.uniform(.65, 1.1) * f; b.add(*leaf(q, q * W / L, shape, 11, 7, rng.uniform(.1, .35), rng.uniform(.2, .9), rng.uniform(-.3, .3), .05), r=rng.uniform(0, 1), m=0, X=aim(t, d, (rng.uniform(-.25, .25), rng.uniform(-.25, .25), 1)))
    return b
def sprig(rng, n=16, L=.8, ll=.13, lw=.055, shape='ovate', nu=5, spread=1.0, droop=-.03):
    """a leafy twig along +x"""
    b = MB(); P, D = wander((0, 0, 0), (1, 0, .1), L, 6, .10, rng, droop); b.add(*tube(P, np.linspace(.008, .002, 7) * L, 4), r=.2, m=1)
    for i in range(n):
        t = .12 + .88 * i / (n - 1); k = t * 6; j = min(int(k), 5); q = P[j] + (P[j + 1] - P[j]) * (k - j); sd = 1 if i % 2 else -1; dr = D[j] * rng.uniform(.4, .9) + np.array([0, sd * rng.uniform(.6, 1.1) * spread, rng.uniform(-.5, .35)]); s = rng.uniform(.6, 1.15); b.add(*leaf(ll * s, lw * s, shape, nu, 3, rng.uniform(.1, .5), rng.uniform(.1, .9), rng.uniform(-.4, .4)), r=rng.uniform(0, 1), m=0, X=aim(q, dr, (rng.uniform(-.5, .5), rng.uniform(-.5, .5), 1)))
    return b
def cluster(rng, k=6, **kw):
    b = MB()
    for i in range(k): a = rng.uniform(0, 6.28); b.put(sprig(rng, **kw), X(rng.normal(0, .12, 3), (rng.uniform(-1, 1), rng.uniform(-.7, .5), a)), r=rng.uniform(0, 1))
    return b
def shrub(rng, H=1.6, k=9, tw=5, ll=.12, lw=.05, shape='ovate', nl=12):
    b = MB()
    for i in range(k):
        a = i * 2.4 + rng.uniform(-.4, .4); P, D = wander((0, 0, 0), (math.cos(a) * .5, math.sin(a) * .5, 1), H * rng.uniform(.6, 1.05), 7, .09, rng, .0); b.add(*tube(P, np.linspace(.013, .003, 8) * H, 5), r=.4, m=1)
        for j in range(tw): q = 2 + int(rng.integers(0, 6)); d = D[q] + rng.normal(0, .8, 3); b.put(sprig(rng, nl, .42 * H * rng.uniform(.6, 1.1), ll, lw, shape, 4), aim(P[q], d), r=rng.uniform(0, 1))
    return b
def tuft(rng, n=60, H=.4, w=.006, spread=.5, lean=1.0, base=.05, nu=5):
    b = MB()
    for i in range(n):
        a = rng.uniform(0, 6.28); h = H * rng.uniform(.4, 1.1); q = base * math.sqrt(rng.random()); t = rng.uniform(0, 1) ** .7 * spread; d = (math.cos(a) * math.sin(t), math.sin(a) * math.sin(t), math.cos(t)); V, F, U = leaf(h, w * rng.uniform(.7, 1.3), 'blade', nu, 2, 0, lean * rng.uniform(.3, 1.6)); b.add(V, F, U, rng.uniform(0, 1), 0, aim((math.cos(a) * q, math.sin(a) * q, -.01), d, (math.cos(a), math.sin(a), .01)))
    return b
def litterpatch(rng, n=140, size=1.1, shapes=('ovate', 'lance', 'oak'), L=(.05, .13), flatz=.02, twigs=5, big=.0):
    b = MB()
    for i in range(n):
        x, y = rng.normal(0, size * .36, 2); l = rng.uniform(*L) * (2.2 if rng.random() < big else 1); w = l * rng.uniform(.3, .55); b.add(*leaf(l, w, shapes[rng.integers(len(shapes))], 6, 3, rng.uniform(-.2, .7), rng.uniform(-.9, 1.3), rng.uniform(-.8, .8)), r=rng.random(), m=0, X=X((x, y, .004 + flatz * rng.random()), (rng.normal(0, .28), rng.normal(0, .28), rng.uniform(0, 6.28))))
    for i in range(twigs): x, y = rng.normal(0, size * .4, 2); a = rng.uniform(0, 6.28); P, D = wander((x, y, .012), (math.cos(a), math.sin(a), 0), rng.uniform(.1, .55), 5, .12, rng); P[:, 2] = np.clip(P[:, 2], .004, .03); b.add(*tube(P, np.linspace(1, .5, 6) * rng.uniform(.002, .007), 5), r=rng.random(), m=1)
    return b
# ---------- trunks and limbs ----------
def trunk(rng, R=.9, H=26, butt=6, bh=3.2, bl=2.2, nth=200, nz=120, lean=.03, zpow=1.7, twist=.25, lump=.06, fin=.075, flare=.16):
    """old rainforest trunk with fins at the foot. uv: around, up"""
    th = np.linspace(0, math.tau, nth + 1); z = np.linspace(0, 1, nz) ** zpow * (H + .35) - .35; T, Z = np.meshgrid(th, z); r = R * (1 - .38 * (np.maximum(Z, 0) / H) ** .9) * (1 + flare * np.exp(-np.maximum(Z, 0) / 1.1)); a0 = rng.uniform(0, 6.28); ends = []
    for k in range(butt):
        a = a0 + k * math.tau / butt + rng.uniform(-.28, .28); h = bh * rng.uniform(.65, 1.25); l = bl * rng.uniform(.6, 1.2); zz = np.maximum(Z, 0) / h; at = a + twist * zz * rng.uniform(-1, 1); d = np.angle(np.exp(1j * (T - at))); amp = l * np.clip(1 - zz, 0, 1) ** 1.9; wd = fin * (1 + 2.2 * np.clip(zz, 0, 1)); r = r + amp * np.exp(-(np.abs(d) / wd) ** 1.35); ends.append((a, R * 1.35 + l))
    P = np.stack([np.cos(T) * R, np.sin(T) * R, Z * .35], -1); r = r * (1 + lump * fbm(P, 1.1 / R, 4, seed=int(rng.integers(99))) + .018 * fbm(P * np.array([1, 1, .3]), 7 / R, 3, seed=5)); lx, ly = rng.normal(0, lean, 2); w = Z / H; V = np.stack([np.cos(T) * r + lx * Z + .35 * np.sin(w * 3 + a0) * w, np.sin(T) * r + ly * Z + .35 * np.cos(w * 2.6 + a0) * w, Z], -1); U = np.stack([T / math.tau, (Z + .35) / (H + .35)], -1); top = V[-1].mean(0); return (V.reshape(-1, 3), grid(nz, nth + 1)[:, ::-1], U.reshape(-1, 2)), ends, top
def groot(rng, p, a, L=5, r=.16, n=26, seg=8):
    """a root that snakes away over the ground, half sunk"""
    P = [np.array([p[0], p[1], p[2]], float)]; q = a
    for i in range(n): q += rng.normal(0, .17); P.append(P[-1] + np.array([math.cos(q), math.sin(q), 0]) * L / n)
    P = np.array(P); u = np.linspace(0, 1, n + 1); rr = r * (1 - u) ** .8 * (1 + .12 * np.sin(u * 40 + a)) + .006; P[:, 2] = p[2] * (1 - sm(u, 0, .25)) + rr * (.35 + .35 * np.sin(u * 13 + a)) - u ** 3 * .1; return tube(P, rr, seg, 1.0)
def limbs(b, p, d, L, r, rng, lev=3, wob=.12, lift=.0, seg=(9, 6, 4, 3), kids=(6, 5, 4), split=.62, m=0, tips=None, spread=.9, first=.35, flat_=.0):
    """a limb that forks lev times; tips gets (point, direction, size)"""
    n = 9 if lev >= 2 else 5; P, D = wander(p, d, L, n, wob, rng, lift); b.add(*tube(P, r * np.linspace(1, .32, n + 1), seg[min(3, max(0, 3 - lev))], 1.0), r=rng.random(), m=m)
    if lev == 0: tips.append((P[-1], D[-1], L)); tips.append((P[n // 2], D[n // 2], L)); return
    for i in range(kids[min(len(kids) - 1, 3 - lev if lev < 3 else 0)]):
        t = first + (1 - first) * (i + rng.uniform(.1, .9)) / kids[min(len(kids) - 1, 3 - lev if lev < 3 else 0)]; k = min(int(t * n), n - 1); a = np.cross(D[k], rng.normal(size=3)); a /= np.linalg.norm(a) + 1e-9; d2 = D[k] * (1 - spread * .5) + a * spread * rng.uniform(.6, 1.1); d2[2] = d2[2] * (1 - flat_) + .08; limbs(b, P[k + 1], d2, L * split * rng.uniform(.7, 1.15) * (1.1 - .4 * t), r * (1 - .68 * t) * .62, rng, lev - 1, wob * 1.15, lift, seg, kids, split, m, tips, spread, .3, flat_)
    limbs(b, P[-1], D[-1], L * split * .8, r * .33, rng, lev - 1, wob, lift, seg, kids, split, m, tips, spread, .3, flat_)
def hang(p, q, sag, n=26, rng=None, wob=.05):
    u = np.linspace(0, 1, n)[:, None]; P = np.asarray(p) * (1 - u) + np.asarray(q) * u; P[:, 2] -= (sag * 4 * u * (1 - u))[:, 0]; return P + (np.cumsum(rng.normal(0, wob, (n, 3)), 0) * np.sin(np.pi * u) if rng is not None else 0)
# ---------- rocks ----------
def ico(n):
    import bmesh; bm = bmesh.new(); bmesh.ops.create_icosphere(bm, subdivisions=n, radius=1); V = np.array([v.co for v in bm.verts], np.float32); F = np.array([[v.index for v in f.verts] for f in bm.faces]); bm.free(); return V, F
_ico = {}
def rock(rng, sub=5, sq=(1, .8, .6), rough=.35, cuts=9, soft=.03, layered=0):
    if sub not in _ico: _ico[sub] = ico(sub)
    V, F = _ico[sub]; V = V.copy(); s = int(rng.integers(500)); r = np.ones(len(V)); D = V.copy()
    for i in range(cuts): n = rng.normal(size=3); n /= np.linalg.norm(n); c = rng.uniform(.55, .92); q = c / np.maximum(D @ n, 1e-3); q = np.where(D @ n > .02, q, 9); r = -np.log(np.exp(-np.minimum(r, 9) / soft) + np.exp(-np.minimum(q, 9) / soft)) * soft
    r = r * (1 + rough * .5 * fbm(D, 1.3, 4, seed=s) + rough * .22 * fbm(D, 5, 4, seed=s + 9, ridged=True)); V = D * r[:, None] * np.array(sq)
    if layered: z = V[:, 2]; k = 1 + layered * (fbm(np.stack([z * 0, z * 0, z], 1), 9, 3, seed=s)); V[:, :2] *= k[:, None]
    return V, F
def rockobj(name, rng, m, where='FAR', **k): V, F = rock(rng, **k); return mesh(name, V, F, m, where, True)
# ---------- fir: whorls of drooping boughs, every bough carries needle sprays ----------
def spray(rng, L=.5, n=90, nl=.022, w=.0022, twigs=7, snow=0.0):
    """a flat fan of needled twigs along +x"""
    b = MB(); tw = [((0, 0, 0), (1, 0, 0), L)] + [((L * (.12 + .75 * i / twigs), 0, 0), (1, (1 if i % 2 else -1) * 1.05, -.05), L * .5 * (1 - .75 * i / twigs)) for i in range(twigs)]
    for p, d, l in tw:
        d = np.array(d) / np.linalg.norm(d); P = np.array(p) + d * np.linspace(0, l, 4)[:, None]; P[:, 2] -= .15 * (P[:, 0] / L) ** 2 * L * .5; b.add(*tube(P, np.linspace(.0035, .0014, 4), 3), r=.3, m=1); k = max(6, int(n * l / L)); t = rng.uniform(0, 1, k); a = rng.uniform(0, math.tau, k); s = np.cross(d, [0, 0, 1.0]); up = np.cross(s, d); o = np.array(p) + d * (t * l)[:, None]; o[:, 2] -= .15 * (o[:, 0] / L) ** 2 * L * .5
        nd = d * .75 + s * np.cos(a)[:, None] + up * (np.sin(a) * .65 + .12)[:, None]; nd /= np.linalg.norm(nd, axis=1, keepdims=True); q = nl * rng.uniform(.7, 1.15, k)[:, None]; sd = np.cross(nd, up + d * .3); sd /= np.linalg.norm(sd, axis=1, keepdims=True); V = np.stack([o - sd * w / 2, o + sd * w / 2, o + nd * q + sd * w * .2, o + nd * q - sd * w * .2], 1).reshape(-1, 3); F = np.arange(4 * k).reshape(-1, 4); b.add(V, F, np.tile([[0, 0], [0, 1], [1, 1], [1, 0]], (k, 1)), np.repeat(rng.random(k), 4), 0)
    if snow: 
        V, F, U = leaf(L * .92, L * .5, 'ovate', 9, 7, 0, .2); V = V.reshape(9, 7, 3); h = snow * (1 - np.linspace(-1, 1, 7) ** 2)[None] * np.sin(np.linspace(.12, .95, 9) * math.pi)[:, None]; V[..., 2] += .012 + h * rng.uniform(.6, 1.2, (9, 7)); V[..., :2] += rng.normal(0, .02 * L, (9, 7, 2)); b.add(V.reshape(-1, 3), F, U, .5, 2)
    return b
def firpoints(rng, H=18, R=3.6, base=.08, whorl=.42, dens=1.0, step=.28, seg=4):
    """trunk + boughs in b, spray points out: P, euler, size"""
    b = MB(); lx, ly, bx = rng.normal(0, .012, 3); T = np.array([[lx * z + bx * z * z / H, ly * z, z] for z in np.linspace(-.3, H, 12)]); b.add(*tube(T, H * .0125 * np.linspace(1.25, .06, 12), 9, 1), r=.4, m=1); P = []; E = []; S = []; z = H * base; k = 0
    while z < H * .985:
        f = (z / H - base) / (1 - base); L0 = R * (1 - f) ** .82 * (.35 + .65 * sm(np.array(f), -.05, .12)) + .12; n = int(rng.integers(5, 9)); a0 = rng.uniform(0, 6.28); L0 = L0 * (1 + .28 * math.sin(z * 1.7 + bx * 900) * (1 - f) + rng.normal(0, .08))
        for i in range(n):
            L = L0 * rng.uniform(.62, 1.12); a = a0 + i * math.tau / n + rng.uniform(-.25, .25); e0 = .45 * f - .10 + rng.normal(0, .07); m = max(4 if seg > 3 else 2, int(L / step)); u = np.linspace(0, 1, m + 1); x = L * u; zz = z + math.tan(e0) * x - .16 * L * np.sin(u * math.pi * .72) * (1 - f) + .10 * L * u ** 3; Q = np.stack([np.cos(a) * x, np.sin(a) * x, zz], 1); b.add(*tube(Q, np.linspace(.013, .003, m + 1) * L ** .7, seg), r=.4, m=1)
            for j in range(1, m + 1):
                if u[j] < .16 and rng.random() < .8: continue
                for sd in ((-1, 0, 1) if j == m else (-1, 1)):
                    if rng.random() > dens: continue
                    d = Q[j] - Q[j - 1]; el = math.atan2(d[2], math.hypot(d[0], d[1])); P.append(Q[j]); E.append((rng.normal(0, .25), -el + .22 * abs(sd) + rng.normal(0, .12), a + sd * rng.uniform(.5, .95))); S.append((.42 + .95 * (1 - u[j]) * min(L / 2.2, 1)) * rng.uniform(.75, 1.2) * (1 - .62 * f ** 2.2))
        z += whorl * (1.15 - .55 * f) * rng.uniform(.7, 1.3); k += 1
    return b, np.array(P), np.array(E), np.array(S)

# ---------- surfaces ----------
def m_leaf(name, c1, c2, rough=.42, trans=.35, veins=9, wet=0.0, spots=.25, back=None, hue=.03, sat=.25, val=.35, light=None):
    def f(g):
        r = g.attr('r'); i = g.rnd(); x, y, _ = g.sep(g.uv()); v = g.m('ABSOLUTE', g.sub(y, .5)); c = g.mix(r, c1, c2); c = g.hsv(c, g.add(.5 - hue, g.mul(i, 2 * hue)), g.add(1 - sat, g.mul(g.m('FRACT', g.mul(i, 7.3)), 2 * sat)), g.add(1 - val, g.mul(g.m('FRACT', g.mul(i, 13.7)), 2 * val))); H = 0
        if veins: q = g.m('ABSOLUTE', g.sub(g.m('FRACT', g.sub(g.mul(x, veins), g.mul(v, 5))), .5)); vv = g.m('MAXIMUM', g.mr(q, .36, .5), g.mr(v, .0, .035, 1, 0)); c = g.mix(g.mul(vv, .28), c, tuple(min(1, a * 1.9 + .02) for a in c1)); H = vv
        if spots: n = g.noise(g.vm('ADD', g.obj(), g.vm('SCALE', (31, 17, 9), scale=i)), 9, 4, .7); c = g.mix(g.mul(g.mr(n, .58, .74), spots), c, (.16, .13, .03))
        bf = g.n('ShaderNodeNewGeometry').outputs['Backfacing']; c = g.mix(g.mul(bf, .35), c, tuple(a * .7 + .05 for a in (back or c1))); nm = g.bump(H, .002, .35) if veins else None; s = g.bsdf(col=c, rough=g.add(rough, g.mul(g.sub(r, .5), .16)), spec=.5, normal=nm, coat=wet, coatr=.12)
        if trans: t = g.n('ShaderNodeBsdfTranslucent'); g.put(t.inputs[0], g.mix(.55, c, light or tuple(min(1, a * b) for a, b in zip(c2, (2.2, 1.9, .7))))); s = g.mixs(trans, s, t.outputs[0])
        return s
    return mat(name, f)
def m_bark(name, c1=(.055, .045, .035), c2=(.20, .175, .145), moss=(.035, .06, .012), mossy=.5, scale=1.0, wet=.3, uvs=False, vert=.22, lichen=.35, low=5.0, groove=.03):
    def f(g):
        P = g.pos(); x, y, z = g.sep(P); q = g.map(P, scale=(scale, scale, scale * vert)); a = g.noise(q, 5.5, 7, .62, dist=.35); rg = g.noise(q, 9, 5, .6, kind='RIDGED_MULTIFRACTAL'); fine = g.noise(P, 60 * scale, 4, .7); big = g.noise(P, .55, 4, .6); c = g.mix(g.mr(a, .3, .72), c1, c2); c = g.mix(g.mul(g.mr(rg, .9, 1.7), .55), c, tuple(k * .45 for k in c1)); c = g.mix(g.mul(fine, .3), c, tuple(k * .6 for k in c2)); st = g.noise(g.map(P, scale=(1.6, 1.6, .06)), 1.6, 4, .6); c = g.mix(g.mul(g.mr(st, .52, .72), .55 * wet + .15), c, tuple(k * .35 for k in c1))
        if lichen: L = g.mul(g.mr(g.noise(P, 2.6, 6, .7), .58, .68), g.mr(big, .4, .7)); c = g.mix(g.mul(L, lichen), c, (.30, .32, .25))
        up = g.sep(g.nor())[2]; mk = g.add(g.add(g.mul(g.sub(g.noise(P, 1.3, 6, .68), .5), 2.0), g.mul(up, .9)), g.add(g.mr(z, 0, low, .42, -.35), mossy - .55)); mk = g.mr(mk, .05, .5); mt = g.noise(P, 90, 3, .8); mc = g.mix(g.mr(g.noise(P, 5, 5, .75), .3, .7), moss, tuple(k * 2.1 for k in moss)); mc = g.mix(g.mul(g.mr(g.noise(P, 2.1, 5, .7), .5, .7), .6), mc, (moss[0] * 2.4, moss[1] * 1.25, moss[2])); mc = g.mix(g.mul(mt, .6), mc, tuple(k * .3 for k in moss)); mk = g.mul(mk, g.mr(g.noise(P, 6, 6, .75), .33, .5)); c = g.mix(mk, c, mc); h = g.add(g.add(g.mul(a, 1.2), g.mul(rg, .5)), g.mul(fine, .10)); h = g.mixf(mk, h, g.add(1.2, g.mul(mt, .55))); ro = g.mixf(mk, g.sub(.85, g.mul(g.mr(st, .45, .7), .5 * wet)), .95); return g.bsdf(col=c, rough=ro, spec=.4, normal=g.bump(h, groove / scale, .9), sheen=g.mul(mk, .3))
    return mat(name, f)
def m_plain(name, c1, c2, rough=.8, scale=8, bump=.002):
    def f(g): n = g.noise(g.obj(), scale, 5, .65); r = g.attr('r'); return g.bsdf(col=g.hsv(g.mix(g.mul(g.add(n, r), .5), c1, c2), .5, 1, g.add(.75, g.mul(g.rnd(), .5))), rough=rough, normal=g.bump(n, bump, .7))
    return mat(name, f)
def m_litter(name, cols, rough=.6, wet=.3, trans=.12):
    def f(g):
        r = g.m('FRACT', g.add(g.mul(g.attr('r'), 3.7), g.mul(g.rnd(), 5.1))); n = len(cols); c = g.ramp(r, [(i / n, k) for i, k in enumerate(cols)], 'CONSTANT'); x, y, _ = g.sep(g.uv()); v = g.m('ABSOLUTE', g.sub(y, .5)); q = g.m('ABSOLUTE', g.sub(g.m('FRACT', g.sub(g.mul(x, 7), g.mul(v, 4))), .5)); vv = g.m('MAXIMUM', g.mr(q, .4, .5), g.mr(v, 0, .04, 1, 0)); no = g.noise(g.obj(), 40, 4, .7); c = g.mix(g.mul(vv, .3), c, (.02, .014, .008)); c = g.vm('SCALE', c, scale=g.add(.55, g.mul(no, .9))); s = g.bsdf(col=c, rough=g.add(rough - .15, g.mul(no, .3)), spec=.5, coat=wet, coatr=.15, normal=g.bump(vv, .001, .4)); t = g.n('ShaderNodeBsdfTranslucent'); g.put(t.inputs[0], c); return g.mixs(trans, s, t.outputs[0])
    return mat(name, f)
def m_rock(name, c1=(.10, .095, .09), c2=(.30, .285, .265), moss=None, mossy=.0, wet=0.0, scale=1.0, layers=0.0, dust=None, ld=(.03, .15, 1), snow=0.0, lich=.3):
    def f(g):
        P = g.pos(); a = g.noise(P, 1.1 * scale, 7, .62); b = g.noise(P, 7 * scale, 6, .7); cr = g.voro(g.vm('ADD', P, g.vm('SCALE', g.noise(P, 1.5 * scale, 4, .6, out=1), scale=.6 / scale)), .9 * scale, 'DISTANCE_TO_EDGE'); ck = g.mul(g.mr(cr, 0, .016, 1, 0), g.mr(g.noise(P, .7 * scale, 3), .38, .55)); c = g.mix(g.mr(g.add(g.mul(a, .65), g.mul(b, .35)), .32, .68), c1, c2); up = g.sep(g.nor())[2]; h = g.add(g.mul(a, 1.0), g.mul(b, .35))
        if layers: q = g.vm('ADD', P, g.vm('SCALE', g.noise(P, .35 * scale, 4, .6, out=1), scale=.5 / scale)); l = g.noise(g.map(q, rot=(.08, .05, 0), scale=ld), 9 * scale, 5, .65); c = g.mix(g.mul(g.mr(l, .4, .62), layers), c, tuple(k * .55 for k in c1)); h = g.add(h, g.mul(l, 1.4 * layers))
        c = g.mix(g.mul(ck, .7), c, tuple(k * .3 for k in c1)); h = g.sub(h, g.mul(ck, .5))
        if lich: L = g.mr(g.voro(g.vm('ADD', P, g.vm('SCALE', g.noise(P, 6 * scale, 3, .6, out=1), scale=.12 / scale)), 3.2 * scale, 'F1'), .16, .24, 1, 0); L = g.mul(L, g.mr(g.noise(P, .8 * scale, 3), .5, .62)); c = g.mix(g.mul(L, lich), c, (.36, .36, .30))
        if dust: c = g.mix(g.mul(g.mr(up, .45, .95), .75), c, dust)
        ro = .8
        if wet: ro = g.mixf(g.mr(a, .35, .65), .75, .75 - .55 * wet); c = g.vm('SCALE', c, scale=1 - .45 * wet)
        if moss: mk = g.mr(g.add(g.mul(up, .8), g.add(g.mul(g.sub(g.noise(P, 2.2, 6, .7), .5), 2.2), mossy - .5)), .25, .55); mt = g.noise(P, 90, 3, .8); mc = g.mix(g.noise(P, 7, 4, .7), moss, tuple(k * 2.3 for k in moss)); c = g.mix(mk, c, g.mix(g.mul(mt, .5), mc, tuple(k * .4 for k in moss))); h = g.mixf(mk, h, g.add(1.0, g.mul(mt, .3))); ro = g.mixf(mk, ro, .95) if hasattr(ro, 'is_output') else ro
        if snow: sk = g.mr(g.add(up, g.mul(g.sub(g.noise(P, 3, 5, .6), .5), .7)), .55, .7); c = g.mix(g.mul(sk, snow), c, (.82, .85, .9)); h = g.mixf(sk, h, 1.3)
        return g.bsdf(col=c, rough=ro, spec=.45, normal=g.bump(h, .05 / scale, .9))
    return mat(name, f)
# ---------- ground ----------
def sheet(name, m, h=None, rmax=900, nth=720, rings=None, where='GROUND', attrs=None, r0=.6):
    """round sheet: h(x, y, r) -> height, forced flat inside 13 m and within 0.12 m to 30 m"""
    r = rings if rings is not None else np.concatenate([np.linspace(r0, 13, 14), np.linspace(13.4, 45, 90), 45 * (rmax / 45) ** np.linspace(.004, 1, 230)]); t = np.linspace(0, math.tau, nth + 1)[:-1]; Rr, T = np.meshgrid(r, t, indexing='ij'); x, y = np.sin(T) * Rr, np.cos(T) * Rr; z = np.zeros_like(x) if h is None else h(x, y, Rr); lim = .11 * sm(Rr, 13, 18); z = np.where(Rr < 30, np.clip(z, -lim, lim), lim * np.tanh(z / np.maximum(lim, 1e-6)) * (1 - sm(Rr, 30, 42)) + z * sm(Rr, 30, 42)); n = len(t); V = np.concatenate([[[0, 0, 0]], np.stack([x, y, z], -1).reshape(-1, 3)]); i, j = np.meshgrid(np.arange(len(r) - 1), np.arange(n), indexing='ij'); a = 1 + (i * n + j).ravel(); b = 1 + (i * n + (j + 1) % n).ravel(); F = np.stack([a, b, b + n, a + n], 1); o = mesh(name, V, F, m, where, True); tri = mesh(name + 'c', np.concatenate([[[0, 0, 0]], V[1:n + 1]]), [(0, 1 + (k + 1) % n, 1 + k) for k in range(n)], m, where, True); o['fn'] = 1; return o, h
def height_at(h, x, y):
    Rr = np.hypot(x, y); z = h(x, y, Rr) if h else np.zeros_like(x); lim = .11 * sm(Rr, 13, 18); return np.where(Rr < 30, np.clip(z, -lim, lim), lim * np.tanh(z / np.maximum(lim, 1e-6)) * (1 - sm(Rr, 30, 42)) + z * sm(Rr, 30, 42))
def ringpts(rng, n, r0, r1, pw=1.0):
    """n points between two radii; pw 1 = even over area, >1 = more near the inside"""
    u = rng.random(n); r = np.sqrt(r0 * r0 + u ** pw * (r1 * r1 - r0 * r0)); a = rng.uniform(0, math.tau, n); return np.sin(a) * r, np.cos(a) * r
def nearfir(rng, h, snow=0.0, whorl=.36, step=.42):
    """a small fir light enough for the page: about 5,000 triangles. materials: needle, bark, snow"""
    b, P, E, S = firpoints(rng, h, h * .27, .03, whorl, .95, step, 3); fans = []
    for k in range(5):
        f = MB(); n = 13; t = np.concatenate([np.linspace(.05, .95, n - 2), [1, 1]]); a = np.where(np.arange(n) % 2 == 1, 1, -1) * rng.uniform(.55, 1.0, n); a[-1] = .12; a[-2] = -.12; l = .30 * (1 - .55 * t) * rng.uniform(.8, 1.2, n)
        o = np.stack([t * .46, 0 * t, -.05 * t ** 2], 1); d = np.stack([np.cos(a), np.sin(a), rng.uniform(-.28, .18, n)], 1); sd = np.stack([-np.sin(a), np.cos(a), 0 * a], 1); w = .027; V = np.stack([o - sd * w, o + sd * w, o + d * l[:, None] + sd * w * .35, o + d * l[:, None] - sd * w * .35], 1).reshape(-1, 3); f.add(V, np.arange(4 * n).reshape(-1, 4), None, np.repeat(rng.random(n), 4), 0)
        if snow and k < 2: V, F, U = leaf(.50, .34, 'ovate', 4, 3, -.35, .35); V[:, 2] += snow * .7; f.add(V, F, U, .5, 2)
        fans.append(f)
    for p, e, s in zip(P, E, S): b.put(fans[rng.integers(5)], X(p, e, s * .95), r=rng.random())
    return b
# ---------- a stand of firs: many trees, all sprays in one scatter ----------
def firs(nm, rng, spots, mats, kinds=8, snow=0.0, H=(13, 26), where='FAR', dens=1.0, n=150, w=.0042):
    """spots: list of (x, y, z, scale)"""
    nd, br, sn = mats; K = []
    for i in range(kinds): h = H[0] + (H[1] - H[0]) * i / max(1, kinds - 1); b, P, E, S = firpoints(rng, h, h * rng.uniform(.19, .27), rng.uniform(.02, .10), .38, dens); S = S * 1.25; K.append((b.obj('%s_t%d' % (nm, i), [nd, br], 'KIT').data, P, E, S))
    kit = [spray(rng, .5, n, .030, w, 9, snow=0 if (not snow or i % 10 < 6) else snow).obj('%s_s%d' % (nm, i), [nd, br, sn], 'KIT') for i in range(10)]; PP = []; EE = []; SS = []
    for x, y, z, s in spots:
        d, P, E, S = K[int(rng.integers(kinds))]; a = rng.uniform(0, 6.28); o = bpy.data.objects.new(nm, d); o.matrix_world = Matrix.Translation((x, y, z)) @ Matrix.Rotation(a, 4, 'Z') @ Matrix.Scale(s, 4); coll(where).objects.link(o); c, q = math.cos(a), math.sin(a); PP.append(np.stack([P[:, 0] * c - P[:, 1] * q, P[:, 0] * q + P[:, 1] * c, P[:, 2]], 1) * s + (x, y, z)); EE.append(E + (0, 0, a)); SS.append(S * s)
    PP = np.concatenate(PP); EE = np.concatenate(EE); SS = np.concatenate(SS); print('NOTE sprays', len(PP), flush=True); return scatter(nm + '_sprays', kit, PP, EE, SS, where=where)
def stand(rng, n, r0, r1, sep, pw=1.3, az=None, keep=None):
    out = []; t = 0
    while len(out) < n and t < n * 60:
        t += 1; x, y = [float(v[0]) for v in ringpts(rng, 1, r0, r1, pw)]
        if az and not az(math.degrees(math.atan2(x, y)), math.hypot(x, y)): continue
        if all((x - a) ** 2 + (y - b) ** 2 > sep * sep for a, b in out): out.append((x, y))
    return out
