"""A check of her own learning rule against her record. READ ONLY: the trace lived again on the MSI (life.jsonl), her
saved record through the room walk helper. It changes nothing on her and calls nothing of hers.
    python agents/fable/notes/tessa_door_rule_check.py <folder for the walk output> [--again]
Her rule, as her body's code says it (second/body/core/body.mjs: flipStep, choseSized, feel): at every flip each hand (one
for each switch) has a score, its urge over a scale; the chances are e^(score - top) over their sum; one hand is drawn.
Every sense line that is on in a hand gains (1 if that hand was drawn, else 0) less that hand's chance: the tally. After
the visit every tallied link moves by rate x feeling x tally x scale, rounded at random, kept within -127 to 127.
This reader rebuilds her senses at each flip of her FIRST visits in which she touched every thing (there her inside copy
is the room's own pages), takes her six numbers as they stood before the visit (the mean of her 18 cells), fits the one
scale under which her own flips are most likely, and sets the tally of each link beside what that number then did."""
import io, json, time, sys, re, subprocess, os, math
OUT = sys.argv[1]
T = 'C:/Users/lilli/AI-Shared/agents/fable/notes/tessa-trace/life.jsonl'
rows = {}
for l in io.open(T, encoding='utf-8'):
    if l.strip():
        r = json.loads(l)
        rows[r['visit']] = r
BORN = 1795832122755
when = lambda v: time.strftime('%a %m/%d %I:%M %p', time.localtime((BORN + v * 43200) / 1000.0))
NAMES = ['My switch is on', 'Door answer', 'Lamp answer', 'I flipped last', 'A lamp changed when I flipped', 'Not flipped yet']
move = lambda r, i: (r['after'][i][2] - r['before'][i][2]) / 18.0
FROM = 300
want = sorted(v for v in rows if rows[v]['kind'] == 'new' and v >= FROM)
walk_file = os.path.join(OUT, 'walk_new.txt')
if not os.path.exists(walk_file) or '--again' in sys.argv:
    with io.open(walk_file, 'w', encoding='utf-8') as fh:
        for k in range(0, len(want), 1200):
            p = subprocess.run(['node', 'C:/Users/lilli/AI-Shared/agents/fable/helpers/tessa_room_walk.mjs'] + [str(v) for v in want[k:k + 1200]],
                               capture_output=True, text=True, encoding='utf-8')
            assert p.returncode == 0, p.stderr[:500]
            fh.write(p.stdout)
HEAD = re.compile(r'^== visit (\d+): room (\d+) v(\d+) (\w+), (\d+) switches, (\d+) things \((\d+) lamps\)')
FLIP = re.compile(r'^\s+flip\s+(\d+): on (\S+)\s+door answer yes: (\S+)\s+lamp answer yes: (\S+)\s+she flips (\d+)')
S = lambda t: set() if t == '-' else set(int(c) for c in t)
walk, cur = {}, None
for line in io.open(walk_file, encoding='utf-8'):
    m = HEAD.match(line)
    if m:
        cur = {'n': int(m.group(5)), 'things': int(m.group(6)), 'flips': []}
        walk[int(m.group(1))] = cur
        continue
    m = FLIP.match(line)
    if m and cur is not None:
        cur['flips'].append((S(m.group(2)), S(m.group(3)), S(m.group(4)), int(m.group(5))))
use = [v for v in want if v in walk and rows[v]['touches'] >= walk[v]['things'] and len(walk[v]['flips']) == rows[v]['H']]
print('first visits from visit %d: %d; walked %d; with every thing touched %d' % (FROM, len(want), len(walk), len(use)))


def senses(v):
    """For each flip: one row of six senses for every hand, and the place of the hand she drew."""
    n, out = walk[v]['n'], []
    prev_f, prev_lamp, flipped = None, False, set()
    for (on, Dk, Lk, f) in walk[v]['flips']:
        X = [(1.0 if i in on else 0.0, 1.0 if i in Dk else 0.0, 1.0 if i in Lk else 0.0, 1.0 if i == prev_f else 0.0,
              1.0 if (i == prev_f and prev_lamp) else 0.0, 1.0 if i not in flipped else 0.0) for i in range(1, n + 1)]
        out.append((X, f - 1))
        prev_lamp, prev_f = (f in Lk), f
        flipped.add(f)
    return out


SEN = {v: senses(v) for v in use}
W = {v: [rows[v]['before'][j][2] / 18.0 for j in range(6)] for v in use}


def chances(X, w, sc):
    s = [sum(w[j] * x[j] for j in range(6)) / sc for x in X]
    top = max(s)
    e = [math.exp(a - top) for a in s]
    tot = sum(e)
    return [a / tot for a in e]


def loglik(sc, vs):
    ll, nfl = 0.0, 0
    for v in vs:
        for X, f in SEN[v]:
            ll += math.log(max(chances(X, W[v], sc)[f], 1e-300))
            nfl += 1
    return ll, nfl


fit = [v for v in use if v >= 4802]
best = None
for sc in [4, 6, 8, 10, 12, 14, 16, 18, 20, 24, 28, 32, 40, 48, 64, 96, 128]:
    ll, nfl = loglik(sc, fit)
    if best is None or ll > best[0]:
        best = (ll, sc)
    print('   scale %3d: her own flips have a mean chance (log) of %.4f a flip over %d flips' % (sc, ll / nfl, nfl))
