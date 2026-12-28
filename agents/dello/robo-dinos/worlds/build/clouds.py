# our own cloud drawer: marches through made-up cloud density with sunlight, no Blender. python clouds.py <kind> [w]
# writes exr/sky_<kind>.npy (equirect, centre = -Y, right = -X, upper half matters) = clear sky (exr/sky0_<kind>_sky.npy from Blender) + clouds
import sys, os, math, time, numpy as np; from multiprocessing import Pool
HERE = os.path.dirname(os.path.abspath(__file__)); EXR = os.path.dirname(HERE) + '/exr'
KINDS = dict(
    plain=dict(az=215, el=58, base=1700, top=3700, tile=34000, cover=.405, soft=.10, dens=.030, sun=5.0, scol=(1, .955, .88), amb=1.0, seed=3, dome=.42, fade=60000, skyk=.053, desat=.22),
    cliffs=dict(az=296, el=13, base=2300, top=4000, tile=52000, cover=.33, soft=.13, dens=.016, sun=6.0, scol=(1, .72, .44), amb=1.0, seed=6, dome=.40, fade=80000, skyk=.115, desat=.12),
    shore=dict(az=150, el=48, base=650, top=1500, tile=15000, cover=.98, soft=.62, dens=.0036, sun=4.0, scol=(1, .97, .93), amb=1.0, seed=7, dome=.18, fade=16000, skyk=.05, desat=.5),
    snow=dict(az=250, el=22, base=5200, top=5900, tile=30000, cover=.84, soft=.95, dens=.00062, sun=4.0, scol=(1, .90, .78), amb=1.0, seed=9, dome=.10, fade=90000, streak=2.2, skyk=.085, desat=.30),
    night=dict(az=35, el=38, base=900, top=1900, tile=13000, cover=.70, soft=.40, dens=.0045, sun=1.0, scol=(.80, .90, 1), amb=.5, seed=11, dome=.22, fade=14000))
def worley(n, cells, seed):
    r = np.random.default_rng(seed); p = r.random((cells, cells, cells, 3)); g = (np.stack(np.meshgrid(*[np.arange(n)] * 3, indexing='ij'), -1) + .5) / n * cells; c = np.floor(g).astype(int); d = np.full(g.shape[:3], 9.0, np.float32)
    for a in (-1, 0, 1):
        for b in (-1, 0, 1):
            for e in (-1, 0, 1): q = c + (a, b, e); w = q % cells; d = np.minimum(d, ((g - q - p[w[..., 0], w[..., 1], w[..., 2]]) ** 2).sum(-1))
    return 1 - np.clip(np.sqrt(d), 0, 1)
def spec(shape, seed, lo, hi, p):
    r = np.random.default_rng(seed); f = np.sqrt(sum(k ** 2 for k in np.meshgrid(*[np.fft.fftfreq(n) * n for n in shape], indexing='ij'))); a = np.where((f >= lo) & (f <= hi), np.maximum(f, 1) ** -p, 0); z = np.fft.ifftn(np.fft.fftn(r.normal(size=shape)) * a).real; return (z / z.std()).astype(np.float32)
def tables(k):
    s = k['seed']; f = '%s/cloudtab_%d.npz' % (EXR, s)
    if os.path.exists(f): z = np.load(f); return z['A'], z['B'], z['D']
    A = spec((1024, 1024), s, 2, 300, 1.75); A = np.argsort(np.argsort(A.ravel())).reshape(A.shape).astype(np.float32) / A.size
    n = 128; W = .55 * worley(n, 5, s) + .28 * worley(n, 11, s + 1) + .17 * worley(n, 23, s + 2); B = .62 * (W - W.mean()) / W.std() + .5 * spec((n,) * 3, s + 3, 2, 60, 2.1); B = (B / B.std()).astype(np.float32); D = .5 * worley(n, 9, s + 4) + .3 * worley(n, 19, s + 5) + .2 * worley(n, 37, s + 6); D = ((D - D.mean()) / D.std()).astype(np.float32); np.savez(f, A=A, B=B, D=D); return A, B, D
def t2(A, x, y): n = A.shape[0]; x = x % 1 * n; y = y % 1 * n; i = x.astype(np.int32); j = y.astype(np.int32); fx = x - i; fy = y - j; i %= n; j %= n; i1 = (i + 1) % n; j1 = (j + 1) % n; return (A[i, j] * (1 - fx) + A[i1, j] * fx) * (1 - fy) + (A[i, j1] * (1 - fx) + A[i1, j1] * fx) * fy
def t3(B, x, y, z):
    n = B.shape[0]; F = B.ravel(); out = 0; I = []; 
    for v in (x, y, z): v = v % 1 * n; i = v.astype(np.int32); I.append((i % n, (i + 1) % n, (v - i).astype(np.float32)))
    (a, a1, fa), (b, b1, fb), (c, c1, fc) = I
    for p, wp in ((a, 1 - fa), (a1, fa)):
        for q, wq in ((b, 1 - fb), (b1, fb)): k = (p * n + q) * n; w = wp * wq; out = out + w * (F[k + c] * (1 - fc) + F[k + c1] * fc)
    return out
def sms(x, a, b): t = np.clip((x - a) / (b - a), 0, 1); return t * t * (3 - 2 * t)
def density(k, T, x, y, z, fine=True):
    A, B, D = T; h = (z - k['base']) / (k['top'] - k['base']); L = k['tile']; st = k.get('streak', 1); c = .72 * t2(A, x / L * st, y / L) + .28 * t2(A, y / (L * 3.7) + .31, x / (L * 3.7) + .17); s = c - (1 - k['cover']) - k['dome'] * np.maximum(h, 0) ** 1.3 * (1 if 'streak' not in k else .4); v = 2600.0 * (k['top'] - k['base']) / 2000; s = s + .055 * t3(B, x / v / 1.6, y / v / 1.6, z / v / 1.25)
    if fine: s = s + .018 * t3(D, x / v * 2.1, y / v * 2.1, z / v * 2.3)
    return sms(s, 0, k['soft']) * sms(h, 0, .07) * sms(h, 1.0, .9) * k['dens']
