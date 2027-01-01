"""The film's sound, made here from plain math: a felt piano playing Auld Lang Syne (traditional), small paper and street sounds, and the narrator on top.
   python music.py (with the necklace-voices python)   -> out/mix.wav + out/mix.m4a"""
import json, os, subprocess, wave, numpy as np, scipy.signal as sg
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); SR = 48000; V = json.load(open(R + '/out/voice.json', encoding='utf8')); L = V['lines']; N = int(V['length'] * SR); rng = np.random.default_rng(26); mus = np.zeros((N, 2)); fx = np.zeros((N, 2)); F = lambda m: 440 * 2 ** ((m - 69) / 12)
def put(B, a, t, g=1., pan=0.):
    i = int(t * SR); a = a[max(0, -i):]; i = max(0, i); n = min(len(a), N - i)
    if n > 0: B[i:i + n, 0] += a[:n] * g * np.cos((pan + 1) * np.pi / 4) * 1.41; B[i:i + n, 1] += a[:n] * g * np.sin((pan + 1) * np.pi / 4) * 1.41
def piano(m, d=2.6, v=1.):          # felt on a string: soft start, the high parts fade first, two strings a hair apart
    t = np.arange(int(d * SR)) / SR; f = F(m); a = np.zeros(len(t)); B_ = .00025
    for k in range(1, 11):
        fk = f * k * np.sqrt(1 + B_ * k * k)
        if fk > 9000: break
        g = np.exp(-(k - 1) * (1.05 - .35 * v)) * (1 + .3 * (k == 2)); a += g * (np.sin(2 * np.pi * fk * t) + .7 * np.sin(2 * np.pi * fk * 1.0007 * t + .4)) * np.exp(-t * (.75 + .42 * k) * (f / 262) ** .45)
    k_ = rng.normal(0, 1, int(.03 * SR)); k_ = sg.lfilter(*sg.butter(2, 900, 'lp', fs=SR), k_) * np.exp(-np.arange(len(k_)) / SR * 160); a[:len(k_)] += k_ * .35; return a * np.minimum(1, t / .006) * np.minimum(1, (d - t) / .25) * .5 * v
def pad(ms, d, at=1.4, rel=1.8):
    t = np.arange(int(d * SR)) / SR; a = 0
    for m in ms:
        for q in (-.09, .0, .10): p = rng.uniform(0, 6.28); a = a + sum(np.sin(2 * np.pi * F(m + q) * k * t + p * k) / k ** 2.0 for k in (1, 2, 3, 4, 5))
    return a * np.minimum(1, t / at) * np.minimum(1, np.maximum(0, (d - t) / rel)) / len(ms) / 3
def bell(m, d=2.2): t = np.arange(int(d * SR)) / SR; f = F(m); return (np.sin(2 * np.pi * f * t) + .5 * np.sin(2 * np.pi * f * 2.76 * t) * np.exp(-t * 6) + .22 * np.sin(2 * np.pi * f * 5.4 * t) * np.exp(-t * 11)) * np.exp(-t * 2.6) * np.minimum(1, t / .002)
S = {}
for l in L: S.setdefault(l['s'], l['at'] - .30)
end = V['length']
# Auld Lang Syne in F: (beats, note). One verse line = 4 bars of 4, with its pick-up
A1 = [(1, 60), (1.5, 65), (.5, 65), (1, 65), (1, 69), (1.5, 67), (.5, 65), (1, 67), (1, 69), (1.5, 65), (.5, 65), (1, 69), (1, 72), (3, 74)]
A2 = [(1, 74), (1.5, 72), (.5, 69), (1, 69), (1, 65), (1.5, 67), (.5, 65), (1, 67), (1, 69), (1.5, 65), (.5, 62), (1, 62), (1, 60), (3, 65)]
CH1 = [(41, 57, 60, 65), (48, 55, 60, 64), (41, 57, 60, 65), (46, 58, 62, 65)]; CH2 = [(41, 57, 60, 65), (48, 55, 60, 64), (50, 57, 62, 65), (41, 57, 60, 65)]
def tune(M, C, t0, b, g=1., arp=True, high=False, tr=0):
    """t0 = where bar one falls; the pick-up note comes a beat before it"""
    t = t0 - b
    for d, m in M: put(mus, piano(m + tr, d * b + 1.8, .85), t + rng.normal(0, .006), .30 * g, .10); high and put(mus, bell(m + 12 + tr), t, .030 * g, -.3); t += d * b
    for i, c in enumerate(C):
        T = t0 + i * 4 * b; put(mus, piano(c[0] + tr, 4 * b + 1, .7), T, .30 * g, -.15); put(mus, pad([x + tr for x in c[1:]], 4 * b + 1.6), T - .3, .085 * g)
        if arp: [put(mus, piano(m + tr, 1.9, .5), T + (k + 1) * b / 2 + rng.normal(0, .006), .13 * g, -.35 + .1 * k) for k, m in enumerate((c[1], c[2], c[3], c[2], c[1] + 12, c[3], c[2]))]
