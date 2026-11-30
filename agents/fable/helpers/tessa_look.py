"""A read-only look at Tessa Tally's days, from what her nightly tasks saved on the MSI. Changes nothing, calls nothing.

    python agents/fable/helpers/tessa_look.py [data folder]

Default data folder: C:/Users/lilli/Projects/creature-second-data
Reads: status.json, exports/record/*.json (her record, with her fine record and chart), shadows/results-none.jsonl and
shadows/results-scrambled.jsonl. Prints the numbers her daily report is written from (design section 8).
A "day" is 2,000 rooms. "Counted rooms" are first visits to rooms that need 2 or more flips; G: 0 = a careful searcher
who cannot read, 1 = the fewest flips possible.
"""
import glob, io, json, os, sys

D = sys.argv[1] if len(sys.argv) > 1 else 'C:/Users/lilli/Projects/creature-second-data'
DAY = 2000
NAMES = ['My switch is on', 'Door answer', 'Lamp answer', 'I flipped last', 'A lamp changed when I flipped', 'Not flipped yet',
         'Some door answer is yes', 'Always']
FIRST_SENSE, NEAR_TOP = 16, 115


def jload(p):
    return json.load(io.open(p, encoding='utf-8'))


def lines(p):
    return [json.loads(l) for l in io.open(p, encoding='utf-8') if l.strip()] if os.path.exists(p) else []


st = jload(os.path.join(D, 'status.json'))
print('== her tasks, last run')
for k in ('export', 'shadows', 'replay'):
    s = st.get(k, {})
    print('  %-8s %s  ok=%s  %s' % (k, s.get('at'), s.get('ok'), s.get('text')))
rp = st.get('replay', {})
if rp.get('mismatch') or not rp.get('ok'):
    print('  !!! THE REPLAY DID NOT COME OUT THE SAME OR DID NOT RUN: a fault in our code. No change to her, no claim, until found.')

rows, fine, chart, skips = [], [], [], []
files = sorted(glob.glob(os.path.join(D, 'exports', 'record', '*.json')))
for f in files:
    r = jload(f)
    rows += r['rows']; fine += r.get('fine', []); chart += r.get('chart', []); skips += r.get('skips', [])
rows.sort(key=lambda r: r['visit'])
gaps = [rows[i]['visit'] for i in range(1, len(rows)) if rows[i]['visit'] != rows[i - 1]['visit'] + 1]
print('\n== her record: %d files, visits %d to %d, %d rows%s; skips %d; fine records %d; chart blocks %d' % (
    len(files), rows[0]['visit'], rows[-1]['visit'], len(rows), '' if not gaps else ' (NOT in one piece at %s)' % gaps[:5], len(skips), len(fine), len(chart)))
last = rows[-1]['visit']


def span(a, b):
    return [r for r in rows if a <= r['visit'] <= b]


def G(rs, key='H'):
    rs = [r for r in rs if r.get('kind') == 'new' and r['F'] >= 2 and r['C'] is not None]
    C = sum(r['C'] for r in rs); H = sum(r[key] for r in rs); F = sum(r['F'] for r in rs)
    return len(rs), ((C - H) / (C - F) if C - F > 0 else None)


def g3(v):
    return 'n/a' if v is None else '%.3f' % v


print('\n== how close she comes (G), by stretch of visits')
spans = [(1, 20), (1, 50), (1, 100), (101, 300), (301, 1000), (1001, 2000)]
d = 1
while (d - 1) * DAY < last:
    spans.append(((d - 1) * DAY + 1, d * DAY)); d += 1
for a, b in spans:
    if a > last: continue
    n, g = G(span(a, b))
    print('  visits %6d-%6d%s: %4d counted rooms, G %s' % (a, b, '' if b <= last else ' (so far, to %d)' % last, n, g3(g)))
print('  by 500 visits:', '  '.join('%d-%d: %s' % (a, min(a + 499, last), g3(G(span(a, a + 499))[1])) for a in range(1, last + 1, 500)))
if chart:
    print('  her own chart blocks (100 counted rooms each):', '  '.join('%d-%d: %.3f' % (c['from_visit'], c['to_visit'], c['G']) for c in chart))

print('\n== her visits, by day')
d = 1
while (d - 1) * DAY < last:
    rs = span((d - 1) * DAY + 1, d * DAY)
    fe = {'good': 0, 'bad': 0, 'none': 0}
    longest = cur = 0
    for r in rs:
        fe[r['feeling']] = fe.get(r['feeling'], 0) + 1
        cur = cur + 1 if r['feeling'] == 'bad' else 0
        longest = max(longest, cur)
    out = [r['visit'] for r in rs if not r['opened']]
    print('  day %d (%d visits): flips %d against the fewest %d; at the fewest in %d; ran out %d %s; good %d, bad %d (%.1f in 100), neither %d; longest run of bad %d' % (
        d, len(rs), sum(r['H'] for r in rs), sum(r['F'] for r in rs), sum(1 for r in rs if r['H'] == r['F']), len(out), out[:8] if out else '',
        fe['good'], fe['bad'], 100.0 * fe['bad'] / len(rs), fe['none'], longest))
    for kname in ('new', 'return', 'changed'):
        ks = [r for r in rs if r['kind'] == kname]
        if ks:
            print('     %-8s %5d visits: touches %.2f a visit (%d with no touch), flips %.2f against the fewest %.2f' % (
                kname, len(ks), sum(r['touches'] for r in ks) / len(ks), sum(1 for r in ks if r['touches'] == 0), sum(r['H'] for r in ks) / len(ks), sum(r['F'] for r in ks) / len(ks)))
    d += 1

