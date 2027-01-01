import sys, os; sys.path.insert(0, "C:/Users/lilli/AI-Shared/agents/dello/good-news-2026/build")
from street import *; from folk import *
burn = 'burn' in sys.argv; which = 'burn' if burn else 'giants'; start(); T = dur(which); W = wide(); print('T', T); q = random.Random(11)
def girth(z, R0): return R0 * (1 + .62 * math.exp(-z / .9) + .10 * math.exp(-z / 4)) * (1 - .016 * z)
def trunk(at, R0, H, cols, n=40, seed=1, gap=1.32, inside=None, top=None, pieces=3, front=True):
    """a giant's trunk, wrapped strip by strip in torn bark"""
    q = random.Random(seed); e = empty(at)
    if inside: N_ = 26; V = [(girth(z, R0) * .93 * math.cos(a * math.tau / N_), girth(z, R0) * .93 * math.sin(a * math.tau / N_), z) for z in [H * i / 30 for i in range(31)] for a in range(N_)]; mesh(V, [(i * N_ + a, i * N_ + (a + 1) % N_, i * N_ + N_ + (a + 1) % N_, i * N_ + N_ + a) for i in range(30) for a in range(N_)], inside, parent=e)
    for layer in range(2):
        for k in range(n):
            a0 = (k + layer * .5 + q.uniform(-.2, .2)) * math.tau / n
            if front and math.sin(a0) > .35: continue
            z = -.1; wob = q.uniform(0, 6)
            while z < H:
                l = H / pieces * q.uniform(.55, 1.5); z1 = min(H * (1 if not top else top(a0, q)), z + l); wd = math.tau / n * gap * q.uniform(.7, 1.15); lift = 1 + .012 + .028 * layer + q.uniform(0, .018); V = []; m = max(6, int((z1 - z) / .28)); j = 5
                if z1 - z < .3: break
                for i in range(m + 1):
                    u = i / m; zz = z + (z1 - z) * u; tp = min(1, .25 + 5 * min(u, 1 - u)) ** .6; c = a0 + .045 * math.sin(zz * .9 + wob) + .02 * math.sin(zz * 2.3 + wob * 2)
                    for s in range(j): v = s / (j - 1) - .5; a = c + v * wd * tp; r = girth(zz, R0) * (lift + .035 * math.cos(v * math.pi) + .05 * max(0, .06 - min(u, 1 - u)) * 8 * .3); V.append((r * math.cos(a), r * math.sin(a), zz + q.uniform(-.03, .03) * (i in (0, m)) * 3))
                mesh(V, [(i * j + s, i * j + s + 1, i * j + j + s + 1, i * j + j + s) for i in range(m) for s in range(j - 1)], q.choice(cols), parent=e, solid=.022, thru=0 if inside else .08, smooth_=True); z = z1 + q.uniform(-.25, .05)
                if top and z > H * .8: break
    return e
def frond(at, l, col, a, seed=0):
    q = random.Random(seed); n = 13; P = []; Rr = []
    for i in range(n): u = i / n; w = l * .30 * math.sin(math.pi * min(1, .12 + u * .92)) ** .8; y = l * u; P += [(-w, y + w * .55, 1), (-.012 * l, y + l / n * .55, 1)]; Rr += [(w, y + w * .55, 1), (.012 * l, y + l / n * .55, 1)]
    o = sheet(P + [(0, l * 1.02, 1)] + Rr[::-1] + [(0, 0, 1)], col, at, .012, thru=.3); o.rotation_euler = (math.pi / 2 - q.uniform(.1, .5), a, 0); return o
def boughs(at, w, col, seed, thick=.05):          # one cut cloud of needles
    q = random.Random(seed); n = 34; return sheet([((w * .5) * math.cos(t) * r, (w * .30) * math.sin(t) * r) for i in range(n) for t, r in [(i * math.tau / n, (1.0 if i % 2 else .80) * (1 + .16 * math.sin(3 * i * math.tau / n + seed)) * q.uniform(.92, 1.06))]], col, at, thick, raw=True, thru=.35)
