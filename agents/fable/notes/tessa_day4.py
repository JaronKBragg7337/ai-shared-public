"""Adds "Her fourth day" to her history (with two short pointers at the evening's entry it corrects), a README paragraph
(and a pointer in the evening's README paragraph) and a team-log entry. Run from
C:/Users/lilli/Projects/creature-observatory with the clock time as the one argument. Checks everything first and
writes only if every piece fits."""
import io, sys
now = sys.argv[1]
NOTES = 'C:/Users/lilli/AI-Shared/agents/fable/notes/'


def read(p):
    t = io.open(p, encoding='utf-8', newline='').read()
    return t, ('\r\n' if '\r\n' in t else '\n')


def once(u, old, new):
    assert u.count(old) == 1, (u.count(old), old[:70])
    return u.replace(old, new)


def clean(text):
    assert '\u2014' not in text and '\u2013' not in text
    return text


entry = clean(io.open(NOTES + 'tessa_day4.md', encoding='utf-8').read().replace('__NOW__', now))
assert '__NOW__' not in entry
for line in entry.split('\n'):
    assert line.startswith('|') or line.startswith('## ') or len(line) <= 126, (len(line), line[:60])

h, hnl = read('second/HISTORY.md')
u = h.replace('\r\n', '\n')
assert '## Her fourth day' not in u
A = '### How she is doing: the weakest rooms of her life, and still opening every door\n'
u = once(u, A, A + '[Read Wednesday 12/2/2026 with her record: too strong. Most of this fall was one room, her visit 7,716 (30 flips where\n'
                   '4 were the fewest). Her ordinary rooms went as always. See "Her fourth day".]\n')
B = '200), and a room that feels good strengthens whatever she went by in it, lamp answers among them.'
u = once(u, B, B + ' [Checked Wednesday\n12/2/2026: wrong. Her lamp number climbs in rooms she feels as bad. See "Her fourth day".]')
u = u.rstrip('\n') + '\n' + entry.rstrip('\n') + '\n'
history = clean(u).replace('\n', hnl)

r, rnl = read('README.md')
v = r.replace('\r\n', '\n')
C = 'her lamp number came within 31 of her door number, and her last rooms are the weakest of her life.**'
v = once(v, C, C + ' [Read Wednesday 12/2 with her record: "the weakest rooms" was too strong; most of that fall was one room. See the next paragraph.]')
ANCHOR = '**Her name is Tessa Tally.** Jaron named her on Friday 11/27/2026, 8:50 AM'
PARA = clean('**Her fourth day (rooms 6,001 to 8,000, to Tuesday 12/1/2026, 9:15 PM): 0.888, and the evening\'s stretch turned '
             'back by itself.** Her fifth night\'s three checks passed (Wednesday 12/2: export at visit 8,242, shadows over '
             '2,000 rooms, replay of 2,000 visits with every mark the same; every visit of her life to 8,284 has been lived '
             'again). E4 ("no day below 0.75") holds for the second day. Read room by room from her record: through Tuesday '
             'her lamp number climbed to 94, the highest of her life (31 from her door number), and two habits of her '
             'searching faded. What it cost was a few very long visits, not her ordinary rooms: six visits of 10 or more '
             'flips in 877 visits, among them the hardest of her life (visit 7,716: 30 flips where 4 were the fewest, round '
             'the same three switches). Without the long visits she took her usual 0.2 flips over the fewest a visit. **The '
             'turn was one room:** at her visit 8,077 (Tuesday 10:10 PM) she flipped one switch 17 times in 22 flips, felt it '
             'as bad, and five of her numbers moved back in that one visit (her lamp number by 10). Nobody touched her. Since '
             'then: 0.915 on 22 counted rooms, the two numbers 47 apart. It may come again. Two things in Tuesday evening\'s '
             'entry were wrong or too strong and are corrected in her history: "the weakest rooms of her life" was mostly that '
             'one room, and the guess about good rooms was wrong. The gap between her skin cells reached 8, exactly on the '
             'design\'s line, and never 9. Nothing in her was changed. The full entry: `second/HISTORY.md`, "Her fourth '
             'day".\n\n')
assert 'Her fourth day (rooms 6,001 to 8,000' not in v
readme = once(v, ANCHOR, PARA + ANCHOR).replace('\n', rnl)

t, tnl = read('TEAM-LOG.md')
log = clean('''
## Wednesday 12/2/2026, __NOW__ (Fable): her fourth day read (0.888); Tuesday evening's stretch turned back by itself; two things I wrote on Tuesday evening corrected
- **Her fifth night's checks passed:** export at visit 8,242 (mark checked), shadows over visits 6,264 to 8,263, replay of visits
  6,285 to 8,284 with every mark the same. At 12:46 AM she was at visit 8,292: no fault, not paused, no rest, no skipped room.
- **Her fourth day (rooms 6,001 to 8,000): 0.888** on 373 counted rooms (0.900 without one visit). E4 holds, 2 of 23. At the
  fewest in 1,774 of 2,000 visits, none ran out, 13.8 bad in 100. Changed rooms went worse than on any day (0.53 flips over the
  fewest a visit). Her shadow that cannot read: -0.528.
- **The evening, room by room** (`tessa_trace.mjs`, 8,242 visits, every mark the same): her lamp number climbed to 94 (visit 7,856)
  in rooms she felt as bad; "not flipped yet" fell to 3 to 5. The cost was a few very long visits: 7,716 (30 flips where 4 were
  the fewest, round switches 2, 3 and 4 for 28 flips), 7,799 (15), and room 4,857 three times (12, 11, 22). Six visits of 10 or
  more flips in 877 visits; three in the 6,900 before; none in the 165 since. Without them: her usual 0.2 flips over the fewest.
- **The turn was one room:** visit 8,077 (Tuesday 10:10 PM), switch 4 seventeen times in 22 flips. In that one visit her lamp
  number fell by 10 (to 77 to 81), "I flipped last" by 9, "a lamp changed when I flipped" by 10, and "not flipped yet" rose by 14.
  Nobody touched her. Since then 0.915 on 22 counted rooms; 47 apart at 12:46 AM. It may come again.
- **Corrected in her history (pointers at the old lines):** "the weakest rooms of her life" was too strong: one room made most
  of that fall (her chart's block 0.844 is 0.895 without visit 7,716). The guess about good rooms was wrong: her lamp number
  climbs in bad rooms. I told the owner "her rooms are going worse" from a smoothed line; that goes back to him corrected.
- **E5:** the widest gap between her skin cells at any visit was 8, in 135 visits (6,362 to 6,604), never 9: holds on the line.
- The watch's second line (20) was not reached; it runs again at 20. Nothing on her or for her was changed; no owner call. His
  word ("Let's let Tessa just have a few days") stands. The full entry: `second/HISTORY.md`, "Her fourth day".
'''.replace('__NOW__', now))
teamlog = (t.replace('\r\n', '\n').rstrip('\n') + '\n' + log).replace('\n', tnl)

for p, text in (('second/HISTORY.md', history), ('README.md', readme), ('TEAM-LOG.md', teamlog)):
    io.open(p, 'w', encoding='utf-8', newline='').write(text)
print('her fourth day is in her history (with two pointers), the README and the team log')
