"""READ ONLY. One check of the numbers named in the draft of her fourteenth day, from her record lived again
(tessa-trace/life.jsonl, made by agents/fable/helpers/tessa_trace.mjs) and from the file of her own copy's answers
(tessa-trace/say.jsonl, made by agents/fable/helpers/tessa_say.mjs --all).
    python agents/fable/notes/tessa_check14.py"""
import io, json, datetime
L = 'C:/Users/lilli/AI-Shared/agents/fable/notes/tessa-trace/life.jsonl'
SAY = 'C:/Users/lilli/AI-Shared/agents/fable/notes/tessa-trace/say.jsonl'
BORN = 1795832122755
rows = {}
for line in io.open(L, encoding='utf-8'):
    r = json.loads(line)
    rows[r['visit']] = r


def when(v):
    t = datetime.datetime.fromtimestamp((BORN + v * 43200) / 1000)
    return t.strftime('%a %m/%d %I:%M %p')


def mean(r, key, i):
    return r[key][i][2] / 18.0


def g(rs):
    cnt = [r for r in rs if r['kind'] == 'new' and r['F'] >= 2]
    C = sum(r['C'] for r in cnt); H = sum(r['H'] for r in cnt); F = sum(r['F'] for r in cnt)
    return '%.3f on %d' % ((C - H) / (C - F), len(cnt))


A, B = 26001, 28000
day = [rows[v] for v in range(A, B + 1)]
print('day 14 G', g(day))
print('14 days G', g([r for v, r in rows.items() if v <= B]))
print('flips', sum(r['H'] for r in day), 'fewest', sum(r['F'] for r in day), 'at fewest', sum(1 for r in day if r['H'] == r['F']))
print('at the fewest by day:', [sum(1 for v in range((d - 1) * 2000 + 1, d * 2000 + 1) if rows[v]['H'] == rows[v]['F']) for d in range(1, 15)])
print('10+ flips in day:', [(r['visit'], r['H'], r['F'], r['kind'], when(r['visit'])) for r in day if r['H'] >= 10])
print('10+ flips by day:', [sum(1 for v in range((d - 1) * 2000 + 1, d * 2000 + 1) if rows[v]['H'] >= 10) for d in range(1, 15)])
print('10+ flips in record to 28000:', sum(1 for v, r in rows.items() if v <= B and r['H'] >= 10), 'to end:', sum(1 for r in rows.values() if r['H'] >= 10))
print('4+ over in day:', sum(1 for r in day if r['H'] - r['F'] >= 4))
print('opened all:', all(r['opened'] for r in rows.values()), 'visits', len(rows), 'last', max(rows))
print('feelings:', {k: sum(1 for r in day if r['feeling'] == k) for k in ('good', 'bad', 'none')})
print('kinds:', {k: sum(1 for r in day if r['kind'] == k) for k in ('new', 'return', 'changed')})
print('door moves of 0.5+ in day:')
for r in day:
    m = mean(r, 'after', 1) - mean(r, 'before', 1)
    if abs(m) >= 0.5:
        print('   ', r['visit'], when(r['visit']), r['kind'], 'flips', r['H'], 'fewest', r['F'], r['feeling'], 'door %+.2f' % m,
              'cells', r['after'][1][0], r['after'][1][1])
print('door all 18 at 127 after N visits of day:', sum(1 for r in day if r['after'][1][0] == 127), 'lowest cell', min(r['after'][1][0] for r in day))
lm = sorted(((mean(r, 'after', 2) - mean(r, 'before', 2), r['visit']) for r in day), key=lambda x: -abs(x[0]))[:5]
print('largest lamp moves:', [('%+.2f' % m, v, when(v), rows[v]['after'][2][0], rows[v]['after'][2][1]) for m, v in lm])
print('lamp cells: start', rows[A]['before'][2][:2], 'end', rows[B]['after'][2][:2], 'lowest', min((r['after'][2][0], r['visit']) for r in day),
      'highest', max((r['after'][2][1], r['visit']) for r in day))
gap = [(r['after'][1][0] - r['after'][2][1], r['visit']) for r in day]
print('door least less lamp most: smallest', min(gap), when(min(gap)[1]), 'largest', max(gap), when(max(gap)[1]), 'under 50:', sum(1 for x in gap if x[0] < 50))
for name, i in (('my switch', 0), ('door', 1), ('lamp', 2), ('flipped last', 3), ('lamp changed', 4), ('not flipped yet', 5)):
    print('  %-16s at 26000: %s  at 28000: %s  at end %d: %s ; net over day %+.1f a cell' % (
        name, rows[26000]['after'][i][:2], rows[28000]['after'][i][:2], max(rows), rows[max(rows)]['after'][i][:2],
        mean(rows[28000], 'after', i) - mean(rows[26000], 'after', i)))
for v in (27021, 27026, 27048, 27039, 27184, 27583, 27824, 26722, 26815, 26797, 27598, 27614):
    r = rows[v]
    print('  ', v, when(v), 'room', r['room'], 'v', r['version'], r['kind'], 'n', r['n'], 'flips', r['H'], 'fewest', r['F'], 'touches', r['touches'], r['feeling'],
          'cap', r.get('cap'), 'lamp %+.2f' % (mean(r, 'after', 2) - mean(r, 'before', 2)), 'switch-on %+.2f' % (mean(r, 'after', 0) - mean(r, 'before', 0)),
          'not-flipped %+.2f' % (mean(r, 'after', 5) - mean(r, 'before', 5)), 'flipped-last %+.2f' % (mean(r, 'after', 3) - mean(r, 'before', 3)))
after = [rows[v] for v in rows if v > B]
print('after the day: visits', len(after), 'G', g(after), '10+ flips:', [(r['visit'], r['H']) for r in after if r['H'] >= 10],
      'most over:', max((r['H'] - r['F'], r['visit']) for r in after), 'at fewest', sum(1 for r in after if r['H'] == r['F']))

say = {}
for line in io.open(SAY, encoding='utf-8'):
    s = json.loads(line)
    if A <= s['visit'] <= B:
        say[s['visit']] = s
flips = lambda s: [x for x in s['steps'] if x[0] == 'f']
named = lambda f: set(f[4]) if f[2] == 1 and f[4] not in ('-', '?') else set()
print('say rows of the day:', len(say), 'first step shapes:', say[27824]['steps'][0], say[27824]['steps'][-1])
tot = yes = took = 0
for v, s in say.items():
    for f in flips(s):
        tot += 1
        if named(f):
            yes += 1
            took += 1 if str(f[6]) in named(f) else 0
print('day 14 flips', tot, 'with a door answer of yes', yes, 'she flipped such a switch', took, 'another', yes - took)
for v in (27021, 27026, 27039, 27184, 27583, 27824):
    fl = flips(say[v])
    print('  ', v, 'flips', len(fl), 'complete at all', all(f[2] == 1 for f in fl), 'door answers', [f[4] for f in fl], 'picks', [f[6] for f in fl])
