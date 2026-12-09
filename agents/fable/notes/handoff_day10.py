"""Brings the Tessa handoff up to Tuesday 12/8/2026 after her tenth day's short read. Run from C:/Users/lilli/AI-Shared
with the clock time as the one argument. Checks every marker first and writes only if all of them fit."""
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


u = once(u, 'updated Monday 12/7/2026, 12:56 AM)', 'updated Tuesday 12/8/2026, %s)' % now)

u = once(u, '''  (other Fable work in those minutes, if any, is inside these). Read the meters first and last each night; at 70 on
  either weekly meter, check in with Jaron before going on.
''', '''  (other Fable work in those minutes, if any, is inside these). Read the meters first and last each night; at 70 on
  either weekly meter, check in with Jaron before going on. **Tuesday 12/8:** 12:46 AM before the read: 5-hour 2, all
  models 62, Fable 43 percent (the all-models week rose 29 points in a day; that was not this chat); 12:54 AM after
  the reading, the history entry and the picture: 7, 63, 45. **All models is 7 points under the 70 line with 1 day 14
  hours to the reset: on Wednesday at 12:45 AM read the meters BEFORE anything else; at 70 or more on either, tell
  Jaron (percent, what is left, hours to the reset) and do only the look and the watch that night.**
''')

u = between(u, '## Where she stands (Monday 12/7, 12:48 AM)\n',
            '- **Her ninth day (rooms 16,001 to 18,000, to Sunday 9:15 PM) is read and written up in the short form: 0.913, her\n',
            '''## Where she stands (Tuesday 12/8, 12:46 AM)
- Born Friday 11/27/2026, 9:15:22 PM. At 12:46 AM Tuesday: visit 20,293, no fault, not paused, no skipped room, no visit
  that ran out in her life. One flag, open, with the team's note on it (her door number near the top, since visit 3,100).
- **Her tenth day (rooms 18,001 to 20,000, to Monday 9:15 PM) is read and written up in the short form: 0.897** (days 1
  to 9: 0.890, 0.909, 0.906, 0.888, 0.866, 0.909, 0.898, 0.922, 0.913; ten days together 0.900 on 3,763 counted rooms).
  Entry: `creature-observatory/second/HISTORY.md`, "Her tenth day" (commit 1ad19a5). E4 holds, 8 of 23. **No long
  visit:** the longest took 9 flips (her visit 18,849, a search); the first day of her life with no visit of 10 or more
  flips; no loop; the largest share of a flip limit 4 of 32. **Changed rooms had their best day:** 38 of 287 where one
  flip was enough (13.2 in 100; days 1 to 9: 14.3 to 19.9); 0.322 flips over the fewest a visit (her best). NOT READ
  (the short form): the day's parts, why about half the rooms of its first 1,000 visits were felt as neither, the 22
  visits of 4 or more flips over the fewest (14 of them: 6 flips where 2 were enough in a room of 5 switches).
- **E2 IS COMPLETE AND HOLDS (Tuesday 12/8):** ahead of her shadow that cannot read on all ten of her first ten days
  (she 0.866 to 0.922, the shadow -0.801 to -0.154). Over 20,000 visits her 31,189 flips against the shadow's 136,068;
  the shadow ran out 892 times, she never. The scrambled shadow: the no-reading shadow's flips in 20,263 of 20,263
  visits. E3 still cannot be read (the script shadow is a new build and waits for Jaron).
- **Her door number fell 3.0 a cell in ONE visit (her visit 18,757, Monday 12/7, 6:20 AM):** its largest fall in one
  visit since her first 300 visits (next: 2.4 at 14,408). A changed room of 3 switches, one touch, 3 flips where 1 was
  enough. All 18 cells at 124 for 92 visits; back at 127 at her visit 18,849 (7:26 AM). Closest to her lamp number in
  the day: 49. Read each night whether it falls again in a changed room.
- **Her lamp number on day 10:** between 64 and 75, no fifth climb; 70 to 73 at 12:46 AM Tuesday, 54 from her door
  number (127). "My switch is on" rose from -73 to -70 to -61 to -59 and "not flipped yet" fell from 43 to 45 to 29 to
  31, most of both in three bad rooms (her visits 18,042, 19,322, 19,992).
- **Walked on Tuesday (18,757, 18,849, 19,964):** in each, the switch she flipped in place of the door answer of yes
  had a lamp answer of yes and had not been flipped yet, as in 17,541. Three visits are not a count; the count over all
  her changed rooms belongs to the full read after Wednesday 3 PM.
- **Seen live, not yet read: her visit 20,276 (Tuesday 12:34 AM),** a return to an unchanged room of 5 switches, 11
  flips where 2 were enough (flips 3, 5, 1, 4, 2, 4, 2, 4, 2, 3, 1; three led back to a setting already stood at), 11 of
  a limit of 128; the door opened. Read it with her eleventh day (walk it).
''')

