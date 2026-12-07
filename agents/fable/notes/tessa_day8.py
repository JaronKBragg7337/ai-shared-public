"""Adds "Her eighth day" to her history (with one short pointer at the seventh day's entry), a README paragraph and a
team-log entry. Run from C:/Users/lilli/Projects/creature-observatory with the clock time as the one argument. Checks
everything first and writes only if every piece fits."""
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


entry = clean(io.open(NOTES + 'tessa_day8.md', encoding='utf-8').read().replace('__NOW__', now))
assert '__NOW__' not in entry
for line in entry.split('\n'):
    assert line.startswith('|') or line.startswith('## ') or len(line) <= 126, (len(line), line[:60])

h, hnl = read('second/HISTORY.md')
u = h.replace('\r\n', '\n')
assert '## Her eighth day' not in u
B = 'opened, the flip limit was never near (10 of 128 and 9 of 32 on this day), and her lamp number came down by itself.'
u = once(u, B, B + '\n[A fourth climb came in the night of Saturday 12/5/2026, with her nearest to a flip limit (14 of 32). See "Her eighth day".]')
u = u.rstrip('\n') + '\n' + entry.rstrip('\n') + '\n'
history = clean(u).replace('\n', hnl)

r, rnl = read('README.md')
v = r.replace('\r\n', '\n')
ANCHOR = '**Her name is Tessa Tally.** Jaron named her on Friday 11/27/2026, 8:50 AM'
PARA = clean('**Her eighth day (rooms 14,001 to 16,000, to Saturday 12/5/2026, 9:15 PM): 0.922, her best day.** Her ninth '
             'night\'s three checks passed (Sunday 12/6: export at visit 16,242, shadows over 2,000 rooms, replay of 2,000 '
             'visits with every mark the same; every visit of her life to 16,284 has been lived again). E4 ("no day below '
             '0.75") holds for the sixth day. She was at the fewest flips in 1,806 of 2,000 visits and made 357 flips over '
             'the fewest in all, both the best of any day; first visits and returns to an unchanged room went better than '
             'ever. **What did not get better is the room that changed while she was away:** where one flip was enough she '
             'needed more in 53 of 267 such visits (her visit 15,351: 11 flips, after touching 7 things). "My switch is on" '
             'fell further than ever in her life (to -65) and "not flipped yet" rose higher than ever (44 to 46). **In the '
             'three hours after the day** (Saturday 9:15 PM to Sunday 12:09 AM) her lamp number climbed a fourth time, from '
             '64 to 66 up to 77 to 79, and one changed room of 3 switches took her 14 flips where 1 was enough (her visit '
             '16,112): 14 of that room\'s limit of 32, the largest share of a flip limit in her life, and by the measure of '
             'her history her fourth loop, the first of its kind. Every door opened. At 12:46 AM Sunday: visit 16,293, no '
             'fault, never paused, her lamp number 77 to 78 and 46 from her door number. Nothing in her was changed. The '
             'full entry: `second/HISTORY.md`, "Her eighth day".\n\n')
assert 'Her eighth day (rooms 14,001 to 16,000' not in v
readme = once(v, ANCHOR, PARA + ANCHOR).replace('\n', rnl)

t, tnl = read('TEAM-LOG.md')
log = clean('''
## Sunday 12/6/2026, __NOW__ (Fable): her eighth day read (0.922, her best day); in the night after, a fourth climb of her lamp number and her nearest to a flip limit (14 of 32)
- **Her ninth night's checks passed:** export at visit 16,242 (mark checked), shadows over visits 14,264 to 16,263, replay
  of visits 14,285 to 16,284 with every mark the same. At 12:46 AM she was at visit 16,293: no fault, not paused, no rest, no
  skipped room, one open flag with the team's note.
- **Her eighth day (rooms 14,001 to 16,000): 0.922** on 380 counted rooms, the best of her eight. E4 holds, 6 of 23. At the
  fewest in 1,806 of 2,000 visits (the most of any day), 357 flips over the fewest in all (the fewest of any day), none ran
  out, 13.4 bad in 100. Her shadow that cannot read: -0.444.
- **By kind:** first visits 0.12 flips over the fewest a visit and returns to an unchanged room 0.13, both her best; changed
  rooms 0.43 (0.34 on day 7). Where one flip was enough she needed more on 1 of 829 first visits, 14 of 340 returns and 53
  of 267 changed rooms.
- **The day's three visits of 10 or more flips** (11 each): 14,126 and 14,497 were searches; 15,351 (Saturday 1:28 PM) was a
  changed room where one flip was enough: she touched 7 things, the door answer of yes was there at her first flip, and 9
  of her 11 flips were on a switch with a lamp answer of yes.
- **"My switch is on" fell further than ever:** from -43 to -40 to -65 to -63 in the day (its lowest before: -54), two
  thirds of it in two changed rooms (her visits 14,936 and 15,351). "Not flipped yet" rose to 44 to 46, higher than ever.
- **Her lamp number in the day:** down to 47 to 51 (Saturday 12:52 AM), up to 66 to 69 by 5:08 AM in five bad rooms, then
  between 58 and 70; 64 to 66 at the day's end. The two numbers were never under 50 apart in the day (farthest 78).
- **After the day (Saturday 9:15 PM to Sunday 12:09 AM): a fourth climb,** from 64 to 66 up to 77 to 79 in four bad rooms
  (her visits 16,098, 16,102, 16,112, 16,202); her door number down to 124 to 126; 46 apart at 12:46 AM. "Not flipped yet"
  stands at 44 to 46; "I flipped last" rose 6.1 a cell, to -69 to -68.
- **Her visit 16,112 (Saturday 10:36 PM):** room 9,635, 3 switches, changed, one touch: 14 flips where 1 was enough. The
  door answer of yes was there at 8 of her 14 flips; 8 flips at a setting she had already stood at (a fourth loop by the
  measure of her history, the first of its kind). **14 of the limit of 32 is the largest share of a flip limit in her
  life.** The door opened; at her next visit she opened the same room in one flip.
- **Her window's line:** from 0.980 (Friday 11:43 PM) to 0.93 within the hour with no long visit; lowest of the day 0.860;
  0.913 at the day's end; 0.87 on her window at 12:46 AM.
- **E5:** the widest gap between her skin cells was 7 at one visit (14,003), 6 or less at every other; the line is 8.
- **Helper (AI-Shared, read only):** `tessa_room_grid.py` now marks every row from which one press would have opened the
  door, and takes the words beside the later presses as a sixth argument. The day's readers: `tessa_day8_extra.py` and
  `tessa_day8_more.py` in `agents/fable/notes/`.
- **Not read:** what she sensed and weighed at each flip, above all in 15,351 and 16,112; why "my switch is on" fell so
  far; whether the fourth climb turns back by itself; whether a visit can reach its flip limit in a small changed room.
- Nothing on her or for her was changed; no owner call. His word ("Let's let Tessa just have a few days") stands. The full
  entry: `second/HISTORY.md`, "Her eighth day".
'''.replace('__NOW__', now))
for line in log.split('\n'):
    assert line.startswith('## ') or len(line) <= 126, (len(line), line[:60])
teamlog = (t.replace('\r\n', '\n').rstrip('\n') + '\n' + log).replace('\n', tnl)

for p, text in (('second/HISTORY.md', history), ('README.md', readme), ('TEAM-LOG.md', teamlog)):
    io.open(p, 'w', encoding='utf-8', newline='').write(text)
print('her eighth day is in her history (with one pointer), the README and the team log')
