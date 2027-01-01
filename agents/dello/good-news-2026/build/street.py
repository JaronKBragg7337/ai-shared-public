"""Detroit, east side: empty lots between brick houses, and small green trees. Used twice: 'street' (planting) and 'grow' (three thousand years)."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from paper import *
def cone(r, h, z, col, parent, k=17, lift=.18, seed=0, sag=.12):
    """one skirt of needles: a paper cone with a cut fringe"""
    q = random.Random(seed); V = [(0, 0, z + h)]; F = []; n = k * 4; ring = []
    for a, u in ((.35, .30), (.72, .68)):
        ring.append(len(V))
        for i in range(n): t = i * math.tau / n; rr = r * a * (1 + .05 * math.cos(t * k)); V.append((rr * math.cos(t), rr * math.sin(t), z + h * (1 - u) + .015 * r * math.cos(t * k)))
    ring.append(len(V)); L = [q.uniform(.86, 1.08) for _ in range(k)]
    for i in range(n): t = i * math.tau / n; j = i % 4; s = (.80, .93, 1.0, .93)[j] * (L[i // 4] if j else 1); V.append((r * s * math.cos(t), r * s * math.sin(t), z + h * (lift - 1) * .0 - h * sag * (s - .7) * 1.6 + (0 if j else .05 * h)))
    F += [(0, ring[0] + i, ring[0] + (i + 1) % n) for i in range(n)]
    for a, b in zip(ring, ring[1:]): F += [(a + i, b + i, b + (i + 1) % n, a + (i + 1) % n) for i in range(n)]
    return mesh(V, F, col, parent=parent, thru=.30, solid=.006 * r)
GREENS = ['#5E8F4A', '#6FA052', '#4B7D45', '#7FB05C', '#3F6E44']
def sapling(at, h=1., seed=0, tiers=5, red='#A4532F'):
    """a young giant sequoia, made of cut skirts, standing on its own little trunk"""
    q = random.Random(seed); e = empty(at); V = []; F = []; n = 9
    for z, r in ((0, .055), (.35, .04), (.90, .008)):
        for i in range(n): a = i * math.tau / n; V.append((r * h * math.cos(a) * (1 + .12 * (i % 2)), r * h * math.sin(a) * (1 + .12 * (i % 2)), z * h))
    for k in (0, n): F += [(k + i, k + (i + 1) % n, k + n + (i + 1) % n, k + n + i) for i in range(n)]
    mesh(V, F, red, parent=e)
    for i in range(tiers): u = i / (tiers - 1); c = cone(h * mix(.33, .10, u ** .85), h * mix(.36, .24, u), h * mix(.16, .80, u), GREENS[(seed + i) % 5], e, k=int(mix(19, 9, u)), seed=seed * 31 + i); c.rotation_euler = (q.uniform(-.04, .04), q.uniform(-.04, .04), q.uniform(0, 6)); c['tier'] = u
    return e
def house(x, y, w, h, brick, roof, trim='#F1E6D0', seed=0, porch=True, flip=1, lit=True):
    q = random.Random(seed); e = empty((x, y, 0)); d = 2.6; gh = w * .52; wins = []; ww, wh = w * .19, h * .20
    P = [(-w / 2, 0, 1), (w / 2, 0, 1), (w / 2, h, 1), (0, h + gh, 1), (-w / 2, h, 1)]; H = []
    for cx, cy in ((-.24, .66), (.24, .66), (.25 * flip, .20)): H.append(rect(cx * w - ww / 2, cy * h, ww, wh)); wins.append((cx * w, cy * h))
    H.append(circle(0, h + gh * .32, w * .075, 22)); sheet(P, brick, (0, 0, 0), .07, H, e, jit=.004)
    sheet([(-w / 2 + .1, .1, 1), (w / 2 - .1, .1, 1), (w / 2 - .1, h - .1, 1), (0, h + gh - .2, 1), (-w / 2 + .1, h - .1, 1)], light_mat('#FFB95E', 2.2) if lit else paper('#33404F'), (0, .35, 0), .01, parent=e)
    for _ in range(int(26 * w)):          # odd bricks, pasted on
        bx, bz = q.uniform(-w / 2 + .06, w / 2 - .26), int(q.uniform(.1, h - .1) / .085) * .085
        if all(abs(bx + .1 - cx) > ww / 2 + .19 or not wy - .12 < bz < wy + wh + .06 for cx, wy in wins) and not (porch and abs(bx + .1 + w * .22 * flip) < w * .24 and bz < 1.2): sheet(rect(bx, bz, .19, .072), mix(hexc(brick), q.choice(((.9, .55, .35), (.05, .02, .02))), q.uniform(.10, .26)), (0, -.030, 0), .012, parent=e, bev=0)
    for cx, wy in wins:
        for r_, c_ in ((rect(cx - ww / 2 - .06, wy - .06, ww + .12, .06), trim), (rect(cx - ww / 2 - .06, wy + wh, ww + .12, .07), trim), (rect(cx - ww / 2 - .06, wy, .06, wh), trim), (rect(cx + ww / 2, wy, .06, wh), trim), (rect(cx - .014, wy, .028, wh), trim), (rect(cx - ww / 2, wy + wh * .48, ww, .028), trim)): sheet(r_, c_, (0, -.045, 0), .03, parent=e)
        sheet([(cx - ww / 2, wy, 1), (cx - ww * .22, wy, 1), (cx - ww * .34, wy + wh * .5), (cx - ww * .10, wy + wh, 1), (cx - ww / 2, wy + wh, 1)], '#F7D9A0', (0, .1, 0), .008, parent=e, thru=.6)
    for s in (-1, 1): sheet([(0, h + gh + .10, 1), (s * (w / 2 + .26), h - .20, 1), (s * (w / 2 + .26), h - .36, 1), (0, h + gh - .08, 1)], trim, (0, -.16, 0), .05, parent=e)
    V = [(-w / 2 - .3, -.3, h - .24), (0, -.3, h + gh + .14), (w / 2 + .3, -.3, h - .24), (-w / 2 - .3, d, h - .24), (0, d, h + gh + .14), (w / 2 + .3, d, h - .24)]; mesh(V, [(0, 1, 4, 3), (1, 2, 5, 4)], roof, parent=e, solid=.05)
    for s in (-1, 1): mesh([(s * w / 2, 0, 0), (s * w / 2, d, 0), (s * w / 2, d, h), (s * w / 2, 0, h)], [(0, 1, 2, 3)], brick, parent=e, solid=.04)
    if porch:
        px = -w * .22 * flip; pw = w * .46; sheet(rect(px - .20, 0, .40, .95), '#2F5D62', (0, -.03, .18), .03, parent=e); sheet(circle(px + .13, .62, .022, 10), '#E8B64C', (0, -.06, .18), .02, parent=e)
        for k_ in (0, 1): mesh([(px - pw / 2 - .1 * k_, -.75 - .2 * k_, 0), (px + pw / 2 + .1 * k_, -.75 - .2 * k_, 0), (px + pw / 2 + .1 * k_, 0, 0), (px - pw / 2 - .1 * k_, 0, 0), *[(a, b, .18 - .09 * k_) for a, b in ((px - pw / 2 - .1 * k_, -.75 - .2 * k_), (px + pw / 2 + .1 * k_, -.75 - .2 * k_), (px + pw / 2 + .1 * k_, 0), (px - pw / 2 - .1 * k_, 0))]], [(0, 1, 5, 4), (4, 5, 6, 7), (1, 2, 6, 5), (3, 0, 4, 7)], '#C9B79B', parent=e)
        for s in (-1, 1): sheet(rect(px + s * (pw / 2 - .07) - .045, .18, .09, 1.12), trim, (0, -.70, 0), .06, parent=e)
        mesh([(px - pw / 2 - .12, -.85, 1.28), (px + pw / 2 + .12, -.85, 1.28), (px + pw / 2 + .12, .02, 1.62), (px - pw / 2 - .12, .02, 1.62)], [(0, 1, 2, 3)], roof, parent=e, solid=.05); sheet(rect(px - pw / 2 - .12, 1.16, pw + .24, .13), trim, (0, -.84, 0), .04, parent=e)
    return e
def bare_tree(at, h, col='#6B5648', seed=1, th=.03):
    q = random.Random(seed); e = empty(at)
    def limb(x, y, a, l, w, d):
        x2, y2 = x + math.cos(a) * l, y + math.sin(a) * l; m = ((x + x2) / 2 + q.uniform(-.06, .06) * l, (y + y2) / 2); strip([(x, y), m, (x2, y2)], w, col, (0, q.uniform(-.05, .05) * h * .2, 0), taper=lambda u: 1 - .35 * u, parent=e, thick=th)
        if d: [limb(x2, y2, a + s * q.uniform(.30, .62), l * q.uniform(.62, .80), w * .64, d - 1) for s in ((-1, 1) if q.random() < .8 else (-1, 1, .1))]
    limb(0, 0, math.pi / 2 + q.uniform(-.06, .06), h * .33, h * .055, 4); return e
def cloud(at, w, col='#FFF6E6', seed=0):
    q = random.Random(seed); P = [(-w / 2, 0, 1)]; n = 5
    for i in range(n): x = -w / 2 + w * (i + .5) / n; r = w / n * .72 * (1.5 - abs(i - 2) * .32); P += [(x - r * .52, r * .72), (x, r * 1.12), (x + r * .52, r * .72)]
    P.append((w / 2, 0, 1)); return sheet(P, col, at, .05, thru=.25, glow=.38)
def grass(y, x0, x1, h, col, seed, base=.0, thick=.012):
    q = random.Random(seed); P = [(x0, -.4)]; x = x0
    while x < x1: w = q.uniform(.03, .06); hh = h * q.uniform(.5, 1.1); P += [(x, base), (x + w * q.uniform(.2, .9), base + hh), (x + w, base)]; x += w
    P.append((x1, -.4)); return sheet(P, col, (0, y, 0), thick, raw=True, thru=.3)
def slip(size=.16, col='#FFD23F', parent=None):          # the yellow piece of confetti that travels through the whole film
    n = 8; V = [(size * (i / n - .5), size * .72 * (j / 2 - .5), .10 * size * math.cos((i / n - .5) * 3.0)) for i in range(n + 1) for j in range(3)]; F = [(i * 3 + j, i * 3 + 3 + j, i * 3 + 4 + j, i * 3 + 1 + j) for i in range(n) for j in range(2)]; return mesh(V, F, col, parent=parent, solid=.006 * size / .16, smooth_=True, glow=.30, thru=.3, grain=.5)
def sky(col_low, col_high, y=22, w=60, h=44, stretch=2.6, off=-.42, z0=-6):
    m = bpy.data.materials.new('sky'); m.use_nodes = True; N = m.node_tree.nodes; L = m.node_tree.links; N.clear(); o = N.new('ShaderNodeOutputMaterial'); e = N.new('ShaderNodeEmission'); tc = N.new('ShaderNodeTexCoord'); sp = N.new('ShaderNodeSeparateXYZ'); L.new(tc.outputs['Generated'], sp.inputs[0]); mx = N.new('ShaderNodeMix'); mx.data_type = 'RGBA'; sc_ = N.new('ShaderNodeMath'); sc_.operation = 'MULTIPLY_ADD'; sc_.use_clamp = True; sc_.inputs[1].default_value = stretch; sc_.inputs[2].default_value = off; L.new(sp.outputs[1], sc_.inputs[0]); L.new(sc_.outputs[0], mx.inputs[0]); mx.inputs[6].default_value = (*hexc(col_low), 1); mx.inputs[7].default_value = (*hexc(col_high), 1); fi = N.new('ShaderNodeTexNoise'); fi.inputs['Scale'].default_value = 9; fi.inputs['Detail'].default_value = 9; L.new(tc.outputs['Object'], fi.inputs['Vector']); ma = N.new('ShaderNodeMath'); ma.operation = 'MULTIPLY_ADD'; ma.inputs[1].default_value = .30; ma.inputs[2].default_value = 1.15; L.new(fi.outputs[0], ma.inputs[0]); L.new(mx.outputs[2], e.inputs[0]); L.new(ma.outputs[0], e.inputs[1]); L.new(e.outputs[0], o.inputs[0])
    o_ = sheet(rect(-w / 2, 0, w, h), m, (0, y, z0), .01); return o_, mx, ma
