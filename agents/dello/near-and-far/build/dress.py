# Nora and Miles sit down: pose, then a knit sweater cut from the body and dropped on it with cloth physics so the folds are real.
#   blender -b --factory-startup --python dress.py -- nora      -> out/<who>_dressed.blend, out/<who>_pose.npz, a look at it
import sys, os, json, time; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from folk import *
import bmesh
who = sys.argv[sys.argv.index('--') + 1]; T0 = time.time(); sc = start(); S, body, rig, PT, H, T, TG = human(who); view = bpy.context.view_layer; F = who == 'nora'
MO = open('C:/Users/lilli/Projects/kingdom/blender/build_motion.py', encoding='utf8').read(); MO = MO[MO.index("view.update(); GROUND"):MO.index("# ---- key every pose")]
ns = dict(bpy=bpy, math=math, json=json, Vector=Vector, Matrix=Matrix, rig=rig, body=body, view=view, __name__='mo'); exec(MO, ns); [ns['LOCAL'].__setitem__('hand_' + q, -ns['LOCAL']['hand_' + q]) for q in 'lr']
HEAD = ns['HEAD']; U = ns['arm_pts']; DESK = .745; PZ = .600 if F else .590       # where the hip joint sits above the floor
dn = PZ - HEAD['pelvis'].z; k = ns['sit'](1.0); k.update(pel=(0, 0, dn), ppitch=0, pyaw=0, proll=0, lean=5 if F else 6, twist=0, head=(3, 0))
if F: k['armL'] = U((.255, .150, .800), (.115, .335, .792), (.045, .395, .800), palm=(-.10, .05, -1), curl=20); k['armR'] = U((.260, .145, .798), (.110, .345, .775), (.030, .390, .772), palm=(.10, .05, -1), curl=24)
else: k['armL'] = U((.300, .160, .803), (.150, .365, .785), (.085, .430, .778), palm=(-.35, .05, -1), curl=30); k['armR'] = U((.300, .165, .803), (.135, .385, .786), (.060, .445, .782), palm=(.35, .05, -1), curl=34)
rest = dict(k); rest['armL'] = rest['armR'] = None; rest.update(lean=0, head=(0, 0))
# ---- keys: frame 1 = as built but already seated, 26 = arms on the desk
def key(fr):
    for pb in rig.pose.bones: pb.rotation_mode = 'QUATERNION'; pb.keyframe_insert('rotation_quaternion', frame=fr); pb.keyframe_insert('location', frame=fr)
for pb in rig.pose.bones: pb.matrix_basis = Matrix.Identity(4)
view.update(); RW = rig.matrix_world; rig.pose.bones['pelvis'].matrix = RW.inverted() @ Matrix.Translation((0, 0, dn)) @ ns['REST']['pelvis']; view.update(); key(1); mid = dict(k); mid['armL'] = U((.37, .06, .92), (.30, .30, .98), None, palm=(-.35, .05, -1), curl=20); mid['armR'] = U((.37, .06, .92), (.30, .30, .98), None, palm=(.35, .05, -1), curl=20); ns['set_pose'](mid); key(34); ns['set_pose'](k); key(60)
# ---- the body without its helper cage, as something cloth can lie on
def plain(o, name, keep_arm=True):
    dg = bpy.context.evaluated_depsgraph_get(); arms = [m for m in o.modifiers if m.type == 'ARMATURE']; [setattr(m, 'show_viewport', False) for m in arms]; view.update(); me = bpy.data.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get()), preserve_all_data_layers=True, depsgraph=bpy.context.evaluated_depsgraph_get()); [setattr(m, 'show_viewport', True) for m in arms]
    n = bpy.data.objects.new(name, me); sc.collection.objects.link(n); n.matrix_world = o.matrix_world
    for g in o.vertex_groups: n.vertex_groups.new(name=g.name)
    if keep_arm: m = n.modifiers.new('arm', 'ARMATURE'); m.object = rig
    return n
