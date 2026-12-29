# Robo-dino Look Lab worlds: the shared core. Everything here is ours. Runs inside Blender 5.1 (Cycles).
# Blender Z up, metres. Page = (x, z, -y). Pictures are LINEAR until post.py encodes them: stored = (min(L,8)/8)^(1/2.4).
import bpy, sys, os, math, json, time
import numpy as np
import OpenImageIO as oiio
from mathutils import Vector, Matrix, Euler
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = 'C:/Users/lilli/AI-Shared/agents/dello/trike-battles/art/town'; EXR = ROOT + '/exr'; TEST = ROOT + '/test'; SRC = 'C:/Users/lilli/AI-Shared/agents/dello/robo-dinos/worlds/exr'
SITE = os.path.dirname(ROOT) + '/site/lab/robo-dino-look/assets/worlds'
CAM = (0.0, 0.0, 5.0); M = 8.0; G = 2.4

class Ctx: pass
C = Ctx(); C.id = '?'; C.exposure = 1.0; C.sun = None; C.haze = None; C.wet = 0.0; C.note = ''; C.name = ''; C.cut = 0.7; C.dome = 60; C.q = 88; C.mats_fogged = set()

def reset():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    s = bpy.context.scene; s.render.engine = 'CYCLES'; w = bpy.data.worlds.new('W'); s.world = w; w.use_nodes = True
    p = bpy.context.preferences.addons['cycles'].preferences; p.compute_device_type = 'OPTIX'; p.get_devices()
    for d in p.devices: d.use = d.type == 'OPTIX'
    c = s.cycles; c.device = 'GPU'; c.use_adaptive_sampling = True; c.adaptive_threshold = .012; c.use_denoising = True; c.denoiser = 'OPENIMAGEDENOISE'; c.denoising_use_gpu = True
    c.denoising_input_passes = 'RGB_ALBEDO_NORMAL'; c.denoising_prefilter = 'ACCURATE'; c.denoising_quality = 'HIGH'
    c.max_bounces = 8; c.diffuse_bounces = 4; c.glossy_bounces = 3; c.transmission_bounces = 6; c.transparent_max_bounces = 32; c.volume_bounces = 2
    c.sample_clamp_indirect = 6; c.sample_clamp_direct = 0; c.blur_glossy = 1.0; c.caustics_reflective = False; c.caustics_refractive = False; c.use_light_tree = True
    s.render.use_persistent_data = True; s.view_settings.view_transform = 'Raw'; s.render.film_transparent = False
    s.render.image_settings.file_format = 'OPEN_EXR'; s.render.image_settings.color_mode = 'RGB'; s.render.image_settings.color_depth = '32'; s.render.image_settings.exr_codec = 'ZIP'
    for n in ('GROUND', 'FAR', 'NEAR', 'KIT', 'AUX'):
        k = bpy.data.collections.new(n); s.collection.children.link(k)
    bpy.context.view_layer.layer_collection.children['KIT'].exclude = True
    return s
def coll(n): return bpy.data.collections[n]

