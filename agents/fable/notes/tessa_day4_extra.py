"""Extra reads for Tessa's fourth day (read only): the weak stretch room by room, the turn, the gap, the feelings."""
import io, json, glob
T = 'C:/Users/lilli/AI-Shared/agents/fable/notes/tessa-trace/life.jsonl'
D = 'C:/Users/lilli/Projects/creature-second-data'
rows = [json.loads(l) for l in io.open(T, encoding='utf-8') if l.strip()]
N = ['My switch is on', 'Door answer', 'Lamp answer', 'I flipped last', 'A lamp changed when I flipped', 'Not flipped yet', 'Some door answer is yes', 'Always']
DOOR, LAMP = 1, 2
d = lambda r, x: r['after'][x][2] - r['before'][x][2]
rec = []
for f in sorted(glob.glob(D + '/exports/record/*.json')):
    rec += json.load(io.open(f, encoding='utf-8'))['rows']
by = dict((r['visit'], r) for r in rec)
BORN = 1795832122755
import time
when = lambda v: time.strftime('%a %m/%d %I:%M %p', time.localtime((BORN + v * 43200) / 1000.0))


def G(rs):
    rs = [r for r in rs if r.get('kind') == 'new' and r['F'] >= 2 and r['C'] is not None]
    C = sum(r['C'] for r in rs); H = sum(r['H'] for r in rs); F = sum(r['F'] for r in rs)
    return len(rs), ((C - H) / (C - F) if C - F > 0 else float('nan'))


print('== by 100 visits, 6,801 to the end')
print(' visits        over/visit  fewest%  counted  G      bad%  good%  lamp-after   door-min  apart  not-flipped  lamp-changed  flipped-last  switch-on')
for a in range(6801, rows[-1]['visit'] + 1, 100):
    rs = [r for r in rows if a <= r['visit'] < a + 100]
    n, g = G(rs)
    e = rs[-1]['after']
    print(' %5d-%5d    %5.2f      %4.0f    %3d    %6.3f  %4.0f  %4.0f   %3d..%-3d     %3d      %3d    %3d..%-3d     %4d..%-4d    %4d..%-4d   %4d..%-4d' % (
        a, rs[-1]['visit'], sum(r['H'] - r['F'] for r in rs) / len(rs), 100.0 * sum(1 for r in rs if r['H'] == r['F']) / len(rs), n, g,
        100.0 * sum(1 for r in rs if r['feeling'] == 'bad') / len(rs), 100.0 * sum(1 for r in rs if r['feeling'] == 'good') / len(rs),
        e[LAMP][0], e[LAMP][1], e[DOOR][0], e[DOOR][0] - e[LAMP][1], e[5][0], e[5][1], e[4][0], e[4][1], e[3][0], e[3][1], e[0][0], e[0][1]))

print('\n== the rolling number of her window (her last 50 counted rooms), lowest points from visit 6,000')
cr = [r for r in rows if r['kind'] == 'new' and r['F'] >= 2 and r['C'] is not None]
roll = []
for i in range(49, len(cr)):
    w = cr[i - 49:i + 1]
    C = sum(r['C'] for r in w); H = sum(r['H'] for r in w); F = sum(r['F'] for r in w)
    roll.append(((C - H) / (C - F), cr[i]['visit']))
late = [x for x in roll if x[1] >= 6000]
print('  lowest:', ['%.3f at %d (%s)' % (g, v, when(v)) for g, v in sorted(late)[:3]])
print('  lowest of her life after visit 300 before visit 7000:', ['%.3f at %d' % (g, v) for g, v in sorted(x for x in roll if 300 < x[1] < 7000)[:2]])
under = [x for x in late if x[0] < 0.80]
print('  under 0.80 from visit %s to visit %s (%d counted rooms)' % (under[0][1] if under else None, under[-1][1] if under else None, len(under)))
under85 = [x for x in late if x[0] < 0.85]
print('  under 0.85 from visit %s to visit %s' % (under85[0][1] if under85 else None, under85[-1][1] if under85 else None))
print('  at the end (visit %d): %.3f' % (roll[-1][1], roll[-1][0]))
print('  every 5th point from 7,600:', ['%d: %.3f' % (v, g) for g, v in late if v >= 7600][::5])

print('\n== visits 7,000 to the end with 4 or more flips over the fewest')
for r in rows:
    if r['visit'] >= 7000 and r['H'] - r['F'] >= 4:
        print('  visit %5d (%s) room %5d v%d %-7s n=%d flips %2d (fewest %d, careful %4.1f) touches %2d %-4s lamp %+5.1f -> %d..%d ; door %+4.1f ; not-flipped %+5.1f ; lamp-changed %+5.1f ; flipped-last %+5.1f ; switch-on %+5.1f' % (
            r['visit'], when(r['visit']), r['room'], r['version'], r['kind'], r['n'], r['H'], r['F'], r['C'] or 0, r['touches'], r['feeling'],
            d(r, LAMP) / 18.0, r['after'][LAMP][0], r['after'][LAMP][1], d(r, DOOR) / 18.0, d(r, 5) / 18.0, d(r, 4) / 18.0, d(r, 3) / 18.0, d(r, 0) / 18.0))

print('\n== her flips in her hardest visits (from her record)')
for v in (7716, 7799, 8059, 8066, 8077):
    r = by[v]
    print('  visit %d room %d v%d %s n=%d touches %d flips %s' % (v, r['room'], r['version'], r['kind'], r['n'], r['touches'], r['flips']))
