# Inventor options: fit a sweatshirt + jeans + real shoes onto one built MetaHuman body (the MetaHuman 5.8 wardrobe on this MSI
# only has the default tee + shorts). Garments come from the CC0 MakeHuman/MPFB pack (male_casualsuit02 = long-sleeve top + jeans,
# shoesNN), re-textured here (no logo, sweatshirt knit + ribbing, jeans wash per option).
# How the fit works: an MPFB body is posed to the MetaHuman's joint directions, scaled to its height, then shrink-wrapped onto
# the MetaHuman body; the garments ride along through Surface Deform, are pushed outside the skin, get the MetaHuman's skin
# weights (Data Transfer) and are exported on the MetaHuman skeleton -> assets/<id>/garments.fbx (+ garments.blend for edits).
#   blender -b --python fit_garments.py -- <ID>
import bpy, os, sys, json, math, bmesh
import numpy as np
from mathutils import Vector, Matrix, Quaternion
from bl_ext.user_default.mpfb.services.humanservice import HumanService
from bl_ext.user_default.mpfb.services.locationservice import LocationService
from bl_ext.user_default.mpfb.services.assetservice import AssetService

ID = sys.argv[sys.argv.index("--") + 1] if "--" in sys.argv else "A"
HERE = os.environ.get("INV_HERE", "C:/Users/lilli/AI-Shared/projects/heartbeat-tv/field-trip-series/characters/inventor")   # v4: INV_HERE=characters/woman for Lead_W
O = json.load(open(HERE + "/scripts/options.json"))[ID]
AS = "%s/assets/%s" % (HERE, ID)
DATA = LocationService.get_user_data(); A = lambda *p: os.path.join(DATA, *p)
def P(*m): print("FIT", ID, "|", *m, flush=True)

bpy.ops.wm.read_factory_settings(use_empty=True)
AssetService.update_all_asset_lists()

# ---------------- 1. the MetaHuman body (FBX from Unreal, cm -> we work in metres)
bpy.ops.import_scene.fbx(filepath=AS + "/SKM_body.fbx", use_anim=False, ignore_leaf_bones=True, automatic_bone_orientation=False)
mh_arm = next(o for o in bpy.context.scene.objects if o.type == "ARMATURE")
mh_body = next(o for o in bpy.context.scene.objects if o.type == "MESH")
mh_arm.name = "MH_Armature"; mh_body.name = "MH_Body"
bpy.context.view_layer.update()
def world_verts(ob):
    dg = bpy.context.evaluated_depsgraph_get(); e = ob.evaluated_get(dg); me = e.to_mesh()
    v = np.array([(e.matrix_world @ x.co)[:] for x in me.vertices]); e.to_mesh_clear(); return v
V = world_verts(mh_body)
P("MH body verts", len(V), "min", V.min(0).round(3), "max", V.max(0).round(3), "arm scale", tuple(mh_arm.scale), "rot", tuple(mh_arm.rotation_euler))
def mhj(n):
    b = mh_arm.data.bones[n]; return mh_arm.matrix_world @ b.head_local
J = {k: mhj(k) for k in ("pelvis", "spine_05", "neck_01", "neck_02", "upperarm_l", "lowerarm_l", "hand_l", "upperarm_r", "lowerarm_r", "hand_r",
                          "thigh_l", "calf_l", "foot_l", "ball_l", "thigh_r", "calf_r", "foot_r", "ball_r")}
for k, v in J.items(): P("MHJ", k, tuple(round(x, 3) for x in v))
H_mh = V[:, 2].max() - V[:, 2].min()
# facing: toes are in front of the ankles
fwd = (J["ball_l"] + J["ball_r"] - J["foot_l"] - J["foot_r"]); fwd.z = 0; fwd.normalize(); P("MH forward", tuple(round(x, 2) for x in fwd), "height", round(H_mh, 3))

# ---------------- 2. an MPFB body + the garments, posed like the MetaHuman
macro = {"gender": 1.0, "age": 0.5, "muscle": 0.5, "weight": float(O.get("mpfb_weight", 0.5)), "proportions": 0.5, "height": 0.5,
         "cupsize": 0.5, "firmness": 0.5, "race": {"asian": 0.33, "caucasian": 0.33, "african": 0.34}}
base = HumanService.create_human(scale=0.1, macro_detail_dict=macro); base.name = "MP_Body"
rig = HumanService.add_builtin_rig(base, "default") or next(o for o in bpy.data.objects if o.type == "ARMATURE" and o != mh_arm)
cloth = HumanService.add_mhclo_asset(A("clothes", "male_casualsuit02", "male_casualsuit02.mhclo"), base, asset_type="Clothes", subdiv_levels=0, material_type="MAKESKIN")
shoes = HumanService.add_mhclo_asset(A("clothes", O["shoes"], O["shoes"] + ".mhclo"), base, asset_type="Clothes", subdiv_levels=0, material_type="MAKESKIN")
cloth.name = "MP_Clothes"; shoes.name = "MP_Shoes"
bpy.context.view_layer.update()
# MPFB faces -Y; turn the rig so it faces the MetaHuman's forward
yaw = math.atan2(fwd.y, fwd.x) - math.atan2(-1.0, 0.0)
rig.rotation_euler.z += yaw; bpy.context.view_layer.update()
def mpj(n): return rig.matrix_world @ rig.pose.bones[n].head
def aim(bone, child_head_bone, target_dir):
    """rotate pose bone so (bone.head -> child.head) points along target_dir (world)."""
    pb = rig.pose.bones[bone]; h = rig.matrix_world @ pb.head; cur = (mpj(child_head_bone) - h).normalized()
    q = cur.rotation_difference(target_dir.normalized())
    R = Matrix.Translation(h) @ q.to_matrix().to_4x4() @ Matrix.Translation(-h)
    pb.matrix = rig.matrix_world.inverted() @ R @ rig.matrix_world @ pb.matrix; bpy.context.view_layer.update()
for s, S in (("l", ".L"), ("r", ".R")):
    # MetaHuman _l is the character's left; MPFB .L is also the character's left
    aim("upperarm01" + S, "lowerarm01" + S, J["lowerarm_" + s] - J["upperarm_" + s])
    aim("lowerarm01" + S, "wrist" + S, J["hand_" + s] - J["lowerarm_" + s])
    aim("upperleg01" + S, "lowerleg01" + S, J["calf_" + s] - J["thigh_" + s])
    aim("lowerleg01" + S, "foot" + S, J["foot_" + s] - J["calf_" + s])
    aim("foot" + S, "toe3-1" + S, J["ball_" + s] - J["foot_" + s])
