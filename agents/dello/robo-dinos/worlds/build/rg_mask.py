# paints what people and machines did to the yard's ground: concrete, dust, tyre lines, robot feet, faded paint, oil. Plain numpy, no graphics card. -> exr/range_m1..m3.png (4096, 320 m, up = +Y)
import numpy as np, math, os, sys, time; from PIL import Image, ImageDraw, ImageFont
from rg_layout import *
NEAR = len(sys.argv) > 1 and sys.argv[1] == 'pad'   # 'pad' = the middle 80 m again, four times as sharp -> range_p1..p5.png
N = 4096; S = 80.0 if NEAR else 320.0; CX, CY = (0.0, 14.0) if NEAR else (0.0, 0.0); PX = S / N; FS = .28 if NEAR else 1.0; TAG = 'range_p' if NEAR else 'range_m'; OUT = os.path.dirname(os.path.abspath(__file__)) + '/../exr'; rng = np.random.default_rng(77); t0 = time.time()
ax = (np.arange(N, dtype=np.float32) + .5) * PX - S / 2; Xg = ax[None, :] + CX; Yg = -ax[:, None] + CY
def noise(beta, lo=0, seed=0, hi=None):
    """cloud noise, 0..1, even spread; lo = largest blob in metres, hi = smallest"""
    r = np.random.default_rng(seed); f = np.fft.rfft2(r.standard_normal((N, N), np.float32)); ky = np.fft.fftfreq(N, PX)[:, None]; kx = np.fft.rfftfreq(N, PX)[None]; k = np.sqrt(kx * kx + ky * ky).astype(np.float32); w = 1 / np.maximum(k, 1 / S) ** beta
    if lo: w = w * (1 - np.exp(-(k * lo) ** 2))
    if hi: w = w * np.exp(-(k * hi) ** 2 * .5)
    a = np.fft.irfft2(f * w, (N, N)).astype(np.float32); a = (a - a.mean()) / a.std(); return 1 / (1 + np.exp(-1.7 * a))
sm = lambda x, a, b: (lambda t: t * t * (3 - 2 * t))(np.clip((x - a) / (b - a), 0, 1))
n1 = noise(1.6, 24, 1); n2 = noise(1.3, 5, 2); n3 = noise(.9, 1.2, 3); n4 = noise(1.5, 60, 4); n5 = noise(1.4, 9, 5); print('noise %.0fs' % (time.time() - t0), flush=True)
def box(x0, y0, x1, y1): return np.maximum(np.maximum(x0 - Xg, Xg - x1), np.maximum(y0 - Yg, Yg - y1))   # distance outside (+) or inside (-)
def win(x0, y0, x1, y1):
    x0, x1, y0, y1 = x0 - CX, x1 - CX, y0 - CY, y1 - CY; i0, i1 = int((x0 + S / 2) / PX), int((x1 + S / 2) / PX) + 1; j0, j1 = int((S / 2 - y1) / PX), int((S / 2 - y0) / PX) + 1; return slice(max(j0, 0), max(min(j1, N), 0)), slice(max(i0, 0), max(min(i1, N), 0))
pad = box(*PAD); apr = np.minimum(box(*APRON), box(HALL['x0'] - .3, HALL['y0'] - .5, HALL['x1'] + .3, HALL['y1'] + .3)); d = np.minimum(pad, apr); ragged = (n2 - .5) * .9 + (n3 - .5) * .5
# corners of slabs broken off along the outside
chip = np.zeros((N, N), np.float32)
for i in range(46):
    s_ = rng.integers(4); u = rng.uniform(-1, 1); x, y = [(30, u * 22), (-30, u * 22), (u * 30, 22), (u * 30, -22)][s_]; r = rng.uniform(.3, 1.5) ** 1.3; w = win(x - 3, y - 3, x + 3, y + 3); q = np.hypot(Xg[:, w[1]] - x, (Yg[w[0]] - y)) - r; chip[w] = np.maximum(chip[w], sm(-q + (n3[w] - .5) * .9, 0, .25))
