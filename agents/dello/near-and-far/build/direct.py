# The director: script + voices -> one timeline the page plays.   python direct.py 2026-12-23
import json, sys, os, re, random, math; import numpy as np; import wave
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); D = sys.argv[1]; S = json.load(open(R + '/show/%s.json' % D, encoding='utf8')); V = json.load(open(R + '/out/%s/voice.json' % D, encoding='utf8')); rnd = random.Random(D); O = R + '/site/news/near-and-far/shows/%s/' % D; os.makedirs(O, exist_ok=True)
for s_ in S['segments']:          # nothing goes on screen without saying where it came from
    for x_ in s_['screen']: assert x_.get('src') or s_['id'] in ('open', 'talk', 'close'), 'no source for a card in ' + s_['id']
INTRO, BUMP, OUTRO = 10.4, 2.35, 9.0; by = {(v['seg'], v['li']): v for v in V}; T = 0; lines, shots, cards, marks, gest, looks, stings = [], [], [], [], [], [], []
def loud(f):          # how strong the voice is, 20 times a second, for nods and hands
    w = wave.open(f); a = np.frombuffer(w.readframes(w.getnframes()), '<i2').astype('f4') / 32768; h = w.getframerate() // 20; n = len(a) // h; e = np.sqrt((a[:n * h].reshape(n, h) ** 2).mean(1)); e = np.clip(e / (np.percentile(e, 95) + 1e-6), 0, 1); return ''.join('0123456789abcdefghijklmnopqrstuvwxyz'[int(x * 35)] for x in e), e
norm = lambda s: re.sub(r'[^a-z0-9 ]', '', s.lower().replace('-', ' '))
NUM = {} if S.get('checked') else {'$240,000': 'two hundred', '500': 'five hundred', '8,000+ lb': 'eight thousand', '1,200+': 'thousand', '5,112': 'five thousand', '1 km': 'largest', '3.7 billion': 'says', '60 meters': 'sixty', '150 sq m': 'hundred'}
def said(v, phrase):          # when a word of this phrase is spoken in the line
    want = [w for w in norm(phrase).split() if len(w) > 3 and w not in ('with', 'from', 'that', 'over', 'your', 'about', 'what', 'would', 'every')]; ws = [(a, norm(w)) for a, b, w in v['words']]
    for q in want:
        for a, w in ws:
            if w and (w.startswith(q[:5]) or q.startswith(w[:5]) and len(w) > 4): return a
    return None
def word(v, w):          # the moment one exact word is spoken
    w = norm(w).strip(); return next((a for a, b, q in v['words'] if norm(q).strip() == w), None)
last3d = 'two'
def shot(at, **k):
    if shots and at - shots[-1]['at'] < .25: shots.pop()
    shots.append(dict(at=round(at, 3), **k))
