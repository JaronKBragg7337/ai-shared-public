"""Paper people, seen from the side, with joints that move."""
from paper import *
HEAD = [(-.30, -.10), (-.44, .22), (-.37, .60), (-.06, .82), (.25, .74), (.37, .50), (.365, .36), (.475, .19, 1), (.385, .13), (.415, .06), (.385, .01), (.40, -.05), (.33, -.17), (.12, -.20), (.07, -.48, 1), (-.22, -.48, 1)]
HAIR = dict(short=[(-.34, .02), (-.47, .24), (-.42, .66), (-.08, .92), (.30, .82), (.40, .60), (.16, .60), (.02, .44), (-.08, .30), (-.16, .06)],
    bun=[(-.30, .10), (-.42, .20), (-.60, .22), (-.78, .40), (-.70, .64), (-.50, .66), (-.38, .76), (-.06, .92), (.30, .82), (.39, .58), (.12, .60), (-.06, .40), (-.16, .16)],
    long=[(-.20, .10), (-.22, -.30), (-.34, -.66), (-.60, -.74), (-.62, -.20), (-.50, .30), (-.42, .66), (-.08, .92), (.30, .82), (.40, .60), (.12, .58), (-.04, .40)],
    curls=[(-.22, .02), (-.44, -.06), (-.60, .10), (-.58, .34), (-.68, .54), (-.52, .76), (-.38, .94), (-.12, 1.02), (.12, .98), (.34, .90), (.44, .68), (.22, .60), (.02, .46), (-.10, .26)],
    beanie=[(-.44, .34), (-.44, .66), (-.12, .98), (.26, .88), (.41, .52), (.40, .42), (-.02, .42)])
def cap(l, w0, w1, n=9):          # a limb: rounded at both ends, pivot at the top, hanging down
    P = [(w0 / 2 * math.cos(a), w0 / 2 * math.sin(a)) for a in [math.pi * i / n for i in range(n + 1)]]; return P + [(w1 / 2 * math.cos(a), -l + w1 / 2 * math.sin(a)) for a in [math.pi + math.pi * i / n for i in range(n + 1)]]
def person(at, h=.95, skin='#8D5B3E', hair='#2B201C', style='short', top='#D9853B', pants='#3C4E6B', shoes='#3A2C28', face=1, parent=None, hat=None, glove=None, scarf=None, lean=0., apron=None, thick=None):
    """returns the joints: body, head, armL/armR (shoulder), foreL/foreR, legL/legR, shinL/shinR. Angles are around the paper's own pin."""
    e = empty(at, parent); e.scale = (h * face, h, h); J = dict(root=e); th = thick or .016; pin = lambda p, x, y, z: empty((x, y, z), p)
    b = J['body'] = pin(e, 0, 0, .50); b.rotation_euler = (0, lean, 0); dy = .018
    for s, k in ((1, 'R'), (-1, 'L')):          # far side behind, near side in front
        y = -dy * 1.6 if s > 0 else dy * 1.6; dk = 1. if s > 0 else .78; tone = lambda c: tuple(v * dk for v in hexc(c))
        L = J['leg' + k] = pin(e, .0, y * .8, .50); sheet(cap(.235, .098, .078), tone(pants), thick=th, raw=True, parent=L); S = J['shin' + k] = pin(L, 0, dy * .35, -.235); sheet(cap(.215, .078, .058), tone(pants), thick=th, raw=True, parent=S); sheet([(-.034, -.215), (-.04, -.262, 1), (.105, -.262, 1), (.098, -.236), (.045, -.212)], tone(shoes), (0, -dy * .3, 0), th, parent=S)
        A = J['arm' + k] = pin(b, -.005, y * 1.9, .275); sheet(cap(.155, .080, .062), tone(top), thick=th, raw=True, parent=A); F = J['fore' + k] = pin(A, 0, -dy * .35, -.155); sheet(cap(.125, .060, .046), tone(top), thick=th, raw=True, parent=F); sheet([(-.020, -.120), (-.026, -.150), (-.016, -.178), (.010, -.186), (.024, -.168), (.040, -.150), (.034, -.140), (.022, -.146), (.020, -.120)], tone(glove or skin), (0, dy * .2, 0), th, parent=F); J['hand' + k] = pin(F, .004, -dy * .5, -.165)
    sheet([(-.074, -.03), (-.086, .10), (-.080, .24), (-.045, .318), (.030, .322), (.074, .25), (.086, .12), (.080, -.03), (0, -.05)], top, (0, 0, 0), th, parent=b)
    if apron: sheet([(-.02, -.10), (.088, -.10), (.094, .04), (.088, .20), (.050, .245), (.02, .20), (-.03, .06)], apron, (0, -dy * .9, 0), th, parent=b)
    H = J['head'] = pin(b, .004, 0, .325); k = .158; f = lambda P: [(p[0] * k, (p[1] + .42) * k, *p[2:]) for p in P]
    sheet(f(HEAD), skin, (0, 0, 0), th, parent=H); sheet(f(HAIR[style]), hair if style != 'beanie' else (hat or '#C8452F'), (0, -dy * .7, 0), th, parent=H); style == 'beanie' and sheet(f([(-.47, .26, 1), (.43, .36, 1), (.44, .50, 1), (-.47, .42, 1)]), mix(hexc(hat or '#C8452F'), (1, 1, 1), .35), (0, -dy * 1.2, 0), th, parent=H)
    sheet(f([(-.10, .16), (-.17, .26), (-.10, .36), (-.02, .30), (-.03, .20)]), mix(hexc(skin), (0, 0, 0), .16), (0, -dy * .75 if style in ('beanie', 'short', 'bun') else dy * .1, 0), th * .7, parent=H)
    strip([(.19 * k, .80 * k), (.24 * k, .775 * k), (.29 * k, .80 * k)], .013 * k * 2.4, '#241A17', (0, -dy * .7, 0), parent=H, thick=th * .3); strip([(.25 * k, .43 * k), (.31 * k, .40 * k), (.365 * k, .44 * k)], .012 * k * 2.4, '#6A2F28', (0, -dy * .7, 0), parent=H, thick=th * .3); sheet(circle(.20 * k, .55 * k, .062 * k, 14), mix(hexc(skin), hexc('#E0604A'), .45), (0, -dy * .62, 0), th * .3, parent=H)
    if scarf: sheet([(-.055, .29), (-.05, .345), (.035, .345), (.055, .30), (.03, .272), (-.03, .270)], scarf, (0, -dy * 1.4, 0), th, parent=b); sheet([(-.045, .29), (-.02, .29), (-.045, .16, 1), (-.085, .15, 1)], scarf, (0, -dy * 1.25, 0), th, parent=b)
    return J
def pose(J, **a):          # degrees; forward (the way they face) is positive
    for k, v in a.items(): J[k].rotation_euler = (0, -math.radians(v), 0)
KNEEL = dict(legR=88, shinR=-92, legL=2, shinL=-88)
