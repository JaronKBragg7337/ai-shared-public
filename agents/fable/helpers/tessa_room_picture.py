"""READ ONLY. Fable's helper: draws ONE visit of Tessa Tally as a phone-width picture, from her saved record.
    python agents/fable/helpers/tessa_room_picture.py <visit> <out.png> "<title>" "<when, in plain words>" "<closing line>"
Top to bottom: her presses in order. Left to right: the room's switches. The switches whose flip changed a lamp at some
moment of the visit are marked (that comes from the room's truth table through tessa_room_walk.mjs). It reads her saved
record and that helper's printout, calls nothing on the network, and writes the picture and an .html beside it."""
import io, json, glob, re, subprocess, sys, html
from playwright.sync_api import sync_playwright

visit, out, title, when, closing = int(sys.argv[1]), sys.argv[2], sys.argv[3], sys.argv[4], sys.argv[5]
D = 'C:/Users/lilli/Projects/creature-second-data'
rec = []
for f in sorted(glob.glob(D + '/exports/record/*.json')):
    rec += json.load(io.open(f, encoding='utf-8'))['rows']
row = next(r for r in rec if r['visit'] == visit)
flips, n, F = row['flips'], row['n'], row['F']
walk = subprocess.run(['node', 'C:/Users/lilli/AI-Shared/agents/fable/helpers/tessa_room_walk.mjs', str(visit)], capture_output=True, text=True, check=True).stdout
per_flip = [set(int(c) for c in m.group(1) if c.isdigit()) for m in re.finditer(r'lamp answer yes: (\S+)', walk)]
assert len(per_flip) == len(flips)
need = re.search(r'the settings with the fewest: ([\d, ]+)', walk).group(1).split(', ')
assert 'door open' in walk
# the tail: her last presses, each on a switch she had not pressed before in this visit
loop_end = len(flips)
while loop_end > 0 and flips[loop_end - 1] not in flips[:loop_end - 1]: loop_end -= 1
lamp_sw = set().union(*per_flip[:loop_end])
assert lamp_sw <= set(flips[:loop_end]), (lamp_sw, set(flips[:loop_end]))
quiet = [s for s in range(1, n + 1) if s not in set(flips[:loop_end])]

W, L, R, ROW = 375, 34, 120, 10
colw = (W - L - R) / n
cx = lambda s: L + colw * (s - 0.5)
top = 78
H = top + ROW * len(flips) + 64
p = []
for s in range(1, n + 1):
    lit = s in set(flips[:loop_end])
    p.append('<circle cx="%.1f" cy="24" r="15" fill="%s" stroke="#8a7355" stroke-width="1.2"/><text x="%.1f" y="29.5" text-anchor="middle" font-size="16" font-weight="700" fill="#3a2f25">%d</text>' % (cx(s), '#f6dfa8' if lit else '#efe7da', cx(s), s))
    p.append('<line x1="%.1f" y1="%d" x2="%.1f" y2="%d" stroke="#e2d6c2" stroke-width="1"/>' % (cx(s), top - 8, cx(s), top + ROW * len(flips)))
a, b = min(lamp_sw), max(lamp_sw)
assert lamp_sw == set(range(a, b + 1))
p.append('<path d="M%.1f 46v6H%.1fv-6" fill="none" stroke="#b5651d" stroke-width="1.4"/><text x="%.1f" y="68" text-anchor="middle" font-size="14" fill="#8a4a12">a lamp reacts</text>' % (cx(a) - 14, cx(b) + 14, (cx(a) + cx(b)) / 2))
pts = ' '.join('%.1f,%.1f' % (cx(f), top + ROW * (k + 0.5)) for k, f in enumerate(flips))
p.append('<polyline points="%s" fill="none" stroke="#d9b98c" stroke-width="1.2"/>' % pts)
for k, f in enumerate(flips):
    last = k >= loop_end
    p.append('<circle cx="%.1f" cy="%.1f" r="%s" fill="%s"/>' % (cx(f), top + ROW * (k + 0.5), 5.2 if last else 3.3, '#2e7d4f' if last else '#b5651d'))
    if (k + 1) % 10 == 0 or k == 0:
        p.append('<text x="%d" y="%.1f" text-anchor="end" font-size="12" fill="#8a7b68">%d</text>' % (L - 8, top + ROW * (k + 0.5) + 4, k + 1))
xr = W - R + 10
mid = top + ROW * loop_end / 2
p.append('<path d="M%d %dh6V%dh-6" fill="none" stroke="#b5651d" stroke-width="1.4"/>' % (xr - 8, top + 2, top + ROW * loop_end - 2))
for i, t in enumerate(['%d presses,' % loop_end, 'round and', 'round the', 'switches a', 'lamp reacts to']):
    p.append('<text x="%d" y="%.1f" font-size="14.5" fill="#5a4632">%s</text>' % (xr + 4, mid - 28 + 19 * i, t))
yb = top + ROW * len(flips)
if len(flips) > loop_end:
    p.append('<text x="%d" y="%.1f" font-size="14.5" font-weight="700" fill="#2e7d4f">%s</text>' % (xr + 4, yb - 2, 'then %s' % ' and '.join(str(f) for f in flips[loop_end:])))
p.append('<rect x="%d" y="%d" width="%d" height="38" rx="9" fill="#e3f0e6" stroke="#2e7d4f" stroke-width="1.2"/><text x="%.1f" y="%d" text-anchor="middle" font-size="16" font-weight="700" fill="#1f5c38">The door opens</text>' % (L, yb + 14, W - L - 14, (L + W - 14) / 2, yb + 39))
svg = '<svg viewBox="0 0 %d %d" width="100%%" role="img" aria-label="Her presses in order, top to bottom">%s</svg>' % (W, H, ''.join(p))
e = html.escape
page = '''<!doctype html><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<style>body{margin:0;background:#f5efe6;color:#3a2f25;font:17px/1.45 -apple-system,"Segoe UI",system-ui,sans-serif}
main{padding:18px 16px 22px}h1{font:700 25px/1.2 Georgia,serif;margin:0 0 6px}p{margin:8px 0}
.badge{display:inline-block;margin-bottom:8px;font-size:13px;font-weight:700;letter-spacing:.04em;padding:3px 9px;border-radius:999px;background:#e3f0e6;color:#1f5c38;border:1px solid #2e7d4f}
.card{background:#fdf6e9;border:1px solid #e0d3bd;border-radius:14px;padding:12px 6px 8px;margin:12px 0}.small{font-size:15px;color:#6b5b48}</style>
<main><span class="badge">REAL: her own presses, from her record</span><h1>%s</h1>
<p>%s</p><p class="small">Top to bottom: her %d presses in order. Left to right: the room's %d switches.</p>
<div class="card">%s</div>
<p>%s</p><p class="small">%d presses would have done: %s %s.</p></main>''' % (
    e(title), e(when), len(flips), n, svg, e(closing), F, 'switches' if F > 1 else 'switch', ' or '.join(' and '.join(x) for x in need))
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
print('drawn: visit %d, %d presses, loop of %d round switches %s, then %s; needed %s; lamp reacted for %s; never pressed in the loop: %s; sideways overflow %d; console errors %d; %s' % (
    visit, len(flips), loop_end, sorted(set(flips[:loop_end])), flips[loop_end:], need, sorted(lamp_sw), quiet, over, len(errs), out))
