# Pillow boards for Science 8.12 One Light-Day Home (Voyager 1) (cream-paper look, same family as ep6-ep10).  python diagram.py [FRAMES_DIR] [--force] [--only=name] [--preview]
import math, os, sys, random
from PIL import Image, ImageDraw, ImageFont
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from shots import SHOTS, FPS
OUT = next((a for a in sys.argv[1:] if not a.startswith("--")), "C:/Users/lilli/Renders/voyager-ep12/frames")
W, H, SS = 1280, 720, 2
CREAM = (243, 237, 224); INK = (46, 40, 34); DIM = (120, 110, 96); RULE = (200, 190, 172); PAPER = (236, 226, 206)
AMBER = (196, 120, 28); RED = (178, 70, 52); BLUE = (62, 110, 170); MARS = (196, 110, 62); MARSD = (150, 78, 44)
MOON = (118, 110, 100); MOOND = (80, 74, 68); CAP = (240, 240, 236)
FD = "C:/Windows/Fonts/"
_f = {}
def font(kind, size):
    k = (kind, size)
    if k not in _f: _f[k] = ImageFont.truetype(FD + {"serif": "georgiab.ttf", "serifr": "georgia.ttf", "sans": "segoeui.ttf", "sansb": "segoeuib.ttf", "sansl": "segoeuil.ttf"}[kind], size * SS)
    return _f[k]
def ease(x): x = max(0.0, min(1.0, x)); return x * x * (3 - 2 * x)
def mix(a, b, u): return tuple(int(a[i] + (b[i] - a[i]) * u) for i in range(3))

class Cv:
    def __init__(s):
        s.im = Image.new("RGB", (W * SS, H * SS), CREAM); s.d = ImageDraw.Draw(s.im)
    def P(s, p): return (p[0] * SS, p[1] * SS)
    def poly(s, pts, fill, outline=None, w=2): s.d.polygon([s.P(p) for p in pts], fill=fill, outline=outline, width=w * SS if outline else 0)
    def line(s, pts, col, w=2): s.d.line([s.P(p) for p in pts], fill=col, width=w * SS, joint="curve")
    def dashed(s, pts, col, w=2, dash=8, gap=6):
        for a, b in zip(pts, pts[1:]):
            L_ = math.hypot(b[0] - a[0], b[1] - a[1]); n = max(1, int(L_ / (dash + gap)))
            if L_ < 1e-6: continue
            for i in range(n):
                u0 = i * (dash + gap) / L_; u1 = min(1, (i * (dash + gap) + dash) / L_)
                s.line([(a[0] + (b[0] - a[0]) * u0, a[1] + (b[1] - a[1]) * u0), (a[0] + (b[0] - a[0]) * u1, a[1] + (b[1] - a[1]) * u1)], col, w)
    def rect(s, b, fill, outline=None, w=2, r=0):
        bb = [b[0] * SS, b[1] * SS, b[2] * SS, b[3] * SS]
        s.d.rounded_rectangle(bb, radius=r * SS, fill=fill, outline=outline, width=w * SS if outline else 0)
    def circ(s, c, r, fill, outline=None, w=2): s.d.ellipse([(c[0] - r) * SS, (c[1] - r) * SS, (c[0] + r) * SS, (c[1] + r) * SS], fill=fill, outline=outline, width=w * SS if outline else 0)
    def ring(s, c, r, col, w=2): s.circ(c, r, None, col, w)
    def arc(s, c, r, a0, a1, col, w=2): s.d.arc([(c[0] - r) * SS, (c[1] - r) * SS, (c[0] + r) * SS, (c[1] + r) * SS], a0, a1, fill=col, width=w * SS)
    def text(s, xy, t, kind, size, col, anchor="la", a=1.0): s.d.text(s.P(xy), t, font=font(kind, size), fill=mix(CREAM, col, a), anchor=anchor)
    def para(s, x, y, t, kind, size, col, maxw, lh=1.3, anchor="l", a=1.0):
        f = font(kind, size); words = t.split(); lines = []; cur = ""
        for w_ in words:
            tt = (cur + " " + w_).strip()
            if f.getlength(tt) <= maxw * SS or not cur: cur = tt
            else: lines.append(cur); cur = w_
        if cur: lines.append(cur)
        for i, l in enumerate(lines): s.d.text(s.P((x, y + i * size * lh)), l, font=f, fill=mix(CREAM, col, a), anchor="ma" if anchor == "m" else "la")
        return y + len(lines) * size * lh
    def tag(s, cx, cy, t, a=1.0, wdt=150, col=AMBER):
        s.rect((cx - wdt / 2, cy - 15, cx + wdt / 2, cy + 15), mix(CREAM, (236, 220, 190), a), outline=mix(CREAM, col, a), w=2, r=8)
        s.text((cx, cy - 10), t, "sansb", 16, col, "ma", a)
    def arrow(s, a_, b_, col, w=3, head=9):
        s.line([a_, b_], col, w)
        ang = math.atan2(b_[1] - a_[1], b_[0] - a_[0])
        s.poly([b_, (b_[0] - head * math.cos(ang - .5), b_[1] - head * math.sin(ang - .5)), (b_[0] - head * math.cos(ang + .5), b_[1] - head * math.sin(ang + .5))], col)
    def potato(s, c, r, col, outline, rot=0.0, a=1.0, seed=3, w=2):
        rs = random.Random(seed); pts = []
        for i in range(40):
            t = 2 * math.pi * i / 40
            rr = r * (1 + .08 * math.sin(3 * t + seed) + .05 * math.cos(5 * t + 1.3 * seed))
            pts.append((c[0] + rr * 1.18 * math.cos(t + rot), c[1] + rr * .9 * math.sin(t + rot)))
        s.poly(pts, mix(CREAM, col, a), mix(CREAM, outline, a), w)
    def header(s, title, sub, a):
        s.text((W / 2, 30), title, "serif", 40, INK, "ma", a)
        s.text((W / 2, 84), sub, "sans", 19, DIM, "ma", a)
        s.line([(W / 2 - 70, 116), (W / 2 + 70, 116)], mix(CREAM, AMBER, a), 3)