P("posed; MP wrist L", tuple(round(x, 3) for x in mpj("wrist.L")))

def bake(ob, name):
    """evaluated mesh (armature + masks) -> new plain object in world space"""
    dg = bpy.context.evaluated_depsgraph_get(); e = ob.evaluated_get(dg)
    me = bpy.data.meshes.new_from_object(e, preserve_all_data_layers=True, depsgraph=dg); me.transform(e.matrix_world)
    o = bpy.data.objects.new(name, me); bpy.context.scene.collection.objects.link(o); return o
# body without helper geometry
for m in base.modifiers:
    if m.type == "MASK" and m.name.startswith("Delete."): m.show_viewport = False   # keep the full skin (garments bind to it)
mk = base.modifiers.new("onlybody", "MASK"); mk.vertex_group = "body"
mp = bake(base, "MP_Posed"); cl = bake(cloth, "Clothes"); sh = bake(shoes, "Shoes")
for o in (base, cloth, shoes, rig): o.hide_set(True); o.hide_render = True
# copy materials over
cl.data.materials.clear(); [cl.data.materials.append(m) for m in cloth.data.materials]
sh.data.materials.clear(); [sh.data.materials.append(m) for m in shoes.data.materials]

# scale + place: match height and the pelvis point
# scale: match the foot -> neck span (the MetaHuman body mesh stops at the neck)
mh_span = J["neck_01"].z - (J["foot_l"].z + J["foot_r"].z) / 2
mp_span = mpj("neck01").z - (mpj("foot.L").z + mpj("foot.R").z) / 2
k = mh_span / mp_span; H_mp = mp_span
pel_mp = (mpj("upperleg01.L") + mpj("upperleg01.R")) / 2
pel_mh = (J["thigh_l"] + J["thigh_r"]) / 2
T = Matrix.Translation(pel_mh) @ Matrix.Scale(k, 4) @ Matrix.Translation(-pel_mp)
for o in (mp, cl, sh): o.data.transform(T)
P("scale", round(k, 3), "MP height", round(H_mp, 3))

# close the small openings in the garment (the jeans' front pocket mouths showed skin through them; MPFB hides the skin there)
bm = bmesh.new(); bm.from_mesh(cl.data)
bnd = set(e for e in bm.edges if e.is_boundary); loops = []
while bnd:
    e0 = bnd.pop(); grp = {e0}; stack = [e0]
    while stack:
        e = stack.pop()
        for v in e.verts:
            for e2 in v.link_edges:
                if e2 in bnd: bnd.discard(e2); grp.add(e2); stack.append(e2)
    loops.append(grp)
# the scaled-in-place bake is not yet in MH space: pockets are the small loops around the hips (MPFB z ~0.8-1.0 m)
keep = []
for grp in loops:
    zs = [v.co.z for e in grp for v in e.verts]; zc = sum(zs) / len(zs)
    if len(grp) <= int(O.get("hole_sides", 28)) and 0.6 < zc < 1.1: keep.extend(grp)
res = bmesh.ops.holes_fill(bm, edges=keep, sides=int(O.get("hole_sides", 28)))
uvl = bm.loops.layers.uv.active; newf = set(res["faces"])
for f in newf:
    for lp in f.loops:
        others = [l2[uvl].uv for l2 in lp.vert.link_loops if l2.face not in newf]
        if others: lp[uvl].uv = sum(others, Vector((0, 0))) / len(others)
bm.to_mesh(cl.data); bm.free(); cl.data.update(); P("holes filled", len(res["faces"]))
# ---------------- 3. morph MP body onto the MetaHuman body; garments follow by Surface Deform
# per-part morph (arms snap only to arms, legs to legs, the rest to the torso) - one nearest-surface wrap over the whole body
# smears the armpits into webs
def part_of(bone):
    b = bone.lower()
    side = "l" if (b.endswith("_l") or b.endswith(".l")) else ("r" if (b.endswith("_r") or b.endswith(".r")) else "")
    if not side: return "torso"
    if any(k in b for k in ("upperarm", "lowerarm", "hand", "wrist", "finger", "metacarpal", "thumb", "index", "middle", "ring", "pinky")): return "arm_" + side
    if any(k in b for k in ("thigh", "calf", "foot", "ball", "upperleg", "lowerleg", "toe", "bigtoe", "littletoe")): return "leg_" + side
    return "torso"
PARTS = ("torso", "arm_l", "arm_r", "leg_l", "leg_r")
MHW = mh_body.copy(); MHW.data = mh_body.data.copy(); MHW.name = "MH_World"; bpy.context.scene.collection.objects.link(MHW)
MHW.modifiers.clear(); MHW.parent = None; MHW.data.transform(mh_body.matrix_world); MHW.matrix_world = Matrix.Identity(4); MHW.hide_render = True
def classify(ob, groups, bones):
    names = [g.name for g in groups]; isb = [n in bones for n in names]; out = []
    for v in ob.data.vertices:
        best, w = "torso", 0.0
        for g in v.groups:
            if g.group < len(names) and isb[g.group] and g.weight > w: best, w = part_of(names[g.group]), g.weight
        out.append(best)
    return out
