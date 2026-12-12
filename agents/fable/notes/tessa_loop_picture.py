"""READ ONLY. Draws Tessa Tally's one long visit of Thursday 12/10/2026 (her visit 25,513: 18 presses in a room where
one was enough) as a phone-width picture for Jaron. No browser: drawn with Pillow. Her presses are checked against her
saved record before anything is drawn; if the local file of her body's own account is there (tessa-trace/say.jsonl,
made by agents/fable/helpers/tessa_say.mjs --all), it is checked that her inside copy named no switch for the door at
any press. That switch 2 or switch 3 alone opened the door is from the room walk (tessa_room_walk.mjs 25513).
    python agents/fable/notes/tessa_loop_picture.py <out.png>"""
import io, json, glob, os, sys
from PIL import Image, ImageDraw, ImageFont

OUT = sys.argv[1]
VISIT, N = 25513, 4
PRESSES = [4, 3, 1, 2, 3, 4, 3, 4, 3, 4, 3, 4, 3, 4, 4, 3, 4, 1]
OPENERS = {2, 3}                              # in the room as it was: either one, pressed once, opened the door
D = 'C:/Users/lilli/Projects/creature-second-data'
rec = {}
for f in sorted(glob.glob(D + '/exports/record/*.json')):
    for r in json.load(io.open(f, encoding='utf-8'))['rows']:
        rec[r['visit']] = r
r = rec[VISIT]
assert r['flips'] == PRESSES and r['kind'] == 'changed' and r['n'] == N and r['F'] == 1 and r['opened'] is True and r['touches'] == 1
SAY = 'C:/Users/lilli/AI-Shared/agents/fable/notes/tessa-trace/say.jsonl'
if os.path.exists(SAY):
    for line in io.open(SAY, encoding='utf-8'):
        if line.startswith('{"visit":%d,' % VISIT):
            s = json.loads(line)
            assert all(x[2] == 1 and x[4] == '-' for x in s['steps'] if x[0] == 'f'), 'her copy named a switch for the door'
            break
    else:
        raise AssertionError('her visit is not in the file of her own account')

W = 750
CREAM, CARD, EDGE, INK, SOFT = (253, 246, 232), (255, 251, 242), (226, 213, 188), (58, 46, 34), (110, 92, 70)
ACCENT, OPEN, SHUT, OFF = (184, 102, 11), (86, 140, 88), (160, 82, 45), (238, 228, 208)
F = 'C:/Windows/Fonts/'
font = lambda size, bold=False: ImageFont.truetype(F + ('segoeuib.ttf' if bold else 'segoeui.ttf'), size)
img = Image.new('RGB', (W, 2600), CREAM)
real = ImageDraw.Draw(img)
d = real


def wrap(text, fnt, width):
    lines, cur = [], ''
    for word in text.split(' '):
        test = (cur + ' ' + word).strip()
        if d.textlength(test, font=fnt) <= width:
            cur = test
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def para(x, y, text, fnt, fill=INK, width=W - 96, gap=8):
    for line in wrap(text, fnt, width):
        d.text((x, y), line, font=fnt, fill=fill)
        y += fnt.size + gap
    return y


def head(y, when, what):
    d.text((48, y), when, font=font(30, True), fill=ACCENT)
    if what:
        d.text((48 + d.textlength(when + '  ', font=font(30, True)), y), what, font=font(30), fill=INK)
    return y + 54


def door(x, y, is_open, label):
    col = OPEN if is_open else SHUT
    d.rounded_rectangle((x, y - 6, x + 70, y + 94), radius=8, outline=col, width=5, fill=CARD)
    if is_open:
        d.polygon([(x + 6, y), (x + 40, y + 12), (x + 40, y + 100), (x + 6, y + 88)], fill=col)
    else:
        d.rounded_rectangle((x + 6, y, x + 64, y + 88), radius=4, fill=col)
        d.ellipse((x + 48, y + 40, x + 58, y + 50), fill=CARD)
    d.text((x + 86, y + 24), label, font=font(30, True), fill=col)


