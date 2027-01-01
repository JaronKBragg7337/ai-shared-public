"""The narrator, line by line, with word times. Run with the necklace-voices python.  python voice.py"""
import json, os, re, sys, numpy as np, soundfile as sf
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); S = json.load(open(R + '/script.json', encoding='utf8'))
from kokoro import KPipeline
SAY = json.load(open(R + '/../near-and-far/build/say.json', encoding='utf8')); SAY.update({'Stagg': 'stˈæɡ'})
kp = KPipeline(lang_code='a', repo_id='hexgrad/Kokoro-82M'); out = []
OLD = json.load(open(R + '/out/voice_before.json', encoding='utf8'))['lines'] if os.path.exists(R + '/out/voice_before.json') else None; V = sys.argv[1] if len(sys.argv) > 1 else S['voice']; t = 1.6
for n, l in enumerate(S['lines']):
    x = l['t']
    for w, p in SAY.items(): x = re.sub(r'(?<![\w\]])%s(?!\w)' % re.escape(w), '[%s](/%s/)' % (w, p), x)
    A, W, off, ph = [], [], 0., ''
    for bit in x.split(' | '):
      if A: A.append(np.zeros(int(.12 * 24000), 'f4')); off += int(.12 * 24000) / 24000          # a breath
      for r in kp(bit, voice=V, speed=S['speed']):
          a = r.audio.cpu().numpy(); ph += r.phonemes + ' '
          for w in r.tokens:
              if w.start_ts is not None and w.end_ts is not None and re.search(r'\w', w.text): W.append([off + w.start_ts, off + w.end_ts, w.text])
          A.append(a); off += len(a) / 24000
    a = np.concatenate(A).astype('f4'); lo = np.abs(a) > .012; f, z = np.argmax(lo), len(a) - np.argmax(lo[::-1]); c0, c1 = max(0, f - 720), min(len(a), z + 2400); a = a[c0:c1]; k = min(240, len(a) // 4)
    a[:k] *= np.linspace(0, 1, k); a[-k:] *= np.linspace(1, 0, k); sf.write('%s/out/lines/%02d.wav' % (R, n), a, 24000); d = len(a) / 24000
    out.append(dict(n=n, s=l['s'], t=l['t'].replace(' | ', ' '), at=round(t, 3), dur=round(d, 3), words=[[round(max(0, p - c0 / 24000), 3), round(q - c0 / 24000, 3), w] for p, q, w in W])); print('%5.1f %4.1f  %-7s %s   /%s/' % (t, d, l['s'], l['t'], ph.strip())); t += d + l['gap']
    if OLD and n + 1 < len(OLD): t = OLD[n + 1]['at'] + round((t - OLD[n + 1]['at']) * 24) / 24          # later scenes move by whole pictures, so finished ones still fit
json.dump(dict(length=round(t, 2), lines=out), open(R + '/out/voice.json', 'w', encoding='utf8'), indent=0); print('whole film %.1f s' % t)