# the baked MP mesh loses its weights; its vertices are the base vertices of group "body", in order
gi = base.vertex_groups["body"].index
base_part = classify(base, base.vertex_groups, set(b.name for b in rig.data.bones))
mp_part = [base_part[v.index] for v in base.data.vertices if any(g.group == gi and g.weight > 0 for g in v.groups)]
assert len(mp_part) == len(mp.data.vertices), (len(mp_part), len(mp.data.vertices))
mh_part = classify(mh_body, mh_body.vertex_groups, set(b.name for b in mh_arm.data.bones))
# v4 (design round 11/29, round body): cloth bridges hollows. Fill the body's torso hollows (under / between the chest, the
# belly crease, the small of the back) in the copy the clothes are fitted to - only outward moves, so convex shapes stay -
# and the sweatshirt drapes over the chest and belly instead of outlining them. The Unreal body itself is unchanged.
if int(O.get("fill_hollows", 0)):
    _me = mh_body.data; _me.update(); _nb = [[] for _ in _me.vertices]
    for e in _me.edges: a_, b_ = e.vertices; _nb[a_].append(b_); _nb[b_].append(a_)
    _co = np.array([v.co[:] for v in _me.vertices]); _n = np.array([v.normal[:] for v in _me.vertices])
    _W = mh_body.matrix_world; _wz = np.array([(_W @ v.co).z for v in _me.vertices]); _wx = np.array([abs((_W @ v.co).x) for v in _me.vertices])
    _zl = (J["thigh_l"].z + J["thigh_r"].z) / 2 + 0.02; _zt = J["neck_01"].z - 0.07
    _rw = np.clip(np.minimum((_wz - _zl) / 0.05, (_zt - _wz) / 0.05), 0, 1) * np.clip((0.24 - _wx) / 0.04, 0, 1)
    _rw *= np.array([1.0 if mh_part[i] == "torso" else 0.0 for i in range(len(_co))]) if "mh_part" in globals() else 1.0
    _moved = 0.0; _sc = mh_body.matrix_world.to_scale().x; _cap = float(O.get("fill_max", 0.03)) / _sc; _co0 = _co.copy()
    _bd = np.zeros(len(_co), bool)
    for e in _me.edges:
        if e.is_loose: continue
    _ec = {}
    for p_ in _me.polygons:
        for k_ in p_.edge_keys: _ec[k_] = _ec.get(k_, 0) + 1
    for (a_, b_), c_ in _ec.items():
        if c_ == 1: _bd[a_] = _bd[b_] = True
    _rw = np.where(_bd, 0.0, _rw)
    _nbi = [np.array(nb, int) for nb in _nb]
    if O.get("fill_mode", "ring") == "smooth":
        # v4b: a heavily smoothed copy of the torso is the "fabric hull"; every vertex below it (along its normal) is lifted to it
        _cs = _co.copy()
        for _it in range(int(O.get("fill_hollows", 0))):
            _avg = np.array([_cs[nb].mean(0) if len(nb) else _cs[i] for i, nb in enumerate(_nbi)])
            _cs = _cs + (_avg - _cs) * (_rw[:, None] * 0.7)
        _off = ((_cs - _co0) * _n).sum(1); _co = _co0 + _n * (np.clip(_off, 0, _cap) * _rw)[:, None]
    else:
      for _it in range(int(O.get("fill_hollows", 0))):
        _avg = np.array([_co[nb].mean(0) if len(nb) else _co[i] for i, nb in enumerate(_nbi)])
        _d = ((_avg - _co) * _n).sum(1); _d = np.where(_d > 0, _d, 0.0) * _rw * 0.6
        _co = _co + _n * _d[:, None]
        _off = ((_co - _co0) * _n).sum(1); _co = _co0 + _n * np.clip(_off, 0, _cap)[:, None]
    _moved = float((((_co - _co0) * _n).sum(1)).max() * _sc)
    for i, v in enumerate(_me.vertices): v.co = _co[i]
    _me.update(); _old = MHW.data; MHW.data = mh_body.data.copy(); MHW.data.transform(mh_body.matrix_world); bpy.data.meshes.remove(_old)
    P("hollows filled x%d (max fill %.4f m)" % (int(O.get("fill_hollows", 0)), _moved))
# pre-align limbs: slide each MP limb (and the garment on it) so its joints sit on the MetaHuman's joints (directions already
# match from the posing); otherwise the nearest-surface snap collapses a sleeve onto one side of a thicker / offset arm
RB = set(b.name for b in rig.data.bones)
TJ = lambda n: T @ mpj(n)
CH = {"arm_l": (("upperarm01.L", "lowerarm01.L", "wrist.L"), ("upperarm_l", "lowerarm_l", "hand_l")),
      "arm_r": (("upperarm01.R", "lowerarm01.R", "wrist.R"), ("upperarm_r", "lowerarm_r", "hand_r")),
      "leg_l": (("upperleg01.L", "lowerleg01.L", "foot.L"), ("thigh_l", "calf_l", "foot_l")),
      "leg_r": (("upperleg01.R", "lowerleg01.R", "foot.R"), ("thigh_r", "calf_r", "foot_r"))}
CHV = {pt: ([TJ(a) for a in mp_names], [J[b] for b in mh_names]) for pt, (mp_names, mh_names) in CH.items()}
def ss(e0, e1, x): x = min(1.0, max(0.0, (x - e0) / (e1 - e0))); return x * x * (3 - 2 * x)
def limb_shift(p, pt):
    (A0, A1, A2), (B0, B1, B2) = CHV[pt]
    d1 = A1 - A0; t = (p - A0).dot(d1) / d1.length_squared
    if t <= 1.0:
        tc = max(0.0, t); sh = (B0 - A0) + tc * ((B1 - B0) - (A1 - A0))
        return sh * ss(-0.05, 0.3, t)          # fade in from the shoulder / hip so the torso seam does not tear
    d2 = A2 - A1; t2 = (p - A1).dot(d2) / d2.length_squared
    return (B1 - A1) + min(t2, 1.0) * ((B2 - B1) - (A2 - A1))
OFF_L = CHV["arm_l"][1][0] - CHV["arm_l"][0][0]; OFF_R = CHV["arm_r"][1][0] - CHV["arm_r"][0][0]
Z_HIP = (J["thigh_l"].z + J["thigh_r"].z) / 2; Z_SH = (J["upperarm_l"].z + J["upperarm_r"].z) / 2
def torso_shift(p):
    off = OFF_L if p.x >= 0 else OFF_R; k = ss(Z_HIP, Z_SH, p.z); fx = min(1.0, abs(p.x) / max(abs(CHV["arm_l"][1][0].x), 0.05))
    return Vector((off.x * fx, (OFF_L.y + OFF_R.y) / 2, (OFF_L.z + OFF_R.z) / 2)) * k
def prealign(o, parts):
    for v, pt in zip(o.data.vertices, parts):
        p = v.co.copy()
        if pt in CHV:
            sh_ = limb_shift(p, pt)
            if pt.startswith("arm"): sh_ = sh_ + torso_shift(p) * (1 - ss(-0.05, 0.3, (p - CHV[pt][0][0]).dot(CHV[pt][0][1] - CHV[pt][0][0]) / (CHV[pt][0][1] - CHV[pt][0][0]).length_squared))
            v.co += sh_
        else: v.co += torso_shift(p)
    o.data.update()
