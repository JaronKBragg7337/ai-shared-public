# Field-trip leads, v4b fix round (11/29 evening): him (Inventor B v4b) + her (Lead_W option 3, his partner's pick), from the Unreal
# renders (ue_sheet_v2.py). Same layout helpers as make_sheets_v4.py.
#   python make_sheets_v4b.py
# inventor/inventor-B-v4b.png - him alone: 3/4, action pose, face
# woman/lead-W3-v2.png         - her: front, 3/4, face
# woman/pair-v4b.png           - him + her side by side, same camera + same floor (renders with INV_CAM_H=190 INV_PREFIX=pair_)
import os, sys, json
from PIL import Image, ImageDraw
import numpy as np
CH = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(CH, "inventor", "scripts"))
from make_sheets import fit, BG, INK, SOFT, F
from make_sheets_v2 import crop_figure, square, panel
WO = json.load(open(os.path.join(CH, "woman", "scripts", "options.json")))
IO = json.load(open(os.path.join(CH, "inventor", "scripts", "options.json")))
def R(who, i, name):
    p = os.path.join(CH, who, "assets", i, "renders_v2", "%s_0001.png" % name)
    return Image.open(p).convert("RGB") if os.path.exists(p) else None
def wrap(d, text, font, width):
    lines, cur = [], ""
    for w in text.split():
        t = (cur + " " + w).strip()
        if d.textlength(t, font=font) > width: lines.append(cur); cur = w
        else: cur = t
    return lines + [cur]
def top_of(who, i):
    p = os.path.join(CH, who, "assets", i, "extras.json" if who == "woman" else "hair_wild.json")
    return json.load(open(p))["top"] if os.path.exists(p) else None

# ---- inventor-B-v4b.png
c = Image.new("RGB", (1920, 1080), BG); d = ImageDraw.Draw(c)
d.text((960, 22), "THE INVENTOR  -  B v4b (about 30, shorter, rounder)", font=F(38, True), fill=INK, anchor="mt")
q, act, face = R("inventor", "B4", "relaxed_q34"), R("inventor", "B4", "action_q34"), R("inventor", "B4", "relaxed_face")
panel(c, crop_figure(q) if q else None, (60, 110, 360, 860), "3/4")
panel(c, crop_figure(act) if act else None, (450, 110, 360, 860), "ACTION")
panel(c, square(face) if face else None, (850, 110, 620, 620), "FACE")
for n, ln in enumerate(wrap(d, IO["B4"]["desc"], F(24), 620)): d.text((850, 790 + n * 33), ln, font=F(24), fill=INK)
d.text((850, 940), "v4b: sweatshirt drapes smoothly over the chest and belly, hands off the hips, dark socks.", font=F(19), fill=SOFT)
d.text((850, 968), "v3 (Inventor_B) and the v4 renders kept as backups.", font=F(19), fill=SOFT)
out = os.path.join(CH, "inventor", "inventor-B-v4b.png"); c.save(out); print("wrote", out)

# ---- lead-W3-v2.png
o = WO["W3"]; c = Image.new("RGB", (1920, 1080), BG); d = ImageDraw.Draw(c)
d.text((960, 22), "LEAD_W  -  option 3, v2 (his partner's pick)", font=F(38, True), fill=INK, anchor="mt")
fr, q3, fc = R("woman", "W3", "relaxed_front"), R("woman", "W3", "relaxed_q34"), R("woman", "W3", "relaxed_face")
panel(c, crop_figure(fr) if fr else None, (60, 110, 360, 860), "FRONT")
panel(c, crop_figure(q3) if q3 else None, (450, 110, 360, 860), "3/4")
panel(c, square(fc) if fc else None, (850, 110, 620, 620), "FACE")
for n, ln in enumerate(wrap(d, o["desc"], F(24), 620)): d.text((850, 790 + n * 33), ln, font=F(24), fill=INK)
d.text((850, 940), "v2: fitted sweater (softer shoulders, close sleeves, bust shape toned down), clear crown knot, side-swept bangs.", font=F(19), fill=SOFT)
d.text((850, 968), "Face, skin, height and colours unchanged. Options 1 and 2 untouched.", font=F(19), fill=SOFT)
out = os.path.join(CH, "woman", "lead-W3-v2.png"); c.save(out); print("wrote", out)

# ---- pair-v4b.png: same camera, so crop the same vertical band from both and set them side by side
him, her = R("inventor", "B4", "pair_relaxed_front"), R("woman", "W3", "pair_relaxed_front")
if him and her:
    def band(im, half=330):
        a = np.asarray(im).astype(int); wall = np.median(a[5:60, 5:60].reshape(-1, 3), 0)
        cols = np.where((np.abs(a[: int(im.height * 0.75)] - wall).sum(2) > 60).any(0))[0]; cx = int(np.median(cols)) if len(cols) else im.width // 2
        return im.crop((cx - half, int(im.height * 0.12), cx + half, int(im.height * 0.93)))
    a_, b_ = band(him), band(her); H = 900; s = H / a_.height
    a_ = a_.resize((int(a_.width * s), H), Image.LANCZOS); b_ = b_.resize((int(b_.width * s), H), Image.LANCZOS)
    c = Image.new("RGB", (1920, 1080), BG); d = ImageDraw.Draw(c)
    d.text((960, 18), "THE LEADS  -  him (Inventor B v4b) and her (Lead_W option 3, v2)", font=F(36, True), fill=INK, anchor="mt")
    c.paste(a_, (960 - a_.width, 100)); c.paste(b_, (960, 100))
    th, tw = top_of("inventor", "B4"), top_of("woman", "W3")
    lab = "Same camera, same floor. Head height: him %s, her %s (hair, knot and shoes not counted)." % (
        "%.0f cm" % (th * 100) if th else "?", "%.0f cm" % (tw * 100) if tw else "?")
    d.text((960, 1050), lab, font=F(21), fill=SOFT, anchor="mt")
    out = os.path.join(CH, "woman", "pair-v4b.png"); c.save(out); print("wrote", out)
else: print("pair renders missing", him is None, her is None)
