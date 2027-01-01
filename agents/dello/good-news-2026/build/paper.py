"""A cut-paper world for Blender: sheets with real thickness, a paper surface, lights, and a film camera."""
import bpy, math, random, json, os, sys
from mathutils import Vector, Matrix
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); FPS = 24; rnd = random.Random(7)
def hexc(h):
    if not isinstance(h, str): return tuple(h)
    h = h.lstrip('#'); c = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]; return tuple(x / 12.92 if x <= .04045 else ((x + .055) / 1.055) ** 2.4 for x in c)
def start():
    bpy.ops.wm.read_factory_settings(use_empty=True); sc = bpy.context.scene; sc.render.engine = 'CYCLES'; pr = bpy.context.preferences.addons['cycles'].preferences; pr.compute_device_type = 'OPTIX'; pr.get_devices()
    for d in pr.devices: d.use = d.type != 'CPU'
    c = sc.cycles; c.device = 'GPU'; c.use_denoising = True; c.denoiser = 'OPTIX'; c.use_adaptive_sampling = True; c.adaptive_threshold = .02; c.max_bounces = 6; c.diffuse_bounces = 3; c.glossy_bounces = 1; c.transmission_bounces = 4; c.transparent_max_bounces = 6; c.caustics_reflective = c.caustics_refractive = False; c.sample_clamp_indirect = 4
    sc.render.use_persistent_data = True; sc.render.fps = FPS; VT = os.environ.get('VT', 'Standard'); sc.view_settings.view_transform = VT; sc.view_settings.exposure = float(os.environ.get('EV', 0)); bpy.context.preferences.edit.keyframe_new_interpolation_type = 'LINEAR'
    w = bpy.data.worlds.new('w'); sc.world = w; w.use_nodes = True; world((.02, .025, .04), 1.); return sc
def world(col, s=1.): n = bpy.context.scene.world.node_tree.nodes['Background']; n.inputs[0].default_value = (*hexc(col), 1); n.inputs[1].default_value = s; return n
MATS = {}
def paper(col, rough=.92, glow=0., thru=.16, grain=1., core=.55, spec=.18):
    """one colour of paper. glow = lit from inside, thru = how much light comes through it, core = how pale the cut edge is"""
    k = (str(col), rough, glow, thru, grain, core)
    if k in MATS: return MATS[k]
    m = bpy.data.materials.new('paper'); m.use_nodes = True; nt = m.node_tree; N = nt.nodes; L = nt.links; N.clear(); o = N.new('ShaderNodeOutputMaterial'); b = N.new('ShaderNodeBsdfPrincipled'); c = hexc(col)
    tc = N.new('ShaderNodeTexCoord'); oi = N.new('ShaderNodeObjectInfo')
    fib = N.new('ShaderNodeTexNoise'); fib.inputs['Scale'].default_value = 26; fib.inputs['Detail'].default_value = 6; fib.inputs['Roughness'].default_value = .72; L.new(tc.outputs['Object'], fib.inputs['Vector'])
    big = N.new('ShaderNodeTexNoise'); big.inputs['Scale'].default_value = 1.7; big.inputs['Detail'].default_value = 2; L.new(tc.outputs['Object'], big.inputs['Vector'])
    hs = N.new('ShaderNodeHueSaturation'); hs.inputs['Color'].default_value = (*c, 1); mr = N.new('ShaderNodeMath'); mr.operation = 'MULTIPLY_ADD'; mr.inputs[1].default_value = .34 * grain; mr.inputs[2].default_value = 1 - .17 * grain; ad = N.new('ShaderNodeMath'); ad.operation = 'MULTIPLY_ADD'; ad.inputs[1].default_value = .22 * grain; L.new(fib.outputs[0], mr.inputs[0]); L.new(big.outputs[0], ad.inputs[0]); L.new(mr.outputs[0], ad.inputs[2]); L.new(ad.outputs[0], hs.inputs['Value'])
    g = N.new('ShaderNodeNewGeometry'); vt = N.new('ShaderNodeVectorTransform'); vt.vector_type = 'NORMAL'; vt.convert_from = 'WORLD'; vt.convert_to = 'OBJECT'; L.new(g.outputs['True Normal'], vt.inputs[0]); sp = N.new('ShaderNodeSeparateXYZ'); L.new(vt.outputs[0], sp.inputs[0]); ab = N.new('ShaderNodeMath'); ab.operation = 'ABSOLUTE'; L.new(sp.outputs[2], ab.inputs[0]); lt = N.new('ShaderNodeMath'); lt.operation = 'LESS_THAN'; lt.inputs[1].default_value = .6; L.new(ab.outputs[0], lt.inputs[0])
    at = N.new('ShaderNodeAttribute'); at.attribute_type = 'OBJECT'; at.attribute_name = 'cut'; ml = N.new('ShaderNodeMath'); ml.operation = 'MULTIPLY'; L.new(lt.outputs[0], ml.inputs[0]); L.new(at.outputs['Fac'], ml.inputs[1]); mx = N.new('ShaderNodeMix'); mx.data_type = 'RGBA'; L.new(ml.outputs[0], mx.inputs[0]); L.new(hs.outputs[0], mx.inputs[6]); mx.inputs[7].default_value = (*[x + (.86 - x) * core for x in c], 1)
    bp = N.new('ShaderNodeBump'); bp.inputs['Strength'].default_value = .42 * grain; bp.inputs['Distance'].default_value = .014; L.new(fib.outputs[0], bp.inputs['Height'])
    col_ = mx.outputs[2]; L.new(col_, b.inputs['Base Color']); L.new(bp.outputs[0], b.inputs['Normal']); b.inputs['Roughness'].default_value = rough; b.inputs['Specular IOR Level'].default_value = spec
    if glow: L.new(col_, b.inputs['Emission Color']); b.inputs['Emission Strength'].default_value = glow
    if thru: t = N.new('ShaderNodeBsdfTranslucent'); L.new(col_, t.inputs[0]); s = N.new('ShaderNodeMixShader'); s.inputs[0].default_value = thru; L.new(b.outputs[0], s.inputs[1]); L.new(t.outputs[0], s.inputs[2]); L.new(s.outputs[0], o.inputs[0])
    else: L.new(b.outputs[0], o.inputs[0])
    MATS[k] = m; return m