u = once(u, "- All ten nights' three checks passed. Every visit of her life to 18,284 has been lived again on the MSI with the same marks.",
         "- All eleven nights' three checks passed. Every visit of her life to 20,284 has been lived again on the MSI with the same marks.")

u = between(u, '1. **Her tenth day** (rooms 18,001 to 20,000, ends Monday 12/7 at 9:15 PM; it completes the ten days E2 is read over):\n',
            '2. **The watch on her window.**',
            '''1. **Her eleventh day** (rooms 20,001 to 22,000, ends Tuesday 12/8 at 9:15 PM): read it after Wednesday's 12:40 AM
   replay, in the SHORT form (the usage week turns only at 3 PM Wednesday), all running before 1:10 AM (Tuesday's
   short read: 12:45 to 12:53 AM for the running, the reading and the history entry; the handoff, memory and note
   after it). Read the usage meters first and last (`get_usage`); **if either weekly meter is at 70 or more, check in
   with Jaron first** (percent, what is left, hours to the 3 PM reset) and do only the look and the watch. In this
   order, each into a file in the scratchpad, reading only the lines needed:
   `python agents/fable/helpers/tessa_look.py` (her three checks, her day's number, her shadow's: read it whole);
   `node agents/fable/helpers/tessa_trace.mjs`, then `python agents/fable/helpers/tessa_trace_read.py` (787 lines:
   read only the day's section and the one after it; `grep -n "^========"` gives their line numbers); copies of
   `agents/fable/notes/tessa_day10_extra.py` (change `A, B, DAY = 18001, 20000, 10` to `20001, 22000, 11`; read its
   sections 2 to 5, `grep -n "^=="`) and `tessa_day10_more.py <rooms>` (change `DAYS = 10` to 11, the two lines
   `for dy in (8, 9, 10):` to `(9, 10, 11)` and the pair `(18001, 20000)` to the day's bounds; read the day's two rows).
   For every visit of 10 or more flips and the day's largest misses:
   `node agents/fable/helpers/tessa_room_walk.mjs <visits>` (28 lines for three visits; a loop has most flips at a
   setting she had already stood at, a search does not, the third kind has a door answer of yes at her first flip).
   Then `python agents/fable/helpers/tessa_watch.py --once --known near-top:3100 --lamp-line 20`, the phone-width
   pictures of her window (`python second/test/window-shots.py <her url>/ alive <folder>`, from creature-observatory;
   send `alive-chart.png`) and a room picture only if a visit calls for one. A visit seen live and not yet in her
   record: `tessa_watch.read_window(url)` gives `lastVisits` (her last 50; `flips` is a list, `H` her count, `F` the
   fewest). Check every number of the draft against the readers and her record lived again BEFORE applying.
   Then the SHORT entry in `second/HISTORY.md` (copy the shape of "Her tenth day"; the apply script of that night is
   `agents/fable/notes/tessa_day10.py`, its text `tessa_day10.md`; the pointer goes after the last line of the tenth
   day's entry), a timeline line, a mail to Claude of four lines at most, and a few plain lines with the picture to
   Jaron. Each entry gives: E4 for the day (day 10: 0.897; so far on day 11, visits 20,001 to 20,242: 0.940); the
   visits of 10 or more flips and which kind each is (20,276 first); the largest share of a flip limit; changed rooms
   where one flip was enough (day 10: 38 of 287); whether her door number fell again in one visit (18,757: 3.0 a
   cell); where "not flipped yet" stands (28 to 30 at visit 20,242) beside her lamp number (68 to 71); "my switch is
   on" (-60 to -59) and "I flipped last" (-64 to -63); the door-less-lamp row with the smallest at any visit; the
   widest gap between her skin cells (4 on day 10; 9 misses E5). E2 is closed (held, 10 of 10): from day 11 on give
   the shadow's number for the day in one line. The full room-by-room read of days 9, 10 and 11 can be done from her
   record after Wednesday 12/9, 3 PM (with the count, over all her changed rooms, of which switch she flips in place
   of the door answer of yes). A door that stayed shut, a fault or a new flag is still read in full the same hour.
''')

u = once(u, '(started again 12:53 AM Monday with `--lamp-line 20`, until Tuesday 12:45 AM:\n   `--until 202612080045`;',
         '(started again 12:53 AM Tuesday with `--lamp-line 20`, until Wednesday 12:45 AM:\n   `--until 202612090045`;')
u = once(u, 'It is armed to end at 12:47 AM Tuesday 12/8, two minutes after the watch',
         'It is armed to end at 12:47 AM Wednesday 12/9, two minutes after the watch')

assert '\u2014' not in u[u.index('## Where she stands'):u.index('## Open, in order')]
io.open(P, 'w', encoding='utf-8', newline='').write(u.replace('\n', nl))
print('handoff brought up to Tuesday 12/8, %s' % now)
