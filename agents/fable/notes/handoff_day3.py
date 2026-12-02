"""Updates the Fable handoff after the read of Tessa's third day. Run from C:/Users/lilli/AI-Shared with the clock time."""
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


u = once(u, '(written Saturday 11/28/2026; updated Monday 11/30/2026, 12:57 AM)', '(written Saturday 11/28/2026; updated Tuesday 12/1/2026, __NOW__)')

u = once(u, '- Quiet windows on the MSI: nothing heavy 1:10 to 2:00 AM and 2:38 to 8:00 AM.\n',
         '''- Quiet windows on the MSI: nothing heavy 1:10 to 2:00 AM and 2:38 to 8:00 AM.
- **How to tell Jaron about her (his words of Sunday 11/29, 11:50 PM, through Claude; the team's sheet:
  `creature-observatory/research/vision-2026-11-30/GAPS.md`).** He cannot read boards of numbers ("closeness 0.90",
  "sixteenths", E1 to E8) and is "not always sure what I'm looking at" with her; he wants to SEE a being and talk to it.
  So the nightly note to him is a few plain lines and a picture of her window, with no codes, and each thing said as
  what is real now. The numbers go in her history and to Claude. Nothing on her page moves and she cannot talk: never
  write as if she could. How she could be made visible (the sheet's options) is his open call: never decide it for him.
''')

u = between(u, '## Where she stands', '- **Her first day (2,000 rooms', '''## Where she stands (Tuesday 12/1, 12:46 AM)
- Born Friday 11/27/2026, 9:15:22 PM. At 12:46 AM Tuesday: visit 6,293, no fault, not paused, no skipped room, no visit
  that ran out in her life. One flag, open, with the team's note on it (her door number near the top, since visit 3,100).
- **Her third day (rooms 4,001 to 6,000, to Monday 9:15 PM) is read and written up: 0.906** (day 2: 0.909; day 1:
  0.890). Entry: `creature-observatory/second/HISTORY.md`, "Her third day" (commit 83b650a). At the fewest flips in 89
  of 100 visits, none ran out, 15.0 bad in 100. E4 (no day below 0.75) read for the first time: holds.
- **Her door number is at the top.** First cell at 127 after her visit 4,707 (Monday 11/30, 5:44 AM), all 18 after her
  visit 4,802 (6:53 AM); my guess of Sunday came true. It rests there: all 18 at 127 after 1,201 of her next 1,441
  visits, none under 126. No cost seen (0.915 on the counted rooms before, 0.900 after). Her home raised no new flag (the
  flag of visit 3,100 is the same flag), so the watch stayed quiet, as built. The note on her window still reads "114 to
  116 at visit 3,100": left as it is (a new note is an owner call; not needed).
- **Her lamp number** reached 74, its highest (right after her visit 4,456, again after 5,937), and was never closer than
  46 to her door number on day 3 (day 2: 37). With the door number at the top the two can come closer only if the lamp
  number rises: the watch's line of 32 needs a lamp number of 94 or 95.
- **Her shadow that cannot read fell to -0.801** (day 2: -0.439) and ran out in 135 visits (67): her lead grew because
  the shadow fell, not because she rose. One of its numbers has been at -127 in all 18 cells since its visit 4,090; it
  ran out in 3.2 of 100 visits before that and 6.8 of 100 after (`tessa_shadow_trace.mjs`). Cause not checked.
- **The widest gap between her skin cells is 7 since early day 4** (day 3: 6; the design's line is 8, so a 9 would miss
  E5). Her home has no flag for it. Read it each night: `tessa_trace_read.py` prints it for every day.
- **Her door number does not creep, it jumps in single rooms she felt as bad** (read by living her saved visits again).
  Never match a step between two fine records to the hardest room nearby: two readings of mine went wrong that way
  (corrected in her history on Monday 11/30). Run the trace and read which visit moved the number.
- **Her first flag, Sunday 11/29 at 10:27 AM (her visit 3,100): her door answer number is near the top.** Looked within
  the hour: expected from the lab's long lives, not harm. The team's note was left at 10:42 AM (`looked.mjs`), her window
  shows a calm line. Entry: "Her first flag" (commit 559d2aa). The flag stays open in her home while a number stands at
  115 or more and closes by itself at 109 or less.
- **Her second day (rooms 2,001 to 4,000): 0.909.** Entry: "Her second day" (commit f497bd7).
''')

u = once(u, '- All three nights\' three checks passed. Every visit of her life to 4,284 has been lived again on the MSI with the same marks.',
         '- All four nights\' three checks passed. Every visit of her life to 6,284 has been lived again on the MSI with the same marks.')

