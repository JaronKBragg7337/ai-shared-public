"""Compact the memory index: merge related memories, word for word, into topic files. Nothing is dropped.

    python mem_compact.py            (dry run: prints the plan, changes nothing)
    python mem_compact.py --apply    (backs up the whole folder first, then merges)

Each old memory becomes one section of its topic file: its old title, its old index hook, its old description and its
body, unchanged. [[links]] to an old name are pointed at the topic file. The backup is a full copy of the folder, kept
beside it (not in a git repo: the memories are private).
"""
import io, os, re, shutil, sys

M = r'C:\Users\lilli\.claude\projects\C--Users-lilli-AI-Shared\memory'
BACKUP = r'C:\Users\lilli\.claude\projects\C--Users-lilli-AI-Shared\memory-backup-2026-11-28-before-compact'
APPLY = '--apply' in sys.argv

GROUPS = [
    dict(slug='sapling-rules', type='feedback', title='Sapling rules',
         hook='Kimi trains, Claude orchestrates; NO Claude/OpenAI text in training; general first; stop = sleep; plain exam names',
         description='Rules for the Sapling (his own AI): who does the work, what never goes into training, how exams are reported',
         members=['sapling-claude-leads-as-teacher', 'sapling-no-ai-words-in-training', 'sapling-sleep-wakes-itself', 'sapling-jobs-kimi-only',
                  'sapling-exam-plain-names', 'sapling-general-first']),
    dict(slug='chatgpt-notes', type='reference', title='ChatGPT notes',
         hook='soft on itself/OpenAI/US; stuck replies, old models; he protects his (private); never ask Vex what Jaron wants',
         description='What to know about ChatGPT in this team: its blind spot, its chat reliability, how Jaron treats his, and that it is not the source of his intent',
         members=['chatgpt-self-blind-spot', 'chatgpt-chat-reliability', 'jaron-protects-his-chatgpt', 'chatgpt-not-source-of-intent']),
    dict(slug='models-and-routing', type='reference', title='Models + job routing',
         hook='tools/route.py by role + usage; Luna chores, Sol builds, Astra tests; engine writers; PIN the model',
         description='Which models exist, which I can call, how jobs are routed to other AIs, which models may write for the engine, and pinning the model in jobs',
         members=['codex-models-luna-astra', 'models-i-can-call', 'route-jobs-to-other-ais', 'engine-writer-models', 'pin-models-in-jobs']),
    dict(slug='worlds-rules', type='feedback', title='Worlds rules',
         hook="only the Classics' class is a world; never mention /worlds-lab/; players walk (thumbstick/WASD), not tap",
         description='Rules for the game worlds: what counts as a world, the dropped Worlds Lab, and walking instead of tapping',
         members=['worlds-are-not-pages', 'worlds-lab-dropped', 'worlds-walk-not-tap']),
    dict(slug='session-upkeep', type='reference', title='Session upkeep',
         hook='after compaction RE-ARM mailbox_wait.py --to fable; timers; heavy builds after a reset; ring is not the meter',
         description='Keeping a long session healthy: the mailbox waiter, timers, usage rhythm, the context ring, and the backup when a chat drops',
         members=['mailbox-waiter-always-armed', 'session-timers', 'usage-rhythm', 'context-ring-is-not-the-meter', 'backup-session-reconnect']),
    dict(slug='msi-machine-notes', type='project', title='MSI machine notes',
         hook='bad core fixed by 4.6 GHz cap; child programs run windowless; live check = fingerprints + screenshot',
         description='Facts about the MSI as a machine: the bad core and its fix, running jobs with no console window, and checking an artifact live from it',
         members=['msi-bad-core-10-11', 'msi-no-window-for-child-programs', 'artifact-live-check-on-msi']),
    dict(slug='trading-notes', type='project', title='Trading + market notes',
         hook="polymarket.us (system DOWN); manual trades aren't evidence; stale money; X Money loop; market talk ok",
         description='Trading and market notes: the Polymarket account, what his manual trades do and do not show, his view of risk, the X Money loop and test, market talk, and X boosts',
         members=['polymarket-us-not-com', 'x-boost-no-trading', 'jaron-manual-trades-are-not-evidence', 'jaron-stale-money-and-risk', 'x-money-initiative-test',
                  'money-loop-x-money', 'market-talk-welcome']),
    dict(slug='money-and-accounts', type='feedback', title='Money + accounts',
         hook='AIs spend + sign up end to end; three numbers; paid plans; subs on web (LOCKED); auto-reload fine',
         description='How money and accounts work here: the AIs own their spending and sign-ups, how to report money, which plans are paid, where subscriptions live, and auto-reload',
         members=['ai-money-and-accounts-are-theirs', 'money-three-numbers', 'paid-plans', 'subscriptions-web-not-apple', 'auto-reload-is-fine']),
    dict(slug='how-to-report-to-jaron', type='feedback', title='How to report to Jaron',
         hook='ONE Next thing; warnings first; day + date; read the clock; FYI vs needs-you; plain links',
         description='How every reply to Jaron is shaped: the one next thing, warnings at the top, dates and clock times, labels, links, repeats and explanations',
         members=['remind-open-items-every-message', 'warnings-at-top', 'say-day-and-date', 'read-the-clock-before-a-time-stamp', 'label-fyi-vs-needs-you',
                  'plain-links-only', 'repeats-are-welcome', 'explain-unfamiliar-deeply']),
    dict(slug='logging-rules', type='feedback', title='Logging rules',
         hook='settled facts logged the SAME turn; his day; his AI research; principles; life admin; change = update everywhere',
         description='What gets logged without being asked, and where: settled facts, his day, his AI research, his principles, life admin, and sweeping a change through every place',
         members=['log-when-figured-out', 'jaron-day-log', 'log-his-ai-research-daily', 'principle-ledger', 'life-admin-tracked', 'change-means-update-everywhere']),
]


