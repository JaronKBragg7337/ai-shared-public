"""Every line in out/lines.json, spoken -> out/voice/<id>.npz (sound and the time of every sound).  Stops after N seconds and carries on next time.   python make.py [seconds]"""
import sys, os, json, time, hashlib; HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); from cast import *; import librosa
O = HERE + '/../out/voice'; os.makedirs(O, exist_ok=True); L = json.load(open(HERE + '/../out/lines.json', encoding='utf8')); sig = {w: hashlib.md5(repr(c).encode()).hexdigest()[:6] for w, c in CAST.items()}; miss = [l for l in L if not os.path.exists(f"{O}/{l['id']}_{sig[l['who']]}.npz")]; T0, lim = time.time(), float(sys.argv[1]) if len(sys.argv) > 1 else 200
if not miss: print('all', len(L), 'there'); sys.exit(0)
from kokoro import KPipeline; kp = KPipeline(lang_code='a', repo_id='hexgrad/Kokoro-82M'); voc = kp.model.vocab; import re
SAY = [(r'\bVoss\b', '[Voss](/vˈɔs/)'), (r'\bOkoro\b', '[Okoro](/əkˈɔɹO/)'), (r'\bPruitt\b', '[Pruitt](/pɹˈuɪt/)'), (r'\bEli\b', '[Eli](/ˈilI/)'), (r'\bE\.N\.', '[E N](/ˌi ˈɛn/).'), (r'10/17', 'ten seventeen'), (r'\bMarian\b', '[Marian](/mˈɛɹiən/)'), (r'\$640', 'six hundred and forty dollars'), (r'\$8,000', 'eight thousand dollars'), (r'\b2:11, 2:16 and 2:19\b', 'two eleven, two sixteen and two nineteen'), (r'\b2:14\b', 'two fourteen'), (r'\bNovember 2 to 12\b', 'November second to twelfth'), (r'\bOctober 20\b', 'October twentieth'), (r'\bOctober 17\b', 'October seventeenth'), (r'\bNovember 10\b', 'November tenth'), (r'\bSeptember 30\b', 'September thirtieth'), (r'…', ', ')]
n = 0
for l in miss:
    if time.time() - T0 > lim: break
    s, th, sp = style(l['who']); t = l['t']
    for a, b in SAY: t = re.sub(a, b, t)
    snd, P, off = [], [], 0.
    for r in kp(t, voice=s, speed=sp / th, split_pattern=None):
        a = r.audio.cpu().numpy(); d = r.output.pred_dur.cpu().numpy(); ph = [c for c in r.phonemes if voc.get(c) is not None]; e = np.cumsum(d) * (len(a) / 24000 / d.sum()); assert len(d) == len(ph) + 2, l; P += [[off + e[i], off + e[i + 1], c] for i, c in enumerate(ph)]; snd.append(a); off += len(a) / 24000
    a = np.concatenate(snd); P = [[x / th, y / th, c] for x, y, c in P]; a = librosa.resample(a, orig_sr=int(24000 * th), target_sr=24000) if abs(th - 1) > .001 else a
    lo = np.abs(a) > .012; f, z = np.argmax(lo), len(a) - np.argmax(lo[::-1]); c0, c1 = max(0, f - 700), min(len(a), z + 2000); a = a[c0:c1].astype('f4'); sh = c0 / 24000; k = min(240, len(a) // 4); a[:k] *= np.linspace(0, 1, k); a[-k:] *= np.linspace(1, 0, k)
    e = np.sqrt(np.add.reduceat(a[:len(a) // 480 * 480] ** 2, np.arange(0, len(a) // 480 * 480, 480)) / 480); loud = np.sqrt((e[e > e.max() * .2] ** 2).mean()); a = a * min(.105 / loud, .95 / abs(a).max())
    np.savez(f"{O}/{l['id']}_{sig[l['who']]}.npz", a=(a * 32767).astype('i2'), p=np.array([[x - sh, y - sh] for x, y, _ in P], 'f4'), c=np.array([ord(c) for _, _, c in P], 'i4')); n += 1
print(n, 'made,', len(miss) - n, 'to go,', round(time.time() - T0), 's')
