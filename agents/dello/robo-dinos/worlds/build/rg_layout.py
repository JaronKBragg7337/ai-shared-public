# The robot yard: where everything stands. Plain python, Blender axes (x right, y north, z up), metres. Page = (x, z, -y), turn a is the same number.
import math, json, os
R = math.radians
PAD = (-30, -22, 30, 22); HALL = dict(x0=-2.0, x1=16.0, y0=30.0, y1=54.0, eave=11.4, ridge=14.4, door=(1.0, 13.0), dh=10.0); APRON = (-3.0, 22.0, 17.0, 30.0)
BAYS = ((-17.0, 1), (0.0, 2), (17.0, 3)); BAY = (9.0, 8.0, 22.0)   # width, y from, y to
RING = (0.0, -6.5, 10.5)
CW, CH = 2.44, 2.59
# containers: x, y, level, turn degrees, length, colour, number
CONT = [(-42, 17, 0, 90, 12.2, 'rust', 14), (-42.1, 17.3, 1, 90.6, 12.2, 'blue', 3), (-42.6, -10, 0, 88, 12.2, 'green', 21), (-42.4, -13.0, 1, 88.8, 6.06, 'sand', 8),
        (-56, 3, 0, 91, 12.2, 'blue', 17), (-56.15, 3.2, 1, 91.4, 12.2, 'red', 5), (-56, 5.9, 2, 94, 6.06, 'grey', 30), (-55.5, 28, 0, 86, 12.2, 'sand', 11), (-56, -24, 0, 90, 6.06, 'red', 9), (-56, -24.1, 1, 97, 6.06, 'green', 26),
        (-70, 15.5, 0, 89, 12.2, 'green', 2), (-70, 15.0, 1, 89.5, 12.2, 'rust', 40), (-70, -10.5, 0, 92, 12.2, 'grey', 33), (-70.3, -10.2, 1, 92.5, 12.2, 'blue', 12), (-64, -39.5, 0, 4, 12.2, 'rust', 6), (-64, 46, 0, -3, 12.2, 'red', 19), (-66.6, 46.1, 1, -3.6, 6.06, 'sand', 27),
        (25.0, 47.5, 0, 90, 12.2, 'grey', 7), (25.0, 44.6, 1, 89, 6.06, 'blue', 31), (-40, -62, 0, 33, 12.2, 'green', 23), (47, -63, 0, -18, 12.2, 'blue', 4), (46.6, -63, 1, -18.7, 12.2, 'rust', 16), (44, 27, 0, 10, 6.06, 'red', 22)]
