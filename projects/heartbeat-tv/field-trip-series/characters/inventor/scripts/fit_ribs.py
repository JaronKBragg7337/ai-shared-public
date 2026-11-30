# Inventor v2 sweatshirt finish, exec'd by fit_garments.py after the tee neck band is removed (shares its globals):
# a real ribbed crew neck that sits at the base of the neck, ribbed cuffs that close on the wrists (no hollow sleeve ends) and a
# ribbed hem band; each band rolls over at its open edge so the knit shows a thickness. Rib faces get material slot 1 (rib knit
# texture written to tex/rib_*.png). Logs "FIT <id> | rib ...".
import bpy, bmesh, math, numpy as np
from mathutils import Vector
from mathutils.bvhtree import BVHTree

# skin to hug: body (world) + the face mesh's head/neck skin (the body mesh stops at the neck)
_before = set(bpy.data.objects)
bpy.ops.import_scene.fbx(filepath=AS + "/SKM_face.fbx", use_anim=False, ignore_leaf_bones=True, automatic_bone_orientation=False)
_new = [o for o in bpy.data.objects if o not in _before]; _fm = next(o for o in _new if o.type == "MESH")
_bm = bmesh.new(); _bm.from_mesh(MHW.data)
_bf = bmesh.new(); _bf.from_mesh(_fm.data); _bf.transform(_fm.matrix_world)
_ski = next(i for i, m in enumerate(_fm.data.materials) if m and "Skin_Baked_LOD0" in m.name)
bmesh.ops.delete(_bf, geom=[f for f in _bf.faces if f.material_index != _ski], context="FACES")
HEAD_TOP = max(v.co.z for v in _bf.verts)
_tmp = bpy.data.meshes.new("_f"); _bf.to_mesh(_tmp); _bm.from_mesh(_tmp); _bf.free()
SKIN = BVHTree.FromBMesh(_bm); _bm.free()
_bb = bmesh.new(); _bb.from_mesh(MHW.data); BODY = BVHTree.FromBMesh(_bb); _bb.free()
for o in _new: bpy.data.objects.remove(o, do_unlink=True)

RIB_W = float(O.get("rib_w", 0.0026))          # one rib = 3.2 mm; the rib texture tile holds 24 ribs
TILE = RIB_W * 24
def radius(o, a, d, s, default):
    """distance from the axis point o + a*s out to the skin along d"""
    p = o + a * s; hit = SKIN.ray_cast(p, d, 0.4)
    return (hit[0] - p).length if hit[0] is not None else default

def ordered_loops(bm):
    bnd = [e for e in bm.edges if e.is_boundary]; adj = {}
    for e in bnd:
        a, b = e.verts; adj.setdefault(a, []).append(b); adj.setdefault(b, []).append(a)
    seen = set(); loops = []
    for v0 in adj:
        if v0 in seen: continue
        loop = [v0]; seen.add(v0); prev, cur = None, v0
        while True:
            nxt = [w for w in adj[cur] if w is not prev and w not in seen]
            if not nxt: break
            prev, cur = cur, nxt[0]; loop.append(cur); seen.add(cur)
        loops.append(loop)
    return loops

bm = bmesh.new(); bm.from_mesh(cl.data); _NEW = bm.verts.layers.int.new("ribnew"); uvl = bm.loops.layers.uv.active
# drop small loose islands (the torn-looking slivers at the shoulders)
bm.faces.ensure_lookup_table(); left = set(bm.faces); isl = []
while left:
    f0 = left.pop(); grp = [f0]; st = [f0]
    while st:
        f = st.pop()
        for e in f.edges:
            for f2 in e.link_faces:
                if f2 in left: left.discard(f2); grp.append(f2); st.append(f2)
    isl.append(grp)
small = [f for g in isl if len(g) < 300 for f in g]
bmesh.ops.delete(bm, geom=small, context="FACES"); bmesh.ops.delete(bm, geom=[v for v in bm.verts if not v.link_faces], context="VERTS")
P("rib: removed %d small islands (%d faces)" % (sum(1 for g in isl if len(g) < 300), len(small)))
# neckline: cut the tee's ragged, notched neck opening back to a clean smooth line (lower in front), so the crew neck can grow
# from it (v1's "torn bits" at the shoulders were notches of that opening)
nk = J["neck_01"]; _a = (J["neck_02"] - nk).normalized()
def _cut_z(d):
    fr = d.dot(fwd); return nk.z - 0.085 - float(O.get("cut_front", 0.03)) * max(0.0, fr) + 0.012 * max(0.0, -fr)
dead = []
def _in_cut(c_):
    h_ = Vector((c_.x - nk.x, c_.y - nk.y, 0))
    return h_.length < float(O.get("neck_cut_r", 0.15)) and c_.z > _cut_z(h_.normalized() if h_.length > 1e-6 else fwd)
if os.environ.get("RIB_PRECUT", "0") == "1":   # v2.3: the cut now happens only under the finished yoke (below)
    for f in bm.faces:
        if any(_in_cut(v.co) for v in f.verts): dead.append(f)
bmesh.ops.delete(bm, geom=dead, context="FACES"); bmesh.ops.delete(bm, geom=[v for v in bm.verts if not v.link_faces], context="VERTS")
# and any loose shard left after the cut
bm.faces.ensure_lookup_table(); left = set(bm.faces); _sm = []
while left:
    f0 = left.pop(); grp = [f0]; st = [f0]
    while st:
        f = st.pop()
        for e in f.edges:
            for f2 in e.link_faces:
                if f2 in left: left.discard(f2); grp.append(f2); st.append(f2)
    if len(grp) < 300: _sm += grp
