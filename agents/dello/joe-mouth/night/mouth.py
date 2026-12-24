"""Joe's mouth, from the sound itself (12/23/2026, Dello; the same way the Near and Far anchors talk). Used by day.py.
   1. the voice maker's own time for every sound (not guessed inside each word), moved to where the ear hears it in the voice
      file people get: shut lips on the dips, hiss on the hiss
   2. each sound pulls on the jaw, the lip shape and the tongue with its own strength and its own head start
   3. p b m always shut the lips, f v always bring the lower lip to the teeth
   track(lines) -> what goes in day.json as "mouth": 50 a second, one byte per part of the face, plus where each line starts."""
import base64, numpy as np
CH = ['open', 'wide', 'purse', 'out', 'part', 'up', 'press', 'bite', 'tip', 'talk']; TOP = dict(open=.6, talk=1., press=1., bite=1., tip=1.); FPS, PRE, POST = 50, .30, .36
LATE = .075          # the voice maker's times come this much after the sound (measured on lips shutting and on s)
v = lambda **k: k
SH = {'ɑ': v(open=.36, up=.06), 'æ': v(open=.33, wide=.22, up=.10), 'ʌ': v(open=.23, up=.04), 'ɐ': v(open=.17), 'ə': v(open=.13), 'ᵊ': v(open=.10), 'ɛ': v(open=.23, wide=.22, up=.08), 'ɪ': v(open=.14, wide=.24, part=.04), 'ᵻ': v(open=.12, wide=.20, part=.03), 'i': v(open=.09, wide=.44, part=.07, up=.04), 'ɔ': v(open=.29, purse=.34, out=.22), 'u': v(open=.055, purse=.92, out=.16), 'ʊ': v(open=.11, purse=.54, out=.12), 'ɜ': v(open=.13, purse=.40, out=.20), 'ɚ': v(open=.12, purse=.36, out=.18), 'o': v(open=.21, purse=.48, out=.28),
  'A': (v(open=.24, wide=.26, up=.07), v(open=.10, wide=.40, part=.05)), 'I': (v(open=.36, up=.06), v(open=.12, wide=.34, part=.05)), 'W': (v(open=.36, up=.05), v(open=.11, purse=.70, out=.15)), 'O': (v(open=.23, purse=.48, out=.16), v(open=.085, purse=.84, out=.17)), 'Q': (v(open=.20, purse=.36, out=.20), v(open=.085, purse=.82, out=.17)), 'Y': (v(open=.27, purse=.44, out=.26), v(open=.11, wide=.32, part=.05)),
  'w': v(open=.025, purse=1., out=.14), 'ɹ': v(open=.085, purse=.44, out=.20, tip=.25), 'r': v(open=.085, purse=.44, out=.20, tip=.25), 'j': v(open=.07, wide=.36, part=.05),
  'p': v(open=.02), 'b': v(open=.02), 'm': v(open=.02), 'f': v(open=.05, up=.20), 'v': v(open=.05, up=.18), 'θ': v(open=.08, part=.05, tip=.8), 'ð': v(open=.08, part=.03, tip=.8), 't': v(open=.040, part=.06, tip=1.), 'd': v(open=.042, part=.05, tip=1.), 'ɾ': v(open=.08, tip=1.), 'T': v(open=.08, tip=1.), 'n': v(open=.045, part=.05, tip=1.), 'l': v(open=.10, part=.02, tip=1.), 's': v(open=.028, part=.13, wide=.16), 'z': v(open=.030, part=.12, wide=.14), 'ʃ': v(open=.030, part=.15, purse=.42, out=.44), 'ʒ': v(open=.030, part=.14, purse=.42, out=.44), 'ʧ': v(open=.030, part=.14, purse=.42, out=.42), 'ʤ': v(open=.030, part=.14, purse=.42, out=.42), 'k': v(open=.10, part=.03), 'ɡ': v(open=.10, part=.03), 'ŋ': v(open=.10, part=.03), 'h': v(open=.13), 'ʔ': v(open=.10)}
