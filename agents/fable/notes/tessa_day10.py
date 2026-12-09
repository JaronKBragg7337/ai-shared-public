"""Adds "Her tenth day" (a short entry) to her history (with one short pointer at the ninth day's entry), a README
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


entry = clean(io.open(NOTES + 'tessa_day10.md', encoding='utf-8').read().replace('__NOW__', now))
assert '__NOW__' not in entry
for line in entry.split('\n'):
    assert line.startswith('|') or line.startswith('## ') or len(line) <= 126, (len(line), line[:60])

h, hnl = read('second/HISTORY.md')
u = h.replace('\r\n', '\n')
assert '## Her tenth day' not in u
B = ('It is read after Tuesday\'s 12:40 AM replay, in the short form. Read first: changed rooms where one flip was enough,\n'
     'the largest share of a flip limit in the day, and where "my switch is on" and "not flipped yet" stand.')
POINTER = ('[Her tenth day had no long visit (the longest took 9 flips), and changed rooms had their best day (38 of 287 where one\n'
           'flip was enough). "My switch is on" rose to -61 to -59 and "not flipped yet" fell to 29 to 31. E2 holds: ahead of her\n'
           'shadow that cannot read on all ten days. See "Her tenth day".]')
for line in POINTER.split('\n'):
    assert len(line) <= 126, (len(line), line[:60])
u = once(u, B, B + '\n' + POINTER)
u = u.rstrip('\n') + '\n' + entry.rstrip('\n') + '\n'
history = clean(u).replace('\n', hnl)

r, rnl = read('README.md')
v = r.replace('\r\n', '\n')
ANCHOR = '**Her name is Tessa Tally.** Jaron named her on Friday 11/27/2026, 8:50 AM'
PARA = clean('**Her tenth day (rooms 18,001 to 20,000, to Monday 12/7/2026, 9:15 PM): 0.897, and no long visit.** Her '
             'eleventh night\'s three checks passed (Tuesday 12/8: export at visit 20,242, shadows over 2,000 rooms, replay '
             'of 2,000 visits with every mark the same; every visit of her life to 20,284 has been lived again). E4 ("no '
             'day below 0.75") holds for the eighth day. **It is the first day of her life with no visit of 10 or more '
             'flips** (the longest took 9); no loop. **Changed rooms, her weak spot, had their best day:** where one flip '
             'was enough she needed more in 38 of 287 (about one in eight; the day before 41 of 263). **E2 is complete and '
             'holds: she was ahead of her shadow that cannot read on all ten of her first ten days** (expected: at least '
             '9). Over the 20,000 visits she needed 31,189 flips and the shadow 136,068; the shadow ran out of flips in 892 '
             'visits, she in none. Her lamp number stayed between 64 and 75 (no fifth climb). Her door number fell 3.0 a '
             'cell in one changed room (her visit 18,757, Monday 6:20 AM), its largest fall in one visit since her first '
             '300 visits, and was back at 127 about an hour later. "My switch is on" rose to -61 to -59 and "not flipped '
             'yet" fell to 29 to 31. Every door opened. At 12:46 AM Tuesday: visit 20,293, no fault, never paused. Nothing '
             'in her was changed. This entry is a short one (the team\'s usage is kept for other work until Wednesday '
             '12/9); her record keeps every visit. The entry: `second/HISTORY.md`, "Her tenth day".\n\n')
assert 'Her tenth day (rooms 18,001 to 20,000' not in v
readme = once(v, ANCHOR, PARA + ANCHOR).replace('\n', rnl)

t, tnl = read('TEAM-LOG.md')
log = clean('''
## Tuesday 12/8/2026, __NOW__ (Fable): her tenth day read, short form (0.897); no long visit; changed rooms' best day; E2 holds on all ten days
- **Her eleventh night's checks passed:** export at visit 20,242 (mark checked), shadows over visits 18,264 to 20,263,
  replay of visits 18,285 to 20,284 with every mark the same. At 12:46 AM she was at visit 20,293: no fault, not paused, no
  rest, no skipped room, one open flag with the team's note, no door shut among her last 50 visits.
- **Short form until Wednesday 12/9, 3 PM** (Jaron's usage rule of Sunday 12/6, 8:48 AM): every check and reader was run in
  full; three rooms were walked from her record. The full room-by-room read can be done later from her record.
- **Her tenth day (rooms 18,001 to 20,000): 0.897** on 381 counted rooms; her first ten days together 0.900 on 3,763. E4
  holds, 8 of 23. At the fewest in 1,780 of 2,000 visits, 393 flips over the fewest, none ran out, 13.8 bad in 100.
- **No long visit:** the longest took 9 flips (her visit 18,849); the first day of her life with no visit of 10 or more
  flips. No loop. The largest share of a flip limit in the day: 4 of 32.
- **By kind:** first visits 0.175 flips over the fewest a visit, returns 0.147, changed rooms 0.322 (her best). Where one
  flip was enough she needed more on 0 of 809 first visits, 7 of 326 returns and 38 of 287 changed rooms (13.2 in 100, her
  lowest; 45 in all, as on day 9).
- **E2 is complete and holds:** ahead of her shadow that cannot read on all ten days (she 0.866 to 0.922, the shadow
  -0.801 to -0.154; closest on day 5). Over 20,000 visits: her 31,189 flips against the shadow's 136,068; fewer flips than
  the shadow in 11,887 visits, the same in 7,425, more in 688; the shadow ran out in 892 visits, she in none. The scrambled
  shadow made exactly the no-reading shadow's flips in 20,263 of 20,263 visits. E3 still cannot be read.
- **Her lamp number:** between 64 and 75 all day; no fifth climb. **Her door number** fell 3.0 a cell in one changed room
  (her visit 18,757, Monday 6:20 AM; 3 flips where 1 was enough), its largest fall in one visit since her first 300
  visits; all 18 cells at 124 for 92 visits, back at 127 at her visit 18,849 (7:26 AM). Closest in the day: 49; 54 apart
  at 12:46 AM Tuesday.
- **Her other numbers:** "my switch is on" rose from -73 to -70 to -61 to -59; "not flipped yet" fell from 43 to 45 to 29
  to 31; most of both in three bad rooms (her visits 18,042, 19,322 and 19,992).
- **Walked tonight (18,757, 18,849, 19,964):** in each, the switch she flipped in place of the door answer of yes had a
  lamp answer of yes and had not been flipped yet, as in her visit 17,541. Three visits are not a count.
- **Seen live, not yet in her record:** her visit 20,276 (Tuesday 12:34 AM), a return to an unchanged room, 11 flips where
  2 were enough, 11 of a limit of 128; the door opened. It is read with her eleventh day.
- **E5:** the widest gap between her skin cells at any visit of the day was 4, the smallest of any day; the line is 8.
- **Readers (AI-Shared, read only):** `tessa_day10_extra.py` and `tessa_day10_more.py` in `agents/fable/notes/`. No new
  helper.
- **Not read:** what she sensed and weighed at each flip; the day's parts; why so many rooms of its first half were felt
  as neither; the 22 visits of 4 or more flips over the fewest (the short form).
- Nothing on her or for her was changed; no owner call. His word ("Let's let Tessa just have a few days") stands. The
  entry: `second/HISTORY.md`, "Her tenth day".
'''.replace('__NOW__', now))
for line in log.split('\n'):
    assert line.startswith('## ') or len(line) <= 126, (len(line), line[:60])
teamlog = (t.replace('\r\n', '\n').rstrip('\n') + '\n' + log).replace('\n', tnl)

for p, text in (('second/HISTORY.md', history), ('README.md', readme), ('TEAM-LOG.md', teamlog)):
    io.open(p, 'w', encoding='utf-8', newline='').write(text)
print('her tenth day is in her history (with one pointer), the README and the team log')
