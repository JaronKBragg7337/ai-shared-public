# Inventor v2 sheets (1920x1080): front / 3/4 / side full body (relaxed stance) + face close-up, plus B's action pose,
# and inventor-B-C-v2.png (lead B + recurring C).   python make_sheets_v2.py [B C]
import os, sys, json
from PIL import Image, ImageDraw, ImageFont
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from make_sheets import fit, BG, INK, SOFT, F
import numpy as np
def crop_figure(im, aspect=0.40, pad=0.03):
    """crop a full-body render to the figure: head = first row that differs from the wall, feet = last row with dark
    (shoe / jeans) pixels in the middle columns; then widen to the panel aspect around the figure centre"""
    a = np.asarray(im).astype(int); H, W = a.shape[:2]; wall = np.median(a[5:60, 5:60].reshape(-1, 3), 0)
    mid = a[:, W // 5: 4 * W // 5]
    diff = np.abs(mid - wall).sum(2) > 60
    rows = np.where(diff[: int(H * 0.6)].any(1))[0]; y0 = rows.min() if len(rows) else 0
    lum = mid.mean(2); dark = lum < 0.55 * np.median(lum[int(H * 0.9):])
    rr = np.where(dark.any(1))[0]; y1 = rr.max() if len(rr) else H - 1
    cols = np.where((np.abs(a[y0:y1] - wall).sum(2) > 60).any(0))[0]; cx = int(np.median(cols)) if len(cols) else W // 2
    h = (y1 - y0) * (1 + 2 * pad); w = h * aspect; t = max(0, int(y0 - pad * (y1 - y0)))
    return im.crop((max(0, int(cx - w / 2)), t, min(W, int(cx + w / 2)), min(H, int(t + h))))
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
O = json.load(open(os.path.join(HERE, "scripts", "options.json")))
IDS = sys.argv[1:] or ["B", "C"]
ROLE = {"B": "Lead inventor", "C": "Recurring character", "A": "Side character"}
DESC = {"B": "40s, broad and sturdy; wild auburn hair, short beard; mustard sweatshirt, dark jeans, brown leather shoes",
        "C": "30s, tall and lean; big natural afro; rust-red sweatshirt, light-wash jeans, white sneakers"}

def render(i, name):
    p = os.path.join(HERE, "assets", i, "renders_v2", "%s_0001.png" % name)
    return Image.open(p).convert("RGB") if os.path.exists(p) else None
def square(im):
    s = min(im.size); return im.crop(((im.width - s) // 2, (im.height - s) // 2, (im.width + s) // 2, (im.height + s) // 2))
def panel(c, im, box, label):
    x, y, w, h = box; d = ImageDraw.Draw(c)
    if im is None: d.rectangle((x, y, x + w, y + h), outline=SOFT); d.text((x + 10, y + 10), "missing", font=F(20), fill=SOFT)
    else: f = fit(im, w, h); c.paste(f, (x + (w - f.width) // 2, y + (h - f.height)))
    d.text((x + w // 2, y + h + 10), label, font=F(21, True), fill=SOFT, anchor="mt")

def sheet(i):
    c = Image.new("RGB", (1920, 1080), BG); d = ImageDraw.Draw(c)
    d.text((48, 28), "THE INVENTOR  -  v2", font=F(30, True), fill=SOFT)
    d.text((48, 64), "%s  (%s)" % (ROLE.get(i, ""), i), font=F(50, True), fill=INK)
    d.text((48, 128), DESC.get(i, O[i]["desc"]), font=F(25), fill=INK)
    d.line((48, 168, 1872, 168), fill=(215, 205, 192), width=2)
    action = render(i, "action_q34")
    views = [("relaxed_front", "FRONT"), ("relaxed_q34", "3/4"), ("relaxed_side", "SIDE")] + ([("action_q34", "ACTION")] if action else [])
    W_ = 300 if action else 400; G = 14 if action else 20
    for k, (v, lab) in enumerate(views):
        im = render(i, v); im = crop_figure(im) if im else None
        panel(c, im, (48 + k * (W_ + G), 190, W_, 820), lab)
    x0 = 48 + len(views) * (W_ + G) + 10; fw = 1872 - x0
    face = render(i, "relaxed_face"); face = square(face) if face else None
    panel(c, face, (x0, 190, fw, fw), "FACE")
    notes = ["Relaxed stance: arms down, weight on his right leg."] + (["Action: holding a small quad frame."] if action else []) + \
            ["Ribbed crew neck, cuffs and hem; clothes skinned to the skeleton.",
             ("Wild hair: own strand groom (Blender -> Alembic)." if i == "B" else "Hair: MetaHuman afro groom."),
             "Unreal 5.8 MetaHuman + fitted CC0 garments."]
    for n, t in enumerate(notes): d.text((x0, 190 + fw + 50 + n * 30), t, font=F(19), fill=SOFT)
    out = os.path.join(HERE, "inventor-option-%s-v2.png" % i); c.save(out); print("wrote", out); return c

def combined():
    c = Image.new("RGB", (1920, 1080), BG); d = ImageDraw.Draw(c)
    d.text((960, 24), "THE INVENTOR - lead B + recurring C (v2)", font=F(38, True), fill=INK, anchor="mt")
    for k, i in enumerate(["B", "C"]):
        x = 30 + k * 950
        d.text((x + 10, 90), "%s  -  %s" % (i, ROLE[i]), font=F(34, True), fill=INK)
        ims = [render(i, "relaxed_q34")] + ([render(i, "action_q34")] if i == "B" else [render(i, "relaxed_front")])
        for j, im in enumerate(ims):
            if im is not None: panel(c, crop_figure(im), (x + j * 250, 150, 240, 760), "ACTION" if (i == "B" and j == 1) else ("3/4" if j == 0 else "FRONT"))
        face = render(i, "relaxed_face")
        if face: panel(c, square(face), (x + 505, 150, 400, 400), "FACE")
        words = DESC[i].split(); lines, cur = [], ""
        for w in words:
            t = (cur + " " + w).strip()
            if d.textlength(t, font=F(22)) > 400: lines.append(cur); cur = w
            else: cur = t
        lines.append(cur)
        for n, ln in enumerate(lines): d.text((x + 505, 610 + n * 30), ln, font=F(22), fill=INK)
    out = os.path.join(HERE, "inventor-B-C-v2.png"); c.save(out); print("wrote", out)

if __name__ == "__main__":
    for i in IDS: sheet(i)
    if {"B", "C"} <= set(IDS): combined()
