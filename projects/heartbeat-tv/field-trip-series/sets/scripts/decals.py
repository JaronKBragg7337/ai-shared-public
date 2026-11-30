# Pillow textures for the set sheets: truck liveries (Heartbeat News look + the pair's own additions), roof pad
# markings, control-room screen pictures. All our own drawings. Writes into sets/tex/.   python decals.py
import os, math, random
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageChops

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); TEX = os.path.join(HERE, "tex"); os.makedirs(TEX, exist_ok=True)
NAVY = (11, 31, 77); RED = (225, 29, 46); GOLD = (242, 180, 0); CREAM = (236, 230, 212); PAPER = (244, 241, 234)
WDARK = (34, 27, 21); WDARK2 = (43, 34, 26); TEAL = (32, 92, 84); WARM = (184, 94, 77); AMBER = (240, 195, 107); WHITE = (255, 255, 255)
PX = 400  # pixels per metre on the liveries

def cond(s): return ImageFont.truetype("C:/Windows/Fonts/ARIALNB.TTF", int(s))
def bahn(s, w="Bold"):
    f = ImageFont.truetype("C:/Windows/Fonts/bahnschrift.ttf", int(s))
    try: f.set_variation_by_name(w)
    except Exception: pass
    return f

def hbn_logo(size, stroke=True):
    """Heartbeat News bug: navy rounded square, white border, HBN, red heartbeat line (news/index.html #hbn)."""
    s = size / 100.0; im = Image.new("RGBA", (size, size), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((2 * s, 2 * s, 98 * s, 98 * s), radius=18 * s, fill=NAVY + (255,), outline=WHITE + (255,) if stroke else None, width=max(1, int(3.5 * s)))
    d.text((50 * s, 36 * s), "HBN", font=cond(30 * s), fill=WHITE + (255,), anchor="mm")
    pts = [(8, 66), (30, 66), (38, 54), (47, 87), (58, 45), (66, 66), (92, 66)]
    d.line([(x * s, y * s) for x, y in pts], fill=RED + (255,), width=max(2, int(7 * s)), joint="curve")
    return im

def ho_logo(size, bg=(0, 0, 0), fg=WHITE):
    """Heartbeat Observatory H (brand/h-heartbeat.svg)."""
    s = size / 512.0; im = Image.new("RGBA", (size, size), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((0, 0, size - 1, size - 1), radius=112 * s, fill=bg + (255,))
    d.rounded_rectangle((92 * s, 104 * s, 160 * s, 408 * s), radius=6 * s, fill=fg + (255,))
    d.rounded_rectangle((352 * s, 104 * s, 420 * s, 408 * s), radius=6 * s, fill=fg + (255,))
    d.line([(150 * s, 256 * s), (222 * s, 256 * s), (246 * s, 150 * s), (274 * s, 362 * s), (294 * s, 256 * s), (362 * s, 256 * s)], fill=fg + (255,), width=int(28 * s), joint="curve")
    return im

def wordmark(h, news_col=RED, hb_col=WHITE):
    f = cond(h); a = "HEARTBEAT "; b = "NEWS"
    tmp = ImageDraw.Draw(Image.new("RGBA", (10, 10))); wa = tmp.textlength(a, font=f); wb = tmp.textlength(b, font=f)
    im = Image.new("RGBA", (int(wa + wb + 4), int(h * 1.15)), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.text((0, h * 0.55), a, font=f, fill=hb_col + (255,), anchor="lm"); d.text((wa, h * 0.55), b, font=f, fill=news_col + (255,), anchor="lm")
    return im

def heartbeat_line(d, x0, y, w, amp, col, width):
    pts = [(0, 0), (0.30, 0), (0.38, -0.35), (0.47, 0.6), (0.58, -0.9), (0.66, 0), (1.0, 0)]
    d.line([(x0 + w * px, y + amp * py) for px, py in pts], fill=col, width=width, joint="curve")

def wear(im, amount=0.25, seed=1, scale=6):
    """peeled / sun-faded vinyl: a few blotchy peels + sparse fine chips + uneven fade (alpha only)"""
    import numpy as np
    rng = np.random.default_rng(seed); w, h = im.size
    def field(cell):
        lo = rng.random((max(2, h // cell), max(2, w // cell))).astype("float32")
        return np.asarray(Image.fromarray((lo * 255).astype("uint8")).resize((w, h), Image.BICUBIC).filter(ImageFilter.GaussianBlur(cell / 3)), "float32") / 255
    blot = field(scale * 22) * 0.6 + field(scale * 6) * 0.4
    fine = rng.random((h, w)).astype("float32")
    keep = (blot > np.quantile(blot, amount * 0.55)) & (fine > amount * 0.12)
    fadef = 0.82 + 0.18 * field(scale * 40)
    a = np.asarray(im.split()[3], "float32") * keep * fadef
    im.putalpha(Image.fromarray(a.clip(0, 255).astype("uint8"))); return im

def fade(im, k=0.85):
    a = im.split()[3].point(lambda v: int(v * k)); im.putalpha(a); return im

def paste(base, im, xy): base.alpha_composite(im, (int(xy[0]), int(xy[1])))

def M2P(x, z, x0, z1):  # metres (body coords) -> pixels in a livery (origin top-left = (x0, z1))
    return (x - x0) * PX, (z1 - z) * PX

# ------------------------------------------------------------------ liveries
def livery_A():
    """Step van A, cream body: Heartbeat News navy belt band + wordmark (kept from the news days), worn;
    the pair's additions: teal hand-painted pinstripe, the H-heartbeat badge, a stencil unit number, sticker patches."""
    x0, x1, z0, z1 = 0.0, 7.1, 0.45, 3.0
    W, H = int((x1 - x0) * PX), int((z1 - z0) * PX); im = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    # warm-dark skirt
    d.rectangle((0, M2P(0, 0.95, x0, z1)[1], W, H), fill=WDARK2 + (255,))
    # navy belt band with red pinline
    yb0 = M2P(0, 1.95, x0, z1)[1]; yb1 = M2P(0, 1.35, x0, z1)[1]
    band = Image.new("RGBA", (W, H), (0, 0, 0, 0)); bd = ImageDraw.Draw(band)
    bd.rectangle((0, yb0, M2P(5.05, 0, x0, z1)[0], yb1), fill=NAVY + (255,))
    bd.rectangle((0, yb1, M2P(5.05, 0, x0, z1)[0], yb1 + 18), fill=RED + (255,))
    wm = wordmark(0.25 * PX); paste(band, wm, (M2P(0.22, 0, x0, z1)[0], yb0 + (yb1 - yb0 - wm.height) / 2))
    lg = hbn_logo(int(0.85 * PX)); paste(band, lg, (M2P(4.22, 0, x0, z1)[0], M2P(0, 2.12, x0, z1)[1]))
    band = wear(band, 0.07, 3, 5); paste(im, band, (0, 0))
    # ghost of an old, bigger "LIVE" sticker that was peeled off (residue)
    gh = Image.new("RGBA", (W, H), (0, 0, 0, 0)); gd = ImageDraw.Draw(gh)
    gd.text(M2P(0.6, 2.62, x0, z1), "LIVE  ON  LOCATION", font=cond(0.30 * PX), fill=(205, 196, 170, 70), anchor="lm")
    paste(im, wear(gh, 0.35, 9, 3), (0, 0))
    # their own: teal pinstripe with heartbeat kick, H badge, stencil
    own = Image.new("RGBA", (W, H), (0, 0, 0, 0)); od = ImageDraw.Draw(own)
    yp = M2P(0, 2.25, x0, z1)[1]
    od.line((M2P(0.2, 0, x0, z1)[0], yp, M2P(2.2, 0, x0, z1)[0], yp), fill=TEAL + (255,), width=10)
    heartbeat_line(od, M2P(2.2, 0, x0, z1)[0], yp, 0.9 * PX, 0.35 * PX, TEAL + (255,), 10)
    od.line((M2P(3.1, 0, x0, z1)[0], yp, M2P(5.0, 0, x0, z1)[0], yp), fill=TEAL + (255,), width=10)
    paste(own, ho_logo(int(0.42 * PX), bg=TEAL, fg=PAPER), M2P(5.35, 2.45, x0, z1))
    od.text(M2P(0.35, 1.18, x0, z1), "UNIT 07", font=bahn(0.16 * PX, "SemiBold"), fill=CREAM + (230,), anchor="lm")
    od.text(M2P(3.9, 1.18, x0, z1), "MOBILE  LAB", font=bahn(0.12 * PX, "SemiBold"), fill=AMBER + (220,), anchor="lm")
    paste(im, wear(own, 0.08, 5, 4), (0, 0))
    im.save(os.path.join(TEX, "livery_A.png")); return (x0, x1, z0, z1)

def livery_B():
    """Box truck B: the full Heartbeat News look left on (navy box, red + gold swoosh, big wordmark, HBN bug);
    their additions: a cream panel by the hatch with the H badge + 'DRONE OPS', hazard tape by the hatch."""
    x0, x1, z0, z1 = -0.05, 6.0, 0.85, 3.40
    W, H = int((x1 - x0) * PX), int((z1 - z0) * PX); im = Image.new("RGBA", (W, H), NAVY + (255,)); d = ImageDraw.Draw(im)
    # red + gold sweep along the bottom third
    pts = [(0, M2P(0, 1.55, x0, z1)[1]), (W, M2P(0, 1.95, x0, z1)[1]), (W, M2P(0, 1.80, x0, z1)[1]), (0, M2P(0, 1.38, x0, z1)[1])]
    d.polygon(pts, fill=GOLD + (255,))
    pts = [(0, M2P(0, 1.36, x0, z1)[1]), (W, M2P(0, 1.77, x0, z1)[1]), (W, H), (0, H)]
    d.polygon(pts, fill=RED + (255,))
    d.rectangle((0, M2P(0, 1.05, x0, z1)[1], W, H), fill=(120, 14, 24, 255))
    wm = wordmark(0.50 * PX); paste(im, wm, M2P(0.3, 3.05, x0, z1))
    paste(im, hbn_logo(int(0.80 * PX)), M2P(4.62, 3.22, x0, z1))
    d.text(M2P(0.35, 2.30, x0, z1), "LOCAL  .  LIVE  .  ON THE ROAD", font=cond(0.15 * PX), fill=(200, 210, 230, 255), anchor="lm")
    # their own cream panel (painted over a section) + hazard tape
    own = Image.new("RGBA", (W, H), (0, 0, 0, 0)); od = ImageDraw.Draw(own)
    od.rounded_rectangle((*M2P(3.85, 2.15, x0, z1), *M2P(5.2, 1.60, x0, z1)), radius=18, fill=CREAM + (255,))
    paste(own, ho_logo(int(0.42 * PX), bg=WDARK, fg=CREAM), M2P(3.92, 2.09, x0, z1))
    od.text(M2P(4.43, 1.88, x0, z1), "DRONE OPS", font=bahn(0.17 * PX, "Bold"), fill=WDARK + (255,), anchor="lm")
    paste(im, wear(own, 0.05, 2, 4), (0, 0))
    im = wear(im, 0.015, 7, 2)
    im.save(os.path.join(TEX, "livery_B.png")); return (x0, x1, z0, z1)

def livery_C():
    """Step van C, warm-dark body + cream roof cap (paint on the 3D side): Heartbeat News wordmark in cream as a
    single-colour sponsor mark, faded; their additions: amber chevrons, big H badge, 'FIELD UNIT' stencil, grid ruler."""
    x0, x1, z0, z1 = 0.0, 7.1, 0.45, 3.0
    W, H = int((x1 - x0) * PX), int((z1 - z0) * PX); im = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rectangle((0, 0, W, M2P(0, 2.55, x0, z1)[1]), fill=CREAM + (255,))            # cream roof cap
    d.rectangle((0, M2P(0, 2.55, x0, z1)[1], W, M2P(0, 2.55, x0, z1)[1] + 14), fill=AMBER + (255,))
    spon = Image.new("RGBA", (W, H), (0, 0, 0, 0)); sd = ImageDraw.Draw(spon)
    wm = wordmark(0.36 * PX, news_col=RED, hb_col=CREAM); paste(spon, wm, M2P(0.5, 2.25, x0, z1))
    paste(spon, hbn_logo(int(0.55 * PX)), M2P(4.35, 2.33, x0, z1))
    paste(im, fade(wear(spon, 0.2, 4, 4), 0.9), (0, 0))
    own = Image.new("RGBA", (W, H), (0, 0, 0, 0)); od = ImageDraw.Draw(own)
    for i in range(14):  # amber chevrons along the skirt
        cx = M2P(0.2 + i * 0.36, 0, x0, z1)[0]; y0 = M2P(0, 0.95, x0, z1)[1]; y1 = M2P(0, 0.7, x0, z1)[1]
        od.polygon([(cx, y0), (cx + 60, y0), (cx + 110, (y0 + y1) / 2), (cx + 60, y1), (cx, y1), (cx + 50, (y0 + y1) / 2)], fill=AMBER + (255,))
    od.text(M2P(0.5, 1.25, x0, z1), "FIELD UNIT  07", font=bahn(0.16 * PX, "SemiBold Condensed"), fill=CREAM + (235,), anchor="lm")
    for i in range(41):   # a measuring ruler printed along the belt - they use the truck as a scale bar
        xx = M2P(0.5 + i * 0.1, 0, x0, z1)[0]; yy = M2P(0, 1.45, x0, z1)[1]
        od.line((xx, yy, xx, yy - (46 if i % 10 == 0 else 26 if i % 5 == 0 else 14)), fill=CREAM + (220,), width=5)
        if i % 10 == 0: od.text((xx + 8, yy - 40), "%d m" % (i // 10), font=bahn(30), fill=CREAM + (220,))
    paste(own, ho_logo(int(0.48 * PX), bg=CREAM, fg=WDARK), M2P(5.32, 2.42, x0, z1))
    paste(im, wear(own, 0.12, 6, 4), (0, 0))
    im.save(os.path.join(TEX, "livery_C.png")); return (x0, x1, z0, z1)

# ------------------------------------------------------------------ roof pads (1024 sq)
def pad(name, base, mark, ring=True):
    S = 1024; im = Image.new("RGBA", (S, S), base + (255,)); d = ImageDraw.Draw(im)
    d.rectangle((14, 14, S - 14, S - 14), outline=mark + (255,), width=20)
    if ring: d.ellipse((150, 150, S - 150, S - 150), outline=mark + (255,), width=34)
    heartbeat_line(d, 250, S / 2, S - 500, 230, mark + (255,), 40)
    for cx, cy in ((60, 60), (S - 60, 60), (60, S - 60), (S - 60, S - 60)):
        d.rectangle((cx - 24, cy - 24, cx + 24, cy + 24), fill=mark + (255,))
    im = wear(im.convert("RGBA"), 0.05, 11, 6)
    bg = Image.new("RGBA", (S, S), base + (255,)); bg.alpha_composite(im); bg.save(os.path.join(TEX, name))

# ------------------------------------------------------------------ control-room screens (16:9, 1280x720)
def screen_map(name, accent=AMBER):
    W, H = 1280, 720; im = Image.new("RGB", (W, H), (22, 20, 15)); d = ImageDraw.Draw(im); random.seed(4)
    for i in range(0, W, 64): d.line((i, 0, i, H), fill=(40, 36, 28))
    for j in range(0, H, 64): d.line((0, j, W, j), fill=(40, 36, 28))
    for k in range(26):   # streets
        x = random.randint(0, W); d.line((x, 0, x + random.randint(-300, 300), H), fill=(70, 62, 48), width=random.choice((3, 5, 9)))
    for k in range(18):
        y = random.randint(0, H); d.line((0, y, W, y + random.randint(-200, 200)), fill=(70, 62, 48), width=random.choice((3, 5, 9)))
    d.line((0, 520, 400, 430, 700, 470, 1280, 300), fill=(48, 86, 92), width=30)  # river
    path = [(180, 600), (330, 470), (520, 420), (700, 300), (880, 260), (1020, 170)]
    d.line(path, fill=accent, width=6, joint="curve")
    for p in path: d.ellipse((p[0] - 9, p[1] - 9, p[0] + 9, p[1] + 9), outline=accent, width=4)
    d.polygon([(1020, 150), (1040, 190), (1000, 190)], fill=(224, 86, 74))
    d.rectangle((0, 0, W, 54), fill=(12, 11, 9)); d.text((20, 27), "FLIGHT PLAN   WP 6/6   ALT 92 m   WIND 4.1 m/s SW", font=bahn(26, "SemiBold"), fill=CREAM, anchor="lm")
    d.text((W - 20, 27), "REC", font=bahn(26, "Bold"), fill=(224, 86, 74), anchor="rm")
    im.save(os.path.join(TEX, name))

def screen_tele(name):
    W, H = 1280, 720; im = Image.new("RGB", (W, H), (16, 18, 20)); d = ImageDraw.Draw(im); random.seed(8)
    labels = [("BATTERY", (127, 179, 171)), ("MOTOR TEMP", AMBER), ("ALTITUDE", CREAM), ("LINK", (224, 86, 74))]
    for k, (lab, col) in enumerate(labels):
        y0 = 30 + k * 170; d.text((30, y0), lab, font=bahn(26, "SemiBold"), fill=(150, 150, 140))
        v = 0.5; pts = []
        for i in range(120):
            v = min(0.95, max(0.05, v + random.uniform(-0.06, 0.06))); pts.append((240 + i * 8.4, y0 + 130 - v * 110))
        d.line(pts, fill=col, width=4); d.line((240, y0 + 132, W - 30, y0 + 132), fill=(60, 60, 60), width=2)
        d.text((30, y0 + 50), ["78 %", "41 C", "92 m", "-67 dBm"][k], font=bahn(52, "Bold"), fill=col)
    im.save(os.path.join(TEX, name))

def screen_cam(name):
    W, H = 1280, 720; im = Image.new("RGB", (W, H)); d = ImageDraw.Draw(im)
    for y in range(H):
        t = y / H
        c = (int(150 + 80 * t), int(170 + 50 * t), int(200 + 20 * t)) if y < 380 else (int(70 + 30 * t), int(80 + 20 * t), int(52))
        d.line((0, y, W, y), fill=c)
    random.seed(3)
    for k in range(40):   # rooftops / trees
        x = random.randint(0, W); w = random.randint(30, 140); h = random.randint(20, 110)
        d.rectangle((x, 380 - h, x + w, 390), fill=random.choice([(60, 66, 50), (92, 80, 70), (120, 110, 100), (48, 58, 42)]))
    d.line((W / 2 - 60, H / 2, W / 2 - 15, H / 2), fill=WHITE, width=3); d.line((W / 2 + 15, H / 2, W / 2 + 60, H / 2), fill=WHITE, width=3)
    d.line((W / 2, H / 2 - 60, W / 2, H / 2 - 15), fill=WHITE, width=3); d.line((W / 2, H / 2 + 15, W / 2, H / 2 + 60), fill=WHITE, width=3)
    d.text((30, 30), "CAM 1  4K  1/500", font=bahn(30, "SemiBold"), fill=WHITE); d.text((W - 30, 30), "92 m", font=bahn(30, "SemiBold"), fill=WHITE, anchor="ra")
    im = im.filter(ImageFilter.GaussianBlur(1.2)); im.save(os.path.join(TEX, name))

def screen_box(name):
    """the black box status screen: no picture of the inside, only a progress line (nobody can watch it print)"""
    W, H = 1280, 720; im = Image.new("RGB", (W, H), (10, 10, 10)); d = ImageDraw.Draw(im)
    d.text((W / 2, 220), "PRINTING", font=bahn(80, "Bold"), fill=CREAM, anchor="mm")
    d.text((W / 2, 320), "view locked while printing", font=bahn(36, "Regular"), fill=(150, 145, 130), anchor="mm")
    d.rounded_rectangle((200, 420, 1080, 470), radius=25, outline=(90, 86, 76), width=4)
    d.rounded_rectangle((206, 426, 206 + int(868 * 0.72), 464), radius=19, fill=AMBER)
    d.text((W / 2, 540), "72 %", font=bahn(48, "SemiBold"), fill=AMBER, anchor="mm")
    im.save(os.path.join(TEX, name))

# ------------------------------------------------------------------ truck C v2 (Jaron's pick, 11/29): real-film rebuild
C2_X0, C2_X1, C2_Z0, C2_Z1 = 0.0, 7.1, 0.45, 3.0
def livery_C2():
    """Two images, one per side, drawn in body metres so nothing is mirrored: curb side (-Y, front to the right)
    and street side (+Y, front to the left). Their own marks lead (H badge, FIELD UNIT 07, ruler, chevrons);
    Heartbeat News is a small sponsor line. Vinyl wear is light: fine chips + a little fade, no blotchy peels.
    The cream roof cap is paint (in the 3D shader), not vinyl."""
    x0, x1, z0, z1 = C2_X0, C2_X1, C2_Z0, C2_Z1
    W, H = int((x1 - x0) * PX), int((z1 - z0) * PX)
    for side in ("curb", "street"):
        im = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
        def px(x): return (x - x0) * PX if side == "curb" else (x1 - x) * PX
        def pz(z): return (z1 - z) * PX
        def put_c(sub, xc, zc): paste(im, sub, (px(xc) - sub.width / 2, pz(zc) - sub.height / 2))
        def put_from(sub, xrear, zc):   # left edge at the rear end on the curb side, right edge there on the street side
            x = px(xrear) if side == "curb" else px(xrear) - sub.width
            paste(im, sub, (x, pz(zc) - sub.height / 2))
        d.rectangle((0, pz(2.555), W, pz(2.525)), fill=AMBER + (255,))                   # pinline under the cap
        put_c(ho_logo(int(0.50 * PX), bg=CREAM, fg=WDARK), 0.78, 2.06)
        t = Image.new("RGBA", (int(2.4 * PX), int(0.3 * PX)), (0, 0, 0, 0)); td = ImageDraw.Draw(t)
        tf = bahn(0.21 * PX, "SemiBold Condensed"); tw = td.textlength("FIELD UNIT  07", font=tf)
        t = t.crop((0, 0, int(tw) + 4, t.height)); td = ImageDraw.Draw(t)
        td.text((0, t.height / 2), "FIELD UNIT  07", font=tf, fill=CREAM + (240,), anchor="lm")
        put_from(t, 1.15, 2.12)
        sp = Image.new("RGBA", (int(1.35 * PX), int(0.26 * PX)), (0, 0, 0, 0)); sd = ImageDraw.Draw(sp)
        sd.text((0, sp.height / 2), "with", font=bahn(0.075 * PX, "Regular"), fill=(200, 192, 172, 220), anchor="lm")
        paste(sp, hbn_logo(int(0.21 * PX)), (int(0.16 * PX), int(0.025 * PX)))
        paste(sp, wordmark(0.11 * PX, news_col=RED, hb_col=CREAM), (int(0.42 * PX), int(0.06 * PX)))
        put_from(sp, 1.17, 1.76)
        for i in range(31):     # the metre ruler (they use the truck as a scale bar)
            xx = px(0.45 + i * 0.1); yy = pz(1.42)
            d.line((xx, yy, xx, yy - (44 if i % 10 == 0 else 26 if i % 5 == 0 else 14)), fill=CREAM + (215,), width=5)
            if i % 10 == 0:
                d.text((xx + (8 if side == "curb" else -8), yy - 38), "%d m" % (i // 10), font=bahn(28), fill=CREAM + (215,), anchor="la" if side == "curb" else "ra")
        d.line((px(0.45), pz(1.42), px(3.45), pz(1.42)), fill=CREAM + (200,), width=4)
        for i in range(13):     # amber chevrons along the skirt, pointing forward on both sides
            xa = 0.25 + i * 0.36; ya, yb = pz(0.93), pz(0.72); ym = (ya + yb) / 2
            pts = [(xa, ya), (xa + 0.15, ya), (xa + 0.27, ym), (xa + 0.15, yb), (xa, yb), (xa + 0.12, ym)]
            d.polygon([(px(x), y) for x, y in pts], fill=AMBER + (255,))
        n = Image.new("RGBA", (int(0.4 * PX), int(0.24 * PX)), (0, 0, 0, 0)); nd = ImageDraw.Draw(n)   # fleet number, cab doors
        nd.text((n.width / 2, n.height / 2), "07", font=bahn(0.2 * PX, "Bold Condensed"), fill=CREAM + (235,), anchor="mm")
        put_c(n, 5.15, 1.45)
        if side == "curb":      # small stencil on the crew door
            s2 = Image.new("RGBA", (int(0.7 * PX), int(0.1 * PX)), (0, 0, 0, 0)); s2d = ImageDraw.Draw(s2)
            s2d.text((s2.width / 2, s2.height / 2), "CREW DOOR", font=bahn(0.06 * PX, "SemiBold"), fill=CREAM + (200,), anchor="mm")
            put_c(s2, 3.975, 2.35)
        im = wear(im, 0.012, 21 if side == "curb" else 22, 2)
        im.save(os.path.join(TEX, "livery_C2_%s.png" % side))
    return (x0, x1, z0, z1)

def rear_C2():
    """rear door decal (one image across both leaves): unit name, sponsor bug, 'DRONE OPS - KEEP BACK 3 m'."""
    Wd, Hd = int(2.0 * PX), int(1.0 * PX); im = Image.new("RGBA", (Wd, Hd), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.text((Wd / 2, 0.22 * PX), "FIELD UNIT  07", font=bahn(0.16 * PX, "SemiBold Condensed"), fill=CREAM + (235,), anchor="mm")
    paste(im, hbn_logo(int(0.16 * PX)), (Wd / 2 - 0.4 * PX, 0.36 * PX))
    paste(im, wordmark(0.08 * PX, news_col=RED, hb_col=CREAM), (Wd / 2 - 0.2 * PX, 0.395 * PX))
    d.text((Wd / 2, 0.75 * PX), "DRONE OPS  -  KEEP BACK 3 m", font=bahn(0.07 * PX, "SemiBold"), fill=AMBER + (230,), anchor="mm")
    im = wear(im, 0.03, 23, 2); im.save(os.path.join(TEX, "rear_C2.png"))

def plate_C2():
    """our own plate look (not a real state design)"""
    im = Image.new("RGB", (600, 300), (236, 232, 218)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((6, 6, 594, 294), radius=22, outline=(40, 40, 40), width=6)
    d.text((300, 60), "FIELD  UNIT", font=bahn(40, "SemiBold"), fill=(11, 31, 77), anchor="mm")
    d.text((300, 170), "HB 0707", font=bahn(130, "Bold Condensed"), fill=(30, 30, 30), anchor="mm")
    d.text((300, 262), "HEARTBEAT OBSERVATORY", font=bahn(26, "Regular"), fill=(90, 90, 90), anchor="mm")
    for (x, y) in ((40, 40), (560, 40), (40, 260), (560, 260)): d.ellipse((x - 9, y - 9, x + 9, y + 9), fill=(150, 150, 150))
    im = im.filter(ImageFilter.GaussianBlur(0.6)); im.save(os.path.join(TEX, "plate_C2.png"))

def tire_text():
    """sidewall lettering strip (height map: white = raised), our own tyre name; wraps twice round the wall."""
    Wt, Ht = 4096, 128; im = Image.new("L", (Wt, Ht), 0); d = ImageDraw.Draw(im)
    txt = "FIELDLINE  RT-7    225/70R19.5    LOAD RANGE F    TUBELESS"
    d.text((60, Ht / 2), txt, font=bahn(70, "Bold"), fill=255, anchor="lm")
    d.text((Wt / 2 + 60, Ht / 2), txt, font=bahn(70, "Bold"), fill=255, anchor="lm")
    im = im.filter(ImageFilter.GaussianBlur(1.2)); im.save(os.path.join(TEX, "tire_text.png"))

def bin_labels():
    im = Image.new("RGB", (1024, 64), (238, 236, 228)); d = ImageDraw.Draw(im)
    for k, t in enumerate(["M3 SCREWS", "PROPS 5in", "XT60", "ESC", "M2 NUTS", "ZIP TIES", "SERVOS", "LEDs"]):
        d.text((k * 128 + 64, 32), t, font=bahn(22, "SemiBold"), fill=(40, 40, 40), anchor="mm")
        d.line((k * 128, 0, k * 128, 64), fill=(180, 180, 170), width=3)
    im.save(os.path.join(TEX, "bin_labels.png"))

def notes_C2():
    """paper bits for the lived-in desk: a flight checklist and two sticky notes"""
    im = Image.new("RGB", (600, 800), (240, 236, 226)); d = ImageDraw.Draw(im)
    d.text((40, 50), "PRE-FLIGHT", font=bahn(44, "Bold"), fill=(30, 30, 30))
    for k, t in enumerate(["props tight", "batt > 90%", "GPS lock", "link -70 dBm", "wind < 8 m/s", "airspace ok", "pad clear"]):
        d.rectangle((40, 140 + k * 80, 70, 170 + k * 80), outline=(40, 40, 40), width=3)
        if k < 5: d.line((44, 155 + k * 80, 55, 168 + k * 80, 72, 132 + k * 80), fill=(20, 60, 140), width=5)
        d.text((95, 155 + k * 80), t, font=bahn(34, "Regular"), fill=(40, 40, 40), anchor="lm")
    im.save(os.path.join(TEX, "note_checklist.png"))
    for k, (col, lines) in enumerate((((240, 214, 90), ("box: 2h", "no peeking")), ((150, 210, 200), ("call HBN", "4:30")))):
        s = Image.new("RGB", (256, 256), col); sd = ImageDraw.Draw(s)
        for j, ln in enumerate(lines): sd.text((20, 50 + j * 70), ln, font=bahn(44, "SemiBold"), fill=(40, 40, 40))
        s.save(os.path.join(TEX, "sticky_%d.png" % k))
    # whiteboard on the bulkhead: a hand-kept flight log (slightly wobbly marker lines, smudges)
    random.seed(12); wb = Image.new("RGB", (1140, 840), (236, 238, 236)); wd = ImageDraw.Draw(wb)
    for k in range(6):   # ghost smudges of old wiped writing
        x, y = random.randint(40, 900), random.randint(60, 700)
        wd.text((x, y), random.choice(["alt 120", "test 3", "BATT", "-> pad"]), font=bahn(54, "Regular"), fill=(214, 218, 216))
    wd.text((40, 30), "FLIGHT LOG", font=bahn(64, "Bold"), fill=(30, 40, 90))
    rows = [("11/27", "survey W", "22 min", "ok"), ("11/28", "roof scan", "18 min", "ok"), ("11/29", "box print", "--", "wait")]
    for k, r in enumerate(rows):
        y = 150 + k * 95
        for j, t in enumerate(r): wd.text((40 + j * 270 + random.randint(-4, 4), y + random.randint(-4, 4)), t, font=bahn(46, "Regular"), fill=(40, 40, 40) if j < 3 else (170, 40, 40))
        wd.line((30, y + 70, 1110, y + 72 + random.randint(-3, 3)), fill=(150, 150, 160), width=3)
    wd.text((40, 470), "DO NOT OPEN THE BOX", font=bahn(58, "Bold"), fill=(170, 40, 40))
    wd.text((40, 550), "until it glows.", font=bahn(52, "Regular"), fill=(40, 40, 40))
    wd.ellipse((820, 600, 1080, 800), outline=(30, 92, 84), width=6); wd.text((950, 700), "07", font=bahn(80, "Bold"), fill=(30, 92, 84), anchor="mm")
    wb.filter(ImageFilter.GaussianBlur(0.8)).save(os.path.join(TEX, "whiteboard_C2.png"))

if __name__ == "__main__":
    import sys
    if "C2" in sys.argv:
        livery_C2(); rear_C2(); plate_C2(); tire_text(); bin_labels(); notes_C2(); print("C2 ok"); sys.exit(0)
    print("A", livery_A()); print("B", livery_B()); print("C", livery_C())
    pad("pad_A.png", (58, 64, 62), CREAM); pad("pad_B.png", (30, 30, 34), GOLD); pad("pad_C.png", TEAL, CREAM, ring=False)
    screen_map("scr_map.png"); screen_tele("scr_tele.png"); screen_cam("scr_cam.png"); screen_box("scr_box.png")
    print("ok")