for pt, ((A0, A1, A2), (B0, B1, B2)) in CHV.items(): P("prealign", pt, "joint offsets", round((B0 - A0).length, 3), round((B1 - A1).length, 3), round((B2 - A2).length, 3))
prealign(mp, mp_part)
cl_parts = classify(cloth, cloth.vertex_groups, RB); prealign(cl, cl_parts)
shoe_parts = classify(shoes, shoes.vertex_groups, RB); prealign(sh, shoe_parts)

P("parts MP", {k: mp_part.count(k) for k in PARTS}, "MH", {k: mh_part.count(k) for k in PARTS})
for pt in PARTS:
    # MH part as its own target mesh
    o = mh_body.copy(); o.data = mh_body.data.copy(); o.name = "MH_" + pt; bpy.context.scene.collection.objects.link(o)
    o.modifiers.clear(); o.parent = None; o.data.transform(mh_body.matrix_world); o.matrix_world = Matrix.Identity(4)   # world metres (shrinkwrap offsets are in target space)
    bm = bmesh.new(); bm.from_mesh(o.data); bm.verts.ensure_lookup_table()
    bmesh.ops.delete(bm, geom=[bm.verts[i] for i, q in enumerate(mh_part) if q != pt], context="VERTS"); bm.to_mesh(o.data); bm.free()
    o.hide_render = True
    vg = mp.vertex_groups.new(name="P_" + pt); vg.add([i for i, q in enumerate(mp_part) if q == pt], 1.0, "REPLACE")
    sw = mp.modifiers.new("toMH_" + pt, "SHRINKWRAP"); sw.target = o; sw.wrap_method = "NEAREST_SURFACEPOINT"; sw.vertex_group = "P_" + pt
    if os.environ.get("FIT_STOP") == "pose": sw.show_viewport = False; sw.show_render = False
# garments follow the morph PART BY PART: each garment vertex takes the inverse-distance average displacement of its 6
# nearest MP-body vertices of the same part (a sleeve only follows the arm, never the torso next to it)
from mathutils import kdtree
mp_orig = [v.co.copy() for v in mp.data.vertices]
dg = bpy.context.evaluated_depsgraph_get(); me_m = mp.evaluated_get(dg).to_mesh()
disp = [me_m.vertices[i].co - mp_orig[i] for i in range(len(mp_orig))]; mp.evaluated_get(dg).to_mesh_clear()
trees = {}
for pt in PARTS:
    idx = [i for i, q in enumerate(mp_part) if q == pt]; t = kdtree.KDTree(len(idx))
    for i in idx: t.insert(mp_orig[i], i)
    t.balance(); trees[pt] = t
def part_weights(ob, bones):
    names = [g.name for g in ob.vertex_groups]; pw = []
    pmap = [part_of(n) if n in bones else None for n in names]
    for v in ob.data.vertices:
        d = {}
        for g in v.groups:
            if g.group < len(pmap) and pmap[g.group] and g.weight > 0: d[pmap[g.group]] = d.get(pmap[g.group], 0) + g.weight
        t = sum(d.values()) or 1.0; pw.append({k: x / t for k, x in d.items()} or {"torso": 1.0})
    return pw
def follow(o, src_obj, bones):
    """blend the displacement of each part by the vertex's own skin-weight share (no tears where parts meet)"""
    parts = classify(src_obj, src_obj.vertex_groups, bones); pws = part_weights(src_obj, bones)
    for v, pw in zip(o.data.vertices, pws):
        tot = Vector()
        for pt, wp in pw.items():
            if wp < 0.02: continue
            hits = trees[pt].find_n(v.co, 6); acc = Vector(); ws = 0.0
            for co, i, dist in hits: w = 1.0 / (dist + 1e-4) ** 2; acc += disp[i] * w; ws += w
            if ws: tot += (acc / ws) * wp
        v.co += tot
    o.data.update(); P("followed", o.name, {q: parts.count(q) for q in PARTS}); return parts
cl_parts = follow(cl, cloth, RB)
# more vertices for the push-outs (the low-poly jeans let the thigh poke through between vertices)
old_co = [v.co.copy() for v in cl.data.vertices]
sub_ = cl.modifiers.new("sub", "SUBSURF"); sub_.levels = int(O.get("garment_subd", 1)); sub_.subdivision_type = "CATMULL_CLARK"; sub_.uv_smooth = "PRESERVE_BOUNDARIES"
with bpy.context.temp_override(object=cl, active_object=cl): bpy.ops.object.modifier_apply(modifier="sub")
kt = kdtree.KDTree(len(old_co))
for i, c in enumerate(old_co): kt.insert(c, i)
kt.balance(); cl_parts = [cl_parts[kt.find(v.co)[1]] for v in cl.data.vertices]; P("garment subdivided", len(cl.data.vertices))
# shoes: per foot, a box map from the MP foot to the MetaHuman foot (+ a little room), so the whole foot is inside the shoe
mhV = np.array([(mh_body.matrix_world @ v.co)[:] for v in mh_body.data.vertices]); mpV = np.array([c[:] for c in mp_orig])
mh_pt = np.array(mh_part); mp_pt = np.array(mp_part)
shoe_parts = classify(shoes, shoes.vertex_groups, RB)
def push_out(o, parts, off):
    """per part: keep the garment outside ITS body part (arm verts outside the arm, not pushed onto the torso)"""
    for pt in PARTS:
        idx = [i for i, q in enumerate(parts) if q == pt]
        if not idx: continue
        g = o.vertex_groups.get("P_" + pt) or o.vertex_groups.new(name="P_" + pt); g.add(idx, 1.0, "REPLACE")
        m = o.modifiers.new("out_" + pt, "SHRINKWRAP"); m.target = bpy.data.objects["MH_" + pt]; m.wrap_method = "NEAREST_SURFACEPOINT"
        m.wrap_mode = "OUTSIDE"; m.offset = off; m.vertex_group = g.name
        with bpy.context.temp_override(object=o, active_object=o): bpy.ops.object.modifier_apply(modifier=m.name)
    for pt in PARTS:
        g = o.vertex_groups.get("P_" + pt)
        if g: o.vertex_groups.remove(g)
