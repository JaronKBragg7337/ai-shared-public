# Heartbeat News in the browser: Alien Joe, made from CC0 MakeHuman parts plus our own shaping, paint and mouth shapes (no MetaHuman in it).
#   blender -b --python build_joe.py -- joe|alien
import bpy, sys, os, json, math, gzip, numpy as np
from mathutils import Vector
WHO = sys.argv[sys.argv.index('--') + 1]; ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); OUT = ROOT + '/site/lab/newsroom-test/assets/'
PACK = 'C:/Users/lilli/Projects/race-team/game/assets/src/makehuman/pack/'
bpy.ops.wm.read_factory_settings(use_empty=True); bpy.ops.preferences.addon_enable(module='bl_ext.user_default.mpfb')
from bl_ext.user_default.mpfb.services.humanservice import HumanService as H
from bl_ext.user_default.mpfb.services.targetservice import TargetService as T
from bl_ext.user_default.mpfb.services.clothesservice import ClothesService as C
import bl_ext.user_default.mpfb as mp
TG = os.path.dirname(mp.__file__) + '/data/targets/'
sc = bpy.context.scene; sc.render.engine = 'CYCLES'; pr = bpy.context.preferences.addons['cycles'].preferences; pr.compute_device_type = 'OPTIX'; pr.get_devices()
for d in pr.devices: d.use = d.type != 'CPU'
sc.cycles.device = 'GPU'
md = T.get_default_macro_info_dict(); md.update(gender=1.0, age=.60, muscle=.62, weight=.52); md['race'] = dict(asian=.25, caucasian=.35, african=.40)
body = H.create_human(scale=.1, macro_detail_dict=md); rig = H.add_builtin_rig(body, 'game_engine')
SHAPE = {'head/head-round': .35, 'head/head-oval': .2, 'cheek/l-cheek-bones-incr': .5, 'cheek/r-cheek-bones-incr': .5, 'mouth/mouth-upperlip-volume-incr': .75, 'mouth/mouth-lowerlip-volume-incr': .8, 'mouth/mouth-upperlip-height-incr': .5, 'mouth/mouth-lowerlip-height-incr': .5, 'mouth/mouth-cupidsbow-incr': .3,
         'nose/nose-width2-incr': .2, 'nose/nose-base-up': .35, 'nose/nose-scale-vert-decr': .25, 'eyes/l-eye-height2-incr': 1.0, 'eyes/r-eye-height2-incr': 1.0, 'eyes/l-eye-height1-incr': .35, 'eyes/r-eye-height1-incr': .35, 'eyes/l-eye-height3-incr': .5, 'eyes/r-eye-height3-incr': .5, 'eyes/l-eye-scale-incr': .55, 'eyes/r-eye-scale-incr': .55,
         'chin/chin-width-decr': .15, 'chin/chin-height-incr': .15, 'chin/chin-prominent-decr': .2}
if WHO == 'alien': SHAPE = {'head/head-oval': 1, 'head/head-fat-decr': 1, 'head/head-invertedtriangular': .8, 'cheek/l-cheek-bones-incr': 1, 'cheek/r-cheek-bones-incr': 1, 'cheek/l-cheek-volume-decr': .5, 'cheek/r-cheek-volume-decr': .5, 'nose/nose-volume-decr': 1, 'nose/nose-scale-depth-decr': 1, 'nose/nose-scale-horiz-decr': .5,
        'nose/nose-hump-decr': .8, 'chin/chin-width-decr': 1, 'chin/chin-triangle': .7, 'mouth/mouth-scale-horiz-decr': .5, 'mouth/mouth-upperlip-volume-decr': .6, 'mouth/mouth-lowerlip-volume-decr': .4, 'eyes/l-eye-scale-incr': 1, 'eyes/r-eye-scale-incr': 1, 'eyes/l-eye-corner2-up': 1, 'eyes/r-eye-corner2-up': 1,
        'ears/l-ear-scale-decr': 1, 'ears/r-ear-scale-decr': 1, 'ears/l-ear-shape-pointed': 1, 'ears/r-ear-shape-pointed': 1, 'ears/l-ear-wing-decr': 1, 'ears/r-ear-wing-decr': 1, 'forehead/forehead-temple-incr': .6}