RED = ['#B4532F', '#9C4326', '#C4663A', '#8A3A22', '#D07A48', '#A84B2B']
if not burn:
    sk, *_ = sky('#FFE9B0', '#8CCBD8', stretch=2.2, off=-.3); world('#BFD9D0', .75)
    for i, (y, col, n) in enumerate(((17, '#C6CFA4', 7), (13, '#A3B486', 6), (9.4, '#7F9668', 5))):          # the grove fading into morning haze
        for k in range(n): x = (k - (n - 1) / 2) * (4.9 - i * .4) + q.uniform(-.8, .8) + (2.0 if k >= n / 2 else -2.0) * (.25 + .25 * i); w = q.uniform(.5, .95) * (1 + .25 * i); sheet([(x - w * 1.35, -1), (x - w * .86, 1.2), (x - w * .74, 24, 1), (x + w * .74, 24, 1), (x + w * .86, 1.2), (x + w * 1.35, -1)], mix(hexc(col), hexc('#A8553A'), .16 + .14 * i), (0, y, 0), .06, glow=.10); [boughs((x + q.uniform(-1.3, 1.3), y - .3, z + q.uniform(-.8, .8)), q.uniform(2.2, 3.8), mix(hexc(col), hexc('#4F7A48'), .25 + .2 * i), k * 9 + z + i, .05) for z in (9, 11.4, 13.6, 16, 18.5)]
    trunk((0, 3.2, 0), 1.62, 19, RED, inside='#5E2817')
    for i in range(30):          # its crown
        z = 9.8 + i * .36 + q.uniform(-.3, .3); s = 1 if i % 2 else -1; l = q.uniform(1.6, 3.2); x = s * (1.1 + l * .55); y = 3.2 - q.uniform(.4, 2.0); strip([(s * .9, z - .5), (s * (.9 + l * .5), z - .15), (s * (.9 + l), z + .25)], .20, q.choice(RED), (0, y + .1, 0), taper=lambda u: 1 - .75 * u, thick=.06); boughs((x + s * .5, y, z + .25), l * 1.25, q.choice(['#4E8246', '#639A50', '#3F7040', '#7BAF5A']), i, .06); boughs((x + s * q.uniform(-.5, 1.1), y - .35, z + .75), l * .85, q.choice(['#6FA654', '#86B963', '#558B49']), i + 50, .05)
    sheet([(-9, -1), (-9, .5), (-5, .32), (-2, .12), (2, .10), (5, .30), (9, .55), (9, -1)], '#6E5638', (0, 1.2, 0), .06); sheet([(-9, -1), (-9, .28), (-4, .14), (0, .03), (4, .12), (9, .3), (9, -1)], '#86683F', (0, .2, 0), .06); sheet(rect(-12, -9, 24, 11), '#8A6B42', (0, 0, -.02), .03, flat=True)
    for i in range(46): x = q.choice((-1, 1)) * (q.uniform(.95, 4.2)); y = q.uniform(-2.6, .9); frond((x, y, 0), q.uniform(.5, 1.0), q.choice(['#5F9148', '#79AB52', '#4A7A42', '#94BE5F']), q.uniform(-.9, .9), i)
    P = person((-.62, -1.25, 0), .95, '#C98F66', '#33231C', 'bun', '#D2503A', '#4B5B45', face=1); pose(P, legR=5, legL=-7, armR=14, foreR=22, armL=4, foreL=12, head=-20); sheet([(-.215, .02), (-.225, .20), (-.17, .30), (-.075, .30), (-.07, .0), (-.14, -.03)], '#E8B23C', (0, -.012, 0), .06, parent=P['body']); sheet(rect(-.20, .055, .10, .10), '#C78F22', (0, -.05, 0), .02, parent=P['body'])
    move(P['head'], lambda t: dict(rot=(0, -math.radians(-4 + 38 * ease((t - .3) / 1.6)), 0)), T)
    ray = bpy.data.materials.new('ray'); ray.use_nodes = True; N = ray.node_tree.nodes; L = ray.node_tree.links; N.clear(); o = N.new('ShaderNodeOutputMaterial'); tr = N.new('ShaderNodeBsdfTransparent'); em = N.new('ShaderNodeEmission'); em.inputs[0].default_value = (*hexc('#FFE7A8'), 1); em.inputs[1].default_value = .9; mx = N.new('ShaderNodeMixShader'); mx.inputs[0].default_value = .065; L.new(tr.outputs[0], mx.inputs[1]); L.new(em.outputs[0], mx.inputs[2]); L.new(mx.outputs[0], o.inputs[0])
    for i, (x, w, y) in enumerate(((-3.6, .7, .9), (-1.9, .35, .6), (2.4, .8, 1.0), (4.0, .5, .7))): r = sheet([(x + 5, 20, 1), (x + 5 + w, 20, 1), (x + w * 2.2, 0, 1), (x, 0, 1)], ray, (0, y, 0), .004); move(r, lambda t, i=i, y=y: dict(loc=(.18 * math.sin(t * .5 + i), y, 0)), T, 4)
    area((7, -6, 14), (0, 3, 6), 2500, 3, '#FFD9A0'); area((-7, -8, 5), (0, 3, 4), 900, 6, '#BFE0E4'); area((0, 9, 16), (0, 3, 8), 900, 6, '#FFF0C0')
    sl = slip(.13); move(sl, lambda t: dict(loc=(.75 + .5 * math.sin(t * 1.3), -1.5 + .5 * math.sin(t * .8), 1.0 + 1.62 * t + .2 * math.sin(t * 2.1)), rot=(t * 1.9, .5 * math.sin(t * 2), t * 1.1)), T); cam = camera(30 if not W else 26, 1.4)
    def go(t): u = ease2((t - .55) / (T - .9)); return dict(at=(mix(.25, -.3, u), mix(-5.6, -8.2, u), mix(.95, 8.2, u)), to=(mix(-.05, 0, u), mix(0, 3, u), mix(1.35, 10.4, u)), focus=mix((-.4, -1.2, .8), (0, 1.8, 10), min(1, u * 1.6)), lens=mix(40, 28, u) if not W else mix(34, 24, u))
    film(cam, go, T)
