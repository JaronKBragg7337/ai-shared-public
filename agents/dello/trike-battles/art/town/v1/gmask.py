# paints what the town and its robots did to the ground: old asphalt, kerbs, paving, dust, wheels, huge feet, oil. Plain numpy. python gmask.py [pad]  -> exr/g_m1..6.png (320 m) or exr/g_p1..6.png (middle 80 m)
import numpy as np, math, os, sys, time; from PIL import Image, ImageDraw
from layout import *
NEAR = len(sys.argv) > 1 and sys.argv[1] == 'pad'; N = 4096; SZ = 80.0 if NEAR else 320.0; PX = SZ / N; FS = .28 if NEAR else 1.0; TAG = 'g_p' if NEAR else 'g_m'; OUT = HERE + '/exr'; rng = np.random.default_rng(77); t0 = time.time()
ax = (np.arange(N, dtype=np.float32) + .5) * PX - SZ / 2; Xg = ax[None, :]; Yg = -ax[:, None]   # x right, y up (y = -page z)
def noise(beta, lo=0, seed=0, hi=None):
    r = np.random.default_rng(seed); f = np.fft.rfft2(r.standard_normal((N, N), np.float32)); ky = np.fft.fftfreq(N, PX)[:, None]; kx = np.fft.rfftfreq(N, PX)[None]; k = np.sqrt(kx * kx + ky * ky).astype(np.float32); w = 1 / np.maximum(k, 1 / SZ) ** beta
    if lo: w = w * (1 - np.exp(-(k * lo) ** 2))
    if hi: w = w * np.exp(-(k * hi) ** 2 * .5)
    a = np.fft.irfft2(f * w, (N, N)).astype(np.float32); a = (a - a.mean()) / a.std(); return 1 / (1 + np.exp(-1.7 * a))
sm = lambda x, a, b: (lambda t: t * t * (3 - 2 * t))(np.clip((x - a) / (b - a), 0, 1))
def bigpart(i, c):   # the wide picture's own middle, so the sharp one melts into it
    Image.MAX_IMAGE_PIXELS = None; im = Image.open('%s/g_m%d.png' % (OUT, i)).crop((1536, 1536, 2560, 2560)); return np.asarray(im.getchannel(c).resize((N, N), Image.BICUBIC), np.float32) / 255
n1 = noise(1.6, 24, 1); n2 = noise(1.3, 5, 2); n3 = noise(.9, 1.2, 3); n5 = noise(1.4, 9, 5); print('noise %.0fs' % (time.time() - t0), flush=True)
def box(x0, y0, x1, y1): return np.maximum(np.maximum(x0 - Xg, Xg - x1), np.maximum(y0 - Yg, Yg - y1))
def win(x0, y0, x1, y1): i0, i1 = int((x0 + SZ / 2) / PX), int((x1 + SZ / 2) / PX) + 1; j0, j1 = int((SZ / 2 - y1) / PX), int((SZ / 2 - y0) / PX) + 1; return slice(max(j0, 0), max(min(j1, N), 0)), slice(max(i0, 0), max(min(i1, N), 0))
def seg(img, p, q, r, v=1.0, soft=.08, rag=None, add=False):
    soft = soft * FS; m = r + soft + .2; w = win(min(p[0], q[0]) - m, min(p[1], q[1]) - m, max(p[0], q[0]) + m, max(p[1], q[1]) + m)
    if w[0].stop <= w[0].start or w[1].stop <= w[1].start: return
    X, Y = Xg[:, w[1]], Yg[w[0]]; dx, dy = q[0] - p[0], q[1] - p[1]; t = np.clip(((X - p[0]) * dx + (Y - p[1]) * dy) / (dx * dx + dy * dy + 1e-9), 0, 1); e = np.hypot(X - p[0] - t * dx, Y - p[1] - t * dy); e = e if rag is None else e + (n3[w] - .5) * rag; k = v * sm(r + soft - e, 0, 2 * soft); img[w] = np.maximum(img[w], k)
def smooth(pts, step=.6):
    P = np.array(pts, float); out = []
    for i in range(len(P) - 1):
        p0, p1, p2, p3 = P[max(i - 1, 0)], P[i], P[i + 1], P[min(i + 2, len(P) - 1)]; n = max(2, int(np.linalg.norm(p2 - p1) / step))
        for t in np.linspace(0, 1, n, endpoint=False): out.append(.5 * ((2 * p1) + (-p0 + p2) * t + (2 * p0 - 5 * p1 + 4 * p2 - p3) * t * t + (-p0 + 3 * p1 - 3 * p2 + p3) * t ** 3))
    return np.array(out + [P[-1]])
