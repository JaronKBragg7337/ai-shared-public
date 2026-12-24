# Paint the studio's light: onto the room (three pictures) and onto both anchors (a colour at every point, once facing us and once facing each other).
#   blender --python bake.py -- room 256 | people 512 | look
import sys, os, json, time; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from folk import *
import bmesh; from mathutils.bvhtree import BVHTree
A = sys.argv[sys.argv.index('--') + 1:]; T0 = time.time(); bpy.ops.wm.open_mainfile(filepath=ROOT + '/out/set.blend'); sc = bpy.context.scene; view = bpy.context.view_layer; pr = bpy.context.preferences.addons['cycles'].preferences; pr.compute_device_type = 'OPTIX'; pr.get_devices()
for d in pr.devices: d.use = d.type != 'CPU'
sc.cycles.device = 'GPU'; PLACE = dict(nora=(-.58, math.radians(6)), miles=(.58, math.radians(-6))); FIG = {}
KN = dict(nora=(.46, .23, .035), miles=(.035, .065, .13)); HC = dict(nora=(.90, .45), miles=(.76, .35))
def figure(who):
    with bpy.data.libraries.load(ROOT + '/out/%s_still.blend' % who) as (a, b): b.objects = [n for n in a.objects if n.startswith('b_')]
    P = {}
    em = bpy.data.objects.new('at_' + who, None); sc.collection.objects.link(em)
    for o in b.objects: sc.collection.objects.link(o); n = o.name.split('.')[0][2:]; o.name = who + '_' + n; P[n] = o; o.parent = em
    brow = [PACK + 'eyebrows/%s/%s.png' % ((WHO[who]['brow'],) * 2), PACK + 'eyelashes/%s/%s.png' % ((WHO[who]['lash'],) * 2)]
    dress(P['skin'], mat('sk_' + who, rough=.5, image=tex(ROOT + '/out/%s_skin.png' % who), sss=1, Specular_IOR_Level=.3)); dress(P['eyes'], mat('ey_' + who, (.75, .72, .70), .3)); dress(P['tongue'], mat('to_' + who, (.4, .12, .12), .5)); dress(P['brow'], mat('br_' + who, rough=.8, image=tex(brow[0]), alpha=True)); dress(P['lash'], mat('la_' + who, rough=.8, image=tex(brow[1]), alpha=True)); dress(P['knit'], mat('kn_' + who, KN[who], .9)); dress(P['band'], mat('ba_' + who, KN[who], .9))
    if 'collar' in P: dress(P['collar'], mat('co_' + who, (.62, .70, .80), .7))
    z = np.load(ROOT + '/out/%s_hair.npz' % who); S = z['P']; N, K = S.shape[:2]; cu = bpy.data.hair_curves.new('hair' + who); cu.add_curves([K] * N); cu.attributes['position'].data.foreach_set('vector', S.reshape(-1)); r = cu.attributes.get('radius') or cu.attributes.new('radius', 'FLOAT', 'POINT'); r.data.foreach_set('value', np.tile(np.linspace(1, .35, K) * (.00016 if who == 'nora' else .00013), N).astype('f4')); h = bpy.data.objects.new(who + '_hair', cu); sc.collection.objects.link(h); h.parent = em
    m = bpy.data.materials.new('hair' + who); m.use_nodes = True; nt = m.node_tree; nt.nodes.clear(); o = nt.nodes.new('ShaderNodeOutputMaterial'); b = nt.nodes.new('ShaderNodeBsdfHairPrincipled'); b.parametrization = 'MELANIN'; b.inputs['Melanin'].default_value, b.inputs['Melanin Redness'].default_value = HC[who]; b.inputs['Roughness'].default_value = .28; nt.links.new(b.outputs[0], o.inputs[0]); cu.materials.append(m); P['hair'] = h
    em.location = (PLACE[who][0], 0, 0); em.rotation_euler = (0, 0, PLACE[who][1]); FIG[who] = (em, P, z); return P
