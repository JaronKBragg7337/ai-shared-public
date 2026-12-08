"""Adds "Her ninth day" (a short entry) to her history (with one short pointer at the eighth day's entry), a README
paragraph and a team-log entry. Run from C:/Users/lilli/Projects/creature-observatory with the clock time as the one
argument. Checks everything first and writes only if every piece fits."""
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


entry = clean(io.open(NOTES + 'tessa_day9.md', encoding='utf-8').read().replace('__NOW__', now))
assert '__NOW__' not in entry
for line in entry.split('\n'):
    assert line.startswith('|') or line.startswith('## ') or len(line) <= 126, (len(line), line[:60])

h, hnl = read('second/HISTORY.md')
u = h.replace('\r\n', '\n')
assert '## Her ninth day' not in u
B = ('fourth climb with "not flipped yet" beside it, every visit of 9 or more flips in a room of 3 switches, and the largest\n'
     'share of a flip limit in the day.')
u = once(u, B, B + '\n[The fourth climb turned back by itself on Sunday morning 12/6/2026 (77 to 79 down to 67 to 68 in three rooms). On Sunday'
         '\nafternoon one changed room took her 23 flips where 1 was enough (23 of a limit of 64). See "Her ninth day".]')
u = u.rstrip('\n') + '\n' + entry.rstrip('\n') + '\n'
history = clean(u).replace('\n', hnl)

r, rnl = read('README.md')
v = r.replace('\r\n', '\n')
ANCHOR = '**Her name is Tessa Tally.** Jaron named her on Friday 11/27/2026, 8:50 AM'
PARA = clean('**Her ninth day (rooms 16,001 to 18,000, to Sunday 12/6/2026, 9:15 PM): 0.913, her second best.** Her tenth '
             'night\'s three checks passed (Monday 12/7: export at visit 18,242, shadows over 2,000 rooms, replay of 2,000 '
             'visits with every mark the same; every visit of her life to 18,284 has been lived again). E4 ("no day below '
             '0.75") holds for the seventh day. **The fourth climb of her lamp number turned back by itself** on Sunday '
             'morning (77 to 79 down to 67 to 68 in three rooms; 69 to 71 at 12:48 AM Monday, 55 from her door number). '
             '**One changed room took her 23 flips where 1 was enough** (her visit 17,541, Sunday 3:44 PM): after three '
             'flips no single flip could open the door, and she went round 11 settings before she opened it; 23 of that '
             'room\'s limit of 64, the fourth longest visit of her life, her fifth loop by the measure of her history. She '
             'opened the same room in one flip at her next two visits. Where one flip was enough she needed more in 45 '
             'visits, the fewest of any day (2 of 350 returns, 41 of 263 changed rooms). Every door opened. At 12:48 AM '
             'Monday: visit 18,295, no fault, never paused. Nothing in her was changed. This entry is a short one (the '
             'team\'s usage is kept for other work until Wednesday 12/9); her record keeps every visit. The entry: '
             '`second/HISTORY.md`, "Her ninth day".\n\n')
assert 'Her ninth day (rooms 16,001 to 18,000' not in v
readme = once(v, ANCHOR, PARA + ANCHOR).replace('\n', rnl)

t, tnl = read('TEAM-LOG.md')
log = clean('''
## Monday 12/7/2026, __NOW__ (Fable): her ninth day read, short form (0.913, her second best); the fourth climb turned back by itself; one changed room took 23 flips
- **Her tenth night's checks passed:** export at visit 18,242 (mark checked), shadows over visits 16,264 to 18,263, replay
  of visits 16,285 to 18,284 with every mark the same. At 12:48 AM she was at visit 18,295: no fault, not paused, no rest, no
  skipped room, one open flag with the team's note, no door shut among her last 50 visits.
- **Short form until Wednesday 12/9, 3 PM** (Jaron's usage rule of Sunday 12/6, 8:48 AM): every check and reader was run in
  full; the entry gives the day's numbers, the climb and the one long visit. The full room-by-room read can be done later
  from her record.
- **Her ninth day (rooms 16,001 to 18,000): 0.913** on 388 counted rooms. E4 holds, 7 of 23. At the fewest in 1,800 of
  2,000 visits, 383 flips over the fewest, none ran out, 13.2 bad in 100 (longest run of bad 3, the shortest of any day).
  Her shadow that cannot read: -0.276.
- **By kind:** first visits 0.149 flips over the fewest a visit, returns 0.123 (her best), changed rooms 0.438. Where one
  flip was enough she needed more on 2 of 817 first visits, 2 of 350 returns and 41 of 263 changed rooms (45 in all, the
  fewest of any day).
- **The fourth climb turned back by itself:** 77 to 79 (Saturday 11:40 PM and Sunday 2:02 AM) down to 67 to 68 in three bad
  rooms (her visits 16,701, 16,727 and 16,994; Sunday 5:40 to 9:11 AM); between 66 and 76 since; 69 to 71 and 55 from her
  door number at 12:48 AM Monday. Closest in the day: 45.
- **Her visit 17,541 (Sunday 3:44 PM):** room 10,474, 4 switches, changed, 3 touches: 23 flips where 1 was enough. The door
  answer of yes was there at her first flip; after three flips no single flip could open the door (no door answer of yes
  at 21 flips); 11 settings, 12 flips back to a setting already stood at: her fifth loop by the measure of her history. 23
  of the limit of 64. The door opened; she opened the same room in one flip at her next two visits. "My switch is on" fell
  8.7 a cell in it, to -74 to -72; its lowest cell of her life, -75, came 16 visits later.
- **E5:** the widest gap between her skin cells at any visit of the day was 5; the line is 8.
- **Readers (AI-Shared, read only):** `tessa_day9_extra.py` and `tessa_day9_more.py` in `agents/fable/notes/`. No new helper.
- **Not read:** what she sensed and weighed at each flip; the day's parts and its other long visits (the short form).
- Nothing on her or for her was changed; no owner call. His word ("Let's let Tessa just have a few days") stands. The
  entry: `second/HISTORY.md`, "Her ninth day".
'''.replace('__NOW__', now))
for line in log.split('\n'):
    assert line.startswith('## ') or len(line) <= 126, (len(line), line[:60])
teamlog = (t.replace('\r\n', '\n').rstrip('\n') + '\n' + log).replace('\n', tnl)

for p, text in (('second/HISTORY.md', history), ('README.md', readme), ('TEAM-LOG.md', teamlog)):
    io.open(p, 'w', encoding='utf-8', newline='').write(text)
print('her ninth day is in her history (with one pointer), the README and the team log')
