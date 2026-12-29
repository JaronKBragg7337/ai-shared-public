# every word and little picture in the town, drawn by us: exr/signs.png (one sheet) + signs.json (places on it), exr/ghost_*.png (white on black, old paint on walls)
import json, math, os, random, numpy as np; from PIL import Image, ImageDraw, ImageFont, ImageFilter
H = 'C:/Users/lilli/AI-Shared/agents/dello/trike-battles/art/town'; O = H + '/exr/'; F = 'C:/Windows/Fonts/'; r = random.Random(5); nr = np.random.default_rng(5)
FT = dict(rock='ROCKEB.TTF', rockb='ROCKB.TTF', bod='BOD_B.TTF', post='BOD_PSTC.TTF', broad='BROADW.TTF', brush='BRUSHSCI.TTF', coop='COOPBL.TTF', play='PLAYBILL.TTF', gil='GILSANUB.TTF', gilb='GILB____.TTF', gou='GOUDOSB.TTF', geo='georgiab.ttf', imp='impact.ttf', gc='GILC____.TTF', stout='GOUDYSTO.TTF')
def ft(k, s): return ImageFont.truetype(F + FT[k], int(s))
def fit(s, k, w, h):
    z = h
    while z > 6:
        b = ft(k, z).getbbox(s)
        if b[2] - b[0] <= w and b[3] - b[1] <= h: return ft(k, z)
        z *= .96
    return ft(k, 8)
S = {}
def new(w, h, c): im = Image.new('RGB', (int(w), int(h)), c); return im, ImageDraw.Draw(im)
def word(d, box, s, k, c, sh=None, off=.05):
    x0, y0, x1, y1 = box; f = fit(s, k, x1 - x0, y1 - y0); m = ((x0 + x1) / 2, (y0 + y1) / 2); b = d.textbbox(m, s, font=f, anchor='mm'); dy = m[1] - (b[1] + b[3]) / 2; e = max(1, int((b[3] - b[1]) * off)); sh and d.text((m[0] + e, m[1] + dy + e), s, font=f, fill=sh, anchor='mm'); d.text((m[0], m[1] + dy), s, font=f, fill=c, anchor='mm')
def board(n, w, h, s, k, bg, fg, sh=None, line=None, sub=None, px=170, pad=.16):
    im, d = new(w * px, h * px, bg); W_, H_ = im.size
    if line: d.rectangle((H_ * .05, H_ * .05, W_ - H_ * .05, H_ - H_ * .05), outline=line, width=max(2, int(H_ * .03)))
    if sub: word(d, (H_ * .3, H_ * .10, W_ - H_ * .3, H_ * .66), s, k, fg, sh); word(d, (H_ * .6, H_ * .72, W_ - H_ * .6, H_ * .90), sub, 'gilb', fg)
    else: word(d, (H_ * .3, H_ * pad, W_ - H_ * .3, H_ * (1 - pad)), s, k, fg, sh)
    S[n] = im
