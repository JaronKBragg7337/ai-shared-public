"""Day numbers from the trace of Tessa Tally's saved life. Read only: it reads two kinds of files and prints.

    node agents/fable/helpers/tessa_trace.mjs            (lives her saved visits again; writes the trace)
    python agents/fable/helpers/tessa_trace_read.py [trace file]

For each of her days (2,000 rooms): flips against the fewest by kind of visit, how each of her eight numbers moved (in how
many visits, how far, in rooms she felt as good, bad or neither), every visit that moved her door answer number by half a
cell or more, every visit that moved her lamp answer number by 2 a cell or more, the smallest (door least less lamp most)
at ANY visit, and that row at each fine record against the smallest inside the hundred before it. A move is given as the
sum over her 18 skin cells (18 = one sixteenth in every cell) and "a cell" (that sum over 18).
"""
import io, json, sys, glob
P = sys.argv[1] if len(sys.argv) > 1 else 'C:/Users/lilli/AI-Shared/agents/fable/notes/tessa-trace/life.jsonl'
rows = [json.loads(l) for l in io.open(P, encoding='utf-8') if l.strip()]
NAMES = ['My switch is on', 'Door answer', 'Lamp answer', 'I flipped last', 'A lamp changed when I flipped', 'Not flipped yet', 'Some door answer is yes', 'Always']
DOOR, LAMP = 1, 2
d = lambda r, x: r['after'][x][2] - r['before'][x][2]
gap = lambda r: r['after'][DOOR][0] - r['after'][LAMP][1]

