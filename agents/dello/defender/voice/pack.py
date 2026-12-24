"""out/voice/*.npz -> site/.../a/voice/<pack>.bin (each line's mp3, then its mouth at 40 a second: open wide purse press bite) + index.json {id: [pack, start, mp3 bytes, mouth bytes, seconds]}"""
import sys, os, json, subprocess, hashlib, numpy as np, concurrent.futures as cf; HERE = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [HERE, HERE + '/../../joe-mouth/night']; from cast import CAST; import mouth as Mo
O, S = HERE + '/../out/voice', HERE + '/../site/lab/the-defender-3d/a/voice'; os.makedirs(S, exist_ok=True); L = json.load(open(HERE + '/../out/lines.json', encoding='utf8')); sig = {w: hashlib.md5(repr(c).encode()).hexdigest()[:6] for w, c in CAST.items()}
CH = [('open', .6), ('wide', 1.), ('purse', 1.), ('press', 1.), ('bite', 1.)]; IX = [Mo.CH.index(c) for c, _ in CH]; FP = 40; PRE = .15
def one(l):
    z = np.load(f"{O}/{l['id']}_{sig[l['who']]}.npz"); a = z['a']; x = a.astype('f4') / 32767; P = [[float(p[0]), float(p[1]), chr(c)] for p, c in zip(z['p'], z['c'])]; F = Mo.bands(x); T, M, p, k = Mo.curves(F, P, float(np.percentile(F[1], 90)))
    t = np.arange(int((PRE + len(x) / 24000 + .2) * FP)) / FP - PRE; m = np.stack([np.clip(np.interp(t, T, M[:, i]) / top, 0, 1) for i, (_, top) in zip(IX, CH)], 1); mp3 = subprocess.run(['ffmpeg', '-v', 'error', '-f', 's16le', '-ar', '24000', '-ac', '1', '-i', '-', '-c:a', 'libmp3lame', '-b:a', '40k', '-write_xing', '0', '-id3v2_version', '0', '-f', 'mp3', '-'], input=a.tobytes(), capture_output=True, check=True).stdout
    return l, mp3, np.round(m * 255).astype('u1').tobytes(), round(len(x) / 24000, 2), m
with cf.ThreadPoolExecutor(8) as ex: R = list(ex.map(one, L))
B, ix = {}, {}
for l, mp3, m, d, _ in R: b = B.setdefault(l['g'], bytearray()); ix[l['id']] = [l['g'], len(b), len(mp3), len(m), d]; b += mp3 + m
for g, b in B.items(): open(f'{S}/{g}.bin', 'wb').write(b)
json.dump(ix, open(S + '/index.json', 'w'), separators=(',', ':')); tot = sum(len(b) for b in B.values()); print(len(ix), 'lines', len(B), 'packs', round(tot / 1e6, 2), 'MB; biggest', sorted(((round(len(b) / 1e3), g) for g, b in B.items()), reverse=True)[:6], '; minutes', round(sum(r[3] for r in R) / 60, 1), '; index', os.path.getsize(S + '/index.json')); A = np.concatenate([r[4] for r in R]); print('mouth open mean/max', A[:, 0].mean().round(3), A[:, 0].max(), 'shut on p b m', A[:, 3].max())
