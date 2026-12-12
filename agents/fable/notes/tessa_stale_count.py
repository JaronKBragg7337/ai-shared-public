"""READ ONLY. Counts, over Tessa Tally's record, which page of her inside copy was out of date when her copy was wrong
about the door: the door's own page or a lamp's. Reads the local file made by
    node agents/fable/helpers/tessa_pages.mjs --all C:/Users/lilli/AI-Shared/agents/fable/notes/tessa-trace/pages.jsonl
(one line for every visit of hers to a room she returns to or that was changed; her first visits to new rooms are not in
it). "Her copy's door answer" is her body's own. The two what-ifs (her pages with only the door's page fresh, her pages
with only the lamps' pages fresh) are the helper's working-out, not hers.
    python agents/fable/notes/tessa_stale_count.py [first visit] [last visit]"""
import io, json, sys
from collections import Counter, defaultdict

P = 'C:/Users/lilli/AI-Shared/agents/fable/notes/tessa-trace/pages.jsonl'
A = int(sys.argv[1]) if len(sys.argv) > 1 else 1
B = int(sys.argv[2]) if len(sys.argv) > 2 else 10 ** 9
every = [json.loads(x) for x in io.open(P, encoding='utf-8') if x.strip()]
rows = [r for r in every if A <= r['visit'] <= B]
print('visits to rooms she returns to or that were changed, %d to %d: %d (return %d, changed %d)' % (
    rows[0]['visit'], rows[-1]['visit'], len(rows), sum(r['kind'] == 'return' for r in rows), sum(r['kind'] == 'changed' for r in rows)))
OWN, TRU, FD, FL, D, L, M, PICK = range(8)


def what(d, l, m):
    if d and l:
        return 'the door page and a lamp page'
    if d:
        return 'the door page only'
    if l:
        return 'a lamp page only'
    return 'no page out of date, holds none for a thing' if m else 'no page out of date'


def fix(f):
    a, b = f[FD] == f[TRU], f[FL] == f[TRU]
    if a and b:
        return 'either alone'
    if a:
        return 'the door page fresh alone'
    if b:
        return 'the lamp pages fresh alone'
    return 'only both together'


def table(title, cnt):
    total = sum(cnt.values())
    print('\n%s (%d)' % (title, total))
    for k, v in sorted(cnt.items(), key=lambda kv: -kv[1]):
        print('   %6d  %5.1f%%  %s' % (v, 100.0 * v / total if total else 0, k))


for kind in ('changed', 'return'):
    K = [r for r in rows if r['kind'] == kind]
    table('AS SHE CAME IN, %s rooms: out of date in her copy' % kind, Counter(what(*r['e']) for r in K))

one = [r for r in rows if r['kind'] == 'changed' and r['since'] and r['since'][2] == 1]
table('CHANGED rooms with exactly one change since her last visit: the change was to', Counter(
    'the door page' if r['since'][0] else 'a lamp page' if r['since'][1] else 'neither (?)' for r in one))

for kind in ('changed', 'return'):
    K = [r for r in rows if r['kind'] == kind]
    c = Counter('her copy does not answer' if r['f1'][OWN] == '?' else 'right' if r['f1'][OWN] == r['f1'][TRU] else 'WRONG' for r in K)
    table('HER COPY ABOUT THE DOOR AT HER FIRST FLIP, %s rooms (her door answers against the true ones)' % kind, c)
    W = [r for r in K if r['f1'][OWN] != '?' and r['f1'][OWN] != r['f1'][TRU]]
    table('   of the wrong ones: out of date at that flip', Counter(what(*r['f1'][D:M + 1]) for r in W))
    table('   of the wrong ones: mine, what would have made it right', Counter(fix(r['f1']) for r in W))


def naming(f):
    if f[OWN] == '?':
        return 'her copy does not answer'
    if f[OWN] == '-':
        return 'her copy named no switch'
    return 'named, flipped it, stayed shut' if str(f[PICK]) in f[OWN] else 'named, flipped another'


