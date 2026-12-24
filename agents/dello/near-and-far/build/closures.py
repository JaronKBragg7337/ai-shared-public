# For every b/p (lips shut) and s/sh (hiss): how far is the stated moment from the moment you can hear?   python closures.py <date>
import json, sys, os, numpy as np; sys.argv = [sys.argv[0], sys.argv[1] if len(sys.argv) > 1 else '2026-12-23']; import io, contextlib
with contextlib.redirect_stdout(io.StringIO()): exec(open(os.path.dirname(os.path.abspath(__file__)) + '/phoncheck.py', encoding='utf8').read())
V = json.load(open(R + '/out/%s/voice.json' % D, encoding='utf8')); BAD = set()
def dip(n, t, kind, span=.14):          # the nearest strongest dip in loudness (lips shut) or the middle of the nearest hiss
    hf, lf = FE[n]; s = (lf if kind == 'M' else -(hf - lf)); i = int(round(t * 200)); k = int(span * 200); a = max(0, i - k); y = s[a:i + k + 1]
    if len(y) < 10: return None
    j = int(np.argmin(y + .0008 * (np.arange(a, a + len(y)) - i) ** 2)); d = np.median(s[max(0, a - 10):i + k + 10]) - y[j]
    return ((a + j) / 200 - t) * 1000 if d > 1.5 else None
def report(name, ev):
    for kind in 'MS':
        q = np.array([v for v in (dip(n, t, kind) for n, t, k in ev if k == kind) if v is not None]); print('%-26s %s  %4d heard; the sound is %+4.0f ms from the stated middle (half of them within %.0f ms of that)' % (name, {'M': 'lips shut', 'S': 'hiss     '}[kind], len(q), np.median(q), np.median(np.abs(q - np.median(q)))))
old = []
for v in V:
    if v['n'] in BAD: continue
    t = np.cumsum(v['lips'][1]) / 1000; k = v['lips'][0]; old += [(v['n'], (t[i] + t[min(i + 1, len(t) - 1)]) / 2, k[i]) for i in range(len(k)) if k[i] == 'S' or k[i] == 'M']
new = [(n, (a + b) / 2, 'M' if c in 'pb' else 'S') for n, p in enumerate(P) if n not in BAD for a, b, c in p if c in 'pbsʃzʧ']
report('live now (guessed)', old); report('voice maker, raw', new); report('voice maker, 75 ms sooner', [(n, t - .075, k) for n, t, k in new])
