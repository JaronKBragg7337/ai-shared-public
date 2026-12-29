# the yard's still things -> still.glb and still_s.glb with their light painted on
from wl import *
import wl
OUT = ROOT + '/test/range_next'   # finished sets are copied to the site folder in one go (rg_hand.sh)
def only(o): bpy.ops.object.select_all(action='DESELECT'); o.select_set(True); bpy.context.view_layer.objects.active = o
def enc(a): q = (np.clip(a, 0, M) / M) ** (1 / G) * 255; return np.clip(np.floor(q + np.random.default_rng(1).random(q.shape, np.float32)), 0, 255).astype(np.uint8)
def jpg(p, a, q): w = oiio.ImageOutput.create(p); sp = oiio.ImageSpec(a.shape[1], a.shape[0], 3, 'uint8'); sp.attribute('CompressionQuality', q); sp.attribute('jpeg:subsampling', '4:4:4'); w.open(p, sp); w.write_image(np.ascontiguousarray(a)); w.close()
def bake_tex(names, SZ, spp):
    s = bpy.context.scene; e = json.load(open(EXR + '/plain_state.json'))['exposure']; fog(False); c = cam_obj(); c.data.type = 'PERSP'; c.location = (0, 0, 3); b = s.render.bake; b.view_from = 'ACTIVE_CAMERA'; s.cycles.use_denoising = False; s.cycles.use_adaptive_sampling = False; s.cycles.sample_clamp_direct = 6; s.cycles.sample_clamp_indirect = 3
    for o in list(coll('FAR').all_objects) + [o for o in coll('GROUND').all_objects if not o.name.startswith('ground')]: o.hide_render = True
    for nm in names:
        t = time.time(); O = bpy.data.objects[nm]; O.data.uv_layers.active = O.data.uv_layers['bk']; img = bpy.data.images.new('bk_' + nm, SZ, SZ, float_buffer=True)
        for m in O.data.materials:
            nt = m.node_tree; [setattr(q, 'select', False) for q in nt.nodes]; n = nt.nodes.get('BAKEIMG') or nt.nodes.new('ShaderNodeTexImage'); n.name = 'BAKEIMG'; n.image = img; n.select = True; nt.nodes.active = n
        only(O); s.cycles.samples = int(spp * (3 if nm == 'hall' else 2.4 if nm == 'gear' else 1)); a = np.zeros(SZ * SZ * 4, np.float32)
        for k in range(3):
            bpy.ops.object.bake(type='COMBINED', target='IMAGE_TEXTURES', margin=8, use_clear=True); img.pixels.foreach_get(a)
            if a.reshape(-1, 4)[:, :3].mean() > 0: break
            print('BAKE empty, again', nm, flush=True)
        a = a.reshape(SZ, SZ, 4)[::-1, :, :3].copy(); s.cycles.samples = 6; bpy.ops.object.bake(type='DIFFUSE', pass_filter={'COLOR'}, target='IMAGE_TEXTURES', margin=8, use_clear=True); al = np.zeros(SZ * SZ * 4, np.float32); img.pixels.foreach_get(al); al = al.reshape(SZ, SZ, 4)[::-1, :, :3].copy(); t2 = time.time(); import rg_dn; a = np.maximum(rg_dn.denoise(np.minimum(fill(a, .012) if nm == 'rock' else a, 60), al), 0) * e; print('BAKE grain out %.0fs' % (time.time() - t2), flush=True); np.save('%s/range_t_%s.npy' % (EXR, nm), a.astype(np.float16)); print('BAKE', nm, SZ, spp, '%.0fs' % (time.time() - t), 'mean %.3f' % a.mean(), flush=True); bpy.data.images.remove(img)
def bake_vc(spp):
    s = bpy.context.scene; e = json.load(open(EXR + '/plain_state.json'))['exposure']; t = time.time(); O = bpy.data.objects['plants']; me = O.data; at = me.color_attributes.new('Col', 'FLOAT_COLOR', 'POINT'); me.color_attributes.active_color = at; only(O); s.cycles.samples = 4; bpy.ops.object.bake(type='COMBINED', target='VERTEX_COLORS'); s.cycles.samples = spp; bpy.ops.object.bake(type='COMBINED', target='VERTEX_COLORS'); at = me.color_attributes['Col']; a = np.zeros(len(me.vertices) * 4, np.float32); at.data.foreach_get('color', a); a = a.reshape(-1, 4)[:, :3] * e; np.save(EXR + '/range_t_plants.npy', a); print('BAKE plants %.0fs' % (time.time() - t), a.mean(0).round(3), flush=True)

def clean(a, rounds=1):
    """takes single bright or dark specks out without blurring edges"""
    for _ in range(rounds):
        p = np.pad(a, ((1, 1), (1, 1), (0, 0)), 'edge'); n = np.stack([p[1 + dy:p.shape[0] - 1 + dy, 1 + dx:p.shape[1] - 1 + dx] for dy in (-1, 0, 1) for dx in (-1, 0, 1) if dx or dy]); n.sort(0); a = np.clip(a, n[1] * .97, n[6] * 1.03)
    return a
