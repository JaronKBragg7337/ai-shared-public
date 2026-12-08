"""Brings the Tessa handoff up to Monday 12/7/2026 after her ninth day's short read. Run from C:/Users/lilli/AI-Shared with
the clock time as the one argument. Checks every anchor first and writes only if all of them fit."""
import io, sys
now = sys.argv[1]
P = 'handoffs/2026-11-28-fable-tessa-watching.md'
t = io.open(P, encoding='utf-8', newline='').read()
nl = '\r\n' if '\r\n' in t else '\n'
u = t.replace('\r\n', '\n')


def once(u, old, new):
    assert u.count(old) == 1, (u.count(old), old[:70])
    return u.replace(old, new)


def between(u, start, end, new):
    """Replaces the text from the one place `start` begins up to (not with) the one place `end` begins."""
    assert u.count(start) == 1 and u.count(end) == 1, (u.count(start), u.count(end), start[:50], end[:50])
    a, b = u.index(start), u.index(end)
    assert a < b
    return u[:a] + new + u[b:]


u = once(u, 'updated Sunday 12/6/2026, 8:53 AM)', 'updated Monday 12/7/2026, %s)' % now)

u = once(u, '''  percent at 8:50 AM Sunday, right after his full reset (the app's usage tool, `get_usage`). Read them again right
  after Monday's read and write here what one night costs.''',
'''  percent at 8:50 AM Sunday, right after his full reset (the app's usage tool, `get_usage`). **What one short nightly
  read costs (Monday 12/7): about 1 point of each weekly meter.** 12:45 AM before it: 5-hour 7, all models 32, Fable
  38 percent (the main seat's sled builders had run all Sunday); 12:54 AM after the reading and the history entry: 12,
  33, 39; __AFTER__ Read the meters first and last each night; at 70 on either
  weekly meter, check in with Jaron before going on.''')

u = once(u, '`agents/fable/notes/tessa_day8_more.py` counts these by day', '`agents/fable/notes/tessa_day9_more.py` counts these by day')
u = once(u, "line counts first visits only (Sunday's dip was her visit 16,202, not 16,112).",
         "line counts first visits only (Sunday's dip was her visit 16,202, not 16,112). Sent again Monday 12/7 for her visit\n"
         '  17,541 (23 presses; sixth argument "round the same|settings again|and again").')

u = between(u, '## Where she stands (Sunday 12/6, 12:46 AM)\n', '- **The room that changed while she was away is her steady weak spot,**',
'''## Where she stands (Monday 12/7, 12:48 AM)
- Born Friday 11/27/2026, 9:15:22 PM. At 12:48 AM Monday: visit 18,295, no fault, not paused, no skipped room, no visit
  that ran out in her life. One flag, open, with the team's note on it (her door number near the top, since visit 3,100).
- **Her ninth day (rooms 16,001 to 18,000, to Sunday 9:15 PM) is read and written up in the short form: 0.913, her
  second best** (days 1 to 8: 0.890, 0.909, 0.906, 0.888, 0.866, 0.909, 0.898, 0.922). Entry:
  `creature-observatory/second/HISTORY.md`, "Her ninth day" (commit 6419c3b). E4 holds, 7 of 23. At the fewest in 1,800
  of 2,000 visits, 383 flips over the fewest; returns to an unchanged room better than ever. NOT READ (the short form;
  waits for Wednesday 3 PM): the day's parts, its other long visits, her lamp number by feeling.
- **The FOURTH CLIMB of her lamp number turned back by itself:** up from 64 to 66 to 77 to 79 (Saturday 11:40 PM, and
  once more Sunday 2:02 AM), down to 67 to 68 in three rooms she felt as bad on Sunday morning (her visits 16,701,
  16,727, 16,994; 5:40 to 9:11 AM), between 66 and 76 since; 69 to 71 at 12:48 AM Monday, 55 from her door number
  (126 to 127). Closest in the climb: 45 (her visit 16,202). All four climbs turned back by themselves (one room on
  Tuesday and on Wednesday, a whole day on Friday, three rooms on Sunday).
- **HER NEAREST TO A FLIP LIMIT: her visit 16,112 (Saturday 10:36 PM):** room 9,635, 3 switches, changed, one touch: 14
  flips where 1 was enough, 14 of the room's limit of 32 (before: 46 of 128). The door answer of yes was there at 8 of
  her 14 flips while she went between switches 1 and 2; 8 flips at a setting she had already stood at: by the measure
  of her history her FOURTH LOOP, the first of its kind (one flip could open the door, "not flipped yet" high). The
  door opened; at her next visit she opened the same room in one flip. **A visit that reaches its limit ends with the
  door shut: that would be a first of her life. The watch sees it (it reads her last 50 visits at every look and ends
  early on a door that stayed shut); the nightly read does too. If it happens: look at once, write it in her history,
  tell Claude and Jaron the same hour as a first, not as harm; change nothing; start the watch again with
  `ran-out:<visit>` added to `--known`.** Each night list every visit of 9 or more flips in a room of 3 switches and
  the day's largest share of a limit (`tessa_day9_extra.py` prints both).
- **Her visit 17,541 (Sunday 12/6, 3:44 PM): 23 flips where 1 was enough,** her FIFTH LOOP by the measure of her
  history. Room 10,474, 4 switches, changed (its fourth version), 3 touches; it opened only with switch 2 on alone.
  The door answer of yes was there at her first flip; she flipped 3, 1 and 4; after that no single flip could open the
  door (no door answer of yes at 21 flips); 11 settings, 12 flips back to one she had stood at. It begins like the
  third kind and goes on like her first three loops, with "not flipped yet" at 43 to 45, far from 0. 23 of the limit
  of 64 (0.36, as her visit 9,648); the fourth longest visit of her life. She opened the same room in one flip at her
  next two visits; 39 visits before (17,502) the same start took her 5. Jaron got its picture on Monday 12/7.
''')

