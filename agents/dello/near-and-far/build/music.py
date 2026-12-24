# The show's own music, made here from plain math (no samples), and the final mix.   python music.py 2026-12-23
#   a warm plucked theme for the walk down the hall, a small three-note turn between stories, and an ending
import json, os, sys, subprocess, numpy as np, wave
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); D = sys.argv[1]; SR = 44100; P = R + '/site/news/near-and-far/shows/%s/' % D; day = json.load(open(P + 'day.json', encoding='utf8')); N = int(day['length'] * SR) + SR // 4; rng = np.random.default_rng(12); mus = np.zeros((N + SR * 6, 2), 'f4')
F = lambda m: 440 * 2 ** ((m - 69) / 12)
def put(a, t, g=1., pan=0.): i = int(t * SR); n = min(len(a), len(mus) - i); l, r = np.cos((pan + 1) * np.pi / 4), np.sin((pan + 1) * np.pi / 4); mus[i:i + n, 0] += a[:n] * g * l * 1.41; mus[i:i + n, 1] += a[:n] * g * r * 1.41
def pluck(m, d=1.6, bright=.5):          # a soft felt-piano / kalimba sort of note
    t = np.arange(int(d * SR)) / SR; f = F(m); a = sum(np.sin(2 * np.pi * f * k * t * (1 + .0004 * k * k)) * g * np.exp(-t * (1.9 + 1.5 * k) * (f / 330) ** .35) for k, g in ((1, 1.), (2, .34 * bright), (3, .20 * bright), (4, .07 * bright))); a += .10 * np.sin(2 * np.pi * f * 6.2 * t) * np.exp(-t * 38) * bright; e = np.minimum(1, t / .004) * np.minimum(1, (d - t) / .08); return a * e
def pad(ms, d, at=.9, rel=1.2):
    t = np.arange(int(d * SR)) / SR; a = 0
    for m in ms:
        for q in (-.10, .0, .11): f = F(m + q); ph = rng.uniform(0, 6.28); a = a + sum(np.sin(2 * np.pi * f * k * t + ph * k) / k ** 2.1 for k in (1, 2, 3, 4))
    e = np.minimum(1, t / at) * np.minimum(1, np.maximum(0, (d - t) / rel)); return a * e / len(ms) / 3
def bass(m, d): t = np.arange(int(d * SR)) / SR; f = F(m); return (np.sin(2 * np.pi * f * t) + .28 * np.sin(4 * np.pi * f * t)) * np.minimum(1, t / .015) * np.exp(-t * 1.3) * np.minimum(1, (d - t) / .06)
def shaker(d=.09): n = int(d * SR); a = rng.normal(0, 1, n); a = np.diff(a, prepend=0); a = np.diff(a, prepend=0); return a / 4 * np.exp(-np.arange(n) / SR * 46) * np.minimum(1, np.arange(n) / SR / .012)
def kick(): t = np.arange(int(.28 * SR)) / SR; return np.sin(2 * np.pi * (52 * t + 9 * (1 - np.exp(-t * 34)))) * np.exp(-t * 13)
B = 60 / 104          # one beat
def theme(t0, bars, chords, tune, g=1., drums=2):
    for b in range(bars):
        c = chords[b % len(chords)]; T = t0 + b * 4 * B; put(pad([c[0] + 12, *c[1:]], 4 * B + .9, .35, .9), T, .070 * g); put(bass(c[0], 1.7 * B), T, .20 * g); put(bass(c[0] + (7 if b % 2 else 0), 1.2 * B), T + 2.5 * B, .15 * g)
        arp = [c[1], c[2], c[3], c[2] + 12, c[3], c[2], c[1] + 12, c[3]]
        for i, m in enumerate(arp): put(pluck(m + 12, 1.3, .45), T + i * B / 2 + rng.normal(0, .003), .060 * g * (1.15 if i % 4 == 0 else .85), -.45 + .13 * i)
        if b >= drums:
            for i in range(8): put(shaker(), T + i * B / 2 + (.012 if i % 2 else 0), (.075 if i % 2 else .045) * g, .35)
            put(kick(), T, .20 * g); put(kick(), T + 2 * B, .16 * g)
        for at, m, d in tune[b % len(tune)]: put(pluck(m, d * B + .9, .85), T + at * B, .19 * g, .08); put(pluck(m + 12, d * B + .5, .3), T + at * B, .035 * g, -.2)