shot(0, cam='hall'); T = INTRO; prev = None
for si, seg in enumerate(S['segments']):
    sid = seg['id']; art = seg['id']; L = seg['lines']; n = len(L)
    if sid == 'open': start = T; marks.append(dict(at=0, id=sid, title='Opening', part=seg['part']))
    else:
        start = T + .55; marks.append(dict(at=round(start - .1, 3), id=sid, title=seg['title'], kicker=seg['kicker'], part=seg['part'], town=seg.get('town'))); stings.append(dict(at=round(start - .12, 3), k=dict(weather=0, good=1, curiosity=2, science=2, check=3, talk=1, close=0).get(sid, (si % 3)))); shot(start - .1, cam=last3d, full='art', art=art, title=1); T = start + BUMP
    scr = {}
    for x in seg['screen']: scr.setdefault(x['at'], []).append(x)
    segcam = None
    for i, l in enumerate(L):
        v = by[(sid, i)]; who = l['who']; e_s, e = loud(R + '/out/%s/lines/%03d.wav' % (D, v['n'])); gap = 0 if i == 0 else (.30 if L[i - 1]['who'] == who else .22 if v['dur'] < 2.2 else .34); T += gap; t0 = T; dur = v['dur']; cam = who; short = dur < 2.6
        if sid == 'open' and i == 0: cam = 'wide'
        elif short: cam = 'two'
        elif i and segcam == who: cam = 'two' if rnd.random() < .6 else who + 'S'
        elif i % 3 == 2 and not scr.get(i): cam = who + 'S'
        lead = .0 if i == 0 and sid != 'open' else .10; hold = 1.25 if i == 0 and sid not in ('open', 'close') else 0          # the picture stays up over the first words
        shot(t0 - lead + hold, cam=cam); segcam = cam
        if sid == 'open' and i == 0: shot(t0 + 2.9, cam='two'); shot(t0 + dur - 1.55, cam='nora')
        for x in scr.get(i, []):
            k = x['kind']; c = dict(x); c.pop('at'); c['seg'] = sid; ci = len(cards); a = t0 + (.35 if hold == 0 else hold + 1.5)
            if k == 'number': w = (word(v, x['say']) if x.get('say') else said(v, NUM.get(x['big'], x['big']))) or 1.2; a = max(a, t0 + w - .5); c['hit'] = round(max(.25, t0 + w - a), 2); b = a + 5.2
            elif k == 'facts':
                hits = []; pos = .5
                for j, p in enumerate(x['points']): w = said(v, p); hits.append(w)
                span = dur - (a - t0) - .6; q = [(t0 + w - a - .1) if w is not None and t0 + w > a else None for w in hits]; P = []
                for j in range(len(q)): lo = (P[-1] + .55) if P else .3; P.append(round(max(lo, q[j] if q[j] is not None and q[j] < span + 3 else lo + .35), 2))
                c['hits'] = P; b = a + max(P[-1] + 2.4, 4.6)
            elif k == 'compare': b = a + (6.5 if len(x['items']) < 4 else 8.5)
            elif k == 'timeline': c['hits'] = [round(.4 + 1.0 * j, 2) for j in range(len(x['points']))]; b = a + 3.0 + 1.5 * len(x['points'])
            elif k == 'map': b = a + 6.2
            elif k == 'weather': b = 0
            if sid == 'open' and S.get('checked'):          # the daily shows: each promise appears as it is said, over lines one and two
                w1, w2 = by[('open', 1)], by[('open', 2)]; a = t0 + 1.35; t2 = t0 + w1['dur'] + .34; h = []; m = len(x['points'])
                for j, p in enumerate(x['points']):
                    first = [(w1, t0), (w2, t2)] if j < 2 else [(w2, t2), (w1, t0)]; q = next((tt + s_ for v_, tt in first if (s_ := said(v_, p)) is not None and tt + s_ - .1 > a + (h[-1] + .5 if h else .15)), None); h.append(round(max(q - .1 - a if q else 0, h[-1] + .9 if h else .3, 0 if q else (t0 + w1['dur'] * (.35 + .4 * j) - a if j < 2 else t2 + w2['dur'] * (.15 + .4 * (j - 2)) - a)), 2))
                b = t2 + w2['dur'] - .2; c['hits'] = [min(q, round(b - a - 1.6 + .3 * j, 2)) for j, q in enumerate(h)]
            elif sid == 'open': a = by[('open', 1)] and t0 + 1.35; w1 = by[('open', 1)]; w2 = by[('open', 2)]; t2 = t0 + w1['dur'] + .34; c['hits'] = [round(t0 + (said(w1, 'rover') or 2) - a, 2), round(t0 + (said(w1, 'holiday') or 4) - a, 2), round(t2 + (said(w2, 'giant') or .4) - a, 2), round(t2 + (said(w2, 'towns') or 4) - a, 2)]; b = t2 + w2['dur'] - 1.9
            c['a'], c['b'] = round(a, 3), round(b, 3); cards.append(c)
        lines.append(dict(n=v['n'], who=who, at=round(t0, 3), dur=dur, text=l['text'], seg=sid, words=[[round(a, 2), round(b, 2), w] for a, b, w in v['words']], loud=e_s))
        # ---- hands: on strong words, never two at once, more when explaining
        t = t0 + rnd.uniform(.35, .9)
        while t < t0 + dur - 1.5:
            j = int((t - t0) * 20); win = e[j:j + 26]; t2 = t + (int(np.argmax(win)) / 20 if len(win) else 0); gest.append(dict(at=round(t2 - .32, 2), who=who, pose=rnd.choice(['open', 'open', 'beat', 'beat', 'wide']), side=rnd.choice(['l', 'r', 'b', 'b']), amt=round(rnd.uniform(.35, .85), 2), dur=round(rnd.uniform(.9, 1.9), 2))); t = t2 + rnd.uniform(1.9, 4.2)
        # ---- eyes: to the viewer when reading, to each other on a question, an answer or a handover
        q = l['text'].strip().endswith('?') and dur < 3.4; nx = L[i + 1]['who'] if i + 1 < n else None
        if q: looks.append(dict(at=round(t0 - .2, 2), who=who, to='p', dur=round(dur + .5, 2)))
        elif nx and nx != who and rnd.random() < .45: looks.append(dict(at=round(t0 + dur - .55, 2), who=who, to='p', dur=1.1))
        if i and L[i - 1]['who'] != who and L[i - 1]['text'].strip().endswith('?') and by[(sid, i - 1)]['dur'] < 3.4: looks.append(dict(at=round(t0 - .1, 2), who=who, to='p', dur=min(1.6, dur * .4)))
        for w in set(x['who'] for x in L) - {who}: looks.append(dict(at=round(t0 + rnd.uniform(.25, .6), 2), who=w, to='p', dur=round(max(.8, dur * (.8 if short or q else rnd.uniform(.35, .75))), 2)))
        T = t0 + dur; last3d = who
    # the weather board covers all four towns, then hands over to Christmas Day
    for c in cards:
        if c['seg'] == sid and c['kind'] == 'weather': c['b'] = round(next(l['at'] for l in lines if l['seg'] == sid and l['n'] == by[(sid, 4)]['n']) + .2, 3); c['tell'] = [round(l['at'] - c['a'], 2) for l in lines if l['seg'] == sid][:4]
    T += .15
