# plain python: linear .npy -> the files the page reads, and a mock of what the page will show. python post.py <id> encode|mock|show ...
import sys, os, json, math, numpy as np; from PIL import Image
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE); EXR = ROOT + '/exr'; TEST = ROOT + '/test'; SITE = os.path.dirname(ROOT) + '/site/lab/robo-dino-look/assets/worlds'; M = 8.0; G = 2.4
def L0(i, t): return np.load('%s/%s_%s.npy' % (EXR, i, t)).astype(np.float32)
def L(i, t):
    a = L0(i, t); f = {'pano': 'shafts', 'light': 'shafts', 'check': 'shcheck'}.get(t); q = '%s/%s_%s.npy' % (EXR, i, f)
    if f and os.path.exists(q):
        b = L0(i, f); h, w = a.shape[:2]
        if b.shape != a.shape: b = np.stack([np.asarray(Image.fromarray(b[..., c]).resize((w, h), 3)) for c in range(3)], 2)
        a = a + np.maximum(b, 0); q = '%s/%s_shlamp.npy' % (EXR, i)
        if t in ('pano', 'light') and os.path.exists(q):  # lamp glow: whole in the light, only its wide faint part in the picture (the bright middle must sit on the real lamp)
            g = L0(i, 'shlamp'); g = np.maximum(np.stack([np.asarray(Image.fromarray(g[..., c]).resize((w, h), 3)) for c in range(3)], 2) if g.shape != a.shape else g, 0)
            if t == 'pano': k = g.max(2, keepdims=True) * st(i)['exposure']; g = g / (1 + k / .045)
            a = a + g
    return sat(a, i)
def sat(a, i):
    k = st(i).get('sat', 1) if os.path.exists('%s/%s_state.json' % (EXR, i)) else 1
    if k == 1: return a
    l = (a @ np.array([.2126, .7152, .0722], np.float32))[..., None]; return np.maximum(l + (a - l) * k, 0)
