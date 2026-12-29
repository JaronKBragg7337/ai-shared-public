# draws the finished files the way the page does: painted ground, town.glb unlit, the plain's round picture behind. blender ... --python check.py -- v=main,sq small=0 broken=0 set=next bots=1
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from wl import *; import wl, layout as Y; from gshot import VIEWS; from env import bview
D = 'C:/Users/lilli/AI-Shared/agents/dello/robo-dinos/site/lab/robo-dino-look/assets'; O = ROOT + '/' + arg('set', 'next') if arg('set', 'next') != 'live' else Y.OUTD; reset(); C.id = 'tw'; s = bpy.context.scene; J = json.load(open(D + '/worlds/plain/world.json')); L = json.load(open(Y.OUTD + '/town.json')); hz = J['haze']; sm_ = arg('small', 0)
def dec(g, c): x, y, z = g.sep(c); return g.com(*[g.mul(g.m('POWER', v, 2.4), 8) for v in (x, y, z)])
def air(g, c): d = g.n('ShaderNodeCameraData').outputs['View Distance']; return g.mix(g.sub(1, g.m('EXPONENT', g.mul(d, -hz['density']))), c, tuple(hz['color']))
def im(p, sp='Non-Color'): i = bpy.data.images.load(p); i.colorspace_settings.name = sp; return i
def imp(p): a = set(bpy.data.objects); bpy.ops.import_scene.gltf(filepath=p); return [o for o in bpy.data.objects if o not in a]
MT = {}; N = imp(O + ('/town_s.glb' if sm_ else '/town.glb')); tr = {}
for o in N:
    if o.type != 'MESH': continue
    me = o.data; ims = [n.image for m in me.materials for n in m.node_tree.nodes if n.type == 'TEX_IMAGE' and n.image]; key = ims[0].name if ims else 'vc'; tr[o.name] = sum(len(p.vertices) - 2 for p in me.polygons)
    def f(g):
        if ims: ims[0].colorspace_settings.name = 'Non-Color'; c = g.n('ShaderNodeTexImage', image=ims[0]).outputs[0]
        else: c = g.attr(me.color_attributes[0].name, 'Color')
        return g.emis(air(g, dec(g, c)), 1)
    if key not in MT: MT[key] = mat('u_' + key, f)
    me.materials.clear(); me.materials.append(MT[key]); o.hide_render = '__' in o.name
print('NOTE nodes', len(N), 'triangles whole', sum(v for k, v in tr.items()), 'shown', sum(v for k, v in tr.items() if '__' not in k), flush=True)
br = arg('broken', '')
if br:
    r = np.random.default_rng(3)
    for o in N:
        if o.name.startswith('f_') and (br == 'all' or o.name[2:].split('__')[0] in br.split(',')):
            o.hide_render = '__' not in o.name
            if '__' in o.name and arg('fly', 1): b = o.name[2:].split('__')[0]; a = math.radians(Y.BP[b]['a']); z = o.location.z; k = r.uniform(1.4, 5.0); o.location += Vector((math.sin(a) * k * -1, math.cos(a) * k, 0)); d = min(v[2] for v in o.bound_box); o.location.z = max(.05, .25 + r.uniform(0, .15)); o.rotation_euler = (math.cos(a) * 1.5 + r.normal(0, .1), math.sin(a) * 1.5, r.normal(0, .5))
if br: [setattr(o, 'hide_render', True) for o in N if o.name.startswith('d_') and (br == 'all' or o.name[2:] in br.split(','))]
if arg('open', ''): [setattr(o, 'rotation_euler', (0, 0, 1.5)) for o in N if o.name.startswith('d_')]
G_, PN = im(O + ('/ground_s.jpg' if sm_ else '/ground.jpg')), im(D + '/worlds/plain/pano.jpg'); PD = im(O + ('/pad_s.jpg' if sm_ else '/pad.jpg')) if os.path.exists(O + '/pad.jpg') else None
def tx(g, i, x, y, s): t = g.n('ShaderNodeTexImage', image=i, extension='EXTEND', interpolation='Cubic'); g.put(t.inputs[0], g.com(g.add(g.m('DIVIDE', x, s), .5), g.add(g.m('DIVIDE', y, s), .5), 0)); return t.outputs[0]
def gr(g):
    x, y, z = g.sep(g.pos()); c = tx(g, G_, x, y, 320)
    if not PD: return c
    e = g.m('MAXIMUM', g.m('ABSOLUTE', x), g.m('ABSOLUTE', y)); return g.mix(g.mr(e, 36.5, 40, 1, 0), c, tx(g, PD, x, y, 80))
