# numbers only: does town.json make sense? python check_json.py   -> prints problems, draws test/map.png and test/rooms.png
import json, math, numpy as np, sys; from PIL import Image, ImageDraw; from layout import *
J = json.load(open(OUTD + '/town.json')); bad = 0
def corners(s, g=0): c, k = math.cos(s['a']), math.sin(s['a']); return [(s['x'] + c * u + k * v, s['z'] - k * u + c * v) for u, v in ((-s['hw'] - g, -s['hd'] - g), (s['hw'] + g, -s['hd'] - g), (s['hw'] + g, s['hd'] + g), (-s['hw'] - g, s['hd'] + g))]
def dist(s, X, Z):  # distance from points to a solid (0 inside)
    if s['k'] == 'round': return np.maximum(np.hypot(X - s['x'], Z - s['z']) - s['r'], 0)
    c, k = math.cos(s['a']), math.sin(s['a']); dx, dz = X - s['x'], Z - s['z']; u = c * dx - k * dz; v = k * dx + c * dz; return np.hypot(np.maximum(np.abs(u) - s['hw'], 0), np.maximum(np.abs(v) - s['hd'], 0))
LS = dict(crate=(.4, .275), toolbox=(.275, .15), cells=(.2, .175), safe=(.45, .4)); PSZ = dict(crate=(.6, .6), bigcrate=(1.1, 1.1), barrel=(.3, .3), cart=(.95, .5), fence=(1.5, .1), pole=(.3, .3), truck=(3.6, 1.2), tank=(1.2, 1.2))
low = lambda s, y=0: s.get('y0', 0) < 1.8 + y and s['h'] > y + .02
# ---- rooms: walk from just inside the door with a body of radius .32; every loot spot must be within arm's reach (.95) of where you can stand
G = .05; ims = []
for b in IDS:
    p = BP[b]; ca, sa = math.cos(R(p['a'])), math.sin(R(p['a'])); n = int((max(p['w'], p['d']) + 1) / G); ax = (np.arange(n) + .5) * G - n * G / 2; U, V = np.meshgrid(ax, ax); X = p['x'] + ca * U - sa * V; Z = p['z'] - (sa * U + ca * V); mine = [s for s in J['solids'] if s.get('b') == b]; D = np.full(U.shape, 9.)
    for s in mine:
        if low(s): D = np.minimum(D, dist(s, X, Z))
    inside = (np.abs(U) < p['w'] / 2 - .3) & (np.abs(V) < p['d'] / 2 - .3); free = (D > .32) & inside; wide = (D > .6) & inside; dx = S[b]['door'][0]; st = (np.abs(U - dx) < .3) & (np.abs(V + p['d'] / 2 - .9) < .3) & free; walk = st.copy()
    def flood(st, ok):
        w = st & ok
        while True:
            q = w.copy(); q[1:] |= w[:-1]; q[:-1] |= w[1:]; q[:, 1:] |= w[:, :-1]; q[:, :-1] |= w[:, 1:]; q &= ok
            if (q == w).all(): return w
            w = q
    walk = flood(st, free); easy = flood(st, wide)
    if walk.sum() < 100: print('!!', b, 'door is blocked'); bad += 1
    lost = free & ~walk; 
    if lost.sum() * G * G > .6: print('  ', b, 'places nobody can reach: %.1f m2' % (lost.sum() * G * G))
    for l in [l for l in J['loot'] if l['b'] == b]:
        hw, hd = LS[l['k']]; dl = np.hypot(X - l['x'], Z - l['z']); r1 = dl[walk].min(); r2 = dl[easy].min() if easy.any() else 99
        if r1 > 1.0: print('!!', b, l['k'], 'too far to reach %.2f' % r1); bad += 1
        elif r2 > 1.6: print('  ', b, l['k'], 'only through a gap narrower than 1.2 m (%.2f)' % r2)
        q = dict(k='box', x=l['x'], z=l['z'], a=l['a'], hw=hw, hd=hd); cs = corners(q); cs = cs + [((a[0] + c[0]) / 2, (a[1] + c[1]) / 2) for a, c in zip(cs, cs[1:] + cs[:1])] + [(l['x'], l['z'])]; cx = np.array([c[0] for c in cs]); cz = np.array([c[1] for c in cs])
        for s in mine:
            top = s['h']; 
            if s.get('y0', 0) > l['y'] + .5 or top <= l['y'] + .03: continue
            if dist(s, cx, cz).min() < .005: print('!!', b, l['k'], 'stands in a solid', round(l['x'], 2), round(l['z'], 2), 'top', top); bad += 1
        if l['y'] > FLOOR + .01 and not any(abs(s['h'] - l['y']) < .08 and dist(s, np.array([l['x']]), np.array([l['z']]))[0] < .01 for s in mine) and l['k'] != 'safe': print('  ', b, l['k'], 'at y', l['y'], 'but no surface there', [round(s['h'], 2) for s in mine if dist(s, np.array([l['x']]), np.array([l['z']]))[0] < .01])
    im = np.full(U.shape + (3,), 60, np.uint8); im[inside] = (150, 140, 120); im[walk] = (190, 210, 180); im[easy] = (215, 235, 205); im[(D < .01)] = (90, 60, 50); I = Image.fromarray(im[::-1]); d = ImageDraw.Draw(I); T2 = lambda u, v: ((u + n * G / 2) / G, (n * G / 2 - v) / G)
    for k, x, y, z, t in S[b]['loot']: a, c = T2(x, y); d.ellipse((a - 7, c - 7, a + 7, c + 7), fill=dict(crate=(230, 160, 40), toolbox=(220, 50, 40), cells=(40, 200, 230), safe=(250, 250, 90))[k])
    for x, y, z in S[b]['lamps']: a, c = T2(x, y); d.ellipse((a - 4, c - 4, a + 4, c + 4), outline=(255, 120, 0))
    for q in S[b]['things']: d.text(T2(q[1] - .7, q[2]), q[0], fill=(255, 255, 255))
    d.text((6, 4), b, fill=(255, 255, 0)); ims.append(I.resize((400, 400)))
