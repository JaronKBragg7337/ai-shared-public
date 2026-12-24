# Do the voice maker's timings match what is really heard?  Hiss (s, sh) should start and stop with s; a closed mouth (p b m) should be a dip in loudness.
import json, sys, os, numpy as np, wave; R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); D = sys.argv[1]; P = json.load(open(R + '/out/%s/phon.json' % D, encoding='utf8')); lag = {}
def feats(n):
    w = wave.open(R + '/out/%s/lines/%03d.wav' % (D, n)); x = np.frombuffer(w.readframes(w.getnframes()), '<i2').astype('f4') / 32768; h, W = 120, 480; x = np.pad(x, (W // 2, W)); F = np.stack([x[i:i + W] * np.hanning(W) for i in range(0, len(x) - W, h)]); S = np.abs(np.fft.rfft(F, 512)) ** 2; f = np.fft.rfftfreq(512, 1 / 24000); return np.log(S[:, f > 4000].sum(1) + 1e-5), np.log(S[:, (f > 100) & (f < 3500)].sum(1) + 1e-5)
def mean(sel, which, span=.15):
    acc = []
    for n, p in enumerate(P):
        hf, lf = FE[n]; s = hf - lf if which == 'hiss' else lf
        for a, b, c in p:
            if c in sel:
                i = int(round(a * 200)); k = int(span * 200); y = s[i - k:i + k + 1] if i - k >= 0 else []
                if len(y) == 2 * k + 1: acc.append(y)
    return np.mean(acc, 0), len(acc)
FE = [feats(n) for n in range(len(P))]
for name, sel, w in (('hiss sounds s ʃ z ʧ', 'sʃzʧ', 'hiss'), ('closed lips p b', 'pb', 'loud'), ('m', 'm', 'loud'), ('closed t k d g', 'tkdg', 'loud')):
    m, k = mean(sel, w); print(name, k, 'from -150 to +150 ms around the stated start:', ' '.join('%.1f' % v for v in m[::3]))
