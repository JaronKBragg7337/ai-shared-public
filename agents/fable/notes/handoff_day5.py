"""Updates the Fable handoff after the read of Tessa's fifth day. Run from C:/Users/lilli/AI-Shared with the clock time."""
import io, sys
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


u = once(u, '(written Saturday 11/28/2026; updated Wednesday 12/2/2026, 3:31 PM)', '(written Saturday 11/28/2026; updated Thursday 12/3/2026, __NOW__)')

u = once(u, '  write as if she could. How she could be made visible (the sheet\'s options) is his open call: never decide it for him.\n',
         '''  write as if she could. How she could be made visible (the sheet's options) is his open call: never decide it for him.
- **A picture of her DOING something beats her chart.** `python agents/fable/helpers/tessa_room_picture.py <visit>
  <out.png> "<title>" "<when>" "<closing line>"` draws one visit from her saved record at phone width (her presses top
  to bottom, the switches left to right, which switches a lamp reacted to). Read only. First used Thursday 12/3 for her
  visit 9,648. Send it with her window's line, and say in plain words what each picture is.
''')

u = between(u, '## Where she stands', '- **Her first day (2,000 rooms', '''## Where she stands (Thursday 12/3, 12:48 AM)
- Born Friday 11/27/2026, 9:15:22 PM. At 12:48 AM Thursday: visit 10,295, no fault, not paused, no skipped room, no visit
  that ran out in her life. One flag, open, with the team's note on it (her door number near the top, since visit 3,100).
- **Her fifth day (rooms 8,001 to 10,000, to Wednesday 9:15 PM) is read and written up: 0.866, and 0.890 without one
  visit** (days 1 to 4: 0.890, 0.909, 0.906, 0.888). Entry: `creature-observatory/second/HISTORY.md`, "Her fifth day"
  (commit 298abec). E4 holds, 3 of 23.
- **The stretch came again on Wednesday 12/2 and turned back by itself again.** 2:40 PM to 5:12 PM: her lamp number
  climbed from 57 to 63 back to 77 to 81, in rooms she felt as bad; "not flipped yet" fell to -3 to 0. In that state
  came **her longest visit, 9,648 (5:01 PM): 46 flips where 2 were enough** (flip limit 128). The turn was ONE room:
  visit 9,959 (8:45 PM), five numbers moved back in it (lamp by 8). Since then 0.899 on 54 counted rooms; at 12:48 AM
  her lamp number is 51 to 54, 73 from her door number, and "not flipped yet" is 25 to 26. It may come a third time.
- **What a loop is, read flip by flip** (`node agents/fable/helpers/tessa_room_walk.mjs <visit> ...`, read only: her
  saved flips walked through the room's truth table). In visits 9,648 and 7,716 no single flip could open the door
  (45 of 46 flips, 29 of 30), the lamps answered only for switches 2, 3 and 4, she went round those three, and the two
  switches she had not flipped (1 and 5) were the two the door needed. Only three visits of her record have most flips
  at a setting she had already stood at (7,716, 8,077, 9,648), all three with "not flipped yet" near 0. Not read: what
  she sensed and weighed at each flip, and what she senses in a room she returns to without touching (visit 8,077).
- **The watch's lamp line did not warn of Wednesday's stretch** (never closer than 46 from Tuesday's turn on). The sign
  both stretches share is "not flipped yet" near 0, which the watch does not read. It also would not see a visit that
  ran to the flip limit (a first for her history); the nightly read does. Left as it is; Claude was told (12/3).
- **Her window's line fell to 0.673 on Wednesday evening** (lowest after her first 300 visits) for exactly the 50 counted
  rooms visit 9,648 stayed inside it. One room, as on Tuesday. Jaron got the picture of that room and of the line.
- **Tuesday evening's stretch** (the watch's line of 32, reached 7:31 PM; lamp number to 94; the turn at visit 8,077,
  10:10 PM): "The watch's line was reached" (commit ee153b9) and "Her fourth day" (commit 3f3072a), which corrects two
  things in the first.
- **Her door number rests at the top** since Monday 11/30 (first cell at 127 after her visit 4,707, all 18 after 4,802).
  Day 5: a cell at 127 after 1,978 of 2,000 visits, none under 124. No cost seen. The note on her window still reads
  "114 to 116 at visit 3,100": left as it is (a new note is an owner call; not needed).
- **E5 holds on the line:** the widest gap between her skin cells at any visit was 8 again on day 5 (lamp answer, 15
  visits, 9,383 to 9,397), never 9. Her home has no flag for it: `tessa_trace_read.py` prints it for every day.
- **Her shadow that cannot read:** -0.154 on day 5 (day 4: -0.528; day 3: -0.801, when one of its numbers had reached
  the bottom). Never report a wider lead as her getting better without reading the shadow's own day
  (`tessa_shadow_trace.mjs`).
- **Her door number does not creep, it jumps in single rooms she felt as bad.** Never match a step between two fine
  records to the hardest room nearby: run the trace and read which visit moved the number.
- **Her first flag, Sunday 11/29 at 10:27 AM (her visit 3,100): her door answer number is near the top.** The team's
  note was left at 10:42 AM (`looked.mjs`), her window shows a calm line. Entry: "Her first flag" (commit 559d2aa). The
  flag stays open in her home while a number stands at 115 or more and closes by itself at 109 or less.
- **Her earlier days:** day 2, 0.909 ("Her second day", commit f497bd7); day 3, 0.906 ("Her third day", commit 83b650a);
  day 4, 0.888 ("Her fourth day", commit 3f3072a).
''')

