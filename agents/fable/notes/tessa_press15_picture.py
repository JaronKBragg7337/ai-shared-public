"""READ ONLY. Draws Tessa Tally's long visit of Friday 12/11/2026 (her visit 27,824: 15 presses in a room new to her,
where 3 were the fewest) as a phone-width picture for Jaron. No browser: drawn with Pillow. Her presses are checked
against her saved record before anything is drawn; if the local file of her body's own account is there
(tessa-trace/say.jsonl, made by agents/fable/helpers/tessa_say.mjs --all), it is checked that her inside copy was
complete at every press, named no switch for the door at her first 14 presses and named switch 5 at her 15th. The
room's two pages are as tessa_pages.mjs --room 16711 printed them; that exactly one of the 32 settings opens the door
(1, 2 and 3 on) is worked out from them here and agrees with the room walk (tessa_room_walk.mjs 27824).
    python agents/fable/notes/tessa_press15_picture.py <out.png>"""
import io, json, glob, os, sys
from PIL import Image, ImageDraw, ImageFont

OUT = sys.argv[1]
VISIT, N = 27824, 5
PRESSES = [1, 5, 3, 4, 2, 3, 2, 3, 2, 3, 3, 2, 4, 2, 5]
NEED_ON = {1, 2, 3}
D = 'C:/Users/lilli/Projects/creature-second-data'
rec = {}
for f in sorted(glob.glob(D + '/exports/record/*.json')):
    for r in json.load(io.open(f, encoding='utf-8'))['rows']:
        rec[r['visit']] = r
r = rec[VISIT]
assert r['flips'] == PRESSES and r['kind'] == 'new' and r['n'] == N and r['F'] == 3 and r['opened'] is True and r['touches'] == 7


def opens(on):
    """The room's pages: the lamp is on when -1 x switch 4 -1 x switch 5 +1 x switch 1 reaches 1; the door is on when
    +1 x the lamp +1 x switch 3 +1 x switch 2 reaches 3."""
    lamp = 1 if (-(4 in on) - (5 in on) + (1 in on)) >= 1 else 0
    return lamp + (3 in on) + (2 in on) >= 3


every = [frozenset(i + 1 for i in range(N) if s >> i & 1) for s in range(2 ** N)]
assert [set(s) for s in every if opens(s)] == [NEED_ON]
on, stood = set(), []
for p in PRESSES:
    stood.append(frozenset(on))
    assert not opens(on)
    assert not any(opens(on ^ {i}) for i in range(1, N + 1)) or (on ^ {p}) == NEED_ON     # one press away only at the last
    on ^= {p}
assert on == NEED_ON and stood[5] == frozenset({1, 2, 3, 4, 5})
SAY = 'C:/Users/lilli/AI-Shared/agents/fable/notes/tessa-trace/say.jsonl'
if os.path.exists(SAY):
    for line in io.open(SAY, encoding='utf-8'):
        if line.startswith('{"visit":%d,' % VISIT):
            fl = [x for x in json.loads(line)['steps'] if x[0] == 'f']
            assert [x[6] for x in fl] == PRESSES and all(x[2] == 1 for x in fl), 'her presses or her copy are not as drawn'
            assert all(x[4] == '-' for x in fl[:14]) and fl[14][4] == '5', 'her copy named a switch for the door earlier'
            break
    else:
        raise AssertionError('her visit is not in the file of her own account')

W = 750
CREAM, CARD, EDGE, INK, SOFT = (253, 246, 232), (255, 251, 242), (226, 213, 188), (58, 46, 34), (110, 92, 70)
ACCENT, OPEN, SHUT, OFF = (184, 102, 11), (86, 140, 88), (160, 82, 45), (238, 228, 208)
F = 'C:/Windows/Fonts/'
font = lambda size, bold=False: ImageFont.truetype(F + ('segoeuib.ttf' if bold else 'segoeui.ttf'), size)
img = Image.new('RGB', (W, 2800), CREAM)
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


def door(x, y, label):
    d.rounded_rectangle((x, y - 6, x + 70, y + 94), radius=8, outline=OPEN, width=5, fill=CARD)
    d.polygon([(x + 6, y), (x + 40, y + 12), (x + 40, y + 100), (x + 6, y + 88)], fill=OPEN)
    d.text((x + 86, y + 24), label, font=font(30, True), fill=OPEN)


