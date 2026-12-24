# the globe's map, and brows and lashes.   python pack_bits.py
import json, os; from PIL import Image, ImageDraw, ImageFilter
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); A = R + '/site/news/near-and-far/a/'; PK = 'C:/Users/lilli/Projects/race-team/game/assets/src/makehuman/pack/'
W, H = 2048, 1024; im = Image.new('RGB', (W, H), (74, 132, 150)); d = ImageDraw.Draw(im); g = json.load(open('C:/Users/lilli/AI-Shared/projects/map-briefing/data/ne_50m_admin_0_countries.geojson', encoding='utf8')); cols = [(222, 200, 150), (206, 178, 122), (196, 196, 150), (228, 210, 172), (190, 170, 120), (212, 188, 140)]; xy = lambda p: ((p[0] + 180) / 360 * W, (90 - p[1]) / 180 * H)
for i, f in enumerate(g['features']):
    q = f['geometry']; ps = q['coordinates'] if q['type'] == 'MultiPolygon' else [q['coordinates']]; c = cols[(f['properties'].get('MAPCOLOR7', i) or i) % 6]
    if f['properties'].get('NAME') == 'Antarctica': c = (240, 240, 236)
    for p in ps: d.polygon([xy(v) for v in p[0]], fill=c, outline=(120, 104, 78))
im.resize((1024, 512), Image.LANCZOS).save(A + 'globe.webp', quality=86, method=6)
for who, b, l in (('nora', 'eyebrow010', 'eyelashes02'), ('miles', 'eyebrow008', 'eyelashes01')):
    for k, f in (('brow', 'eyebrows/%s/%s.png' % (b, b)), ('lash', 'eyelashes/%s/%s.png' % (l, l))): i = Image.open(PK + f).convert('RGBA'); i = i.resize((512, round(512 * i.height / i.width)), Image.LANCZOS); i.save(A + '%s_%s.webp' % (who, k), quality=88, method=6, exact=True); print(who, k, i.size, os.path.getsize(A + '%s_%s.webp' % (who, k)) // 1024, 'KB')