VOW = set('ɑæʌɐəᵊɛɪᵻiɔuʊɜɚoAIWOQY'); ROUND = set('wɹrʃʒʤʧ'); FAINT = set('əᵊɐᵻɪ'); TONGUE = set('tdnlkɡŋθðɾTʔ')
def pull(c, u):          # how strongly a sound insists on this part of the mouth
    if c in VOW: return (.55 if c in FAINT else 1.) * (1. if u == 'open' else .95)
    if c == 'h': return .12
    if u == 'open': return 1.5 if c in 'szʃʒʤʧ' else 1.2 if c in 'pbmfv' else .85 if c in TONGUE else 1.
    if u in ('purse', 'out', 'wide'): return 1.3 if c in ROUND else .10 if c in TONGUE else .18 if c in 'pbmfv' else .40 if c in 'sz' else .9
    if u == 'tip': return 1.
    return .8 if c not in 'pbmfv' else .5
LEAD = dict(open=(.044, .048), purse=(.105, .075), out=(.105, .075), wide=(.070, .060), part=(.042, .042), up=(.055, .055), tip=(.036, .036))          # how early it starts, how late it lets go
def mono24(x, sr):
    x = np.asarray(x, 'f4'); x = x if x.ndim == 1 else x.mean(1)
    if sr == 24000: return x
    import librosa; return librosa.resample(x, orig_sr=sr, target_sr=24000)