# ======================================================================== ep12 boards (Science 8.12, One Light-Day Home)
# Layout rule (same as ep6-ep10): nothing below y = 640; finish.py shrinks each board into the top of the frame and puts the
# captions in a dark band under it.  No em or en dashes anywhere on screen.  Every date on screen carries its year.
# Reveal times come straight from the narration's word timings (audio/words_*.json): at(sid, "phrase") = seconds from the
# board's start to the moment that phrase is spoken.
import json, re
from shots import CUES
H_ = os.path.dirname(os.path.abspath(__file__))
COOL = (62, 110, 170); GREEN = (40, 120, 60); STEEL = (150, 150, 156); NAVY = (24, 34, 56); GOLD = (190, 140, 40)
def fade(t, dur, a_in=.6, a_out=1.0): return max(0.0, min(1.0, t / a_in, (dur - t) / a_out))
def ap(t, t0, d=.7): return ease((t - t0) / d)
def src_line(cv, y, text, a): cv.text((W / 2, y), text, "sansl", 14, DIM, "ma", a)
def panel(cv, b, u): cv.rect(b, mix(CREAM, PAPER, u), mix(CREAM, RULE, u), 2, 10)
def pill(cv, cx, cy, t, u, col=RED, wdt=None):
    wdt = wdt or (font("sansb", 15).getlength(t) / SS + 30)
    cv.rect((cx - wdt / 2, cy - 15, cx + wdt / 2, cy + 15), mix(CREAM, (246, 228, 214), u), outline=mix(CREAM, col, u), w=2, r=14)
    cv.text((cx, cy - 10), t, "sansb", 15, col, "ma", u)
def stamp(cv, x, y, year, sub, u, col=RED):
    """the big year stamp: old story 2023/2024 vs new story 2026"""
    cv.rect((x, y, x + 150, y + 74), mix(CREAM, (248, 236, 222), u), outline=mix(CREAM, col, u), w=3, r=8)
    cv.text((x + 75, y + 2), year, "serif", 40, col, "ma", u); cv.text((x + 75, y + 50), sub, "sansb", 13, col, "ma", u)

_SH = {}; _t = 0.0
for _s in SHOTS: _SH[_s["name"]] = _t; _t += _s["dur"]
_CUE = {sid: st for st, sid in CUES}
_W = {}
def _nw(s): return re.sub(r"[^a-z0-9']", "", s.lower())
def at(board, sid, phrase, nth=1, default=None):
    """seconds from the start of `board` to the spoken start of `phrase` in segment `sid`"""
    if sid not in _W:
        p = os.path.join(H_, "audio", "words_%s.json" % sid)
        _W[sid] = json.load(open(p)) if os.path.exists(p) else []
    ws = _W[sid]; want = [_nw(x) for x in phrase.split()]; hits = 0
    for i in range(len(ws) - len(want) + 1):
        if all(_nw(ws[i + k]["w"]) == want[k] for k in range(len(want))):
            hits += 1
            if hits == nth: return _CUE[sid] + ws[i]["s"] - _SH[board]
    if os.environ.get("AT_DEBUG"): print("  (at: '%s' not heard in %s)" % (phrase, sid))
    return 1.0 if default is None else default

def line_frame(t, dur):            # n01: one light-day
    B = "diag_line"; cv = Cv(); a = fade(t, dur)
    cv.header("One light-day from Earth", "Drawn, not to scale.", a)
    ex, vx, yy = 150, 1120, 300
    cv.circ((ex, yy), 26, mix(CREAM, COOL, a)); cv.text((ex, yy + 40), "Earth", "sansb", 18, INK, "ma", a)
    cv.circ((vx, yy), 7, mix(CREAM, INK, a)); cv.text((vx, yy + 40), "Voyager 1", "sansb", 18, INK, "ma", a)
    cv.dashed([(ex + 34, yy), (vx - 14, yy)], mix(CREAM, RULE, a), 2)
    t0 = at(B, "n01", "a radio message", default=4.0); t1 = at(B, "n01", "and the answer", default=9.0)
    if t >= t0:                    # a pulse crawls out, then one comes back
        u = min(1.0, (t - t0) / max(1.0, t1 - t0 - .2)); x = ex + 34 + (vx - ex - 48) * ease(u)
        cv.circ((x, yy), 9, mix(CREAM, AMBER, a)); cv.ring((x, yy), 16, mix(CREAM, AMBER, a * .5), 2)
    if t >= t1:
        u = min(1.0, (t - t1) / 4.0); x = vx - 14 - (vx - ex - 48) * ease(u)
        cv.circ((x, yy), 7, mix(CREAM, COOL, a))
    cv.text(((ex + vx) / 2, yy - 52), "about 1 day out", "sansb", 18, AMBER, "ma", ap(t, t0 + .5) * a)
    cv.text(((ex + vx) / 2, yy + 26), "about 1 day back", "sansb", 18, COOL, "ma", ap(t, t1) * a)
    u = ap(t, .3) * a
    panel(cv, (360, 410, 920, 560), u)
    cv.text((640, 428), "Reached one light-day from Earth", "serif", 24, INK, "ma", u)
    cv.text((640, 470), "Nov 18, 2026, 2:16 a.m. Pacific time", "sansb", 26, AMBER, "ma", u)
    cv.text((640, 516), "the first spacecraft to get that far (NASA)", "sans", 17, DIM, "ma", u)
    src_line(cv, 606, "Source: NASA, 'NASA's Voyager 1 Makes History Reaching One Light-Day from Earth' (Nov 19, 2026).", a)
    return cv.im.reduce(SS)