sh = Image.new('RGB', (1600, 1600)); [sh.paste(i, (k % 4 * 400, k // 4 * 400)) for k, i in enumerate(ims)]; sh.save(HERE + '/test/rooms.png')
# ---- the open: props against solids and each other, ways for Trikes
PB = [dict(k='box', x=q['x'], z=q['z'], a=q['a'], hw=PSZ[q['k']][0], hd=PSZ[q['k']][1], y=q.get('y', 0), n=q['k']) for q in J['props']]; pts = lambda q: (lambda c: (np.array([a[0] for a in c] + [q['x']]), np.array([a[1] for a in c] + [q['z']])))(corners(q))
W = [s for s in J['solids'] if low(s)] + [dict(k='box', x=f['x'], z=f['z'], hw=f['hw'], hd=f['hd'], a=f['a'], h=f['h']) for f in J['fronts']]
for q in PB:
    x, z = pts(q)
    if any(dist(s, x, z).min() < .02 for s in W): print('!!', 'prop', q['n'], q['x'], q['z'], 'in a solid'); bad += 1
    for o in PB:
        if o is not q and abs(o['y'] - q['y']) < .5 and dist(o, x, z).min() < .01: print('!!', 'props touch', q['n'], q['x'], q['z'], o['n'], o['x'], o['z']); bad += 1
    if math.hypot(q['x'], q['z']) > 138: print('!!', 'prop past the edge', q['n']); bad += 1
g = .5; n = int(300 / g); ax = (np.arange(n) + .5) * g - 150; X, Z = np.meshgrid(ax, ax); D = np.full(X.shape, 99.); 
for s in W + PB: D = np.minimum(D, dist(s, X, Z))
Rr = np.hypot(X, Z); ok = (D > 3.5) & (Rr < 140); st = (Rr < 8) & (Rr > 6.6); k = ok & (Rr < 14); w = np.zeros_like(ok); i = np.argwhere(ok & (np.abs(Z) < 1) & (np.abs(X - 30) < 1))[0]; w[tuple(i)] = True
while True:
    q = w.copy(); q[1:] |= w[:-1]; q[:-1] |= w[1:]; q[:, 1:] |= w[:, :-1]; q[:, :-1] |= w[:, 1:]; q &= ok
    if (q == w).all(): break
    w = q
for s in PLAN['spawns']:
    i, j = int((s['z'] + 150) / g), int((s['x'] + 150) / g); print('  spawn', s['x'], s['z'], 'way into town' if w[i, j] else '!! NO 7 m way', 'free round it %.1f' % D[i, j]); bad += not w[i, j]
for f in J['fronts']:
    x, z = f['x'] + math.sin(f['a']) * 4.4, f['z'] + math.cos(f['a']) * 4.4; i, j = int((z + 150) / g), int((x + 150) / g); r = w[max(i - 3, 0):i + 4, j - 3:j + 4].any(); r or print('!!', f['id'], 'a Trike cannot get to the front', round(float(D[i, j]), 1)); bad += not r
B = {b: BP[b] for b in IDS}
for a, b in (('garage', 'hardware'), ('hardware', 'bank'), ('hotel', 'store'), ('store', 'power'), ('feed', 'diner'), ('diner', 'clinic'), ('cinema', 'press'), ('press', 'shop')):
    x = (B[a]['x'] + B[a]['w'] / 2 + B[b]['x'] - B[b]['w'] / 2) / 2; zs = np.linspace(9, 30, 40) * (1 if B[a]['z'] > 0 else -1); m = min(float(D[int((z + 150) / g), int((x + 150) / g)]) for z in zs); m * 2 < 6.4 and print('  gap', a, b, 'is only %.1f m wide' % (m * 2))
road = (np.abs(Z) < 8) & (np.abs(X) < 112) | (np.abs(X) < 8) & (np.abs(Z) < 100)
for s in J['solids']:
    if s['h'] > .3 and 'b' not in s and not (s['k'] == 'round' and s['r'] == 3):
        d_ = dist(s, X, Z); (d_[road] <= 0).any() and print('  solid in the road', s)
im = np.zeros(X.shape + (3,), np.uint8) + np.array((150, 130, 100), np.uint8); im[road] = (120, 115, 110); im[w] = im[w] // 2 + np.array((60, 90, 50), np.uint8); im[Rr > 140] = (70, 50, 40); I = Image.fromarray(im).resize((1500, 1500), 0); d = ImageDraw.Draw(I); T3 = lambda p: ((p[0] + 150) * 5, (p[1] + 150) * 5)
for s in J['solids']: d.polygon([T3(c) for c in corners(s)], fill=(110, 40, 40) if s.get('b') else (40, 40, 140)) if s['k'] == 'box' else d.ellipse((*T3((s['x'] - s['r'], s['z'] - s['r'])), *T3((s['x'] + s['r'], s['z'] + s['r']))), fill=(40, 40, 140))
for f in J['fronts']: d.polygon([T3(c) for c in corners(dict(f, k='box'), .1)], fill=(240, 220, 60)); d.text(T3((f['x'], f['z'])), f['id'], fill=(255, 255, 255))
for q in PB: d.polygon([T3(c) for c in corners(q)], outline=(255, 200, 60))
for s in PLAN['spawns']: d.ellipse((*T3((s['x'] - 2, s['z'] - 2)), *T3((s['x'] + 2, s['z'] + 2))), fill=(40, 220, 60))
I.save(HERE + '/test/map.png'); c = {}; [c.__setitem__(q['k'], c.get(q['k'], 0) + 1) for q in J['props']]; print(c, len(J['props']), 'props;', len(J['solids']), 'solids;', {b: sum(s.get('b') == b for s in J['solids']) for b in IDS}); print('PROBLEMS', bad)
