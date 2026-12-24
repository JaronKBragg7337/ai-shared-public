"""Joe's skin pictures: colour (with the shade baked in), fine relief, and his shirt. skin.py joe|alien"""
import sys, numpy as np, os; from PIL import Image, ImageFilter
W = sys.argv[1]; R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); A = R + '/site/lab/newsroom-test/assets/'; PACK = 'C:/Users/lilli/Projects/race-team/game/assets/src/makehuman/pack/'
d = np.load(R + '/out/%s_bake.npz' % W); S = 2048; up = lambda a, s=S: np.asarray(Image.fromarray(a.astype('f4')).resize((s, s), Image.BICUBIC)); blur = lambda a, r: np.asarray(Image.fromarray((np.clip(a, 0, 1) * 255).astype('u1')).filter(ImageFilter.GaussianBlur(r)), 'f4') / 255
im = np.asarray(Image.open(PACK + 'skins/middleage_african_male/middleage_darkskinned_male_diffuse.png').convert('RGB').resize((S, S)), 'f4') / 255; im2 = np.asarray(Image.open(PACK + 'skins/old_caucasian_male/old_lightskinned_male_diffuse.png').convert('RGB').resize((S, S)), 'f4') / 255
lum = im @ np.array([.3, .59, .11]); lum2 = im2 @ np.array([.3, .59, .11]); det = lum / np.maximum(blur(lum, 40), .03); det2 = lum2 / np.maximum(blur(lum2, 40), .05); red = np.clip(((im2[..., 0] - im2[..., 1]) - .30) / .12, 0, 1); red = blur(red, 1.2)
pos = d['pos']; X, Y, Z = [up(pos[..., i]) for i in range(3)]; have = up(d['pos'][..., 3]); eyes = d['eye']; ez = eyes[0][2]
scalp = np.clip((Z - ez - .045) / .02, 0, 1) * have; scalp = np.maximum(scalp, np.clip((Y - eyes[0][1] - .075) / .02, 0, 1) * (Z > ez - .05)); scalp = blur(scalp, 6); mixd = np.clip(.45 * det + .55 * det2, .5, 1.5); soft = np.clip(blur(mixd / 2, 7) * 2, .5, 1.5); mixd = mixd * (1 - .93 * scalp) + soft * .93 * scalp
frown = blur(np.clip(1 - np.abs(X) / .030, 0, 1) * np.clip((Z - ez + .006) / .010, 0, 1) * (Y < eyes[0][1] + .03) * have, 5) * 1.6; frown = np.clip(frown, 0, 1); mixd = mixd * (1 - .8 * frown) + soft * .8 * frown
tone = np.clip(mixd ** 1.25 * .60, 0, 1)
if W == 'joe': lo, hi = np.array([.12, .165, .235]), np.array([.70, .77, .85])
else: lo, hi = np.array([.08, .13, .19]), np.array([.58, .73, .80])
col = lo + (hi - lo) * tone[..., None]
if W == 'joe': g = scalp[..., None] * .55; col = col * (1 - g) + np.array([.435, .475, .56]) * g * (.75 + .25 * mixd[..., None]); jaw = np.clip((ez - .075 - Z) / .03, 0, 1) * have * (Z > ez - .16); col *= (1 - .13 * blur(jaw, 8))[..., None]
# round the eyes and on the lips he is darker, like the show
for e in eyes: r = np.sqrt((X - e[0]) ** 2 / 1.5 + (Z - e[2]) ** 2); col *= (1 - (.22 if W == 'joe' else .42) * np.exp(-(r / (.014 if W == 'joe' else .024)) ** 4) * (Y < e[1] + .02))[..., None]
rim = [np.exp(-((np.sqrt((X - e[0]) ** 2 / 1.75 + (Z - e[2] - .001) ** 2) - .0088) / .0032) ** 2) * (Y < e[1] + .02) for e in eyes]; col *= (1 - .30 * np.clip(rim[0] + rim[1], 0, 1) * (W == 'joe'))[..., None]; lip = np.exp(-(((X) / .026) ** 4 + ((Z - (ez - (.066 if W == 'joe' else .068))) / .010) ** 4)) * (Y < eyes[0][1] + .03); col = col * (1 - .42 * lip[..., None]) + np.array([.27, .27, .32]) * .42 * lip[..., None]
if W == 'alien':          # markings: bands that sweep back over the skull, small pale dots along the cheek
    rng = np.random.default_rng(7); s = np.abs(X); back = Y - eyes[0][1]; band = np.sin((back * 62 + (Z - ez) * 34 + s * 40)) * .5 + .5; m = np.clip((Z - ez - .015) / .05, 0, 1) * np.clip((s - .012) / .03, 0, 1); col *= (1 - .26 * (band ** 2) * m)[..., None]
    for _ in range(150):
        t = rng.random(); cx = .045 + .03 * rng.random(); cy = eyes[0][1] + .012 + .12 * t; cz = ez - .035 + .11 * t + .022 * rng.normal(); q = np.exp(-(((s - cx) ** 2) * .25 + (Y - cy) ** 2 + (Z - cz) ** 2) / (2 * (.0011 + .0016 * rng.random()) ** 2)); col = col + (np.array([.62, .92, .90]) - col) * (.62 * q * have)[..., None]
ao = np.clip(up(blur(d['ao'], 1)), 0, 1); ao = np.where(have > .5, ao, 1); col *= (.30 + .70 * ao ** 1.1)[..., None]; col = col * (1 - red[..., None]) + np.where((Z > ez - (.056 if W == 'joe' else .050))[..., None] & (have > .5)[..., None], np.array([.035, .045, .06]), (np.array([.30, .075, .08]) if W == 'joe' else np.array([.16, .07, .16])) * (.2 + .8 * ao[..., None])) * red[..., None]
Image.fromarray((np.clip(col, 0, 1) * 255).astype('u1')).save(A + W + '_skin.webp', quality=84, method=6)
h = mixd - blur(np.clip(mixd / 2, 0, 1), 6) * 2; h = blur(np.clip(h * .5 + .5, 0, 1), .8); gx = np.roll(h, -1, 1) - np.roll(h, 1, 1); gy = np.roll(h, -1, 0) - np.roll(h, 1, 0); k = 5.0; n = np.stack([-gx * k, gy * k, np.ones_like(h)], -1); n /= np.linalg.norm(n, axis=-1, keepdims=True); Image.fromarray(((n * .5 + .5) * 255).astype('u1')).resize((1024, 1024), Image.LANCZOS).save(A + W + '_relief.webp', quality=86, method=6)
if W == 'joe':
    nm = Image.open(PACK + 'clothes/male_casualsuit06/male_casualsuit06_normal.png').convert('RGB'); print('shirt normal', nm.size); nm.resize((1024, 1024), Image.LANCZOS).save(A + 'shirt_relief.webp', quality=86); a2 = np.asarray(Image.open(PACK + 'clothes/male_casualsuit06/male_casualsuit06_ao.png').convert('L').resize((1024, 1024)), 'f4') / 255; a3 = up(d['shirt'], 1024); Image.fromarray((np.clip(a2 * np.clip(.25 + .75 * a3, 0, 1), 0, 1) * 255).astype('u1')).convert('RGB').save(A + 'shirt_shade.webp', quality=84)
print({f: os.path.getsize(A + f) for f in os.listdir(A)})
