# draws the finished files the way the page will: painted ground, still.glb unlit, props.glb lit live, the plain's round picture behind. blender ... --python rg_check.py -- v=me,back tag=c small=0
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from wl import *
from rg_run_views import VIEWS
D = os.path.dirname(ROOT) + '/site/lab/robo-dino-look/assets'; O = ROOT + '/test/' + arg('set', 'range_next'); reset(); C.id = 'range'; s = bpy.context.scene; J = json.load(open(D + '/worlds/plain/world.json')); L = json.load(open(O + '/range.json')); hz = J['haze']; sm_ = arg('small', 0)
def dec(g, c): x, y, z = g.sep(c); return g.com(*[g.mul(g.m('POWER', v, 2.4), 8) for v in (x, y, z)])
def air(g, c): d = g.n('ShaderNodeCameraData').outputs['View Distance']; return g.mix(g.sub(1, g.m('EXPONENT', g.mul(d, -hz['density']))), c, tuple(hz['color']))
def im(p, sp='Non-Color'): i = bpy.data.images.load(p); i.colorspace_settings.name = sp; return i
def imp(p):
    a = set(bpy.data.objects); bpy.ops.import_scene.gltf(filepath=p); return [o for o in bpy.data.objects if o not in a]
def catch(g, col, up=None):  # live things throw a shadow on the painted ground: lit part against shaded part, like the page does
    d = g.n('ShaderNodeBsdfDiffuse'); g.put(d.inputs[0], (1, 1, 1)); return g.emis(col, 1)
tr = 0; bb = []; DT = im(O + '/detail_rock.jpg') if os.path.exists(O + '/detail_rock.jpg') else None; PD = im(O + '/pad.jpg') if os.path.exists(O + '/pad.jpg') and arg('pad', 1) else None
if arg('still', 1):
    for o in imp(O + ('/still_s.glb' if sm_ else '/still.glb')):
        if o.type != 'MESH': continue
        me = o.data; tr += sum(len(p.vertices) - 2 for p in me.polygons); ims = [n.image for m in me.materials for n in m.node_tree.nodes if n.type == 'TEX_IMAGE' and n.image]; ca = [a.name for a in me.color_attributes]; b = [o.matrix_world @ Vector(c) for c in o.bound_box]; print('NOTE', o.name, len(me.polygons), [(i.name, tuple(i.size)) for i in ims], ca, 'box', [tuple(round(f(q[k] for q in b), 1) for k in range(3)) for f in (min, max)], flush=True)
        def f(g):
            if ims: ims[0].colorspace_settings.name = 'Non-Color'; c = g.n('ShaderNodeTexImage', image=ims[0]).outputs[0]
            else: c = g.attr(ca[0], 'Color')
            c = dec(g, c)
            if o.name.startswith('rock') and os.path.exists(O + '/detail_rock.jpg'):   # fine stone grain laid on from three sides, only near the eye
                x, y, z = g.sep(g.vm('SCALE', g.pos(), scale=1 / 3)); n = g.vm('ABSOLUTE', g.nor()); a, b, e = [g.m('POWER', v, 4) for v in g.sep(n)]; t = g.add(g.add(a, b), e); T3 = [g.sep(g.n('ShaderNodeTexImage', image=DT).outputs[0]) for _ in range(3)]; P3 = [(y, z), (x, z), (x, y)]; N3 = [q for q in g.nt.nodes if q.type == 'TEX_IMAGE' and q.image == DT]; [g.put(q.inputs[0], g.com(*p, 0)) for q, p in zip(N3, P3)]; d = g.m('DIVIDE', g.add(g.add(g.mul(T3[0][0], a), g.mul(T3[1][0], b)), g.mul(T3[2][0], e)), t); near = g.mr(g.n('ShaderNodeCameraData').outputs['View Distance'], 14, 45, 1, 0); c = g.vm('SCALE', c, scale=g.mixf(near, 1, g.mul(d, 2)))
            return g.emis(air(g, c), 1)
        m = mat('s_' + o.name, f); me.materials.clear(); me.materials.append(m)
G_ = im(O + ('/ground_s.jpg' if sm_ else '/ground.jpg')); PN = im(D + '/worlds/plain/pano.jpg')
def gr(g): x, y, z = g.sep(g.pos()); t = g.n('ShaderNodeTexImage', image=G_, extension='EXTEND', interpolation='Cubic'); g.put(t.inputs[0], g.com(g.add(g.m('DIVIDE', x, 320), .5), g.add(g.m('DIVIDE', y, 320), .5), 0)); return t.outputs[0]
def gr2(g):   # the sharp middle over the wide picture, fading over its last 3.5 m
    c = gr(g)
    if not PD: return c
    x, y, z = g.sep(g.pos()); t = g.n('ShaderNodeTexImage', image=PD, extension='EXTEND', interpolation='Cubic'); g.put(t.inputs[0], g.com(g.add(g.m('DIVIDE', x, 80), .5), g.add(g.m('DIVIDE', g.sub(y, 14), 80), .5), 0)); e = g.m('MAXIMUM', g.m('ABSOLUTE', x), g.m('ABSOLUTE', g.sub(y, 14))); return g.mix(g.mr(e, 36.5, 40, 1, 0), c, t.outputs[0])