def bed(cs, t0, t1, g=1., step=2.0):          # quiet chords while a story is told
    t = t0; i = 0
    while t < t1 - .2: c = cs[i % len(cs)]; d = min(step, t1 - t); put(mus, pad(c[1:], d + 1.6, .9, 1.5), t - .1, .085 * g); put(mus, piano(c[0], d + 1.4, .6), t, .24 * g, -.1); [put(mus, piano(m, 1.8, .42), t + (k + 1) * step / 5 + rng.normal(0, .008), .11 * g, -.3 + .2 * k) for k, m in enumerate((c[1] + 12, c[3], c[2] + 12)) if t + (k + 1) * step / 5 < t1]; t += step; i += 1
b0 = (S['street'] - .15) / 7.6; tune(A1[:10], CH1[:2], b0 * 1.35, b0, .95, True, True)
bed([(41, 57, 60, 65), (46, 58, 62, 65), (50, 57, 62, 65), (48, 55, 60, 64)], S['street'], S['burn'], 1., (S['burn'] - S['street']) / 6)
bed([(38, 53, 57, 62), (43, 55, 58, 62)], S['burn'], S['grow'], 1., (S['grow'] - S['burn']) / 2)
bed([(41, 57, 60, 65), (48, 55, 60, 64), (46, 58, 62, 65), (41, 57, 60, 65), (48, 60, 64, 67)], S['grow'], S['lights'] - .5, 1.05, (S['lights'] - S['grow'] - .5) / 5)
g0 = next(l['at'] + w[0] for l in L for w in l['words'] if w[2] == 'Giant'); up = [53, 57, 60, 65, 69, 72, 77, 81, 84]; [put(mus, piano(m, 2.6, .6), g0 + .9 + i * (S['lights'] - g0 - 2.1) / 9, .16 + .012 * i, -.4 + .1 * i) for i, m in enumerate(up)]
cr = next(l['at'] + w[0] for l in L for w in l['words'] if w[2] == 'crash'); [put(mus, bell(m, 1.5), S['lights'] + .1 + i * .24, .050, (-1) ** i * .4) for i, m in enumerate((77, 81, 84, 81, 77, 81)) if S['lights'] + .1 + i * .24 < cr + .1]
bed([(38, 53, 57, 62), (46, 53, 58, 62)], cr + .1, S['chase'], .85, (S['chase'] - cr - .1) / 3)
sp = .235; n = int((S['trap'] - S['chase']) / sp); [put(mus, piano([50, 57, 62, 57, 53, 57, 60, 57][i % 8] - (0 if i < 8 else 2), .8, .55), S['chase'] + i * sp, .17 if i % 4 else .24, -.2 + .4 * (i % 2)) for i in range(n)]; put(mus, pad((50, 57, 62), S['trap'] - S['chase'] + 1, .4), S['chase'], .08)
bed([(46, 58, 62, 65), (48, 58, 60, 64), (50, 57, 62, 65), (48, 58, 60, 64)], S['trap'], S['home'] - .15, 1., (S['home'] - S['trap'] - .15) / 4)
tune([(1, 60), (1, 65), (.5, 69), (1.5, 72)], [(41, 57, 60, 65)], S['home'] + .45, .42, 1.1, True, True)
q0 = S['square'] + .15; b1 = (end - 2.3 - q0) / 32.; tune(A1, CH1, q0 + b1, b1, .95, True, True); tune(A2, CH2, q0 + 17 * b1, b1, 1.05, True, True); [put(mus, piano(m, 4.2, .75), q0 + 31 * b1 + .5 + i * .06, .20, -.3 + .15 * i) for i, m in enumerate((41, 53, 60, 65, 69, 77))]; print('Auld Lang Syne at %.0f beats a minute' % (60 / b1))
# ---- small sounds
def noise(d, lo, hi): a = rng.normal(0, 1, int(d * SR)); return sg.sosfilt(sg.butter(2, (lo, hi), 'bp', fs=SR, output='sos'), a)
env = lambda d, a, r: np.minimum(1, np.arange(int(d * SR)) / SR / a) * np.exp(-np.maximum(0, np.arange(int(d * SR)) / SR - a) * r)
pop_ = lambda m=72: (lambda t: np.sin(2 * np.pi * (F(m) * t + 26 * (1 - np.exp(-t * 60)) / 3)) * np.exp(-t * 26) * np.minimum(1, t / .002))(np.arange(int(.22 * SR)) / SR)
rustle = lambda d=.25: noise(d, 1800, 9000) * env(d, .03, 14) * (1 + .7 * np.repeat(rng.normal(0, 1, int(d * 90) + 1), int(SR / 90) + 1)[:int(d * SR)])
[put(fx, rustle(.3), .1 + .16 * i, .05, -.2 + .15 * i) for i in range(4)]; [put(fx, pop_(60 + 3 * i), .36 + .16 * i, .05) for i in range(4)]
gr = next(l['at'] + w[0] for l in L for w in l['words'] if w[2] == 'growing') - .05; [put(fx, pop_(m), gr + i * .17, .075, -.4 + .1 * i) for i, m in enumerate((65, 69, 72, 77, 74, 79, 81, 84))]
d = S['grow'] - S['burn']; fire = noise(d + .6, 120, 900) * .5; crk = np.zeros(len(fire)); 
for _ in range(46): i = rng.integers(0, len(fire) - 900); crk[i:i + 700] += rng.normal(0, 1, 700) * np.exp(-np.arange(700) / 90) * rng.uniform(.3, 1.2)
e = np.minimum(1, np.minimum(np.arange(len(fire)) / SR / .4, (len(fire) - np.arange(len(fire))) / SR / .6)); put(fx, (fire * .5 + crk) * e, S['burn'], .055)
d = S['chase'] - S['lost'] + S['trap'] - S['chase']; w_ = noise(d, 200, 700) * (1 + .5 * np.sin(np.arange(int(d * SR)) / SR * 1.7)); put(fx, w_ * np.minimum(1, np.minimum(np.arange(len(w_)) / SR / .8, (len(w_) - np.arange(len(w_))) / SR / .5)), S['lost'], .022)
cl = lambda: noise(.05, 500, 2600) * env(.05, .002, 90)
[put(fx, cl(), S['chase'] + i * .1, .05 + .03 * (i % 2), -.1) for i in range(int((S['trap'] - S['chase']) / .1))]          # paws
for wd, m in (('food', 67), ('clothes', 64)): t_ = next(l['at'] + w[0] for l in L for w in l['words'] if w[2].startswith(wd)); put(fx, pop_(m), t_ - .02, .08); put(fx, rustle(), t_, .06)
rt = next(l['at'] + w[0] for l in L for w in l['words'] if w[2] == 'right'); put(fx, bell(88, .5) * .5 + bell(95, .5) * .3, rt + 1.05, .10); put(fx, cl(), rt + 1.05, .3); [put(fx, bell(m, 1.4), S['home'] + .1 + i * .07, .04, .2) for i, m in enumerate((84, 89, 93, 96))]
d = end - S['square']; crowd = sum(noise(d, lo, hi) * g * (1 + .35 * np.interp(np.arange(int(d * SR)) / SR, np.linspace(0, d, int(d * 3)), rng.normal(0, 1, int(d * 3)))) for lo, hi, g in ((300, 700, 1), (700, 1500, .8), (1500, 3200, .35))); t = np.arange(len(crowd)) / SR; up_ = .25 + .75 * np.exp(-((t - 1.9) / 1.5) ** 2) + .45 * (t > S['end'] - S['square'] + .3); yo = 1 - .85 * ((t > S['yours'] - S['square'] - .2) & (t < S['end'] - S['square'] + .1)); sm = np.ones(12000) / 12000; put(fx, crowd * np.convolve(up_ * yo, sm, 'same') * np.minimum(1, np.minimum(t / .5, (d - t) / 1.6)), S['square'], .040)
[put(fx, rustle(.14), S['square'] + .6 + i * .11 + rng.uniform(0, .05), .022, rng.uniform(-.7, .7)) for i in range(int((end - S['square'] - 2) / .11))]
for l in L:
    if l['s'] == 'yours': [put(fx, noise(.12, 2200, 7000) * env(.12, .02, 18), l['at'] + w[0] - .04 + k * .07, .06, .1) for w in l['words'] for k in (0, 1)]          # the pencil
