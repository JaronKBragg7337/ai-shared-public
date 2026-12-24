"""One day of the news for the drawn show: python drawn/day.py <NewsAudio/date folder> <out folder> [--cpu] [--no-lips] [--walls 1680]
run_rendered_news.ps1 runs it every morning, right after the plan is made (README.md in this folder).
Run with C:/Users/lilli/Projects/necklace-voices/.venv/Scripts/python.exe (it has the voice maker).
Reads plan.json, script.json, settings.json, episode.wav, the line voices and walls/NN.png. Writes, in <out folder>:
  voices.m4a      the whole soundtrack, one channel, about 64 kbit
  walls/NN.webp   the picture on the studio wall for each story
  day.json        the news page's timing file (same fields as <date>.timing.json) plus how long the show is, each story's
                  wall, Joe's mouth for each of his lines and Vex's loudness
  and "mouth": Joe's mouth made from the sound itself (mouth.py, 12/23/2026). The guessed one ("lips") stays in the file as the way back:
  the page uses it when "mouth" is missing. No "mouth" is written with --old-mouth, when projects/news-show/MOUTH-OFF exists, or when
  making it goes wrong (the last line printed says why).
It changes nothing in the NewsAudio folder."""
import sys, os, json, time, subprocess, concurrent.futures as cf
T0 = time.time(); D, OUT = sys.argv[1].rstrip('/\\'), sys.argv[2].rstrip('/\\'); FL = sys.argv[3:]
if '--cpu' in FL: os.environ['CUDA_VISIBLE_DEVICES'] = ''
WW = int(FL[FL.index('--walls') + 1]) if '--walls' in FL else 1680
os.makedirs(OUT + '/walls', exist_ok=True)
J = lambda f: json.load(open(D + '/' + f, encoding='utf8'))
plan, script = J('plan.json'), J('script.json'); fps = plan['fps']; SEG = script['segments']
MOUTH_OFF = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'MOUTH-OFF'); NEW = '--old-mouth' not in FL and not os.path.exists(MOUTH_OFF); takes, why = {}, 'turned off'
took = {}
def wall(a):
    from PIL import Image
    src, dst = a; im = Image.open(src).convert('RGB'); im = im.resize((WW, round(WW * im.height / im.width)), Image.LANCZOS); im.save(dst, quality=82, method=6); return os.path.getsize(dst)
def walls():
    t = time.time(); jobs = [('%s/walls/%02d.png' % (D, s['seg']), '%s/walls/%02d.webp' % (OUT, s['seg'])) for s in plan['segments']]
    keep = {os.path.basename(b) for _, b in jobs}
    for f in os.listdir(OUT + '/walls'):
        if f not in keep: os.remove(OUT + '/walls/' + f)      # a second run of the same day with fewer stories
    with cf.ThreadPoolExecutor(6) as ex: n = sum(ex.map(wall, jobs))
    took['walls'] = time.time() - t; return n
def sound():
    t = time.time(); subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', D + '/episode.wav', '-ac', '1', '-c:a', 'aac', '-b:a', '64k', '-movflags', '+faststart', OUT + '/voices.m4a'], check=True)
    took['sound'] = time.time() - t; return os.path.getsize(OUT + '/voices.m4a')
