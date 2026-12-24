"""Joe's mouth, from the voice maker itself: Kokoro says when each word starts and ends and which sounds are in it.
Run with necklace-voices/.venv python:  lips.py <episode folder> <from s> <to s> <out.json>"""
import json, sys, numpy as np, soundfile as sf, os
from kokoro import KPipeline
D, A, B, O = sys.argv[1], float(sys.argv[2]), float(sys.argv[3]), sys.argv[4]
plan = json.load(open(D + '/plan.json', encoding='utf8')); fps = plan['fps']; script = json.load(open(D + '/script.json', encoding='utf8')); st = json.load(open(D + '/settings.json')).get('joe', {}); SPEED = float(st.get('speed', .97))
kp = KPipeline(lang_code='a', repo_id='hexgrad/Kokoro-82M')
# sound -> mouth shape. A open, E wide, I small wide, O round, U tight round, M closed, F lip to teeth, L tongue, S teeth together, R half round, K back
V = {}
for k, s in dict(A='ɑaæʌɐAIW', E='ɛeəᵊ', I='iɪjᵻ', O='ɔoOYɒ', U='uʊwQ', M='mbp', F='fv', L='lnɾdtTðθ', S='szʃʒʤʧ', R='ɹɜɚr', K='kɡgŋhʔ').items():
    for c in s: V[c] = k
LEN = dict(A=1.5, E=1.2, I=1.1, O=1.5, U=1.3, M=1.0, F=1.0, L=.7, S=1.0, R=1.0, K=.7); out = []
for l in plan['lines']:
    t0 = l['start'] / fps
    if t0 + l['frames'] / fps < A or t0 > B: continue
    text = script['segments'][l['seg']]['lines'][l['line']]['text']; q = dict(seg=script['segments'][l['seg']]['id'], who=l['who'], start=round(t0 - A, 3), dur=round(l['frames'] / fps, 3), camera=l['camera'], text=text)
    if l['who'] == 'joe':
        keys, off, n = [], 0.0, 0
        for r in kp(text, voice='am_onyx', speed=SPEED):
            for w in r.tokens:
                if w.start_ts is None or w.end_ts is None or not w.phonemes: continue
                ps = [V[c] for c in w.phonemes if c in V]
                if not ps: continue
                u = (w.end_ts - w.start_ts) / sum(LEN[p] for p in ps); t = w.start_ts
                for p in ps: keys.append([round(off + t, 3), p]); t += u * LEN[p]
                keys.append([round(off + w.end_ts, 3), '-'])
            off += len(r.audio) / 24000
        real = sf.info(D + '/' + l['file']).duration; q['lips'] = keys; print(l['file'], 'voice', round(off, 2), 'file', round(real, 2), 'keys', len(keys))
    else: q['levels'] = [round(x, 2) for x in l['levels']]
    out.append(q)
segs = [dict(id=s['id'], start=round(p['start'] / fps - A, 3), wall=p['wall'], kind=s.get('kind'), slug=s.get('slug'), head=s.get('headline') or s.get('title'), sub=s.get('sources') and str(s.get('sources'))[:200]) for p, s in zip(plan['segments'], script['segments']) if A - 60 < p['start'] / fps < B]
json.dump(dict(fps=fps, from_=A, to=B, lines=out, segments=segs), open(O, 'w', encoding='utf8'), ensure_ascii=False); print(len(out), 'lines', os.path.getsize(O), 'bytes', json.dumps(segs)[:900])
