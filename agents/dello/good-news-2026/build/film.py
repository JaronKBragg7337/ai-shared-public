"""Puts the film together: pictures + captions + who reported it + sound.   python film.py tall|wide [lo]"""
import json, os, sys, subprocess, math
from PIL import Image, ImageDraw, ImageFont, ImageFilter
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); SH = sys.argv[1]; LO = '_lo' if 'lo' in sys.argv else ''; FPS = 24; V = json.load(open(R + '/out/voice.json', encoding='utf8')); L = V['lines']; T = SH == 'tall'; W, H = (1080, 1920) if T else (1920, 1080)
S = {}; order = []
for l in L:
    if l['s'] not in S: S[l['s']] = [l['at'] - .30, 0]; order.append(l['s'])
S['open'][0] = 0.
for a, b in zip(order, order[1:]): S[a][1] = S[b][0]
S[order[-1]][1] = V['length']; S = {k: (round(a * FPS), round(b * FPS)) for k, (a, b) in S.items()}
F = lambda w, s: ImageFont.truetype(R + '/build/fredoka%d.ttf' % w, s)
INK = (38, 48, 79); CREAM = (252, 245, 229)
def paper(w, h, col=CREAM, r=14, seed=0):          # a strip of paper with a soft shadow
    import random; q = random.Random(seed); m = 40; im = Image.new('RGBA', (w + 2 * m, h + 2 * m), (0, 0, 0, 0)); j = lambda: q.uniform(-2.2, 2.2); P = []
    for x0, y0, x1, y1 in ((m, m, m + w, m), (m + w, m, m + w, m + h), (m + w, m + h, m, m + h), (m, m + h, m, m)): n = max(3, int(math.hypot(x1 - x0, y1 - y0) / 60)); P += [(x0 + (x1 - x0) * i / n + j(), y0 + (y1 - y0) * i / n + j()) for i in range(n)]
    sh = Image.new('RGBA', im.size, (0, 0, 0, 0)); ImageDraw.Draw(sh).polygon([(x + 3, y + 9) for x, y in P], fill=(14, 12, 34, 135)); sh = sh.filter(ImageFilter.GaussianBlur(10)); big = Image.new('L', (im.width * 2, im.height * 2), 0); ImageDraw.Draw(big).polygon([(x * 2, y * 2) for x, y in P], fill=255); mask = big.resize(im.size, Image.LANCZOS)
    noise = Image.effect_noise(im.size, 14).point(lambda v: max(0, min(255, 128 + (v - 128)))); base = Image.new('RGB', im.size, col); g = Image.merge('RGB', [noise] * 3); body = Image.blend(base, g, .045).convert('RGBA'); body.putalpha(mask); return Image.alpha_composite(sh, body), m
def strip(lines, size, wt=700, pad=(34, 20), col=CREAM, ink=INK, seed=0, small=None, gap=1.14):
    f = F(wt, size); fs = F(500, small) if small else None; fo = [f] + [fs or f] * (len(lines) - 1); ws = [ft.getlength(t) for ft, t in zip(fo, lines)]; hs = [int(ft.size * gap) for ft in fo]; w = int(max(ws)) + 2 * pad[0]; h = sum(hs) + 2 * pad[1]; im, m = paper(w, h, col, seed=seed); d = ImageDraw.Draw(im); y = m + pad[1]
    for t, ft, x, hh in zip(lines, fo, ws, hs): d.text((m + pad[0] if small else m + (w - x) / 2, y + hh / 2), t, font=ft, fill=ink if ft is f else tuple(int(a * .8 + 50) for a in ink), anchor='lm'); y += hh
    return im, m
# captions: short pieces that follow the voice, broken where a person would breathe
MAXC = 21 if T else 34; CAP = []
for l, sl in zip(L, json.load(open(R + '/script.json', encoding='utf8'))['lines']):
    k = -1; st = []
    for c in sl['c']: tx, w0 = c.split('@'); k = next(i for i in range(k + 1, len(l['words'])) if l['words'][i][2].lower().startswith(w0.lower())); st.append((tx, l['at'] + l['words'][k][0] - .06))
    for a, (tx, t0) in enumerate(st):
        W_ = tx.split(); best = [tx] if len(tx) <= MAXC else min(([' '.join(W_[:i]), ' '.join(W_[i:])] for i in range(1, len(W_))), key=lambda p: max(len(p[0]), len(p[1]))); CAP.append([t0, st[a + 1][1] if a + 1 < len(st) else l['at'] + l['dur'] + .28, best, l['s']])
