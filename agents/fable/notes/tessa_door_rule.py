"""Adds "Why her door number dips" to her history, one sentence to the README's twelfth-day paragraph and a team-log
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


entry = clean(io.open(NOTES + 'tessa_door_rule.md', encoding='utf-8').read().replace('__NOW__', now))
assert '__NOW__' not in entry
for line in entry.split('\n'):
    assert line.startswith('|') or line.startswith('## ') or len(line) <= 126, (len(line), line[:60])

h, hnl = read('second/HISTORY.md')
u = h.replace('\r\n', '\n')
assert '## Why her door number dips' not in u and '## Her twelfth day' in u
u = u.rstrip('\n') + '\n' + entry.rstrip('\n') + '\n'
history = clean(u).replace('\n', hnl)

r, rnl = read('README.md')
v = r.replace('\r\n', '\n')
OLD = 'The entry: `second/HISTORY.md`, "Her twelfth day".\n'
NEW = ('**Why her door number dips was read from her own rule and checked against her record:** after a visit she feels '
       'as bad, a door answer of yes that was drawn while other switches held part of the chance takes a share of the bad '
       'visit (a dip), and a door answer of yes that was passed by is turned up (a rise); all 19 rises in her record came '
       'that way, and on her first visits the rule points the way her door number moved in 14 of 14. Nothing is wrong '
       'with her. The entries: `second/HISTORY.md`, "Her twelfth day" and "Why her door number dips".\n')
readme = once(v, OLD, clean(NEW)).replace('\n', rnl)

t, tnl = read('TEAM-LOG.md')
log = clean('''
## Thursday 12/10/2026, __NOW__ (Fable): why her door number dips, from her own rule and her record (read only)
- **Read:** her rule in `second/body/core/body.mjs` (flipStep, choseSized, feel; feelOwn in its notes). At each flip
  every sense line that is on in a hand gains (1 if that hand was drawn, else 0) less the hand's chance; after the visit
  each link moves by rate x feeling x tally x scale. So a bad visit turns down what was drawn against the odds and turns
  up what was passed by.
- **Her record (visits 4,802 to 24,242):** 37 visits moved her door number by half a cell or more, 18 falls and 19
  rises; 36 of the 37 in rooms felt as bad. All 19 rises came in visits where a door answer of yes was passed by. Of
  2,637 rooms felt as bad, it fell by half a cell or more in 17.
- **The check on her first visits** (she touches every thing there, so her answers are the room's own; reader
  `agents/fable/notes/tessa_door_rule_check.py` in AI-Shared, read only): her six senses rebuilt at each flip, one scale
  fitted (16.8); her flip was the most likely one (or tied) in 17,659 of 18,007 flips. Of the visits that moved a
  number by half a cell or more the tally pointed the same way in: door 14 of 14, I flipped last 31 of 31, lamp 219 of
  234, my switch is on 102 of 110, not flipped yet 96 of 108, a lamp changed when I flipped 57 of 82.
- **The dips of 12/7 and 12/8** were two such draws (20,412: the hand with the door answer of yes held 0.83 of the
  chance by the rebuild, was drawn, and the visit was felt as bad). No drift in her record; nothing proposed.
- **Not verified:** the size of each move (the feeling's size and her exact chances were not rebuilt); returns and
  changed rooms (her inside copy at each flip is not in her record).
- Nothing on her or for her was changed; no owner call. The entry: `second/HISTORY.md`, "Why her door number dips".
'''.replace('__NOW__', now))
for line in log.split('\n'):
    assert line.startswith('## ') or len(line) <= 126, (len(line), line[:60])
teamlog = (t.replace('\r\n', '\n').rstrip('\n') + '\n' + log).replace('\n', tnl)

for p, text in (('second/HISTORY.md', history), ('README.md', readme), ('TEAM-LOG.md', teamlog)):
    io.open(p, 'w', encoding='utf-8', newline='').write(text)
print('"Why her door number dips" is in her history, the README and the team log')