def light_mat(col, s):
    k = ('L', str(col), s)
    if k in MATS: return MATS[k]
    m = bpy.data.materials.new('lamp'); m.use_nodes = True; N = m.node_tree.nodes; N.clear(); o = N.new('ShaderNodeOutputMaterial'); e = N.new('ShaderNodeEmission'); e.inputs[0].default_value = (*hexc(col), 1); e.inputs[1].default_value = s; m.node_tree.links.new(e.outputs[0], o.inputs[0]); MATS[k] = m; return m
def smooth(P, n=7, closed=True):
    """a hand-drawn line through the points. A point written (x, y, 1) is a sharp corner."""
    if len(P) < 3: return [tuple(p[:2]) for p in P]
    out = []; N = len(P)
    for i in range(N if closed else N - 1):
        g = lambda j: P[j % N] if closed else P[max(0, min(N - 1, j))]
        p0, p1, p2, p3 = g(i - 1), g(i), g(i + 1), g(i + 2); c1 = len(p1) > 2 and p1[2]; c2 = len(p2) > 2 and p2[2]
        d = math.hypot(p2[0] - p1[0], p2[1] - p1[1]); t = lambda a, b, L: ((b[0] - a[0]) * L, (b[1] - a[1]) * L)
        def tang(a, m, b):
            l = math.hypot(b[0] - a[0], b[1] - a[1]) or 1; return ((b[0] - a[0]) / l * d, (b[1] - a[1]) / l * d)
        m1 = (p2[0] - p1[0], p2[1] - p1[1]) if c1 else tang(p0, p1, p2); m2 = (p2[0] - p1[0], p2[1] - p1[1]) if c2 else tang(p1, p2, p3); k = 1 if (c1 and c2) else n
        for q in range(k): s = q / k; a = 2 * s ** 3 - 3 * s * s + 1; b = s ** 3 - 2 * s * s + s; c = -2 * s ** 3 + 3 * s * s; e = s ** 3 - s * s; out.append((a * p1[0] + b * m1[0] + c * p2[0] + e * m2[0], a * p1[1] + b * m1[1] + c * p2[1] + e * m2[1]))
    if not closed: out.append(tuple(P[-1][:2]))
    return out