sc.frame_set(1); C = plain(body, 'coll'); bones = {b.name for b in rig.data.bones}; print('BODY', len(C.data.vertices))
NB = HEAD['neck_01']; WR = {s: HEAD['hand_' + s] for s in 'lr'}; EL = {s: HEAD['lowerarm_' + s] for s in 'lr'}; HIP = HEAD['pelvis'].z
# ---- cut the sweater out of the body
G = plain(body, 'knit'); bm = bmesh.new(); bm.from_mesh(G.data); bm.transform(G.matrix_world); G.matrix_world = Matrix.Identity(4); dl = bm.verts.layers.deform.active; gn = {g.index: g.name for g in G.vertex_groups}
def cut(co, no): bmesh.ops.bisect_plane(bm, geom=bm.verts[:] + bm.edges[:] + bm.faces[:], plane_co=co, plane_no=no, clear_outer=True, dist=1e-5)
def loops(tag):
    left = {v for v in bm.verts if v.is_boundary}; R = []
    while left:
        st = [left.pop()]; comp = list(st)
        while st:
            a = st.pop()
            for e in a.link_edges:
                b = e.other_vert(a)
                if e.is_boundary and b in left: left.discard(b); st.append(b); comp.append(b)
        c = sum((v.co for v in comp), Vector()) / len(comp); R.append((len(comp), tuple(round(x, 2) for x in c)))
    print('RIMS', tag, R)
front = Vector((0, -1, 0)); tilt = .62 if F else .66; nz = NB.z + (.010 if F else .004); cut(Vector((0, NB.y, nz)), Vector((0, -tilt, 1)).normalized())          # crew neck: lower in front
armg = {i for i, n in gn.items() if n.startswith(('upperarm', 'lowerarm', 'hand', 'index', 'middle', 'ring', 'pinky', 'thumb'))}; isarm = lambda v: sum(w for i, w in v[dl].items() if i in armg) > .5
tv = [v for v in bm.verts if not isarm(v)]; ts = set(tv); bmesh.ops.bisect_plane(bm, geom=tv + [e for e in bm.edges if e.verts[0] in ts and e.verts[1] in ts] + [f for f in bm.faces if all(v in ts for v in f.verts)], plane_co=Vector((0, 0, HIP - .04)), plane_no=Vector((0, 0, -1)), clear_outer=True, dist=1e-5)          # only the body: long arms hang lower than the waist
for s in 'lr': d = (WR[s] - EL[s]).normalized(); cut(WR[s] - d * .012, d)
loops('cut'); sh = [v for v in bm.verts]; seen = set(); isl = []          # keep the biggest island
for v in bm.verts:
    if v in seen: continue
    st, comp = [v], []; seen.add(v)
    while st:
        a = st.pop(); comp.append(a)
        for e in a.link_edges:
            b = e.other_vert(a)
            if b not in seen: seen.add(b); st.append(b)
    isl.append(comp)
isl.sort(key=len, reverse=True); bmesh.ops.delete(bm, geom=[v for c in isl[1:] for v in c], context='VERTS'); print('KNIT islands', [len(c) for c in isl][:5])
from mathutils.bvhtree import BVHTree
cb = bmesh.new(); cb.from_mesh(C.data); cb.transform(C.matrix_world); tree = BVHTree.FromBMesh(cb)
def lay(bm, rounds, inner, room_body=.009):          # pull it tight like knit, never closer to the skin than `room`
    rim = {v for v in bm.verts if v.is_boundary}; free = [v for v in bm.verts if v not in rim]
    for _ in range(rounds):
        for _ in range(inner): bmesh.ops.smooth_vert(bm, verts=free, factor=.5, use_axis_x=True, use_axis_y=True, use_axis_z=True)
        bm.normal_update()
        for v in free:
            room = room_body + (.006 if v.co.z < HIP + .30 else 0); h, n, i, d = tree.find_nearest(v.co); s_ = (v.co - h).dot(n)
            if s_ < room: v.co += n * (room - s_)
        for v in rim:
            h, n, i, d = tree.find_nearest(v.co); s_ = (v.co - h).dot(n)
            if s_ < .005: v.co += n * (.005 - s_)
