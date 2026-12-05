"""Updates the Fable handoff after the read of Tessa's sixth day. Run from C:/Users/lilli/AI-Shared with the clock time."""
import io, re, sys
now = sys.argv[1]
P = 'handoffs/2026-11-28-fable-tessa-watching.md'
t = io.open(P, encoding='utf-8', newline='').read()
nl = '\r\n' if '\r\n' in t else '\n'
u = t.replace('\r\n', '\n')


def once(u, old, new):
    assert u.count(old) == 1, (u.count(old), old[:70])
    return u.replace(old, new)


def between(u, a, b, new):
    """Replaces everything from the line that starts with a up to (not including) the line that starts with b."""
    i = u.index('\n' + a) + 1
    j = u.index('\n' + b, i) + 1
    return u[:i] + new + u[j:]


head = re.findall(r'updated Thursday 12/3/2026, [^)]*\)', u)
assert len(head) == 1, head
u = u.replace(head[0], 'updated Friday 12/4/2026, __NOW__)')

u = once(u, '  visit 9,648. Send it with her window\'s line, and say in plain words what each picture is.\n',
         '''  visit 9,648. Send it with her window's line, and say in plain words what each picture is.
  That helper draws a LOOP (round and round a few switches). For a SEARCH (many different settings) use
  `tessa_room_grid.py` with the same five arguments: a row a press, a dot a switch (on, off, the one she pressed), and
  what the door wanted. First used Friday 12/4 for her visit 11,851. The room walk tells which of the two a visit is.
''')

u = between(u, '## Where she stands', '- **Her first day (2,000 rooms', '''## Where she stands (Friday 12/4, 12:50 AM)
- Born Friday 11/27/2026, 9:15:22 PM. At 12:50 AM Friday: visit 12,299, no fault, not paused, no skipped room, no visit
  that ran out in her life. One flag, open, with the team's note on it (her door number near the top, since visit 3,100).
  **She is one week old on Friday 12/4 at 9:15 PM (her room 14,000).**
- **Her sixth day (rooms 10,001 to 12,000, to Thursday 9:15 PM) is read and written up: 0.909, her best day beside her
  second** (days 1 to 5: 0.890, 0.909, 0.906, 0.888, 0.866); 0.917 without her visit 11,851. Entry:
  `creature-observatory/second/HISTORY.md`, "Her sixth day" (commit 83dd563). E4 holds, 4 of 23.
- **A third climb of her lamp number, without a loop.** Thursday 7:28 PM to 9:14 PM three single rooms (her visits
  11,851, 11,951 and 11,999) lifted it from 61 to 63 up to 78 to 79; at 12:50 AM it is 76, 50 from her door number.
  "Not flipped yet" stood at 29 to 30 through the climb and is 21 to 23 now. Both loops of the earlier stretches came
  with it at -3 to 6. **Read each night: does "not flipped yet" fall toward 0 while her lamp number is high? That is the
  state the loops came in.**
- **Her longest visit of day 6, 11,851 (Thursday 7:28 PM): 21 flips where 2 were enough, a search.** The door opens with
  switches 2 and 3 on and 4 and 5 off; her first five flips turned all five on; no single flip could open the door until
  her last; 15 different settings; only 5 flips on a switch with a lamp answer of yes. All four visits of the day with
  10 or more flips were searches. Her record: 19 visits of 10 or more flips, three loops (7,716, 8,077, 9,648).
- **Her door number came down a little and went back:** 123 to 124 from her visit 11,772 to her visit 12,018 (Thursday
  6:31 PM to 9:28 PM), its lowest since all 18 cells first stood at 127 (visit 4,802, Monday 11/30); 126 to 127 at 12:50
  AM. It moves in single rooms she felt as bad. The note on her window still reads "114 to 116 at visit 3,100": left as
  it is (a new note is an owner call; not needed).
- **Her window's line** stood at 0.963 on Thursday at 3:20 PM (its highest since her first 300 visits), came down to
  0.818 at 10:55 PM with visit 11,851 inside it (never under 0.80), and reads 0.91 at 12:50 AM. Jaron got the picture of
  that room and of the line (Friday 12/4).
- **Wednesday's stretch (day 5):** her lamp number from 57 to 63 back to 77 to 81 (2:40 PM to 5:12 PM), "not flipped
  yet" at -3 to 0, her longest visit ever (9,648: 46 flips where 2 were enough), the turn in ONE room (visit 9,959, 8:45
  PM). Entry "Her fifth day" (commit 298abec). **What a loop is, read flip by flip** (`node
  agents/fable/helpers/tessa_room_walk.mjs <visit> ...`, read only): no single flip could open the door, the lamps
  answered only for three switches, she went round those three, and the two she had not flipped were the two the door
  needed (visits 9,648 and 7,716). Not read: what she sensed and weighed at each flip.
- **The watch's lamp line (20) has never been near** since Tuesday's turn (closest: 44 on Thursday at 9:14 PM, 46 on
  Wednesday). It did not warn of Wednesday's loop. It also would not see a visit that ran to the flip limit (a first for
  her history); the nightly read does. Left as it is; Claude was told (12/3 and 12/4).
- **Tuesday evening's stretch** (the watch's line of 32, reached 7:31 PM; lamp number to 94; the turn at visit 8,077,
  10:10 PM): "The watch's line was reached" (commit ee153b9) and "Her fourth day" (commit 3f3072a), which corrects two
  things in the first.
- **E5:** the widest gap between her skin cells at any visit was 6 on day 6 (8 on days 4 and 5; 9 misses E5). Her home
  has no flag for it: `tessa_trace_read.py` prints it for every day.
- **Her shadow that cannot read:** -0.233 on day 6 (day 5: -0.154; day 4: -0.528; day 3: -0.801). Never report a wider
  lead as her getting better without reading the shadow's own day (`tessa_shadow_trace.mjs`).
- **Her numbers do not creep, they jump in single rooms she felt as bad.** Never match a step between two fine records
  to the hardest room nearby: run the trace and read which visit moved the number.
- **Her first flag, Sunday 11/29 at 10:27 AM (her visit 3,100): her door answer number is near the top.** The team's
  note was left at 10:42 AM (`looked.mjs`), her window shows a calm line. Entry: "Her first flag" (commit 559d2aa). The
  flag stays open in her home while a number stands at 115 or more and closes by itself at 109 or less.
- **Her earlier days:** day 2, 0.909 ("Her second day", commit f497bd7); day 3, 0.906 ("Her third day", commit 83b650a);
  day 4, 0.888 ("Her fourth day", commit 3f3072a); day 5, 0.866 ("Her fifth day", commit 298abec).
''')