# ---------- node graph helper ----------
class Gr:
    def __init__(s, nt): s.nt = nt
    def n(s, t, **k):
        x = s.nt.nodes.new(t)
        for a, v in k.items(): setattr(x, a, v)
        return x
    def put(s, sock, v):
        if v is None: return
        if hasattr(v, 'is_output'): s.nt.links.new(v, sock)
        elif isinstance(v, (tuple, list)):
            L = len(sock.default_value); sock.default_value = (tuple(v) + (1,) * 4)[:L] if L == 4 else tuple(v)[:L]
        else:
            try: sock.default_value = v
            except TypeError: sock.default_value = (v,) * len(sock.default_value)
    def m(s, op, a, b=None, c=None, clamp=False):
        x = s.n('ShaderNodeMath', operation=op, use_clamp=clamp); s.put(x.inputs[0], a); s.put(x.inputs[1], b); s.put(x.inputs[2], c); return x.outputs[0]
    def add(s, a, b): return s.m('ADD', a, b)
    def mul(s, a, b): return s.m('MULTIPLY', a, b)
    def sub(s, a, b): return s.m('SUBTRACT', a, b)
    def vm(s, op, a, b=None, scale=None, c=None):
        x = s.n('ShaderNodeVectorMath', operation=op); s.put(x.inputs[0], a); s.put(x.inputs[1], b); s.put(x.inputs[2], c)
        if scale is not None: s.put(x.inputs['Scale'], scale)
        return x.outputs['Value'] if op in ('LENGTH', 'DOT_PRODUCT', 'DISTANCE') else x.outputs[0]
    def pos(s): return s.n('ShaderNodeNewGeometry').outputs['Position']
    def obj(s): return s.n('ShaderNodeTexCoord').outputs['Object']
    def gen(s): return s.n('ShaderNodeTexCoord').outputs['Generated']
    def uv(s): return s.n('ShaderNodeTexCoord').outputs['UV']
    def nor(s): return s.n('ShaderNodeNewGeometry').outputs['Normal']
    def rnd(s): return s.n('ShaderNodeObjectInfo').outputs['Random']
    def attr(s, name, out='Fac', kind='GEOMETRY'): return s.n('ShaderNodeAttribute', attribute_name=name, attribute_type=kind).outputs[out]
    def sep(s, v): x = s.n('ShaderNodeSeparateXYZ'); s.put(x.inputs[0], v); return x.outputs[0], x.outputs[1], x.outputs[2]
    def com(s, x=0, y=0, z=0): q = s.n('ShaderNodeCombineXYZ'); s.put(q.inputs[0], x); s.put(q.inputs[1], y); s.put(q.inputs[2], z); return q.outputs[0]
    def map(s, v, loc=(0, 0, 0), rot=(0, 0, 0), scale=(1, 1, 1)): x = s.n('ShaderNodeMapping'); s.put(x.inputs[0], v); s.put(x.inputs[1], loc); s.put(x.inputs[2], rot); s.put(x.inputs[3], scale); return x.outputs[0]
    def noise(s, v, scale=1, detail=4, rough=.55, lac=2.0, dist=0, kind='FBM', out=0, dims='3D', w=None):
        x = s.n('ShaderNodeTexNoise', noise_type=kind, noise_dimensions=dims)
        if v is not None: s.put(x.inputs['Vector'], v)
        s.put(x.inputs['Scale'], scale); s.put(x.inputs['Detail'], detail); s.put(x.inputs['Roughness'], rough); s.put(x.inputs['Lacunarity'], lac); s.put(x.inputs['Distortion'], dist)
        if w is not None: s.put(x.inputs['W'], w)
        return x.outputs[out]
    def voro(s, v, scale=1, feature='F1', rand=1.0, out='Distance', detail=0, dims='3D'):
        x = s.n('ShaderNodeTexVoronoi', feature=feature, voronoi_dimensions=dims); s.put(x.inputs['Vector'], v); s.put(x.inputs['Scale'], scale); s.put(x.inputs['Randomness'], rand)
        if detail: s.put(x.inputs['Detail'], detail)
        return x.outputs[out]
    def ramp(s, f, stops, mode='LINEAR'):
        x = s.n('ShaderNodeValToRGB'); r = x.color_ramp; r.interpolation = mode; s.put(x.inputs[0], f)
        while len(r.elements) < len(stops): r.elements.new(.5)
        for e, (p, c) in zip(r.elements, stops): e.position = p; e.color = (c, c, c, 1) if not isinstance(c, (tuple, list)) else (tuple(c) + (1,))[:4]
        return x.outputs[0]
    def mix(s, f, a, b, blend='MIX'):
        x = s.n('ShaderNodeMix', data_type='RGBA', blend_type=blend); s.put(x.inputs[0], f); s.put(x.inputs[6], a); s.put(x.inputs[7], b); return x.outputs[2]
    def mixf(s, f, a, b): x = s.n('ShaderNodeMix', data_type='FLOAT'); s.put(x.inputs[0], f); s.put(x.inputs[2], a); s.put(x.inputs[3], b); return x.outputs[0]
    def mr(s, v, a, b, c=0.0, d=1.0, kind='SMOOTHSTEP'):
        x = s.n('ShaderNodeMapRange', interpolation_type=kind); s.put(x.inputs[0], v); s.put(x.inputs[1], a); s.put(x.inputs[2], b); s.put(x.inputs[3], c); s.put(x.inputs[4], d); return x.outputs[0]
    def bump(s, h, dist=.01, strength=1.0, normal=None):
        x = s.n('ShaderNodeBump'); s.put(x.inputs['Height'], h); s.put(x.inputs['Distance'], dist); s.put(x.inputs['Strength'], strength); s.put(x.inputs['Normal'], normal); return x.outputs[0]
    def bsdf(s, **k):
        x = s.n('ShaderNodeBsdfPrincipled'); T = dict(col='Base Color', rough='Roughness', metal='Metallic', normal='Normal', alpha='Alpha', ior='IOR', spec='Specular IOR Level', emit='Emission Color', emits='Emission Strength', trans='Transmission Weight', coat='Coat Weight', coatr='Coat Roughness', sheen='Sheen Weight', sss='Subsurface Weight')
        for a, v in k.items(): s.put(x.inputs[T[a]], v)
        return x.outputs[0]
    def mixs(s, f, a, b): x = s.n('ShaderNodeMixShader'); s.put(x.inputs[0], f); s.put(x.inputs[1], a); s.put(x.inputs[2], b); return x.outputs[0]
    def adds(s, a, b): x = s.n('ShaderNodeAddShader'); s.put(x.inputs[0], a); s.put(x.inputs[1], b); return x.outputs[0]
    def emis(s, col, st=1.0): x = s.n('ShaderNodeEmission'); s.put(x.inputs[0], col); s.put(x.inputs[1], st); return x.outputs[0]
    def hsv(s, col, h=.5, sat=1.0, v=1.0): x = s.n('ShaderNodeHueSaturation'); s.put(x.inputs['Color'], col); s.put(x.inputs['Hue'], h); s.put(x.inputs['Saturation'], sat); s.put(x.inputs['Value'], v); return x.outputs[0]
