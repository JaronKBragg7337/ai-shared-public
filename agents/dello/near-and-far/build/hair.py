# Hair, strand by strand: roots on the scalp, combed, pulled down by gravity, kept off the head and gathered in locks.
#   blender -b --factory-startup --python hair.py -- nora [look]     -> out/<who>_hair.npz (P: strands x points x 3, plus tone), a look
import sys, os, time; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from folk import *
from mathutils.bvhtree import BVHTree
A = sys.argv[sys.argv.index('--') + 1:]; who = A[0]; T0 = time.time(); F = who == 'nora'; bpy.ops.wm.open_mainfile(filepath=ROOT + '/out/%s_dressed.blend' % who); sc = bpy.context.scene; sc.frame_set(sc.frame_end)
body = next(o for o in bpy.data.objects if o.type == 'MESH' and len(o.data.vertices) > 19000); K = bpy.data.objects['sweater']; eyes = next(o for o in bpy.data.objects if 'poly' in o.name)
dg = bpy.context.evaluated_depsgraph_get(); ev = lambda o: (lambda e: (np.array([o.matrix_world @ v.co for v in e.data.vertices]), [tuple(p.vertices) for p in e.data.polygons]))(o.evaluated_get(dg))
V, Fc = ev(body); eo = eyes.evaluated_get(dg); Pe = np.array([eyes.matrix_world @ v.co for v in eo.data.vertices]); EL, ER = Pe[Pe[:, 0] > 0], Pe[Pe[:, 0] < 0]; E = ((EL.min(0) + EL.max(0)) / 2 + (ER.min(0) + ER.max(0)) / 2) / 2
hd = V[V[:, 2] > E[2] - .02]; top = hd[:, 2].max(); back = hd[np.abs(hd[:, 0]) < .03][:, 1].max(); H = top - E[2]; C = np.array([0, E[1] + (back - E[1]) * .50, E[2] + H * .38]); print('HEAD eye', E, 'top', top, 'back', back, 'H', H)
rng = np.random.default_rng(7); ss = lambda a, b, x: (lambda t: t * t * (3 - 2 * t))(np.clip((x - a) / (b - a), 0, 1)); nrm = lambda a: a / np.maximum(np.linalg.norm(a, axis=-1, keepdims=True), 1e-9)
# ---- where hair grows
import scalp; azi = lambda P: scalp.azi(P, C); edge = lambda P: scalp.edge(P, who, C, E, H)
tri = np.array([t for f in Fc for t in ([f[:3], (f[0], f[2], f[3])] if len(f) == 4 else [f[:3]])]); a, b, c = V[tri[:, 0]], V[tri[:, 1]], V[tri[:, 2]]; g = (a + b + c) / 3; n_ = np.cross(b - a, c - a); ar = np.linalg.norm(n_, axis=1) / 2
ear = np.zeros(len(g), bool)
for s in (1, -1):          # the ears stick out past the skull: no roots there
    w = np.abs(g[:, 0]) > np.sqrt(np.clip(1 - ((g[:, 1] - C[1]) / (back - C[1] + .004)) ** 2, 0, 1)) * (.0785 if F else .080); ear |= w & (g[:, 2] < E[2] + H * .36) & (azi(g) > 79) & (azi(g) < 122)
ok = (edge(g) > -.02) & (g[:, 2] > E[2] - H * .75) & ~ear; idx = np.where(ok)[0]; N = 13500 if F else 25000; M = 15 if F else 8
hg = (g[idx][:, 2] - E[2]) / H; ag = azi(g[idx]); wt = ar[idx] * (1 + 2.2 * np.exp(-(edge(g[idx]) / .16) ** 2) * (ag < 84) if F else 1 + 2.4 * (1 - ss(.50, .72, hg))); pick = rng.choice(idx, N, p=wt / wt.sum()); u, v = rng.random(N), rng.random(N); fl = u + v > 1; u[fl], v[fl] = 1 - u[fl], 1 - v[fl]; R0 = a[pick] + (b - a)[pick] * u[:, None] + (c - a)[pick] * v[:, None]; e0 = edge(R0); kp = (e0 > 0) & (rng.random(N) < .12 + .88 * ss(0, .13, e0)); R0 = R0[kp]; Nn = nrm(n_[pick][kp]); N = len(R0); az0 = azi(R0); hz = (R0[:, 2] - E[2]) / H
tree = BVHTree.FromPolygons(V.tolist(), [tuple(int(i) for i in t) for t in tri[g[:, 2] > E[2] - .16]]); vk, fk = ev(K); tk = BVHTree.FromPolygons(vk.tolist(), fk)
def near(P, tr=tree):
    D = np.empty(len(P)); G = np.empty((len(P), 3))
    for i, p in enumerate(P):
        h, n, _, d = tr.find_nearest(p); n = np.array(n); q = p - np.array(h); sg = 1 if q @ n > 0 else -1; D[i] = sg * d; G[i] = q * sg / d if d > 1e-5 else n
    return D, G
