"""Extra reads for Tessa's third day (read only): the top, the gap between her cells at any visit, the shadow by 500."""
import io, json, glob, os, time
T = 'C:/Users/lilli/AI-Shared/agents/fable/notes/tessa-trace/life.jsonl'
D = 'C:/Users/lilli/Projects/creature-second-data'
rows = [json.loads(l) for l in io.open(T, encoding='utf-8') if l.strip()]
NAMES = ['My switch is on', 'Door answer', 'Lamp answer', 'I flipped last', 'A lamp changed when I flipped', 'Not flipped yet', 'Some door answer is yes', 'Always']
DOOR, LAMP = 1, 2
rec = []
for f in sorted(glob.glob(D + '/exports/record/*.json')):
    rec += json.load(io.open(f, encoding='utf-8'))['rows']
rec.sort(key=lambda r: r['visit'])
by = dict((r['visit'], r) for r in rec)
print('a record row:', json.dumps(rec[4706])[:400])


def when(v):
    w = by[v].get('wake')
    if isinstance(w, dict): w = w.get('at')
    if isinstance(w, (int, float)):
        return time.strftime('%A %m/%d %I:%M:%S %p', time.localtime(w / 1000.0))
    return str(w)


def G(rs, key='H'):
    rs = [r for r in rs if r.get('kind') == 'new' and r['F'] >= 2 and r['C'] is not None]
    C = sum(r['C'] for r in rs); H = sum(r[key] for r in rs); F = sum(r['F'] for r in rs)
    return len(rs), ((C - H) / (C - F) if C - F > 0 else None)


print('\n== the top (127)')
first_hi = next(r for r in rows if r['after'][DOOR][1] >= 127)
first_all = next(r for r in rows if r['after'][DOOR][0] >= 127)
print('first cell at 127: visit %d (%s); door after: %s' % (first_hi['visit'], when(first_hi['visit']), first_hi['after'][DOOR]))
print('all 18 at 127: visit %d (%s); door after: %s' % (first_all['visit'], when(first_all['visit']), first_all['after'][DOOR]))
print('every visit that moved her door number from visit %d on:' % first_hi['visit'])
for r in rows:
    if r['visit'] >= first_hi['visit'] and r['after'][DOOR][2] != r['before'][DOOR][2]:
        print('   visit %5d room %5d v%d %-7s n=%d flips %2d (fewest %d) touches %2d %-4s: door %+3d -> %d..%d (sum %d of 2286) ; lamp %+4d -> %d..%d   %s' % (
            r['visit'], r['room'], r['version'], r['kind'], r['n'], r['H'], r['F'], r['touches'], r['feeling'], r['after'][DOOR][2] - r['before'][DOOR][2], r['after'][DOOR][0], r['after'][DOOR][1], r['after'][DOOR][2],
            r['after'][LAMP][2] - r['before'][LAMP][2], r['after'][LAMP][0], r['after'][LAMP][1], when(r['visit'])))
after = [r for r in rows if r['visit'] >= first_all['visit']]
print('from visit %d to %d: visits with all 18 at 127: %d of %d; lowest cell in that time: %d' % (first_all['visit'], rows[-1]['visit'], sum(1 for r in after if r['after'][DOOR][0] == 127), len(after), min(r['after'][DOOR][0] for r in after)))
print('other numbers: any at 127 or -127 ever? %s' % [(NAMES[x], max(r['after'][x][1] for r in rows), min(r['after'][x][0] for r in rows)) for x in range(8)])

print('\n== G on counted rooms around the top')
for a, b in ((4001, first_hi['visit'] - 1), (first_hi['visit'], 6000), (4001, first_all['visit'] - 1), (first_all['visit'], 6000), (first_all['visit'], rows[-1]['visit']), (3001, 4000), (4001, 6000), (6001, rows[-1]['visit'])):
    rs = [r for r in rows if a <= r['visit'] <= b]
    n, g = G(rs)
    H = sum(r['H'] for r in rs); F = sum(r['F'] for r in rs)
    print('   visits %5d-%5d (%4d): %3d counted rooms, G %.3f; flips %d against %d (%.3f over a visit); at the fewest %.1f in 100; bad %.1f in 100; ran out %d' % (
        a, b, len(rs), n, g, H, F, (H - F) / len(rs), 100.0 * sum(1 for r in rs if r['H'] == r['F']) / len(rs), 100.0 * sum(1 for r in rs if r['feeling'] == 'bad') / len(rs), sum(1 for r in rs if not r['opened'])))

