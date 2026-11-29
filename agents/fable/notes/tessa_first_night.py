"""Adds Tessa's first-night entry to her history, fixes one stale README sentence, adds a README status line and a team-log
entry. Run from C:/Users/lilli/Projects/creature-observatory with the clock time as the one argument, e.g. "2:25 PM"."""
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

entry = io.open(NOTES + 'tessa_first_night.md', encoding='utf-8').read().replace('__NOW__', now)
assert '\u2014' not in entry and '\u2013' not in entry
def history(u):
    assert 'Her first night and her first 1,400 rooms' not in u
    return u.rstrip('\n') + '\n' + entry.rstrip('\n') + '\n'
rw('second/HISTORY.md', history)

STALE = (' Her birth is set for Friday 11/27/2026, 8:00 PM. Her home is on Cloudflare with no birth; her window: '
         'https://creature-second.acsassociation7337.workers.dev (private; only people with the link).')
FIRST = ('**Her first night (Saturday 11/28/2026): all three checks passed.** Export 12:10 AM (visit 242, mark checked), shadows '
         '12:25 AM (263 rooms), replay 12:40 AM (284 visits lived again, every mark the same). At 2:11 PM she stood at visit 1,411: '
         'no fault, no flag, no visit that ran out. She needed 504 flips where her shadow that cannot read needed 1,074, and she '
         'comes about 0.85 to 0.9 of the way from a careful searcher to the fewest flips. One guess of mine was wrong in her '
         'favour (she did not start below 0). Her door answer number is at 101 of 127 and climbing, as the lab\'s long lives did; '
         'her window will likely raise its "close to the most a cell can hold" flag in the coming days. Two warts found on her '
         'window (that flag repeats every 100 rooms; a sentence says her shadows are not running) are NOT changed: they wait for '
         'Jaron\'s word, since his word of Friday 9:29 PM is "Let\'s let Tessa just have a few days" (only watching). The full '
         'entry: `second/HISTORY.md`, "Her first night and her first 1,400 rooms".')
def readme(u):
    u = once(u, STALE, '')
    mark = '\n\n**Her name is Tessa Tally.** Jaron named her on Friday 11/27/2026, 8:50 AM'
    return once(u, mark, '\n\n' + FIRST + mark)
rw('README.md', readme)

log = ('''
## Saturday 11/28/2026, %s (Fable): Tessa's first night passed; her first 1,400 rooms read against the design
- **Only watching.** Jaron, Friday 11/27, 9:29 PM (through Claude): "not yet. Let's let Tessa just have a few days." Nothing on
  her or for her was changed today.
- **Her first night:** export 12:10 AM (visit 242, mark checked), shadows 12:25 AM (263 rooms), replay 12:40 AM (284 visits lived
  again, every mark the same). All three tasks on time, exit 0.
- **At 2:11 PM:** visit 1,411, no fault, no flag, no visit that ran out, nothing set aside. Her window opens clean as an iPhone
  sees it (WebKit, 375 wide).
- **Against design section 8:** ahead of her no-reading shadow (504 flips against 1,074 in 263 visits); the scrambled shadow makes
  exactly the no-reading shadow's flips (263 of 263); 0.890 on counted rooms over visits 101 to 242; her cells within 6 sixteenths
  of each other (the line is 8); 2.48 touches on a return against 7.14 on a first visit. One guess was wrong in her favour: she
  did not start below 0 (0.18, then 0.46). Open until her record holds 2,000 rooms: rooms 1,001 to 2,000.
- **Coming:** her door answer number is at 101 of 127 and climbing, as in the lab's long lives; the flag at 115 is likely in
  the coming days. It means "look", not harm.
- **Found on her window, NOT changed (both need a deploy of her home, so they wait for Jaron's word):** the near-top flag is
  raised again at every 100th visit and never closes (`second/src/life.mjs`, `_fine`); the page says her shadows "are not running
  yet" (`second/src/page.mjs`).
- The full entry is in `second/HISTORY.md`. The README had a sentence left from before her birth ("Her birth is set for ...");
  removed.
''' % now)
rw('TEAM-LOG.md', lambda u: u.rstrip('\n') + '\n' + log)
print('her first night is in her history, the README and the team log')