def pan(g): P = g.vm('NORMALIZE', g.vm('SUBTRACT', g.pos(), (0, 0, 5))); x, y, z = g.sep(P); t = g.n('ShaderNodeTexImage', image=PN, extension='REPEAT', interpolation='Cubic'); lon = g.m('ARCTAN2', g.mul(x, -1), g.mul(y, -1)); g.put(t.inputs[0], g.com(g.add(.5, g.m('DIVIDE', lon, math.tau)), g.add(.5, g.m('DIVIDE', g.m('ARCSINE', z), math.pi)), 0)); return t.outputs[0]
def floor(g): P = g.pos(); r = g.vm('LENGTH', P); k = g.mr(r, 128, 158); return g.emis(g.mix(k, air(g, dec(g, gr2(g))), dec(g, pan(g))), 1)
fl = mesh('floor', [(math.sin(a) * 400, math.cos(a) * 400, 0) for a in np.linspace(0, math.tau, 97)[:-1]], [tuple(range(96))[::-1]], mat('floorm', floor), 'GROUND')
bpy.ops.mesh.primitive_uv_sphere_add(radius=400, segments=96, ring_count=48, location=(0, 0, 0)); dm = bpy.context.object; dm.name = 'dome'; dm.data.materials.append(mat('domem', lambda g: g.emis(dec(g, pan(g)), 1)))
for o in (dm, fl): o.visible_diffuse = o.visible_glossy = o.visible_shadow = o.visible_transmission = False
sd = J['sun']; d = Vector((sd['dir'][0], -sd['dir'][2], sd['dir'][1])); l = bpy.data.lights.new('SUN', 'SUN'); l.energy = sd['strength']; l.color = sd['color']; l.angle = .009; so = bpy.data.objects.new('SUN', l); s.collection.objects.link(so); so.rotation_euler = d.to_track_quat('Z', 'Y').to_euler()
hd = bpy.data.images.load(D + '/worlds/plain/light.hdr'); nt = s.world.node_tree; nt.nodes.clear(); g = Gr(nt); o = g.n('ShaderNodeOutputWorld'); t = g.n('ShaderNodeTexEnvironment', image=hd); x, y, z = g.sep(g.n('ShaderNodeTexCoord').outputs['Generated']); g.put(t.inputs[0], g.com(g.mul(y, -1), x, z)); b = g.n('ShaderNodeBackground'); g.put(b.inputs[0], t.outputs[0]); g.put(o.inputs[0], b.outputs[0])
if arg('props', 1):
    KP = {o.name: o for o in imp(O + '/props.glb') if o.type == 'MESH'}; print('NOTE props', len(KP), sum(sum(len(p.vertices) - 2 for p in o.data.polygons) for o in KP.values()), flush=True)
    for n, o in KP.items(): o.hide_render = True
    for q in L['props'] + [dict(k='drone', a=0, **v) for v in L['spots']['drones']]: o = bpy.data.objects.new('i', KP[q['k']].data); s.collection.objects.link(o); o.location = (q['x'], -q['z'], q.get('y', 0)); o.rotation_euler = (0, 0, q['a'])
if arg('boom', 0):   # every kind whole, and behind it the same thing pulled apart into its chunks
    x = -24.0
    for k_ in 'crate bigcrate barrel target drone cart block fence pole tank truck'.split():
        w_ = KP[k_].dimensions.x; x += w_ * .5 + 1.2; o = bpy.data.objects.new('i', KP[k_].data); s.collection.objects.link(o); o.location = (x, -8, 0)
        for n, q in KP.items():
            if n.startswith(k_ + '__'): o = bpy.data.objects.new('i', q.data); s.collection.objects.link(o); c = q.location; o.location = Vector((x + c.x * 1.7, -1.5 + c.y * 1.7, c.z * 1.35 + .1)); o.rotation_euler = q.rotation_euler
        x += w_ * .85 + 1.2
if arg('bots', 1):
    for nm, sp in (('rex', 'rex'), ('trike', 'trike'), ('flyer', 'flyer')):
        try:
            N = imp(D + '/dinos/%s_lite.glb' % nm); v = L['spots'][sp]; e = bpy.data.objects.new('bot', None); s.collection.objects.link(e); [setattr(o, 'parent', e) for o in N if o.parent is None]; e.location = (v['x'], -v['z'], 0); e.rotation_euler = (0, 0, v['a'])
            gm = flat('bot_' + nm, (.30, .30, .31), .35, .85); [(o.data.materials.clear(), o.data.materials.append(gm)) for o in N if o.type == 'MESH']
        except Exception as x: print('NOTE no bot', nm, x)
c = s.cycles; c.max_bounces = 3; c.diffuse_bounces = 1; c.glossy_bounces = 2; w = arg('w', 960); print('NOTE still triangles', tr)
VIEWS.update(boom1=((-14, -20, 5), (-13, -4, 1.2), 62), boom2=((10, -22, 7), (10, -4, 1.6), 62)); json.dump(dict(json.load(open(EXR + '/plain_state.json')), id='range', exposure=1.0), open(EXR + '/range_state.json', 'w'))
for v in arg('v', 'me,back').split(','): p, lk, f = VIEWS[v]; persp(p, lk, f); shoot(arg('tag', 'c') + '_' + v, w, w * 9 // 16 if v != 'down' else w, arg('spp', 24))
print('DONE')