bmesh.ops.delete(bm, geom=_sm, context="FACES"); bmesh.ops.delete(bm, geom=[v for v in bm.verts if not v.link_faces], context="VERTS")
P("rib: %d shard faces removed after the cut" % len(_sm))
P("rib: neckline cut clean (%d faces)" % len(dead))
# cuffs: cut the sleeve back so the rib cuff replaces its last CUFF metres (otherwise the sleeve hides the cuff)
CUFF = float(O.get("cuff", 0.045)); CUT = {}
for s_ in ("l", "r"):
    hj = J["hand_" + s_]; a = (hj - J["lowerarm_" + s_]).normalized()
    _all = ordered_loops(bm)
    near = [lp for lp in _all if (sum((v.co for v in lp), Vector()) / len(lp) - hj).length < 0.2 and len(lp) > 20]
    if not near:
        P("rib: no open sleeve end near hand %s (closed / torn) - cutting at the other side's length" % s_)
        s_end = CUT["l"][1] if "l" in CUT else 0.0
    else:
        lp = max(near, key=len); s_end = sum((v.co - hj).dot(a) for v in lp) / len(lp)
    s_tip = min(s_end, 0.025); s_cut = s_tip - CUFF; CUT[s_] = (s_cut, s_tip)
    dead = [f for f in bm.faces if (f.calc_center_median() - hj).length < 0.25 and (f.calc_center_median() - hj).dot(a) > s_cut]
    bmesh.ops.delete(bm, geom=dead, context="FACES"); bmesh.ops.delete(bm, geom=[v for v in bm.verts if not v.link_faces], context="VERTS")
    P("rib: sleeve %s ended %.3f past the wrist joint; cut back to %.3f (%d faces)" % (s_, s_end, s_cut, len(dead)))
# fill small holes near the neck and shoulders (left by the band removal)
nk = J["neck_01"]
holes = [e for lp in ordered_loops(bm) if len(lp) < 14
         for v in lp for e in v.link_edges if e.is_boundary]
if holes: bmesh.ops.holes_fill(bm, edges=list(set(holes)), sides=14)
bm.normal_update()
loops = ordered_loops(bm)
def info(lp):
    c = sum((v.co for v in lp), Vector()) / len(lp); per = sum((lp[i].co - lp[i - 1].co).length for i in range(len(lp))); return c, per
for lp in loops:
    c, per = info(lp); P("rib: loop n=%d centre %s perimeter %.3f" % (len(lp), tuple(round(x, 3) for x in c), per))
rib_faces = []; FV = {}
def ring(lp, rows, o, a, closed=True):
    """bridge rows of points out from the boundary loop lp; rows = list of (points, is_rib, v_param)"""
    prev = lp; out_faces = []; pv = [None] * len(lp)
    per = [0.0]
    for i in range(1, len(lp)): per.append(per[-1] + (lp[i].co - lp[i - 1].co).length)
    tot = per[-1] + (lp[0].co - lp[-1].co).length
    # round the rib count to whole ribs so the seam does not show
    k = max(1, round(tot / RIB_W)) * RIB_W / tot
    us = [p * k / TILE for p in per]; ue = tot * k / TILE
    vprev = 0.0
    for pts, is_rib, vrow in rows:
        cur = [bm.verts.new(p) for p in pts]
        for v in cur: v[_NEW] = 1
        for i in range(len(lp)):
            j = (i + 1) % len(lp)
            if j == 0 and not closed: break
            try: f = bm.faces.new((prev[i], prev[j], cur[j], cur[i]))
            except ValueError: continue
            out_faces.append((f, is_rib, i, j, (vprev, vrow))); FV[f] = (prev[i], prev[j], cur[j], cur[i])
        prev = cur; vprev = vrow
    for f, is_rib, i, j, (v0, v1) in out_faces:
        f.material_index = 1 if is_rib else 0; f.smooth = True
        f.normal_update(); fc = f.calc_center_median(); s_ = (fc - o).dot(a); rad = fc - o - a * s_
        if f.normal.dot(rad) < 0: f.normal_flip()
        uj = us[j] if j else ue
        for n_, lpp in enumerate(f.loops):
            vv = lpp.vert
        if is_rib: rib_faces.append(f)
    for f, is_rib, i, j, (v0, v1) in out_faces:
        if is_rib:
            # face verts were made as (prev_i, prev_j, cur_j, cur_i); after a flip the order reverses, so set by identity
            pi, pj, cj, ci = FV[f]
            for lpp in f.loops:
                vv = lpp.vert; uj = us[j] if j else ue
                lpp[uvl].uv = ((us[i] if vv in (pi, ci) else uj), (v0 if vv in (pi, pj) else v1))
            continue
        base = {}
        for idx in (i, j):
            lv = lp[idx]; uvs = [l2[uvl].uv.copy() for l2 in lv.link_loops if l2.face not in FV]
            base[idx] = uvs[0] if uvs else Vector((0.5, 0.7))
        pi, pj, cj, ci = FV[f]
        for lpp in f.loops: lpp[uvl].uv = base[i] if lpp.vert in (pi, ci) else base[j]
    return out_faces

def frame(o, a, p):
    s = (p - o).dot(a); d = (p - o - a * s); return s, (d.normalized() if d.length > 1e-6 else Vector((1, 0, 0)))