def launch_frame(t, dur):          # n02
    B = "diag_launch"; cv = Cv(); a = fade(t, dur)
    cv.header("Launch, 1977", "From here on, everything is Voyager 1.", a)
    u = a
    panel(cv, (120, 150, 760, 470), u)
    cv.text((150, 172), "VOYAGER 1", "serif", 40, INK, "la", u)
    cv.text((150, 236), "launched Sep 5, 1977", "sansb", 30, AMBER, "la", u)
    u2 = ap(t, at(B, "n02", "with 10 science", default=3.0)) * a
    cv.text((150, 296), "10 science instruments on board", "sans", 22, INK, "la", u2)
    for i in range(10): cv.circ((166 + i * 52, 370), 14, mix(CREAM, AMBER, u2))
    u3 = ap(t, at(B, "n02", "it has a twin", default=7.0)) * a
    panel(cv, (800, 200, 1180, 420), u3 * .8)
    cv.text((990, 220), "Its twin", "sansb", 20, DIM, "ma", u3)
    cv.text((990, 258), "launched Aug 20, 1977", "sans", 20, DIM, "ma", u3)
    cv.text((990, 292), "on a different, slower path", "sans", 17, DIM, "ma", u3)
    cv.text((990, 326), "a separate spacecraft", "sans", 17, DIM, "ma", u3)
    pill(cv, 990, 380, "NOT IN THIS STORY", ap(t, at(B, "n02", "not part of this", default=14.0)) * a, STEEL, 200)
    src_line(cv, 606, "Sources: NASA Voyager 1 mission page; NASA Voyager blog (Oct 29, 2026); NASA 'Where are Voyager 1 and 2 now' table.", a)
    return cv.im.reduce(SS)

def planets_frame(t, dur):         # n03
    B = "diag_planets"; cv = Cv(); a = fade(t, dur)
    cv.header("The giant planets, 1979 and 1980", "Voyager 1's path, drawn, not to scale.", a)
    sx, sy = 120, 470
    cv.circ((sx, sy), 30, mix(CREAM, (236, 180, 60), a)); cv.text((sx, sy + 40), "Sun", "sansb", 16, INK, "ma", a)
    pts = [(sx + 40 + 990 * (k / 41), sy - 260 * (k / 41) ** .7) for k in range(42)]
    tj = at(B, "n03", "jupiter", default=2.0); ts_ = at(B, "n03", "then saturn", default=8.0); tn = at(B, "n03", "after saturn", default=13.0)
    n_show = int(len(pts) * min(1.0, max(.05, (t - 0.0) / max(1.0, tn + 2.5))))
    cv.line(pts[:max(2, n_show)], mix(CREAM, AMBER, a), 3)
    J, S = pts[12], pts[24]
    J = (J[0], J[1] + 46); S = (S[0], S[1] + 46)   # planet drawn on the path (centre = path point)
    u = ap(t, tj) * a
    cv.circ((J[0], J[1] - 46), 30, mix(CREAM, (200, 150, 110), u)); cv.line([(J[0] - 30, J[1] - 50), (J[0] + 30, J[1] - 42)], mix(CREAM, (160, 110, 80), u), 3)
    cv.text((J[0], J[1] - 150), "Jupiter", "serif", 22, INK, "ma", u); cv.text((J[0], J[1] - 122), "Mar 5, 1979", "sansb", 18, AMBER, "ma", u)
    cv.text((J[0], J[1] + 14), "within about 174,000 mi", "sans", 15, INK, "ma", u)
    u = ap(t, ts_) * a
    cv.circ((S[0], S[1] - 46), 24, mix(CREAM, (214, 186, 120), u)); cv.d.ellipse([(S[0] - 46) * SS, (S[1] - 56) * SS, (S[0] + 46) * SS, (S[1] - 36) * SS], outline=mix(CREAM, (150, 120, 70), u), width=3 * SS)
    cv.text((S[0], S[1] - 140), "Saturn", "serif", 22, INK, "ma", u); cv.text((S[0], S[1] - 112), "Nov 12, 1980", "sansb", 18, AMBER, "ma", u)
    cv.text((S[0], S[1] + 14), "within about 78,000 mi", "sans", 15, INK, "ma", u)
    u = ap(t, tn) * a; E = pts[-1]
    cv.arrow((pts[-6][0], pts[-6][1]), (E[0] + 20, E[1] - 8), mix(CREAM, AMBER, u), 4, 14)
    cv.text((E[0] + 20, E[1] + 24), "outward, and it never stopped", "sansb", 17, INK, "ra", u)
    src_line(cv, 606, "Source: NASA Voyager 1 mission page. Planets drawn, not NASA images.", a)
    return cv.im.reduce(SS)

def record_frame(t, dur):          # n04 (after the 3D record shot)
    B = "diag_record"; cv = Cv(); a = fade(t, dur)
    cv.header("The Golden Record", "A gold-plated copper disc, about 30 cm across.", a)
    items = [("greetings in", "55", "languages", "greetings in 55", None), ("sounds from", "35", "life on Earth", "35 sounds", None),
             ("", "90 min", "of music", "90 minutes", None), ("", "115", "pictures", "115 pictures", None)]
    for i, (pre, big, post, ph, ph2) in enumerate(items):
        t0 = at(B, "n04", ph, default=1.0 + 2 * i)
        u = ap(t, t0) * a; x0 = 80 + i * 285
        panel(cv, (x0, 160, x0 + 260, 400), u)
        cv.text((x0 + 130, 186), pre or " ", "sans", 18, DIM, "ma", u)
        cv.text((x0 + 130, 222), big, "serif", 58, AMBER, "ma", u)
        cv.text((x0 + 130, 318), post, "sansb", 19, INK, "ma", u)
    u = ap(t, at(B, "n04", "it is a message", default=10.0)) * a
    cv.text((W / 2, 446), "A message from Earth, for anyone who might find it, someday.", "serif", 24, INK, "ma", u)
    src_line(cv, 606, "Source: NASA Voyager 1 mission page.", a)
    return cv.im.reduce(SS)