conc = sm(-(d + .05 + np.maximum(ragged, -.1) * .28), 0, .10) * (1 - chip * (apr > .2)); inside = sm(-box(HALL['x0'], HALL['y0'] - .2, HALL['x1'], HALL['y1']), 0, 1.5)
# dust that blew over the edges and lies in long drifts
edge = np.clip(-d, 0, 60); dust = sm(n1 * .62 + n2 * .38 + .42 * np.exp(-edge / 3.0) - .10, .48, .78) * (1 - inside * .75); dust = np.maximum(dust, .75 * np.exp(-edge / .7) * (n2 > .3))
# slab joints and cracks
jt = np.zeros((N, N), np.float32); sx, sy = 5.0, 5.5
fx = np.abs((Xg - PAD[0]) / sx - np.round((Xg - PAD[0]) / sx)) * sx; fy = np.abs((Yg - PAD[1]) / sy - np.round((Yg - PAD[1]) / sy)) * sy; wob = (n3 - .5) * .05; JW, JS = (.022, .016) if NEAR else (.075, .06); wob = wob * (.35 if NEAR else 1); jt = np.maximum(sm(JW + wob - fx, 0, JS), sm(JW + wob - fy, 0, JS)) * (.55 + .45 * n2)
tone = np.random.default_rng(5).random((64, 64)); ti = np.floor((Xg - PAD[0]) / sx).astype(int) % 64; tj = np.floor((Yg - PAD[1]) / sy).astype(int) % 64; slab = tone[tj, ti].astype(np.float32); slab = np.where(slab > .90, 1.0, slab * .72)   # a few newer pale slabs
def seg(img, p, q, r, v=1.0, soft=.08, mx=True, rag=None):
    soft = soft * FS; m = r + soft + .2; w = win(min(p[0], q[0]) - m, min(p[1], q[1]) - m, max(p[0], q[0]) + m, max(p[1], q[1]) + m)
    if w[0].stop <= w[0].start or w[1].stop <= w[1].start: return
    X, Y = Xg[:, w[1]], Yg[w[0]]; dx, dy = q[0] - p[0], q[1] - p[1]; t = np.clip(((X - p[0]) * dx + (Y - p[1]) * dy) / (dx * dx + dy * dy + 1e-9), 0, 1); e = np.hypot(X - p[0] - t * dx, Y - p[1] - t * dy); e = e if rag is None else e + (n3[w] - .5) * rag; k = v * sm(r + soft - e, 0, 2 * soft); img[w] = np.maximum(img[w], k) if mx else img[w] + k
crack = np.zeros((N, N), np.float32)
for i in range(34):
    x, y = rng.uniform(-29, 29), rng.uniform(-21, 21); a = rng.uniform(0, 6.28); L = rng.uniform(2, 9); p = (x, y)
    for k in range(int(L / .35)): a += rng.normal(0, .32); q = (p[0] + math.cos(a) * .35, p[1] + math.sin(a) * .35); seg(crack, p, q, .012, .9, .05); p = q
# ---- wheels and feet
def smooth(pts, step=.6):
    P = np.array(pts, float); out = []
    for i in range(len(P) - 1):
        p0, p1, p2, p3 = P[max(i - 1, 0)], P[i], P[i + 1], P[min(i + 2, len(P) - 1)]; n = max(2, int(np.linalg.norm(p2 - p1) / step))
        for t in np.linspace(0, 1, n, endpoint=False): out.append(.5 * ((2 * p1) + (-p0 + p2) * t + (2 * p0 - 5 * p1 + 4 * p2 - p3) * t * t + (-p0 + 3 * p1 - 3 * p2 + p3) * t ** 3))
    return np.array(out + [P[-1]])
