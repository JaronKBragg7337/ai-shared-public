"""The fuller read promised for after the usage week turned (Wednesday 12/9/2026, 3 PM). READ ONLY: her saved record,
the trace lived again on the MSI (life.jsonl) and the room walk helper. It changes nothing on her and calls nothing of
hers.   python agents/fable/notes/tessa_changed_count.py <folder for the walk output> [--again]
1. Changed rooms where one flip was enough: which switch she flips first, by how much she touched, and whether it is
   the switch that opened the room at her last visit there (the old opener) or one with a lamp answer of yes.
2. Every visit that moved her door number by half a cell or more since all 18 cells first stood at 127 (visit 4,802),
   beside the rooms she felt as bad where it did not move."""
import io, json, glob, time, sys, re, subprocess, os
OUT = sys.argv[1]
T = 'C:/Users/lilli/AI-Shared/agents/fable/notes/tessa-trace/life.jsonl'
D = 'C:/Users/lilli/Projects/creature-second-data'
rows = {}
for l in io.open(T, encoding='utf-8'):
    if l.strip():
        r = json.loads(l)
        rows[r['visit']] = r
rec = {}
for f in sorted(glob.glob(D + '/exports/record/*.json')):
    for r in json.load(io.open(f, encoding='utf-8'))['rows']:
        rec[r['visit']] = r
LAST = max(rows)
BORN = 1795832122755
when = lambda v: time.strftime('%a %m/%d %I:%M %p', time.localtime((BORN + v * 43200) / 1000.0))
day = lambda v: (v - 1) // 2000 + 1
move = lambda r, i: (r['after'][i][2] - r['before'][i][2]) / 18.0
pct = lambda a, b: (100.0 * a / b) if b else 0.0

prev, lastseen = {}, {}
for v in sorted(rec):
    r = rec[v]
    if r['room'] in lastseen:
        prev[v] = lastseen[r['room']]
    lastseen[r['room']] = v

TOP = 4802
vs_all = [v for v in sorted(rows) if v in rec]
chg1 = [v for v in vs_all if rows[v]['kind'] == 'changed' and rows[v]['F'] == 1]
ret1 = [v for v in vs_all if rows[v]['kind'] == 'return' and rows[v]['F'] == 1 and rows[v]['H'] > 1]
bad = [v for v in vs_all if v >= TOP and rows[v]['feeling'] == 'bad']
doorm = [v for v in vs_all if v >= TOP and abs(move(rows[v], 1)) >= 0.5]
want = sorted(set(chg1) | set(ret1) | set(bad) | set(doorm) | set(prev[v] for v in chg1 if v in prev))

walk_file = os.path.join(OUT, 'walk_all.txt')
if not os.path.exists(walk_file) or '--again' in sys.argv:
    with io.open(walk_file, 'w', encoding='utf-8') as fh:
        for k in range(0, len(want), 1200):
            chunk = want[k:k + 1200]
            p = subprocess.run(['node', 'C:/Users/lilli/AI-Shared/agents/fable/helpers/tessa_room_walk.mjs'] + [str(v) for v in chunk],
                               capture_output=True, text=True, encoding='utf-8')
            assert p.returncode == 0, p.stderr[:500]
            fh.write(p.stdout)

HEAD = re.compile(r'^== visit (\d+): room (\d+) v(\d+) (\w+), (\d+) switches, (\d+) things \((\d+) lamps\); (\d+) of (\d+) settings open the door; fewest (\d+)')
FLIP = re.compile(r'^\s+flip\s+(\d+): on (\S+)\s+door answer yes: (\S+)\s+lamp answer yes: (\S+)\s+she flips (\d+)')
FEW = re.compile(r'the settings with the fewest: ([^;]*);')
S = lambda t: set() if t == '-' else set(int(c) for c in t)
walk, cur = {}, None
for line in io.open(walk_file, encoding='utf-8'):
    m = HEAD.match(line)
    if m:
        cur = {'visit': int(m.group(1)), 'n': int(m.group(5)), 'things': int(m.group(6)), 'lamps': int(m.group(7)),
               'opens': int(m.group(8)), 'F': int(m.group(10)), 'flips': []}
        mm = FEW.search(line)
        cur['fewsets'] = set(int(c) for c in mm.group(1) if c.isdigit()) if mm else set()
        walk[cur['visit']] = cur
        continue
    m = FLIP.match(line)
    if m and cur is not None:
        cur['flips'].append((S(m.group(2)), S(m.group(3)), S(m.group(4)), int(m.group(5))))