Rr = np.hypot(Xg, Yg)
# ---- streets: broken asphalt that runs out into the dirt at the ends
rag = (n2 - .5) * 1.5 + (n3 - .5) * .7; main = box(-112, -8, 112, 8); mill = box(-8, -100, 8, 100); d = np.minimum(np.minimum(main, mill), Rr - 17.5); endx = np.maximum(np.abs(Xg) - 92, 0) / 20 * (np.abs(Yg) < 9); endy = np.maximum(np.abs(Yg) - 80, 0) / 20 * (np.abs(Xg) < 9); eaten = sm(n1 * .55 + n5 * .45 + .35 * np.maximum(endx, endy), .58, .80)   # pot holes, whole stretches gone
asph = sm(-(d + .12 + np.maximum(rag, -.1) * .30), 0, .16) * (1 - eaten * .92); pave = sm(17.0 - Rr - rag * .12, 0, .1) * (Rr > 2.6)
# side walks: concrete slabs 3 m wide next to Main, 2.5 m next to Mill, broken where wagons crossed at the gaps between the buildings
wk = np.minimum(np.where(np.abs(Yg) < 40, np.maximum(np.maximum(8 - np.abs(Yg), np.abs(Yg) - 11), np.abs(Xg) - 104), 99), np.maximum(np.maximum(8 - np.abs(Xg), np.abs(Xg) - 10.5), np.maximum(13 - np.abs(Yg), np.abs(Yg) - 92))); gaps = np.zeros((N, N), np.float32)
for x, s in ((-67, 1), (-45, 1), (-90.5, 1), (47.5, 1), (69, 1), (92, 1), (-68.5, -1), (-45, -1), (-91.5, -1), (47.5, -1), (67, -1), (92, -1), (-17.5, 1), (17.5, 1), (-19, -1), (18, -1)): gaps = np.maximum(gaps, sm(3.4 - np.abs(Xg - x) + rag * .5, 0, 1.2) * sm(4 - np.abs(Yg - s * 10), 0, 1))
for y, s in ((38, -1), (-40, 1), (55, 1), (-36, -1), (84, -1), (-78, 1), (-82, -1), (64, -1), (74, 1), (-64, -1), (-64, 1)): gaps = np.maximum(gaps, sm(3.8 - np.abs(Yg - y) + rag * .5, 0, 1.2) * sm(4 - np.abs(Xg - s * 9.5), 0, 1))
walk = sm(-(wk + .02 + np.maximum(rag, -.05) * .10), 0, .07) * (1 - gaps * .9) * (Rr > 16.6) * (1 - sm(n1 * .4 + n5 * .6, .70, .84) * .9)
kerb = np.maximum(sm(.17 - np.abs(np.abs(Yg) - 8.09) - (n3 - .5) * .05, 0, .06) * (np.abs(Xg) < 104) * (np.abs(Xg) > 14), sm(.17 - np.abs(np.abs(Xg) - 8.09) - (n3 - .5) * .05, 0, .06) * (np.abs(Yg) < 92) * (np.abs(Yg) > 14)); kerb = np.maximum(kerb, sm(.20 - np.abs(Rr - 17.1), 0, .06) * (np.abs(Xg) > 8.4) * (np.abs(Yg) > 8.4)) * (1 - gaps * .95) * (n2 > .10)
# slabs and stones: tone of each, joints between
JW = .012 if NEAR else .05
def slabs(u, v, su, sv, seed): iu, iv = np.floor(u / su).astype(int), np.floor(v / sv).astype(int); t = np.random.default_rng(seed).random((97, 89)).astype(np.float32); fu, fv = u - iu * su, v - iv * sv; e = np.minimum(np.minimum(fu, su - fu), np.minimum(fv, sv - fv)); return t[iu % 97, iv % 89], sm(JW * 1.9 - e - (n3 - .5) * JW, 0, JW)
horiz = (np.abs(Yg) < 11.6) & (np.abs(Yg) > 7.5); X2, Y2 = np.broadcast_to(Xg, (N, N)), np.broadcast_to(Yg, (N, N)); t_a, j_a = slabs(np.where(horiz, X2, Y2) + 200, np.where(horiz, np.abs(Y2) - 8, np.abs(X2) - 8) + 3.0, 1.55, 1.5, 4)
rg = .62; ir = np.floor(Rr / rg).astype(int); cnt = np.maximum(np.round(2 * math.pi * (ir + .5) * rg / .86), 1); an = (np.arctan2(Yg, Xg) / (2 * math.pi) + 1 + (ir % 2) * .5 / cnt) * cnt; ia = np.floor(an).astype(int); fa = an - ia; fr = Rr / rg - ir; e = np.minimum(np.minimum(fa, 1 - fa) * (2 * math.pi * (ir + .5) * rg / cnt), np.minimum(fr, 1 - fr) * rg); t_b = np.random.default_rng(9).random((61, 211)).astype(np.float32)[ir % 61, ia % 211]; j_b = sm(JW * 1.8 - e - (n3 - .5) * JW, 0, JW)
tone = np.where(pave > .5, t_b, t_a); joint = np.where(pave > .5, j_b * pave, j_a * walk); del t_a, t_b, j_a, j_b, an, ia, fa, fr, e, X2, Y2
# ---- cracks: long ones across the asphalt, a net between them
crack = np.zeros((N, N), np.float32); rc = np.random.default_rng(12)
def crackrun(x, y, a, L, w, v):
    p = (x, y)
    for _ in range(int(L / .45)): a += rc.normal(0, .30); q = (p[0] + math.cos(a) * .45, p[1] + math.sin(a) * .45); seg(crack, p, q, w, v, .05); p = q
    return p, a
