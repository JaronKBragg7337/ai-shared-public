"""Extra reads for Tessa's sixth day (read only): the day room by room, her longest visits, the third climb, the gap, the feelings."""
import io, json, glob, time, itertools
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
A, B, DAY = 10001, 12000, 6


def G(rs):
    rs = [r for r in rs if r.get('kind') == 'new' and r['F'] >= 2 and r['C'] is not None]
    C = sum(r['C'] for r in rs); H = sum(r['H'] for r in rs); F = sum(r['F'] for r in rs)
    return len(rs), ((C - H) / (C - F) if C - F > 0 else float('nan'))


print('== by 100 visits, 9,801 to the end')
print(' visits        over/visit  fewest%  counted  G      bad%  good%  lamp-after   door-min  apart  not-flipped  lamp-changed  flipped-last  switch-on')
for a in range(9801, END + 1, 100):
    rs = [r for r in rows if a <= r['visit'] < a + 100]
    n, g = G(rs)
    e = rs[-1]['after']
    print(' %5d-%5d    %5.2f      %4.0f    %3d    %6.3f  %4.0f  %4.0f   %3d..%-3d     %3d      %3d    %3d..%-3d     %4d..%-4d    %4d..%-4d   %4d..%-4d' % (
        a, rs[-1]['visit'], sum(r['H'] - r['F'] for r in rs) / len(rs), 100.0 * sum(1 for r in rs if r['H'] == r['F']) / len(rs), n, g,
        100.0 * sum(1 for r in rs if r['feeling'] == 'bad') / len(rs), 100.0 * sum(1 for r in rs if r['feeling'] == 'good') / len(rs),
        e[LAMP][0], e[LAMP][1], e[DOOR][0], e[DOOR][0] - e[LAMP][1], e[5][0], e[5][1], e[4][0], e[4][1], e[3][0], e[3][1], e[0][0], e[0][1]))

print('\n== the rolling number of her window (her last 50 counted rooms), from visit 10,000')
cr = [r for r in rows if r['kind'] == 'new' and r['F'] >= 2 and r['C'] is not None]
roll = []
for i in range(49, len(cr)):
    w = cr[i - 49:i + 1]
    C = sum(r['C'] for r in w); H = sum(r['H'] for r in w); F = sum(r['F'] for r in w)
    roll.append(((C - H) / (C - F), cr[i]['visit']))
late = [x for x in roll if x[1] > 10000]
print('  lowest:', ['%.3f at %d (%s)' % (g, v, when(v)) for g, v in sorted(late)[:3]])
print('  highest:', ['%.3f at %d (%s)' % (g, v, when(v)) for g, v in sorted(late, reverse=True)[:3]])
print('  highest of her life after visit 300:', ['%.3f at %d' % (g, v) for g, v in sorted((x for x in roll if 300 < x[1]), reverse=True)[:3]])
for line in (0.80, 0.85, 0.88):
    u = [x for x in late if x[0] < line]
    print('  under %.2f: %d counted rooms, from visit %s to visit %s' % (line, len(u), u[0][1] if u else None, u[-1][1] if u else None))
print('  at the end (visit %d): %.3f' % (roll[-1][1], roll[-1][0]))
print('  every 5th point from 11,700:', ['%d: %.3f' % (v, g) for g, v in late if v >= 11700][::5])

print('\n== visits 10,001 to the end with 4 or more flips over the fewest')
for r in rows:
    if r['visit'] >= A and r['H'] - r['F'] >= 4:
        print('  visit %5d (%s) room %5d v%d %-7s n=%d flips %2d (fewest %d, careful %4.1f) touches %2d %-4s lamp %+5.1f -> %d..%d ; door %+4.1f ; not-flipped %+5.1f ; lamp-changed %+5.1f ; flipped-last %+5.1f ; switch-on %+5.1f' % (
            r['visit'], when(r['visit']), r['room'], r['version'], r['kind'], r['n'], r['H'], r['F'], r['C'] or 0, r['touches'], r['feeling'],
            d(r, LAMP) / 18.0, r['after'][LAMP][0], r['after'][LAMP][1], d(r, DOOR) / 18.0, d(r, 5) / 18.0, d(r, 4) / 18.0, d(r, 3) / 18.0, d(r, 0) / 18.0))

print('\n== every visit from 10,243 to 10,310 that moved a number by 2 a cell or more')
for r in rows:
    if 10243 <= r['visit'] <= 10310 and any(abs(d(r, x)) >= 36 for x in range(6)):
        print('  visit %5d (%s) room %5d v%d %-7s n=%d flips %2d (fewest %d) touches %2d %-4s: %s' % (
            r['visit'], when(r['visit']), r['room'], r['version'], r['kind'], r['n'], r['H'], r['F'], r['touches'], r['feeling'],
            '; '.join('%s %+.1f -> %d..%d' % (N[x][:14], d(r, x) / 18.0, r['after'][x][0], r['after'][x][1]) for x in range(6) if d(r, x))))