# ---- a small room, then the narrator
def room(B, wet, d=1.7): n = int(d * SR); ir = np.stack([sg.lfilter(*sg.butter(1, 5200, 'lp', fs=SR), rng.normal(0, 1, n)) for _ in 'lr'], 1) * np.exp(-np.arange(n) / SR * 4.2)[:, None]; W = np.stack([sg.fftconvolve(B[:, c], ir[:, c])[:N] for c in (0, 1)], 1); return B + W * wet / 28
mus = room(mus, .30); fx = room(fx, .16, 1.0); voice = np.zeros(N); hp = sg.butter(2, 78, 'hp', fs=SR, output='sos'); lev = []
for l in L:
    w = wave.open(R + '/out/lines/%02d.wav' % l['n']); a = np.frombuffer(w.readframes(w.getnframes()), '<i2').astype(float) / 32768; a = sg.sosfilt(hp, sg.resample_poly(a, 2, 1)); on = np.abs(a) > .02; r = np.sqrt((a[on] ** 2).mean()); lev.append(r); a = np.tanh(a / r * .125 * 1.15) / 1.15; i = int(l['at'] * SR); m = min(len(a), N - i); voice[i:i + m] += a[:m]
e = np.zeros(int(end * 100) + 2)
for l in L: e[int(l['at'] * 100) - 20:int((l['at'] + l['dur']) * 100) + 22] = 1
g = np.empty_like(e); c = 0.
for i, v in enumerate(e): c += (v - c) * (.10 if v > c else .030); g[i] = c
dk = np.interp(np.arange(N) / SR * 100, np.arange(len(g)), g)[:, None]; mus /= np.abs(mus).max(); fx *= 1.0
mix = voice[:, None] + mus * (1 - .62 * dk) * .36 + fx * (1 - .45 * dk) * 1.6; fade = np.minimum(1, (N - np.arange(N)) / SR / 1.2)[:, None]; mix = np.tanh(mix * fade * 1.1) * .9
w = wave.open(R + '/out/mix.wav', 'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((mix * 32000).astype('<i2').tobytes()); w.close()
subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', R + '/out/mix.wav', '-af', 'loudnorm=I=-15:TP=-1.5:LRA=9', '-ar', '48000', '-c:a', 'aac', '-b:a', '160k', R + '/out/mix.m4a'], check=True)
db = lambda x: 20 * np.log10(np.sqrt((x ** 2).mean()) + 1e-9); sp_ = dk[:, 0] > .8; print('while talking: voice %.1f dB, music %.1f, sounds %.1f | between lines: music %.1f, sounds %.1f | %.1f s' % (db(voice[sp_]), db((mus * (1 - .62 * dk) * .36)[sp_]), db((fx * (1 - .45 * dk))[sp_]), db((mus * .36)[dk[:, 0] < .2]), db(fx[dk[:, 0] < .2]), end))
