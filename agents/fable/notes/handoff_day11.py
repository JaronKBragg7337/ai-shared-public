"""Brings the Tessa handoff up to Wednesday 12/9/2026 after her eleventh day's short read. Run from
C:/Users/lilli/AI-Shared with the clock time as the one argument. Checks every marker first and writes only if all fit."""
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


u = once(u, 'updated Tuesday 12/8/2026, 12:54 AM)', 'updated Wednesday 12/9/2026, %s)' % now)

USE = '  Jaron (percent, what is left, hours to the reset) and do only the look and the watch that night.**\n'
u = once(u, USE, USE + '''  **Wednesday 12/9:** 12:45 AM before the read: 5-hour 5, all models 67, Fable 47 percent (under the line, so the short
  read went ahead); 12:53 AM after the reading, the history entry and the picture: 9, 68, 48. **The usage week turns
  Wednesday 12/9 at 3 PM.** With it Claude's hold on new big Fable work ends (his mail of Sunday 12/6, 8:48 AM);
  Jaron's check-in line of 70 on either weekly meter stays, every week.
''')

u = between(u, '## Where she stands (Tuesday 12/8, 12:46 AM)\n',
            '- **Her ninth day (rooms 16,001 to 18,000, to Sunday 9:15 PM) is read and written up in the short form: 0.913, her\n',
            '''## Where she stands (Wednesday 12/9, 12:48 AM)
- Born Friday 11/27/2026, 9:15:22 PM. At 12:48 AM Wednesday: visit 22,295, no fault, not paused, no skipped room, no
  visit that ran out in her life. One flag, open, with the team's note on it (her door number near the top, since
  visit 3,100).
- **Her eleventh day (rooms 20,001 to 22,000, to Tuesday 9:15 PM) is read and written up in the short form: 0.899**
  (days 1 to 10: 0.890, 0.909, 0.906, 0.888, 0.866, 0.909, 0.898, 0.922, 0.913, 0.897; eleven days together 0.900 on
  4,133 counted rooms). Entry: `creature-observatory/second/HISTORY.md`, "Her eleventh day" (commit e30c804). E4
  holds, 9 of 23. **Three long visits, all searches, no loop:** 20,816 (a first visit, 16 flips where 2 were enough,
  16 of 128; her seventh longest), 20,276 (a return, 11 where 2), 20,402 (a changed room, 10 where 1, 10 of 64). 29
  visits of 10 or more flips in her record. **Changed rooms:** 40 of 273 where one flip was enough (14.7 in 100; day
  10: 13.2, her lowest); 0.320 flips over the fewest a visit (her best, by a hair). Her shadow that cannot read:
  -0.623. NOT READ (the short form): 15 of the 18 visits of 4 or more flips over the fewest; why 773 rooms were felt
  as neither (the most of any day).
- **Her door number fell in one visit on two days in a row:** 3.0 a cell at her visit 18,757 (Monday 6:20 AM, a
  changed room, a door answer of yes passed by) and 2.9 at 20,412 (Tuesday 2:12 AM, a room NEW to her, no door answer
  of yes passed by: there was none at her first three flips, and she flipped it when it came). Both times back at 127
  in about an hour (66 and 52 minutes; the second at her visit 20,484, 3:03 AM); lowest cell 123. A smaller fall
  (0.9) in a changed room at 20,886. Read each night whether it falls on a third day.
- **Her lamp number on day 11:** up to 74 to 77 at her visit 20,414 (47 from her door number, the closest of the day;
  never under 44), then down: 7.6 a cell in one visit at 21,607 (its largest fall since her visit 9,959), 63 to 67 at
  the day's end, 58 to 61 at 12:48 AM Wednesday, 66 from her door number (127). At the day's end "my switch is on"
  -67 to -63 and "not flipped yet" 34 to 36 (both part of the way back from day 10's moves), "a lamp changed when I
  flipped" -36 to -33.
- **Walked on Wednesday (20,276, 20,402, 20,412, 20,816):** in 20,402 the switch she flipped in place of the door
  answer of yes had NO lamp answer of yes; it was the switch that had opened the room's first version 24 visits
  earlier. One visit against Tuesday's reading (in 18,757, 18,849, 19,964 and 17,541 that switch had a lamp answer of
  yes). The count over all her changed rooms belongs to the fuller read after Wednesday 3 PM.
- **Her tenth day (rooms 18,001 to 20,000): 0.897,** no visit of 10 or more flips (the only such day), changed rooms
  38 of 287. **E2 IS COMPLETE AND HOLDS:** ahead of her shadow that cannot read on all ten of her first ten days (her
  31,189 flips against the shadow's 136,068). E3 still cannot be read (the script shadow is a new build and waits for
  Jaron).
''')

u = once(u, "- All eleven nights' three checks passed. Every visit of her life to 20,284 has been lived again on the MSI with the same marks.",
         "- All twelve nights' three checks passed. Every visit of her life to 22,284 has been lived again on the MSI with the same marks.")

