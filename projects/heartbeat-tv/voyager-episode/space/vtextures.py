# T_Record: an ORIGINAL simplified cover-style engraving for the Golden Record's cover (not the real artwork): record circles,
# a stylus line, a small starburst and a two-circle symbol. Light = raised gold, dark = engraved line.
import math
from PIL import Image, ImageDraw, ImageFilter
S = 2048; im = Image.new("L", (S, S), 225); d = ImageDraw.Draw(im); c = S / 2
d.ellipse((8, 8, S - 8, S - 8), outline=150, width=18)
def circ(x, y, r, w=10): d.ellipse((x - r, y - r, x + r, y + r), outline=110, width=w)
circ(c * 0.62, c * 0.62, 260); circ(c * 0.62, c * 0.62, 60); d.line((c * 0.62 + 120, c * 0.62 - 280, c * 0.62 + 330, c * 0.62 + 40), fill=110, width=12)
cx, cy = c * 0.62, c * 1.42
for k, L in enumerate((240, 150, 200, 120, 260, 170, 140, 210, 110, 190)):
    a = math.radians(k * 36 + 7); d.line((cx, cy, cx + L * math.cos(a), cy + L * math.sin(a)), fill=110, width=8)
circ(cx, cy, 22, 8)
for k in range(5): d.line((c * 1.2, c * 0.45 + k * 90, c * 1.75, c * 0.45 + k * 90), fill=130, width=6)
circ(c * 1.4, c * 1.45, 90); circ(c * 1.62, c * 1.45, 90)
im = im.filter(ImageFilter.GaussianBlur(1.2)); im.convert("RGB").save("tex/T_Record.png"); print("ok")
