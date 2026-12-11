"""More reads for Tessa's eighth day (read only, her saved record and the trace only): the rooms where one flip was
enough, her return visits with and without a touch, every visit to one room, and the highest of her window's line."""
import io, json, glob, time, sys
T = 'C:/Users/lilli/AI-Shared/agents/fable/notes/tessa-trace/life.jsonl'
D = 'C:/Users/lilli/Projects/creature-second-data'
rows = [json.loads(l) for l in io.open(T, encoding='utf-8') if l.strip()]
rec = []
for f in sorted(glob.glob(D + '/exports/record/*.json')):
    rec += json.load(io.open(f, encoding='utf-8'))['rows']
BORN = 1795832122755
when = lambda v: time.strftime('%a %m/%d %I:%M %p', time.localtime((BORN + v * 43200) / 1000.0))
DAYS = 12

print('== visits where ONE flip was enough (fewest 1): how often she needed more, by day and kind')
for dy in range(1, DAYS + 2):
    al = [r for r in rec if (dy - 1) * 2000 < r['visit'] <= dy * 2000 and r['F'] == 1]
    if not al: continue
    out = []
    for k in ('new', 'return', 'changed'):
        ks = [r for r in al if r['kind'] == k]
        more = [r for r in ks if r['H'] > 1]
        out.append('%s %d of %d (%.1f in 100; 3 or more flips in %d; most %d)' % (k, len(more), len(ks), 100.0 * len(more) / max(1, len(ks)), sum(1 for r in more if r['H'] >= 3), max([r['H'] for r in ks] or [0])))
    more = [r for r in al if r['H'] > 1]
    print('  day %d: one flip was enough in %d visits; she needed more in %d (%.1f in 100): %s' % (dy, len(al), len(more), 100.0 * len(more) / len(al), '; '.join(out)))
    nt = [r for r in more if r['touches'] <= 1]
    print('         of those %d: with 0 or 1 touch %d, with 2 or more %d; with 5 or more flips: %s' % (len(more), len(nt), len(more) - len(nt), [(r['visit'], r['kind'], r['H'], r['touches']) for r in more if r['H'] >= 5]))

print('\n== the same for rooms where the fewest was 2 or more: at the fewest, by day and kind')
for dy in range(1, DAYS + 2):
    al = [r for r in rec if (dy - 1) * 2000 < r['visit'] <= dy * 2000 and r['F'] >= 2]
    if not al: continue
    print('  day %d: %s' % (dy, '; '.join('%s at the fewest %d of %d (%.1f in 100)' % (k, sum(1 for r in al if r['kind'] == k and r['H'] == r['F']), sum(1 for r in al if r['kind'] == k),
                                          100.0 * sum(1 for r in al if r['kind'] == k and r['H'] == r['F']) / max(1, sum(1 for r in al if r['kind'] == k))) for k in ('new', 'return', 'changed'))))

print('\n== return and changed visits: touches, by day')
last = {}
gap = {}
for r in rec:
    gap[r['visit']] = r['visit'] - last[r['room']] if r['room'] in last else None
    last[r['room']] = r['visit']