u = between(u, "1. **Her eleventh day** (rooms 20,001 to 22,000, ends Tuesday 12/8 at 9:15 PM): read it after Wednesday's 12:40 AM\n",
            '2. **The watch on her window.**',
            '''1. **Her twelfth day** (rooms 22,001 to 24,000, ends Wednesday 12/9 at 9:15 PM): read it after Thursday's 12:40 AM
   replay, all running before 1:10 AM (Wednesday's short read: 12:45 to 12:51 AM for the running, the reading and the
   history entry). The usage week turns Wednesday 12/9 at 3 PM; the short form stays the nightly default because it is
   enough and cheap (1 to 2 points). Read the usage meters first and last (`get_usage`); **at 70 or more on either
   weekly meter, check in with Jaron first** (percent, what is left, time to the reset) and do only the look and the
   watch. In this order, each into a file in the scratchpad, reading only the lines needed (cut long lines with
   `cut -c1-300`; on Wednesday two reads came back too large):
   `python agents/fable/helpers/tessa_look.py` (her three checks, her day's number, her shadow's: read it whole);
   `node agents/fable/helpers/tessa_trace.mjs`, then `python agents/fable/helpers/tessa_trace_read.py` (854 lines:
   read only the day's section; `grep -n "^========"` gives the line numbers); copies of
   `agents/fable/notes/tessa_day11_extra.py` (change `A, B, DAY = 20001, 22000, 11` to `22001, 24000, 12`; read its
   sections 2 to 5 and its last two, `grep -n "^=="`) and `tessa_day11_more.py <rooms>` (change `DAYS = 11` to 12, the
   two lines `for dy in (9, 10, 11):` to `(10, 11, 12)` and the pair `(20001, 22000)` to the day's bounds; read only
   the day's rows: `grep -n "day 12"`, and the rooms at its end).
   For every visit of 10 or more flips and the largest one-visit moves of her door number:
   `node agents/fable/helpers/tessa_room_walk.mjs <visits>` (a loop has most flips at a setting she had already stood
   at, a search does not, the third kind has a door answer of yes at her first flip).
   Then `python agents/fable/helpers/tessa_watch.py --once --known near-top:3100 --lamp-line 20`, the phone-width
   pictures of her window (`python second/test/window-shots.py <her url>/ alive <folder>`, from creature-observatory;
   send `alive-chart.png`) and a room picture only if a visit calls for one. Check every number of the draft against
   the readers and her record lived again BEFORE applying (one inline check from `life.jsonl`, as on Wednesday: the
   times of the visits named, the count of visits of 10 or more flips, the largest one-visit moves of her door and
   lamp numbers, the runs of her window's line under 0.85).
   Then the SHORT entry in `second/HISTORY.md` (copy the shape of "Her eleventh day"; the apply script of that night is
   `agents/fable/notes/tessa_day11.py`, its text `tessa_day11.md`; the pointer goes after the last line of the
   eleventh day's entry), a timeline line, a mail to Claude of four lines at most, and a few plain lines with the
   picture to Jaron. Each entry gives: E4 for the day (day 11: 0.899; so far on day 12, visits 22,001 to 22,242:
   0.948); the visits of 10 or more flips and which kind each is; the largest share of a flip limit; changed rooms
   where one flip was enough (day 11: 40 of 273); whether her door number fell again in one visit (18,757: 3.0;
   20,412: 2.9); where her lamp number stands (58 to 61 at visit 22,242) beside "not flipped yet" (30 to 33); "my
   switch is on" (-63 to -59) and "a lamp changed when I flipped" (-37 to -34); the door-less-lamp row with the
   smallest at any visit; the widest gap between her skin cells (4 on days 10 and 11; 9 misses E5); the shadow's
   number for the day in one line (E2 is closed: held, 10 of 10).
   **After Wednesday 3 PM, once, from her record (it changes nothing on her):** the fuller room-by-room read of days 9
   to 12, with the count over all her changed rooms of which switch she flips in place of the door answer of yes (one
   with a lamp answer of yes? the switch that opened the room's earlier version?), and what the visits at each fall of
   her door number have in common. Read the meters before and after it; stop at 70.
   A door that stayed shut, a fault or a new flag is still read in full the same hour.
''')

u = once(u, '(started again 12:53 AM Tuesday with `--lamp-line 20`, until Wednesday 12:45 AM:\n   `--until 202612090045`;',
         '(started again 12:52 AM Wednesday with `--lamp-line 20`, until Thursday 12:45 AM:\n   `--until 202612100045`;')
u = once(u, 'It is armed to end at 12:47 AM Wednesday 12/9, two minutes after the watch',
         'It is armed to end at 12:47 AM Thursday 12/10, two minutes after the watch')

assert '\u2014' not in u[u.index('## Where she stands'):u.index('## Open, in order')]
io.open(P, 'w', encoding='utf-8', newline='').write(u.replace('\n', nl))
print('handoff brought up to Wednesday 12/9, %s' % now)
