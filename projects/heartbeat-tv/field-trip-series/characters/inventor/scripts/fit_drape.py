# v4b sweatshirt drape (exec'd at the end of fit_ribs.py when options "drape_hull" is set; shares its globals).
# Real fabric over a round body bridges every hollow: it hangs from the high points (chest, shoulder blades, belly) in straight
# lines and never dips into the crease under the chest. So: measure the torso skin as a radius field r(angle, height) around a
# vertical axis, take its hull (convex in every horizontal slice, concave down every vertical line), blur it, add the fleece
# thickness, and lay every plain torso shirt vertex (and the yoke over it) on that one smooth surface. That removes the chest
# ledge, the lip under the chest and the yoke-edge ridge in one go, and stays outside the skin by construction.
#   options: drape_hull 1, drape_off (fleece gap over the hull, m), drape_blur (passes), drape_min (min gap to skin, m)
import numpy as np, math
from mathutils import Vector
from mathutils.bvhtree import BVHTree
from mathutils import kdtree as _kdd

_TOR = bpy.data.objects.get("MH_torso")
_tb = bmesh.new(); _tb.from_mesh(_TOR.data); _TBV = BVHTree.FromBMesh(_tb); _tb.free()
_tv = np.array([v.co[:] for v in _TOR.data.vertices])
_z0 = zh - 0.10; _z1 = nk.z + 0.01
_sel = (_tv[:, 2] > zh) & (_tv[:, 2] < nk.z - 0.1)
AX = Vector((float(nk.x), float(_tv[_sel, 1].mean()), 0.0))
NTH = int(O.get("drape_nth", 180)); DZ = 0.005; NZ = int((_z1 - _z0) / DZ) + 1
TH = np.linspace(0, 2 * math.pi, NTH, endpoint=False); ZS = _z0 + np.arange(NZ) * DZ
R = np.full((NZ, NTH), np.nan)
for iz, z in enumerate(ZS):
    o = Vector((AX.x, AX.y, z))
    for it, th in enumerate(TH):
        d = Vector((math.cos(th), math.sin(th), 0)); hit = _TBV.ray_cast(o, d, 0.7)
        if hit[0] is not None: R[iz, it] = (hit[0] - o).length
# fill misses (arm holes at the shoulders, the neck opening) along the ring, then up/down
for iz in range(NZ):
    row = R[iz]; ok = ~np.isnan(row)
    if ok.sum() >= 3:
        xs = np.concatenate([TH[ok] - 2 * math.pi, TH[ok], TH[ok] + 2 * math.pi]); ys = np.tile(row[ok], 3); R[iz] = np.interp(TH, xs, ys)
for it in range(NTH):
    col = R[:, it]; ok = ~np.isnan(col)
    if ok.any() and not ok.all(): R[:, it] = np.interp(ZS, ZS[ok], col[ok])
RB = R.copy()   # the skin itself
P("drape: torso field %dx%d, axis %s, r %.3f..%.3f" % (NZ, NTH, tuple(round(x, 3) for x in AX), np.nanmin(R), np.nanmax(R)))
def hull_rows(R):
    """each height slice -> its convex hull (fabric bridges between the chest and across the sternum / spine)"""
    out = R.copy(); c, s = np.cos(TH), np.sin(TH)
    for iz in range(R.shape[0]):
        pts = sorted(zip(R[iz] * c, R[iz] * s))
        def half(ps):
            h = []
            for p in ps:
                while len(h) >= 2 and (h[-1][0] - h[-2][0]) * (p[1] - h[-2][1]) - (h[-1][1] - h[-2][1]) * (p[0] - h[-2][0]) <= 0: h.pop()
                h.append(p)
            return h
        lo = half(pts); hi = half(pts[::-1]); hull = np.array(lo[:-1] + hi[:-1])
        a = hull; b = np.roll(hull, -1, 0); e = b - a; n = np.stack([e[:, 1], -e[:, 0]], 1)   # outward for a CCW hull
        n /= np.linalg.norm(n, axis=1, keepdims=True) + 1e-12; dist = (n * a).sum(1)
        dd = np.stack([c, s], 1) @ n.T                                  # (NTH, edges)
        with np.errstate(divide="ignore", invalid="ignore"): t = np.where(dd > 1e-9, dist[None, :] / dd, np.inf)
        out[iz] = np.maximum(t.min(1), R[iz])
    return out