# ---- crew neck: a clean new yoke (from just past the cut neckline up to the base of the neck) + the rib collar, as one grid
# (v2.1: bridging from the cut edge left holes; the yoke instead lies a hair above the shirt and covers its cut edge)
from mathutils import kdtree as _kdt
_gb = BVHTree.FromBMesh(bm); _gk = _kdt.KDTree(len(bm.verts)); bm.verts.ensure_lookup_table()
for v in bm.verts: _gk.insert(v.co, v.index)
_gk.balance(); _guv = {}
for v in bm.verts:
    for l2 in v.link_loops: _guv[v.index] = l2[uvl].uv.copy(); break
NT = 128; RIBH = float(O.get("neck_rib", 0.022)); NY = 15
Cc = Vector((nk.x, nk.y, nk.z - 0.07)); ax = (J["neck_02"] - nk).normalized()
R_CUT = float(O.get("neck_cut_r", 0.15))
cols = []; EDGE = []
# collar base height per column, then smoothed around the ring (v3: per-column raises left steps that stood up as fins)
SB = []
for it in range(NT):
    th = 2 * math.pi * it / NT; d = Vector((math.cos(th), math.sin(th), 0)); fr = d.dot(fwd)
    sb = float(O.get("neck_front", -0.050)) * max(0.0, fr) + float(O.get("neck_back", -0.010)) * max(0.0, -fr) + float(O.get("neck_side", -0.012)) * (1 - abs(fr))   # collar sits up on the neck at the sides
    # crew neck stands up off the shoulders: raise the base until the skin there is no wider than the band top (+1.2 cm)
    _dn0 = (d - ax * d.dot(ax)).normalized()
    for _k in range(int(O.get("rib_raise_steps", 6))):
        if radius(nk, ax, _dn0, sb, 0.06) <= radius(nk, ax, _dn0, sb + RIBH, 0.06) + float(O.get("rib_flare", 0.012)): break
        sb += 0.002
    SB.append(sb)
for _ in range(int(O.get("sb_smooth", 16))): SB = [(SB[i - 1] + 2 * SB[i] + SB[(i + 1) % NT]) / 4 for i in range(NT)]
for it in range(NT):
    th = 2 * math.pi * it / NT; d = Vector((math.cos(th), math.sin(th), 0)); fr = d.dot(fwd); sb = SB[it]
    zb = nk.z + sb; zc = _cut_z(d)
    # profile: rib base on the neck -> an edge point just past the cut line, in between pulled onto the body surface
    dn = (d - ax * d.dot(ax)).normalized(); r0 = radius(nk, ax, dn, sb, 0.06)
    p0 = nk + ax * sb + dn * r0
    Rt = R_CUT + float(O.get("yoke_out", 0.06)) + 0.05 * abs(d.x); T = Vector((nk.x + d.x * Rt, nk.y + d.y * Rt, zc - float(O.get("yoke_drop", 0.05))))   # v4: a shallower yoke on a round chest (its edge drew a line under the chest)
    pe = BODY.find_nearest(T)[0]
    if pe is None: pe = T
    pts = []
    for j in range(NY):
        t = 1 - j / (NY - 1)          # 1 at the outer edge, 0 at the rib base
        q = pe.lerp(p0, 1 - t) + Vector((0, 0, 0.012 * math.sin(math.pi * t)))   # arc a little over the trapezius
        hit = BODY.find_nearest(q); hs = SKIN.find_nearest(q)
        if hs[0] is not None and (hit[0] is None or (hs[0] - q).length < (hit[0] - q).length): hit = hs
        loc, nn = (hit[0], hit[1]) if hit[0] is not None else (q, dn)
        gh = _gb.find_nearest(loc); og = (gh[0] - loc).length if (gh[0] is not None and t > 0.5) else 0.0
        off = 0.007 * (1 - t) + min(0.022, max(0.007, og + float(O.get("yoke_edge_step", 0.0008)))) * t   # v3: edge lands on the shirt (no step = no seam line)
        pts.append(loc + nn * off)
    # rib: up the neck from its base, rolled at the top
    _dn = (d - ax * d.dot(ax)).normalized(); _rn = radius(nk, ax, _dn, sb + 0.04, 0.06)    # the neck itself, above the trapezius
    def hug(sv, off): return nk + ax * sv + _dn * (radius(nk, ax, _dn, sv, 0.06) + off)   # never inside the skin
    for h_, off in ((RIBH * 0.33, 0.0075), (RIBH * 0.66, 0.007), (RIBH, 0.0068), (RIBH - 0.002, 0.0035)): pts.append(hug(sb + h_, off))
    cols.append(pts); EDGE.append(pts[0].copy())
# outliers first (a ray that slips between the body and face meshes reads a wrong neck radius): median across 9 columns
def _radial(p): q = p - nk; q = q - ax * q.dot(ax); return q
for j in range(NY - 6, len(cols[0])):
    rs = [_radial(cols[it][j]).length for it in range(NT)]
    for it in range(NT):
        med = sorted(rs[(it + k) % NT] for k in range(-4, 5))[4]
        if abs(rs[it] - med) > 0.004:
            q = _radial(cols[it][j]); cols[it][j] = cols[it][j] - q + q.normalized() * med
for _ in range(6):   # relax around the ring (neighbouring columns)
    cols = [[(cols[(it - 1) % NT][j] + cols[it][j] * 2 + cols[(it + 1) % NT][j]) / 4 for j in range(len(cols[it]))] for it in range(NT)]
