import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import w_nb, nearbake; from wl import *; from nearbake import *
reset(); C.id = 'nb'; w_nb.build(C); wrap_fog(); s = bpy.context.scene; fog(False); cam_obj()
def T(tag, O, **k):
    img = bpy.data.images.new(tag, 256, 256, float_buffer=True)
    for m in O.data.materials: 
        for q in m.node_tree.nodes: q.select = False
        n = m.node_tree.nodes.new('ShaderNodeTexImage'); n.image = img; n.select = True; m.node_tree.nodes.active = n
    only(O); r = bpy.ops.object.bake(type=k.pop('type', 'COMBINED'), **k); a = np.zeros(256 * 256 * 4, np.float32); img.pixels.foreach_get(a); print('NOTE', tag, r, a.reshape(-1, 4).mean(0), flush=True)
s.cycles.samples = 8; s.cycles.use_denoising = False
o = bpy.data.objects['tr']; T('orig_tr', o, margin=4); j = join([o], 'x'); T('joined_tr', j, margin=4); setuv(j.data, lambda u: u * .5); j.data.uv_layers.active = j.data.uv_layers['bk']; T('bkuv', j, margin=4); o.hide_render = True; T('hidden orig', j, margin=4)
s.cycles.use_adaptive_sampling = False; T('noadapt', j, margin=4); s.render.bake.view_from = 'ACTIVE_CAMERA'; T('cam', j, margin=4); T('target', j, margin=4, target='IMAGE_TEXTURES', use_clear=True); T('emit', j, type='EMIT'); T('normal', j, type='NORMAL')