def hull_cols(R):
    """each vertical line -> its upper hull (no dip under the chest / in the small of the back: the cloth hangs straight)"""
    out = R.copy()
    for it in range(R.shape[1]):
        h = []
        for p in zip(ZS, R[:, it]):
            while len(h) >= 2 and (h[-1][0] - h[-2][0]) * (p[1] - h[-2][1]) - (h[-1][1] - h[-2][1]) * (p[0] - h[-2][0]) >= 0: h.pop()
            h.append(p)
        hz, hr = zip(*h); out[:, it] = np.maximum(np.interp(ZS, hz, hr), R[:, it])
    return out
H = hull_cols(hull_rows(R)); H = hull_cols(hull_rows(H))
if O.get("drape_low") == "waist":   # a fitted (women's) sweater keeps the waist: the vertical bridge only from the waist up (under the bust)
    ZW = np.zeros(NTH); _HR0 = hull_rows(R); _band = (ZS > zh + 0.08) & (ZS < nk.z - 0.18)
    for it in range(NTH):
        iw = int(np.argmin(np.where(_band, _HR0[:, it], 9.0))); seg = slice(iw, NZ)
        h = []
        for p in zip(ZS[seg], _HR0[seg, it]):
            while len(h) >= 2 and (h[-1][0] - h[-2][0]) * (p[1] - h[-2][1]) - (h[-1][1] - h[-2][1]) * (p[0] - h[-2][0]) >= 0: h.pop()
            h.append(p)
        hz, hr = zip(*h); H[:, it] = _HR0[:, it]; H[seg, it] = np.maximum(np.interp(ZS[seg], hz, hr), _HR0[seg, it]); ZW[it] = ZS[iw]
# below the belly's (or seat's) fullest point the shirt keeps its own fit (it already tucks under the belly into the hem band):
# per column, the height of the fullest point in the lower torso
_lo = ZS < zh + float(O.get("drape_apex_band", 0.35))
ZAP = ZS[np.argmax(np.where(_lo[:, None], RB, -1), 0)]
for _ in range(8): ZAP = (np.roll(ZAP, 1) + 2 * ZAP + np.roll(ZAP, -1)) / 4
P("drape: belly apex z %.3f..%.3f" % (ZAP.min(), ZAP.max()))
def apex_at(th):
    fi = (th % (2 * math.pi)) / (2 * math.pi) * NTH; i0 = int(math.floor(fi)) % NTH; ft = fi - math.floor(fi); return ZAP[i0] * (1 - ft) + ZAP[(i0 + 1) % NTH] * ft
if O.get("drape_low", "body") == "body":   # below the fullest point the cloth follows the (hollow-filled) body into the hem band
    _HR = hull_rows(RB)
    for it in range(NTH):
        k_ = ZS < ZAP[it]; H[k_, it] = _HR[k_, it]

for _ in range(int(O.get("drape_blur", 6))):
    H = (np.roll(H, 1, 1) + 2 * H + np.roll(H, -1, 1)) / 4
    H[1:-1] = (H[:-2] + 2 * H[1:-1] + H[2:]) / 4
_amt = float(O.get("drape_amt", 1.0))   # <1 lets a trace of the body's own shape (belly curve) through
ENV = np.maximum(RB + (H - RB) * _amt + float(O.get("drape_off", 0.013)), RB + float(O.get("drape_min", 0.009)))
P("drape: hull lifted the skin field by up to %.3f m (mean %.4f)" % ((H - RB).max(), (H - RB).mean()))
def env_at(th, z):
    fi = (th % (2 * math.pi)) / (2 * math.pi) * NTH; i0 = int(math.floor(fi)) % NTH; i1 = (i0 + 1) % NTH; ft = fi - math.floor(fi)
    fz = min(max((z - _z0) / DZ, 0), NZ - 1.001); j0 = int(fz); fj = fz - j0
    return (ENV[j0, i0] * (1 - ft) + ENV[j0, i1] * ft) * (1 - fj) + (ENV[j0 + 1, i0] * (1 - ft) + ENV[j0 + 1, i1] * ft) * fj