for _ in range(24):  # the rib collar and the yoke's top rows: much smoother (the neck rays are noisy at the back)
    cols = [[(cols[(it - 1) % NT][j] + cols[it][j] * 2 + cols[(it + 1) % NT][j]) / 4 if j >= NY - 4 else cols[it][j] for j in range(len(cols[it]))] for it in range(NT)]
for _ in range(int(O.get("yoke_row_smooth", 12))):   # and along each profile (nearest-point jumps fold it over the shoulder blades)
    cols = [[(col[j - 1] + col[j] * 2 + col[j + 1]) / 4 if 0 < j < NY - 1 else col[j] for j in range(len(col))] for col in cols]
    cols = [[(cols[(it - 1) % NT][j] + cols[it][j] * 2 + cols[(it + 1) % NT][j]) / 4 if j < NY - 1 else cols[it][j] for j in range(len(cols[it]))] for it in range(NT)]
# after the smoothing (it shrinks the ring inward), make sure every yoke / collar point is still outside the skin
def _outside(p, off):
    best = None
    for T_ in (BODY, SKIN):
        h = T_.find_nearest(p)
        if h[0] is not None and (best is None or h[3] < best[3]): best = h
    if best is None: return p
    loc, nn = best[0], best[1]
    if nn.dot(p - Cc) < 0: nn = -nn
    return p if (p - loc).dot(nn) >= off else loc + nn * off
cols = [[_outside(p, float(O.get("yoke_min_off", 0.0065)) if j < NY else 0.006) for j, p in enumerate(col)] for col in cols]
# and the faces: a bump (collar bone, shoulder blade, acromion) between grid points still pokes through -> lift the 4 corners
_yo = float(O.get("yoke_min_off", 0.0065))
for _ in range(int(O.get("yoke_face_lift", 0))):   # off by default: the face-mesh skin's open edge gives junk normals (spikes)
    lift = {}
    for it in range(NT):
        jt = (it + 1) % NT
        for r in range(NY - 5):
            for fu, fv in ((0.5, 0.5), (0.25, 0.25), (0.75, 0.25), (0.25, 0.75), (0.75, 0.75)):
                c4 = (cols[it][r] * (1 - fu) + cols[jt][r] * fu) * (1 - fv) + (cols[it][r + 1] * (1 - fu) + cols[jt][r + 1] * fu) * fv
                best = None
                for T_ in (BODY,):
                    h = T_.find_nearest(c4)
                    if h[0] is not None and (best is None or h[3] < best[3]): best = h
                if best is None: continue
                nn = best[1] if best[1].dot(c4 - Cc) > 0 else -best[1]
                dfc = _yo - (c4 - best[0]).dot(nn)
                if dfc > 0:
                    for key in ((it, r), (jt, r), (it, r + 1), (jt, r + 1)):
                        if key[1] < NY - 4: lift[key] = max(lift.get(key, (0, nn))[0], dfc * 1.0), nn
    for (it, j), (dv, nn) in lift.items(): cols[it][j] = cols[it][j] + nn * dv
    if not lift: break
P("rib: yoke face lift done")
_a0, _a1, _a3 = cols[0][2], cols[1][2], cols[0][3]; _nq = (_a1 - _a0).cross(_a3 - _a0)
_sgn = 1.0 if _nq.dot(((_a0 + _a1 + _a3) / 3 - Cc)) > 0 else -1.0
# defold: a yoke quad that faces inward (folded over a bone bump) gets its corners relaxed toward their neighbours, then
# put back outside the skin; repeat until none is folded
for _pass in range(int(O.get("defold_passes", 12))):
    bad = set()
    for it in range(NT):
        jt = (it + 1) % NT
        for r in range(NY - 1):
            a0, a1, a2, a3 = cols[it][r], cols[jt][r], cols[jt][r + 1], cols[it][r + 1]
            nq = (a1 - a0).cross(a3 - a0) + (a3 - a2).cross(a1 - a2); cq = (a0 + a1 + a2 + a3) / 4
            outq = (cq - Cc).normalized()
            if nq.length < 1e-9: continue
            if abs(nq.normalized().dot(outq)) < 0.25 or nq.normalized().dot(outq) * _sgn < 0:
                bad.update(((it, r), (jt, r), (jt, r + 1), (it, r + 1)))
    if not bad: break
    for (it, j) in bad:
        if j == 0 or j >= NY - 1: continue
        nb = [cols[(it - 1) % NT][j], cols[(it + 1) % NT][j], cols[it][j - 1], cols[it][j + 1]]
        cols[it][j] = _outside(sum(nb, Vector()) / 4, float(O.get("yoke_min_off", 0.0065)))
P("rib: yoke defold passes %d, still folded corners %d" % (_pass + 1, len(bad)))
NR = len(cols[0]); grid = [[bm.verts.new(p) for p in col] for col in cols]
for col in grid:
    for j, v in enumerate(col): v[_NEW] = 2 if j >= NY - 5 else 1     # top yoke rows + collar: no later push-outs (they made the yoke cut through the collar)