rect = lambda x, y, w, h: [(x, y, 1), (x + w, y, 1), (x + w, y + h, 1), (x, y + h, 1)]
def circle(x, y, r, n=28, ry=None): return [(x + r * math.cos(i * math.tau / n), y + (ry or r) * math.sin(i * math.tau / n)) for i in range(n)]
def link(o, parent=None): bpy.context.scene.collection.objects.link(o); o['cut'] = 1.; o.parent = parent; return o
def sheet(P, col, at=(0, 0, 0), thick=.02, holes=(), parent=None, flat=False, raw=False, bev=.12, n=7, name='s', rz=0., jit=0., **mk):
    """cut a shape out of paper and stand it up, facing the camera. raw = the points are already a finished line. flat = lies on the table."""
    cu = bpy.data.curves.new(name, 'CURVE'); cu.dimensions = '2D'; cu.fill_mode = 'BOTH'; cu.extrude = thick / 2; cu.bevel_depth = thick * bev; cu.bevel_resolution = 0; cu.resolution_u = 1
    for q in (P, *holes):
        q = [p[:2] for p in q] if raw else smooth(q, n)
        if jit: q = [(x + rnd.uniform(-jit, jit), y + rnd.uniform(-jit, jit)) for x, y in q]
        s = cu.splines.new('POLY'); s.points.add(len(q) - 1); s.use_cyclic_u = True
        for p, v in zip(s.points, q): p.co = (v[0], v[1], 0, 1)
    cu.materials.append(col if isinstance(col, bpy.types.Material) else paper(col, **mk)); o = link(bpy.data.objects.new(name, cu), parent); o.location = at; o.rotation_euler = (0 if flat else math.pi / 2, 0 if flat else rz, rz if flat else 0); return o
def strip(P, w, col, at=(0, 0, 0), taper=None, **k):
    """a ribbon of paper that follows a line, width w"""
    Q = smooth(P, 8, False); L = []; Rr = []; n = len(Q)
    for i, p in enumerate(Q):
        a = Q[max(0, i - 1)]; b = Q[min(n - 1, i + 1)]; dx, dy = b[0] - a[0], b[1] - a[1]; l = math.hypot(dx, dy) or 1; u = i / (n - 1); h = w / 2 * (taper(u) if taper else 1); L.append((p[0] - dy / l * h, p[1] + dx / l * h)); Rr.append((p[0] + dy / l * h, p[1] - dx / l * h))
    return sheet(L + Rr[::-1], col, at, raw=True, **k)
def mesh(V, F, col, at=(0, 0, 0), parent=None, solid=0., name='m', smooth_=False, **mk):
    me = bpy.data.meshes.new(name); me.from_pydata(V, [], F); me.update(); me.materials.append(col if isinstance(col, bpy.types.Material) else paper(col, **mk)); o = link(bpy.data.objects.new(name, me), parent); o['cut'] = 0.; o.location = at
    if smooth_: me.polygons.foreach_set('use_smooth', [True] * len(me.polygons))
    if solid: md = o.modifiers.new('t', 'SOLIDIFY'); md.thickness = solid
    return o
def copy(o, at=None, rot=None, sc=None, parent=None):
    c = o.copy(); bpy.context.scene.collection.objects.link(c); c.parent = parent or o.parent
    if at is not None: c.location = at
    if rot is not None: c.rotation_euler = rot
    if sc is not None: c.scale = (sc, sc, sc) if not hasattr(sc, '__len__') else sc
    return c
def empty(at=(0, 0, 0), parent=None, name='e'): o = bpy.data.objects.new(name, None); bpy.context.scene.collection.objects.link(o); o.location = at; o.parent = parent; return o
FONT = {}
def words(t, size, col, at, font='fredoka700', thick=.05, parent=None, align='CENTER', space=1., **mk):
    if font not in FONT: FONT[font] = bpy.data.fonts.load(font if ':' in font else R + '/build/%s.ttf' % font)
    cu = bpy.data.curves.new('t', 'FONT'); cu.body = t; cu.font = FONT[font]; cu.size = size; cu.extrude = thick / 2; cu.bevel_depth = thick * .1; cu.bevel_resolution = 0; cu.align_x = align; cu.align_y = 'CENTER'; cu.space_character = space; cu.materials.append(col if isinstance(col, bpy.types.Material) else paper(col, **mk)); o = link(bpy.data.objects.new('t', cu), parent); o.location = at; o.rotation_euler = (math.pi / 2, 0, 0); return o
