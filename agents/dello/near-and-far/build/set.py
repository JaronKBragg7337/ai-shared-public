# The studio next door: a bright morning room at the end of a hall. Everything modelled here; wood, plaster and cloth pictures are CC0.
#   blender --python set.py -- [look]     -> out/set.blend
import sys, os, random; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from folk import *
import bmesh
NAME = open(ROOT + '/show/NAME.txt', encoding='utf8').read().strip(); sc = start(); rnd = random.Random(5); TX = 'C:/Users/lilli/AI-Shared/agents/dello/the-mall/site/mall/assets/tex/'; pi = math.pi
MATS = {}
def M(n, col, rough=.6, img=None, scale=1., emit=0, metal=0):
    """scale = how many metres one repeat of the picture covers"""
    if n in MATS: return MATS[n]
    m = mat(n, col, rough, tex(TX + img + '.webp') if img else None); b = m.node_tree.nodes['Principled BSDF']; b.inputs['Metallic'].default_value = metal
    if img:          # tint the picture with the colour
        t = b.inputs['Base Color'].links[0].from_node; mx = m.node_tree.nodes.new('ShaderNodeMixRGB'); mx.blend_type = 'MULTIPLY'; mx.inputs[0].default_value = 1; mx.inputs[2].default_value = (*col, 1); m.node_tree.links.new(t.outputs[0], mx.inputs[1]); m.node_tree.links.new(mx.outputs[0], b.inputs['Base Color'])
    if emit: b.inputs['Emission Color'].default_value = (*col, 1); b.inputs['Emission Strength'].default_value = emit
    m['tex'] = img or ''; m['scale'] = scale; m['col'] = col; m['rough'] = rough; m['emit'] = emit; m['metal'] = metal; MATS[n] = m; return m
W = dict(wall=M('wall', (.80, .755, .69), .9), white=M('white', (.86, .84, .80), .55), ceil=M('ceil', (.86, .85, .82), .95), oak=M('oak', (1.0, .88, .74), .48, 'oak', 1.1), oakd=M('oakd', (.62, .47, .36), .5, 'oak', 1.1), floor=M('floor', (1.0, .90, .78), .38, 'parquet', 1.6), rug=M('rug', (.62, .70, .68), .98, 'weave', .5), sage=M('sage', (.34, .42, .36), .85), teal=M('teal', (.07, .24, .25), .8), clay=M('clay', (.55, .26, .16), .7), brass=M('brass', (.72, .50, .22), .30, metal=1), dark=M('dark', (.05, .05, .055), .45), leaf=M('leaf', (.10, .24, .07), .5), leaf2=M('leaf2', (.20, .33, .12), .5), soil=M('soil', (.05, .035, .025), .95), paper=M('paper', (.85, .83, .78), .8), tan=M('tan', (.42, .24, .13), .55), screen=M('screen', (.55, .62, .66), .3, emit=1.6), glow=M('glow', (1.0, .80, .55), .5, emit=9), glass=M('glass', (.75, .80, .82), .08), seam=M('seam', (.20, .45, 1.0), .5, emit=5), out=M('out', (.8, .85, .95), 1, emit=3.4), cream=M('cream', (.90, .84, .70), .5), plate=M('plate', (.05, .20, .21), .45))
for n_, f_ in (('out', 'outside'), ):
    m_ = MATS[n_]; t_ = m_.node_tree.nodes.new('ShaderNodeTexImage'); t_.image = tex(ROOT + '/out/%s.png' % f_); m_.node_tree.links.new(t_.outputs[0], m_.node_tree.nodes['Principled BSDF'].inputs['Emission Color']); m_.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value = (0, 0, 0, 1)
def obj(n, me, m, bevel=0, smooth=False):
    o = bpy.data.objects.new(n, me); sc.collection.objects.link(o); me.materials.append(MATS[m] if isinstance(m, str) else m)
    if bevel: b = o.modifiers.new('b', 'BEVEL'); b.width = bevel; b.segments = 2; b.limit_method = 'ANGLE'
    if smooth or bevel: [setattr(p, 'use_smooth', True) for p in me.polygons]
    if bevel: w = o.modifiers.new('wn', 'WEIGHTED_NORMAL')
    return o
