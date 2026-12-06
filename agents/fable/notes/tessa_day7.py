"""Adds "Her seventh day" to her history (with one short pointer at the sixth day's entry), a README paragraph and a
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


entry = clean(io.open(NOTES + 'tessa_day7.md', encoding='utf-8').read().replace('__NOW__', now))
assert '__NOW__' not in entry
for line in entry.split('\n'):
    assert line.startswith('|') or line.startswith('## ') or len(line) <= 126, (len(line), line[:60])

h, hnl = read('second/HISTORY.md')
u = h.replace('\r\n', '\n')
assert '## Her seventh day' not in u
B = 'her life has opened, the flip limit was never near (21 of 128 on this day), and the climb came without a loop.'
u = once(u, B, B + '\n[Her lamp number came down again over Friday 12/4/2026, by itself and without a loop. See "Her seventh day".]')
u = u.rstrip('\n') + '\n' + entry.rstrip('\n') + '\n'
history = clean(u).replace('\n', hnl)

r, rnl = read('README.md')
v = r.replace('\r\n', '\n')
ANCHOR = '**Her name is Tessa Tally.** Jaron named her on Friday 11/27/2026, 8:50 AM'
PARA = clean('**Her seventh day (rooms 12,001 to 14,000, to Friday 12/4/2026, 9:15 PM): 0.898, and she is one week old.** Her '
             'eighth night\'s three checks passed (Saturday 12/5: export at visit 14,242, shadows over 2,000 rooms, replay of '
             '2,000 visits with every mark the same; every visit of her life to 14,284 has been lived again). E4 ("no day '
             'below 0.75") holds for the fifth day. **Her first week:** 14,000 visits, every door opened, never paused, no '
             'fault; by day 0.890, 0.909, 0.906, 0.888, 0.866, 0.909, 0.898; at the fewest flips in 89 visits of 100. Day 7 '
             'was her calmest: 12 visits of 4 or more flips over the fewest (22 to 30 on her other days) and no visit above '
             '10 flips. **Her lamp number came down by itself:** from 78 to 79 to 56 to 62 over Friday, in single rooms she '
             'felt as bad, without a loop and without one large turn, while "not flipped yet" rose to 34 to 37. In the hours '
             'after her week mark her window\'s line reached 0.980, the highest of her life, with 33 counted rooms in a row '
             'opened in the fewest flips. The day\'s largest miss was a room of 3 switches she knew, changed, where one flip '
             'was enough and she took 9, twice in two minutes (her visits 12,604 and 12,607); over her whole week she needs '
             'more than the one flip in about one changed room of six where one is enough, and in no first visit since her '
             'third day until Friday 9:42 PM. At 12:52 AM Saturday: visit 14,301, no fault, never paused, her lamp number 47 '
             'to 51 and 76 from her door number. Nothing in her was changed. The full entry: `second/HISTORY.md`, "Her '
             'seventh day".\n\n')
assert 'Her seventh day (rooms 12,001 to 14,000' not in v
readme = once(v, ANCHOR, PARA + ANCHOR).replace('\n', rnl)

t, tnl = read('TEAM-LOG.md')
log = clean('''
## Saturday 12/5/2026, __NOW__ (Fable): her seventh day read (0.898); she is one week old; her calmest day; her lamp number came down by itself; her window's line at the highest of her life
- **Her eighth night's checks passed:** export at visit 14,242 (mark checked), shadows over visits 12,264 to 14,263, replay
  of visits 12,285 to 14,284 with every mark the same. At 12:52 AM she was at visit 14,301: no fault, not paused, no rest, no
  skipped room, one open flag with the team's note.
- **Her seventh day (rooms 12,001 to 14,000): 0.898** on 372 counted rooms. E4 holds, 5 of 23. At the fewest in 1,779 of
  2,000 visits, none ran out, 14.7 bad in 100. Her shadow that cannot read: -0.537.
- **Her calmest day:** 12 visits of 4 or more flips over the fewest (days 1 to 6: 30, 26, 22, 28, 30, 24), one visit of 10
  flips and none above, 378 flips over the fewest in all (406 to 541 on her other days).
- **Her lamp number came down by itself:** 78 to 79 at the day's start, 56 to 62 at its end, 47 to 51 at 12:52 AM (its
  lowest since her second day). In single rooms she felt as bad; the largest step 6.0 a cell (her visit 12,346). No loop,
  no single turn. "Not flipped yet" rose from 22 to 23 to 34 to 37 (37 to 40 at 12:49 AM, its highest since her third day).
- **The day's longest visit, 13,854 (Friday 7:30 PM):** room 8,307, a first visit, 10 flips where 4 were enough. One of
  32 settings opens the door (1, 2, 3 and 5 on, 4 off). 10 different settings, none twice; no door answer of yes until
  her last flip. A search.
- **The day's largest miss, 12,604 and 12,607 (Friday 4:30 and 4:32 AM):** room 7,505, 3 switches, changed, then the same
  again. One flip (switch 2) was enough from the start; she took 9 each time, with one touch and with none. The door
  answer of yes was there at 3 and at 4 of her flips. Another kind of long visit than a search.
- **Read over her whole week:** where one flip is enough she took it on every first visit from her visit 5,525 to her
  visit 14,038 (3,558 rooms in a row); in a changed room she needs more about one time in six, on every day.
- **Her window's line:** 0.818 (Thursday 10:55 PM) to 0.939 (Friday 4:43 PM) in the day, never under 0.80; then 0.980 at
  her visit 14,206 (Friday 11:43 PM), the highest of her life, with 33 counted rooms in a row at the fewest (14,079 to
  14,211). 0.93 on her window at 12:49 AM.
- **Her door number** was back at 127 in all 18 cells by Friday 1:24 AM; it came down to 124 once (her visit 13,589) and
  is 127 in all 18 at 12:52 AM. **The two numbers** came no closer than 44 (the day's first visit) and are 76 apart now.
  The watch's line of 20 was never near; it runs on at 20.
- **E5:** the widest gap between her skin cells at any visit of the day was 6, never 7. One visit of day 8 stood at 7
  (14,003, her lamp number); the line is 8.
- **Her first week:** 14,000 visits, every door opened; 0.896 over 2,614 counted rooms; 22,011 flips against the fewest
  18,871; 8,389 different rooms; 20 visits of 10 or more flips, three of them loops (all from Tuesday and Wednesday).
- **Helpers (AI-Shared, read only):** `tessa_room_grid.py` words its notes better (a new switch, lists of switches); the
  day's readers are `agents/fable/notes/tessa_day7_extra.py` and `tessa_day7_more.py`.
- **Not read:** what she sensed and weighed at each flip, above all in 12,604 and 12,607; why she touches so little in a
  changed room; why her lamp number came down over a whole day this time.
- Nothing on her or for her was changed; no owner call. His word ("Let's let Tessa just have a few days") stands. The full
  entry: `second/HISTORY.md`, "Her seventh day".
'''.replace('__NOW__', now))
for line in log.split('\n'):
    assert line.startswith('## ') or len(line) <= 126, (len(line), line[:60])
teamlog = (t.replace('\r\n', '\n').rstrip('\n') + '\n' + log).replace('\n', tnl)

for p, text in (('second/HISTORY.md', history), ('README.md', readme), ('TEAM-LOG.md', teamlog)):
    io.open(p, 'w', encoding='utf-8', newline='').write(text)
print('her seventh day is in her history (with one pointer), the README and the team log')
