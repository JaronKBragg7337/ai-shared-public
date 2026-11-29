"""Adds the flag-fix entry to her history, a README line and a team-log entry; fixes two stale comments/notes.
Run from C:/Users/lilli/Projects/creature-observatory with the clock time as the one argument, e.g. "3:40 PM"."""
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


entry = io.open(NOTES + 'tessa_flag_fix.md', encoding='utf-8').read().replace('__NOW__', now)
assert '\u2014' not in entry and '\u2013' not in entry


def history(u):
    assert "Her home's first change since her birth" not in u
    return u.rstrip('\n') + '\n' + entry.rstrip('\n') + '\n'


rw('second/HISTORY.md', history)

OLD = ('Two warts found on her window (that flag repeats every 100 rooms; a sentence says her shadows are not running) are NOT '
       'changed: they wait for Jaron\'s word, since his word of Friday 9:29 PM is "Let\'s let Tessa just have a few days" (only '
       'watching). The full entry: `second/HISTORY.md`, "Her first night and her first 1,400 rooms".')
NEW = ('Two warts found on her window (that flag repeated every 100 rooms; a sentence said her shadows were not running) were '
       'left alone until Jaron said yes. The full entry: `second/HISTORY.md`, "Her first night and her first 1,400 rooms".\n\n'
       '**Her home\'s first change since her birth (Saturday 11/28/2026, 3:27 PM), after Jaron\'s yes ("Yes for fable for '
       'Tessa.", 3:05 PM through Claude).** Only her home\'s code: the flag near the top is raised once and closes by itself; '
       'the team can leave a note on a flag (`node second/msi/looked.mjs ...`; kept beside her, never in her), which her window '
       'then draws as a calm line; the shadows sentence is true again. Read first by a second, independent reader; tried first '
       'on a practice life on the check Worker that lived across the same deploy (2,000 of 2,000 visits the same); a full '
       'export of her at visit 1,515 right before. After it she went on on time, and her replay, run by hand, lived visits 285 '
       'to 1,522 again across the deploy: every mark the same. Her body, her state and her record were not touched. '
       'The full entry: `second/HISTORY.md`, "Her home\'s first change since her birth".')


def readme(u):
    return once(u, OLD, NEW)


rw('README.md', readme)

log = ('''
## Saturday 11/28/2026, %s (Fable): her home's first change since her birth (her flags), on Jaron's yes
- **Jaron, 3:05 PM, through Claude: "Yes for fable for Tessa."** (Asked at 2:25 PM, since his word of Friday was only watching.)
- **Changed (commit 5528f6a), her home's code only:** the flag near the top is raised once and closes by itself when every number is
  6 or more back from the line; a new owner-only call `/owner/looked` keeps the team's note on an open flag beside her (meta), and
  her window draws that flag as a calm line; the shadows sentence on her window is true again. `second/msi/looked.mjs` makes the
  call (the owner key goes only to her home, over https).
- **Before it reached her:** test 11 (35 checks; it failed on the old code where the fault was); all 12 tests pass; a second,
  independent reader (Opus, given the code and not my view) said safe to deploy and its findings were fixed; on the check Worker a
  practice life lived 1,000 rooms on the old code and 1,000 on the new: 2,000 of 2,000 the same as Node (run mx0upjyj, 9 of 9).
- **Her:** full export at visit 1,515 (3:26:42 PM); deployed 3:27:43 PM after her visit 1,517, 5 seconds, version d0a3b1cd (the one
  before: 93339306); visits 1,518 to 1,522 on time, no fault; her replay by hand at 3:31:32 PM lived visits 285 to 1,522 again,
  across the deploy: every mark the same; her window clean as an iPhone sees it.
- **Not tried:** the rollback. **Not carried by an export:** the team's notes (each is written in her history too).
- **How a change reaches her home from now on:** the steps of this entry, in this order (second reader, the check Worker with a
  life that lives across the deploy via `second/test/remote-deploy-check.mjs`, an export, the deploy right after a wake, her
  replay by hand, a dated entry in her history).
''' % now)
rw('TEAM-LOG.md', lambda u: u.rstrip('\n') + '\n' + log)

rw('second/wrangler.jsonc', lambda u: once(u, 'never written here). No vars, no routes to anything else, no other bindings. NOT deployed yet.',
                                           'never written here). No vars, no routes to anything else, no other bindings. She lives here since Friday 11/27/2026.'))
more = '''
## 6. The team's note on one of her flags (since Saturday 11/28/2026)
When her window shows a flag ("the team is looking"), the team looks the same day, writes what it found in
`second/HISTORY.md`, and leaves a note on the flag, which her window then draws as a calm line:

    node second/msi/looked.mjs --what near-top --at-visit <the visit it was raised at> --note "<what the team found>"

The flag's kind and visit are in her window's `/window/flags`. The note is kept beside her (meta), never in her. The owner
key from the key store goes only to her home, over https.

## 7. A change to her home while she lives
In this order, as on Saturday 11/28/2026 (her history has that entry):
1. Tests: `node second/test/all.mjs`, with a test that fails on the old code where the fault is.
2. A second reader who is given the code and not the author's view of it.
3. Commit and push. Nothing that is not a pushed commit is deployed.
4. The check Worker, with a life that lives across the deploy:
   `node second/test/remote-deploy-check.mjs --url <check Worker> --phase before`, then
   `python second/deploy/wrangler-with-key.py deploy --config wrangler.check.jsonc`, then `--phase after --run <run>`.
5. A full export of her: `schtasks /Run /TN "HB Second Export"`, and read `status.json`.
6. The deploy, right after one of her wakes: `python second/deploy/wrangler-with-key.py deploy`. Note the version it
   prints and the one before it (`... deployments list`).
7. From outside: her visits go on about every 43 seconds, no fault, not paused. Then her replay by hand
   (`schtasks /Run /TN "HB Second Replay"`): every mark the same, across the deploy.
8. Her window as an iPhone sees it (`python second/test/window-shots.py <her address>/ alive <folder>`).
9. A dated entry in `second/HISTORY.md`.
Her body (`second/body/`) is never part of such a change.
'''
rw('second/msi/register.md', lambda u: u.rstrip('\\n') + '\\n' + more)
print('the flag fix is in her history, the README, the team log and the MSI notes')
