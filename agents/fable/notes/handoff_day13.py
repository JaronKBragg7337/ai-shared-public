"""Brings the Tessa handoff up to Friday 12/11/2026 after her thirteenth day's read, the new helper that keeps what her
body gives back at every step, and the count with her own inside copy. Run from C:/Users/lilli/AI-Shared with three
arguments: the clock time, the time of the after-reading of the usage meters, the usage string. Checks every marker
first and writes only if all fit."""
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


u = once(u, 'updated Thursday 12/10/2026, 1:07 AM)', 'updated Friday 12/11/2026, %s)' % now)

USE = '  Last reading, 1:11 AM, after the picture for Jaron: 27, 17, 27 (the whole night: 2 points of all models, 4 of Fable).\n'
u = once(u, USE, USE + '''  **Friday 12/11:** 12:45 AM before the read: 5-hour 6, all models 23, Fable 29 percent; __AFTER__ after the nightly
  read, the new helper, the count with her own copy, the history entry and the picture: __USAGE__.
''')

u = between(u, '## Where she stands (Thursday 12/10, 12:48 AM)\n',
            '- **Her ninth day (rooms 16,001 to 18,000, to Sunday 9:15 PM) is read and written up in the short form: 0.913, her\n',
            '''## Where she stands (Friday 12/11, 12:48 AM)
- Born Friday 11/27/2026, 9:15:22 PM. At 12:48 AM Friday: visit 26,295, no fault, not paused, no skipped room, no
  visit that ran out in her life. One flag, open, with the team's note on it (her door number near the top, since
  visit 3,100).
- **Her thirteenth day (rooms 24,001 to 26,000, to Thursday 9:15 PM) is read and written up: 0.903** (days 1 to 12:
  0.890, 0.909, 0.906, 0.888, 0.866, 0.909, 0.898, 0.922, 0.913, 0.897, 0.899, 0.914; thirteen days together 0.901 on
  4,871 counted rooms). Entry: `creature-observatory/second/HISTORY.md`, "Her thirteenth day" (commit 6de0ad6). E4
  holds, 11 of 23. **One long visit, a loop:** 25,513 (Thursday 3:24 PM, a changed room of 4 switches, room 15,298):
  18 flips where 1 was enough, 10 of them at a setting already stood at; her sixth loop, the first since Sunday 12/6;
  18 of a limit of 64; the door opened. 32 visits of 10 or more flips in her record. 4 or more over the fewest in 12
  visits (as few as day 7). Changed rooms: 49 of 268 where one flip was enough (18.3 in 100). Her shadow: -0.689.
- **Her door number held on day 13:** five visits moved it by half a cell or more (up 1.33, down 0.50, down 0.50, up
  1.00, down 0.50), each the way her rule says; lowest cell 125. **Her lamp number rose:** 56 to 59 up to 65 to 69
  over the day (up 9.0 a cell in the loop alone), 66 to 68 at 12:48 AM Friday, 57 from her door number; never closer
  than 52 in the day. At the day's end "my switch is on" -40 to -35 (up 16.9 a cell in the day; not read why), "not
  flipped yet" 27 to 28, "a lamp changed when I flipped" -43 to -39, "I flipped last" -74 to -71.
- **HER OWN INSIDE COPY CAN BE READ FROM HER BODY (Friday 12/11; read only).** `agents/fable/helpers/tessa_say.mjs`
  lives her saved record again exactly as `tessa_trace.mjs` does (every mark checked) and keeps what her body gives
  back at every step: each touch and why (curiosity: she carries no page for the thing; surprise: a lamp or the door
  she sees is not as her copy says), and at each flip whether her copy was complete, which switches it named for the
  door and for a lamp, and her hands' scores. `node agents/fable/helpers/tessa_say.mjs <visits>` prints named visits
  step by step; `... --all C:/Users/lilli/AI-Shared/agents/fable/notes/tessa-trace/say.jsonl` writes every visit
  (about 30 seconds, 7 MB, ignored by git; run it before 1:10 AM). It touches no file under `second/` and calls
  nothing. **This replaces guessing from the room's true answers.** She senses a door or lamp answer only when her
  copy is complete; it was complete at every one of her 40,752 flips.
- **THE COUNT WITH HER OWN COPY (`python agents/fable/notes/tessa_copy_count.py <day> [visits]`, reads say.jsonl):**
  when her copy names a switch for the door she flips such a switch in 99.6 of 100 flips (first visits 12,871 of
  12,913; returns 4,632 of 4,649; changed rooms 3,798 of 3,828). Changed rooms where one flip was enough: 3,505,
  misses 595: in 300 she flipped the named switch and the door stayed shut, in 288 her copy named no switch, in 7 she
  flipped another (by day: 21/3/25, 24/1/22, 27/0/21, 28/0/13, 29/0/25, 25/0/12, 14/1/29, 28/0/25, 25/1/15, 17/1/20,
  22/0/18, 16/0/32, 20/0/29). **This REPLACES Thursday's 296 / 186 / 62,** made against the room's pages as they
  truly stood (the older reader `tessa_changed_count.py`): her own copy can be older than those. Day 12's "12 where
  she flipped another" were all visits in which her copy named no switch.
- **FOUND IN HER BODY AS IT IS, NOTHING PROPOSED: a door that opens at a flip her copy did not name is not read
  again,** because the visit ends at that flip (`second/src/world.mjs` oneVisit; `second/body/core/body.mjs`
  stepVisit: she reads a thing again only when, before a flip, what she sees is not as her copy says). 680 of her
  4,657 visits to changed rooms, 206 of her 5,844 returns, no first visit. At her next visit to the same unchanged
  room her copy again did not say so in 192 of 261. Her copy named no switch at any flip in 671 visits to changed
  rooms and 204 returns. All six loops (7,716, 8,077, 9,648, 16,112, 17,541, 25,513) are long runs of flips with no
  door answer in her copy. **This belongs to Jaron's open choice about her. Told to him in plain words on Friday
  12/11; no change is proposed while his word stands.**
- **The loop of day 13, as her body gave it back:** room 15,298, first seen 2:57 PM (8 flips where 2), changed four
  times by 3:24 PM; she read a lamp again twice and never the door. At 3:24 PM switch 2 or 3 alone opened it; her copy
  named no switch at any of her 18 flips; she went between 3 and 4 by her lamp answers; at her eighteenth flip the
  draw fell on 1. NOT READ: which page of that room was out of date in her copy. The picture sent to Jaron:
  `python agents/fable/notes/tessa_loop_picture.py <out.png>` (Pillow, no browser).
- **Thursday's picture (her visits 23,227 and 23,229) stands; the one thing she read again there was a lamp,** right
  after her first flip, not the door (told to Jaron on Friday).
- **WHY HER DOOR NUMBER DIPS (entry of that name, commit ea99f4a) stands.** A bad visit turns down what was drawn
  against the odds and turns up what was passed by. Checked on first visits: the rebuilt tally points the way her door
  number moved in 17 of 17. Reader: `agents/fable/notes/tessa_door_rule_check.py <folder> [visits]`. STILL OPEN: the
  same check on returns and in changed rooms, which can now be made with her own answers from say.jsonl.
- **Her twelfth day: 0.914,** two long visits, both searches. **Her eleventh: 0.899. Her tenth: 0.897. E2 IS COMPLETE
  AND HOLDS:** ahead of her shadow that cannot read on all ten of her first ten days. E3 still cannot be read (the
  script shadow is a new build and waits for Jaron).
''')

