"""Times Square on New Year's Eve, in paper. open = the title, square = the confetti, yours = one blank piece, end = happy new year"""
import sys, os; sys.path.insert(0, "C:/Users/lilli/AI-Shared/agents/dello/good-news-2026/build")
from street import *; from folk import *
which = next(a for a in sys.argv if a in ('open', 'square', 'yours', 'end')); start(); T = dur(which); W = wide(); print('T', T); q = random.Random(31)
TINT = ['#F4EFE6', '#FF6B57', '#FFD23F', '#39B6A8', '#5B8DEF', '#F58FB8', '#9ED36A', '#FF9F43']
AMP = [1.]
def curl(x, y, s, k): return AMP[0] * .16 * s * math.cos(x / s * 2.6 + k) + AMP[0] * .05 * s * math.sin(y / s * 3 + k)
def piece(size, col, k=0., ink=None, heart=False, thru=.35, glow=.06):
    """one piece of tissue confetti; ink = somebody wrote on it"""
    n, m = 7, 4; w, h = size, size * .74; V, F, M = [], [], []
    for i in range(n + 1):
        for j in range(m + 1): x, y = w * (i / n - .5), h * (j / m - .5); V.append((x, y, curl(x, y, size, k)))
    F += [(i * (m + 1) + j, (i + 1) * (m + 1) + j, (i + 1) * (m + 1) + j + 1, i * (m + 1) + j + 1) for i in range(n) for j in range(m)]; M += [0] * len(F)
    if ink:
        q = random.Random(int(k * 100) + 3); LN = []
        for r_ in range(3 if not heart else 2):
            y0 = h * (.24 - .22 * r_); x0 = -w * .38; x1 = w * (.38 if r_ < 2 and not heart else q.uniform(.0, .25)); P = []; x = x0
            while x < x1:          # joined-up scribble, word by word
                for _ in range(q.randint(3, 7)): a = h * q.choice((.035, .05, .085)); P += [(x, y0), (x + w * .012, y0 + a), (x + w * .026, y0)]; x += w * .032
                LN.append(P); P = []; x += w * .035
        if heart: a = [(.0, -.10), (.075, -.02), (.085, .045), (.045, .08), (.0, .045), (-.045, .08), (-.085, .045), (-.075, -.02), (.0, -.10)]; LN.append([(w * (.24 + x * 1.1), h * (-.20) + w * y * 1.1) for x, y in smooth([(x, y, i in (0, 4)) for i, (x, y) in enumerate(a[:-1])], 4)] + [(w * .24, h * -.20 - w * .11)])
        for z in (1, -1):
            for P in LN:
                Q = [p[:2] for p in P]; hw = w * .0085
                for a, b in zip(Q, Q[1:]): dx, dy = b[0] - a[0], b[1] - a[1]; l = math.hypot(dx, dy) or 1; nx, ny = -dy / l * hw, dx / l * hw; b0 = len(V); V += [(x, y, curl(x, y, size, k) + z * size * .012) for x, y in ((a[0] - nx, a[1] - ny), (b[0] - nx, b[1] - ny), (b[0] + nx, b[1] + ny), (a[0] + nx, a[1] + ny))]; F.append((b0, b0 + 1, b0 + 2, b0 + 3)); M.append(1)
    o = mesh(V, F, col, thru=thru, glow=glow, grain=.6); ink and o.data.materials.append(paper(ink, thru=0)); o.data.polygons.foreach_set('material_index', M); o.data.polygons.foreach_set('use_smooth', [True] * len(M)); return o
