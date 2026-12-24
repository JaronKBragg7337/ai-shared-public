# The two faces' skin pictures: CC0 MakeHuman photos blended, then our own work on top: real pores, freckles, warmer cheeks, softer lips, stubble.  python skin.py
import numpy as np, os; from PIL import Image, ImageFilter
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); PK = 'C:/Users/lilli/Projects/race-team/game/assets/src/makehuman/pack/skins/'
def L(n): f = [x for x in os.listdir(PK + n) if 'diffuse' in x][0]; return (np.asarray(Image.open(PK + n + '/' + f).convert('RGB'), 'f4') / 255) ** 2.2
rng = np.random.default_rng(3); sm = lambda a, r: np.asarray(Image.fromarray((np.clip(a, 0, 1) * 65535).astype('i4').astype('f4')).filter(ImageFilter.GaussianBlur(r)) if False else Image.fromarray((np.clip(a, 0, 1) * 255).astype('u1')).filter(ImageFilter.GaussianBlur(r)), 'f4') / 255
def noise(n, r, s): a = np.random.default_rng(s).random((n, n)).astype('f4'); a = np.asarray(Image.fromarray(a).filter(ImageFilter.GaussianBlur(r)) if False else blur(a, r)); return (a - a.mean()) / a.std()
def blur(a, r):
    k = np.exp(-np.arange(-int(3 * r) - 1, int(3 * r) + 2) ** 2 / (2 * r * r)); k /= k.sum(); f = np.fft.rfft2(a); y = np.fft.fftfreq(a.shape[0])[:, None]; x = np.fft.rfftfreq(a.shape[1])[None]; return np.fft.irfft2(f * np.exp(-2 * (np.pi * r) ** 2 * (x * x + y * y)), a.shape).astype('f4')
def ss(a, b, x): t = np.clip((x - a) / (b - a), 0, 1); return t * t * (3 - 2 * t)
def face(m, who, n=2048):
    """paint by place on the head: scalp under the hair, stubble, cheeks, lips, freckles"""
    import scalp; P = np.load(R + '/out/%s_pos.npy' % who); ok = P[..., 3] > 0; z = np.load(R + '/out/%s_hair.npz' % who); C, E, H = z['C'], z['E'], float(z['H']); P = P[..., :3]; F = who == 'nora'; x, y, h = np.abs(P[..., 0]), P[..., 1] - E[1], P[..., 2] - E[2]; head = ok & (h > -.16) & (h < .2)
    e = scalp.edge(P, who, C, E, H); sp = noise(n, .9, 11); hair = np.array([.030, .018, .012] if F else [.060, .040, .028]); az = scalp.azi(P, C); inear = (az > 80) & (az < 120) & (h < H * .36) & (x > .066)
    k = ss(-.05, .16, e) * head * ~inear; dots = np.clip(.60 + .55 * sp, 0, 1); k = k * (.35 + .65 * np.maximum(dots, ss(.05, .30, e))) * (.93 if F else .80)
    if F: k = ss(-.035, .055, e) * head * ~inear * (.74 + .26 * np.maximum(dots, ss(.03, .14, e))) * .96          # under a parting you see roots, not bare skin
    old = ss(.02, .10, e) * head * ~inear          # the photo's own shaved scalp is covered too
    m = m * (1 - k[..., None]) + hair * k[..., None]
    g = lambda cx, cz, r, ry=None: np.exp(-((x - cx) / r) ** 2 - ((h - cz) / (ry or r)) ** 2) * (y < .05) * head
    ck = g(.040, -.038, .019, .014) + .5 * g(0, -.040, .010) ; m *= 1 + ck[..., None] * (np.array([.16, -.10, -.06]) if F else np.array([.10, -.07, -.05]))
    if F: fr = (noise(n, 1.5, 21) > 2.25) * (g(.026, -.030, .024, .013) + g(0, -.026, .012, .01)); fr = blur(fr.astype('f4'), .8); m *= 1 - .30 * np.clip(fr, 0, 1)[..., None]
    else:
        beard = ss(-.050, -.066, h) * ss(.070, .054, x * (1 + 0)) * ss(.055, .02, y) + ss(-.030, -.055, h) * ss(.045, .058, x) * ss(.075, .05, y) * ss(-.135, -.10, h); beard = np.clip(beard, 0, 1) * ss(-.150, -.115, h) * head; lip = m[..., 0] / np.maximum(m[..., 1], .01); lipk = ss(2.0, 2.7, blur(lip, 3)) * (x < .03); d = np.clip(.42 + .55 * noise(n, .8, 31), 0, 1); m = m * (1 - (beard * (1 - lipk) * d * .34)[..., None] * np.array([1.0, .92, .80]))
        gray = 0
    return m
def out(a, n): Image.fromarray((np.clip(a, 0, 1) ** (1 / 2.2) * 255 + .5).astype('u1')).save(R + '/out/%s_skin.png' % n); print(n, a.shape, a[900:1100, 1700:1900].mean((0, 1)) ** (1 / 2.2))
if __name__ == '__main__':
    a, b = L('young_asian_female'), L('young_african_female'); k = .46; m = np.exp(np.log(a + .004) * (1 - k) + np.log(b + .004) * k) - .004; m *= np.array([1.10, 1.0, .92]) * .90; n = m.shape[0]; m *= (1 + .035 * noise(n, 9, 1) + .025 * noise(n, 40, 2))[..., None]; m[..., 0] *= 1 + .02 * noise(n, 22, 5); out(face(m, 'nora'), 'nora')
    m = L('middleage_caucasian_male') * .75 + L('young_caucasian_male') * .25; m *= np.array([.93, .88, .84]); m *= (1 + .035 * noise(n, 8, 6) + .025 * noise(n, 35, 7))[..., None]; m[..., 0] *= 1 + .03 * noise(n, 20, 8); out(face(m, 'miles'), 'miles')
