"""Extra reads for Tessa's fifth day (read only): the day room by room, her longest visit, the second climb, the gap, the feelings."""
import io, json, glob, time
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
when = lambda v: time.strftime('%a %m/%d %I:%M %p', time.localtime((BORN + v * 43200) / 1000.0))
END = rows[-1]['visit']


def G(rs):
    rs = [r for r in rs if r.get('kind') == 'new' and r['F'] >= 2 and r['C'] is not None]
    C = sum(r['C'] for r in rs); H = sum(r['H'] for r in rs); F = sum(r['F'] for r in rs)
    return len(rs), ((C - H) / (C - F) if C - F > 0 else float('nan'))


print('== by 100 visits, 7,801 to the end')
print(' visits        over/visit  fewest%  counted  G      bad%  good%  lamp-after   door-min  apart  not-flipped  lamp-changed  flipped-last  switch-on')
for a in range(7801, END + 1, 100):
    rs = [r for r in rows if a <= r['visit'] < a + 100]
    n, g = G(rs)
    e = rs[-1]['after']
    print(' %5d-%5d    %5.2f      %4.0f    %3d    %6.3f  %4.0f  %4.0f   %3d..%-3d     %3d      %3d    %3d..%-3d     %4d..%-4d    %4d..%-4d   %4d..%-4d' % (
        a, rs[-1]['visit'], sum(r['H'] - r['F'] for r in rs) / len(rs), 100.0 * sum(1 for r in rs if r['H'] == r['F']) / len(rs), n, g,
        100.0 * sum(1 for r in rs if r['feeling'] == 'bad') / len(rs), 100.0 * sum(1 for r in rs if r['feeling'] == 'good') / len(rs),
        e[LAMP][0], e[LAMP][1], e[DOOR][0], e[DOOR][0] - e[LAMP][1], e[5][0], e[5][1], e[4][0], e[4][1], e[3][0], e[3][1], e[0][0], e[0][1]))

print('\n== the rolling number of her window (her last 50 counted rooms), from visit 8,000')
cr = [r for r in rows if r['kind'] == 'new' and r['F'] >= 2 and r['C'] is not None]
roll = []
for i in range(49, len(cr)):
    w = cr[i - 49:i + 1]
    C = sum(r['C'] for r in w); H = sum(r['H'] for r in w); F = sum(r['F'] for r in w)
    roll.append(((C - H) / (C - F), cr[i]['visit']))
late = [x for x in roll if x[1] > 8000]
print('  lowest:', ['%.3f at %d (%s)' % (g, v, when(v)) for g, v in sorted(late)[:3]])
print('  lowest of her life after visit 300:', ['%.3f at %d' % (g, v) for g, v in sorted(x for x in roll if 300 < x[1])[:3]])
for line in (0.70, 0.80, 0.85):
    u = [x for x in late if x[0] < line]
    print('  under %.2f: %d counted rooms, from visit %s to visit %s' % (line, len(u), u[0][1] if u else None, u[-1][1] if u else None))
print('  at the end (visit %d): %.3f' % (roll[-1][1], roll[-1][0]))
print('  every 5th point from 9,400:', ['%d: %.3f' % (v, g) for g, v in late if v >= 9400][::5])

print('\n== visits 8,078 to the end with 4 or more flips over the fewest')
for r in rows:
    if r['visit'] >= 8078 and r['H'] - r['F'] >= 4:
        print('  visit %5d (%s) room %5d v%d %-7s n=%d flips %2d (fewest %d, careful %4.1f) touches %2d %-4s lamp %+5.1f -> %d..%d ; door %+4.1f ; not-flipped %+5.1f ; lamp-changed %+5.1f ; flipped-last %+5.1f ; switch-on %+5.1f' % (
            r['visit'], when(r['visit']), r['room'], r['version'], r['kind'], r['n'], r['H'], r['F'], r['C'] or 0, r['touches'], r['feeling'],
            d(r, LAMP) / 18.0, r['after'][LAMP][0], r['after'][LAMP][1], d(r, DOOR) / 18.0, d(r, 5) / 18.0, d(r, 4) / 18.0, d(r, 3) / 18.0, d(r, 0) / 18.0))

