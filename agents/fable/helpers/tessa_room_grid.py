"""READ ONLY. Fable's helper: draws ONE visit of Tessa Tally as a phone-width picture of the room's switches after
each of her presses (a row a press, a dot a switch: filled = on, empty = off, ringed = the one she pressed).
    python agents/fable/helpers/tessa_room_grid.py <visit> <out.png> "<title>" "<when, in plain words>" "<closing line>"
Use it for a visit that is a search (many different settings); for a loop round a few switches use
tessa_room_picture.py. What the door wanted comes from the room's truth table through tessa_room_walk.mjs. It reads
her saved record and that helper's printout, calls nothing on the network, and writes the picture and an .html."""
import io, json, glob, re, subprocess, sys, html
from playwright.sync_api import sync_playwright

visit, out, title, when, closing = int(sys.argv[1]), sys.argv[2], sys.argv[3], sys.argv[4], sys.argv[5]
# optional sixth argument: the words beside the later presses, lines split by "|" (default: one combination after another)
later = sys.argv[6].split('|') if len(sys.argv) > 6 else None
D = 'C:/Users/lilli/Projects/creature-second-data'
rec = []
for f in sorted(glob.glob(D + '/exports/record/*.json')):
    rec += json.load(io.open(f, encoding='utf-8'))['rows']
row = next(r for r in rec if r['visit'] == visit)
flips, n, F = row['flips'], row['n'], row['F']
K = len(flips)
walk = subprocess.run(['node', 'C:/Users/lilli/AI-Shared/agents/fable/helpers/tessa_room_walk.mjs', str(visit)], capture_output=True, text=True, check=True).stdout
assert 'door open' in walk
need = re.search(r'the settings with the fewest: ([\d, ]+)', walk).group(1).strip().split(', ')
m = re.search(r'every setting that opens it: ([\d, -]+)', walk)
opens = [set(int(c) for c in x if c.isdigit()) for x in m.group(1).strip().split(', ')] if m else None
nodoor = int(re.search(r'flips with no door answer of yes at all: (\d+) of', walk).group(1))

# the room's switches after each press
state = [frozenset()]
for f in flips:
    state.append(state[-1] ^ frozenset([f]))
assert opens is None or set(state[-1]) in opens, (state[-1], opens)
distinct = len(set(state[1:]))
k0 = 0
while k0 < K and flips[k0] not in flips[:k0]: k0 += 1

want = None
if opens:
    must_on = set.intersection(*opens)
    must_off = set(range(1, n + 1)) - set.union(*opens)
    free = set(range(1, n + 1)) - must_on - must_off
    if len(opens) == 2 ** len(free):
        want = dict([(s, 'ON') for s in must_on] + [(s, 'OFF') for s in must_off] + [(s, 'any') for s in free])
words = lambda xs: ' and '.join(str(x) for x in sorted(xs)) if len(xs) <= 2 else ', '.join(str(x) for x in sorted(xs)[:-1]) + ' and %d' % sorted(xs)[-1]
sw = lambda xs: ('switches ' if len(xs) > 1 else 'switch ') + words(xs)

W, L, R, ROW = 375, 40, 124, 19
colw = (W - L - R) / n
cx = lambda s: L + colw * (s - 0.5)
top = 92 if want else 62
cy = lambda k: top + ROW * k
H = cy(K) + 22
p = []
p.append('<rect x="%d" y="%.1f" width="%d" height="%d" rx="7" fill="#e3f0e6" stroke="#2e7d4f" stroke-width="1"/>' % (L - 30, cy(K) - ROW / 2.0 - 0.5, W - R - L + 38, ROW + 1))
for s in range(1, n + 1):
    p.append('<circle cx="%.1f" cy="22" r="14" fill="#f6dfa8" stroke="#8a7355" stroke-width="1.2"/><text x="%.1f" y="27.5" text-anchor="middle" font-size="16" font-weight="700" fill="#3a2f25">%d</text>' % (cx(s), cx(s), s))
    if want:
        w = want[s]
        p.append('<text x="%.1f" y="56" text-anchor="middle" font-size="%s" font-weight="700" fill="%s">%s</text>' % (cx(s), 13 if w != 'any' else 12, {'ON': '#1f5c38', 'OFF': '#9a4a12', 'any': '#9b8d7a'}[w], w))
if want:
    p.append('<text x="%d" y="56" font-size="12.5" fill="#6b5b48">the door</text><text x="%d" y="71" font-size="12.5" fill="#6b5b48">wanted this</text>' % (W - R + 10, W - R + 10))
    p.append('<line x1="%d" y1="77" x2="%d" y2="77" stroke="#e0d3bd" stroke-width="1"/>' % (L - 30, W - R + 6))
for k in range(K + 1):
    last = k == K
    y = cy(k)
    p.append('<text x="%d" y="%.1f" text-anchor="end" font-size="%s" %sfill="%s">%s</text>' % (L - 8, y + 4, 11 if k else 10.5, 'font-weight="700" ' if last else '', '#1f5c38' if last else '#8a7b68', k if k else 'start'))
    for s in range(1, n + 1):
        on = s in state[k]
        if k and flips[k - 1] == s:
            p.append('<circle cx="%.1f" cy="%.1f" r="8.8" fill="none" stroke="%s" stroke-width="1.4"/>' % (cx(s), y, '#1f5c38' if last else '#3a2f25'))
        if on:
            p.append('<circle cx="%.1f" cy="%.1f" r="5.6" fill="%s"/>' % (cx(s), y, '#2e7d4f' if last else '#d9952b'))
        else:
            p.append('<circle cx="%.1f" cy="%.1f" r="5.1" fill="#fdf6e9" stroke="%s" stroke-width="1.1"/>' % (cx(s), y, '#2e7d4f' if last else '#cdbda3'))
