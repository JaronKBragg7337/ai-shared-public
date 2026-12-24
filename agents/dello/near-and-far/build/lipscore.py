# How well do the drawn lips match the sound?  python lipscore.py <date>     old = live now, new = lips.py
import json, sys, os, numpy as np, io, contextlib; D = sys.argv[1] if len(sys.argv) > 1 else '2026-12-23'; sys.argv = ['x', D]; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import lips as Z
from math import erf; G = json.load(open(Z.R + '/out/lipgeo.json')); LG = {}
for w, g in G.items():
    X = np.array([[p['x'], p['y'], p['z']] for p in g['pts']]); d = np.array([p['d'] for p in g['pts']]); U = g['units']; o = d[:, U.index('open'), 1]; s = (np.abs(X[:, 0]) < .0035) & (X[:, 2] > (.1795 if w == 'nora' else .1945)); y0 = 1.1845 if w == 'nora' else 1.1885; up = s & (o > -.001) & (np.abs(X[:, 1] - y0) < .0032); lo = s & (o < -.02) & (np.abs(X[:, 1] - y0) < .0040); LG[w] = (U, X[up, 1], d[up, :, 1], X[lo, 1], d[lo, :, 1])
def gap(who, M, ch):          # millimetres between the lips in the middle
    U, a, da, b, db = LG[who]; W = np.zeros((len(M), len(U)));
    for i, c in enumerate(ch):
        if c in U: W[:, U.index(c)] = M[:, i]
    return ((a[None] + W @ da.T).min(1) - (b[None] + W @ db.T).max(1)) * 1000
V0 = {'A': dict(open=.45, up=.10), 'E': dict(open=.30, wide=.28, up=.14, part=.04), 'I': dict(open=.16, part=.12, wide=.42, up=.10, smile=.12), 'O': dict(open=.35, purse=.52, out=.32), 'U': dict(open=.13, purse=.74, out=.55), 'M': dict(press=.85, open=-.05), 'F': dict(open=.06, press=.22, up=.30), 'L': dict(open=.24, part=.06, up=.06), 'S': dict(open=.10, part=.16, wide=.20, up=.10), 'R': dict(open=.16, purse=.46, part=.08, out=.22), 'K': dict(open=.19, part=.10, wide=.12, up=.05), '-': {}}; C0 = ['open', 'part', 'smile', 'wide', 'purse', 'out', 'press', 'up']; er = np.vectorize(erf)
def old(v, T):
    t = np.cumsum(v['lips'][1]) / 1000; K = v['lips'][0]; M = np.zeros((len(T), len(C0))); tot = np.zeros(len(T))
    for i, k in enumerate(K):
        a, b = t[i], (t[i + 1] if i + 1 < len(K) else t[i] + .12); s = .042 if k in 'MF' else .058; w = .5 * (er((max(b - .025, a + .02) - T) / (s * 1.4142)) - er((a - .025 - T) / (s * 1.4142))) * (1.7 if k == 'M' else 1)
        if k != '-': tot += w
        for u, z in V0[k].items(): M[:, C0.index(u)] += z * w
    M /= np.maximum(tot, 1)[:, None]; M[:, C0.index('press')] += .3 * np.maximum(0, 1 - tot); return M
def score(name, get, ch, late=0.):
    shut = []; lagc = []; vo = []; tn = []
    for v in Z.V:
        n = v['n']; T, M1, p, k = Z.curves(n, v['who'], True); M = get(v, T, M1); g = gap(v['who'], M, ch); g = np.interp(T - late, T, g); hf, lf, mf, dur = Z.FE[n]; tt = np.arange(len(lf)) / 200; e = np.exp(np.interp(T, tt, lf, left=lf.min(), right=lf.min()) * .5); q = (T > 0) & (T < dur)
        for a, b, c, s in p:
            z = (T >= (a + b) / 2 - .035) & (T <= (a + b) / 2 + .035)
            if not z.any(): continue
            if c in 'pbm':
                shut.append(g[z].min())
                if name == 'new' and g[z].min() >= .6 and 'why' in os.environ: print(n, c, round(a, 2), round(b, 2), 'gap %.1f' % g[z].min(), dict(zip(ch, np.round(M[np.where(z)[0][np.argmin(g[z])]], 2))))
            if c in Z.VOW and s == 2: vo.append(g[z].max())
            if c in 'sztdn': tn.append(np.median(g[z]))
        r = [np.corrcoef(np.roll(g, -j)[q], e[q])[0, 1] for j in range(-10, 11)]; lagc.append(r)
    r = np.mean(lagc, 0); j = int(np.argmax(r)); shut = np.array(shut); print('%-34s lips really shut on p b m: %3.0f%%  | gap: strong vowels %4.1f mm, t d n s z %4.1f mm | follows loudness %.2f, best if moved %+d ms' % (name, 100 * np.mean(shut < .6), np.median(vo), np.median(tn), r[10], -(j - 10) * 20))
if __name__ == '__main__':
    score('live now', lambda v, T, M: old(v, T), C0); score('live now, seen 50 ms late', lambda v, T, M: old(v, T), C0, .05); score('new', lambda v, T, M: M, Z.CH)