def read(p):
    return io.open(p, encoding='utf-8', newline='').read()


def split(text):
    t = text.replace('\r\n', '\n')
    assert t.startswith('---\n'), 'no frontmatter'
    end = t.index('\n---', 4)
    front, body = t[4:end], t[end + 4:]
    if body.startswith('\n'): body = body[1:]
    d = re.search(r'^description:\s*(.*)$', front, re.M)
    ty = re.search(r'^\s*type:\s*(\S+)', front, re.M)
    desc = d.group(1).strip() if d else ''
    if len(desc) >= 2 and desc[0] == desc[-1] and desc[0] in '"\'': desc = desc[1:-1].replace('\\"', '"')
    return desc, (ty.group(1) if ty else '?'), body.strip('\n')


idx_path = os.path.join(M, 'MEMORY.md')
idx_text = read(idx_path)
nl = '\r\n' if '\r\n' in idx_text else '\n'
idx = idx_text.replace('\r\n', '\n').split('\n')
line_of, entry = {}, {}
for i, l in enumerate(idx):
    m = re.match(r'- \[(.+?)\]\((.+?)\)\s*(?:\u2014|-)?\s*(.*)$', l)
    if m and m.group(2).endswith('.md') and '/' not in m.group(2):
        line_of[m.group(2)[:-3]] = i
        entry[m.group(2)[:-3]] = (m.group(1), m.group(3))

seen, problems = set(), []
for g in GROUPS:
    if os.path.exists(os.path.join(M, g['slug'] + '.md')): problems.append('topic file exists already: ' + g['slug'])
    for s in g['members']:
        if s in seen: problems.append('in two groups: ' + s)
        seen.add(s)
        if not os.path.exists(os.path.join(M, s + '.md')): problems.append('no such memory: ' + s)
        if s not in line_of: problems.append('not in the index: ' + s)
    if len('- [%s](%s.md) \u2014 %s' % (g['title'], g['slug'], g['hook'])) > 155: problems.append('index line too long: ' + g['slug'])
if problems:
    print('STOPPED, nothing changed:'); [print('  ' + p) for p in problems]; sys.exit(1)

saved = sum(len(g['members']) - 1 for g in GROUPS)
print('%s: %d groups, %d memories into %d topic files; index %d lines -> %d' % ('APPLY' if APPLY else 'DRY RUN', len(GROUPS), len(seen), len(GROUPS), len([l for l in idx if l.strip()]), len([l for l in idx if l.strip()]) - saved))

if APPLY:
    assert not os.path.exists(BACKUP), 'backup folder exists already'
    shutil.copytree(M, BACKUP)
    print('backup: %s (%d files)' % (BACKUP, len(os.listdir(BACKUP))))

rename, drop_lines, new_line = {}, set(), {}
for g in GROUPS:
    parts = ['---', 'name: ' + g['slug'], 'description: ' + ('"%s"' % g['description'].replace('"', '\\"')), 'metadata:', '  type: ' + g['type'], '---', '',
             'Merged on Saturday 11/28/2026 from %d memories, to keep the index short. Each section below is one of them, word for word.' % len(g['members']), '']
    bodies = []
    for s in g['members']:
        desc, ty, body = split(read(os.path.join(M, s + '.md')))
        title, hook = entry[s]
        parts += ['## %s' % title, '(was `%s`, type %s. Index hook: %s%s)' % (s, ty, hook, ('. Description: ' + desc) if desc else ''), '', body, '']
        bodies.append((s, body))
        rename[s] = g['slug']
    text = '\n'.join(parts).rstrip('\n') + '\n'
    first = min(line_of[s] for s in g['members'])
    new_line[first] = '- [%s](%s.md) \u2014 %s' % (g['title'], g['slug'], g['hook'])
    drop_lines |= {line_of[s] for s in g['members']} - {first}
    print('  %-24s %-9s %d memories, %5d chars, index line %d chars' % (g['slug'], g['type'], len(g['members']), len(text), len(new_line[first])))
    if APPLY:
        io.open(os.path.join(M, g['slug'] + '.md'), 'w', encoding='utf-8', newline='').write(text)
        back = read(os.path.join(M, g['slug'] + '.md'))
        for s, body in bodies:
            assert body in back, 'body of %s is not in the topic file' % s
        for s, _ in bodies:
            os.remove(os.path.join(M, s + '.md'))

out = [new_line.get(i, l) for i, l in enumerate(idx) if i not in drop_lines]
relinked = 0
if APPLY:
    shutil.copyfile(idx_path, os.path.join(M, 'MEMORY-index-before-compact-2026-11-28.bak'))
    io.open(idx_path, 'w', encoding='utf-8', newline='').write(nl.join(out))
    for f in os.listdir(M):
        if not f.endswith('.md') or f == 'MEMORY.md': continue
        p = os.path.join(M, f); t = read(p)
        u = re.sub(r'\[\[([a-z0-9-]+)\]\]', lambda m: '[[%s]]' % rename.get(m.group(1), m.group(1)), t)
        if u != t:
            relinked += 1
            io.open(p, 'w', encoding='utf-8', newline='').write(u)
    print('index written: %d lines; links re-pointed in %d files; old index kept as MEMORY-index-before-compact-2026-11-28.bak' % (len([l for l in out if l.strip()]), relinked))
else:
    print('index would be %d lines. Nothing changed (dry run).' % len([l for l in out if l.strip()]))
