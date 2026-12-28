# near things -> near.glb with their light baked in (one texture for big things, corner colours for plants and small things)
from wl import *
import wl
def join(objs, name):
    bpy.ops.object.select_all(action='DESELECT'); cs = []
    dg = bpy.context.evaluated_depsgraph_get()
    for o in objs:
        me = bpy.data.meshes.new_from_object(o.evaluated_get(dg)); me.transform(o.matrix_world); c = bpy.data.objects.new(o.name + '_c', me); bpy.context.scene.collection.objects.link(c); cs.append(c); c.select_set(True)
    bpy.context.view_layer.objects.active = cs[0]
    if len(cs) > 1: bpy.ops.object.join()
    o = bpy.context.view_layer.objects.active; o.name = name; o.data.name = name; return o
def only(o): bpy.ops.object.select_all(action='DESELECT'); o.select_set(True); bpy.context.view_layer.objects.active = o
def setuv(me, fn):
    n = len(me.loops); u = np.zeros(n * 2, np.float32)
    if 'UV' in me.uv_layers: me.uv_layers['UV'].data.foreach_get('uv', u)
    b = me.uv_layers.new(name='bk'); b = me.uv_layers['bk']; b.data.foreach_set('uv', fn(u.reshape(-1, 2)).astype(np.float32).ravel())
def satur(a): k = getattr(C, 'sat', 1); l = (a @ np.array([.2126, .7152, .0722], np.float32))[..., None]; return np.maximum(l + (a - l) * k, 0)
def tries(O, img, a, SZ):
    s = bpy.context.scene; rgb = lambda a: float(a.reshape(-1, 4)[:, :3].mean())
    if rgb(a) > 0: return a
    print('NEAR empty bake, trying again', O.name, O.hide_render, [c.name for c in O.users_collection], len(O.data.polygons), [n.type for m in O.data.materials for n in m.node_tree.nodes if n == m.node_tree.nodes.active], flush=True)
    for tag, f in (('again', lambda: bpy.ops.object.bake(type='COMBINED', margin=12)), ('diffuse', lambda: bpy.ops.object.bake(type='DIFFUSE', margin=12)), ('normal', lambda: bpy.ops.object.bake(type='NORMAL', margin=12)), ('above', lambda: (setattr(s.render.bake, 'view_from', 'ABOVE_SURFACE'), bpy.ops.object.bake(type='COMBINED', margin=12))), ('nopersist', lambda: (setattr(s.render, 'use_persistent_data', False), bpy.ops.object.bake(type='COMBINED', margin=12))), ('cpu', lambda: (setattr(s.cycles, 'device', 'CPU'), bpy.ops.object.bake(type='COMBINED', margin=12)))):
        f(); img.pixels.foreach_get(a); print('NEAR try', tag, rgb(a), flush=True)
        if rgb(a) > 0 and tag != 'normal' and tag != 'diffuse': return a
    return a
