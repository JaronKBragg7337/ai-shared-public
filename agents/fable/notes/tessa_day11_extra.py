"""Extra reads for Tessa's eighth day (read only): the day room by room, her longest visits, her lamp number, the gap,
the feelings, and her life so far day by day. Copy of tessa_day6_extra.py with the lists worked out from her record."""
import io, json, glob, time, itertools, sys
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
A, B, DAY = 20001, 22000, 11
EXTRA = [int(x) for x in sys.argv[1:]]


def G(rs):
    rs = [r for r in rs if r.get('kind') == 'new' and r['F'] >= 2 and r['C'] is not None]
    C = sum(r['C'] for r in rs); H = sum(r['H'] for r in rs); F = sum(r['F'] for r in rs)
    return len(rs), ((C - H) / (C - F) if C - F > 0 else float('nan'))


print('== by 100 visits, %d to the end' % (A - 200))
print(' visits        over/visit  fewest%  counted  G      bad%  good%  lamp-after   door-min  apart  not-flipped  lamp-changed  flipped-last  switch-on')
for a in range(A - 200, END + 1, 100):
    rs = [r for r in rows if a <= r['visit'] < a + 100]
    n, g = G(rs)
    e = rs[-1]['after']
    print(' %5d-%5d    %5.2f      %4.0f    %3d    %6.3f  %4.0f  %4.0f   %3d..%-3d     %3d      %3d    %3d..%-3d     %4d..%-4d    %4d..%-4d   %4d..%-4d' % (
        a, rs[-1]['visit'], sum(r['H'] - r['F'] for r in rs) / len(rs), 100.0 * sum(1 for r in rs if r['H'] == r['F']) / len(rs), n, g,
        100.0 * sum(1 for r in rs if r['feeling'] == 'bad') / len(rs), 100.0 * sum(1 for r in rs if r['feeling'] == 'good') / len(rs),
        e[LAMP][0], e[LAMP][1], e[DOOR][0], e[DOOR][0] - e[LAMP][1], e[5][0], e[5][1], e[4][0], e[4][1], e[3][0], e[3][1], e[0][0], e[0][1]))

print('\n== the rolling number of her window (her last 50 counted rooms), from visit %d' % (A - 1))
cr = [r for r in rows if r['kind'] == 'new' and r['F'] >= 2 and r['C'] is not None]
roll = []
for i in range(49, len(cr)):
    w = cr[i - 49:i + 1]
    C = sum(r['C'] for r in w); H = sum(r['H'] for r in w); F = sum(r['F'] for r in w)
    roll.append(((C - H) / (C - F), cr[i]['visit']))
late = [x for x in roll if x[1] >= A]
day = [x for x in late if x[1] <= B]
print('  lowest of day %d:' % DAY, ['%.3f at %d (%s)' % (g, v, when(v)) for g, v in sorted(day)[:3]])
print('  highest of day %d:' % DAY, ['%.3f at %d (%s)' % (g, v, when(v)) for g, v in sorted(day, reverse=True)[:3]])
print('  lowest after the day:', ['%.3f at %d (%s)' % (g, v, when(v)) for g, v in sorted(x for x in late if x[1] > B)[:2]])
print('  highest after the day:', ['%.3f at %d (%s)' % (g, v, when(v)) for g, v in sorted((x for x in late if x[1] > B), reverse=True)[:2]])
print('  highest of her life after visit 300:', ['%.3f at %d (%s)' % (g, v, when(v)) for g, v in sorted((x for x in roll if 300 < x[1]), reverse=True)[:4]])
print('  lowest of her life after visit 300:', ['%.3f at %d (%s)' % (g, v, when(v)) for g, v in sorted(x for x in roll if 300 < x[1])[:3]])
for line in (0.80, 0.85, 0.88):
    u = [x for x in day if x[0] < line]
    print('  under %.2f in day %d: %d counted rooms, from visit %s to visit %s' % (line, DAY, len(u), u[0][1] if u else None, u[-1][1] if u else None))