def block(at, w, h, col, seed, rz=0., lit=.62, floors=.34, cw=.24, ground=True):
    """one paper face of a building, with its windows pasted on"""
    q = random.Random(seed); e = empty(at); e.rotation_euler = (0, 0, rz); sheet(rect(0, 0, w, h), col, (0, 0, 0), .08, parent=e); V, F, M = [], [], []; mats = [light_mat('#FFC56E', 1.05), light_mat('#FFE1A6', 1.0), light_mat('#FF9E57', .85), paper(mix(hexc(col), (0, 0, 0), .45)), light_mat('#9FC4FF', .8)]
    nx = int((w - .2) / cw); nz = int((h - .3) / floors)
    for i in range(nx):
        for j in range(nz): x = .1 + (w - .2) * (i + .18) / nx; ww = (w - .2) / nx * .64; z = .22 + j * floors; b = len(V); V += [(x, -.052, z), (x + ww, -.052, z), (x + ww, -.052, z + floors * .58), (x, -.052, z + floors * .58)]; F.append((b, b + 1, b + 2, b + 3)); M.append(q.choice((0, 0, 1, 1, 2, 4)) if q.random() < lit else 3)
    me = bpy.data.meshes.new('w'); me.from_pydata(V, [], F); [me.materials.append(m) for m in mats]; me.polygons.foreach_set('material_index', M); link(bpy.data.objects.new('w', me), e); sheet(rect(-.06, h, w + .12, .12), mix(hexc(col), (1, 1, 1), .22), (0, -.05, 0), .14, parent=e); sheet(rect(.0, h * .985, w, .03), mix(hexc(col), (0, 0, 0), .3), (0, -.05, 0), .03, parent=e); return e
HEART = [(0, -.42, 1), (.30, -.12), (.42, .14), (.24, .34), (0, .18, 1), (-.24, .34), (-.42, .14), (-.30, -.12)]
def sign(e, x, z, w, h, col, art, s=.9):
    """a lit billboard with a cut-out picture on it"""
    sheet(rect(x - .05, z - .05, w + .10, h + .10), '#2A2B3A', (0, -.10, 0), .10, parent=e); sheet(rect(x, z, w, h), light_mat(col, s), (0, -.16, 0), .02, parent=e); cx, cz, k = x + w / 2, z + h / 2, min(w, h) * .82; P = lambda L, c, d=0, **a: sheet([(p[0] * k, p[1] * k, *p[2:]) for p in L], c, (cx, -.19 - d, cz), .03, parent=e, glow=.55, **a)
    if art == 'heart': P(HEART, '#FF5A5F')
    if art == 'star': P([((.46 if i % 2 == 0 else .19) * math.sin(i * math.pi / 5), (.46 if i % 2 == 0 else .19) * math.cos(i * math.pi / 5), 1) for i in range(10)], '#FFD23F')
    if art == 'sun': P(circle(0, 0, .24), '#FF9F43'); [P([(.30 * math.cos(a - .10), .30 * math.sin(a - .10), 1), (.47 * math.cos(a), .47 * math.sin(a), 1), (.30 * math.cos(a + .10), .30 * math.sin(a + .10), 1)], '#FFD23F') for a in [i * math.tau / 10 for i in range(10)]]
    if art == 'tree': [P([(-.34 + .07 * i, -.38 + .24 * i, 1), (.34 - .07 * i, -.38 + .24 * i, 1), (0, .04 + .22 * i, 1)], ['#2F8F5B', '#3FA86C', '#56C080'][i], .02 * i) for i in range(3)]
    if art == 'paw': P([(-.24, -.24), (-.18, -.02), (0, .08), (.18, -.02), (.24, -.24), (.08, -.30), (-.08, -.30)], '#7E57C2'); [P(circle(a, b, .085, 16, .11), '#7E57C2') for a, b in ((-.30, .08), (-.12, .27), (.12, .27), (.30, .08))]
    if art == 'note': P(circle(-.18, -.26, .13, 18, .10), '#2A2F66'); P(circle(.20, -.18, .13, 18, .10), '#2A2F66'); P([(-.10, -.26, 1), (-.05, -.26, 1), (-.05, .22, 1), (.28, .30, 1), (.28, -.18, 1), (.33, -.18, 1), (.33, .42, 1), (-.10, .32, 1)], '#2A2F66')
    if art == 'wave': [P([(-.6, -.30 + .2 * i), (-.3, -.12 + .2 * i), (0, -.30 + .2 * i), (.3, -.12 + .2 * i), (.6, -.30 + .2 * i), (.6, -.40 + .2 * i, 1), (-.6, -.40 + .2 * i, 1)], ['#1F7A8C', '#39B6A8', '#8FE0D0'][i], .02 * (2 - i)) for i in range(3)]
