# the breakable things -> props.glb. blender ... --python rg_props.py -- do=look|bake size=2048 spp=64
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rg_k import *
from rg_truck import *
import bmesh
OUT = ROOT + '/test/range_next'   # finished sets are copied to the site folder in one go (rg_hand.sh)
PM = {}
def pm(name, fn, bump=.012, st=.8):
    """fn(g) -> colour, rough, metal, height. One material, three ways to look at it: lit, colour only, rough+metal only"""
    m = bpy.data.materials.new(name); m.use_nodes = True; nt = m.node_tree; nt.nodes.clear(); g = Gr(nt); o = g.n('ShaderNodeOutputMaterial', name='OUT'); c, r, mt, h = fn(g); b = g.bsdf(col=c, rough=r, metal=mt, spec=.45, normal=g.bump(h, bump, st)); PM[name] = (m, g, o, b, g.emis(c, 1), g.emis(g.com(1, r, mt), 1)); g.put(o.inputs[0], b); return m
def show(k): [g.put(o.inputs[0], (b, c, r)[k]) for m, g, o, b, c, r in PM.values()]
def stuff():
    A = lambda g: g.attr('col', 'Color'); W = lambda g: g.pos(); LO = lambda g: g.attr('loc', 'Vector')
    def wood(g): L, P = LO(g), W(g); r = g.attr('r'); q = g.vm('ADD', L, g.vm('SCALE', (13.1, 7.7, 3.3), scale=g.mul(r, 9))); gr = g.noise(g.map(q, scale=(1.1, 15, 15)), 1.8, 7, .68, dist=.4); md = g.noise(P, 2.2, 6, .66); fn = g.noise(g.map(q, scale=(3, 60, 60)), 1.5, 3, .7); c = g.mix(g.mr(gr, .32, .68), g.vm('SCALE', A(g), scale=.52), A(g)); c = g.vm('SCALE', c, scale=g.add(.74, g.add(g.mul(r, .34), g.mul(fn, .18)))); c = g.mix(g.mul(g.mr(md, .44, .64), .45), c, (.205, .185, .160)); e = edges(g, .012); c = g.mix(g.mul(g.mul(e, g.mr(md, .3, .6)), .5), c, (.50, .39, .26)); c = g.mix(g.mul(g.mr(g.noise(P, .9, 5, .7), .56, .68), .55), c, (.10, .075, .052)); return c, .82, 0, g.add(gr, g.mul(fn, .4))
    def paint(rust, chalk=.35, dirt=.5):
        def f(g):
            P = W(g); md = g.noise(P, 2.6, 6, .68); big = g.noise(P, .7, 5, .62); fn = g.noise(P, 26, 4, .7); st = g.noise(g.map(P, scale=(3.4, 3.4, .22)), 1.4, 6, .68); up = g.sep(g.nor())[2]; z = g.sep(P)[2]; c0 = A(g); c = g.vm('SCALE', c0, scale=g.add(.74, g.mul(big, .5))); c = g.mix(g.mul(g.mr(g.add(g.mul(big, .5), g.mul(md, .5)), .42, .66), chalk), c, g.vm('ADD', g.vm('SCALE', c0, scale=.62), (.15, .14, .125))); c = g.mix(g.mul(g.mr(st, .52, .74), .4), c, g.vm('SCALE', c0, scale=.38)); rk = g.add(g.add(g.mul(md, .50), g.mul(big, .26)), g.add(g.mul(st, .16), g.mul(fn, .14))); th = .72 - .25 * rust; e = edges(g, .014); ra = g.m('MAXIMUM', g.mr(rk, th, th + .05), g.mul(g.mul(e, g.mr(md, .34, .56)), .85)); hal = g.mr(rk, th - .08, th + .01); rc = g.mix(g.mr(fn, .35, .65), (.055, .022, .012), (.21, .080, .030)); br = g.mul(g.mul(e, g.mr(fn, .54, .60)), .9); c = g.mix(g.mul(hal, .4), c, (.16, .07, .035)); c = g.mix(ra, c, rc); c = g.mix(br, c, (.50, .48, .45)); d = g.mul(g.m('MAXIMUM', g.mr(g.sub(z, g.mul(md, .40)), -.10, .20, 1, 0), g.mul(g.mr(up, .6, .95), g.mr(md, .36, .62))), dirt); c = g.mix(d, c, (.35, .25, .165)); ro = g.mixf(d, g.mixf(ra, g.add(.44, g.mul(g.sub(md, .5), .3)), .85), .92); return c, g.mixf(br, ro, .35), g.mul(br, .9), g.add(g.mul(fn, .10), g.mul(ra, g.add(-.25, g.mul(fn, .5))))
        return f
    def bare(g): P = W(g); n = g.noise(P, 3, 6, .66); fn = g.noise(P, 30, 4, .7); r = g.mr(g.noise(P, 4.2, 6, .7), .56, .64); c = g.mix(r, g.vm('SCALE', A(g), scale=g.add(.72, g.mul(n, .55))), (.14, .058, .026)); return c, g.mixf(r, g.add(.32, g.mul(n, .25)), .85), g.mixf(r, .92, .05), g.mul(fn, .2)
    def conc(g): P = W(g); a = g.noise(P, 1.3, 6, .65); b = g.noise(P, 9, 5, .72); pit = g.mul(g.mr(g.voro(P, 15, 'F1'), .08, .16, 1, 0), g.mr(g.noise(P, 3, 3), .46, .56)); c = g.vm('SCALE', A(g), scale=g.add(.60, g.add(g.mul(a, .45), g.mul(b, .32)))); c = g.vm('SCALE', c, scale=g.sub(1, g.mul(pit, .5))); st = g.noise(g.map(P, scale=(3, 3, .25)), 1.3, 6, .68); c = g.mix(g.mul(g.mr(st, .52, .72), .4), c, (.095, .083, .070)); e = edges(g, .025); c = g.mix(g.mul(g.mul(e, g.mr(a, .36, .6)), .5), c, (.37, .35, .32)); c = g.mix(g.mul(g.mr(g.sub(g.sep(P)[2], g.mul(a, .4)), -.2, .3, 1, 0), .6), c, (.33, .24, .155)); return c, .88, 0, g.sub(g.mul(b, .8), g.mul(pit, 1.1))
    def brk(g): P = W(g); a = g.noise(P, 5, 6, .7); b = g.voro(P, 22, 'F1', out='Color'); q = g.mr(g.voro(P, 22, 'F1'), .14, .22, 1, 0); c = g.mix(g.mul(q, .7), g.vm('SCALE', (.36, .34, .31), scale=g.add(.6, g.mul(a, .8))), g.mix(g.sep(b)[0], (.15, .12, .10), (.44, .40, .35))); return c, .93, 0, g.add(g.mul(a, 1.6), g.mul(q, .6))
    def rubber(g): P = W(g); n = g.noise(P, 3, 6, .7); return g.mix(g.mul(g.mr(n, .42, .62), .75), A(g), (.19, .145, .105)), .88, 0, g.noise(P, 34, 3, .7)
    def glass(g): P = W(g); d = g.mr(g.noise(P, 3.5, 6, .7), .42, .66); return g.mix(g.mul(d, .7), (.014, .019, .022), (.24, .185, .13)), g.mixf(d, .10, .8), 0, 0
    def rings(g):
        P, L = W(g), LO(g); x, y, z = g.sep(L); r = g.m('SQRT', g.add(g.mul(x, x), g.mul(z, z))); md = g.noise(P, 2.8, 6, .7); fn = g.noise(P, 24, 4, .7); k = g.m('GREATER_THAN', g.m('FRACT', g.m('DIVIDE', r, .34)), .5); out_ = g.m('GREATER_THAN', r, .85); c = g.mix(k, (.60, .075, .040), (.50, .48, .43)); c = g.mix(out_, c, (.42, .40, .355)); c = g.vm('SCALE', c, scale=g.add(.72, g.mul(md, .5))); v = g.voro(g.com(x, z, 0), 3.4, 'F1', dims='2D'); vi = g.sep(g.voro(g.com(x, z, 0), 3.4, 'F1', out='Color', dims='2D'))[0]; on = g.m('GREATER_THAN', vi, .58); hitm = g.mul(on, g.mr(g.add(v, g.mul(g.sub(fn, .5), .10)), .05, .10, 1, 0)); halo = g.mul(on, g.mr(g.add(v, g.mul(g.sub(md, .5), .16)), .10, .19, 1, 0)); st = g.noise(g.map(P, scale=(3.4, 3.4, .22)), 1.4, 6, .68); ra = g.mr(g.add(g.mul(md, .7), g.mul(st, .3)), .57, .62); c = g.mix(g.mul(g.mr(st, .5, .7), .35), c, (.16, .07, .035)); c = g.mix(g.m('MAXIMUM', ra, g.mul(halo, .9)), c, g.mix(fn, (.06, .025, .014), (.20, .078, .030))); c = g.mix(hitm, c, (.46, .45, .43)); return c, g.mixf(hitm, g.mixf(ra, .5, .85), .34), g.mul(hitm, .9), g.sub(g.mul(fn, .15), g.mul(hitm, 1.5))
    M = dict(wood=pm('p_wood', wood, .016), paint=pm('p_paint', paint(.30), .022), rusty=pm('p_rusty', paint(.85, .5, .6), .032), clean=pm('p_clean', paint(.10, .15, .25), .010), bare=pm('p_bare', bare, .010), conc=pm('p_conc', conc, .034), brk=pm('p_break', brk, .05, 1.0), rubber=pm('p_rubber', rubber, .008), glass=pm('p_glass', glass, .004), rings=pm('p_rings', rings, .012), glow=pm('p_glow', lambda g: ((.30, .80, .95), .4, 0, 0)))
    return M