print('\n== her flips in her hardest visits of the day (from her record)')
for v in (9648, 9957, 9959, 8761, 8943):
    r = by[v]
    print('  visit %d (%s) room %d v%d %s n=%d touches %d cap %s flips %s' % (v, when(v), r['room'], r['version'], r['kind'], r['n'], r['touches'], r.get('cap'), r['flips']))
    fl = r['flips']
    print('     how often each switch: %s ; longest run of one switch: %d' % (dict((s, fl.count(s)) for s in sorted(set(fl))), max(len(list(g)) for g in __import__('itertools').groupby(fl)[0:0] or [[0]]) if False else max(sum(1 for _ in g) for k, g in __import__('itertools').groupby(fl))))
    print('     every visit to room %d: %s' % (r['room'], [(q['visit'], q['version'], q['kind'], q['H'], q['F']) for q in rec if q['room'] == r['room']]))
longest = sorted(((r['H'], r['visit']) for r in rec), reverse=True)[:6]
print('  the longest visits of her life (flips, visit):', longest)
print('  the most over the fewest of her life:', sorted(((r['H'] - r['F'], r['visit'], r['H'], r['F']) for r in rec), reverse=True)[:6])
print('  largest share of the cap used in her life:', sorted(((r['H'] / float(r['cap']), r['visit'], r['H'], r['cap']) for r in rec if r.get('cap')), reverse=True)[:4])

print('\n== her lamp number: how far it moved in rooms she felt as good, bad, neither (a cell), by day')
for day in range(1, 7):
    rs = [r for r in rows if (day - 1) * 2000 < r['visit'] <= day * 2000]
    if not rs: continue
    out = []
    for fe in ('good', 'bad', 'none'):
        ks = [r for r in rs if r['feeling'] == fe]
        out.append('%s: %d visits, up %+.1f, down %+.1f, net %+.1f' % (fe, len(ks), sum(max(0, d(r, LAMP)) for r in ks) / 18.0, sum(min(0, d(r, LAMP)) for r in ks) / 18.0, sum(d(r, LAMP) for r in ks) / 18.0))
    print('  day %d: %s' % (day, '; '.join(out)))
for a, b, name in ((8078, 9451, 'the fall after the turn'), (9452, 9663, 'the second climb'), (9664, END, 'after the second climb')):
    print('  the same for visits %d to %d (%s):' % (a, b, name))
    rs = [r for r in rows if a <= r['visit'] <= b]
    for fe in ('good', 'bad', 'none'):
        ks = [r for r in rs if r['feeling'] == fe]
        print('     %s: %d visits, moved in %d, up %+.1f, down %+.1f, net %+.1f' % (fe, len(ks), sum(1 for r in ks if d(r, LAMP)), sum(max(0, d(r, LAMP)) for r in ks) / 18.0, sum(min(0, d(r, LAMP)) for r in ks) / 18.0, sum(d(r, LAMP) for r in ks) / 18.0))
print('  feelings by 500 visits from 8,001: good/bad/neither in 100')
for a in range(8001, END + 1, 500):
    rs = [r for r in rows if a <= r['visit'] < a + 500]
    print('     %d-%d: %.0f / %.0f / %.0f' % (a, rs[-1]['visit'], 100.0 * sum(1 for r in rs if r['feeling'] == 'good') / len(rs), 100.0 * sum(1 for r in rs if r['feeling'] == 'bad') / len(rs), 100.0 * sum(1 for r in rs if r['feeling'] == 'none') / len(rs)))

print('\n== the gap between her 18 skin cells (E5): visits with a gap of 8, by number, in day 5 and in her life')
spread = lambda r, x: r['after'][x][1] - r['after'][x][0]
for x in range(6):
    vs = [r['visit'] for r in rows if spread(r, x) >= 8]
    v5 = [v for v in vs if 8000 < v <= 10000]
    if vs: print('  %s: life %d visits, first %d, last %d; day 5: %d visits%s; widest of her life %d' % (N[x], len(vs), vs[0], vs[-1], len(v5), (', %d (%s) to %d (%s)' % (v5[0], when(v5[0]), v5[-1], when(v5[-1]))) if v5 else '', max(spread(r, x) for r in rows)))
print('  widest of her life on any number: %d' % max(max(spread(r, x) for x in range(8)) for r in rows))