def fan(at, s, seed):
    q = random.Random(seed); e = empty(at); e.scale = (s, s, s); sk_ = q.choice(['#8D5B3E', '#E2B08A', '#C98F66', '#6F4630', '#EBC3A0']); co = q.choice(['#C2453E', '#3F7F86', '#E2A33B', '#4A5FA8', '#7A4FB0', '#4E7F56', '#D9D2C5', '#33384F']); hr = q.choice(['#1E1614', '#6E4028', '#C9A15A', '#33231C']); sheet([(-.21, -.5, 1), (-.21, .10), (-.13, .22), (0, .25), (.13, .22), (.21, .10), (.21, -.5, 1)], co, (0, 0, 0), .03, parent=e)
    sheet(circle(0, .38, .105, 24, .125), sk_ if q.random() < .3 else hr, (0, -.01, 0), .03, parent=e); k = q.random()
    if k < .42: hc = q.choice(['#D2503A', '#E8B23C', '#39B6A8', '#5B8DEF', '#F4EFE6']); sheet([(-.115, .37, 1), (-.11, .47), (0, .53), (.11, .47), (.115, .37, 1)], hc, (0, -.03, 0), .03, parent=e); sheet(circle(0, .545, .035, 12), '#F4EFE6', (0, -.03, 0), .03, parent=e)
    elif k < .60: sheet([(-.075, .46, 1), (.075, .46, 1), (0, .72, 1)], q.choice(['#FFD23F', '#FF6B57', '#5B8DEF']), (0, -.03, 0), .03, parent=e)
    arms = []
    for sd in (-1, 1):
        if q.random() < .55: a = empty((sd * .17, -.02, .14), e); strip([(0, 0), (sd * .07, .20), (sd * q.uniform(-.02, .12), .42)], .085, co, parent=a, thick=.03); sheet(circle(sd * .06, .46, .042, 12), sk_, (0, 0, 0), .03, parent=a); arms.append(a)
    return e, arms