none = lines(os.path.join(D, 'shadows', 'results-none.jsonl'))
scr = lines(os.path.join(D, 'shadows', 'results-scrambled.jsonl'))
if none:
    kind = {r['visit']: r['kind'] for r in rows}
    her = {r['visit']: r for r in rows}
    print('\n== her shadows: the one that cannot read walked visits %d to %d, the scrambled one %d to %d' % (none[0]['visit'], none[-1]['visit'], scr[0]['visit'] if scr else 0, scr[-1]['visit'] if scr else 0))
    same = sum(1 for a, b in zip(none, scr) if a['visit'] == b['visit'] and a['H'] == b['H'] and a['opened'] == b['opened'])
    print('  the scrambled shadow makes exactly the flips of the no-reading shadow in %d of %d visits (same marks in %d)' % (same, len(none), sum(1 for a, b in zip(none, scr) if a['mark'] == b['mark'])))
    bad = [a['visit'] for a in none if a['visit'] in her and a['herH'] != her[a['visit']]['H']]
    print('  her flips in the shadow file equal her record: %s' % ('yes' if not bad else 'NO, at ' + str(bad[:8])))
    d = 1
    while (d - 1) * DAY < none[-1]['visit']:
        rs = [a for a in none if (d - 1) * DAY < a['visit'] <= d * DAY]
        cs = [dict(a, kind=kind.get(a['visit'])) for a in rs]
        n, gs = G(cs, 'H'); _, gh = G(cs, 'herH')
        print('  day %d (%d visits): shadow flips %d, hers %d; she needed fewer in %d, the same in %d, more in %d; shadow ran out %d; on %d counted rooms: shadow G %s, she %s' % (
            d, len(rs), sum(a['H'] for a in rs), sum(a['herH'] for a in rs), sum(1 for a in rs if a['herH'] < a['H']), sum(1 for a in rs if a['herH'] == a['H']),
            sum(1 for a in rs if a['herH'] > a['H']), sum(1 for a in rs if not a['opened']), n, g3(gs), g3(gh)))
        d += 1

if fine:
    fine.sort(key=lambda f: f['visit'])
    print('\n== her fine record (%d entries, visits %d to %d): smallest to largest among her 18 skin cells' % (len(fine), fine[0]['visit'], fine[-1]['visit']))
    widest = max(fine, key=lambda f: max(l['gap'] for l in f['links']))
    print('  widest gap between her skin cells on one link: %d, at visit %d (the line in the design is 8)' % (max(l['gap'] for l in widest['links']), widest['visit']))
    nears = [f['visit'] for f in fine if f['near']]
    print('  a number at %d or more (the flag line): %s' % (NEAR_TOP, 'never' if not nears else 'from visit %d (%d fine records)' % (nears[0], len(nears))))
    other = [(f['visit'], l['line'], l['min'], l['max']) for f in fine for l in f['links'] if l['line'] >= FIRST_SENSE + len(NAMES) and (l['min'] or l['max'])]
    print('  her other 40 links: %s' % ('all 0' if not other else 'NOT all 0: ' + str(other[:6])))
    step = max(1, len(fine) // 12)
    shown = fine[::step] + ([fine[-1]] if fine[-1] not in fine[::step] else [])
    print('  %-30s %s' % ('visit', ' '.join('%9d' % f['visit'] for f in shown)))
    for i, name in enumerate(NAMES):
        cells = []
        for f in shown:
            l = next(x for x in f['links'] if x['line'] == FIRST_SENSE + i)
            cells.append('%9s' % ('%d' % l['min'] if l['min'] == l['max'] else '%d..%d' % (l['min'], l['max'])))
        print('  %-30s %s' % (name, ' '.join(cells)))
    print('  %-30s %s' % ('widest gap', ' '.join('%9d' % max(l['gap'] for l in f['links']) for f in shown)))
    print('  %-30s %s' % ('nearest to the top', ' '.join('%9d' % min(min(l['toTop'], l['toBottom']) for l in f['links']) for f in shown)))
    # Her smallest door answer number less her largest lamp answer number (read each night since her first flag, Sunday
    # 11/29/2026): in the lab one long life had a bad stretch when the two were about 5 to 12 apart.
    link = lambda f, i: next(x for x in f['links'] if x['line'] == FIRST_SENSE + i)
    apart = dict((f['visit'], link(f, 1)['min'] - link(f, 2)['max']) for f in fine)
    print('  %-30s %s' % ('door least less lamp most', ' '.join('%9d' % apart[f['visit']] for f in shown)))
    late = [(g, v) for v, g in apart.items() if v >= 200]
    if late:
        print('  her door number less her lamp number, smallest since visit 200: %d, at visit %d (the watch line is 32; the lab\'s one bad stretch: about 5 to 12)' % min(late))
    for d in sorted(set((v - 1) // 2000 for v in apart)):
        gs = [g for v, g in apart.items() if (v - 1) // 2000 == d]
        print('    day %d: %d to %d apart over %d fine records' % (d + 1, min(gs), max(gs), len(gs)))
