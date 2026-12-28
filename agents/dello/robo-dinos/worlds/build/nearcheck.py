# reads near.glb back in and draws it the way the page does (unlit, decoded, fogged), for the mock. blender ... --python nearcheck.py -- id=jungle az=205,25
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from wl import *
ID = arg('id'); reset(); D = SITE + '/' + ID; J = json.load(open(D + '/world.json')); s = bpy.context.scene; bpy.ops.import_scene.gltf(filepath=D + '/near.glb'); hz = J['haze']; tr = 0
for o in bpy.data.objects:
    if o.type != 'MESH': continue
    me = o.data; tr += sum(len(p.vertices) - 2 for p in me.polygons); ims = [n.image for m in me.materials for n in m.node_tree.nodes if n.type == 'TEX_IMAGE' and n.image]; ca = [a.name for a in me.color_attributes]; print('NOTE', o.name, len(me.polygons), 'image', [(i.name, tuple(i.size)) for i in ims], 'colours', ca, 'box', [tuple(round(v, 1) for v in c) for c in (o.matrix_world @ Vector(o.bound_box[0]), o.matrix_world @ Vector(o.bound_box[6]))])
    def f(g):
        if ims: ims[0].colorspace_settings.name = 'Non-Color'; c = g.n('ShaderNodeTexImage', image=ims[0]).outputs[0]
        else: c = g.attr(ca[0], 'Color')
        x, y, z = g.sep(c); c = g.com(*[g.mul(g.m('POWER', v, 2.4), 8) for v in (x, y, z)]); d = g.n('ShaderNodeCameraData').outputs['View Distance']; k = g.sub(1, g.m('EXPONENT', g.mul(d, -hz['density']))); 
        if 'ring' in hz:
            R_ = np.array(hz['ring'], np.float32); im = bpy.data.images.new('ring', len(R_), 1, float_buffer=True); im.colorspace_settings.name = 'Non-Color'; px = np.ones((len(R_), 4), np.float32); px[:, :3] = R_; im.pixels.foreach_set(px.ravel()); im.pack(); i_, j_, k_ = g.sep(g.n('ShaderNodeNewGeometry').outputs['Incoming']); a_ = g.m('ARCTAN2', i_, j_); u_ = g.add(g.m('FRACT', g.m('DIVIDE', a_, math.tau)), .5 / len(R_)); t = g.n('ShaderNodeTexImage', image=im, extension='REPEAT'); g.put(t.inputs[0], g.com(u_, .5, 0)); return g.emis(g.mix(k, c, t.outputs[0]), 1)
        return g.emis(g.mix(k, c, tuple(hz['color'])), 1)
    m = mat('n_' + o.name, f); me.materials.clear(); me.materials.append(m)
hold = bpy.data.materials.new('hold'); hold.use_nodes = True; hold.node_tree.nodes.clear(); gh = Gr(hold.node_tree); oh = gh.n('ShaderNodeOutputMaterial'); gh.put(oh.inputs[0], gh.n('ShaderNodeHoldout').outputs[0]); mesh('hold', [(math.sin(a) * 29, math.cos(a) * 29, 0) for a in np.linspace(0, 6.2832, 65)[:-1]], [tuple(range(64))], hold, 'AUX'); print('NOTE triangles', tr); s.render.film_transparent = True; s.render.image_settings.color_mode = 'RGBA'; s.cycles.use_denoising = False; s.world.node_tree.nodes.clear(); s.cycles.use_adaptive_sampling = False
for a in arg('az', '205,160,25,300').split(','):
    az = math.radians(float(a)); persp((math.sin(az) * arg('dist', 16.0), math.cos(az) * arg('dist', 16.0), arg('z', 1.7)), (0, 0, 2.9)); s.render.resolution_x = 1170; s.render.resolution_y = 700; s.cycles.samples = 16; p = '%s/%s_nc%s.exr' % (EXR, ID, a); s.render.filepath = p; bpy.ops.render.render(write_still=True); i = oiio.ImageInput.open(p); b = np.asarray(i.read_image(0, 0, 0, 4, 'float'), np.float32); i.close(); np.save(p[:-4] + '.npy', b); os.remove(p)