missing = [v for v in want if v not in walk]
assert not missing, missing[:10]
for v in want:
    assert [f[3] for f in walk[v]['flips']] == rec[v]['flips'] and walk[v]['F'] == rows[v]['F'], v
print('walked %d visits of her record (to visit %d); every walk has her own flips and her record\'s fewest' % (len(want), LAST))

GROUPS = (('no touch', 0, 0), ('1 or 2 touches', 1, 2), ('3 to 5 touches', 3, 5), ('6 or more', 6, 99))


def feats(v):
    w = walk[v]
    on0, D1, L1, f1 = w['flips'][0]
    old = rec[prev[v]]['flips'][-1] if v in prev else None
    return w, D1, L1, f1, old


def part1(vs, label):
    miss = [v for v in vs if rows[v]['H'] > 1]
    print('\n== %s: %d changed rooms where one flip was enough; she needed more in %d (%.1f in 100)' % (label, len(vs), len(miss), pct(len(miss), len(vs))))
    for name, lo, hi in GROUPS:
        g = [v for v in vs if lo <= rows[v]['touches'] <= hi]
        gm = [v for v in g if rows[v]['H'] > 1]
        print('   %-15s %5d visits; needed more in %4d (%.1f in 100)' % (name, len(g), len(gm), pct(len(gm), len(g))))
    for still in (True, False):
        g0 = [v for v in vs if (feats(v)[4] in feats(v)[1]) == still]
        print('  the old opener %s (%d visits):' % ('STILL opens the room in one flip' if still else 'NO LONGER opens it in one flip', len(g0)))
        for name, lo, hi in GROUPS + (('all', 0, 99),):
            g = [v for v in g0 if lo <= rows[v]['touches'] <= hi]
            a = sum(1 for v in g if feats(v)[3] == feats(v)[4])
            b = sum(1 for v in g if feats(v)[3] in feats(v)[1] and feats(v)[3] != feats(v)[4])
            c = len(g) - a - b
            print('     %-15s %5d visits; first flip: the old opener %4d (%.0f in 100), another switch with a door answer of yes %4d (%.0f), a switch without one %4d (%.0f)'
                  % (name, len(g), a, pct(a, len(g)), b, pct(b, len(g)), c, pct(c, len(g))))
    # the misses: what the first flip was
    a = sum(1 for v in miss if feats(v)[3] == feats(v)[4])
    lam = sum(1 for v in miss if feats(v)[3] in feats(v)[2])
    both = sum(1 for v in miss if feats(v)[3] == feats(v)[4] and feats(v)[3] in feats(v)[2])
    neither = sum(1 for v in miss if feats(v)[3] != feats(v)[4] and feats(v)[3] not in feats(v)[2])
    ch_l = sum(len(feats(v)[2] - feats(v)[1]) / float(feats(v)[0]['n'] - len(feats(v)[1])) for v in miss)
    ch_o = sum((0.0 if feats(v)[4] in feats(v)[1] else 1.0) / float(feats(v)[0]['n'] - len(feats(v)[1])) for v in miss)
    oldright = sum(1 for v in miss if feats(v)[4] in feats(v)[1])
    print('  the %d misses, her first flip: the old opener in %d (by chance among the switches without a door answer of yes: %.0f); a switch with a lamp answer of yes in %d (by chance: %.0f); both in %d; neither in %d'
          % (len(miss), a, ch_o, lam, ch_l, both, neither))
    print('     in %d of the misses the old opener was itself a switch with the door answer of yes, and she flipped another' % oldright)
    nolamp = [v for v in miss if not (feats(v)[2] - feats(v)[1])]
    print('     misses where no switch without a door answer of yes had a lamp answer of yes: %d' % len(nolamp))
    # the misses: later flips
    later = sum(rows[v]['H'] for v in miss)
    print('     flips in the misses: %d in all (%.1f a visit); misses of 3 or more flips: %d; of 5 or more: %d' % (later, later / float(max(len(miss), 1)), sum(1 for v in miss if rows[v]['H'] >= 3), sum(1 for v in miss if rows[v]['H'] >= 5)))
    passed2 = sum(1 for v in miss if len(walk[v]['flips']) > 1 and walk[v]['flips'][1][1] and walk[v]['flips'][1][3] not in walk[v]['flips'][1][1])
    had2 = sum(1 for v in miss if len(walk[v]['flips']) > 1 and walk[v]['flips'][1][1])
    print('     at her second flip a door answer of yes was there in %d of the misses; she flipped another switch again in %d' % (had2, passed2))