u = once(u, "- All thirteen nights' three checks passed. Every visit of her life to 24,284 has been lived again on the MSI with the same marks.",
         "- All fourteen nights' three checks passed. Every visit of her life to 26,284 has been lived again on the MSI with the same marks.")

u = between(u, "1. **Her thirteenth day** (rooms 24,001 to 26,000, ends Thursday 12/10 at 9:15 PM): read it after Friday's 12:40 AM\n",
            '2. **The watch on her window.**',
            '''1. **Her fourteenth day** (rooms 26,001 to 28,000, ends Friday 12/11 at 9:15 PM): read it after Saturday's 12:40 AM
   replay, every run done before 1:10 AM (Friday: runs done by 12:57, entry pushed 1:03, picture sent 1:04). Read the
   usage meters first and last (`get_usage`); **at 70 or more on either weekly meter, check in with Jaron first**
   (percent, what is left, time to the reset) and do only the look and the watch. In this order, each into a file in
   the scratchpad, reading only the lines needed (cut long lines with `cut -c1-300`):
   `python agents/fable/helpers/tessa_look.py` (her three checks, her day's number, her shadow's: read it whole);
   `node agents/fable/helpers/tessa_trace.mjs`, then `python agents/fable/helpers/tessa_trace_read.py` (read only the
   day's section; `grep -n "^========"` gives the line numbers); copies of `agents/fable/notes/tessa_day13_extra.py`
   (change `A, B, DAY = 24001, 26000, 13` to `26001, 28000, 14`; read from its second section on, `grep -n "^=="`) and
   `tessa_day13_more.py <rooms>` (change `DAYS = 13` to 14, the two lines `for dy in (11, 12, 13):` to `(12, 13, 14)`
   and the pair `(24001, 26000)` to the day's bounds; read only the day's rows: `grep -n "day 14"`, and the rooms at
   its end).
   **Then her own copy:** `node agents/fable/helpers/tessa_say.mjs --all
   C:/Users/lilli/AI-Shared/agents/fable/notes/tessa-trace/say.jsonl` (about 30 seconds), then
   `python agents/fable/notes/tessa_copy_count.py 14 <visits>` (the day's rows: her copy at her first flip, the misses
   in changed rooms split three ways, doors that opened at a flip her copy did not name, her visits of 10 or more
   flips, and the named visits step by step). For a long visit also `node agents/fable/helpers/tessa_room_walk.mjs
   <visits>` (the room's TRUE answers: what one flip would have done) beside her own copy. A loop has most flips at
   a setting she had already stood at; a search does not.
   If her door number moved by half a cell or more in a FIRST visit: `python
   agents/fable/notes/tessa_door_rule_check.py <scratch folder> --again <visits>` gives the chance the door-yes hands
   held at each flip (about ten seconds; it needs a walk first: `tessa_changed_count.py <same folder> --again` makes
   the folder's walk files in four seconds).
   Then `python agents/fable/helpers/tessa_watch.py --once --known near-top:3100 --lamp-line 20`, and ONE drawn
   picture of a real room for Jaron in place of the line chart (he asked to SEE her): copy the pattern of
   `agents/fable/notes/tessa_loop_picture.py` or `tessa_changed_picture.py` (Pillow, no browser; the visit's flips are
   checked against her record before anything is drawn). Check every number of the draft against the readers BEFORE
   applying (the check of Friday: `python agents/fable/notes/tessa_check13.py x`, from `life.jsonl`: the times of
   the visits named, the count of visits of 10 or more flips, every move of her door number, the largest moves of her
   lamp number; change its day bounds and the visits it names).
   Then the SHORT entry in `second/HISTORY.md` (copy the shape of "Her thirteenth day" without its section on the
   count over her whole record; the apply script of that night is `agents/fable/notes/tessa_day13.py`, its text
   `tessa_day13.md`; the pointer goes after the first paragraph of the thirteenth day's "Next", which ends "changed
   rooms, with her own answers."), a timeline line, a mail to Claude of four lines at most, and a few plain lines
   with the picture to Jaron. Each entry gives: E4 for the day (day 13: 0.903; so far on day 14, visits 26,001 to
   26,242: 0.950); the visits of 10 or more flips and which kind each is, with her own copy at each flip; the largest
   share of a flip limit; changed rooms where one flip was enough (day 13: 49 of 268) with the split by her own copy
   (day 13: 20 / 0 / 29); doors that opened at a flip her copy did not name (day 13: 60 of 358 changed, 25 of 432
   returns); whether her door number moved by half a cell or more in a visit, and which way; where her lamp number
   stands (70 to 73 at visit 26,242, 52 from her door number) beside "not flipped yet" (20 to 21); "my switch is on"
   (-35 to -30); the door-less-lamp row with the smallest at any visit (day 13: 52); the widest gap between her skin
   cells (5 on day 13; 9 misses E5); the shadow's number for the day in one line.
   **Still open, read only, when a night has room:** her rule's check on returns and in changed rooms with her own
   answers (from say.jsonl); which page of room 15,298 was out of date in her copy.
   A door that stayed shut, a fault or a new flag is still read in full the same hour.
''')

u = once(u, '(started again 12:57 AM Thursday with `--lamp-line 20`, until Friday 12:45 AM:\n   `--until 202612110045`;',
         '(started again 12:48 AM Friday with `--lamp-line 20`, until Saturday 12:45 AM:\n   `--until 202612120045`;')
u = once(u, 'It is armed to end at 12:47 AM Friday 12/11, two minutes after the watch',
         'It is armed to end at 12:47 AM Saturday 12/12, two minutes after the watch')

assert '\u2014' not in u[u.index('## Where she stands'):u.index('## Open, in order')]
assert '__AFTER__' in u and '__USAGE__' in u
u = u.replace('__AFTER__', sys.argv[2]).replace('__USAGE__', sys.argv[3])
io.open(P, 'w', encoding='utf-8', newline='').write(u.replace('\n', nl))
print('handoff brought up to Friday 12/11, %s' % now)