vrow = [0] * (NY) + [RIBH * 0.33 / TILE, RIBH * 0.66 / TILE, RIBH / TILE, (RIBH + 0.002) / TILE]
nf = 0
for it in range(NT):
    jt = (it + 1) % NT
    for r in range(NR - 1):
        try: f = bm.faces.new((grid[it][r], grid[jt][r], grid[jt][r + 1], grid[it][r + 1]))
        except ValueError: globals()["_gfail"] = globals().get("_gfail", 0) + 1; continue
        nf += 1; f.smooth = True; is_rib = r >= NY - 1; f.material_index = 1 if is_rib else 0
        f.normal_update(); fc = f.calc_center_median()
        if f.normal.dot(fc - Cc) < 0: f.normal_flip()
        for lpp in f.loops:
            vv = lpp.vert; ii = it if vv in (grid[it][r], grid[it][r + 1]) else (it + 1); rr = r if vv in (grid[it][r], grid[jt][r]) else r + 1
            if is_rib: lpp[uvl].uv = (ii * (2 * math.pi * 0.075 / NT) / TILE, vrow[rr] - vrow[NY - 1] if rr >= NY - 1 else 0.0)
            else: lpp[uvl].uv = (0.05 + 0.6 * ii / NT, 0.62 + 0.25 * rr / NY)   # plain knit area of the atlas (smooth, no mosaic)
        if is_rib: rib_faces.append(f)
P("rib: crew neck yoke + collar grid %dx%d (%d faces, %d failed)" % (NT, NR, nf, globals().get("_gfail", 0)))
# the old shirt under the yoke goes (its leftover shards poked through): a face is under the yoke when it is nearer the neck
# than the yoke's outer edge in its direction (and above that edge), with 1.2 cm of overlap kept at the edge
_eh = [Vector((e.x - nk.x, e.y - nk.y, 0)).length for e in EDGE]; _ez = [e.z for e in EDGE]
# the yoke as its own BVH; each face knows its row (0 = outer edge)
_yb = bmesh.new(); _ym = {}; _row = []
for it in range(NT):
    jt = (it + 1) % NT
    for r in range(NY - 1):
        vs = []
        for vv in (grid[it][r], grid[jt][r], grid[jt][r + 1], grid[it][r + 1]):
            if vv not in _ym: _ym[vv] = _yb.verts.new(vv.co)
            vs.append(_ym[vv])
        try: _yb.faces.new(vs); _row.append(r)
        except ValueError: pass
_yb.normal_update(); YOKE = BVHTree.FromBMesh(_yb)
def _under_yoke(p):
    """(row of the nearest yoke face, depth below the yoke) if p lies under the yoke within 4 cm, else None"""
    loc, nn, idx, dist = YOKE.find_nearest(p)
    if loc is None or dist > 0.04: return None
    out_ = (loc - Cc).normalized()
    if (p - loc).dot(out_) > 0.002: return None          # above the yoke - not covered
    return _row[idx], dist, loc
# the old shirt under the yoke goes (keep 2 rows of overlap at the yoke's outer edge)
under = []
for f in bm.faces:
    if any(v[_NEW] for v in f.verts): continue
    u = _under_yoke(f.calc_center_median())
    if u and u[0] >= int(O.get("yoke_keep_rows", 2)): under.append(f)
bmesh.ops.delete(bm, geom=under, context="FACES"); bmesh.ops.delete(bm, geom=[v for v in bm.verts if not v.link_faces], context="VERTS")
P("rib: %d old shirt faces under the yoke removed" % len(under))
bm.faces.ensure_lookup_table(); left = set(f for f in bm.faces if not any(v[_NEW] for v in f.verts)); _sm = []
while left:
    f0 = left.pop(); grp = [f0]; st = [f0]
    while st:
        f = st.pop()
        for e in f.edges:
            for f2 in e.link_faces:
                if f2 in left: left.discard(f2); grp.append(f2); st.append(f2)
    if len(grp) < 400: _sm += grp
bmesh.ops.delete(bm, geom=_sm, context="FACES"); bmesh.ops.delete(bm, geom=[v for v in bm.verts if not v.link_faces], context="VERTS")
P("rib: %d leftover shard faces removed" % len(_sm))
# glue the overlap (and anything else near the yoke, above or below it) to just beneath the yoke surface
_tk = 0
for v in bm.verts:
    if v[_NEW]: continue
    loc, nn, idx, dist = YOKE.find_nearest(v.co)
    if loc is None or dist > float(O.get("glue_max", 0.012)): continue
    if _row[idx] == 0 and (v.co - loc).dot((loc - Cc).normalized()) < -0.004: continue   # beyond the outer edge, below: leave
    w_ = 1.0 if _row[idx] >= 1 else 0.6
    v.co = v.co.lerp(loc - (loc - Cc).normalized() * 0.0025, w_); _tk += 1; v[_NEW] = 3
_yb.free()
P("rib: %d old shirt verts tucked under the yoke" % _tk)
# jeans: lengthen the leg openings 4 cm so no ankle shows between the jeans and the shoes in a relaxed stance
for lp in ordered_loops(bm):
    c_, per_ = info(lp)
    if c_.z > 0.3 or len(lp) < 20: continue
    o_ = Vector((c_.x, c_.y, 0)); a_ = Vector((0, 0, 1))
    rows = []
    for k_, (dz, fl_) in enumerate(((0.012, 1.01), (0.026, 1.035), (0.04, 1.06))):
        rows.append(([Vector((c_.x + (v.co.x - c_.x) * fl_, c_.y + (v.co.y - c_.y) * fl_, v.co.z - dz)) for v in lp], False, 0.0))
    ring(lp, rows, o_, a_); P("rib: jeans hem lengthened at z %.3f" % c_.z)
loops = ordered_loops(bm)

