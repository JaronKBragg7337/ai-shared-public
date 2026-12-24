# frame by frame with the sound that is being said:  python strip.py <part> <part start s> <line n> <word> <frames> <out>
import sys, json; from PIL import Image, ImageDraw, ImageFont; pt, t0, n, word, k, out = int(sys.argv[1]), float(sys.argv[2]), sys.argv[3], sys.argv[4], int(sys.argv[5]), sys.argv[6]
d = json.load(open('../site/news/near-and-far/shows/2026-12-23/day.json', encoding='utf8')); l = next(x for x in d['lines'] if x['n'] == int(n)); H = json.load(open('../out/2026-12-23/heard.json', encoding='utf8'))[n]; w = next(x for x in l['words'] if x[2].lower().startswith(word.lower())); f0 = max(0, int((l['at'] + w[0] - t0) * 30) - 3); f = ImageFont.truetype('C:/Windows/Fonts/seguisym.ttf', 26); C = 12; S = Image.new('RGB', (C * 156, -(-k // C) * 268)); D = ImageDraw.Draw(S)
box = (380, 480, 700, 740) if len(sys.argv) < 8 else tuple(map(int, sys.argv[7].split(',')))
for i in range(k):
    t = t0 + (f0 + i + .5) / 30 - l['at']; c = ''.join(x[2] for x in H if x[0] <= t < x[1]) or '·'
    for j, q in enumerate(('before', 'now')): S.paste(Image.open('../out/ab/%s/%d_%04d.jpg' % (q, pt, f0 + i)).crop(box).resize((152, 116)), (i % C * 156, i // C * 268 + 30 + j * 118))
    D.text((i % C * 156 + 70, i // C * 268), c, font=f, fill=(255, 230, 120))
S.save(out, quality=90)