edge0 = {v for v in bm.verts if v.is_boundary}
for dist in (.008, .013, .017):          # merge the tight rings of points the body has, so the knit is even
    vs = [v for v in bm.verts if v not in edge0 and not any(e.other_vert(v) in edge0 for e in v.link_edges) and min(e.calc_length() for e in v.link_edges) < dist]; bmesh.ops.remove_doubles(bm, verts=vs, dist=dist); edge0 = {v for v in bm.verts if v.is_boundary}
print('EVEN', len(bm.verts)); loops('even'); bmesh.ops.subdivide_edges(bm, edges=bm.edges[:], cuts=1, use_grid_fill=True); bmesh.ops.triangulate(bm, faces=[f for f in bm.faces if len(f.verts) > 4]); lay(bm, 26, 5, .009 if F else .012)
loops('laid'); bm.to_mesh(G.data); bm.free(); src = G; src.name = 'cutout'
# ---- an even weave: same shape, new regular squares
G = src.copy(); G.data = src.data.copy(); G.name = 'knit'; G.modifiers.clear(); sc.collection.objects.link(G); [o.select_set(False) for o in bpy.context.selected_objects]; view.objects.active = G; G.select_set(True); G.vertex_groups.clear(); G.data.shape_keys and G.shape_key_clear()
for g in src.vertex_groups: G.vertex_groups.new(name=g.name)
dt = G.modifiers.new('dt', 'DATA_TRANSFER'); dt.object = src; dt.use_vert_data = True; dt.data_types_verts = {'VGROUP_WEIGHTS'}; dt.vert_mapping = 'POLYINTERP_NEAREST'; dt.layers_vgroup_select_src = 'ALL'; dt.layers_vgroup_select_dst = 'NAME'; bpy.ops.object.modifier_apply(modifier='dt'); m = G.modifiers.new('arm', 'ARMATURE'); m.object = rig
bm = bmesh.new(); bm.from_mesh(G.data); bmesh.ops.triangulate(bm, faces=[f for f in bm.faces if len(f.verts) > 4]); lay(bm, 3, 2); rim = {v for v in bm.verts if v.is_boundary}
bm.normal_update(); pin = {}
for v in bm.verts:
    q = v.co; zn = (q - Vector((0, NB.y, nz))).dot(Vector((0, -tilt, 1)).normalized()); wr = min((q - WR[s]).length for s in 'lr'); p = 0
    p = max(p, 1 - max(0, min(1, (-zn - .004) / .022)))          # the neck band stays put
    
    for s_ in 'lr':
        ax = (WR[s_] - EL[s_]).normalized(); t = (WR[s_] - q).dot(ax); far = ((q - WR[s_]) + ax * t).length
        if t < .06 and far < .09: p = max(p, 1 - max(0, min(1, (t - .020) / .022)))
    p = max(p, 0); p = max(p, .8 * (1 - max(0, min(1, (q.z - (HIP - .04)) / .03)))); pin[v.index] = p