def the_ball(at, r):
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=3, radius=r, location=at); o = bpy.context.object; q = random.Random(2); [o.data.materials.append(light_mat(c, s)) for c, s in (('#FFFFFF', 1.0), ('#FFE08A', 1.0), ('#8FD8FF', .95), ('#FF9EC6', .95), ('#B9A2FF', .95))]; o.data.polygons.foreach_set('material_index', [q.choice((0, 0, 1, 2, 3, 4)) for _ in o.data.polygons]); o['cut'] = 0.; return o
def city(crowd=True, year='2027', signs=True):
    sky('#4A3F7E', '#121B45', y=34, w=90, h=70, stretch=2.2, off=-.1); world('#4B4E8C', .62); [sheet(circle(q.uniform(-16, 16), q.uniform(14, 40), q.choice((.03, .05)), 7), light_mat('#FFF1C9', 1.), (0, 33, 0), .01, raw=True) for _ in range(70)]
    C = ['#3B4A7A', '#5A3F6E', '#2F5470', '#74434F', '#44507E', '#694A74', '#355F68', '#7A5148']
    for sd in (-1, 1):
        y = -1.0
        for i in range(6):
            d = [3.0, 2.6, 3.4, 2.8, 3.2, 3.][i]; h = [7.5, 9.5, 8.2, 11.5, 10, 13][(i + (sd > 0) * 2) % 6]; x = sd * (2.7 + .12 * i); col = C[(i * 2 + (sd > 0)) % 8]
            e = block((x, y + (d if sd < 0 else 0), 0) if sd > 0 else (x, y, 0), d, h, col, i + 10 * sd, rz=math.pi / 2 * sd * -1 if 0 else (math.pi / 2 if sd < 0 else -math.pi / 2)); e.location = (x, y if sd < 0 else y + d, 0)
            f = block((x if sd > 0 else x - 2.6, y - .02, 0), 2.6, h, mix(hexc(col), (0, 0, 0), .12), i + 40 + 10 * sd); K = [('heart', '#FFE3D8'), ('sun', '#7FD4E8'), ('tree', '#DDF2D8'), ('star', '#4A5FD0'), ('paw', '#FFD9A0'), ('note', '#FF9FB6'), ('wave', '#FFF0C8')]; a, c = K[(i + (3 if sd > 0 else 0)) % 7]; b, c2 = K[(i + (5 if sd > 0 else 2)) % 7]; sign(e, d * .14, 1.5 + (i % 3) * .5, d * .72, 1.7, c, a); sign(e, d * .2, 4.2 + (i % 2) * .8, d * .6, 2.1, c2, b, .85); y += d + .12
    t_ = block((-1.15, 19, 0), 2.3, 12.5, '#46508A', 77, lit=.75); sign(t_, .25, 7.4, 1.8, 1.5, '#1E2A66', 'none', .8); signs and (sign(t_, .35, 4.6, 1.6, 2.2, '#FFE3D8', 'heart'), sign(t_, .35, 1.9, 1.6, 2.2, '#7FD4E8', 'star')); words(year, .78, light_mat('#FFD65A', 1.2), (1.15, -.24, 8.15), thick=.06, parent=t_); sheet(rect(-.05, 12.5, .10, 4.6), '#C9CCD2', (0, 19.6, 0), .08); [block((x, y, 0), w, h, C[(i + 3) % 8], 90 + i) for i, (x, y, w, h) in enumerate(((-4.4, 21, 2.9, 10.5), (1.6, 21.4, 3., 11.5), (-7.8, 23, 3.2, 14), (5, 23, 3, 13)))]
    sheet(rect(-30, -14, 60, 50), '#2F3148', (0, 0, -.02), .03, flat=True); BALL = the_ball((0, 19.5, 14.2), .92); F_ = []
    if crowd:
        k = 0
        for r_, y in enumerate((15, 12.8, 10.8, 9, 7, 5.3, 3.8, 2.5, 1.3, .3, -.8, -1.9, -3.0, -4.1, -5.2)):
            n = 9; F_ += [(*fan((-2.35 + 4.7 * (i + .5 * (r_ % 2)) / (n - .5) + q.uniform(-.08, .08), y + q.uniform(-.15, .15), .52), q.uniform(.92, 1.08), k * 100 + r_ * 17 + i), q.uniform(0, 6), q.uniform(5, 7.5)) for i in range(n)]
        for e, arms, p, sp in F_:
            z = e.location[2]; x, y = e.location[0], e.location[1]; move(e, lambda t, z=z, x=x, y=y, p=p, sp=sp: dict(loc=(x, y, z + .06 * abs(math.sin(t * sp * .62 + p))), rot=(0, .05 * math.sin(t * sp * .5 + p), 0)), T, 3); [move(a, lambda t, p=p, sp=sp, i=i: dict(rot=(0, .28 * math.sin(t * sp + p + i * 2), 0)), T, 2) for i, a in enumerate(arms)]
    area((0, -9, 9), (0, 5, 2), 900, 6, '#C9B8FF'); area((-3.2, 6, 8), (1, 5, 0), 500, 4, '#FFB98A'); area((3.2, 6, 8), (-1, 5, 0), 500, 4, '#8FC8FF'); area((0, 16, 12), (0, 4, 2), 900, 4, '#FFE0B0'); return BALL