print('\n== widest gap between her 18 skin cells on one number, at ANY visit, by day (the design line is 8)')
for day in (1, 2, 3, 4):
    rs = [r for r in rows if (day - 1) * 2000 < r['visit'] <= day * 2000]
    if not rs: continue
    out = []
    for x in range(6):
        m = max(rs, key=lambda r: r['after'][x][1] - r['after'][x][0])
        out.append('%s %d (visit %d)' % (NAMES[x], m['after'][x][1] - m['after'][x][0], m['visit']))
    print('  day %d: %s' % (day, '; '.join(out)))
    w = max(max(r['after'][x][1] - r['after'][x][0] for x in range(8)) for r in rs)
    n7 = sum(1 for r in rs if max(r['after'][x][1] - r['after'][x][0] for x in range(8)) >= 7)
    print('     widest of all: %d; visits with a gap of 7 or more: %d; of 8 or more: %d; of 9 or more: %d' % (w, n7, sum(1 for r in rs if max(r['after'][x][1] - r['after'][x][0] for x in range(8)) >= 8), sum(1 for r in rs if max(r['after'][x][1] - r['after'][x][0] for x in range(8)) >= 9)))

print('\n== her numbers at the end of each day (after visits 2000, 4000, 6000) and now')
for v in (2000, 4000, 4500, 5000, 5500, 6000, rows[-1]['visit']):
    r = rows[v - 1]
    print('  visit %5d: %s' % (v, '; '.join('%s %d..%d' % (NAMES[x][:14], r['after'][x][0], r['after'][x][1]) for x in range(6))))

print('\n== the shadow that cannot read, by 500 visits')
none = [json.loads(l) for l in io.open(D + '/shadows/results-none.jsonl', encoding='utf-8') if l.strip()]
kind = dict((r['visit'], r['kind']) for r in rec)
for a in range(1, none[-1]['visit'] + 1, 500):
    rs = [dict(x, kind=kind.get(x['visit'])) for x in none if a <= x['visit'] < a + 500]
    n, gs = G(rs, 'H'); _, gh = G(rs, 'herH')
    out = sum(1 for x in rs if not x['opened'])
    C = sum(x['C'] for x in rs if x['C'] is not None)
    print('  visits %5d-%5d (%3d): shadow flips %5d (%.2f a visit), careful searcher %.0f (%.2f), hers %4d; shadow ran out %3d; counted %3d: shadow G %+.3f, she %.3f; most flips in one visit %d' % (
        a, rs[-1]['visit'], len(rs), sum(x['H'] for x in rs), sum(x['H'] for x in rs) / len(rs), C, C / len(rs), sum(x['herH'] for x in rs), out, n, gs, gh, max(x['H'] for x in rs)))
print('  the shadow ran out, by day:', [sum(1 for x in none if (d - 1) * 2000 < x['visit'] <= d * 2000 and not x['opened']) for d in (1, 2, 3, 4)])
print('  a shadow row:', json.dumps(none[-1]))
# the flips of a run-out by room size
for d in (1, 2, 3):
    rs = [x for x in none if (d - 1) * 2000 < x['visit'] <= d * 2000]
    outs = [x for x in rs if not x['opened']]
    print('  day %d: run-outs %d: by n %s; flips in run-outs %d (%.1f each); flips in the rest %d (%.2f a visit)' % (
        d, len(outs), dict((n, sum(1 for x in outs if x['n'] == n)) for n in (3, 4, 5)), sum(x['H'] for x in outs), (sum(x['H'] for x in outs) / len(outs)) if outs else 0,
        sum(x['H'] for x in rs if x['opened']), sum(x['H'] for x in rs if x['opened']) / max(1, sum(1 for x in rs if x['opened']))))
