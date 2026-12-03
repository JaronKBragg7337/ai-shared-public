"""Updates the Fable handoff after the read of Tessa's fourth day. Run from C:/Users/lilli/AI-Shared with the clock time."""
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


u = once(u, '(written Saturday 11/28/2026; updated Tuesday 12/1/2026, 7:37 PM)', '(written Saturday 11/28/2026; updated Wednesday 12/2/2026, __NOW__)')

u = once(u, '  write as if she could. How she could be made visible (the sheet\'s options) is his open call: never decide it for him.\n',
         '''  write as if she could. How she could be made visible (the sheet's options) is his open call: never decide it for him.
- **Never tell Jaron or Claude that her rooms are going worse (or better) from her window's line or a chart block
  alone.** One long visit moves her window's line for 50 counted rooms and a chart block for 100. On Tuesday 12/1 at
  7:40 PM I told Jaron "her rooms are going worse than at any time" from that line; with her record it was mostly ONE
  room (corrected to him Wednesday 12/2). Say what the number is, say that the rooms are not read yet, and read them
  from her record after the next export.
''')

u = between(u, '## Where she stands', '- **Her first day (2,000 rooms', '''## Where she stands (Wednesday 12/2, 12:46 AM)
- Born Friday 11/27/2026, 9:15:22 PM. At 12:46 AM Wednesday: visit 8,292, no fault, not paused, no skipped room, no visit
  that ran out in her life. One flag, open, with the team's note on it (her door number near the top, since visit 3,100).
- **Her fourth day (rooms 6,001 to 8,000, to Tuesday 9:15 PM) is read and written up: 0.888** (days 1 to 3: 0.890, 0.909,
  0.906). Entry: `creature-observatory/second/HISTORY.md`, "Her fourth day" (commit 3f3072a). E4 holds, 2 of 23.
- **Tuesday evening's stretch (the watch's line of 32, reached 7:31 PM) turned back by itself.** Her lamp number climbed
  to 94 (31 from her door number) in rooms she felt as bad; "not flipped yet" fell to 3 to 5. The cost was a few very
  long visits (loops), not her ordinary rooms: six visits of 10 or more flips in 877 visits, the hardest of her life
  among them (visit 7,716: 30 flips where 4 were the fewest). The turn was ONE room: visit 8,077 (Tuesday 10:10 PM),
  one switch 17 times in 22 flips; in that visit her lamp number fell by 10 and four more numbers moved back. Since
  then 0.915 on 22 counted rooms; 47 apart at 12:46 AM. **It may come again** (her lamp number is 77 to 79 against 59 to
  62 a day before; "not flipped yet" 10 to 12 against 25 to 30). The evening's entry: "The watch's line was reached"
  (commit ee153b9), with two pointers at what "Her fourth day" corrects in it.
- **Her door number rests at the top** since Monday 11/30 (first cell at 127 after her visit 4,707, all 18 after 4,802).
  Day 4: a cell at 127 after every visit, none under 125. No cost seen. The note on her window still reads "114 to 116
  at visit 3,100": left as it is (a new note is an owner call; not needed).
- **E5 held exactly on the line:** the widest gap between her skin cells at any visit was 8, in 135 visits (6,362 to
  6,604), never 9. It is 4 or less now. Her home has no flag for it: `tessa_trace_read.py` prints it for every day.
- **Her shadow that cannot read:** -0.528 on day 4 (day 3: -0.801, when one of its numbers had reached the bottom).
  Never report a wider lead as her getting better without reading the shadow's own day (`tessa_shadow_trace.mjs`).
- **Her door number does not creep, it jumps in single rooms she felt as bad.** Never match a step between two fine
  records to the hardest room nearby: run the trace and read which visit moved the number.
- **Her first flag, Sunday 11/29 at 10:27 AM (her visit 3,100): her door answer number is near the top.** The team's
  note was left at 10:42 AM (`looked.mjs`), her window shows a calm line. Entry: "Her first flag" (commit 559d2aa). The
  flag stays open in her home while a number stands at 115 or more and closes by itself at 109 or less.
- **Her earlier days:** day 2, 0.909 ("Her second day", commit f497bd7); day 3, 0.906 ("Her third day", commit 83b650a).
''')

u = once(u, '- All four nights\' three checks passed. Every visit of her life to 6,284 has been lived again on the MSI with the same marks.',
         '- All five nights\' three checks passed. Every visit of her life to 8,284 has been lived again on the MSI with the same marks.')

u = between(u, '1. **Her fourth day**', '2. **The watch on her window.**', '''1. **Her fifth day** (rooms 8,001 to 10,000, ends Wednesday 12/2 at 9:15 PM): read it after Thursday's 12:40 AM replay.
   In this order, all before 1:10 AM: `python agents/fable/helpers/tessa_look.py` (her three checks, her day's number,
   her shadow's); then `node agents/fable/helpers/tessa_trace.mjs` and `python agents/fable/helpers/tessa_trace_read.py`
   (lives her saved visits again from her birth backup, read only, about 10 seconds: every visit that moved her door
   number, her lamp number's largest moves, the smallest the two were apart at ANY visit, the widest gap between her
   skin cells at any visit, and how long her door number stood at 127). If her shadow's day changed a lot:
   `node agents/fable/helpers/tessa_shadow_trace.mjs` (walks the shadow again, read only, about 5 seconds).
   Then a SHORT dated entry in `second/HISTORY.md` (copy the shape of "Her fourth day"; the apply script of that night
   is `agents/fable/notes/tessa_day4.py`; long texts go in files, never in one long shell command), a timeline line, a
   mail to Claude, and the note to Jaron as "Read this first" says. Each entry gives: E4 for the day (day 4: 0.888; so
   far on day 5, visits 8,001 to 8,242: 0.857, with room 4,857 in it); the visits of 10 or more flips and her own flips
   in them from her record (six in her visits 7,201 to 8,077, none in the 165 after; the reader of that night is
   `agents/fable/notes/tessa_day4_extra.py`); whether her lamp number climbs again (77 to 79) and where "not flipped
   yet" stands (10 to 12); the door-less-lamp row with the smallest at any visit (day 4: 31); the widest gap between
   her skin cells (8 on day 4; 9 misses E5); whether her door cells still rest at 127.
''')

u = once(u, '(started again 7:35 PM Tuesday with `--lamp-line 20`, until Wednesday 12:45 AM:\n   `--until 202612020045`; keep `--lamp-line 20` when starting it again, until that line is reached too)',
         '(started again 12:46 AM Wednesday with `--lamp-line 20`, until Thursday 12:45 AM:\n   `--until 202612030045`; keep `--lamp-line 20` when starting it again, until that line is reached too)')

u = once(u, 'mark-done, act, re-arm). It is armed to end at 12:47 AM Wednesday 12/2, two minutes after the watch, so both wake me once.',
         'mark-done, act, re-arm). It is armed to end at 12:47 AM Thursday 12/3, two minutes after the watch, so both wake me once.')

u = u.replace('__NOW__', now)
assert '\u2014' not in u and '\u2013' not in u
io.open(P, 'w', encoding='utf-8', newline='').write(u.replace('\n', nl))
print('handoff updated', now)