bm.to_mesh(G.data); pins = [0.] * len(bm.verts); bm.verts.index_update()
for v in bm.verts: pins[v.index] = pin.get(v.index, 0)
bm.free(); pg = G.vertex_groups.new(name='pin'); [pg.add([i], w, 'REPLACE') for i, w in enumerate(pins) if w > 0]
[setattr(p, 'use_smooth', True) for p in G.data.polygons]; print('KNIT', len(G.data.vertices), 'verts', len(G.data.polygons), 'faces')
lg = {g.index for g in C.vertex_groups if g.name.startswith(('thigh', 'calf', 'foot', 'ball'))}; bm = bmesh.new(); bm.from_mesh(C.data); dl = bm.verts.layers.deform.active; bmesh.ops.delete(bm, geom=[v for v in bm.verts if sum(w for i, w in v[dl].items() if i in lg) > .5], context='VERTS'); bm.to_mesh(C.data); bm.free()          # no lap: the hands sweep past it
co = C.modifiers.new('col', 'COLLISION'); C.collision.thickness_outer = .0035; C.collision.thickness_inner = .02; C.collision.cloth_friction = 12; C.collision.damping = .5
bpy.ops.mesh.primitive_cube_add(size=1); D = bpy.context.object; D.name = 'desk'; D.scale = (1.6, .8, .04); D.location = (0, -.11 - .40, .40 - .02); D.keyframe_insert('location', frame=46); D.location.z = DESK - .02; D.keyframe_insert('location', frame=70); D.modifiers.new('col', 'COLLISION'); D.collision.thickness_outer = .002; D.collision.cloth_friction = 20
if 'dry' in sys.argv: sys.exit()
cl = G.modifiers.new('cloth', 'CLOTH'); q = cl.settings; q.quality = 6; q.mass = .38; q.air_damping = 1.2; q.tension_stiffness = 18; q.compression_stiffness = 10; q.shear_stiffness = 6; q.bending_stiffness = .9 if F else 1.6; q.tension_damping = 8; q.compression_damping = 8; q.shear_damping = 5; q.bending_damping = .6; q.shrink_min = -.045 if F else -.06; q.vertex_group_mass = 'pin'; q.pin_stiffness = 1.0
cc = cl.collision_settings; cc.use_collision = True; cc.collision_quality = 2; cc.distance_min = .004; cc.use_self_collision = True; cc.self_distance_min = .004; END = 104; cl.point_cache.frame_start = 1; cl.point_cache.frame_end = END; sc.frame_start = 1; sc.frame_end = END
for f in range(1, END + 1):
    sc.frame_set(f)
    if f % 8 == 1: print("frame", f, "%.0f s" % (time.time() - T0), flush=True)
print('SIM %.0f s' % (time.time() - T0)); dg = bpy.context.evaluated_depsgraph_get(); me = bpy.data.meshes.new_from_object(G.evaluated_get(dg), preserve_all_data_layers=True, depsgraph=dg); K = bpy.data.objects.new('sweater', me); sc.collection.objects.link(K)
for g in G.vertex_groups: K.vertex_groups.new(name=g.name)
zz = np.array([v.co for v in me.vertices]); print('SWEATER box', zz.min(0), zz.max(0)); bpy.data.objects.remove(G); bpy.data.objects.remove(src); C.hide_render = True; C.modifiers.remove(C.modifiers['col']); D.modifiers.remove(D.modifiers['col'])
sc['dn'] = dn; sc['neck'] = [NB.y, nz, tilt]; bpy.ops.wm.save_as_mainfile(filepath=ROOT + '/out/%s_dressed.blend' % who)
# ---- a look
sk = [PACK + 'skins/%s/%s' % (S['skin'], f) for f in os.listdir(PACK + 'skins/' + S['skin']) if 'diffuse' in f][0]; dress(body, mat('skin', rough=.46, image=tex(sk), sss=1)); dress(K, mat('knit', (.05, .20, .21) if F else (.07, .09, .16), .85)); dress(D, mat('d', (.45, .30, .18), .4)); s = K.modifiers.new('s', 'SUBSURF'); s.levels = s.render_levels = 1
for p in body.data.polygons: p.use_smooth = True
w = bpy.data.worlds.new('w'); sc.world = w; w.use_nodes = True; w.node_tree.nodes['Background'].inputs[0].default_value = (.55, .62, .72, 1); w.node_tree.nodes['Background'].inputs[1].default_value = .35; e = Vector((0, -.12, 1.0)); area(e + Vector((-1.3, -1.6, 1.2)), e, 60, .8, (1, .93, .84)); area(e + Vector((1.5, -1, .3)), e, 12, 1.0)
shoot(ROOT + '/out/dress_%s_f.png' % who, e + Vector((0, -2.6, .15)), e, 85, 600, 560, 32); shoot(ROOT + '/out/dress_%s_q.png' % who, e + Vector((1.5, -2.1, .6)), e, 85, 600, 560, 32); print('ALL %.0f s' % (time.time() - T0))