lo, hi = max(1.0, best[1] * 0.6), best[1] * 1.6
for k in range(21):
    sc = lo + (hi - lo) * k / 20.0
    ll, nfl = loglik(sc, fit)
    if ll > best[0]:
        best = (ll, sc)
SC = best[1]
ll, nfl = loglik(SC, fit)
top1 = sum(1 for v in fit for X, f in SEN[v] if chances(X, W[v], SC)[f] == max(chances(X, W[v], SC)))
print('the scale that makes her own flips most likely: %.1f (mean chance of the flip she made: %.3f; the flip she made was the most likely one in %d of %d flips)'
      % (SC, math.exp(ll / nfl), top1, nfl))


def tallies(v, split):
    t = [0.0] * 6
    for X, f in SEN[v]:
        p = chances(X, W[v], SC)
        for i, x in enumerate(X):
            c = (1.0 if i == f else 0.0) - p[i]
            if split:
                c /= max(1.0, sum(x))
            for j in range(6):
                t[j] += x[j] * c
    return t


def corr(a, b):
    n = len(a)
    if n < 3:
        return 0.0
    ma, mb = sum(a) / n, sum(b) / n
    va, vb = sum((x - ma) ** 2 for x in a), sum((x - mb) ** 2 for x in b)
    return sum((x - ma) * (y - mb) for x, y in zip(a, b)) / math.sqrt(va * vb) if va > 0 and vb > 0 else 0.0


sign = {'good': 1.0, 'bad': -1.0}
felt = [v for v in fit if rows[v]['feeling'] in sign]
for split in (False, True):
    TL = {v: tallies(v, split) for v in felt}
    print('\n== tally of each link beside what the number did, in %d first visits she felt as good or bad (%s)' % (len(felt), 'the gain divided among the lines that are on' if split else 'the gain whole'))
    for j in range(6):
        pred = [sign[rows[v]['feeling']] * TL[v][j] for v in felt]
        act = [move(rows[v], j) for v in felt]
        if j == 1:      # her door number stands at the top: a push up cannot show when all 18 cells are at 127
            keep = [k for k, v in enumerate(felt) if not (rows[v]['before'][1][0] == 127 and pred[k] > 0)]
            pred, act = [pred[k] for k in keep], [act[k] for k in keep]
        big = [(p, a) for p, a in zip(pred, act) if abs(a) >= 0.5]
        same = sum(1 for p, a in big if p * a > 0)
        print('   %-30s the two go together at %+.2f over %5d visits; of the %4d visits that moved it by half a cell or more, the tally pointed the same way in %4d'
              % (NAMES[j], corr(pred, act), len(pred), len(big), same))
    if not split:
        TLW = TL

print('\n== her door number in rooms she felt as bad (first visits, every thing touched, from visit 4802): by the tally of the door link')
badv = [v for v in felt if rows[v]['feeling'] == 'bad']
for name, lo, hi in (('tally above 0.5 (a door answer of yes drawn against the odds)', 0.5, 99), ('0.2 to 0.5', 0.2, 0.5), ('0.05 to 0.2', 0.05, 0.2),
                     ('between -0.05 and 0.05', -0.05, 0.05), ('-0.5 to -0.05', -0.5, -0.05), ('below -0.5 (a door answer of yes passed by)', -99, -0.5)):
    g = [v for v in badv if lo <= TLW[v][1] < hi]
    print('   %-62s %5d visits; her door number fell by half a cell or more in %3d, by any amount in %4d; rose in %4d; mean move %+.3f'
          % (name, len(g), sum(1 for v in g if move(rows[v], 1) <= -0.5), sum(1 for v in g if move(rows[v], 1) < 0), sum(1 for v in g if move(rows[v], 1) > 0),
             sum(move(rows[v], 1) for v in g) / max(len(g), 1)))

print('\n== every first visit (every thing touched) that moved her door number by half a cell or more, from visit 4802')
for v in fit:
    m = move(rows[v], 1)
    if abs(m) < 0.5:
        continue
    t = tallies(v, False)
    parts = []
    for k, (X, f) in enumerate(SEN[v]):
        p = chances(X, W[v], SC)
        pd = sum(p[i] for i, x in enumerate(X) if x[1] == 1.0)
        if pd > 0:
            parts.append('flip %d: door-yes hands held %.2f of the chance, she drew %s' % (k + 1, pd, 'one of them' if X[f][1] == 1.0 else 'another hand'))
    print('   %5d %s %-4s %2d flips (fewest %d) door %+5.2f (before %d..%d); door tally %+.2f; %s'
          % (v, when(v), rows[v]['feeling'], rows[v]['H'], rows[v]['F'], m, rows[v]['before'][1][0], rows[v]['before'][1][1], t[1], '; '.join(parts)))
for v in [int(a) for a in sys.argv[2:] if a.isdigit()]:
    if v in SEN:
        t = tallies(v, False)
        print('   named %5d %s %-4s %2d flips (fewest %d): door move %+5.2f, door tally %+.2f; lamp move %+5.2f, lamp tally %+.2f' % (v, when(v), rows[v]['feeling'], rows[v]['H'], rows[v]['F'], move(rows[v], 1), t[1], move(rows[v], 2), t[2]))
        for k, (X, f) in enumerate(SEN[v]):
            p = chances(X, W[v], SC)
            print('        flip %2d: chances %s; she drew hand %d' % (k + 1, ' '.join('%.2f' % a for a in p), f + 1))