# ---- cuffs
for s_, S_ in (("l", "L"), ("r", "R")):
    hj = J["hand_" + s_]; la = J["lowerarm_" + s_]; a = (hj - la).normalized()
    cand = [lp for lp in loops if (info(lp)[0] - hj).length < 0.2 and len(lp) > 20]
    if not cand: P("rib: NO cuff loop", s_); continue
    lp = max(cand, key=lambda l: info(l)[1]); o = hj
    data = [(v.co.copy(),) + frame(o, a, v.co) for v in lp]
    s_cut, s_tip = CUT.get(s_, (-0.03, 0.015)); s_root = s_cut + 0.006
    def hug(s, d, off): return o + a * s + d * (radius(o, a, d, s, 0.03) + off)
    # the sleeve fabric gathers into the cuff top, then 4 rib rows hug the wrist, then the rolled edge
    rows = [([p0.lerp(hug(s_root, d, 0.010), 0.7) for p0, s0, d in data], False, 0.0)]
    for r, s in enumerate(np.linspace(s_root, s_tip, 4)):
        rows.append(([hug(s, d, 0.0055 + 0.0015 * (1 - r / 3)) for p0, s0, d in data], r > 0, (s - s_root) / TILE))
    rows.append(([hug(s_tip - 0.003, d, 0.0025) for p0, s0, d in data], True, (s_tip - s_root + 0.003) / TILE))
    ring(lp, rows, o, a); P("rib: cuff %s, %.3f m" % (s_, CUFF))

# ---- hem band (the sweatshirt's bottom edge)
uvv = lambda lp: np.mean([l2[uvl].uv.y for v in lp for l2 in v.link_loops])
uvu = lambda lp: np.mean([l2[uvl].uv.x for v in lp for l2 in v.link_loops])
zh = (J["thigh_l"].z + J["thigh_r"].z) / 2
cand = [lp for lp in loops if abs(info(lp)[0].z - zh) < 0.22 and info(lp)[1] > 0.6 and (uvv(lp) > 0.5 or uvu(lp) > 0.72)]
P("rib: hem candidates", [(len(l), round(info(l)[0].z, 3), round(uvv(l), 2)) for l in cand])
if cand:
    lp = max(cand, key=lambda l: info(l)[0].z)   # the top's hem is the highest wide loop of the top
    c = info(lp)[0]; o = Vector((c.x, c.y, 0)); a = Vector((0, 0, 1)); HEM = float(O.get("hem", 0.05))
    data = [(v.co.copy(),) + frame(o, a, v.co) for v in lp]
    def hug(s, d, off): return o + a * s + d * (radius(o, a, d, s, 0.15) + off)
    z0 = min(d[1] for d in data)
    rows = []
    for r, s in enumerate(np.linspace(0.0, HEM, 4)):
        rows.append(([p0.lerp(hug(s0 - s, d, 0.022), min(1.0, 0.45 + r * 0.3)) for p0, s0, d in data], True, s / TILE))
    rows.append(([hug(s0 - HEM + 0.003, d, 0.016) for p0, s0, d in data], True, (HEM + 0.003) / TILE))
    ring(lp, rows, o, a); P("rib: hem band %.3f m on loop of %d" % (HEM, len(lp)))
    # v3: the jeans' fly / waistband must stay under the sweatshirt: any jeans vertex above the hem's bottom edge (+1 cm)
    # is pulled in to 4 mm off the body (C's fly bunched out in front of the hem band)
    zb_ = min(d[1] for d in data) - HEM + 0.01; _jn = 0
    for v in bm.verts:
        if v[_NEW] or v.co.z < zb_ or v.co.z > zh + 0.25: continue
        uvs = [l2[uvl].uv for l2 in v.link_loops]
        if not uvs or not all(u.y < 0.595 and u.x < 0.745 for u in uvs): continue     # jeans part of the atlas only
        loc, nn, _, _ = BODY.find_nearest(v.co)
        if loc is None: continue
        w_ = min(1.0, (v.co.z - zb_) / 0.015 + 0.3); v.co = v.co.lerp(loc + nn * 0.004, w_); _jn += 1
    P("rib: %d jeans verts tucked under the hem" % _jn)
# close leftover tears on the upper body (the tee's notched shoulders): any small boundary loop above the chest
_fill = []
for lp in ordered_loops(bm):
    c_, per_ = info(lp)
    if per_ < 0.35 and c_.z > nk.z - 0.3 and not any(v[_NEW] for v in lp): _fill += [e for v in lp for e in v.link_edges if e.is_boundary]
    elif c_.z > nk.z - 0.3: P("rib: upper loop kept n=%d per=%.3f z=%.3f new=%s" % (len(lp), per_, c_.z, any(v[_NEW] for v in lp)))
if _fill:
    res = bmesh.ops.holes_fill(bm, edges=list(set(_fill)), sides=0); newf = set(res["faces"])
    for f in newf:
        for lpp in f.loops:
            o_ = [l2[uvl].uv for l2 in lpp.vert.link_loops if l2.face not in newf]
            if o_: lpp[uvl].uv = sum(o_, Vector((0, 0))) / len(o_)
    bmesh.ops.triangulate(bm, faces=list(newf)); P("rib: filled %d upper-body tears" % len(newf))