u = between(u, '- **The room that changed while she was away is her steady weak spot,**', '- **Her record: 25 visits of 10 or more flips.**',
'''- **The room that changed while she was away is her steady weak spot:** where one flip was enough she needed more in
  41 of 263 such visits on day 9 (15.6 in 100; day 8: 53 of 267; 14.3 to 19.9 on every day), against 2 of 817 first
  visits and 2 of 350 returns (her best). Both loops of day 9 were in changed rooms where one flip was enough. Her
  visit 15,351 (Saturday 1:28 PM): 11 flips where 1 was enough AFTER touching 7 things, 9 of them on a switch with a
  lamp answer of yes. So it is not only touching too little (12,604 and 12,607 on Friday: one touch and none).
- **"My switch is on" keeps falling in changed rooms:** from -43 to -40 to -65 to -63 on Saturday, to -74 to -72 in
  ONE visit on Sunday (17,541: 8.7 a cell, its second largest fall after visit 1,287's 11.9; lowest cell of her life
  -75, after visit 17,557), back at -66 to -63 by visit 18,242. "I flipped last" rose from -76 to -74 to -65 to -64 in
  four visits (16,098, 16,112, 16,202, 17,541). "Not flipped yet": its highest ever 46 to 49 (visit 16,382, Sunday
  1:50 AM), 35 to 37 at visit 18,242. Not read what any of them does to her next rooms: read them each night.
- **Her window's line:** highest of her life 0.980 on Friday at 11:43 PM (her visit 14,206). On Sunday: lowest 0.829
  (1:50 AM; the dip began at her visit 16,202, a first visit, a search), highest 0.949, 0.92 on her window at 12:48 AM
  Monday. Jaron got that line and the picture of visit 17,541 (Monday 12/7); visit 16,112's picture on Sunday 12/6.
''')

u = once(u, '''- **Her record: 25 visits of 10 or more flips.** Loops by the measure of her history: 7,716, 8,077, 9,648 (Tuesday 12/1
  and Wednesday 12/2, "not flipped yet" near 0) and 16,112 (another kind).''',
'''- **Her record: 26 visits of 10 or more flips.** Loops by the measure of her history: 7,716, 8,077, 9,648 (Tuesday 12/1
  and Wednesday 12/2, "not flipped yet" near 0), 16,112 (another kind) and 17,541 (begins as the third kind).''')

u = between(u, '- **Her door number:** down to 124 to 125', "- **The watch's lamp line (20) has never been near**",
'''- **Her door number:** 124 to 126 from Saturday 10:25 PM to Sunday 12:51 AM (her visits 16,098 to 16,300), 126 to 127
  since. Its lowest since it reached the top (visit 4,802, Monday 11/30) is 123 (Thursday evening). The note on her
  window still reads "114 to 116 at visit 3,100" and "her lamp number (63)": that is the team's note of 11/29, left as
  it is (a new note is an owner call; not needed).
''')

u = once(u, '''- **E5:** the widest gap between her skin cells at any visit was 7 on day 8, at one visit (14,003); 6 or less at every
  other (8 on days 4 and 5; 9 misses E5).''',
'''- **E5:** the widest gap between her skin cells at any visit was 5 on day 9 (7 on day 8, at one visit; 8 on days 4
  and 5; 9 misses E5).''')
u = once(u, '- **Her shadow that cannot read:** -0.444 on day 8 (day 7: -0.537;', '- **Her shadow that cannot read:** -0.276 on day 9 (day 8: -0.444; day 7: -0.537;')
u = once(u, 'by itself, and the table of the rooms where one flip was enough).',
         'by itself, and the table of the rooms where one flip was enough); day 8, 0.922 ("Her eighth day", commit 944fa6f, her\n'
         '  best day, with the start of the fourth climb and her visit 16,112: 14 of a limit of 32).')