END = T; shot(END - 2.6, cam='two'); shot(END + .35, cam='wide', out=1); length = END + OUTRO
# ---- lay the pictures over the cameras, and never leave a shot too short to see
marks_end = {m['id']: (marks[i + 1]['at'] if i + 1 < len(marks) else END) for i, m in enumerate(marks)}
for i, c in enumerate(cards): c['b'] = min(c['b'], marks_end[c['seg']] - .35 if c['seg'] != 'close' else END - .4); c['i'] = i
for c in list(cards):          # the weather board is long: the camera comes back to them between towns two and three
    if c['kind'] == 'weather' and len(c['tell']) > 2:
        g = c['a'] + c['tell'][2]; d_ = {**c, 'a': round(g + 1.6, 3), 'tell': [round(t - (g + 1.6 - c['a']), 2) for t in c['tell']], 'in': 0}; c['b'] = round(g - 1.4, 3); cards.insert(cards.index(c) + 1, d_)
for a, b in zip(cards, cards[1:]):          # less than two seconds between pictures: go straight from one to the next
    if 0 < b['a'] - a['b'] < 2.0 and a['kind'] != 'weather': a['b'] = b['a']
for i, c in enumerate(cards): c['i'] = i
for a, b in zip(cards, cards[1:]):
    if b['a'] < a['b'] + .05: a['b'] = b['a'] = round(max(b['a'], a['a'] + 3), 3)
out = []; cut = sorted(shots, key=lambda s: s['at'])
camat = lambda t: [s for s in cut if s['at'] <= t + 1e-6][-1]
ev = [dict(s) for s in cut if not any(c['a'] <= s['at'] < c['b'] for c in cards)]
tits = [s['at'] for s in cut if s.get('title')]
for c in cards:
    ev.append(dict(at=c['a'], cam=(camat(c['a'])['cam']), full='card', card=c['i']))
    if any(abs(o['a'] - c['b']) < .02 for o in cards if o is not c) or any(-.02 < t - c['b'] < 1.6 for t in tits): continue          # the next picture or title comes straight after
    back = dict(camat(c['b'])); back['at'] = c['b']; back.pop('title', None); back.pop('full', None); ev.append(back)
ev.sort(key=lambda s: s['at']); ev = [e_ for i, e_ in enumerate(ev) if e_.get('full') or e_.get('out') or not (i and ev[i - 1].get('full') and i + 1 < len(ev) and ev[i + 1].get('full') and ev[i + 1]['at'] - e_['at'] < 1.6) and not (i and i + 1 < len(ev) and ev[i + 1].get('full') and ev[i + 1]['at'] - e_['at'] < 1.0)]          # no sliver of a camera between two pictures
for i, s in enumerate(ev):          # who is on the lower half when the phone is held upright and a picture is on: whoever is talking
    if s.get('full'): t = s['at'] + (1.4 if s.get('title') else .2); w = [l for l in lines if l['at'] <= t + 1.2]; s['cam'] = (w[-1]['who'] if w else 'nora')
for i, s in enumerate(ev):
    if out and s['at'] - out[-1]['at'] < 1.45 and not s.get('full') and not s.get('out'):
        if out[-1].get('full') or i + 1 >= len(ev): out.append(s)
        else: out[-1] = {**s, 'at': out[-1]['at']}          # too quick: go straight to the next one
    elif out and not s.get('full') and not out[-1].get('full') and s['cam'] == out[-1]['cam'] and not s.get('out'): continue
    else: out.append(s)
