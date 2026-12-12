"""READ ONLY. Counts, over Tessa Tally's whole record, what HER OWN inside copy of a room answered at each flip, as her
body itself gave it back when her record was lived again (agents/fable/helpers/tessa_say.mjs --all <file>). She senses a
door answer or a lamp answer only when her inside copy is complete (she holds a page for every thing she sees).
    python agents/fable/notes/tessa_copy_count.py [day] [visits...]
Prints: when she has a door answer of yes, how often she flips such a switch (by kind of visit); what her copy said at
her first flip (by kind; changed rooms and returns where one flip was enough; the misses by day); doors that opened
though her copy did not say so, and whether her copy says so at her next visit to the same room; visits in which her
copy named no switch for the door at any flip; what she reads again when she is surprised; her visits of 10 or more
flips, flip by flip in numbers."""
import io, json, sys, collections

P = 'C:/Users/lilli/AI-Shared/agents/fable/notes/tessa-trace/say.jsonl'
args = [int(a) for a in sys.argv[1:]]
DAY = args[0] if args else None
NAMED = args[1:]
rows = [json.loads(l) for l in io.open(P, encoding='utf-8')]
by = {r['visit']: r for r in rows}
KINDS = ('new', 'return', 'changed')


def day(v):
    return (v - 1) // 2000 + 1


def flips(r):
    return [s for s in r['steps'] if s[0] == 'f']


def named(f):
    """The switches her copy names for the door at this flip, as she senses them (none when her copy is not complete)."""
    return set(f[4]) if f[2] == 1 and f[4] not in ('-', '?') else set()


def cat(f):
    if f[3] == 0:
        return 'copy does not answer'
    if f[2] == 0:
        return 'copy not complete'
    nm = named(f)
    if not nm:
        return 'copy names no switch'
    return 'flipped a named switch' if str(f[6]) in nm else 'named, flipped another'


CATS = ('flipped a named switch', 'named, flipped another', 'copy names no switch', 'copy not complete', 'copy does not answer')
print('her record: %d visits, 1 to %d' % (len(rows), rows[-1]['visit']))

print('\n== when her copy names a switch for the door (she senses a door answer of yes): how often she flips such a switch')
for k in KINDS:
    had = took = 0
    for r in rows:
        if r['kind'] != k or r['visit'] < 4802:
            continue
        for f in flips(r):
            nm = named(f)
            if nm:
                had += 1
                took += str(f[6]) in nm
    print('   %-8s from visit 4802: flips with a door answer of yes %6d; she flipped such a switch in %6d (%.1f in 100)' % (k, had, took, 100.0 * took / max(1, had)))

print('\n== her copy at her FIRST flip, by kind of visit (whole record; then the day named)')
for label, sel in (('whole record', rows), ('day %s' % DAY, [r for r in rows if DAY and day(r['visit']) == DAY])):
    if not sel:
        continue
    for k in KINDS:
        c = collections.Counter(); op = collections.Counter()
        for r in sel:
            if r['kind'] != k:
                continue
            x = cat(flips(r)[0])
            c[x] += 1
            op[x] += r['H'] == 1
        tot = sum(c.values())
        print('   %s, %-8s %5d visits: ' % (label, k, tot) + '; '.join('%s %d (door opened at that flip in %d)' % (x, c[x], op[x]) for x in CATS if c[x]))

print('\n== rooms where ONE flip was enough: her copy at her first flip, and the misses (more than one flip)')
for label, sel in (('whole record', rows), ('day %s' % DAY, [r for r in rows if DAY and day(r['visit']) == DAY])):
    if not sel:
        continue
    for k in ('changed', 'return'):
        c = collections.Counter(); miss = collections.Counter()
        for r in sel:
            if r['kind'] != k or r['F'] != 1:
                continue
            x = cat(flips(r)[0])
            c[x] += 1
            miss[x] += r['H'] > 1
        tot = sum(c.values()); mt = sum(miss.values())
        print('   %s, %-8s %5d visits, %d misses (%.1f in 100):' % (label, k, tot, mt, 100.0 * mt / max(1, tot)))
        for x in CATS:
            if c[x]:
                print('        %-24s %5d visits, %4d misses (%.1f in 100)' % (x, c[x], miss[x], 100.0 * miss[x] / c[x]))

