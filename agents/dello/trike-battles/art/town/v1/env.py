# the plain's own sky, sun and air (w_plain.py / w_range.py lines, same numbers), so the page's pano.jpg, light.hdr and sun fit
from bld import *
import shutil
EXPO = json.load(open(SRC + '/plain_state.json'))['exposure']
def sky_(C):
    C.name = 'Cinder Creek'; C.dome = 400; C.wet = 0; C.cut = -.35; C.noring = 1; C.note = ''; sun(215, 58, 5.0, (1, .955, .88), .53); pic_ = skypic('plain'); C.haze = dict(density=.000085, height=900, color=tuple(v * .92 for v in pic_.hor), glow=(.12, .10, .07), gpow=5, nosky=1)
    def sky(g, d, D): x, y, z = g.sep(d); c = pic_(g, d); k = g.m('EXPONENT', g.mul(g.m('MAXIMUM', z, 0), -13)); return g.mix(g.mul(k, .62), c, haze_color(g, d))
    world(sky)
def ground_plain(size=600):   # quick stand-in for the real ground
    def f(g): P = g.pos(); a = g.noise(P, .2, 6, .65); b = g.noise(P, 5, 6, .72); return g.bsdf(col=scl(g, g.mix(a, (.22, .145, .088), (.36, .262, .168)), g.add(.6, g.mul(b, .7))), rough=.95, spec=.2)
    return mesh('ground', [(-size, -size, 0), (size, -size, 0), (size, size, 0), (-size, size, 0)], [(0, 1, 2, 3)], mat('dirt0', f), 'GROUND')
def bview(b, v):
    """places to stand round one building: eye, look at, width in degrees"""
    p, s = BP[b], S[b]; w, d, h = p['w'], p['d'], p['h']; ce = s['ce'] or h; Q = dict(f=((-2.5, -d / 2 - 11, 1.8), (0, 0, min(h * .42, 4)), 68), fl=((-w * .5 - 8, -d / 2 - 13, 7.5), (0, 0, h * .35), 55), fr=((w * .5 + 8, -d / 2 - 13, 9.5), (0, 0, h * .4), 55), k=((w * .5 + 7, d / 2 + 11, 8.5), (0, 0, h * .4), 55), top=((-3, -d / 2 - 13, h + 9), (0, 0, h * .6), 58), i=((s['door'][0], -d / 2 + .9, 1.9), (s['door'][0] * .4, d / 2, 1.5), 82), i2=((w / 2 - 1.3, d / 2 - 1.6, 2.1), (-w / 2 + 2, -d / 2, 1.1), 84), i3=((-w / 2 + 1.4, -d / 2 + 1.2, 2.1), (w / 2 - 1, d / 2, 1.1), 84), c=((0, -d / 2 - 5.5, 1.75), (0, -d / 2, 2.0), 66), i4=((0, d * .1, 1.9), (-w / 2, d / 2, 1.2), 84))[v]
    a = math.radians(p['a']); c_, s_ = math.cos(a), math.sin(a); R_m = lambda q: (p['x'] + c_ * q[0] - s_ * q[1], -p['z'] + s_ * q[0] + c_ * q[1], q[2]); return R_m(Q[0]), R_m(Q[1]), Q[2]