for w in PLACE: figure(w)
view.update(); print('LOADED %.0f s' % (time.time() - T0))
if 'look' in A:
    sc.view_settings.view_transform = 'AgX'; sc.view_settings.look = 'AgX - Medium High Contrast'; sc.view_settings.exposure = -.75; sc.cycles.use_denoising = True
    for n, c, a, l in (('wide', (0, -5.3, 1.55), (0, 0, 1.38), 27), ('two', (-.25, -3.3, 1.32), (.0, 0, 1.17), 48), ('nora', (.12, -2.35, 1.27), (-.545, 0, 1.17), 80), ('miles', (-.12, -2.35, 1.29), (.545, 0, 1.19), 80)): shoot(ROOT + '/out/cy_%s.png' % n, Vector(c), Vector(a), l, 800, 450, 72)
    print('LOOK %.0f s' % (time.time() - T0)); sys.exit()
def quant(a): return a
if 'room' in A:
    samples = int(A[A.index('room') + 1]); names = [o for o in bpy.data.objects if o.type == 'MESH' and not o.name.startswith(('nora_', 'miles_')) and o.name.split('.')[0] != 'outside']; grp = dict(room=[], things=[], hall=[])
    for o in names:
        c = np.mean([o.matrix_world @ v.co for v in o.data.vertices], 0); arch = o.name.split('.')[0] in ('floor', 'ceil', 'wallb', 'wallf', 'rug', 'skb') or o.name.startswith(('beam', 'wl', 'wa', 'wt', 'wr', 'ws', 'sill', 'mv', 'mh', 'wallr')); grp['hall' if c[0] > 4.47 and not arch else 'room' if arch else 'things'].append(o)
    out = {}
    for g, L in grp.items():
        [x.select_set(False) for x in bpy.context.selected_objects]
        for o in L: view.objects.active = o; o.select_set(True)
        view.objects.active = L[0]; bpy.ops.object.make_single_user(object=True, obdata=True); bpy.ops.object.convert(target='MESH'); bpy.ops.object.join(); S = view.objects.active; S.name = 'G_' + g; S.data.uv_layers.active = S.data.uv_layers['UVMap']; bpy.ops.object.transform_apply(location=True, rotation=True, scale=True)
        l = S.data.uv_layers.new(name='light'); S.data.uv_layers.active = l; bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT'); bpy.ops.uv.smart_project(angle_limit=math.radians(66), island_margin=.0014 if g != 'hall' else .003, area_weight=0, scale_to_bounds=False); bpy.ops.object.mode_set(mode='OBJECT'); out[g] = S; print('JOIN', g, len(L), len(S.data.vertices), 'verts', len(S.data.polygons), 'faces %.0f s' % (time.time() - T0))
    for g, S in out.items():
        n = 1024 if g == 'hall' else 2048; im = bpy.data.images.new('lm' + g, n, n, float_buffer=True); im.colorspace_settings.name = 'Non-Color'; keep = []
        for i, m in enumerate(S.data.materials): m2 = m.copy(); S.data.materials[i] = m2; nt = m2.node_tree; t = nt.nodes.new('ShaderNodeTexImage'); t.image = im; u = nt.nodes.new('ShaderNodeUVMap'); u.uv_map = 'light'; nt.links.new(u.outputs[0], t.inputs[0]); nt.nodes.active = t; nt.nodes['Principled BSDF'].inputs['Metallic'].default_value = 0
        sc.cycles.samples = samples * (3 if g == 'room' else 1); sc.cycles.use_denoising = True; sc.render.bake.use_pass_color = False; sc.render.bake.margin = 0; [x.select_set(False) for x in bpy.context.selected_objects]; S.select_set(True); view.objects.active = S; bpy.ops.object.bake(type='DIFFUSE', pass_filter={'DIRECT', 'INDIRECT'}); a = np.array(im.pixels[:], 'f4').reshape(n, n, 4)[::-1, :, :3].copy(); sc.cycles.use_denoising = False; sc.cycles.samples = 8 if g == 'room' else samples; bpy.ops.object.bake(type='DIFFUSE', pass_filter={'DIRECT', 'INDIRECT'}); q = np.array(im.pixels[:], 'f4').reshape(n, n, 4)[::-1].copy(); on = (q[..., 3] > .5) & (q[..., :3].sum(-1) > 0); inner = on.copy()
        for _ in range(2): inner = inner & np.roll(inner, 1, 0) & np.roll(inner, -1, 0) & np.roll(inner, 1, 1) & np.roll(inner, -1, 1)
        val = np.where(inner[..., None], a, q[..., :3] if g != 'room' else a); ok_ = inner if g == 'room' else on; lev = [(val * ok_[..., None], ok_.astype('f4'))]
        while lev[-1][0].shape[0] > 2: v_, w_ = lev[-1]; h_ = v_.shape[0] // 2; lev.append((v_.reshape(h_, 2, h_, 2, 3).sum((1, 3)), w_.reshape(h_, 2, h_, 2).sum((1, 3)))); lev[-1] = (lev[-1][0] / np.maximum(lev[-1][1], 1e-6)[..., None] * (lev[-1][1] > 0)[..., None], (lev[-1][1] > 0).astype('f4'))
        cur = lev[-1][0]
        for v_, w_ in lev[-2::-1]: up = np.repeat(np.repeat(cur, 2, 0), 2, 1); cur = np.where(w_[..., None] > 0, v_, up)
        a = cur; print('FILLED', g, 'covered %.2f' % on.mean()); np.save(ROOT + '/out/light_%s.npy' % g, a); print('LIGHT', g, 'mean', a.mean((0, 1)).round(3), 'p99', np.percentile(a, 99).round(2), '%.0f s' % (time.time() - T0))
        # geometry for the browser, one part per material
        me = S.data; me.calc_loop_triangles(); nt_ = len(me.loop_triangles); tv = np.empty(nt_ * 3, 'i4'); me.loop_triangles.foreach_get('vertices', tv); tl = np.empty(nt_ * 3, 'i4'); me.loop_triangles.foreach_get('loops', tl); mi = np.empty(nt_, 'i4'); me.loop_triangles.foreach_get('material_index', mi); co = np.empty(len(me.vertices) * 3, 'f4'); me.vertices.foreach_get('co', co); nn = np.empty(len(me.loops) * 3, 'f4'); me.corner_normals.foreach_get('vector', nn); u0, u1 = np.empty(len(me.loops) * 2, 'f4'), np.empty(len(me.loops) * 2, 'f4'); me.uv_layers['UVMap'].data.foreach_get('uv', u0); me.uv_layers['light'].data.foreach_get('uv', u1)
        np.savez_compressed(ROOT + '/out/geo_%s.npz' % g, tv=tv, tl=tl, mi=mi, co=co.reshape(-1, 3), nn=nn.reshape(-1, 3), u0=u0.reshape(-1, 2), u1=u1.reshape(-1, 2), mats=json.dumps([dict(n=m.name.split('.')[0], tex=m.get('tex', ''), scale=m.get('scale', 1), col=list(m.get('col', (1, 1, 1))), rough=m.get('rough', .6), emit=m.get('emit', 0), metal=m.get('metal', 0)) for m in S.data.materials]))