for i in range(330):
    if i % 5 < 3: x, y = rc.uniform(-108, 108), rc.uniform(-7.5, 7.5)
    else: x, y = rc.uniform(-7.5, 7.5), rc.uniform(-96, 96)
    a = rc.uniform(0, 6.28); L = rc.uniform(2, 11); v = rc.uniform(.5, 1); w = rc.uniform(.010, .030); crackrun(x, y, a, L, w, v)
    for _ in range(rc.integers(0, 3)): crackrun(x + rc.normal(0, 1.5), y + rc.normal(0, 1.5), a + rc.choice([-1.4, 1.4]), L * .45, w * .7, v * .8)
print('cracks %.0fs' % (time.time() - t0), flush=True)
# ---- wheels (carts, trucks) and robot feet
TR = [([(-150, 3), (-112, 2.6), (-60, 3.0), (-22, 6), (0, 11.5), (22, 6), (60, 2.8), (112, 3.2), (150, 1)], 1.9, 7), ([(150, -3), (112, -3.0), (60, -3.2), (22, -7), (0, -11.8), (-22, -7), (-60, -3), (-112, -3.2), (-150, -5)], 1.9, 6), ([(2.8, 150), (3, 100), (3, 60), (6.5, 22), (11.5, 0), (6.5, -22), (3, -60), (2.6, -100), (4, -150)], 1.9, 6), ([(-3, -150), (-3, -100), (-3, -60), (-6.5, -22), (-11.8, 0), (-6.5, 22), (-3, 60), (-3.2, 100), (-6, 150)], 1.9, 5),
    ([(-67, 3), (-67, 20), (-69, 34), (-84, 42), (-100, 30), (-100, 6)], 1.8, 3), ([(-45, 3), (-45, 24), (-50, 38), (-68, 38)], 1.8, 3), ([(-45, 26), (-36, 40), (-34, 58), (-16, 74), (-3, 78)], 1.8, 3), ([(47.5, 3), (47.5, 22), (50, 38), (66, 40), (69, 22), (69, 3)], 1.8, 4), ([(47, 36), (44, 56), (46, 70), (25, 82.5), (0, 80)], 1.8, 4), ([(66, 40), (92, 44), (96, 20), (92, 3)], 1.8, 3), ([(-3, 64), (-14, 64)], 1.8, 3), ([(-3, -64), (-14, -64)], 1.8, 4), ([(3, -64), (15, -64)], 1.8, 3),
    ([(-68.5, -3), (-68.5, -22), (-72, -36), (-96, -36), (-98, -8)], 1.8, 3), ([(-45, -3), (-45, -24), (-54, -34), (-70, -36)], 1.8, 3), ([(47.5, -3), (47.5, -26), (54, -36), (67, -34), (67, -3)], 1.8, 3), ([(48, -28), (48, -52), (30, -80), (3, -84)], 1.8, 3), ([(-45, -24), (-40, -48), (-44, -84), (-3, -92)], 1.8, 3), ([(67, -34), (92, -38), (94, -5)], 1.8, 2), ([(-56, 90), (-30, 91.5), (0, 92), (40, 92), (80, 92.5)], 1.8, 3), ([(-112, 52), (-90, 44), (-70, 40)], 1.8, 2), ([(112, 56), (92, 46)], 1.8, 2)]
