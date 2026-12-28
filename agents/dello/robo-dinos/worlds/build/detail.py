# 512x512 seamless grey grain, 1.5 m across. kinds: paint, dirt, sand, leaf, rock, concrete, snow. python detail.py <kind> <out.jpg> [amount]
import sys, numpy as np; from PIL import Image
def spec(n, seed, lo, hi, p):  # wrapped noise: random phases, power falling with frequency between lo and hi cycles
    r = np.random.default_rng(seed); f = np.hypot(*np.meshgrid(np.fft.fftfreq(n) * n, np.fft.fftfreq(n) * n)); a = np.where((f >= lo) & (f <= hi), np.maximum(f, 1) ** -p, 0); z = np.fft.ifft2(np.fft.fft2(r.normal(size=(n, n))) * a).real; return z / z.std()
def stones(n, seed, count, r0, r1, sq=.75):  # little rounded grains with light from one side, wrapped
    r = np.random.default_rng(seed); H = np.zeros((n, n)); y, x = np.mgrid[0:n, 0:n]
    for _ in range(count):
        cx, cy = r.uniform(0, n, 2); R = r0 * (r1 / r0) ** r.random() ** 1.6; k = int(R * 1.5) + 2; a = r.uniform(0, 3.14); s = r.uniform(sq, 1); gx, gy = np.meshgrid(np.arange(-k, k + 1), np.arange(-k, k + 1)); u = gx * np.cos(a) + gy * np.sin(a); v = (-gx * np.sin(a) + gy * np.cos(a)) / s; d = 1 - (u * u + v * v) / (R * R); h = np.sqrt(np.maximum(d, 0)) * R * r.uniform(.5, 1); X = (gx + int(cx)) % n; Y = (gy + int(cy)) % n; H[Y, X] = np.maximum(H[Y, X], h)
    return H
def shade(H, k=1.0): gx = (np.roll(H, -1, 1) - np.roll(H, 1, 1)) / 2; gy = (np.roll(H, -1, 0) - np.roll(H, 1, 0)) / 2; return (-(gx * .6 + gy * .8)) * k
def make(kind, amt=1.0):
    n = 512
    if kind == 'paint': z = spec(n, 1, 6, 40, 1.0) * .5 + spec(n, 2, 40, 200, .5) * .6; g = z * 3.2
    elif kind == 'concrete': H = stones(n, 3, 900, 1, 2.2); g = spec(n, 1, 3, 30, 1.2) * 4 + spec(n, 2, 30, 220, .5) * 5 - (H > .8) * 9
    elif kind == 'dirt': H = stones(n, 3, 1500, 1.2, 7); g = shade(H + spec(n, 5, 4, 200, 1.4) * 1.1, 15) + spec(n, 1, 3, 40, 1) * 6
    elif kind == 'rock': H = spec(n, 5, 3, 220, 1.5) * 1.6; g = shade(H, 16) + spec(n, 1, 3, 60, 1) * 7
    elif kind == 'sand': H = stones(n, 3, 260, 1, 4); g = shade(H, 14) + spec(n, 2, 60, 250, .1) * 8 + spec(n, 1, 3, 30, 1) * 4
    elif kind == 'snow': g = spec(n, 2, 30, 240, .4) * 4 + shade(spec(n, 5, 4, 120, 1.5) * 2, 7)
    elif kind == 'leaf':
        r = np.random.default_rng(4); H = np.zeros((n, n)); T = np.zeros((n, n)); y, x = np.mgrid[0:n, 0:n]
        for i in range(420):
            cx, cy = r.uniform(0, n, 2); L = r.uniform(9, 26); w = L * r.uniform(.28, .5); a = r.uniform(0, 6.28); k = int(L) + 2; gx, gy = np.meshgrid(np.arange(-k, k + 1), np.arange(-k, k + 1)); u = gx * np.cos(a) + gy * np.sin(a); v = -gx * np.sin(a) + gy * np.cos(a) + .012 * u * u * r.normal(); W = w * (1 - (u / L) ** 2) * (1 - .3 * u / L); m = (np.abs(v) < W) & (abs(u) < L); X = (gx + int(cx)) % n; Y = (gy + int(cy)) % n; b = r.normal(0, 13); tone = b + v / np.maximum(W, 1) * r.uniform(-12, 12) - (np.abs(v) < .7) * 9; q = T[Y, X]; h = H[Y, X]; T[Y, X] = np.where(m, tone, q); H[Y, X] = np.where(m, h + 1, h)
        e = np.hypot(np.roll(H, 1, 0) - H, np.roll(H, 1, 1) - H); g = T - np.minimum(e, 1) * 9 + spec(n, 2, 40, 220, .5) * 5
    g = g - g.mean(); return np.clip(128 + g * amt, 0, 255).astype(np.uint8)
if __name__ == '__main__': Image.fromarray(make(sys.argv[1], float(sys.argv[3]) if len(sys.argv) > 3 else 1.0)).save(sys.argv[2], quality=92)
