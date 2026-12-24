# usage: python d_stitch.py <facedir> <name> <out.(png|webp)> [width]
import sys, math, numpy as np
from PIL import Image
d, name, out = sys.argv[1:4]
W = int(sys.argv[4]) if len(sys.argv) > 4 else 3072
span = math.radians(200); t55, t45 = math.tan(math.radians(55)), 1.0
H = round(W / span * (t55 + t45))
HH, TV = math.radians(27), 1.60
a = (np.arange(W) + .5) / W * span - span / 2
t = t55 - (np.arange(H) + .5) / H * (t55 + t45)
res = np.zeros((H, W, 3), np.float32)
offs = [math.radians(x) for x in (-80, -40, 0, 40, 80)]
# feathered joins: each face owns 40 deg and cross-fades with its neighbour over +/-5 deg
for i, o in enumerate(offs):
    img = np.asarray(Image.open(f"{d}/{name}_{i}.png").convert("RGB"), np.float32)
    h, w = img.shape[:2]
    deg = np.degrees(a - o)
    wt = np.clip((25 - deg) / 10, 0, 1) if i < 4 else np.ones_like(deg)
    if i > 0: wt = wt * np.clip((deg + 25) / 10, 0, 1)
    cols = np.nonzero((wt > 0) & (np.abs(deg) < 26))[0]
    if not len(cols): continue
    da = a[cols] - o
    x = (np.tan(da) / math.tan(HH) + 1) / 2 * w - .5
    y = (1 - (t[:, None] / np.cos(da)[None, :]) / TV) / 2 * h - .5
    x = np.broadcast_to(x[None, :], y.shape)
    x = np.clip(x, 0, w - 1.001); y = np.clip(y, 0, h - 1.001)
    x0 = x.astype(int); y0 = y.astype(int); fx = (x - x0)[..., None]; fy = (y - y0)[..., None]
    res[:, cols] += wt[cols][None, :, None] * (img[y0, x0] * (1-fx) * (1-fy) + img[y0, x0+1] * fx * (1-fy) + img[y0+1, x0] * (1-fx) * fy + img[y0+1, x0+1] * fx * fy)
im = Image.fromarray(np.clip(res + .5, 0, 255).astype(np.uint8))
if out.endswith(".webp"):
    q = 82
    while True:
        im.save(out, "WEBP", quality=q, method=6)
        import os
        if os.path.getsize(out) < 450_000 or q <= 70: break
        q -= 3
    print(out, im.size, os.path.getsize(out), "q", q)
else:
    im.save(out)