board('garage', 6.0, .9, "PIKE'S GARAGE", 'rock', (150, 34, 26), (238, 226, 196), (60, 12, 10), (238, 226, 196))
board('hardware', 5.6, .85, 'FENN HARDWARE', 'rock', (30, 66, 48), (236, 214, 150), (10, 24, 18), (206, 170, 90))
board('bank', 5.4, .62, 'HARLOW SAVINGS BANK', 'gou', (172, 162, 142), (72, 62, 48), (206, 198, 180), None, pad=.2)
board('hotel', 6.0, .85, 'THE REDSTONE HOTEL', 'bod', (28, 34, 54), (226, 184, 92), (8, 10, 18), (190, 150, 70))
board('store', 5.7, .85, 'ORCHARD GENERAL STORE', 'coop', (226, 206, 160), (140, 44, 30), None, (140, 44, 30))
board('power', 6.0, .75, 'TOWN POWER HOUSE', 'gil', (52, 60, 62), (222, 214, 190), None, (222, 214, 190))
board('feed', 5.4, 1.0, 'MILLER FEED', 'rock', (226, 216, 190), (120, 30, 22), None, None)
board('diner', 5.4, .95, 'The Copper Spoon', 'brush', (24, 74, 78), (240, 176, 110), (8, 30, 32), (226, 226, 214), pad=.10)
board('clinic', 3.0, .55, "DOC AVERY'S", 'geo', (236, 234, 226), (40, 92, 84), None, (40, 92, 84))
board('press', 5.2, .85, 'THE DAILY LANTERN', 'bod', (24, 24, 26), (232, 224, 204), None, (178, 146, 80))
board('shop', 6.2, .95, 'VOSS MACHINE WORKS', 'gil', (34, 58, 88), (230, 222, 202), None, (230, 222, 202))
board('mill', 5.4, .75, 'CREEK GRAIN ELEVATOR', 'rockb', (232, 224, 200), (36, 40, 40), None, (36, 40, 40))
board('depot', 4.6, .75, 'CINDER CREEK', 'rockb', (236, 230, 212), (28, 26, 24), None, (28, 26, 24))
board('saw', 5.6, .9, 'TALLY SAWMILL', 'rock', (92, 64, 40), (238, 220, 170), (34, 22, 12), None)
board('water', 4.6, .75, 'WATER WORKS', 'gou', (36, 70, 84), (230, 226, 208), (12, 26, 32), (230, 226, 208))
board('theater', 5.8, .9, 'THE STAR THEATER', 'broad', (88, 20, 28), (244, 206, 110), (30, 6, 10), (244, 206, 110))
def marquee():
    im, d = new(5.2 * 170, 1.1 * 170, (236, 230, 212)); W_, H_ = im.size
    for i in range(1, 3): d.line((0, H_ * i / 3, W_, H_ * i / 3), fill=(190, 184, 166), width=3)
    for j, s in enumerate(('LAST SHOW TONIGHT', 'THE LONG WALK HOME', 'ALL SEATS 25')):
        f = ft('gilb', H_ * .27); x = W_ * .5 - d.textlength(s, font=f) / 2
        for ch in s: d.text((x, H_ * (j + .5) / 3 + r.uniform(-3, 3)), ch, font=f, fill=(24, 22, 22) if j != 1 else (150, 26, 24), anchor='lm'); x += d.textlength(ch, font=f)
    S['marquee'] = im