def lightday_frame(t, dur):        # n06
    B = "diag_lightday"; cv = Cv(); a = fade(t, dur)
    cv.header("Light-day, not light-year", "How far is one light-day?", a)
    x0, x1 = 110, 1170
    u = a
    cv.text((x0, 150), "Earth to Voyager 1, late Nov 2026", "sansb", 19, INK, "la", u)
    cv.rect((x0, 186, x0 + 24, 214), mix(CREAM, AMBER, u), None, 0, 4)
    cv.text((x0 + 40, 184), "1 light-day:  about 16.1 billion mi  /  25.9 billion km", "sansb", 21, AMBER, "la", u)
    tly = at(B, "n06", "a light year", default=12.0)
    u2 = ap(t, at(B, "n06", "a light day", default=9.0)) * a
    cv.para(x0, 236, "A light-day is how far light travels in one day.", "sans", 19, INK, 1000, 1.3, "l", u2)
    u3 = ap(t, tly) * a
    cv.text((x0, 290), "1 light-year: 365 times farther", "sansb", 19, COOL, "la", u3)
    grow = ease((t - tly) / 2.5) if t > tly else 0
    cv.rect((x0, 326, x0 + max(24, (x1 - x0) * grow), 354), mix(CREAM, COOL, u3 * .7), None, 0, 4)
    cv.rect((x0, 326, x0 + 24, 354), mix(CREAM, AMBER, u3), None, 0, 4)
    cv.text((x1, 362), "not to scale: the light-day bar would be 365 times shorter than this one", "sans", 14, DIM, "ra", u3)
    pill(cv, 1000, 292, "OUR ARITHMETIC", u3, AMBER, 170)
    u4 = ap(t, at(B, "n06", "how did nasa", default=22.0)) * a
    panel(cv, (110, 410, 1170, 580), u4)
    cv.text((134, 424), "How NASA knew", "serif", 24, INK, "la", u4)
    cv.para(134, 466, "The signal from that moment took about a day to arrive.", "sans", 19, INK, 1000, 1.3, "l", ap(t, at(B, "n06", "the signal from", default=24.0)) * a)
    cv.para(134, 506, "Nov 19, 2026: NASA confirmed it with Voyager's radio tone and the math of its path.", "sansb", 19, INK, 1000, 1.3, "l", ap(t, at(B, "n06", "on november 19", default=28.0)) * a)
    src_line(cv, 606, "Sources: NASA release (Nov 19, 2026); NASA Voyager blog (Nov 18, 2026). Light-year comparison: our arithmetic.", a)
    return cv.im.reduce(SS)

def signal_frame(t, dur):          # n07 (after the dish shot)
    B = "diag_signal"; cv = Cv(); a = fade(t, dur)
    cv.header("Faint and far", "How Voyager 1 is heard.", a)
    cards = [("about 38,000 mph", "compared with the Sun", "38", "it is still moving"), ("about 22 W", "its main radio (NASA, 2013)", "twenty two watts", "nasa has said")]
    for i, (big, sub, ph, ph0) in enumerate(cards):
        u = ap(t, at(B, "n07", ph0, default=.5 + 4 * i)) * a; x0 = 90 + i * 380
        panel(cv, (x0, 150, x0 + 350, 290), u)
        cv.text((x0 + 175, 170), big, "serif", 32, AMBER, "ma", u); cv.text((x0 + 175, 230), sub, "sans", 17, INK, "ma", u)
    u = ap(t, at(B, "n07", "big dishes", default=8.0)) * a
    panel(cv, (850, 150, 1190, 450), u)
    cv.text((1020, 166), "NASA's Deep Space Network", "sansb", 18, INK, "ma", u)
    for k, (nm, place) in enumerate((("Goldstone", "California"), ("Madrid", "Spain"), ("Canberra", "Australia"))):
        yy = 220 + k * 70; cv.circ((890, yy + 12), 9, mix(CREAM, COOL, u)); cv.text((912, yy), nm, "sansb", 19, INK, "la", u); cv.text((912, yy + 26), place, "sans", 15, DIM, "la", u)
    u = ap(t, at(B, "n07", "the team listens", default=14.0)) * a
    panel(cv, (90, 330, 820, 450), u)
    cv.text((114, 346), "Listens every day", "serif", 26, INK, "la", u)
    cv.text((114, 392), "sends commands about once a week", "sansb", 20, AMBER, "la", ap(t, at(B, "n07", "and sends commands", default=16.0)) * a)
    src_line(cv, 606, "Sources: NASA release (Nov 19, 2026); NASA/JPL PIA17047 (22 W); NASA Deep Space Network.", a)
    return cv.im.reduce(SS)