def mat(name, fn=None, two=True):
    m = bpy.data.materials.new(name); m.use_nodes = True; nt = m.node_tree; nt.nodes.clear(); g = Gr(nt); o = g.n('ShaderNodeOutputMaterial', name='OUT')
    if fn: g.put(o.inputs['Surface'], fn(g))
    m.cycles.use_bump_map_correction = True
    return m
def flat(name, col, rough=.5, metal=0.0, **k): return mat(name, lambda g: g.bsdf(col=col, rough=rough, metal=metal, **k))
def glow(name, col, st): return mat(name, lambda g: g.emis(col, st))

# ---------- mesh helpers ----------
def mesh(name, V, F, mats=None, where='FAR', smooth=False, uv=None, attrs=None, fm=None):
    """V (n,3), F = list of tuples or (m,4)/(m,3) int array"""
    V = np.asarray(V, np.float32); me = bpy.data.meshes.new(name); me.vertices.add(len(V)); me.vertices.foreach_set('co', V.ravel())
    if isinstance(F, np.ndarray): k = F.shape[1]; idx = F.astype(np.int32).ravel(); st = np.arange(len(F), dtype=np.int32) * k; nf = len(F)
    else: idx = np.array([i for f in F for i in f], np.int32); ln = np.array([len(f) for f in F], np.int32); st = np.concatenate([[0], np.cumsum(ln)[:-1]]).astype(np.int32) if len(F) else ln; nf = len(F)
    me.loops.add(len(idx)); me.loops.foreach_set('vertex_index', idx); me.polygons.add(nf); me.polygons.foreach_set('loop_start', st)
    if uv is not None: u = me.uv_layers.new(name='UV'); uv = np.asarray(uv, np.float32); uv = uv[idx] if len(uv) == len(V) else uv; u.data.foreach_set('uv', uv.ravel())
    for a, (kind, data) in (attrs or {}).items():
        t = me.attributes.new(a, kind, 'POINT'); t.data.foreach_set({'FLOAT': 'value', 'INT': 'value', 'FLOAT_VECTOR': 'vector', 'FLOAT_COLOR': 'color'}[kind], np.asarray(data).ravel())
    for m in (mats if isinstance(mats, (list, tuple)) else [mats] if mats else []): me.materials.append(m)
    if fm is not None: me.polygons.foreach_set('material_index', np.asarray(fm, np.int32))
    me.update(calc_edges=True); me.validate()
    if smooth: me.polygons.foreach_set('use_smooth', np.ones(len(me.polygons), bool))
    o = bpy.data.objects.new(name, me); coll(where).objects.link(o); return o
class B:
    """box/tube builder for hard things: collects quads per material"""
    def __init__(s, name): s.name = name; s.V = []; s.F = []; s.M = []; s.mats = []; s.cur = 0
    def mat(s, m):
        if m not in s.mats: s.mats.append(m)
        s.cur = s.mats.index(m); return s
    def add(s, V, F):
        k = len(s.V); s.V += [tuple(v) for v in V]; s.F += [tuple(i + k for i in f) for f in F]; s.M += [s.cur] * len(F); return s
    def box(s, c, d, rot=None):
        x, y, z = [q / 2 for q in d]; V = [Vector((a * x, b * y, e * z)) for a in (-1, 1) for b in (-1, 1) for e in (-1, 1)]
        if rot: R = Euler(rot).to_matrix(); V = [R @ v for v in V]
        return s.add([v + Vector(c) for v in V], [(0, 1, 3, 2), (4, 6, 7, 5), (0, 4, 5, 1), (2, 3, 7, 6), (0, 2, 6, 4), (1, 5, 7, 3)])
    def tube(s, a, b, r, seg=10, r2=None, caps=True):
        a = Vector(a); b = Vector(b); d = (b - a).normalized(); x = d.cross(Vector((0, 0, 1))); x = (Vector((1, 0, 0)) if x.length < .01 else x).normalized(); y = d.cross(x); r2 = r if r2 is None else r2
        V = [p + (x * math.cos(t) + y * math.sin(t)) * q for p, q in ((a, r), (b, r2)) for t in [i / seg * math.tau for i in range(seg)]]
        F = [(i, (i + 1) % seg, seg + (i + 1) % seg, seg + i) for i in range(seg)] + ([tuple(range(seg))[::-1], tuple(range(seg, 2 * seg))] if caps else [])
        return s.add(V, F)
    def path(s, pts, r, seg=8):
        for a, b in zip(pts, pts[1:]): s.tube(a, b, r, seg)
        return s
    def out(s, where='FAR', smooth=False, bevel=0): 
        o = mesh(s.name, s.V, s.F, s.mats, where, smooth, fm=s.M)
        if bevel: b = o.modifiers.new('b', 'BEVEL'); b.width = bevel; b.segments = 2; b.limit_method = 'ANGLE'; b.harden_normals = False
        return o

