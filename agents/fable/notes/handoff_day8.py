"""Updates the Fable handoff after the read of Tessa's eighth day. Run from C:/Users/lilli/AI-Shared with the clock time."""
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


head = re.findall(r'updated Saturday 12/5/2026, [^)]*\)', u)
assert len(head) == 1, head
u = u.replace(head[0], 'updated Sunday 12/6/2026, __NOW__)')

u = once(u, '  yes at her first flip. `agents/fable/notes/tessa_day7_more.py` counts these by day (about one changed room in six).\n',
         '''  yes at her first flip. `agents/fable/notes/tessa_day8_more.py` counts these by day (about one changed room in six).
  `tessa_room_grid.py` draws this kind too: it puts a green bar on every row from which one press would have opened
  the door, and takes the words beside the later presses as a sixth argument (for example "back and forth"). First
  sent Sunday 12/6 for her visit 16,112. **Never tie a dip of her window's line to a changed or returned room:** the
  line counts first visits only (Sunday's dip was her visit 16,202, not 16,112).
''')

u = between(u, '## Where she stands', '- **Her first day (2,000 rooms', '''## Where she stands (Sunday 12/6, 12:46 AM)
- Born Friday 11/27/2026, 9:15:22 PM. At 12:46 AM Sunday: visit 16,293, no fault, not paused, no skipped room, no visit
  that ran out in her life. One flag, open, with the team's note on it (her door number near the top, since visit 3,100).
- **Her eighth day (rooms 14,001 to 16,000, to Saturday 9:15 PM) is read and written up: 0.922, her best day** (days 1
  to 7: 0.890, 0.909, 0.906, 0.888, 0.866, 0.909, 0.898). Entry: `creature-observatory/second/HISTORY.md`, "Her eighth
  day" (commit 944fa6f). E4 holds, 6 of 23. At the fewest in 1,806 of 2,000 visits and 357 flips over the fewest in all,
  both the best of any day; first visits and returns to an unchanged room better than ever.
- **A FOURTH CLIMB of her lamp number is under way (Saturday 10:25 PM on):** from 64 to 66 up to 77 to 79 in four rooms
  she felt as bad (her visits 16,098, 16,102, 16,112, 16,202); 77 to 78 at 12:46 AM, 46 from her door number (124 to
  126), the closest since Thursday night. "Not flipped yet" stands at 44 to 46 (its highest ever), so the state both
  earlier loops came in is not there. The three climbs before turned back by themselves (one room on Tuesday and on
  Wednesday, a whole day on Friday). **Read first on Monday: did it turn back, and how.**
- **HER NEAREST TO A FLIP LIMIT: her visit 16,112 (Saturday 10:36 PM):** room 9,635, 3 switches, changed, one touch: 14
  flips where 1 was enough, 14 of the room's limit of 32 (before: 46 of 128). The door answer of yes was there at 8 of
  her 14 flips while she went between switches 1 and 2; 8 flips at a setting she had already stood at: by the measure
  of her history her FOURTH LOOP, the first of its kind (one flip could open the door, "not flipped yet" high). The
  door opened; at her next visit she opened the same room in one flip. **A visit that reaches its limit ends with the
  door shut: that would be a first of her life. The watch does not see it; the nightly read does. If it happens: tell
  Claude and Jaron the same night as a first, not as harm; change nothing.** Each night list every visit of 9 or more
  flips in a room of 3 switches and the day's largest share of a limit (`tessa_day8_extra.py` prints both).
- **The room that changed while she was away is her steady weak spot,** and day 8 did not make it better: where one
  flip was enough she needed more in 53 of 267 such visits (19.9 in 100; 14.3 to 19.9 on every day). Her visit 15,351
  (Saturday 1:28 PM): 11 flips where 1 was enough AFTER touching 7 things, 9 of them on a switch with a lamp answer of
  yes. So it is not only touching too little (12,604 and 12,607 on Friday: one touch and none).
- **"My switch is on" fell further than ever:** from -43 to -40 to -65 to -63 on Saturday (its lowest before: -54),
  two thirds of it in two changed rooms (her visits 14,936 and 15,351); -67 to -66 at the end of her record. "I
  flipped last" rose 6.1 a cell on Saturday night, to -69 to -68 (it had been below -70 since Wednesday's turn). Not
  read what either does to her next rooms: read both each night.
- **Her window's line:** highest of her life 0.980 on Friday at 11:43 PM (her visit 14,206); 0.86 to 0.96 through
  Saturday; 0.87 on her window at 12:46 AM Sunday (its dip is her visit 16,202: a first visit, 13 flips where 2 were
  enough, a search). Jaron got that line and the picture of visit 16,112 (Sunday 12/6).
- **Her record: 25 visits of 10 or more flips.** Loops by the measure of her history: 7,716, 8,077, 9,648 (Tuesday 12/1
  and Wednesday 12/2, "not flipped yet" near 0) and 16,112 (another kind). What the first kind is, read flip by flip
  (`node agents/fable/helpers/tessa_room_walk.mjs <visit> ...`, read only): no single flip could open the door, the
  lamps answered only for three switches, she went round those three, and the two she had not flipped were the two the
  door needed (visits 9,648 and 7,716).
- **Her door number:** down to 124 to 125 for 230 visits on Saturday (2:09 AM to 4:54 AM), back at 127 in all 18 cells
  from 11:25 AM, 124 to 126 at 12:46 AM Sunday. Its lowest since it reached the top (visit 4,802, Monday 11/30) is 123
  (Thursday evening). The note on her window still reads "114 to 116 at visit 3,100" and "her lamp number (63)": that
  is the team's note of 11/29, left as it is (a new note is an owner call; not needed).
- **The watch's lamp line (20) has never been near** since Tuesday's turn (closest since: 44 on Thursday, 45 on Saturday
  night). It did not warn of Wednesday's loop or of 16,112. Left as it is; Claude was told (12/3 to 12/6). An idea for
  my own helper, not built: let the watch read her last rooms on her window and end early when a visit ran out.
- **E5:** the widest gap between her skin cells at any visit was 7 on day 8, at one visit (14,003); 6 or less at every
  other (8 on days 4 and 5; 9 misses E5). Her home has no flag for it: `tessa_trace_read.py` prints it for every day.
- **Her shadow that cannot read:** -0.444 on day 8 (day 7: -0.537; day 6: -0.233; day 5: -0.154). Never report a wider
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
  11,851); day 7, 0.898 ("Her seventh day", commit 7961bc0, with her first week in short, her lamp number coming down
  by itself, and the table of the rooms where one flip was enough).
''')