def y2023_frame(t, dur):           # n08: the old story
    B = "diag_2023"; cv = Cv(); a = fade(t, dur)
    cv.header("The old story: 2023", "How the team works, from an earlier problem.", a)
    stamp(cv, 70, 140, "2023", "OLD STORY", a)
    u = ap(t, at(B, "n08", "on november 14th", default=4.0)) * a
    panel(cv, (250, 140, 1210, 260), u)
    cv.text((274, 156), "Nov 14, 2023", "sansb", 24, RED, "la", u)
    cv.para(274, 196, "Voyager 1 stopped sending readable data. It still heard commands.", "sans", 20, INK, 900, 1.3, "l", u)
    u = ap(t, at(B, "n08", "but what came back", default=9.0)) * a
    panel(cv, (70, 290, 760, 520), u)
    cv.text((94, 304), "What came back: a repeating pattern", "serif", 22, INK, "la", u)
    rows = 5
    for r in range(rows):
        sh_ = (int(t * 6) % 2) * 5
        txt = ("1010 " * 14)[sh_:sh_ + 54].strip()
        cv.text((94, 350 + r * 30), txt, "sans", 19, mix(CREAM, (110, 100, 90), 1.0), "la", u * .9)
    pill(cv, 660, 312, "2023 ONLY", u, RED, 120)
    u = ap(t, at(B, "n08", "in december", default=17.0)) * a
    panel(cv, (790, 290, 1210, 520), u)
    cv.text((814, 304), "Dec 2023", "sansb", 22, RED, "la", u)
    cv.para(814, 344, "Engineers tried restarting the computer that packs up its data: the flight data subsystem.", "sans", 18, INK, 370, 1.3, "l", u)
    cv.text((814, 470), "It did not help.", "sansb", 19, INK, "la", ap(t, at(B, "n08", "it did not help", default=22.0)) * a)
    src_line(cv, 606, "Sources: NASA Voyager blog (Dec 12, 2023; Mar 15, 2024); JPL news.", a)
    return cv.im.reduce(SS)

def poke_frame(t, dur):            # n09
    B = "diag_poke"; cv = Cv(); a = fade(t, dur)
    cv.header("The poke, 2024", "Still the old story.", a)
    stamp(cv, 70, 140, "2024", "OLD STORY", a)
    steps = [("Mar 1, 2024", "a command called a 'poke'", "on march 1st"), ("Mar 3, 2024", "an odd new signal", "on march 3rd"), ("Mar 10, 2024", "decoded: a readout of the whole memory", "by march 10th")]
    for i, (d, txt, ph) in enumerate(steps):
        u = ap(t, at(B, "n09", ph, default=1.0 + 4 * i)) * a; x0 = 260 + i * 320
        panel(cv, (x0, 150, x0 + 300, 270), u)
        cv.text((x0 + 18, 164), d, "sansb", 22, AMBER, "la", u); cv.para(x0 + 18, 204, txt, "sans", 17, INK, 270, 1.25, "l", u)
        if i: cv.arrow((x0 - 18, 210), (x0 - 4, 210), mix(CREAM, INK, u), 3, 8)
    u = ap(t, at(B, "n09", "nasa later found", default=15.0)) * a
    panel(cv, (70, 300, 1210, 580), u)
    cv.text((94, 314), "The cause of the 2023 problem (NASA)", "serif", 22, INK, "la", u)
    cv.text((94, 352), "one memory chip in that computer had failed", "sansb", 20, RED, "la", u)
    gx, gy = 640, 396
    for r in range(4):
        for c in range(16):
            bad = (r, c) == (2, 9)
            cv.rect((gx + c * 34, gy + r * 40, gx + c * 34 + 28, gy + r * 40 + 32), mix(CREAM, (40, 36, 34) if bad else (214, 204, 186), u), mix(CREAM, RULE, u), 1, 3)
    cv.text((94, 400), "memory, drawn as a grid", "sans", 16, DIM, "la", u)
    src_line(cv, 606, "Sources: NASA Voyager blog (Mar 13, 2024); JPL news, 'NASA's Voyager 1 Resumes Sending Engineering Updates to Earth' (Apr 2024).", a)
    return cv.im.reduce(SS)

def repair_frame(t, dur):          # n10
    B = "diag_repair"; cv = Cv(); a = fade(t, dur)
    cv.header("The repair, 2024", "The chip could not be replaced, so the code moved.", a)
    stamp(cv, 70, 140, "2024", "OLD STORY", a)
    gx, gy = 260, 150
    tm = at(B, "n10", "so on april", default=2.0)
    for r in range(3):
        for c in range(20):
            bad = (r, c) == (1, 8)
            cv.rect((gx + c * 46, gy + r * 40, gx + c * 46 + 40, gy + r * 40 + 32), mix(CREAM, (40, 36, 34) if bad else (220, 212, 196), a), mix(CREAM, RULE, a), 1, 3)
    # four code pieces lift off the dead square's row and settle in new places
    targets = [(0, 2), (0, 15), (2, 5), (2, 17)]
    for k, (r, c) in enumerate(targets):
        u = ease((t - tm - k * .5) / 1.6) if t > tm else 0.0
        sx, sy = gx + 7 * 46 + k * 46, gy + 40; tx, ty = gx + c * 46, gy + r * 40
        x = sx + (tx - sx) * u; y = sy + (ty - sy) * u - 26 * math.sin(math.pi * u)
        cv.rect((x, y, x + 40, y + 32), mix(CREAM, AMBER, a), None, 0, 3)
    cv.text((gx, 278), "engineering-data code, split into pieces that still work together  (drawn)", "sans", 15, DIM, "la", a)
    rows = [("Apr 18, 2024", "code sent to new places in memory; a signal took about 22.5 hours to get there", "so on april"),
            ("Apr 20, 2024", "readable engineering data home for the first time in five months", "on april 20"),
            ("May 2024", "two instruments sending science again", "in may"),
            ("by Jun 13, 2024", "all four remaining instruments working", "by mid june")]
    for i, (d, txt, ph) in enumerate(rows):
        u = ap(t, at(B, "n10", ph, default=3.0 + 6 * i)) * a; yy = 320 + i * 64
        cv.text((260, yy), d, "sansb", 20, AMBER, "la", u); cv.para(450, yy + 2, txt, "sans", 18, INK, 760, 1.25, "l", u)
    src_line(cv, 606, "Sources: NASA Voyager blog (Apr 2024; May 22, 2024; Jun 13, 2024).", a)
    return cv.im.reduce(SS)