# ---------- scattering: points with rotation, scale and which piece ----------
_gn = {}
def scatter(name, kit, P, R=None, S=None, I=None, where='GROUND', attrs=None):
    """kit: list of objects (moved into KIT). P (n,3); R euler (n,3); S (n,) or (n,3); I (n,) index into kit"""
    n = len(P); rng = np.random.default_rng(len(name) * 7 + n); P = np.asarray(P, np.float32); c = bpy.data.collections.get('kit_' + name) or bpy.data.collections.new('kit_' + name)
    if c.name not in coll('KIT').children: coll('KIT').children.link(c)
    for i, o in enumerate(kit):
        for q in list(o.users_collection):
            if q.name in ('GROUND', 'FAR', 'NEAR', 'AUX'): q.objects.unlink(o)
        e = bpy.data.objects.new('%s_%03d' % (name, i), o.data); c.objects.link(e)
    if R is None: R = np.zeros((n, 3)); R[:, 2] = rng.uniform(0, math.tau, n)
    if S is None: S = np.ones(n)
    S = np.asarray(S, np.float32); S = np.repeat(S[:, None], 3, 1) if S.ndim == 1 else S
    if I is None: I = rng.integers(0, len(kit), n)
    A = {'rot': ('FLOAT_VECTOR', np.asarray(R, np.float32)), 'scl': ('FLOAT_VECTOR', S), 'idx': ('INT', np.asarray(I, np.int32))}; A.update(attrs or {})
    o = mesh(name, P, np.zeros((0, 3), int), None, where, attrs=A); t = bpy.data.node_groups.new('gn_' + name, 'GeometryNodeTree')
    t.interface.new_socket('Geometry', in_out='INPUT', socket_type='NodeSocketGeometry'); t.interface.new_socket('Geometry', in_out='OUTPUT', socket_type='NodeSocketGeometry')
    N = t.nodes; L = t.links; a = N.new('NodeGroupInput'); z = N.new('NodeGroupOutput'); ip = N.new('GeometryNodeInstanceOnPoints'); ci = N.new('GeometryNodeCollectionInfo'); ci.inputs[0].default_value = c; ci.inputs[1].default_value = True; ci.inputs[2].default_value = True
    mp = N.new('GeometryNodeMeshToPoints'); L.new(a.outputs[0], mp.inputs[0]); L.new(mp.outputs[0], ip.inputs['Points']); L.new(ci.outputs[0], ip.inputs['Instance']); ip.inputs['Pick Instance'].default_value = True
    for nm, ty, so in (('rot', 'FLOAT_VECTOR', 'Rotation'), ('scl', 'FLOAT_VECTOR', 'Scale'), ('idx', 'INT', 'Instance Index')):
        q = N.new('GeometryNodeInputNamedAttribute'); q.data_type = ty; q.inputs[0].default_value = nm; src = q.outputs[0]
        if nm == 'rot': e = N.new('FunctionNodeEulerToRotation'); L.new(src, e.inputs[0]); src = e.outputs[0]
        L.new(src, ip.inputs[so])
    L.new(ip.outputs[0], z.inputs[0]); md = o.modifiers.new('gn', 'NODES'); md.node_group = t; return o