def st(i): return json.load(open('%s/%s_state.json' % (EXR, i)))
def enc(a, seed=1): r = np.random.default_rng(seed); q = (np.clip(a, 0, M) / M) ** (1 / G) * 255; return np.clip(np.floor(q + r.random(q.shape, np.float32)), 0, 255).astype(np.uint8)
def dec(u): return (u.astype(np.float32) / 255) ** G * M
def half(a): h, w = a.shape[:2]; return a.reshape(h // 2, 2, w // 2, 2, -1).mean((1, 3))
def aces(c, ex=1.0):  # the curve three.js calls ACESFilmic
    c = c * ex / .6; A = np.array([[.59719, .35458, .04823], [.07600, .90834, .01566], [.02840, .13383, .83777]], np.float32); B = np.array([[1.60475, -.53108, -.07367], [-.10208, 1.10813, -.00605], [-.00327, -.07276, 1.07602]], np.float32); c = c @ A.T; c = (c * (c + .0245786) - .000090537) / (c * (.983729 * c + .4329510) + .238081); c = np.clip(c @ B.T, 0, 1); return np.where(c < .0031308, c * 12.92, 1.055 * np.maximum(c, 1e-6) ** (1 / 2.4) - .055)
def pic(a, p, ex=1.0, w=None):
    im = Image.fromarray((aces(a, ex) * 255 + .5).astype(np.uint8)); im = im.resize((w, round(im.height * w / im.width)), 1) if w else im; im.save(p, quality=91); return im
def rgbe(p, a):
    h, w = a.shape[:2]; m = a.max(2); e = np.zeros_like(m, int); f = np.zeros_like(m); k = m > 1e-32; f[k], e[k] = np.frexp(m[k]); s = np.where(k, f * 256 / np.maximum(m, 1e-32), 0); o = np.concatenate([np.clip(a * s[..., None], 0, 255), np.where(k, e + 128, 0)[..., None]], 2).astype(np.uint8)
    with open(p, 'wb') as F:
        F.write(b'#?RADIANCE\nFORMAT=32-bit_rle_rgbe\n\n-Y %d +X %d\n' % (h, w))
        for y in range(h):
            F.write(bytes([2, 2, w >> 8, w & 255]))
            for c in range(4):
                r = o[y, :, c].tobytes()
                for x in range(0, w, 128): q = r[x:x + 128]; F.write(bytes([len(q)]) + q)
def ring(i, e, den, n=24):
    """what colour is the fog really, measured: ground seen through 25-30 m of fog (pano) against the same ground without fog. One colour for each of n directions, starting at page +Z, going toward page -X"""
    P = L(i, 'pano') * e; Q = L(i, 'ground') * e; H, W = P.shape[:2]; R = []
    for k in range(n):
        az = (k + (np.arange(40) + .5) / 40 - .5) / n * math.tau; r = np.linspace(24, 29.5, 24); A, Rr = np.meshgrid(az, r); x, y = -np.sin(A) * Rr, -np.cos(A) * Rr; d = np.sqrt(Rr ** 2 + 25); p = bil(P, (.5 + A / math.tau) * W, (.5 + np.arctan2(5, Rr) / math.pi) * H, True); g = bil(Q, (x / 64 + .5) * Q.shape[1], (.5 - y / 64) * Q.shape[0]); T = np.exp(-den * d)[..., None]; R.append(np.median(((p - g * T) / (1 - T)).reshape(-1, 3), 0))
    R = np.maximum(np.array(R), 0); R = (np.roll(R, 1, 0) + 2 * R + np.roll(R, -1, 0)) / 4; return dict(color=[round(float(v), 4) for v in np.median(R, 0)], ring=[[round(float(v), 4) for v in q] for q in R])
def encode(i):
    J = st(i); e = J['exposure']; ql = J.get('q', 88); D = SITE + '/' + i; os.makedirs(D, exist_ok=True); kb = {}
    if os.path.exists('%s/%s_pano.npy' % (EXR, i)): a = L(i, 'pano') * e; hook = getattr(__import__('hooks'), 'pano_' + i, None) if os.path.exists(HERE + '/hooks.py') else None; a = hook(a, J) if hook else a; Image.fromarray(enc(a)).save(D + '/pano.jpg', quality=ql, subsampling=0); Image.fromarray(enc(half(a))).save(D + '/pano2.jpg', quality=ql, subsampling=0 if ql > 90 else 2)
    if os.path.exists('%s/%s_ground.npy' % (EXR, i)): a = L(i, 'ground') * e; Image.fromarray(enc(a)).save(D + '/ground.jpg', quality=ql - 2, subsampling=0 if ql > 90 else 2); Image.fromarray(enc(half(a))).save(D + '/ground2.jpg', quality=ql - 2, subsampling=0 if ql > 90 else 2)
    wd = os.path.exists('%s/%s_wide.npy' % (EXR, i))
    if wd and os.path.exists('%s/%s_ground.npy' % (EXR, i)):  # fine bumps blur out at the wide picture's size and change its brightness a little: match the middle
        q = L(i, 'wide') * e; g = L(i, 'ground') * e; W_ = J.get('wide') or dict(plain=160, shore=160, snow=116)[i]; n = int(len(q) * 50 / W_ / 2); m = int(len(g) * 50 / 64 / 2); c0 = q[len(q) // 2 - n:len(q) // 2 + n, len(q) // 2 - n:len(q) // 2 + n].mean((0, 1)); c1 = g[len(g) // 2 - m:len(g) // 2 + m, len(g) // 2 - m:len(g) // 2 + m].mean((0, 1)); print('wide gain', (c1 / c0).round(3)); wide_gain = c1 / c0
    if wd: Image.fromarray(enc(L(i, 'wide') * e * wide_gain)).save(D + '/wide.jpg', quality=ql - 2)
    if os.path.exists('%s/%s_light.npy' % (EXR, i)): a = L(i, 'light') * e; rgbe(D + '/light.hdr', half(a))
    if os.path.exists('%s/%s_check.npy' % (EXR, i)): pic(L(i, 'check') * e, ROOT + '/check_%s.jpg' % i)
    if J['haze']['density'] >= .005 and all(os.path.exists('%s/%s_%s.npy' % (EXR, i, q)) for q in ('pano', 'ground')) and not J.get('noring'): J['haze'].update(ring(i, e, J['haze']['density']))
    J['near'] = os.path.exists(D + '/near.glb'); W = {k: J[k] for k in ('id', 'name', 'sun', 'shade', 'haze', 'wet', 'note', 'dome', 'near')}
    if wd: W['wide'] = J.get('wide') or dict(plain=160, shore=160, snow=116)[i]
    for k in ('rain', 'lift', 'lamps'):
        if k in J: W[k] = J[k]
    json.dump(W, open(D + '/world.json', 'w'), indent=1); print({f: round(os.path.getsize(D + '/' + f) / 1024) for f in sorted(os.listdir(D))})
def bil(a, x, y, wrap=False):
    h, w = a.shape[:2]; x = x - .5; y = np.clip(y - .5, 0, h - 1.001); x0 = np.floor(x).astype(int); y0 = np.floor(y).astype(int); fx = (x - x0)[..., None]; fy = (y - y0)[..., None]; X = (lambda q: q % w) if wrap else (lambda q: np.clip(q, 0, w - 1)); y1 = np.minimum(y0 + 1, h - 1)
    return (a[y0, X(x0)] * (1 - fx) + a[y0, X(x0 + 1)] * fx) * (1 - fy) + (a[y1, X(x0)] * (1 - fx) + a[y1, X(x0 + 1)] * fx) * fy
def mock(i, out, az=205, dist=16, z=1.7, look=2.9, fov=50, w=1170, h=700, ex=1.0, ss=1, ring_=1, near_=1):
    """what the page draws without the dinosaur: ground.jpg near, pano beyond 22-30 m, projected on the flat ground"""
    D = SITE + '/' + i; P = dec(np.asarray(Image.open(D + '/pano.jpg'))); Q = dec(np.asarray(Image.open(D + '/ground.jpg'))); a = math.radians(az); o = np.array([math.sin(a) * dist, math.cos(a) * dist, z]); f = np.array([0, 0, look]) - o; f /= np.linalg.norm(f); r = np.cross(f, [0, 0, 1]); r /= np.linalg.norm(r); u = np.cross(r, f); t = math.tan(math.radians(fov / 2)); X, Y = np.meshgrid((np.arange(w) + .5) / w * 2 - 1, 1 - (np.arange(h) + .5) / h * 2); d = f + r * (X * t)[..., None] + u * (Y * t * h / w)[..., None]; d /= np.linalg.norm(d, axis=2, keepdims=True)
    tt = np.where(d[..., 2] < -1e-4, -o[2] / np.minimum(d[..., 2], -1e-4), 1e9); hit = o + d * np.minimum(tt, 1e5)[..., None]; rr = np.hypot(hit[..., 0], hit[..., 1]); R = 3000.0; Rd = float(json.load(open(D + '/world.json')).get('dome', 200)); dh = d[..., 0] ** 2 + d[..., 1] ** 2; b = d[..., 0] * o[0] + d[..., 1] * o[1]; tw = (-b + np.sqrt(np.maximum(b * b - dh * (o[0] ** 2 + o[1] ** 2 - Rd * Rd), 0))) / np.maximum(dh, 1e-9); wall = o + d * tw[..., None]; use = np.where((tt < tw)[..., None], hit, wall); v = use - np.array([0, 0, 5.0]); v /= np.linalg.norm(v, axis=2, keepdims=True)
    H, W = P.shape[:2]; lon = np.arctan2(-v[..., 0], -v[..., 1]); pu = (.5 + lon / math.tau) * W; pv = (.5 - np.arcsin(np.clip(v[..., 2], -1, 1)) / math.pi) * H; A = bil(P, pu, pv, True); g = bil(Q, (hit[..., 0] / 64 + .5) * Q.shape[1], (.5 - hit[..., 1] / 64) * Q.shape[0]); k = np.clip((rr - 22) / 8, 0, 1); k = k * k * (3 - 2 * k); k = np.where(tt < tw, k, 1)[..., None]; J = json.load(open(D + '/world.json'))['haze']; f_ = np.exp(-J['density'] * np.minimum(tt, 200))[..., None]; hc = np.array(J['color'], np.float32)
    if ring_ and 'ring' in J: q = np.array(J['ring'], np.float32); m = len(q); u_ = (np.arctan2(-d[..., 0], -d[..., 1]) / math.tau * m) % m; i0 = np.floor(u_).astype(int); w_ = (u_ - i0)[..., None]; hc = q[i0 % m] * (1 - w_) + q[(i0 + 1) % m] * w_
    g = g * f_ + hc * (1 - f_); o_ = g * (1 - k) + A * k; q = '%s/%s_nc%d.npy' % (EXR, i, az)
    if near_ and os.path.exists(q) and (w, h) == (1170, 700) and dist == 16: n_ = np.load(q); o_ = o_ * (1 - n_[..., 3:]) + n_[..., :3]
    return pic(o_, out, ex)
if __name__ == '__main__':
    i, do = sys.argv[1], sys.argv[2]; K = dict(q.split('=') for q in sys.argv[3:])
    if do == 'encode': encode(i)
    if do == 'mock': mock(i, TEST + '/mock_%s_%s.jpg' % (i, K.get('n', '0')), **{k: (int(v) if k in ('w', 'h', 'ring_', 'near_') else float(v)) for k, v in K.items() if k != 'n'})
    if do == 'show':
        a = L(i, K.get('t', 'check')); e = float(K['ex']) if 'ex' in K else st(i)['exposure'] if K.get('auto', '1') == '0' else .18 / max(np.exp(np.log(a.mean(2) + 1e-4).mean()), 1e-4) if K.get('auto') else st(i)['exposure']
        if 'crop' in K: x0, y0, x1, y1 = [float(q) for q in K['crop'].split(',')]; H, W = a.shape[:2]; a = a[int(y0 * H):int(y1 * H), int(x0 * W):int(x1 * W)]
        pic(a * e, TEST + '/%s_%s%s.jpg' % (i, K.get('t', 'check'), K.get('n', '')), 1.0, int(K['w']) if 'w' in K else None); print('ex', e)