def part1b(vs, label):
    """Her inside copy of a room is the pages as they were at her last visit there. Every visit starts with all switches
    off, so what the old pages say opens the door in one flip is the door answer at the first flip of that last visit."""
    oldD = lambda v: walk[prev[v]]['flips'][0][1]
    miss = [v for v in vs if rows[v]['H'] > 1]
    hit = [v for v in vs if rows[v]['H'] == 1]
    same = [v for v in vs if oldD(v) == feats(v)[1]]
    print('')
    print("== %s: her first flip beside what the room's OLD pages (as at her last visit) said" % label)
    print('   the old pages and the new ones name the same switches for the door at her first flip in %d of %d visits; she needed more than one flip in %d of those (%.1f in 100)'
          % (len(same), len(vs), sum(1 for v in same if rows[v]['H'] > 1), pct(sum(1 for v in same if rows[v]['H'] > 1), len(same))))
    diff = [v for v in vs if oldD(v) != feats(v)[1]]
    print('   they name different switches in %d visits; she needed more than one flip in %d of those (%.1f in 100)'
          % (len(diff), sum(1 for v in diff if rows[v]['H'] > 1), pct(sum(1 for v in diff if rows[v]['H'] > 1), len(diff))))
    for name, lo, hi in GROUPS:
        g = [v for v in diff if lo <= rows[v]['touches'] <= hi]
        a = sum(1 for v in g if feats(v)[3] in oldD(v) and feats(v)[3] not in feats(v)[1])
        b = sum(1 for v in g if feats(v)[3] in feats(v)[1])
        print('      %-15s %4d visits; first flip: a switch only the OLD pages named %4d (%.0f in 100), a switch the new pages name %4d (%.0f), neither %4d'
              % (name, len(g), a, pct(a, len(g)), b, pct(b, len(g)), len(g) - a - b))
    a = sum(1 for v in miss if feats(v)[3] in oldD(v))
    e = sum(1 for v in miss if not oldD(v))
    print('   the %d misses: her first flip was a switch the OLD pages named for the door in %d (%.0f in 100); the old pages named no switch at all in %d; neither in %d'
          % (len(miss), a, pct(a, len(miss)), e, len(miss) - a - e))
    for name, lo, hi in GROUPS:
        g = [v for v in miss if lo <= rows[v]['touches'] <= hi]
        a = sum(1 for v in g if feats(v)[3] in oldD(v))
        e = sum(1 for v in g if not oldD(v))
        two = sum(1 for v in g if rows[v]['H'] == 2)
        print('      %-15s %4d misses; first flip a switch the old pages named %4d (%.0f in 100); old pages named none %3d; neither %3d; opened at her second flip %4d'
              % (name, len(g), a, pct(a, len(g)), e, len(g) - a - e, two))
    oldfirst = lambda v: walk[prev[v]]['fewsets']
    e2 = sum(1 for v in miss if not oldD(v) and feats(v)[3] in oldfirst(v))
    n2 = sum(1 for v in miss if oldD(v) and feats(v)[3] not in oldD(v))
    e_all = sum(1 for v in miss if not oldD(v))
    print('   of the %d misses where the old pages named no switch for one flip: her first flip was a first step of the OLD shortest way in %d' % (e_all, e2))
    print('   misses where the old pages named a switch and she flipped another: %d (of %d misses); by touches: %s'
          % (n2, len(miss), [(name, sum(1 for v in miss if lo <= rows[v]['touches'] <= hi and oldD(v) and feats(v)[3] not in oldD(v))) for name, lo, hi in GROUPS]))
    allold = sum(1 for v in vs if oldD(v))
    followed = sum(1 for v in vs if oldD(v) and feats(v)[3] in oldD(v))
    print('   in all %d visits where the old pages named a switch for one flip, her first flip was such a switch in %d (%.0f in 100)' % (allold, followed, pct(followed, allold)))
    a = sum(1 for v in hit if feats(v)[3] in oldD(v))
    print('   the %d visits opened in one flip: the switch was one the OLD pages named too in %d; in %d the old pages did not name it (she had the new page)'
          % (len(hit), a, len(hit) - a))
    for name, lo, hi in GROUPS:
        g = [v for v in hit if lo <= rows[v]['touches'] <= hi and feats(v)[3] not in oldD(v)]
        print('      %-15s opened in one flip with a switch the old pages did not name: %4d' % (name, len(g)))


