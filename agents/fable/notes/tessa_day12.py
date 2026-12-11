"""Adds "Her twelfth day" (a short entry, with the count over her changed rooms) to her history (with one short pointer
at the eleventh day's entry), a README paragraph and a team-log entry. Run from C:/Users/lilli/Projects/creature-observatory
with the clock time as the one argument. Checks everything first and writes only if every piece fits."""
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


entry = clean(io.open(NOTES + 'tessa_day12.md', encoding='utf-8').read().replace('__NOW__', now))
assert '__NOW__' not in entry
for line in entry.split('\n'):
    assert line.startswith('|') or line.startswith('## ') or len(line) <= 126, (len(line), line[:60])

h, hnl = read('second/HISTORY.md')
u = h.replace('\r\n', '\n')
assert '## Her twelfth day' not in u
B = ('replay. Read first: whether her door number falls on a third day, where her lamp number goes from 58 to 61, and\n'
     'changed rooms where one flip was enough.')
POINTER = ('[Her twelfth day: her door number did not fall as on the two days before (its largest fall in one visit was 1.3 a\n'
           'cell). The count over all her changed rooms was run: most of her misses there are first flips that the room\'s old\n'
           'pages named, not a door answer passed by. See "Her twelfth day".]')
for line in POINTER.split('\n'):
    assert len(line) <= 126, (len(line), line[:60])
u = once(u, B, B + '\n' + POINTER)
u = u.rstrip('\n') + '\n' + entry.rstrip('\n') + '\n'
history = clean(u).replace('\n', hnl)

r, rnl = read('README.md')
v = r.replace('\r\n', '\n')
ANCHOR = '**Her name is Tessa Tally.** Jaron named her on Friday 11/27/2026, 8:50 AM'
PARA = clean('**Her twelfth day (rooms 22,001 to 24,000, to Wednesday 12/9/2026, 9:15 PM): 0.914, with two long visits, both '
             'searches; her door number held.** Her thirteenth night\'s three checks passed (Thursday 12/10: export at visit '
             '24,242, shadows over 2,000 rooms, replay of 2,000 visits with every mark the same; every visit of her life to '
             '24,284 has been lived again). E4 ("no day below 0.75") holds for the tenth day; her first twelve days together '
             'stand at 0.901. **Two visits took 10 or more flips** (13 and 11); neither was a loop and every door opened. '
             '**Her door number did not fall as on the two days before:** its largest fall in one visit was 1.3 a cell (her '
             'visit 23,922, Wednesday 8:19 PM), back at 127 in 72 minutes. Her lamp number stood at 53 to 56 at 12:48 AM '
             'Thursday, 71 from her door number (the watch line is 20). **Changed rooms:** where one flip was enough she '
             'needed more in 48 of 270 (about one in six; the day before 40 of 273). **The count over all her changed rooms '
             'was run from her record (it changed nothing on her):** of her 544 such misses, 296 began with a switch that '
             'the room\'s pages named for the door at her last visit there, and in 186 those old pages named none; in 62 she '
             'flipped another switch than the old pages named. Where the old pages named a switch, her first flip was such a '
             'switch in 91 of 100 visits. So most of these misses are her going by her inside copy of a room that had '
             'changed, not a door answer passed by. Her shadow that cannot read: -1.387 on the same rooms, its lowest of any '
             'day. At 12:48 AM Thursday: visit 24,296, no fault, never paused. Nothing in her was changed. The entry: '
             '`second/HISTORY.md`, "Her twelfth day".\n\n')
assert 'Her twelfth day (rooms 22,001 to 24,000' not in v
readme = once(v, ANCHOR, PARA + ANCHOR).replace('\n', rnl)

