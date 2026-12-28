# a day's pictures: paper grain, then small files, and one sheet to look at.   python day_pack.py <date>
import glob, os, sys, numpy as np; from PIL import Image, ImageFilter
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); D = sys.argv[1]; I = R + '/out/%s/art' % D; O = R + '/site/news/near-and-far/shows/%s/art/' % D; os.makedirs(O, exist_ok=True); rng = np.random.default_rng(2); n = rng.random((900, 1600)).astype('f4')
z = lambda r: (lambda a: (a - a.mean()) / a.std())(np.asarray(Image.fromarray((n * 255).astype('u1')).filter(ImageFilter.GaussianBlur(r))).astype('f4')); k = 1 + .010 * z(1.6) + .012 * z(5); tot = 0; names = sorted({os.path.basename(p)[:-6] for p in glob.glob(I + '/*_0.png')}); S = Image.new('RGB', (4 * 480, -(-len(names) // 4) * 272), 'white')
def grain(im): a = np.asarray(im.convert('RGBA')).astype('f4'); a[..., :3] = np.clip(a[..., :3] * k[..., None], 0, 255); return Image.fromarray(a.astype('u1'))
for i, a in enumerate(names):
    full = None
    for l in range(3):
        im = grain(Image.open(I + '/%s_%d.png' % (a, l))); full = im.copy() if full is None else Image.alpha_composite(full, im); q = O + '%s_%d.webp' % (a, l); (im.convert('RGB') if l == 0 else im).resize((1280, 720), Image.LANCZOS).save(q, quality=74, alpha_quality=80, method=6); tot += os.path.getsize(q)
    full.convert('RGB').resize((640, 360), Image.LANCZOS).save(O + a + '.webp', quality=78, method=6); S.paste(full.convert('RGB').resize((476, 268), Image.LANCZOS), (i % 4 * 480, i // 4 * 272))
for p in glob.glob(I + '/*_only.png'): grain(Image.open(p)).convert('RGB').resize((640, 360), Image.LANCZOS).save(O + os.path.basename(p)[:-9] + '.webp', quality=78, method=6)
S.save(R + '/out/%s/art.jpg' % D, quality=88); print(len(names), 'pictures', tot // 1024, 'KB')