# F  -  Bb  -  Dm  -  C : bright, unhurried
CH = [(41, 57, 60, 65), (46, 58, 62, 65), (38, 57, 62, 65), (43, 58, 62, 67), (48, 55, 60, 64)]
TU = [[(0, 72, 1), (1, 77, 1), (2, 81, 1.5), (3.5, 79, .5)], [(0, 77, 1.5), (1.5, 74, .5), (2, 77, 2)], [(0, 76, 1), (1, 77, 1), (2, 81, 1.5), (3.5, 82, .5)], [(0, 84, 1.5), (1.5, 82, .5), (2, 79, 2)], [(0, 81, .5), (.5, 79, .5), (1, 76, 3)]]
intro = day['talk'][0]; theme(.10, 5, CH, TU, 1.0, 1); end0 = .10 + 20 * B; put(pad([53, 57, 60, 65], 3.2, .3, 2.2), end0, .07); [put(pluck(m, 2.4, .7), end0 + i * .07, .13, -.3 + .2 * i) for i, m in enumerate((65, 69, 72, 77))]; put(bass(41, 1.8), end0, .18)
ST = [((72, 77, 81), (53, 60, 65, 69)), ((74, 77, 82), (46, 58, 65, 70)), ((76, 79, 84), (48, 60, 64, 67)), ((74, 81, 77), (50, 57, 62, 65))]
for s in day['stings']:
    n, c = ST[s['k'] % 4]; [put(pluck(m, 1.9, .8), s['at'] + .05 + i * .15, .17, -.2 + .2 * i) for i, m in enumerate(n)]; put(pad([m + (12 if m < 50 else 0) for m in c], 2.9, .15, 1.9), s['at'], .062); put(bass(c[0] if c[0] < 50 else c[0] - 12, 1.3), s['at'] + .05, .13)
o0 = day['talk'][1] - .25; theme(o0, 3, [CH[1], CH[4], CH[0]], [[(1, 74, 1), (2, 77, 1), (3, 79, 1)], [(0, 81, 1.5), (1.5, 79, .5), (2, 76, 2)], [(0, 77, 4)]], .95, 0); e0 = o0 + 12 * B; [put(pluck(m, 3, .6), e0 + i * .09, .12, -.3 + .2 * i) for i, m in enumerate((65, 72, 77, 81))]; put(pad([53, 60, 65, 69], 3, .2, 2.4), e0, .07); put(bass(41, 2.2), e0, .16)
# a small room around it all
mus = mus[:N]; n = int(1.5 * SR); ir = np.stack([rng.normal(0, 1, n) for _ in 'lr'], 1) * np.exp(-np.arange(n) / SR * 4.4)[:, None]; k = 1 << int(np.ceil(np.log2(N + n))); wet = np.stack([np.fft.irfft(np.fft.rfft(mus[:, c], k) * np.fft.rfft(ir[:, c], k), k)[:N] for c in (0, 1)], 1); wet = wet - np.apply_along_axis(lambda a: np.convolve(a, np.ones(90) / 90, 'same'), 0, wet) * .5; mus += wet / np.abs(wet).max() * .10
def up(a): x = np.arange(int(len(a) * SR / 24000)) * 24000 / SR; return np.interp(x, np.arange(len(a)), a).astype('f4')
import scipy.signal as sg
voice = np.zeros(N, 'f4'); LV = {}
for l in day['lines']:
    w = wave.open(R + '/out/%s/lines/%03d.wav' % (D, l['n'])); a = np.frombuffer(w.readframes(w.getnframes()), '<i2').astype('f4') / 32768; a = sg.resample_poly(a, 147, 80); on = np.abs(a) > .02; LV.setdefault(l['who'], []).append(np.sqrt((a[on] ** 2).mean())); l['_a'] = a
LV = {k_: float(np.median(v)) for k_, v in LV.items()}; print('voice level', LV)
hp = sg.butter(2, 75, 'hp', fs=SR, output='sos')
for l in day['lines']: a = sg.sosfilt(hp, l['_a']) * (.115 / LV[l['who']]); a = np.tanh(a * 1.15) / 1.15; i = int(l['at'] * SR); m = min(len(a), N - i); voice[i:i + m] += a[:m].astype('f4')
# the music steps back whenever someone speaks
e = np.zeros(N // 441 + 1); 
for l in day['lines']: e[int(l['at'] * 100) - 22:int((l['at'] + l['dur']) * 100) + 25] = 1
g = np.empty_like(e); c = 0.
for i, v in enumerate(e): c += (v - c) * (.09 if v > c else .035); g[i] = c
duck = np.interp(np.arange(N) / 441, np.arange(len(g)), 1 - .80 * g); mix = voice[:, None] * 1.0 + mus * duck[:, None] * .92; pk = np.abs(mix).max(); mix = np.tanh(mix / max(pk, .9) * 1.05) * .93; o = R + '/out/%s/mix.wav' % D
w = wave.open(o, 'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((mix * 32000).astype('<i2').tobytes()); w.close()
subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', o, '-af', 'loudnorm=I=-16:TP=-1.5:LRA=9', '-ar', '44100', '-c:a', 'aac', '-b:a', '88k', '-movflags', '+faststart', P + 'show.m4a'], check=True); print('sound %.1f s, %.2f MB, peak before %.2f' % (N / SR, os.path.getsize(P + 'show.m4a') / 1e6, pk))