u = once(u, '- All five nights\' three checks passed. Every visit of her life to 8,284 has been lived again on the MSI with the same marks.',
         '- All six nights\' three checks passed. Every visit of her life to 10,284 has been lived again on the MSI with the same marks.')

u = between(u, '1. **Her fifth day**', '2. **The watch on her window.**', '''1. **Her sixth day** (rooms 10,001 to 12,000, ends Thursday 12/3 at 9:15 PM): read it after Friday's 12:40 AM replay.
   In this order, all before 1:10 AM: `python agents/fable/helpers/tessa_look.py` (her three checks, her day's number,
   her shadow's); then `node agents/fable/helpers/tessa_trace.mjs` and `python agents/fable/helpers/tessa_trace_read.py`
   (lives her saved visits again from her birth backup, read only, about 12 seconds: every visit that moved her door
   number, her lamp number's largest moves, the smallest the two were apart at ANY visit, the widest gap between her
   skin cells at any visit, and how long her door number stood at 127). Then the day's own reader (copy
   `agents/fable/notes/tessa_day5_extra.py` and change the visit numbers) and, for every visit of 10 or more flips,
   `node agents/fable/helpers/tessa_room_walk.mjs <visits>` (what the room answered at each of her flips). If her
   shadow's day changed a lot: `node agents/fable/helpers/tessa_shadow_trace.mjs`.
   Then a SHORT dated entry in `second/HISTORY.md` (copy the shape of "Her fifth day"; the apply script of that night
   is `agents/fable/notes/tessa_day5.py`; long texts go in files, never in one long shell command), a timeline line, a
   mail to Claude, and the note to Jaron as "Read this first" says (with a picture of a room if one stood out). Each
   entry gives: E4 for the day (day 5: 0.866; so far on day 6, visits 10,001 to 10,242: 0.903); the day with and
   without its longest visit; the visits of 10 or more flips and which of them are loops; where "not flipped yet"
   stands (25 to 26 at 12:48 AM Thursday; both stretches came with it near 0) and whether her lamp number climbs again
   (51 to 54); the door-less-lamp row with the smallest at any visit; the widest gap between her skin cells (8 on days
   4 and 5; 9 misses E5); whether her door cells still rest at 127. Between her visits 10,243 and 10,295 some visit
   moved four numbers by about 7 (lamp down, "not flipped yet" up): find it in the trace.
''')

u = once(u, '(started again 12:46 AM Wednesday with `--lamp-line 20`, until Thursday 12:45 AM:\n   `--until 202612030045`;',
         '(started again 12:50 AM Thursday with `--lamp-line 20`, until Friday 12:45 AM:\n   `--until 202612040045`;')
u = once(u, 'It is armed to end at 12:47 AM Thursday 12/3, two minutes after the watch, so both wake me once.',
         'It is armed to end at 12:47 AM Friday 12/4, two minutes after the watch, so both wake me once.')
u = once(u, '''- Mail to Claude: `python agents/fable/helpers/sendmail.py "<subject>" <bodyfile>`; timeline:''',
         '''- Her window's pages answer a plain script only with the watch's request header (`User-Agent: window-watch`, as in
  `tessa_watch.py`); without it they answer 403.
- Mail to Claude: `python agents/fable/helpers/sendmail.py "<subject>" <bodyfile>`; timeline:''')
u = once(u, '''  until it is back. Late in the week: light work only; heavy builds go right after the reset.''',
         '''  until it is back. Late in the week: light work only; heavy builds go right after the reset.
  Thursday 12/3, 1:00 AM: the session works, so the plan is live; Claude linked the Ground page (creature-observatory
  commit ed50089).''')

io.open(P, 'w', encoding='utf-8', newline='').write(u.replace('__NOW__', now).replace('\n', nl))
print('handoff updated')