def rain(n, box, fall=(.5, 1.1), size=.085, seed=1, written=.25, begin=None, step=4):
    """confetti: many pieces, each with its own drift and tumble. box = (x0, x1, y0, y1, z0, z1); begin(t0) lets it start late"""
    q = random.Random(seed); P0 = [piece(1., c, k * .7) for k, c in enumerate(TINT)] + [piece(1., c, k * .7 + .3, ink='#2B2F55', heart=k % 2 == 0) for k, c in enumerate(TINT)]; x0, x1, y0, y1, z0, z1 = box; H = z1 - z0
    for p in P0: p.location = (0, -60, -20)
    for i in range(n):
        o = copy(P0[q.randrange(8) + (8 if q.random() < written else 0)], sc=size * q.uniform(.8, 1.25)); x, y, z = q.uniform(x0, x1), q.uniform(y0, y1), q.uniform(0, H); v = q.uniform(*fall); a, b, c = q.uniform(.12, .40), q.uniform(1.1, 2.4), q.uniform(0, 6); r = (q.uniform(-3.2, 3.2), q.uniform(-2.4, 2.4), q.uniform(-1.6, 1.6)); r0 = (c, c * 1.7, c * 2.3); t0 = begin(q) if begin else -99
        def f(t, x=x, y=y, z=z, v=v, a=a, b=b, c=c, r=r, r0=r0, t0=t0):
            zz = z - v * t; m = zz % H; return dict(loc=(x + a * math.sin(b * t + c), y + a * .6 * math.cos(b * .8 * t + c), z0 + m), rot=tuple(p + s * t for p, s in zip(r0, r)))
        # a piece that reaches the bottom comes back in at the top, out of sight, so it never streaks across the picture
        last = None; F_ = int(T * FPS) + 2; keys = list(range(0, F_ + step, step))
        for g in range(1, 9):
            tc = (z + (g - 1) * H) / v
            if tc * FPS < F_:
                k0 = int(tc * FPS); keys += [k0, k0 + 1]; s0 = tuple(o.scale)          # too small to see while it jumps, or the blur draws a streak
                for fr, v_ in ((k0 - 1, 1), (k0, .001), (k0 + 1, .001), (k0 + 2, 1)): o.scale = tuple(c_ * v_ for c_ in s0); o.keyframe_insert('scale', frame=fr + 1)
                o.scale = s0
        for fr in sorted(set(keys)): s = f(fr / FPS); o.location = s['loc']; o.rotation_euler = s['rot']; o.keyframe_insert('location', frame=fr + 1); o.keyframe_insert('rotation_euler', frame=fr + 1)
if which == 'open':
    city(year='2026', signs=False); rain(230, (-2.4, 2.4, -3, 12, -.5, 9.5), (.25, .6), .085, 3); g = empty((0, -2.2, 0)); L_ = []
    def hung(txt, size, z, col, xw, y=0., seed=0):
        o = empty((0, y, z), g); w = words(txt, size, col, (0, 0, 0), thick=.14, parent=o, glow=.03); bpy.context.view_layer.update(); hw = w.dimensions[0] / 2 * .86
        for s in (-1, 1): sheet(rect(s * hw - .006, size * .30, .012, 7), '#E9E2D2', (0, .02, 0), .008, parent=o)
        move(o, lambda t: (lambda d: dict(loc=(0, y, z + (1 - d) * 3.4), rot=(.05 * math.sin(t * 1.5 + seed) , .018 * math.sin(t * 1.3 + seed), .05 * math.sin(t * 1.1 + seed * 2))))(pop((t - .05 - seed * .16) / 1.25)), T); return o
    zc = 3.05 if not W else 2.62; k = 1.36 if not W else .95; hung('GOOD', .92 * k, zc + 1.35 * k, '#EAD7B0', 0, 0, 0); hung('NEWS', .92 * k, zc + .55 * k, '#EAD7B0', 0, 0, 1); hung('to end', .56 * k, zc - .10 * k, '#F2694C', 0, 0, 2); hung('2026', .98 * k, zc - .80 * k, '#F5BE2E', 0, 0, 3)
    area((-3, -8, 6), (0, -2.2, 3), 330, 1.2, '#FFE6C8'); sl = slip(.15); move(sl, lambda t: dict(loc=(1.72 - .06 * t + .12 * math.sin(t * 2.1), -3.1, 5.0 - .95 * t), rot=(t * 2.1, .5 * math.sin(t * 2), t * 1.2)), T); cam = camera(32 if not W else 30, .85)
    film(cam, lambda t: (lambda u: dict(at=(mix(-.35, .25, u), mix(-10.2, -9.0, u), mix(2.2, 2.5, u)), to=(0, 0, 3.15) if not W else (0, 0, 2.7), focus=(0, -2.2, 3)))(ease(t / T)), T)
