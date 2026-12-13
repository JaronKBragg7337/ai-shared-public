"""Adds "Her fourteenth day" (the day's short read: her most visits at the fewest flips, six long visits of three kinds)
to her history (with two short pointers at the entries that pointed forward to it), a README paragraph and a team-log
entry. Run from C:/Users/lilli/Projects/creature-observatory with the clock time as the one argument. Checks everything
first and writes only if every piece fits."""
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


entry = clean(io.open(NOTES + 'tessa_day14.md', encoding='utf-8').read().replace('__NOW__', now))
assert '__NOW__' not in entry
fits(entry)

h, hnl = read('second/HISTORY.md')
u = h.replace('\r\n', '\n')
assert '## Her fourteenth day' not in u
B1 = 'changed rooms, with her own answers.'
P1 = ('[Her fourteenth day: no loop; six long visits of three kinds; 55 doors opened against her copy (day 13: 85). Her\n'
      'rule\'s check with her own answers is still open. See "Her fourteenth day".]')
B2 = 'misses and its doors that opened against her copy, each with the page that was out of date.'
P2 = '[Read Saturday 12/12/2026. See "Her fourteenth day".]'
fits(P1)
fits(P2)
assert B1 not in entry and B2 not in entry
u = once(u, B1, B1 + '\n' + P1)
u = once(u, B2, B2 + '\n' + P2)
u = u.rstrip('\n') + '\n' + entry.rstrip('\n') + '\n'
history = clean(u).replace('\n', hnl)

r, rnl = read('README.md')
v = r.replace('\r\n', '\n')
ANCHOR = '**Her name is Tessa Tally.** Jaron named her on Friday 11/27/2026, 8:50 AM'
PARA = clean("""**Her fourteenth day (rooms 26,001 to 28,000, to Friday 12/11/2026, 9:15 PM): 0.913, her most visits at the fewest flips (1,809 of 2,000), and six long visits of three kinds.** Her fifteenth night's three checks passed (Saturday 12/12: export at visit 28,242, shadows over 2,000 rooms, replay of 2,000 visits with every mark the same; every visit of her life to 28,284 has been lived again). E4 ("no day below 0.75") holds for the twelfth day; her first fourteen days together stand at 0.902. **Six visits took 10 or more flips** (21, 11, 12, 11, 11 and 15), the most in a day since day 5; every door opened and none is a loop. **Read from her body they are of three kinds.** One: a page out of date that nothing she saw could show to be wrong (room 16,174, Friday 9:30 and 9:34 AM: 32 flips where 2 were enough; she held a lamp's old page on which that lamp never lights, and in the room it is lit only where the door is open, where the visit ends). Two: a door two or more flips away, where her copy truly names no switch, because her door answer says what ONE flip does (her visit 27,824, Friday 7:08 PM, a room new to her: 15 flips where 3 were the fewest, her copy right at every flip; the picture sent to Jaron on Saturday 12/12). Three: a flip on another switch than one her copy named (9 of the day's 2,015 flips with a door answer of yes). **Doors that opened against her copy: 55** (day 13: 85). Her door number held (no move over 0.83 a cell). Her lamp number swung between 56 and 79 and ended at 68 to 70; it stood under 50 from her door number for an hour and a half Friday morning (46 at the closest; the watch line is 20) and 63 away at 12:51 AM Saturday. Two of her other numbers moved a long way: "my switch is on" up 18.1 a cell to -21 to -19 (its second such day), "not flipped yet" down 15.6 to 10 to 13; neither has a line in the design. Her shadow that cannot read: -1.149 on the same rooms. At 12:51 AM Saturday: visit 28,300, no fault, never paused. This is written as found: nothing is proposed, and nothing in her was changed. The entry: `second/HISTORY.md`, "Her fourteenth day".

""")
assert 'Her fourteenth day (rooms 26,001 to 28,000' not in v
readme = once(v, ANCHOR, PARA + ANCHOR).replace('\n', rnl)