print('  at the end of the day (visit %d): %.3f; at the end of her record (visit %d): %.3f' % (day[-1][1], day[-1][0], roll[-1][1], roll[-1][0]))
print('  every 8th point of the day:', ['%d: %.3f' % (v, g) for g, v in day][::8])
print('  by day, the lowest and highest of the line:')
for dy in range(1, DAY + 2):
    u = [x for x in roll if (dy - 1) * 2000 < x[1] <= dy * 2000 and x[1] > 300]
    if u: print('     day %d: %.3f (visit %d) to %.3f (visit %d)' % (dy, min(u)[0], min(u)[1], max(u)[0], max(u)[1]))

print('\n== visits %d to the end with 4 or more flips over the fewest' % A)
for r in rows:
    if r['visit'] >= A and r['H'] - r['F'] >= 4:
        print('  visit %5d (%s) room %5d v%d %-7s n=%d flips %2d (fewest %d, careful %4.1f) touches %2d %-4s lamp %+5.1f -> %d..%d ; door %+4.1f ; not-flipped %+5.1f ; lamp-changed %+5.1f ; flipped-last %+5.1f ; switch-on %+5.1f' % (
            r['visit'], when(r['visit']), r['room'], r['version'], r['kind'], r['n'], r['H'], r['F'], r['C'] or 0, r['touches'], r['feeling'],
            d(r, LAMP) / 18.0, r['after'][LAMP][0], r['after'][LAMP][1], d(r, DOOR) / 18.0, d(r, 5) / 18.0, d(r, 4) / 18.0, d(r, 3) / 18.0, d(r, 0) / 18.0))

print('\n== every visit from %d to the end that moved a number by 2 a cell or more' % A)
for r in rows:
    if r['visit'] >= A and any(abs(d(r, x)) >= 36 for x in range(6)):
        print('  visit %5d (%s) room %5d v%d %-7s n=%d flips %2d (fewest %d) touches %2d %-4s: %s' % (
            r['visit'], when(r['visit']), r['room'], r['version'], r['kind'], r['n'], r['H'], r['F'], r['touches'], r['feeling'],
            '; '.join('%s %+.1f -> %d..%d' % (N[x][:14], d(r, x) / 18.0, r['after'][x][0], r['after'][x][1]) for x in range(6) if d(r, x))))

print('\n== her flips in her hardest visits of the day (from her record)')
hard = sorted(set([r['visit'] for r in rec if r['visit'] >= A and (r['H'] >= 10 or r['H'] - r['F'] >= 6)] + EXTRA))
for v in hard:
    r = by[v]
    fl = r['flips']
    st = [frozenset()]
    for f in fl: st.append(st[-1] ^ frozenset([f]))
    seen, again = set([st[0]]), 0
    for k in range(len(fl)):
        if st[k] in seen and k > 0: pass
        again += 1 if st[k + 1] in seen else 0
        seen.add(st[k + 1])
    print('  visit %d (%s) room %d v%d %s n=%d touches %d cap %s flips %s' % (v, when(v), r['room'], r['version'], r['kind'], r['n'], r['touches'], r.get('cap'), fl))
    print('     how often each switch: %s ; longest run of one switch: %d ; different settings after a flip: %d ; flips that led back to a setting already stood at: %d' % (
        dict((s, fl.count(s)) for s in sorted(set(fl))), max(sum(1 for _ in g) for k, g in itertools.groupby(fl)), len(set(st[1:])), again))
    print('     every visit to room %d: %s' % (r['room'], [(q['visit'], q['version'], q['kind'], q['H'], q['F']) for q in rec if q['room'] == r['room']]))
print('  the longest visits of her life (flips, visit):', sorted(((r['H'], r['visit']) for r in rec), reverse=True)[:8])
print('  the most over the fewest of her life:', sorted(((r['H'] - r['F'], r['visit'], r['H'], r['F']) for r in rec), reverse=True)[:8])
print('  visits of her record with 10 or more flips:', [(r['visit'], r['H'], r['F']) for r in rec if r['H'] >= 10])
print('  largest share of the cap used in her life:', sorted(((r['H'] / float(r['cap']), r['visit'], r['H'], r['cap']) for r in rec if r.get('cap')), reverse=True)[:4])
print('  largest share of the cap used in day %d:' % DAY, sorted(((r['H'] / float(r['cap']), r['visit'], r['H'], r['cap']) for r in rec if r.get('cap') and A <= r['visit'] <= B), reverse=True)[:4])
print('  rooms of day %d she came to 8 times or more: %s' % (DAY, sorted(((sum(1 for q in rec if q['room'] == rm and A <= q['visit'] <= B), rm) for rm in set(r['room'] for r in rec if A <= r['visit'] <= B)), reverse=True)[:6]))

