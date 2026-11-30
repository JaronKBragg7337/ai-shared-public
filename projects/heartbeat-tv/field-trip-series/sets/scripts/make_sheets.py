# Lay out the set design sheets from the renders in sets/renders (Pillow), same look as the inventor sheets.
#   python make_sheets.py   -> sets/truck-options.png, truck-option-<A|B|C>.png, box-options.png, box-option-<A|B|C>.png,
#                              scale-inventorB-box.png (if the Unreal scale render exists)
import os, random
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageChops
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); R = os.path.join(HERE, "renders")
BG = (243, 237, 227); INK = (38, 34, 30); SOFT = (120, 110, 100); LINE = (215, 205, 192)
F = lambda s, b=False: ImageFont.truetype("C:/Windows/Fonts/%s" % ("seguisb.ttf" if b else "segoeui.ttf"), s)

TRUCK = {
    "A": ("Cream walk-in", "An old step van kept in its news-day cream, with the navy Heartbeat News band still on it (peeling a bit). "
          "Their own: a teal pinstripe with a heartbeat kick, the H badge, a top-hinged side hatch with a launch shelf, "
          "a landing pad on the back of the roof, the news mast folded down with a small dish."),
    "B": ("Navy news box truck", "A box truck that still wears the full Heartbeat News look (navy, red and gold sweep, big wordmark). "
          "Their own: a cream 'DRONE OPS' panel, a food-truck style awning window with a counter and battery rack, "
          "a gold-marked pad on the roof, the telescopic mast part-way up with dish and panel antennas."),
    "C": ("Warm-dark field unit", "A step van repainted warm dark with a cream roof cap; Heartbeat News is a smaller sponsor mark. "
          "Their own: amber chevrons, a metre ruler along the side (the truck is their scale bar), a slide-out launch drawer, "
          "a teal pad, a lattice antenna mast with two yagis, a solar panel."),
}
BOX = {
    "A": ("Monolith", "Plain satin-black cabinet, nothing on it but a thin line. When a print is done an amber light-line "
          "wakes up around the door and across the top. Slatted door rolls up into the head."),
    "B": ("Workshop cabinet", "Black powder-coated steel, round corner posts, a roll-drum housing on top, feet. Done = a warm "
          "white band on the drum, the side vents light up and it glows onto the floor underneath."),
    "C": ("Smoked kiln", "Deep gloss black, slightly tapered. Done = faint teal veins glow up through the whole shell, "
          "like light under smoked glass, plus two door seams."),
}

def load(name):
    p = os.path.join(R, name + ".png")
    return film(Image.open(p).convert("RGB")) if os.path.exists(p) else None

def film(im, grain=3.0, vig=0.16):
    """light film look for the sheet copies only: soft vignette + fine grain"""
    w, h = im.size
    mask = Image.radial_gradient("L").resize((w, h), Image.BICUBIC)             # 0 centre -> 255 edge
    mask = mask.point(lambda v: int(255 - min(255, v * v / 255 * vig * 1.6)))
    im = ImageChops.multiply(im, Image.merge("RGB", (mask, mask, mask)))
    n = Image.effect_noise((w, h), grain * 8).point(lambda v: int(128 + (v - 128) * 0.12))
    return ImageChops.add(im, Image.merge("RGB", (n, n, n)), 1.0, -128)

def fit(im, w, h, cover=True):
    s = (max if cover else min)(w / im.width, h / im.height); im = im.resize((max(1, round(im.width * s)), max(1, round(im.height * s))), Image.LANCZOS)
    if cover:
        x = (im.width - w) // 2; y = (im.height - h) // 2; im = im.crop((x, y, x + w, y + h))
    return im