part1(chg1, 'her whole record (visits 1 to %d)' % LAST)
part1b(chg1, 'her whole record (visits 1 to %d)' % LAST)
part1b([v for v in chg1 if 22001 <= v <= 24000], 'day 12 (visits 22,001 to 24,000)')
part1([v for v in chg1 if 16001 <= v <= 24000], 'days 9 to 12 (visits 16,001 to 24,000)')
part1([v for v in chg1 if 22001 <= v <= 24000], 'day 12 (visits 22,001 to 24,000)')
print('\n== by day, changed rooms where one flip was enough: visits, misses; of the misses, first flip the old opener / a lamp answer of yes; misses with no touch')
for dy in range(1, day(LAST) + 1):
    g = [v for v in chg1 if day(v) == dy]
    m = [v for v in g if rows[v]['H'] > 1]
    print('   day %2d: %4d visits, %3d misses (%.1f in 100); old opener %3d, lamp yes %3d; no touch %3d; the old opener still opened in %4d visits'
          % (dy, len(g), len(m), pct(len(m), len(g)), sum(1 for v in m if feats(v)[3] == feats(v)[4]), sum(1 for v in m if feats(v)[3] in feats(v)[2]),
             sum(1 for v in m if rows[v]['touches'] == 0), sum(1 for v in g if feats(v)[4] in feats(v)[1])))

print('')
print('== by day, the misses beside the old pages: first flip a switch the old pages named / the old pages named none / they named a switch and she flipped another')
oldD0 = lambda v: walk[prev[v]]['flips'][0][1]
for dy in range(1, day(LAST) + 1):
    m = [v for v in chg1 if day(v) == dy and rows[v]['H'] > 1]
    a = sum(1 for v in m if feats(v)[3] in oldD0(v))
    e0 = sum(1 for v in m if not oldD0(v))
    print('   day %2d: %3d misses: %3d / %3d / %3d' % (dy, len(m), a, e0, len(m) - a - e0))

print('\n== returns to an unchanged room where one flip was enough and she needed more: %d in her record' % len(ret1))
a = sum(1 for v in ret1 if feats(v)[3] == feats(v)[4])
print('   first flip the old opener: %d; a switch with a lamp answer of yes: %d; no touch: %d; the old opener had a door answer of yes: %d'
      % (a, sum(1 for v in ret1 if feats(v)[3] in feats(v)[2]), sum(1 for v in ret1 if rows[v]['touches'] == 0), sum(1 for v in ret1 if feats(v)[4] in feats(v)[1])))


def shape(v):
    w = walk[v]
    nodoor = sum(1 for (on, Dn, Ln, f) in w['flips'] if not Dn)
    passed = sum(1 for (on, Dn, Ln, f) in w['flips'] if Dn and f not in Dn)
    followed = sum(1 for (on, Dn, Ln, f) in w['flips'] if f in Dn)
    lampf = sum(1 for (on, Dn, Ln, f) in w['flips'] if f in Ln)
    first = next((k + 1 for k, (on, Dn, Ln, f) in enumerate(w['flips']) if Dn), 0)
    return nodoor, passed, followed, lampf, first