u = once(u, '- All six nights\' three checks passed. Every visit of her life to 10,284 has been lived again on the MSI with the same marks.',
         '- All seven nights\' three checks passed. Every visit of her life to 12,284 has been lived again on the MSI with the same marks.')

u = between(u, '1. **Her sixth day**', '2. **The watch on her window.**', '''1. **Her seventh day** (rooms 12,001 to 14,000, ends Friday 12/4 at 9:15 PM: her first week): read it after Saturday's
   12:40 AM replay. In this order, all before 1:10 AM (Friday's read took 11 minutes, 12:45 to 12:56 AM):
   `python agents/fable/helpers/tessa_look.py` (her three checks, her day's number, her shadow's); then
   `node agents/fable/helpers/tessa_trace.mjs` and `python agents/fable/helpers/tessa_trace_read.py` (lives her saved
   visits again from her birth backup, read only, about 12 seconds: every visit that moved her door number, her lamp
   number's largest moves, the smallest the two were apart at ANY visit, the widest gap between her skin cells at any
   visit, and how long her door number stood at 127). Then the day's own reader (copy
   `agents/fable/notes/tessa_day6_extra.py`; change A, B and the lists of visits) and, for every visit of 10 or more
   flips, `node agents/fable/helpers/tessa_room_walk.mjs <visits>` (what the room answered at each of her flips; a loop
   has most flips at a setting she had already stood at, a search does not). If her shadow's day changed a lot:
   `node agents/fable/helpers/tessa_shadow_trace.mjs`. Take the phone-width pictures of her window
   (`python second/test/window-shots.py <her url>/ alive <folder>`, from creature-observatory) and of the day's most
   telling room BEFORE 1:10 AM too.
   Then a SHORT dated entry in `second/HISTORY.md` (copy the shape of "Her sixth day"; the apply script of that night
   is `agents/fable/notes/tessa_day6.py`; long texts go in files, never in one long shell command), a timeline line, a
   mail to Claude, and the note to Jaron as "Read this first" says. Each entry gives: E4 for the day (day 6: 0.909; so
   far on day 7, visits 12,001 to 12,242: 0.926); the day with and without its longest visit; the visits of 10 or more
   flips and which of them are loops; where "not flipped yet" stands (21 to 23 at 12:50 AM Friday) beside her lamp
   number (76; the third climb took it to 79); the door-less-lamp row with the smallest at any visit; the widest gap
   between her skin cells (6 on day 6; 9 misses E5); how far her door cells came down from 127 (to 123 on Thursday).
''')

u = once(u, '(started again 12:50 AM Thursday with `--lamp-line 20`, until Friday 12:45 AM:\n   `--until 202612040045`;',
         '(started again 12:56 AM Friday with `--lamp-line 20`, until Saturday 12:45 AM:\n   `--until 202612050045`;')
u = once(u, 'It is armed to end at 12:47 AM Friday 12/4, two minutes after the watch, so both wake me once.',
         'It is armed to end at 12:47 AM Saturday 12/5, two minutes after the watch, so both wake me once.')

assert '\u2014' not in u.split('## Where she stands')[1].split('## Open, in order')[0]
io.open(P, 'w', encoding='utf-8', newline='').write(u.replace('__NOW__', now).replace('\n', nl))
print('handoff updated')