print('  every visit to room 4857:', [(r['visit'], r['version'], r['kind'], r['H'], r['F']) for r in rec if r['room'] == 4857])
print('  every visit to room 4637:', [(r['visit'], r['version'], r['kind'], r['H'], r['F']) for r in rec if r['room'] == 4637])
print('  every visit to room 4687:', [(r['visit'], r['version'], r['kind'], r['H'], r['F']) for r in rec if r['room'] == 4687])

print('\n== her lamp number: how far it moved in rooms she felt as good, bad, neither (a cell), by day')
for day in range(1, 6):
    rs = [r for r in rows if (day - 1) * 2000 < r['visit'] <= day * 2000]
    if not rs: continue
    out = []
    for fe in ('good', 'bad', 'none'):
        ks = [r for r in rs if r['feeling'] == fe]
        out.append('%s: %d visits, up %+.1f, down %+.1f, net %+.1f' % (fe, len(ks), sum(max(0, d(r, LAMP)) for r in ks) / 18.0, sum(min(0, d(r, LAMP)) for r in ks) / 18.0, sum(d(r, LAMP) for r in ks) / 18.0))
    print('  day %d: %s' % (day, '; '.join(out)))
print('  the same for visits 7,301 to 7,860 (the climb from 79 to 94):')
rs = [r for r in rows if 7300 < r['visit'] <= 7860]
for fe in ('good', 'bad', 'none'):
    ks = [r for r in rs if r['feeling'] == fe]
    print('     %s: %d visits, moved in %d, up %+.1f, down %+.1f, net %+.1f' % (fe, len(ks), sum(1 for r in ks if d(r, LAMP)), sum(max(0, d(r, LAMP)) for r in ks) / 18.0, sum(min(0, d(r, LAMP)) for r in ks) / 18.0, sum(d(r, LAMP) for r in ks) / 18.0))
print('  feelings by 500 visits from 6,001: good/bad/neither in 100')
for a in range(6001, rows[-1]['visit'] + 1, 500):
    rs = [r for r in rows if a <= r['visit'] < a + 500]
    print('     %d-%d: %.0f / %.0f / %.0f' % (a, rs[-1]['visit'], 100.0 * sum(1 for r in rs if r['feeling'] == 'good') / len(rs), 100.0 * sum(1 for r in rs if r['feeling'] == 'bad') / len(rs), 100.0 * sum(1 for r in rs if r['feeling'] == 'none') / len(rs)))

print('\n== the gap between her 18 skin cells (E5): visits with a gap of 8, by number')
spread = lambda r, x: r['after'][x][1] - r['after'][x][0]
for x in range(6):
    vs = [r['visit'] for r in rows if spread(r, x) >= 8]
    if vs: print('  %s: %d visits, first %d (%s), last %d; widest %d' % (N[x], len(vs), vs[0], when(vs[0]), vs[-1], max(spread(r, x) for r in rows)))
print('  widest of her life on any number: %d' % max(max(spread(r, x) for x in range(8)) for r in rows))

print('\n== her numbers after visits 6000, 6500, 7000, 7500, 7856, 8000, 8076, 8077, 8242')
for v in (6000, 6500, 7000, 7500, 7856, 8000, 8076, 8077, 8242):
    r = rows[v - 1]
    print('  visit %5d (%s): %s' % (v, when(v), '; '.join('%s %d..%d' % (N[x][:12], r['after'][x][0], r['after'][x][1]) for x in range(6))))
print('  lowest "I flipped last" of her life: %d at visit %d' % min((r['after'][3][0], r['visit']) for r in rows))
print('  largest lamp number of her life: %d, first at visit %d; visits with the two under 32 apart: %s' % (max(r['after'][LAMP][1] for r in rows), next(r['visit'] for r in rows if r['after'][LAMP][1] >= max(q['after'][LAMP][1] for q in rows)),
      [r['visit'] for r in rows if r['visit'] > 200 and r['after'][DOOR][0] - r['after'][LAMP][1] < 32][:1] + [len([r for r in rows if r['visit'] > 200 and r['after'][DOOR][0] - r['after'][LAMP][1] < 32])]))
u44 = [r['visit'] for r in rows if r['visit'] > 7000 and r['after'][DOOR][0] - r['after'][LAMP][1] < 44]
print('  under 44 apart since visit 7,000: %d visits, %d to %d' % (len(u44), u44[0], u44[-1]))
u36 = [r['visit'] for r in rows if r['visit'] > 7000 and r['after'][DOOR][0] - r['after'][LAMP][1] <= 35]
print('  35 or less apart: %d visits, %d to %d' % (len(u36), u36[0], u36[-1]))

print('\n== day 4 in two parts')
for a, b in ((6001, 7500), (7501, 8000), (7626, 8076), (7701, 7860), (8078, rows[-1]['visit']), (8001, rows[-1]['visit'])):
    rs = [r for r in rows if a <= r['visit'] <= b]
    n, g = G(rs)
    print('  visits %5d-%5d (%4d): %3d counted rooms, G %.3f; over the fewest %.3f a visit; at the fewest %.1f in 100; bad %.1f in 100; by kind over/visit: %s' % (
        a, b, len(rs), n, g, sum(r['H'] - r['F'] for r in rs) / len(rs), 100.0 * sum(1 for r in rs if r['H'] == r['F']) / len(rs), 100.0 * sum(1 for r in rs if r['feeling'] == 'bad') / len(rs),
        ', '.join('%s %.2f (%d)' % (k, sum(r['H'] - r['F'] for r in rs if r['kind'] == k) / max(1, sum(1 for r in rs if r['kind'] == k)), sum(1 for r in rs if r['kind'] == k)) for k in ('new', 'return', 'changed'))))