def clip2(P, a, b, c):  # keep a x + b y <= c. Each edge remembers if it is a new cut
    out = []; n = len(P)
    for i in range(n):
        (p, fp), (q, _) = P[i], P[(i + 1) % n]; dp = a * p[0] + b * p[1] - c; dq = a * q[0] + b * q[1] - c
        if dp <= 0: out.append((p, fp if dq <= 0 or dp == 0 else fp))
        if dp * dq < 0: t = dp / (dp - dq); x = (p[0] + (q[0] - p[0]) * t, p[1] + (q[1] - p[1]) * t); out.append((x, True) if dp <= 0 else (x, fp))
    return out
def shatter(V, F, seeds):
    """a closed solid cut into one piece per seed point. Gives (vertices, triangles, is it a fresh break) for each"""
    R0 = []
    for i, s in enumerate(seeds):
        bm = bmesh.new(); vs = [bm.verts.new(v) for v in V]; [bm.faces.new([vs[j] for j in f]) for f in F]; bm.normal_update(); lay = bm.faces.layers.int.new('cap')
        for j, t in enumerate(seeds):
            if i == j: continue
            n = Vector(t) - Vector(s); r = bmesh.ops.bisect_plane(bm, geom=bm.verts[:] + bm.edges[:] + bm.faces[:], plane_co=(Vector(s) + Vector(t)) / 2, plane_no=n, clear_outer=True, clear_inner=False); ed = [e for e in bm.edges if e.is_boundary]
            if ed: f0 = set(bm.faces); bmesh.ops.holes_fill(bm, edges=ed, sides=0); [f.__setitem__(lay, 1) for f in bm.faces if f not in f0]
        bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); bmesh.ops.triangulate(bm, faces=bm.faces[:]); bm.verts.index_update(); R0.append((np.array([v.co for v in bm.verts]), np.array([[v.index for v in f.verts] for f in bm.faces]), np.array([f[lay] for f in bm.faces]) == 1)); bm.free()
    return R0