print('\n== her flips in her hardest visits of the day (from her record)')
for v in (11851, 10077, 10660, 11303, 10011, 11951, 11999, 11772):
    r = by[v]
    print('  visit %d (%s) room %d v%d %s n=%d touches %d cap %s flips %s' % (v, when(v), r['room'], r['version'], r['kind'], r['n'], r['touches'], r.get('cap'), r['flips']))
    fl = r['flips']
    print('     how often each switch: %s ; longest run of one switch: %d' % (dict((s, fl.count(s)) for s in sorted(set(fl))), max(sum(1 for _ in g) for k, g in itertools.groupby(fl))))
    print('     every visit to room %d: %s' % (r['room'], [(q['visit'], q['version'], q['kind'], q['H'], q['F']) for q in rec if q['room'] == r['room']]))
print('  the longest visits of her life (flips, visit):', sorted(((r['H'], r['visit']) for r in rec), reverse=True)[:8])
print('  the most over the fewest of her life:', sorted(((r['H'] - r['F'], r['visit'], r['H'], r['F']) for r in rec), reverse=True)[:8])
print('  visits of her record with 10 or more flips:', [(r['visit'], r['H'], r['F']) for r in rec if r['H'] >= 10])
print('  largest share of the cap used in her life:', sorted(((r['H'] / float(r['cap']), r['visit'], r['H'], r['cap']) for r in rec if r.get('cap')), reverse=True)[:4])

print('\n== her lamp number: how far it moved in rooms she felt as good, bad, neither (a cell), by day')
for day in range(1, 8):
    rs = [r for r in rows if (day - 1) * 2000 < r['visit'] <= day * 2000]
    if not rs: continue
    out = []
    for fe in ('good', 'bad', 'none'):
        ks = [r for r in rs if r['feeling'] == fe]
        out.append('%s: %d visits, up %+.1f, down %+.1f, net %+.1f' % (fe, len(ks), sum(max(0, d(r, LAMP)) for r in ks) / 18.0, sum(min(0, d(r, LAMP)) for r in ks) / 18.0, sum(d(r, LAMP) for r in ks) / 18.0))
    print('  day %d: %s' % (day, '; '.join(out)))
for a, b, name in ((9960, 10254, 'the fall after the second turn'), (10255, 11200, 'the slow middle'), (11201, 11850, 'before the long visit'), (11851, 11999, 'the third climb'), (12000, END, 'after it')):
    print('  the same for visits %d to %d (%s):' % (a, b, name))
    rs = [r for r in rows if a <= r['visit'] <= b]
    for fe in ('good', 'bad', 'none'):
        ks = [r for r in rs if r['feeling'] == fe]
        print('     %s: %d visits, moved in %d, up %+.1f, down %+.1f, net %+.1f' % (fe, len(ks), sum(1 for r in ks if d(r, LAMP)), sum(max(0, d(r, LAMP)) for r in ks) / 18.0, sum(min(0, d(r, LAMP)) for r in ks) / 18.0, sum(d(r, LAMP) for r in ks) / 18.0))
print('  feelings by 500 visits from 10,001: good/bad/neither in 100')
for a in range(A, END + 1, 500):
    rs = [r for r in rows if a <= r['visit'] < a + 500]
    print('     %d-%d: %.0f / %.0f / %.0f' % (a, rs[-1]['visit'], 100.0 * sum(1 for r in rs if r['feeling'] == 'good') / len(rs), 100.0 * sum(1 for r in rs if r['feeling'] == 'bad') / len(rs), 100.0 * sum(1 for r in rs if r['feeling'] == 'none') / len(rs)))

print('\n== the gap between her 18 skin cells (E5): by number, in day 6 and in her life')
spread = lambda r, x: r['after'][x][1] - r['after'][x][0]
for x in range(6):
    dd = [r for r in rows if A <= r['visit'] <= B]
    w = max(spread(r, x) for r in dd)
    vs = [r['visit'] for r in dd if spread(r, x) == w]
    print('  %s: widest of day 6: %d, in %d visits (first %d, %s; last %d); widest of her life %d' % (N[x], w, len(vs), vs[0], when(vs[0]), vs[-1], max(spread(r, x) for r in rows)))
print('  widest of her life on any number: %d' % max(max(spread(r, x) for x in range(8)) for r in rows))

print('\n== her numbers after some visits')
for v in (9959, 10000, 10100, 10242, 10245, 10246, 10253, 10254, 10295, 10500, 11000, 11500, 11771, 11772, 11800, 11850, 11851, 11950, 11951, 11998, 11999, 12000, 12018, 12019, 12100, 12179, 12180, END):
    r = rows[v - 1]
    print('  visit %5d (%s): %s' % (v, when(v), '; '.join('%s %d..%d' % (N[x][:12], r['after'][x][0], r['after'][x][1]) for x in range(6))))