print('\n== her numbers after some visits')
for v in (8000, 8077, 8500, 9000, 9383, 9451, 9500, 9647, 9648, 9663, 9700, 9900, 9958, 9959, 10000, 10100, END):
    r = rows[v - 1]
    print('  visit %5d (%s): %s' % (v, when(v), '; '.join('%s %d..%d' % (N[x][:12], r['after'][x][0], r['after'][x][1]) for x in range(6))))
print('  lowest "I flipped last" of her life: %d at visit %d' % min((r['after'][3][0], r['visit']) for r in rows))
print('  lowest "A lamp changed" of her life: %d at visit %d' % min((r['after'][4][0], r['visit']) for r in rows))
print('  highest "My switch is on" since visit 1000: %d at visit %d' % max((r['after'][0][1], r['visit']) for r in rows if r['visit'] > 1000))
print('  lowest "Not flipped yet" since visit 1000: %d at visit %d' % min((r['after'][5][0], r['visit']) for r in rows if r['visit'] > 1000))
ap = [(r['after'][DOOR][0] - r['after'][LAMP][1], r['visit']) for r in rows if r['visit'] >= 8078]
print('  door least less lamp most since the turn (8,078 on): smallest %d at visit %d (%s); largest %d at visit %d' % (min(ap)[0], min(ap)[1], when(min(ap)[1]), max(ap)[0], max(ap)[1]))
print('     under 50 apart: %d visits; under 48: %d; under 47: %d' % (sum(1 for a in ap if a[0] < 50), sum(1 for a in ap if a[0] < 48), sum(1 for a in ap if a[0] < 47)))
lm = [(r['after'][LAMP][1], r['visit']) for r in rows if r['visit'] >= 8078]
print('  lamp number since the turn: largest %d at visit %d; smallest top %d at visit %d; at the end %d..%d' % (max(lm)[0], max(lm)[1], min(lm)[0], min(lm)[1], rows[-1]['after'][LAMP][0], rows[-1]['after'][LAMP][1]))

print('\n== day 5 in parts (and with her longest visit left out)')
for a, b, skip in ((8001, 10000, ()), (8001, 10000, (9648,)), (8001, 8076, ()), (8078, 10000, ()), (8078, 10000, (9648,)), (8001, 9500, ()), (9501, 10000, ()), (9501, 10000, (9648,)), (9610, 10163, ()), (9610, 10163, (9648,)), (9649, 10000, ()), (9960, END, ()), (10001, END, ())):
    rs = [r for r in rows if a <= r['visit'] <= b and r['visit'] not in skip]
    n, g = G(rs)
    print('  visits %5d-%5d%s (%4d): %3d counted rooms, G %.3f; over the fewest %.3f a visit; at the fewest %.1f in 100; bad %.1f in 100; by kind over/visit: %s' % (
        a, b, ' without %s' % (skip,) if skip else '', len(rs), n, g, sum(r['H'] - r['F'] for r in rs) / len(rs), 100.0 * sum(1 for r in rs if r['H'] == r['F']) / len(rs), 100.0 * sum(1 for r in rs if r['feeling'] == 'bad') / len(rs),
        ', '.join('%s %.2f (%d)' % (k, sum(r['H'] - r['F'] for r in rs if r['kind'] == k) / max(1, sum(1 for r in rs if r['kind'] == k)), sum(1 for r in rs if r['kind'] == k)) for k in ('new', 'return', 'changed'))))
print('  counted rooms of day 5 where she needed more flips than the careful way: %s' % [(r['visit'], r['H'], r['F'], round(r['C'], 1)) for r in rows if 8000 < r['visit'] <= 10000 and r['kind'] == 'new' and r['F'] >= 2 and r['C'] is not None and r['H'] > r['C']])
for day in range(1, 6):
    rs = [r for r in rows if (day - 1) * 2000 < r['visit'] <= day * 2000 and r['kind'] == 'new' and r['F'] >= 2 and r['C'] is not None]
    print('  day %d: counted rooms %d; she needed more than the careful way in %d; 4 or more over the fewest in %d of all 2,000 visits' % (day, len(rs), sum(1 for r in rs if r['H'] > r['C']), sum(1 for r in rows if (day - 1) * 2000 < r['visit'] <= day * 2000 and r['H'] - r['F'] >= 4)))