# ---- how it is combed
px = .024; side = np.where(R0[:, 0] + rng.normal(0, .0022, N) > px, 1., -1.); deep = rng.random(N)          # deep: 0 lies on the scalp, 1 is the top layer
frontness = ss(C[1] + .02, E[1] + .02, R0[:, 1]); X_, Y_, Z_ = np.eye(3)
if F: L = .225 + .05 * hz + rng.normal(0, .006, N); L = np.where(az0 > 120, L * .80, L); L = np.where(hz < 0, .13 + .03 * hz, L); vol = .004 + .013 * deep + .004 * ss(.6, 1, hz)
else:
    topy = ss(.52, .80, hz); L = .013 + .034 * topy + .012 * topy * frontness + rng.normal(0, .0035, N) * (.4 + topy); L = np.where(hz < .1, .009 + .003 * deep, L); L *= .88 + .24 * deep; L *= 1 - .42 * np.exp(-((az0 - 47) / 17) ** 2) * ss(.45, .60, hz); vol = .002 + .006 * deep + .016 * topy * deep
sub = 3; st = (L / (M - 1) / sub)[:, None]; P = R0.copy(); out = [P.copy()]
def comb(P):
    s = side[:, None]; dx = np.abs(P[:, 0] - px)[:, None]
    if F: t = s * X_ * (1.0 - .72 * ss(.02, .075, dx)) + Y_ * (.55 + .55 * ss(.0, .05, dx)) + rng.normal(0, .10, (len(P), 1)) * Y_ * (1 - .55 * frontness[:, None] * ss(.04, .0, dx)) - Z_ * .25; return t
    tp = ss(.50, .78, hz)[:, None]; return tp * (-X_ * .62 - Y_ * (.42 - .9 * ss(C[1] - .02, C[1] + .05, P[:, 1]))[:, None] + Z_ * .55 * frontness[:, None]) + (1 - tp) * (Y_ * .75 - Z_ * .85)
d = nrm(Nn * ((.55 - .40 * ss(.030, .0, np.abs(R0[:, 0] - px))[:, None]) if F else .9) + nrm(comb(P)) * .8 + rng.normal(0, .10, (N, 3)))
for k in range((M - 1) * sub):
    t = (k + 1) / ((M - 1) * sub); D, G = near(P); cb = comb(P); cb = nrm(cb - G * (cb * G).sum(1, keepdims=True)); on = ss(.05, .0, D)[:, None] if F else 1.
    if F:
        fall = ss(E[2] + H * .55, E[2] + H * .1, P[:, 2])[:, None]; d = nrm(d * 1.25 + cb * on * .62 * (1 - fall) + (-Z_) * (.20 + .75 * fall)); inn = ss(E[2] - .055, E[2] - .125, P[:, 2])[:, None]; hub = nrm(np.stack([-P[:, 0], C[1] + .01 - P[:, 1], np.zeros(N)], 1)); d = nrm(d + hub * inn * .30)
    else: d = nrm(d * 1.3 + cb * .34 - Z_ * .07)
    P = P + d * st; D, G = near(P); want = vol * np.minimum(1, t * 5) + .0008; low = D < want; P[low] += G[low] * (want - D)[low][:, None] * .8; dn = (d * G).sum(1, keepdims=True); d = np.where(low[:, None] & (dn < 0), nrm(d - G * dn * .95), d)
    if F:          # stay off the face and off the shoulders
        f = (P[:, 1] < E[1] + .045) & (P[:, 2] < E[2] + H * .52); keepx = .060 + .012 * ss(E[2] + .03, E[2] - .05, P[:, 2]) - .010 * ss(E[2] - .06, E[2] - .11, P[:, 2]); bad = f & (np.abs(P[:, 0]) < keepx); P[bad, 0] += (side * keepx - P[:, 0])[bad] * .35; P[bad, 1] += .0012
        D2, G2 = near(P, tk); lo2 = D2 < .012; P[lo2] += G2[lo2] * (.012 - D2)[lo2][:, None]
    if (k + 1) % sub == 0: out.append(P.copy())