for n, w in SHAPE.items():
    p = TG + n + '.target.gz'
    if os.path.exists(p): T.load_target(body, p, weight=w)
    else: print('NO TARGET', n)
def add(kind, n, t): return H.add_mhclo_asset(PACK + '%s/%s/%s.mhclo' % (kind, n if kind != 'teeth' else 'teeth_base', n), body, asset_type=t, subdiv_levels=0, material_type='GAMEENGINE')
parts = dict(eyes=add('eyes', 'high-poly', 'Eyes'), teeth=add('teeth', 'teeth_base', 'Teeth'), tongue=add('tongue', 'tongue01', 'Tongue'), shirt=add('clothes', 'male_casualsuit06', 'Clothes'))
bpy.context.view_layer.update()
# arms down beside him, hands behind the desk, like the show
bpy.context.view_layer.objects.active = rig; bpy.ops.object.mode_set(mode='POSE'); print('BONES', [b.name for b in rig.pose.bones][:60])
from mathutils import Matrix
def turn(b, axis, deg):
    pb = rig.pose.bones[b]; M = rig.matrix_world @ pb.matrix; h = M.to_translation(); R = Matrix.Translation(h) @ Matrix.Rotation(math.radians(deg), 4, axis) @ Matrix.Translation(-h); pb.matrix = rig.matrix_world.inverted() @ (R @ M); bpy.context.view_layer.update()
turn('upperarm_l', 'Y', 13); turn('upperarm_r', 'Y', -13); turn('lowerarm_l', 'X', -28); turn('lowerarm_r', 'X', -28)
bpy.ops.object.mode_set(mode='OBJECT')
alls = dict(skin=body, **parts)
for n, o in alls.items():
    print(n, len(o.data.vertices), [(m.name, m.type) for m in o.modifiers])
    for m in list(o.modifiers):
        if m.type == 'SUBSURF': o.modifiers.remove(m)
    if n in ('skin', 'shirt'): s = o.modifiers.new('ss', 'SUBSURF'); s.levels = s.render_levels = 1
UNITS = dict(open='mouth-open', part='mouth-part-later', smile='mouth-corner-puller', wide='mouth-retraction', purse='mouth-pursing', out='mouth-protusion', press='mouth-compression', low='mouth-depression', evert='mouth-eversion', up='mouth-upward-retraction',
             blink=('eye-left-closure', 'eye-right-closure'), browup=('eyebrows-left-inner-up', 'eyebrows-right-inner-up', 'eyebrows-left-extern-up', 'eyebrows-right-extern-up'), browdown=('eyebrows-left-down', 'eyebrows-right-down'))
def snap():
    for n, o in parts.items():
        if n != 'shirt' or not hasattr(snap, 'did'): C.fit_clothes_to_human(o, body, set_parent=False)
    for k in list(body.data.shape_keys.key_blocks):
        if k.name.startswith('temporary_fitting'): body.shape_key_remove(k)
    snap.did = 1; bpy.context.view_layer.update(); dg = bpy.context.evaluated_depsgraph_get(); R = {}
    for n, o in alls.items():
        e = o.evaluated_get(dg); m = e.to_mesh(); a = np.empty(len(m.vertices) * 3, 'f4'); m.vertices.foreach_get('co', a); W = np.array(o.matrix_world); R[n] = a.reshape(-1, 3) @ W[:3, :3].T + W[:3, 3]; e.to_mesh_clear()
    return R
base = snap(); morph = {}
for u, fs in UNITS.items():
    ks = []
    for f in ([fs] if isinstance(fs, str) else fs): k = T.load_target(body, TG + 'expression/units/caucasian/%s.target.gz' % f, weight=1.0, name='x_' + f); ks.append('x_' + f)
    for k in ks: body.data.shape_keys.key_blocks[k].value = 1
    morph[u] = snap()
    for k in ks: body.shape_key_remove(body.data.shape_keys.key_blocks[k])
