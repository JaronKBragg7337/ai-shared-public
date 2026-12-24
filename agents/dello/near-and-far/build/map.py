# The map picture for each place card, drawn from the public-domain Natural Earth outlines.   python map.py 2026-12-23
import json, os, sys, numpy as np; from PIL import Image, ImageDraw, ImageFilter
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); D = sys.argv[1]; G = json.load(open(R + '/../../../projects/map-briefing/data/ne_50m_admin_0_countries.geojson', encoding='utf8'))['features']; P = R + '/site/news/near-and-far/shows/%s/' % D; day = json.load(open(P + 'day.json', encoding='utf8')); os.makedirs(P + 'map', exist_ok=True); W, H, Q = 1280, 720, 2; rng = np.random.default_rng(4)
def polys(f): g = f['geometry']; return [p for p in (g['coordinates'] if g['type'] == 'MultiPolygon' else [g['coordinates']])]
for c in day['cards']:
    if c['kind'] != 'map': continue
    p = c['pins'][0]; la, lo = p['lat'], p['lon']; span = c.get('span', 26); k = np.cos(np.radians(la)); sx = W * Q / span; X = lambda x: (x - lo) * sx + W * Q * .42; Y = lambda y: -(y - la) * sx / k + H * Q * .60
    sea = Image.new('RGB', (W * Q, H * Q), '#4a8496'); land = Image.new('L', sea.size, 0); d = ImageDraw.Draw(land); home = Image.new('L', sea.size, 0); dh = ImageDraw.Draw(home); lines = Image.new('L', sea.size, 0); dl = ImageDraw.Draw(lines); names = []
    for f in G:
        inside = False
        for r in polys(f):
            o = [(X(a), Y(b)) for a, b in r[0]]; xs, ys = [a for a, _ in o], [b for _, b in o]
            if max(xs) < -400 or min(xs) > W * Q + 400 or max(ys) < -400 or min(ys) > H * Q + 400: continue
            d.polygon(o, fill=255); dl.line(o + [o[0]], fill=255, width=5, joint='curve'); 
            hit = False; j = len(r[0]) - 1
            for i in range(len(r[0])): a, b = r[0][i], r[0][j]; hit ^= (a[1] > la) != (b[1] > la) and lo < (b[0] - a[0]) * (la - a[1]) / (b[1] - a[1]) + a[0]; j = i
            if hit: dh.polygon(o, fill=255); inside = f['properties'].get('NAME')
        if inside: names.append(inside)
    n = np.asarray(Image.fromarray((rng.random((H * Q // 6, W * Q // 6)) * 255).astype('u1')).resize(sea.size, Image.BICUBIC), 'f4') / 255 - .5; a = np.asarray(sea, 'f4'); L = np.asarray(land, 'f4')[..., None] / 255; M = np.asarray(home, 'f4')[..., None] / 255
    for r_, s_ in ((46, .10), (22, .12)): g = np.asarray(land.filter(ImageFilter.MaxFilter(3)).resize((W // 2, H // 2)).filter(ImageFilter.GaussianBlur(r_ / 4)).resize(sea.size, Image.BICUBIC), 'f4')[..., None] / 255; a = a * (1 + s_ * (g > .12) * (1 - L))          # paler water by the shore, cut in steps
    sh = np.asarray(land.filter(ImageFilter.GaussianBlur(9)), 'f4')[..., None] / 255; sh = np.roll(sh, (10, 5), (0, 1)); a = a * (1 - .32 * sh * (1 - L)); a = a * (1 - L) + np.array([231, 217, 187.]) * L; hs = np.roll(np.asarray(home.filter(ImageFilter.GaussianBlur(8)), 'f4')[..., None] / 255, (8, 4), (0, 1)); a = a * (1 - .22 * hs * (1 - M) * L); li = np.asarray(lines, 'f4')[..., None] / 255; a = a * (1 - li * .8 * L) + np.array([186, 166, 128.]) * li * .8 * L; a = a * (1 - M) + np.array([240, 184, 74.]) * M; a += n[..., None] * 7
    Image.fromarray(np.clip(a, 0, 255).astype('u1')).resize((W, H), Image.LANCZOS).save(P + 'map/%s.webp' % c['seg'], quality=84); c['xy'] = [.42, .60]; print(c['seg'], p, names, os.path.getsize(P + 'map/%s.webp' % c['seg']) // 1024, 'KB')
json.dump(day, open(P + 'day.json', 'w', encoding='utf8'), ensure_ascii=False, separators=(',', ':'))