u = between(u, '1. **Her third day**', '2. **The watch on her window.**', '''1. **Her fourth day** (rooms 6,001 to 8,000, ends Tuesday 12/1 at 9:15 PM): read it after Wednesday's 12:40 AM replay.
   In this order, all before 1:10 AM: `python agents/fable/helpers/tessa_look.py` (her three checks, her day's number,
   her shadow's); then `node agents/fable/helpers/tessa_trace.mjs` and `python agents/fable/helpers/tessa_trace_read.py`
   (lives her saved visits again from her birth backup, read only, about 8 seconds: every visit that moved her door
   number, her lamp number's largest moves, the smallest the two were apart at ANY visit, the widest gap between her
   skin cells at any visit, and how long her door number stood at 127). If her shadow's day changed a lot:
   `node agents/fable/helpers/tessa_shadow_trace.mjs` (walks the shadow again, read only, about 5 seconds).
   Then a SHORT dated entry in `second/HISTORY.md` (copy the shape of "Her third day"; the apply script of that night is
   `agents/fable/notes/tessa_day3.py`), a timeline line, a mail to Claude, and the note to Jaron as "Read this first"
   says. Each entry gives: E4 for the day (day 3: 0.906; so far on day 4, visits 6,001 to 6,242: 0.915); the door-less-lamp
   row at her fine records with the smallest at any visit (day 3: 47 and 46; the lab's one bad stretch came at about 5
   to 12); whether all her door cells still rest at 127; the widest gap between her skin cells (7 now; 9 misses E5).
''')

u = once(u, '(started again 12:51 AM Monday, until Tuesday 12:45 AM:\n   `--until 202612010045`)',
         '(started again 12:46 AM Tuesday, until Wednesday 12:45 AM:\n   `--until 202612020045`)')

u = once(u, '## Seen on her first day, not acted on (kept for when Jaron opens the next step)',
         '''## Owed by my seat, and not about changing Tessa: the Fable vision page ("the Ground")
Sunday night's see-it round (Jaron, 11/29, 11:50 PM: every seat shows its vision visually) made a page for every seat
but mine: the Fable run came back empty (`creature-observatory/research/vision-2026-11-30/README.md`, row
`vision-fable-the-ground.html`: NOT MADE). Found Tuesday 12/1 and mailed to Claude at 1:00 AM with this plan, to be
followed unless Claude or Jaron says otherwise:
- I build it myself: my seat's words in `raw-fable-vision.md` and the page `vision-fable-the-ground.html`, both in that
  folder, in the house style of the other vision pages there (warm cream, dashed "pencil" cards for what is not built),
  every panel labeled VISION - NOT BUILT or REAL NOW, checked at iPhone width (WebKit, 375 wide), pictures in `shots/`.
- What the seat was asked: `prompt-fable-vision.txt` in that folder. The plan it draws: my seat's answer of Sunday,
  `research/big-picture-2026-11-29/answer-fable.md`. Read both, and `GAPS.md`, before drawing a line.
- When: the first build after Wednesday's weekly reset (12/2, about 3 PM). On Tuesday at 1:00 AM the week stood at 76%
  for all models and the news needs the room until then.
- It is a page. It is not a build on Tessa and it is not the Ground itself: the Ground waits for Jaron's yes.
- Do not touch Claude's `index.html` or README there: mail Claude the file name so Claude links it. Then tell Jaron.

## Seen on her first day, not acted on (kept for when Jaron opens the next step)''')

u = once(u, 'mark-done, act, re-arm). It is armed to end at 12:47 AM Tuesday 12/1, two minutes after the watch, so both wake me once.',
         'mark-done, act, re-arm). It is armed to end at 12:47 AM Wednesday 12/2, two minutes after the watch, so both wake me once.')

u = once(u, '- Usage: Jaron pressed a Fable reset Friday 11/27 at 8:56 PM (1 Fable + 1 Full reset left, per Claude\'s timeline line).',
         '''- Usage: Jaron pressed a Fable reset Friday 11/27 at 8:56 PM (1 Fable + 1 Full reset left, per Claude's timeline line).
  Tuesday 12/1, 1:00 AM: 5-hour 12%, weekly all models 76%, weekly Fable 26%; the week resets Wednesday 12/2 about 3 PM.
  Claude's bills note (12/1): the plan renews Wednesday 12/2, charge expected about 5:30 PM; if it lapses, work pauses
  until it is back. Late in the week: light work only; heavy builds go right after the reset.''')

u = u.replace('__NOW__', now)
assert '\u2014' not in u and '\u2013' not in u
io.open(P, 'w', encoding='utf-8', newline='').write(u.replace('\n', nl))
print('handoff updated', now)
