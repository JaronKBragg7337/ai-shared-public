# seamless grey tile of worn paint, plaster and dust (128 = no change), 1024 for 1.5 metres -> next/detail_town.jpg. numpy only. The page lays it on walls, floors and furniture close to the eye
import numpy as np, os; from PIL import Image, ImageDraw
N = 1024; O = 'C:/Users/lilli/AI-Shared/agents/dello/trike-battles/art/town/next'; r = np.random.default_rng(6)
def noise(beta, seed, lo=0, hi=1e9): q = np.random.default_rng(seed); k = np.hypot(np.fft.fftfreq(N, 1 / N)[:, None], np.fft.rfftfreq(N, 1 / N)[None]); w = 1 / np.maximum(k, 1) ** beta * (k > lo) * (k < hi); a = np.fft.irfft2(np.fft.rfft2(q.standard_normal((N, N))) * w, (N, N)); return (a - a.mean()) / a.std()
sm = lambda x, a, b: (lambda t: t * t * (3 - 2 * t))(np.clip((x - a) / (b - a), 0, 1))
def lines(n, L, w, seed):
    q = np.random.default_rng(seed); im = Image.new('L', (3 * N, 3 * N)); d = ImageDraw.Draw(im)
    for _ in range(n):
        x, y = q.uniform(0, N, 2); a = q.uniform(0, 6.28); l = q.uniform(.2, 1) ** 2 * L; c = q.normal(0, .004); P = []
        for i in range(int(l / 6)): P.append((x, y)); a += c; x += np.cos(a) * 6; y += np.sin(a) * 6
        v = int(q.uniform(60, 255)); [d.line([(px + i * N, py + j * N) for px, py in P], fill=v, width=w) for i in range(3) for j in range(3) if len(P) > 1]
    a = np.asarray(im, float)[N:2 * N, N:2 * N] / 255; return a
fine = noise(.35, 3, 60); mid = noise(.9, 4, 8); soft = noise(1.4, 5, 3); h = mid * .5 + fine * .35; light = np.roll(h, 1, 0) - np.roll(h, -1, 0) + .6 * (np.roll(h, 1, 1) - np.roll(h, -1, 1)); light = np.clip(light / light.std(), -3, 3)
pits = sm(noise(.7, 8, 24), 2.1, 2.7); chips = sm(noise(1.3, 9, 10), 1.75, 1.95); scr = lines(70, 420, 1, 10); hair = lines(26, 700, 1, 11) * sm(noise(1.6, 12), -.2, .8)
g = 1 + .052 * light + .040 * mid + .030 * soft + .030 * fine - .20 * pits + .10 * chips + .11 * scr - .22 * hair; g /= g.mean(); Image.fromarray(np.clip(g * 128, 0, 255).astype(np.uint8)).save(O + '/detail_town.jpg', quality=86); a = np.asarray(Image.open(O + '/detail_town.jpg'), float); print(os.path.getsize(O + '/detail_town.jpg') // 1024, 'KB mean %.1f spread %.1f' % (a.mean(), a.std()))