def fill(a, th=4e-3):
    """empty places between the pieces take the colour of their neighbours, so far-off (shrunken) copies of the picture don't get dark seams"""
    w = (a.max(2) > th).astype(np.float32); L = [(a * w[..., None], w)]
    while L[-1][1].shape[0] > 1:
        c, v = L[-1]; n = v.shape[0] // 2; c = c.reshape(n, 2, n, 2, 3).sum((1, 3)); v = v.reshape(n, 2, n, 2).sum((1, 3)); k = np.minimum(v, 1) / np.maximum(v, 1e-6); L.append((c * k[..., None], v * k))
    o = L[-1][0] / np.maximum(L[-1][1], 1e-6)[..., None]
    for c, v in L[-2::-1]: o = np.repeat(np.repeat(o, 2, 0), 2, 1); o = np.where(v[..., None] > 0, c / np.maximum(v, 1e-6)[..., None] * np.minimum(v, 1)[..., None] + o * (1 - np.minimum(v, 1))[..., None], o)
    return o
def export(names=('hall', 'gear', 'yard', 'rock'), qs=(90, 86)):
    """writes both files from the saved light. Works in any session where the yard has been built"""
    os.makedirs(OUT, exist_ok=True); pl = np.load(EXR + '/range_t_plants.npy')
    for tag, div, ql in (('still', 1, qs[0]), ('still_s', 2, qs[1])):
        obs = []
        for nm in names:
            a = np.load('%s/range_t_%s.npy' % (EXR, nm)).astype(np.float32); a = fill(a, .07 if nm == 'rock' else 4e-3)

            if div == 2: h = a.shape[0] // 2; a = a.reshape(h, 2, h, 2, 3).mean((1, 3))
            jp = '%s/%s_%s.jpg' % (EXR, tag, nm); jpg(jp, enc(a), ql); src = bpy.data.objects[nm]; me = src.data.copy(); o = bpy.data.objects.new(nm, me); bpy.context.scene.collection.objects.link(o); src.name = nm + '_src'; o.name = nm
            m = bpy.data.materials.new('still_' + nm); m.use_nodes = True; b = m.node_tree.nodes['Principled BSDF']; ti = m.node_tree.nodes.new('ShaderNodeTexImage'); ti.image = bpy.data.images.load(jp); m.node_tree.links.new(ti.outputs[0], b.inputs['Base Color']); m.use_backface_culling = False; me.materials.clear(); me.materials.append(m); me.polygons.foreach_set('material_index', np.zeros(len(me.polygons), np.int32)); me.uv_layers.remove(me.uv_layers['UV']); [me.attributes.remove(me.attributes[x]) for x in ('loc', 'col', 'r') if x in me.attributes]; obs.append((o, src, nm))
        src = bpy.data.objects['plants']; me = src.data.copy(); o = bpy.data.objects.new('plants', me); bpy.context.scene.collection.objects.link(o); src.name = 'plants_src'; o.name = 'plants'; at = me.color_attributes.get('Col') or me.color_attributes.new('Col', 'FLOAT_COLOR', 'POINT'); c = np.ones((len(pl), 4), np.float32); c[:, :3] = (np.clip(pl, 0, M) / M) ** (1 / G); at.data.foreach_set('color', c.ravel()); me.color_attributes.active_color = at
        m = bpy.data.materials.new('still_plants'); m.use_nodes = True; b = m.node_tree.nodes['Principled BSDF']; ca = m.node_tree.nodes.new('ShaderNodeVertexColor'); ca.layer_name = 'Col'; m.node_tree.links.new(ca.outputs[0], b.inputs['Base Color']); m.use_backface_culling = False; me.materials.clear(); me.materials.append(m); me.polygons.foreach_set('material_index', np.zeros(len(me.polygons), np.int32)); [me.uv_layers.remove(l) for l in list(me.uv_layers)]; [me.attributes.remove(me.attributes[x]) for x in ('r', 'sharp_face') if x in me.attributes]; obs.append((o, src, 'plants'))
        bpy.ops.object.select_all(action='DESELECT'); [o.select_set(True) for o, _, _ in obs]; bpy.context.view_layer.objects.active = obs[0][0]; tris = {n: sum(len(p.vertices) - 2 for p in o.data.polygons) for o, _, n in obs}; p = '%s/%s.glb' % (OUT, tag)
        bpy.ops.export_scene.gltf(filepath=p, export_format='GLB', use_selection=True, export_yup=True, export_apply=False, export_normals=False, export_tangents=False, export_vertex_color='MATERIAL', export_image_format='AUTO', export_draco_mesh_compression_enable=True, export_draco_mesh_compression_level=7, export_draco_position_quantization=16, export_draco_color_quantization=8, export_draco_texcoord_quantization=14, export_animations=False)
        print('BAKE wrote', p, 'KB', os.path.getsize(p) // 1024, 'tris', sum(tris.values()), tris, flush=True)
        for o, s_, n in obs: bpy.data.objects.remove(o); s_.name = n
def go(SZ, spp, names=('hall', 'gear', 'yard', 'rock')):
    pick = arg('only', ''); bake_tex([n for n in names if not pick or n in pick.split(',')], SZ, spp)
    if not pick or 'plants' in pick: bake_vc(spp)
    if arg('export', 1) and all(os.path.exists('%s/range_t_%s.npy' % (EXR, n)) for n in names): export()
