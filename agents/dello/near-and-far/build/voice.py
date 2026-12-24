"""Near and Far, step 1 of a day: every line spoken, with mouth shapes and word times.
   python voice.py <date>        (use the necklace-voices python; it has the voice maker)
   reads show/<date>.json; writes out/<date>/lines/NNN.wav and out/<date>/voice.json"""
import sys, os, json, time, re, numpy as np, soundfile as sf
T0 = time.time(); ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); day = sys.argv[1]; show = json.load(open('%s/show/%s.json' % (ROOT, day), encoding='utf8')); O = '%s/out/%s' % (ROOT, day); os.makedirs(O + '/lines', exist_ok=True)
from kokoro import KPipeline
VOICE = dict(nora=('af_heart', 1.0), miles=('am_michael', 1.02))
SAY = json.load(open(ROOT + '/build/say.json', encoding='utf8'))          # words the voice maker gets wrong, spelled in sounds
SND = {c: k for k, s in dict(A='ɑaæʌɐAIW', E='ɛeəᵊ', I='iɪjᵻ', O='ɔoOYɒ', U='uʊwQ', M='mbp', F='fv', L='lnɾdtTðθ', S='szʃʒʤʧ', R='ɹɜɚr', K='kɡgŋhʔ').items() for c in s}
LEN = dict(A=1.5, E=1.2, I=1.1, O=1.5, U=1.3, M=1.0, F=1.0, L=.7, S=1.0, R=1.0, K=.7)
def fix(t):
    for w, p in SAY.items(): t = re.sub(r'(?<![\w\]])%s(?!\w)' % re.escape(w), '[%s](/%s/)' % (w, p), t)
    return t
kp = KPipeline(lang_code='a', repo_id='hexgrad/Kokoro-82M'); out = []; phon = []; n = 0; odd = {}
for s in show['segments']:
    for i, l in enumerate(s['lines']):
        v, sp = VOICE[l['who']]; keys, words, snd, off = [], [], [], 0.; P = []
        for r in kp(fix(l['text']), voice=v, speed=sp):
            for w in r.tokens:
                if w.start_ts is None or w.end_ts is None or not w.phonemes: continue
                ps = [SND[c] for c in w.phonemes if c in SND]
                if not ps: continue
                words.append([round(off + w.start_ts, 3), round(off + w.end_ts, 3), w.text]); odd[w.text] = w.phonemes; u = (w.end_ts - w.start_ts) / sum(LEN[p] for p in ps); at = w.start_ts
                for p in ps: keys.append((off + at, p)); at += u * LEN[p]
                keys.append((off + w.end_ts, '-'))
            d = r.output.pred_dur.cpu().numpy(); ph = [c for c in r.phonemes if kp.model.vocab.get(c) is not None]; e = np.cumsum(d) * (len(r.audio) / 24000 / d.sum()); assert len(d) == len(ph) + 2; P += [[off + e[i_], off + e[i_ + 1], c] for i_, c in enumerate(ph)]          # the true length of every sound: lips.py needs it from this very take
            a = r.audio.cpu().numpy() if hasattr(r.audio, 'numpy') else np.asarray(r.audio); snd.append(a); off += len(a) / 24000
        a = np.concatenate(snd).astype('f4'); lo = np.abs(a) > .012; first, last = np.argmax(lo), len(a) - np.argmax(lo[::-1]); c0 = max(0, first - 720); c1 = min(len(a), last + 2400); a = a[c0:c1]; sh = c0 / 24000     # trim the silence, keep a breath
        f = min(240, len(a) // 4); a[:f] *= np.linspace(0, 1, f); a[-f:] *= np.linspace(1, 0, f); sf.write('%s/lines/%03d.wav' % (O, n), a, 24000)
        ms = [max(0, round((k[0] - sh) * 1000)) for k in keys]
        phon.append([[round(float(x) - sh, 3), round(float(y) - sh, 3), c] for x, y, c in P])
        out.append(dict(n=n, seg=s['id'], li=i, who=l['who'], dur=round(len(a) / 24000, 3), lips=[''.join(k[1] for k in keys), [b - a_ for a_, b in zip([0] + ms, ms)]], words=[[round(max(0, x - sh), 2), round(max(0, y - sh), 2), t] for x, y, t in words])); n += 1
json.dump(phon, open(O + '/phon.json', 'w', encoding='utf8'), ensure_ascii=False); json.dump(out, open(O + '/voice.json', 'w', encoding='utf8'), ensure_ascii=False, separators=(',', ':')); tot = sum(x['dur'] for x in out)
print('%d lines, %.1f s of talk (Nora %.0f, Miles %.0f), took %.0f s' % (n, tot, sum(x['dur'] for x in out if x['who'] == 'nora'), sum(x['dur'] for x in out if x['who'] == 'miles'), time.time() - T0))
W = 'Wabash Mieza craton Botswana Kalahari oryx sei Vermillion Honeywell Endowment Lilly Guerrero Conley KUT Wellcome Sanger mistletoe genome I.U.C.N D.N.A Tribune Clinton Fix It juried SafeSignal supermoon Aristotle Tectonics Gale sol B.C'.split(); print({w: odd.get(w) for w in W if w in odd}); print('no sound:', [w for w, p in odd.items() if '❓' in p]); print([ (w,p) for w,p in odd.items() if any(ch.isdigit() for ch in w)][:10])