# ---- Joe's mouth: the voice maker says when each word starts and ends and which sounds are in it
SND = {c: k for k, s in dict(A='ɑaæʌɐAIW', E='ɛeəᵊ', I='iɪjᵻ', O='ɔoOYɒ', U='uʊwQ', M='mbp', F='fv', L='lnɾdtTðθ', S='szʃʒʤʧ', R='ɹɜɚr', K='kɡgŋhʔ').items() for c in s}
LEN = dict(A=1.5, E=1.2, I=1.1, O=1.5, U=1.3, M=1.0, F=1.0, L=.7, S=1.0, R=1.0, K=.7)
def lips():
    t = time.time(); import numpy as np, soundfile as sf
    from kokoro import KPipeline
    st = J('settings.json').get('joe', {}) if os.path.exists(D + '/settings.json') else {}
    kp = KPipeline(lang_code='a', repo_id='hexgrad/Kokoro-82M'); out, late, off_ = {}, [], []
    env = lambda a, sr: np.sqrt(np.add.reduceat(a[:len(a) // (sr // 200) * (sr // 200)].astype('f4') ** 2, np.arange(0, len(a) // (sr // 200) * (sr // 200), sr // 200)))     # loudness, 200 a second
    for l in plan['lines']:
        if l['who'] != 'joe': continue
        keys, off, snd, ph = [], 0.0, [], []
        for r in kp(SEG[l['seg']]['lines'][l['line']]['text'], voice='am_onyx', speed=float(st.get('speed', .97))):
            for w in r.tokens:
                if w.start_ts is None or w.end_ts is None or not w.phonemes: continue
                ps = [SND[c] for c in w.phonemes if c in SND]
                if not ps: continue
                u = (w.end_ts - w.start_ts) / sum(LEN[p] for p in ps); at = w.start_ts
                for p in ps: keys.append((off + at, p)); at += u * LEN[p]
                keys.append((off + w.end_ts, '-'))
            a = r.audio.cpu().numpy() if hasattr(r.audio, 'numpy') else np.asarray(r.audio)
            if NEW and ph is not None:
                try:          # the voice maker's own time for every sound
                    dur = r.output.pred_dur.cpu().numpy(); cs = [c for c in r.phonemes if kp.model.vocab.get(c) is not None]; u, e = len(a) / 24000 / dur.sum(), np.cumsum(dur); assert len(dur) == len(cs) + 2
                    ph += [[off + e[i] * u, off + e[i + 1] * u, c] for i, c in enumerate(cs)]
                except Exception as x: ph = None; print('no true timing for', l['file'], repr(x)[:120])
            snd.append(a); off += len(a) / 24000
        # check against the real voice file: the words must sit at the same moment (the tone chain could shift them)
        real, sr = sf.read(D + '/' + l['file'], dtype='float32'); real = real if real.ndim == 1 else real[:, 0]
        takes[l['file']] = dict(phones=ph, take=np.concatenate(snd), heard=real, sr=sr)
        x, y = env(np.concatenate(snd), 24000), env(real, sr); n = min(len(x), len(y)); x, y = x[:n] - x[:n].mean(), y[:n] - y[:n].mean()
        best = max((float((x[max(0, -k):n - max(0, k)] * y[max(0, k):n - max(0, -k)]).sum()), k) for k in range(-60, 61))
        fit = best[0] / (float(np.linalg.norm(x) * np.linalg.norm(y)) or 1); shift = best[1] / 200 if fit > .5 else 0.0
        if fit <= .5: off_.append(l['file'])
        late.append(shift); ms = [max(0, round((k[0] + shift) * 1000)) for k in keys]
        out[l['file']] = [''.join(k[1] for k in keys), [b - a for a, b in zip([0] + ms, ms)]]      # shapes, and milliseconds since the one before
    took['mouth'] = time.time() - t; return out, late, off_
A62 = '0123456789abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ'
with cf.ThreadPoolExecutor(3) as ex:
    a, b = ex.submit(walls), ex.submit(sound); m, late, off_ = lips() if '--no-lips' not in FL else ({}, [0], []); nw, ns = a.result(), b.result()
def true_mouth():          # -> the "mouth" part of the file, and for each line [first picture, how many, the second of the show its voice really starts]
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
for l in plan['lines']:
    q = dict(seg=ids[l['seg']], li=l['line'], who=l['who'], camera=l['camera'], start=round(l['start'] / fps, 3), dur=round(l['frames'] / fps, 3))
    if l['who'] == 'joe' and l['file'] in m: q['lips'] = m[l['file']]
    if mo and l['file'] in mo: q['mo'] = mo[l['file']]
    if l['levels']: q['loud'] = ''.join(A62[min(61, round(v * 61))] for v in l['levels'])
    lines.append(q)
day = dict(date=plan['date'], fps=fps, length=round(plan['frames'] / fps, 3), lines=lines, walls=[dict(at=round(s['start'] / fps, 3), pic='%02d' % s['seg']) for s in plan['segments']], segments=SEG)
if tm: day['mouth'] = tm
json.dump(day, open(OUT + '/day.json', 'w', encoding='utf8'), ensure_ascii=False, separators=(',', ':')); nd = os.path.getsize(OUT + '/day.json')
print('%s: %.1f min, %d lines, %d stories. voices %.2f MB, walls %.2f MB (%d), timing %.2f MB, all %.2f MB' % (plan['date'], day['length'] / 60, len(lines), len(day['walls']), ns / 1e6, nw / 1e6, len(day['walls']), nd / 1e6, (ns + nw + nd) / 1e6))
print('took %.0f s (%s)' % (time.time() - T0, ', '.join('%s %.0f' % kv for kv in took.items())))
print('mouth against the real voice: shift %.0f to %.0f ms, usual %.0f ms; lines that did not match: %s' % (min(late) * 1000, max(late) * 1000, sorted(late)[len(late) // 2] * 1000, off_ or 'none'))
print('Joe\'s mouth:', why)
