# How well do Joe's drawn lips match his voice?  python score.py <NewsAudio day>    before = guessed inside each word, new = night/mouth.py
import json, sys, numpy as np, soundfile as sf; from math import erf; sys.path.insert(0, 'night'); import mouth as Z; D = sys.argv[1]
G = json.load(open('out/lipgeo.json')); X = np.array([[p['x'], p['y'], p['z']] for p in G['pts']]); d = np.array([p['d'] for p in G['pts']]); U = G['units']; y = X[:, 1] - G['y0']; o = d[:, U.index('open'), 1]; s = (np.abs(X[:, 0]) < .0035) & (X[:, 2] > .1499); up = s & (o > -.002) & (y < .005) & (y > .0004); lo = s & (o < -.02) & (y > -.0045)
def gap(M, ch):          # millimetres between the lips in the middle
    W = np.zeros((len(M), len(U)))
    for i, c in enumerate(ch):
        if c in U: W[:, U.index(c)] = M[:, i]
    return ((X[up, 1][None] + W @ d[up, :, 1].T).min(1) - (X[lo, 1][None] + W @ d[lo, :, 1].T).max(1)) * 1000
V0 = {'A': dict(open=.62, up=.10), 'E': dict(open=.40, wide=.30, up=.14, part=.04), 'I': dict(open=.22, part=.12, wide=.46, up=.10, smile=.12), 'O': dict(open=.46, purse=.55, out=.35), 'U': dict(open=.16, purse=.78, out=.60), 'M': dict(press=.85, open=-.05), 'F': dict(open=.06, press=.22, up=.30), 'L': dict(open=.32, part=.06, up=.06), 'S': dict(open=.11, part=.16, wide=.22, up=.10), 'R': dict(open=.20, purse=.50, part=.08, out=.25), 'K': dict(open=.26, part=.10, wide=.12, up=.05), '-': {}}; C0 = ['open', 'part', 'smile', 'wide', 'purse', 'out', 'press', 'up']; er = np.vectorize(erf)
def old(l, T):
    t = np.cumsum(l['lips'][1]) / 1000; K = l['lips'][0]; M = np.zeros((len(T), len(C0))); tot = np.zeros(len(T))
    for i, k in enumerate(K):
        a, b = t[i], (t[i + 1] if i + 1 < len(K) else t[i] + .12); s_ = (.042 if k in 'MF' else .058) * 1.4142; w = .5 * (er((max(b - .025, a + .02) - T) / s_) - er((a - .025 - T) / s_)) * (1.7 if k == 'M' else 1); tot += w
        for u, z in V0[k].items(): M[:, C0.index(u)] += z * w
    q = np.maximum(0, 1 - tot); M = M / np.maximum(tot, 1)[:, None] * .85; M[:, C0.index('press')] += .42 * q; return M
plan = json.load(open(D + '/plan.json', encoding='utf8')); day = json.load(open('out/day-before/day.json', encoding='utf8')); lips = {p['file']: l for p, l in zip(plan['lines'], day['lines'])}; H = json.load(open('out/heard.json', encoding='utf8')); NM = np.load('out/M.npz')
def score(name, get, ch):
    shut, vo, tn, lag = [], [], [], []
    for f, p in H.items():
        M1 = NM[f]; T = np.arange(len(M1)) / Z.FPS - Z.PRE; M = get(f, T, M1); g = gap(M, ch); w, sr = sf.read(D + '/' + f, dtype='f4'); hf, lf, mf, dur = Z.bands(Z.mono24(w, sr)); e = np.exp(np.interp(T, np.arange(len(lf)) / 200, lf, left=lf.min(), right=lf.min()) * .5); q = (T > 0) & (T < dur - .9)
        for a, b, c, s_ in p:
            z = np.abs(T - (a + b) / 2) <= .035
            if not z.any(): continue
            if c in 'pbm': shut.append(g[z].min())
            if c in Z.VOW and s_ == 2: vo.append(g[z].max())
            if c in 'sztdn': tn.append(np.median(g[z]))
        lag.append([np.corrcoef(np.roll(g, -j)[q], e[q])[0, 1] for j in range(-10, 11)])
    r = np.mean(lag, 0); j = int(np.argmax(r)); shut = np.array(shut); print('%-8s lips shut on p b m: %3.0f%% of %d (left open, middle %.1f mm) | strong vowels %4.1f mm, biggest %4.1f | t d n s z %4.1f mm | follows loudness %.2f, best if moved %+d ms' % (name, 100 * np.mean(shut < .6), len(shut), np.median(shut), np.median(vo), np.percentile(vo, 98), np.median(tn), r[10], -(j - 10) * 20)); return shut
print('at rest the lips are', round(float(gap(np.zeros((1, 1)), ['open'])[0]), 2), 'mm apart;', up.sum(), lo.sum(), 'points'); score('before', lambda f, T, M: old(lips[f], T), C0); score('new', lambda f, T, M: M, Z.CH)
