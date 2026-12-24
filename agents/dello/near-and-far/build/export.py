# One anchor to one small file for the browser: face with its moving parts, eyes, brows, lashes, sweater, collar, hands and a few arm poses.
#   blender --python export.py -- nora      -> out/<who>.bin, and a still copy out/<who>_still.blend for baking the studio's light onto them
import sys, os, json, gzip, time; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from folk import *
import bmesh; from mathutils.bvhtree import BVHTree; from mathutils import Quaternion
who = sys.argv[sys.argv.index('--') + 1]; T0 = time.time(); F = who == 'nora'; bpy.ops.preferences.addon_enable(module='bl_ext.user_default.mpfb'); bpy.ops.wm.open_mainfile(filepath=ROOT + '/out/%s_dressed.blend' % who); sc = bpy.context.scene; sc.frame_set(sc.frame_end); view = bpy.context.view_layer
from bl_ext.user_default.mpfb.services.targetservice import TargetService as T
from bl_ext.user_default.mpfb.services.clothesservice import ClothesService as CS
import bl_ext.user_default.mpfb as mp
TG = os.path.dirname(mp.__file__) + '/data/targets/'; O = {o.name: o for o in bpy.data.objects}; body = next(o for o in O.values() if o.type == 'MESH' and len(o.data.vertices) > 19000); rig = next(o for o in O.values() if o.type == 'ARMATURE'); by = lambda s: next(o for n, o in O.items() if s in n)
parts = dict(eyes=by('high-poly'), tongue=by('tongue'), brow=by('eyebrow'), lash=by('eyelashes')); K = O['sweater']; RW = rig.matrix_world.copy(); BIND = {b.name: (RW @ b.matrix) for b in rig.pose.bones}
s = body.modifiers.new('ss', 'SUBSURF'); s.levels = s.render_levels = 1
# ---- face parts that move, measured in this pose
UNITS = dict(open='mouth-open', part='mouth-part-later', smile='mouth-corner-puller', wide='mouth-retraction', purse='mouth-pursing', out='mouth-protusion', press='mouth-compression', low='mouth-depression', evert='mouth-eversion', up='mouth-upward-retraction', blink=('eye-left-closure', 'eye-right-closure'), browup=('eyebrows-left-inner-up', 'eyebrows-right-inner-up', 'eyebrows-left-extern-up', 'eyebrows-right-extern-up'), browin=('eyebrows-left-inner-up', 'eyebrows-right-inner-up'), browdown=('eyebrows-left-down', 'eyebrows-right-down'), squint=('eye-left-slit', 'eye-right-slit'))
alls = dict(skin=body, **parts)
def snap(first=False):
    if not first:
        for o in parts.values(): CS.fit_clothes_to_human(o, body, set_parent=False)
        for k in list(body.data.shape_keys.key_blocks):
            if k.name.startswith('temporary_fitting'): body.shape_key_remove(k)
    view.update(); dg = bpy.context.evaluated_depsgraph_get(); R = {}
    for n, o in alls.items():
        e = o.evaluated_get(dg); m = e.to_mesh(); a = np.empty(len(m.vertices) * 3, 'f4'); m.vertices.foreach_get('co', a); W = np.array(o.matrix_world); R[n] = a.reshape(-1, 3) @ W[:3, :3].T + W[:3, 3]; e.to_mesh_clear()
    return R
base = snap(); morph = {}
for u, fs in UNITS.items():
    ks = []
    for f in ([fs] if isinstance(fs, str) else fs): T.load_target(body, TG + 'expression/units/caucasian/%s.target.gz' % f, weight=1.0, name='x_' + f); ks.append('x_' + f)
    for k in ks: body.data.shape_keys.key_blocks[k].value = 1
    morph[u] = snap()
    for k in ks: body.shape_key_remove(body.data.shape_keys.key_blocks[k])
print('MORPHS %.0f s' % (time.time() - T0)); ey = base['eyes']; L_, R_ = ey[ey[:, 0] > 0], ey[ey[:, 0] < 0]; EL, ER = (L_.min(0) + L_.max(0)) / 2, (R_.min(0) + R_.max(0)) / 2
# a face is never the same on both sides: a hair of difference in jaw, brows and mouth
az = WHO[who]['asym']; ez = EL[2]; g = lambda v, m, s_: np.exp(-((v - m) / s_) ** 2)
def bend(P, eyes=False):
    P = P.copy(); 
    if not eyes: w = (P[:, 1] < EL[1] + .07) * (P[:, 2] > ez - .16); P[:, 0] += w * az['jaw'] * g(P[:, 2], ez - .105, .035); P[:, 2] += w * np.sign(P[:, 0]) * np.clip(np.abs(P[:, 0]) / .03, 0, 1) * (az['brow'] * g(P[:, 2], ez + .022, .014) + az['mouth'] * g(P[:, 2], ez - .066, .014))
    return P
base = {n: bend(v, n == 'eyes') for n, v in base.items()}; morph = {u: {n: bend(v, n == 'eyes') for n, v in m.items()} for u, m in morph.items()}
# ---- bones: everything from the waist up
par0 = {b.name: (b.parent.name if b.parent else None) for b in rig.data.bones}; keepb = [b.name for b in rig.data.bones if b.name.startswith(('spine', 'neck', 'head', 'clavicle', 'upperarm', 'lowerarm', 'hand', 'index', 'middle', 'ring', 'pinky', 'thumb')) and 'twist' not in b.name]; BI = {n: i for i, n in enumerate(keepb)}
def up_to(n):
    while n and n not in BI: n = par0.get(n)
    return n
