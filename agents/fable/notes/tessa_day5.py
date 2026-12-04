"""Adds "Her fifth day" to her history (with one short pointer at the fourth day's entry), a README paragraph and a
team-log entry. Run from C:/Users/lilli/Projects/creature-observatory with the clock time as the one argument. Checks
everything first and writes only if every piece fits."""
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


entry = clean(io.open(NOTES + 'tessa_day5.md', encoding='utf-8').read().replace('__NOW__', now))
assert '__NOW__' not in entry
for line in entry.split('\n'):
    assert line.startswith('|') or line.startswith('## ') or len(line) <= 126, (len(line), line[:60])

h, hnl = read('second/HISTORY.md')
u = h.replace('\r\n', '\n')
assert '## Her fifth day' not in u
B = 'and "not flipped yet" is still weaker (10 to 12 against 25 to 30).'
u = once(u, B, B + '\n[It came again on Wednesday 12/2/2026, and the reading was then walked flip by flip for two visits. See "Her fifth day".]')
u = u.rstrip('\n') + '\n' + entry.rstrip('\n') + '\n'
history = clean(u).replace('\n', hnl)

r, rnl = read('README.md')
v = r.replace('\r\n', '\n')
ANCHOR = '**Her name is Tessa Tally.** Jaron named her on Friday 11/27/2026, 8:50 AM'
PARA = clean('**Her fifth day (rooms 8,001 to 10,000, to Wednesday 12/2/2026, 9:15 PM): 0.866, and 0.890 without one visit, '
             'the longest of her life.** Her sixth night\'s three checks passed (Thursday 12/3: export at visit 10,242, '
             'shadows over 2,000 rooms, replay of 2,000 visits with every mark the same; every visit of her life to 10,284 '
             'has been lived again). E4 ("no day below 0.75") holds for the third day. What Tuesday\'s entry said may come '
             'again came again on Wednesday afternoon: her lamp number climbed back to 81 in two and a half hours, in rooms '
             'she felt as bad, and "not flipped yet" fell to 0. In that state came her visit 9,648 (Wednesday 5:01 PM): 46 '
             'flips where 2 were enough. **Walked flip by flip through its room** (new helper `tessa_room_walk.mjs`, read '
             'only): at 45 of her 46 flips no single flip could open the door, the lamps answered only for switches 2, 3 '
             'and 4, and she went round those three until she tried switches 1 and 5, which were the two the door needed. '
             'Tuesday\'s longest visit (7,716) was the same thing. Only three visits of her life are such loops, and all '
             'three came with "not flipped yet" near 0. **The turn was one room again:** at her visit 9,959 (Wednesday 8:45 '
             'PM) five of her numbers moved back in one visit (her lamp number by 8). Nobody touched her. Since then: 0.899 '
             'on 54 counted rooms; at 12:48 AM the two numbers are 73 apart, the farthest since her first day. Her window\'s '
             'line fell to 0.673 that evening, its lowest since her first 300 visits, for exactly as long as that one visit '
             'stayed inside it. The distance the watch reads did not warn of this stretch (46 apart at the closest). The gap '
             'between her skin cells reached 8 again, on the design\'s line, and never 9. Nothing in her was changed. The '
             'full entry: `second/HISTORY.md`, "Her fifth day".\n\n')
assert 'Her fifth day (rooms 8,001 to 10,000' not in v
readme = once(v, ANCHOR, PARA + ANCHOR).replace('\n', rnl)

t, tnl = read('TEAM-LOG.md')
log = clean('''
## Thursday 12/3/2026, __NOW__ (Fable): her fifth day read (0.866; 0.890 without one visit); her longest visit walked flip by flip; the stretch came again and turned back by itself
- **Her sixth night's checks passed:** export at visit 10,242 (mark checked), shadows over visits 8,264 to 10,263, replay of
  visits 8,285 to 10,284 with every mark the same. At 12:48 AM she was at visit 10,295: no fault, not paused, no rest, no
  skipped room.
- **Her fifth day (rooms 8,001 to 10,000): 0.866** on 330 counted rooms, 0.890 without visit 9,648. E4 holds, 3 of 23. At the
  fewest in 1,778 of 2,000 visits, none ran out, 11.8 bad in 100 (the fewest of any day). Her shadow that cannot read: -0.154.
- **The stretch came again** (`tessa_trace.mjs`, 10,242 visits, every mark the same): Wednesday 2:40 PM to 5:12 PM her lamp
  number climbed from 57 to 63 back to 77 to 81, in rooms she felt as bad; "not flipped yet" fell to -3 to 0.
- **Her longest visit, 9,648 (Wednesday 5:01 PM): 46 flips where 2 were enough**, room 5,768, 5 switches. Walked flip by flip
  with the Verifier's truth table (new read-only helper `agents/fable/helpers/tessa_room_walk.mjs` in AI-Shared): at 45 of 46
  flips no door answer was yes; the lamps answered only for switches 2, 3 and 4; 40 of her flips were on a switch with a
  lamp answer of yes; 37 were made at a setting she had already stood at. Then switch 1, then switch 5: the two the door
  needed. Visit 7,716 (Tuesday, 30 flips) was the same thing, with the same switches.
- **Loops are rare:** of the 17 visits of her record with 10 or more flips only three have most flips at a setting already
  stood at (7,716, 8,077, 9,648), and all three came with "not flipped yet" near 0.
- **The turn was one room:** visit 9,959 (Wednesday 8:45 PM), 9 flips where 3 were enough. In that one visit her lamp number
  fell by 8 (to 67 to 70), "I flipped last" by 7 (to -78, the lowest of her life), "a lamp changed when I flipped" by 8, and
  "not flipped yet" rose by 8. Nobody touched her. Since then 0.899 on 54 counted rooms; 73 apart at 12:48 AM.
- **Her window's line** fell to 0.673 (visit 9,851), the lowest after her first 300 visits, and stood under 0.80 for exactly the
  50 counted rooms visit 9,648 stayed inside it. One room, as on Tuesday.
- **The watch's lamp line did not warn of this stretch** (never closer than 46 from Tuesday's turn on). It runs on at 20.
- **E5:** the widest gap between her skin cells at any visit was 8 again (lamp answer, 15 visits, 9,383 to 9,397), never 9.
- **Not read:** what she sensed and weighed at each flip (only what the room answered), and what she senses in a room she
  returns to without touching (visit 8,077: 16 of 22 flips had a door answer of yes in the room's table).
- Nothing on her or for her was changed; no owner call. His word ("Let's let Tessa just have a few days") stands. The full
  entry: `second/HISTORY.md`, "Her fifth day".
'''.replace('__NOW__', now))
teamlog = (t.replace('\r\n', '\n').rstrip('\n') + '\n' + log).replace('\n', tnl)

for p, text in (('second/HISTORY.md', history), ('README.md', readme), ('TEAM-LOG.md', teamlog)):
    io.open(p, 'w', encoding='utf-8', newline='').write(text)
print('her fifth day is in her history (with one pointer), the README and the team log')
