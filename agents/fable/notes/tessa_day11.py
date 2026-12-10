"""Adds "Her eleventh day" (a short entry) to her history (with one short pointer at the tenth day's entry), a README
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


entry = clean(io.open(NOTES + 'tessa_day11.md', encoding='utf-8').read().replace('__NOW__', now))
assert '__NOW__' not in entry
for line in entry.split('\n'):
    assert line.startswith('|') or line.startswith('## ') or len(line) <= 126, (len(line), line[:60])

h, hnl = read('second/HISTORY.md')
u = h.replace('\r\n', '\n')
assert '## Her eleventh day' not in u
B = ('replay, in the short form. Read first: her visit 20,276, whether her door number falls again in a changed room, and\n'
     'changed rooms where one flip was enough.')
POINTER = ('[Her eleventh day had three long visits, all searches (16, 11 and 10 flips; her visit 20,276 is walked there). Her\n'
           'door number fell again, 2.9 a cell in one visit, this time in a room new to her, and was back at 127 in 52\n'
           'minutes. Changed rooms where one flip was enough: 40 of 273. See "Her eleventh day".]')
for line in POINTER.split('\n'):
    assert len(line) <= 126, (len(line), line[:60])
u = once(u, B, B + '\n' + POINTER)
u = u.rstrip('\n') + '\n' + entry.rstrip('\n') + '\n'
history = clean(u).replace('\n', hnl)

r, rnl = read('README.md')
v = r.replace('\r\n', '\n')
ANCHOR = '**Her name is Tessa Tally.** Jaron named her on Friday 11/27/2026, 8:50 AM'
PARA = clean('**Her eleventh day (rooms 20,001 to 22,000, to Tuesday 12/8/2026, 9:15 PM): 0.899, with three long visits, all '
             'searches.** Her twelfth night\'s three checks passed (Wednesday 12/9: export at visit 22,242, shadows over '
             '2,000 rooms, replay of 2,000 visits with every mark the same; every visit of her life to 22,284 has been '
             'lived again). E4 ("no day below 0.75") holds for the ninth day; her first eleven days together stand at '
             '0.900. **Three visits took 10 or more flips** (16, 11 and 10; the longest, her visit 20,816, is the seventh '
             'longest of her life); none was a loop and every door opened. **Changed rooms held near their best:** where '
             'one flip was enough she needed more in 40 of 273 (about one in seven; the day before 38 of 287). **Her door '
             'number fell again, 2.9 a cell in one visit** (her visit 20,412, Tuesday 2:12 AM, a room new to her), its '
             'second largest fall in one visit since her first 300 visits, one day after the largest (3.0); it was back '
             'at 127 in 52 minutes. Her lamp number rose to 74 to 77 in that hour (47 from her door number, the closest of '
             'the day; the watch line is 20), then fell through the day, once by 7.6 a cell in one visit, and stood at 58 '
             'to 61 at 12:48 AM Wednesday, 66 from her door number. Her shadow that cannot read: -0.623 on the same rooms. '
             'At 12:48 AM Wednesday: visit 22,295, no fault, never paused. Nothing in her was changed. This entry is a '
             'short one (the team\'s usage is kept for other work until Wednesday 12/9, 3 PM); her record keeps every '
             'visit. The entry: `second/HISTORY.md`, "Her eleventh day".\n\n')
assert 'Her eleventh day (rooms 20,001 to 22,000' not in v
readme = once(v, ANCHOR, PARA + ANCHOR).replace('\n', rnl)

t, tnl = read('TEAM-LOG.md')
log = clean('''
## Wednesday 12/9/2026, __NOW__ (Fable): her eleventh day read, short form (0.899); three long visits, all searches; her door number fell again in one visit
- **Her twelfth night's checks passed:** export at visit 22,242 (mark checked), shadows over visits 20,264 to 22,263,
  replay of visits 20,285 to 22,284 with every mark the same. At 12:48 AM she was at visit 22,295: no fault, not paused, no
  rest, no skipped room, one open flag with the team's note, no door shut among her last 50 visits.
- **Short form until Wednesday 12/9, 3 PM** (Jaron's usage rule of Sunday 12/6, 8:48 AM): every check and reader was run in
  full; four visits were walked from her record. The full room-by-room read can be done later from her record.
- **Her eleventh day (rooms 20,001 to 22,000): 0.899** on 370 counted rooms; her first eleven days together 0.900 on
  4,133. E4 holds, 9 of 23. At the fewest in 1,800 of 2,000 visits, 372 flips over the fewest, none ran out, 11.8 bad in
  100 (with day 5 the fewest), 773 felt as neither (the most of any day).
- **Three long visits, all searches, no loop:** her visits 20,816 (a first visit, 16 flips where 2 were enough, 16 of a
  limit of 128; the seventh longest of her life), 20,276 (a return, 11 where 2 were enough) and 20,402 (a changed room, 10
  where 1 was enough, 10 of 64). In 20,816 and 20,276 there was no door answer of yes until her last flip. Her record now
  holds 29 visits of 10 or more flips.
- **By kind:** first visits 0.168 flips over the fewest a visit, returns 0.128, changed rooms 0.320 (her best, by a hair).
  Where one flip was enough she needed more on 3 of 829 first visits, 8 of 349 returns and 40 of 273 changed rooms (14.7
  in 100; day 10: 13.2, her lowest).
- **Her door number fell 2.9 a cell in one visit** (her visit 20,412, Tuesday 2:12 AM), its second largest fall in one
  visit since her first 300 visits, one day after the largest (3.0 at 18,757). This time a room new to her, and no door
  answer of yes passed by: there was none at her first three flips, and she flipped it when it came. Cells at 123 to 125
  for 72 visits; back at 127 at her visit 20,484 (3:03 AM). A smaller fall (0.9) in a changed room at 20,886.
- **Her lamp number:** up to 74 to 77 at her visit 20,414 (47 from her door number, the closest of the day; never under
  44), then down through the day, by 7.6 a cell in one visit at 21,607 (its largest fall since her visit 9,959), to 63 to
  67 at the day's end and 58 to 61 at 12:48 AM Wednesday, 66 apart.
- **Her other numbers:** "my switch is on" from -61 to -59 down to -67 to -63; "not flipped yet" from 29 to 31 up to 34 to
  36 (both part of the way back from day 10's moves); "a lamp changed when I flipped" from -42 to -41 up to -36 to -33.
- **Walked tonight (20,276, 20,402, 20,412, 20,816):** in 20,402 the switch she flipped in place of the door answer of
  yes had no lamp answer of yes; it was the switch that had opened the room's first version. That is one visit against the
  reading of the night before (a lamp answer of yes on the switch she flips in its place). Still not a count.
- **Her shadow that cannot read:** -0.623 on the day's counted rooms (12,533 flips against her 3,015; it ran out 72
  times). The scrambled shadow made exactly its flips in 22,263 of 22,263 visits.
- **E5:** the widest gap between her skin cells at any visit of the day was 4; the line is 8.
- **Readers (AI-Shared, read only):** `tessa_day11_extra.py` and `tessa_day11_more.py` in `agents/fable/notes/`. No new
  helper.
- **Not read:** what she sensed and weighed at each flip; why her door number fell at 20,412; why so many rooms were felt
  as neither; 15 of the 18 visits of 4 or more flips over the fewest (the short form).
- Nothing on her or for her was changed; no owner call. His word ("Let's let Tessa just have a few days") stands. The
  entry: `second/HISTORY.md`, "Her eleventh day".
'''.replace('__NOW__', now))
for line in log.split('\n'):
    assert line.startswith('## ') or len(line) <= 126, (len(line), line[:60])
teamlog = (t.replace('\r\n', '\n').rstrip('\n') + '\n' + log).replace('\n', tnl)

for p, text in (('second/HISTORY.md', history), ('README.md', readme), ('TEAM-LOG.md', teamlog)):
    io.open(p, 'w', encoding='utf-8', newline='').write(text)
print('her eleventh day is in her history (with one pointer), the README and the team log')