bm.normal_update(); bm.to_mesh(cl.data); bm.free(); cl.data.update()
P("rib: %d rib faces" % len(rib_faces))
# fleece drape over the chest/back: smooth the torso hard (bridges the pecs / spine dips), then push back outside the body
_rn0 = cl.data.attributes.get("ribnew"); _rv0 = [x.value for x in _rn0.data] if _rn0 else [0] * len(cl.data.vertices)
_gt = cl.vertex_groups.new(name="_torso")
for v in cl.data.vertices:
    if _rv0[v.index]: continue
    h_ = Vector((v.co.x - nk.x, v.co.y - nk.y, 0)); it = int(round((math.atan2(h_.y, h_.x) % (2 * math.pi)) / (2 * math.pi) * NT)) % NT
    _a, _b = _eh[it] - h_.length, v.co.z - _ez[it]; din = min(_a, _b) if min(_a, _b) < 0 else max(_a, _b)
    wy = min(1.0, max(0.0, (-din - 0.035) / 0.04))       # 0 under / near the yoke, 1 well clear of it
    if wy <= 0: continue
    z = v.co.z; ax_ = abs(v.co.x)
    if zh + 0.08 < z < nk.z - 0.03 and ax_ < 0.2:
        w_ = min(1.0, (z - zh - 0.08) / 0.08) * min(1.0, (0.2 - ax_) / 0.05) * wy; _gt.add([v.index], w_, "REPLACE")
_m = cl.modifiers.new("_drape", "LAPLACIANSMOOTH"); _m.vertex_group = "_torso"; _m.iterations = int(O.get("drape_iter", 25)); _m.lambda_factor = 0.8; _m.use_volume_preserve = False
with bpy.context.temp_override(object=cl, active_object=cl): bpy.ops.object.modifier_apply(modifier="_drape")
_m = cl.modifiers.new("_drape2", "SHRINKWRAP"); _m.target = MHW; _m.wrap_method = "NEAREST_SURFACEPOINT"; _m.wrap_mode = "OUTSIDE"; _m.offset = float(O.get("torso_off", 0.016)); _m.vertex_group = "_torso"
with bpy.context.temp_override(object=cl, active_object=cl): bpy.ops.object.modifier_apply(modifier="_drape2")
# v4 (design round 11/29: "get rid of the visible chest muscles", "drapes over the belly"): fabric bridges hollows instead of
# following them - alternate smoothing and an outside push a few times; the hollows between / under the chest fill in, the
# shirt only touches the high points (chest, belly) and falls straight from them
for _k in range(int(O.get("bridge_passes", 0))):
    _m = cl.modifiers.new("_br", "LAPLACIANSMOOTH"); _m.vertex_group = "_torso"; _m.iterations = int(O.get("bridge_iter", 15)); _m.lambda_factor = 0.8; _m.use_volume_preserve = False
    with bpy.context.temp_override(object=cl, active_object=cl): bpy.ops.object.modifier_apply(modifier="_br")
    _m = cl.modifiers.new("_br2", "SHRINKWRAP"); _m.target = MHW; _m.wrap_method = "NEAREST_SURFACEPOINT"; _m.wrap_mode = "OUTSIDE"; _m.offset = float(O.get("bridge_off", 0.010)); _m.vertex_group = "_torso"
    with bpy.context.temp_override(object=cl, active_object=cl): bpy.ops.object.modifier_apply(modifier="_br2")
cl.vertex_groups.remove(cl.vertex_groups["_torso"]); P("rib: torso drape smoothed, bridge passes %d" % int(O.get("bridge_passes", 0)))
_g = cl.vertex_groups.new(name="_up"); _rn = cl.data.attributes.get("ribnew"); _rnv = [x.value for x in _rn.data] if _rn else [0] * len(cl.data.vertices)
_g.add([v.index for v in cl.data.vertices if _rnv[v.index] not in (2, 3) and v.co.z > nk.z - 0.3 and (Vector((v.co.x - nk.x, v.co.y - nk.y, 0))).length < 0.34], 1.0, "REPLACE")
_m = cl.modifiers.new("_sm", "LAPLACIANSMOOTH"); _m.vertex_group = "_up"; _m.iterations = 12; _m.lambda_factor = 0.6; _m.use_volume_preserve = True
with bpy.context.temp_override(object=cl, active_object=cl): bpy.ops.object.modifier_apply(modifier="_sm")
_m = cl.modifiers.new("_up2", "SHRINKWRAP"); _m.target = MHW; _m.wrap_method = "NEAREST_SURFACEPOINT"; _m.wrap_mode = "OUTSIDE"; _m.offset = 0.008; _m.vertex_group = "_up"
with bpy.context.temp_override(object=cl, active_object=cl): bpy.ops.object.modifier_apply(modifier="_up2")
cl.vertex_groups.remove(cl.vertex_groups["_up"])
# v4: the chest itself (below the yoke, above the belly): same bridging so no pec / bust outline or yoke step shows through
if int(O.get("chest_passes", 0)):
    _rnc = cl.data.attributes.get("ribnew"); _rvc = [x.value for x in _rnc.data] if _rnc else [0] * len(cl.data.vertices)
    _gc = cl.vertex_groups.new(name="_chest")
    for v in cl.data.vertices:
        if _rvc[v.index] or abs(v.co.x - nk.x) > 0.22: continue
        _h = Vector((v.co.x - nk.x, v.co.y - nk.y, 0)); _it = int(round((math.atan2(_h.y, _h.x) % (2 * math.pi)) / (2 * math.pi) * NT)) % NT
        z = v.co.z; lo, hi = zh + 0.12, min(nk.z - float(O.get("chest_top", 0.06)), _ez[_it] - 0.03 if O.get("chest_clear_yoke", 1) else 9.0)   # stay clear of the yoke edge (moving the shirt there opens gaps)
        if lo < z < hi: _gc.add([v.index], min(1.0, (z - lo) / 0.06, (hi - z) / 0.04, (0.22 - abs(v.co.x - nk.x)) / 0.05), "REPLACE")
    _gca = cl.vertex_groups.new(name="_chestall"); _gca.add([v.index for v in cl.data.vertices if any(g.group == _gc.index and g.weight > 0 for g in v.groups)], 1.0, "REPLACE")
    for _k in range(int(O.get("chest_passes", 0))):
        _m = cl.modifiers.new("_cs", "LAPLACIANSMOOTH"); _m.vertex_group = "_chest"; _m.iterations = 10; _m.lambda_factor = 0.8; _m.use_volume_preserve = False
        with bpy.context.temp_override(object=cl, active_object=cl): bpy.ops.object.modifier_apply(modifier="_cs")
        _m = cl.modifiers.new("_cs2", "SHRINKWRAP"); _m.target = MHW; _m.wrap_method = "NEAREST_SURFACEPOINT"; _m.wrap_mode = "OUTSIDE"; _m.offset = float(O.get("bridge_off", 0.010)); _m.vertex_group = "_chestall"   # full weight: a partial push leaves skin showing
        with bpy.context.temp_override(object=cl, active_object=cl): bpy.ops.object.modifier_apply(modifier="_cs2")
    cl.vertex_groups.remove(cl.vertex_groups["_chest"]); cl.vertex_groups.remove(cl.vertex_groups["_chestall"]); P("rib: chest bridged x%d" % int(O.get("chest_passes", 0)))