def thruster_frame(t, dur):        # n11
    B = "diag_thruster"; cv = Cv(); a = fade(t, dur)
    cv.header("Tricks to keep it going", "Thrusters keep the dish pointed at Earth.", a)
    t0 = at(B, "n11", "one had narrowed", default=3.0)
    panel(cv, (70, 150, 620, 520), a)
    cv.text((94, 166), "A thruster fuel tube, 2024", "serif", 22, INK, "la", a)
    cx, cy = 345, 340
    u = ease((t - t0) / 3.0) if t > t0 else 0.0
    R0 = 92; Ri = R0 * (1 - u * (1 - .035 / .25))
    cv.circ((cx, cy), R0 + 22, mix(CREAM, STEEL, a)); cv.circ((cx, cy), R0, mix(CREAM, (200, 190, 170), a))
    cv.circ((cx, cy), max(2, Ri), mix(CREAM, (250, 248, 244), a)); cv.ring((cx, cy), max(2, Ri), mix(CREAM, INK, a), 1)
    cv.text((cx, 470), "0.25 mm  ->  %.3f mm" % (.25 - (.25 - .035) * u), "sansb", 20, AMBER, "ma", ap(t, t0) * a)
    cv.text((cx, 496), "drawn, clog shown in tan", "sans", 14, DIM, "ma", a)
    u = ap(t, at(B, "n11", "the team switched", default=10.0)) * a
    panel(cv, (650, 150, 1210, 320), u)
    cv.text((674, 166), "Aug 27, 2024", "sansb", 24, AMBER, "la", u)
    cv.para(674, 210, "Switch to another set of thrusters confirmed.", "sans", 20, INK, 500, 1.3, "l", u)
    u = ap(t, at(B, "n11", "in 2025", default=16.0)) * a
    panel(cv, (650, 350, 1210, 520), u)
    cv.text((674, 366), "2025", "sansb", 24, AMBER, "la", u)
    cv.para(674, 410, "Roll thrusters out of use since 2004 brought back, by getting power back to their heaters.", "sans", 18, INK, 500, 1.3, "l", u)
    src_line(cv, 606, "Sources: JPL news, 'Voyager 1 Team Accomplishes Tricky Thruster Swap' (Sep 10, 2024); NASA Voyager blog (May 14, 2025).", a)
    return cv.im.reduce(SS)

INSTR = [("Photopolarimeter", "Jan 29, 1980"), ("Cameras", "Feb 14, 1990"), ("Infrared spectrometer", "Jun 3, 1998"), ("Plasma science", "Feb 1, 2007"),
         ("Planetary radio astronomy", "Jan 15, 2008"), ("Ultraviolet spectrometer", "Apr 19, 2016"), ("Cosmic ray", "Feb 25, 2025"),
         ("Low-energy charged particles", "Apr 17, 2026"), ("Magnetometer (MAG)", None), ("Plasma wave (PWS)", None)]
def power_frame(t, dur):           # n12 (after the RTG shot)
    B = "diag_power"; cv = Cv(); a = fade(t, dur)
    cv.header("Running on less", "Ten instruments at launch.", a)
    panel(cv, (60, 140, 420, 580), a)
    cv.text((84, 156), "Power", "serif", 24, INK, "la", a)
    cv.para(84, 198, "Three nuclear generators, fueled by plutonium", "sans", 18, INK, 320, 1.3, "l", a)
    cv.text((84, 268), "about 158 W each", "sansb", 22, AMBER, "la", a); cv.text((84, 298), "at launch", "sans", 16, DIM, "la", a)
    u = ap(t, at(B, "n12", "together they lose", default=1.0)) * a
    cv.text((84, 360), "about 4 W less", "sansb", 26, RED, "la", u); cv.text((84, 396), "every year, together", "sans", 17, INK, "la", u)
    panel(cv, (440, 140, 1220, 580), a)
    cv.text((464, 154), "Voyager 1's instruments (NASA table, updated Apr 17, 2026)", "sansb", 17, INK, "la", a)
    tcam = at(B, "n12", "its cameras went", default=5.0); tcr = at(B, "n12", "the cosmic ray", default=10.0)
    tle = at(B, "n12", "the low energy", default=13.0); ttwo = at(B, "n12", "of the 10", default=17.0)
    offt = [tcam - 1.5, tcam, tcam + .6, tcam + 1.2, tcam + 1.8, tcam + 2.4, tcr, tle]
    for i, (nm, off) in enumerate(INSTR):
        yy = 196 + i * 37
        if off: lit = t < offt[i]
        else: lit = True
        hl = (not off) and t >= ttwo
        cv.circ((484, yy + 12), 10, mix(CREAM, (90, 200, 110) if lit else (70, 64, 58), a))
        if hl: cv.ring((484, yy + 12), 15, mix(CREAM, GREEN, ap(t, ttwo) * a), 3)
        cv.text((508, yy), nm, "sansb" if not off else "sans", 18, INK if lit else DIM, "la", a)
        cv.text((1196, yy), ("off " + off) if off else "still on", "sansb" if not off else "sans", 17, GREEN if not off else (RED if not lit else DIM), "ra", a if (not off or not lit) else a * .35)
    src_line(cv, 606, "Sources: NASA Voyager 1 mission page; NASA 'Where are Voyager 1 and 2 now' table (updated Apr 17, 2026); NASA Voyager blog (Mar 5, 2025; Apr 17, 2026).", a)
    return cv.im.reduce(SS)

