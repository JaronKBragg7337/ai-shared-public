# Inventor v3: inventor-B-C-v3.png (lead B + recurring C) and a face close-up of each (inventor-B-face-v3.png, inventor-C-face-v3.png).
#   python make_sheets_v3.py      (renders from assets/<id>/renders_v2, made by ue_sheet_v2.py)
import os, sys
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from make_sheets_v2 import render, square, panel, crop_figure, ROLE, DESC, HERE
from make_sheets import BG, INK, SOFT, F

c = Image.new("RGB", (1920, 1080), BG); d = ImageDraw.Draw(c)
d.text((960, 24), "THE INVENTOR - lead B + recurring C (v3)", font=F(38, True), fill=INK, anchor="mt")
for k, i in enumerate(["B", "C"]):
    x = 30 + k * 950
    d.text((x + 10, 90), "%s  -  %s" % (i, ROLE[i]), font=F(34, True), fill=INK)
    ims = [render(i, "relaxed_q34"), render(i, "action_q34") if i == "B" else render(i, "relaxed_front")]
    for j, im in enumerate(ims):
        if im is not None: panel(c, crop_figure(im), (x + j * 250, 150, 240, 760), ("ACTION" if i == "B" else "FRONT") if j else "3/4")
    face = render(i, "relaxed_face")
    if face: panel(c, square(face), (x + 505, 150, 400, 400), "FACE")
    words = DESC[i].split(); lines, cur = [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=F(22)) > 400: lines.append(cur); cur = w
        else: cur = t
    lines.append(cur)
    for n, ln in enumerate(lines): d.text((x + 505, 610 + n * 30), ln, font=F(22), fill=INK)
out = os.path.join(HERE, "inventor-B-C-v3.png"); c.save(out); print("wrote", out)
for i in ("B", "C"):
    face = render(i, "relaxed_face")
    if face:
        f = square(face); p = os.path.join(HERE, "inventor-%s-face-v3.png" % i); f.save(p); print("wrote", p)