print('\n== by day, changed rooms where one flip was enough: misses; her copy at her first flip: named and flipped it (it stayed shut) / named, flipped another / named none / not complete or no answer')
last_day = day(rows[-1]['visit'])
for d in range(1, last_day + 1):
    c = collections.Counter(); n = 0
    for r in rows:
        if day(r['visit']) != d or r['kind'] != 'changed' or r['F'] != 1:
            continue
        n += 1
        if r['H'] > 1:
            c[cat(flips(r)[0])] += 1
    print('   day %2d: %3d visits, %2d misses: %2d / %2d / %2d / %2d' % (d, n, sum(c.values()), c[CATS[0]], c[CATS[1]], c[CATS[2]], c[CATS[3]] + c[CATS[4]]))

print('\n== doors that opened though her copy did not say so at that flip (her copy of that room was out of date, or not complete)')
unsaid = {}
for r in rows:
    if not r['opened']:
        continue
    L = flips(r)[-1]
    if str(L[6]) not in named(L):
        unsaid[r['visit']] = 'not complete' if L[2] == 0 else 'complete, said shut'
for label, lo in (('whole record', 1), ('from visit 4802', 4802)):
    for k in KINDS:
        tot = sum(1 for r in rows if r['kind'] == k and r['visit'] >= lo)
        u = [v for v in unsaid if by[v]['kind'] == k and v >= lo]
        cs = sum(1 for v in u if unsaid[v] == 'complete, said shut')
        print('   %s, %-8s %5d visits; door opened unsaid in %5d (%.1f in 100); of those her copy was complete and said shut in %d' % (label, k, tot, len(u), 100.0 * len(u) / max(1, tot), cs))
if DAY:
    for k in KINDS:
        tot = sum(1 for r in rows if r['kind'] == k and day(r['visit']) == DAY)
        u = [v for v in unsaid if by[v]['kind'] == k and day(v) == DAY]
        print('   day %d, %-8s %5d visits; door opened unsaid in %d (%.1f in 100)' % (DAY, k, tot, len(u), 100.0 * len(u) / max(1, tot)))
room_visits = collections.defaultdict(list)
for r in rows:
    room_visits[r['room']].append(r['visit'])
nxt = collections.Counter()
for v in unsaid:
    seq = room_visits[by[v]['room']]
    i = seq.index(v)
    if i + 1 >= len(seq):
        nxt['no later visit to that room'] += 1
        continue
    y = by[seq[i + 1]]
    if y['version'] != by[v]['version']:
        nxt['next visit: the room had changed'] += 1
        continue
    door_read = any(s[0] == 't' and s[3] == 'd' for s in y['steps'])
    nxt['next visit, same room unchanged: ' + ('her copy again did not say so' if seq[i + 1] in unsaid else 'her copy said so') + (' (she read the door in it)' if door_read else '')] += 1
for key, n in sorted(nxt.items(), key=lambda x: -x[1]):
    print('      %-90s %5d' % (key, n))

print('\n== visits in which her copy named NO switch for the door at any flip')
for label, sel in (('whole record', rows), ('day %s' % DAY, [r for r in rows if DAY and day(r['visit']) == DAY])):
    if not sel:
        continue
    for k in KINDS:
        tot = [r for r in sel if r['kind'] == k]
        nn = [r for r in tot if not any(named(f) for f in flips(r))]
        one = [r for r in nn if r['F'] == 1]
        print('   %s, %-8s %5d visits; her copy named none at any flip in %5d (%.1f in 100); of those one flip was enough in %4d (she needed more in %d; 5 or more flips in %d)'
              % (label, k, len(tot), len(nn), 100.0 * len(nn) / max(1, len(tot)), len(one), sum(1 for r in one if r['H'] > 1), sum(1 for r in one if r['H'] >= 5)))

