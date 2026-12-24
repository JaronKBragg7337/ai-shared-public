# How well do the sound file and the timeline agree?  python syncmeter.py <date>
import json, sys, os, subprocess, wave, numpy as np
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); D = sys.argv[1]; S = R + '/site/news/near-and-far/shows/' + D
d = json.load(open(S + '/day.json', encoding='utf8')); a = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', S + '/show.m4a', '-ac', '1', '-ar', '24000', '-f', 's16le', '-'], capture_output=True).stdout, '<i2').astype('f4') / 32768
print('sound %.3f s, timeline %.3f s' % (len(a) / 24000, d['length'])); off = []
for l in d['lines']:
    w = wave.open(R + '/out/%s/lines/%03d.wav' % (D, l['n'])); x = np.frombuffer(w.readframes(w.getnframes()), '<i2').astype('f4') / 32768; i = int(l['at'] * 24000); m = 4800; seg = a[max(0, i - m):i + len(x) + m]
    n = 1 << int(np.ceil(np.log2(len(seg) + len(x)))); c = np.fft.irfft(np.fft.rfft(seg, n) * np.conj(np.fft.rfft(x, n)), n); k = int(np.argmax(c[:2 * m])); off.append((k - m) / 24)
off = np.array(off); print('each line sits %.1f ms from where the timeline says (from %.1f to %.1f)' % (np.median(off), off.min(), off.max()))