print('  lowest "I flipped last" of her life: %d at visit %d' % min((r['after'][3][0], r['visit']) for r in rows))
print('  lowest "A lamp changed" of her life: %d at visit %d' % min((r['after'][4][0], r['visit']) for r in rows))
print('  highest "Not flipped yet" since visit 8,000: %d at visit %d' % max((r['after'][5][1], r['visit']) for r in rows if r['visit'] > 8000))
print('  lowest "Not flipped yet" in day 6 and after: %d at visit %d' % min((r['after'][5][0], r['visit']) for r in rows if r['visit'] >= A))
print('  lowest "My switch is on" since visit 8,000: %d at visit %d' % min((r['after'][0][0], r['visit']) for r in rows if r['visit'] > 8000))
ap = [(r['after'][DOOR][0] - r['after'][LAMP][1], r['visit']) for r in rows if r['visit'] >= 9960]
print('  door least less lamp most since the second turn (9,960 on): smallest %d at visit %d (%s); largest %d at visit %d (%s)' % (min(ap)[0], min(ap)[1], when(min(ap)[1]), max(ap)[0], max(ap)[1], when(max(ap)[1])))
print('     under 50 apart: %d visits (first %s); under 48: %d; under 46: %d' % (sum(1 for a in ap if a[0] < 50), min([a[1] for a in ap if a[0] < 50] or [0]), sum(1 for a in ap if a[0] < 48), sum(1 for a in ap if a[0] < 46)))
lm = [(r['after'][LAMP][1], r['visit']) for r in rows if r['visit'] >= 9960]
print('  lamp number since the second turn: largest %d at visit %d; smallest top %d at visit %d (%s); at the end %d..%d' % (max(lm)[0], max(lm)[1], min(lm)[0], min(lm)[1], when(min(lm)[1]), rows[-1]['after'][LAMP][0], rows[-1]['after'][LAMP][1]))
dm = [(r['after'][DOOR][0], r['visit']) for r in rows if r['visit'] >= 4802]
print('  lowest door cell since all 18 first stood at 127 (4,802 on): %d at visit %d (%s); visits of day 6 with a cell under 125: %d (first %s, last %s)' % (
    min(dm)[0], min(dm)[1], when(min(dm)[1]), sum(1 for a in dm if A <= a[1] <= B and a[0] < 125), min([a[1] for a in dm if A <= a[1] and a[0] < 125] or [0]), max([a[1] for a in dm if A <= a[1] and a[0] < 125] or [0])))

print('\n== day 6 in parts (and with her longest visit left out)')
for a, b, skip in ((A, B, ()), (A, B, (11851,)), (10001, 10500, ()), (10501, 11000, ()), (11001, 11500, ()), (11501, 12000, ()), (11501, 12000, (11851,)), (10166, 10725, ()), (10732, 11192, ()), (11195, 11748, ()), (11749, END, ()), (11851, END, ()), (11852, END, ()), (12001, END, ())):
    rs = [r for r in rows if a <= r['visit'] <= b and r['visit'] not in skip]
    n, g = G(rs)
    print('  visits %5d-%5d%s (%4d): %3d counted rooms, G %.3f; over the fewest %.3f a visit; at the fewest %.1f in 100; bad %.1f in 100; by kind over/visit: %s' % (
        a, b, ' without %s' % (skip,) if skip else '', len(rs), n, g, sum(r['H'] - r['F'] for r in rs) / len(rs), 100.0 * sum(1 for r in rs if r['H'] == r['F']) / len(rs), 100.0 * sum(1 for r in rs if r['feeling'] == 'bad') / len(rs),
        ', '.join('%s %.2f (%d)' % (k, sum(r['H'] - r['F'] for r in rs if r['kind'] == k) / max(1, sum(1 for r in rs if r['kind'] == k)), sum(1 for r in rs if r['kind'] == k)) for k in ('new', 'return', 'changed'))))
print('  counted rooms of day 6 where she needed more flips than the careful way: %s' % [(r['visit'], r['H'], r['F'], round(r['C'], 1)) for r in rows if A <= r['visit'] <= B and r['kind'] == 'new' and r['F'] >= 2 and r['C'] is not None and r['H'] > r['C']])
for day in range(1, 7):
    rs = [r for r in rows if (day - 1) * 2000 < r['visit'] <= day * 2000 and r['kind'] == 'new' and r['F'] >= 2 and r['C'] is not None]
    al = [r for r in rows if (day - 1) * 2000 < r['visit'] <= day * 2000]
    print('  day %d: counted rooms %d; she needed more than the careful way in %d; 4 or more over the fewest in %d of all 2,000 visits; most flips in one visit %d; flips over the fewest in all %d' % (
        day, len(rs), sum(1 for r in rs if r['H'] > r['C']), sum(1 for r in al if r['H'] - r['F'] >= 4), max(r['H'] for r in al), sum(r['H'] - r['F'] for r in al)))