# which shirt vertices are torso: share of torso among the nearest body vertices
_mk = _kdd.KDTree(len(MHW.data.vertices))
for v in MHW.data.vertices: _mk.insert(v.co, v.index)
_mk.balance()
_ribv = sorted(set(i for poly in cl.data.polygons if poly.material_index == 1 for i in poly.vertices))
_cb = _kdd.KDTree(len(_ribv))
for i in _ribv: _cb.insert(cl.data.vertices[i].co, i)
_cb.balance(); _ribs = set(_ribv)
_hem_top = (globals().get("zb_", zh - 0.1) - 0.01 + float(O.get("hem", 0.05))) if "zb_" in globals() else zh - 0.05
_rn = cl.data.attributes.get("ribnew"); _rv = [x.value for x in _rn.data] if _rn else [0] * len(cl.data.vertices)
uvd = cl.data.uv_layers.active.data; _vuv = {}
for poly in cl.data.polygons:
    for li in poly.loop_indices: _vuv.setdefault(cl.data.loops[li].vertex_index, uvd[li].uv.copy())
def ss_(e0, e1, x): x = min(1.0, max(0.0, (x - e0) / (e1 - e0))); return x * x * (3 - 2 * x)
_moved = 0; _mx = 0.0; _W = {}; _DR = {}
for v in cl.data.vertices:
    if _rv[v.index] == 2 or v.index in _ribs: continue
    p = v.co; uv_ = _vuv.get(v.index)
    if uv_ is not None and uv_.y < 0.595 and uv_.x < 0.745 and _rv[v.index] == 0: continue      # jeans
    if p.z < _hem_top - 0.03 or p.z > _z1: continue
    nb = _mk.find_n(p, 10); tf = sum(1 for co, i, d in nb if mh_part[i] == "torso") / max(1, len(nb))
    _bd = _cb.find(p)[2]; _top = p.z > nk.z - 0.2
    w = ss_(0.35, 0.95, tf) * (ss_(0.04, float(O.get("drape_collar_fade", 0.10)), _bd) if _top else ss_(0.0, float(O.get("drape_hem_fade", 0.03)), _bd))
    if w <= 0: continue
    q = p - AX; th = math.atan2(q.y, q.x); r = math.hypot(q.x, q.y)
    if O.get("drape_low") == "waist":   # and the shirt below the waist keeps its own fit (hips, hem band)
        _fi = int(round((th % (2 * math.pi)) / (2 * math.pi) * NTH)) % NTH; w *= ss_(ZW[_fi] - float(O.get("drape_below", 0.08)), ZW[_fi], p.z)
    if O.get("drape_low", "body") == "keep": _za = apex_at(th); w *= ss_(_za - float(O.get("drape_below", 0.08)), _za, p.z)
    if w <= 0: continue
    lay = 0.0
    if _rv[v.index] == 1: lay = 0.002        # yoke panel lies over the shirt
    elif _rv[v.index] == 3: lay = -0.0015    # shirt tucked under the yoke
    rt = env_at(th, p.z) + lay; nr = r + (rt - r) * w
    if abs(nr - r) > 1e-5:
        v.co = Vector((AX.x + math.cos(th) * nr, AX.y + math.sin(th) * nr, p.z)); _moved += 1; _mx = max(_mx, abs(nr - r)); _W[v.index] = w; _DR[v.index] = nr - r
cl.data.update(); P("drape: %d shirt verts laid on the hull (max move %.3f m), hem top z %.3f" % (_moved, _mx, _hem_top))
# fitted sleeves (v4b Lead_W3: a women's fitted sweater, not a boxy male tee): every plain sleeve vertex - sleeve cap included -
# goes onto the arm skin + sleeve_fit, by its share of arm among the nearest body vertices
if float(O.get("sleeve_fit", 0)):
    _sf = float(O["sleeve_fit"]); _sa = float(O.get("sleeve_amt", 1.0)); _ns = 0
    for v in cl.data.vertices:
        if _rv[v.index] == 2 or v.index in _ribs: continue
        uv_ = _vuv.get(v.index)
        if uv_ is not None and uv_.y < 0.595 and uv_.x < 0.745 and _rv[v.index] == 0: continue      # jeans
        nb = _mk.find_n(v.co, 10); af = sum(1 for co, i, d in nb if mh_part[i].startswith("arm")) / max(1, len(nb))
        wa = ss_(0.25, 0.85, af) * _sa
        if wa <= 0: continue
        loc, nn, _, _ = BODY.find_nearest(v.co)
        if loc is None: continue
        if nn.dot(v.co - loc) < 0 and (v.co - loc).length > 0.02: nn = -nn
        lay = 0.002 if _rv[v.index] == 1 else (-0.0015 if _rv[v.index] == 3 else 0.0)
        v.co = v.co.lerp(loc + nn * (_sf + lay), wa); _W[v.index] = min(_W.get(v.index, 0.5), 0.5); _ns += 1
    cl.data.update(); P("drape: %d sleeve verts fitted to the arm (+%.3f m)" % (_ns, _sf))
