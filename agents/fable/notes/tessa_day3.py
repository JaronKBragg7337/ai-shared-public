"""Adds "Her third day" to her history (with one short pointer at the guess it settles), a README paragraph and a
team-log entry. Run from C:/Users/lilli/Projects/creature-observatory with the clock time as the one argument, e.g.
"1:02 AM". Checks everything first and writes only if every piece fits."""
import io, sys
now = sys.argv[1]
NOTES = 'C:/Users/lilli/AI-Shared/agents/fable/notes/'


def read(p):
    t = io.open(p, encoding='utf-8', newline='').read()
    return t, ('\r\n' if '\r\n' in t else '\n')


def once(u, old, new):
    assert u.count(old) == 1, (u.count(old), old[:70])
    return u.replace(old, new)


def clean(text):
    assert '\u2014' not in text and '\u2013' not in text
    return text


entry = clean(io.open(NOTES + 'tessa_day3.md', encoding='utf-8').read().replace('__NOW__', now))
assert '__NOW__' not in entry
for line in entry.split('\n'):
    assert line.startswith('|') or len(line) <= 126, (len(line), line[:60])

# ---- her history
h, hnl = read('second/HISTORY.md')
u = h.replace('\r\n', '\n')
assert '## Her third day' not in u
A = '12/1, 9:15 PM): 65%. It may stop short, as in five of the lab\'s 20 lives.'
u = once(u, A, A + ' [Came true Monday 11/30/2026: her first\ncell held 127 after her visit 4,707, all 18 after her visit 4,802. See "Her third day".]')
u = u.rstrip('\n') + '\n' + entry.rstrip('\n') + '\n'
history = clean(u).replace('\n', hnl)

# ---- README
r, rnl = read('README.md')
v = r.replace('\r\n', '\n')
ANCHOR = '**Her name is Tessa Tally.** Jaron named her on Friday 11/27/2026, 8:50 AM'
PARA = clean('**Her third day (rooms 4,001 to 6,000, to Monday 11/30/2026, 9:15 PM): 0.906, level with her second day\'s 0.909. '
             'Her door number reached the top.** Her fourth night\'s three checks passed (Tuesday 12/1: export at visit 6,242, '
             'shadows over 2,000 rooms, replay of 2,000 visits with every mark the same; every visit of her life to 6,284 has '
             'been lived again). She was at the fewest flips in 89 of 100 visits, no visit ran out, and 15.0 in 100 felt bad to '
             'her. The first day E4 is read ("no day below 0.75"): it holds. Her first skin cell held 127, the most a cell can '
             'hold, after her visit 4,707 (Monday 11/30, 5:44 AM), and all 18 after her visit 4,802 (6:53 AM); the guess written '
             'on Sunday (a cell at 127 before her room 8,000, 65%) came true. The number rests there: a hard room takes a cell '
             'down one step and a later one puts it back. It cost her nothing that can be seen (0.915 on the counted rooms '
             'before, 0.900 after, inside what her blocks of 500 visits swing by), as in 15 of the lab\'s 20 long lives of her '
             'kind. Her lamp number reached 74, its highest, and was never closer than 46 to her door number; with her door '
             'number at the top the two can now come closer only if her lamp number rises (the watch\'s line would need 94). '
             'Her shadow that cannot read fell to -0.801 and ran out in 135 visits: her lead grew because the shadow fell, not '
             'because she rose. One of the shadow\'s numbers has been at the bottom since its visit 4,090. Nothing in her was '
             'changed. The full entry: `second/HISTORY.md`, "Her third day".\n\n')
assert 'Her third day (rooms 4,001 to 6,000' not in v
readme = once(v, ANCHOR, PARA + ANCHOR).replace('\n', rnl)

# ---- the team log
t, tnl = read('TEAM-LOG.md')
log = clean('''
## Tuesday 12/1/2026, __NOW__ (Fable): her third day read (0.906); her door number reached the top; her shadow fell further
- **Her fourth night's checks passed:** export at visit 6,242 (mark checked), shadows over visits 4,264 to 6,263, replay of visits
  4,285 to 6,284 with every mark the same. At 12:46 AM she was at visit 6,293: no fault, not paused, no rest, no skipped room.
- **Her third day (rooms 4,001 to 6,000): 0.906** on 401 counted rooms (day 2: 0.909; day 1: 0.890). At the fewest flips in 1,773
  of 2,000 visits, none ran out, 15.0 bad in 100. A little worse than day 2 on first visits, level on returns, better in changed
  rooms. **E4 is read for the first time and holds** (no day below 0.75).
- **Her door number reached the top.** First cell at 127 after her visit 4,707 (Monday 11/30, 5:44 AM), all 18 after her visit
  4,802 (6:53 AM). The guess of Sunday (a cell at 127 before her room 8,000, 65%) came true. Five rooms she felt as bad took it
  there (visits 4,023, 4,443, 4,652, 4,707, 4,802). Since then all 18 cells held 127 after 1,201 of 1,441 visits and none was
  under 126. No cost seen: 0.915 on 165 counted rooms before, 0.900 on 236 after. Read with `tessa_trace.mjs` (6,242 visits,
  every mark the same).
- **Her lamp number** reached 74 (its highest) and was never closer than 46 to her door number (day 2: 37). With the door number
  at the top the two can come closer only if the lamp number rises; the watch's line of 32 would need 94 or 95.
- **Her shadow that cannot read fell to -0.801** (day 2: -0.439) and ran out in 135 visits (67). Her lead grew because the shadow
  fell. Walked again from her birth backup (every mark the same as the task's file): its "a lamp changed when I flipped" number
  has been at -127 in all 18 cells since its visit 4,090; it ran out in 3.2 of 100 visits before and 6.8 of 100 after. Whether
  one causes the other is not checked.
- **E5:** the widest gap between her skin cells was 6 on day 3 and stands at 7 early on day 4 (the line is 8).
- Nothing on her or for her was changed; the owner key was not used. E3 still cannot be read and still waits for Jaron's word.
  His word ("Let's let Tessa just have a few days") stands. The full entry: `second/HISTORY.md`, "Her third day".
'''.replace('__NOW__', now))
assert '__NOW__' not in log
teamlog = (t.replace('\r\n', '\n').rstrip('\n') + '\n' + log).replace('\n', tnl)

for p, text in (('second/HISTORY.md', history), ('README.md', readme), ('TEAM-LOG.md', teamlog)):
    io.open(p, 'w', encoding='utf-8', newline='').write(text)
print('her third day is in her history (with one pointer at the guess it settles), the README and the team log')
