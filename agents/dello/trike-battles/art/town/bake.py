# light onto pictures, one per building and three for the open. blender ... --python bake.py -- b=garage,bank spp=64   (o_street, o_rail, o_rock, plants are names too)
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rocks import *; import wl, dn, shutil
SZ = arg('size', 2048)
def scene(names, lite=1, need=None):
    """builds the whole town (everything throws light and shadow on everything). Returns {name: kit}"""
    t = time.time(); reset(); C.id = 'tw'; C.pad = 0; sky_(C); M_ = mats(); ground(C); K_ = {}; gm, gm2, tw, lm = deadleaf()
    for b in Y.IDS: K_['b_' + b] = building(b, M_, SZ)
    K_['o_street'] = street(M_, SZ); K_['o_rail'] = railyard(M_, SZ); K_['o_rock'] = rocks(M_, SZ)
    for n, k in K_.items():
        (n in names) and pack2(k); names == 'all' and places(k); bk = names == 'all' or n in names; o = k.out('NEAR', lambda p: p['g'] != 'c', n, bk=bk)
        if any(p['g'] == 'c' for p in k.P) and bk: q = k.out('AUX', lambda p: p['g'] == 'c', n + '_c'); [setattr(q, a, False) for a in ('visible_camera', 'visible_diffuse', 'visible_glossy', 'visible_transmission', 'visible_shadow', 'visible_volume_scatter')]
    if 'o_rock' in names or names == 'all': weld(bpy.data.objects['o_rock'])
    P_ = plants(gm, lm, tw, K_['o_rock'].H); [b.obj('o_' + n, [gm, lm, tw], 'NEAR') for n, b in P_.items()]; lights(); wrap_fog(); print('BUILT %.0fs' % (time.time() - t), 'plants', sum(sum(len(p.vertices) - 2 for p in o.data.polygons) for o in bpy.data.objects if o.name.startswith('o_plants')), {n: ''.join(' %s %d/%d' % (g, ntri([p for p in k.P if p['g'] == g]), ntri([p for p in k.P if p['g'] == g], 1)) for g in sorted({p['g'] for p in k.P} - {'c'})) + (' px/m %.0f' % k.den if hasattr(k, 'den') else '') for n, k in K_.items()}, flush=True); return K_
def places(k):
    """the same places on the picture as in the bake that made the light"""
    f = '%s/pk_%s.npz' % (EXR, k.name)
    if not os.path.exists(f): print('NOTE no saved places for', k.name); k.pack(); return
    z = np.load(f); K0, N0, B0 = z['key'].tolist(), z['n'], z['bk']; o = np.concatenate([[0], np.cumsum(N0)]); D = {}; [D.setdefault(q, []).append(i) for i, q in enumerate(K0)]; bad = 0
    for p in k.P:
        q = D.get(ckey(p)); i = (q.pop(0) if len(q) > 1 else q[0]) if q else None
        if i is None or N0[i] != len(p['V']): p['BK'] = np.zeros((len(p['V']), 2)); p['lost'] = 1; bad += 1
        else: p['BK'] = B0[o[i]:o[i + 1]]
    k.P = [p for p in k.P if not p.get('lost')]; bad and print('NOTE', k.name, bad, 'charts have no light: baked before the last change', flush=True)
def weld(o):
    import bmesh
    bm = bmesh.new(); bm.from_mesh(o.data); bmesh.ops.remove_doubles(bm, verts=bm.verts[:], dist=.0008); bm.to_mesh(o.data); bm.free(); o.data.update(); only(o); bpy.ops.object.shade_smooth_by_angle(angle=math.radians(27))
def only(o): bpy.ops.object.select_all(action='DESELECT'); o.select_set(True); bpy.context.view_layer.objects.active = o
def cyc(): s = bpy.context.scene; fog(False); c = cam_obj(); c.data.type = 'PERSP'; c.location = (0, 0, 60); s.render.bake.view_from = 'ABOVE_SURFACE'; q = s.cycles; q.use_denoising = False; q.use_adaptive_sampling = False; q.sample_clamp_direct = 6; q.sample_clamp_indirect = 3; q.max_bounces = 7; q.diffuse_bounces = 5; q.glossy_bounces = 2; return s
def bakeimg(O, img, kind, clear=True):
    O.data.uv_layers.active = O.data.uv_layers['bk']
    for m in O.data.materials: nt = m.node_tree; [setattr(q, 'select', False) for q in nt.nodes]; n = nt.nodes.get('BAKEIMG') or nt.nodes.new('ShaderNodeTexImage'); n.name = 'BAKEIMG'; n.image = img; n.select = True; nt.nodes.active = n
    only(O); a = np.zeros(SZ * SZ * 4, np.float32); kw = dict(type='COMBINED') if kind == 'light' else dict(type='DIFFUSE', pass_filter={'COLOR'}); bpy.ops.object.bake(target='IMAGE_TEXTURES', margin=6, use_clear=clear, **kw); img.pixels.foreach_get(a); return a.reshape(SZ, SZ, 4)[::-1, :, :3].copy()