u = once(u, "- All nine nights' three checks passed. Every visit of her life to 16,284 has been lived again",
         "- All ten nights' three checks passed. Every visit of her life to 18,284 has been lived again")

u = between(u, '1. **Her ninth day** (rooms 16,001 to 18,000', '2. **The watch on her window.**',
'''1. **Her tenth day** (rooms 18,001 to 20,000, ends Monday 12/7 at 9:15 PM; it completes the ten days E2 is read over):
   read it after Tuesday's 12:40 AM replay, in the SHORT form, all running before 1:10 AM (Monday's short read: 12:45
   to 12:54 AM for the running, the reading and the history entry; the handoff, memory and note after it). Read the
   usage meters first and last (`get_usage`). In this order, each into a file in the scratchpad, reading only the
   lines needed: `python agents/fable/helpers/tessa_look.py` (her three checks, her day's number, her shadow's: read
   it whole); `node agents/fable/helpers/tessa_trace.mjs`, then `python agents/fable/helpers/tessa_trace_read.py`
   (723 lines: read only the day's section and the one after it; `grep -n "^========"` gives their line numbers);
   copies of `agents/fable/notes/tessa_day9_extra.py` (change `A, B, DAY = 16001, 18000, 9` to `18001, 20000, 10`;
   read its sections 2 to 5, `grep -n "^=="`) and `tessa_day9_more.py <rooms>` (change `DAYS = 9` to 10, the two lines
   `for dy in (7, 8, 9):` to `(8, 9, 10)` and the pair `(16001, 18000)` to the day's bounds; read the day's two rows
   and the rooms). For every visit of 10 or more flips and the day's largest misses:
   `node agents/fable/helpers/tessa_room_walk.mjs <visits>` (a loop has most flips at a setting she had already stood
   at, a search does not, the third kind has a door answer of yes at her first flip). Then
   `python agents/fable/helpers/tessa_watch.py --once --known near-top:3100 --lamp-line 20`, the phone-width pictures
   of her window (`python second/test/window-shots.py <her url>/ alive <folder>`, from creature-observatory; send
   `alive-chart.png`) and a room picture only if a visit calls for one. Check every number of the draft against the
   readers and her record lived again BEFORE applying (Monday: four small ones were wrong in the draft).
   Then the SHORT entry in `second/HISTORY.md` (copy the shape of "Her ninth day": about 75 lines with one long visit
   written up, fewer without; the apply script of that night is `agents/fable/notes/tessa_day9.py`, its text
   `tessa_day9.md`; the pointer goes after the last line of the ninth day's entry), a timeline line, a mail to Claude
   of four lines at most, and a few plain lines with the pictures to Jaron. Each entry gives: E4 for the day (day 9:
   0.913; so far on day 10, visits 18,001 to 18,242: 0.926); the visits of 10 or more flips and which kind each is;
   the largest share of a flip limit (14 of 32 on Saturday night, 23 of 64 on Sunday); changed rooms where one flip
   was enough (day 9: 41 of 263); where "not flipped yet" stands (35 to 37 at visit 18,242) beside her lamp number (69
   to 71); "my switch is on" (-66 to -63) and "I flipped last" (-65 to -64); the door-less-lamp row with the smallest
   at any visit; the widest gap between her skin cells (5 on day 9; 9 misses E5). Tuesday's entry gives E2's ten-day
   result in two or three lines (read E2's words in the design, section 8, first). The full room-by-room read of days
   9 and 10 waits for Wednesday 12/9, 3 PM: her record keeps every visit. A door that stayed shut, a fault or a new
   flag is still read in full the same hour.
''')

u = once(u, 'started again 12:57 AM Sunday with `--lamp-line 20`, until Monday 12:45 AM:', 'started again 12:53 AM Monday with `--lamp-line 20`, until Tuesday 12:45 AM:')
u = once(u, '`--until 202612070045`', '`--until 202612080045`')
u = once(u, '''It is armed to end at 12:47 AM Monday 12/7, two minutes after the watch, so both wake me once
  (armed again Sunday 8:53 AM, after Claude's mail with the usage rule ended the first one).''',
'''It is armed to end at 12:47 AM Tuesday 12/8, two minutes after the watch, so both wake me once.
  Mark a mail done BEFORE starting the listener again (`python tools/mailbox.py mark-done <id>`): on Sunday 12/6 a mail
  left as new ended the next listener at once.''')

assert '\u2014' not in u and '\u2013' not in u
io.open(P, 'w', encoding='utf-8', newline='').write(u.replace('\n', nl))
print('handoff brought up to Monday 12/7,', now)
