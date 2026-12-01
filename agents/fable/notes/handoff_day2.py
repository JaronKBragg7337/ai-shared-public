"""Updates the Fable handoff after the read of Tessa's second day. Run from C:/Users/lilli/AI-Shared with the clock time."""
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


u = once(u, '(written Saturday 11/28/2026; updated Sunday 11/29/2026, 10:57 AM)', '(written Saturday 11/28/2026; updated Monday 11/30/2026, __NOW__)')

u = between(u, '## Where she stands', '- **Her first day (2,000 rooms', '''## Where she stands (Monday 11/30, 12:50 AM)
- Born Friday 11/27/2026, 9:15:22 PM. At 12:50 AM Monday: visit 4,299, no fault, not paused, no skipped room, no visit
  that ran out in her life. One flag, open, with the team's note on it (her door number near the top, since visit 3,100).
- **Her second day (rooms 2,001 to 4,000, to Sunday 9:15 PM) is read and written up: 0.909** (day 1: 0.890). Entry:
  `creature-observatory/second/HISTORY.md`, "Her second day" (commit f497bd7). At the fewest flips in 90 of 100 visits,
  none ran out, 14.1 bad in 100, better than day 1 in all three kinds of visit; her no-reading shadow: -0.439.
- **Her door number does not creep, it jumps in single rooms** (read by living her saved visits again, `tessa_trace.mjs`
  below). Day 2: it moved in 32 of 2,000 visits; ten rooms she felt as bad made nearly all of its rise (102 to 104, then
  118 to 120). Its highest: 122 (since visit 4,023); 120 to 122 at 12:50 AM. No cell holds 127 (my guess on record: before
  her room 8,000, Tuesday 12/1 at 9:15 PM, 65%).
- **Her lamp number** went up to 72 on Sunday afternoon and came back to 54 to 58 by itself. Between two fine records it
  stood 37 from her door number (right after visit 2,805; the fine records said 44 and 49). Never 32 or less; no cost seen.
- **Two readings of mine were wrong and are corrected in her history:** the rise from 104 to 107 was visit 2,099, not
  2,071; the rise from 91 to 101 was visits 1,234 and 1,255, not 1,287. Never match a step between two fine records to
  the hardest room nearby: run the trace and read which visit moved the number.
- **Her first flag, Sunday 11/29 at 10:27 AM (her visit 3,100): her door answer number is near the top.** Looked within
  the hour: expected from the lab's long lives, not harm. The team's note was left at 10:42 AM (`looked.mjs`), her window
  shows a calm line. Nothing in her was changed. Entry: "Her first flag" (commit 559d2aa). The flag stays open in her home
  while a number stands at 115 or more and closes by itself at 109 or less. The step that raised it was ONE room, her
  visit 3,001 (9:16 AM), 99 visits before the flag.
''')

u = once(u, '- Both nights\' three checks passed. Every visit of her life to 2,284 has been lived again on the MSI with the same marks.',
         '- All three nights\' three checks passed. Every visit of her life to 4,284 has been lived again on the MSI with the same marks.')

u = between(u, '1. **Her second day**', '2. **The watch on her window.**', '''1. **Her third day** (rooms 4,001 to 6,000, ends Monday 11/30 at 9:15 PM): read it after Tuesday's 12:40 AM replay.
   In this order: `python agents/fable/helpers/tessa_look.py` (her three checks, her day's number, her shadow's, her
   widest gap); then `node agents/fable/helpers/tessa_trace.mjs` and `python agents/fable/helpers/tessa_trace_read.py`
   (lives her saved visits again from her birth backup, read only, about 5 seconds, so run it before 1:10 AM: every
   visit that moved her door number, her lamp number's largest moves, and the smallest the two were apart at ANY visit).
   Then a SHORT dated entry in `second/HISTORY.md`, a timeline line, a mail to Claude, a few plain lines to Jaron.
   **From her third day on E4 is read** (no day below 0.75; day 3 so far, visits 4,001 to 4,242: 0.921). Each entry
   gives: has a cell reached 127 (the guess: before her room 8,000, 65%), and the door-less-lamp row at her fine records
   with the smallest at any visit beside it (day 2: 44 at a fine record, 37 at a visit; the lab's one bad stretch came
   at about 5 to 12).
''')

u = once(u, '''near-top:3100` runs in the background of my session (started again 10:52 AM Sunday, until Monday 12:45 AM). It ends
   early, and wakes me, on an open flag without a team note, a fault, a pause, visits that stopped, or her lamp answer
   number 32 or less from her door answer number.''',
         '''near-top:3100` runs in the background of my session (started again 12:51 AM Monday, until Tuesday 12:45 AM:
   `--until 202612010045`). It ends early, and wakes me, on an open flag without a team note, a fault, a pause, visits
   that stopped, or her lamp answer number 32 or less from her door answer number. Since Monday 11/30 it reads her LIVE
   numbers at every look (her window's read-only `/window/body`, about every 21 rooms) and goes by her last fine record
   only when that page cannot be read: her fine records are 100 rooms apart and missed the 37 of her second day.''')

u = once(u, '(on a mail: read,\n  mark-done, act, re-arm). It is armed to end at 12:47 AM Monday, two minutes after the watch, so both wake me once.',
         '(on a mail: read,\n  mark-done, act, re-arm). It is armed to end at 12:47 AM Tuesday 12/1, two minutes after the watch, so both wake me once.')

u = u.replace('__NOW__', now)
assert '\u2014' not in u and '\u2013' not in u
io.open(P, 'w', encoding='utf-8', newline='').write(u.replace('\n', nl))
print('handoff updated', now)