def pan(g): P = g.vm('NORMALIZE', g.vm('SUBTRACT', g.pos(), (0, 0, 5))); x, y, z = g.sep(P); t = g.n('ShaderNodeTexImage', image=PN, extension='REPEAT', interpolation='Cubic'); lon = g.m('ARCTAN2', g.mul(x, -1), g.mul(y, -1)); g.put(t.inputs[0], g.com(g.add(.5, g.m('DIVIDE', lon, math.tau)), g.add(.5, g.m('DIVIDE', g.m('ARCSINE', z), math.pi)), 0)); return t.outputs[0]
fl = mesh('floor', [(math.sin(a) * 400, math.cos(a) * 400, 0) for a in np.linspace(0, math.tau, 97)[:-1]], [tuple(range(96))[::-1]], mat('floorm', lambda g: g.emis(g.mix(g.mr(g.vm('LENGTH', g.pos()), 152, 164), air(g, dec(g, gr(g))), dec(g, pan(g))), 1)), 'GROUND')
bpy.ops.mesh.primitive_uv_sphere_add(radius=400, segments=96, ring_count=48, location=(0, 0, 0)); dm = bpy.context.object; dm.data.materials.append(mat('domem', lambda g: g.emis(dec(g, pan(g)), 1)))
if arg('bots', 1):   # our robots and a person for size
    try:
        for p, sc in (((-24, -3, 0), 1.5),): Q = imp(D + '/dinos/trike_lite.glb'); e = bpy.data.objects.new('bot', None); s.collection.objects.link(e); [setattr(o, 'parent', e) for o in Q if o.parent is None]; e.scale = (sc,) * 3; e.location = p; e.rotation_euler = (0, 0, math.pi / 2 + .2); gm = mat('botm', lambda g: g.emis(g.vm('SCALE', (.30, .33, .30), scale=g.add(.35, g.mul(g.m('MAXIMUM', g.vm('DOT_PRODUCT', g.nor(), (-.30, -.43, .85)), 0), 1.6))), 1)); [(o.data.materials.clear(), o.data.materials.append(gm)) for o in Q if o.type == 'MESH']
    except Exception as x: print('NOTE no bot', x)
if arg('man', 1):
    pm = mat('manm', lambda g: g.emis(g.vm('SCALE', (.45, .20, .10), scale=g.add(.4, g.mul(g.m('MAXIMUM', g.vm('DOT_PRODUCT', g.nor(), (-.30, -.43, .85)), 0), 1.6))), 1)); P_ = B('man').mat(pm)
    for x, y in ((-46, -7.0), (-20, 11.8), (6, -9), (-35, 11.9), (52, -11.8)): P_.tube((x - .1, y, 0), (x - .1, y, .85), .09, 8).tube((x + .1, y, 0), (x + .1, y, .85), .09, 8).tube((x, y, .8), (x, y, 1.45), .2, 10, .17).tube((x, y, 1.5), (x, y, 1.75), .11, 10)
    P_.out('NEAR', smooth=True)
c = s.cycles; c.max_bounces = 0; c.use_denoising = False; w = arg('w', 1100)
for v in arg('v', 'main,sq').split(','):
    if ':' in v: b, q = v.split(':'); p, lk, f = bview(b, q)
    else: p, lk, f = VIEWS[v]
    persp(p, lk, f); shoot('c_' + v.replace(':', '_'), w, w * 9 // 16, arg('spp', 6))
print('DONE')
