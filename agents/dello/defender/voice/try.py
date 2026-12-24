import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from cast import *; import librosa, soundfile as sf, time
from kokoro import KPipeline; kp = KPipeline(lang_code='a', repo_id='hexgrad/Kokoro-82M'); from faster_whisper import WhisperModel; W = WhisperModel('base.en', device='cpu', compute_type='int8'); O = os.path.dirname(os.path.abspath(__file__)) + '/../out/try'; os.makedirs(O, exist_ok=True)
T = 'The streetlight by the shop was out, and nobody told the jury about the missing jacket.'; F = {}; print(kp.model.device)
import re; nm = lambda t: re.sub(r'[^a-z ]', '', t.lower()).split()
def wer(a, b):
    a, b = nm(a), nm(b); d = np.arange(len(b) + 1)
    for i, x in enumerate(a): 
        p = d.copy(); d[0] = i + 1
        for j, y in enumerate(b): d[j + 1] = min(p[j + 1] + 1, d[j] + 1, p[j] + (x != y))
    return d[-1]
for w in CAST:
    s, th, sp = style(w); t0 = time.time(); a = np.concatenate([r.audio.cpu().numpy() for r in kp(T, voice=s, speed=sp / th)]); 
    if abs(th - 1) > .001: a = librosa.resample(a, orig_sr=int(24000 * th), target_sr=24000)
    sf.write(f'{O}/{w}.wav', a, 24000); f0 = librosa.yin(a, fmin=60, fmax=400, sr=24000); rm = librosa.feature.rms(y=a)[0]; n = min(len(f0), len(rm)); p = np.median(f0[:n][rm[:n] > rm.max() * .2]); m = librosa.feature.mfcc(y=a, sr=24000, n_mfcc=20)[1:].mean(1); c = librosa.feature.spectral_centroid(y=a, sr=24000).mean(); F[w] = (p, m)
    h = ' '.join(x.text for x in W.transcribe(librosa.resample(a, orig_sr=24000, target_sr=16000), beam_size=1)[0]); print(f'{w:11s} pitch {p:4.0f} bright {c:5.0f} len {len(a)/24000:.2f} peak {abs(a).max():.2f} wrong words {wer(T, h)}  {time.time()-t0:.1f}s', '' if wer(T, h) == 0 else h)
K = list(F); d = lambda a, b: np.hypot(np.linalg.norm(F[a][1] - F[b][1]) / 12, abs(np.log2(F[a][0] / F[b][0])) * 6); P = sorted((d(a, b), a, b) for i, a in enumerate(K) for b in K[i + 1:]); print('closest pairs:', [(round(float(x), 2), a, b) for x, a, b in P[:12]])
