# The baked room -> small files for the browser.   python pack_set.py
import numpy as np, json, gzip, os; from PIL import Image, ImageFilter
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); A = R + '/site/news/near-and-far/a/'; TX = 'C:/Users/lilli/AI-Shared/agents/dello/the-mall/site/mall/assets/tex/'
blob = bytearray(); meta = dict(groups=[], mats=[])
def put(a):
    while len(blob) % 4: blob.append(0)
    o = len(blob); blob.extend(a.tobytes()); return [o, int(a.size)]
mats = {}
for g, side in (('room', 2048), ('things', 2048), ('hall', 1024)):
    z = np.load(R + '/out/geo_%s.npz' % g); tv, tl, mi, co, nn, u0, u1 = [z[k] for k in ('tv', 'tl', 'mi', 'co', 'nn', 'u0', 'u1')]; ml = json.loads(str(z['mats'])); sw = lambda a: np.stack([a[:, 0], a[:, 2], -a[:, 1]], 1)
    for m in ml: mats.setdefault(m['n'], m)
    key = np.concatenate([tv[:, None], np.round(nn[tl] * 60), np.round(u0[tl] * 4096), np.round(u1[tl] * 8192)], 1).astype('i4'); ks = np.ascontiguousarray(key).view(np.dtype((np.void, key.dtype.itemsize * key.shape[1]))).ravel(); _, ix, inv = np.unique(ks, return_index=True, return_inverse=True); inv = inv.reshape(-1)
    P = sw(co[tv[ix]]); N = sw(nn[tl[ix]]); a, b = u0[tl[ix]], u1[tl[ix]]; lo, hi = P.min(0), P.max(0); ulo, uhi = a.min(0), a.max(0); F = inv.reshape(-1, 3); part = dict(n=len(ix), lo=lo.tolist(), hi=hi.tolist(), ulo=ulo.tolist(), uhi=uhi.tolist())
    part['pos'] = put(np.round((P - lo) / (hi - lo) * 65535).astype('<u2')); part['nrm'] = put(np.round(N * 127).astype('i1')); part['uv'] = put(np.round((a - ulo) / (uhi - ulo) * 65535).astype('<u2')); part['uv1'] = put(np.round(np.clip(np.stack([b[:, 0], 1 - b[:, 1]], 1), 0, 1) * 65535).astype('<u2')); part['big'] = len(ix) > 65535; part['draw'] = []; ce = co[tv].reshape(-1, 3, 3); NEAR = ((np.abs(ce[..., 0]).max(1) < 1.6) & (ce[..., 1].min(1) > -1.15) & (ce[..., 1].max(1) < .45) & (ce[..., 2].max(1) < 1.02) & (ce[..., 2].max(1) > .02) & (g == 'things')).astype(int); order = []; at = 0
    for i, m in enumerate(ml):
        for nr in (0, 1):
            t = F[(mi == i) & (NEAR == nr)]
            if len(t): order.append(t); part['draw'].append([m['n'], at, int(t.size), nr]); at += int(t.size)
    part['idx'] = put(np.concatenate(order).reshape(-1).astype('<u4' if part['big'] else '<u2')); L = np.load(R + '/out/light_%s.npy' % g); L = np.nan_to_num(np.maximum(L, 0)); fl_ = .16 * np.array([1., .92, .84]); L = np.sqrt(L * L + fl_ * fl_);          # even the darkest gap gets a little light from the room
    mx = float(np.percentile(L, 99.95)); part['light'] = mx; part['pic'] = 'light_%s.webp' % g; im = Image.fromarray((np.clip(L / mx, 0, 1) ** .25 * 255 + .5).astype('u1')); assert im.width == side; im.save(A + part['pic'], quality=90, method=6); meta['groups'].append(dict(name=g, **part)); print(g, len(ix), 'verts', len(F), 'tris', len(part['draw']), 'draws, light max %.2f' % mx, os.path.getsize(A + part['pic']) // 1024, 'KB')
meta['mats'] = [dict(n=m['n'], tex=m['tex'], col=[round(c, 4) for c in m['col']], rough=m['rough'], emit=m['emit'], metal=m['metal']) for m in mats.values()]
hj = json.dumps(meta, separators=(',', ':')).encode(); hj += b' ' * (-len(hj) % 4); raw = np.array([len(hj)], '<u4').tobytes() + hj + bytes(blob); open(A + 'set.bin', 'wb').write(gzip.compress(raw, 9)); print('set.bin', os.path.getsize(A + 'set.bin') // 1024, 'KB')
for n in ('oak', 'parquet', 'weave'): i = Image.open(TX + n + '.webp').convert('RGB'); i = i.resize((1024, round(1024 * i.height / i.width)), Image.LANCZOS) if i.width > 1024 else i; i.save(A + n + '.webp', quality=82, method=6); print(n, i.size, os.path.getsize(A + n + '.webp') // 1024, 'KB')
Image.open(R + '/out/outside.png').save(A + 'outside.webp', quality=84, method=6)
# a fine knit: little V stitches, as bumps and shade
W, H = 256, 256; y, x = np.mgrid[0:H, 0:W].astype('f4'); nx, ny = 8, 8; u = x / W * nx % 1; v = y / H * ny; s = np.where(u < .5, 1, -1); uu = np.abs(u - .5) * 2; ph = (v + uu * .85) % 1; h = np.sqrt(np.clip(1 - (2 * np.abs(uu - .5)) ** 2.2, 0, 1)) * np.clip(1 - np.abs(ph - .5) * 2, 0, 1) ** .55; rng = np.random.default_rng(1); fz = np.asarray(Image.fromarray((rng.random((H, W)) * 255).astype('u1')).filter(ImageFilter.GaussianBlur(.8))).astype('f4') / 255 - .5; h = h + fz * .35; gx = (np.roll(h, -1, 1) - np.roll(h, 1, 1)) * 2.2; gy = (np.roll(h, -1, 0) - np.roll(h, 1, 0)) * 2.2; n = np.stack([-gx, gy, np.ones_like(h)], -1); n /= np.linalg.norm(n, axis=-1, keepdims=True); Image.fromarray(((n * .5 + .5) * 255).astype('u1')).save(A + 'knit.png'); a = np.dstack([(n[..., :2] * .5 + .5) * 255, np.clip(.45 + .55 * h, 0, 1) * 255]).astype('u1'); Image.fromarray(a).save(A + 'knit.webp', quality=90, method=6); os.remove(A + 'knit.png')