# ---------- light and camera
def area(at, to, w, size, col=(1, 1, 1), size2=None, spread=None):
    d = bpy.data.lights.new('l', 'AREA'); d.shape = 'RECTANGLE'; d.size = size; d.size_y = size2 or size; d.energy = w; d.color = hexc(col)
    if spread: d.spread = spread
    o = bpy.data.objects.new('l', d); bpy.context.scene.collection.objects.link(o); o.location = at; aim(o, to); return o
def point(at, w, r=.05, col=(1, .72, .4), parent=None): d = bpy.data.lights.new('p', 'POINT'); d.energy = w; d.shadow_soft_size = r; d.color = hexc(col); o = bpy.data.objects.new('p', d); bpy.context.scene.collection.objects.link(o); o.location = at; o.parent = parent; return o
def sun(rot, w, col=(1, .9, .75), ang=.05): d = bpy.data.lights.new('s', 'SUN'); d.energy = w; d.angle = ang; d.color = hexc(col); o = bpy.data.objects.new('s', d); bpy.context.scene.collection.objects.link(o); o.rotation_euler = rot; return o
def aim(o, to): o.rotation_euler = (Vector(to) - Vector(o.location)).to_track_quat('-Z', 'Y').to_euler()
def camera(lens=50, fstop=0, focus=None):
    d = bpy.data.cameras.new('c'); d.sensor_fit = 'AUTO'; d.sensor_width = 36; d.lens = lens; d.clip_end = 500; o = bpy.data.objects.new('c', d); bpy.context.scene.collection.objects.link(o); bpy.context.scene.camera = o
    if fstop: d.dof.use_dof = True; d.dof.aperture_fstop = fstop; d.dof.focus_distance = focus or 10
    return o
# ---------- time
ease = lambda x: (lambda x: x * x * (3 - 2 * x))(max(0., min(1., x)))
def ease2(x): x = max(0., min(1., x)); return x * x * x * (x * (6 * x - 15) + 10)
def pop(x, k=1.9):          # comes out a little too far, then settles
    if x <= 0: return 0.
    if x >= 1: return 1.
    return 1 + 2 ** (-9 * x) * math.sin((x * 8 - .75) * math.tau / 3) * (1 if k else 0)
mix = lambda a, b, t: a + (b - a) * t if not hasattr(a, '__len__') else tuple(x + (y - x) * t for x, y in zip(a, b))
def move(o, fn, T, step=1):
    """fn(t) -> dict(loc=, rot=, scale=, ...) with t in seconds since the shot began"""
    n = int(round(T * FPS))
    for f in range(-1, n + 2, step):
        for k, v in fn(max(0, f / FPS)).items():
            p = dict(loc='location', rot='rotation_euler', scale='scale').get(k, k)
            if p == 'scale' and not hasattr(v, '__len__'): v = (v, v, v)
            if '.' in p: ob, pr = p.rsplit('.', 1); ob = o.path_resolve(ob)
            else: ob, pr = o, p
            setattr(ob, pr, v); ob.keyframe_insert(pr, frame=f + 1)
        if o.type != 'LIGHT': o.delta_location = (3e-5 * math.sin(f * 1.3), 0, 3e-5 * math.cos(f * 1.7)); o.keyframe_insert('delta_location', frame=f + 1)          # never perfectly still: the renderer keeps old shading on a thing that stops dead
def film(cam, fn, T, look=True):
    """fn(t) -> dict(at=, to=, lens=, focus= a point or a distance, roll=)"""
    d = cam.data; n = int(round(T * FPS)); last = None
    for f in range(-1, n + 2):
        s = fn(max(0, f / FPS)); cam.location = s['at']; q = (Vector(s['to']) - Vector(s['at'])).to_track_quat('-Z', 'Y'); e = q.to_euler('XYZ', last) if last else q.to_euler()
        if s.get('roll'): e = (q @ Matrix.Rotation(s['roll'], 3, 'Z').to_quaternion()).to_euler('XYZ', last) if last else (q @ Matrix.Rotation(s['roll'], 3, 'Z').to_quaternion()).to_euler()
        cam.rotation_euler = e; last = e.copy(); cam.keyframe_insert('location', frame=f + 1); cam.keyframe_insert('rotation_euler', frame=f + 1)
        if 'lens' in s: d.lens = s['lens']; d.keyframe_insert('lens', frame=f + 1)
        if d.dof.use_dof: fo = s.get('focus', s['to']); d.dof.focus_distance = fo if not hasattr(fo, '__len__') else (Vector(fo) - Vector(s['at'])).length; d.dof.keyframe_insert('focus_distance', frame=f + 1)
