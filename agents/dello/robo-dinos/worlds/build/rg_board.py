# a workshop drawing of a robot, our own lines -> exr/rg_plan.png (white on black)
import os, math; from PIL import Image, ImageDraw, ImageFont
O = os.path.dirname(os.path.abspath(__file__)) + '/../exr/'; W, H = 1280, 720; S = 2; im = Image.new('L', (W * S, H * S)); d = ImageDraw.Draw(im); P = lambda pts: [(x * S, y * S) for x, y in pts]
def ln(pts, w=3, close=False): d.line(P(pts + pts[:1] if close else pts), fill=255, width=w * S, joint='curve')
def circ(x, y, r, w=3): d.ellipse([(x - r) * S, (y - r) * S, (x + r) * S, (y + r) * S], outline=255, width=w * S)
for x in range(0, W, 40): d.line(P([(x, 0), (x, H)]), fill=38, width=S)
for y in range(0, H, 40): d.line(P([(0, y), (W, y)]), fill=38, width=S)
d.rectangle([14 * S, 14 * S, (W - 14) * S, (H - 14) * S], outline=255, width=3 * S)
ln([(930, 170), (1010, 150), (1100, 175), (1130, 215), (1120, 235), (1010, 240), (965, 262), (930, 235)], close=True); ln([(1000, 262), (1105, 258), (1118, 242)]); [ln([(1020 + i * 16, 240), (1026 + i * 16, 254), (1032 + i * 16, 240)], 2) for i in range(6)]; circ(1000, 190, 10)
ln([(930, 175), (870, 225), (800, 262), (640, 262), (520, 290), (330, 290), (130, 262)]); ln([(130, 262), (330, 325), (500, 372), (600, 430), (760, 430), (850, 360), (930, 262)]); [ln([(x, 268 + (430 - x) * .02 if x < 430 else 275), (x - 8, 330 + (x - 200) * .10)], 2) for x in range(220, 600, 48)]; [ln([(640 + i * 55, 264), (650 + i * 55, 428)], 2) for i in range(4)]
circ(620, 385, 44); circ(620, 385, 18); ln([(600, 425), (640, 520), (560, 590), (585, 636)]); ln([(655, 415), (690, 515), (605, 590), (620, 636)]); circ(664, 520, 20); circ(583, 592, 15); ln([(560, 640), (600, 626), (690, 640)], 4); ln([(820, 385), (850, 430), (890, 425)]); circ(822, 385, 14)
for a, b, y in ((130, 1130, 672),): ln([(a, y), (b, y)], 2); [ln([(x, y - 10), (x, y + 10)], 2) for x in (a, b)]
ln([(1190, 150), (1190, 640)], 2); [ln([(1180, y), (1200, y)], 2) for y in (150, 640)]; f = ImageFont.truetype('C:/Windows/Fonts/bahnschrift.ttf', 30 * S); d.text((600 * S, 652 * S), '12.6', font=f, fill=255, anchor='mm'); d.text((1222 * S, 395 * S), '5.8', font=f, fill=255, anchor='mm'); im.resize((W, H), Image.LANCZOS).save(O + 'rg_plan.png')