def hg(c, g): return (1 - g * g) / (4 * math.pi * (1 + g * g - 2 * g * c) ** 1.5)
def rows(a):
    kn, w, y0, y1, seed = a; k = KINDS[kn]; T = tables(k); h = w // 2; r = np.random.default_rng(seed); X, Y = np.meshgrid(np.arange(w), np.arange(y0, y1)); lat = (.5 - (Y + r.random(Y.shape)) / h) * math.pi; lon = ((X + r.random(X.shape)) / w - .5) * math.tau; d = np.stack([-np.sin(lon) * np.cos(lat), -np.cos(lon) * np.cos(lat), np.sin(lat)], -1).reshape(-1, 3).astype(np.float64)
    ok = d[:, 2] > .004; d = d[ok]; R = 6371000.0; dist = lambda H: -R * d[:, 2] + np.sqrt((R * d[:, 2]) ** 2 + 2 * R * H + H * H); t0 = dist(k['base']); t1 = np.minimum(dist(k['top']), 160000); S = np.array([math.sin(math.radians(k['az'])) * math.cos(math.radians(k['el'])), math.cos(math.radians(k['az'])) * math.cos(math.radians(k['el'])), math.sin(math.radians(k['el']))]); n = 110; dt = (t1 - t0) / n; Tr = np.ones(len(d)); C = np.zeros((len(d), 3)); amb = np.array(k.get('ambc', (.55, .70, 1.0))) * k['amb'] * .22; gnd = np.array(k.get('gndc', (.36, .33, .28))) * k['amb'] * .5; cs = d @ S; sc = np.array(k['scol']) * k['sun']; j = r.random(len(d)); zd = np.zeros(len(d)); wz = np.zeros(len(d))
    for i in range(n):
        live = np.nonzero(Tr > .01)[0]
        if not len(live): break
        t = t0[live] + (i + j[live]) * dt[live]; p = d[live] * t[:, None]; z = p[:, 2] + (p[:, 0] ** 2 + p[:, 1] ** 2) / (2 * R); de = density(k, T, p[:, 0], p[:, 1], z); m = de > 1e-6
        if not m.any(): continue
        q = live[m]; p = p[m]; z = z[m]; de = de[m]; tau = np.zeros(len(q)); l = 0; st = (k['top'] - k['base']) * .035
        for e in range(6): s = l + st * .5; l += st; tau += density(k, T, p[:, 0] + S[0] * s, p[:, 1] + S[1] * s, z + S[2] * s, e < 2) * st; st *= 1.9
        hh = np.clip((z - k['base']) / (k['top'] - k['base']), 0, 1); tu = density(k, T, p[:, 0], p[:, 1], z + (k['top'] - k['base']) * .12, False) * (k['top'] - k['base']) * .3; Lg = np.zeros((len(q), 3)); a_ = 1.0; b_ = 1.0; g_ = 1.0
        for o in range(5): ph = .72 * hg(cs[q], .72 * g_) + .28 * hg(cs[q], -.22 * g_); Lg += (a_ * ph * np.exp(-tau * b_))[:, None] * sc; a_ *= .74; b_ *= .36; g_ *= .55
        Lg += amb * (.35 + .65 * hh)[:, None] * np.exp(-tu * .35)[:, None] + gnd * (.25 + .75 * (1 - hh)[:, None] ** 2) * .55; x = np.exp(-de * dt[q]); air = np.exp(-t[m] / k['fade'])[:, None]; g = Tr[q] * (1 - x); C[q] += g[:, None] * Lg * air; zd[q] += g * air[:, 0]; Tr[q] *= x
    out = np.zeros((len(ok), 4), np.float32); out[ok, :3] = C; out[ok, 3] = zd; return y0, out.reshape(y1 - y0, w, 4)
def draw(kn, w=2048, passes=2, np_=14):
    t = time.time(); tables(KINDS[kn]); h = w // 2; job = [(kn, w, y, min(y + 32, h // 2), 97 * p + y) for p in range(passes) for y in range(0, h // 2, 32)]; O = np.zeros((h, w, 4), np.float32)
    with Pool(np_) as P:
        for y, a in P.imap_unordered(rows, job): O[y:y + len(a)] += a / passes
    print('clouds', kn, w, '%.0fs' % (time.time() - t)); return O
if __name__ == '__main__':
    from PIL import Image; kn = sys.argv[1]; w = int(sys.argv[2]) if len(sys.argv) > 2 else 1024; O = draw(kn, w, int(sys.argv[3]) if len(sys.argv) > 3 else 2, int(sys.argv[4]) if len(sys.argv) > 4 else 14); f0 = '%s/sky0_%s_sky.npy' % (EXR, kn); f0 = f0 if os.path.exists(f0) else '%s/sky0_cliffs_sky.npy' % EXR; sky = np.load(f0).astype(np.float32); H, W = sky.shape[:2]; K = KINDS[kn]; sky = sky * K.get('skyk', .05); sky = sky + (sky.mean(2, keepdims=True) - sky) * K.get('desat', .2)
    up = lambda a: a if a.shape == (H, W) else np.asarray(Image.fromarray(a).resize((W, H), 3)); A = np.clip(up(O[..., 3]), 0, 1)[..., None]; C = np.stack([up(O[..., c]) for c in range(3)], 2); np.save('%s/sky_%s.npy' % (EXR, kn), sky * (1 - A) + np.maximum(C, 0))