# ---- our own shaping, the same bend for skin, eyes and teeth so nothing separates
ey = base['eyes']; L, Rr = ey[ey[:, 0] > 0], ey[ey[:, 0] < 0]; EL, ER = (L.min(0) + L.max(0)) / 2, (Rr.min(0) + Rr.max(0)) / 2; top = base['skin'][:, 2].max(); print('EYES', EL, ER, 'TOP', top)
ss = lambda a, b, x: (lambda t: t * t * (3 - 2 * t))(np.clip((x - a) / (b - a), 0, 1))
def warp(P):
    P = P.copy()
    ez = EL[2]; P0 = P.copy()
    if WHO != 'alien': 
        hz = (P[:, 2] - ez); up = ss(.03, .085, hz); P[:, 0] *= 1 + .085 * up * (1 - ss(.095, .118, hz) * .7); P[:, 2] += .017 * ss(.045, .112, hz) * np.clip(1 - (P[:, 0] / .078) ** 2, 0, 1); return P          # a fuller, rounder crown
    for c in (EL, ER):            # great dark eyes, tipped up at the outside
        s = np.sign(c[0]); d = P0 - c; r = np.sqrt((d[:, 0] / 1.15) ** 2 + (d[:, 1] / 1.7) ** 2 + d[:, 2] ** 2); w = ((1 - ss(.010, .060, r)) * ss(-.004, .020, P0[:, 0] * s))[:, None]; P += d * w * np.array([.70, .30, .92]); P[:, 2] += w[:, 0] * d[:, 0] * s * .30; P[:, 0] += w[:, 0] * s * .007
    k = ss(ez + .012, top + .01, P[:, 2]); cy = (EL[1] + .09)          # the skull goes up and back
    P[:, 2] += k * .030 + .012 * k * np.clip(1 - (P[:, 0] / .07) ** 2, 0, 1); P[:, 1] += k * .070 + k * (P[:, 1] - cy) * .10; P[:, 0] *= 1 + k * .16 - .06 * ss(ez - .02, ez - .10, P[:, 2]) * (P[:, 2] > ez - .16)
    j = ss(ez - .045, ez - .115, P[:, 2]) * (1 - ss(ez - .13, ez - .20, P[:, 2])) * (P[:, 1] < cy + .02); P[:, 0] *= 1 - .20 * j
    nk = ss(ez - .105, ez - .150, P[:, 2]) * (1 - ss(ez - .160, ez - .215, P[:, 2])) * (1 - ss(.046, .090, np.abs(P[:, 0]))); P[:, 0] *= 1 - .20 * nk; P[:, 1] = P[:, 1] + (cy + .035 - P[:, 1]) * .14 * nk          # a long thin neck that fills his collar again at the bottom
    rid = np.exp(-(P[:, 0] / .007) ** 2) * ss(ez + .02, ez + .06, P[:, 2]) * (P[:, 1] < cy); P[:, 1] -= rid * .0035                                   # a low ridge up the middle of the forehead
    return P
base = {n: warp(v) for n, v in base.items()}; morph = {u: {n: warp(v) for n, v in m.items()} for u, m in morph.items()}
# ---- to one small file: what the browser reads
dg = bpy.context.evaluated_depsgraph_get(); BON = ['spine_03', 'neck_01', 'head', 'upperarm_l', 'upperarm_r']; hd = {b: rig.matrix_world @ rig.pose.bones[b].head for b in BON}
par = {b.name: (b.parent.name if b.parent else None) for b in rig.data.bones}
def to(b):
    if b.startswith(('lowerarm', 'hand', 'index', 'middle', 'ring', 'pinky', 'thumb')) or 'twist' in b: return 3 if b.endswith('_l') else 4
    if b in BON: return BON.index(b)
    return 0
