"""Brings the Tessa handoff up to Thursday 12/10/2026 after her twelfth day's short read, the count over her changed
rooms and the read of her own rule. Run from C:/Users/lilli/AI-Shared with the clock time as the one argument. Checks every
marker first and writes only if all fit."""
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


u = once(u, 'updated Wednesday 12/9/2026, 12:54 AM)', 'updated Thursday 12/10/2026, %s)' % now)

USE = "  Jaron's check-in line of 70 on either weekly meter stays, every week.\n"
u = once(u, USE, USE + '''  **Thursday 12/10 (the first night of the new usage week):** 12:45 AM before the read: 5-hour 13, all models 15,
  Fable 23 percent; __AFTER__ after the nightly read, the count over her changed rooms, the read of her rule and
  both history entries: __USAGE__. The week turns again Wednesday 12/16 at 3 PM.
''')

u = between(u, '## Where she stands (Wednesday 12/9, 12:48 AM)\n',
            '- **Her ninth day (rooms 16,001 to 18,000, to Sunday 9:15 PM) is read and written up in the short form: 0.913, her\n',
            '''## Where she stands (Thursday 12/10, 12:48 AM)
- Born Friday 11/27/2026, 9:15:22 PM. At 12:48 AM Thursday: visit 24,296, no fault, not paused, no skipped room, no
  visit that ran out in her life. One flag, open, with the team's note on it (her door number near the top, since
  visit 3,100).
- **Her twelfth day (rooms 22,001 to 24,000, to Wednesday 9:15 PM) is read and written up in the short form: 0.914**
  (days 1 to 11: 0.890, 0.909, 0.906, 0.888, 0.866, 0.909, 0.898, 0.922, 0.913, 0.897, 0.899; twelve days together
  0.901 on 4,520 counted rooms). Entry: `creature-observatory/second/HISTORY.md`, "Her twelfth day" (commit cd31f7e).
  E4 holds, 10 of 23. **Two long visits, both searches:** 22,439 (a first visit, 13 flips where 2 were enough, no door
  answer of yes until her last flip) and 23,045 (a first visit, 11 where 3, one door answer of yes passed by). 31
  visits of 10 or more flips in her record. Changed rooms: 48 of 270 where one flip was enough (17.8 in 100; day 11:
  14.7); 0.420 flips over the fewest a visit (day 11: 0.320, her best). Her shadow that cannot read: -1.387, its lowest
  of any day. NOT READ: why the day had more rooms felt as bad (298; day 11: 237).
- **Her door number held on day 12:** largest fall in one visit 1.3 a cell (her visit 23,922, Wednesday 8:19 PM, a
  changed room), back at 127 in 72 minutes; lowest cell 125. **Her lamp number:** 63 to 67 down to 56 to 59 over the
  day, 53 to 56 at 12:48 AM Thursday, 71 from her door number (127); never closer than 59 in the day. At the day's end
  "my switch is on" -56 to -53, "not flipped yet" 27 to 29, "a lamp changed when I flipped" -39 to -37, "I flipped
  last" -67 to -65.
- **THE COUNT OVER HER CHANGED ROOMS IS DONE (Thursday 12/10; read only; in "Her twelfth day").** She goes by her
  inside copy of a room, which is the room's pages as they were at her last visit there. Her record holds 3,230
  changed rooms where one flip was enough; she needed more in 544. Where the old pages named a switch for the door,
  her first flip was such a switch in 2,223 of 2,443 visits (91 in 100). The 544 misses: 296 began with a switch the
  old pages named, in 186 the old pages named none, in 62 she flipped another switch than the old pages named (by day:
  4, 11, 4, 1, 5, 3, 6, 4, 4, 4, 4, 12). With one or two touches she needed more than one flip in 40 of 100 visits
  (that touch is her reading again the thing that surprised her); with none, three to five, six or more: 13, 9, 5.
  **So "she passed by a door answer of yes" in a changed room mostly means: her copy named another switch.** The walk
  helper gives the room's TRUE answers; on a return or in a changed room her own answers come from her copy. This
  corrects the readings of 12/8 and 12/9. Reader: `agents/fable/notes/tessa_changed_count.py <folder> [visits]`.
- **WHY HER DOOR NUMBER DIPS IS READ (Thursday 12/10; entry "Why her door number dips", commit ea99f4a).** Her rule
  (`second/body/core/body.mjs`: flipStep, choseSized, feel): every sense line that is on in a hand gains (1 if that
  hand was drawn, else 0) less the hand's chance; after the visit each link moves by rate x feeling x tally x scale.
  A bad visit turns down what was drawn against the odds (a dip of her door number: a door answer of yes drawn while
  other hands held chance) and turns up what was passed by (a rise). All 19 rises of half a cell or more since visit
  4,802 came in visits where a door answer of yes was passed by; 18 falls. Checked on her first visits (she touches
  every thing there): the rebuilt tally points the way her door number moved in 14 of 14, her lamp number in 219 of
  234. The dips of 12/7 (3.0) and 12/8 (2.9) were two such draws; no drift. Reader:
  `agents/fable/notes/tessa_door_rule_check.py <folder> [visits]` (about ten seconds). NOT REBUILT: the size of each
  move; returns and changed rooms (her copy at each flip is not in her record).
- **Her eleventh day (rooms 20,001 to 22,000): 0.899,** three long visits, all searches (16, 11 and 10 flips); her
  door number fell 2.9 a cell in one visit (20,412) and was back at 127 in 52 minutes. **Her tenth day: 0.897,** no
  visit of 10 or more flips; her door number fell 3.0 in one visit (18,757). **E2 IS COMPLETE AND HOLDS:** ahead of
  her shadow that cannot read on all ten of her first ten days. E3 still cannot be read (the script shadow is a new
  build and waits for Jaron).
''')

