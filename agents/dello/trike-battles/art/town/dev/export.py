# town.glb and town_s.glb from the saved light (exr/t_*.npy) and the kit's own charts. blender ... --python export.py -- [set=next]
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bake import *; import bmesh
ND = ROOT + '/' + arg('set', 'next'); os.makedirs(ND, exist_ok=True)
def enc(a, d=.7): q = (np.clip(a, 0, M) / M) ** (1 / G) * 255; return np.clip(np.floor(q + .5 + (np.random.default_rng(1).random(q.shape, np.float32) - .5) * d), 0, 255).astype(np.uint8)
def jpg(p, a, q): w = oiio.ImageOutput.create(p); sp = oiio.ImageSpec(a.shape[1], a.shape[0], 3, 'uint8'); sp.attribute('CompressionQuality', q); sp.attribute('jpeg:subsampling', '4:4:4'); w.open(p, sp); w.write_image(np.ascontiguousarray(a)); w.close()
def quadmesh(P, lod):
    """charts as they are -> verts, faces, uv per corner"""
    V, F, U, o = [], [], [], 0
    for p in P:
        if lod and p['lod']: continue
        if lod: p = thinner(p)
        V.append(p['V']); U.append(p['BK']); F += [tuple(f + o) for f in p['F']]; o += len(p['V'])
    return (np.concatenate(V), F, np.concatenate(U)) if V else None
def mk(name, V, F, U, m, org=(0, 0, 0), parent=None):
    me = bpy.data.meshes.new(name); org = np.array(org, float); me.from_pydata((np.asarray(V) - org).tolist(), [], [tuple(int(i) for i in f) for f in F]); li = np.zeros(len(me.loops), np.int32); me.loops.foreach_get('vertex_index', li); l = me.uv_layers.new(name='UV'); l.data.foreach_set('uv', np.asarray(U)[li].astype(np.float32).ravel()); me.materials.append(m); me.validate(); o = bpy.data.objects.new(name, me); bpy.context.scene.collection.objects.link(o); o.location = org
    if parent: o.parent = parent; o.location = org - np.array(parent.location)
    return o
def pieces(polys, lod):
    """cut-up polygons -> one tidy mesh: join what lies flat together, so the cuts cost few triangles"""
    bm = bmesh.new(); ul = bm.loops.layers.uv.new('UV'); 
    for V, U, l in polys:
        if lod and l: continue
        try: f = bm.faces.new([bm.verts.new(v) for v in V])
        except ValueError: continue
        for lp, u in zip(f.loops, U): lp[ul].uv = u
    bmesh.ops.remove_doubles(bm, verts=bm.verts[:], dist=2e-4); bmesh.ops.dissolve_degenerate(bm, edges=bm.edges[:], dist=2e-4); bmesh.ops.dissolve_limit(bm, angle_limit=math.radians(.6), verts=bm.verts[:], edges=bm.edges[:], delimit={'UV'}); bmesh.ops.triangulate(bm, faces=bm.faces[:]); bm.verts.index_update(); V = np.array([v.co for v in bm.verts]); F = []; Vo, Uo = [], []
    for f in bm.faces: F.append(tuple(range(len(Vo), len(Vo) + len(f.verts)))); [Vo.append(tuple(lp.vert.co)) or Uo.append(tuple(lp[ul].uv)) for lp in f.loops]
    bm.free()
    if not Vo: return None
    K = np.round(np.concatenate([np.array(Vo) * 2000, np.array(Uo) * 40000], 1)).astype(np.int64); _, idx, inv = np.unique(K, axis=0, return_index=True, return_inverse=True); inv = inv.ravel(); return np.array(Vo)[idx], [tuple(inv[list(f)]) for f in F if len({inv[i] for i in f}) == 3], np.array(Uo)[idx]
def material(n, jp):
    m = bpy.data.materials.new('t_' + n); m.use_nodes = True; b = m.node_tree.nodes['Principled BSDF']; ti = m.node_tree.nodes.new('ShaderNodeTexImage'); ti.image = bpy.data.images.load(jp); m.node_tree.links.new(ti.outputs[0], b.inputs['Base Color']); m.use_backface_culling = False; return m
