"""Adds "Her first 2,000 rooms" to her history, a README paragraph and a team-log entry; removes one stray line in the MSI notes.
Run from C:/Users/lilli/Projects/creature-observatory with the clock time as the one argument, e.g. "1:05 AM"."""
import io, sys
now = sys.argv[1]
NOTES = 'C:/Users/lilli/AI-Shared/agents/fable/notes/'
BS = chr(92)   # one backslash, spelled out so no escape can go wrong


def rw(p, f):
    t = io.open(p, encoding='utf-8', newline='').read()
    nl = '\r\n' if '\r\n' in t else '\n'
    u = t.replace('\r\n', '\n')
    u2 = f(u)
    assert u2 != u, p
    io.open(p, 'w', encoding='utf-8', newline='').write(u2.replace('\n', nl))


def once(u, old, new):
    assert u.count(old) == 1, (u.count(old), old[:70])
    return u.replace(old, new)


entry = io.open(NOTES + 'tessa_first_2000.md', encoding='utf-8').read().replace('__NOW__', now)
assert '\u2014' not in entry and '\u2013' not in entry and '__NOW__' not in entry


def history(u):
    assert '## Her first 2,000 rooms' not in u
    return u.rstrip('\n') + '\n' + entry.rstrip('\n') + '\n'


rw('second/HISTORY.md', history)

ANCHOR = '**Her name is Tessa Tally.** Jaron named her on Friday 11/27/2026, 8:50 AM'
PARA = ('**Her first 2,000 rooms (her first day, to Saturday 11/28/2026, 9:15 PM).** Her second night\'s three checks passed '
        '(Sunday 11/29: export at visit 2,242, shadows over 2,000 rooms, replay of 762 visits with every mark the same; every '
        'visit of her life to 2,284 has now been lived again with the same marks). Over her first day she came 0.890 of the way '
        'from a careful searcher who cannot read to the fewest flips possible (399 counted rooms): 0.889 over her rooms 101 to '
        '300 (0.6 or more was expected) and 0.888 over her rooms 1,001 to 2,000 (0.85 or more was expected). On the same rooms '
        'her shadow that cannot read is at -0.166 and gets worse as it lives; it ran out in 59 visits, she in none. Back in a '
        'room that was as she left it she touched 2.12 things, against 7.06 on a first visit. Her 18 skin cells stayed within 6 '
        'sixteenths of each other (the line is 8). No fault, no flag, no skipped room. One expectation cannot be read with what '
        'is built: "level with our best script" needs a script that walks her rooms. Her record keeps every room, so it can be '
        'read later for every day; that shadow is a new build for her and waits for Jaron\'s word. The full entry: '
        '`second/HISTORY.md`, "Her first 2,000 rooms".\n\n')


def readme(u):
    assert 'Her first 2,000 rooms (her first day' not in u
    return once(u, ANCHOR, PARA + ANCHOR)


rw('README.md', readme)

log = ('''
## Sunday 11/29/2026, %s (Fable): her first 2,000 rooms read; only watching
- **Her second night: all three checks passed.** Export 12:10 AM (visit 2,242, mark 2346494690 checked), shadows 12:25 AM (visits
  264 to 2,263), replay 12:40 AM (visits 1,523 to 2,284 lived again, every mark the same). At 12:46 AM: visit 2,293, no fault, no
  flag, not paused, no rest, no skipped room.
- **Her first day against design section 8:** rooms 101 to 300: 0.889 (0.6 or more expected); rooms 1,001 to 2,000: 0.888 (0.85 or
  more expected); the whole day 0.890 on 399 counted rooms. Her no-reading shadow on the same rooms: -0.166 (0.201, 0.265, -0.279,
  -0.748 by 500 visits; it ran out 59 times, she never). Scrambled shadow = no-reading shadow in 2,263 of 2,263 visits. Widest gap
  between her skin cells: 6 (the line is 8). Returns: 2.12 touches against 7.06 on first visits.
- **E3 cannot be read with what is built** (no script walks her rooms). My miss in the design: the line was put on record and the
  shadow that reads it was not built. Her record keeps every room, so nothing is lost. A script shadow is a new build for her: not
  started; it waits for Jaron's word.
- **Seen, not acted on:** rooms that changed while she was away cost her most (0.46 flips over the fewest a visit, against 0.24 on
  first visits and 0.20 in rooms that were the same); her hardest visit was 1,287 (24 flips where 2 were enough, in a room changed
  for the second time); her lamp number swings (30, 10, 36). Her door answer number is at 107 of 127 at visit 2,200; the flag line
  is 115.
- **Fixed, docs only:** a stray line of two characters in `second/msi/register.md`, left by my script on Saturday.
- **Where the numbers come from:** `python agents/fable/helpers/tessa_look.py` (AI-Shared), which reads only what her tasks saved.
  The full entry: `second/HISTORY.md`, "Her first 2,000 rooms".
''' % now)
rw('TEAM-LOG.md', lambda u: u.rstrip('\n') + '\n' + log)

STRAY = '\n' + BS + 'n\n## 6. The team'


def register(u):
    return once(u, STRAY, '\n\n## 6. The team')


rw('second/msi/register.md', register)
print('her first 2,000 rooms are in her history, the README and the team log; the stray line is gone')