FT_ = [([(-140, -1), (-100, 0), (-50, -1), (-24, -3), (-9, -9), (0, -13)], 1.7), ([(140, 1), (100, 1), (54, 0), (24, 3), (10, 9), (0, 13)], 1.7), ([(0, 140), (1, 100), (0, 54), (4, 24), (10, 9)], 1.7), ([(-1, -140), (0, -100), (-1, -54), (-4, -24), (-10, -9)], 1.7), ([(-112, -56), (-86, -46), (-68, -36), (-68, -14), (-60, -3)], 1.6), ([(-112, 52), (-88, 48), (-66, 38), (-67, 14), (-56, 2)], 1.6), ([(112, 56), (88, 46), (68, 38), (69, 14), (78, 2)], 1.6), ([(112, -58), (90, -48), (67, -36), (67, -14), (56, -2)], 1.6), ([(-62, 108), (-52, 80), (-46, 50), (-45, 22), (-36, 3)], 1.6), ([(64, -108), (52, -74), (48, -44), (47, -18), (36, -2)], 1.6), ([(-64, -110), (-46, -80), (-40, -44), (-45, -18)], 1.6), ([(78, 112), (60, 98), (28, 96), (10, 92)], 1.6), ([(28, 97), (26, 88), (25, 82)], 1.5), ([(-10, 64), (0, 60)], 1.5), ([(-8, -64), (4, -58)], 1.5), ([(16, -64), (4, -70)], 1.5), ([(-79, 12), (-74, 2)], 1.5), ([(58, 12), (52, 2)], 1.5), ([(-34, 12), (-30, 2)], 1.5), ([(36, -12), (30, -2)], 1.5)]
rut = np.zeros((N, N), np.float32); foot = np.zeros((N, N), np.float32); way = np.zeros((N, N), np.float32); rim = np.zeros((N, N), np.float32); rt = np.random.default_rng(31)
for pts, w_, np_ in TR:
    P = smooth(pts)
    if not NEAR: [seg(way, p, q, 1.6, .9, 1.4) for p, q in zip(P[::2], P[2::2])]
    for k in range(np_):
        o = np.cumsum(rt.normal(0, .10, len(P))); o = o - np.linspace(o[0], o[-1], len(o)) + rt.normal(0, .7); T_ = np.gradient(P, axis=0); T_ /= np.linalg.norm(T_, axis=1, keepdims=True); Nn = np.stack([-T_[:, 1], T_[:, 0]], 1); s = rt.uniform(.35, .95); fd = .55 + .45 * np.sin(np.arange(len(P)) * rt.uniform(.03, .09) + k)
        for sd in (-1, 1):
            Q = P + Nn * (o + sd * w_ / 2)[:, None]
            for i in range(len(Q) - 1): seg(rut, Q[i], Q[i + 1], .13, s * fd[i], .07, rag=.12)
def print3(x, y, a, s, v):   # one three-toed foot, about 1.9 m
    f = np.array([math.cos(a), math.sin(a)]); n = np.array([-f[1], f[0]]); c = np.array([x, y]); seg(rim, c - f * .30 * s, c + f * .1 * s, .52 * s, v, .22); seg(foot, c - f * .34 * s, c + f * .08 * s, .36 * s, v, .10)
    for a_, L in ((-.55, .80), (0, 1.02), (.55, .80)): e = c + (f * math.cos(a_) + n * math.sin(a_)) * L * s; seg(rim, c, e, .27 * s, v, .20); seg(foot, c + (e - c) * .3, e, .17 * s, v, .09); seg(foot, e, e + (e - c) * .16, .05 * s, v, .06)