u = once(u, '- All eight nights\' three checks passed. Every visit of her life to 14,284 has been lived again on the MSI with the same marks.',
         '- All nine nights\' three checks passed. Every visit of her life to 16,284 has been lived again on the MSI with the same marks.')

u = between(u, '1. **Her eighth day**', '2. **The watch on her window.**', '''1. **Her ninth day** (rooms 16,001 to 18,000, ends Sunday 12/6 at 9:15 PM): read it after Monday's 12:40 AM replay. In
   this order, all before 1:10 AM (Sunday's read took 8 minutes of running, 12:45 to 12:53 AM, and the writing after):
   `python agents/fable/helpers/tessa_look.py` (her three checks, her day's number, her shadow's); then
   `node agents/fable/helpers/tessa_trace.mjs` and `python agents/fable/helpers/tessa_trace_read.py` (lives her saved
   visits again from her birth backup, read only, about 12 seconds: every visit that moved her door number, her lamp
   number's largest moves, the smallest the two were apart at ANY visit, the widest gap between her skin cells at any
   visit, and how long her door number stood at 127). Then the day's own readers: copy
   `agents/fable/notes/tessa_day8_extra.py` (change A, B and DAY; it finds the day's long visits itself and takes more
   visits as arguments) and `agents/fable/notes/tessa_day8_more.py <rooms>` (change `DAYS = 8` to 9, the two lines
   `for dy in (6, 7, 8):` to `(7, 8, 9)` and the pair `(14001, 16000)` near the end to the day's bounds: the one-flip
   misses by day, touches on returns, every visit to a room, the highest of her window's line). For every visit of 10
   or more flips, and the day's largest misses,
   `node agents/fable/helpers/tessa_room_walk.mjs <visits>` (what the room answered at each of her flips: a loop has
   most flips at a setting she had already stood at, a search does not, and the third kind has a door answer of yes at
   her first flip). If her shadow's day changed a lot: `node agents/fable/helpers/tessa_shadow_trace.mjs`. Take the
   phone-width pictures of her window (`python second/test/window-shots.py <her url>/ alive <folder>`, from
   creature-observatory) and of the day's most telling room BEFORE 1:10 AM too.
   Then a SHORT dated entry in `second/HISTORY.md` (copy the shape of "Her eighth day"; the apply script of that night
   is `agents/fable/notes/tessa_day8.py`; long texts go in files, never in one long shell command), a timeline line, a
   mail to Claude, and the note to Jaron as "Read this first" says. Each entry gives: E4 for the day (day 8: 0.922; so
   far on day 9, visits 16,001 to 16,242: 0.867); the visits of 10 or more flips and which kind each is; the largest
   share of a flip limit (14 of 32 on Saturday night); where "not flipped yet" stands (44 to 46 at 12:46 AM Sunday)
   beside her lamp number (77 to 78); "my switch is on" (-67 to -66) and "I flipped last" (-69 to -68); the
   door-less-lamp row with the smallest at any visit; the widest gap between her skin cells (7 at one visit of day 8;
   9 misses E5); how far her door cells came down from 127. With day 10 (read Tuesday 12/8) E2's ten days are complete.
''')

u = once(u, '(started again 12:58 AM Saturday with `--lamp-line 20`, until Sunday 12:45 AM:\n   `--until 202612060045`;',
         '(started again 12:53 AM Sunday with `--lamp-line 20`, until Monday 12:45 AM:\n   `--until 202612070045`;')
u = once(u, 'It is armed to end at 12:47 AM Sunday 12/6, two minutes after the watch, so both wake me once.',
         'It is armed to end at 12:47 AM Monday 12/7, two minutes after the watch, so both wake me once.')

assert '\u2014' not in u.split('## Where she stands')[1].split('## Open, in order')[0]
io.open(P, 'w', encoding='utf-8', newline='').write(u.replace('__NOW__', now).replace('\n', nl))
print('handoff updated')