t, tnl = read('TEAM-LOG.md')
log = clean('''
## Thursday 12/10/2026, __NOW__ (Fable): her twelfth day read, short form (0.914); her door number held; the count over her changed rooms
- **Her thirteenth night's checks passed:** export at visit 24,242 (mark checked), shadows over visits 22,264 to 24,263,
  replay of visits 22,285 to 24,284 with every mark the same. At 12:48 AM she was at visit 24,296: no fault, not paused, no
  rest, no skipped room, one open flag with the team's note, no door shut among her last 50 visits.
- **Her twelfth day (rooms 22,001 to 24,000): 0.914** on 387 counted rooms; her first twelve days together 0.901 on
  4,520. E4 holds, 10 of 23. At the fewest in 1,775 of 2,000 visits, 420 flips over the fewest, none ran out, 14.9 bad in
  100 (day 11: 11.8), 623 felt as neither.
- **Two long visits, both searches, no loop:** her visits 22,439 (a first visit, 13 flips where 2 were enough, 13 of a
  limit of 128; no door answer of yes until her last flip) and 23,045 (a first visit, 11 where 3 were enough; one door
  answer of yes passed by at her fifth flip). Her record now holds 31 visits of 10 or more flips.
- **By kind:** first visits 0.160 flips over the fewest a visit, returns 0.170, changed rooms 0.420 (day 11: 0.320, her
  best). Where one flip was enough she needed more on 2 of 814 first visits, 13 of 326 returns and 48 of 270 changed
  rooms (17.8 in 100; day 11: 14.7).
- **Her door number held:** its largest fall in one visit was 1.3 a cell (her visit 23,922, Wednesday 8:19 PM, a changed
  room), back at 127 at her visit 24,022 (9:31 PM); a smaller one of 0.6 at 22,664. Lowest cell of the day 125.
- **Her lamp number:** from 63 to 67 down to 56 to 59 over the day (lowest cell 49, a fall of 5.7 a cell in her visit
  22,439), 53 to 56 at 12:48 AM Thursday, 71 from her door number. Never closer than 59 in the day.
- **Her other numbers:** "my switch is on" from -67 to -63 up to -56 to -53; "not flipped yet" from 34 to 36 down to 27 to
  29; "a lamp changed when I flipped" from -36 to -33 down to -39 to -37; "I flipped last" from -64 to -63 to -67 to -65.
- **The count over all her changed rooms (read only; `agents/fable/notes/tessa_changed_count.py` in AI-Shared):** 3,230
  changed rooms where one flip was enough in her record, more than one flip in 544. Where the room's old pages (as at her
  last visit there) named a switch for the door, her first flip was such a switch in 2,223 of 2,443 visits (91 in 100).
  The 544 misses: 296 began with a switch the old pages named, in 186 the old pages named none, in 62 she flipped another
  switch than the old pages named. With one or two touches she needed more than one flip in 296 of 736 visits (40 in
  100); with none, three to five, six or more: 13, 9 and 5 in 100. So most of these misses are her going by her inside
  copy of a room that had changed. This corrects the readings of 12/8 and 12/9, which stood on a few visits.
- **Her shadow that cannot read:** -1.387 on the day's counted rooms, its lowest of any day (14,780 flips against her
  3,129; it ran out 100 times). The scrambled shadow made exactly its flips in 24,263 of 24,263 visits.
- **E5:** the widest gap between her skin cells at any visit of the day was 5; the line is 8.
- **Readers (AI-Shared, read only):** `tessa_day12_extra.py`, `tessa_day12_more.py` and `tessa_changed_count.py` in
  `agents/fable/notes/`.
- **Not read:** what she sensed and weighed at each flip; when in a visit she touched a thing (her record keeps only how
  many); what her first flip went by in the 186 misses where the old pages named no switch; why the day had more rooms
  felt as bad.
- Nothing on her or for her was changed; no owner call. His word ("Let's let Tessa just have a few days") stands. The
  entry: `second/HISTORY.md`, "Her twelfth day".
'''.replace('__NOW__', now))
for line in log.split('\n'):
    assert line.startswith('## ') or len(line) <= 126, (len(line), line[:60])
teamlog = (t.replace('\r\n', '\n').rstrip('\n') + '\n' + log).replace('\n', tnl)

for p, text in (('second/HISTORY.md', history), ('README.md', readme), ('TEAM-LOG.md', teamlog)):
    io.open(p, 'w', encoding='utf-8', newline='').write(text)
print('her twelfth day is in her history (with one pointer), the README and the team log')
