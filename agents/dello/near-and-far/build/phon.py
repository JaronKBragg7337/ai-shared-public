"""The true timing of every sound, taken from the voice maker itself (not guessed inside each word).
   python phon.py <date>   reads show/<date>.json + out/<date>/lines; writes out/<date>/phon.json: per line [[start, end, sound], ...] in seconds of that line's sound file"""
import sys, os, json, re, numpy as np, soundfile as sf
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); day = sys.argv[1]; show = json.load(open('%s/show/%s.json' % (ROOT, day), encoding='utf8')); O = '%s/out/%s' % (ROOT, day)
from kokoro import KPipeline
VOICE = dict(nora=('af_heart', 1.0), miles=('am_michael', 1.02)); SAY = json.load(open(ROOT + '/build/say.json', encoding='utf8'))
def fix(t):
    for w, p in SAY.items(): t = re.sub(r'(?<![\w\]])%s(?!\w)' % re.escape(w), '[%s](/%s/)' % (w, p), t)
    return t
kp = KPipeline(lang_code='a', repo_id='hexgrad/Kokoro-82M'); out = []; n = 0; off_by = []; moved = []; import librosa
for s in show['segments']:
    for l in s['lines']:
        v, sp = VOICE[l['who']]; P, snd, off = [], [], 0.
        for r in kp(fix(l['text']), voice=v, speed=sp):
            d = r.output.pred_dur.cpu().numpy(); a = r.audio.cpu().numpy(); ph = [c for c in r.phonemes if kp.model.vocab.get(c) is not None]; assert len(d) == len(ph) + 2, (len(d), len(ph)); u = len(a) / 24000 / d.sum(); e = np.cumsum(d) * u
            for i, c in enumerate(ph): P.append([off + e[i], off + e[i + 1], c])
            snd.append(a); off += len(a) / 24000
        a = np.concatenate(snd).astype('f4'); lo = np.abs(a) > .012; first, last = np.argmax(lo), len(a) - np.argmax(lo[::-1]); c0 = max(0, first - 720); c1 = min(len(a), last + 2400); sh = c0 / 24000
        w, sr = sf.read('%s/lines/%03d.wav' % (O, n)); b = a[c0:c1]; m = min(len(w), len(b)) - 500; off_by.append((abs(len(w) - (c1 - c0)), float(np.corrcoef(w[300:m], b[300:m])[0, 1])))
        P = [[x - sh, y - sh, c] for x, y, c in P]
        if off_by[-1][1] < .95 or off_by[-1][0] > 4:          # the second take came out a little different: line it up with the one people hear
            f = lambda z: librosa.feature.mfcc(y=np.pad(z, (0, 2400)), sr=24000, n_mfcc=16, hop_length=120, n_fft=600, n_mels=48); A, B = f(b), f(w.astype('f4')); A = (A - A.mean(1, keepdims=True)) / A.std(1, keepdims=True); B = (B - B.mean(1, keepdims=True)) / B.std(1, keepdims=True); _, wp = librosa.sequence.dtw(A, B, metric='euclidean', global_constraints=True, band_rad=.06); wp = wp[::-1]; k = np.unique(wp[:, 0]); m_ = np.array([wp[wp[:, 0] == i, 1].mean() for i in k]); g = lambda t: float(np.interp(t * 200, k, m_)) / 200; moved.append((n, round(max(abs(g(x) - x) for x, y, c in P) * 1000))); P = [[g(x) if x > 0 else x, g(y), c] for x, y, c in P]
        out.append([[round(x, 3), round(y, 3), c] for x, y, c in P]); n += 1
json.dump(out, open(O + '/phon.json', 'w', encoding='utf8'), ensure_ascii=False); q = np.array(off_by); print(n, 'lines; length differs by at most', q[:, 0].max(), 'samples; same sound (1 = identical), lowest', q[:, 1].min().round(4))
print('lined up again (line, most it moved in ms):', moved)
