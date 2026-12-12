"""Adds "Her thirteenth day" (the day's short read, with what her own inside copy said, counted over her record) to her
history (with two short pointers at the entries it adds to), a README paragraph and a team-log entry. Run from
C:/Users/lilli/Projects/creature-observatory with the clock time as the one argument. Checks everything first and writes
only if every piece fits."""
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


def fits(text):
    for line in text.split('\n'):
        assert line.startswith('|') or line.startswith('## ') or len(line) <= 126, (len(line), line[:60])


entry = clean(io.open(NOTES + 'tessa_day13.md', encoding='utf-8').read().replace('__NOW__', now))
assert '__NOW__' not in entry
fits(entry)

h, hnl = read('second/HISTORY.md')
u = h.replace('\r\n', '\n')
assert '## Her thirteenth day' not in u
B1 = ('replay. Read first: changed rooms where the old pages named a switch and she flipped another (12 on day 12), whether\n'
      'her door number falls again in one visit, and where her lamp number goes from 53 to 56.')
P1 = ('[Her thirteenth day: read from her own inside copy, day 12 had none of those 12; in all of them her copy named no\n'
      'switch for the door. Her door number held; her lamp number rose to 65 to 69. See "Her thirteenth day".]')
B2 = '- Returns and changed rooms: not rebuilt, because her inside copy at each flip is not in her record.'
P2 = ('  [Her inside copy at each flip can be read from her body when her record is lived again. See "Her thirteenth\n'
      '  day".]')
fits(P1)
fits(P2)
u = once(u, B1, B1 + '\n' + P1)
u = once(u, B2, B2 + '\n' + P2)
u = u.rstrip('\n') + '\n' + entry.rstrip('\n') + '\n'
history = clean(u).replace('\n', hnl)

r, rnl = read('README.md')
v = r.replace('\r\n', '\n')
ANCHOR = '**Her name is Tessa Tally.** Jaron named her on Friday 11/27/2026, 8:50 AM'
PARA = clean("""**Her thirteenth day (rooms 24,001 to 26,000, to Thursday 12/10/2026, 9:15 PM): 0.903, with one long visit, a loop; her own inside copy is now read from her body.** Her fourteenth night's three checks passed (Friday 12/11: export at visit 26,242, shadows over 2,000 rooms, replay of 2,000 visits with every mark the same; every visit of her life to 26,284 has been lived again). E4 ("no day below 0.75") holds for the eleventh day; her first thirteen days together stand at 0.901. **One visit took 10 or more flips:** 18 where 1 was enough (her visit 25,513, Thursday 3:24 PM, a changed room), her sixth loop and the first since Sunday 12/6; the door opened, 18 of a limit of 64. **Read from her body (a new read-only helper lives her record again and keeps what her body gives back at every flip):** in that visit her inside copy named no switch for the door at any of her 18 flips, though one flip of switch 2 or 3 was enough. Her copy of that room was out of date, and nothing she saw said so. **Counted over her whole record with her own copy:** when her copy names a switch for the door she flips such a switch in 99.6 of 100 flips, on first visits, on returns and in changed rooms alike. Of her 595 misses in changed rooms where one flip was enough, in 300 she flipped the switch her copy named and the door stayed shut, in 288 her copy named no switch, and in 7 her copy named a switch and she flipped another (this replaces the split in "Her twelfth day", which was made against the room's pages and not her copy). **A door that opens though her copy did not say so is not read again, because the visit ends at that flip:** 680 of her 4,657 visits to changed rooms and 206 of her 5,844 returns, never a first visit; at her next visit to the same unchanged room her copy again did not say so in 192 of 261. This is written as found: nothing is proposed, and nothing in her was changed. Her door number held (no move over 1.3 a cell; lowest cell 125). Her lamp number rose from 56 to 59 up to 65 to 69 and stood at 66 to 68 at 12:48 AM Friday, 57 from her door number (the watch line is 20). Her shadow that cannot read: -0.689 on the same rooms. At 12:48 AM Friday: visit 26,295, no fault, never paused. The entry: `second/HISTORY.md`, "Her thirteenth day".

""")
assert 'Her thirteenth day (rooms 24,001 to 26,000' not in v
readme = once(v, ANCHOR, PARA + ANCHOR).replace('\n', rnl)