# concrete block walls that stay: x, y, turn deg, count, levels
BW = (1.8, .9, .9); BLK = [(-42.4, -21.5, 90, 4, 2), (-70, 29.5, 92, 5, 2), (-37, -47, 8, 6, 2), (39.5, -29.0, 90, 4, 1), (39.5, 16.5, 90, 4, 1), (-84, 3, 88, 7, 2), (-56.2, 14.6, 90, 2, 2), (30.5, -58.5, 12, 4, 2)]
# target range: berm centre lines (x, y), height, half width
BERM = [([(62, 23), (74, 23.5), (84, 21), (89.5, 13), (90.5, 2), (90.5, -14), (88.5, -25), (82, -33), (72, -35), (61, -34.5)], 3.7, 5.2)]
CABIN = (-7.2, 40.0, 90); TOWER = (30, -48); PLAT = (-14, -45, 0); PIPES = (16.5, -62, 12); WRECKS = [(-31, 50, 24), (-39, 60, -38)]; SPOOLS = [(33.5, 31, 0), (35.6, 29.6, 1), (34.4, 33.6, 0)]; GEN = (20.0, 35.0, 90); FUEL = (20.2, 41.5, 90)
TYRES = [(-13.6, 34.5, 5), (-15.0, 35.6, 4), (-13.4, 36.4, 3), (-15.2, 33.6, 2), (-60.5, 21.5, 4), (-61.6, 22.4, 5), (40.6, -21.5, 3), (20.5, -46.0, 4), (21.8, -46.8, 2), (83.3, -19, 3), (83.9, -17.6, 2), (84.0, -5.8, 3), (83.9, -4.5, 3), (83.6, 6.0, 2), (82.6, 11.5, 3), (75.5, -28.2, 2)]
GATE = (-6.0, -101.0)
SPOTS = {'me': (-17, -5.5, math.pi), 'rex': (-17, 14.6, 0), 'trike': (0, 14.6, 0), 'flyer': (17, 14.6, 0), 'guest': (24, -13, -math.pi / 2), 'foe': (-20, -76, math.pi)}
DRONES = [(58, -6, 6), (72, -18, 9), (80, 4, 12), (66, 12, 7.5), (46, -40, 5), (-49, 12, 11), (-63, -26, 8), (4, -68, 13), (-24, 66, 10)]
# the paths people and machines wore into the dirt: (points, width between wheels or 0 for robot feet, how many passes)
TRACKS = [([(2, -23), (6, -38), (4, -58), (-1, -78), (-6, -100), (-9, -128), (-22, -156)], 1.9, 7), ([(31, -6), (44, -7), (60, -8), (76, -8)], 1.9, 5), ([(-31, 2), (-37, 3), (-49, 6), (-49, 20), (-49, 38), (-34, 42), (-20, 30), (-18, 23)], 1.8, 5), ([(-31, -6), (-36, -10), (-49, -14), (-49, -30), (-40, -40), (-22, -36), (0, -33)], 1.8, 4), ([(-49, 6), (-63, 0), (-63, -24), (-50, -31)], 1.8, 3), ([(-63, 0), (-63, 30), (-50, 40)], 1.8, 3), ([(7, -48), (18, -39), (30, -41.5), (41, -39.5), (46, -30), (46, -18), (42, -7)], 1.9, 4), ([(28.5, 23), (29.8, 34), (30, 52), (16, 62), (-6, 60), (-26, 45)], 1.8, 4), ([(4, -58), (-14, -60), (-20, -76), (-10, -90)], 1.8, 3)]
FEET = [([(-17, 5), (-14, -8), (-6, -26), (2, -48), (-8, -66), (-20, -76)], 1.25), ([(18, -4), (32, -9), (50, -10), (70, -6)], 1.25), ([(-14, 0), (-34, 0), (-48, 8), (-49.5, 30), (-36, 41)], 1.2), ([(7, 48), (7, 26), (4, 8), (-3, -12)], 1.2), ([(48, -12), (50, -30), (38, -41), (8, -41)], 1.1), ([(-49, 2), (-63, 6), (-63, -20), (-44, -34)], 1.15)]
def props():
    P = []; add = lambda k, x, y, a=0, z=0: P.append(dict(k=k, x=round(x, 2), y=round(y, 2), z=round(z, 2), a=round(a, 3)))
    j = lambda i, s=.05: s * math.sin(i * 12.9898 + 4.1)   # small, repeatable untidiness
    for r, (n, o) in enumerate(((9, 0), (8, .62), (5, 1.24))): [add('crate', 12.6 + o + i * 1.25 + j(i + r * 9, .03), -33 + j(i * 3 + r, .05), j(i + r * 5, .07), r * 1.2) for i in range(n)]
    for i, (x, y, a, z) in enumerate(((23.4, 28.2, .1, 0), (25.9, 28.6, -.12, 0), (24.5, 28.3, .3, 2.2), (-35.6, 5.5, .05, 0), (-35.4, 7.9, -.06, 0), (-28, -47, .5, 0), (-29.2, -49.8, .2, 0), (55, 25.5, .3, 0), (-25.5, 36.5, -.2, 0))): add('bigcrate', x, y, a, z)
    for i, (x, y) in enumerate(((18.3, 31.0), (18.95, 30.8), (18.6, 31.6), (19.3, 31.4), (-62.4, -32.8), (-61.7, -32.6), (-62.1, -33.4), (-61.4, -33.3), (37.0, -45.5), (37.7, -45.3), (37.3, -44.8), (28.3, -20.4), (28.9, -20.1), (28.5, -19.7), (-28.6, -20.3), (-52.2, 34.5), (-51.6, 34.9))): add('barrel', x, y, i * 1.3)
    add('barrel', 18.7, 31.15, .4, .89); add('barrel', -61.9, -33.0, 2.2, .89)
    for i, (x, y) in enumerate(((56, -18), (59, 3), (65, -11), (69, 9), (73, -23), (77, -3), (81, 8), (82, -16))): add('target', x, y, -math.pi / 2 + j(i, .12))
    for i, (x, y, a) in enumerate(((-31.6, 23.4, -.7), (31.6, 23.4, .7), (31.6, -23.4, 2.3), (-31.6, -23.4, -2.3), (38.5, 20.8, 1.2), (-37.5, -34, -2.0), (-9.6, -36.5, 0))): add('pole', x, y, a)
    for r, (n, o) in enumerate(((4, 0), (3, .93), (2, 1.86))): [add('block', -51.9 + o + i * 1.86, 26.0 + j(i + r, .05), j(i + r * 4, .03), r * .9) for i in range(n)]
    for i, (x, y, a) in enumerate(((-63.5, 8, .3), (-61.6, 7.2, -.2), (39.2, -12.5, 1.5), (39.4, -1.5, 1.6), (-34.5, -31, .4), (8, -43.5, 1.2))): add('block', x, y, a)
    for i, (x, y, a) in enumerate(((-4.6, 27.5, .5), (13.6, 26.2, -.3), (27.8, 10.5, 1.4), (10.8, 48.5, .2), (-29, 27.5, 2.0))): add('cart', x, y, a)
    for i in range(4): add('fence', 34.6 + j(i, .1), 10.6 + 3.08 * i, math.pi / 2 + j(i * 2, .05)); add('fence', 34.6 + j(i, .1), -26.5 - 3.08 * i, math.pi / 2 + j(i * 3, .05))
    for i in range(3): add('fence', 21.5 + j(i, .05) + 3.08 * i - 1, 32.2, j(i, .06))
    for i, (x, y, a) in enumerate(((3.0, -96.5, .1), (6.1, -96.1, .15), (-15, -96.6, -.1), (-18.1, -96.2, -.14))): add('fence', x, y, a)
    add('truck', 43, 37.5, 2.2); add('truck', -30.5, -57, .9 + math.pi); add('truck', 9.5, -71, -.35)
    add('tank', 37.6, -34.6, .3); add('tank', -24.5, 45, 1.1); return P