def box(n, c, s, m, bevel=0, rz=0, rx=0, ry=0):
    me = bpy.data.meshes.new(n); x, y, z = [v / 2 for v in s]; me.from_pydata([(a * x, b * y, c_ * z) for a in (-1, 1) for b in (-1, 1) for c_ in (-1, 1)], [], [(0, 1, 3, 2), (4, 6, 7, 5), (0, 4, 5, 1), (2, 3, 7, 6), (0, 2, 6, 4), (1, 5, 7, 3)]); o = obj(n, me, m, bevel); o.location = c; o.rotation_euler = (rx, ry, rz); return o
def lathe(n, c, prof, m, seg=32, smooth=True, cap=True):
    me = bpy.data.meshes.new(n); V = [(r * math.cos(a), r * math.sin(a), z) for r, z in prof for a in [2 * pi * i / seg for i in range(seg)]]; F = [(j * seg + i, j * seg + (i + 1) % seg, (j + 1) * seg + (i + 1) % seg, (j + 1) * seg + i) for j in range(len(prof) - 1) for i in range(seg)]
    if cap: F += [tuple(range(seg))[::-1], tuple((len(prof) - 1) * seg + i for i in range(seg))]
    me.from_pydata(V, [], F); o = obj(n, me, m, 0, smooth); o.location = c
    if smooth: o.modifiers.new('e', 'EDGE_SPLIT').split_angle = math.radians(40)
    return o
def poly(n, pts, z0, z1, m, bevel=0):
    me = bpy.data.meshes.new(n); k = len(pts); me.from_pydata([(x, y, z0) for x, y in pts] + [(x, y, z1) for x, y in pts], [], [tuple(range(k))[::-1], tuple(range(k, 2 * k))] + [(i, (i + 1) % k, k + (i + 1) % k, k + i) for i in range(k)]); return obj(n, me, m, bevel)
def quad(n, p, m):          # always faces whoever is in the room (or in the hall, or in the window)
    c = np.mean(p, 0); eye = np.array([XL - .1, c[1], 1.75]) if n[:2] in ('wr', 'ws') and n[2:3].isdigit() else np.array([5.5, -6, 1.4]) if c[0] > 4.5 else np.array([.1, -1.6, 1.7])
    if n[:2] == 'ws' and n[2:3].isdigit(): eye = np.array([XL - .1, WY[int(n[2])][0] * .5 + WY[int(n[2])][1] * .5, 1.75])
    if np.cross(np.subtract(p[1], p[0]), np.subtract(p[2], p[0])) @ (eye - c) < 0: p = p[::-1]
    me = bpy.data.meshes.new(n); me.from_pydata(p, [], [(0, 1, 2, 3)]); return obj(n, me, m)
def text(n, s, c, size, depth, m, rot):
    cu = bpy.data.curves.new(n, 'FONT'); cu.body = s; cu.size = size; cu.extrude = depth; cu.align_x = 'CENTER'; cu.align_y = 'CENTER'; cu.font = bpy.data.fonts.load(ROOT + '/fonts/nunito-bold.ttf'); cu.resolution_u = 3; o = bpy.data.objects.new(n, cu); sc.collection.objects.link(o); o.location = c; o.rotation_euler = rot; bpy.context.view_layer.update(); me = bpy.data.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get())); q = bpy.data.objects.new(n, me); sc.collection.objects.link(q); q.matrix_world = o.matrix_world; bpy.data.objects.remove(o); me.materials.clear(); me.materials.append(MATS[m]); return q
