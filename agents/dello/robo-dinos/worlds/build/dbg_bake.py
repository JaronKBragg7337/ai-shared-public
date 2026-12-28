import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from wl import *; reset(); C.id = 'dbg'; world(lambda g, d, D: g.com(.5, .6, .8)); s = bpy.context.scene
m = flat('m', (.5, .3, .2)); o = mesh('p', [(-1, -1, 0), (1, -1, 0), (1, 1, 0), (-1, 1, 0)], [(0, 1, 2, 3)], m, 'NEAR', uv=[(0, 0), (1, 0), (1, 1), (0, 1)]); bpy.context.view_layer.objects.active = o; o.select_set(True)
def t(name, fl, persist, den, view):
    s.render.use_persistent_data = persist; s.cycles.use_denoising = den; s.render.bake.view_from = view; s.cycles.samples = 16; img = bpy.data.images.new(name, 64, 64, float_buffer=fl); n = m.node_tree.nodes.new('ShaderNodeTexImage'); n.image = img
    for q in m.node_tree.nodes: q.select = False
    n.select = True; m.node_tree.nodes.active = n; r = bpy.ops.object.bake(type='COMBINED', margin=4, use_clear=True); a = np.zeros(64 * 64 * 4, np.float32); img.pixels.foreach_get(a); print('NOTE', name, r, a.reshape(-1, 4).mean(0), flush=True)
cam_obj()
for i, (f, p, d, v) in enumerate(((1, 0, 0, 'ABOVE_SURFACE'), (0, 0, 0, 'ABOVE_SURFACE'), (1, 1, 0, 'ABOVE_SURFACE'), (1, 0, 1, 'ABOVE_SURFACE'), (1, 0, 0, 'ACTIVE_CAMERA'))): t('t%d' % i, bool(f), bool(p), bool(d), v)
s.render.bake.target = 'IMAGE_TEXTURES'; print('NOTE target', s.render.bake.target); t('after', True, False, False, 'ABOVE_SURFACE'); s.cycles.device = 'CPU'; t('cpu', True, False, False, 'ABOVE_SURFACE')