blob = bytearray(); meta = dict(who=WHO, bones=[[round(c, 5) for c in (hd[b].x, hd[b].z, -hd[b].y)] for b in BON], eyes=[[round(float(c), 5) for c in (e[0], e[2], -e[1])] for e in (warp(EL[None])[0], warp(ER[None])[0])], parts={}); swz = lambda a: np.stack([a[:, 0], a[:, 2], -a[:, 1]], 1)
def put(a): 
    while len(blob) % 4: blob.append(0)
    o = len(blob); blob.extend(a.tobytes()); return [o, a.size]
keepbake = {}
for n, o in alls.items():
    e = o.evaluated_get(dg); m = e.to_mesh(preserve_all_data_layers=True, depsgraph=dg); m.calc_loop_triangles(); nt = len(m.loop_triangles); tv = np.empty(nt * 3, 'i4'); m.loop_triangles.foreach_get('vertices', tv); tl = np.empty(nt * 3, 'i4'); m.loop_triangles.foreach_get('loops', tl)
    uv = np.empty(len(m.loops) * 2, 'f4'); (m.uv_layers.active or m.uv_layers[0]).data.foreach_get('uv', uv); uv = uv.reshape(-1, 2); P = base[n]; tv = tv.reshape(-1, 3); tl = tl.reshape(-1, 3); zc = P[tv][:, :, 2].min(1); low = EL[2] - (.60 if n == 'shirt' else .56); keep = zc > low; tv, tl = tv[keep], tl[keep]
    gn = {g.index: g.name for g in o.vertex_groups}; bw = np.zeros((len(m.vertices), 5), 'f4')
    for v in m.vertices:
        for g in v.groups:
            b = gn.get(g.group, '')
            if b in par: bw[v.index, to(b)] += g.weight
    if n in ('eyes', 'teeth', 'tongue'): bw[:] = 0; bw[:, 2] = 1
    bw[bw.sum(1) == 0, 0] = 1; bw /= bw.sum(1, keepdims=True); e.to_mesh_clear()
    def normals(Q):
        N = np.zeros_like(Q); a, b, c = Q[tv[:, 0]], Q[tv[:, 1]], Q[tv[:, 2]]; f = np.cross(b - a, c - a)
        for i in range(3): np.add.at(N, tv[:, i], f)
        return N / np.maximum(np.linalg.norm(N, axis=1, keepdims=True), 1e-9)
    N0 = normals(P); key = np.concatenate([tv.reshape(-1, 1).astype('f8'), np.round(uv[tl.reshape(-1)] * 8192)], 1); uq, ix, inv = np.unique(key, axis=0, return_index=True, return_inverse=True); inv = inv.reshape(-1); vi = tv.reshape(-1)[ix]; uvq = uv[tl.reshape(-1)[ix]]
    Pq = P[vi]; lo, hi = Pq.min(0), Pq.max(0); Q = swz(Pq); lo, hi = Q.min(0), Q.max(0); part = dict(lo=lo.tolist(), hi=hi.tolist(), n=len(vi))
    part['pos'] = put(np.round((Q - lo) / (hi - lo) * 65535).astype('<u2')); part['nrm'] = put(np.round(swz(N0[vi]) * 127).astype('i1')); u = np.stack([uvq[:, 0], 1 - uvq[:, 1]], 1); part['uv'] = put(np.round(np.clip(u, 0, 1) * 65535).astype('<u2')); part['skw'] = put(np.round(bw[vi] * 255).astype('u1')); part['idx'] = put(inv.astype('<u2' if len(vi) < 65536 else '<u4')); part['big'] = len(vi) >= 65536
    if n != 'shirt':
        part['morph'] = {}
        for uu, mm in morph.items():
            D = swz(mm[n][vi] - P[vi]); mx = float(np.abs(D).max())
            if mx < 1e-4: continue
            dN = swz(normals(mm[n])[vi] - N0[vi]); part['morph'][uu] = [round(mx, 6), put(np.round(D / mx * 127).astype('i1')), put(np.round(np.clip(dN, -1, 1) * 127).astype('i1'))]
    if n == 'skin':          # which skin lies behind the lips: look straight forward from each point near the mouth and see if his own face is in the way
        from mathutils.bvhtree import BVHTree
        from mathutils import Vector
        F_ = base['skin']; tree = BVHTree.FromPolygons([tuple(p) for p in F_], [tuple(int(i) for i in t) for t in tv]); Lm = F_[(np.abs(F_[:, 0]) < .004) & (morph['open'][n][:, 2] - F_[:, 2] < -.022)]; yl = np.sort(Lm[:, 2])[::-1][2]; ins = np.zeros(len(vi), 'u1')
        for i, q in enumerate(F_[vi]):
            if abs(q[0]) < .031 and -.031 < q[2] - yl < .029 and q[1] < -.015:
                h = tree.ray_cast(Vector((q[0], q[1] - .0012, q[2])), Vector((0, -1, 0)), .09)
                if h[0] is not None: ins[i] = int(min(255, h[3] * 255 / .02))
        part['ins'] = put(ins); part['lip'] = round(float(yl), 5); print('BEHIND THE LIPS', int((ins > 60).sum()), 'lip line', yl)
    meta['parts'][n] = part; print('PART', n, len(vi), 'verts', len(tv), 'tris', list(part.get('morph', {}).items())[:0], {k: v[0] for k, v in part.get('morph', {}).items()})
    # a still copy for baking shade and position
    me = bpy.data.meshes.new('b_' + n); me.from_pydata(P.tolist(), [], tv.tolist()); lay = me.uv_layers.new(name='u'); lay.data.foreach_set('uv', uv[tl.reshape(-1)].reshape(-1)); me.polygons.foreach_set('use_smooth', [True] * len(tv)); ob = bpy.data.objects.new('b_' + n, me); sc.collection.objects.link(ob); keepbake[n] = ob