# ---- the rib knit texture (colour of the sweatshirt, a touch darker) + its normal map
Hh = Ww = 512; uu = np.linspace(0, 24 * 2 * math.pi, Ww, endpoint=False)[None, :].repeat(Hh, 0)
prof = 0.5 + 0.5 * np.cos(uu); col = np.array(O["sweat"], np.float32) * 0.93
rgb = col[None, None, :] * (0.86 + 0.14 * prof[..., None]) * (0.96 + 0.04 * np.random.default_rng(3).random((Hh, Ww, 1)))
save(np.concatenate([rgb.clip(0, 1), np.ones((Hh, Ww, 1), np.float32)], -1).astype(np.float32), TEX + "/rib_diffuse.png")
dh = -np.sin(uu) * 1.0; nrm = np.stack([dh, np.zeros_like(dh), np.ones_like(dh)], -1); nrm /= np.linalg.norm(nrm, axis=-1, keepdims=True)
save(np.concatenate([(nrm * 0.5 + 0.5).astype(np.float32), np.ones((Hh, Ww, 1), np.float32)], -1), TEX + "/rib_normal.png")


# v4: last word on the upper body - every plain shirt vertex sits at least final_off outside the body (a round chest still
# poked through between the earlier passes)
if float(O.get("final_off", 0)) > 0:
    _rnf = cl.data.attributes.get("ribnew"); _rvf = [x.value for x in _rnf.data] if _rnf else [0] * len(cl.data.vertices)
    _gf = cl.vertex_groups.new(name="_final"); _gf.add([v.index for v in cl.data.vertices if _rvf[v.index] not in (2, 3) and v.co.z > zh + 0.08 and abs(v.co.x - nk.x) < 0.24], 1.0, "REPLACE")
    _m = cl.modifiers.new("_fin", "SHRINKWRAP"); _m.target = MHW; _m.wrap_method = "NEAREST_SURFACEPOINT"; _m.wrap_mode = "OUTSIDE"; _m.offset = float(O["final_off"]); _m.vertex_group = "_final"
    with bpy.context.temp_override(object=cl, active_object=cl): bpy.ops.object.modifier_apply(modifier="_fin")
    cl.vertex_groups.remove(cl.vertex_groups["_final"]); P("rib: final outside push %.3f" % float(O["final_off"]))

# ---- anti-poke (upper body): wherever the body surface comes within 6 mm of the shirt (or through it) between shirt vertices,
# lift the nearby shirt vertices off the body along the body normal (the shrinkwrap only checks the shirt's own vertices)
from mathutils import kdtree as _kd2
_bw = MHW.data; _bw.calc_normals_split() if hasattr(_bw, "calc_normals_split") else None
_bodyp = [(v.co.copy(), v.normal.copy()) for v in _bw.vertices if v.co.z > nk.z - 0.28]
_rn = cl.data.attributes.get("ribnew"); _rnv = [x.value for x in _rn.data] if _rn else [0] * len(cl.data.vertices)
for _pass in range(int(O.get("antipoke_passes", 5))):
    gk = _kd2.KDTree(len(cl.data.vertices))
    for v in cl.data.vertices: gk.insert(v.co, v.index)
    gk.balance(); moved = {}
    for p, n in _bodyp:
        near = gk.find_range(p, 0.025)
        if not near: continue
        # how far out the shirt sits over this body point (its nearest vertices, along the body normal)
        hgt = min((co - p).dot(n) for co, i, d in near)
        if hgt >= 0.008: continue
        for co, i, d in near:
            if _rnv[i] in (2, 3): continue
            need = float(O.get("antipoke_to", 0.012)) - (co - p).dot(n)
            if need > 0: f_ = 1.0 if d < 0.014 else max(0.0, 1 - (d - 0.014) / 0.011); moved[i] = max(moved.get(i, 0.0), need * f_)
    for i, dv in moved.items():
        v = cl.data.vertices[i]; loc, nn, _, _ = BODY.find_nearest(v.co); v.co += (nn if nn is not None else Vector((0, 0, 1))) * dv
    cl.data.update(); P("rib: anti-poke pass %d moved %d verts" % (_pass, len(moved)))

if int(O.get("drape_hull", 0)): exec(open("C:/Users/lilli/AI-Shared/projects/heartbeat-tv/field-trip-series/characters/inventor/scripts/fit_drape.py").read())