def go():
    s = bpy.context.scene; J = json.load(open('%s/%s_state.json' % (EXR, C.id))); e = J['exposure']; fog(False); D = SITE + '/' + C.id; os.makedirs(D, exist_ok=True); t0 = time.time(); N = [o for o in coll('NEAR').all_objects if o.type == 'MESH']; c = cam_obj(); c.data.type = 'PERSP'; c.location = (0, 0, 3); s.render.bake.view_from = 'ACTIVE_CAMERA'; s.cycles.use_denoising = False; s.cycles.use_adaptive_sampling = False; out = []; SZ = getattr(C, 'near_size', 2048)
    tx = [o for o in N if not o.get('vc')]; vc = [o for o in N if o.get('vc')]
    if tx:
        parts = []; free = [o for o in tx if not o.get('rect')]
        for o in [q for q in tx if q.get('rect')]:
            x0, y0, x1, y1 = o['rect']; p = .004; j = join([o], o.name); setuv(j.data, lambda u: np.stack([x0 + p + (x1 - x0 - 2 * p) * np.clip(u[:, 0], 0, 1), y0 + p + (y1 - y0 - 2 * p) * np.clip(u[:, 1], 0, 1)], 1)); parts.append(j)
        if free:
            j = join(free, 'free'); setuv(j.data, lambda u: u); j.data.uv_layers.active = j.data.uv_layers['bk']; only(j); bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT'); bpy.ops.uv.smart_project(angle_limit=math.radians(66), island_margin=.006, scale_to_bounds=False); bpy.ops.uv.pack_islands(margin=.006); bpy.ops.object.mode_set(mode='OBJECT')
            x0, y0, x1, y1 = getattr(C, 'free_rect', (.80, .55, 1, 1)); L = j.data.uv_layers['bk'].data; u = np.zeros(len(L) * 2, np.float32); L.foreach_get('uv', u); u = u.reshape(-1, 2); L.foreach_set('uv', np.stack([x0 + .003 + (x1 - x0 - .006) * u[:, 0], y0 + .003 + (y1 - y0 - .006) * u[:, 1]], 1).astype(np.float32).ravel()); parts.append(j)
        for p in parts: 
            for l in [l for l in p.data.uv_layers if l.name != 'bk']:
                if l.name != 'UV': p.data.uv_layers.remove(l)
        O = parts[0]
        if len(parts) > 1: bpy.ops.object.select_all(action='DESELECT'); [p.select_set(True) for p in parts]; bpy.context.view_layer.objects.active = O; bpy.ops.object.join()
        [O.data.uv_layers.remove(O.data.uv_layers[q]) for q in [l.name for l in O.data.uv_layers if l.name != 'bk']]; O.data.uv_layers.active = O.data.uv_layers['bk']; O.data.uv_layers['bk'].active_render = True
        only(O); bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT'); bpy.ops.mesh.normals_make_consistent(inside=False); bpy.ops.object.mode_set(mode='OBJECT')
        img = bpy.data.images.new('bk', SZ, SZ, float_buffer=True)
        for m in O.data.materials: [setattr(q, 'select', False) for q in m.node_tree.nodes]; n = m.node_tree.nodes.new('ShaderNodeTexImage'); n.image = img; n.select = True; m.node_tree.nodes.active = n
        for o in tx: o.hide_render = True
        u_ = np.zeros(len(O.data.loops) * 2, np.float32); O.data.uv_layers['bk'].data.foreach_get('uv', u_); print('NEAR uv', u_.min(), u_.max(), u_.std(), O.data.uv_layers.active.name, O.visible_get(), flush=True)
        only(O); s.cycles.samples = getattr(C, 'near_spp', 160); bpy.ops.object.bake(type='COMBINED', target='IMAGE_TEXTURES', margin=12, use_clear=True); a = np.zeros(SZ * SZ * 4, np.float32); img.pixels.foreach_get(a); a = tries(O, img, a, SZ); print('NEAR tex mean', a.mean(), a.max(), [m.name for m in O.data.materials], [u.name for u in O.data.uv_layers], flush=True); a = satur(a.reshape(SZ, SZ, 4)[::-1, :, :3] * e); np.save('%s/%s_near.npy' % (EXR, C.id), a)
        q = (np.clip(a, 0, M) / M) ** (1 / G); q = np.clip(q * 255 + np.random.default_rng(1).random(q.shape) , 0, 255).astype(np.uint8); jp = '%s/%s_near.jpg' % (EXR, C.id); w = oiio.ImageOutput.create(jp); sp = oiio.ImageSpec(SZ, SZ, 3, 'uint8'); sp.attribute('CompressionQuality', getattr(C, 'near_q', 80)); w.open(jp, sp); w.write_image(q); w.close()
        m = bpy.data.materials.new('near_tex'); m.use_nodes = True; b = m.node_tree.nodes['Principled BSDF']; ti = m.node_tree.nodes.new('ShaderNodeTexImage'); ti.image = bpy.data.images.load(jp); m.node_tree.links.new(ti.outputs[0], b.inputs['Base Color']); m.use_backface_culling = False; O.data.materials.clear(); O.data.materials.append(m)
        if 'UV' in O.data.uv_layers: O.data.uv_layers.remove(O.data.uv_layers['UV'])
        for a_ in [x.name for x in O.data.attributes if x.name in ('r',)]: O.data.attributes.remove(O.data.attributes[a_])
        O.name = 'near_tex'; O.hide_render = False; out.append(O)
    if vc:
        O = join(vc, 'near_vc'); at = O.data.color_attributes.new('Col', 'FLOAT_COLOR', 'POINT'); O.data.color_attributes.active_color = at
        for o in vc: o.hide_render = True
        only(O); s.cycles.samples = 4; bpy.ops.object.bake(type='COMBINED', target='VERTEX_COLORS'); s.cycles.samples = getattr(C, 'near_spp', 160); bpy.ops.object.bake(type='COMBINED', target='VERTEX_COLORS'); at = O.data.color_attributes['Col']; n = len(O.data.vertices); a = np.zeros(n * 4, np.float32); at.data.foreach_get('color', a); a = a.reshape(-1, 4); a[:, :3] = (np.clip(satur(a[:, :3] * e), 0, M) / M) ** (1 / G); a[:, 3] = 1; at.data.foreach_set('color', a.ravel()); print('NEAR vc mean', a[:, :3].mean(0).round(3))
        m = bpy.data.materials.new('near_vc'); m.use_nodes = True; b = m.node_tree.nodes['Principled BSDF']; ca = m.node_tree.nodes.new('ShaderNodeVertexColor'); ca.layer_name = 'Col'; m.node_tree.links.new(ca.outputs[0], b.inputs['Base Color']); m.use_backface_culling = False; O.data.materials.clear(); O.data.materials.append(m)
        for l in list(O.data.uv_layers): O.data.uv_layers.remove(l)
        for a_ in [x.name for x in O.data.attributes if x.name in ('r', 'sharp_face')]: O.data.attributes.remove(O.data.attributes[a_])
        out.append(O)
    tris = sum(sum(len(p.vertices) - 2 for p in o.data.polygons) for o in out); bpy.ops.object.select_all(action='DESELECT'); [o.select_set(True) for o in out]; p = D + '/near.glb'
    bpy.ops.export_scene.gltf(filepath=p, export_format='GLB', use_selection=True, export_yup=True, export_apply=False, export_normals=False, export_tangents=False, export_vertex_color='MATERIAL', export_image_format='AUTO', export_draco_mesh_compression_enable=True, export_draco_mesh_compression_level=7, export_draco_position_quantization=13, export_draco_color_quantization=8, export_draco_texcoord_quantization=12, export_animations=False)
    print('NEAR tris', tris, 'KB', os.path.getsize(p) // 1024, '%.0fs' % (time.time() - t0), flush=True)