for o in [body, rig, *parts.values()]: o.hide_render = True; o.hide_viewport = True
hj = json.dumps(meta, separators=(',', ':')).encode(); hj += b' ' * (-len(hj) % 4); open(OUT + WHO + '.bin', 'wb').write(np.array([len(hj)], '<u4').tobytes() + hj + bytes(blob)); print('FILE', len(blob) / 1e6, 'MB; packed', len(gzip.compress(bytes(blob), 6)) / 1e6)
# ---- shade in the folds, and where on the head each dot of the picture is
def bake(ob, size, kind, samples):
    im = bpy.data.images.new('i' + kind + ob.name, size, size, float_buffer=True, alpha=True); im.generated_color = (0, 0, 0, 0); mt = bpy.data.materials.new('m'); mt.use_nodes = True; nt = mt.node_tree; t = nt.nodes.new('ShaderNodeTexImage'); t.image = im; nt.nodes.active = t; ob.data.materials.clear(); ob.data.materials.append(mt)
    if kind == 'POS': g = nt.nodes.new('ShaderNodeNewGeometry'); em = nt.nodes.new('ShaderNodeEmission'); nt.links.new(g.outputs['Position'], em.inputs[0]); nt.links.new(em.outputs[0], nt.nodes['Material Output'].inputs[0])
    sc.cycles.samples = samples; bpy.context.view_layer.objects.active = ob; [x.select_set(False) for x in bpy.context.selected_objects]; ob.select_set(True); bpy.ops.object.bake(type='EMIT' if kind == 'POS' else 'AO', margin=8); a = np.array(im.pixels[:], 'f4').reshape(size, size, 4)[::-1]; return a
w = bpy.data.worlds.new('w'); sc.world = w; w.light_settings.distance = .12; keepbake['eyes'].hide_render = True
np.savez_compressed(ROOT + '/out/%s_bake.npz' % WHO, ao=bake(keepbake['skin'], 1024, 'AO', 96)[:, :, 0], pos=bake(keepbake['skin'], 1024, 'POS', 4), shirt=bake(keepbake['shirt'], 512, 'AO', 96)[:, :, 0], eye=np.array([warp(EL[None])[0], warp(ER[None])[0]]), top=base['skin'][:, 2].max())
print('DONE', WHO)