# ---------- fog as light added between the eye and each surface (exact, no noise) ----------
def fog_group():
    """Fac and Color of the air between the ray start and the shading point. Uses C.haze = dict(density, height, color, glow, gdir, power)"""
    if 'FOG' in bpy.data.node_groups: return bpy.data.node_groups['FOG']
    h = C.haze; t = bpy.data.node_groups.new('FOG', 'ShaderNodeTree'); g = Gr(t); t.interface.new_socket('Fac', in_out='OUTPUT', socket_type='NodeSocketFloat'); t.interface.new_socket('Color', in_out='OUTPUT', socket_type='NodeSocketColor'); o = g.n('NodeGroupOutput')
    lp = g.n('ShaderNodeLightPath'); P = g.pos(); inc = g.n('ShaderNodeNewGeometry').outputs['Incoming']; cam = lp.outputs['Is Camera Ray']; on = g.n('ShaderNodeValue', name='FOG_ON'); on.outputs[0].default_value = 1
    dc = g.vm('DISTANCE', P, CAM_node(g)); d = g.mixf(cam, lp.outputs['Ray Length'], dc); vis = g.sub(1, lp.outputs['Is Shadow Ray'])
    z1 = g.sep(P)[2]; dz = g.mul(g.sep(inc)[2], d); z0 = g.add(z1, dz); H = h.get('height')
    if H:  # integral of density * exp(-z/H) along the ray
        Z0 = h.get('z0', 0); e = lambda z: g.m('EXPONENT', g.mul(g.m('MAXIMUM', g.sub(z, Z0), 0 if Z0 else -2 * H), -1 / H)); small = g.m('COMPARE', dz, 0, .05); a = g.m('DIVIDE', g.mul(g.sub(e(z1), e(z0)), H), g.mixf(small, dz, 1)); b = g.mixf(small, a, e(z1)); tau = g.mul(g.mul(b, d), h['density'])
    else: tau = g.mul(d, h['density'])
    if h.get('banks'): tau = g.mul(tau, g.mr(g.noise(g.map(P, scale=(1, 1, 2.5)), h['banks'][0], 4, .55), .32, .68, h['banks'][1], h['banks'][2]))
    if h.get('start'): tau = g.mul(tau, g.mr(d, h['start'][0], h['start'][1]))
    f = g.sub(1, g.m('EXPONENT', g.mul(tau, -1))); bk = g.n('ShaderNodeValue', name='BLACK'); bk.outputs[0].default_value = 0; g.put(o.inputs[0], g.m('MAXIMUM', g.mul(g.mul(f, vis), g.m('MAXIMUM', on.outputs[0], g.sub(1, cam))), g.mul(bk.outputs[0], cam))); g.put(o.inputs[1], g.vm('SCALE', haze_color(g, g.vm('SCALE', inc, scale=-1)), scale=g.sub(1, bk.outputs[0]))); return t
_camn = []
def CAM_node(g):
    v = g.n('ShaderNodeCombineXYZ', name='CAMPOS'); v.inputs[2].default_value = 5; return v.outputs[0]
def haze_color(g, dirn):
    h = C.haze; col = h['color']
    if h.get('up'): col = g.vm('SCALE', col, scale=g.mr(g.sep(dirn)[2], h['up'][0], h['up'][1], h['up'][2], h['up'][3]))
    if h.get('glow') and C.sun:
        c = g.m('MAXIMUM', g.vm('DOT_PRODUCT', dirn, tuple(C.sun['dir'])), 0); k = g.m('POWER', c, h.get('gpow', 6)); return g.vm('ADD', col, g.vm('SCALE', h['glow'], scale=k))
    return col if hasattr(col, 'is_output') else g.com(*col)
def wrap_fog():
    """put the air in front of every material"""
    if not C.haze: return
    t = fog_group()
    for m in bpy.data.materials:
        if not m.use_nodes or m.name in C.mats_fogged or m.get('nofog'): continue
        o = m.node_tree.nodes.get('OUT')
        if not o or not o.inputs['Surface'].links: continue
        g = Gr(m.node_tree); s = o.inputs['Surface'].links[0].from_socket; q = g.n('ShaderNodeGroup'); q.node_tree = t; g.put(o.inputs['Surface'], g.mixs(q.outputs[0], s, g.emis(q.outputs[1], 1))); C.mats_fogged.add(m.name)
def fog(on):  # off = no fog between the eye and things; the light the fog throws around stays
    t = bpy.data.node_groups.get('FOG')
    if t: t.nodes['FOG_ON'].outputs[0].default_value = 1.0 if on else 0.0
def fogcam(p):
    t = bpy.data.node_groups.get('FOG')
    if t: n = t.nodes['CAMPOS']; n.inputs[0].default_value, n.inputs[1].default_value, n.inputs[2].default_value = p

# ---------- sun and sky ----------
def sun(az, el, strength, color=(1, 1, 1), angle=.53):
    """az degrees: 0 = +Y (behind the dinosaur), 90 = +X, 180 = -Y (in front). el above the horizon"""
    a, e = math.radians(az), math.radians(el); d = Vector((math.sin(a) * math.cos(e), math.cos(a) * math.cos(e), math.sin(e))); l = bpy.data.lights.new('SUN', 'SUN'); l.energy = strength; l.color = color; l.angle = math.radians(angle)
    o = bpy.data.objects.new('SUN', l); bpy.context.scene.collection.objects.link(o); o.rotation_euler = d.to_track_quat('Z', 'Y').to_euler(); C.sun = dict(dir=d, strength=strength, color=color, angle=angle); return d