def bigbang_frame(t, dur):         # n13
    B = "diag_bigbang"; cv = Cv(); a = fade(t, dur)
    cv.header("The Big Bang, 2026", "Three off and three on, all at once.", a)
    stamp(cv, 70, 140, "2026", "EARLY SEP 2026", a, COOL)
    tf = at(B, "n13", "turn off three", default=3.0) + 1.5
    flip = t >= tf
    for k in range(3):
        x0 = 280 + k * 150
        cv.rect((x0, 160, x0 + 110, 240), mix(CREAM, PAPER, a), mix(CREAM, RULE, a), 2, 8)
        cv.circ((x0 + 55, 200), 18, mix(CREAM, (70, 64, 58) if flip else (90, 200, 110), a))
        cv.text((x0 + 55, 246), "OFF" if flip else "on", "sansb", 15, DIM, "ma", a)
    cv.arrow((735, 200), (790, 200), mix(CREAM, INK, a), 3, 10)
    for k in range(3):
        x0 = 810 + k * 130
        cv.rect((x0, 160, x0 + 110, 240), mix(CREAM, PAPER, a), mix(CREAM, RULE, a), 2, 8)
        cv.circ((x0 + 55, 200), 18, mix(CREAM, (90, 200, 110) if flip else (200, 196, 186), a))
        cv.text((x0 + 55, 246), "ON (less power)" if flip else "off", "sansb", 13, DIM, "ma", a)
    cv.text((640, 280), "so the spacecraft stays warm in the right places  (devices drawn as switches)", "sans", 16, DIM, "ma", ap(t, tf) * a)
    rows = [("Without it", "another instrument might have had to go off as early as summer 2027 (NASA)", "without it", AMBER),
            ("The plan", "keep its two instruments on until at least summer 2027, close to 50 years after launch", "now the plan", INK),
            ("The hope", "at least one keeps running into the 2030s", "engineers hope", COOL)]
    for i, (k, v, ph, col) in enumerate(rows):
        u = ap(t, at(B, "n13", ph, default=8.0 + 5 * i)) * a; yy = 330 + i * 78
        panel(cv, (70, yy, 1210, yy + 66), u)
        cv.text((94, yy + 18), k, "sansb", 21, col, "la", u); cv.para(260, yy + 20, v, "sans", 19, INK, 930, 1.25, "l", u)
    pill(cv, 1130, 519, "HOPE", ap(t, at(B, "n13", "engineers hope", default=18.0)) * a, COOL, 80)
    src_line(cv, 606, "Sources: NASA Voyager blog (Oct 29, 2026); NASA release (Nov 19, 2026); NASA Voyager blog (Mar 5, 2025).", a)
    return cv.im.reduce(SS)

def oct_frame(t, dur):             # n14: the new story
    B = "diag_oct"; cv = Cv(); a = fade(t, dur)
    cv.header("The new story: October 2026", "A brief pause in contact.", a)
    stamp(cv, 70, 140, "2026", "NEW STORY", a, COOL)
    days = [("Oct 18, 2026", "planned contact", "heard nothing", "october 18", RED), ("Oct 19, 2026", "planned contact", "heard nothing", "october 19", RED),
            ("Oct 20, 2026", "the signal came back", "on its own, before any fix was sent", "october 20", GREEN)]
    for i, (d, l1, l2, ph, col) in enumerate(days):
        u = ap(t, at(B, "n14", ph, default=3.0 + 3 * i)) * a; x0 = 270 + i * 315
        cv.rect((x0, 150, x0 + 290, 380), mix(CREAM, (252, 250, 244), u), mix(CREAM, RULE, u), 2, 10)
        cv.rect((x0, 150, x0 + 290, 196), mix(CREAM, col, u), None, 0, 10)
        cv.text((x0 + 145, 158), d, "sansb", 22, (250, 246, 236) if u > .5 else CREAM, "ma", u)
        cv.text((x0 + 145, 236), l1, "sans", 18, DIM, "ma", u); cv.para(x0 + 145, 280, l2, "sansb", 20, col, 260, 1.25, "m", u)
    u = ap(t, at(B, "n14", "the mission manager", default=13.0)) * a
    panel(cv, (70, 410, 1210, 560), u)
    cv.text((94, 424), "Kareem Badaruddin, mission manager (NASA, Oct 29, 2026):", "sansb", 18, INK, "la", u)
    cv.text((640, 470), "\"This is the first time we've seen the spacecraft do something like this.\"", "serif", 22, INK, "ma", u)
    src_line(cv, 606, "Source: NASA Voyager blog, 'NASA's Voyager 1 Conserves Power, Resolves Brief Communications Pause' (Oct 29, 2026).", a)
    return cv.im.reduce(SS)

def nov_frame(t, dur):             # n15 (after the dish shot)
    B = "diag_nov"; cv = Cv(); a = fade(t, dur)
    cv.header("November 14, 2026", "Tone heard, no data.", a)
    stamp(cv, 70, 140, "2026", "NEW STORY", a, COOL)
    panel(cv, (250, 140, 720, 330), a)
    cv.text((274, 154), "Radio tone (carrier signal)", "sansb", 19, INK, "la", a)
    # a flat, steady tone line: no pattern, no data (Jaron's rule: nothing that looks like data or hints at a cause)
    cv.line([(280, 250), (690, 250)], mix(CREAM, (180, 200, 226), a), 9); cv.line([(280, 250), (690, 250)], mix(CREAM, COOL, a), 3)
    cv.text((274, 296), "heard by a dish in Canberra, Australia", "sans", 15, DIM, "la", a)
    panel(cv, (740, 140, 1210, 330), a)
    cv.text((764, 154), "Science and engineering data", "sansb", 19, INK, "la", a)
    cv.text((975, 216), "NO DATA", "serif", 40, mix(CREAM, DIM, .9), "ma", a)
    u = ap(t, at(B, "n15", "the cause is", default=8.0)) * a
    cv.rect((250, 356, 1210, 420), mix(CREAM, (248, 230, 220), u), mix(CREAM, RED, u), 3, 10)
    cv.text((730, 368), "CAUSE: NOT KNOWN", "serif", 32, RED, "ma", u)
    u = ap(t, at(B, "n15", "as of nasa", default=12.0)) * a
    panel(cv, (70, 440, 1210, 584), u)
    cv.para(94, 452, "Status as of NASA's last update, Nov 19, 2026: no science or engineering data back; engineers still working on it.", "sans", 19, INK, 1090, 1.3, "l", u)
    cv.para(94, 506, "About a day each way for every command and answer: NASA says it could take weeks or longer.", "sans", 19, INK, 1090, 1.3, "l", ap(t, at(B, "n15", "with about a day", default=18.0)) * a)
    cv.text((1186, 552), "We checked again Nov 29, 2026: no newer NASA status update.", "sansb", 15, AMBER, "ra", ap(t, at(B, "n15", "when we checked", default=24.0)) * a)
    src_line(cv, 606, "Sources: NASA Voyager blog (Nov 18, 2026); NASA release (Nov 19, 2026). Checked NASA's Voyager blog and news releases Nov 29, 2026.", a)
    return cv.im.reduce(SS)