for kind in ('changed', 'return'):
    Mi = [r for r in rows if r['kind'] == kind and r['F'] == 1 and r['k'] > 1]
    print('\nMISSES in %s rooms where one flip was enough: %d' % (kind, len(Mi)))
    by = defaultdict(Counter)
    for r in Mi:
        by[naming(r['f1'])][what(*r['f1'][D:M + 1])] += 1
    for name, c in sorted(by.items(), key=lambda kv: -sum(kv[1].values())):
        print('   %s: %d' % (name, sum(c.values())))
        for k, v in sorted(c.items(), key=lambda kv: -kv[1]):
            print('      %5d  %s' % (v, k))
    table('   all of them: out of date at her first flip', Counter(what(*r['f1'][D:M + 1]) for r in Mi))
    table('   all of them: mine, what would have made her copy right at her first flip', Counter(
        'her copy was right about the door' if r['f1'][OWN] == r['f1'][TRU] else fix(r['f1']) for r in Mi))

for kind in ('changed', 'return'):
    O = [r for r in rows if r['kind'] == kind and r['opened'] and r['fz'][OWN] != '?' and str(r['fz'][PICK]) not in r['fz'][OWN]]
    table('DOORS THAT OPENED AT A FLIP HER COPY DID NOT NAME, %s rooms: out of date at that flip' % kind, Counter(what(*r['fz'][D:M + 1]) for r in O))
    table('   mine: with which fresh page her copy would have named that switch', Counter(
        ('the door page alone' if str(r['fz'][PICK]) in str(r['fz'][FD]) else '') + ('|' if str(r['fz'][PICK]) in str(r['fz'][FD]) and str(r['fz'][PICK]) in str(r['fz'][FL]) else '')
        + ('the lamp pages alone' if str(r['fz'][PICK]) in str(r['fz'][FL]) else '') or 'only both together' for r in O))

Dn = [r for r in rows if r['e'][0] == 1]
print('\nAN OUT-OF-DATE DOOR PAGE: she came in with one at %d visits; it was still out of date at her last flip at %d; fresh by then at %d' % (
    len(Dn), sum(r['fz'][D] == 1 for r in Dn), sum(r['fz'][D] == 0 for r in Dn)))
Ln = [r for r in rows if r['e'][1] > 0]
print('AN OUT-OF-DATE LAMP PAGE: she came in with one or more at %d visits; all still out of date at her last flip at %d; one or more made fresh at %d (all fresh at %d)' % (
    len(Ln), sum(r['fz'][L] >= r['e'][1] for r in Ln), sum(r['fz'][L] < r['e'][1] for r in Ln), sum(r['fz'][L] == 0 for r in Ln)))
Dc = [r for r in rows if r['since'] and r['since'][0] == 1]
print('THE DOOR PAGE HAD CHANGED SINCE HER LAST VISIT at %d visits: at her last flip her door page was still the old one at %d, fresh at %d' % (
    len(Dc), sum(r['fz'][D] == 1 for r in Dc), sum(r['fz'][D] == 0 for r in Dc)))
Lc = [r for r in rows if r['since'] and r['since'][1] > 0 and r['since'][0] == 0]
print('ONLY A LAMP PAGE HAD CHANGED SINCE HER LAST VISIT at %d visits: at her last flip a lamp page was still out of date at %d, none at %d' % (
    len(Lc), sum(r['fz'][L] > 0 for r in Lc), sum(r['fz'][L] == 0 for r in Lc)))

run, best = defaultdict(int), (0, None, None)
for r in every:
    if r['e'][0] == 1:
        run[r['room']] += 1
        if run[r['room']] > best[0]:
            best = (run[r['room']], r['room'], r['visit'])
    else:
        run[r['room']] = 0
print('THE LONGEST RUN of visits to one room, each begun with an out-of-date door page (whole record): %d visits, room %s, to her visit %s' % best)