def seen(k, a):
    """how bright each chart got at its brightest, and where it sits"""
    m = a.max(2); mx = []
    for p in k.P: u = p['BK'] * SZ; x0, y0 = np.floor(u.min(0)).astype(int); x1, y1 = np.ceil(u.max(0)).astype(int) + 1; q = m[max(SZ - y1, 0):SZ - y0 + 1, max(x0, 0):x1]; mx.append(float(np.percentile(q, 95)) if q.size else 0.)
    key = np.array([ckey(p) for p in k.P], np.int64); f = '%s/vis_%s.npz' % (EXR, k.name); old = dict(zip(*[np.load(f)[q].tolist() for q in ('key', 'mx')])) if os.path.exists(f) else {}; old.update(zip(key.tolist(), mx)); np.savez(f, key=np.array(list(old), np.int64), mx=np.array(list(old.values()), np.float32)); np.savez('%s/pk_%s.npz' % (EXR, k.name), key=key, n=np.array([len(p['V']) for p in k.P]), bk=np.concatenate([p['BK'] for p in k.P]).astype(np.float32))
def bake(names, spp, K_):
    s = cyc()
    for n in names:
        t = time.time()
        if n == 'plants':
            for O in [o for o in bpy.data.objects if o.name.startswith('o_plants')]:
                me = O.data; at = me.color_attributes.new('Col', 'FLOAT_COLOR', 'POINT'); me.color_attributes.active_color = at; only(O); s.cycles.samples = spp; bpy.ops.object.bake(type='COMBINED', target='VERTEX_COLORS'); at = me.color_attributes['Col']; a = np.zeros(len(me.vertices) * 4, np.float32); at.data.foreach_get('color', a); np.save('%s/t_%s.npy' % (EXR, O.name.replace('+', 'x')), a.reshape(-1, 4)[:, :3] * EXPO)
            print('BAKE plants %.0fs' % (time.time() - t), flush=True); continue
        O = bpy.data.objects[n]; img = bpy.data.images.new('bk_' + n, SZ, SZ, float_buffer=True); s.cycles.samples = spp; a = bakeimg(O, img, 'light')
        if a.mean() <= 0: print('BAKE empty, again', n, flush=True); a = bakeimg(O, img, 'light')
        seen(K_[n], a)
        if arg('visonly', 0): print('BAKE seen', n, '%.0fs' % (time.time() - t), flush=True); bpy.data.images.remove(img); continue
        s.cycles.samples = 8; al = bakeimg(O, img, 'col'); t2 = time.time(); a = np.maximum(dn.denoise(np.minimum(fill(a, .012) if n == 'o_rock' else a, 60), al), 0) * EXPO; q = bpy.data.objects.get(n + '_c')
        if q: c = bakeimg(q, img, 'col'); m = c.max(2) > 1e-4; a[m] = c[m] * .95
        np.save('%s/t_%s.npy' % (EXR, n), a.astype(np.float16)); np.save('%s/al_%s.npy' % (EXR, n), al.astype(np.float16)) if arg('al', 0) else None; print('BAKE', n, spp, '%.0fs' % (time.time() - t), 'mean %.3f' % a[a.max(2) > 0].mean(), flush=True); bpy.data.images.remove(img)
def fill(a, th=4e-3):
    w = (a.max(2) > th).astype(np.float32); L = [(a * w[..., None], w)]
    while L[-1][1].shape[0] > 1: c, v = L[-1]; n = v.shape[0] // 2; c = c.reshape(n, 2, n, 2, 3).sum((1, 3)); v = v.reshape(n, 2, n, 2).sum((1, 3)); k = np.minimum(v, 1) / np.maximum(v, 1e-6); L.append((c * k[..., None], v * k))
    o = L[-1][0] / np.maximum(L[-1][1], 1e-6)[..., None]
    for c, v in L[-2::-1]: o = np.repeat(np.repeat(o, 2, 0), 2, 1); o = np.where(v[..., None] > 0, c / np.maximum(v, 1e-6)[..., None] * np.minimum(v, 1)[..., None] + o * (1 - np.minimum(v, 1))[..., None], o)
    return o
if __name__ == '__main__':
    t = time.time(); N = arg('b', 'all').split(','); N = ['b_' + n if n in Y.IDS else n for n in (N if N != ['all'] else Y.IDS + ['o_street', 'o_rail', 'o_rock'])]; K_ = scene(N); bake(N, arg('spp', 64), K_); print('DONE %.0fs' % (time.time() - t), flush=True)