print('\n== her lamp number: how far it moved in rooms she felt as good, bad, neither (a cell), by day')
for dy in range(1, DAY + 2):
    rs = [r for r in rows if (dy - 1) * 2000 < r['visit'] <= dy * 2000]
    if not rs: continue
    out = []
    for fe in ('good', 'bad', 'none'):
        ks = [r for r in rs if r['feeling'] == fe]
        out.append('%s: %d visits, up %+.1f, down %+.1f, net %+.1f' % (fe, len(ks), sum(max(0, d(r, LAMP)) for r in ks) / 18.0, sum(min(0, d(r, LAMP)) for r in ks) / 18.0, sum(d(r, LAMP) for r in ks) / 18.0))
    print('  day %d: %s' % (dy, '; '.join(out)))
print('  the visits of day %d and after that moved her lamp number most (a cell):' % DAY)
for r in sorted((r for r in rows if r['visit'] >= A), key=lambda r: -abs(d(r, LAMP)))[:14]:
    print('     visit %5d (%s) %-7s n=%d flips %2d (fewest %d) %-4s lamp %+5.1f -> %d..%d ; not-flipped %+5.1f -> %d..%d ; door %+4.1f' % (
        r['visit'], when(r['visit']), r['kind'], r['n'], r['H'], r['F'], r['feeling'], d(r, LAMP) / 18.0, r['after'][LAMP][0], r['after'][LAMP][1], d(r, 5) / 18.0, r['after'][5][0], r['after'][5][1], d(r, DOOR) / 18.0))
print('  feelings by 500 visits from %d: good/bad/neither in 100' % A)
for a in range(A, END + 1, 500):
    rs = [r for r in rows if a <= r['visit'] < a + 500]
    print('     %d-%d: %.0f / %.0f / %.0f' % (a, rs[-1]['visit'], 100.0 * sum(1 for r in rs if r['feeling'] == 'good') / len(rs), 100.0 * sum(1 for r in rs if r['feeling'] == 'bad') / len(rs), 100.0 * sum(1 for r in rs if r['feeling'] == 'none') / len(rs)))

print('\n== the gap between her 18 skin cells (E5): by number, in day %d and in her life' % DAY)
spread = lambda r, x: r['after'][x][1] - r['after'][x][0]
for x in range(6):
    dd = [r for r in rows if A <= r['visit'] <= B]
    w = max(spread(r, x) for r in dd)
    vs = [r['visit'] for r in dd if spread(r, x) == w]
    print('  %s: widest of day %d: %d, in %d visits (first %d, %s; last %d); widest of her life %d' % (N[x], DAY, w, len(vs), vs[0], when(vs[0]), vs[-1], max(spread(r, x) for r in rows)))
print('  widest of her life on any number: %d' % max(max(spread(r, x) for x in range(8)) for r in rows))
print('  widest by day: %s' % ['day %d: %d' % (dy, max(max(spread(r, x) for x in range(8)) for r in rows if (dy - 1) * 2000 < r['visit'] <= dy * 2000)) for dy in range(1, DAY + 1)])

print('\n== her numbers after some visits')
for v in sorted(set(list(range(A - 1, END, 250)) + [END] + EXTRA)):
    r = rows[v - 1]
    print('  visit %5d (%s): %s' % (v, when(v), '; '.join('%s %d..%d' % (N[x][:12], r['after'][x][0], r['after'][x][1]) for x in range(6))))
dd = [r for r in rows if A <= r['visit'] <= B]
for x in range(6):
    lo = min((r['after'][x][0], r['visit']) for r in dd); hi = max((r['after'][x][1], r['visit']) for r in dd)
    print('  %s in day %d: lowest cell %d at visit %d (%s); highest cell %d at visit %d (%s); moved in %d visits' % (
        N[x], DAY, lo[0], lo[1], when(lo[1]), hi[0], hi[1], when(hi[1]), sum(1 for r in dd if d(r, x))))