def rest(limit=80):
    import subprocess, time
    for _ in range(12):
        try: c = int(subprocess.run(['nvidia-smi', '--query-gpu=temperature.gpu', '--format=csv,noheader'], capture_output=True, text=True, timeout=8, creationflags=0x08000000).stdout.strip())
        except Exception: return
        if c < limit: return
        time.sleep(1.5)
# ---------- render:  … -- <shot> tall|wide <what>     what = "all", or seconds like 0.5,2,3.1 for test pictures
def shoot(name, T, cam, samples=64):
    A = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else []; shape = A[0] if A else 'tall'; what = A[1] if len(A) > 1 else '0'; q = float(A[2]) if len(A) > 2 else (1. if what == 'all' or ':' in what else .5); sc = bpy.context.scene; r = sc.render
    W, H = (1080, 1920) if shape == 'tall' else (1920, 1080); r.resolution_x, r.resolution_y = W, H; r.resolution_percentage = int(100 * q); sc.cycles.samples = min(28 if what == 'all' else 999, int(os.environ.get('SPP', samples))); sc.cycles.adaptive_threshold = max(.04 if what == 'all' else 0, float(os.environ.get('THR', .02))); r.image_settings.file_format = 'JPEG'; r.image_settings.quality = 95; r.use_motion_blur = True; r.motion_blur_shutter = .45; r.motion_blur_position = 'CENTER'; sc.frame_start = 1; sc.frame_end = int(round(T * FPS)); import time
    if what == 'all' or ':' in what:
        a, b = (1, sc.frame_end) if what == 'all' else [int(x) for x in what.split(':')]; o = R + '/out/%s%s/%s/' % (shape, '' if q == 1 else '_lo', name); os.makedirs(o, exist_ok=True); t0 = time.time(); n = 0
        for f in range(a, min(b, sc.frame_end) + 1):
            p = o + '%04d.jpg' % f
            if os.path.exists(p) and os.path.getsize(p) > 1000: continue
            sc.frame_set(f); r.filepath = p; bpy.ops.render.render(write_still=True); n += 1
            if n % 5 == 0: rest()          # let the graphics card breathe
        print('SHOT %s %s: %d pictures of %d, %.2f s each' % (name, shape, n, sc.frame_end, (time.time() - t0) / max(1, n)))
    else:
        for x in what.split(','): t0 = time.time(); sc.frame_set(int(float(x) * FPS) + 1); r.filepath = R + '/looks/%s_%s_%s.jpg' % (name, shape, x); bpy.ops.render.render(write_still=True); print('LOOK %s %s at %s: %.1f s' % (name, shape, x, time.time() - t0))
wide = lambda: '--' in sys.argv and 'wide' in sys.argv
def shot_times():
    """when each scene begins and ends, from the narrator's own timing (a cut lands a hair before the line)"""
    v = json.load(open(R + '/out/voice.json', encoding='utf8')); S = {}; L = v['lines']; order = []
    for l in L:
        if l['s'] not in S: S[l['s']] = [l['at'] - .30, 0]; order.append(l['s'])
    S['open'][0] = 0.
    for a, b in zip(order, order[1:]): S[a][1] = S[b][0]
    S[order[-1]][1] = v['length']; return {k: (round(a * FPS) / FPS, round(b * FPS) / FPS) for k, (a, b) in S.items()}, L
def dur(s): a, b = shot_times()[0][s]; return b - a
def cue(s, i=0):
    """seconds into its own scene that the i-th line of that scene starts"""
    S, L = shot_times(); return [l for l in L if l['s'] == s][i]['at'] - S[s][0]
def word(s, w, i=0):
    S, L = shot_times(); return [l['at'] + x[0] for l in L if l['s'] == s for x in l['words'] if x[2].lower().startswith(w.lower())][i] - S[s][0]
