# writes night/mouth.py from the school show's lips.py: same sounds, same pulls, Joe's own face and voice
import re; s = open('../near-and-far/build/lips.py', encoding='utf8').read()
sh = s[s.index('SH = {'):s.index('VOW = set')]; tail = s[s.index('VOW = set'):s.index('LEAD = dict')]; lead = s[s.index('LEAD = dict'):s.index('def sound(n)')]
head = '''"""Joe's mouth, from the sound itself (12/23/2026, Dello; the same way the Near and Far anchors talk). Used by day.py.
   1. the voice maker's own time for every sound (not guessed inside each word), moved to where the ear hears it in the voice
      file people get: shut lips on the dips, hiss on the hiss
   2. each sound pulls on the jaw, the lip shape and the tongue with its own strength and its own head start
   3. p b m always shut the lips, f v always bring the lower lip to the teeth
   track(lines) -> what goes in day.json as "mouth": 50 a second, one byte per part of the face, plus where each line starts."""
import base64, numpy as np
CH = ['open', 'wide', 'purse', 'out', 'part', 'up', 'press', 'bite', 'tip', 'talk']; TOP = dict(open=.6, talk=1., press=1., bite=1., tip=1.); FPS, PRE, POST = 50, .30, .36
LATE = .075          # the voice maker's times come this much after the sound (measured on lips shutting and on s)
v = lambda **k: k
'''
body = '''def mono24(x, sr):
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
'''
snap = s[s.index('def snap(n, p)'):s.index('def curves(')].replace('def snap(n, p):', 'def snap(F, p):').replace('hf, lf, mf, dur = FE[n]; ', 'hf, lf, mf, dur = F; ')
cur = s[s.index('def curves('):s.index("if __name__ ==")]
cur = cur.replace("C['press'] = .45 * shut", "C['press'] = .55 * shut").replace('def curves(n, who, full=False):', 'def curves(F, P, VL):          # one line: F = bands of the heard voice, P = [[from, to, sound]...] in seconds of that file, VL = how loud he gets').replace('hf, lf, mf, dur = FE[n]; raw = [[a - .075, b - .075, c] for a, b, c in P[n]]', 'hf, lf, mf, dur = F; raw = [[a - LATE, b - LATE, c] for a, b, c in P]').replace('q, k = snap(n, ', 'q, k = snap(F, ').replace('VL[who]', 'VL').replace('return (T, M, p, k) if full else M', 'return T, M, p, k')
end = '''def track(lines):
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
'''
import os; os.makedirs('night', exist_ok=True); open('night/mouth.py', 'w', encoding='utf8', newline='\n').write(head + sh + tail + lead + body + snap + cur + end)