def bands(x):          # 200 a second: hiss, voice, middle of the voice
    h, W = 120, 480; q = np.pad(x, (W // 2, W)); i = np.arange(0, len(q) - W, h); S = np.abs(np.fft.rfft(q[i[:, None] + np.arange(W)] * np.hanning(W), 512)) ** 2; f = np.fft.rfftfreq(512, 1 / 24000); b = lambda a, c: np.log(S[:, (f > a) & (f < c)].sum(1) + 1e-5); return b(4000, 12000), b(100, 3500), b(700, 3500), len(x) / 24000
def fit(take, heard):          # where the take sits in the file people hear: (seconds later, how alike 0..1)
    env = lambda a: np.sqrt(np.add.reduceat(a[:len(a) // 48 * 48] ** 2, np.arange(0, len(a) // 48 * 48, 48)) / 48 + 1e-9); x, y = env(take), env(heard); n = min(len(x), len(y)); x, y = x[:n] - x[:n].mean(), y[:n] - y[:n].mean(); q = float(np.linalg.norm(x) * np.linalg.norm(y)) or 1.
    c = [(float((x[max(0, -k):n - max(0, k)] * y[max(0, k):n - max(0, -k)]).sum()) / q, k) for k in range(-60, 61)]; r, k = max(c); return k / 500, r
def drift(take, heard):          # does the take run at the same pace as the file people hear? the most any 2 seconds of it are off from the rest, in seconds
    w = 48000; r = [q[0] for i in range(0, max(1, len(take) - w // 2), w) for q in [fit(take[i:i + w], heard[i:i + w + 1200])] if q[1] > .6]; return max(abs(np.array(r) - np.median(r))) if r else 0.
def lineup(p, take, heard):          # a take that came out a little different: stretch its times onto the one people hear
    import librosa; f = lambda z: librosa.feature.mfcc(y=np.pad(z, (0, 2400)), sr=24000, n_mfcc=16, hop_length=120, n_fft=600, n_mels=48)[1:]; n = lambda A: (A - A.mean(1, keepdims=True)) / A.std(1, keepdims=True)
    _, wp = librosa.sequence.dtw(n(f(take)), n(f(heard[:len(take) + 12000])), metric='euclidean', subseq=True); wp = wp[::-1]; k = np.unique(wp[:, 0]); m = np.array([wp[wp[:, 0] == i, 1].mean() for i in k]); g = lambda t: float(np.interp(t * 200, k, m)) / 200; return [[g(a), g(b), c] for a, b, c in p]
def snap(F, p):          # move the voice maker's times to what is really heard
    hf, lf, mf, dur = F; A = []
    for i, (a, b, c) in enumerate(p):
        if c not in 'pbmsʃzʧʤ': continue
        t = (a + b) / 2; s = mf if c in 'pbm' else lf - hf; i0, i1 = max(0, int((t - .085) * 200)), min(len(s), int((t + .085) * 200) + 1); y = s[i0:i1]
        if len(y) < 12: continue
        T_ = np.arange(i0, i1) / 200; j = int(np.argmin(y + ((T_ - t) / .085) ** 2 * 1.2)); deep = np.median(s[max(0, i0 - 10):i1 + 10]) - y[j]
        if deep < 1.2: continue
        k = y < y[j] + min(1.6, deep * .5); a_ = b_ = j          # the middle of the dip, not just its lowest point
        while a_ > 0 and k[a_ - 1]: a_ -= 1
        while b_ < len(y) - 1 and k[b_ + 1]: b_ += 1
        m = (T_[a_] + T_[b_]) / 2
        if b_ - a_ < 34 and abs(m - t) < .10: A.append((t, m))
    K = []
    for t, m in A:
        if not K or (t - K[-1][0] > .02 and m - K[-1][1] > .4 * (t - K[-1][0]) and m - K[-1][1] < 2.5 * (t - K[-1][0]) + .02): K.append((t, m))
    if not K: return p, 0
    x, d = np.array([k[0] for k in K]), np.array([k[1] - k[0] for k in K]); g = lambda t: t + float(np.interp(t, x, d)); return [[g(a), max(g(b), g(a) + .012), c] for a, b, c in p], len(K)
def curves(F, P, VL):          # one line: F = bands of the heard voice, P = [[from, to, sound]...] in seconds of that file, VL = how loud he gets
    hf, lf, mf, dur = F; raw = [[a - LATE, b - LATE, c] for a, b, c in P]
    # one entry per sound: marks for stress belong to the vowel after them, long marks to the one before
    p, st, hold = [], 0, None
    for a, b, c in raw:
        if c in 'ˈˌ': st = 2 if c == 'ˈ' else 1; hold = a if hold is None else hold; continue
        if c == 'ː' and p: p[-1][1] = b; continue
        if c in SH: p.append([a if hold is None else hold, b, c, st if c in VOW else 0]); st = 0 if c in VOW else st; hold = None
        else: hold = None
    q, k = snap(F, [x[:3] for x in p]); p = [[*y, x[3]] for x, y in zip(p, q)]; T = np.arange(int(round((PRE + dur + POST) * FPS)) + 1) / FPS - PRE; num = {u: np.zeros(len(T)) for u in LEAD}; den = {u: np.full(len(T), .035) for u in LEAD}; talk = np.zeros(len(T)); shut = np.zeros(len(T)); bite = np.zeros(len(T))
    for i, (a, b, c, s) in enumerate(p):
        if c in 'pbm':
            m = (a + b) / 2; h = max(.022, min(.045, (b - a) * .42)); up_, dn = .055, .050; e = np.where(T < m - h, 1 - (m - h - T) / up_, np.where(T > m + h, 1 - (T - m - h) / dn, 1)); e = np.clip(e, 0, 1); shut = np.maximum(shut, e * e * (3 - 2 * e))
        if c in 'fv': m = (a + b) / 2; h = max(.020, min(.05, (b - a) * .35)); e = np.clip(np.where(T < m - h, 1 - (m - h - T) / .06, np.where(T > m + h, 1 - (T - m - h) / .055, 1)), 0, 1); bite = np.maximum(bite, e * e * (3 - 2 * e))
        parts = SH[c] if isinstance(SH[c], tuple) else (SH[c],); L = b - a; amp = 1.
        if c in VOW:          # louder and stressed vowels open wider, quick little ones hardly open
            i0 = max(0, int(a * 200)); i1 = max(i0 + 3, int(b * 200)); e = float(np.max(lf[i0:i1])) if i0 < len(lf) else VL; amp = 1.10 * np.clip(1.02 + .16 * (e - VL), .55, 1.20) * (1.16 if s == 2 else 1.0 if s == 1 else .88) * np.clip(.72 + L * 2.6, .8, 1.12)
        for z, tg in enumerate(parts):
            x0, x1 = (a, b) if len(parts) == 1 else ((a, a + L * .55) if z == 0 else (a + L * .70, b)); mid = (x0 + x1) / 2; half = (x1 - x0) * (.30 if c in VOW else .22); x0, x1 = mid - half, mid + half
            for u, (e0, e1) in LEAD.items():
                d = np.where(T < x0, (x0 - T) / e0, np.where(T > x1, (T - x1) / e1, 0)); g = np.exp(-np.minimum(d, 6) ** 2 * .9) * pull(c, u); num[u] += g * tg.get(u, 0) * (amp if u == 'open' else 1); den[u] += g
        d = np.where(T < a, (a - T) / .10, np.where(T > b, (T - b) / .11, 0)); talk = np.maximum(talk, np.exp(-np.minimum(d, 6) ** 2))
    # a real silence rests the mouth
    C = {u: num[u] / den[u] for u in LEAD}; C['tip'] = np.clip(C['tip'], 0, 1); C['open'] *= (1 - shut) * (1 - .70 * bite); 
    for u in ('part', 'up'): C[u] *= (1 - shut)
    C['wide'] *= 1 - .35 * shut; C['purse'] *= 1 - .55 * shut; C['out'] *= 1 - shut; C['purse'] *= 1 - .4 * bite; C['out'] *= 1 - .6 * bite; C['press'] = .55 * shut; C['bite'] = bite; C['talk'] = talk
    k3 = np.array([.06, .88, .06]); M = np.stack([np.convolve(np.pad(C[u], 1, 'edge'), k3, 'valid') for u in CH], 1); f = np.minimum(1, np.minimum(np.arange(len(T)) / 6, np.arange(len(T))[::-1] / 6))[:, None]; M = M * f; return T, M, p, k
def track(lines):
    """lines: [dict(phones, take, heard, sr)] in show order -> (the "mouth" part of day.json, first frame of each line, notes)"""
    pre = []
    for l in lines:
        h, x = mono24(l['heard'], l['sr']), np.asarray(l['take'], 'f4'); late, like = fit(x, h); P = l['phones']; again = drift(x, h) > .012 or like < .5
        P = lineup(P, x, h) if again else [[a + late, b + late, c] for a, b, c in P]; pre.append((bands(h), P, late, like, again))
    VL = float(np.percentile(np.concatenate([p[0][1] for p in pre]), 90)); out, at, n, pins, heard = [], [], 0, 0, []
    for F, P, *_ in pre: T, M, p, k = curves(F, P, VL); out.append(M); at.append(n); n += len(M); pins += k; heard.append(p)
    A = np.concatenate(out); B = np.clip(np.round(A / np.array([TOP.get(c, 1.) for c in CH]) * 255), 0, 255).astype('u1')
    if not np.isfinite(A).all() or A[:, 0].max() < .1: raise ValueError('the mouth came out flat or broken')
    return dict(fps=FPS, pre=PRE, post=POST, n=n, ch=[[c, TOP.get(c, 1.)] for c in CH], data=base64.b64encode(B.T.tobytes()).decode()), at, dict(pins=pins, again=[i for i, p in enumerate(pre) if p[4]], late=[p[2] for p in pre], like=[p[3] for p in pre], heard=heard, M=out)