if __name__ == '__main__':
    t = time.time(); K_ = scene('all'); print('scene %.0fs' % (time.time() - t)); plantO = [o for o in bpy.data.objects if o.name.startswith('o_plants')]; hidden = [o for o in bpy.data.objects]; CUT = {n: cutfront(k) for n, k in K_.items() if hasattr(k, 'cut')}; print('NOTE cut %.0fs' % (time.time() - t), flush=True)
    for o in hidden: o.name = 'src_' + o.name
    PT = {}   # points on everything a person or a Trike could bump into, for fit.py
    for n, k in K_.items():
        o = []
        for p in k.P:
            if p['g'] in ('c', 'r') or n == 'o_rock': continue
            v = p['V'][p['F']]; a, b_, c, d = v[:, 0], v[:, 1], v[:, 2], v[:, -1]; nu = int(min(24, max(2, np.linalg.norm(b_ - a, axis=1).max() / .12))); nv = int(min(24, max(2, np.linalg.norm(d - a, axis=1).max() / .12))); u, w_ = [q.ravel()[None, :, None] for q in np.meshgrid(np.linspace(0, 1, nu), np.linspace(0, 1, nv))]; q = (a[:, None] * (1 - u) + b_[:, None] * u) * (1 - w_) + (d[:, None] * (1 - u) + c[:, None] * u) * w_; q = q.reshape(-1, 3); q = q[(q[:, 2] > .32) & (q[:, 2] < 1.65)]; len(q) and o.append(np.concatenate([q, np.full((len(q), 1), 'bdewo'.find(p['g']))], 1))
        if o: q = np.concatenate(o); _, i = np.unique(np.round(q[:, :3] / .05).astype(int), axis=0, return_index=True); PT[n] = q[i].astype(np.float32)
    np.savez_compressed(EXR + '/pts.npz', **PT)
    for tag, div, ql, lod in (('town', 1, arg('q', 84), 0), ('town_s', 2, arg('qs', 82), 1)):
        obs = []; T_ = {}; cnt = lambda n, o: T_.__setitem__(n, T_.get(n, 0) + sum(len(p.vertices) - 2 for p in o.data.polygons))
        for n, k in K_.items():
            f = '%s/t_%s.npy' % (EXR, n)
            if not os.path.exists(f): print('NOTE no light yet for', n); a = np.full((SZ, SZ, 3), .35, np.float32)
            else: a = np.load(f).astype(np.float32); a = fill(a, .05 if n == 'o_rock' else 3e-3)
            if div == 2: h = SZ // 2; a = a.reshape(h, 2, h, 2, 3).mean((1, 3))
            jp = '%s/%s_%s.jpg' % (EXR, tag, n); jpg(jp, enc(a), ql); m = material(n + tag, jp)
            if n.startswith('b_'):
                b = n[2:]; c = CUT[n]; sh = quadmesh([p for p in k.P if p['g'] == 'b'], lod); e = pieces(c[-1], lod)
                if e: V, F, U = sh; sh = (np.concatenate([V, e[0]]), F + [tuple(i + len(V) for i in f_) for f_ in e[1]], np.concatenate([U, e[2]]))
                obs.append(mk('b_' + b, *sh, m)); r_ = quadmesh([p for p in k.P if p['g'] == 'r'], lod); obs.append(mk('r_' + b, *r_, m)); obs.append(mk('i_' + b, *quadmesh([p for p in k.P if p['g'] == 'i'], lod), m)); caps = {id(p) for p in k.P if p['g'] == 'c'}; whole = [q for i in range(k.cut['n']) for q in c[i][:]]
                capUV = {tuple(np.round(p['BK'][0], 6)) for p in k.P if p['g'] == 'c'}; nc = [q for q in whole if tuple(np.round(q[1][0], 6)) not in capUV]; V, F, U = pieces(nc, lod); X_ = Y.fronts()[Y.IDS.index(b)]; D = [quadmesh([p for p in k.P if p['g'] == g], lod) for g in 'de']; D = [q for q in D if q]
                if len(D) > 1: F = list(F) + [tuple(v + len(V) for v in f_) for f_ in D[1][1]]; V = np.concatenate([V, D[1][0]]); U = np.concatenate([U, D[1][2]])   # of a double door only one leaf opens, the other is part of the front
                obs.append(mk('f_' + b, V, F, U, m, org=(X_['x'], -X_['z'], 0))); dx, dw, _ = S[b]['door']; X0, Z0 = Y.to_page(b, dx - dw / 2 + .055, -BP[b]['d'] / 2 + T * .42); obs.append(mk('d_' + b, *D[0], m, org=(X0, -Z0, 0)))   # origin = its hinge; + turn opens it inward
                i = 0
                for j in range(k.cut['n']):
                    q = pieces(c[j], lod)
                    if q and len(q[1]) > 3: obs.append(mk('f_%s__%d' % (b, i), *q, m, org=(q[0].max(0) + q[0].min(0)) / 2)); i += 1
                V = np.concatenate([q[0] for q in D]); F = D[0][1] + ([tuple(v + len(D[0][0]) for v in f_) for f_ in D[1][1]] if len(D) > 1 else []); U = np.concatenate([q[2] for q in D]); obs.append(mk('f_%s__%d' % (b, i), V, F, U, m, org=(V.max(0) + V.min(0)) / 2))
            else:
                for ch in sorted({str(p['ch']) for p in k.P}): q = quadmesh([p for p in k.P if str(p['ch']) == ch], lod); q and obs.append(mk('o_' + ch, *q, m))
        pm = bpy.data.materials.new('t_plants' + tag); pm.use_nodes = True; bb = pm.node_tree.nodes['Principled BSDF']; ca = pm.node_tree.nodes.new('ShaderNodeVertexColor'); ca.layer_name = 'Col'; pm.node_tree.links.new(ca.outputs[0], bb.inputs['Base Color']); pm.use_backface_culling = False
        for src in plantO:
            nm = src.name[4:]; f = '%s/t_%s.npy' % (EXR, nm.replace('+', 'x'))
            if lod and nm.endswith('+'): continue
            pl = np.load(f) if os.path.exists(f) else np.full((len(src.data.vertices), 3), .3); me = src.data.copy(); o = bpy.data.objects.new(nm.replace('+', '2'), me); bpy.context.scene.collection.objects.link(o); [me.color_attributes.remove(x) for x in list(me.color_attributes)]; at = me.color_attributes.new('Col', 'FLOAT_COLOR', 'POINT'); lf = np.zeros(len(me.vertices), np.float32); 'r' in me.attributes and me.attributes['r'].data.foreach_get('value', lf); mi = np.zeros(len(me.polygons), np.int32); me.polygons.foreach_get('material_index', mi); c = np.ones((len(pl), 4), np.float32); c[:, :3] = (np.clip(pl, 0, M) / M) ** (1 / G); at.data.foreach_set('color', c.ravel()); me.color_attributes.active_color = at; me.materials.clear(); me.materials.append(pm); me.polygons.foreach_set('material_index', np.zeros(len(me.polygons), np.int32)); [me.uv_layers.remove(l) for l in list(me.uv_layers)]; [me.attributes.remove(me.attributes[x]) for x in ('r', 'sharp_face') if x in me.attributes]; obs.append(o)
            if lod: bm = bmesh.new(); bm.from_mesh(me); bm.faces.ensure_lookup_table(); bm.verts.ensure_lookup_table(); bmesh.ops.delete(bm, geom=[f for f in bm.faces if mi[f.index] != 2 and (lf[f.verts[0].index] * 7.13) % 1 < .52], context='FACES'); bm.to_mesh(me); bm.free()
        bpy.ops.object.select_all(action='DESELECT'); [o.select_set(True) for o in obs]; bpy.context.view_layer.objects.active = obs[0]; [cnt(o.name.split('_')[0] + ('_' + o.name.split('_')[1] if o.name[0] == 'o' else '') + ('__' if '__' in o.name else ''), o) for o in obs]; p = '%s/%s.glb' % (ND, tag)
        bpy.ops.export_scene.gltf(filepath=p, export_format='GLB', use_selection=True, export_yup=True, export_apply=False, export_normals=False, export_tangents=False, export_vertex_color='MATERIAL', export_image_format='AUTO', export_draco_mesh_compression_enable=True, export_draco_mesh_compression_level=7, export_draco_position_quantization=14, export_draco_color_quantization=8, export_draco_texcoord_quantization=13, export_animations=False)
        print('NOTE wrote', p, 'KB', os.path.getsize(p) // 1024, 'triangles', sum(T_.values()), T_, 'nodes', len(obs), '%.0fs' % (time.time() - t), flush=True); [bpy.data.objects.remove(o) for o in obs]
    print('DONE')
