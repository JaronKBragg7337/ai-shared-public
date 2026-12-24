import sys, json, numpy as np, soundfile as sf, time; sys.path.insert(0, 'night'); import mouth as Z; D = sys.argv[1]; T = json.load(open('out/takes.json', encoding='utf8')); S = np.load('out/takes.npz'); t0 = time.time(); L = []
for f in T: w, sr = sf.read(D + '/' + f, dtype='f4'); L.append(dict(phones=T[f], take=S[f], heard=w, sr=sr))
m, at, N = Z.track(L); print('%.1f s; %d frames, %d KB as text; pinned %d; lined up again %s; late %s ms; alike lowest %.3f' % (time.time() - t0, m['n'], len(m['data']) // 1024, N['pins'], [list(T)[i] for i in N['again']], sorted({round(x * 1000) for x in N['late']}), min(N['like'])))
json.dump(dict(m, at=dict(zip(T, at))), open('out/mouth.json', 'w')); json.dump(dict(zip(T, N['heard'])), open('out/heard.json', 'w', encoding='utf8'), ensure_ascii=False); np.savez('out/M.npz', **dict(zip(T, N['M'])))
# is LATE right for Joe too? how far each p/b dip and each hiss is from its stated middle, before pinning
for kind, cs in (('lips shut', 'pb'), ('hiss', 'sʃzʧ')):
    r = []
    for f, l, late, again in zip(T, L, N['late'], [i in N['again'] for i in range(len(T))]):
        if again: continue
        hf, lf, mf, dur = Z.bands(Z.mono24(l['heard'], l['sr'])); s = lf if kind == 'lips shut' else lf - hf
        for a, b, c in l['phones']:
            if c not in cs: continue
            t = (a + b) / 2 + late; i = int(round(t * 200)); a0 = max(0, i - 28); y = s[a0:i + 29]
            if len(y) < 40: continue
            j = int(np.argmin(y + .0008 * (np.arange(a0, a0 + len(y)) - i) ** 2)); d = np.median(s[max(0, a0 - 10):i + 38]) - y[j]
            if d > 1.5: r.append(((a0 + j) / 200 - t) * 1000)
    print(kind, len(r), 'heard, middle %+.0f ms from the voice maker, half within %.0f ms' % (np.median(r), np.median(np.abs(np.array(r) - np.median(r)))))
print('alike', [round(x, 2) for x in N['like']][:12]); print('drift ms', [round(Z.drift(np.asarray(l['take'], 'f4'), Z.mono24(l['heard'], l['sr'])) * 1000) for l in L])
i = list(T).index('21_03_joe.wav') if '21_03_joe.wav' in T else 0
for k in (2, i):          # how far the re-lining would move a line that is already right, and the odd one
    x, h = np.asarray(L[k]['take'], 'f4'), Z.mono24(L[k]['heard'], L[k]['sr']); q = Z.lineup(L[k]['phones'], x, h); e = np.array([(a[0] - b[0] - N['late'][k]) * 1000 for a, b in zip(q, L[k]['phones'])]); print(list(T)[k], 're-lining moves sounds by', np.round(np.percentile(e, [0, 10, 50, 90, 100])))