for pts, wd in FT_:
    for rep in range(2):
        P = smooth([(x + rt.normal(0, 1.2), y + rt.normal(0, 1.2)) for x, y in pts], .5); L = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]); k = 0
        for l in np.arange(1, L[-1] - 1, 2.6): i = int(np.searchsorted(L, l)); t = P[min(i + 1, len(P) - 1)] - P[i - 1]; a = math.atan2(t[1], t[0]); s = 1 if k % 2 else -1; k += 1; x, y = P[i] + np.array([-math.sin(a), math.cos(a)]) * s * wd * .62 + rt.normal(0, .14, 2); print3(x, y, a - s * .10 + rt.normal(0, .07), rt.uniform(.9, 1.12), rt.uniform(.35, 1))
print('tracks %.0fs' % (time.time() - t0), flush=True)
# ---- worked ground: near houses, roads, yards; gravel; the rail bed; oil
work = sm(26 - np.minimum(np.abs(Yg), np.abs(Xg) * 1.1) + (n1 - .5) * 22, 0, 14) * sm(118 - Rr + (n1 - .5) * 20, 0, 16)
for b in IDS: p = BP[b]; w, h = (p['w'], p['d']) if p['a'] in (0, 180) else (p['d'], p['w']); e = box(p['x'] - w / 2, -p['z'] - h / 2, p['x'] + w / 2, -p['z'] + h / 2); work = np.maximum(work, sm(9 - e + (n1 - .5) * 10 + (n2 - .5) * 3, 0, 7))
rail = np.abs(Yg - 86); bal = sm(1.95 - rail + (n2 - .5) * .7 + (n3 - .5) * .4, 0, .5) * (np.abs(Xg) < 158); cross = sm(6.5 - np.abs(Xg) + (n2 - .5) * 2, 0, 1); bal = bal * (1 - cross * .8); work = np.maximum(work, sm(9 - rail + (n1 - .5) * 8, 0, 6)); work = np.maximum(work, way * .9); grav = np.maximum(work * sm(n5 * .6 + n1 * .4, .44, .66), bal)
ft = np.zeros((N, N), np.float32)    # the pale strip people wore along the fronts
for b in IDS:
    p, s = BP[b], S[b]; a = R(p['a']); X, Z = to_page(b, 0, -p['d'] / 2 - 1.2); seg(ft, (X - math.cos(a) * p['w'] * .5, -Z - math.sin(a) * p['w'] * .5), (X + math.cos(a) * p['w'] * .5, -Z + math.sin(a) * p['w'] * .5), 1.0, .8, 1.2, rag=.8)
way = np.maximum(way, ft * .8) if not NEAR else bigpart(4, 'R')
oil = np.zeros((N, N), np.float32); ro = np.random.default_rng(8); C_ = [(PUMPS[0] + ro.normal(0, 1.6), -PUMPS[1] - 1.6 + ro.normal(0, .9), ro.uniform(.1, .9)) for _ in range(16)] + [(-79 + ro.normal(0, 5), 10.5 + ro.normal(0, 1.6), ro.uniform(.1, .7)) for _ in range(16)] + [(80 + ro.normal(0, 5), -10.5 + ro.normal(0, 1.4), ro.uniform(.1, .6)) for _ in range(8)] + [(ro.uniform(-100, 100), ro.uniform(-6.5, 6.5), ro.uniform(.08, .8) ** 1.5) for _ in range(60)] + [(ro.uniform(-6, 6), ro.uniform(-90, 90), ro.uniform(.08, .7) ** 1.5) for _ in range(34)] + [(q['x'] + ro.normal(0, .5), -q['z'] + ro.normal(0, .5), ro.uniform(.3, .8)) for q in props() if q['k'] in ('truck', 'barrel')]
for x, y, r in C_:
    w = win(x - 3, y - 3, x + 3, y + 3)
    if w[0].stop <= w[0].start or w[1].stop <= w[1].start: continue
    e = np.hypot(Xg[:, w[1]] - x, Yg[w[0]] - y) + (n3[w] - .5) * r * .9 + (n2[w] - .5) * r; oil[w] = np.maximum(oil[w], ro.uniform(.4, .9) * sm(r - e, 0, .12 + .5 * r * ro.random()))
