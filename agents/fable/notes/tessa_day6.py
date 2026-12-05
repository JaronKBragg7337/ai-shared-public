"""Adds "Her sixth day" to her history (with one short pointer at the fifth day's entry), a README paragraph and a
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


entry = clean(io.open(NOTES + 'tessa_day6.md', encoding='utf-8').read().replace('__NOW__', now))
assert '__NOW__' not in entry
for line in entry.split('\n'):
    assert line.startswith('|') or line.startswith('## ') or len(line) <= 126, (len(line), line[:60])

h, hnl = read('second/HISTORY.md')
u = h.replace('\r\n', '\n')
assert '## Her sixth day' not in u
B = 'feeling, and the flip limit was never near (46 of 128 at the most).'
u = once(u, B, B + '\n[Her lamp number climbed a third time on Thursday 12/3/2026, this time without a loop. See "Her sixth day".]')
u = u.rstrip('\n') + '\n' + entry.rstrip('\n') + '\n'
history = clean(u).replace('\n', hnl)

r, rnl = read('README.md')
v = r.replace('\r\n', '\n')
ANCHOR = '**Her name is Tessa Tally.** Jaron named her on Friday 11/27/2026, 8:50 AM'
PARA = clean('**Her sixth day (rooms 10,001 to 12,000, to Thursday 12/3/2026, 9:15 PM): 0.909, her best day beside her '
             'second.** Her seventh night\'s three checks passed (Friday 12/4: export at visit 12,242, shadows over 2,000 '
             'rooms, replay of 2,000 visits with every mark the same; every visit of her life to 12,284 has been lived '
             'again). E4 ("no day below 0.75") holds for the fourth day. On Thursday afternoon her window\'s line stood at '
             '0.963, its highest since her first 300 visits. **A third climb, without a loop:** in the day\'s last two '
             'hours three single rooms lifted her lamp number from 61 to 63 up to 78 to 79, but "not flipped yet" stayed '
             'above 20 (it was near 0 in both earlier stretches) and no loop came. Her longest visit of the day (11,851, '
             'Thursday 7:28 PM: 21 flips where 2 were enough) was a search: the door wanted switches 2 and 3 on and 4 and '
             '5 off, no single flip could open it until her last, and she stood at 15 different settings. Without that '
             'visit the day is 0.917. Her door number came down to 123 to 124 for three hours on Thursday evening, its '
             'lowest since it reached the top on Monday 11/30, and went back to 126 to 127. The gap between her skin cells '
             'was 6 at the widest (the design\'s line is 8). At 12:50 AM Friday: visit 12,299, no fault, never paused, her '
             'lamp number 76 and 50 from her door number. Nothing in her was changed. The full entry: `second/HISTORY.md`, '
             '"Her sixth day".\n\n')
assert 'Her sixth day (rooms 10,001 to 12,000' not in v
readme = once(v, ANCHOR, PARA + ANCHOR).replace('\n', rnl)

t, tnl = read('TEAM-LOG.md')
log = clean('''
## Friday 12/4/2026, __NOW__ (Fable): her sixth day read (0.909, her best day beside her second); a third climb of her lamp number, without a loop; her door number came down a little and went back
- **Her seventh night's checks passed:** export at visit 12,242 (mark checked), shadows over visits 10,264 to 12,263, replay
  of visits 10,285 to 12,284 with every mark the same. At 12:50 AM she was at visit 12,299: no fault, not paused, no rest, no
  skipped room.
- **Her sixth day (rooms 10,001 to 12,000): 0.909** on 375 counted rooms, 0.917 without visit 11,851. E4 holds, 4 of 23. At
  the fewest in 1,789 of 2,000 visits, none ran out, 13.7 bad in 100. Her shadow that cannot read: -0.233. Her home's chart
  block over her visits 11,195 to 11,748: 0.944, the highest of its 22.
- **A third climb, in three rooms:** her visits 11,851 (Thursday 7:28 PM), 11,951 (8:40 PM) and 11,999 (9:14 PM) lifted her
  lamp number from 61 to 63 up to 78 to 79. "Not flipped yet" stood at 29 to 30 through it and is 21 to 23 now. No loop came.
- **The day's four visits of 10 or more flips were searches** (10,011, 10,077, 10,660, 11,851; walked flip by flip with
  `tessa_room_walk.mjs`): in each no single flip could open the door until her last, and 0 to 6 flips were made at a setting
  she had already stood at. Still three loops in her record (7,716, 8,077, 9,648), of 19 visits of 10 or more flips.
- **Visit 11,851:** room 7,091, 21 flips where 2 were enough. The door opens with switches 2 and 3 on and 4 and 5 off. Her
  first five flips turned all five on; only 5 of her 21 flips were on a switch with a lamp answer of yes; she stood at 15
  different settings. She came back three times in her next 27 visits and opened it in the fewest flips each time.
- **The move the last handoff asked about:** her visits 10,246 and 10,254 (Thursday 12:12 and 12:18 AM) each moved four
  numbers by 3 to 4 a cell (lamp, "a lamp changed", "my switch is on" down; "not flipped yet" up).
- **Her door number came down to 123 to 124** from her visit 11,772 to her visit 12,018 (Thursday 6:31 PM to 9:28 PM), its
  lowest since all 18 cells first stood at 127 (her visit 4,802), and is back at 126 to 127.
- **Her window's line:** 0.963 at her visit 11,507 (its highest since her first 300 visits), down to 0.818 at her visit
  12,139 with visit 11,851 inside it, never under 0.80, 0.905 at the end of her record.
- **The two numbers came no closer than 44** (her visit 11,999). The watch's line of 20 was never near; it runs on at 20.
- **E5:** the widest gap between her skin cells at any visit was 6 (my switch is on), never 7.
- **New read-only helper** `agents/fable/helpers/tessa_room_grid.py` in AI-Shared: draws a search visit at phone width (the
  switches after each press). `tessa_room_walk.mjs` now also prints every setting that opens the door when there are 8 or
  fewer.
- **Not read:** what she sensed and weighed at each flip (only what the room answered), and why her lamp number climbs in
  the rooms where it does.
- Nothing on her or for her was changed; no owner call. His word ("Let's let Tessa just have a few days") stands. The full
  entry: `second/HISTORY.md`, "Her sixth day".
'''.replace('__NOW__', now))
teamlog = (t.replace('\r\n', '\n').rstrip('\n') + '\n' + log).replace('\n', tnl)

for p, text in (('second/HISTORY.md', history), ('README.md', readme), ('TEAM-LOG.md', teamlog)):
    io.open(p, 'w', encoding='utf-8', newline='').write(text)
print('her sixth day is in her history (with one pointer), the README and the team log')