for dy in range(1, DAYS + 2):
    for k in ('return', 'changed'):
        ks = [r for r in rec if (dy - 1) * 2000 < r['visit'] <= dy * 2000 and r['kind'] == k]
        if not ks: continue
        nt = [r for r in ks if r['touches'] == 0]
        gs = sorted(gap[r['visit']] for r in ks)
        print('  day %d %-7s: %d visits; no touch %d (%.0f in 100); touches by count: %s; visits since she last saw the room: middle %d, a quarter under %d, a quarter over %d' % (
            dy, k, len(ks), len(nt), 100.0 * len(nt) / len(ks), dict((t, sum(1 for r in ks if r['touches'] == t)) for t in sorted(set(r['touches'] for r in ks))), gs[len(gs) // 2], gs[len(gs) // 4], gs[3 * len(gs) // 4]))
print('  return visits of days 6, 7 and 8 by how long since she last saw the room: no touch / all, and over the fewest a visit')
for dy in (10, 11, 12):
    ks = [r for r in rec if (dy - 1) * 2000 < r['visit'] <= dy * 2000 and r['kind'] == 'return']
    out = []
    for a, b in ((1, 5), (6, 10), (11, 20), (21, 40), (41, 100000)):
        g = [r for r in ks if a <= gap[r['visit']] <= b]
        out.append('%d-%s: %d / %d, over %.2f' % (a, b if b < 1000 else 'up', sum(1 for r in g if r['touches'] == 0), len(g), sum(r['H'] - r['F'] for r in g) / max(1.0, len(g))))
    print('     day %d: %s' % (dy, '; '.join(out)))
print('  return visits by number of things in the room is not in her record; by switches, no touch / all:')
for dy in (10, 11, 12):
    ks = [r for r in rec if (dy - 1) * 2000 < r['visit'] <= dy * 2000 and r['kind'] == 'return']
    print('     day %d: %s' % (dy, '; '.join('%d switches: %d / %d' % (n, sum(1 for r in ks if r['n'] == n and r['touches'] == 0), sum(1 for r in ks if r['n'] == n)) for n in (3, 4, 5))))

print('\n== every visit to some rooms (visit, when, version, kind, touches, flips, fewest)')
for rm in [int(x) for x in sys.argv[1:]]:
    print('  room %d:' % rm)
    for r in rec:
        if r['room'] == rm:
            print('     visit %5d (%s) v%d %-7s n=%d touches %d flips %s fewest %d %s' % (r['visit'], when(r['visit']), r['version'], r['kind'], r['n'], r['touches'], r['flips'], r['F'], r['feeling']))

print('\n== her window\'s line (her last 50 counted rooms): the highest of her whole life')
cr = [r for r in rows if r['kind'] == 'new' and r['F'] >= 2 and r['C'] is not None]
roll = []
for i in range(49, len(cr)):
    w = cr[i - 49:i + 1]
    C = sum(r['C'] for r in w); H = sum(r['H'] for r in w); F = sum(r['F'] for r in w)
    roll.append(((C - H) / (C - F), cr[i]['visit']))
print('  first point of the line: visit %d; highest of all: %s' % (roll[0][1], ['%.3f at %d (%s)' % (g, v, when(v)) for g, v in sorted(roll, reverse=True)[:5]]))
print('  points at 0.97 or more in her life: %d, visits %s' % (sum(1 for g, v in roll if g >= 0.97), sorted(v for g, v in roll if g >= 0.97)[:1] + sorted(v for g, v in roll if g >= 0.97)[-1:]))
print('  the 50 counted rooms inside the highest point: %s' % [(r['visit'], r['H'], r['F']) for r in cr if r['visit'] <= max(roll)[1]][-50:])
w = [r for r in cr if r['visit'] <= max(roll)[1]][-50:]
print('     at the fewest in %d of the 50; one over in %d; more in %d; from visit %d (%s) to visit %d (%s)' % (sum(1 for r in w if r['H'] == r['F']), sum(1 for r in w if r['H'] == r['F'] + 1), sum(1 for r in w if r['H'] > r['F'] + 1), w[0]['visit'], when(w[0]['visit']), w[-1]['visit'], when(w[-1]['visit'])))
print('  longest run of counted rooms opened at the fewest, in her life: ', end='')
best, cur, start = (0, 0, 0), 0, 0
for r in cr:
    if r['H'] == r['F']:
        if cur == 0: start = r['visit']
        cur += 1
        if cur > best[0]: best = (cur, start, r['visit'])
    else: cur = 0
print('%d rooms, visits %d to %d (%s to %s)' % (best[0], best[1], best[2], when(best[1]), when(best[2])))
print('  longest run of ALL visits at the fewest, in her life and in day 8: ', end='')
for a, b in ((1, 10 ** 9), (22001, 24000)):
    best, cur, start = (0, 0, 0), 0, 0
    for r in rec:
        if not a <= r['visit'] <= b: continue
        if r['H'] == r['F']:
            if cur == 0: start = r['visit']
            cur += 1
            if cur > best[0]: best = (cur, start, r['visit'])
        else: cur = 0
    print('%d visits (%d to %d, %s to %s); ' % (best[0], best[1], best[2], when(best[1]), when(best[2])), end='')
print()
