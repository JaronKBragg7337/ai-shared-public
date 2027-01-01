import sys, os; sys.path.insert(0, "C:/Users/lilli/AI-Shared/agents/dello/good-news-2026/build")
from street import *
from folk import *
which = 'grow' if 'grow' in sys.argv else 'street'
start(); T = dur(which); W = wide(); print('T', T)
sk, skm, skv = sky('#FFD9A6', '#5FB4DC'); world('#A9CCE4', .75)
# far city, in pale layers
q = random.Random(3)
for y, col, hh in ((19, '#C9C3BE', 5.6), (16, '#A9B0B4', 3.9)):
    P = [(-26, -4, 1)]; x = -26
    while x < 26: w = q.uniform(.9, 2.1); h = hh * q.uniform(.45, 1.) * (1.25 if abs(x) < 6 else .8); P += [(x, h, 1), (x + w, h, 1)]; x += w
    P.append((26, -4, 1)); sheet(P, col, (0, y, 0), .05, thru=0)
for i, (x, h) in enumerate(((-.9, 8.6), (.0, 10.2), (.9, 8.4))): sheet([(x - .55, 0, 1), (x + .55, 0, 1), (x + .55, h - .3, 1), (x, h), (x - .55, h - .3, 1)], '#BDB9B8', (3.4, 17.6 - (i == 1) * .2, 0), .05)
for i, (x, z, w) in enumerate(((-5, 10.6, 5.2), (4.5, 13.2, 6.4), (-1, 16.4, 4.4), (8.6, 9.5, 4.6), (-10, 14, 6), (13, 14, 5))): c = cloud((x, 14 + i * .4, z), w, seed=i); move(c, lambda t, x=x, i=i, c=c: dict(loc=(x + t * (.10 + .03 * i) * (9 if which == 'grow' and t > 3.6 else 1), c.location[1], c.location[2])), T, 6)
# houses
house(-3.35, 1.2, 2.7, 3.2, '#A64B38', '#4A4A52', seed=1); house(3.45, 1.7, 2.8, 3.0, '#C27E4E', '#5B3F3A', seed=2, flip=-1); house(-6.9, 1.6, 2.7, 3.1, '#8A5A4A', '#3E4650', seed=3, flip=-1); house(7.2, 1.2, 2.8, 3.3, '#9A4436', '#4A4A52', seed=4)
house(-1.9, 8.4, 2.6, 2.9, '#B0715A', '#5B5560', seed=5, porch=False); house(1.6, 9.2, 2.7, 3.1, '#9C8A74', '#4F5560', seed=6, porch=False); house(5.6, 8.8, 2.7, 3., '#A9604A', '#5B5560', seed=7, porch=False); house(-5.8, 9., 2.7, 3., '#8E7A66', '#4F5560', seed=8, porch=False)
for x, y, h, s in ((-1.7, 6.6, 4.2, 4), (5.2, 5.2, 4.8, 9), (-5.1, 4.4, 5., 12), (2.6, 12, 5.4, 15), (-8.6, 5, 5, 17), (9.4, 5, 5, 19)): bare_tree((x, y, 0), h, seed=s)
# ground: soil, grass in rows, sidewalk, curb
sheet(rect(-30, -3.75, 60, 32), '#8A9A58', (0, 0, -.02), .03, flat=True)
for i, y in enumerate((5.4, 4.2, 3.2, 2.4, 1.7, 1.1, .5, -.1, -.7, -1.3, -1.9)): grass(y, -12, 12, .16 + .04 * (i % 3), ['#7E9A4E', '#90A95A', '#6F8C49'][i % 3], i)
sheet(rect(-30, -3.7, 60, 1.05), '#CFC6B8', (0, 0, .02), .05, flat=True); [sheet(rect(x * 1.25, -3.7, .02, 1.05), '#A79E90', (0, 0, .05), .006, flat=True) for x in range(-14, 15)]
sheet(rect(-30, -12, 60, 7.9), '#5C6068', (0, 0, -.06), .05, flat=True); [sheet(rect(x * 1.9, -7.4, .95, .12), '#E9D9A6', (0, 0, -.03), .012, flat=True) for x in range(-9, 10)]; sheet(rect(-30, -4.12, 60, .26), '#E4DCCB', (0, 0, .02), .14, flat=True); grass(-2.45, -12, 12, .13, '#87A354', 40); grass(-3.78, -12, 12, .10, '#7E9A4E', 41)
# the trees, each in a ring of dark soil
SP = [(-.05, -.75, .30, 1), (-1.05, .15, .29, 2), (1.05, .05, .30, 3), (-.45, 1.05, .30, 4), (.62, 1.35, .30, 5), (-1.35, 2.2, .3, 6), (1.35, 2.7, .3, 7), (.1, 3.1, .3, 8)]; trees = []
for x, y, h, s in SP: sheet([(x + .20 * math.cos(a) * (1 + .1 * math.sin(a * 5 + s)), y + .13 * math.sin(a) * (1 + .1 * math.cos(a * 4))) for a in [i * math.tau / 24 for i in range(24)]], '#5A3E2E', (0, 0, .03 + .001 * s), .05, raw=True, flat=True); trees.append(sapling((x, y, .05), 1., s))
S0 = [h for _, _, h, _ in SP]
P1 = person((-.46, -.78, .02), .95, '#6F4630', '#1E1614', 'curls', '#E2A33B', '#3D5273', apron=None, glove='#5E8F4A', lean=.62); pose(P1, **KNEEL); P1['root'].location[2] = -.20; pose(P1, armR=66, foreR=22, armL=58, foreL=30, head=-24)
P2 = person((.58, -.42, .04), .97, '#D8A27C', '#8A4B2C', 'beanie', '#3F7F86', '#5A4638', face=-1, hat='#D2503A', scarf='#F1C453'); pose(P2, legR=9, legL=-7, shinR=-4, shinL=-3, armR=52, foreR=34, armL=-10, foreL=14, head=-10)
can = empty((.0, 0, -.02), P2['handR']); sheet([(-.075, -.17, 1), (.075, -.17, 1), (.062, -.02, 1), (-.062, -.02, 1)], '#7F97A6', (0, 0, 0), .06, parent=can); strip([(-.055, -.03), (-.045, .025), (.045, .025), (.055, -.03)], .014, '#66808F', (0, 0, 0), parent=can, thick=.02); sheet([(.06, -.14, 1), (.205, -.02, 1), (.195, .012, 1), (.06, -.09, 1)], '#66808F', (0, 0, 0), .03, parent=can)
P3 = person((-1.72, .75, .04), .93, '#EBC3A0', '#C9A15A', 'long', '#B5533F', '#46505E', parent=None); pose(P3, legR=6, legL=-8, armR=30, foreR=40, armL=24, foreL=46, head=-14); sheet(rect(-.10, -.02, .20, .13), '#C79A5B', (.05, -.03, -.01), .10, parent=P3['handR']); sapling((.05, -.03, .10), .22, 77).parent = P3['handR']
key = area((-7, -7, 9), (0, 1, 1), 2100, 2.2, '#FFD9A0'); area((8, -9, 5), (0, 1, 1.5), 330, 6, '#A9CBE8'); area((0, 13, 9), (0, 2, 2), 500, 7, '#FFE2B8')
sl = slip(.13); cam = camera(40 if not W else 34, 1.1)
if which == 'street':
    # they pop out of the ground one after another as the line is spoken
    t0 = word('street', 'growing') - .1
    for i, (tr, h) in enumerate(zip(trees, S0)): move(tr, lambda t, i=i, h=h: dict(scale=max(.001, h * pop((t - t0 - i * .17) / 1.0)), rot=(.02 * math.sin(t * 2.1 + i), .03 * math.sin(t * 1.7 + i * 2), i)), T)
    move(P1['armR'], lambda t: dict(rot=(0, -math.radians(66 + 7 * math.sin(t * 5.2)), 0)), T); move(P1['armL'], lambda t: dict(rot=(0, -math.radians(58 + 7 * math.sin(t * 5.2 + 2)), 0)), T); move(P1['head'], lambda t: dict(rot=(0, math.radians(24 - 16 * ease((t - 2.6) / .7)), 0)), T)
    move(P2['armR'], lambda t: dict(rot=(0, -math.radians(52 + 3 * math.sin(t * 1.4)), 0)), T); move(can, lambda t: dict(rot=(0, math.radians(82 + 34 * ease((t - .5) / .8)), 0)), T); move(P3['root'], lambda t: dict(loc=(-2.2 + .17 * t, .75, .04 + .012 * abs(math.sin(t * 5)))), T); move(P3['legR'], lambda t: dict(rot=(0, -math.radians(16 * math.sin(t * 5)), 0)), T); move(P3['legL'], lambda t: dict(rot=(0, math.radians(16 * math.sin(t * 5)), 0)), T)
    for i in range(16):
        d = sheet(circle(0, 0, .011, 8, .02), '#7CC4E8', (0, 0, 0), .008, thru=.4); move(d, lambda t, i=i: (lambda u: dict(loc=(.20 - .10 * u + .015 * (i % 4), -.47 + .01 * (i % 3), .60 - .56 * u * u), scale=1. if t > .9 else .001))((t * 1.9 + i / 16) % 1), T)
    move(sl, lambda t: dict(loc=(mix(1.2, .22, ease(t / 3.4)) + .16 * math.sin(t * 2.6), -1.1, mix(2.6, .16, min(1, t / 3.5) ** 1.1)), rot=(t * 2.6 if t < 3.4 else 8.9, .5 * math.sin(t * 2), t * 1.2)), T)
    film(cam, lambda t: dict(at=(mix(.7, .05, ease(t / T)), mix(-8.2, -5.2, ease(t / T)), mix(2.2, 1.05, ease(t / T))) if not W else (mix(1.4, .3, ease(t / T)), mix(-7.6, -4.9, ease(t / T)), mix(2.0, 1.1, ease(t / T))), to=(0, .2, mix(1.55, .52, ease(t / T))) if not W else (0, .2, mix(1.25, .55, ease(t / T))), focus=(0, -.4, .4)), T)
