# Inventor options: compose the 1920x1080 design sheets (front / 3/4 / side full body + face close-up) from the Unreal renders,
# plus inventor-options.png (all three side by side).   python make_sheets.py [A B C]
import os, sys, json
from PIL import Image, ImageDraw, ImageFont, ImageFilter
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
O = json.load(open(os.path.join(HERE, "scripts", "options.json")))
IDS = sys.argv[1:] or ["A", "B", "C"]
BG = (243, 237, 227); INK = (38, 34, 30); SOFT = (120, 110, 100)
F = lambda s, b=False: ImageFont.truetype("C:/Windows/Fonts/%s" % ("seguisb.ttf" if b else "segoeui.ttf"), s)

def render(i, v):
    p = os.path.join(HERE, "assets", i, "renders", "%s_0000.png" % v)
    return Image.open(p).convert("RGB") if os.path.exists(p) else None

def crop_figure(im, pad=0.04):
    """crop a full-body render to the figure: find pixels that differ from the backdrop corners"""
    g = im.convert("L").filter(ImageFilter.FIND_EDGES).point(lambda x: 255 if x > 18 else 0)
    bb = g.getbbox() or (0, 0, im.width, im.height)
    x0, y0, x1, y1 = bb; h = y1 - y0; w = x1 - x0
    y0 = max(0, int(y0 - pad * h)); y1 = min(im.height, int(y1 + pad * h)); cx = (x0 + x1) // 2
    half = max(w // 2 + int(pad * h), int(0.24 * (y1 - y0)))
    return im.crop((max(0, cx - half), y0, min(im.width, cx + half), y1))

def fit(im, w, h):
    s = min(w / im.width, h / im.height); return im.resize((max(1, int(im.width * s)), max(1, int(im.height * s))), Image.LANCZOS)

def panel(canvas, im, box, label):
    x, y, w, h = box; d = ImageDraw.Draw(canvas)
    if im is None:
        d.rectangle(box[:2] + (x + w, y + h), outline=SOFT); d.text((x + 10, y + 10), "missing", font=F(20), fill=SOFT)
    else:
        f = fit(im, w, h); canvas.paste(f, (x + (w - f.width) // 2, y + (h - f.height)))
    d.text((x + w // 2, y + h + 12), label, font=F(22, True), fill=SOFT, anchor="mt")

def sheet(i):
    o = O[i]; c = Image.new("RGB", (1920, 1080), BG); d = ImageDraw.Draw(c)
    d.text((48, 28), "THE INVENTOR", font=F(30, True), fill=SOFT)
    d.text((48, 64), "Option %s" % i, font=F(58, True), fill=INK)
    d.text((330, 92), o["desc"], font=F(26), fill=INK, anchor="ls")
    d.line((48, 150, 1872, 150), fill=(215, 205, 192), width=2)
    views = [("front", "FRONT"), ("q34", "3/4"), ("side", "SIDE")]
    for k, (v, lab) in enumerate(views):
        im = render(i, v); im = crop_figure(im) if im else None
        panel(c, im, (48 + k * 420, 175, 400, 830), lab)
    face = render(i, "face")
    if face:
        s = min(face.size); face = face.crop(((face.width - s) // 2, (face.height - s) // 2, (face.width + s) // 2, (face.height + s) // 2))
    panel(c, face, (1330, 175, 540, 540), "FACE")
    d.text((1330, 790), "Heartbeat TV - drone-truck series", font=F(22), fill=SOFT)
    d.text((1330, 822), "Wild hair, sweatshirt, jeans, real shoes.", font=F(22), fill=SOFT)
    d.text((1330, 854), "Unreal 5.8 MetaHuman + fitted CC0 garments.", font=F(22), fill=SOFT)
    d.text((1330, 886), "Design-sheet stand (A-pose).", font=F(22), fill=SOFT)
    out = os.path.join(HERE, "inventor-option-%s.png" % i); c.save(out); print("wrote", out); return c

def contact():
    c = Image.new("RGB", (1920, 1080), BG); d = ImageDraw.Draw(c)
    d.text((960, 26), "THE INVENTOR - three options", font=F(40, True), fill=INK, anchor="mt")
    for k, i in enumerate(["A", "B", "C"]):
        x = 20 + k * 633; o = O[i]
        im = render(i, "q34") or render(i, "front"); im = crop_figure(im) if im else None
        panel(c, im, (x, 140, 330, 760), "")
        face = render(i, "face")
        if face:
            s = min(face.size); face = face.crop(((face.width - s) // 2, (face.height - s) // 2, (face.width + s) // 2, (face.height + s) // 2))
            f = fit(face, 280, 280); c.paste(f, (x + 335, 300))
        d.text((x + 340, 150), i, font=F(110, True), fill=INK)
        # wrap the one-liner
        words = o["desc"].split(); lines, cur = [], ""
        for w in words:
            t = (cur + " " + w).strip()
            if d.textlength(t, font=F(24)) > 590: lines.append(cur); cur = w
            else: cur = t
        lines.append(cur)
        for n, ln in enumerate(lines): d.text((x + 10, 925 + n * 32), ln, font=F(24), fill=INK)
    out = os.path.join(HERE, "inventor-options.png"); c.save(out); print("wrote", out)

if __name__ == "__main__":
    for i in IDS: sheet(i)
    if set(["A", "B", "C"]) <= set(IDS): contact()