for a, b in zip(CAP, CAP[1:]): a[1] = min(a[1], b[0])
for c in CAP: c[1] = min(c[1], S[c[3]][1] / FPS if c is [x for x in CAP if x[3] == c[3]][-1] else c[1])
CI = [strip(c[2], 62 if T else 50, seed=i) for i, c in enumerate(CAP)]
TAG = [('street', 'grow', ['Reported by the Associated Press', 'Planted in spring 2025'], (232, 244, 224)), ('lights', 'home', ['Reported by FOX 10 Phoenix', 'December 2026'], (255, 232, 214)), ('square', 'square', ['Reported by NY1 and the Times Square Alliance', 'December 2026'], (226, 234, 255))]
TI = [(S[a][0], S[b][1], *strip(t, 33 if T else 30, 700, (24, 14), c, seed=50 + i, small=27 if T else 25)) for i, (a, b, t, c) in enumerate(TAG)]
def card():
    A = [('Heartbeat Observatory', 700, 64 if T else 50, INK), ('heartbeatobservatory.com', 700, 42 if T else 34, (200, 72, 50)), ('', 500, 10, INK)] + [(t, 500, 28 if T else 23, (74, 80, 108)) for t in (('Idea by Jaron. Written, drawn and scored by Dello,', 'an AI (Claude Opus 5.6). Voice: a computer voice.', 'Music: “Auld Lang Syne,” traditional.', 'These are drawings, not photos of the real events.') if T else ('Idea by Jaron. Written, drawn and scored by Dello, an AI (Claude Opus 5.6). Voice: a computer voice.', 'Music: “Auld Lang Syne,” traditional. These are drawings, not photos of the real events.'))]
    hs = [int(s * 1.26) for _, _, s, _ in A]; w = 860 if T else 1200; h = sum(hs) + (64 if T else 44); im, m = paper(w, h, seed=99); d = ImageDraw.Draw(im); y = m + (30 if T else 20)
    for (t, wt, s, c), hh in zip(A, hs): d.text((m + w / 2, y + hh / 2), t, font=F(wt, s), fill=c, anchor='mm'); y += hh
    return im, m
CARD = card(); pop = lambda x, k=.9: 1 if x >= 1 else 0 if x <= 0 else 1 + (k + 1) * (x - 1) ** 3 + k * (x - 1) ** 2  # slides in, goes a hair too far once, settles (the old springy one shook at 24 pictures a second)
def paste(fr, im, cx, cy, sc=1., rot=0.):
    if sc != 1. or rot: im = im.rotate(rot, Image.BICUBIC, expand=True) if rot else im; im = im.resize((max(1, int(im.width * sc)), max(1, int(im.height * sc))), Image.BICUBIC) if sc != 1. else im
    fr.paste(im, (int(cx - im.width / 2), int(cy - im.height / 2)), im)
def frame(n):
    s = next(k for k in order if S[k][0] <= n < S[k][1]) if n < S[order[-1]][1] else order[-1]; k = n - S[s][0] + 1; p = R + '/out/%s%s/%s/%04d.jpg' % (SH, LO, s, k)
    fr = Image.open(p).convert('RGB') if os.path.exists(p) else Image.new('RGB', (W, H), (60, 20, 60)); fr = fr.resize((W, H), Image.BICUBIC) if fr.size != (W, H) else fr; t = n / FPS
    for i, (c, (im, m)) in enumerate(zip(CAP, CI)):
        if c[0] <= t < c[1]: u = (t - c[0]) / .30; paste(fr, im, W / 2, H * (.79 if T else .875), .90 + .10 * pop(u), (-.7, .6, -.4)[i % 3])
    for a, b, im, m in TI:
        if a <= n < b: u = min(1, max(0, (n - a) / FPS / .45)); o = min(1, (b - n) / 5); x = (54 if T else 60) - m; y = (190 if T else 54) - m; fr.paste(im, (int(x - (1 - pop(u)) * 760), int(y)), im)
    a, b = S['end']; u = (n - a) / FPS - 1.15
    if s == 'end' and u > 0: paste(fr, CARD[0], W / 2, H * (.775 if T else .815) + (1 - pop(u / .9)) * 700)
    if n > V['length'] * FPS - 14: fr = Image.blend(fr, Image.new('RGB', (W, H), (10, 12, 30)), min(1, (n - (V['length'] * FPS - 14)) / 13))
    return fr
if __name__ == '__main__':
    if 'at' in sys.argv:
        for x in sys.argv[sys.argv.index('at') + 1].split(','): frame(int(float(x) * FPS)).save(R + '/looks/film_%s_%s.jpg' % (SH, x), quality=90)
        print([(round(c[0], 2), round(c[1], 2), ' / '.join(c[2])) for c in CAP]); sys.exit()
    N = S[order[-1]][1]; o = R + '/out/good-news-2026-%s%s.mp4' % (SH, LO); P = subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', '%dx%d' % (W, H), '-r', str(FPS), '-i', '-', '-i', R + '/out/mix.m4a', '-map', '0:v', '-map', '1:a', '-c:v', 'libx264', '-preset', 'medium', '-crf', '19' if not LO else '26', '-pix_fmt', 'yuv420p', '-profile:v', 'high', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-colorspace', 'bt709', '-c:a', 'copy', '-movflags', '+faststart', '-metadata', 'title=Good news to end 2026 - Heartbeat Observatory', o], stdin=subprocess.PIPE)
    for n in range(N): P.stdin.write(frame(n).tobytes())
    P.stdin.close(); P.wait(); miss = [k for k in order for i in range(S[k][1] - S[k][0]) if not os.path.exists(R + '/out/%s%s/%s/%04d.jpg' % (SH, LO, k, i + 1))]; print(o, '%.1f MB' % (os.path.getsize(o) / 1e6), N, 'pictures, missing', len(miss))