for side, pt in (("l", "leg_l"), ("r", "leg_r")):
    zc_mh = J["foot_" + side].z + 0.025; zc_mp = zc_mh
    a = mhV[(mh_pt == pt) & (mhV[:, 2] < zc_mh)]; b = mpV[(mp_pt == pt) & (mpV[:, 2] < zc_mp)]
    amin, amax = a.min(0), a.max(0); bmin, bmax = b.min(0), b.max(0)
    sa = mhV[(mh_pt == pt) & (mhV[:, 2] < 0.035)]; sb = mpV[(mp_pt == pt) & (mpV[:, 2] < 0.035)]
    sc = (amax - amin) / np.maximum(bmax - bmin, 1e-4); sc[2] = min(max(sc[2], 1.0), 1.15)
    idx = [i for i, q in enumerate(shoe_parts) if q == pt]
    # v2: map the shoe's own footprint straight onto the MetaHuman foot + a set margin (v1 scaled from the MPFB foot and came
    # out too wide on B, with the heel skin showing under / behind the shoe). Forward is -Y here (toes at the min-Y end).
    S = np.array([sh.data.vertices[i].co[:] for i in idx]); smin, smax = S.min(0), S.max(0)
    MX, MT, MH_ = float(O.get("shoe_side", 0.006)), float(O.get("shoe_toe", 0.014)), float(O.get("shoe_heel", 0.010))
    SOLE = float(O.get("sole", 0.014))
    tx0, tx1 = amin[0] - MX, amax[0] + MX; ty0, ty1 = amin[1] - MT, amax[1] + MH_
    fz = amin[2]; sole_mp = max(0.0, bmin[2] - smin[2])   # MPFB sole below its foot
    zsc = sc[2]
    for i in idx:
        v = np.array(sh.data.vertices[i].co[:])
        n = np.array([tx0 + (v[0] - smin[0]) / max(smax[0] - smin[0], 1e-4) * (tx1 - tx0),
                      ty0 + (v[1] - smin[1]) / max(smax[1] - smin[1], 1e-4) * (ty1 - ty0),
                      fz - SOLE + (v[2] - smin[2]) * zsc])
        sh.data.vertices[i].co = Vector(n.tolist())
    # level the sole: heel half and toe half each sit SOLE below the foot there (v1 left the heel skin showing under the shoe)
    S = np.array([sh.data.vertices[i].co[:] for i in idx]); ym = (S[:, 1].min() + S[:, 1].max()) / 2
    Fh = a[a[:, 1] > ym]; Ft = a[a[:, 1] <= ym]
    zh_t = (Fh[:, 2].min() if len(Fh) else fz) - SOLE; zt_t = (Ft[:, 2].min() if len(Ft) else fz) - SOLE
    bot = S[:, 2] < S[:, 2].min() + 0.012
    hh = S[bot & (S[:, 1] > ym)]; tt = S[bot & (S[:, 1] <= ym)]
    yh, yt = (hh[:, 1].mean(), tt[:, 1].mean()) if len(hh) and len(tt) else (ym + 0.1, ym - 0.1)
    dzh = zh_t - (hh[:, 2].min() if len(hh) else zh_t); dzt = zt_t - (tt[:, 2].min() if len(tt) else zt_t)
    for i in idx:
        v = sh.data.vertices[i].co; k_ = min(1.0, max(0.0, (v.y - yt) / max(yh - yt, 1e-3))); v.z += dzt + (dzh - dzt) * k_
    P("shoe", side, "sole levelled: heel dz %.4f toe dz %.4f" % (dzh, dzt))
    P("shoe", side, "foot MH", (amax - amin).round(3), "shoe", (smax - smin).round(3), "-> x", round(tx1 - tx0, 3), "y", round(ty1 - ty0, 3), "sole z", round(fz - SOLE, 4))
sh.data.update()
# garments sit outside the skin: jeans/shoes a little, the sweatshirt looser (fleece)
if os.environ.get("FIT_STOP", "") not in ("sd", "pose"):
    push_out(cl, cl_parts, 0.004); push_out(sh, shoe_parts, 0.004)
    # sweatshirt: puff the top part out a bit more than the jeans (UV v > 0.58 = top half of the atlas, or the sleeve column)
    uv = cl.data.uv_layers.active.data
    top_v = set()
    for poly in cl.data.polygons:
        us = [uv[i].uv for i in poly.loop_indices]; u = sum(x.x for x in us) / len(us); v = sum(x.y for x in us) / len(us)
        if v > 0.585 or u > 0.72: top_v.update(poly.vertices)
    cl.data.update()
    bm = bmesh.new(); bm.from_mesh(cl.data); bm.normal_update(); bm.verts.ensure_lookup_table()
    PUFF = float(O.get("puff", 0.008))
    for i in top_v: bm.verts[i].co += bm.verts[i].normal * PUFF
    bm.to_mesh(cl.data); bm.free()
    sm = cl.modifiers.new("smooth", "CORRECTIVE_SMOOTH"); sm.factor = 0.4; sm.iterations = 3
    with bpy.context.temp_override(object=cl, active_object=cl): bpy.ops.object.modifier_apply(modifier="smooth")
    # crew neck: relax the crumpled collar ring, then push out again
    nk = J["neck_01"]; ring = [v.index for v in cl.data.vertices if v.co.z > nk.z - 0.24 and (Vector((v.co.x - nk.x, v.co.y - nk.y, 0))).length < 0.24]
    g = cl.vertex_groups.new(name="collar"); g.add(ring, 1.0, "REPLACE")
    ls = cl.modifiers.new("collar", "LAPLACIANSMOOTH"); ls.vertex_group = "collar"; ls.iterations = 20; ls.lambda_factor = 0.8; ls.use_volume_preserve = True
    with bpy.context.temp_override(object=cl, active_object=cl): bpy.ops.object.modifier_apply(modifier="collar")
    # crew neck: pull the wide tee neckline in toward the neck (sweatshirts sit close at the neck)
    for i in ring:
        v = cl.data.vertices[i]; w = ss(nk.z - 0.22, nk.z - 0.08, v.co.z) * float(O.get("neck_pull", 0.0))
        v.co.x = nk.x + (v.co.x - nk.x) * (1 - w); v.co.y = nk.y + (v.co.y - nk.y) * (1 - w)
    # shoulders + neckline hug the body cleanly: weighted on-surface wrap (6 mm) over the collar ring, fading out downward
    gw = cl.vertex_groups.new(name="hug")
    for i in ring:
        v = cl.data.vertices[i]; gw.add([i], ss(nk.z - 0.24, nk.z - 0.14, v.co.z) * ss(0.24, 0.19, (Vector((v.co.x - nk.x, v.co.y - nk.y, 0))).length), "REPLACE")
    hw = cl.modifiers.new("hug", "SHRINKWRAP"); hw.target = MHW; hw.wrap_method = "NEAREST_SURFACEPOINT"; hw.wrap_mode = "ON_SURFACE"; hw.offset = 0.006; hw.vertex_group = "hug"
    with bpy.context.temp_override(object=cl, active_object=cl): bpy.ops.object.modifier_apply(modifier="hug")
    ls2 = cl.modifiers.new("collar2", "LAPLACIANSMOOTH"); ls2.vertex_group = "hug"; ls2.iterations = 6; ls2.lambda_factor = 0.5
    with bpy.context.temp_override(object=cl, active_object=cl): bpy.ops.object.modifier_apply(modifier="collar2")
    gg = cl.vertex_groups.get("hug")
    if gg: cl.vertex_groups.remove(gg)
    gg = cl.vertex_groups.get("collar")
    if gg: cl.vertex_groups.remove(gg)
    P("collar verts relaxed", len(ring))
    push_out(cl, cl_parts, float(O.get("garment_off", 0.007)))
    for o in (cl, sh):   # last: outside the whole body too (hip / shoulder skin that belongs to a neighbouring part)
        m = o.modifiers.new("outall", "SHRINKWRAP"); m.target = MHW; m.wrap_method = "NEAREST_SURFACEPOINT"; m.wrap_mode = "OUTSIDE"; m.offset = 0.003
        with bpy.context.temp_override(object=o, active_object=o): bpy.ops.object.modifier_apply(modifier="outall")
    P("top verts puffed", len(top_v))