def solids():
    S = []; box = lambda x, y, hw, hd, a, h, w='': S.append(dict(k='box', x=x, y=y, hw=hw, hd=hd, a=a, h=h, w=w)); rnd = lambda x, y, r, h, w='': S.append(dict(k='round', x=x, y=y, r=r, h=h, w=w)); H = HALL
    box(H['x0'] + .85, 42, .95, 12.1, 0, 11.4, 'hall left wall and benches'); box(H['x1'] - .95, 42, 1.05, 12.1, 0, 11.4, 'hall right wall and shelves'); box(7, H['y1'] - .8, 9.1, .9, 0, 11.4, 'hall back wall'); box((H['x0'] + H['door'][0]) / 2, 30, 1.55, .35, 0, 11.4, 'hall front left'); box((H['x1'] + H['door'][1]) / 2, 30, 1.55, .35, 0, 11.4, 'hall front right')
    for x, y, l, a, L, c, n in CONT:
        if l == 0: up = [q for q in CONT if q[2] > 0 and math.hypot(q[0] - x, q[1] - y) < 5]; box(x, y, L / 2, CW / 2, R(a), CH * (1 + max([q[2] for q in up] or [0])), 'container %d' % n)
    for x, y, a, n, lv in BLK: box(x, y, n * BW[0] / 2, BW[1] / 2, R(a), BW[2] * lv, 'blocks')
    for pts, h, hw in BERM:
        for p, q in zip(pts, pts[1:]): L = math.hypot(q[0] - p[0], q[1] - p[1]); box((p[0] + q[0]) / 2, (p[1] + q[1]) / 2, L / 2 + .8, hw * .72, math.atan2(q[1] - p[1], q[0] - p[0]), h, 'berm')
    x, y, a = CABIN; box(x, y, 3.1, 1.35, R(a), 2.9, 'cabin'); x, y = TOWER; rnd(x, y, 3.3, 15.2, 'water tower'); x, y, a = PLAT; box(x, y, 4.5, 3, R(a), 1.3, 'platform'); box(x - 8.3, y, 3.8, 2.1, R(a), .8, 'platform ramp'); x, y, a = PIPES; box(x, y, 3.1, 1.75, R(a), 2.3, 'pipes')
    for x, y, a in WRECKS: box(x, y, 3.6, 1.25, R(a), 2.7, 'truck body')
    for x, y, a in SPOOLS: rnd(x, y, 1.0, 1.4, 'cable spool')
    x, y, a = GEN; box(x, y, 1.9, .85, R(a), 1.9, 'generator'); x, y, a = FUEL; box(x, y, 2.0, .85, R(a), 1.9, 'fuel tank')
    for x, y, n in TYRES: rnd(x, y, .58, .27 * n, 'tyres')
    box(GATE[0], GATE[1], 5.6, .4, 0, 3.2, 'gate'); return S
def page_json(p):
    r3 = lambda v: round(float(v), 3); o = dict(size=320, radius=100, solids=[], props=[], spots={})
    for s in solids(): o['solids'].append(dict(k='box', x=r3(s['x']), z=r3(-s['y']), hw=r3(s['hw']), hd=r3(s['hd']), a=r3(s['a']), h=r3(s['h']), what=s['w']) if s['k'] == 'box' else dict(k='round', x=r3(s['x']), z=r3(-s['y']), r=r3(s['r']), h=r3(s['h']), what=s['w']))
    for q in props(): d = dict(k=q['k'], x=q['x'], z=round(-q['y'], 2), a=q['a']); q['z'] and d.update(y=q['z']); o['props'].append(d)
    for k, (x, y, a) in SPOTS.items(): o['spots'][k] = dict(x=x, z=-y, a=r3(a))
    o['spots']['drones'] = [dict(x=x, y=z, z=-y) for x, y, z in DRONES]; o['hall'] = dict(x0=HALL['x0'], x1=HALL['x1'], z0=-HALL['y1'], z1=-HALL['y0'], light=.42)   # inside: how much of the outside light reaches the floor
    json.dump(o, open(p, 'w'), indent=0); return o