def panel(c, im, box, label=None, inside=False):
    x, y, w, h = box; d = ImageDraw.Draw(c)
    if im is None:
        d.rectangle((x, y, x + w, y + h), outline=SOFT); d.text((x + 10, y + 10), "missing", font=F(20), fill=SOFT); return
    c.paste(fit(im, w, h), (x, y))
    if label:
        if inside:
            d.rectangle((x, y + h - 34, x + w, y + h), fill=(30, 26, 22)); d.text((x + w // 2, y + h - 17), label, font=F(19, True), fill=(236, 230, 212), anchor="mm")
        else: d.text((x + w // 2, y + h + 8), label, font=F(21, True), fill=SOFT, anchor="mt")

def wrap(d, text, font, width):
    out, cur = [], ""
    for w in text.split():
        t = (cur + " " + w).strip()
        if d.textlength(t, font=font) > width: out.append(cur); cur = w
        else: cur = t
    return out + [cur]

def para(d, xy, text, size, width, fill=INK, lh=1.38):
    x, y = xy
    for ln in wrap(d, text, F(size), width): d.text((x, y), ln, font=F(size), fill=fill); y += int(size * lh)
    return y

def header(c, kicker, title, sub=None):
    d = ImageDraw.Draw(c); d.text((48, 26), kicker, font=F(28, True), fill=SOFT); d.text((48, 60), title, font=F(52, True), fill=INK)
    if sub: d.text((48 + d.textlength(title, font=F(52, True)) + 30, 92), sub, font=F(24), fill=SOFT, anchor="ls")
    d.line((48, 140, 1872, 140), fill=LINE, width=2); return d

def truck_sheet(i):
    name, desc = TRUCK[i]; c = Image.new("RGB", (1920, 1080), BG); d = header(c, "THE TRUCK HQ  -  drone-truck series", "Option %s" % i, name)
    panel(c, load("truck_%s_front" % i), (48, 160, 1200, 675), "OUTSIDE - front 3/4")
    panel(c, load("truck_%s_rear" % i), (1272, 160, 600, 310), "OUTSIDE - roof + hatch", inside=True)
    panel(c, load("truck_%s_inside" % i), (1272, 485, 600, 350), "INSIDE - control room, bench, the black box", inside=True)
    para(d, (48, 900), desc, 24, 1800)
    d.text((1872, 1050), "Blender Cycles, our own model. Heartbeat News marks from the site.", font=F(18), fill=SOFT, anchor="rs")
    out = os.path.join(HERE, "truck-option-%s.png" % i); c.save(out); print("wrote", out)

def truck_contact():
    c = Image.new("RGB", (1920, 1080), BG); d = ImageDraw.Draw(c)
    d.text((960, 24), "THE TRUCK HQ - three options", font=F(40, True), fill=INK, anchor="mt")
    for k, i in enumerate("ABC"):
        x = 24 + k * 632; name, desc = TRUCK[i]
        d.text((x, 92), "%s  -  %s" % (i, name), font=F(30, True), fill=INK)
        panel(c, load("truck_%s_front" % i), (x, 140, 608, 342))
        panel(c, load("truck_%s_rear" % i), (x, 492, 300, 169), "roof + hatch", inside=True)
        panel(c, load("truck_%s_inside" % i), (x + 308, 492, 300, 169), "inside", inside=True)
        para(d, (x, 680), desc, 20, 600)
    out = os.path.join(HERE, "truck-options.png"); c.save(out); print("wrote", out)

STATES = [("closed", "CLOSED (printing)"), ("glow", "DONE - it glows"), ("open", "DOOR UP")]
def box_sheet(i):
    name, desc = BOX[i]; c = Image.new("RGB", (1920, 1080), BG); d = header(c, "THE BLACK BOX PRINTER", "Look %s" % i, name)
    for k, (s, lab) in enumerate(STATES):
        panel(c, load("box_%s_%s" % (i, s)), (48 + k * 610, 165, 590, 738), lab)
    para(d, (48, 950), desc, 24, 1800)
    out = os.path.join(HERE, "box-option-%s.png" % i); c.save(out); print("wrote", out)

def box_contact():
    c = Image.new("RGB", (1920, 1080), BG); d = ImageDraw.Draw(c)
    d.text((960, 20), "THE BLACK BOX PRINTER - three looks", font=F(40, True), fill=INK, anchor="mt")
    for r, i in enumerate("ABC"):
        y = 84 + r * 332; name, desc = BOX[i]
        d.text((40, y + 6), i, font=F(96, True), fill=INK); d.text((40, y + 132), name, font=F(28, True), fill=INK)
        for k, (s, lab) in enumerate(STATES):
            panel(c, load("box_%s_%s" % (i, s)), (300 + k * 262, y, 252, 315), lab.split(" (")[0].split(" -")[0], inside=True)
        para(d, (1110, y + 20), desc, 23, 770)
    out = os.path.join(HERE, "box-options.png"); c.save(out); print("wrote", out)

def scale_sheet():
    im = None
    for f in sorted(os.listdir(R)):
        if f.startswith("scale_inventorB_box"): im = Image.open(os.path.join(R, f)).convert("RGB"); src = f
    if im is None: print("no scale render"); return
    c = Image.new("RGB", (1920, 1080), BG); d = header(c, "THE BLACK BOX PRINTER", "For scale", "Inventor B beside box look A")
    panel(c, film(im), (240, 165, 1440, 810))
    d.text((960, 1000), "Unreal 5.8: MetaHuman Inventor_B (v3 clothes, wild hair) + the box exported from Blender (plain black material in Unreal).", font=F(20), fill=SOFT, anchor="mt")
    out = os.path.join(HERE, "scale-inventorB-box.png"); c.save(out); print("wrote", out)

# ---------------------------------------------------------------- C v2 sheets (Jaron's pick 11/29, real-film rebuild)
def bloom(im, thresh=170, radius=16, amount=0.55):
    """soft light bloom for the glow shots (what a real lens does around bright light)"""
    lum = im.convert("L").point(lambda v: 0 if v < thresh else int((v - thresh) * 255 / (255 - thresh)))
    m = Image.merge("RGB", (lum, lum, lum)); hi = ImageChops.multiply(im, m)
    g = hi.filter(ImageFilter.GaussianBlur(radius)); g2 = hi.filter(ImageFilter.GaussianBlur(radius * 3))
    g = ImageChops.add(g, g2, 1.0); g = g.point(lambda v: int(v * amount))
    return ImageChops.screen(im, g)

def load2(name, glow=False):
    p = os.path.join(R, name + ".png")
    if not os.path.exists(p): return None
    im = Image.open(p).convert("RGB")
    return film(bloom(im) if glow else im)

def truck_c2_sheet():
    c = Image.new("RGB", (1920, 1080), BG)
    d = header(c, "THE TRUCK HQ  -  drone-truck series", "Truck C  v2", "Warm-dark field unit, rebuilt for real-film realism")
    for k, (v, lab) in enumerate((("front", "OUTSIDE - front 3/4"), ("side", "OUTSIDE - curb side, crew door"), ("rear", "OUTSIDE - rear doors open"))):
        panel(c, load2("truckC2_%s" % v), (48 + k * 612, 160, 600, 338), lab, inside=True)
    panel(c, load2("truckC2_inside"), (48, 512, 906, 452), "INSIDE - looking back at the box (bench left, control desk right)", inside=True)
    panel(c, load2("truckC2_desk"), (966, 512, 906, 452), "INSIDE - control desk, rack, shelving, walk-through to the cab", inside=True)
    para(d, (48, 978), "Same step van, now built like a real one: hollow body, every door its own panel with a 5 mm gap and rubber seal, "
         "no food-truck window (a plain crew door with hinges, grab bar and step), true-size tyres with sidewall lettering, road "
         "grime that rises from the ground and sprays behind the wheels. Inside: diamond-plate floor, plywood lining, cable tray, "
         "the box bolted down at the back.", 19, 1824, lh=1.32)
    out = os.path.join(HERE, "truck-C-v2.png"); c.save(out); print("wrote", out)

def box_c2_sheet():
    c = Image.new("RGB", (1920, 1080), BG)
    d = header(c, "THE BLACK BOX PRINTER", "Box C  v2", "Smoked kiln, rebuilt: light under the glass, not a pattern on it")
    for k, (s, lab) in enumerate((("closed", "CLOSED (printing)"), ("glow", "DONE - it glows"), ("open", "DOOR UP"))):
        panel(c, load2("boxC2_%s" % s, glow=(s != "closed")), (48 + k * 412, 160, 400, 640), lab)
    bt = load2("truckC2_boxtruck", glow=True)
    panel(c, bt, (1284, 160, 588, 331), "IN THE TRUCK - done, at night", inside=True)
    g = load2("boxC2_glow", glow=True)
    if g is not None:
        w, h = g.size; x0, y0 = int(w * 0.44), int(h * 0.6); cw = int(w * 0.52); det = g.crop((x0, y0, x0 + cw, y0 + int(cw * 297 / 588)))
        panel(c, det, (1284, 503, 588, 297), "DETAIL - soft light under the gloss (side and base band)", inside=True)
    para(d, (48, 862), "Deep gloss black cabinet, slightly tapered, satin roll-up slatted door in side tracks. When a print is done, faint "
         "teal light rises through the shell like light under smoked glass: soft lines with a glow round them, brighter low, fading "
         "in and out, under a clear coat that still reflects the room. Light leaks out of the two door seams. Then the door rolls "
         "up into the head: matte ceramic-grey chamber, a lit pad, a little mist, the printed quad.", 22, 1824, lh=1.36)
    d.text((1872, 1050), "Blender Cycles, our own model. Grain, vignette and a soft lens bloom added on the sheet only.", font=F(18), fill=SOFT, anchor="rs")
    out = os.path.join(HERE, "box-C-v2.png"); c.save(out); print("wrote", out)

if __name__ == "__main__":
    import sys
    if "C2" in sys.argv:
        truck_c2_sheet(); box_c2_sheet(); sys.exit(0)
    for i in "ABC": truck_sheet(i); box_sheet(i)
    truck_contact(); box_contact(); scale_sheet()