if which == 'square':
    BALL = city(); move(BALL, lambda t: dict(loc=(0, 19.5, mix(16.3, 13.75, ease((t - .1) / 2.5))), rot=(0, 0, t * .5)), T); t1 = cue('square', 1); throw = word('square', 'thousand') - .6
    rain(560, (-2.6, 2.6, -4.2, 13, -.4, 10.5), (.45, 1.0), .085, 5); rain(26, (-1.1, 1.1, -7.2, -5.2, 1.0, 7.0), (.30, .55), .15, 9, written=1.)
    # people on a roof ledge, throwing it by hand
    for sd, x, y, z, sk_, st, tp, hr in ((1, -1.55, -4.4, 7.30, '#8D5B3E', 'beanie', '#C2453E', '#1E1614'), (-1, 1.62, -3.9, 7.05, '#E2B08A', 'long', '#3F7F86', '#7A4A2C')):
        side_ = empty((0, 0, 0)); move(side_, lambda t, sd=sd: dict(loc=(-sd * 1.9 * ease2((t - 3.9) / 2.2), 0, 0)), T)          # the roofs slide away like scenery once the camera is past them
        J = person((x, y, z), 1.05, sk_, hr, st, tp, '#31405E', face=sd, hat='#E8B23C', scarf='#F4EFE6', parent=side_); pose(J, legR=6, legL=-6, foreR=30, foreL=26); [move(J[a], lambda t, k=k: dict(rot=(0, -math.radians(-30 + (165 if k == 0 else 150) * ease(((t * .62 + .12 * k + .1) % 1) / .26) * (1 - ease((((t * .62 + .12 * k + .1) % 1) - .40) / .5))), 0)), T) for k, a in enumerate(('armR', 'armL'))]; move(J['body'], lambda t: dict(rot=(0, math.radians(4 + 12 * ease(((t * .62 + .1) % 1) / .3) * (1 - ease((((t * .62 + .1) % 1) - .4) / .5))), 0)), T)
        b = block((x - (1.9 if sd > 0 else .55), y - .25, z - 9), 2.45, 8.98, '#5A3F6E' if sd > 0 else '#2F5470', 200 + sd); b.parent = side_; sheet(rect(x - (1.98 if sd > 0 else .62), z - .05, 2.6, .30), '#8A6A92' if sd > 0 else '#5C8296', (0, y - .32, 0), .12, parent=side_)
        q4 = random.Random(sd + 5)
        for i in range(64):          # each handful
            h0 = i % 4; t0 = (h0 + .36 - .1) / .62; o = piece(.10 * q4.uniform(.8, 1.2), q4.choice(TINT), q4.random() * 6, ink='#2B2F55' if q4.random() < .4 else None); vx, vy, vz = sd * q4.uniform(.5, 1.5), q4.uniform(-.7, .7), q4.uniform(.7, 2.0); rr = [q4.uniform(-6, 6) for _ in range(3)]; w_ = q4.uniform(.45, .8); ph = q4.uniform(0, 6)
            def f(t, t0=t0, vx=vx, vy=vy, vz=vz, rr=rr, w_=w_, ph=ph, x=x, y=y, z=z, sd=sd): u = t - t0; k = 1 - math.exp(-2.2 * max(0, u)); return dict(loc=(x + sd * .28 + vx * k / 1.1 + .18 * math.sin(u * 1.9 + ph) * k, y - .05 + vy * k, z + 1.05 + vz * k / 2.0 - w_ * max(0, u - .25)), rot=tuple(a * u * .5 + ph for a in rr), scale=1. if u > 0 else .001)
            move(o, f, T, 2)
    sl = slip(.17); tb = t1 + 1.2
    move(sl, lambda t: (lambda u: dict(loc=mix((.35 + .30 * math.sin(t * 1.3), -5.6, max(2.6, 8.2 - .62 * t)), (.0, -6.4, 2.35 + .05 * math.sin(t * 2)), u), rot=mix((t * 2.2, .5 * math.sin(t * 2), t * .9), (math.pi / 2 + .12 * math.sin(t * 1.6), .10 * math.sin(t * 1.9), .08 * math.sin(t * 1.2)), u), scale=mix(1., 2.1, u)))(ease2((t - T + 2.6) / 2.2)), T)
    cam = camera(30 if not W else 27, 1.5)
    def go(t): u = ease2((t - .9) / (t1 - 1.2)); v = ease2((t - t1 - .2) / (T - t1 - .4)); a = mix(mix((0, -9.4, 9.0), (0, -9.6, 3.2), u), (0, -8.4, 2.3), v); b = mix(mix((0, 1, 7.6), (0, 5, 4.4), u), (0, 0, 2.75), v); return dict(at=a, to=b, focus=mix(mix((0, -4.2, 8), (0, 2, 3), u), (0, -6.3, 2.4), ease((t - T + 2.8) / 1.6)), lens=mix(30, 40, v) if not W else mix(27, 34, v))
    film(cam, go, T)
