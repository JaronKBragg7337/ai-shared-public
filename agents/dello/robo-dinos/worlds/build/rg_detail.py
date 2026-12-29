# seamless grey tile of broken stone (128 = no change), 1024 for 3 metres -> test/set4/detail_rock.jpg. Made with numpy only
import numpy as np, os, sys; from PIL import Image
N = 1024; O = sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.abspath(__file__)) + '/../test/set4'; os.makedirs(O, exist_ok=True)
def noise(beta, seed, lo=0):
    r = np.random.default_rng(seed); k = np.hypot(np.fft.fftfreq(N, 1 / N)[:, None], np.fft.rfftfreq(N, 1 / N)[None]); w = 1 / np.maximum(k, 1) ** beta * (k > lo); a = np.fft.irfft2(np.fft.rfft2(r.standard_normal((N, N))) * w, (N, N)); return (a - a.mean()) / a.std()
def cells(n, seed, warp):
    """distance to nearest and second nearest point on a tile that repeats, and which point"""
    r = np.random.default_rng(seed); g = int(np.sqrt(n)); P = (np.stack(np.meshgrid(np.arange(g), np.arange(g)), -1).reshape(-1, 2) + r.random((g * g, 2))) / g; y, x = np.mgrid[0:N, 0:N] / N; x = x + warp * noise(1.6, seed + 1); y = y + warp * noise(1.6, seed + 2); a = np.full((N, N), 9.0); b = a.copy(); i = np.zeros((N, N), int); dx_ = np.zeros((N, N)); dy_ = np.zeros((N, N))
    for k, (px, py) in enumerate(P): dx = (x - px + .5) % 1 - .5; dy = (y - py + .5) % 1 - .5; d = np.hypot(dx, dy); m = d < a; b = np.where(m, a, np.minimum(b, d)); dx_ = np.where(m, dx, dx_); dy_ = np.where(m, dy, dy_); i = np.where(m, k, i); a = np.where(m, d, a)
    t = r.normal(0, 1, (len(P), 2)); return b - a, i, (dx_ * t[i, 0] + dy_ * t[i, 1]) * g, r.random(len(P))[i]
sm = lambda x, a, b: (lambda t: t * t * (3 - 2 * t))(np.clip((x - a) / (b - a), 0, 1))
e1, _, f1, v1 = cells(36, 3, .012); e2, _, f2, v2 = cells(289, 7, .006); n1 = noise(1.1, 21); n2 = noise(.55, 22, 20); n3 = noise(1.7, 23)
c1 = (1 - sm(e1, 0, .010)) * sm(n3, -.1, .7); c2 = (1 - sm(e2, 0, .006)) * sm(noise(1.6, 31), .2, .9); h = f1 * .55 + f2 * .30 + n1 * .30 + n2 * .16; light = np.roll(h, 2, 0) - np.roll(h, -2, 0) + .6 * (np.roll(h, 2, 1) - np.roll(h, -2, 1)); light = np.clip(light / light.std(), -2.6, 2.6)
g = 1 + .085 * light + .055 * (v1 - .5) * 2 + .04 * (v2 - .5) * 2 + .06 * n1 + .045 * n2 - .42 * c1 - .26 * c2; g = g / g.mean(); Image.fromarray(np.clip(g * 128, 0, 255).astype(np.uint8)).save(O + '/detail_rock.jpg', quality=88); im = Image.open(O + '/detail_rock.jpg'); s = Image.new('L', (2048, 1024)); s.paste(im, (0, 0)); s.paste(im, (1024, 0)); s.save(O + '/../rs_detail.jpg'); print(os.path.getsize(O + '/detail_rock.jpg') // 1024, 'KB', np.asarray(im).mean())