def solid(k, pcs, m, mb, ch0=0, seam=None):
    for i, (V, F, cap) in enumerate(pcs):
        N = np.cross(V[F[:, 1]] - V[F[:, 0]], V[F[:, 2]] - V[F[:, 0]]); D = np.array([(1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0), (0, 0, 1), (0, 0, -1)], float); ax = np.argmax(N @ D.T, 1)
        for c in (0, 1):
            for a in range(6):
                f = F[(ax == a) & (cap == bool(c))]
                if not len(f): continue
                u, inv = np.unique(f, return_inverse=True); P = V[u]; UV = P[:, [j for j in range(3) if j != a // 2]]; k.mat(mb if c else m); k.P.append(dict(V=P @ k.T[:3, :3].T + k.T[:3, 3], F=inv.reshape(f.shape), UV=UV - UV.min(0), L=P, X=None, m=k.m, col=k.col, q=k.q * (.6 if c else 1), sm=False, ch=ch0 + i, cap=c))
def build(M):
    k = K('props'); r = R_(9); KD = {}; WD = (.335, .232, .132); ST = (.10, .125, .14)
    def kind(nm): KD[nm] = [len(KD) * 14.0, len(k.P), None]; k.stack = []; k.push(KD[nm][0], 0, 0); k.ch = 0; k.cap = 0; k.q = 1.0
    def end(nm): KD[nm][2] = len(k.P); k.stack = []; k.T = I4
    def cratebox(S, np_, bw, irons=False, diag=False):
        h = S / 2; tilt = [(0, 0, 0), (math.pi / 2, 0, 0), (math.pi / 2, 0, math.pi / 2), (math.pi / 2, 0, math.pi), (math.pi / 2, 0, -math.pi / 2), (math.pi, 0, 0)]
        for f, (rx, ry, rz) in enumerate(tilt):
            k.ch = f; k.push(0, 0, h, a=rz, rx=rx); w = (S - .06) / np_; k.mat(M['wood'], WD)
            for i in range(np_): k.box((r.normal(0, .004), -h + .03 + w * (i + .5), h - .045 + r.normal(0, .002)), (S - .05, w - .012, .022), rot=(0, 0, r.normal(0, .004)))
            k.mat(M['wood'], tuple(v * .86 for v in WD)); e = h - bw / 2; [k.box((sx * e, 0, h - .015), (bw, S, .034)) for sx in (-1, 1)]; [k.box((0, sy * e, h - .015), (S - 2 * bw, bw, .034)) for sy in (-1, 1)]
            if diag and 0 < f < 5: L = math.hypot(S - 2 * bw, S - 2 * bw); k.box((0, 0, h - .018), (L - .10, bw * .9, .030), rot=(0, 0, math.pi / 4 * (1 if f % 2 else -1)))
            if irons and 0 < f < 5: k.mat(M['paint'], ST); [k.box((sx * (h - .10), sy * (h - .10), h + .004), (.20, .20, .010), no='-z') for sx in (-1, 1) for sy in (-1, 1)]
            k.pop()
    kind('crate'); cratebox(1.2, 5, .095); end('crate'); kind('bigcrate'); cratebox(2.2, 8, .14, True, True); end('bigcrate')
    kind('barrel'); c = (.040, .100, .165); PR = [(.285, 0), (.30, .015), (.292, .04), (.287, .28), (.302, .30), (.287, .32), (.287, .57), (.302, .59), (.287, .61), (.292, .85), (.30, .875), (.285, .89)]
    for i in range(3): a = i * math.tau / 3; k.ch = i; k.cap = 0; k.mat(M['paint'], c).lathe(PR, 8, a, a + math.tau / 3); k.cap = 1; k.mat(M['rusty'], (.12, .07, .045), q=.6).lathe([(.279, .02), (.279, .87)], 8, a, a + math.tau / 3, inside=True); k.q = 1
    k.ch = 3; k.cap = 0; k.mat(M['paint'], c).disc((0, 0, .868), (0, 0, 1), .29, 0, 24).tube((.16, 0, .868), (.16, 0, .885), .035, 8); k.cap = 1; k.disc((0, 0, .864), (0, 0, -1), .29, 0, 24); k.ch = 4; k.cap = 0; k.mat(M['rusty'], (.12, .07, .045), q=.5).disc((0, 0, .012), (0, 0, -1), .29, 0, 24); k.cap = 1; k.disc((0, 0, .02), (0, 0, 1), .29, 0, 24); k.cap = 0; k.q = 1; end('barrel')
    kind('target'); w, z0, z1 = .9, .55, 3.25; zc = 1.95; base = [((-w, z0), False), ((w, z0), False), ((w, z1 - .35), False), ((w - .35, z1), False), ((-w + .35, z1), False), ((-w, z1 - .35), False)]; cuts = [(.35, .94, 1.72), (.96, -.27, -.52)]; A, B_ = cuts; up = clip2(base, -A[0], -A[1], -A[2]); dn = clip2(base, *A); pcs = [clip2(up, 1, .22, .50), clip2(up, -1, -.22, -.50), clip2(dn, .9, -.30, -.43), clip2(dn, -.9, .30, .43)]
    for i, P in enumerate(pcs):
        k.ch = i; k.mat(M['rings'], (.6, .6, .55), q=1.5); f = [(p[0][0], -.03, p[0][1]) for p in P]; b = [(p[0][0], .03, p[0][1]) for p in P]; lf = lambda q: [(p[0], 0, p[2] - zc) for p in q]; cc = np.mean(f + b, 0); poly(k, f, n=(0, -1, 0), loc=lf(f)); k.mat(M['paint'], ST, q=.8); poly(k, b, n=(0, 1, 0))
        for j in range(len(P)): a, q_ = j, (j + 1) % len(P); k.cap = int(P[j][1]); k.mat(M['bare'] if k.cap else M['paint'], (.45, .44, .42) if k.cap else ST).quad([f[a], f[q_], b[q_], b[a]], c=cc)
        k.cap = 0
    k.ch = 4; k.mat(M['rusty'], ST, q=1)
    for s in (-1, 1): k.box((s * .55, .09, 1.55), (.10, .10, 3.0)).box((s * .55, .55, .06), (.12, 1.35, .10)); p, q_ = Vector((s * .55, .13, 2.0)), Vector((s * .55, 1.12, .1)); k.box((p + q_) / 2, (.07, (q_ - p).length, .07), rot=(math.atan2(q_.z - p.z, q_.y - p.y), 0, 0))
    k.box((0, .10, .75), (1.0, .07, .07)).box((0, 1.1, .08), (1.2, .08, .08)); k.mat(M['conc'], (.30, .29, .27)).box((0, .62, .20), (.9, .5, .22)); end('target')
    kind('drone'); PRt = [(.02, .615), (.10, .61), (.19, .585), (.20, .565), (.30, .52), (.375, .435), (.40, .37)]; PRb = [(.40, .335), (.385, .27), (.30, .175), (.28, .175), (.17, .115), (.02, .10)]; HU = (.36, .355, .325); DK = (.040, .043, .048); RD = (.36, .040, .026)
    for i, pr in enumerate((PRt, PRb)): k.ch = i; k.cap = 0; k.mat(M['paint'] if i == 0 else M['clean'], HU if i == 0 else DK).lathe(pr, 24); k.cap = 1; k.mat(M['bare'], (.3, .3, .3), q=.5).disc((0, 0, .355 if i == 0 else .345), (0, 0, -1 if i == 0 else 1), .39, 0, 24); k.cap = 0; k.q = 1
    k.ch = 0; k.mat(M['clean'], DK).lathe([(.405, .365), (.405, .34)], 24); [(k.push(0, 0, 0, a=i * math.pi / 3 + .3), k.mat(M['clean'], DK if i % 2 else RD).box((.30, 0, .505), (.12, .10, .035), rot=(0, .72, 0)), k.pop()) for i in range(6)]; k.mat(M['bare'], (.5, .5, .5)).tube((.10, .08, .59), (.12, .10, .84), .008, 5).tube((-.08, .10, .59), (-.09, .12, .74), .006, 5); k.mat(M['clean'], RD).tube((.12, .10, .84), (.12, .10, .87), .016, 6)
    k.ch = 1; k.mat(M['bare'], (.3, .3, .3)).tube((0, 0, 0), (0, 0, .13), .055, 10, .10); k.mat(M['bare'], (.4, .4, .4)).tube((0, -.34, .275), (0, -.425, .262), .105, 16); k.mat(M['glass'], q=1).tube((0, -.42, .263), (0, -.437, .260), .080, 16); k.mat(M['glow'], q=.7).tube((0, -.436, .2605), (0, -.441, .260), .030, 10)
    for i in range(4):
        k.ch = 2 + i; a = i * math.pi / 2 + math.pi / 4; e = a + math.pi / 2; k.mat(M['paint'], RD if i % 2 else HU).lathe([(.50, .30), (.525, .285), (.585, .285), (.61, .305), (.605, .325)], 9, a, e); k.lathe([(.605, .375), (.61, .395), (.585, .415), (.525, .415), (.50, .40)], 9, a, e); k.mat(M['glow'], q=.6).lathe([(.598, .325), (.598, .375)], 9, a, e); k.mat(M['clean'], DK, q=1).lathe([(.50, .30), (.50, .40)], 9, a, e, inside=True); k.mat(M['bare'], (.32, .32, .33))
        for an in (a, e): k.quad([(math.cos(an) * u, math.sin(an) * u, z) for u, z in ((.50, .30), (.605, .30), (.605, .40), (.50, .40))], n=(math.sin(an), -math.cos(an), 0) if an == a else (-math.sin(an), math.cos(an), 0)) if False else None
        k.push(0, 0, 0, a=(a + e) / 2); k.mat(M['bare'], (.32, .32, .33)).box((.45, 0, .35), (.13, .10, .055), caps=False); k.mat(M['clean'], DK).box((.555, 0, .35), (.17, .17, .16)); k.mat(M['bare'], (.4, .4, .4)).tube((.555, 0, .27), (.555, 0, .215), .055, 10, .07); k.pop()
    end('drone')
    kind('pole'); k.mat(M['conc'], (.24, .23, .21)).box((0, 0, .30), (.75, .75, .60), no=''); k.ch = 1; k.mat(M['paint'], (.27, .29, .275)).tube((0, 0, .6), (0, 0, 4.1), .11, 10, .095).tube((0, 0, .6), (0, 0, .66), .20, 10); k.mat(M['paint'], ST).box((0, -.14, 1.7), (.30, .16, .45)); k.ch = 2; k.mat(M['paint'], (.27, .29, .275)).tube((0, 0, 4.1), (0, 0, 7.6), .095, 10, .075).tube((0, 0, 4.04), (0, 0, 4.16), .13, 10); k.ch = 3; k.mat(M['paint'], ST).box((0, 0, 7.62), (2.2, .10, .10)).box((0, 0, 7.45), (.24, .24, .30))
    for i, s in enumerate((-1, 1)): k.ch = 3 + (i > 0); k.push(s * .82, -.10, 7.62, rx=-.55); k.mat(M['paint'], (.22, .23, .23)).box((0, 0, .02), (.62, .24, .42)).box((0, .15, .02), (.42, .10, .30)); k.mat(M['bare'], (.72, .72, .70)).box((0, -.125, .02), (.54, .015, .34), no='+y'); k.pop()
    end('pole')
    kind('block'); bm = bmesh.new(); bmesh.ops.create_cube(bm, size=1); [setattr(v, 'co', Vector((v.co.x * 1.8, v.co.y * .9, v.co.z * .895 + .4475))) for v in bm.verts]; bmesh.ops.bevel(bm, geom=bm.edges[:], offset=.028, segments=1, affect='EDGES'); bm.verts.index_update(); V = np.array([v.co for v in bm.verts]); F = [[v.index for v in f.verts] for f in bm.faces]; bm.free(); k.col = (.235, .225, .205); solid(k, shatter(V, F, [(-.62, .1, .28), (-.50, -.12, .68), (.02, .16, .62), (.10, -.18, .22), (.58, .05, .70), (.66, -.06, .24)]), M['conc'], M['brk']); [(setattr(k, 'ch', c), k.mat(M['conc'], (.235, .225, .205)).tube((s * .45, 0, .885), (s * .45, 0, .97), .15, 10, .12)) for s, c in ((-1, 1), (1, 4))]; k.cap = 0; end('block')
    kind('cart'); k.mat(M['clean'], (.40, .045, .028)); k.box((0, 0, .55), (1.5, .75, .72)); k.mat(M['bare'], (.5, .5, .5)); [k.box((x, -.385, .30 + i * .165), (.62, .025, .03)) for i in range(4) for x in (-.36, .36)]; k.mat(M['paint'], ST); [k.box((x, -.378, .385 + i * .165), (.66, .012, .012), no='+y') for i in range(3) for x in (-.36, .36)]
    k.ch = 1; k.mat(M['wood'], WD).box((0, 0, .935), (1.62, .84, .05)); r2 = R_(3)
    for i in range(7): k.mat(M['bare'] if i % 2 else M['clean'], [(.5, .5, .5), (.05, .12, .2), (.45, .28, .03)][i % 3]).box((r2.uniform(-.65, .65), r2.uniform(-.28, .28), 1.0), (r2.uniform(.12, .36), r2.uniform(.06, .2), r2.uniform(.05, .14)), rot=(0, 0, r2.uniform(0, 3)))
    k.ch = 2; k.mat(M['paint'], ST); [k.tube((.76, s * .32, .8), (1.0, s * .32, 1.12), .022, 6) for s in (-1, 1)]; k.tube((1.0, -.34, 1.12), (1.0, .34, 1.12), .024, 7)
    for i, (sx, sy) in enumerate(((-1, -1), (1, -1), (-1, 1), (1, 1))): k.ch = 3 + i // 2; k.mat(M['rubber'], (.03, .03, .03)).tube((sx * .58, sy * .30 - .035, .11), (sx * .58, sy * .30 + .035, .11), .11, 12); k.mat(M['bare'], (.45, .45, .45)).box((sx * .58, sy * .30, .19), (.10, .11, .05))
    end('cart')
    kind('fence'); k.mat(M['bare'], (.47, .48, .48))
    for i in range(3):
        k.ch = i; x0, x1 = -1.5 + i, -.5 + i
        for z in (.18, 1.15, 2.12): k.tube((x0, 0, z), (x1, 0, z), .021 if z != 1.15 else .014, 6, caps=True)
        [k.tube((x0 + .0625 + j * .125, 0, .18), (x0 + .0625 + j * .125, 0, 2.12), .0055, 3, caps=False) for j in range(8)]; [k.tube((x0, 0, .42 + j * .27), (x1, 0, .42 + j * .27), .0055, 3, caps=False) for j in range(6)]
        if i != 1: s = -1 if i == 0 else 1; k.tube((s * 1.48, 0, .05), (s * 1.48, 0, 2.16), .026, 8)
    for i, s in enumerate((-1, 1)): k.ch = 3 + i; k.mat(M['conc'], (.29, .28, .26)).box((s * 1.36, 0, .07), (.26, .70, .14))
    end('fence')
    kind('truck'); pass
    truck(k, M, r)
    end('truck')
    kind('tank'); rt, z0, z1 = 1.05, 2.0, 3.9; c = (.215, .245, .225)
    for i in range(3): a = i * math.tau / 3; e = a + math.tau / 3; k.ch = i; k.cap = 0; k.mat(M['rusty'], c).lathe([(rt, z0), (rt + .02, z0 + .02), (rt, z0 + .06), (rt, z0 + .9), (rt + .025, z0 + .95), (rt, z0 + 1.0), (rt, z1)], 8, a, e); k.cap = 1; k.mat(M['rusty'], (.12, .08, .055), q=.6).lathe([(rt - .03, z0), (rt - .03, z1)], 8, a, e, inside=True); k.q = 1; k.cap = 0
    k.ch = 3; k.mat(M['paint'], c).lathe([(rt + .05, z1), (.30, z1 + .32), (.28, z1 + .42), (.01, z1 + .45)], 24); k.cap = 1; k.disc((0, 0, z1 + .01), (0, 0, -1), rt, 0, 24); k.cap = 0; k.ch = 4; k.mat(M['rusty'], (.16, .09, .055)).disc((0, 0, z0), (0, 0, -1), rt, 0, 24); k.cap = 1; k.disc((0, 0, z0 + .01), (0, 0, 1), rt, 0, 24); k.cap = 0; P = lambda a, z: (math.cos(a) * (1.0 - .16 * z / 2), math.sin(a) * (1.0 - .16 * z / 2), z); k.mat(M['rusty'], ST)
    for i in range(4):
        k.ch = 4 + (i > 1); a = math.pi / 4 + i * math.pi / 2; k.tube(P(a, 0), P(a, 2.0), .055, 7); k.tube(P(a, 1.0), P(a + math.pi / 2, 1.0), .03, 5); k.tube(P(a, .15), P(a + math.pi / 2, 1.9), .016, 4, caps=False); k.box((*P(a, 0)[:2], .03), (.26, .26, .06), rot=(0, 0, a))
    k.ch = 5; k.mat(M['bare'], (.45, .45, .45)).tube((0, 0, .9), (0, 0, 2.0), .05, 8).tube((0, 0, .92), (0, -.35, .92), .04, 7).tube((0, -.35, .95), (0, -.35, .75), .04, 7); end('tank'); return k, KD
if __name__ == '__main__':
    do = arg('do', 'look').split('+'); SZ = arg('size', 2048); reset(); C.id = 'range'; C.haze = None; s = bpy.context.scene; M_ = stuff(); k, KD = build(M_); k.pack(); t0 = time.time(); w_tr = {}; 
    for n, (x, a, b) in KD.items(): P = k.P[a:b]; w_tr[n] = (sum(len(p['F']) * (p['F'].shape[1] - 2) for p in P if not p['cap']), sum(len(p['F']) * (p['F'].shape[1] - 2) for p in P), sorted({p['ch'] for p in P}))
    print('NOTE props', 'px per m %.0f full %.2f' % (k.den, k.fill), w_tr, 'all', sum(a + b for a, b, _ in w_tr.values()), flush=True); W = k.out('NEAR', lambda p: not p['cap'], 'whole'); CP = k.out('NEAR', lambda p: p['cap'], 'caps')
    if 'look' in do:
        CP.hide_render = True; sun(215, 58, 5.0, (1, .955, .88)); sky_ = skypic('plain'); world(lambda g, d, D: sky_(g, d)); mesh('gr', [(-20, -60, 0), (180, -60, 0), (180, 60, 0), (-20, 60, 0)], [(0, 1, 2, 3)], flat('grm', (.27, .19, .12), .9), 'GROUND'); shutil = __import__('shutil'); shutil.copy(EXR + '/plain_state.json', EXR + '/range_state.json'); names = arg('v', ','.join(KD)).split(','); SP = dict(crate=2.6, bigcrate=4.4, barrel=1.8, target=5.6, drone=1.7, pole=13, block=3.0, cart=3.2, fence=5.2, truck=9.5, tank=7.2); HT = dict(crate=.6, bigcrate=1.1, barrel=.45, target=1.7, drone=.4, pole=4.0, block=.45, cart=.6, fence=1.1, truck=1.2, tank=2.1)
        W.data.uv_layers.active = W.data.uv_layers['UV']
        for n in names: x = KD[n][0]; d = SP[n]; persp((x + d * .62, -d * .80, HT[n] + d * .28), (x, 0, HT[n]), 42); shoot('p_' + n, 480, 360, arg('spp', 32))
    if 'bake' in do:
        b = s.render.bake; s.cycles.use_denoising = False; s.cycles.use_adaptive_sampling = False; w = s.world.node_tree; w.nodes.clear(); g = Gr(w); o = g.n('ShaderNodeOutputWorld'); q = g.n('ShaderNodeBackground'); q.inputs[0].default_value = (1, 1, 1, 1); g.put(o.inputs[0], q.outputs[0]); s.world.light_settings.distance = .7; R1 = {}
        for o in (W, CP): o.data.uv_layers.active = o.data.uv_layers['bk']; o.data.uv_layers['bk'].active_render = True
        for tag, kind_, mode, sp in (('col', 'EMIT', 1, 12), ('rm', 'EMIT', 2, 8), ('nor', 'NORMAL', 0, 8), ('ao', 'AO', 0, 64)):
            show(mode); im = bpy.data.images.new('p_' + tag, SZ, SZ, float_buffer=True); im.generated_color = (1, 1, 1, 1) if tag == 'ao' else (.5, .5, 1, 1) if tag == 'nor' else (.2, .2, .2, 1)
            for m, *_ in PM.values(): nt = m.node_tree; [setattr(z, 'select', False) for z in nt.nodes]; nn = nt.nodes.get('BAKEIMG') or nt.nodes.new('ShaderNodeTexImage'); nn.name = 'BAKEIMG'; nn.image = im; nn.select = True; nt.nodes.active = nn
            s.cycles.samples = sp; a = np.zeros(SZ * SZ * 4, np.float32)
            for i, o in enumerate((W, CP) if tag != 'ao' else (W,)):
                CP.hide_render = o is W; W.hide_render = o is CP; bpy.ops.object.select_all(action='DESELECT'); o.select_set(True); bpy.context.view_layer.objects.active = o
                for tr in range(3):
                    bpy.ops.object.bake(type=kind_, margin=6, use_clear=False, target='IMAGE_TEXTURES'); im.pixels.foreach_get(a); v = a.reshape(SZ, SZ, 4)[..., :3]
                    if tag != 'col' or v.std() > .02: break
                    print('BAKE empty', tag, flush=True)
            R1[tag] = v[::-1].copy(); print('BAKE', tag, R1[tag].mean((0, 1)).round(3), '%.0fs' % (time.time() - t0), flush=True)
        np.savez(EXR + '/range_props.npz', **{q: v.astype(np.float16) for q, v in R1.items()})
    if 'bake' in do or 'export' in do:
        R1 = {q: v.astype(np.float32) for q, v in np.load(EXR + '/range_props.npz').items()}; import rg_bake as RB; from rg_bake import jpg
        srgb = lambda c: np.where(c < .0031308, c * 12.92, 1.055 * np.maximum(c, 1e-6) ** (1 / 2.4) - .055); u8 = lambda v: np.clip(v * 255 + .5, 0, 255).astype(np.uint8); ao = R1['ao'].mean(2, keepdims=True); ao = .42 + .58 * np.clip(ao * 1.05, 0, 1); f = {t: '%s/props_%s.jpg' % (EXR, t) for t in ('col', 'orm', 'nor')}; jpg(f['col'], u8(srgb(np.clip(R1['col'] * ao, 0, 1))), arg('qc', 84)); rm = R1['rm'].copy(); rm[..., 0] = np.clip(R1['ao'].mean(2), 0, 1); jpg(f['orm'], u8(rm), arg('qo', 76)); jpg(f['nor'], u8(R1['nor']), arg('qn', 82))
        def outmat(nm, glow_):
            m = bpy.data.materials.new(nm); m.use_nodes = True; nt = m.node_tree; b = nt.nodes['Principled BSDF']; T = {}
            for t in f: T[t] = nt.nodes.new('ShaderNodeTexImage'); T[t].image = bpy.data.images.load(f[t], check_existing=True); T[t].image.colorspace_settings.name = 'sRGB' if t == 'col' else 'Non-Color'
            nt.links.new(T['col'].outputs[0], b.inputs['Base Color']); sp = nt.nodes.new('ShaderNodeSeparateColor'); nt.links.new(T['orm'].outputs[0], sp.inputs[0]); nt.links.new(sp.outputs[1], b.inputs['Roughness']); nt.links.new(sp.outputs[2], b.inputs['Metallic']); nm_ = nt.nodes.new('ShaderNodeNormalMap'); nt.links.new(T['nor'].outputs[0], nm_.inputs['Color']); nt.links.new(nm_.outputs[0], b.inputs['Normal'])
            if glow_: b.inputs['Emission Color'].default_value = (.16, .72, 1.0, 1); b.inputs['Emission Strength'].default_value = 9
            m.use_backface_culling = True; return m
        mo, mg = outmat('props', False), outmat('props_glow', True); gi = [i for i, m in enumerate(k.mats) if m.name == 'p_glow'][0]; obs = []
        def piece(nm, P, x, centre):
            V = np.concatenate([p['V'] for p in P]) - np.array([x, 0, 0]); lo, hi = V.min(0), V.max(0); c = (lo + hi) / 2 if centre else np.zeros(3); kk = K(nm); kk.mats = k.mats; kk.P = [dict(p, V=p['V'] - np.array([x, 0, 0]) - c) for p in P]; o = kk.out('AUX', name=nm); me = o.data; o.location = c; me.uv_layers.remove(me.uv_layers['UV']); [me.attributes.remove(me.attributes[q]) for q in ('loc', 'col', 'r') if q in me.attributes]
            me.materials.clear(); me.materials.append(mo); gl = np.concatenate([np.full(len(p['F']), int(p['m'] == gi)) for p in P]); 
            if gl.any(): me.materials.append(mg)
            me.polygons.foreach_set('material_index', gl.astype(np.int32)); 
            bm = bmesh.new(); bm.from_mesh(me); bmesh.ops.remove_doubles(bm, verts=bm.verts[:], dist=.0004); bm.to_mesh(me); bm.free()   # one skin again, so round things shade round
            me.update(); bpy.ops.object.select_all(action='DESELECT'); o.select_set(True); bpy.context.view_layer.objects.active = o; bpy.ops.object.shade_smooth_by_angle(angle=math.radians(38)); obs.append(o)
        for n, (x, a, b) in KD.items():
            P = k.P[a:b]; piece(n, [p for p in P if not p['cap']], x, False); [piece('%s__%d' % (n, i), [p for p in P if p['ch'] == c], x, True) for i, c in enumerate(sorted({p['ch'] for p in P}))]
        bpy.ops.object.select_all(action='DESELECT'); [o.select_set(True) for o in obs]; os.makedirs(OUT, exist_ok=True); p = OUT + '/props.glb'; tr = sum(sum(len(q.vertices) - 2 for q in o.data.polygons) for o in obs)
        bpy.ops.export_scene.gltf(filepath=p, export_format='GLB', use_selection=True, export_yup=True, export_apply=True, export_normals=True, export_tangents=False, export_image_format='AUTO', export_draco_mesh_compression_enable=True, export_draco_mesh_compression_level=7, export_draco_position_quantization=14, export_draco_normal_quantization=10, export_draco_texcoord_quantization=14, export_animations=False); print('BAKE wrote props.glb KB', os.path.getsize(p) // 1024, 'tris', tr, 'nodes', len(obs), {q: os.path.getsize(v) // 1024 for q, v in f.items()}, flush=True)
    print('DONE %.0fs' % (time.time() - t0))