xr = W - R + 6
def bracket(a, b, lines):
    if b < a: return
    p.append('<path d="M%d %.1fh6V%.1fh-6" fill="none" stroke="#b5651d" stroke-width="1.3"/>' % (xr, cy(a) - 6, cy(b) + 6))
    mid = (cy(a) + cy(b)) / 2.0
    for i, t in enumerate(lines):
        p.append('<text x="%d" y="%.1f" font-size="13.5" fill="#5a4632">%s</text>' % (xr + 12, mid + 4.5 + 17 * (i - (len(lines) - 1) / 2.0), t))
if k0 >= 2:
    bracket(1, k0, ['%d presses:' % k0, 'each switch once' if k0 == n else 'each a new switch'])
if K - 1 >= k0 + 1:
    bracket(k0 + 1, K - 1, ['%d more presses,' % (K - 1 - k0)] + (later or ['one combination', 'after another']))
# a green bar at the left of every row from which ONE press would have opened the door (the room's truth, not her view)
near = [k for k in range(K) if opens and any(set(state[k] ^ frozenset([x])) in opens for x in range(1, n + 1))]
for k in near:
    p.append('<rect x="%.1f" y="%.1f" width="4" height="13" rx="2" fill="#2e7d4f"/>' % (L - 39, cy(k) - 6.5))
p.append('<text x="%d" y="%.1f" font-size="14" font-weight="700" fill="#1f5c38">the door opens</text>' % (xr + 12, cy(K) + 4.5))
svg = '<svg viewBox="0 0 %d %d" width="100%%" role="img" aria-label="The switches after each of her presses, top to bottom">%s</svg>' % (W, H, ''.join(p))
e = html.escape
if want:
    rule = 'The door opens when %s %s on and %s %s off.' % (sw(must_on), 'are' if len(must_on) > 1 else 'is', sw(must_off), 'are' if len(must_off) > 1 else 'is') if must_off else 'The door opens when %s %s on.' % (sw(must_on), 'are' if len(must_on) > 1 else 'is')
    if free: rule += ' %s does not matter.' % sw(free).capitalize()
else:
    rule = 'The fewest presses that open the door: %s.' % ' or '.join(' and '.join(x) for x in need)
page = '''<!doctype html><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<style>body{margin:0;background:#f5efe6;color:#3a2f25;font:17px/1.45 -apple-system,"Segoe UI",system-ui,sans-serif}
main{padding:18px 16px 22px}h1{font:700 25px/1.2 Georgia,serif;margin:0 0 6px}p{margin:8px 0}
.badge{display:inline-block;margin-bottom:8px;font-size:13px;font-weight:700;letter-spacing:.04em;padding:3px 9px;border-radius:999px;background:#e3f0e6;color:#1f5c38;border:1px solid #2e7d4f}
.card{background:#fdf6e9;border:1px solid #e0d3bd;border-radius:14px;padding:12px 6px 8px;margin:12px 0}.small{font-size:15px;color:#6b5b48}
.dot{display:inline-block;width:11px;height:11px;border-radius:50%%;vertical-align:-1px;margin:0 2px 0 0}</style>
<main><span class="badge">REAL: her own presses, from her record</span><h1>%s</h1>
<p>%s</p><p>%s</p>
<p class="small">Each row is the room after one press, top to bottom. <span class="dot" style="background:#d9952b"></span>on
<span class="dot" style="border:1.5px solid #cdbda3;width:8px;height:8px"></span>off. The ring is the switch she pressed.
<span style="display:inline-block;width:4px;height:13px;border-radius:2px;background:#2e7d4f;vertical-align:-2px;margin:0 3px 0 2px"></span>From
a row with a green bar, one press would have opened the door.</p>
<div class="card">%s</div>
<p>%s</p><p class="small">%d presses, %d different combinations of the room's %d. %d %s would have done: %s %s.</p></main>''' % (
    e(title), e(when), e(rule), svg, e(closing), K, distinct, 2 ** n, F, 'presses' if F > 1 else 'press', 'switches' if F > 1 else 'switch',
    ' or '.join(words([int(c) for c in x]) for x in need))
hp = out.rsplit('.', 1)[0] + '.html'
io.open(hp, 'w', encoding='utf-8', newline='\n').write(page)
with sync_playwright() as pw:
    br = pw.webkit.launch()
    pg = br.new_context(viewport={'width': 375, 'height': 812}, device_scale_factor=2, has_touch=True, is_mobile=True).new_page()
    errs = []
    pg.on('console', lambda m: errs.append(m.text) if m.type == 'error' else None)
    pg.goto('file:///' + hp)
    over = pg.evaluate('document.documentElement.scrollWidth - document.documentElement.clientWidth')
    pg.screenshot(path=out, full_page=True)
    br.close()
print('drawn: visit %d, %d presses, %d different settings after a press, first %d each on a new switch; the door wanted %s (opens at %s); no single press could open it at %d of %d presses; needed %s; sideways overflow %d; console errors %d; %s' % (
    visit, K, distinct, k0, want, opens, nodoor, K, need, over, len(errs), out))