XL = -4.2
# ---- room: x -4.2..4.4, y -5.8..2.6, up to 3.5
XL, XR, YF, YB, ZT = -4.2, 4.4, -5.8, 2.6, 3.5
quad('floor', [(XL, YF, 0), (XR, YF, 0), (XR, YB, 0), (XL, YB, 0)], 'floor'); quad('ceil', [(XL, YB, ZT), (XR, YB, ZT), (XR, YF, ZT), (XL, YF, ZT)], 'ceil'); quad('wallb', [(XL, YB, 0), (XR, YB, 0), (XR, YB, ZT), (XL, YB, ZT)], 'wall'); quad('wallf', [(XR, YF, 0), (XL, YF, 0), (XL, YF, ZT), (XR, YF, ZT)], 'wall')
for i, x in enumerate((-2.6, 0, 2.6)): box('beam%d' % i, (x, (YF + YB) / 2, ZT - .09), (.16, YB - YF, .18), 'oakd', .006)
box('skb', (0, YB - .012, .06), (XR - XL, .024, .12), 'white', .004)
# windows along the left wall: three tall ones, sun comes over the anchors' shoulders
WY = [(-4.9, -3.3), (-2.7, -1.1), (.25, 2.25)]; Z0, Z1 = .32, 3.18; ys = [YF] + [v for a in WY for v in a] + [YB]
for i in range(0, len(ys), 2): quad('wl%d' % i, [(XL, ys[i + 1], 0), (XL, ys[i], 0), (XL, ys[i], ZT), (XL, ys[i + 1], ZT)], 'wall')
for i, (a, b) in enumerate(WY):
    quad('wa%d' % i, [(XL, b, 0), (XL, a, 0), (XL, a, Z0), (XL, b, Z0)], 'wall'); quad('wt%d' % i, [(XL, b, Z1), (XL, a, Z1), (XL, a, ZT), (XL, b, ZT)], 'wall'); D = .20
    for z in (Z0, Z1): quad('wr%d%d' % (i, z > 1), [(XL, a, z), (XL, b, z), (XL - D, b, z), (XL - D, a, z)][::1 if z < 1 else -1], 'white')
    for y, f in ((a, 1), (b, -1)): quad('ws%d%d' % (i, f), [(XL, y, Z0), (XL - D, y, Z0), (XL - D, y, Z1), (XL, y, Z1)][::-f], 'white')
    box('sill%d' % i, (XL + .05, (a + b) / 2, Z0 - .015), (.30, b - a + .16, .035), 'oak', .006)
    for y in np.linspace(a + .03, b - .03, 3): box('mv', (XL - .14, y, (Z0 + Z1) / 2), (.05, .055, Z1 - Z0), 'oak', .004)
    for z in (Z0 + .03, 2.30, Z1 - .03): box('mh', (XL - .14, (a + b) / 2, z), (.05, b - a, .055), 'oak', .004)
