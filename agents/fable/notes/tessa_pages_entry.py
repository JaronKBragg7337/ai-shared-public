"""Adds "Which page was out of date in her copy" (Thursday's room change by change, and the count over her record) to her
history (with one short pointer at the line of "Her thirteenth day" it answers), a README paragraph and a team-log entry.
Run from C:/Users/lilli/Projects/creature-observatory with the clock time as the one argument. Checks everything first and
writes only if every piece fits."""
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


entry = clean(io.open(NOTES + 'tessa_pages_entry.md', encoding='utf-8').read().replace('__NOW__', now))
assert '__NOW__' not in entry
fits(entry)

h, hnl = read('second/HISTORY.md')
u = h.replace('\r\n', '\n')
assert '## Which page was out of date in her copy' not in u
B1 = ("- Which page of room 15,298 was out of date in her copy (the door's, read at 2:57 PM and not again, or a lamp's): the\n"
      "  room's pages, version by version, were not compared with hers.")
P1 = "  [Read Friday evening: the door's, from the room's first change on. See \"Which page was out of date in her copy\".]"
fits(P1)
u = once(u, B1, B1 + '\n' + P1)
u = u.rstrip('\n') + '\n' + entry.rstrip('\n') + '\n'
history = clean(u).replace('\n', hnl)

r, rnl = read('README.md')
v = r.replace('\r\n', '\n')
ANCHOR = '**Her name is Tessa Tally.** Jaron named her on Friday 11/27/2026, 8:50 AM'
PARA = clean("""**Which page was out of date in her copy (read Friday 12/11/2026, evening; read only).** A second helper (`agents/fable/helpers/tessa_pages.mjs` in AI-Shared) lives her record again and sets the pages her inside copy of a room is built from beside the room's own pages. **In Thursday's loop it was the door's own page:** the first change to that room was to the door's page, she kept the page of her first visit, and she came in with it at all 17 later visits to that room, the longest such run in her record. **Over her record it is the door's page and a lamp's page about equally:** of her 595 misses in changed rooms where one flip was enough, only the door's page was out of date at her first flip in 275, only a lamp's in 275, both in 42. Before her first flip no change can show (with every switch off, every lamp is off and the door is shut whatever the wires say). **She reads a thing again only when what she sees of it differs from her copy:** a lamp that looks different, or a door that stays shut where her copy said it opens (384 times in her record). A door that opens where her copy said shut ends the visit, and then nothing is read again, neither the door nor a lamp (886 visits; the door's page was out of date in 589 of them, only a lamp's in 297). Written as found: nothing is proposed, and nothing in her was changed. The entry: `second/HISTORY.md`, "Which page was out of date in her copy".

""")
assert 'Which page was out of date in her copy (read Friday' not in v
readme = once(v, ANCHOR, PARA + ANCHOR).replace('\n', rnl)

t, tnl = read('TEAM-LOG.md')
log = clean("""
## Friday 12/11/2026, __NOW__ (Fable): which page was out of date in her copy: the door's in Thursday's loop; over her record the door's and a lamp's about equally (read only)
- **A second read-only helper (`agents/fable/helpers/tessa_pages.mjs` in AI-Shared)** lives her saved record again as
  `tessa_say.mjs` does (26,242 of 26,242 marks the same) and, before each step, reads the pages her inside copy of the
  room is built from (with `_order`, `_view` and `_copy`, the readers her own what-if uses) and sets them beside the
  room's own. At every flip its working-out is checked against her body's own door answers and against the Verifier.
- **Thursday's room 15,298:** ten changes in 82 minutes, the first to the door's page (its mark from 2 to 1), nine to
  lamp pages. She kept the door page of her first visit (2:57 PM) and came in with it at all 17 later visits, to
  4:19 PM: the longest such run in her record. In the loop, from her third flip on, only the door's page was out of
  date; with that page fresh alone (my what-if, not hers) her copy gives the true door answers at each of those flips.
- **Over her record (10,501 visits to rooms she returned to or that were changed):** each visit to a changed room
  followed one change, to the door's page in 2,099 of 4,657 and to a lamp's in 2,558. Of her 595 misses in changed
  rooms where one flip was enough: only the door's page out of date at her first flip in 275, only a lamp's in 275,
  both in 42, none in 3.
- **No page she came in holding out of date was fresh by her first flip (0 of 10,501):** with every switch off nothing
  she sees can differ from her copy. A changed thing's page is fresh there only where she no longer held the old one.
- **She read the door again at 384 visits,** each a door that stayed shut where her copy said it opens. At the 886
  visits where the door opened at a flip her copy did not name, nothing was read after that flip; the door's page was
  out of date at that flip in 589 of them, only a lamp's in 297.
- **Her watch:** this session's own process was started again at 7:08 PM Friday (not her, and the MSI did not
  restart), which ended her watch and the mail listener. She was looked at live at 7:09 PM (visit 27,825, no fault,
  never paused, nothing to look at) and both were started again at 7:10 PM, to run until Saturday 12:45 AM.
- Nothing on her or for her was changed; no owner call. Nothing is proposed. The entry: `second/HISTORY.md`, "Which
  page was out of date in her copy".
""".replace('__NOW__', now))
fits(log)
teamlog = (t.replace('\r\n', '\n').rstrip('\n') + '\n' + log).replace('\n', tnl)

for p, text in (('second/HISTORY.md', history), ('README.md', readme), ('TEAM-LOG.md', teamlog)):
    io.open(p, 'w', encoding='utf-8', newline='').write(text)
print('the entry is in her history (with one pointer), the README and the team log')
