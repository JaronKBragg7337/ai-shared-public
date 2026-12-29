# takes the grain out of a baked light picture with Blender's own denoiser, run as a picture step (compositor). Guided by the plain colour of the surfaces so ribs, rust and letters stay sharp
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from wl import *
def _img(nm, a):
    h, w = a.shape[:2]; i = bpy.data.images.new(nm, w, h, float_buffer=True, alpha=False); i.colorspace_settings.name = 'Non-Color'; b = np.ones((h, w, 4), np.float32); b[..., :3] = a[::-1]; i.pixels.foreach_set(b.ravel()); i.update(); i.pack(); return i
def denoise(a, alb=None):
    h, w = a.shape[:2]; old = bpy.context.window.scene if bpy.context.window else bpy.context.scene; s = bpy.data.scenes.new('DN'); s.render.engine = 'BLENDER_WORKBENCH' if True else 'CYCLES'; s.render.resolution_x = w; s.render.resolution_y = h; s.render.resolution_percentage = 100; s.view_settings.view_transform = 'Raw'; s.render.image_settings.file_format = 'OPEN_EXR'; s.render.image_settings.color_mode = 'RGB'; s.render.image_settings.color_depth = '32'
    c = bpy.data.objects.new('DNc', bpy.data.cameras.new('DNc')); s.collection.objects.link(c); s.camera = c; t = bpy.data.node_groups.new('DN', 'CompositorNodeTree'); t.interface.new_socket('Image', in_out='OUTPUT', socket_type='NodeSocketColor'); s.compositing_node_group = t; s.render.use_compositing = True; N, L = t.nodes, t.links; o = N.new('NodeGroupOutput'); d = N.new('CompositorNodeDenoise'); i1 = _img('dn_a', a); n1 = N.new('CompositorNodeImage'); n1.image = i1; L.new(n1.outputs[0], d.inputs['Image']); ims = [i1]
    if alb is not None: i2 = _img('dn_b', np.clip(alb, 0, 1)); n2 = N.new('CompositorNodeImage'); n2.image = i2; L.new(n2.outputs[0], d.inputs['Albedo']); ims.append(i2)
    for k, v in (('HDR', True),):
        if k in d.inputs: d.inputs[k].default_value = v
        elif hasattr(d, 'use_hdr'): d.use_hdr = v
    L.new(d.outputs[0], o.inputs[0]); p = EXR + '/range_dn.exr'; s.render.filepath = p; bpy.ops.render.render(write_still=True, scene=s.name); r = readexr(p); os.remove(p); bpy.data.scenes.remove(s); [bpy.data.images.remove(i) for i in ims]; bpy.data.node_groups.remove(t); return r
if __name__ == '__main__':
    a = np.load(EXR + '/range_t_hall.npy').astype(np.float32)[1100:1900, 0:800]; a = a[:800, :800]; t = time.time(); r = denoise(a); print('NOTE dn', r.shape, a.mean(), r.mean(), '%.0fs' % (time.time() - t)); np.save(EXR + '/range_dn_test.npy', np.concatenate([a, r], 1))