print('\n== what she reads again when she is surprised (touches for surprise), by kind of visit and kind of thing')
for k in KINDS:
    c = collections.Counter(); vis = 0; cur = collections.Counter()
    for r in rows:
        if r['kind'] != k:
            continue
        s = [x for x in r['steps'] if x[0] == 't' and x[1] == 's']
        vis += bool(s)
        for x in s:
            c[x[3]] += 1
        for x in r['steps']:
            if x[0] == 't' and x[1] == 'c':
                cur[x[3]] += 1
    print('   %-8s surprise touches: lamp %d, door %d, other %d, in %d visits; curiosity touches: switch %d, lamp %d, door %d'
          % (k, c['l'], c['d'], c['s'] + c['x'], vis, cur['s'], cur['l'], cur['d']))
c = collections.Counter()
for r in rows:
    if r['kind'] != 'changed' or r['F'] != 1 or r['H'] < 2:
        continue
    fl = flips(r)
    if cat(fl[0]) != 'flipped a named switch':
        continue
    i1 = r['steps'].index(fl[0]); i2 = r['steps'].index(fl[1], i1 + 1)
    kinds = ''.join(sorted(x[3] for x in r['steps'][i1 + 1:i2] if x[0] == 't')) or 'nothing'
    c[kinds] += 1
    c['second flip a switch her copy then named' if str(fl[1][6]) in named(fl[1]) else 'second flip not a named switch'] += 1
    c['opened at her second flip'] += r['H'] == 2
print('   changed rooms, one flip enough, her copy named a switch, she flipped it, the door stayed shut: what she read before her second flip, and that flip:')
for key, n in sorted(c.items(), key=lambda x: -x[1]):
    print('        %-45s %5d' % (key, n))

print('\n== her visits of 10 or more flips: flips with her copy complete / with a door answer of yes sensed / of those she flipped another / flips at a setting already stood at')
for r in rows:
    if r['H'] < 10:
        continue
    fl = flips(r)
    seen, back = {'-'}, 0
    for f in fl:
        s = set(f[1]) - {'-'}
        s ^= {str(f[6])}
        key = ''.join(sorted(s)) or '-'
        back += key in seen
        seen.add(key)
    comp = sum(f[2] for f in fl); nm = sum(1 for f in fl if named(f)); other = sum(1 for f in fl if named(f) and str(f[6]) not in named(f))
    print('   %6d day %2d %-7s n=%d flips %2d (fewest %d) touches %d: complete %2d, door yes sensed %2d, flipped another %2d; back at a setting %2d; first flip: %s'
          % (r['visit'], day(r['visit']), r['kind'], r['n'], r['H'], r['F'], r['touches'], comp, nm, other, back, cat(fl[0])))

for v in NAMED:
    r = by[v]
    print('\n== visit %d: room %d v%d %s, %d switches, fewest %d, flips %d, touches %d, %s' % (v, r['room'], r['version'], r['kind'], r['n'], r['F'], r['H'], r['touches'], r['feeling']))
    for s in r['steps']:
        if s[0] == 't':
            print('     touch (%s): thing %d (%s) at on %s' % ('surprise' if s[1] == 's' else 'curiosity', s[2], {'s': 'switch', 'l': 'lamp', 'd': 'door', 'x': 'other'}[s[3]], s[4]))
        else:
            print('     flip at on %-5s copy %s; door answer yes %-4s lamp answer yes %-5s she flips %d' % (s[1], 'complete' if s[2] else ('NOT complete' if s[3] else 'NO ANSWER'), s[4], s[5], s[6]))