if 'people' in A:
    samples = int(A[A.index('people') + 1]); sc.render.bake.target = 'VERTEX_COLORS'; sc.cycles.use_denoising = False; sc.cycles.samples = samples; sc.render.bake.use_pass_color = False; res = {}
    for turn in (0, 1):
        for w, (em, P, z) in FIG.items():
            em.rotation_euler = (0, 0, PLACE[w][1] + turn * math.radians(30 if w == 'nora' else -30)); view.update()          # turned toward the other one
        for w, (em, P, z) in FIG.items():
            other = FIG['miles' if w == 'nora' else 'nora'][0]
            for n, o in P.items():
                if n == 'hair' or (turn and n not in ('skin', 'eyes', 'brow', 'lash')): continue
                me = o.data; ca = me.color_attributes.get('L') or me.color_attributes.new(name='L', type='FLOAT_COLOR', domain='POINT'); me.color_attributes.active_color = ca; [x.select_set(False) for x in bpy.context.selected_objects]; o.select_set(True); view.objects.active = o; bpy.ops.object.bake(type='DIFFUSE', pass_filter={'DIRECT', 'INDIRECT'}); a = np.empty(len(me.vertices) * 4, 'f4'); ca.data.foreach_get('color', a); res['%s_%s_%d' % (w, n, turn)] = a.reshape(-1, 4)[:, :3].copy()
            print('PEOPLE', w, turn, {k: v.mean(0).round(2).tolist() for k, v in res.items() if k.startswith(w) and k.endswith(str(turn))}, '%.0f s' % (time.time() - T0))
    np.savez_compressed(ROOT + '/out/people_light.npz', **res)
