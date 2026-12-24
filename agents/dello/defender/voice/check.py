import sys, os, json, re, hashlib, numpy as np, librosa, time; HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); from cast import CAST; from faster_whisper import WhisperModel; W = WhisperModel('small.en', device='cuda', compute_type='int8'); L = json.load(open(HERE + '/../out/lines.json', encoding='utf8')); sig = {w: hashlib.md5(repr(c).encode()).hexdigest()[:6] for w, c in CAST.items()}; nm = lambda t: re.sub(r'[^a-z ]', '', re.sub(r'-', ' ', t.lower())).split(); bad = []; T0 = time.time()
for l in L:
    a = np.load(f"{HERE}/../out/voice/{l['id']}_{sig[l['who']]}.npz")['a'].astype('f4') / 32767; h = ' '.join(s.text for s in W.transcribe(librosa.resample(np.pad(a, (4000, 8000)), orig_sr=24000, target_sr=16000), beam_size=1, condition_on_previous_text=False)[0]); x, y = nm(l['t']), nm(h); d = np.arange(len(y) + 1)
    for i, p in enumerate(x):
        q = d.copy(); d[0] = i + 1
        for j, r in enumerate(y): d[j + 1] = min(q[j + 1] + 1, d[j] + 1, q[j] + (p != r))
    if d[-1] / max(3, len(x)) > .25: bad.append((round(float(d[-1] / max(3, len(x))), 2), l['who'], l['t'], h.strip()))
print(len(L), 'checked', len(bad), 'odd', round(time.time() - T0), 's'); json.dump(sorted(bad, reverse=True), open(HERE + '/../out/odd.json', 'w', encoding='utf8'), ensure_ascii=False, indent=0)