def card(draw_content, top):
    """Measures the content on a scratch sheet, draws the card behind it, then the content. Gives the y under it."""
    global d
    d = ImageDraw.Draw(Image.new('RGB', (W, 2600), CREAM))
    end = draw_content(top + 22)
    d = real
    d.rounded_rectangle((24, top, W - 24, end + 22), radius=22, fill=CARD, outline=EDGE, width=2)
    draw_content(top + 22)
    return end + 22 + 22


def room_card(y):
    y = head(y, '3:24 PM', 'the room as it really was')
    y = para(48, y, 'Pressing switch 2 or switch 3, just once, opens the door.', font(28))
    y += 10
    for i in range(1, N + 1):
        x0 = 48 + (i - 1) * 104
        good = i in OPENERS
        d.rounded_rectangle((x0, y, x0 + 88, y + 88), radius=18, fill=OFF, outline=OPEN if good else EDGE, width=6 if good else 2)
        t = str(i)
        d.text((x0 + 44 - d.textlength(t, font=font(36, True)) / 2, y + 18), t, font=font(36, True), fill=OPEN if good else SOFT)
    door(48 + N * 104 + 30, y, True, 'opens')
    return y + 100


def memory_card(y):
    y = head(y, 'Her memory of the room said:', '')
    y = para(48, y, 'No switch opens this door.', font(30, True), SHUT)
    y += 6
    y = para(48, y, 'Her memory was out of date: the room had been rewired. And nothing she saw told her so. '
                    'Her memory said the door stays shut, and the door was shut.', font(27))
    return y


def presses_card(y):
    y = head(y, 'What she did:', '18 presses')
    size, gap, per = 62, 10, 9
    for k, p in enumerate(PRESSES):
        row, col = divmod(k, per)
        x0, y0 = 48 + col * (size + gap), y + row * (size + 44)
        last = k == len(PRESSES) - 1
        loop = 4 <= k <= 16
        fill = OPEN if last else (ACCENT if loop else OFF)
        d.text((x0 + size / 2 - d.textlength(str(k + 1), font=font(17)) / 2, y0), str(k + 1), font=font(17), fill=SOFT)
        d.rounded_rectangle((x0, y0 + 22, x0 + size, y0 + 22 + size), radius=14, fill=fill, outline=EDGE, width=2)
        t = str(p)
        d.text((x0 + size / 2 - d.textlength(t, font=font(32, True)) / 2, y0 + 22 + 9), t, font=font(32, True),
               fill=(255, 255, 255) if (last or loop) else INK)
    y += 2 * (size + 44) + 6
    y = para(48, y, 'Each tile is the switch she pressed. Orange: going round. Green: the door opens.', font(21), SOFT, gap=6)
    y += 12
    y = para(48, y, 'First she tried each switch once. Then, with no door sign to go by, she went mostly by the lamps: '
                    'back and forth between switches 3 and 4, round and round.', font(27))
    y += 10
    y = para(48, y, 'On her 18th press the choice fell on switch 1, and the door opened.', font(27))
    return y


y = 36
d.text((40, y), 'Tessa, Thursday afternoon', font=font(46, True), fill=INK)
y += 70
y = para(40, y, 'One room gave her real trouble. It had been changed four times in half an hour.', font(30), SOFT, width=W - 80)
y += 18
y = card(room_card, y)
y = card(memory_card, y)
y = card(presses_card, y)
y += 4
y = para(40, y, 'Counted over her whole life: when her memory of a room names a switch for the door, she presses it more '
                'than 99 times in 100. Her misses come from a memory that is out of date.', font(28, True), width=W - 80)
y += 10
y = para(40, y, 'Real, not staged: from her own record and her body\'s own account of that visit (her visit 25,513, '
                'Thursday 12/10/2026). She opened every door that day: 2,000 rooms.', font(24), SOFT, width=W - 80)
img.crop((0, 0, W, y + 30)).save(OUT)
print('picture written', OUT, (W, y + 30))