else:
    sk, *_ = sky('#F0702E', '#5A2436', stretch=2.4, off=-.30); world('#7A3E38', .45); BL = ['#2A2322', '#1F1B1C', '#3A2F2C', '#171415', '#453733']
    for i, (y, col, n) in enumerate(((17, '#A84A34', 8), (13, '#74303000'[:7], 7), (9.4, '#481F26', 5))):
        for k in range(n): x = (k - (n - 1) / 2) * (4.4 - i * .3) + q.uniform(-.8, .8) + (2.0 if k >= n / 2 else -2.0) * (.2 + .25 * i); w = q.uniform(.35, .75) * (1 + .2 * i); h = q.uniform(8, 17); sheet([(x - w * 1.35, -1), (x - w * .86, 1.2), (x - w * .6, h * .8), (x - w * .55, h, 1), (x - w * .2, h * .93, 1), (x, h * 1.08, 1), (x + w * .25, h * .9, 1), (x + w * .5, h * .97, 1), (x + w * .6, h * .8), (x + w * .86, 1.2), (x + w * 1.35, -1)], col, (0, y, 0), .06, glow=.06)
    trunk((0, 3.2, 0), 1.62, 12.5, BL, n=34, seed=5, gap=1.02, inside=light_mat('#FF5A1C', 2.6), top=lambda a, q: q.uniform(.66, 1.0), pieces=2.4)
    for s, z, l in ((1, 7.6, 2.3), (-1, 8.6, 1.9), (1, 9.9, 1.4), (-1, 6.4, 1.5)): strip([(s * 1.1, z), (s * (1.1 + l * .5), z + .3), (s * (1.1 + l), z + .95)], .34, '#231D1D', (0, 2.0, 0), taper=lambda u: 1 - .8 * u, thick=.08); strip([(s * (1.1 + l * .45), z + .25), (s * (1.2 + l * .6), z + .95)], .14, '#1D1819', (0, 1.96, 0), taper=lambda u: 1 - .7 * u, thick=.05)
    for i, (y, z, col, sp) in enumerate(((7, 5.5, '#8E4438', .32), (5.6, 9.2, '#B25A3E', -.25), (6.4, 13, '#70353A', .4))):          # curls of smoke
        g = empty((0, y, z))
        for k in range(4): x = (k - 1.5) * 4.4 + i; strip([(x - 2.2, 0), (x - 1, .55), (x + .2, .1), (x + 1.3, .55), (x + 2.0, .25), (x + 1.7, -.12), (x + 1.35, .12)], .42, col, taper=lambda u: math.sin(math.pi * min(1, u * .9 + .1)) ** .7, thick=.05, parent=g, thru=.3)
        move(g, lambda t, sp=sp, y=y, z=z, i=i: dict(loc=(sp * t * 1.5, y, z + .1 * math.sin(t * 1.2 + i))), T, 2)
    sheet([(-9, -1), (-9, .5), (-5, .32), (-2, .12), (2, .10), (5, .30), (9, .55), (9, -1)], '#2E2423', (0, 1.2, 0), .06); sheet([(-9, -1), (-9, .28), (-4, .14), (0, .03), (4, .12), (9, .3), (9, -1)], '#3B2D2A', (0, .2, 0), .06); sheet(rect(-12, -9, 24, 11), '#41332E', (0, 0, -.02), .03, flat=True)
    for i in range(80): x, y = q.uniform(-4, 4), q.uniform(-3, .9); sheet([(math.cos(a * 1.05) * .09 * q.uniform(.5, 1.3), math.sin(a * 1.05) * .07 * q.uniform(.5, 1.3)) for a in range(6)], q.choice(['#5C4F4C', '#7A6B66', '#2A2120', '#93847C']), (x, y, .015 + .002 * i / 9), .012, flat=True)
    for i in range(110):          # embers
        x, y, z, sp, r = q.uniform(-3.8, 3.8), q.uniform(-3, 2.2), q.uniform(-7, 9), q.uniform(.7, 2.0), q.uniform(.018, .05); o_ = sheet([(-r, -r * .6, 1), (r * .7, -r, 1), (r, r * .8, 1), (-r * .5, r, 1)], light_mat(q.choice(('#FF7A22', '#FFB13C', '#FF4E16')), q.choice((2.5, 4))), (x, y, z), .008); move(o_, lambda t, x=x, y=y, z=z, sp=sp, i=i: dict(loc=(x + .3 * math.sin(t * 1.4 + i), y, z + sp * t), rot=(t * 2 + i, t * 1.4, i)), T, 4)
    area((0, 8.5, 5), (0, 0, 3), 1500, 7, '#FF7A33'); area((-7, -7, 7), (0, 3, 4), 700, 4, '#C77A78'); area((6, -7, 3), (0, 3, 3), 420, 4, '#FF9A5A')
    sl = slip(.13); move(sl, lambda t: dict(loc=(1.35 - .30 * t + .16 * math.sin(t * 2.4), -2.2, max(.05, 3.6 - .98 * t)), rot=(t * 1.8, .4 * math.sin(t * 2), t)), T); cam = camera(30 if not W else 26, 1.4)
    film(cam, lambda t: (lambda u: dict(at=(mix(-.5, .15, u), mix(-7.0, -5.4, u), mix(3.6, 1.2, u)), to=(0, 2, mix(5.4, 2.6, u)) if not W else (0, 2, mix(4.6, 2.2, u)), focus=(0, 1.5, 2.5)))(ease(t / T)), T)
shoot(which, T, cam, 64)