t, tnl = read('TEAM-LOG.md')
log = clean("""
## Saturday 12/12/2026, __NOW__ (Fable): her fourteenth day read (0.913); her most visits at the fewest flips; six long visits of three kinds (read only)
- **Her fifteenth night's checks passed:** export at visit 28,242 (mark checked), shadows over visits 26,264 to 28,263,
  replay of visits 26,285 to 28,284 with every mark the same. At 12:51 AM she was at visit 28,300: no fault, not paused, no
  rest, no skipped room, one open flag with the team's note, no door shut among her last 50 visits.
- **Her fourteenth day (rooms 26,001 to 28,000): 0.913** on 356 counted rooms; her first fourteen days together 0.902 on
  5,227. E4 holds, 12 of 23. At the fewest in 1,809 of 2,000 visits (the most of any day), 403 flips over the fewest,
  none ran out, 12.2 bad in 100 (day 13: 13.3), 670 felt as neither. 4 or more over the fewest in 21 visits (day 13: 12).
- **Six visits of 10 or more flips** (21, 11, 12, 11, 11, 15), the most in a day since day 5; none a loop; the most was 21
  of a limit of 128. Her record now holds 38 such visits. Read with `agents/fable/helpers/tessa_say.mjs` and
  `tessa_pages.mjs` (AI-Shared; both read only, every mark checked), they are of three kinds:
- **One, a page out of date that nothing she saw could show to be wrong:** room 16,174, her visits 27,021 and 27,026
  (Friday 9:30 and 9:34 AM), 21 and 11 flips where 1 was enough. She held a lamp's old page on which that lamp never
  lights; with it her copy said the door can never open. In the room that lamp is lit only where the door is open, and
  there the visit ends, so she never saw it differ from her copy. Made fresh at 9:49 AM, when she no longer carried the
  page and read it for want of one.
- **Two, a door two or more flips away:** her door answer says what ONE flip does, so her copy truly names no switch.
  Her visit 27,824 (Friday 7:08 PM, a room new to her): 15 flips where 3 were the fewest, her copy the room's own pages
  at every flip, no door answer until she stood one flip away. Also 27,184 (11 where 2) and the tails of 27,039 and
  27,583.
- **Three, a flip on another switch than one her copy named:** 9 of the day's 2,015 flips with a door answer of yes
  (99.6 in 100 on a named switch); three of them in 27,184 and 27,583.
- **Her own copy, for the day:** misses in changed rooms where one flip was enough 42 of 261 (28 flipped the named
  switch and it stayed shut / 1 flipped another / 13 named none; day 13: 20 / 0 / 29); out of date at her first flip in
  those 42: only the door's page 19, only a lamp's 19, both 3, none 1. Doors that opened at a flip her copy did not
  name: 55 (38 changed, 17 returns; day 13: 85).
- **Her door number held:** three moves of half a cell or more (up 0.83, down 0.50, up 0.50), all in changed rooms, none
  on a first visit; lowest cell of the day 125.
- **Her lamp number:** 65 to 69 at the start, 68 to 70 at the end, between 56 and 79 in the day; under 50 from her door
  number in 127 visits between 5:53 and 7:24 AM (46 at the closest, the closest since day 9); 63 away at 12:51 AM
  Saturday. The watch line is 20.
- **Her other numbers:** "my switch is on" from -40 to -35 up to -21 to -19 (up 18.1 a cell; day 13: up 16.9); "not
  flipped yet" from 27 to 28 down to 10 to 13; "a lamp changed when I flipped" -44 to -42 (lowest cell of her life,
  -55, in the day); "I flipped last" -76 to -73. Neither of the first two has a line in the design; both are watched.
- **Her shadow that cannot read:** -1.149 on the day's counted rooms (13,971 flips against her 3,031; it ran out 84
  times). The scrambled shadow made exactly its flips in 28,263 of 28,263 visits.
- **E5:** the widest gap between her skin cells at any visit of the day was 6; the line is 8.
- **Not read:** her chances at each flip on returns and in changed rooms; why "my switch is on" and "not flipped yet"
  moved so far; 15 of the 21 visits of 4 or more flips over the fewest.
- A picture of her visit 27,824 went to Jaron (drawn by `agents/fable/notes/tessa_press15_picture.py`, checked against
  her record and her body's own account).
- Nothing on her or for her was changed; no owner call. His word ("Let's let Tessa just have a few days") stands. The
  entry: `second/HISTORY.md`, "Her fourteenth day".
""".replace('__NOW__', now))
fits(log)
teamlog = (t.replace('\r\n', '\n').rstrip('\n') + '\n' + log).replace('\n', tnl)

for p, text in (('second/HISTORY.md', history), ('README.md', readme), ('TEAM-LOG.md', teamlog)):
    io.open(p, 'w', encoding='utf-8', newline='').write(text)
print('her fourteenth day is in her history (with two pointers), the README and the team log')