def end_frame(t, dur):
    cv = Cv(); a = fade(t, dur, .8, 1.5)
    cv.text((W / 2, 40), "One Light-Day Home", "serif", 38, INK, "ma", a)
    cv.text((W / 2, 96), "heartbeatobservatory.com", "sansb", 22, AMBER, "ma", a)
    cv.text((W / 2, 128), "Science  ·  Episode 8.12  ·  Voyager 1", "sans", 17, DIM, "ma", a)
    cv.line([(W / 2 - 60, 156), (W / 2 + 60, 156)], mix(CREAM, AMBER, a), 3)
    cv.text((W / 2, 166), "The 3D scenes are illustrations built in Blender, not NASA footage. The ground dish is generic, not a real DSN dish. Not to scale.", "sans", 14, DIM, "ma", a)
    src = [
        "NASA release, 'NASA's Voyager 1 Makes History Reaching One Light-Day from Earth' (Nov 19, 2026)  ·  NASA Voyager blog (Nov 18, 2026; Oct 29, 2026)",
        "NASA Voyager 1 mission page  ·  NASA 'Where are Voyager 1 and 2 now' instrument table (updated Apr 17, 2026)  ·  NASA/JPL PIA17047",
        "NASA Voyager blog: Dec 12, 2023; Mar 13 and 15, 2024; Apr 2024; May 22, 2024; Jun 13, 2024; Mar 5, 2025; May 14, 2025; Apr 17, 2026",
        "JPL news: 'Voyager 1 Team Accomplishes Tricky Thruster Swap' (Sep 10, 2024)  ·  NASA Deep Space Network",
    ]
    y = 194
    for i, s_ in enumerate(src):
        y = cv.para(W / 2, y, s_, "sans", 14, INK, 1200, 1.22, "m", ease((t - .5 - i * .2) / .6) * a) + 5
    u = ease((t - 2.0) / .6) * a
    panel(cv, (70, 330, 1210, 500), u)
    cv.text((W / 2, 342), "Labelled in the episode", "sansb", 17, RED, "ma", u)
    opens = [("CAUSE: NOT KNOWN", "why Voyager 1 stopped sending data on Nov 14, 2026"),
             ("AS OF NOV 19, 2026", "NASA's last status update; no newer one found Nov 29, 2026"),
             ("HOPE", "an instrument running into the 2030s"),
             ("OUR ARITHMETIC", "a light-year is 365 light-days")]
    for i, (tg, txt) in enumerate(opens):
        yy = 378 + i * 28
        cv.text((470, yy), tg, "sansb", 14, RED, "ra", u); cv.text((486, yy), txt, "sans", 15, INK, "la", u)
    cv.text((W / 2, 528), "One light-day from home, and still the farthest thing we have ever built.", "serif", 22, INK, "ma", u)
    cv.text((W / 2, 600), "Made by Claude Code on the MSI: Blender 5.1 (Cycles), Kokoro voice, Pillow, ffmpeg.  CC0.  Facts cross-checked by Codex and Kimi with web search.", "sans", 13, INK, "ma", a)
    return cv.im.reduce(SS)

BOARDS_FN = {"diag_line": line_frame, "diag_launch": launch_frame, "diag_planets": planets_frame, "diag_record": record_frame,
             "diag_lightday": lightday_frame, "diag_signal": signal_frame, "diag_2023": y2023_frame, "diag_poke": poke_frame,
             "diag_repair": repair_frame, "diag_thruster": thruster_frame, "diag_power": power_frame, "diag_bigbang": bigbang_frame,
             "diag_oct": oct_frame, "diag_nov": nov_frame, "end_card": end_frame}

if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    only = [a for a in sys.argv[1:] if a.startswith("--only=")]
    if "--preview" in sys.argv:   # one still per board at 92% of its length (all elements in)
        os.makedirs("pv", exist_ok=True)
        for sh in SHOTS:
            if sh["cam"] is None and (not only or sh["name"] in only[0]):
                BOARDS_FN[sh["name"]](sh["dur"] * .92, sh["dur"]).save("pv/%s.png" % sh["name"])
        sys.exit(0)
    f = 1
    for sh in SHOTS:
        n = int(round(sh["dur"] * FPS))
        if sh["cam"] is None:
            fn = BOARDS_FN[sh["name"]]
            if only and sh["name"] not in only[0]: f += n; continue
            for i in range(n):
                p = os.path.join(OUT, "f_%04d.png" % (f + i))
                if os.path.exists(p) and os.path.getsize(p) > 1000 and "--force" not in sys.argv: continue
                fn(i / FPS, sh["dur"]).save(p)
            print(sh["name"], f, f + n - 1, flush=True)
        f += n