# ---------------- 4. textures: sweatshirt knit (no logo, no stripes) + jeans wash; shoes keep their own
TEX = AS + "/tex"; os.makedirs(TEX, exist_ok=True)
CS = A("clothes", "male_casualsuit02")
def load(path):
    im = bpy.data.images.load(path); w, h = im.size; a = np.array(im.pixels[:], dtype=np.float32).reshape(h, w, 4)[::-1]  # top-down
    return im, a
def save(a, path):
    h, w = a.shape[:2]; im = bpy.data.images.new(os.path.basename(path), w, h, alpha=False); im.pixels[:] = a[::-1].ravel()
    im.filepath_raw = path; im.file_format = "PNG"; im.save(); return im
src_im, D = load(os.path.join(CS, "male_casualsuit02_diffuse.png")); H_, W_ = D.shape[:2]
rgb = D[..., :3]; yy, xx = np.mgrid[0:H_, 0:W_] / np.array([H_, W_]).reshape(2, 1, 1)
jeans = (xx < 0.745) & (yy > 0.405)
rng = np.random.default_rng(7)
def noise(scale, octs=3):
    out = np.zeros((H_, W_), np.float32)
    for o in range(octs):
        n = max(2, int(scale * 2 ** o)); g = rng.random((n + 1, n + 1)).astype(np.float32)
        gy = np.linspace(0, n, H_); gx = np.linspace(0, n, W_); iy = gy.astype(int).clip(0, n - 1); ix = gx.astype(int).clip(0, n - 1)
        fy = (gy - iy)[:, None]; fx = (gx - ix)[None, :]
        a = g[iy][:, ix]; b = g[iy][:, ix + 1]; c = g[iy + 1][:, ix]; d = g[iy + 1][:, ix + 1]
        out += ((a * (1 - fx) + b * fx) * (1 - fy) + (c * (1 - fx) + d * fx) * fy) / 2 ** o
    return out / out.max()
