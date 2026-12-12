"""READ ONLY. One check of the numbers named in the draft of her thirteenth day, from her record lived again."""
import io, json, re, sys, datetime
L = 'C:/Users/lilli/AI-Shared/agents/fable/notes/tessa-trace/life.jsonl'
S = sys.argv[1]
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


A, B = 24001, 26000
day = [rows[v] for v in range(A, B + 1)]
cnt = [r for r in day if r['kind'] == 'new' and r['F'] >= 2]
C = sum(r['C'] for r in cnt); H = sum(r['H'] for r in cnt); F = sum(r['F'] for r in cnt)
print('day 13 G %.3f on %d' % ((C - H) / (C - F), len(cnt)))
allc = [r for v, r in rows.items() if v <= B and r['kind'] == 'new' and r['F'] >= 2]
C = sum(r['C'] for r in allc); H = sum(r['H'] for r in allc); F = sum(r['F'] for r in allc)
print('13 days G %.3f on %d' % ((C - H) / (C - F), len(allc)))
print('flips', sum(r['H'] for r in day), 'fewest', sum(r['F'] for r in day), 'at fewest', sum(1 for r in day if r['H'] == r['F']))
print('10+ flips in day:', [(r['visit'], r['H'], r['F'], when(r['visit'])) for r in day if r['H'] >= 10])
print('10+ flips in record to 26000:', sum(1 for v, r in rows.items() if v <= B and r['H'] >= 10), 'to end:', sum(1 for r in rows.values() if r['H'] >= 10))
print('4+ over in day:', sum(1 for r in day if r['H'] - r['F'] >= 4))
print('opened all:', all(r['opened'] for r in rows.values()))
print('door moves of 0.5+ in day:')
for r in day:
    m = mean(r, 'after', 1) - mean(r, 'before', 1)
    if abs(m) >= 0.5:
        print('   ', r['visit'], when(r['visit']), r['kind'], 'flips', r['H'], 'fewest', r['F'], r['feeling'], 'door %+.2f' % m,
              'cells', r['after'][1][0], r['after'][1][1])
print('door all 18 at 127 after N visits of day:', sum(1 for r in day if r['after'][1][0] == 127), 'lowest cell', min(r['after'][1][0] for r in day))
lm = sorted(((mean(r, 'after', 2) - mean(r, 'before', 2), r['visit']) for r in day), key=lambda x: -abs(x[0]))[:6]
print('largest lamp moves:', [('%+.2f' % m, v, when(v), rows[v]['after'][2][0], rows[v]['after'][2][1]) for m, v in lm])
print('lamp cells: start', rows[A]['before'][2][:2], 'end', rows[B]['after'][2][:2], 'lowest', min((r['after'][2][0], r['visit']) for r in day),
      'highest', max((r['after'][2][1], r['visit']) for r in day))
gap = [(r['after'][1][0] - r['after'][2][1], r['visit']) for r in day]
print('door least less lamp most: smallest', min(gap), 'largest', max(gap))
for name, i in (('my switch', 0), ('door', 1), ('lamp', 2), ('flipped last', 3), ('lamp changed', 4), ('not flipped yet', 5)):
    print('  %-16s at 24000: %s  at 26000: %s  at end %d: %s' % (name, rows[24000]['after'][i][:2], rows[26000]['after'][i][:2], max(rows), rows[max(rows)]['after'][i][:2]))
for v in (25513, 25475, 25792, 24850, 24022, 25091, 25454, 25963, 25505, 25503, 25522, 25490, 25589, 25654, 25081, 25175, 25459, 24593):
    r = rows[v]
    print('  ', v, when(v), 'room', r['room'], 'v', r['version'], r['kind'], 'n', r['n'], 'flips', r['H'], 'fewest', r['F'], 'touches', r['touches'], r['feeling'],
          'lamp %+.2f' % (mean(r, 'after', 2) - mean(r, 'before', 2)), 'switch-on %+.2f' % (mean(r, 'after', 0) - mean(r, 'before', 0)))
after = [rows[v] for v in rows if v > B]
cnt = [r for r in after if r['kind'] == 'new' and r['F'] >= 2]
C = sum(r['C'] for r in cnt); H = sum(r['H'] for r in cnt); F = sum(r['F'] for r in cnt)
print('after the day: visits', len(after), 'G %.3f on %d' % ((C - H) / (C - F), len(cnt)), '10+ flips:', [(r['visit'], r['H']) for r in after if r['H'] >= 10],
      'most over:', max((r['H'] - r['F'], r['visit']) for r in after))