marquee()
def blade(n, s, k, bg, fg, w=.95, h=4.2):
    im, d = new(w * 150, h * 150, bg); W_, H_ = im.size; d.rectangle((8, 8, W_ - 9, H_ - 9), outline=fg, width=5); c = (H_ - 40) / len(s)
    for i, ch in enumerate(s): word(d, (22, 20 + c * i + 8, W_ - 22, 20 + c * (i + 1) - 8), ch, k, fg, tuple(v // 3 for v in bg))
    S[n] = im
blade('bladehotel', 'HOTEL', 'rock', (128, 28, 24), (244, 226, 180)); blade('bladestar', 'STAR', 'broad', (36, 30, 70), (246, 208, 104))
for n, s, bg, fg, w, h, k in (('open', 'OPEN', (30, 84, 60), (240, 234, 214), .5, .24, 'gil'), ('closed', 'CLOSED', (150, 34, 28), (240, 234, 214), .5, .24, 'gil'), ('tickets', 'TICKETS', (236, 226, 196), (126, 26, 26), 1.4, .34, 'rock'), ('baggage', 'BAGGAGE', (236, 226, 196), (30, 40, 60), 1.6, .34, 'rockb'), ('office', 'OFFICE', (236, 226, 196), (30, 40, 60), .9, .24, 'rockb'), ('phone', 'TELEPHONE', (30, 50, 90), (240, 234, 214), .9, .2, 'gilb'), ('paint', 'PAINT', (226, 160, 40), (40, 30, 24), 1.3, .3, 'coop'), ('tools', 'TOOLS', (40, 60, 90), (236, 226, 196), 1.3, .3, 'coop'), ('nails', 'NAILS BY THE POUND', (60, 44, 30), (230, 206, 150), 2.0, .28, 'rockb'), ('fresh', 'FRESH TODAY', (60, 96, 48), (240, 232, 206), 1.6, .3, 'coop'), ('cold', 'ICE COLD', (30, 80, 130), (240, 244, 244), 2.4, .34, 'coop'), ('vaultn', 'VAULT', (50, 44, 34), (220, 184, 104), .9, .22, 'gou'), ('tellers', 'TELLER', (50, 44, 34), (220, 184, 104), .8, .18, 'gou'), ('front', 'FRONT DESK', (60, 32, 22), (226, 186, 104), 1.4, .22, 'gou'), ('candy', 'CANDY', (150, 30, 40), (246, 222, 150), 1.6, .34, 'broad'), ('danger', 'HIGH VOLTAGE', (236, 196, 40), (24, 24, 24), 1.4, .34, 'gil'), ('gas', 'GAS', (236, 230, 214), (150, 30, 26), .6, .3, 'gil'), ('seats25', 'SEATS 25', (126, 26, 26), (246, 222, 150), 1.0, .24, 'rockb'), ('mainst', 'MAIN STREET', (28, 74, 56), (240, 238, 226), 1.2, .22, 'gilb'), ('millst', 'MILL STREET', (28, 74, 56), (240, 238, 226), 1.2, .22, 'gilb'), ('hay', 'OATS  CORN  BRAN', (222, 210, 180), (60, 44, 30), 2.4, .34, 'rockb'), ('nosmoke', 'NO SMOKING', (236, 230, 214), (160, 30, 26), 1.0, .26, 'gilb')): board(n, w, h, s, k, bg, fg, None, fg, px=220)
def paper(w, h, c=(226, 216, 190)): return new(w, h, c)
im, d = new(1.3 * 170, 1.06 * 170, (236, 230, 212)); word(d, (12, 14, 209, 66), 'TONIGHT', 'gilb', (24, 22, 22)); word(d, (12, 70, 209, 116), 'AT 8', 'gilb', (150, 26, 24)); word(d, (12, 122, 209, 168), 'STAR', 'gilb', (24, 22, 22)); S['mside'] = im
board('roadout', 2.4, .8, 'ROAD CLOSED', 'gil', (226, 170, 40), (28, 26, 24), None, (28, 26, 24))
def dial(n, k, face=(236, 230, 212), ink=(26, 26, 28), z=190):
    im, d = new(z, z, (44, 42, 40)); d.ellipse((3, 3, z - 4, z - 4), fill=(120, 96, 50)); d.ellipse((13, 13, z - 14, z - 14), fill=face); c = z / 2
    if k == 'clock':
        for i in range(12): a = i / 12 * math.tau; q = .80 if i % 3 else .70; d.line((c + math.sin(a) * c * .86, c - math.cos(a) * c * .86, c + math.sin(a) * c * q, c - math.cos(a) * c * q), fill=ink, width=5 if i % 3 == 0 else 3)
        for a, l, w in ((2.05, .45, 7), (4.4, .68, 5)): d.line((c, c, c + math.sin(a) * c * l, c - math.cos(a) * c * l), fill=ink, width=w)
    else:
        for i in range(21): a = math.radians(-130 + 13 * i); q = .82 if i % 5 else .72; d.line((c + math.sin(a) * c * .88, c - math.cos(a) * c * .88, c + math.sin(a) * c * q, c - math.cos(a) * c * q), fill=ink if i < 16 else (170, 30, 26), width=4 if i % 5 == 0 else 2)
        a = math.radians(k); d.line((c - math.sin(a) * c * .15, c + math.cos(a) * c * .15, c + math.sin(a) * c * .72, c - math.cos(a) * c * .72), fill=(150, 26, 22), width=5)
    d.ellipse((c - 9, c - 9, c + 9, c + 9), fill=ink); S[n] = im
dial('clock', 'clock'); [dial('dial%d' % i, a) for i, a in enumerate((-120, -60, 20, 88))]
def labels():
    P = [(172, 40, 32), (40, 92, 60), (226, 170, 50), (36, 66, 112), (232, 224, 200), (120, 60, 32), (90, 30, 60), (60, 120, 130)]
    for i in range(16):
        c = P[i % 8]; c2 = P[(i * 3 + 4) % 8]; c2 = P[(i + 4) % 8] if c2 == c else c2; im, d = new(120, 90, c); t = i % 4
        if t == 0: d.rectangle((0, 30, 120, 62), fill=c2); d.ellipse((42, 26, 78, 66), fill=(236, 228, 204))
        elif t == 1: d.ellipse((24, 12, 96, 78), fill=c2); d.ellipse((40, 26, 80, 64), fill=c)
        elif t == 2: d.polygon([(0, 90), (120, 0), (120, 40), (0, 130)], fill=c2); d.rectangle((14, 14, 106, 34), fill=(236, 228, 204))
        else: d.rectangle((10, 10, 110, 80), outline=c2, width=6); d.rectangle((28, 36, 92, 54), fill=c2)
        S['can%d' % i] = im
labels()
def poster(n, title, pal, kind):
    im, d = new(300, 440, pal[0]); 
    for y in range(300): t = y / 300; d.line((0, y, 300, y), fill=tuple(int(a + (b - a) * t) for a, b in zip(pal[0], pal[1])))
    if kind == 'valley': d.ellipse((170, 50, 240, 120), fill=(250, 226, 160)); d.polygon([(0, 260), (70, 120), (130, 230), (200, 100), (300, 250), (300, 320), (0, 320)], fill=pal[2]); d.rectangle((128, 210, 160, 300), fill=(20, 18, 18)); d.ellipse((130, 180, 158, 212), fill=(20, 18, 18)); d.polygon([(118, 196), (170, 196), (156, 180), (132, 180)], fill=(20, 18, 18))
    if kind == 'moon': d.ellipse((80, 40, 220, 180), fill=(244, 238, 214)); d.rectangle((0, 250, 300, 320), fill=pal[2]); [d.rectangle((x, 215 - x % 40, x + 26, 260), fill=pal[2]) for x in range(10, 290, 46)]
    if kind == 'ferry': d.polygon([(40, 240), (260, 240), (230, 285), (70, 285)], fill=pal[2]); d.rectangle((90, 190, 210, 240), fill=(236, 228, 204)); d.rectangle((140, 130, 165, 190), fill=(150, 30, 26)); [d.arc((x, 280, x + 60, 310), 0, 180, fill=(236, 228, 204), width=4) for x in range(0, 300, 60)]
    if kind == 'robot': d.rectangle((95, 110, 205, 210), fill=pal[2]); d.rectangle((115, 60, 185, 106), fill=pal[2]); d.ellipse((128, 74, 146, 92), fill=(250, 220, 120)); d.ellipse((156, 74, 174, 92), fill=(250, 220, 120)); d.rectangle((60, 116, 90, 230), fill=pal[2]); d.rectangle((210, 116, 240, 230), fill=pal[2]); d.rectangle((105, 214, 140, 310), fill=pal[2]); d.rectangle((160, 214, 195, 310), fill=pal[2])
    d.rectangle((0, 318, 300, 440), fill=pal[3]); a, b = title; word(d, (18, 330, 282, 376), a, 'rock', pal[4]); word(d, (18, 382, 282, 428), b, 'rock', pal[4]); S[n] = im
poster('poster0', ('THE IRON', 'VALLEY'), ((214, 120, 60), (240, 200, 130), (96, 44, 34), (60, 24, 22), (246, 220, 150)), 'valley'); poster('poster1', ('MOON OVER', 'THE MESA'), ((20, 30, 66), (60, 80, 130), (14, 16, 34), (20, 22, 46), (240, 232, 204)), 'moon'); poster('poster2', ('THE LAST', 'FERRY'), ((120, 170, 180), (220, 226, 206), (40, 60, 74), (236, 226, 196), (150, 30, 26)), 'ferry'); poster('poster3', ('THE TALL', 'MACHINE'), ((196, 60, 40), (240, 170, 80), (46, 44, 50), (240, 226, 190), (30, 28, 30)), 'robot')
im, d = paper(260, 380, (232, 230, 220)); y = 20
for i, (s, z) in enumerate((('E', 80), ('F P', 62), ('T O Z', 46), ('L P E D', 34), ('P E C F D', 24), ('E D F C Z P', 17), ('F E L O P Z D', 12))): d.text((130, y + z / 2), s, font=ft('gilb', z), fill=(20, 20, 22), anchor='mm'); y += z + 14
S['eyes'] = im
im = Image.new('L', (420, 300), 8); d = ImageDraw.Draw(im); g = lambda L, w, c=190: d.line(L, fill=c, width=w, joint='curve')
g([(120, 290), (125, 230)], 22, 150); g([(148, 290), (146, 232)], 20, 150)
for i, (a, l) in enumerate(((-.62, 78), (-.24, 112), (0, 122), (.24, 110), (.80, 70))):
    x, y = 134 + (i - 2) * 13, 216
    for k in range(4): L = l * (.42, .27, .18, .13)[k]; x2, y2 = x + math.sin(a) * L, y - math.cos(a) * L; g([(x, y), (x2, y2)], 10 - k * 2, 205); d.ellipse((x2 - 5, y2 - 5, x2 + 5, y2 + 5), fill=225); x, y = x2 + math.sin(a) * 3, y2 - math.cos(a) * 3
g([(300, 30), (300, 270)], 16, 170); [d.arc((250 - i, 40 + i * 24, 350 + i, 90 + i * 24), 200, 340, fill=165, width=6) for i in range(8)]; a = np.asarray(im.filter(ImageFilter.GaussianBlur(1.6)), float) / 255; S['xray'] = Image.fromarray(np.clip(np.stack([30 + a * 190, 44 + a * 205, 56 + a * 199], 2), 0, 255).astype(np.uint8))
im, d = paper(420, 560); word(d, (20, 14, 400, 66), 'THE DAILY LANTERN', 'bod', (26, 24, 24)); d.line((20, 74, 400, 74), fill=(40, 36, 34), width=3); word(d, (24, 84, 396, 130), 'WHOLE TOWN MOVES ON', 'rockb', (26, 24, 24)); d.rectangle((24, 144, 250, 300), fill=(120, 112, 98)); d.polygon([(24, 300), (90, 220), (150, 260), (200, 200), (250, 270), (250, 300)], fill=(70, 64, 56))
for cx, y0 in ((24, 316), (152, 316), (280, 144)): [d.line((cx, y, cx + (116 if r.random() > .15 else 70), y), fill=(90, 84, 76), width=3) for y in range(y0, 540, 9)]
S['news'] = im
im, d = new(700, 420, (28, 34, 32)); d.rectangle((6, 6, 693, 413), outline=(150, 110, 60), width=10); word(d, (40, 24, 660, 84), 'TODAY AT THE SPOON', 'brush', (240, 200, 130)); 
for i, (a, b) in enumerate((('Two eggs', '35'), ('Pancakes', '30'), ('Chili bowl', '45'), ('Hot melt', '50'), ('Apple pie', '20'), ('Coffee', '5'))): x = 50 + i // 3 * 330; y = 130 + i % 3 * 84; d.text((x, y), a, font=ft('gilb', 38), fill=(232, 226, 206)); d.text((x + 270, y), b, font=ft('gilb', 38), fill=(240, 176, 110), anchor='ra')
S['menu'] = im
im, d = new(760, 460, (24, 26, 28)); d.rectangle((5, 5, 754, 454), outline=(140, 104, 60), width=9); word(d, (40, 22, 720, 74), 'TRAINS', 'rockb', (236, 228, 204))
for i, (a, b, c) in enumerate((('7:10', 'Mesa Junction', 'gone'), ('9:45', 'Dry Fork', 'gone'), ('12:20', 'Lark City', 'gone'), ('4:05', 'Mesa Junction', 'late'), ('8:30', 'Night Mail', 'late'))): y = 106 + i * 66; d.line((30, y - 10, 730, y - 10), fill=(70, 70, 70), width=2); d.text((40, y), a, font=ft('gilb', 40), fill=(236, 228, 204)); d.text((200, y), b, font=ft('gilb', 40), fill=(236, 228, 204)); d.text((715, y), c, font=ft('gilb', 40), fill=(230, 150, 70), anchor='ra')
S['trains'] = im
def juke():
    im, d = new(300, 480, (70, 34, 24)); d.pieslice((14, 14, 286, 286), 180, 360, fill=(236, 150, 60)); d.rectangle((14, 150, 286, 466), fill=(236, 150, 60)); d.pieslice((40, 40, 260, 260), 180, 360, fill=(180, 40, 50)); d.rectangle((40, 150, 260, 440), fill=(180, 40, 50)); d.pieslice((62, 62, 238, 238), 180, 360, fill=(246, 226, 170)); d.rectangle((62, 150, 238, 230), fill=(246, 226, 170)); [d.rectangle((74, 156 + i * 17, 226, 168 + i * 17), fill=(250, 246, 230) if i % 2 else (210, 224, 220)) for i in range(4)]; d.ellipse((110, 86, 190, 150), fill=(24, 24, 26)); d.ellipse((140, 108, 160, 128), fill=(200, 60, 40)); [d.line((70 + i * 20, 260, 70 + i * 20, 424), fill=(240, 190, 90), width=7) for i in range(9)]; [d.ellipse((20, 170 + i * 48, 36, 186 + i * 48), fill=(250, 240, 200)) for i in range(6)]; [d.ellipse((264, 170 + i * 48, 280, 186 + i * 48), fill=(250, 240, 200)) for i in range(6)]; S['juke'] = im
juke()
im, d = new(260, 420, (170, 36, 30)); d.rectangle((20, 24, 240, 170), fill=(236, 230, 212)); d.rectangle((40, 44, 220, 96), fill=(28, 28, 30)); d.text((130, 70), '12.4', font=ft('gilb', 46), fill=(240, 234, 216), anchor='mm'); d.text((130, 134), 'GALLONS', font=ft('gilb', 28), fill=(40, 36, 34), anchor='mm'); d.ellipse((60, 210, 200, 350), fill=(236, 226, 190)); word(d, (76, 250, 184, 310), 'GAS', 'gil', (150, 30, 26)); S['pump'] = im
im, d = new(420, 300, (196, 178, 140)); d.rectangle((8, 8, 411, 291), outline=(90, 66, 40), width=6); [d.line([(30 + i * 13, 200 - 60 * math.sin(i * .3) - i * 2) for i in range(29)], fill=(60, 110, 140), width=6)]; d.line((20, 90, 400, 120), fill=(60, 50, 44), width=5); [d.line((30 + i * 18, 84 + i * 1.4, 30 + i * 18, 100 + i * 1.4), fill=(60, 50, 44), width=3) for i in range(21)]; [d.rectangle((x, y, x + 14, y + 12), fill=(150, 40, 34)) for x, y in ((150, 130), (180, 134), (205, 128), (168, 156), (230, 150), (196, 170))]; word(d, (230, 220, 396, 256), 'CINDER CREEK', 'rockb', (50, 40, 34)); S['map'] = im
im, d = new(240, 320, (236, 230, 214)); d.rectangle((0, 0, 240, 130), fill=(120, 150, 150)); d.polygon([(0, 130), (60, 60), (120, 110), (170, 40), (240, 130)], fill=(90, 100, 80)); d.text((120, 152), 'OCTOBER', font=ft('gilb', 26), fill=(150, 30, 26), anchor='mm'); [d.text((28 + i % 7 * 31, 186 + i // 7 * 27), str(i + 1), font=ft('gilb', 17), fill=(30, 28, 28), anchor='mm') for i in range(31)]; [d.line((20 + i % 7 * 31, 178 + i // 7 * 27, 38 + i % 7 * 31, 194 + i // 7 * 27), fill=(170, 40, 30), width=3) for i in range(17)]; S['calendar'] = im
def quilt(n, C):
    im, d = new(256, 256, C[0]); [d.polygon([(x, y), (x + 32, y), (x, y + 32)], fill=C[1 + (x // 32 + y // 32) % (len(C) - 1)]) for x in range(0, 256, 32) for y in range(0, 256, 32)]; S[n] = im
quilt('rug', [(110, 30, 28), (150, 110, 60), (60, 40, 44)])
im, d = new(512, 512, (96, 26, 26)); d.rectangle((18, 18, 493, 493), outline=(200, 160, 90), width=8); d.rectangle((46, 46, 465, 465), outline=(40, 30, 40), width=14); [d.ellipse((256 - q, 256 - q, 256 + q, 256 + q), outline=c, width=12) for q, c in ((170, (200, 160, 90)), (120, (40, 40, 60)), (70, (200, 160, 90)), (26, (180, 90, 60)))]; [d.polygon([(256 + 200 * math.cos(a), 256 + 200 * math.sin(a)), (256 + 216 * math.cos(a + .1), 256 + 216 * math.sin(a + .1)), (256 + 232 * math.cos(a), 256 + 232 * math.sin(a)), (256 + 216 * math.cos(a - .1), 256 + 216 * math.sin(a - .1))], fill=(200, 160, 90)) for a in [i / 16 * math.tau for i in range(16)]]; S['rug'] = im
def goods(n, seed, rows=1):   # a shelf seen from the front: tins, boxes, jars
    q = random.Random(seed); im, d = new(620, 110, (52, 42, 32)); x = 4; P = [(172, 40, 32), (40, 92, 60), (226, 170, 50), (36, 66, 112), (232, 224, 200), (120, 60, 32), (60, 120, 130), (200, 110, 40)]
    while x < 600:
        w = q.randint(22, 46); h = q.randint(48, 98); c = q.choice(P); c2 = q.choice([p for p in P if p != c]); m = q.randint(1, 4)
        if q.random() < .12: x += w; continue
        for k in range(m):
            if x + w > 616: break
            d.rectangle((x, 108 - h, x + w - 2, 108), fill=c); d.rectangle((x, 108 - h * .7, x + w - 2, 108 - h * .3), fill=c2); d.line((x, 108 - h, x + w - 2, 108 - h), fill=tuple(min(255, int(v * 1.3)) for v in c), width=3); d.line((x + w - 3, 108 - h, x + w - 3, 108), fill=tuple(int(v * .5) for v in c), width=3); x += w
    S[n] = im
[goods('goods%d' % i, 20 + i) for i in range(6)]
def spines(n, seed):
    q = random.Random(seed); im, d = new(300, 90, (40, 30, 24)); x = 2
    while x < 292: w = q.randint(8, 20); h = q.randint(60, 86); d.rectangle((x, 90 - h, x + w - 2, 90), fill=q.choice([(120, 36, 30), (40, 60, 84), (70, 86, 60), (170, 140, 86), (60, 40, 50), (196, 184, 156)])); x += w
    S[n] = im
spines('books', 4)
im, d = new(300, 200, (58, 46, 36)); [(d.rectangle((6 + i % 6 * 49, 6 + i // 6 * 48, 50 + i % 6 * 49, 49 + i // 6 * 48), fill=(82, 64, 46)), d.ellipse((22 + i % 6 * 49, 20 + i // 6 * 48, 34 + i % 6 * 49, 32 + i // 6 * 48), fill=(200, 170, 96)) if r.random() > .25 else None) for i in range(24)]; S['keys'] = im
im, d = new(300, 80, (70, 50, 34)); [(d.rectangle((3 + i % 10 * 30, 3 + i // 10 * 26, 29 + i % 10 * 30, 26 + i // 10 * 26), fill=(98, 72, 48)), d.rectangle((9 + i % 10 * 30, 7 + i // 10 * 26, 23 + i % 10 * 30, 14 + i // 10 * 26), fill=(226, 216, 190)), d.ellipse((14 + i % 10 * 30, 17 + i // 10 * 26, 19 + i % 10 * 30, 22 + i // 10 * 26), fill=(180, 150, 90))) for i in range(30)]; S['drawers'] = im
# ---- pack the sheet
SZ = 4096; sh = Image.new('RGB', (SZ, SZ), (90, 80, 66)); x = y = row = 0; J = {}
for n, im in sorted(S.items(), key=lambda q: -q[1].height):
    w, h = im.size
    if x + w + 8 > SZ: x = 0; y += row + 8; row = 0
    sh.paste(im, (x, y)); J[n] = [(x + 1) / SZ, 1 - (y + h - 1) / SZ, (x + w - 1) / SZ, 1 - (y + 1) / SZ, w / h]; x += w + 8; row = max(row, h)
print('sheet used', y + row, 'of', SZ); assert y + row < SZ; sh.save(O + 'signs.png'); json.dump(J, open(O + 'signs.json', 'w'))
def ghost(n, rows, w, h, px=130):
    im = Image.new('L', (int(w * px), int(h * px)), 0); d = ImageDraw.Draw(im); y = 0
    for s, k, f in rows: word(d, (im.width * .03, (y + f * .08) * im.height, im.width * .97, (y + f * .92) * im.height), s, k, 255); y += f
    im.save(O + 'ghost_%s.png' % n)
ghost('garage', [('TIRES', 'rock', .5), ('OIL & REPAIRS', 'gil', .5)], 9, 3); ghost('hotel', [('REDSTONE HOTEL', 'rock', .55), ('ROOMS BY THE WEEK', 'gil', .45)], 10, 3); ghost('cinema', [('STAR', 'broad', 1.0)], 9, 3.4); ghost('power', [('POWER & LIGHT', 'gil', 1.0)], 11, 1.8); ghost('mill', [('CREEK', 'rock', .5), ('GRAIN', 'rock', .5)], 9, 5); ghost('feed', [('MILLER', 'rock', .5), ('HAY & FEED', 'rock', .5)], 10, 3.4); ghost('shop', [('VOSS', 'gil', 1.0)], 8, 2.6); ghost('store', [('ORCHARD', 'coop', .6), ('FRUIT & FLOUR', 'gil', .4)], 9, 2.6); ghost('water', [('CINDER CREEK', 'gil', 1.0)], 10.4, 1.5); ghost('tower', [('CINDER CREEK', 'gil', 1.0)], 17.3, 1.9, 120)