lum = rgb @ np.array([0.3, 0.59, 0.11], np.float32)
blue = (rgb[..., 2] > rgb[..., 0] + 0.12)
collar = blue & (rgb[..., 0] < 0.08) & (rgb[..., 2] > 0.35) & ~jeans
top_ok = blue & ~collar & ~jeans
med = np.median(lum[top_ok]); shade = np.where(top_ok, (lum / med).clip(0.78, 1.15), 1.0).astype(np.float32)
shade = np.where(~blue & ~jeans, 1.0, shade)       # logo / stripes -> plain fabric
sw = np.array(O["sweat"], np.float32)
knit = 0.93 + 0.07 * noise(220, 2); mott = 0.9 + 0.1 * noise(9, 3)
# v2: no luminance shading from the source tee (it carried the print outline + centre seam onto the chest)
shade = np.where(top_ok, 1.0 + 0.6 * (shade - 1.0) * 0.0, shade)
top = sw[None, None, :] * (knit * mott)[..., None]
rib = (0.82 + 0.1 * (np.sin(xx * W_ * 0.9) > 0))[..., None]
# (v2: no dark 'collar' texels - that mask also caught the print outline on the chest; the neck band is rebuilt as real rib)
jw = O.get("jeans", "mid")
if jw == "dark": jr = (rgb * np.array([0.42, 0.47, 0.62]) ** 1.0) ** 1.12
elif jw == "black": jr = rgb.mean(-1, keepdims=True) * np.array([0.34, 0.34, 0.37]) + rgb * 0.04   # v4 Lead_W: washed black denim
elif jw == "light": jr = 1 - (1 - rgb) * np.array([0.72, 0.72, 0.78]); jr = jr * 0.92 + jr.mean(-1, keepdims=True) * 0.08
else: jr = rgb
# v4: the source jeans carry a white label / pocket-lining patch (showed as a white blotch at the hip and shin): denim there
_jl = jr.mean(-1); _jmed = np.median(jr[jeans & (_jl < np.percentile(_jl[jeans], 90))], 0)
_hot = jeans & (_jl > np.median(_jl[jeans]) * 1.9 + 0.05)
jr = np.where(_hot[..., None], _jmed[None, None, :] * (0.9 + 0.1 * noise(40, 2))[..., None], jr); P("jeans bright texels replaced", int(_hot.sum()))
out = np.where(jeans[..., None], jr, top).clip(0, 1)
save(np.concatenate([out, np.ones((H_, W_, 1), np.float32)], -1), TEX + "/garment_diffuse.png")
import shutil
shutil.copy(os.path.join(CS, "male_casualsuit02_ao.png"), TEX + "/garment_ao.png")
# v2 normal map: keep the jeans' folds; give the sweatshirt (flat in the source) a fleece look - soft folds + fine knit
_, NM = load(os.path.join(CS, "male_casualsuit02_normal.png")); NM = NM[::NM.shape[0] // H_, ::NM.shape[1] // W_][:H_, :W_]
hgt = 0.55 * noise(5, 3) + 0.12 * noise(260, 1) + 0.05 * noise(700, 1)
gy, gx = np.gradient(hgt * float(O.get("fleece_bump", 6.0)))
fn = np.stack([-gx, gy, np.ones_like(gx)], -1); fn /= np.linalg.norm(fn, axis=-1, keepdims=True)
topm = (~jeans)[..., None]
NM3 = np.where(topm, fn * 0.5 + 0.5, NM[..., :3])
save(np.concatenate([NM3.astype(np.float32), np.ones((H_, W_, 1), np.float32)], -1), TEX + "/garment_normal.png")
SH = A("clothes", O["shoes"])
for f in os.listdir(SH):
    if f.endswith(".png"): shutil.copy(os.path.join(SH, f), TEX + "/" + f.replace(O["shoes"], "shoes"))
if O.get("sock_color"):   # v4: the MPFB shoes carry white socks that showed through the jeans at the shin -> dye them
    _si, _sa = load(TEX + "/shoes_diffuse.png"); _rgb = _sa[..., :3]; _l = _rgb.mean(-1); _sat = _rgb.max(-1) - _rgb.min(-1)
    _hh, _ww = _l.shape; _yy, _xx = np.mgrid[0:_hh, 0:_ww]
    _t = O.get("sock_tile", [0.75, 0.83, 1.0, 1.0])   # sock tile of the MPFB shoe atlas (x0, y0, x1, y1 as fractions, top-down); shoes01: upper right
    _m = ((_l > float(O.get("sock_lum", 0.72))) & (_sat < 0.12)) | ((_xx >= _t[0] * _ww) & (_xx <= _t[2] * _ww) & (_yy >= _t[1] * _hh) & (_yy <= _t[3] * _hh))
    _sc = np.array(O["sock_color"], np.float32)
    _rgb = np.where(_m[..., None], _sc[None, None, :] * (0.8 + 0.2 * _l[..., None]), _rgb)
    save(np.concatenate([_rgb.clip(0, 1), np.ones(_rgb.shape[:2] + (1,), np.float32)], -1).astype(np.float32), TEX + "/shoes_diffuse.png"); P("socks dyed", int(_m.sum()))
P("textures written", os.listdir(TEX))
def make_mat(name, diff, nrm=None, rough=0.85):
    m = bpy.data.materials.new(name); m.use_nodes = True; nt = m.node_tree; bsdf = nt.nodes["Principled BSDF"]
    t = nt.nodes.new("ShaderNodeTexImage"); t.image = bpy.data.images.load(diff); nt.links.new(t.outputs["Color"], bsdf.inputs["Base Color"])
    bsdf.inputs["Roughness"].default_value = rough
    if nrm and os.path.exists(nrm):
        tn = nt.nodes.new("ShaderNodeTexImage"); tn.image = bpy.data.images.load(nrm); tn.image.colorspace_settings.name = "Non-Color"
        nm = nt.nodes.new("ShaderNodeNormalMap"); nt.links.new(tn.outputs["Color"], nm.inputs["Color"]); nt.links.new(nm.outputs["Normal"], bsdf.inputs["Normal"])
    return m
# drop the tee's inner neck band (UV texels marked collar in the source texture): it folds into torn slivers on this body
bm = bmesh.new(); bm.from_mesh(cl.data); uvl = bm.loops.layers.uv.active; kill = []
for f in bm.faces:
    hit = 0
    for lp in f.loops:
        u, v = lp[uvl].uv; px = min(W_ - 1, max(0, int(u * W_))); py = min(H_ - 1, max(0, int((1 - v) * H_)))
        hit += bool(collar[py, px])
    # v4: only near the neck - the same dark texels outline the old chest print, and deleting those faces opened holes over the chest
    if hit >= 2 and f.calc_center_median().z > J["neck_01"].z - float(O.get("neckband_zone", 0.10)): kill.append(f)
bmesh.ops.delete(bm, geom=kill, context="FACES"); bm.to_mesh(cl.data); bm.free(); cl.data.update(); P("neck band faces removed", len(kill))
if os.environ.get("FIT_RIBS", "1") == "1": exec(open("C:/Users/lilli/AI-Shared/projects/heartbeat-tv/field-trip-series/characters/inventor/scripts/fit_ribs.py").read())
_ribp = [p.index for p in cl.data.polygons if p.material_index == 1]    # materials.clear() resets the indices
cl.data.materials.clear(); cl.data.materials.append(make_mat("M_Inv%s_Garment" % ID, TEX + "/garment_diffuse.png", TEX + "/garment_normal.png", 0.9))
if os.path.exists(TEX + "/rib_diffuse.png"):
    cl.data.materials.append(make_mat("M_Inv%s_Rib" % ID, TEX + "/rib_diffuse.png", TEX + "/rib_normal.png", 0.92))
    for i in _ribp: cl.data.polygons[i].material_index = 1
    P("rib faces", len(_ribp))
sh.data.materials.clear(); sh.data.materials.append(make_mat("M_Inv%s_Shoes" % ID, TEX + "/shoes_diffuse.png", TEX + "/shoes_normal.png", 0.6))
for o in (cl, sh):
    for poly in o.data.polygons:
        poly.use_smooth = True
        if o is sh or poly.material_index >= len(o.data.materials): poly.material_index = 0

# ---------------- 5. skin weights from the MetaHuman body, parent to its skeleton, export
for o in (cl, sh):
    for g in list(o.vertex_groups): o.vertex_groups.remove(g)
    for g in mh_body.vertex_groups: o.vertex_groups.new(name=g.name)
    dt = o.modifiers.new("w", "DATA_TRANSFER"); dt.object = mh_body; dt.use_vert_data = True; dt.data_types_verts = {"VGROUP_WEIGHTS"}
    dt.vert_mapping = "POLYINTERP_NEAREST"; dt.layers_vgroup_select_src = "ALL"; dt.layers_vgroup_select_dst = "NAME"; dt.use_object_transform = True
    with bpy.context.temp_override(object=o, active_object=o, selected_objects=[o], selected_editable_objects=[o]):
        bpy.ops.object.modifier_apply(modifier="w")
        bpy.ops.object.vertex_group_limit_total(group_select_mode="ALL", limit=8)
        bpy.ops.object.vertex_group_normalize_all(group_select_mode="ALL", lock_active=False)
    # drop empty groups
    # v2 fix: v1 removed groups by index while the indices shifted, which dropped real MetaHuman groups (the clothes did not
    # follow the skeleton). Remove by name, and drop every non-MetaHuman (MPFB) group.
    used = set(o.vertex_groups[g.group].name for v in o.data.vertices for g in v.groups if g.weight > 1e-4)
    mhn = set(x.name for x in mh_body.vertex_groups)
    for name in [x.name for x in o.vertex_groups if x.name not in used or x.name not in mhn]: o.vertex_groups.remove(o.vertex_groups[name])
    P("weights", o.name, len(o.vertex_groups), "groups")
# join into one mesh (2 materials)
bpy.ops.object.select_all(action="DESELECT")
garm = cl; garm.name = "Inventor_%s_Garments" % ID
with bpy.context.temp_override(active_object=cl, selected_editable_objects=[cl, sh], selected_objects=[cl, sh]): bpy.ops.object.join()
# static copy (world metres, same frame as the imported MetaHuman body) -> fallback / stills
def export(objs, path, **kw):
    bpy.ops.object.select_all(action="DESELECT")
    for o in objs: o.hide_set(False); o.select_set(True)
    bpy.context.view_layer.objects.active = objs[-1]
    bpy.ops.export_scene.fbx(filepath=path, use_selection=True, add_leaf_bones=False, bake_anim=False, path_mode="ABSOLUTE", mesh_smooth_type="FACE", **kw)
    P("exported", path)
export([garm], AS + "/garments_static.fbx", object_types={"MESH"})
# skeletal: parent to the MetaHuman armature (keeps world placement)
# v2 fix for "cannot merge bone tree with the existing skeleton": the FBX from Unreal comes in as EMPTY(asset name) -> armature
# object "root" -> pelvis..., and v1 exported the empty too, so Unreal saw an extra bone above "root". Now: unparent the armature
# (keep its world transform), export only armature + mesh; the armature object itself becomes the "root" bone again.
emp = mh_arm.parent
if emp:
    amw = mh_arm.matrix_world.copy(); mh_arm.parent = None; mh_arm.matrix_world = amw
mw = garm.matrix_world.copy(); garm.parent = mh_arm; garm.matrix_world = mw
am = garm.modifiers.new("Armature", "ARMATURE"); am.object = mh_arm
mh_arm.name = "root"; mh_arm.data.name = "root"
export([mh_arm, garm], AS + "/garments.fbx", object_types={"ARMATURE", "MESH"}, use_armature_deform_only=False, apply_scale_options="FBX_SCALE_ALL")
# how far the shoe soles reach below the bare feet: Unreal lifts the character by this much so the soles stand on the floor
_sv = [garm.matrix_world @ v.co for v in garm.data.vertices]; shoe_min = min(v.z for v in _sv)
json.dump({"lift_cm": round(-shoe_min * 100, 2), "head_top_cm": round(globals().get("HEAD_TOP", 0) * 100, 1)}, open(AS + "/fit.json", "w")); P("lift cm", round(-shoe_min * 100, 2))
P("garment verts", len(garm.data.vertices), "bbox", np.array([v.co[:] for v in garm.data.vertices]).min(0).round(3), np.array([v.co[:] for v in garm.data.vertices]).max(0).round(3))
bpy.ops.wm.save_as_mainfile(filepath=AS + "/garments.blend"); P("saved garments.blend")
# debug look: workbench renders of the fit
def dbg_render(name, cam_loc, look):
    sc = bpy.context.scene; sc.render.engine = "BLENDER_WORKBENCH"; sc.render.resolution_x = 700; sc.render.resolution_y = 1100
    sc.display.shading.light = "STUDIO"; sc.display.shading.color_type = "OBJECT"
    cam = bpy.data.objects.get("DbgCam") or bpy.data.objects.new("DbgCam", bpy.data.cameras.new("DbgCam"))
    if cam.name not in sc.collection.objects: sc.collection.objects.link(cam)
    cam.location = cam_loc; d = Vector(look) - Vector(cam_loc); cam.rotation_euler = d.to_track_quat("-Z", "Y").to_euler(); cam.data.lens = 50
    sc.camera = cam; sc.render.filepath = AS + "/dbg_" + name + ".png"; bpy.ops.render.render(write_still=True)
mh_body.color = (0.85, 0.6, 0.5, 1); garm.color = (0.3, 0.45, 0.8, 1); mp.hide_render = os.environ.get("FIT_STOP") != "pose"; mp.color = (0.9, 0.9, 0.2, 1)
dbg_render("front", (0, -4.2, 0.8), (0, 0, 0.75)); dbg_render("side", (4.2, 0, 0.8), (0, 0, 0.75))
# v2 close-ups with the real textures (neck rib, cuff, hem, shoes)
bpy.context.scene.display.shading.color_type = "TEXTURE"
for _n, _c, _t in (("neck", (0.25, -0.9, 1.75), (0, 0, 1.55)), ("cuff", (0.75, -0.6, 1.2), (0.53, -0.18, 1.12)), ("hem", (0.3, -1.3, 1.0), (0, 0, 0.95)),
                   ("shoes", (0.6, -0.9, 0.25), (0, 0, 0.05)), ("shoeside", (1.0, 0.0, 0.12), (0.14, 0, 0.05)),
                   ("chestside", (1.4, -0.1, 1.15), (0, -0.05, 1.1)), ("chestq34", (0.9, -1.1, 1.2), (0, 0, 1.1)), ("hip", (-0.5, -0.6, 0.98), (-0.14, -0.05, 0.9)), ("shfront", (0.5, -0.75, 1.35), (0.18, 0, 1.28)), ("shside", (0.85, 0.08, 1.35), (0.18, 0, 1.28))):
    dbg_render(_n, _c, _t)