print('  lowest "I flipped last" of her life: %d at visit %d' % min((r['after'][3][0], r['visit']) for r in rows))
print('  lowest "A lamp changed" of her life: %d at visit %d' % min((r['after'][4][0], r['visit']) for r in rows))
print('  highest "Not flipped yet" of her life: %d at visit %d' % max((r['after'][5][1], r['visit']) for r in rows))
print('  lowest "My switch is on" of her life: %d at visit %d' % min((r['after'][0][0], r['visit']) for r in rows))
ap = [(r['after'][DOOR][0] - r['after'][LAMP][1], r['visit']) for r in rows if r['visit'] >= A]
apd = [a for a in ap if a[1] <= B]
print('  door least less lamp most in day %d: smallest %d at visit %d (%s); largest %d at visit %d (%s); at the end of her record %d' % (DAY, min(apd)[0], min(apd)[1], when(min(apd)[1]), max(apd)[0], max(apd)[1], when(max(apd)[1]), ap[-1][0]))
print('     under 50 apart in the day: %d visits (first %s, last %s); under 48: %d; under 46: %d' % (sum(1 for a in apd if a[0] < 50), min([a[1] for a in apd if a[0] < 50] or [0]), max([a[1] for a in apd if a[0] < 50] or [0]), sum(1 for a in apd if a[0] < 48), sum(1 for a in apd if a[0] < 46)))
lm = [(r['after'][LAMP][1], r['visit']) for r in rows if A <= r['visit'] <= B]
print('  lamp number in the day: largest %d at visit %d (%s); smallest top %d at visit %d (%s); at the end of her record %d..%d' % (max(lm)[0], max(lm)[1], when(max(lm)[1]), min(lm)[0], min(lm)[1], when(min(lm)[1]), rows[-1]['after'][LAMP][0], rows[-1]['after'][LAMP][1]))
dm = [(r['after'][DOOR][0], r['visit']) for r in rows if r['visit'] >= 4802]
dmd = [a for a in dm if A <= a[1] <= B]
print('  lowest door cell since all 18 first stood at 127 (4,802 on): %d at visit %d (%s); in day %d: lowest %d at visit %d (%s); visits of the day with a cell under 125: %d (first %s, last %s); with a cell under 127: %d; with all 18 at 127: %d' % (
    min(dm)[0], min(dm)[1], when(min(dm)[1]), DAY, min(dmd)[0], min(dmd)[1], when(min(dmd)[1]), sum(1 for a in dmd if a[0] < 125), min([a[1] for a in dmd if a[0] < 125] or [0]), max([a[1] for a in dmd if a[0] < 125] or [0]),
    sum(1 for a in dmd if a[0] < 127), sum(1 for a in dmd if a[0] == 127)))
print('  visits of the day that moved her door number: %s' % [(r['visit'], when(r['visit']), round(d(r, DOOR) / 18.0, 1), r['after'][DOOR][0], r['after'][DOOR][1], r['feeling'], r['H'], r['F']) for r in dd if d(r, DOOR)])

print('\n== day %d in parts (and with her longest visit left out)' % DAY)
longest = max(dd, key=lambda r: r['H'] - r['F'])['visit']
parts = [(A, B, ()), (A, B, (longest,))] + [(a, a + 499, ()) for a in range(A, B, 500)] + [(B + 1, END, ())]
for a, b, skip in parts:
    rs = [r for r in rows if a <= r['visit'] <= b and r['visit'] not in skip]
    n, g = G(rs)
    print('  visits %5d-%5d%s (%4d): %3d counted rooms, G %.3f; over the fewest %.3f a visit; at the fewest %.1f in 100; bad %.1f in 100; by kind over/visit: %s' % (
        a, b, ' without %s' % (skip,) if skip else '', len(rs), n, g, sum(r['H'] - r['F'] for r in rs) / len(rs), 100.0 * sum(1 for r in rs if r['H'] == r['F']) / len(rs), 100.0 * sum(1 for r in rs if r['feeling'] == 'bad') / len(rs),
        ', '.join('%s %.2f (%d)' % (k, sum(r['H'] - r['F'] for r in rs if r['kind'] == k) / max(1, sum(1 for r in rs if r['kind'] == k)), sum(1 for r in rs if r['kind'] == k)) for k in ('new', 'return', 'changed'))))
