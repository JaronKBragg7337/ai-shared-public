"""Updates the Fable handoff after the read of Tessa's seventh day. Run from C:/Users/lilli/AI-Shared with the clock time."""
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


head = re.findall(r'updated Friday 12/4/2026, [^)]*\)', u)
assert len(head) == 1, head
u = u.replace(head[0], 'updated Saturday 12/5/2026, __NOW__)')

u = once(u, '  what the door wanted. First used Friday 12/4 for her visit 11,851. The room walk tells which of the two a visit is.\n',
         '''  what the door wanted. First used Friday 12/4 for her visit 11,851. The room walk tells which of the two a visit is.
  A THIRD kind, first read Saturday 12/5: a room that changed while she was away, where one flip was enough from the
  start and she took many with one touch or none (her visits 12,604 and 12,607). The walk shows it as a door answer of
  yes at her first flip. `agents/fable/notes/tessa_day7_more.py` counts these by day (about one changed room in six).
''')

u = between(u, '## Where she stands', '- **Her first day (2,000 rooms', '''## Where she stands (Saturday 12/5, 12:52 AM)
- Born Friday 11/27/2026, 9:15:22 PM. **One week old since Friday 12/4 at 9:15 PM (her room 14,000).** At 12:52 AM
  Saturday: visit 14,301, no fault, not paused, no skipped room, no visit that ran out in her life. One flag, open, with
  the team's note on it (her door number near the top, since visit 3,100).
- **Her seventh day (rooms 12,001 to 14,000, to Friday 9:15 PM) is read and written up: 0.898** (days 1 to 6: 0.890,
  0.909, 0.906, 0.888, 0.866, 0.909). Entry: `creature-observatory/second/HISTORY.md`, "Her seventh day" (commit
  7961bc0); it holds her first week in short. E4 holds, 5 of 23. Her calmest day: 12 visits of 4 or more flips over the
  fewest (22 to 30 on her other days), no visit above 10 flips.
- **Her lamp number came down by itself on Friday,** without a loop and without one large turn: 78 to 79 at the day's
  start, 56 to 62 at its end, 47 to 51 at 12:52 AM (its lowest since her second day), 76 from her door number (the
  farthest since her first day). "Not flipped yet" rose to 34 to 37 (37 to 40 at 12:49 AM, its highest since her third
  day). Both loops of the earlier stretches came with it at -3 to 6. **Read each night: does "not flipped yet" fall
  toward 0 while her lamp number is high? That is the state the loops came in.** Tonight it is far off.
- **Her window's line reached the highest of her life, 0.980, on Friday at 11:43 PM** (her visit 14,206), with 33 counted
  rooms in a row at the fewest (14,079 to 14,211). 0.965 at the end of her record (visit 14,238), 0.93 on her window at
  12:49 AM: what took it down in between is not in her record yet. **Read that first on Sunday** (a visit of 11 flips
  at 14,126 is already in her record: a changed room, a search).
- **The day's longest visit, 13,854 (Friday 7:30 PM):** a first visit, 10 flips where 4 were enough, one of 32 settings
  opens the door, 10 different settings and none twice. A search. Jaron got its picture and her window's line
  (Saturday 12/5).
- **The day's largest miss, 12,604 and 12,607 (Friday 4:30 and 4:32 AM):** room 7,505, 3 switches, changed, then the
  same again: one flip was enough from the start and she took 9 each time, with one touch and with none; the door
  answer of yes was there at 3 and at 4 of her flips. Over her whole week: where one flip is enough she took it on
  every first visit from her visit 5,525 to her visit 14,038 (3,558 in a row); in a changed room she needs more about
  one time in six, on every day. Not read: what she sensed, and why she touches so little in a changed room.
- **Her record: 21 visits of 10 or more flips, three loops (7,716, 8,077, 9,648),** all from Tuesday 12/1 and Wednesday
  12/2. What a loop is, read flip by flip (`node agents/fable/helpers/tessa_room_walk.mjs <visit> ...`, read only): no
  single flip could open the door, the lamps answered only for three switches, she went round those three, and the two
  she had not flipped were the two the door needed (visits 9,648 and 7,716).
- **Her door number** was back at 127 in all 18 cells by Friday 1:24 AM; one room took it to 124 (her visit 13,589,
  Friday 4:19 PM); 127 in all 18 at 12:52 AM. Its lowest since it reached the top (visit 4,802, Monday 11/30) is 123
  (Thursday evening). The note on her window still reads "114 to 116 at visit 3,100" and "her lamp number (63)": that
  is the team's note of 11/29, left as it is (a new note is an owner call; not needed).
- **The watch's lamp line (20) has never been near** since Tuesday's turn (closest since: 44 on Thursday at 9:14 PM). It
  did not warn of Wednesday's loop, and it would not see a visit that ran to the flip limit (a first for her history);
  the nightly read does. Left as it is; Claude was told (12/3, 12/4, 12/5).
- **E5:** the widest gap between her skin cells at any visit was 6 on day 7 (8 on days 4 and 5; 9 misses E5). **One visit
  of day 8 already stands at 7** (14,003, her lamp number): read it on Sunday. Her home has no flag for it:
  `tessa_trace_read.py` prints it for every day.
- **Her shadow that cannot read:** -0.537 on day 7 (day 6: -0.233; day 5: -0.154; day 4: -0.528). Never report a wider
  lead as her getting better without reading the shadow's own day (`tessa_shadow_trace.mjs`).
- **Her numbers do not creep, they jump in single rooms she felt as bad.** Never match a step between two fine records
  to the hardest room nearby: run the trace and read which visit moved the number.
- **Her window's line and chart blocks are pulled down by ONE long visit** (her last 50 and 100 counted rooms): never
  report "her rooms are going worse" from them alone. Leave the longest visit out and read again.
- **Her first flag, Sunday 11/29 at 10:27 AM (her visit 3,100): her door answer number is near the top.** The team's
  note was left at 10:42 AM (`looked.mjs`), her window shows a calm line. Entry: "Her first flag" (commit 559d2aa). The
  flag stays open in her home while a number stands at 115 or more and closes by itself at 109 or less.
- **Her earlier days:** day 2, 0.909 ("Her second day", commit f497bd7); day 3, 0.906 ("Her third day", commit 83b650a);
  day 4, 0.888 ("Her fourth day", commit 3f3072a, with Tuesday's stretch, her lamp number at 94 and the first two
  loops; it corrects two things in "The watch's line was reached", commit ee153b9); day 5, 0.866 ("Her fifth day",
  commit 298abec, with Wednesday's stretch, her longest visit, 9,648: 46 flips where 2 were enough, and the turn in ONE
  room, visit 9,959); day 6, 0.909 ("Her sixth day", commit 83dd563, with the third climb and the search of visit
  11,851).
''')