# ---- the camera, on its own track: whoever is talking is the one you see, also in the lower half of a phone while a picture is up
cams = []
def cam(at, c, **k):
    if cams and at - cams[-1]['at'] < .02: cams.pop()
    if cams and cams[-1]['cam'] == c and not k: return
    cams.append(dict(at=round(at, 3), cam=c, **k))
seen_by = lambda c, who: c.startswith(who) or c in ('two', 'wide', 'hall')
for i, s in enumerate(out):
    a, b = s['at'], out[i + 1]['at'] if i + 1 < len(out) else length; mine = [l for l in lines if l['at'] - .10 < b - .05 and l['at'] + l['dur'] > a + .05]; first = next((l for l in lines if l['at'] + l['dur'] > a + .05), None)
    if s['cam'] == 'hall' or s.get('out'): cam(a, s['cam'], **({'out': 1} if s.get('out') else {})); continue
    c = s['cam'] if not s.get('full') else first['who'] if first else 'two'
    if first and first['at'] - .10 <= a + .02 and not seen_by(c, first['who']): c = first['who']
    cam(a, c)
    for l in mine:
        t = max(a, l['at'] - .10)
        if t > a + .02 and not seen_by(cams[-1]['cam'], l['who']): cam(t, l['who'])
        elif t > a + .02 and s.get('full') and cams[-1]['cam'] == 'two' and l['dur'] > 2.6: cam(t, l['who'])
i = 1
while i < len(cams) - 1:          # too quick to follow: show them both instead
    c, n = cams[i], cams[i + 1]
    if n['at'] - c['at'] < 1.25 and c['cam'] not in ('two', 'wide', 'hall') and not c.get('out'):
        c['cam'] = 'two'
        if cams[i - 1]['cam'] == 'two': cams.pop(i); continue
        if n['cam'] == 'two' and not n.get('out'): cams.pop(i + 1); continue
    i += 1
at_ = lambda t: [c for c in cams if c['at'] <= t + 1e-6][-1]['cam']
for l in lines:          # the show is not finished if anyone ever talks while you are looking only at the other one
    for k_ in range(int((l['dur'] - .1) / .05)):
        t = l['at'] + .05 + k_ * .05; assert seen_by(at_(t), l['who']), 'camera on the wrong anchor at %.2f: %s' % (t, l['text'])
print('camera: %d cuts, shortest %.2f; always on whoever talks' % (len(cams), min(b['at'] - a['at'] for a, b in zip(cams, cams[1:]))))
sh = [b['at'] - a['at'] for a, b in zip(out, out[1:])]
src = {}
for seg in S['segments']: src[seg['id']] = [dict(url=x['url'], name=x.get('name') or x.get('outlet') or x.get('title') or re.sub(r'^www\.', '', x['url'].split('/')[2]), title=x.get('title', '')) for x in seg.get('sources', [])]
straps = []
for who in ('nora', 'miles'):          # their names, the first time each is alone on screen and once more past the middle
    isfull = lambda t: [s for s in out if s['at'] <= t + 1e-6][-1].get('full'); sees = [a for a, b in zip(cams, cams[1:]) if a['cam'].startswith(who) and b['at'] - a['at'] > 3.8 and not any(isfull(a['at'] + q_ / 4) for q_ in range(16))]
    for q in ([sees[0]] if sees else []) + [a for a in sees if a['at'] > length * .5][:1]: straps.append(dict(at=round(q['at'] + .5, 2), dur=3.0, name=who.capitalize()))
straps.sort(key=lambda q: q['at'])
NAME = open(R + '/show/NAME.txt', encoding='utf8').read().strip(); day = dict(date=D, name=NAME, length=round(length, 2), talk=[INTRO, round(END, 2)], marks=marks, lines=lines, shots=out, cams=cams, cards=cards, gest=gest, looks=looks, stings=stings, straps=straps, segs=[dict(id=s['id'], title=s['title'], kicker=s['kicker'], part=s['part'], town=s.get('town'), status=s.get('status'), sources=src[s['id']], art=s.get('art') or s.get('picture')) for s in S['segments']], down=S.get('down', []), questions=S['questions'], words=S['words_to_know'])
json.dump(day, open(O + 'day.json', 'w', encoding='utf8'), ensure_ascii=False, separators=(',', ':')); print('length %d:%02d' % divmod(length, 60), len(out), 'shots, shortest %.2f longest %.1f middle %.1f' % (min(sh), max(sh), sorted(sh)[len(sh) // 2]), len(cards), 'pictures', len(gest), 'hand moves', os.path.getsize(O + 'day.json') // 1024, 'KB'); 
if 'list' in sys.argv:
    for s in out: print('%6.1f' % s['at'], {k: v for k, v in s.items() if k != 'at'})