print('  counted rooms of day %d where she needed more flips than the careful way: %s' % (DAY, [(r['visit'], r['H'], r['F'], round(r['C'], 1)) for r in dd if r['kind'] == 'new' and r['F'] >= 2 and r['C'] is not None and r['H'] > r['C']]))
print('  the 500 of the day with the lowest number, with each of its three longest visits left out:')
low = min(((G([r for r in rows if a <= r['visit'] <= a + 499])[1], a) for a in range(A, B, 500)))[1]
for r in sorted((r for r in rows if low <= r['visit'] <= low + 499), key=lambda r: -(r['H'] - r['F']))[:3]:
    n, g = G([q for q in rows if low <= q['visit'] <= low + 499 and q['visit'] != r['visit']])
    print('     visits %d-%d without visit %d (%d flips, fewest %d, %s): %.3f on %d' % (low, low + 499, r['visit'], r['H'], r['F'], r['kind'], g, n))

print('\n== her life so far, day by day')
for dy in range(1, DAY + 1):
    al = [r for r in rows if (dy - 1) * 2000 < r['visit'] <= dy * 2000]
    rs = [r for r in al if r['kind'] == 'new' and r['F'] >= 2 and r['C'] is not None]
    n, g = G(al)
    print('  day %d: G %.3f on %d; she needed more than the careful way in %d; 4 or more over the fewest in %d of 2,000 visits; 10 or more flips in %d; most flips in one visit %d; flips over the fewest in all %d; at the fewest in %d; ran out %d; good %d bad %d neither %d; rooms new to her %d' % (
        dy, g, n, sum(1 for r in rs if r['H'] > r['C']), sum(1 for r in al if r['H'] - r['F'] >= 4), sum(1 for r in al if r['H'] >= 10), max(r['H'] for r in al), sum(r['H'] - r['F'] for r in al),
        sum(1 for r in al if r['H'] == r['F']), sum(1 for r in al if r['opened'] is False or r['opened'] == 0), sum(1 for r in al if r['feeling'] == 'good'), sum(1 for r in al if r['feeling'] == 'bad'), sum(1 for r in al if r['feeling'] == 'none'), sum(1 for r in al if r['kind'] == 'new')))
wk = [r for r in rows if r['visit'] <= B]
n, g = G(wk)
print('  her life to the end of the day (visits 1 to %d): G %.3f on %d counted rooms; without her first 300 visits: %.3f on %d' % ((B, g, n) + tuple(reversed(G([r for r in wk if r['visit'] > 300])))))
print('     flips %d against the fewest %d; at the fewest in %d of %d visits (%.1f in 100); every door opened: %s; flips at the limit: %d visits' % (
    sum(r['H'] for r in wk), sum(r['F'] for r in wk), sum(1 for r in wk if r['H'] == r['F']), len(wk), 100.0 * sum(1 for r in wk if r['H'] == r['F']) / len(wk),
    all(r['opened'] for r in wk), sum(1 for r in rec if r['visit'] <= B and r.get('cap') and r['H'] >= r['cap'])))
print('     rooms she saw: %d different; visits new %d, return %d, changed %d; good %d, bad %d, neither %d; switches a room: %s' % (
    len(set(r['room'] for r in wk)), sum(1 for r in wk if r['kind'] == 'new'), sum(1 for r in wk if r['kind'] == 'return'), sum(1 for r in wk if r['kind'] == 'changed'),
    sum(1 for r in wk if r['feeling'] == 'good'), sum(1 for r in wk if r['feeling'] == 'bad'), sum(1 for r in wk if r['feeling'] == 'none'),
    dict((k, sum(1 for r in wk if r['n'] == k)) for k in sorted(set(r['n'] for r in wk)))))
print('     by number of switches (first visits needing 2 or more flips): %s' % ['%d switches: %.3f on %d' % ((k,) + tuple(reversed(G([r for r in wk if r['n'] == k and r['visit'] > 300])))) for k in sorted(set(r['n'] for r in wk))])
print('     the same for day %d alone: %s' % (DAY, ['%d switches: %.3f on %d' % ((k,) + tuple(reversed(G([r for r in dd if r['n'] == k])))) for k in sorted(set(r['n'] for r in dd))]))