road = np.zeros((N, N), np.float32); rut = np.zeros((N, N), np.float32); rub = np.zeros((N, N), np.float32)
for pts, w_, np_ in TRACKS:
    P = smooth(pts); 
    for p, q in zip(P[::2], P[2::2]): seg(road, p, q, 2.3, 1, 1.5)
    for k in range(np_):
        o = np.cumsum(rng.normal(0, .10, len(P))); o = o - np.linspace(o[0], o[-1], len(o)) + rng.normal(0, .55); T = np.gradient(P, axis=0); T /= np.linalg.norm(T, axis=1, keepdims=True); Nn = np.stack([-T[:, 1], T[:, 0]], 1); s = rng.uniform(.35, .9); fade = .55 + .45 * np.sin(np.arange(len(P)) * rng.uniform(.03, .09) + k)
        for sd in (-1, 1):
            Q = P + Nn * (o + sd * w_ / 2)[:, None]
            for i in range(len(Q) - 1): seg(rut, Q[i], Q[i + 1], .13, s * fade[i], .07, rag=.12)
for k in range(26):  # rubber lines where machines turned on the pad
    a = rng.uniform(0, 6.28); p = np.array([rng.uniform(-26, 26), rng.uniform(-19, 18)]); c = rng.normal(0, .05); s = rng.uniform(.12, .5); L = int(rng.uniform(8, 40))
    for i in range(L):
        a += c * .5 + rng.normal(0, .01); q = p + np.array([math.cos(a), math.sin(a)]) * .5; n_ = np.array([-math.sin(a), math.cos(a)]); f = s * math.sin(math.pi * (i + .5) / L) ** .5
        for sd in (-.85, .85): seg(rub, p + n_ * sd, q + n_ * sd, .11, f, .06, rag=.1)
        p = q
foot = np.zeros((N, N), np.float32); claw = np.zeros((N, N), np.float32)
def print3(x, y, a, s, v):  # one three-toed foot, about 1.5 m
    f = np.array([math.cos(a), math.sin(a)]); n = np.array([-f[1], f[0]]); c = np.array([x, y]); tip = []
    seg(foot, c - f * .28 * s, c + f * .05 * s, .24 * s, v, .10)
    for an, L in ((-.52, .72), (0, .92), (.52, .72)): e = c + (f * math.cos(an) + n * math.sin(an)) * L * s; seg(foot, c, e, .115 * s, v, .09); tip.append((e, f * math.cos(an) + n * math.sin(an)))
    return tip
for pts, wd in FEET:
    P = smooth(pts, .5); L = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]); k = 0
    for l in np.arange(1, L[-1] - 1, 2.35):
        i = int(np.searchsorted(L, l)); t = P[min(i + 1, len(P) - 1)] - P[i - 1]; a = math.atan2(t[1], t[0]); s = 1 if k % 2 else -1; k += 1; x, y = P[i] + np.array([-math.sin(a), math.cos(a)]) * s * wd * .55 + rng.normal(0, .12, 2); v = rng.uniform(.45, 1)
        for e, dr in print3(x, y, a + s * -.10 + rng.normal(0, .06), rng.uniform(.95, 1.1), v):
            if rng.random() < .55: seg(claw, e, e + dr * rng.uniform(.2, .8), .012, rng.uniform(.4, 1), .04)
for i in range(95):  # drag and claw scratches on the concrete
    x, y = rng.uniform(-28, 28), rng.uniform(-20, 21); a = rng.uniform(0, 6.28); L = rng.uniform(.5, 2.6); v = rng.uniform(.35, 1); c = rng.normal(0, .15)
    for o in ((-.34, 0, .34) if rng.random() < .7 else (0,)):
        p = np.array([x - math.sin(a) * o, y + math.cos(a) * o]); b = a
        for k in range(int(L / .25)): b += c * .25; q = p + np.array([math.cos(b), math.sin(b)]) * .25; seg(claw, p, q, .012, v, .04); p = q
