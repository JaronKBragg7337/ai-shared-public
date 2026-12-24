# Is the sound people hear where the timing file says? line voices vs episode.wav vs voices.m4a, by matching the waves.   python offsets.py <NewsAudio day> <day folder>
import sys, json, subprocess, numpy as np
D, F = sys.argv[1:3]; P = json.load(open(D + '/plan.json', encoding='utf8'))
rd = lambda f: np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', f, '-ac', '1', '-ar', '24000', '-f', 'f32le', '-'], capture_output=True).stdout, 'f4')
E, V = rd(D + '/episode.wav'), rd(F + '/voices.m4a'); print('lengths', len(E) / 24000, len(V) / 24000)
def off(a, b):          # how many ms later b is than a
    n = 1 << int(np.ceil(np.log2(len(a) + len(b)))); c = np.fft.irfft(np.conj(np.fft.rfft(a, n)) * np.fft.rfft(b, n), n); k = int(np.argmax(c)); k = k - n if k > n / 2 else k; return k / 24, c[k] / (np.linalg.norm(a) * np.linalg.norm(b) + 1e-9)
r = [];
for l in P['lines'][::7]:
    s = int(l['start'] / P['fps'] * 24000); w = rd(D + '/' + l['file'])[:48000]; a = E[s:s + 48000]; b = V[s:s + 48000]; x, y = off(w, a), off(a, b); r.append((l['who'], round(x[0], 1), round(x[1], 2), round(y[0], 1), round(y[1], 2)))
print('who, line voice -> soundtrack ms (match), soundtrack -> phone file ms (match)'); [print(*q) for q in r]
