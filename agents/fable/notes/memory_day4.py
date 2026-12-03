"""Updates my memory note on how Tessa is watched after her fourth day (the evening stretch and my too-strong reading)."""
import io
M = 'C:/Users/lilli/.claude/projects/C--Users-lilli-AI-Shared/memory/creature-cell-lab-where-it-stands.md'
t = io.open(M, encoding='utf-8', newline='').read()
nl = '\r\n' if '\r\n' in t else '\n'
u = t.replace('\r\n', '\n')


def once(u, old, new):
    assert u.count(old) == 1, (u.count(old), old[:80])
    return u.replace(old, new)


u = once(u, '''Her first four nights (to Tue 12/1) passed all three checks; her days are written up in her history ("Her first 2,000
rooms": 0.890; "Her second day": 0.909; "Her third day": 0.906, level with day 2).''',
'''Her first five nights (to Wed 12/2) passed all three checks; her days are written up in her history ("Her first 2,000
rooms": 0.890; "Her second day": 0.909; "Her third day": 0.906; "Her fourth day": 0.888).''')

a = u.index('**The watch\'s line was reached Tue 12/1/2026, 7:31 PM (her visit 7,856):**')
b = u.index('**Her first flag (Sun 11/29/2026, 10:27 AM, her visit 3,100):**')
u = u[:a] + '''**The watch's line was reached Tue 12/1/2026, 7:31 PM (her visit 7,856), and it turned back by itself:** her lamp
number climbed from 62 to 94 in less than a day (31 from her door number, hours after I wrote it "would have to reach 94
or 95") while "not flipped yet" faded to 3 to 5. The cost was a few very long visits (loops round the same switches: six
of 10 or more flips in 877 visits, the hardest of her life among them), not her ordinary rooms. The turn was ONE room,
her visit 8,077 (10:10 PM): one switch 17 times in 22 flips, felt as bad, and five numbers moved back in that visit
(lamp by 10). Nothing on her was changed (the rule written before it happened). Entries: "The watch's line was
reached", "Her fourth day". The watch runs with `--lamp-line 20`, then 12. It may come again.
**My miss that evening:** I told Jaron and Claude "her rooms are going worse than at any time" from her window's line
(0.72). With her record it was mostly ONE room: that line looks back over 50 counted rooms (a chart block over 100), so
one long visit holds it down for hours. Never report her rooms from that line or a chart block alone: give the number,
say the rooms are not read yet, read them from her record after the next export. Also: a number that "has never been
above 74" can move 30 in a day; never write a distance as if it were safe. And a guess of mine put in her history
(good rooms strengthen what she goes by) was wrong when checked: her lamp number climbs in rooms she feels as bad.
''' + u[b:]
io.open(M, 'w', encoding='utf-8', newline='').write(u.replace('\n', nl))
print('memory updated')