# ---- oil and wet dirt spots, most where the robots park and in the hall
oil = np.zeros((N, N), np.float32); C_ = [(x + rng.normal(0, 1.6), 14.6 + rng.normal(0, 3.4), rng.uniform(.08, 1) ** 2 * 1.3 + .1) for x, _ in BAYS for _k in range(17)] + [(7 + rng.normal(0, 3), 42 + rng.normal(0, 6), rng.uniform(.1, 1) ** 2 * 1.1 + .1) for _ in range(30)] + [(rng.uniform(-28, 28), rng.uniform(-20, 20), rng.uniform(.1, .8) ** 2 + .06) for _ in range(46)] + [(GEN[0] + rng.normal(0, .8), GEN[1] + rng.normal(0, 1.4), .7) for _ in range(5)] + [(FUEL[0] - 1.4, FUEL[1], 1.2), (18.7, 31.2, 1.3), (-31, 47, 1.2), (43, 35, 1.4), (37.4, -34.6, .8)]
for x, y, r in C_: w = win(x - 3, y - 3, x + 3, y + 3); e = np.hypot(Xg[:, w[1]] - x, Yg[w[0]] - y) + (n3[w] - .5) * r * .9 + (n2[w] - .5) * r; v = rng.uniform(.4, .95); oil[w] = np.maximum(oil[w], v * sm(r - e, 0, .12 + .5 * r * rng.random()))
scor = np.zeros((N, N), np.float32)   # burnt rings where shots landed, most on the range
for i in range(44):
    if i < 34: x, y = rng.uniform(50, 86), rng.normal(-6, 9)
    else: x, y = rng.uniform(-75, 40), rng.uniform(-70, -28)
    r = rng.uniform(.5, 2.6); w = win(x - 7, y - 7, x + 7, y + 7); X, Y = Xg[:, w[1]] - x, Yg[w[0]] - y; an = np.arctan2(Y, X); e = np.hypot(X, Y) / r * (1 + .35 * np.sin(an * rng.integers(5, 11) + rng.uniform(0, 6)) * (n3[w]) + (n3[w] - .5) * .9); v = rng.uniform(.3, .85); scor[w] = np.maximum(scor[w], v * (np.exp(-e ** 2 * 1.1) * .8 + .5 * np.exp(-((e - .55) / .22) ** 2)))
# ---- paint, drawn big then worn away
SS = 2; pim = Image.new('L', (int(70 / PX) * SS, int(50 / PX) * SS)); pw = ImageDraw.Draw(pim); yim = Image.new('L', pim.size); py_ = ImageDraw.Draw(yim); k = SS / PX; U = lambda x, y: ((x + 35) * k, (25 - y) * k)
def rect(d_, x0, y0, x1, y1): d_.rectangle([*U(x0, y1), *U(x1, y0)], fill=255)
cx, cy, r = RING
for rr, wd in ((r, .55), (r * .56, .28)): pw.ellipse([*U(cx - rr, cy + rr), *U(cx + rr, cy - rr)], outline=255, width=int(wd * k))
for a in range(0, 360, 45): c, s = math.cos(math.radians(a)), math.sin(math.radians(a)); pw.line([U(cx + c * (r + .35), cy + s * (r + .35)), U(cx + c * (r + 1.7), cy + s * (r + 1.7))], fill=255, width=int(.35 * k))
W_, y0, y1 = BAY; ft = 'C:/Windows/Fonts/bahnschrift.ttf'
for x, n in BAYS:
    for s in (-1, 1): rect(pw, x + s * W_ / 2 - .13, y0, x + s * W_ / 2 + .13, y1 - .5)
    for i in range(8): u = x - W_ / 2 + i * W_ / 8; py_.polygon([U(u + .1, y0), U(u + .68, y0), U(u + 1.02, y0 + .55), U(u + .44, y0 + .55)], fill=255)
    f = ImageFont.truetype(ft, int(3.3 * k)); f.set_variation_by_axes([700, 100]) if hasattr(f, 'set_variation_by_axes') else None; b = pw.textbbox((0, 0), str(n), font=f); q = U(x - W_ / 2 + 1.7, y0 + 2.6); pw.text((q[0] - (b[0] + b[2]) / 2, q[1] - (b[1] + b[3]) / 2), str(n), font=f, fill=255)
    rect(pw, x - .10, y0 + 4.4, x + .10, y0 + 8.5); rect(pw, x - 1.2, y1 - 2.2, x + 1.2, y1 - 1.95)