SIZE = dict(crate=(.6, .6), bigcrate=(1.1, 1.1), barrel=(.3, .3), target=(1.0, .7), pole=(.5, .5), block=(.9, .45), cart=(.95, .5), fence=(1.5, .35), truck=(3.6, 1.2), tank=(1.2, 1.2))
def corners(x, y, a, hw, hd): c, s = math.cos(a), math.sin(a); return [(x + c * u - s * v, y + s * u + c * v) for u, v in ((-hw, -hd), (hw, -hd), (hw, hd), (-hw, hd))]
def hit(A, B):  # two turned boxes
    for P, Q in ((A, B), (B, A)):
        for i in range(4):
            ex, ey = P[(i + 1) % 4][0] - P[i][0], P[(i + 1) % 4][1] - P[i][1]; n = (-ey, ex); a = [n[0] * p[0] + n[1] * p[1] for p in P]; b = [n[0] * p[0] + n[1] * p[1] for p in Q]
            if max(a) <= min(b) or max(b) <= min(a): return False
    return True
if __name__ == '__main__':
    from PIL import Image, ImageDraw
    K = 6; im = Image.new('RGB', (1320, 1320), (150, 130, 100)); d = ImageDraw.Draw(im); T = lambda x, y: (660 + x * K, 660 - y * K); poly = lambda c, col: d.polygon([T(*p) for p in c], fill=col, outline=(0, 0, 0))
    for r in (100, 110): d.ellipse([*T(-r, r), *T(r, -r)], outline=(90, 40, 30))
    poly([(PAD[0], PAD[1]), (PAD[2], PAD[1]), (PAD[2], PAD[3]), (PAD[0], PAD[3])], (190, 190, 185)); d.ellipse([*T(RING[0] - RING[2], RING[1] + RING[2]), *T(RING[0] + RING[2], RING[1] - RING[2])], outline=(255, 255, 255))
    for x, n in BAYS: poly([(x - 4.5, 8), (x + 4.5, 8), (x + 4.5, 22), (x - 4.5, 22)], (200, 200, 170))
    for pts, w, n in TRACKS: d.line([T(*p) for p in pts], fill=(110, 90, 70), width=12)
    S = solids(); SB = []
    for s in S:
        c = corners(s['x'], s['y'], s['a'], s['hw'], s['hd']) if s['k'] == 'box' else corners(s['x'], s['y'], 0, s['r'], s['r']); SB.append(c); poly(c, (120, 60, 50) if s['k'] == 'box' else (60, 60, 120))
        if s['w'] != 'gate' and max(math.hypot(*p) for p in c) > 100: print('past 100 m', s['w'], round(max(math.hypot(*p) for p in c), 1))
    P = props(); PB = [corners(q['x'], q['y'], q['a'], *SIZE[q['k']]) for q in P]; cnt = {}
    for i, q in enumerate(P):
        cnt[q['k']] = cnt.get(q['k'], 0) + 1; poly(PB[i], (230, 190, 60))
        for j, s in enumerate(S):
            if hit(PB[i], SB[j]) and q['z'] < s['h'] and not (s['k'] == 'round' and math.hypot(q['x'] - s['x'], q['y'] - s['y']) > s['r'] + max(SIZE[q['k']])): print('prop in solid', q['k'], q['x'], q['y'], s['w'])
        for j in range(i): 
            if abs(P[j]['z'] - q['z']) < .5 and hit(PB[i], PB[j]): print('props touch', q, P[j])
    for k, v in SPOTS.items(): d.ellipse([*T(v[0] - 1, v[1] + 1), *T(v[0] + 1, v[1] - 1)], fill=(40, 200, 60)); d.line([T(v[0], v[1]), T(v[0] + 6 * math.sin(v[2]), v[1] - 6 * math.cos(v[2]))], fill=(40, 200, 60), width=3); d.text(T(v[0] + 1, v[1]), k, fill=(0, 0, 0))
    for x, y, z in DRONES: d.ellipse([*T(x - .8, y + .8), *T(x + .8, y - .8)], fill=(80, 220, 255))
    print(cnt, len(P), 'props', len(S), 'solids'); im.save(os.path.dirname(os.path.abspath(__file__)) + '/../test/range_map.png')
