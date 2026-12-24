# paper grain on the pictures, then small files.   python art_pack.py
import glob, os, numpy as np; from PIL import Image, ImageFilter
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); O = R + '/site/news/near-and-far/shows/2026-12-23/art/'; os.makedirs(O, exist_ok=True); rng = np.random.default_rng(2); n = rng.random((900, 1600)).astype('f4'); g = np.asarray(Image.fromarray((n * 255).astype('u1')).filter(ImageFilter.GaussianBlur(1.1))).astype('f4'); g = (g - g.mean()) / g.std(); f = np.asarray(Image.fromarray((n * 255).astype('u1')).filter(ImageFilter.GaussianBlur(5))).astype('f4'); f = (f - f.mean()) / f.std(); k = 1 + .016 * g + .012 * f; tot = 0; names = sorted({os.path.basename(p)[:-6] for p in glob.glob(R + '/out/art/*_0.png')}); S = Image.new('RGB', (4 * 480, -(-len(names) // 4) * 272), 'white')
for i, a in enumerate(names):
    full = None
    for l in range(3):
        p = R + '/out/art/%s_%d.png' % (a, l)
        if not os.path.exists(p): continue
        im = np.asarray(Image.open(p).convert('RGBA')).astype('f4'); im[..., :3] = np.clip(im[..., :3] * k[..., None], 0, 255); im = Image.fromarray(im.astype('u1')); full = im.copy() if full is None else Image.alpha_composite(full, im); im = (im.convert('RGB') if l == 0 else im).resize((1280, 720), Image.LANCZOS); q = O + '%s_%d.webp' % (a, l); im.save(q, quality=80 if l == 0 else 78, method=6); tot += os.path.getsize(q)
    full.convert('RGB').resize((640, 360), Image.LANCZOS).save(O + a + '.webp', quality=80, method=6); S.paste(full.convert('RGB').resize((476, 268), Image.LANCZOS), (i % 4 * 480, i // 4 * 272))
S.save(R + '/out/art.jpg', quality=88); print(len(names), 'pictures', tot // 1024, 'KB')