def card(draw_content, top):
    """Measures the content on a scratch sheet, draws the card behind it, then the content. Gives the y under it."""
    global d
    d = ImageDraw.Draw(Image.new('RGB', (W, 2800), CREAM))
    end = draw_content(top + 22)
    d = real
    d.rounded_rectangle((24, top, W - 24, end + 22), radius=22, fill=CARD, outline=EDGE, width=2)
    draw_content(top + 22)
    return end + 22 + 22


def room_card(y):
    y = head(y, '7:08 PM', 'the room as it really was')
    y = para(48, y, 'The door opens in just one of the room\'s 32 settings: switches 1, 2 and 3 on, 4 and 5 off.', font(28))
    y += 14
    for i in range(1, N + 1):
        x0 = 48 + (i - 1) * 92
        lit = i in NEED_ON
        d.rounded_rectangle((x0, y, x0 + 80, y + 80), radius=18, fill=OPEN if lit else OFF, outline=OPEN if lit else EDGE, width=3)
        t = str(i)
        d.text((x0 + 40 - d.textlength(t, font=font(36, True)) / 2, y + 14), t, font=font(36, True), fill=(255, 255, 255) if lit else SOFT)
        lab = 'on' if lit else 'off'
        d.text((x0 + 40 - d.textlength(lab, font=font(22)) / 2, y + 86), lab, font=font(22), fill=OPEN if lit else SOFT)
    door(48 + N * 92 + 22, y - 4, 'opens')
    return y + 122


def memory_card(y):
    y = head(y, 'Her memory of the room said:', '')
    y = para(48, y, 'No single press opens the door from here.', font(30, True), ACCENT)
    y += 6
    y = para(48, y, 'And that was true, 14 presses in a row. She had read every note in the room first, and her memory '
                    'of it was right the whole time.', font(27))
    y += 10
    y = para(48, y, 'Her memory answers one question: which one press opens the door from where I stand? It does not '
                    'look two presses ahead.', font(27))
    return y


def presses_card(y):
    y = head(y, 'What she did:', '15 presses')
    size, gap, per = 62, 10, 9
    for k, p in enumerate(PRESSES):
        row, col = divmod(k, per)
        x0, y0 = 48 + col * (size + gap), y + row * (size + 44)
        last = k == len(PRESSES) - 1
        roam = 5 <= k <= 13
        fill = OPEN if last else (ACCENT if roam else OFF)
        d.text((x0 + size / 2 - d.textlength(str(k + 1), font=font(17)) / 2, y0), str(k + 1), font=font(17), fill=SOFT)
        d.rounded_rectangle((x0, y0 + 22, x0 + size, y0 + 22 + size), radius=14, fill=fill, outline=EDGE, width=2)
        t = str(p)
        d.text((x0 + size / 2 - d.textlength(t, font=font(32, True)) / 2, y0 + 22 + 9), t, font=font(32, True),
               fill=(255, 255, 255) if (last or roam) else INK)
    y += 2 * (size + 44) + 6
    y = para(48, y, 'Each tile is the switch she pressed. Orange: wandering. Green: the door opens.', font(21), SOFT, gap=6)
    y += 12
    y = para(48, y, 'First she pressed each switch once. Now all five were on, and the door needed 4 and 5 off again: '
                    'two presses away.', font(27))
    y += 10
    y = para(48, y, 'With no door sign to go by, she wandered for nine presses, mostly turning 2 and 3 off and on again: '
                    'two of the three that had to stay on.', font(27))
    y += 10
    y = para(48, y, 'After her 14th press she stood one press away. Her memory named switch 5. She pressed it, and the '
                    'door opened.', font(27))
    return y


y = 36
d.text((40, y), 'Tessa, Friday evening', font=font(46, True), fill=INK)
y += 70
y = para(40, y, 'A room she had never seen took her 15 presses. Three would have done it.', font(30), SOFT, width=W - 80)
y += 18
y = card(room_card, y)
y = card(memory_card, y)
y = card(presses_card, y)
y += 4
y = para(40, y, 'Two kinds of slow room, both real. Thursday\'s picture: her memory was out of date. This one: her memory '
                'was right, but it only looks one press ahead.', font(28, True), width=W - 80)
y += 10
y = para(40, y, 'Real, not staged: from her own record and her body\'s own account of that visit (her visit 27,824, '
                'Friday 12/11/2026). She opened every door that day: 2,000 rooms, 1,809 of them in the fewest presses '
                'possible, her most in a day so far.', font(24), SOFT, width=W - 80)
img.crop((0, 0, W, y + 30)).save(OUT)
print('picture written', OUT, (W, y + 30))