S = np.stack(out, 1)          # strands x points x 3
# ---- locks: strands near each other gather toward a leader, with a slow wave they share
ng = 260 if F else 420; lead = rng.choice(N, ng, replace=False); key = np.concatenate([R0, S[:, M // 2] * .8], 1); own = np.array([lead[np.argmin(((key[lead] - q) ** 2).sum(1))] for q in key]); tt = np.linspace(0, 1, M)[None, :, None]; tight = (rng.uniform(.35, .75, N) * (.75 if F else .55))[:, None, None]; fly = rng.random(N) < (.03 if F else .02); tight[fly] = 0
S = S + (S[own] + (S - S[own]) * .35 - S) * tight * tt ** 1.1; ph = rng.uniform(0, 6.28, N)[own][:, None]; ln = (L[:, None] * np.linspace(0, 1, M)[None]); amp = (.0120 if F else .0012) * np.linspace(0, 1, M)[None] ** .8; tang = nrm(np.gradient(S, axis=1)); side_v = nrm(np.cross(tang, Z_ + .01)); alt = nrm(np.cross(tang, side_v)); S = S + (alt * (np.cos(ln / .100 * 6.28 + ph) * amp * .7)[..., None] if F else 0) + side_v * (np.sin(ln / (.100 if F else .03) * 6.28 + ph) * amp)[..., None] + rng.normal(0, 1, (N, 1, 3)) * (.0011 if F else .0010) * tt + np.cumsum(rng.normal(0, 1, S.shape), 1) * (.00022 + .0008 * fly[:, None, None])
if F:          # soft ends: no corners where the hair meets her shoulders
    for _ in range(7): w_ = ss(3, 9, np.arange(1, M - 1))[None, :, None] * .9; S[:, 1:-1] += w_ * ((S[:, :-2] + S[:, 2:]) / 2 - S[:, 1:-1]); S[:, -1] += .25 * (2 * S[:, -2] - S[:, -3] - S[:, -1])
    for j in range(6, M): D2, G2 = near(S[:, j], tk); lo2 = D2 < .006; S[lo2, j] += G2[lo2] * (.006 - D2)[lo2][:, None]
bad = 0
for j in range(1, M):          # last check: nothing inside the head
    D, G = near(S[:, j]); m = D < .0012; S[m, j] += G[m] * (.0014 - D)[m][:, None]; bad += m.sum()
tone = (rng.normal(0, .5, N) * .5 + rng.normal(0, .5, N)[own] * .7).clip(-1, 1); np.savez_compressed(ROOT + '/out/%s_hair.npz' % who, P=S.astype('f4'), tone=tone.astype('f4'), root=e0[kp].astype('f4'), E=E, C=C, H=H, top=top, back=back); print('HAIR', S.shape, 'pushed out', bad, 'box', S.reshape(-1, 3).min(0), S.reshape(-1, 3).max(0), '%.0f s' % (time.time() - T0))
if 'look' in A:
    cu = bpy.data.hair_curves.new('hair'); cu.add_curves([M] * N); cu.attributes['position'].data.foreach_set('vector', S.reshape(-1).astype('f4')); r = cu.attributes.get('radius') or cu.attributes.new('radius', 'FLOAT', 'POINT'); r.data.foreach_set('value', np.tile(np.linspace(1, .35, M) * (.00016 if F else .00013), N).astype('f4')); ho = bpy.data.objects.new('hair', cu); sc.collection.objects.link(ho)
    m = bpy.data.materials.new('hair'); m.use_nodes = True; nt = m.node_tree; nt.nodes.clear(); o = nt.nodes.new('ShaderNodeOutputMaterial'); h = nt.nodes.new('ShaderNodeBsdfHairPrincipled'); h.parametrization = 'MELANIN'; h.inputs['Melanin'].default_value = .90 if F else .72; h.inputs['Melanin Redness'].default_value = .45 if F else .35; h.inputs['Roughness'].default_value = .28; h.inputs['Radial Roughness'].default_value = .4; nt.links.new(h.outputs[0], o.inputs[0]); cu.materials.append(m)
    sk = ROOT + '/out/%s_skin.png' % who; sk = sk if os.path.exists(sk) else [PACK + 'skins/%s/%s' % (WHO[who]['skin'], f) for f in os.listdir(PACK + 'skins/' + WHO[who]['skin']) if 'diffuse' in f][0]; m = mat('skin', rough=.46, image=tex(sk), sss=1); dress(body, m)
    dress(K, mat('knit', (.035, .19, .20) if F else (.055, .075, .14), .85)); s = K.modifiers.new('s', 'SUBSURF'); s.levels = s.render_levels = 1; so = K.modifiers.new('th', 'SOLIDIFY'); so.thickness = .0035; so.offset = 1; [setattr(p, 'use_smooth', True) for p in [*body.data.polygons, *K.data.polygons]]; s = body.modifiers.new('ss', 'SUBSURF'); s.levels = s.render_levels = 1
    w = bpy.data.worlds.new('w'); sc.world = w; w.use_nodes = True; w.node_tree.nodes['Background'].inputs[0].default_value = (.55, .62, .72, 1); w.node_tree.nodes['Background'].inputs[1].default_value = .4; e = Vector(E); area(e + Vector((-.9, -1.3, .7)), e, 26, .8, (1, .93, .84)); area(e + Vector((1.2, -.9, .2)), e, 8, 1.0, (.85, .92, 1)); area(e + Vector((.5, 1.0, .8)), e, 22, .5)
    for o in bpy.data.objects:
        if o.name in ('desk', 'coll'): o.hide_render = True
    c = e + Vector((0, 0, -.05)); sc.render.engine = 'CYCLES'; shoot(ROOT + '/out/hair_%s_f.png' % who, c + Vector((0, -1.6, 0)), c, 125, 480, 600, 48); shoot(ROOT + '/out/hair_%s_q.png' % who, c + Vector((.95, -1.3, .05)), c, 125, 480, 600, 48); shoot(ROOT + '/out/hair_%s_s.png' % who, c + Vector((-1.6, -.2, .05)), c, 125, 480, 600, 48); shoot(ROOT + '/out/hair_%s_z.png' % who, c + Vector((-1.2, -.9, .06)), c + Vector((-.06, .03, .09)), 420, 700, 560, 64); print('LOOK %.0f s' % (time.time() - T0))