u = once(u, "- All twelve nights' three checks passed. Every visit of her life to 22,284 has been lived again on the MSI with the same marks.",
         "- All thirteen nights' three checks passed. Every visit of her life to 24,284 has been lived again on the MSI with the same marks.")

u = between(u, "1. **Her twelfth day** (rooms 22,001 to 24,000, ends Wednesday 12/9 at 9:15 PM): read it after Thursday's 12:40 AM\n",
            '2. **The watch on her window.**',
            '''1. **Her thirteenth day** (rooms 24,001 to 26,000, ends Thursday 12/10 at 9:15 PM): read it after Friday's 12:40 AM
   replay, all running before 1:10 AM (Thursday: 12:45 to 1:05 AM for the nightly read, the count, the read of her
   rule and both history entries; the nightly read alone was done by 12:50). The short form is the nightly default
   because it is enough and cheap. Read the usage meters first and last (`get_usage`); **at 70 or more on either
   weekly meter, check in with Jaron first** (percent, what is left, time to the reset) and do only the look and the
   watch. In this order, each into a file in the scratchpad, reading only the lines needed (cut long lines with
   `cut -c1-300`):
   `python agents/fable/helpers/tessa_look.py` (her three checks, her day's number, her shadow's: read it whole);
   `node agents/fable/helpers/tessa_trace.mjs`, then `python agents/fable/helpers/tessa_trace_read.py` (read only the
   day's section; `grep -n "^========"` gives the line numbers); copies of `agents/fable/notes/tessa_day12_extra.py`
   (change `A, B, DAY = 22001, 24000, 12` to `24001, 26000, 13`; read from its second section on, `grep -n "^=="`) and
   `tessa_day12_more.py <rooms>` (change `DAYS = 12` to 13, the two lines `for dy in (10, 11, 12):` to `(11, 12, 13)`
   and the pair `(22001, 24000)` to the day's bounds; read only the day's rows: `grep -n "day 13"`, and the rooms at
   its end).
   For every visit of 10 or more flips and the largest one-visit moves of her door number:
   `node agents/fable/helpers/tessa_room_walk.mjs <visits>` (a loop has most flips at a setting she had already stood
   at, a search does not). **The walk gives the room's TRUE answers. On a return or in a changed room her own answers
   come from her inside copy:** `python agents/fable/notes/tessa_changed_count.py <scratch folder> --again <visits>`
   (four seconds) prints, for each named changed-room visit, what the old pages named beside the new ones, and by day
   the misses split three ways (a switch the old pages named / the old pages named none / she flipped another; read
   the day's row). If her door number moved by half a cell or more in a FIRST visit:
   `python agents/fable/notes/tessa_door_rule_check.py <scratch folder> --again <visits>` gives the chance the
   door-yes hands held at each flip (about ten seconds).
   Then `python agents/fable/helpers/tessa_watch.py --once --known near-top:3100 --lamp-line 20`, the phone-width
   pictures of her window (`python second/test/window-shots.py <her url>/ alive <folder>`, from creature-observatory;
   send `alive-chart.png`) and a room picture only if a visit calls for one. Check every number of the draft against
   the readers and her record lived again BEFORE applying (one inline check from `life.jsonl`: the times of the visits
   named, the count of visits of 10 or more flips, every move of her door number in the day, the largest moves of her
   lamp number).
   Then the SHORT entry in `second/HISTORY.md` (copy the shape of "Her twelfth day" without its count section; the
   apply script of that night is `agents/fable/notes/tessa_day12.py`, its text `tessa_day12.md`; the pointer goes
   after the last line of the twelfth day's "Next", which ends "and where her lamp number goes from 53 to 56."), a
   timeline line, a mail to Claude of four lines at most, and a few plain lines with the picture to Jaron. Each entry
   gives: E4 for the day (day 12: 0.914; so far on day 13, visits 24,001 to 24,242: 0.907); the visits of 10 or more
   flips and which kind each is; the largest share of a flip limit; changed rooms where one flip was enough (day 12:
   48 of 270) with the three-way split (day 12: 18 / 18 / 12); whether her door number moved by half a cell or more in
   a visit, and which way (day 12: down 1.3 at 23,922, down 0.6 at 22,664, up 1.1 at 22,888); where her lamp number
   stands (55 to 58 at visit 24,242) beside "not flipped yet" (24 to 26); "my switch is on" (-55 to -52) and "a lamp
   changed when I flipped" (-34 to -32); the door-less-lamp row with the smallest at any visit; the widest gap between
   her skin cells (5 on day 12; 9 misses E5); the shadow's number for the day in one line.
   A door that stayed shut, a fault or a new flag is still read in full the same hour.
''')

u = once(u, '(started again 12:52 AM Wednesday with `--lamp-line 20`, until Thursday 12:45 AM:\n   `--until 202612100045`;',
         '(started again 12:57 AM Thursday with `--lamp-line 20`, until Friday 12:45 AM:\n   `--until 202612110045`;')
u = once(u, 'It is armed to end at 12:47 AM Thursday 12/10, two minutes after the watch',
         'It is armed to end at 12:47 AM Friday 12/11, two minutes after the watch')

assert '\u2014' not in u[u.index('## Where she stands'):u.index('## Open, in order')]
assert '__AFTER__' in u and '__USAGE__' in u
u = u.replace('__AFTER__', sys.argv[2]).replace('__USAGE__', sys.argv[3])
io.open(P, 'w', encoding='utf-8', newline='').write(u.replace('\n', nl))
print('handoff brought up to Thursday 12/10, %s' % now)
