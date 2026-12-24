# out/day/day.json with the new mouth (for tuning; the real one is made by night/day.py)
import json, numpy as np, soundfile as sf, sys; D = sys.argv[1]; P = json.load(open(D + '/plan.json', encoding='utf8')); d = json.load(open('out/day-before/day.json', encoding='utf8')); m = json.load(open('out/mouth.json')); at = m.pop('at'); f = list(at); E, sr = sf.read(D + '/episode.wav', dtype='f4', always_2d=True); E = E.mean(1); off = []
import librosa
for l, q in zip(P['lines'], d['lines']):
    if l['file'] not in at: continue
    w, r = sf.read(D + '/' + l['file'], dtype='f4', always_2d=True); w = w.mean(1); assert r == sr; n = min(len(w), 2 * sr); s0 = int(l['start'] / P['fps'] * sr); pad = int(.05 * sr); a = E[max(0, s0 - pad):s0 + n + pad]; N = 1 << int(np.ceil(np.log2(len(a) + n))); c = np.fft.irfft(np.fft.rfft(a, N) * np.conj(np.fft.rfft(w[:n], N)), N)[:2 * pad + 1]; o = (int(np.argmax(c)) - min(pad, s0)) / sr; off.append(o * 1000); i = f.index(l['file']); q['mo'] = [at[l['file']], (at[f[i + 1]] if i + 1 < len(f) else m['n']) - at[l['file']], round(l['start'] / P['fps'] + o, 4)]
d['mouth'] = m; json.dump(d, open('out/day/day.json', 'w', encoding='utf8'), ensure_ascii=False, separators=(',', ':')); print('line starts are off by', round(min(off), 1), 'to', round(max(off), 1), 'ms; day.json', len(open('out/day/day.json', 'rb').read()) // 1024, 'KB')