print('\n== every visit since visit %d that moved her door number by half a cell or more (%d visits)' % (TOP, len(doorm)))
print('   (flips: all / with no door answer of yes at all / a door answer of yes passed by / on a switch with a door answer of yes / on one with a lamp answer of yes)')
for v in doorm:
    r = rows[v]
    nodoor, passed, followed, lampf, first = shape(v)
    print('   %5d %s %-7s n=%d %2d flips (fewest %d) touches %d of %d %-4s door %+5.2f -> %3d..%3d (before %3d..%3d) lamp %+5.2f | no door yes %2d, passed %d, on door yes %d, on lamp yes %2d'
          % (v, when(v), r['kind'], r['n'], r['H'], r['F'], r['touches'], walk[v]['things'], r['feeling'], move(r, 1), r['after'][1][0], r['after'][1][1],
             r['before'][1][0], r['before'][1][1], move(r, 2), nodoor, passed, followed, lampf))

print('\n== rooms she felt as bad since visit %d (%d): how often her door number fell, by what the visit held' % (TOP, len(bad)))
fell = lambda v: move(rows[v], 1) <= -0.5
rose = lambda v: move(rows[v], 1) >= 0.5


def line(name, g):
    print('   %-58s %5d visits; fell by half a cell or more in %3d (%.1f in 100); rose in %3d; any move down %4d, up %4d'
          % (name, len(g), sum(1 for v in g if fell(v)), pct(sum(1 for v in g if fell(v)), len(g)), sum(1 for v in g if rose(v)),
             sum(1 for v in g if move(rows[v], 1) < 0), sum(1 for v in g if move(rows[v], 1) > 0)))


line('all', bad)
for k in ('new', 'return', 'changed'):
    line('kind ' + k, [v for v in bad if rows[v]['kind'] == k])
line('a door answer of yes passed by at some flip', [v for v in bad if shape(v)[1] > 0])
line('none passed by', [v for v in bad if shape(v)[1] == 0])
for lo, hi in ((0, 0), (1, 1), (2, 2), (3, 3), (4, 99)):
    line('flips with no door answer of yes at all: %d%s' % (lo, '' if hi == lo else ' or more'), [v for v in bad if lo <= shape(v)[0] <= hi])
for lo, hi in ((1, 2), (3, 3), (4, 4), (5, 6), (7, 99)):
    line('flips in the visit: %d to %d' % (lo, hi), [v for v in bad if lo <= rows[v]['H'] <= hi])
for name, lo, hi in GROUPS:
    line(name, [v for v in bad if lo <= rows[v]['touches'] <= hi])
line('her door cells all at 127 before the visit', [v for v in bad if rows[v]['before'][1][0] == 127])
line('a door cell under 127 before the visit', [v for v in bad if rows[v]['before'][1][0] < 127])
named = [int(a) for a in sys.argv[2:] if a.isdigit()]
if named:
    print('\n== named visits: her first flip beside the old pages and the new ones')
for v in named:
    if v in walk and v in prev and prev[v] in walk:
        w, D1, L1, f1, old = feats(v)
        print('   %5d %s %-7s n=%d %2d flips (fewest %d) touches %d of %d: first flip %d; the old pages named %s (her last visit there: %d, flips %s); the new pages name %s; lamp answer of yes %s'
              % (v, when(v), rows[v]['kind'], rows[v]['n'], rows[v]['H'], rows[v]['F'], rows[v]['touches'], w['things'], f1,
                 sorted(walk[prev[v]]['flips'][0][1]) or 'none', prev[v], rec[prev[v]]['flips'], sorted(D1) or 'none', sorted(L1) or 'none'))
    else:
        print('   %5d: not among the walked changed rooms' % v)
good = [v for v in vs_all if v >= TOP and rows[v]['feeling'] == 'good']
none = [v for v in vs_all if v >= TOP and rows[v]['feeling'] == 'none']
print('   rooms felt as good since visit %d: %d; her door number moved down in %d, up in %d; felt as neither: %d; down in %d, up in %d'
      % (TOP, len(good), sum(1 for v in good if move(rows[v], 1) < 0), sum(1 for v in good if move(rows[v], 1) > 0), len(none),
         sum(1 for v in none if move(rows[v], 1) < 0), sum(1 for v in none if move(rows[v], 1) > 0)))