me = bpy.data.meshes.new('outside'); V = [(-4.6 - 11 * math.sin(a), -1.3 + 15 * math.cos(a), z) for a in np.linspace(.12, pi - .12, 25) for z in (-3.2, 9.2)]; me.from_pydata(V, [], [(i * 2, i * 2 + 2, i * 2 + 3, i * 2 + 1) for i in range(24)]); uvl = me.uv_layers.new(name='UVMap'); [setattr(uvl.data[l], 'uv', (1 - (v // 2) / 24, v % 2)) for p in me.polygons for l, v in zip(p.loop_indices, p.vertices)]; OUTP = obj('outside', me, 'out')
# right wall with the doorway
DY0, DY1, DZ = -3.35, -2.05, 2.28
for n, a, b, z0, z1 in (('r1', YF, DY0, 0, ZT), ('r2', DY1, YB, 0, ZT), ('r3', DY0, DY1, DZ, ZT)): quad('wall' + n, [(XR, a, z0), (XR, b, z0), (XR, b, z1), (XR, a, z1)], 'wall'); quad('hall' + n, [(XR + .16, b, z0), (XR + .16, a, z0), (XR + .16, a, min(z1, 2.9)), (XR + .16, b, min(z1, 2.9))], 'wall') if z0 < 2.9 else None
for y in (DY0, DY1): box('jamb', (XR + .08, y + (.02 if y == DY0 else -.02), DZ / 2), (.24, .05, DZ), 'oak', .005)
box('head', (XR + .08, (DY0 + DY1) / 2, DZ + .02), (.24, DY1 - DY0 + .06, .06), 'oak', .005); box('thresh', (XR + .08, (DY0 + DY1) / 2, .004), (.24, DY1 - DY0, .012), 'oakd', .002)
# ---- back wall: oak slats, the big screen, shelves each side
for i in range(-20, 21): box('slat', (i * .078, YB - .025, 1.75), (.042, .05, 3.5), 'oak')
SW, SH, SZ = 3.02, 1.70, 1.93; box('scrframe', (0, YB - .085, SZ), (SW + .09, .07, SH + .09), 'oakd', .008); quad('screen', [(-SW / 2, YB - .122, SZ - SH / 2), (SW / 2, YB - .122, SZ - SH / 2), (SW / 2, YB - .122, SZ + SH / 2), (-SW / 2, YB - .122, SZ + SH / 2)], 'screen')
def shelf(x0, x1, sd):
    w = x1 - x0; cx = (x0 + x1) / 2; dp = .30
    for z in (.42, .84, 1.26, 1.68, 2.10, 2.52): box('sh', (cx, YB - dp / 2, z), (w, dp, .032), 'oak', .004); box('led', (cx, YB - dp + .03, z - .021), (w - .06, .012, .008), 'glow') if z > .5 else None
    for x in (x0, x1): box('up', (x, YB - dp / 2, 1.42), (.034, dp, 2.24), 'oak', .004)
    box('base', (cx, YB - .19, .20), (w + .034, .38, .40), 'sage', .006); box('gap', (cx, YB - .385, .20), (.006, .01, .36), 'dark')
    cols = ['teal', 'clay', 'paper', 'tan', 'sage', 'white', 'brass', 'dark', 'teal', 'clay', 'paper']; slots = {}
    for r, z in enumerate((.856, 1.276, 1.696, 2.116)):
        x = x0 + .05
        plan = rnd.sample(['books', 'books', 'thing', 'lean', 'gap'], 5)
        for p in plan:
            if x > x1 - .12: break
            if p in ('books', 'lean'):
                for _ in range(rnd.randint(4, 9)):
                    t, h, d = rnd.uniform(.016, .045), rnd.uniform(.19, .31), rnd.uniform(.14, .20)
                    if x + t > x1 - .05: break
                    box('bk', (x + t / 2, YB - dp + .05 + d / 2, z + h / 2), (t * .96, d, h), rnd.choice(cols), .0025); x += t
                if p == 'lean' and x < x1 - .2: h = .25; box('bk', (x + .055, YB - .17, z + h / 2 - .008), (.026, .17, h), rnd.choice(cols), .0025, ry=.32); x += .15
            elif p == 'thing' and x < x1 - .24: slots.setdefault(r, []).append((x + .11, z)); x += .25
            else: x += .07
    return slots
s1, s2 = shelf(-3.35, -1.80, -1), shelf(1.80, 3.35, 1)
def globe(c, r):
    o = lathe('globe', (c[0], c[1], c[2] + r + .05), [(max(.0005, r * math.sin(a)), -r * math.cos(a)) for a in np.linspace(0.02, pi - .02, 20)], M('globe', (1, 1, 1), .35), 40); o.rotation_euler = (-.10, .30, rnd.uniform(-.25, .25)); lathe('gst', c, [(.055, 0), (.055, .008), (.012, .014), (.008, .05)], 'brass', 24)
    me = bpy.data.meshes.new('ring'); R = r * 1.09; V = []; F = []
    for i in range(33):
        a = -pi / 2 + pi * i / 32
        for y, q in ((-.006, 0), (.006, 0), (.006, .006), (-.006, .006)): V.append(((R + q) * math.cos(a), y, (R + q) * math.sin(a)))
    for i in range(32):
        for k in range(4): F.append((i * 4 + k, i * 4 + (k + 1) % 4, i * 4 + 4 + (k + 1) % 4, i * 4 + 4 + k))
    me.from_pydata(V, [], F); q = obj('ring', me, 'brass', 0, True); q.location = (c[0], c[1], c[2] + r + .05); q.rotation_euler = (0, .41, .4)
def plant(c, h, n, spread, m='leaf', pot='clay', pr=.085, seed=1, lw=.055):
    R = random.Random(seed); lathe('pot', c, [(pr * .72, 0), (pr, pr * 1.75), (pr * 1.06, pr * 1.78), (pr * 1.06, pr * 1.95), (pr * .92, pr * 1.95), (pr * .9, pr * 1.7)], pot, 28); lathe('soil', (c[0], c[1], c[2] + pr * 1.68), [(pr * .9, 0), (.001, .004)], 'soil', 16); V, F = [], []
    for i in range(n):          # long leaves that bend over under their own weight
        a = i * 2.39996 + R.uniform(-.3, .3); L = h * R.uniform(.65, 1.1); up = R.uniform(.55, 1.0) * (1 - .3 * i / n); K = 7; p = Vector((c[0] + math.cos(a) * .012, c[1] + math.sin(a) * .012, c[2] + pr * 1.7)); d = Vector((math.cos(a) * spread * (1.1 - up * .6), math.sin(a) * spread * (1.1 - up * .6), up)).normalized(); s = Vector((-math.sin(a), math.cos(a), 0)); b = len(V)
        for j in range(K + 1):
            t = j / K; w = lw * h * 2.2 * math.sin(pi * min(1, t * .92 + .08)) ** .8 * (1 if t < 1 else .05); nrm_ = d.cross(s); V += [tuple(p - s * w), tuple(p - nrm_ * w * .28), tuple(p + s * w)]; p = p + d * (L / K); d = (d + Vector((math.cos(a) * .16, math.sin(a) * .16, -.20 - .1 * t))).normalized()
        for j in range(K): q = b + j * 3; F += [(q, q + 1, q + 4, q + 3), (q + 1, q + 2, q + 5, q + 4)]
    me = bpy.data.meshes.new('leaves'); me.from_pydata(V, [], F); return obj('leaves', me, m, 0, True)
def planet(c, r, m, ring=0):
    lathe('pl', c, [(max(.0005, r * math.sin(a)), -r * math.cos(a)) for a in np.linspace(.02, pi - .02, 16)], m, 28)
    if ring: o = lathe('rg', c, [(r * 1.35, -.002), (r * 2.05, -.002), (r * 2.05, .002), (r * 1.35, .002), (r * 1.35, -.002)], 'brass', 40, cap=False); o.rotation_euler = (.35, .25, 0)
S1 = [p for r in sorted(s1) for p in s1[r]]; S2 = [p for r in sorted(s2) for p in s2[r]]; print('SLOTS', len(S1), len(S2))
for i, (x, z) in enumerate(S1): [lambda: globe((x, YB - .16, z), .085), lambda: plant((x, YB - .16, z), .17, 12, .9, 'leaf2', 'white', .05, 3), lambda: lathe('vase', (x, YB - .16, z), [(.03, 0), (.055, .05), (.06, .10), (.03, .17), (.024, .21), (.03, .225)], 'teal', 28)][i % 3]()
for i, (x, z) in enumerate(S2): [lambda: plant((x, YB - .16, z), .19, 14, 1, 'leaf', 'clay', .052, 9), lambda: lathe('vase', (x, YB - .16, z), [(.045, 0), (.07, .04), (.045, .12), (.05, .13)], 'clay', 28), lambda: planet((x, YB - .16, z + .075), .072, 'tan', 1)][i % 3]()
plant((-3.72, 2.02, 0), 1.25, 22, .75, 'leaf', 'white', .19, 4, .040); plant((3.88, 2.05, 0), 1.05, 20, .8, 'leaf2', 'teal', .18, 6, .042); plant((XL + .06, -1.9, Z0 + .003), .24, 14, 1, 'leaf2', 'clay', .06, 12); plant((XL + .06, 1.65, Z0 + .003), .22, 12, 1, 'leaf', 'white', .055, 14)
# the mobile: eight worlds on threads over the right shoulder of the room
hub = Vector((2.35, .55, 3.02)); lathe('rod', (hub.x, hub.y, hub.z), [(.004, 0), (.004, ZT - hub.z)], 'brass', 8)
P8 = [(.05, 'tan'), (.075, 'clay'), (.08, 'globe'), (.06, 'clay'), (.17, 'tan'), (.14, 'paper'), (.10, 'teal'), (.10, 'sage')]
for i, (r, m) in enumerate(P8):
    a = i * 2 * pi / 8 + .5; R_ = .24 + .075 * i; p = hub + Vector((R_ * math.cos(a), R_ * math.sin(a) * .8, 0)); drop = .30 + .09 * ((i * 5) % 7); arm = box('arm', (hub + p) / 2, ((p - hub).length, .007, .007), 'brass', rz=math.atan2(p.y - hub.y, p.x - hub.x)); lathe('thr', (p.x, p.y, p.z - drop), [(.0012, 0), (.0012, drop)], 'dark', 5); planet((p.x, p.y, p.z - drop - r), r, m, i == 5)
lathe('sun', (hub.x, hub.y, hub.z - .42), [(max(.0005, .10 * math.sin(a)), -.10 * math.cos(a)) for a in np.linspace(.02, pi - .02, 16)], 'glow', 28); lathe('thr', (hub.x, hub.y, hub.z - .32), [(.0012, 0), (.0012, .32)], 'dark', 5)
for x in (-1.45, 1.45): lathe('pend', (x, -1.9, 2.62), [(.02, .20), (.05, .19), (.17, .06), (.19, 0), (.185, -.004), (.165, .055), (.045, .175), (.02, .186)], 'sage', 36); lathe('bulb', (x, -1.9, 2.60), [(max(.0005, .055 * math.sin(a)), -.055 * math.cos(a)) for a in np.linspace(.02, pi - .02, 12)], 'glow', 20); lathe('cord', (x, -1.9, 2.82), [(.003, 0), (.003, ZT - 2.82)], 'dark', 6)
# ---- the desk: one long curve of oak on a fluted front
fr = lambda x: -.985 + .30 * (abs(x) / 1.40) ** 2.1; xs = np.linspace(-1.40, 1.40, 41); top = [(x, fr(x)) for x in xs] + [(1.42, -.30), (1.28, -.13), (-1.28, -.13), (-1.42, -.30)]; poly('desktop', top, .700, .745, 'oak', .010)
ins = lambda x: fr(x) + .13; body_ = [(x, ins(x)) for x in np.linspace(-1.26, 1.26, 41)] + [(1.26, -.24), (-1.26, -.24)]; poly('deskbody', body_, .06, .70, 'white'); poly('deskfoot', [(x, y + .05 if y < -.3 else y) for x, y in body_], 0, .06, 'dark')
for x in np.arange(-1.225, 1.23, .050):
    me = bpy.data.meshes.new('flute'); V = [(.0252 * math.cos(a), -.0230 * abs(math.sin(a)) ** .8, z) for z in (.075, .69) for a in np.linspace(pi, 2 * pi, 9)]; me.from_pydata(V, [], [(i, i + 1, i + 10, i + 9) for i in range(8)]); o = obj('flute', me, 'white', 0, True); o.location = (x, ins(x) + .001, 0)
box('plate', (0, -.985 + .13 - .034, .40), (1.06, .024, .23), 'plate', .008); text('name', NAME, (0, -.985 + .13 - .050, .402), .165, .005, 'cream', (pi / 2, 0, 0)); quad('rug', [(-2.1, -2.0, .008), (2.1, -2.0, .008), (2.1, .75, .008), (-2.1, .75, .008)], 'rug')
def mug(c, m, rz=0):
    lathe('mug', c, [(.034, 0), (.039, .004), (.041, .09), (.0385, .092), (.036, .010), (.001, .009)], m, 32); me = bpy.data.meshes.new('h'); V, F = [], []
    for i in range(13):
        a = -pi / 2 + pi * i / 12
        for k in range(8): b = 2 * pi * k / 8; V.append((.040 + (.026 + .0045 * math.cos(b)) * math.cos(a), .0055 * math.sin(b), .047 + (.030 + .0045 * math.cos(b)) * math.sin(a)))
    F = [(i * 8 + k, i * 8 + (k + 1) % 8, i * 8 + 8 + (k + 1) % 8, i * 8 + 8 + k) for i in range(12) for k in range(8)]; me.from_pydata(V, [], F); o = obj('h', me, m, 0, True); o.location = c; o.rotation_euler = (0, 0, rz)
mug((-1.02, -.47, .745), 'teal', 2.6); mug((1.06, -.45, .745), 'clay', .5); globe((0.0, -.60, .745), .060)
for i in range(3): box('sheet', (-.07 + .012 * i - .98 + 1.05, -.36 + .008 * i, .7462 + .0011 * i), (.21, .297, .001), 'paper', rz=.10 - .07 * i)
box('nb', (.02 - .30, -.52, .752), (.15, .21, .014), 'clay', .003, rz=-.25); lathe('pen', (.30, -.60, .751), [(.004, 0), (.0045, .004), (.0045, .13), (.001, .145)], 'dark', 10).rotation_euler = (pi / 2, 0, 1.0)
for x, rz in ((-.58, .10), (.58, -.10)):          # chairs, only their backs show
    me = bpy.data.meshes.new('cb'); V, F = [], []
    for i in range(15):
        a = -1.15 + 2.3 * i / 14
        for r, z in ((.27, .52), (.29, .52), (.315, .88), (.30, .91), (.275, .88)): V.append((r * math.sin(a), r * math.cos(a), z - .10 * (a / 1.15) ** 2 * (z > .6)))
    F = [(i * 5 + k, i * 5 + (k + 1) % 5, i * 5 + 5 + (k + 1) % 5, i * 5 + 5 + k) for i in range(14) for k in range(5)] + [(0, 1, 2, 3, 4), (74, 73, 72, 71, 70)]; me.from_pydata(V, [], F); o = obj('chair', me, 'tan', .006, True); o.location = (x, .04, 0); o.rotation_euler = (0, 0, rz); lathe('seat', (x, .02, .44), [(.24, 0), (.27, .03), (.26, .07), (.001, .075)], 'tan', 30); lathe('post', (x, .02, 0), [(.22, 0), (.22, .02), (.03, .05), (.03, .44)], 'brass', 24)
# ---- the hall: x 4.56..6.5, y -11..-1.6, the show walks in from here
HX0, HX1, HY0, HY1, HZ = XR + .16, 6.55, -11.2, -1.3, 2.9
quad('hfloor', [(HX0, HY0, 0), (HX1, HY0, 0), (HX1, HY1, 0), (HX0, HY1, 0)], 'floor'); quad('hceil', [(HX0, HY1, HZ), (HX1, HY1, HZ), (HX1, HY0, HZ), (HX0, HY0, HZ)], 'ceil'); quad('hw1', [(HX1, HY1, 0), (HX1, HY0, 0), (HX1, HY0, HZ), (HX1, HY1, HZ)], 'wall'); quad('hend', [(HX0, HY1, 0), (HX1, HY1, 0), (HX1, HY1, HZ), (HX0, HY1, HZ)], 'sage'); quad('hback', [(HX1, HY0, 0), (HX0, HY0, 0), (HX0, HY0, HZ), (HX1, HY0, HZ)], 'wall'); quad('hw0', [(HX0, YF, 0), (HX0, HY0, 0), (HX0, HY0, HZ), (HX0, YF, HZ)], 'wall')
quad('runner', [(HX0 + .45, HY0 + .4, .006), (HX1 - .45, HY0 + .4, .006), (HX1 - .45, HY1 - .5, .006), (HX0 + .45, HY1 - .5, .006)], 'rug')
for y in (-9.6, -7.2, -4.8, -2.7): (box('hl', ((HX0 + HX1) / 2, y, HZ - .015), (.9, .22, .03), 'glow'), setattr(area(((HX0 + HX1) / 2, y, HZ - .05), ((HX0 + HX1) / 2, y, 0), 34, .9, (1, .86, .68), .3), 'visible_camera', False))
for x in (HX0 + .012, HX1 - .012): box('hsk', (x, (HY0 + HY1) / 2 if x > 5 else (HY0 + DY0 - .1) / 2, .06), (.024, HY1 - HY0 if x > 5 else DY0 - .1 - HY0, .12), 'white', .004)
# next door: a closed door with a line of cool blue light under and around it
box('nd', (HX0 + .02, -9.2, 1.08), (.05, 1.0, 2.14), 'oakd', .006); [box('ndl', c, s, 'seam') for c, s in (((HX0 + .012, -9.2 - .515, 1.08), (.02, .014, 2.16)), ((HX0 + .012, -9.2 + .515, 1.08), (.02, .014, 2.16)), ((HX0 + .012, -9.2, 2.165), (.02, 1.04, .014)))]; lathe('knob', (HX0 + .085, -8.80, 1.0), [(max(.0005, .028 * math.sin(a)), -.028 * math.cos(a)) for a in np.linspace(.02, pi - .02, 12)], 'brass', 20)
for i, y in enumerate((-7.9, -6.6, -5.3, -4.0)):          # four framed pictures, one for each town
    box('fr%d' % i, (HX1 - .02, y, 1.55), (.04, .92, .70), 'oak', .006); quad('pic%d' % i, [(HX1 - .042, y + .41, 1.25), (HX1 - .042, y - .41, 1.25), (HX1 - .042, y - .41, 1.85), (HX1 - .042, y + .41, 1.85)], M('pic%d' % i, (.55, .60, .62), .5))
plant((HX1 - .32, HY1 - .32, 0), .95, 18, .8, 'leaf', 'clay', .16, 21, .042); box('sign', (HX0 + .36, DY0 - .12, 2.06), (.70, .03, .22), 'plate', .005); text('signt', NAME, (HX0 + .36, DY0 - .138, 2.058), .118, .003, 'cream', (pi / 2, 0, 0)); box('bench', (HX1 - .24, -10.2, .44), (.40, 1.2, .05), 'oak', .008); [box('bl', (HX1 - .24, y, .21), (.34, .05, .42), 'oakd', .004) for y in (-10.7, -9.7)]
# ---- light
SUN = Vector((-.815, .30, .335)).normalized(); d = bpy.data.lights.new('sun', 'SUN'); d.energy = 15; d.color = (1, .80, .58); d.angle = math.radians(1.2); o = bpy.data.objects.new('sun', d); sc.collection.objects.link(o); o.rotation_euler = SUN.to_track_quat('Z', 'Y').to_euler(); OUTP.visible_shadow = False
for i, (a, b) in enumerate(WY): l = area((XL - .22, (a + b) / 2, (Z0 + Z1) / 2), (0, (a + b) / 2, 1.4), 170, b - a, (.80, .90, 1.0), Z1 - Z0); l.visible_camera = False
KEY = [((-1.9, -3.6, 2.85), (-.25, 0, 1.2), 150, 1.9, (1, .95, .88), 1.3), ((2.3, -3.3, 2.75), (.25, 0, 1.2), 85, 1.8, (1, .96, .92), 1.2), ((0, -4.6, 1.9), (0, 0, 1.2), 26, 2.4, (1, .97, .94), .8), ((1.9, 1.5, 3.1), (.55, 0, 1.25), 48, .8, (1, .90, .76), .5)]
for loc, at, w, s, c, s2 in KEY: l = area(loc, at, w, s, c, s2); l.visible_camera = False; l.name = 'key'
w = bpy.data.worlds.new('w'); sc.world = w; w.use_nodes = True; w.node_tree.nodes['Background'].inputs[0].default_value = (.55, .68, .9, 1); w.node_tree.nodes['Background'].inputs[1].default_value = .0
for o in [o for o in bpy.data.objects if o.type == 'MESH' and o.name.split('.')[0] != 'outside']:
    me = o.data
    if len(me.polygons) > 1:          # faces look outward, and faces pressed against a wall or the floor are left out
        bm = bmesh.new(); bm.from_mesh(me); nm = o.name.split('.')[0]
        if nm != 'flute': bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
        W_ = o.matrix_world; dead = [f for f in bm.faces for c in [W_ @ f.calc_center_median()] for q in [W_.to_3x3() @ f.normal] if (c.y > YB - .003 and q.y > .9 and c.x < 4.45) or (c.z < .003 and q.z < -.9) or (c.z > ZT - .003 and q.z > .9)]
        if dead and len(dead) < len(bm.faces): bmesh.ops.delete(bm, geom=dead, context='FACES')
        bm.to_mesh(me); bm.free()
    me = o.data; m = me.materials[0]; sc_ = m['scale']; wood = m['tex'] in ('oak', 'parquet', 'plank'); uv = me.uv_layers.get('UVMap') or me.uv_layers.new(name='UVMap'); co = np.array([v.co for v in me.vertices]); ext = co.max(0) - co.min(0); long_ = int(np.argmax(ext)); jit = (rnd.random() * 3, rnd.random() * 3)
    if o.name.startswith('pic') or o.name.startswith('screen'):
        scr = o.name.startswith('screen'); lo_, hi_ = co.min(0), co.max(0)
        for p in me.polygons:
            for l, v in zip(p.loop_indices, p.vertices): h_ = (co[v][0] - lo_[0]) / (hi_[0] - lo_[0]) if scr else (hi_[1] - co[v][1]) / (hi_[1] - lo_[1]); uv.data[l].uv = (h_, (co[v][2] - lo_[2]) / (hi_[2] - lo_[2]))
        continue
    if m.name.startswith('globe'):
        for p in me.polygons:
            a0 = None
            for l, v in zip(p.loop_indices, p.vertices):
                c = co[v]; a = math.atan2(c[1], c[0]) / (2 * pi) + .5; a0 = a if a0 is None else a0; a += 1 if a - a0 < -.5 else -1 if a - a0 > .5 else 0; uv.data[l].uv = (a, math.acos(max(-1, min(1, -c[2] / (np.linalg.norm(c) + 1e-9)))) / pi)
        continue
    for p in me.polygons:
        n = [abs(x) for x in p.normal]; ax = n.index(max(n)); a, b = [i for i in range(3) if i != ax]
        if wood and long_ == a and o.name not in ('floor', 'hfloor'): a, b = b, a          # grain runs up the picture
        for l, v in zip(p.loop_indices, p.vertices): uv.data[l].uv = ((co[v][a] + jit[0] * (o.name[:2] != 'fl')) / sc_, (co[v][b] + jit[1] * (o.name[:2] != 'fl')) / sc_)
bpy.ops.wm.save_as_mainfile(filepath=ROOT + '/out/set.blend'); print('SET', len(bpy.data.objects), 'objects', sum(len(o.data.polygons) for o in bpy.data.objects if o.type == 'MESH'), 'faces')
if 'look' in sys.argv:
    sc.view_settings.view_transform = 'AgX'; sc.view_settings.look = 'AgX - Medium High Contrast'; sc.view_settings.exposure = -.75
    for n, c, a, l in (('wide', (0, -5.3, 1.55), (0, 0, 1.38), 27), ('two', (-2.3, -3.1, 1.45), (.25, .4, 1.25), 38), ('hall', (5.55, -10.6, 1.55), (5.5, -2, 1.45), 26), ('door', (5.3, -2.9, 1.55), (0, -.8, 1.3), 24)): shoot(ROOT + '/out/set_%s.png' % n, Vector(c), Vector(a), l, 800, 450, 64)
