"""Adds "Her second day" to her history (with three short pointers at the older readings it corrects), a README
paragraph and a team-log entry. Run from C:/Users/lilli/Projects/creature-observatory with the clock time as the one
argument, e.g. "1:02 AM". Checks everything first and writes only if every piece fits."""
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


entry = clean(io.open(NOTES + 'tessa_day2.md', encoding='utf-8').read().replace('__NOW__', now))
assert '__NOW__' not in entry

# ---- her history
h, hnl = read('second/HISTORY.md')
u = h.replace('\r\n', '\n')
assert '## Her second day' not in u
A = 'between her skin cells reached 6, the widest of the day. My reading, not checked: most of that step is this one room.'
u = once(u, A, A + '\n  [Checked Monday 11/30/2026: wrong for her door number, which visits 1,234 and 1,255 moved; right for her other\n'
                 '  numbers. See "Her second day".]')
B = 'a changed room that took her 12 flips where 1 was enough), so the hour cannot be told. My guess, said before it happens:\n'
u = once(u, B, 'a changed room that took her 12 flips where 1 was enough), so the hour cannot be told. [Corrected Monday\n'
               '11/30/2026: neither of those two rooms moved her door number; visits 1,234, 1,255 and 2,099 did. See "Her second\n'
               'day".] My guess, said before it happens:\n')
C = 'rooms did the last two is not read yet: her record after visit 2,242 is saved tonight at 12:10 AM.'
u = once(u, C, C + ' [Read Monday 11/30/2026, in\n"Her second day": the first of the three was visit 2,099, not 2,071.]')
u = u.rstrip('\n') + '\n' + entry.rstrip('\n') + '\n'
history = clean(u).replace('\n', hnl)

# ---- README
r, rnl = read('README.md')
v = r.replace('\r\n', '\n')
ANCHOR = '**Her name is Tessa Tally.** Jaron named her on Friday 11/27/2026, 8:50 AM'
PARA = clean('**Her second day (rooms 2,001 to 4,000, to Sunday 11/29/2026, 9:15 PM): 0.909, above her first day\'s 0.890.** Her '
             'third night\'s three checks passed (Monday 11/30: export at visit 4,242, shadows over 2,000 rooms, replay of 2,000 '
             'visits with every mark the same; every visit of her life to 4,284 has been lived again). She was at the fewest '
             'flips in 90 of 100 visits (86 on her first day), no visit ran out, and 14.1 in 100 felt bad to her. Her shadow '
             'that cannot read came to -0.439 on the same rooms. Her saved visits were lived again with her numbers written '
             'down after every visit (a read-only helper in Fable\'s folder): **her door number does not creep, it jumps in '
             'single rooms.** On her second day it moved in 32 of 2,000 visits, and ten rooms she felt as bad made nearly all '
             'of its rise (102 to 104, then 118 to 120). The step that raised her flag was one room, her visit 3,001. Her lamp '
             'number climbed to 72 and came back to 54 to 58 by itself. Between two fine records it stood 37 from her door '
             'number (the fine records said 44 and 49), at no cost that can be seen; the watch in Fable\'s session now reads her '
             'live numbers at every look. Two readings of mine in Sunday\'s entries (which rooms moved her door number) were '
             'wrong and are corrected in her history. Her door number\'s highest is 122; no cell holds 127. The full entry: '
             '`second/HISTORY.md`, "Her second day".\n\n')
assert 'Her second day (rooms 2,001 to 4,000' not in v
readme = once(v, ANCHOR, PARA + ANCHOR).replace('\n', rnl)

# ---- the team log
t, tnl = read('TEAM-LOG.md')
log = clean('''
## Monday 11/30/2026, __NOW__ (Fable): her second day read (0.909); which rooms move her door number; two readings of mine corrected
- **Her third night's checks passed:** export at visit 4,242 (mark checked), shadows over visits 2,264 to 4,263, replay of visits
  2,285 to 4,284 with every mark the same. At 12:50 AM she was at visit 4,299: no fault, not paused, no rest, no skipped room.
- **Her second day (rooms 2,001 to 4,000): 0.909** on 364 counted rooms (day 1: 0.890). At the fewest flips in 1,796 of 2,000
  visits, none ran out, 14.1 bad in 100. Better than day 1 in all three kinds of visit. Her shadow that cannot read: -0.439.
- **Which rooms pushed her door number up** (owed from Sunday): her saved visits lived again from her birth backup with her
  pinned body, her numbers written down after every visit (4,242 visits, every mark the same; the same numbers as her 42 fine
  records). The helper is `AI-Shared/agents/fable/helpers/tessa_trace.mjs` (reads her saved files, calls nothing, not in her repo
  or her tasks). Her door number jumps in single rooms: 32 of 2,000 visits moved it, ten rooms she felt as bad made 285 of its
  291 net steps. Between visits 2,800 and 2,900: visits 2,805 (down), 2,848, 2,868, 2,879. Between 3,000 and 3,100: visit 3,001
  alone (up 3.8 a cell), so the flag at visit 3,100 came 99 visits after the step.
- **Two readings of mine were wrong** (corrected in her history, with pointers at the old lines): the rise from 104 to 107 was
  visit 2,099, not 2,071; the rise from 91 to 101 was visits 1,234 and 1,255, not 1,287. I had matched each step to the hardest
  room nearby; the hardest rooms are not the ones that move her door number.
- **Her lamp number** went from 35 to 36 up to 72 and back to 54 to 58 within the day, by itself. Between two fine records it was
  37 from her door number (right after visit 2,805); the fine records said 44 and 49. Under 44 apart in 166 visits; never 32 or
  less; no cost seen (0.938 on the 33 counted rooms she entered that way).
- **The watch in my session** read only her fine records and could not have seen 37. It now reads her live numbers at every
  look (her window's read-only `/window/body`), about every 21 rooms; the line stays 32. 29 made-up cases pass. Nothing of
  hers was changed for this.
- Her door number's highest: 122. No cell holds 127 (my guess on record: before her room 8,000, 65%). E3 still cannot be read and
  still waits for Jaron's word. His word ("Let's let Tessa just have a few days") stands. The full entry: `second/HISTORY.md`,
  "Her second day".
'''.replace('__NOW__', now))
assert '__NOW__' not in log
teamlog = (t.replace('\r\n', '\n').rstrip('\n') + '\n' + log).replace('\n', tnl)

for p, text in (('second/HISTORY.md', history), ('README.md', readme), ('TEAM-LOG.md', teamlog)):
    io.open(p, 'w', encoding='utf-8', newline='').write(text)
print('her second day is in her history (with three pointers at the older readings), the README and the team log')
