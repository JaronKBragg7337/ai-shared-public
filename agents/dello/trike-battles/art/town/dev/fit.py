# do town.json's solids and the models agree? numbers only. python fit.py   (after export.py; draws test/fit.png)
import json, math, numpy as np; from PIL import Image, ImageDraw; from layout import *
J = json.load(open(OUTD + '/town.json')); P = np.load(HERE + '/exr/pts.npz'); S_ = J['solids'] + [dict(k='box', b=f['id'], y0=0, **{q: f[q] for q in ('x', 'z', 'hw', 'hd', 'a', 'h')}) for f in J['fronts']]; low = [s for s in S_ if s.get('y0', 0) < 1.6 and s['h'] > .3]
def dist(s, X, Z):
    if s['k'] == 'round': return np.maximum(np.hypot(X - s['x'], Z - s['z']) - s['r'], 0)
    c, k = math.cos(s['a']), math.sin(s['a']); dx, dz = X - s['x'], Z - s['z']; u = c * dx - k * dz; v = k * dx + c * dz; return np.hypot(np.maximum(np.abs(u) - s['hw'], 0), np.maximum(np.abs(v) - s['hd'], 0))
tot = 0; im = Image.new('RGB', (3000, 3000), (30, 30, 30)); d = ImageDraw.Draw(im); K = 10; T3 = lambda x, z: ((x + 150) * K, (z + 150) * K)
def corners(s): c, k = math.cos(s['a']), math.sin(s['a']); return [T3(s['x'] + c * u + k * v, s['z'] - k * u + c * v) for u, v in ((-s['hw'], -s['hd']), (s['hw'], -s['hd']), (s['hw'], s['hd']), (-s['hw'], s['hd']))]
for s in low: d.polygon(corners(s), fill=(70, 70, 110)) if s['k'] == 'box' else d.ellipse((*T3(s['x'] - s['r'], s['z'] - s['r']), *T3(s['x'] + s['r'], s['z'] + s['r'])), fill=(70, 70, 110))
for n in P.files:
    q = P[n]; X, Z, Y_ = q[:, 0], -q[:, 1], q[:, 2]; D = np.full(len(q), 9.)
    for s in low: D = np.minimum(D, np.where((Y_ > s.get('y0', 0) - .1), dist(s, X, Z), 9.))
    o = D > .37; [d.point(T3(x, z), fill=(255, 90, 60)) for x, z in zip(X[o], Z[o])]
    if o.sum():   # groups of stray points
        g = {}; [g.setdefault((round(x / 1.0), round(z / 1.0)), []).append((x, z, y, e)) for x, z, y, e in zip(X[o], Z[o], Y_[o], D[o])]
        for (a, b), v in sorted(g.items(), key=lambda t: -len(t[1]))[:6]:
            if len(v) >= 12:
                m = np.mean(v, 0); w = ''
                if n[2:] in BP: p = BP[n[2:]]; u = R(p['a']); dx, dy = m[0] - p['x'], -(m[1] - p['z']); w = 'in the building (%.1f, %.1f)' % (math.cos(u) * dx + math.sin(u) * dy, -math.sin(u) * dx + math.cos(u) * dy)
                print(n, 'model without a solid: %d points round x %.1f z %.1f y %.1f, off by up to %.2f' % (len(v), m[0], m[1], m[2], max(t[3] for t in v)), w); tot += 1
    if n[2:] in BP:   # solids with nothing in them
        for s in [s for s in low if s.get('b') == n[2:]]:
            m = dist(s, X, Z) < .06; m &= (Y_ < s['h'] + .2)
            if m.sum() < 4: print(n, 'solid without a model:', s); tot += 1
A = np.concatenate([P[n] for n in P.files])
for l in J['loot'] + J.get('open_loot', []):   # is each loot place empty?
    hw, hd, hh = dict(crate=(.36, .24, .5), toolbox=(.24, .12, .28), cells=(.17, .15, .28), safe=(.42, .37, 1.1))[l['k']]; s = dict(k='box', x=l['x'], z=l['z'], a=l['a'], hw=hw, hd=hd); m = (dist(s, A[:, 0], -A[:, 1]) < .001) & (A[:, 2] > l['y'] + .06) & (A[:, 2] < l['y'] + hh)
    if m.sum() > 3: print('loot place not empty:', l, int(m.sum()), 'points'); tot += 1
im.save(HERE + '/test/fit.png'); print('MISMATCHES', tot)