# the hem band rides along: each band vertex takes the radial move of its nearest moved shirt vertex (no step above the band)
if _DR:
    _mt = _kdd.KDTree(len(_DR))
    for i in _DR: _mt.insert(cl.data.vertices[i].co, i)
    _mt.balance(); _nb_ = 0
    for i in _ribs:
        v = cl.data.vertices[i]
        if v.co.z > zh + 0.15: continue
        co, j, d = _mt.find(v.co)
        if j is None or d > 0.09: continue
        q = v.co - AX; th = math.atan2(q.y, q.x); r = math.hypot(q.x, q.y); nr = r + _DR[j]
        v.co = Vector((AX.x + math.cos(th) * nr, AX.y + math.sin(th) * nr, v.co.z)); _nb_ += 1
    cl.data.update(); P("drape: %d hem band verts follow" % _nb_)
# blend seam: a light smoothing where the weight fades (torso -> sleeve, collar, hem), then nothing inside the skin
_gd_name = "_drape_seam"; _gd = cl.vertex_groups.new(name=_gd_name)
for i, w in _W.items():
    if w < 0.98: _gd.add([i], 1.0, "REPLACE")
_m = cl.modifiers.new("_ds", "LAPLACIANSMOOTH"); _m.vertex_group = "_drape_seam"; _m.iterations = 4; _m.lambda_factor = 0.5; _m.use_volume_preserve = True
with bpy.context.temp_override(object=cl, active_object=cl): bpy.ops.object.modifier_apply(modifier="_ds")
cl.vertex_groups.remove(cl.vertex_groups[_gd_name]) if cl.vertex_groups.get(_gd_name) else None
_gd_name = "_drape_all"; _gd = cl.vertex_groups.new(name=_gd_name); _gd.add(list(_W.keys()), 1.0, "REPLACE")
_m = cl.modifiers.new("_do", "SHRINKWRAP"); _m.target = MHW; _m.wrap_method = "NEAREST_SURFACEPOINT"; _m.wrap_mode = "OUTSIDE"; _m.offset = 0.006; _m.vertex_group = "_drape_all"
with bpy.context.temp_override(object=cl, active_object=cl): bpy.ops.object.modifier_apply(modifier="_do")
cl.vertex_groups.remove(cl.vertex_groups[_gd_name]) if cl.vertex_groups.get(_gd_name) else None
# upper sleeves: the tee sleeve is lumpy over the deltoid (old notches, the yoke edge) -> smooth hard, then back outside the arm
if float(O.get("drape_sleeve", 0)):
    _gs = cl.vertex_groups.new(name="_slv"); _ns = 0
    for v in cl.data.vertices:
        if v.index in _ribs or _rv[v.index] == 2: continue
        for s_ in ("l", "r"):
            a0 = J["upperarm_" + s_]; a1 = J["lowerarm_" + s_]; ax_ = a1 - a0; t = (v.co - a0).dot(ax_) / ax_.length_squared
            if -0.25 < t < 0.75 and (v.co - (a0 + ax_ * max(0.0, t))).length < 0.13:
                _gs.add([v.index], ss_(0.75, 0.45, t) * ss_(-0.25, 0.0, t), "REPLACE"); _ns += 1
    for _k in range(3):
        _m = cl.modifiers.new("_sl", "LAPLACIANSMOOTH"); _m.vertex_group = "_slv"; _m.iterations = int(O.get("drape_sleeve", 10)); _m.lambda_factor = 0.7; _m.use_volume_preserve = True
        with bpy.context.temp_override(object=cl, active_object=cl): bpy.ops.object.modifier_apply(modifier="_sl")
        _m = cl.modifiers.new("_sl2", "SHRINKWRAP"); _m.target = MHW; _m.wrap_method = "NEAREST_SURFACEPOINT"; _m.wrap_mode = "OUTSIDE"; _m.offset = 0.008; _m.vertex_group = "_slv"
        with bpy.context.temp_override(object=cl, active_object=cl): bpy.ops.object.modifier_apply(modifier="_sl2")
    if cl.vertex_groups.get("_slv"): cl.vertex_groups.remove(cl.vertex_groups["_slv"])
    P("drape: upper sleeves smoothed (%d verts)" % _ns)
