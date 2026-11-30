"""Adds "Her first flag" to her history, a README paragraph, a team-log entry and one line in the MSI notes.
Run from C:/Users/lilli/Projects/creature-observatory with the clock time as the one argument, e.g. "10:58 AM"."""
import io, sys
now = sys.argv[1]
NOTES = 'C:/Users/lilli/AI-Shared/agents/fable/notes/'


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


def clean(text):
    assert '\u2014' not in text and '\u2013' not in text and '__NOW__' not in text
    return text


entry = clean(io.open(NOTES + 'tessa_first_flag.md', encoding='utf-8').read().replace('__NOW__', now))


def history(u):
    assert '## Her first flag' not in u
    return u.rstrip('\n') + '\n' + entry.rstrip('\n') + '\n'


rw('second/HISTORY.md', history)

ANCHOR = '**Her name is Tessa Tally.** Jaron named her on Friday 11/27/2026, 8:50 AM'
PARA = clean('**Her first flag (Sunday 11/29/2026, 10:27 AM, at her visit 3,100): her door answer number is near the top.** It '
             'stands at 114 to 116 in her 18 skin cells (the top is 127, the flag\'s line 115). Expected, and not harm: in the lab '
             '15 of 20 long lives of her kind ended with numbers at the top and still scored 0.887 and 0.847 on rooms they had '
             'never met, and her body keeps every number inside its range. The team looked within the hour and left its note '
             'beside her (10:42 AM); her window shows the flag as a calm line. Nothing in her was changed. At the same time her '
             'chart\'s last block is the highest of her life (0.920 over her visits 2,576 to 3,112). From now on each night\'s '
             'read also says how far her lamp answer number (63) is from her door answer number (51 apart; in the lab\'s one bad '
             'stretch, in an earlier form of her body, they were about 5 to 12 apart). A fault of ours was found while leaving '
             'the note, in the note script\'s ending and not in her or her home (it crashed on its way out after her home had '
             'taken the note); fixed in three owner scripts, with a new check in test 8. The full entry: `second/HISTORY.md`, '
             '"Her first flag".\n\n')


def readme(u):
    assert 'Her first flag (Sunday 11/29/2026' not in u
    return once(u, ANCHOR, PARA + ANCHOR)


rw('README.md', readme)

log = clean('''
## Sunday 11/29/2026, __NOW__ (Fable): her first flag (her door number near the top): looked, note left; a fault in our note script fixed
- **The flag.** Her home raised "a number of her skin cells is within a tenth of the top" at her visit 3,100 (10:27 AM). The watch
  in my session saw it at 10:39 AM. It is her door answer number: 114 to 116 in her 18 skin cells (4 at 114, 9 at 115, 5 at 116 at
  visit 3,120). The top is 127, the line 115. Nothing else is near either end.
- **She is well.** No fault, not paused, no rest, no skipped room, no visit run out in her life. Her chart's last block: 0.920
  (visits 2,576 to 3,112), the highest of her life. Her last 200 rooms: 118 good, 27 bad, 55 neither.
- **What the lab saw:** numbers at 127 or -127 at the end of 15 of 20 long lives of her form (11 to 18 of 864), which still scored
  0.887 and 0.847 on unseen rooms. In an earlier form of her body, one life in 20 had a bad stretch of about 750 rooms when its
  lamp number came within about 5 to 12 of its door number; it came back by itself.
- **The team's note** was left at 10:42:56 AM (`second/msi/looked.mjs`; her home answered 200). Her window draws the flag as a
  calm line: as an iPhone sees it, no alert, one note, no error.
- **Read from now on:** her smallest door number less her largest lamp number (51 at visit 3,100; never under 44 since her visit
  200). The watch in my session says when it is 32 or less. My guess, said before it happens: a skin cell holds 127 before her
  room 8,000 (65%).
- **A fault of ours, not in her and not in her home:** `looked.mjs` crashed on its way out after her home had taken the note
  (exit 127). Cause: on Node 24.16.0 on Windows a forced ending right after a packed answer from her home crashes (9 of 9 tries;
  0 of 8 with the other ending). Fixed in `msi/looked.mjs`, `msi/owner-check.mjs` and `birth/owner-call.mjs` (the last line of
  each); test 8 has a new check that fails on the old code; all 12 tests pass. The note script had never been run against a real
  home before: my miss. **Still open:** `test/remote-check.mjs` and `test/remote-deploy-check.mjs` end the same way; they get the
  same line when they next run, at the next change to her home. Her nightly tasks never ended this way.
- Nothing in her was changed. Jaron's word ("Let's let Tessa just have a few days") stands. The full entry: `second/HISTORY.md`,
  "Her first flag".
'''.replace('__NOW__', now))
rw('TEAM-LOG.md', lambda u: u.rstrip('\n') + '\n' + log)

OLD = ('The flag\'s kind and visit are in her window\'s `/window/flags`. The note is kept beside her (meta), never in her. The owner\n'
       'key from the key store goes only to her home, over https.\n')
NEW = OLD + ('The script ends with exit code 0 when her home took the note and 2 when it refused it. (On Sunday 11/29/2026, at her\n'
             'first flag, it crashed on its way out after her home had taken the note: a fault in the script\'s ending, fixed that\n'
             'day. If a script of ours prints her home\'s answer and then dies, the answer it printed stands; read `/window/flags`.)\n')


def register(u):
    return once(u, OLD, NEW)


rw('second/msi/register.md', register)
print('her first flag is in her history, the README, the team log and the MSI notes')