def world(fn):
    """fn(g, dirn) -> colour socket; the fog in front of the sky is added here. A Value node DISC switches the visible sun disc"""
    nt = bpy.context.scene.world.node_tree; nt.nodes.clear(); g = Gr(nt); o = g.n('ShaderNodeOutputWorld'); D = g.n('ShaderNodeValue', name='DISC'); D.outputs[0].default_value = 1; d = g.n('ShaderNodeTexCoord').outputs['Generated']; col = fn(g, d, D.outputs[0])
    if C.haze and not C.haze.get('nosky'):
        z = g.m('MAXIMUM', g.sep(d)[2], .0005); H = C.haze.get('height') or 400; tau = g.m('DIVIDE', C.haze['density'] * H * math.exp(-5 / H), z); col = g.mix(g.sub(1, g.m('EXPONENT', g.mul(tau, -1))), col, g.vm('SCALE', haze_color(g, d), scale=g.mr(z, 0, .34, C.haze.get('low', 1.0), 1.0)))
    b = g.n('ShaderNodeBackground'); g.put(b.inputs[0], col); g.put(o.inputs[0], b.outputs[0]); w = bpy.context.scene.world; w.cycles.sampling_method = 'MANUAL'; w.cycles.sample_map_resolution = 1024
def skypic(kn):
    """the saved sky picture as an image Blender can read. Returns fn(g, dirn) -> colour"""
    a = np.load('%s/sky_%s.npy' % (SRC, kn)).astype(np.float32); h, w = a.shape[:2]; im = bpy.data.images.new('sky_' + kn, w, h, float_buffer=True, alpha=False); im.colorspace_settings.name = 'Non-Color'; b = np.ones((h, w, 4), np.float32); b[..., :3] = a[::-1]; im.pixels.foreach_set(b.ravel()); im.update(); im.pack()
    def f(g, d):
        t = g.n('ShaderNodeTexEnvironment', image=im, interpolation='Cubic'); x, y, z = g.sep(d); g.put(t.inputs[0], g.com(g.mul(y, -1), x, g.m('MAXIMUM', z, .006))); return t.outputs[0]
    q = a[int(h * (.5 - 6 / 180)):int(h * (.5 - 1.5 / 180))]; f.hor = [float(v) for v in np.median(q.reshape(-1, 3), 0)]; f.im = a; print('NOTE sky horizon', f.hor, 'zenith', a[:h // 12].mean((0, 1)).tolist()); return f
def disc(v): 
    n = bpy.context.scene.world.node_tree.nodes.get('DISC')
    if n: n.outputs[0].default_value = v

# ---------- cameras and pictures ----------
def cam_obj():
    s = bpy.context.scene
    if s.camera: return s.camera
    o = bpy.data.objects.new('CAM', bpy.data.cameras.new('CAM')); s.collection.objects.link(o); s.camera = o; return o
def vis(where, on):
    for o in coll(where).all_objects: o.visible_camera = on
def readexr(p): i = oiio.ImageInput.open(p); a = i.read_image(0, 0, 0, 3, 'float'); i.close(); return np.asarray(a, np.float32)
def shoot(tag, w, h, spp, thr=None):
    s = bpy.context.scene; s.render.resolution_x = w; s.render.resolution_y = h; s.render.resolution_percentage = 100; s.cycles.samples = spp; s.cycles.adaptive_threshold = thr or (.02 if spp <= 64 else .01); p = '%s/%s_%s.exr' % (EXR, C.id, tag); os.makedirs(EXR, exist_ok=True); s.render.filepath = p
    t = time.time(); bpy.ops.render.render(write_still=True); a = readexr(p); np.save(p[:-4] + '.npy', a); os.remove(p); print('SHOT', C.id, tag, w, h, spp, '%.0fs' % (time.time() - t), 'mean %.4f max %.2f' % (a.mean(), a.max()), flush=True); return a
def persp(p, look, fov=50):
    c = cam_obj(); c.data.type = 'PERSP'; c.data.angle = math.radians(fov); c.data.clip_start = .05; c.data.clip_end = 60000; c.location = p; c.rotation_euler = (Vector(look) - Vector(p)).to_track_quat('-Z', 'Y').to_euler(); fogcam(p); fog(True)
def pano_cam(p=CAM):
    c = cam_obj(); c.data.type = 'PANO'; c.data.panorama_type = 'EQUIRECTANGULAR'; c.data.latitude_min = -math.pi / 2; c.data.latitude_max = math.pi / 2; c.data.longitude_min = -math.pi; c.data.longitude_max = math.pi; c.data.clip_start = .05; c.data.clip_end = 60000; c.location = p; c.rotation_euler = (math.pi / 2, 0, math.pi); fogcam(p); fog(True)
def ground_cam(size=64.0):
    c = cam_obj(); c.data.type = 'ORTHO'; c.data.ortho_scale = size; c.data.sensor_fit = 'AUTO'; c.location = (0, 0, 100); c.rotation_euler = (0, 0, 0); c.data.clip_start = 100 - C.cut; c.data.clip_end = 200; fog(False)
def shoot_pano(w=1024, spp=48, tag='pano'): pano_cam(); vis('NEAR', False); disc(1); a = shoot(tag, w, w // 2, spp); vis('NEAR', True); return a
def shoot_ground(w=1024, spp=48, tag='ground'): ground_cam(); vis('NEAR', False); vis('FAR', False); a = shoot(tag, w, w, spp); vis('NEAR', True); vis('FAR', True); return a
def shoot_wide(spp=96):
    """the ground from straight above, C.wide metres across, low plants left in, tall things (names in C.tall) out"""
    ground_cam(C.wide); C_ = bpy.context.scene.camera.data; C_.clip_start = 100 - getattr(C, 'widecut', 1.6); C_.clip_end = 260; vis('NEAR', False); hid = [o for o in coll('FAR').all_objects if any(o.name.startswith(q) for q in C.tall)]
    for o in hid: o.visible_camera = False
    a = shoot('wide', 2048, 2048, spp)
    for o in hid: o.visible_camera = True
    vis('NEAR', True); return a
def shoot_light(w=1024, spp=256): pano_cam(); disc(0); a = shoot('light', w, w // 2, spp); disc(1); return a
def standin():
    m = flat('standin', (.18, .18, .18), .55); o = B('standin').mat(m); o.box((0, .6, 3.4), (2.6, 7, 2.6)).box((0, -4.3, 4.6), (1.5, 2.6, 1.7)).box((0, 5.2, 3.2), (1.0, 3.0, 1.0)).box((-.9, .4, 1.1), (.8, 1.3, 2.2)).box((.9, .4, 1.1), (.8, 1.3, 2.2)); q = o.out('AUX', bevel=.12); wrap_fog(); return q
def shoot_check(w=1280, h=720, spp=64, az=205, tag='check', dist=16, z=1.7, box=True):
    """az: where the camera stands, same angle rule as the sun (180 = in front). 50 degrees wide"""
    a = math.radians(az); q = standin() if box else None; p = (math.sin(a) * dist, math.cos(a) * dist, z); persp(p, (0, 0, 2.9)); r = shoot(tag, w, h, spp)
    if q: bpy.data.objects.remove(q)
    return r

def shafts(cam, w, h, spp, tag, density=None, g_=.55, size=(260, 260, 34)):
    """sunlight caught in the air on its own: every surface black, one real volume, sun only. Add it to the picture"""
    s = bpy.context.scene; c = s.cycles; t = bpy.data.node_groups['FOG']; cam(); t.nodes['BLACK'].outputs[0].default_value = 1; b = B('air').box((0, 0, size[2] / 2 - 1), size).out('AUX'); den = density or C.haze['density']
    def vol(g): v = g.n('ShaderNodeVolumeScatter'); g.put(v.inputs['Color'], (1, 1, 1)); g.put(v.inputs['Density'], den); g.put(v.inputs['Anisotropy'], g_); return v.outputs[0]
    m = bpy.data.materials.new('air'); m.use_nodes = True; m['nofog'] = 1; nt = m.node_tree; nt.nodes.clear(); g = Gr(nt); o = g.n('ShaderNodeOutputMaterial'); g.put(o.inputs['Volume'], vol(g)); b.data.materials.append(m)
    bg = next(n for n in s.world.node_tree.nodes if n.type == 'BACKGROUND'); bg.inputs[1].default_value = 0; old = (c.max_bounces, c.volume_bounces, c.denoising_input_passes); c.max_bounces = 0; c.volume_bounces = 0; c.denoising_input_passes = 'RGB'; a = shoot(tag, w, h, spp); c.max_bounces, c.volume_bounces, c.denoising_input_passes = old; bg.inputs[1].default_value = 1; t.nodes['BLACK'].outputs[0].default_value = 0; bpy.data.objects.remove(b); return a
def lit_part(n=400):
    """how much of the dinosaur's space the sun really reaches"""
    dg = bpy.context.evaluated_depsgraph_get(); r = np.random.default_rng(3); d = Vector(C.sun['dir']); k = 0
    for i in range(n): p = Vector((r.uniform(-1.5, 1.5), r.uniform(-6, 6), r.uniform(.5, 5.5))); k += not bpy.context.scene.ray_cast(dg, p, d)[0]
    print('NOTE sun reaches', k / n, flush=True); return k / n
# ---------- numbers ----------
def measure(spp=96):
    """18% grey ball in the middle from four sides; ground light with and without the sun. Before exposure"""
    s = bpy.context.scene; bpy.ops.mesh.primitive_uv_sphere_add(radius=.5, segments=48, ring_count=24, location=(0, 0, 2)); b = bpy.context.object; b.data.polygons.foreach_set('use_smooth', np.ones(len(b.data.polygons), bool)); b.data.materials.append(mat('ball', lambda g: diffuse(g, .18))); R = []
    fg = C.haze; old = s.cycles.use_denoising
    for az in (180, 270, 0, 90):
        a = math.radians(az); persp((math.sin(a) * 6, math.cos(a) * 6, 2), (0, 0, 2), 9.2); fog(False); im = shoot('ball', 96, 96, spp); y, x = np.mgrid[0:96, 0:96]; k = (x - 47.5) ** 2 + (y - 47.5) ** 2 < 46 ** 2; R.append(im[k].mean(0))
    bpy.data.objects.remove(b); R = np.array(R)
    pl = mesh('plate', [(-.4, -.4, .012), (.4, -.4, .012), (.4, .4, .012), (-.4, .4, .012)], [(0, 1, 2, 3)], mat('platem', lambda g: diffuse(g, 1.0)), 'AUX'); c = cam_obj(); c.data.type = 'ORTHO'; c.data.ortho_scale = .3; c.location = (0, 0, 3); c.rotation_euler = (0, 0, 0); c.data.clip_start = 2.9; fog(False)
    lit = shoot('plate', 48, 48, spp * 4).mean((0, 1)); sh = lit
    if C.sun:
        d = Vector(C.sun['dir']); P = d * 40; x = d.cross(Vector((0, 0, 1))).normalized(); y = d.cross(x); k = 1.3; o = mesh('block', [P + x * a * k + y * b_ * k for a, b_ in ((-1, -1), (1, -1), (1, 1), (-1, 1))], [(0, 1, 2, 3)], flat('blockm', (.2, .2, .2)), 'AUX'); o.visible_camera = False; sh = shoot('plate2', 48, 48, spp * 4).mean((0, 1)); bpy.data.objects.remove(o)
    bpy.data.objects.remove(pl); print('BALL front/left/back/right', R.round(4).tolist(), 'mean', R.mean(0).round(4), 'PLATE lit', lit.round(4), 'shade', sh.round(4), flush=True)
    return R, lit, sh
def diffuse(g, a): x = g.n('ShaderNodeBsdfDiffuse'); g.put(x.inputs[0], (a, a, a)); return x.outputs[0]
def page(v): return [round(float(v[0]), 5), round(float(v[2]), 5), round(float(-v[1]), 5)]
def arg(k, d=None):
    a = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else []
    for q in a:
        if q.startswith(k + '='): return type(d)(q.split('=', 1)[1]) if d is not None else q.split('=', 1)[1]
    return d
def save_state(R, lit, sh, target, extra=None):
    m = float(R.mean()); e = getattr(C, 'fix_ex', None) or target / m; C.exposure = e; J = dict(id=C.id, name=C.name, exposure=e, ball=[[round(float(x) * e, 4) for x in r] for r in R], ground=[round(float(x) * e, 4) for x in lit],
        sun=dict(dir=page(C.sun['dir']), color=[round(float(x), 4) for x in C.sun['color']], strength=round(C.sun.get('page_strength', C.sun['strength']) * e, 4)) if C.sun else dict(dir=[0, 1, 0], color=[1, 1, 1], strength=0),
        shade=[round(float(x), 4) for x in np.clip(sh / lit, 0, 1)], haze=dict(color=[round(float(x) * e, 4) for x in haze_mean()], density=float('%.3g' % (C.haze['density'] * math.exp(min(0, C.haze.get('z0', 0)) / C.haze['height'] if C.haze.get('height') else 0)))) if C.haze else dict(color=[0, 0, 0], density=0), wet=C.wet, note=C.note, dome=C.dome, q=C.q)
    for k in ('lift', 'rain', 'noring', 'sat', 'wide', 'lamps'):
        if hasattr(C, k): J[k] = getattr(C, k)
    J.update(extra or {}); json.dump(J, open('%s/%s_state.json' % (EXR, C.id), 'w'), indent=1); print('STATE', json.dumps(J), flush=True); return J
def haze_mean():
    h = C.haze; return h.get('mean', h['color'])
