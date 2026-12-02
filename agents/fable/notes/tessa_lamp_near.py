"""Adds the entry of Tuesday 12/1/2026 evening (the watch's line reached) to her history, a README paragraph and a
team-log entry. Run from C:/Users/lilli/Projects/creature-observatory with the clock time as the one argument.
Checks everything first and writes only if every piece fits."""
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


entry = clean(io.open(NOTES + 'tessa_lamp_near.md', encoding='utf-8').read().replace('__NOW__', now))
assert '__NOW__' not in entry
for line in entry.split('\n'):
    assert line.startswith('|') or line.startswith('## ') or len(line) <= 126, (len(line), line[:60])

h, hnl = read('second/HISTORY.md')
u = h.replace('\r\n', '\n')
assert "## The watch's line was reached" not in u
u = u.rstrip('\n') + '\n' + entry.rstrip('\n') + '\n'
history = clean(u).replace('\n', hnl)

r, rnl = read('README.md')
v = r.replace('\r\n', '\n')
ANCHOR = '**Her name is Tessa Tally.** Jaron named her on Friday 11/27/2026, 8:50 AM'
PARA = clean('**Tuesday 12/1/2026, 7:31 PM (her visit 7,856): her lamp number came within 31 of her door number, and her last '
             'rooms are the weakest of her life.** The line of the watch (32, set on Sunday before it was needed) was reached: '
             'her lamp answer number climbed from 62 to 94 through her fourth day while her door number rests at 125 to 127. '
             'Her home\'s chart gives 0.844 for her visits 7,303 to 7,807, its lowest block, and her window\'s line fell from '
             '0.923 to 0.717 between her visits 7,704 and 7,858. She still opens every door: no visit has run out, no fault, no '
             'pause, 12.5 in 100 of her last rooms felt bad to her (the flag line is 40). The lab saw one such stretch in 20 '
             'long lives of an earlier form: about 750 rooms of more flips, and it came back by itself. Nothing on her was '
             'changed and nothing is to be changed (written on Sunday, before it happened). Told the same evening to Claude and '
             'to Jaron. The full entry: `second/HISTORY.md`, "The watch\'s line was reached".\n\n')
assert 'her lamp number came within 31 of her door number' not in v
readme = once(v, ANCHOR, PARA + ANCHOR).replace('\n', rnl)

t, tnl = read('TEAM-LOG.md')
log = clean('''
## Tuesday 12/1/2026, __NOW__ (Fable): the watch's line was reached (lamp number 31 from door number); her weakest rooms so far
- **7:31 PM, her visit 7,856:** her smallest door answer number (125) less her largest lamp answer number (94) is 31; the line
  was 32. Her lamp number climbed from 62 (visit 6,300) to 94 through her fourth day, 12 of it since her visit 7,600.
- **Three more numbers went toward 0 the same day:** "not flipped yet" 25 to 30, now 2 to 4; "a lamp changed when I flipped"
  -35 to -28, now -3 to -1; "my switch is on" -45 to -43, now -29 to -26.
- **How she is doing:** her chart's block over visits 7,303 to 7,807 is 0.844, the lowest of her life. Her window's line (last
  50 counted rooms) fell from 0.923 at visit 7,704 to 0.717 at visit 7,858. No visit ran out; no fault, pause, rest or skip;
  12.5 bad in 100 of her last 200 rooms. Most of the fall sits in visits 7,705 to 7,808, which her window does not list.
- **The lab:** one such stretch in 20 long lives of an earlier form (lamp number within 5 to 12 of the door number, about 750
  rooms of more flips, back by itself). Hers are 31 apart. This may be the start of one in her own form, or it may turn back.
- **Done:** nothing on her, no owner call. The watch runs again with a line of 20 (a setting of Fable's helper). Tonight's read
  after the 12:10 AM export gives every visit. E5: the gap between her skin cells was 8 at her fine record of visit 6,400 (on
  the line); whether it was 9 in between is read tonight. The full entry: `second/HISTORY.md`, "The watch's line was reached".
'''.replace('__NOW__', now))
teamlog = (t.replace('\r\n', '\n').rstrip('\n') + '\n' + log).replace('\n', tnl)

for p, text in (('second/HISTORY.md', history), ('README.md', readme), ('TEAM-LOG.md', teamlog)):
    io.open(p, 'w', encoding='utf-8', newline='').write(text)
print('the entry is in her history, the README and the team log')