u = once(u, '- All seven nights\' three checks passed. Every visit of her life to 12,284 has been lived again on the MSI with the same marks.',
         '- All eight nights\' three checks passed. Every visit of her life to 14,284 has been lived again on the MSI with the same marks.')

u = between(u, '1. **Her seventh day**', '2. **The watch on her window.**', '''1. **Her eighth day** (rooms 14,001 to 16,000, ends Saturday 12/5 at 9:15 PM): read it after Sunday's 12:40 AM replay.
   In this order, all before 1:10 AM (Saturday's read took 13 minutes, 12:45 to 12:58 AM):
   `python agents/fable/helpers/tessa_look.py` (her three checks, her day's number, her shadow's); then
   `node agents/fable/helpers/tessa_trace.mjs` and `python agents/fable/helpers/tessa_trace_read.py` (lives her saved
   visits again from her birth backup, read only, about 12 seconds: every visit that moved her door number, her lamp
   number's largest moves, the smallest the two were apart at ANY visit, the widest gap between her skin cells at any
   visit, and how long her door number stood at 127). Then the day's own readers: copy
   `agents/fable/notes/tessa_day7_extra.py` (change A, B and DAY; it finds the day's long visits itself and takes more
   visits as arguments) and run `agents/fable/notes/tessa_day7_more.py <rooms>` (change DAYS to 8: the one-flip misses
   by day, touches on returns, every visit to a room, the highest of her window's line). For every visit of 10 or more
   flips, and the day's largest misses, `node agents/fable/helpers/tessa_room_walk.mjs <visits>` (what the room
   answered at each of her flips: a loop has most flips at a setting she had already stood at, a search does not, and
   the third kind has a door answer of yes at her first flip). If her shadow's day changed a lot:
   `node agents/fable/helpers/tessa_shadow_trace.mjs`. Take the phone-width pictures of her window
   (`python second/test/window-shots.py <her url>/ alive <folder>`, from creature-observatory) and of the day's most
   telling room BEFORE 1:10 AM too.
   Then a SHORT dated entry in `second/HISTORY.md` (copy the shape of "Her seventh day", without the week part; the
   apply script of that night is `agents/fable/notes/tessa_day7.py`; long texts go in files, never in one long shell
   command), a timeline line, a mail to Claude, and the note to Jaron as "Read this first" says. Each entry gives: E4
   for the day (day 7: 0.898; so far on day 8, visits 14,001 to 14,242: 0.963); the day with and without its longest
   visit; the visits of 10 or more flips and which kind each is; where "not flipped yet" stands (37 to 40 at 12:49 AM
   Saturday) beside her lamp number (47 to 51); the door-less-lamp row with the smallest at any visit; the widest gap
   between her skin cells (6 on day 7; one visit of day 8 at 7; 9 misses E5); how far her door cells came down from
   127 (to 124 on Friday).
''')

u = once(u, '(started again 12:56 AM Friday with `--lamp-line 20`, until Saturday 12:45 AM:\n   `--until 202612050045`;',
         '(started again 12:58 AM Saturday with `--lamp-line 20`, until Sunday 12:45 AM:\n   `--until 202612060045`;')
u = once(u, 'It is armed to end at 12:47 AM Saturday 12/5, two minutes after the watch, so both wake me once.',
         'It is armed to end at 12:47 AM Sunday 12/6, two minutes after the watch, so both wake me once.')

assert '\u2014' not in u.split('## Where she stands')[1].split('## Open, in order')[0]
io.open(P, 'w', encoding='utf-8', newline='').write(u.replace('__NOW__', now).replace('\n', nl))
print('handoff updated')