if which == 'yours':
    world('#3A3D70', .7); sky('#7A4F8E', '#1B2457', stretch=1.7, off=-.28, y=20, z0=-16); q5 = random.Random(4); [sheet(circle(q5.uniform(-7, 7), q5.uniform(-6, 12), q5.uniform(.14, .34), 20), light_mat(q5.choice(BL), 1.), (0, q5.uniform(10, 16), 0), .02, raw=True) for BL in [['#FFC56E', '#F2694C', '#8FD8FF', '#FF9EC6', '#FFE08A', '#9ED36A']] for _ in range(90)]
    rain(50, (-1.6, 1.6, -.5, 5, -2.5, 3.2), (.25, .5), .14, 12, written=.6); AMP[0] = .28; S = piece(2.0, '#FFD23F', 1.2, thru=.2, glow=.34); move(S, lambda t: dict(loc=(0, 0, .25 + .03 * math.sin(t * 2)), rot=(math.pi / 2 - .10 + .05 * math.sin(t * 1.7), .04 * math.sin(t * 1.4) - .05, .06 * math.sin(t * 1.2))), T)
    pc = empty((0, 0, 0)); bx = empty((0, 0, 0), pc); [sheet(P, c, (0, -.02 * k, 0), .09, parent=bx) for k, (P, c) in enumerate((([(-.075, .26, 1), (.075, .26, 1), (.075, 1.75, 1), (-.075, 1.75, 1)], '#E8694A'), ([(0, 0, 1), (.075, .26, 1), (-.075, .26, 1)], '#E9C79A'), ([(0, 0, 1), (.022, .08, 1), (-.022, .08, 1)], '#2B2F55'), ([(-.078, 1.75, 1), (.078, 1.75, 1), (.078, 1.86, 1), (-.078, 1.86, 1)], '#C9CCD2'), ([(-.075, 1.86, 1), (.075, 1.86, 1), (.07, 2.02), (-.07, 2.02)], '#F58FB8')))]; bx.rotation_euler = (.50, .62, 0)
    # the question is written on it, word by word, by the pencil
    INK = paper('#2B2F55', thru=0); ws = [(l_, x_) for l_ in (0, 1) for x_ in (['What', 'would', 'you'], ['write', 'on', 'yours?'])[l_]]; F_ = 'C:/Windows/Fonts/segoeprb.ttf'; pos = []; tw = [word('yours', k_) for k_ in ('What', 'would', 'you', 'write', 'on', 'yours')]
    for l_ in (0, 1):
        o_ = []; x = 0
        for w_ in (['What', 'would', 'you'], ['write', 'on', 'yours?'])[l_]: g = empty((0, 0, 0), S); g.rotation_euler = (0, 0, 0); w = words(w_, .315, INK, (0, 0, 0), F_, thick=.004, parent=g, align='LEFT'); w.rotation_euler = (0, 0, 0); bpy.context.view_layer.update(); o_.append((g, x, w.dimensions[0])); x += w.dimensions[0] + .12
        for g, x_, wd in o_: pos.append((g, x_ - (x - .12) / 2, wd, .19 - .42 * l_))
    for i, (g, x, wd, y) in enumerate(pos): move(g, lambda t, i=i, x=x, y=y: dict(loc=(x, y, max(curl(x + a_, y + b_, 2.0, 1.2) for a_ in (0, .15, .3, .45, .6) for b_ in (-.1, .15)) + .012), scale=(max(.001, ease((t - tw[i] + .10) / .16)), 1 if t > tw[i] - .09 else .001, 1)), T)
    def tip(t):
        i = max([k_ for k_ in range(6) if t > tw[k_] - .10] or [0]); g, x, wd, y = pos[i]; u = min(1, max(0, (t - tw[i] + .10) / .20)); e_ = max(0, (t - tw[-1] - .35) / .5); return (x + wd * u + .25 * ease(e_), y - .02 + .05 * math.sin(t * 34) * (u < 1) + .10 * ease(e_))
    move(pc, lambda t: (lambda u, p: dict(loc=(mix(2.4, p[0], u), -.26, mix(-1.4, .25 + p[1], u))))(ease2((t - .02) / .34), tip(t)), T)
    area((-3, -5, 4), (0, 0, 0), 260, 1.4, '#FFE0B8'); area((4, -4, 1), (0, 0, 0), 90, 3, '#9FB4FF'); area((0, 4, 3), (0, 0, 0), 160, 3, '#FFC98A'); cam = camera(46 if not W else 46, 1.1); film(cam, lambda t: dict(at=(0, mix(-6.7, -6.1, ease(t / T)) if not W else mix(-4.9, -4.5, ease(t / T)), .30), to=(0, 0, .22), focus=(0, -.05, .25)), T)