DAYS = range(1, (rows[-1]['visit'] - 1) // 2000 + 2)       # every day in the trace; the last one may be a part of a day
spread = lambda r: max(r['after'][x][1] - r['after'][x][0] for x in range(8))
for day in DAYS:
    rs = [r for r in rows if (day - 1) * 2000 < r['visit'] <= day * 2000]
    if not rs: continue
    print('\n======== day %d: visits %d to %d (%d)' % (day, rs[0]['visit'], rs[-1]['visit'], len(rs)))
    over = [r['H'] - r['F'] for r in rs]
    print('  at the fewest %d, one over %d, two or more over %d; most over the fewest: %d' % (sum(1 for o in over if o == 0), sum(1 for o in over if o == 1), sum(1 for o in over if o >= 2), max(over)))
    for k in ('new', 'return', 'changed'):
        ks = [r for r in rs if r['kind'] == k]
        H = sum(r['H'] for r in ks); F = sum(r['F'] for r in ks)
        print('  %-8s %5d visits: flips %d against %d (%.3f over the fewest a visit); at the fewest %d (%.0f in 100); touches %.2f; no touch %d' % (
            k, len(ks), H, F, (H - F) / len(ks), sum(1 for r in ks if r['H'] == r['F']), 100.0 * sum(1 for r in ks if r['H'] == r['F']) / len(ks), sum(r['touches'] for r in ks) / len(ks), sum(1 for r in ks if r['touches'] == 0)))
    # most bad in 200 visits in a row
    best = (0, 0)
    bad = [1 if r['feeling'] == 'bad' else 0 for r in rs]
    run = sum(bad[:200])
    best = (run, rs[0]['visit'])
    for i in range(200, len(bad)):
        run += bad[i] - bad[i - 200]
        if run > best[0]: best = (run, rs[i - 199]['visit'])
    print('  most bad in 200 visits in a row: %d, visits %d to %d' % (best[0], best[1], best[1] + 199))
    for x in range(8):
        mv = [r for r in rs if d(r, x) != 0]
        up = sum(d(r, x) for r in mv if d(r, x) > 0); dn = sum(d(r, x) for r in mv if d(r, x) < 0)
        big = [r for r in mv if abs(d(r, x)) >= 18]
        print('  %-30s start %4d..%4d end %4d..%4d; moved in %4d visits (up %+5d, down %+5d, net %+.1f a cell); by 1 a cell or more in %3d visits; in good %d, bad %d, neither %d' % (
            NAMES[x], rs[0]['before'][x][0], rs[0]['before'][x][1], rs[-1]['after'][x][0], rs[-1]['after'][x][1], len(mv), up, dn, (up + dn) / 18.0, len(big),
            sum(1 for r in mv if r['feeling'] == 'good'), sum(1 for r in mv if r['feeling'] == 'bad'), sum(1 for r in mv if r['feeling'] == 'none')))
    print('  DOOR: every visit that moved it by half a cell or more (9 of 18):')
    for r in rs:
        if abs(d(r, DOOR)) >= 9:
            print('    visit %5d room %5d v%d %-7s n=%d flips %2d (fewest %d, careful %.1f) touches %2d %-4s: door %+4d (%+.2f a cell) -> %d..%d ; lamp %+4d (%+.2f) -> %d..%d ; apart %d' % (
                r['visit'], r['room'], r['version'], r['kind'], r['n'], r['H'], r['F'], r['C'] or 0, r['touches'], r['feeling'], d(r, DOOR), d(r, DOOR) / 18.0, r['after'][DOOR][0], r['after'][DOOR][1],
                d(r, LAMP), d(r, LAMP) / 18.0, r['after'][LAMP][0], r['after'][LAMP][1], gap(r)))
    print('  LAMP: every visit that moved it by 2 a cell or more (36 of 18):')
    for r in rs:
        if abs(d(r, LAMP)) >= 36:
            print('    visit %5d room %5d v%d %-7s n=%d flips %2d (fewest %d, careful %.1f) touches %2d %-4s: lamp %+4d (%+.2f a cell) -> %d..%d ; door %+4d ; apart %d' % (
                r['visit'], r['room'], r['version'], r['kind'], r['n'], r['H'], r['F'], r['C'] or 0, r['touches'], r['feeling'], d(r, LAMP), d(r, LAMP) / 18.0, r['after'][LAMP][0], r['after'][LAMP][1], d(r, DOOR), gap(r)))
    late = [r for r in rs if r['visit'] >= 200]
    g = min(late, key=gap); print('  smallest door least less lamp most at ANY visit (from visit 200): %d at visit %d; largest %d' % (gap(g), g['visit'], max(gap(r) for r in late)))
    under = [r['visit'] for r in late if gap(r) < 44]
    print('  visits with the two under 44 apart: %d %s' % (len(under), ('(visits %d to %d)' % (under[0], under[-1])) if under else ''))
    m = max(rs, key=lambda r: r['after'][LAMP][1]); print('  largest lamp number: %d at visit %d; largest door number: %d at visit %d' % (m['after'][LAMP][1], m['visit'], max(r['after'][DOOR][1] for r in rs), max(rs, key=lambda r: r['after'][DOOR][1])['visit']))
    print('  hardest visits (most over the fewest):')
    for r in sorted(rs, key=lambda r: -(r['H'] - r['F']))[:5]:
        print('    visit %5d room %5d v%d %-7s n=%d flips %2d (fewest %d, careful %.1f) touches %2d %s' % (r['visit'], r['room'], r['version'], r['kind'], r['n'], r['H'], r['F'], r['C'] or 0, r['touches'], r['feeling']))
    # E5 at ANY visit: the widest gap between her 18 skin cells on one number (the design's line is 8: 9 would miss it)
    w = max(rs, key=spread)
    wx = max(range(8), key=lambda x: w['after'][x][1] - w['after'][x][0])
    print('  widest gap between her skin cells on one number at ANY visit: %d (%s, visit %d); visits with a gap of 7: %d, of 8: %d, of 9 or more: %d' % (
        spread(w), NAMES[wx], w['visit'], sum(1 for r in rs if spread(r) == 7), sum(1 for r in rs if spread(r) == 8), sum(1 for r in rs if spread(r) >= 9)))
    # her numbers at an end (127 or -127): since Monday 11/30/2026 her door answer number rests at the top
    for x in range(8):
        top = [r for r in rs if r['after'][x][1] >= 127 or r['after'][x][0] <= -127]
        if top:
            allin = sum(1 for r in rs if r['after'][x][0] >= 127 or r['after'][x][1] <= -127)
            print('  %s at an end: a cell at 127 or -127 after %d visits of the day (first: visit %d); all 18 cells there after %d; lowest cell of the day %d' % (
                NAMES[x], len(top), top[0]['visit'], allin, min(r['after'][x][0] for r in rs)))

# the gap at each hundred of day 2, against the smallest inside that hundred
print('\n======== door least less lamp most: at each fine record from day 2 on, and the smallest inside the hundred before it')
for a in range(2000, rows[-1]['visit'], 100):
    rs = [r for r in rows if a < r['visit'] <= a + 100]
    if len(rs) < 100: continue
    g = min(rs, key=gap)
    print('  %5d: door %3d..%3d lamp %3d..%3d apart %2d ; smallest inside: %2d at visit %d' % (a + 100, rs[-1]['after'][DOOR][0], rs[-1]['after'][DOOR][1], rs[-1]['after'][LAMP][0], rs[-1]['after'][LAMP][1], gap(rs[-1]), gap(g), g['visit']))

# fine records: widest gap per day
D = 'C:/Users/lilli/Projects/creature-second-data'
fine = []
for f in sorted(glob.glob(D + '/exports/record/*.json')):
    fine += json.load(io.open(f, encoding='utf-8')).get('fine', [])
for day in DAYS:
    fs = [f for f in fine if (day - 1) * 2000 < f['visit'] <= day * 2000]
    if fs:
        w = max(fs, key=lambda f: max(l['gap'] for l in f['links']))
        print('day %d: %d fine records; widest gap %d at visit %d; gap at the last (%d): %d' % (day, len(fs), max(l['gap'] for l in w['links']), w['visit'], fs[-1]['visit'], max(l['gap'] for l in fs[-1]['links'])))
# the trace against her own fine records: the same numbers?
bad = 0
by = dict((r['visit'], r) for r in rows)
for f in fine:
    r = by.get(f['visit'])
    if not r: continue
    for x in range(8):
        l = next(k for k in f['links'] if k['line'] == 16 + x)
        if (l['min'], l['max']) != (r['after'][x][0], r['after'][x][1]): bad += 1
print('the trace against her own %d fine records (8 numbers each): %s' % (len(fine), 'the same in all' if bad == 0 else 'NOT the same in %d' % bad))