# the yoke panel's outer rows sink onto the shirt under them (its edge drew a lip / ridge over the shoulders): each yoke vertex
# within yoke_blend of the yoke's outer edge goes to the shirt surface + 0.8 mm, fading back to its own height further in
if float(O.get("yoke_blend", 0)):
    _yb_ = float(O["yoke_blend"]); bm2 = bmesh.new(); bm2.from_mesh(cl.data); bm2.verts.ensure_lookup_table()
    _edge = [v.co.copy() for v in bm2.verts if _rv[v.index] == 1 and v.index not in _ribs and v.co.z > zh + 0.25 and any(e.is_boundary for e in v.link_edges)]
    _sh = bmesh.new(); _sh.from_mesh(cl.data); _sh.verts.ensure_lookup_table()
    bmesh.ops.delete(_sh, geom=[f for f in _sh.faces if any(_rv[v.index] in (1, 2) for v in f.verts) or f.material_index == 1], context="FACES")
    SHB = BVHTree.FromBMesh(_sh); _sh.free(); bm2.free()
    if _edge:
        _ek = _kdd.KDTree(len(_edge))
        for i, c in enumerate(_edge): _ek.insert(c, i)
        _ek.balance(); _ny = 0
        for v in cl.data.vertices:
            if _rv[v.index] != 1 or v.index in _ribs or v.co.z < zh + 0.25: continue
            d = _ek.find(v.co)[2]
            if d > _yb_: continue
            loc, nn, _, dist = SHB.find_nearest(v.co)
            if loc is None or dist > 0.03: continue
            q = v.co - loc
            if nn.dot(q) < 0: nn = -nn
            e = ss_(_yb_, 0.0, d); v.co = v.co.lerp(loc + nn * 0.0008, e); _ny += 1
        cl.data.update(); P("drape: %d yoke verts blended onto the shirt at its edge (%d edge verts)" % (_ny, len(_edge)))
# armpits: the tee's torso / sleeve seam folds into flaps there (each side was pushed out of its own body part) -> relax hard
if int(O.get("armpit_smooth", 0)):
    _ga = cl.vertex_groups.new(name="_axl"); _na = 0
    for s_, sg in (("l", 1), ("r", -1)):
        ax0 = J["upperarm_" + s_] + Vector((-sg * 0.02, 0.0, -0.07)); R_ = float(O.get("armpit_r", 0.11))
        for v in cl.data.vertices:
            if v.index in _ribs or _rv[v.index] == 2: continue
            d = (v.co - ax0).length
            if d < R_: _ga.add([v.index], ss_(R_, R_ * 0.5, d), "REPLACE"); _na += 1
    for _k in range(3):
        _m = cl.modifiers.new("_ax", "LAPLACIANSMOOTH"); _m.vertex_group = "_axl"; _m.iterations = int(O["armpit_smooth"]); _m.lambda_factor = 0.8; _m.use_volume_preserve = True
        with bpy.context.temp_override(object=cl, active_object=cl): bpy.ops.object.modifier_apply(modifier="_ax")
        _m = cl.modifiers.new("_ax2", "SHRINKWRAP"); _m.target = MHW; _m.wrap_method = "NEAREST_SURFACEPOINT"; _m.wrap_mode = "OUTSIDE"; _m.offset = 0.007; _m.vertex_group = "_axl"
        with bpy.context.temp_override(object=cl, active_object=cl): bpy.ops.object.modifier_apply(modifier="_ax2")
    if cl.vertex_groups.get("_axl"): cl.vertex_groups.remove(cl.vertex_groups["_axl"])
    P("drape: armpits relaxed (%d verts)" % _na)