# ---- paint: a tired middle line, crossings at the square, slanting parking lines
SS = 1; K_ = 1 / PX; im = Image.new('L', (N, N)); dr = ImageDraw.Draw(im); im2 = Image.new('L', (N, N)); dy = ImageDraw.Draw(im2); U = lambda x, y: ((x + SZ / 2) * K_, (SZ / 2 - y) * K_); rect = lambda D, x0, y0, x1, y1: D.rectangle([*U(x0, y1), *U(x1, y0)], fill=255)
for s in (-1, 1):
    for x in np.arange(22, 108, 4.6): rect(dy, min(s * x, s * (x + 2.4)), -.09, max(s * x, s * (x + 2.4)), .09)
    for y in np.arange(22, 96, 4.6): rect(dy, -.09, min(s * y, s * (y + 2.4)), .09, max(s * y, s * (y + 2.4)))
    for i in range(9): rect(dr, min(s * 17.9, s * 20.4), -7.3 + i * 1.75, max(s * 17.9, s * 20.4), -6.6 + i * 1.75); rect(dr, -7.3 + i * 1.75, min(s * 17.9, s * 20.4), -6.6 + i * 1.75, max(s * 17.9, s * 20.4))
for x0, x1, s in ((-62, -29, 1), (29, 62, 1), (-64, -31, -1), (30, 62, -1), (74, 88, -1)):
    for x in np.arange(x0, x1, 3.1): dr.line([U(x, s * 7.9), U(x + 1.7, s * 4.0)], fill=255, width=max(1, int(.13 * K_)))
wear = sm(n3 * .45 + n2 * .35 + n5 * .35 + .3 * np.clip(rut, 0, 1), .50, .68); white = np.asarray(im, np.float32) / 255 * (1 - wear * .94) * .85 * asph; yell = np.asarray(im2, np.float32) / 255 * (1 - wear * .9) * .85 * asph
# dust: thick in the middle of the square's edge, along kerbs, over the ends of the streets, in drifts
dust = sm(n1 * .56 + n2 * .34 + n5 * .20 + .30 * np.exp(-np.abs(d) / 1.6) + .32 * np.maximum(endx, endy) - .02, .50, .80); dust = np.maximum(dust, .85 * np.exp(-np.maximum(8 - np.minimum(np.abs(Yg) + 99 * (np.abs(Yg) > 8.2), np.abs(Xg) + 99 * (np.abs(Xg) > 8.2)), 0) / .8) * (n2 > .22)); dust = np.clip(dust, 0, 1); 
if NEAR: k_ = lambda v: np.clip(v + (n3 - .5) * 1.1 * v * (1 - v) * 2, 0, 1); dust = k_(bigpart(1, 'B')); work = bigpart(4, 'G'); grav = k_(bigpart(4, 'B')); asph = np.minimum(np.maximum(asph, 0), 1) * 0 + sm(bigpart(1, 'R') + (n3 - .5) * .5 * (bigpart(1, 'R') > .02) * (bigpart(1, 'R') < .98), .3, .7); walk = sm(bigpart(1, 'G') + (n3 - .5) * .4 * (bigpart(1, 'G') > .02) * (bigpart(1, 'G') < .98), .35, .65)
def save(i, *c): Image.fromarray((np.clip(np.stack(c, 2), 0, 1) * 255 + np.random.default_rng(1).random((N, N, 3), np.float32) * .99).astype(np.uint8)).save('%s/%s%d.png' % (OUT, TAG, i), compress_level=1)
save(1, asph, walk, dust); save(2, np.clip(rut, 0, 1), foot, oil); save(3, crack * asph, joint, np.clip(rim - foot, 0, 1)); save(4, way, work, grav); save(5, white, yell, kerb); save(6, pave, tone, bal)
if not NEAR:
    hard = np.clip(np.maximum(np.maximum(asph * (1 - dust * .7), walk), pave), 0, 1); Image.fromarray((hard * 255).astype(np.uint8)).resize((512, 512), Image.BOX).save(OUT + '/slab.png'); p = np.stack([asph * .3 + walk * .6 + pave * .5 + white * .5 + yell * .5 - joint * .3 + kerb * .3, asph * .3 + walk * .6 + pave * .4 + white * .5 + yell * .4 - joint * .3 + kerb * .3 + way * .2 - foot * .3, asph * .4 + walk * .5 + pave * .3 + white * .5 - joint * .3 + foot * .5 + bal * .5], 2); Image.fromarray((np.clip(p, 0, 1) * 255).astype(np.uint8)).resize((1400, 1400), Image.BOX).save(HERE + '/test/gmask.jpg')
print('masks %.0fs' % (time.time() - t0))