t, tnl = read('TEAM-LOG.md')
log = clean("""
## Friday 12/11/2026, __NOW__ (Fable): her thirteenth day read (0.903); one loop; her own inside copy read from her body and counted over her record
- **Her fourteenth night's checks passed:** export at visit 26,242 (mark checked), shadows over visits 24,264 to 26,263,
  replay of visits 24,285 to 26,284 with every mark the same. At 12:48 AM she was at visit 26,295: no fault, not paused, no
  rest, no skipped room, one open flag with the team's note, no door shut among her last 50 visits.
- **Her thirteenth day (rooms 24,001 to 26,000): 0.903** on 351 counted rooms; her first thirteen days together 0.901 on
  4,871. E4 holds, 11 of 23. At the fewest in 1,785 of 2,000 visits, 388 flips over the fewest, none ran out, 13.3 bad in
  100 (day 12: 14.9), 640 felt as neither. 4 or more over the fewest in 12 visits (day 12: 20).
- **One long visit, a loop:** her visit 25,513 (Thursday 3:24 PM, a changed room of 4 switches): 18 flips where 1 was
  enough, 10 of them at a setting she had already stood at; 18 of a limit of 64; the door opened. Her sixth loop, the
  first since Sunday 12/6. Her record now holds 32 visits of 10 or more flips.
- **A new read-only helper (`agents/fable/helpers/tessa_say.mjs` in AI-Shared)** lives her saved record again exactly as
  her nightly replay does and keeps what her body gives back at every step: each touch and why, and at each flip
  whether her inside copy was complete and which switches it named for the door and for a lamp. It touches no file under
  `second/`, calls nothing, and every visit's mark is checked against her record (26,242 of 26,242 the same).
- **What it showed for the loop:** her copy was complete and named no switch for the door at any of her 18 flips, though
  in the room one flip of switch 2 or 3 was enough. She read one lamp again after her second flip; nothing else
  surprised her, because her copy said the door stays shut and it was shut. She had not read that room's door again
  since her first visit to it 27 minutes earlier; the room had changed four times since.
- **Counted over her whole record with her own copy (`agents/fable/notes/tessa_copy_count.py`):** her copy was complete
  at every one of her 40,752 flips. When it names a switch for the door she flips such a switch in 12,871 of 12,913
  flips on first visits, 4,632 of 4,649 on returns and 3,798 of 3,828 in changed rooms (from her visit 4,802).
- **Her misses in changed rooms where one flip was enough (595 of 3,505):** in 300 she flipped the switch her copy
  named and the door stayed shut; in 288 her copy named no switch; in 7 her copy named a switch and she flipped
  another. This replaces the split of "Her twelfth day" (296 / 186 / 62), which was made against the room's pages as
  they truly stood at her last visit; her own copy can be older than that.
- **A door that opens at a flip her copy did not name is not read again** (the visit ends at that flip; read in
  `second/src/world.mjs`, oneVisit, and `second/body/core/body.mjs`, stepVisit): 680 of her 4,657 visits to changed
  rooms, 206 of her 5,844 returns, no first visit. At her next visit to the same unchanged room her copy again did not
  say so in 192 of 261. Written as found; nothing is proposed.
- **Her door number held:** five visits moved it by half a cell or more (up 1.33, down 0.50, down 0.50, up 1.00, down
  0.50), each the way her rule says; lowest cell of the day 125. The rebuilt tally now points the right way in 17 of 17
  first visits of her record.
- **Her lamp number:** from 56 to 59 up to 65 to 69 over the day (up 9.0 a cell in the loop alone), 66 to 68 at 12:48 AM
  Friday, 57 from her door number. Never closer than 52 in the day (day 12: 59); the watch line is 20.
- **Her other numbers:** "my switch is on" from -56 to -53 up to -40 to -35; "not flipped yet" 27 to 28 at the day's end
  (as low as 9 just after noon); "a lamp changed when I flipped" from -39 to -37 down to -43 to -39; "I flipped last" from -67
  to -65 down to -74 to -71.
- **Her shadow that cannot read:** -0.689 on the day's counted rooms (11,599 flips against her 3,031; it ran out 67
  times). The scrambled shadow made exactly its flips in 26,263 of 26,263 visits.
- **E5:** the widest gap between her skin cells at any visit of the day was 5; the line is 8.
- **Not read:** which page of room 15,298 was out of date in her copy; her chances at each flip on returns and in
  changed rooms; why "my switch is on" rose 16.9 a cell over the day.
- Nothing on her or for her was changed; no owner call. His word ("Let's let Tessa just have a few days") stands. The
  entry: `second/HISTORY.md`, "Her thirteenth day".
""".replace('__NOW__', now))
fits(log)
teamlog = (t.replace('\r\n', '\n').rstrip('\n') + '\n' + log).replace('\n', tnl)

for p, text in (('second/HISTORY.md', history), ('README.md', readme), ('TEAM-LOG.md', teamlog)):
    io.open(p, 'w', encoding='utf-8', newline='').write(text)
print('her thirteenth day is in her history (with two pointers), the README and the team log')