# last: anti-poke again over the whole upper body (the moves above can fold a face into the armpit / shoulder skin)
_bodyp2 = [(v.co.copy(), v.normal.copy()) for v in MHW.data.vertices if v.co.z > zh]
for _pass in range(int(O.get("drape_antipoke", 4))):
    gk = _kdd.KDTree(len(cl.data.vertices))
    for v in cl.data.vertices: gk.insert(v.co, v.index)
    gk.balance(); moved = {}
    for p, n in _bodyp2:
        near = gk.find_range(p, 0.02)
        if not near or min((co - p).dot(n) for co, i, d in near) >= 0.004: continue
        for co, i, d in near:
            if _rv[i] == 2: continue
            need = 0.006 - (co - p).dot(n)
            if need > 0: moved[i] = max(moved.get(i, 0.0), need * (1.0 if d < 0.012 else max(0.0, 1 - (d - 0.012) / 0.008)))
    for i, dv in moved.items():
        v = cl.data.vertices[i]; loc, nn, _, _ = BODY.find_nearest(v.co); v.co += (nn if nn is not None else Vector((0, 0, 1))) * dv
    cl.data.update(); P("drape: anti-poke pass %d moved %d verts" % (_pass, len(moved)))
    if not moved: break
# liner (v4b): a thin copy of the body skin under the sweatshirt, liner mm off the skin, same knit material, skinned by the same
# weights - it moves exactly with the body, so wherever the shirt opens in a pose (armpits, sleeve/cuff joins) you see knit, never skin
if float(O.get("liner", 0)):
    _lo_ = float(O["liner"]); _pl = [v.index for v in cl.data.vertices if v.index not in _ribs and _rv[v.index] != 3]
    _pk = _kdd.KDTree(len(_pl))
    for i in _pl: _pk.insert(cl.data.vertices[i].co, i)
    _pk.balance()
    _uvl = cl.data.uv_layers.active.data; _jv = set()
    for poly in cl.data.polygons:
        if all(_uvd.y < 0.595 and _uvd.x < 0.745 for _uvd in (_uvl[li].uv for li in poly.loop_indices)): _jv.update(poly.vertices)
    _zlow = globals().get("zb_", zh - 0.1) + float(O.get("liner_low", 0.02))   # B4: -0.05 = on down under the jeans waist (hip skin showed between hem and jeans in the action pose)
    MB = MHW.data; inc = np.zeros(len(MB.vertices), bool)
    for v in MB.vertices:
        if v.co.z < _zlow: continue
        co, j, d = _pk.find(v.co)
        _reach = float(O.get("liner_reach_torso", 0.09)) if mh_part[v.index] == "torso" else float(O.get("liner_reach", 0.06))
        if mh_part[v.index].startswith("arm"):
            s_ = mh_part[v.index][-1]; hj = J["hand_" + s_]; a_ = (hj - J["lowerarm_" + s_]).normalized()
            if (v.co - hj).dot(a_) > CUT.get(s_, (-0.03, 0.0))[0] + 0.015: continue      # no liner on the wrist / hand
        if j is None or d > _reach or (j in _jv and v.co.z > _zlow + 0.02 - float(O.get("liner_low", 0.02)) + 0.05): continue
        if _cb.find(v.co)[2] < float(O.get("liner_rib_gap", 0.02)): continue
        inc[v.index] = True
    bmL = bmesh.new(); bmL.from_mesh(cl.data); uvL = bmL.loops.layers.uv.active; nL = bmL.verts.layers.int.get("ribnew")
    vm = {}
    for v in MB.vertices:
        if inc[v.index]: nv = bmL.verts.new(v.co + v.normal * _lo_); vm[v.index] = nv
    nf = 0
    for poly in MB.polygons:
        if all(inc[i] for i in poly.vertices):
            try: f = bmL.faces.new([vm[i] for i in poly.vertices])
            except ValueError: continue
            f.material_index = 0; f.smooth = True; nf += 1
            for lp in f.loops: lp[uvL].uv = (0.3, 0.8)
    if nL is not None:
        for nv in vm.values(): nv[nL] = 4
    bmL.to_mesh(cl.data); bmL.free(); cl.data.update(); P("drape: liner %d faces, %.4f m off the skin" % (nf, _lo_))
P("drape: done")