if which == 'end':
    city(signs=False); rain(330, (-2.6, 2.6, -4.5, 12, -.4, 9.5), (.35, .8), .085, 15); g = empty((0, -2.4, 0))
    def hung(txt, size, z, col, seed, font='fredoka700', thr=True):
        o = empty((0, 0, z), g); w = words(txt, size, col, (0, 0, 0), font, thick=.14, parent=o, glow=.03); bpy.context.view_layer.update(); hw = w.dimensions[0] / 2 * .86; thr and [sheet(rect(s * hw - .006, size * .30, .012, 7), '#E9E2D2', (0, .02, 0), .008, parent=o) for s in (-1, 1)]
        move(o, lambda t: (lambda d: dict(loc=(0, 0, z + (1 - d) * 3.4), rot=(.05 * math.sin(t * 1.5 + seed), .016 * math.sin(t * 1.3 + seed), .05 * math.sin(t * 1.1 + seed * 2))))(pop((t - .02 - seed * .13) / 1.2)), T)
    k = 1.34 if not W else .92; zc = 3.3 if not W else 2.75; hung('HAPPY', .86 * k, zc + 1.15 * k, '#EAD7B0', 0); hung('NEW', .92 * k, zc + .38 * k, '#F2694C', 1); hung('YEAR', .92 * k, zc - .42 * k, '#F5BE2E', 2)
    area((-3, -8, 6), (0, -2.4, 3), 330, 1.2, '#FFE6C8'); sl = slip(.15); move(sl, lambda t: dict(loc=(-1.62 + .04 * t + .12 * math.sin(t * 2.1), -3.2, 5.2 - .62 * t), rot=(t * 2.1, .5 * math.sin(t * 2), t * 1.2)), T); cam = camera(32 if not W else 30, .85)
    film(cam, lambda t: (lambda u: dict(at=(mix(.3, -.15, u), mix(-9.0, -9.9, u), mix(2.5, 2.3, u)), to=(0, 0, 2.95) if not W else (0, 0, 2.6), focus=(0, -2.4, 3)))(ease(t / T)), T)
shoot(which, T, cam, 64)