for s in (-1, 1): rect(py_, s * 28.6 - .09, -20.6, s * 28.6 + .09, 7.4)
rect(py_, -28.6, -20.69, 28.6, -20.51)
for i in range(9): rect(py_, HALL['door'][0] - 1.5, 22.4 + i * .8, HALL['door'][0] - 1.3, 22.9 + i * .8); rect(py_, HALL['door'][1] + 1.3, 22.4 + i * .8, HALL['door'][1] + 1.5, 22.9 + i * .8)
def blit(o, a, x0, y1):   # picture a with its left edge at x0 and top edge at y1
    i = int(round((x0 - CX + S / 2) / PX)); j = int(round((S / 2 - (y1 - CY)) / PX)); J0, J1 = max(j, 0), min(j + a.shape[0], N); I0, I1 = max(i, 0), min(i + a.shape[1], N)
    if J1 > J0 and I1 > I0: o[J0:J1, I0:I1] = np.maximum(o[J0:J1, I0:I1], a[J0 - j:J1 - j, I0 - i:I1 - i])
    return o
def put(im):
    return blit(np.zeros((N, N), np.float32), np.asarray(im.resize((im.width // SS, im.height // SS), Image.BOX), np.float32) / 255, -35, 25)
white, yell = put(pim), put(yim)
def add(o, im, b): return o
him = Image.new('L', pim.size); hd = ImageDraw.Draw(him); U2 = lambda x, y: ((x + 28) * k, (67 - y) * k)
for x in (HALL['x0'] + 2.5, HALL['x1'] - 2.7): hd.rectangle([*U2(x - .07, 52), *U2(x + .07, 31)], fill=255)
blit(yell, np.asarray(him.resize((him.width // SS, him.height // SS), Image.BOX), np.float32) / 255, -28, 67)
wear = sm(n3 * .45 + n2 * .35 + n5 * .35 + .25 * np.clip(rub, 0, 1) + .2 * claw, .50, .70); white = white * (1 - wear * .93) * .85; yell = yell * (1 - wear * .88) * .9
fire = np.zeros((N, N), np.float32); seg(fire, (38.2, -22), (38.2, 11), .13, .75, .08, rag=.25); fire *= sm(n3 * .5 + n2 * .5, .35, .6)
im = Image.new('L', (int(40 / PX) * 2, int(50 / PX) * 2)); dr = ImageDraw.Draw(im); f = ImageFont.truetype(ft, int(2.6 * k)); f.set_variation_by_axes([700, 100])
for n, y in ((1, 6.5), (2, -1.5), (3, -9.5), (4, -17.5)): t = Image.new('L', (int(4 * k), int(4 * k))); ImageDraw.Draw(t).text((2 * k, 2 * k), str(n), font=f, fill=255, anchor='mm'); t = t.rotate(-90); im.paste(t, (int((41.6 - 2 - 30) * k), int((25 - y - 2) * k)))
num = blit(np.zeros((N, N), np.float32), np.asarray(im.resize((im.width // 2, im.height // 2), Image.BOX), np.float32) / 255, 30, 25); fire = np.maximum(fire, num * .8 * sm(n3 * .55 + n2 * .45, .32, .55)); white = np.maximum(white, fire)
# ---- worked ground: around the pad, in the maze, on the range and near the things; the loose gravel that people spread
r_ = np.hypot(Xg, Yg); work = sm(12 - pad - (n1 - .5) * 9, 0, 9); 
for x, y, rr in [(-56, 2, 26), (-60, -26, 16), (-60, 30, 17), (62, -6, 25), (46, -8, 18), (7, 42, 22), (30, -48, 9), (-14, -46, 12), (28, 34, 12), (-14, 36, 9), (0, -60, 14), (-20, -76, 7)]: work = np.maximum(work, sm(rr - np.hypot(Xg - x, Yg - y) + (n1 - .5) * 14 + (n2 - .5) * 5, 0, 8))
work = np.maximum(work, road) * (1 - sm(r_, 104, 122) * (1 - road)); grav = work * sm(n5 * .6 + n1 * .4, .42, .66)
def save(nm, *c): Image.fromarray((np.clip(np.stack(c, 2), 0, 1) * 255 + np.random.default_rng(1).random((N, N, 3), np.float32) * .99).astype(np.uint8)).save('%s/%s.png' % (OUT, nm), compress_level=1)
if NEAR:   # the big soft shapes come from the whole-yard picture, so the sharp middle melts into it
    Image.MAX_IMAGE_PIXELS = None; q0, r0 = int((CX - S / 2 + 160) / .078125), int((160 - CY - S / 2) / .078125); BIG = {i: Image.open('%s/range_m%d.png' % (OUT, i)).crop((q0, r0, q0 + 1024, r0 + 1024)) for i in (1, 2, 4, 5)}; low = lambda i, c: np.asarray(BIG[i].getchannel(c).resize((N, N), Image.BICUBIC), np.float32) / 255; k_ = lambda v: np.clip(v + (n3 - .5) * 1.1 * v * (1 - v) * 2, 0, 1)
    dust = k_(low(2, 'B')); work = low(1, 'G'); grav = k_(low(4, 'G')); rd_ = low(5, 'R'); scor = low(5, 'G'); rub = np.maximum(rub, 0)
save(TAG + '1', conc, work, white); save(TAG + '2', yell, np.maximum(oil, rub * .55), dust); save(TAG + '3', np.clip(rut + foot * .9, 0, 1), np.maximum(jt, crack * .8) * (conc > .3), claw); save(TAG + '4', slab, grav, rub)
if NEAR: save(TAG + '5', rd_, scor, n1); print('pad masks %.0fs' % (time.time() - t0)); sys.exit()
rd_ = np.zeros((N, N), np.float32)   # the packed middle of the ways: broad, soft, paler
for pts, w_, np_ in TRACKS:
    P = smooth(pts, 1.2); [seg(rd_, p, q, 1.5, 1, 1.3) for p, q in zip(P, P[1:])]
for i in range(30):   # places where many feet and wheels turned
    x, y = [(rng.normal(0, 34), rng.normal(-2, 26)), (rng.normal(-55, 9), rng.normal(2, 22)), (rng.normal(56, 12), rng.normal(-6, 10))][i % 3]; k_ = rng.uniform(3, 8); w = win(x - 14, y - 14, x + 14, y + 14); e = np.hypot(Xg[:, w[1]] - x, Yg[w[0]] - y) / k_ + (n2[w] - .5) * 1.1; rd_[w] = np.maximum(rd_[w], .7 * sm(1.2 - e, 0, .9))
save(TAG + '5', rd_ * (.55 + .45 * n2), np.clip(scor, 0, 1) * (conc < .5), n1)
if NEAR: print('pad masks %.0fs' % (time.time() - t0)); sys.exit()
w = win(-60, -40, 60, 60); p = np.stack([conc * .5 + white * .5 + yell * .4 + claw * .2 - oil * .3 - np.maximum(jt, crack) * conc * .3 - rub * .2, conc * .5 + white * .5 + yell * .3 - oil * .3 - np.maximum(jt, crack) * conc * .3 + rut * .3 - rub * .2, conc * .45 + white * .5 - dust * .3 + foot * .5 - rub * .2], 2); Image.fromarray((np.clip(p, 0, 1) * 255).astype(np.uint8)).resize((1600, 1600), Image.BOX).save(OUT + '/../test/range_mask.jpg'); print('masks %.0fs' % (time.time() - t0))