PAR = [BI.get(up_to(par0[n]), -1) if par0[n] else -1 for n in keepb]; to = lambda n: BI.get(up_to(n), BI[keepb[0]]) if n in par0 else None; swz = lambda a: np.stack([a[..., 0], a[..., 2], -a[..., 1]], -1); S3 = np.array([[1, 0, 0], [0, 0, 1], [0, -1, 0]], 'f8')
def quat(R): q = Matrix(R.tolist()).to_quaternion(); return [round(q.x, 5), round(q.y, 5), round(q.z, 5), round(q.w, 5)]
# ---- arm poses, as turns away from the resting pose
MO = open('C:/Users/lilli/Projects/kingdom/blender/build_motion.py', encoding='utf8').read(); MO = MO[MO.index("view.update(); GROUND"):MO.index("# ---- key every pose")]
act = rig.animation_data.action if rig.animation_data else None; rig.animation_data_clear(); ns = dict(bpy=bpy, math=math, json=json, Vector=Vector, Matrix=Matrix, rig=rig, body=body, view=view, __name__='mo'); s.show_viewport = False; exec(MO, ns); [ns['LOCAL'].__setitem__('hand_' + q, -ns['LOCAL']['hand_' + q]) for q in 'lr']
U = ns['arm_pts']; dn = sc['dn']; k0 = ns['sit'](1.0); k0.update(pel=(0, 0, dn), ppitch=0, pyaw=0, proll=0, lean=5 if F else 6, twist=0, head=(3, 0))
if F:
    AL = dict(rest=U((.255, .150, .800), (.115, .335, .792), (.045, .395, .800), palm=(-.10, .05, -1), curl=20), open=U((.285, .150, .815), (.205, .375, .865), (.190, .450, .915), palm=(-.55, .10, .75), curl=14), beat=U((.270, .150, .808), (.150, .365, .850), (.100, .440, .870), palm=(-.85, .10, -.25), curl=24), wide=U((.310, .130, .815), (.300, .360, .850), (.320, .440, .885), palm=(-.35, .10, .85), curl=12))
    AR = dict(rest=U((.260, .145, .798), (.110, .345, .775), (.030, .390, .772), palm=(.10, .05, -1), curl=24), open=U((.285, .150, .815), (.205, .375, .865), (.190, .450, .915), palm=(.55, .10, .75), curl=14), beat=U((.270, .150, .808), (.150, .365, .850), (.100, .440, .870), palm=(.85, .10, -.25), curl=24), wide=U((.310, .130, .815), (.300, .360, .850), (.320, .440, .885), palm=(.35, .10, .85), curl=12))
else:
    AL = dict(rest=U((.300, .160, .803), (.150, .365, .785), (.085, .430, .778), palm=(-.35, .05, -1), curl=30), open=U((.330, .160, .820), (.235, .400, .870), (.220, .480, .915), palm=(-.55, .10, .75), curl=16), beat=U((.315, .160, .812), (.180, .395, .855), (.130, .475, .872), palm=(-.85, .10, -.25), curl=30), wide=U((.350, .140, .820), (.335, .385, .855), (.355, .470, .890), palm=(-.35, .10, .85), curl=14))
    AR = dict(rest=U((.300, .165, .803), (.135, .385, .786), (.060, .445, .782), palm=(.35, .05, -1), curl=34), open=U((.330, .160, .820), (.235, .400, .870), (.220, .480, .915), palm=(.55, .10, .75), curl=16), beat=U((.315, .160, .812), (.180, .395, .855), (.130, .475, .872), palm=(.85, .10, -.25), curl=30), wide=U((.350, .140, .820), (.335, .385, .855), (.355, .470, .890), palm=(.35, .10, .85), curl=14))
def world(): view.update(); return {n: np.array((RW @ rig.pose.bones[n].matrix).to_3x3().normalized()) for n in keepb}
poses = {}; ref = None
for nm in ('rest', 'open', 'beat', 'wide'):
    q = dict(k0); q['armL'] = AL[nm]; q['armR'] = AR[nm]; ns['set_pose'](q); W = world(); ref = ref or W; D = {n: S3 @ (W[n] @ ref[n].T) @ S3.T for n in keepb}; poses[nm] = {n: quat(D[keepb[PAR[i]]].T @ D[n] if PAR[i] >= 0 else D[n]) for i, n in enumerate(keepb)}
err = max(np.linalg.norm(np.array(BIND[n].to_3x3().normalized()) - ref[n]) for n in keepb); print('BIND matches rest pose, worst', round(float(err), 4)); q = dict(k0); q['armL'], q['armR'] = AL['rest'], AR['rest']; ns['set_pose'](q); s.show_viewport = True
for nm in poses: poses[nm] = {n: v for n, v in poses[nm].items() if v[3] < .99995}
# ---- the front of the sweater hangs in one soft plane, and his sleeves end in long knit cuffs shaped to the arm
CUFF = []; me = K.data; Kp = np.array([K.matrix_world @ v.co for v in me.vertices]); ed = np.array([e_.vertices for e_ in me.edges]); ss_ = lambda a, b, x: (lambda t: t * t * (3 - 2 * t))(np.clip((x - a) / (b - a), 0, 1)); cyb = BIND['spine_03'].translation.y; wc = ss_(.150, .095, np.abs(Kp[:, 0])) * ss_(.80, .88, Kp[:, 2]) * ss_(1.045, .965, Kp[:, 2]) * ss_(cyb - .02, cyb - .07, Kp[:, 1]); cnt = np.zeros(len(Kp)); np.add.at(cnt, ed[:, 0], 1); np.add.at(cnt, ed[:, 1], 1)
for _ in range(170): A_ = np.zeros_like(Kp); np.add.at(A_, ed[:, 0], Kp[ed[:, 1]]); np.add.at(A_, ed[:, 1], Kp[ed[:, 0]]); Kp += (wc * .55)[:, None] * (A_ / cnt[:, None] - Kp)
from mathutils.bvhtree import BVHTree          # and it never sinks into the body: everywhere it stays a finger's width off the skin
e_ = body.evaluated_get(bpy.context.evaluated_depsgraph_get()); m_ = e_.to_mesh(); tb = BVHTree.FromPolygons(base['skin'].tolist(), [tuple(q.vertices) for q in m_.polygons]); e_.to_mesh_clear(); arm = np.array([sum(g_.weight for g_ in v.groups if K.vertex_groups[g_.group].name.startswith(('lowerarm', 'hand', 'thumb', 'index', 'middle', 'ring', 'pinky'))) for v in me.vertices]); hit = 0
for rnd_ in range(3):
    for i in np.where((arm < .3) & (Kp[:, 2] > .78))[0]:
        h_, n_, _, d_ = tb.find_nearest(Kp[i].tolist())
        if h_ is None or d_ > .06: continue
        q = (Kp[i] - np.array(h_)) @ np.array(n_)
        if q < .009: Kp[i] += np.array(n_) * (.0095 - q); hit += rnd_ == 0
    if rnd_ < 2:
        A_ = np.zeros_like(Kp); np.add.at(A_, ed[:, 0], Kp[ed[:, 1]]); np.add.at(A_, ed[:, 1], Kp[ed[:, 0]]); w_ = ((arm < .3) & (cnt > 3) & (Kp[:, 2] < 1.09))[:, None] * .35; Kp += w_ * (A_ / cnt[:, None] - Kp)