else:
    can.rotation_euler = (0, math.radians(84), 0)
    a = word('grow', 'Giant') + .1; b = T - 1.0
    for i, J in enumerate((P1, P2, P3)): sc0 = tuple(J['root'].scale); move(J['root'], lambda t, i=i, sc0=sc0: dict(scale=tuple(v * max(.001, 1 - ease((t - a + .1 - i * .08) / .35)) for v in sc0)), T)          # from here on, centuries go by
    BIG = [7.4, 5.4, 6.2, 6.6, 7.2, 5.8, 7.6, 8.2]
    for i, (tr, h) in enumerate(zip(trees, S0)):
        def g(t, i=i, h=h): u = ease2((t - a - i * .05) / (b - a)); s = mix(h, BIG[i], u ** 1.5); k = .02 + .012 * math.sin(i); return dict(scale=(s * mix(1, .62, u), s * mix(1, .62, u), s), rot=(k * math.sin(t * 2.3 + i), k * math.sin(t * 1.9 + i * 2), i))
        move(tr, g, T)
        for c in tr.children:
            if 'tier' in c: move(c, lambda t, c=c, i=i: (lambda u: dict(loc=(0, 0, .24 * u * (1 - c['tier']) ** 1.2), scale=(1, 1, 1)))(ease2((t - a - i * .05) / (b - a))), T)
    # the sun goes round and round
    def spin(t): u = max(0, (t - a) / (b - a)); return min(1, u) * math.tau * 3          # three days and nights: slow enough to be easy on the eyes
    move(key, lambda t: (lambda s: dict(loc=(-7 * math.cos(s) - 2 * math.sin(s), -7, 9 - 3.2 * (1 - math.cos(s))), rot=(Vector((0, 1, 1)) - Vector((-7 * math.cos(s) - 2 * math.sin(s), -7, 9 - 3.2 * (1 - math.cos(s))))).to_track_quat('-Z', 'Y').to_euler(), **{'data.energy': 2100 * (.46 + .54 * (.5 + .5 * math.cos(s)))}))(spin(t)), T)
    for i, (x, h, sk_, st, tp, hr, f) in enumerate(((-1.62, .95, '#C98F66', 'short', '#3F7F86', '#33231C', 1), (-1.32, .60, '#C98F66', 'bun', '#E2A33B', '#33231C', 1), (1.55, .93, '#6F4630', 'curls', '#C2453E', '#1E1614', -1))):          # whoever is here by then, looking up
        J = person((x, -1.5, .03), h, sk_, hr, st, tp, '#3D4A66', face=f); pose(J, legR=4, legL=-5, armR=10, foreR=14, armL=4, head=26); sc1 = tuple(J['root'].scale); move(J['root'], lambda t, i=i, sc1=sc1: dict(scale=tuple(v * max(.001, pop((t - b + .55 - i * .13) / .7)) for v in sc1)), T)
        i == 1 and move(J['armR'], lambda t: dict(rot=(0, -math.radians(10 + 125 * ease((t - b - .1) / .3)), 0)), T)
    q = random.Random(5); stars = empty((0, 21, 0))
    for i in range(110): sheet(circle(q.uniform(-16, 16), q.uniform(6, 26), q.choice((.035, .05, .08)), 7), light_mat('#FFF1C9', 1.6), (0, 0, 0), .01, raw=True, parent=stars)
    move(stars, lambda t: dict(loc=(0, 21.5 + 3 * (1 if math.cos(spin(t)) > -.25 else -.15), 0)), T)
    nt = skm.id_data; L0, H0, L1, H1 = [(*hexc(c), 1) for c in ('#F6CFA0', '#8EC1D6', '#5B4A7C', '#142050')]
    for f in range(0, int(T * FPS) + 2):
        k = .5 - .5 * math.cos(spin(f / FPS)); skm.inputs[6].default_value = mix(L0, L1, k); skm.inputs[7].default_value = mix(H0, H1, k); [skm.inputs[j].keyframe_insert('default_value', frame=f + 1) for j in (6, 7)]
    move(sl, lambda t: dict(loc=(.42 + .02 * math.sin(t), -1.1 , .10 + 3.2 * ease((t - 1.2) / 3) ), rot=(.3 + 3 * ease((t - 1.2) / 3), .2, t * .8)), T)
    film(cam, lambda t: (lambda u, c: dict(at=mix(mix((.55, -3.6, .55), (.25, -4.4, .75), ease(t / a)), (0, -11.6, 1.25) if not W else (0, -13, 1.6), u), to=mix((-.02, -.3, .42), (0, 1., 3.25) if not W else (0, 1, 2.95), u), focus=mix((-.05, -.6, .4), (0, 0, 2.), u), lens=mix(50, 32 if not W else 26, u)))(ease2((t - a + .7) / (b - a)), 0), T)
shoot(which, T, cam, 64)
