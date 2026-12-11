"""READ ONLY. Draws one real visit of Tessa Tally to a room that changed while she was away, as a phone-width picture
for Jaron: the visit before (one press, door opens) and the visit after the change (the same press, door stays shut,
she looks again, the next press opens it). No browser: drawn with Pillow. The visits are named at the top; their
flips are checked against her saved record before anything is drawn.
    python agents/fable/notes/tessa_changed_picture.py <out.png>"""
import io, json, glob, sys
from PIL import Image, ImageDraw, ImageFont

OUT = sys.argv[1]
BEFORE, AFTER, N = 23227, 23229, 3          # her visits; switches in the room
D = 'C:/Users/lilli/Projects/creature-second-data'
rec = {}
for f in sorted(glob.glob(D + '/exports/record/*.json')):
    for r in json.load(io.open(f, encoding='utf-8'))['rows']:
        rec[r['visit']] = r
assert rec[BEFORE]['flips'] == [2] and rec[AFTER]['flips'] == [2, 1] and rec[BEFORE]['room'] == rec[AFTER]['room']
assert rec[AFTER]['kind'] == 'changed' and rec[AFTER]['n'] == N and rec[AFTER]['touches'] == 1 and rec[AFTER]['opened'] is True

W = 750
CREAM, CARD, EDGE, INK, SOFT = (253, 246, 232), (255, 251, 242), (226, 213, 188), (58, 46, 34), (110, 92, 70)
ACCENT, OPEN, SHUT, OFF = (184, 102, 11), (86, 140, 88), (160, 82, 45), (238, 228, 208)
F = 'C:/Windows/Fonts/'
font = lambda size, bold=False: ImageFont.truetype(F + ('segoeuib.ttf' if bold else 'segoeui.ttf'), size)
img = Image.new('RGB', (W, 1500), CREAM)
d = ImageDraw.Draw(img)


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


def para(x, y, text, fnt, fill=INK, width=W - 80, gap=8):
    for line in wrap(text, fnt, width):
        d.text((x, y), line, font=fnt, fill=fill)
        y += fnt.size + gap
    return y


def switches(x, y, on, pressed):
    """Three switches in a row; filled = on, ringed = the one she pressed. Gives the right edge."""
    for i in range(1, N + 1):
        x0 = x + (i - 1) * 104
        fill = ACCENT if i in on else OFF
        d.rounded_rectangle((x0, y, x0 + 88, y + 88), radius=18, fill=fill, outline=INK if i == pressed else EDGE, width=6 if i == pressed else 2)
        t = str(i)
        d.text((x0 + 44 - d.textlength(t, font=font(36, True)) / 2, y + 18), t, font=font(36, True), fill=(255, 255, 255) if i in on else SOFT)
    return x + N * 104


def door(x, y, is_open):
    col = OPEN if is_open else SHUT
    d.rounded_rectangle((x, y - 6, x + 70, y + 94), radius=8, outline=col, width=5, fill=CARD)
    if is_open:
        d.polygon([(x + 6, y), (x + 40, y + 12), (x + 40, y + 100), (x + 6, y + 88)], fill=col)
    else:
        d.rounded_rectangle((x + 6, y, x + 64, y + 88), radius=4, fill=col)
        d.ellipse((x + 48, y + 40, x + 58, y + 50), fill=CARD)
    d.text((x + 86, y + 24), 'opens' if is_open else 'stays shut', font=font(30, True), fill=col)


def card(y, height):
    d.rounded_rectangle((24, y, W - 24, y + height), radius=22, fill=CARD, outline=EDGE, width=2)


y = 36
d.text((40, y), 'Tessa, Wednesday at noon', font=font(46, True), fill=INK)
y += 70
y = para(40, y, 'A room she had opened two minutes before. While she was away, the room changed.', font(30), SOFT)
y += 18

top = y
card(top, 296)
y = top + 22
d.text((48, y), '11:58 AM', font=font(30, True), fill=ACCENT)
d.text((48 + d.textlength('11:58 AM  ', font=font(30, True)), y), 'the room as she knew it', font=font(30), fill=INK)
y += 52
y = para(48, y, 'She presses switch 2.', font(28))
y += 8
x = switches(48, y, {2}, 2)
door(x + 36, y, True)
d.text((48, y + 106), 'Filled: switched on. Dark ring: the one she just pressed.', font=font(22), fill=SOFT)
y = top + 296 + 22

top = y
card(top, 580)
y = top + 22
d.text((48, y), '12:00 PM', font=font(30, True), fill=ACCENT)
d.text((48 + d.textlength('12:00 PM  ', font=font(30, True)), y), 'the same room, changed', font=font(30), fill=INK)
y += 56
y = para(48, y, 'First she presses switch 2 again: the one her memory of the room says will open it.', font(28), width=W - 96)
y += 8
x = switches(48, y, {2}, 2)
door(x + 36, y, False)
y += 112
y = para(48, y, 'That is not what she remembered. She looks again at one thing in the room, and now she knows how it is wired.', font(28), width=W - 96)
y += 14
y = para(48, y, 'Then she presses switch 1.', font(28), width=W - 96)
y += 8
x = switches(48, y, {1, 2}, 1)
door(x + 36, y, True)
y = top + 580 + 24

y = para(40, y, 'Counted over her whole life: more than half of her misses in rooms that changed begin just like this. She goes by her memory of the room, and looks again when the room surprises her.', font(28, True))
y += 10
y = para(40, y, 'Real, not staged: drawn from her own record (her visits 23,227 and 23,229, Wednesday 12/9/2026).', font(24), SOFT)
img.crop((0, 0, W, y + 30)).save(OUT)
print('picture written', OUT, (W, y + 30))