# the front is a loose jumper, not a second skin: over the chest it hangs from the fullest point in one plain fall of cloth
gx, gz = np.arange(-.20, .2001, .005), np.arange(.74, 1.1301, .005); FY = np.full((len(gz), len(gx)), 9.); Bk = base['skin']; near_ = np.full(len(Bk), 9.)          # chest only: leave out everything close to the arms and hands, which rest further forward
for q in 'lr':
    p_ = [np.array(BIND[n_ + '_' + q].translation) for n_ in ('upperarm', 'lowerarm', 'hand', 'middle_01', 'middle_03')]; p_[0] = p_[0] * .35 + p_[1] * .65
    for a_, b_ in zip(p_, p_[1:]): t_ = np.clip(((Bk - a_) @ (b_ - a_)) / ((b_ - a_) @ (b_ - a_)), 0, 1); near_ = np.minimum(near_, np.linalg.norm(Bk - a_ - t_[:, None] * (b_ - a_), axis=1))
fr = Bk[(Bk[:, 1] < cyb + .02) & (near_ > .075)]
for a_, b_, c_ in fr[(np.abs(fr[:, 0]) < .20) & (fr[:, 2] > .74) & (fr[:, 2] < 1.13)]: i_, j_ = int(round((c_ - .74) / .005)), int(round((a_ + .20) / .005)); FY[max(0, i_ - 1):i_ + 2, max(0, j_ - 1):j_ + 2] = np.minimum(FY[max(0, i_ - 1):i_ + 2, max(0, j_ - 1):j_ + 2], b_)
FY[FY > 8] = np.nan; row = np.array([np.nanmin(q) if np.isfinite(q).any() else np.nan for q in FY]); row = np.where(np.isfinite(row), row, np.nanmax(row)); full = int((.86 - .74) / .005 + np.argmin(row[int((.86 - .74) / .005):int((1.06 - .74) / .005)])); print('CHEST', [(round(float(z_), 2), round(float(v_ - cyb), 3)) for z_, v_ in zip(gz[::6], row[::6])]); H_ = np.empty_like(row)
for i_ in range(len(row)): H_[i_] = row[i_] if i_ >= full else min(row[i_], row[full] + (full - i_) * .005 * .16)
def gs(a, s_): k_ = np.exp(-np.arange(-int(3 * s_), int(3 * s_) + 1) ** 2 / (2 * s_ * s_)); k_ /= k_.sum(); return np.convolve(np.pad(a, len(k_) // 2, 'edge'), k_, 'valid')
H_ = np.array([H_[max(0, i_ - 5):i_ + 6].min() for i_ in range(len(H_))]); H_ = gs(H_, 5) - (.012 if F else .008); hz_ = np.interp(Kp[:, 2], gz, H_); rx_ = .170; want_ = hz_ + .058 * (np.abs(Kp[:, 0]) / rx_) ** 3.4; w_ = ss_(.165, .125, np.abs(Kp[:, 0])) * ss_(.76, .80, Kp[:, 2]) * ss_(1.085, 1.02, Kp[:, 2]) * (Kp[:, 1] < cyb + .0) * (arm < .3); was_ = Kp[:, 1].copy(); Kp[:, 1] = np.minimum(Kp[:, 1] + 1e9 * (w_ <= 0), Kp[:, 1] * (1 - w_) + want_ * w_) if False else Kp[:, 1] * (1 - w_) + want_ * w_
for _ in range(26): A_ = np.zeros_like(Kp); np.add.at(A_, ed[:, 0], Kp[ed[:, 1]]); np.add.at(A_, ed[:, 1], Kp[ed[:, 0]]); q_ = ss_(.200, .14, np.abs(Kp[:, 0])) * ss_(.75, .80, Kp[:, 2]) * ss_(1.095, 1.05, Kp[:, 2]) * (Kp[:, 1] < cyb + .03) * (arm < .3) * (cnt > 3); Kp += (q_ * .5)[:, None] * (A_ / cnt[:, None] - Kp)
for i in np.where((arm < .3) & (Kp[:, 2] > .78))[0]:
    h_, n_, _, d_ = tb.find_nearest(Kp[i].tolist())
    if h_ is not None and d_ < .06 and w_[i] < .6: q = (Kp[i] - np.array(h_)) @ np.array(n_); Kp[i] += np.array(n_) * max(0, .0075 - q)
for _ in range(12): A_ = np.zeros_like(Kp); np.add.at(A_, ed[:, 0], Kp[ed[:, 1]]); np.add.at(A_, ed[:, 1], Kp[ed[:, 0]]); q_ = ss_(.175, .13, np.abs(Kp[:, 0])) * ss_(.75, .80, Kp[:, 2]) * ss_(1.075, 1.03, Kp[:, 2]) * (Kp[:, 1] < cyb + .02) * (arm < .3) * (cnt > 0); Kp += (q_ * .6)[:, None] * (A_ / np.maximum(cnt, 1)[:, None] - Kp)          # no pinched points left in the front
print('DRAPE hangs from z %.3f, front moved up to %.1f cm' % (gz[full], np.abs(Kp[:, 1] - was_).max() * 100)); print('SWEATER lifted off the skin at', hit)
# sleeves: refitted ring by ring, from a smooth end inside the cuff back to where the cloth already sits well on the arm
from collections import defaultdict
gi_ = {g_.name: g_ for g_ in K.vertex_groups}; Sk = base['skin']; NB = defaultdict(list); fc_ = defaultdict(int)
for x_, y_ in ed: NB[x_].append(y_); NB[y_].append(x_)
for p_ in me.polygons:
    for e_ in p_.edge_keys: fc_[tuple(sorted(e_))] += 1
BD = defaultdict(list)
for (x_, y_), n_ in fc_.items():
    if n_ == 1: BD[x_].append(y_); BD[y_].append(x_)
if True:
    for q in 'lr':
        w0 = np.array(BIND['hand_' + q].translation); u_ = np.array((BIND['hand_' + q].translation - BIND['lowerarm_' + q].translation).normalized()); f1 = np.cross(u_, [0, 0, 1.]); f1 /= np.linalg.norm(f1); f2 = np.cross(u_, f1); dS = Sk - w0; tS = dS @ u_; aS = np.arctan2(dS @ f2, dS @ f1); rS = np.hypot(dS @ f1, dS @ f2); okS = (rS < .075) & (tS > -.26) & (tS < .02); TT = np.linspace(-.238, .0, 25); AA = np.linspace(-np.pi, np.pi, 33); RR = np.zeros((25, 33))
        for i_, t_ in enumerate(TT):
            for j_, a_ in enumerate(AA): d_ = np.abs((aS - a_ + np.pi) % (2 * np.pi) - np.pi); w_ = okS * np.exp(-(d_ / .22) ** 2 - ((tS - t_) / .012) ** 2); RR[i_, j_] = (w_ * rS).sum() / max(w_.sum(), 1e-9)
        def rad(t_, a_): x_ = np.clip((np.asarray(t_) - TT[0]) / (TT[1] - TT[0]), 0, 23.999); y_ = (np.asarray(a_) + np.pi) / (2 * np.pi) * 32; i_, j_ = x_.astype(int), np.clip(y_.astype(int), 0, 31); fx, fy = x_ - i_, y_ - j_; return (RR[i_, j_] * (1 - fx) + RR[i_ + 1, j_] * fx) * (1 - fy) + (RR[i_, j_ + 1] * (1 - fx) + RR[i_ + 1, j_ + 1] * fx) * fy
        el = np.array(BIND['lowerarm_' + q].translation); todo = {i for i in BD if np.sign(Kp[i, 0]) == (1 if q == 'l' else -1)}; loops = []
        while todo:
            lp = [todo.pop()]
            while True:
                nx = next((n_ for n_ in BD[lp[-1]] if n_ in todo), None)
                if nx is None: break
                lp.append(nx); todo.discard(nx)
            loops.append(lp)
        lp = min((l_ for l_ in loops if len(l_) > 12), key=lambda l_: np.linalg.norm(Kp[l_].mean(0) - w0)); hop = np.full(len(Kp), 999); hop[lp] = 0; src = np.full(len(Kp), -1); front = list(lp)
        for d_ in range(1, 60):
            nf = []
            for i in front:
                for j in NB[i]:
                    if hop[j] == 999: hop[j] = d_; nf.append(j)
            front = nf
        sh = np.array(BIND['upperarm_' + q].translation); ax = (sh - el) / np.linalg.norm(sh - el); N_ = next(d_ for d_ in range(8, 40) if ((Kp[hop == d_] - el) @ ax).min() > -.012); ring = np.where(hop == N_)[0]; print('SLEEVE', q, 'rim', len(lp), 'good from ring', N_, 'of', len(ring), 'points')
        QR = np.array(Vector((-u_).tolist()).rotation_difference(Vector(ax.tolist())).to_matrix()); cR = Kp[ring].mean(0); angN = np.arctan2((Kp - cR) @ (QR @ f2), (Kp - cR) @ (QR @ f1)); radN = np.linalg.norm((Kp - cR) - ((Kp - cR) @ ax)[:, None] * ax, axis=1); lonN = (Kp - cR) @ ax
        def carry(z, order, back):          # which way round each point faces, handed on one ring at a time
            for d_ in order:
                P_ = np.where(hop == d_)[0]; new = {}; late = []
                for i in P_:
                    y_ = [z[j] for j in NB[i] if hop[j] == d_ + back and j in z]
                    if y_ and abs(np.mean(y_)) > .02: new[int(i)] = np.mean(y_)
                    else: late.append(int(i))
                for _ in range(4):
                    for i in list(late):
                        y_ = [new[j] for j in NB[i] if j in new]
                        if y_: new[i] = np.mean(y_); late.remove(i)
                for i in late: k_ = min(new, key=lambda j: np.linalg.norm(Kp[j] - Kp[i])); new[i] = new[k_]
                m_ = np.mean(list(new.values())); z.update({i: (v - .8 * m_) / max(abs(v - .8 * m_), 1e-6) for i, v in new.items()})
            return z
        zd = carry({int(i): np.exp(1j * angN[i]) for i in ring}, range(N_ - 1, -1, -1), 1); n_ = len(lp); pa = 2 * np.pi * np.arange(n_) / n_; lb = np.array([zd[i] for i in lp]); best = max((abs(np.mean(lb * np.exp(-1j * s_ * pa))), s_) for s_ in (1, -1)); off = np.angle(np.mean(lb * np.exp(-1j * best[1] * pa))); print('  turn', best)
        zu = carry({int(i): np.exp(1j * (best[1] * pa[k_] + off)) for k_, i in enumerate(lp)}, range(1, N_), -1); rN = lambda a_: np.interp(a_, *(lambda o_: (np.r_[angN[ring][o_][-1] - 2 * np.pi, angN[ring][o_], angN[ring][o_][0] + 2 * np.pi], np.r_[radN[ring][o_][-1], radN[ring][o_], radN[ring][o_][0]]))(np.argsort(angN[ring]))); lN = lambda a_: np.interp(a_, *(lambda o_: (np.r_[angN[ring][o_][-1] - 2 * np.pi, angN[ring][o_], angN[ring][o_][0] + 2 * np.pi], np.r_[lonN[ring][o_][-1], lonN[ring][o_], lonN[ring][o_][0]]))(np.argsort(angN[ring])))
        P0 = w0 + u_ * -.080; fre = np.where((hop > 0) & (hop < N_))[0]; qt = Vector((-u_).tolist()).rotation_difference(Vector(ax.tolist())); tl = np.linalg.norm(el - P0); up_ = max(.01, float((cR - el) @ ax)); tot = tl + up_
        for i in np.where(hop < N_)[0]:
            i = int(i); s_ = hop[i] / N_; z_ = zu[i] * (1 - s_) + zd[i] * s_; a_ = float(np.angle(z_)); go = s_ * tot; k_ = float(ss_(tl - .055, tl + .030, go)); Q_ = np.array(Quaternion().slerp(qt, k_).to_matrix()); c_ = (P0 - u_ * go) if go < tl - .03 else None
            if c_ is None: b_ = np.clip((go - tl + .03) / (.03 + up_), 0, 1); A0 = el + u_ * .03; c_ = (1 - b_) ** 2 * A0 + 2 * b_ * (1 - b_) * el + b_ ** 2 * cR
            r1 = float(rad(-.080 - min(go, .15), a_)) + (.0045 if hop[i] == 0 else float(np.interp(go, [0, .02, .07], [.006, .0150, .0165]))); r2 = float(rN(a_)); m_ = float(ss_(.35, 1., s_)); r_ = r1 * (1 - m_) + r2 * m_; Kp[i] = c_ + Q_ @ (f1 * math.cos(a_) + f2 * math.sin(a_)) * r_ + ax * float(lN(a_)) * m_ ** 2
        for rnd_ in range(14):          # off the skin by a loose centimetre or so, softly gathered above the cuff
            for i in fre:
                h_, nn_, _, d_ = tb.find_nearest(Kp[i].tolist()); tt = (Kp[i] - w0) @ u_; gap = float(np.interp(tt, [-.24, -.16, -.115, -.092], [.017, .0165, .0150, .0060])); v_ = (Kp[i] - np.array(h_)) @ np.array(nn_)
                if v_ < gap: Kp[i] += np.array(nn_) * (gap - v_)
            if rnd_ < 13: M_ = np.array([Kp[NB[i]].mean(0) for i in fre]); Kp[fre] += .35 * (M_ - Kp[fre])
        tf = (Kp - w0) @ u_
        for i in np.where(hop < N_)[0]:
            for g_ in [K.vertex_groups[g_.group] for g_ in me.vertices[int(i)].groups]: g_.remove([int(i)])
            k_ = float(ss_(-.275, -.215, tf[i])); gi_['lowerarm_' + q].add([int(i)], max(k_, 1e-3), 'REPLACE'); gi_['upperarm_' + q].add([int(i)], 1 - k_, 'REPLACE')
        V, UV, WW, FF = [], [], [], []; prof = [(-.104, .003), (-.100, .0062), (-.092, .0070), (-.075, .0062), (-.060, .0058), (-.045, .0056), (-.030, .0056), (-.018, .0060), (-.009, .0062), (-.004, .0050), (-.003, .0030), (-.006, .0012)]; m_ = 72
        for i_ in range(m_ + 1):
            a_ = -np.pi + 2 * np.pi * (i_ % m_) / m_
            for t_, o_ in prof: r_ = float(rad(t_, a_)) + o_; V.append(w0 + u_ * t_ + f1 * math.cos(a_) * r_ + f2 * math.sin(a_) * r_); UV.append((i_ / m_ * .19, t_)); WW.append({'lowerarm_' + q: 1.})
        n_ = len(prof)
        for i_ in range(m_):
            for j_ in range(n_ - 1): a_ = i_ * n_ + j_; FF += [(a_, a_ + n_, a_ + 1), (a_ + 1, a_ + n_, a_ + n_ + 1)]
        V, FF = np.array(V), np.array(FF); f_ = FF[n_ * 4]; nn_ = np.cross(V[f_[1]] - V[f_[0]], V[f_[2]] - V[f_[0]]); FF = FF if nn_ @ (V[f_[0]] - w0 - u_ * ((V[f_[0]] - w0) @ u_)) > 0 else FF[:, ::-1]; CUFF.append((V, np.array(UV), WW, FF))
iw = np.array(K.matrix_world.inverted()); Kl = Kp @ iw[:3, :3].T + iw[:3, 3]; me.vertices.foreach_set('co', Kl.reshape(-1).astype('f4')); me.update()
from mathutils.kdtree import KDTree
kt = KDTree(len(base['skin'])); [kt.insert(p, i) for i, p in enumerate(base['skin'])]; kt.balance(); rt = np.array([kt.find(p)[1] for p in base['lash']]); ks_ = .42 if F else .50          # lashes: a natural length
for dct in [base, *morph.values()]: dct['lash'] = dct['skin'][rt] + (dct['lash'] - dct['skin'][rt]) * ks_
# ---- small knit bands and his collar, made from the sweater's own edges
vk = np.array([K.matrix_world @ v.co for v in K.data.vertices]); bm = bmesh.new(); bm.from_mesh(K.data); bm.normal_update(); left = {v for v in bm.verts if v.is_boundary}; rims = []
while left:
    v = next(iter(left)); ring = [v]; left.discard(v)
    while True:
        nx = next((e.other_vert(ring[-1]) for e in ring[-1].link_edges if e.is_boundary and e.other_vert(ring[-1]) in left), None)
        if nx is None: break
        ring.append(nx); left.discard(nx)
    rims.append(ring)
rims = [r for r in rims if len(r) > 24]; rims.sort(key=lambda r: -np.mean([v.co.z for v in r])); neck = rims[0]; print('RIMS', [(len(r), round(float(np.mean([v.co.z for v in r])), 3)) for r in rims]); kw = {v.index: {K.vertex_groups[i].name: w for i, w in v[bm.verts.layers.deform.active].items()} for v in bm.verts}
btree = BVHTree.FromPolygons([body.matrix_world @ v.co for v in body.evaluated_get(bpy.context.evaluated_depsgraph_get()).data.vertices], [tuple(p.vertices) for p in body.evaluated_get(bpy.context.evaluated_depsgraph_get()).data.polygons])
def smooth_ring(R, n=8):
    for _ in range(n): R = R * .5 + (np.roll(R, 1, 0) + np.roll(R, -1, 0)) * .25
    return R
def resample(R, W, m):
    d = np.r_[0, np.cumsum(np.linalg.norm(np.roll(R, -1, 0) - R, axis=1))]; Q = np.vstack([R, R[:1]]); t = np.linspace(0, d[-1], m, endpoint=False); i = np.clip(np.searchsorted(d, t, side='right') - 1, 0, len(R) - 1); return np.stack([np.interp(t, d, Q[:, c]) for c in range(3)], 1), [W[j] for j in i], d[-1]
def band(ring, wide, thick, m, updir):
    R, W, ln = resample(smooth_ring(np.array([v.co for v in ring])), [kw[v.index] for v in ring], m); R = smooth_ring(R, 3); c = R.mean(0); tan = np.roll(R, -1, 0) - np.roll(R, 1, 0); tan /= np.linalg.norm(tan, axis=1, keepdims=True); up = updir / np.linalg.norm(updir); outw = R - c; outw -= (outw @ up)[:, None] * up; outw /= np.linalg.norm(outw, axis=1, keepdims=True); prof = [(math.cos(a), math.sin(a)) for a in np.linspace(0, 2 * math.pi, 11)[:-1]]; V = []; UV = []; WW = []; FF = []
    for i in range(m + 1):
        for j, (a, b) in enumerate(prof + prof[:1]): V.append(R[i % m] + outw[i % m] * (thick * a + thick * .3) + up * (wide * b - wide * .35)); UV.append((i / m * ln, j / 10 * (wide * 4))); WW.append(W[i % m])
    for i in range(m):
        for j in range(10): a = i * 11 + j; FF += [(a, a + 11, a + 1), (a + 1, a + 11, a + 12)]
    V = np.array(V); FF = np.array(FF); f = FF[0]; q = np.cross(V[f[1]] - V[f[0]], V[f[2]] - V[f[0]]) @ (V[f].mean(0) - R[0]); FF = FF if q > 0 else FF[:, ::-1]          # faces look outward whichever way the edge was walked
    return V, np.array(UV), WW, FF
nzv = np.array(sc['neck']); upn = np.array([0, -nzv[2], 1.]); upn /= np.linalg.norm(upn); extra = [band(neck, .0075 if F else .0095, .0024 if F else .0030, 120, upn)]
for r in []:
    c = np.mean([v.co for v in r], 0)
    if c[2] > .70 and abs(c[0]) > .03: sd = 'l' if c[0] > 0 else 'r'; d = np.array((BIND['hand_' + sd].translation - BIND['lowerarm_' + sd].translation).normalized()); extra.append(band(r, .011, .0022, 64, d))
def merge(L):
    V, U_, W, Fx, n = [], [], [], [], 0
    for a, b, c, d in L: V.append(a); U_.append(b); W += c; Fx.append(d + n); n += len(a)
    return np.vstack(V), np.vstack(U_), W, np.vstack(Fx)
extra = dict(band=merge(extra + CUFF))
if False:          # no shirt collar: in white it read like a clergy collar
    R, W, ln = resample(smooth_ring(np.array([v.co for v in neck])), [kw[v.index] for v in neck], 160); c = R.mean(0); ang = np.degrees(np.arctan2(R[:, 0] - c[0], -(R[:, 1] - c[1]))); o = np.argsort(ang); R, ang = R[o], ang[o]; W = [W[i] for i in o]; sel = np.abs(ang) > 9; R, ang = R[sel], ang[sel]; W = [w for w, q in zip(W, sel) if q]; V, UV, FF = [], [], []; nrow = 12
    for i in range(len(R)):
        a = abs(ang[i]); hgt = np.interp(a, [9, 16, 35, 90, 180], [.004, .014, .020, .024, .027]); inn = c - R[i]; inn[2] = 0; inn /= np.linalg.norm(inn)
        for j in range(nrow):
            u = j / (nrow - 1)
            if u < .45: t = u / .45; h_ = -.018 + (hgt + .018) * t; off = .0015
            else: t = (u - .45) / .55; h_ = hgt + .0035 * math.sin(min(t * 6, math.pi)) - (hgt + .016) * max(0, t - .12) / .88; off = .0015 + .0042 * min(1, t * 5) + .003 * t
            p = R[i] + np.array([0, 0, 1]) * h_ + inn * .006; q = btree.find_nearest(Vector(p)); n = np.array(q[1]); n[2] *= .3; n /= np.linalg.norm(n); base_ = np.array(q[0]); p = base_ + n * (.0022 + off); p[2] = R[i][2] + h_; V.append(p); UV.append((i / len(R), u))
    for i in range(len(R) - 1):
        if ang[i + 1] - ang[i] > 14: continue
        for j in range(nrow - 1): a = i * nrow + j; FF += [(a, a + nrow, a + 1), (a + 1, a + nrow, a + nrow + 1)]
    extra['collar'] = (np.array(V), np.array(UV), [{'spine_03': .55, 'neck_01': .45}] * len(V), np.array(FF))
# ---- write it all
VI = {}; blob = bytearray(); meta = dict(who=who, bones=[[n, PAR[i], *[round(float(x), 5) for x in swz(np.array(BIND[n].translation))]] for i, n in enumerate(keepb)], poses=poses, eyes=[[round(float(c), 5) for c in swz(e)] for e in (EL, ER)], parts={}); still = {}
def put(a):
    while len(blob) % 4: blob.append(0)
    o = len(blob); blob.extend(a.tobytes()); return [o, int(a.size)]
def normals(Q, tv):
    N = np.zeros_like(Q); a, b, c = Q[tv[:, 0]], Q[tv[:, 1]], Q[tv[:, 2]]; f = np.cross(b - a, c - a)
    for i in range(3): np.add.at(N, tv[:, i], f)
    return N / np.maximum(np.linalg.norm(N, axis=1, keepdims=True), 1e-9)
def write(n, P, tv, uvc, bw, mm=None, uvscale=False):
    """P points, tv triangles, uvc uv per corner (tris x 3 x 2), bw points x bones"""
    N0 = normals(P, tv); us = float(np.abs(uvc).max()) if uvscale else 1.; key = np.concatenate([tv.reshape(-1, 1).astype('f8'), np.round(uvc.reshape(-1, 2) / us * 16384)], 1); uq, ix, inv = np.unique(key, axis=0, return_index=True, return_inverse=True); inv = inv.reshape(-1); vi = tv.reshape(-1)[ix]; u = uvc.reshape(-1, 2)[ix] / us
    Q = swz(P[vi]); lo, hi = Q.min(0), Q.max(0); part = dict(lo=lo.tolist(), hi=hi.tolist(), n=len(vi), us=us); part['pos'] = put(np.round((Q - lo) / (hi - lo) * 65535).astype('<u2')); part['nrm'] = put(np.round(swz(N0[vi]) * 127).astype('i1')); u = np.stack([u[:, 0], u[:, 1] if uvscale else 1 - u[:, 1]], 1); part['uv'] = put(np.round((np.clip(u, -1, 1) * .5 + .5 if uvscale else np.clip(u, 0, 1)) * 65535).astype('<u2'))
    B = bw[vi]; top4 = np.argsort(-B, 1)[:, :4]; w4 = np.take_along_axis(B, top4, 1); w4 /= np.maximum(w4.sum(1, keepdims=True), 1e-9); w8 = np.round(w4 * 255).astype('i4'); w8[:, 0] += 255 - w8.sum(1); part['si'] = put(top4.astype('u1')); part['sw'] = put(np.clip(w8, 0, 255).astype('u1')); part['idx'] = put(inv.astype('<u2' if len(vi) < 65536 else '<u4')); part['big'] = len(vi) >= 65536
    if mm:
        part['morph'] = {}
        for uu, M in mm.items():
            D = swz(M[vi] - P[vi]); mx = float(np.abs(D).max())
            if mx < 1.5e-4: continue
            dN = swz(normals(M, tv)[vi] - N0[vi]); mv = np.where((np.abs(D).max(1) > mx * .003) | (np.abs(dN).max(1) > .01))[0]; part['morph'][uu] = [round(mx, 6), put(mv.astype('<u2' if len(vi) < 65536 else '<u4')), put(np.round(D[mv] / mx * 127).astype('i1')), put(np.round(np.clip(dN[mv], -1, 1) * 127).astype('i1'))]
    VI[n] = vi; meta['parts'][n] = part; print('PART', n, len(vi), 'verts', len(tv), 'tris', {k: v[1][1] for k, v in part.get('morph', {}).items()}); me = bpy.data.meshes.new('b_' + n); me.from_pydata(P.tolist(), [], tv.tolist()); lay = me.uv_layers.new(name='u'); lay.data.foreach_set('uv', uvc.reshape(-1).astype('f4')); me.polygons.foreach_set('use_smooth', [True] * len(tv)); ob = bpy.data.objects.new('b_' + n, me); sc.collection.objects.link(ob); return vi
dg = bpy.context.evaluated_depsgraph_get(); wz = {q: np.array(BIND['hand_' + q].translation) for q in 'lr'}; ax = {q: np.array((BIND['hand_' + q].translation - BIND['lowerarm_' + q].translation).normalized()) for q in 'lr'}
for n, o in alls.items():
    e = o.evaluated_get(dg); m = e.to_mesh(preserve_all_data_layers=True, depsgraph=dg); m.calc_loop_triangles(); nt = len(m.loop_triangles); tv = np.empty(nt * 3, 'i4'); m.loop_triangles.foreach_get('vertices', tv); tl = np.empty(nt * 3, 'i4'); m.loop_triangles.foreach_get('loops', tl); uv = np.empty(len(m.loops) * 2, 'f4'); m.uv_layers[0].data.foreach_get('uv', uv); uv = uv.reshape(-1, 2); P = base[n]; tv, tl = tv.reshape(-1, 3), tl.reshape(-1, 3); gn = {g_.index: g_.name for g_ in o.vertex_groups}; bw = np.zeros((len(m.vertices), len(keepb)), 'f4')
    for v in m.vertices:
        for g_ in v.groups:
            b = gn.get(g_.group, '')
            if b in par0: bw[v.index, to(b)] += g_.weight
    if n != 'skin': bw[:] = 0; bw[:, BI['head']] = 1
    bw[bw.sum(1) == 0, 0] = 1; e.to_mesh_clear()
    if n == 'skin':          # only what shows: head and neck, and the hands
        ce = P[tv].mean(1); nk = (ce - np.mean([np.array(v.co) for v in neck], 0)) @ upn; hs = np.zeros(len(ce), bool)
        for q in 'lr': d = ce - wz[q]; t = d @ ax[q]; hs |= (t > -.045) & (np.linalg.norm(d, axis=1) < .26) & (bw[tv[:, 0]][:, [BI[b] for b in keepb if b.endswith('_' + q) and b.startswith(('lowerarm', 'hand', 'index', 'middle', 'ring', 'pinky', 'thumb'))]].sum(1) > .5)
        keep = ((nk > -.035) & (np.abs(ce[:, 0]) < .16) & (ce[:, 2] > EL[2] - .30)) | hs; tv, tl = tv[keep], tl[keep]
    vi = write(n, P, tv, uv[tl], bw, {u: M[n] for u, M in morph.items()} if n != 'eyes' else None)
    if n == 'skin':          # which skin lies behind the lips
        tree = BVHTree.FromPolygons([tuple(p) for p in P], [tuple(int(i) for i in t) for t in tv]); Lm = P[(np.abs(P[:, 0]) < .004) & (P[:, 1] < EL[1] + .02) & (morph['open'][n][:, 2] - P[:, 2] < -.016)]; yl = np.sort(Lm[:, 2])[::-1][2]; ins = np.zeros(len(vi), 'u1')
        for i, q in enumerate(P[vi]):
            if abs(q[0]) < .031 and -.031 < q[2] - yl < .029 and q[1] < EL[1] + .045:
                h_ = tree.ray_cast(Vector((q[0], q[1] - .0012, q[2])), Vector((0, -1, 0)), .09)
                if h_[0] is not None: ins[i] = int(min(255, h_[3] * 255 / .02))
        meta['parts']['skin']['ins'] = put(ins); meta['parts']['skin']['lip'] = round(float(yl), 5); print('LIPS', yl, int((ins > 60).sum()))
# sweater: knit runs down the body and along the sleeves
sb = K.modifiers.new('s', 'SUBSURF'); sb.levels = 1; view.update(); dg = bpy.context.evaluated_depsgraph_get(); e = K.evaluated_get(dg); m = e.data; P = np.array([v.co for v in m.vertices]); m.calc_loop_triangles(); tv = np.array([t.vertices for t in m.loop_triangles]); gn = {g_.index: g_.name for g_ in K.vertex_groups}; bw = np.zeros((len(P), len(keepb)), 'f4')
for v in m.vertices:
    for g_ in v.groups:
        b = gn.get(g_.group, '')
        if b in par0: bw[v.index, to(b)] += g_.weight
bw[bw.sum(1) == 0, 0] = 1; low = P[tv][:, :, 2].max(1) > .66; tv = tv[low]; armi = {q: [BI[b] for b in keepb if b.startswith(('upperarm', 'lowerarm', 'hand')) and b.endswith('_' + q)] for q in 'lr'}; lab = np.zeros(len(tv), int); mw = bw / bw.sum(1, keepdims=True); tw = mw[tv].mean(1)
for i, q in enumerate('lr'): lab[tw[:, armi[q]].sum(1) > .5] = i + 1
uvc = np.zeros((len(tv), 3, 2)); cy = np.array([0, BIND['spine_03'].translation.y]); Pc = P[tv]
t = lab == 0; a = np.arctan2(Pc[..., 0], -(Pc[..., 1] - cy[1] - .02)); ref_ = a[:, :1]; a = ref_ + (a - ref_ + np.pi) % (2 * np.pi) - np.pi; uvc[t, :, 0] = a[t] * .150; uvc[t, :, 1] = Pc[t][..., 2] - .7
for i, q in enumerate('lr'):
    t = lab == i + 1; sh, el, wr = [np.array(BIND[b + '_' + q].translation) for b in ('upperarm', 'lowerarm', 'hand')]; X_ = Pc[t]; best = None
    d1, d2 = (el - sh), (wr - el); l1, l2 = np.linalg.norm(d1), np.linalg.norm(d2); u1, u2 = d1 / l1, d2 / l2; mid = X_.mean(1, keepdims=True); s1 = ((mid - sh) @ u1); use2 = (((mid - el) @ (u1 + u2)) > 0); ref1 = np.cross(u1, [0, 0, 1.]); 
    def ang_(X, o_, u): f1 = np.cross(u, np.array([1., .2, .1])); f1 /= np.linalg.norm(f1); f2 = np.cross(u, f1); r = X - o_; return np.arctan2(r @ f2, r @ f1), r @ u
    a1, z1 = ang_(X_, sh, u1); a2, z2 = ang_(X_, el, u2); a = np.where(use2, a2, a1); z_ = np.where(use2, l1 + z2, z1); r0 = a[:, :1]; a = r0 + (a - r0 + np.pi) % (2 * np.pi) - np.pi; uvc[t, :, 0] = a * .055; uvc[t, :, 1] = z_
write('knit', P, tv, uvc, bw, uvscale=True)
for n, (V, UV, W, FF) in extra.items():
    bw = np.zeros((len(V), len(keepb)), 'f4')
    for i, w in enumerate(W):
        for b, x in w.items():
            if b in par0: bw[i, to(b)] += x
    bw[bw.sum(1) == 0, BI['spine_03']] = 1; a, b, c = V[FF[:, 0]], V[FF[:, 1]], V[FF[:, 2]]; nn = np.cross(b - a, c - a); cc = V.mean(0); write(n, V, FF, UV[FF], bw, uvscale=True)
hj = json.dumps(meta, separators=(',', ':')).encode(); hj += b' ' * (-len(hj) % 4); raw = np.array([len(hj)], '<u4').tobytes() + hj + bytes(blob); open(ROOT + '/out/%s.bin' % who, 'wb').write(raw); print('FILE %.2f MB, packed %.2f' % (len(raw) / 1e6, len(gzip.compress(raw, 9)) / 1e6), 'bones', len(keepb), '%.0f s' % (time.time() - T0))
np.savez_compressed(ROOT + '/out/%s_vi.npz' % who, **VI)
for o in list(bpy.data.objects):
    if not o.name.startswith('b_'): bpy.data.objects.remove(o)
bpy.ops.wm.save_as_mainfile(filepath=ROOT + '/out/%s_still.blend' % who)
