# writes night/day.py from the day.py the night uses now
s = open('../../../projects/news-show/pipeline/drawn/day.py', encoding='utf8').read(); assert 'mouth.py' not in s
def r(a, b):
    global s; assert s.count(a) == 1, (s.count(a), a[:80]); s = s.replace(a, b)
r("""It changes nothing in the NewsAudio folder.\"""", """  and "mouth": Joe's mouth made from the sound itself (mouth.py, 12/23/2026). The guessed one ("lips") stays in the file as the way back:
  the page uses it when "mouth" is missing. No "mouth" is written with --old-mouth, when projects/news-show/MOUTH-OFF exists, or when
  making it goes wrong (the last line printed says why).
It changes nothing in the NewsAudio folder.\"""")
r("""SEG = script['segments']
""", """SEG = script['segments']
MOUTH_OFF = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'MOUTH-OFF'); NEW = '--old-mouth' not in FL and not os.path.exists(MOUTH_OFF); takes, why = {}, 'turned off'
""")
r("keys, off, snd = [], 0.0, []", "keys, off, snd, ph = [], 0.0, [], []")
r("""            a = r.audio.cpu().numpy() if hasattr(r.audio, 'numpy') else np.asarray(r.audio); snd.append(a); off += len(a) / 24000
""", """            a = r.audio.cpu().numpy() if hasattr(r.audio, 'numpy') else np.asarray(r.audio)
            if NEW and ph is not None:
                try:          # the voice maker's own time for every sound
                    dur = r.output.pred_dur.cpu().numpy(); cs = [c for c in r.phonemes if kp.model.vocab.get(c) is not None]; u, e = len(a) / 24000 / dur.sum(), np.cumsum(dur); assert len(dur) == len(cs) + 2
                    ph += [[off + e[i] * u, off + e[i + 1] * u, c] for i, c in enumerate(cs)]
                except Exception as x: ph = None; print('no true timing for', l['file'], repr(x)[:120])
            snd.append(a); off += len(a) / 24000
""")
r("        x, y = env(np.concatenate(snd), 24000), env(real, sr)", "        takes[l['file']] = dict(phones=ph, take=np.concatenate(snd), heard=real, sr=sr)\n        x, y = env(np.concatenate(snd), 24000), env(real, sr)")
r("""ids = {s['seg']: s['id'] for s in plan['segments']}; lines = []
""", """def true_mouth():          # -> the "mouth" part of the file, and for each line [first picture, how many, the second of the show its voice really starts]
    import numpy as np, soundfile as sf; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import mouth
    if not takes or any(not t['phones'] for t in takes.values()): raise ValueError('some lines have no true timing')
    m_, at, note = mouth.track(list(takes.values())); names = list(takes); mo = {}; ends = at[1:] + [m_['n']]
    for l in plan['lines']:          # a line starts on a whole picture in the plan, its voice up to 21 ms beside that: find it in the soundtrack
        if l['file'] not in takes: continue
        k = names.index(l['file']); w, sr = takes[l['file']]['heard'], takes[l['file']]['sr']; n = min(len(w), 2 * sr); s0, pad = int(l['start'] / fps * sr), int(.05 * sr); a0 = max(0, s0 - pad)
        e, r2 = sf.read(D + '/episode.wav', start=a0, frames=n + 2 * pad, dtype='float32', always_2d=True); e = e.mean(1); o = 0.
        if r2 == sr and len(e) > n: N = 1 << int(np.ceil(np.log2(len(e) + n))); c = np.fft.irfft(np.fft.rfft(e, N) * np.conj(np.fft.rfft(w[:n], N)), N)[:len(e) - n + 1]; o = (int(np.argmax(c)) + a0 - s0) / sr
        mo[l['file']] = [at[k], ends[k] - at[k], round(l['start'] / fps + (o if abs(o) < .045 else 0.), 4)]
    return m_, mo, note
t = time.time(); tm = mo = None
if NEW and '--no-lips' not in FL:
    try: tm, mo, note = true_mouth(); why = 'made from the sound: %d lines, %d sounds pinned to what is heard, %d lines lined up again' % (len(mo), note['pins'], len(note['again']))
    except Exception as x: tm = mo = None; why = 'FAILED, the page uses the old way: ' + repr(x)[:300]
    took['true mouth'] = time.time() - t
ids = {s['seg']: s['id'] for s in plan['segments']}; lines = []
""")
r("    if l['levels']: q['loud']", "    if mo and l['file'] in mo: q['mo'] = mo[l['file']]\n    if l['levels']: q['loud']")
r("segments=SEG)\n", "segments=SEG)\nif tm: day['mouth'] = tm\n")
s = s.rstrip('\n') + "\nprint('Joe\\'s mouth:', why)\n"
open('night/day.py', 'w', encoding='utf8', newline='\n').write(s)
