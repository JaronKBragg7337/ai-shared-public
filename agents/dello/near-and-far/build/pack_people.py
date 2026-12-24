# Nora and Miles -> small files for the browser: the shape, the light on every point, and the hair.   python pack_people.py
import numpy as np, json, gzip, os, math, sys; from PIL import Image
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); A = R + '/site/news/near-and-far/a/'; LT = np.load(R + '/out/people_light.npz'); PLACE = dict(nora=(-.58, 6), miles=(.58, -6)); LM = 6.0
# where the light comes from, as in set.py (Blender axes)
SUN = np.array([-.815, .30, .335]); SUN = SUN / np.linalg.norm(SUN); KEY = [((-1.9, -3.6, 2.85), 150), ((2.3, -3.3, 2.75), 85), ((0, -4.6, 1.9), 26)]; TOP = (1.9, 1.5, 3.1); WIN = [(-4.42, -4.1, 1.75), (-4.42, -1.9, 1.75), (-4.42, 1.25, 1.75)]
for who in ('nora', 'miles'):
    raw = open(R + '/out/%s.bin' % who, 'rb').read(); n = int(np.frombuffer(raw, '<u4', 1)[0]); M = json.loads(raw[4:4 + n]); B = bytearray(raw[4 + n:]); VI = np.load(R + '/out/%s_vi.npz' % who); get = lambda k, t: np.frombuffer(bytes(B[k[0]:k[0] + k[1] * np.dtype(t).itemsize]), t)
    def put(a):
        while len(B) % 4: B.append(0)
        o = len(B); B.extend(a.tobytes()); return [o, int(a.size)]
    for p, part in M['parts'].items():
        vi = VI[p]; idx = get(part['idx'], '<u4' if part['big'] else '<u2').reshape(-1, 3); part['lit'] = []
        for turn in (0, 1):
            k = '%s_%s_%d' % (who, p, turn)
            if k not in LT: continue
            L = LT[k].astype('f8'); L = np.nan_to_num(np.maximum(L, 0)); T = vi[idx]; E = np.unique(np.sort(np.concatenate([T[:, [0, 1]], T[:, [1, 2]], T[:, [2, 0]]]), 1), axis=0)
            if p in ('knit', 'band'):          # a spot that was buried in the baking pose is black: give it the light of the cloth around it
                Y = L.sum(1) + 1e-6; av = lambda q_, n_: [q_ := (lambda a_: (np.add.at(a_, E[:, 0], q_[E[:, 1]]), np.add.at(a_, E[:, 1], q_[E[:, 0]]), a_)[2])(q_.copy()) / deg[:, None] for _ in range(n_)][-1]; deg = np.ones(len(L)); np.add.at(deg, E[:, 0], 1); np.add.at(deg, E[:, 1], 1); bad = np.zeros(len(L), bool)
                for _ in range(3): g_ = (~bad)[:, None] * 1.; m_ = av(np.c_[Y[:, None] * g_, g_], 14); bad |= Y < .30 * m_[:, 0] / np.maximum(m_[:, 1], 1e-6)
                b2 = av(bad[:, None] * 1., 1)[:, 0] > 0; F_ = L * ~b2[:, None]; w_ = (~b2)[:, None] * 1.
                for _ in range(60): F2, w2 = av(F_, 1), av(w_, 1); F_ = np.where(b2[:, None], F2, L); w_ = np.where(b2[:, None], w2, 1.); F_ = np.where(b2[:, None], F2 / np.maximum(w2, 1e-6), L); w_ = np.where(b2[:, None], (w2 > 1e-6) * 1., 1.); F_ = F_ * w_
                print(who, p, turn, 'dark spots filled', int(b2.sum()), 'of', len(L)); L = F_
            for _ in range(2 if p in ('skin', 'eyes') else 1):          # take the last grain out
                S = L.copy(); C = np.ones(len(L)); np.add.at(S, E[:, 0], L[E[:, 1]]); np.add.at(S, E[:, 1], L[E[:, 0]]); np.add.at(C, E[:, 0], 1); np.add.at(C, E[:, 1], 1); L = S / C[:, None]
            q = np.clip(L[vi] / LM, 0, 1) ** .25; part['lit'].append(put(np.round(q * 255).astype('u1')))
    M['litmax'] = LM
    # ---- hair: a few numbers a strand
    z = np.load(R + '/out/%s_hair.npz' % who); S = z['P'].astype('f8'); N, K = S.shape[:2]; rng = np.random.default_rng(3); o = rng.permutation(N); S = S[o]; tone = z['tone'][o] if 'tone' in z else np.ones(N); good = np.linalg.norm(np.diff(S, axis=1), axis=2).max(1) < (.034 if who == 'nora' else .016); print(who, 'strands with a jump, left out:', int((~good).sum())); S, tone = S[good], tone[good]; N = len(S); x0, rz = PLACE[who]; rz = math.radians(rz); Rm = np.array([[math.cos(rz), -math.sin(rz), 0], [math.sin(rz), math.cos(rz), 0], [0, 0, 1]]); wp = lambda P: P @ Rm.T + [x0, 0, 0]
    sk = M['parts']['skin']; q = get(sk['pos'], '<u2').reshape(-1, 3) / 65535.; Q = q * (np.array(sk['hi']) - sk['lo']) + sk['lo']; Q = np.stack([Q[:, 0], -Q[:, 2], Q[:, 1]], 1)          # back to Blender axes
    vox = .004; lo = S.reshape(-1, 3).min(0) - .04; hi = S.reshape(-1, 3).max(0) + .04; dim = np.ceil((hi - lo) / vox).astype(int); D = np.zeros(dim); seg = np.concatenate([S[:, :-1] * (1 - t) + S[:, 1:] * t for t in (.17, .5, .83)]).reshape(-1, 3); ln = np.repeat(np.linalg.norm(np.diff(S, axis=1), axis=2)[None], 3, 0).reshape(-1) / 3; I = ((seg - lo) / vox).astype(int); np.add.at(D, tuple(I.T), ln * .00026 / vox ** 3 * vox); hq = Q[((Q > lo) & (Q < hi)).all(1)]; J = ((hq - lo) / vox).astype(int); solid = np.zeros(dim); solid[tuple(J.T)] = 1
    for ax in range(3): solid = np.maximum(solid, np.maximum(np.roll(solid, 1, ax), np.roll(solid, -1, ax))) if ax < 2 else solid
    c_ = hq.mean(0); D = D * (1.0 if who == 'nora' else 1.0); Dn = D.copy(); Dn[solid > 0] += 2.5
    # inside of the skull counts as solid too
    gx = np.stack(np.meshgrid(*[np.arange(d) for d in dim], indexing='ij'), -1) * vox + lo; ey = np.array([0, -M['eyes'][0][2], M['eyes'][0][1]]); inside = (((gx - (ey + [0, .098, .025])) / [.066, .085, .085]) ** 2).sum(-1) < 1; Dn[inside] += 2.5
    X = S.reshape(-1, 3)
    def through(d, reach=.16, step=.0042):          # how much light gets through from direction d (in his or her own axes)
        T = np.zeros(len(X)); d = d / np.linalg.norm(d)
        for s in np.arange(step * 1.4, reach, step):
            i = ((X + d * s - lo) / vox).astype(int); ok = ((i >= 0) & (i < dim)).all(1); v = np.zeros(len(X)); v[ok] = Dn[tuple(i[ok].T)]; T += v * step / vox
        return np.exp(-T * 1.15)
    inv = Rm.T; eyew = wp(ey[None])[0] + [0, .09, .03]; dl = lambda p: inv @ (np.array(p) - eyew); key = sum(through(dl(p)) * w for p, w in KEY) / sum(w for _, w in KEY); sun = through(inv @ SUN); back = .55 * through(dl(TOP)) + .45 * sum(through(dl(p)) for p in WIN) / 3; am = np.zeros(len(X)); k = 26
    for i in range(k): zc = 1 - 1.55 * (i + .5) / k; a = i * 2.39996; r = math.sqrt(max(0, 1 - zc * zc)); am += through(np.array([math.cos(a) * r, math.sin(a) * r, zc]), .10, .006) / k
    V = np.stack([key, sun, back, am], 1).reshape(N, K, 4); T3 = lambda P: np.stack([P[..., 0], P[..., 2], -P[..., 1]], -1); H = T3(S); d = np.diff(H, axis=1); st = float(np.abs(d).max()); lo3, hi3 = H[:, 0].min(0), H[:, 0].max(0); root = np.round((H[:, 0] - lo3) / (hi3 - lo3) * 65535).astype('<u2'); cur = root / 65535. * (hi3 - lo3) + lo3; dq = np.zeros((N, K - 1, 3), 'i1')
    for j in range(K - 1): e = np.clip(np.round((H[:, j + 1] - cur) / st * 127), -127, 127); dq[:, j] = e; cur = cur + e / 127 * st          # the rounding never adds up along a strand
    M['hair'] = dict(n=N, k=K, lo=lo3.tolist(), hi=hi3.tolist(), step=st, root=put(root), d=put(dq.transpose(1, 0, 2).copy()), vis=put(np.round(np.sqrt(V.transpose(1, 0, 2)) * 255).astype('u1')), tone=put(np.round(np.clip((tone - tone.min()) / max(1e-6, np.ptp(tone)), 0, 1) * 255).astype('u1'))); print(who, 'hair', N, 'x', K, 'step %.4f' % st, 'let through', V.mean((0, 1)).round(2), 'tone', float(tone.min()), float(tone.max()))
    hj = json.dumps(M, separators=(',', ':')).encode(); hj += b' ' * (-len(hj) % 4); raw = np.array([len(hj)], '<u4').tobytes() + hj + bytes(B); open(A + who + '.bin', 'wb').write(gzip.compress(raw, 9)); print(who + '.bin', os.path.getsize(A + who + '.bin') // 1024, 'KB', {p: [round(float(x), 2) for x in np.median(LT['%s_%s_0' % (who, p)], 0)] for p in M['parts']})
    im = Image.open(R + '/out/%s_skin.png' % who).convert('RGB'); im = im.resize((2048, 2048), Image.LANCZOS) if im.width > 2048 else im; im.save(A + who + '_skin.webp', quality=86, method=6); print(im.size, os.path.getsize(A + who + '_skin.webp') // 1024, 'KB')
