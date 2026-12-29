# the sixteen buildings: walls, windows, fronts, roofs, and the things furn.py puts inside. building(b, M) gives a finished kit object
from furn import *
CREAMT, REDT, WHT, DGRN, DBLU, BRN = (.56, .50, .38), (.30, .055, .038), (.60, .58, .51), (.06, .13, .085), (.07, .11, .17), (.14, .080, .045)
# out, inn, wain (lower part of the inner wall), floor, ceil = (material, colour); trim = window frames; roof surface; kind = how the front breaks; back = colour of the raw break
B = dict(
 garage=dict(out=('brickP', (.33, .13, .085)), side=('brick', (.33, .13, .085)), inn=('brickI', (.33, .15, .10)), wain=('brickIr', (.27, .13, .09), 1.1), floor=('cfloor', (.30, .285, .26)), ceil=('barnI', (.3, .25, .2)), trim=(.16, .23, .20), kind='brick', brk=(.30, .15, .10), ghost=('l', 'gob', 3.4, 12.2, 2.0, 4.93)),
 hardware=dict(out=('clap', (.085, .19, .135)), side=('clapw', (.085, .19, .135)), inn=('plas', (.52, .47, .36)), wain=('pwoodw', (.12, .21, .16), 1.0), floor=('floorb', (.30, .20, .12)), ceil=('ceil', (.50, .46, .37)), trim=CREAMT, kind='board', brk=(.42, .30, .18)),
 bank=dict(out=('ashlar', (.47, .42, .33)), side=('ashlar', (.42, .375, .30)), inn=('plas', (.50, .46, .36)), wain=('oak', (.20, .105, .05), 1.25), floor=('check', (.5, .5, .5)), ceil=('ceil', (.54, .50, .41)), trim=(.13, .10, .06), kind='stone', brk=(.40, .35, .27)),
 hotel=dict(out=('brick', (.34, .115, .075)), side=('brick', (.32, .115, .078)), inn=('plas', (.40, .17, .11)), wain=('oak', (.24, .125, .06), 1.15), floor=('check', (.5, .5, .5)), ceil=('ceil', (.55, .50, .41)), trim=CREAMT, kind='brick', brk=(.32, .14, .09), ghost=('r', 'goh', 1.4, 12.6, 6.0, 9.6)),
 store=dict(out=('clapw', (.50, .37, .16)), side=('clapw', (.46, .35, .17)), inn=('plas', (.46, .50, .42)), wain=('pwoodw', (.45, .40, .29), 1.0), floor=('floorb', (.32, .215, .13)), ceil=('ceil', (.52, .48, .39)), trim=(.30, .075, .045), kind='board', brk=(.42, .30, .18), ghost=('l', 'gos', 4.8, 11.4, 1.3, 3.2)),
 power=dict(out=('brick', (.27, .105, .070)), side=('brick', (.27, .105, .070)), inn=('brickI', (.33, .15, .10)), wain=('pwoodw', (.10, .19, .16), 1.4), floor=('checkg', (.5, .5, .5)), ceil=('barnI', (.3, .25, .2)), trim=(.12, .16, .155), kind='brick', brk=(.30, .13, .09), ghost=('l', 'gop', 2.5, 15.5, 7.2, 8.9)),
 feed=dict(out=('barn', (.31, .055, .036)), side=('barn', (.30, .055, .038)), inn=('barnI', (.3, .2, .1)), wain=None, floor=('dirtf', (.3, .2, .1)), ceil=('barnI', (.3, .25, .2)), trim=(.50, .46, .37), kind='board', brk=(.40, .28, .17), ghost=('l', 'gof', 4.0, 14.0, 4.0, 7.6)),
 diner=dict(out=('steelf', (.50, .51, .50)), side=('steelf', (.48, .49, .48)), inn=('steel', (.50, .50, .47)), wain=('checkr', (.5, .5, .5), 1.0), floor=('check', (.5, .5, .5)), ceil=('ceil', (.55, .52, .44)), trim=(.42, .43, .42), kind='tin', brk=(.30, .29, .27)),
 clinic=dict(out=('stucco', (.62, .60, .53)), side=('stucco', (.58, .56, .49)), inn=('plas', (.55, .57, .52)), wain=('checkg', (.5, .5, .5), 1.3), floor=('checkg', (.5, .5, .5)), ceil=('ceilp', (.56, .54, .48)), trim=(.10, .22, .19), kind='stone', brk=(.45, .40, .33)),
 cinema=dict(out=('stucco', (.42, .34, .235)), side=('brick', (.26, .105, .072)), inn=('plas', (.22, .10, .11)), wain=('oak', (.16, .075, .04), 1.2), floor=('floorb', (.24, .15, .09)), ceil=('ceilp', (.40, .33, .28)), trim=(.50, .36, .13), kind='brick', brk=(.36, .24, .17), ghost=('l', 'goc', 4.6, 14.6, .9, 4.5)),
 press=dict(out=('clap', (.15, .20, .235)), side=('clapw', (.15, .20, .235)), inn=('plas', (.50, .46, .38)), wain=('pwoodw', (.24, .20, .14), 1.0), floor=('floorb', (.27, .18, .11)), ceil=('ceil', (.52, .48, .40)), trim=CREAMT, kind='board', brk=(.42, .30, .18)),
 shop=dict(out=('tin', (.185, .25, .275)), side=('tin', (.185, .25, .275)), inn=('tinI', (.42, .44, .42)), wain=('brickI', (.30, .15, .10), 1.1), floor=('cfloor', (.29, .275, .25)), ceil=('tinI', (.42, .43, .40)), trim=(.24, .10, .055), kind='tin', brk=(.28, .24, .20), ghost=('r', 'gosh', 4.0, 11.4, 5.06, 6.9)),
 mill=dict(out=('tin', (.40, .40, .36)), side=('tin', (.40, .40, .36)), inn=('barnI', (.3, .2, .1)), wain=None, floor=('floorb', (.30, .21, .13)), ceil=('barnI', (.3, .25, .2)), trim=(.30, .08, .05), kind='tin', brk=(.36, .28, .19)),
 depot=dict(out=('clap', (.46, .32, .13)), side=('clapw', (.46, .32, .13)), inn=('clap', (.48, .45, .35)), wain=('barnI', (.24, .15, .08), 1.2), floor=('floorb', (.29, .195, .12)), ceil=('barnI', (.40, .36, .28)), trim=(.17, .075, .040), kind='board', brk=(.42, .30, .18)),
 saw=dict(out=('barn', (.34, .27, .19)), side=('barn', (.34, .27, .19)), inn=('barnI', (.3, .2, .1)), wain=None, floor=('dirtf', (.3, .2, .1)), ceil=('barnI', (.3, .25, .2)), trim=(.36, .28, .19), kind='board', brk=(.42, .30, .18)),
 water=dict(out=('brick', (.36, .17, .095)), side=('brick', (.36, .17, .095)), inn=('brickI', (.33, .15, .10)), wain=('checkg', (.5, .5, .5), 1.4), floor=('checkg', (.5, .5, .5)), ceil=('ceilp', (.52, .50, .44)), trim=(.10, .20, .22), kind='brick', brk=(.32, .16, .10), ghost=('r', 'gow', .8, 11.2, 4.2, 5.7)))
# windows: side -> [(middle as x or y in the building, width, z0, z1, panes across, panes up, options)]
W = dict(
 garage=dict(l=[(5.3, 1.6, 2.9, 4.3, 3, 2, {})], r=[(-3.2, 2.4, 1.2, 3.8, 4, 4, {}), (2.2, 2.4, 1.2, 3.8, 4, 4, {})], k=[(-4.6, 2.2, 3.1, 4.4, 4, 2, {}), (0, 2.2, 3.1, 4.4, 4, 2, {})]),
 hardware=dict(l=[(y, 1.5, 2.95, 3.95, 3, 1, {}) for y in (-4.6, 0, 4.6)], r=[(y, 1.5, 3.0, 3.95, 3, 1, {}) for y in (-3.4, 1.4)] + [(-6.0, 1.1, 1.0, 2.8, 2, 2, {})], k=[(-1.6, 1.1, 2.6, 3.9, 2, 2, {})]),
 bank=dict(l=[(-3.0, 1.5, 1.6, 4.4, 2, 4, {}), (3.6, 1.5, 1.6, 4.4, 2, 4, {})], r=[(-3.6, 1.5, 1.6, 4.4, 2, 4, {})], k=[(-1.0, 1.3, 2.0, 4.2, 2, 3, {}), (-4.6, 1.3, 2.0, 4.2, 2, 3, {})]),
 hotel=dict(l=[(-3.2, 1.4, 1.2, 3.5, 2, 2, {}), (1.6, 1.4, 1.2, 3.5, 2, 2, {})], r=[(-2.4, 1.4, 1.2, 3.5, 2, 2, {})], k=[(-.9, 1.3, 1.7, 3.6, 2, 2, {}), (3.4, 1.3, 1.7, 3.6, 2, 2, {})]),
 store=dict(l=[(y, 1.5, 2.85, 3.8, 3, 1, {}) for y in (-4.4, 4.2)], r=[(-4.6, 1.5, 1.1, 3.0, 2, 2, {}), (-1.0, 1.1, 1.4, 3.0, 2, 2, {})], k=[(-2.6, 1.2, 1.6, 3.2, 2, 2, {}), (2.2, 1.2, 1.6, 3.2, 2, 2, {})]),
 power=dict(l=[(y, 2.3, 1.7, 6.6, 4, 7, dict(gone=.3)) for y in (-5.4, .2, 5.8)], r=[(y, 2.3, 1.7, 6.6, 4, 7, dict(gone=.35)) for y in (-5.4, .2, 4.9)], k=[(-3.6, 2.3, 4.2, 7.0, 4, 4, {}), (3.6, 2.3, 4.2, 7.0, 4, 4, {})]),
 feed=dict(l=[(y, .9, 1.9, 2.8, 2, 2, {}) for y in (-.7, 2.4, 5.5)] + [(-5.6, 1.0, 1.5, 2.7, 2, 2, {})], r=[(-6.0, 1.0, 1.5, 2.7, 2, 2, {}), (-1.0, 1.0, 1.9, 2.9, 2, 2, {})], k=[(-1.0, 1.0, 1.7, 2.8, 2, 2, {}), (-5.4, 1.0, 1.7, 2.8, 2, 2, {})]),
 diner=dict(l=[(-2.6, 3.0, 1.15, 2.75, 3, 1, dict(gone=.2)), (2.0, 1.8, 1.15, 2.75, 2, 1, {})], r=[(-2.6, 3.0, 1.15, 2.75, 3, 1, dict(gone=.2)), (3.0, 1.6, 1.15, 2.75, 2, 1, {})], k=[(-7.0, .8, 1.5, 2.7, 1, 2, {}), (5.7, 1.4, 1.5, 2.7, 2, 1, {})]),
 clinic=dict(l=[(-2.7, 1.5, 1.25, 2.95, 2, 2, {}), (3.6, 1.4, 1.35, 2.95, 2, 2, {})], r=[(-3.6, 1.5, 1.15, 2.95, 2, 2, {}), (4.6, .9, 1.7, 2.9, 1, 2, {})], k=[(-4.4, 1.2, 1.5, 2.95, 2, 2, {}), (1.9, 2.2, 2.6, 3.35, 3, 1, {})]),
 cinema=dict(l=[(y, 1.4, 4.7, 5.9, 2, 2, dict(gone=.6, boards=1)) for y in (-2.6, 2.4)] + [(-7.6, 1.2, 2.7, 3.9, 2, 2, {})], r=[(y, 1.4, 4.7, 5.9, 2, 2, dict(gone=.6)) for y in (-2.6, 2.4, 6.4)], k=[]),
 press=dict(l=[(y, 1.4, 2.75, 3.95, 2, 2, {}) for y in (-.4, 4.6)] + [(-3.9, 1.3, 1.15, 3.0, 2, 2, {})], r=[(-3.6, 1.3, 1.15, 3.0, 2, 2, {}), (0, 1.3, 1.15, 3.0, 2, 2, {}), (4.4, 1.3, 2.1, 3.7, 2, 2, {})], k=[(-1.8, 2.2, 1.7, 3.5, 3, 2, {})]),
 shop=dict(l=[(y, 2.6, 1.9, 4.6, 4, 4, {}) for y in (-4.6, .4, 5.0)], r=[(y, 2.6, 2.6, 4.9, 4, 3, {}) for y in (-4.0, 1.6)] + [(6.3, 1.4, 2.0, 4.6, 2, 4, {})], k=[(-6.8, 1.8, 2.0, 4.6, 3, 4, {}), (1.2, 2.0, 2.0, 4.6, 3, 4, {}), (6.9, 1.6, 2.4, 4.6, 2, 3, {})]),
 mill=dict(l=[(-1.0, 1.2, 2.6, 4.2, 2, 2, {}), (4.4, 1.2, 2.6, 4.2, 2, 2, {})], r=[(-2.4, 1.2, 1.6, 3.4, 2, 2, {}), (.6, 1.2, 1.6, 3.4, 2, 2, {})], k=[(1.0, 1.2, 2.4, 4.0, 2, 2, {}), (-3.2, 1.0, 2.6, 4.0, 2, 2, {})]),
 depot=dict(l=[(-.4, 1.2, 1.7, 3.1, 2, 2, {})], r=[(-1.4, 1.2, 1.2, 3.1, 2, 2, {})], k=[(x, 1.4, 1.2, 3.1, 2, 2, {}) for x in (-8.9, -3.6, 3.4, 8.4)]),
 saw=dict(l=[(y, 3.4, 2.7, 5.4, 0, 0, dict(gap=1)) for y in (-3.4, 2.8)], r=[(y, 3.4, 2.4, 5.2, 0, 0, dict(gap=1)) for y in (-3.4, 2.8)], k=[(x, 3.2, 2.3, 5.2, 0, 0, dict(gap=1)) for x in (-6.4, 1.2, 6.4)]),
 water=dict(l=[(-2.4, 1.9, 1.7, 3.9, 3, 4, {}), (2.4, 1.9, 1.7, 3.9, 3, 4, {})], r=[(-2.8, 1.9, 2.1, 3.9, 3, 3, {})], k=[(1.6, 1.5, 1.7, 3.9, 3, 4, {})]))
def zr(b):
    """height of the roof's top face over a place in the building"""
    p = BP[b]; w, d, h, t = p['w'], p['d'], p['h'], p['roof']
    if t == 'flat': return lambda x, y: h - .50
    if t == 'front': return lambda x, y: h - .95 - .85 * (y + d / 2) / d
    if t == 'gable': s = .56 if b == 'feed' else .40; return lambda x, y: h + (w / 2 - abs(x)) * s
    if t == 'saw': n = 3; L = d / n; return lambda x, y: h + 1.7 * (((y + d / 2) % L) / L)
    return lambda x, y: h
def inner_top(b): c = S[b]['ce']; return c if c else BP[b]['h'] - .02
def innerskin(k, b, st, L, holes, wid, top, full=False):
    """inside face of one wall: panels below, wall above, a rail between, a skirting board"""
    m, c = st['inn'][:2]; a0, a1 = T, L - T; wn_ = st.get('wain')
    if wn_: k.use(wn_[0], wn_[1], .85); skin(k, a0, a1, FLOOR, wn_[2], holes, T, 1, wid); k.use(m, c, .9); skin(k, a0, a1, wn_[2], top, holes, T, 1, wid)
    else: k.use(m, c, .9); skin(k, a0, a1, FLOOR, top, holes, T, 1, wid)
    if wn_:
        for a, b_, z0, z1 in rects(a0, a1, wn_[2] - .02, wn_[2] + .02, holes): k.use('pwoodw' if m != 'plas' else 'oak', tuple(v * .55 for v in wn_[1]) if wn_[0] not in ('checkr', 'checkg', 'brickIr', 'brickI') else st['trim'], .8).box(((a + b_) / 2, T + .02, wn_[2]), (b_ - a, .05, .07), no='-y')
def hole(q, sd, w, d): m = q[0]; u = dict(l=d / 2 - m, r=m + d / 2, k=w / 2 - m, f=m + w / 2)[sd]; return (u - q[1] / 2, u + q[1] / 2, q[2], q[3])
def glaze(k, b, st, q, h, trim, blind=False):
    o = dict(q[6]); 
    if o.pop('gap', 0): k.use('wood', (.32, .24, .15), .8); [k.box((x, T / 2, (h[2] + h[3]) / 2), (.14, .16, h[3] - h[2]), no='-z+z') for x in np.linspace(h[0], h[1], 4)[1:-1]]; return
    window(k, *h, q[4], q[5], st['trim'], trim=trim, blind=blind, **o)
def shellwall(k, b, st, sd):
    p = BP[b]; w, d, h, rf = p['w'], p['d'], p['h'], p['roof']; f = zr(b); r = k.rng
    with side(k, b, sd) as L:
        Q = W[b].get(sd, []); H = [hole(q, sd, w, d) for q in Q]; wid = dict(l=1, r=2, k=3)[sd]; m, c = st['side'][:2]; board = m in ('clap', 'clapw', 'barn'); zt = h if rf in ('flat', 'hip', 'gable', 'saw') else h - .8 if rf == 'round' else f(0, d / 2) - .02 if rf == 'front' else h if rf != 'tower' else 9.0
        k.g = 'b'; g = st.get('ghost'); 
        if g and g[0] == sd: gh = (g[2], g[3], g[4], g[5]); k.use(m, c, .62); skin(k, 0, L, 0, zt, H + [gh], 0, -1, wid); k.use(g[1], c, .95); skin(k, gh[0], gh[1], gh[2], gh[3], H, 0, -1, wid, ghost=gh)
        else: k.use(m, c, .62 if sd != 'k' else .5); skin(k, 0, L, 0, zt, H, 0, -1, wid)
        k.use(m, c, .6)
        if rf == 'gable' and sd == 'k': poly_top(k, [(0, zt, zt), (L / 2, zt, f(0, 0)), (L, zt, zt)], 0, -1, wid); k.use(*st['inn'][:2], .7); poly_top(k, [(0, zt, zt), (L / 2, zt, f(0, 0)), (L, zt, zt)], T, 1, wid)
        if rf == 'front' and sd in 'lr':
            pts = [(0, zt, zt), (L, zt, f(0, -d / 2))] if sd == 'l' else [(0, zt, f(0, -d / 2)), (L, zt, zt)]; poly_top(k, pts, 0, -1, wid)
        if rf == 'saw' and sd in 'lr':
            t = d / 3
            for i in range(3):
                a, b_ = i * t, (i + 1) * t; pts = [(a, zt, zt), (b_, zt, zt + 1.7)] if sd == 'r' else [(L - b_, zt, zt + 1.7), (L - a, zt, zt)]; k.use(m, c, .6); poly_top(k, pts, 0, -1, wid); k.use(*st['inn'][:2], .6); poly_top(k, pts, T, 1, wid)
        k.use(st['inn'][0] if not st.get('wain') else m if not m.startswith('go') else 'brick', c, .6); reveals(k, H); k.g = 'i'; innerskin(k, b, st, L, H, wid + 10, inner_top(b)); k.g = 'b'
        trim = .11 if board or m == 'tin' else 0
        for q, h_ in zip(Q, H): glaze(k, b, st, q, h_, trim)
        if board: k.use('pwoodw', st['trim'], .7); [k.box((x, -.012, zt / 2), (.16, .05, zt), no='+y-z') for x in (.07, L - .07)]
        if b in ('hotel', 'press') or (b, sd) == ('mill', 'k') and False:   # shut windows on the floors above
            for z0, zh, n_ in ((5.15, 1.8, 4), (7.75, 1.8, 4)) if b == 'hotel' else ():
                for i in range(n_ if sd != 'k' else 5):
                    x = L * (i + .5) / (n_ if sd != 'k' else 5); gh_ = g and g[0] == sd
                    if gh_ and abs(z0 + .9 - (g[4] + g[5]) / 2) < 3 and g[2] - .7 < x < g[3] + .7: continue
                    k.use('dark', q=.2).quad([(x - .6, -.004, z0 - .02), (x + .6, -.004, z0 - .02), (x + .6, -.004, z0 + zh), (x - .6, -.004, z0 + zh)], n=(0, -1, 0)); window(k, x - .58, x + .58, z0, z0 + zh, 2, 2, st['trim'], blind=True, gone=.25, y=-.045, deep=.05, trim=0, boards=int(r.random() < .2) * 2, q=.8); k.use('conc', (.36, .33, .28), .6).box((x, -.04, z0 + zh + .12), (1.5, .08, .24), no='+y')
        # what every side and back collects: pipes, a meter, a back door, patches
        if sd == 'k' and b not in ('saw', 'feed'):
            free = [u for u in np.linspace(1.2, L - 1.2, 24) if all(not (h_[0] - .85 < u < h_[1] + .85 and h_[2] < 2.4) for h_ in H)]; u = free[int(r.integers(len(free)))] if free else None
            if u: k.use('pwoodw', st['trim'], .7); [k.box((u + s * .56, -.02, 1.12), (.12, .06, 2.24), no='-z+y') for s in (-1, 1)]; k.box((u, -.02, 2.26), (1.24, .06, .12), no='+y'); doorleaf(k, u - .5, u + .5, .12, 2.2, -.015, tuple(v * .8 for v in st['trim']), glass=0, q=.8); k.use('conc', (.34, .32, .29), .7).bx(u, -.45, 0, 1.5, .9, .12); gooseneck(k, u, 2.55, out=.4)
            u2 = L * .86 if (u or 0) < L / 2 else L * .14; k.lod = 1; k.use('paint', (.33, .34, .32), .9).box((u2, -.09, 1.5), (.42, .16, .56)); k.use('bareR', (.35, .34, .32), .8).tube((u2, -.06, 1.78), (u2, -.06, min(zt, 5) - .1), .025, 5); k.tube((u2 - .1, -.06, 0), (u2 - .1, -.06, 1.22), .025, 5); k.lod = 0
        if sd in 'lr' and rf in ('flat', 'saw', 'hip'): u = L - .35 if sd == 'l' else .35; u = .35 if r.random() < .5 else L - .35; k.use('rusty', (.30, .29, .27), .7).tube((u, -.09, .12), (u, -.09, zt - .55), .06, 6); k.box((u, -.12, zt - .5), (.26, .22, .22)); k.box((u, -.16, .10), (.12, .26, .12))
        if m in ('brick', 'brickP') and rf in ('flat', 'saw'): k.use('conc', (.36, .33, .28), .6); [k.box(((h_[0] + h_[1]) / 2, -.02, h_[3] + .10), (h_[1] - h_[0] + .3, .06, .20), no='+y') for h_ in H]
def upper(k, b, st, sd, L, z0, z1, n, ww, blind_mat, skipx=()):   # closed windows on the floors above
    r = k.rng
    for i in range(n):
        x = L * (i + .5) / n
        if any(abs(x - s) < 1.1 for s in skipx): continue
        h = (x - ww / 2, x + ww / 2, z0, z1); yield h
def frontwall(k, b, st):
    p, s = BP[b], S[b]; w, d, h, rf = p['w'], p['d'], p['h'], p['roof']; c = w / 2; dx, dw, dh = s['door']; dx += c; fw, fh = s['fw'], s['fh']; m, col = st['out'][:2]; tr = st['trim']; f = zr(b); r = k.rng; q1 = c - fw / 2; q2 = c + fw / 2
    k.push(-w / 2, -d / 2, 0); k.g = 'w'; H = [(dx - dw / 2, dx + dw / 2, 0, dh)]; Wn = []; top = h if rf != 'round' else h - .8; board = m in ('clap', 'clapw', 'barn', 'tin'); add = lambda a, e, z0, z1, nx, nz, **o: Wn.append(((a, e, z0, z1), nx, nz, o))
    upperw = []; bld = b
    if b == 'garage': add(c - .35, q2 - .3, .9, 2.75, 4, 2); add(q1 + .3, dx - dw / 2 - .25, .9, 2.75, 1, 2)
    elif b in ('hardware', 'store', 'press'):
        for a, e in ((q1 + .28, dx - dw / 2 - .20), (dx + dw / 2 + .20, q2 - .28)): add(a, e, .62, 2.42, 2 if b != 'press' else 3, 1 if b != 'press' else 2, gone=.3); add(a, e, 2.50, 2.92, 4, 1)
        H.append((dx - dw / 2, dx + dw / 2, dh + .16, 2.92)); x = 1.55 if w > 12.5 else 1.35
        for u in (x, w - x): add(u - .55, u + .55, 1.0, 2.75, 2, 2)
        if b == 'press': upperw = [(u - .5, u + .5, 4.75, 5.75) for u in (2.2, c, w - 2.2)]
    elif b == 'bank':
        for a, e in ((q1 + .35, dx - dw / 2 - .45), (dx + dw / 2 + .45, q2 - .35)): add(a, e, 1.1, 3.4, 2, 3)
        for u in (1.9, w - 1.9): add(u - .7, u + .7, 1.3, 4.2, 2, 4)
    elif b == 'hotel':
        for a, e in ((q1 + .35, dx - dw / 2 - .30), (dx + dw / 2 + .30, q2 - .35)): add(a, e, .75, 2.75, 2, 2)
        for u in (1.6, 4.1, w - 4.1, w - 1.6): add(u - .65, u + .65, 1.0, 3.2, 2, 2)
        upperw = [(w * (i + .5) / 6 - .58, w * (i + .5) / 6 + .58, z, z + 1.8) for i in range(6) for z in (5.15, 7.75)]
    elif b == 'power':
        add(dx + dw / 2 + .5, q2 - .4, 1.1, 3.3, 5, 4); 
        for u in (2.1, w - 2.1): add(u - 1.15, u + 1.15, 1.7, 6.6, 4, 7)
    elif b == 'feed':
        for u in (2.0, w - 2.0): add(u - .5, u + .5, 1.6, 2.8, 2, 2)
        H.append((c - .9, c + .9, 7.2, 9.4)) if False else None
    elif b == 'diner':
        for a, e in ((q1 + .18, dx - dw / 2 - .16), (dx + dw / 2 + .16, q2 - .18)): add(a, e, 1.0, 2.70, 2, 1, gone=.25)
        for a, e in ((.5, q1 - .22), (q2 + .22, w - .5)): add(a, e, 1.15, 2.70, 4, 1, gone=.2)
    elif b == 'clinic':
        for a, e in ((q1 + .30, dx - dw / 2 - .28), (dx + dw / 2 + .28, q2 - .30)): add(a, e, 1.0, 2.70, 2, 2)
        for u in (1.75, w - 1.75): add(u - .6, u + .6, 1.1, 2.80, 2, 2)
    elif b == 'cinema': H[0] = (dx - dw / 2, dx + dw / 2, 0, dh); [add(a, e, .5, 2.45, 1, 1, gone=.0, poster=i) for i, (a, e) in enumerate(((q1 + .55, q1 + 1.75), (q2 - 1.75, q2 - .55)))]
    elif b == 'shop': add(q1 + .3, dx - dw / 2 - 1.2 if False else c - .3, 1.0, 3.1, 5, 4); [add(u - 1.2, u + 1.2, 1.7, 4.4, 4, 4) for u in (2.7, w - 2.7)]
    elif b == 'mill': add(q1 + .5, dx - dw / 2 - .7, 1.1, 2.8, 4, 3); [add(u - .55, u + .55, 1.6, 3.2, 2, 2) for u in (1.9, w - 1.9)]
    elif b == 'depot':
        for a, e in ((q1 + .5, dx - dw / 2 - .55), (dx + dw / 2 + .55, q2 - .5)): add(a, e, .95, 2.75, 3, 2)
        for u in (2.6, 6.6, w - 6.6, w - 2.6): add(u - .65, u + .65, 1.1, 3.0, 2, 2)
    elif b == 'saw': H += [(q1 + .2, q2 - .2, 2.95, 4.05), (1.0, q1 - .6, 2.6, 5.4), (q2 + .6, w - 1.0, 2.6, 5.4)]
    elif b == 'water':
        for a, e in ((q1 + .35, dx - dw / 2 - .32), (dx + dw / 2 + .32, q2 - .35)): add(a, e, 1.1, 3.0, 3, 4)
        for u in (2.0, w - 2.0): add(u - .8, u + .8, 1.4, 3.7, 3, 4)
    H += [q[0] for q in Wn]; rolls_ = [(.55, q1 - .55), (q2 + .55, w - .55)] if b == 'garage' else []; H += [(a, e, 0, 3.4) for a, e in rolls_]
    # outer and inner face
    k.use(m, col, .95); skin(k, 0, w, 0, top, H + upperw, 0, -1, 0)
    if rf == 'gable': k.use(m, col, .8); poly_top(k, [(0, h, h), (c, h, f(0, 0)), (w, h, h)], 0, -1, 0); k.use(*st['inn'][:2], .7); poly_top(k, [(0, h, h), (c, h, f(0, 0)), (w, h, h)], T, 1, 0)
    k.use(m if m not in ('steelf',) else 'steel', col, .7); reveals(k, H); k.use(m, col, .6); reveals(k, upperw, 0, .2); innerskin(k, b, st, w, H, 14, inner_top(b))
    if rf == 'front': k.use('barnI', (.3, .2, .1), .4); skin(k, .02, w - .02, f(0, -d / 2) + .02, h, [], T, 1, 21); k.use('wood', (.34, .27, .18), .6); [k.box((x, T + .45, f(0, -d / 2) + .55), (.09, .08, 1.45), rot=(.85, 0, 0)) for x in np.linspace(1.2, w - 1.2, 5)]
    for (a, e, z0, z1), nx, nz, o in Wn:
        ps = o.pop('poster', None)
        if ps is not None: k.use('brass', tr, 1); k.box(((a + e) / 2, .1, z0 + .03), (e - a, .2, .06)); k.front_pic('poster%d' % (ps * 3), (a + e) / 2, z0 + .06, e - a, z1 - z0 - .06, y=.06, q=1.7, m='clean_'); k.use('oak', (.2, .1, .05), .7).quad([(a, .2, z0), (e, .2, z0), (e, .2, z1), (a, .2, z1)], n=(0, 1, 0)); continue
        window(k, a, e, z0, z1, nx, nz, tr, trim=.11 if board else 0, **o)
    for a, e, z0, z1 in upperw: window(k, a, e, z0, z1, 2, 2, tr, trim=0 if not board else .1, blind=True, gone=.2, boards=int(r.random() < .22) * 2); m == 'brick' and k.use('conc', (.40, .36, .30), .8).box(((a + e) / 2, -.03, z1 + .12), (e - a + .34, .08, .24), no='+y')
    if m in ('brick', 'brickP'): k.use('conc', (.40, .36, .30), .8); [k.box(((h_[0] + h_[1]) / 2, -.025, h_[3] + .11), (h_[1] - h_[0] + .3, .07, .22), no='+y') for h_ in H if h_[2] < 4 and b != 'hotel' or h_[2] == 0]
    # door
    if b in ('hardware', 'store', 'press'): window(k, dx - dw / 2, dx + dw / 2, dh + .16, 2.92, 2, 1, tr, trim=0, sill=0); k.use('pwood', tr, 1).box((dx, T / 2 - .02, dh + .08), (dw, .2, .16))
    casing(k, dx - dw / 2, dx + dw / 2, dh, tr if b != 'bank' else (.15, .09, .05)); k.use('conc', (.36, .34, .30), .7).bx(dx, .10, 0, dw, T + .4, FLOOR); 
    two = dw > 1.25; dc = dict(hardware=(.33, .075, .045), store=(.09, .19, .14), bank=(.17, .085, .04), hotel=(.20, .09, .045), diner=(.42, .43, .42), clinic=(.10, .22, .19), cinema=(.33, .05, .045), garage=(.10, .16, .20)).get(b, tuple(v * .8 for v in tr)); k.g = 'd'; X0, X1 = dx - dw / 2 + .055, dx + dw / 2 - .055; gl = b not in ('feed', 'saw', 'mill', 'power', 'bank'); cl = dict(hardware='closed', store='closed', diner='closed', press='closed').get(b)
    if two: doorleaf(k, X0, dx - .005, FLOOR + .01, dh - .06, T * .42, dc, glass=gl, closed=cl); n0 = len(k.P); k.g = 'e'; doorleaf(k, X1, dx + .005, FLOOR + .01, dh - .06, T * .42, dc, glass=gl) if False else leafr(k, dx + .005, X1, FLOOR + .01, dh - .06, T * .42, dc, gl)
    else: doorleaf(k, X0, X1, FLOOR + .01, dh - .06, T * .42, dc, glass=gl, closed=cl)
    k.g = 'w'
    # signs, awnings, marquees: on the part that breaks, so they come down with it
    zs = dict(garage=3.14, hardware=3.06, bank=3.62, hotel=3.12, store=3.02, power=3.62, diner=2.80, clinic=3.0, press=3.10, shop=3.32, mill=3.22, depot=3.0, water=3.25).get(b)
    if zs: sw = min(S[b]['fw'] - .25, dict(clinic=3.0, depot=4.6, water=4.6, press=5.0, bank=5.2, power=6.0, mill=5.4, shop=6.2, diner=5.3).get(b, 5.75)); signboard(k, b, c, zs, sw, y=-.07 if b != 'bank' else -.05)
    if b in ('garage', 'hardware', 'hotel', 'press'): z = zs + sw / SG[b][4] + .16; [gooseneck(k, c + u, z, y=-.02) for u in (-sw * .32, 0, sw * .32)]
    if b == 'store': awning(k, q1 + .2, q2 - .2, 2.98, 1.35, .42, (.42, .10, .06), (.54, .49, .38), torn=.12)
    if b == 'clinic': awning(k, dx - .9, dx + .9, 2.92, 1.1, .34, (.10, .22, .19), (.10, .22, .19), n=5)
    if b == 'hardware': k.g = 'b'; [awning(k, a, e, 3.05, 1.0, .35, (.12, .24, .18), (.52, .47, .36), n=4, torn=.2) for a, e in ((.7, 2.4), (w - 2.4, w - .7))]; k.g = 'w'
    if b == 'hotel': k.use('paint', (.05, .055, .06), .9).box((c, -.72, 2.98), (3.0, 1.4, .12)); k.use('sign' if False else 'cloth', (.17, .05, .045), .9).box((c, -1.43, 2.98), (3.06, .03, .26)); [k.use('bare', (.3, .3, .3)).tube((c + s * 1.35, -1.35, 3.03), (c + s * 1.35, -.03, 3.95), .014, 5) for s in (-1, 1)]; k.use('lamp', q=.6); [k.disc((c + u, -.72, 2.915), (0, 0, -1), .09, 0, 8) for u in (-.9, 0, .9)]
    if b == 'cinema':
        k.use('clean', (.30, .045, .05), 1).box((c, -.70, 3.62), (5.9, 1.36, 1.16), no='+y'); k.front_pic('marquee', c, 3.10, 5.5, 1.06, y=-1.392, q=2.0); k.use('brass', (.55, .38, .13)); [k.box((c, -.70, z), (6.0, 1.44, .07), no='+y') for z in (3.03, 4.20)]
        for s in (-1, 1): X_ = c + s * 2.952; k.pic('mside', [(X_, -1.30, 3.12), (X_, -.08, 3.12), (X_, -.08, 4.12), (X_, -1.30, 4.12)][::1] if s > 0 else [(X_, -.08, 3.12), (X_, -1.30, 3.12), (X_, -1.30, 4.12), (X_, -.08, 4.12)], n=(s, 0, 0), q=1.8)
        k.use('lamp', q=.5); [k.disc((c - 2.6 + i * .58, -.2 - j * .48, 2.990), (0, 0, -1), .055, 0, 6) for i in range(10) for j in range(3)]; k.lod = 1; [k.box((c - 2.86 + i * .26, -1.42, z), (.05, .04, .05), no='+y') for i in range(23) for z in (3.03, 4.20)]; k.lod = 0
    if b == 'bank': k.use('ashlar', (.50, .45, .36), .9); [k.box((x, -.10, 2.15), (.42, .24, 4.3), no='-z+y') for x in (q1 + .12, q2 - .12)] if False else None
    if b in ('hardware', 'store', 'press', 'diner'): k.use('pwoodw' if b != 'diner' else 'clean', tuple(v * .8 for v in tr) if b != 'diner' else (.07, .24, .24), .9); [k.box(((a + e) / 2, -.035, .30), (e - a, .05, .44), no='+y') for (a, e, z0, z1), *_ in Wn if z0 < .7 or b == 'diner' and z0 < 1.05]
    if b == 'diner': k.use('clean', (.07, .24, .24), .9); k.box((c, -.02, .92), (w, .05, .12), no='+y') if False else [k.box(((a + e) / 2, -.02, z), (e - a, .05, .09), no='+y') for z in (.82, 2.80) for a, e in ((.02, dx - dw / 2 - .12), (dx + dw / 2 + .12, w - .02))]
    if b == 'feed': barndoor(k, q1 + .15, dx - dw / 2 - .28, 0.05, 3.9, REDT, r)
    if b == 'shop': barndoor(k, dx + dw / 2 + .12, q2 - .1, .05, 3.1, (.16, .20, .21), r, m='tin') if q2 - dx - dw / 2 > 1 else None
    if b == 'saw': barndoor(k, q1 + .1, dx - dw / 2 - .15, .05, 2.9, (.34, .27, .19), r) if dx - dw / 2 - q1 > 1.2 else None; barndoor(k, dx + dw / 2 + .2, q2 - .15, .05, 2.9, (.34, .27, .19), r); signboard(k, 'saw', c, 3.05, 5.6, y=-.10, q=2.2)
    for a, e in rolls_: k.g = 'b'; rollup(k, a, e, 0 if a < c else .0, 3.4, (.30, .33, .30) if a < c else (.36, .30, .18), r); k.g = 'w'
    # the part of the front that stays
    k.g = 'b'
    if board and rf != 'round': k.use('pwoodw' if m != 'tin' else 'paint', tr, .8); [k.box((x, -.02, h / 2), (.20, .06, h), no='+y-z') for x in (.09, w - .09)]
    if b in ('hardware', 'store', 'press'): cornice(k, w, h - .42, tr, br=.7)
    if b == 'hardware': k.use('pwoodw', tr, .8).box((c, -.03, 4.55), (w - .3, .07, .12), no='+y'); [k.box((x, -.02, 5.2), (1.9, .04, .07), no='+y') for x in (2.4, c, w - 2.4)]
    if b == 'store': k.use('pwoodw', tr, .8).box((c, -.03, 4.25), (w - .3, .07, .12), no='+y')
    if b == 'press': k.use('pwoodw', tr, .8).box((c, -.03, 4.35), (w - .3, .07, .12), no='+y')
    if b == 'bank':
        k.use('ashlar', (.50, .45, .36), .8)
        for x in (.42, q1 - .55, q2 + .55, w - .42): k.box((x, -.12, 3.0), (.62, .26, 5.5), no='-z+y'); k.box((x, -.16, 5.86), (.86, .34, .22), no='+y'); k.box((x, -.17, .30), (.84, .36, .60), no='-z+y')
        cornice(k, w, 5.95, (.50, .45, .36), 'ashlar', .42, .7, br=.62); k.box((c, -.05, 7.15), (5.0, .12, 1.0), no='+y'); k.front_pic('clock', c, 6.72, .86, .86, y=-.125, q=2.4); k.use('ashlar', (.50, .45, .36), .8); [k.quad([(c - s * 2.6, -.12, 7.7), (c, -.12, 7.7), (c, -.12, 8.75), (c - s * 2.6, -.12, 7.72)], n=(0, -1, 0)) for s in (-1, 1)]; [k.box((c - s * 1.35, -.14, 8.24), (2.95, .34, .14), rot=(0, s * -.375, 0)) for s in (-1, 1)]; k.use('ashlar', (.50, .45, .36), .5); k.quad([(c - 2.6, .1, 7.7), (c + 2.6, .1, 7.7), (c + .01, .1, 8.75), (c - .01, .1, 8.75)], n=(0, 1, 0))
    if b == 'hotel':
        cornice(k, w, h - .62, (.42, .37, .28), 'pwoodw', .5, .8, br=.7); [k.use('conc', (.42, .38, .31), .7).box((c, -.04, z), (w, .10, .18), no='+y') for z in (4.62, 7.30)]; bx_ = q1 - .75; blade_(k, 'bladehotel', bx_, 5.0, 4.2, .95, 1.35)
    if b == 'cinema':
        k.use('stucco', (.50, .42, .30), .8); [k.box((x, -.10, z / 2), (.34, .22, z), no='-z+y') for x, z in ((.8, 9.3), (1.6, 8.5), (w - 1.6, 8.5), (w - .8, 9.3))]; signboard(k, 'theater', c, 6.1, 5.6, y=-.10, q=2.0); k.use('stucco', (.50, .42, .30), .8).box((c, -.06, 7.9), (4.4, .14, 1.4), no='+y'); [k.box((c, -.09, z), (5.4 - i * .8, .20, .14), no='+y') for i, z in enumerate((7.4, 8.0, 8.6))]; blade_(k, 'bladestar', q2 + .7, 4.7, 3.6, .9, 1.3)
    if b == 'power': k.use('conc', (.40, .36, .30), .7).box((c, -.04, 7.5), (w, .12, .25), no='+y'); k.use('brick', (.27, .105, .07), .7); [k.box((x, -.09, 4.4), (.55, .20, 8.8), no='-z+y') for x in (.3, q1 - .3, q2 + .3, w - .3)]; signboard(k, 'power', c, 6.3, 6.4, y=-.08, q=1.8) if False else None
    if b == 'water': k.use('conc', (.42, .38, .31), .7).box((c, -.04, 4.7), (w, .12, .22), no='+y'); k.box((c, -.05, h - .12), (w + .1, .16, .24), no='+y')
    if b == 'garage': k.use('conc', (.42, .38, .31), .7).box((c, -.04, h - .5), (w, .12, .2), no='+y'); k.use('brick', (.33, .13, .085), .8).box((c, T / 2, h + .3), (6.2, T, .7), no='-z'); k.use('conc', (.42, .38, .31), .7).box((c, T / 2, h + .68), (6.4, T + .1, .1))
    if b == 'feed': signboard(k, 'feed', c, 5.1, 5.4, y=-.08, q=1.9); k.use('pwoodw', tr, .8); a = c - 1.0; [k.box((x, -.03, 8.0), (.14, .06, 2.0), no='+y') for x in (c - 1.05, c + 1.05)]; [k.box((c, -.03, z), (2.24, .06, .14), no='+y') for z in (7.0, 9.0)]; [k.box((c, -.03, 8.0), (2.7, .05, .13), rot=(0, s * .76, 0), no='+y') for s in (-1, 1)]; k.use('wood', (.33, .25, .16), .9).box((c, -.65, 12.2), (.2, 1.7, .22)); k.use('bareR', (.2, .2, .2)).tube((c, -1.2, 12.1), (c, -1.2, 10.4), .02, 4)
    if b == 'depot': k.use('pwoodw', tr, .8); [k.box((x, -.62, 5.04), (.12, 1.28, .12)) for x in np.linspace(1.0, w - 1.0, 9)]; [k.beam((x, -.03, 3.0), (x, -1.15, 3.92), .10, .08, .03) if False else k.box((x, -.55, 4.48), (.10, .10, 1.45), rot=(.82, 0, 0)) for x in np.linspace(1.0, w - 1.0, 9)]; k.use('pwoodw', tr, .7).box((c, -.03, .5), (.01, .01, .01))
    if b == 'mill': k.use('paint', tr, .8).box((c, -.03, 5.2), (w, .07, .14), no='+y')
    k.pop()
    k.push(-w / 2, -d / 2, 0); shards(k, b, H + [u for u in upperw], st['kind'], 8 if fw < 6.6 else 9, st['brk']); k.pop(); k.g = 'b'
def leafr(k, x0, x1, z0, z1, y, col, gl): doorleaf(k, x0, x1, z0, z1, y, col, glass=gl)
def blade_(k, n, x, z, h, w, out):   # a tall sign that sticks out, two faces
    y1 = -out; y0 = y1 + w; k.use('clean', (.06, .06, .065), .9).box((x, (y0 + y1) / 2, z + h / 2), (.16, w + .06, h + .06))
    for s in (-1, 1): p = [(x + s * .083, y1 if s < 0 else y0, z), (x + s * .083, y0 if s < 0 else y1, z), (x + s * .083, y0 if s < 0 else y1, z + h), (x + s * .083, y1 if s < 0 else y0, z + h)]; p = p if s < 0 else p; q = [(x + s * .083, y0, z), (x + s * .083, y1, z), (x + s * .083, y1, z + h), (x + s * .083, y0, z + h)] if s < 0 else [(x + s * .083, y1, z), (x + s * .083, y0, z), (x + s * .083, y0, z + h), (x + s * .083, y1, z + h)]; k.pic(n, q, n=(s, 0, 0), q=1.9)
    k.use('bareR', (.25, .2, .16)); [k.tube((x, 0, zz), (x, y0, zz), .03, 5) for zz in (z + .3, z + h - .3)]; k.use('lamp', q=.5); k.lod = 1; [k.box((x + s * .09, y1 + .02 + (w - .04) * e, z + .1 + i * .3), (.03, .04, .04)) for s in (-1, 1) for e in (0, 1) for i in range(int(h / .3))]; k.lod = 0
def barndoor(k, a, b, z0, z1, col, r, m='barn'):
    k.use(m, tuple(v * .9 for v in col), 1.0); k.quad([(a, -.09, z0), (b, -.09, z0), (b, -.09, z1), (a, -.09, z1)], n=(0, -1, 0), loc=[(a, z0, 55), (b, z0, 55), (b, z1, 55), (a, z1, 55)]); c2 = (.52, .48, .39) if m == 'barn' and col[0] > col[1] * 3 else tuple(v * 1.25 for v in col); k.use('pwoodw', c2, .9); n = max(1, round((b - a) / 2.2)); L = (b - a) / n
    for i in range(n):
        x0, x1 = a + L * i, a + L * (i + 1); m_ = (x0 + x1) / 2; [k.box((x, -.105, (z0 + z1) / 2), (.15, .05, z1 - z0), no='+y') for x in (x0 + .08, x1 - .08)]; [k.box((m_, -.105, z), (L - .3, .05, .15), no='+y-x+x') for z in (z0 + .08, (z0 + z1) / 2, z1 - .08)]; hh = (z1 - z0) / 2 - .2; an = math.atan2(hh, L - .3); [k.box((m_, -.10, z0 + (z1 - z0) * (.25 + .5 * j)), (math.hypot(hh, L - .3), .04, .12), rot=(0, an * (1 if j else -1), 0), no='+y') for j in range(2)]
    k.use('bareR', (.2, .19, .18), .9).box(((a + b) / 2, -.10, z1 + .10), (b - a + .5, .05, .10)); [k.box((a + L * (i + .5) + s * L * .3, -.12, z1 + .02), (.07, .06, .24)) for i in range(n) for s in (-1, 1)]; k.use('pwoodw', c2).box(((a + b) / 2, -.03, z0 - .02), (b - a, .10, .05))
def rollup(k, a, b, z0, z1, col, r):
    n = int((z1 - z0) / .5)
    for y, s in ((.08, -1), (.14, 1)): k.use('tin' if s < 0 else 'tinI', col, .9); p = [(a, y, z0), (b, y, z0), (b, y, z1), (a, y, z1)]; k.quad(p, n=(0, s, 0), loc=[(q[2], q[0] * .2, 0) for q in p])
    k.use('paint', (.10, .11, .11), .8); [k.box((x, .06, (z0 + z1) / 2), (.14, .2, z1 - z0), no='-z') for x in (a, b)]; k.box(((a + b) / 2, T + .16, z1 + .05), (b - a, .5, .5)); k.box(((a + b) / 2, .07, z0 + .06), (b - a - .1, .06, .12)); k.use('bare', (.5, .5, .5)).box(((a + b) / 2, .03, z0 + .5), (.3, .04, .05))
# ---------- roofs and ceilings
def sheet_(k, m, col, q, pts, n, loc): k.use(m, col, q).quad(pts, n=n, loc=loc)
def slope(k, b, m, col, x0, x1, y0, y1, zf, up=1, off=0, q=.55, wid=0, flip=0):
    """a slanting piece of roof over x0..x1, y0..y1; loc.x along the eave"""
    p = [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]; P = [(x, y, zf(x, y) + off) for x, y in p]; k.use(m, col, q).quad(P, n=(0, 0, up), loc=[((y if flip else x) + wid * 17, (abs(x) if flip else y) * 1.05, wid) for x, y in p])
def roof(k, b, st):
    p = BP[b]; w, d, h, t = p['w'], p['d'], p['h'], p['roof']; ce = S[b]['ce']; f = zr(b); r = k.rng; X, Y_ = w / 2 - T, d / 2 - T; k.g = 'r'; Hs = dict(garage=(2.4, 5.2, -4.4, -2.2), hardware=(-5.4, -3.2, -6.4, -4.0), feed=(-5.4, -1.8, -4.6, .2), cinema=(-1.2, 1.8, 3.0, 5.6), saw=(2.0, 5.0, -4.0, -.6), press=(-4.6, -2.4, 2.8, 5.0), hotel=None).get(b)
    if ce:   # ceiling
        q = [Hs] if Hs else []; k.use(*st['ceil'][:2], .7); flatplane(k, -X, X, -Y_, Y_, ce, -1, q); 
        if Hs: holeedge(k, Hs, ce, f(0, 0) if t != 'front' else f(0, (Hs[2] + Hs[3]) / 2), r)
        if st['ceil'][0] in ('barnI', 'ceilp') or b == 'mill': k.g = 'i'; k.use('wood', (.26, .19, .12), .7); [k.box((0, y, ce - .13), (2 * X, .16, .26), no='+z') for y in np.arange(-Y_ + 1.4, Y_, 2.6)]; k.g = 'r'
        else: k.g = 'i'; k.use('pwoodw' if b != 'bank' else 'oak', (.45, .41, .33) if b != 'bank' else (.22, .12, .06), .7); [k.box((0, s * (Y_ - .06), ce - .07), (2 * X, .12, .14), no='+z') for s in (-1, 1)]; [k.box((s * (X - .06), 0, ce - .07), (.12, 2 * Y_ - .24, .14), no='+z') for s in (-1, 1)]; k.g = 'r'
    if t == 'flat':
        zz = h - .50; k.use('tar', (.13, .12, .11), .62); flatplane(k, -X, X, -Y_, Y_, zz, 1, [Hs] if Hs else []); k.g = 'b'; k.use('brick' if st['side'][0] != 'ashlar' else 'ashlar', st['side'][1], .45)
        for sd in 'fkl' + 'r':
            with side(k, b, sd) as L: skin(k, T, L - T, zz, h, [], T, 1, 30)
        coping(k, w, d, h, (.40, .36, .30)); k.g = 'r'
        L_ = dict(garage=[('fan', -4.4, 3.2), ('vent', -1.0, 4.6), ('tyre', 5.6, 4.6), ('tyre', 6.0, 4.0), ('hatch', -5.2, -3.4), ('pipe', 1.4, 5.4), ('planks', 1.5, -1.0)], bank=[('hatch', -3.6, 3.6), ('vent', 3.6, 3.8), ('vent', 4.6, -2.6), ('chimney', -5.6, 5.4), ('pipe', 1.2, 4.9)], hotel=[('tank', 5.4, 2.8), ('chimney', -7.4, 5.2), ('chimney', 1.6, 5.4), ('vent', -3.6, 1.8), ('vent', -5.2, -2.4), ('hatch', 1.0, -1.6), ('antenna', -1.2, 4.2), ('pipe', 3.0, 5.0)], cinema=[('fan', -4.4, 5.8), ('fan', 4.8, -4.2), ('vent', 5.4, 2.6), ('vent', -5.2, -2.0), ('hatch', 2.6, 8.0), ('pipe', -2.4, -6.4), ('planks', -2.8, 1.4)], water=[('vent', -3.6, 2.4), ('vent', 3.4, 3.2), ('hatch', .6, -1.6), ('pipe', -5.6, 4.4)]).get(b, []); [rooflet(k, x, y, zz, n) for n, x, y in L_]
    if t == 'front':
        m, c = ('tinR', (.30, .31, .29)) if b != 'press' else ('shingle', (.17, .135, .10)); R0 = rects(-w / 2 - .25, w / 2 + .25, -d / 2 + T, d / 2 + .45, [Hs] if Hs else [])
        for a, b_, c0, e in R0: slope(k, b, m, c, a, b_, c0, e, f, 1, .04, .6)
        k.use('pwoodw', st['trim'], .7); a = math.atan2(.85, d); [k.box((s * (w / 2 + .22), T / 2 + .22, (f(0, -d / 2 + T) + f(0, d / 2 + .45)) / 2 - .06), (.05, d - T + .45, .20), rot=(-a, 0, 0)) for s in (-1, 1)]; k.box((0, d / 2 + .43, f(0, d / 2 + .45) - .06), (w + .5, .05, .2)); k.use('bareR', (.34, .33, .31), .6).box((0, d / 2 + .52, f(0, d / 2 + .45) - .02), (w + .5, .14, .12))
        for n, x, y in dict(hardware=[('chimney', 4.6, 4.6), ('vent', 0, 2.0), ('vent', 3.4, -2.2), ('pipe', -2.0, 5.4)], store=[('vent', -3.0, 1.0), ('chimney', -4.8, 5.0), ('fan', 4.0, 3.0), ('pipe', 1.0, -2.0)], press=[('chimney', 3.8, 4.4), ('vent', 1.8, -1.4), ('antenna', -3.6, -2.0)]).get(b, []): rooflet(k, x, y, f(x, y) - .05, n)
    if t == 'gable':
        m, c = ('shingle', (.20, .15, .105)) if b == 'feed' else ('tinR', (.33, .27, .22)); sl = (f(0, 0) - h) / (w / 2); ov = .55; an = math.atan(sl); ln = math.hypot(1, sl)
        for s in (-1, 1):
            hs = [(-Hs[1] if s < 0 else Hs[0], -Hs[0] if s < 0 else Hs[1], Hs[2], Hs[3])] if Hs and (Hs[0] + Hs[1]) * s > 0 else []
            for a, b_, c0, e in rects(0, w / 2 + ov, -d / 2 - ov, d / 2 + ov, hs):
                P = lambda o: [(s * u, y, h + (w / 2 - u) * sl + o) for u, y in ((a, c0), (b_, c0), (b_, e), (a, e))]; lc = [(y, (w / 2 + ov - u) * ln, s) for u, y in ((a, c0), (b_, c0), (b_, e), (a, e))]; k.use(m, c, .62).quad(P(.14), n=(0, 0, 1), loc=lc); k.use('barnI', (.3, .2, .1), .6).quad(P(.02), n=(0, 0, -1), loc=[(q[1], q[0], 3) for q in lc])
            for a, b_, c0, e in hs:
                k.use('wood', (.33, .25, .16), .7)
                for i in range(int((e - c0) / .5) + 1): u = a + (b_ - a) / 2; y = c0 + .15 + i * .5; fr = r.uniform(.3, 1.0); q = r.random(); um = a + (b_ - a) * fr / 2; q < .8 and k.box((s * um, y, h + (w / 2 - um) * sl - .02), ((b_ - a) * ln * fr, .07, .13), rot=(0, s * an, 0))
            k.g = 'i'; k.use('wood', (.29, .21, .135), .6)
            for y in np.arange(-d / 2 + .9, d / 2 - .3, 1.5): L = (w / 2 - .2) * ln; k.box((s * (w / 4 - .05), y, h + (w / 4 + .05) * sl - .12), (L, .10, .20), rot=(0, s * an, 0), no='+z')
            k.g = 'r'; k.use('pwoodw', st['trim'], .7); [k.box((s * (w / 4 + ov / 2), yy, h + (w / 4 - ov / 2) * sl + .03), ((w / 2 + ov) * ln, .06, .26), rot=(0, s * an, 0)) for yy in (-d / 2 - ov, d / 2 + ov)]; k.box((s * (w / 2 + ov), 0, h - ov * sl + .05), (.06, d + 2 * ov, .2))
        k.use('bareR', (.34, .30, .26), .7).box((0, 0, f(0, 0) + .17), (.5, d + 1.1, .06)); k.g = 'i'; k.use('wood', (.30, .22, .14), .8)
        for y in np.linspace(-d / 2 + 3.2, d / 2 - 3.2, 4 if b == 'feed' else 3): k.box((0, y, h - .05), (w - 2 * T, .22, .26)); k.box((0, y, h + (f(0, 0) - h) / 2), (.18, .18, f(0, 0) - h - .3)); [(lambda p, q: k.box((p + q) / 2, (.14, .14, (q - p).length), rot=(0, math.atan2(q.x - p.x, q.z - p.z), 0)))(Vector((0, y, h + .25)), Vector((s * w * .22, y, h + w * .28 * ((f(0, 0) - h) / (w / 2)) - .24))) for s in (-1, 1)]
        k.g = 'r'
        if b == 'feed':
            k.push(0, 1.5, f(0, 0) + .1); k.use('pwoodw', (.50, .46, .37), .8).bx(0, 0, 0, 1.7, 1.7, 1.3); k.use('dark'); [k.box((s * .86, 0, .7), (.03, 1.2, .8)) for s in (-1, 1)]; [k.box((0, s * .86, .7), (1.2, .03, .8)) for s in (-1, 1)]; k.use('shingle', (.20, .15, .105)); [k.quad([(-1.1, -1.1, 1.3), (1.1, -1.1, 1.3), (0, 0, 2.3), (0, 0, 2.3)], n=(0, -1, 1)) for _ in (0,)]; k.quad([(1.1, 1.1, 1.3), (-1.1, 1.1, 1.3), (0, 0, 2.3), (0, 0, 2.3)], n=(0, 1, 1)); k.quad([(-1.1, 1.1, 1.3), (-1.1, -1.1, 1.3), (0, 0, 2.3), (0, 0, 2.3)], n=(-1, 0, 1)); k.quad([(1.1, -1.1, 1.3), (1.1, 1.1, 1.3), (0, 0, 2.3), (0, 0, 2.3)], n=(1, 0, 1)); k.use('bareR', (.2, .19, .18)).tube((0, 0, 2.2), (0, 0, 3.3), .02, 5); k.box((0, 0, 3.0), (.8, .02, .12)); k.pop()
            k.g = 'i'; k.use('floorb', (.33, .23, .14), .6).quad([(-X, 4.0, 4.55), (X, 4.0, 4.55), (X, Y_, 4.55), (-X, Y_, 4.55)], n=(0, 0, 1), loc=[(4.0, -X, 0), (4.0, X, 0), (Y_, X, 0), (Y_, -X, 0)]); k.use('barnI', (.3, .2, .1), .5).quad([(-X, 4.0, 4.45), (X, 4.0, 4.45), (X, Y_, 4.45), (-X, Y_, 4.45)], n=(0, 0, -1), loc=[(4.0, -X, 0), (4.0, X, 0), (Y_, X, 0), (Y_, -X, 0)]); k.use('wood', (.33, .24, .15), .8).box((0, 4.0, 4.42), (2 * X, .2, .3)); [k.box((x, 6.3, 4.36), (.1, 4.6, .2)) for x in np.arange(-X + .9, X, 1.7)]; [k.box((x, 4.05, 5.05), (.08, .08, 1.0)) for x in np.arange(-X + .6, X, 1.7)]; k.box((0, 4.05, 5.5), (2 * X, .07, .1)); k.push(-3.4, 7.0, 4.55); F_['hay'](k, 5.0, 2.6, 1.7, r); k.pop(); k.g = 'r'
    if t == 'saw':
        n = 3; L = d / n; m, c = ('tinR', (.30, .30, .28)) if b == 'shop' else ('tinR', (.24, .26, .26)); 
        for i in range(n):
            y0, y1 = -d / 2 + i * L, -d / 2 + (i + 1) * L; g = lambda x, y: h + 1.7 * (y - y0) / L; ov = .3; k.g = 'r'
            slope(k, b, m, c, -w / 2 - ov, w / 2 + ov, y0 - (.02 if i else .3), y1 + .12, g, 1, .14, .62); slope(k, b, st['ceil'][0], st['ceil'][1], -X, X, max(y0, -Y_), min(y1, Y_), g, -1, .02, .6)
            z0, z1 = h + .22, h + 1.62; nx = int(w / .95)
            k.push(w / 2, y1 - .06, 0, a=math.pi); window(k, T + .1, w - T - .1, z0, z1, nx, 2, st['trim'], gone=.22, y=.06, fr=.09, sill=0, deep=.10, bar=.05); k.use(*st['side'][:2], .5).box((w / 2, .06, h + .10), (w - .04, .14, .26)); k.pop()
            k.g = 'i'; k.use('paint', (.18, .22, .22), .6); [k.beam((x, y0 + .1, h - .1), (x, y1 - .1, g(0, y1) - .1), .20, .12, .025) for x in np.linspace(-X + .4, X - .4, 5)]; k.beam((-X, y1 - .1 if i < n - 1 else Y_ - .1, h - .12), (X, y1 - .1 if i < n - 1 else Y_ - .1, h - .12), .34, .18, .03); k.g = 'r'; k.use('paint', tuple(v * .8 for v in c), .6); [k.box((s * (w / 2 + ov), (y0 + y1) / 2, h + .92), (.05, math.hypot(L, 1.7), .2), rot=(math.atan2(1.7, L), 0, 0)) for s in (-1, 1)]
        if b == 'power':
            k.g = 'b'; x0 = 5.4; k.push(x0, d / 2 + 1.3, 0); k.use('brick', (.29, .115, .075), .6).lathe([(1.15, 0), (1.05, 3), (.72, 15.0), (.86, 15.3), (.86, 15.9), (.70, 16.0)], 16); k.use('dark').disc((0, 0, 15.95), (0, 0, 1), .7, 0, 16); k.use('bareR', (.2, .19, .18), .6); [k.lathe([(q, z), (q, z + .1)], 16) for q, z in ((.98, 5), (.87, 9), (.77, 13))]; k.pop(); k.use('rusty', (.25, .23, .21), .7).tube((x0, d / 2 - .2, 3.6), (x0, d / 2 + .6, 3.6), .4, 12)
    if t == 'hip':
        ov = .65 if b == 'clinic' else 1.3; sl = .62 if b == 'clinic' else .46; hx, hy = w / 2 + ov, d / 2 + ov; m_ = min(hx, hy); z0 = h - .05 if b == 'clinic' else h - .30; zt = z0 + m_ * sl; rx = hx - m_; ry = hy - m_; m, c = ('shingle', (.22, .125, .085)) if b == 'clinic' else ('shingle', (.19, .155, .12)); C4 = [(-hx, -hy), (hx, -hy), (hx, hy), (-hx, hy)]; R4 = [(-rx, -ry), (rx, -ry), (rx, ry), (-rx, ry)]; ln = m_ * math.hypot(1, sl)
        for i in range(4):
            j = (i + 1) % 4; A, B_, Cc, D = C4[i], C4[j], R4[j], R4[i]; L = math.dist(A, B_); P = [(*A, z0), (*B_, z0), (*Cc, zt), (*D, zt)]; n_ = np.array([(A[0] + B_[0]) / 2, (A[1] + B_[1]) / 2, 5.0]); a0 = m_; k.use(m, c, .62).quad(P, n=n_, loc=[(0, 0, i), (L, 0, i), (L - a0, ln, i), (a0, ln, i)]); k.use('pwoodw', st['trim'], .7); mid = ((A[0] + B_[0]) / 2, (A[1] + B_[1]) / 2, z0 - .06); k.box(mid, (L + .05, .06, .18) if i % 2 == 0 else (.06, L + .05, .18))
        k.use('barnI', (.36, .30, .22), .45); 
        for a, b_, c0, e in rects(-hx, hx, -hy, hy, [(-w / 2 + .02, w / 2 - .02, -d / 2 + .02, d / 2 - .02)]): k.quad([(a, c0, z0 - .08), (b_, c0, z0 - .08), (b_, e, z0 - .08), (a, e, z0 - .08)], n=(0, 0, -1), loc=[(a, c0, 0), (b_, c0, 0), (b_, e, 0), (a, e, 0)])
        k.use('bareR', (.32, .29, .26), .7); rx > .2 and k.box((0, 0, zt + .03), (2 * rx + .2, .3, .07)); [rooflet(k, x, y, zt - q, n) for n, x, y, q in (dict(clinic=[('chimney', 2.4, 2.4, 1.6), ('vent', -2.0, .8, 1.0)], depot=[('chimney', 0, 2.6, 1.3), ('chimney', -9.0, 1.2, .8), ('vent', 6.0, 1.8, 1.0), ('antenna', -4.0, 0, .1)])[b])]
    if t == 'round':
        z0, z1, q = h - .8, h + .05, 1.2; a = np.linspace(0, math.pi / 2, 6); pr = [(math.sin(0) * 0, 0)]; X0, Y0 = w / 2, d / 2; ring = lambda i: (q * (1 - math.cos(a[i])), z0 + (z1 - z0) * math.sin(a[i])); k.use('steel', (.46, .47, .46), .6)
        for i in range(5):
            (i0, za), (i1, zb) = ring(i), ring(i + 1); C0 = [(-X0 + i0, -Y0 + i0), (X0 - i0, -Y0 + i0), (X0 - i0, Y0 - i0), (-X0 + i0, Y0 - i0)]; C1 = [(-X0 + i1, -Y0 + i1), (X0 - i1, -Y0 + i1), (X0 - i1, Y0 - i1), (-X0 + i1, Y0 - i1)]
            for s in range(4): e = (s + 1) % 4; m_ = (np.array(C0[s]) + C0[e]) / 2; k.quad([(*C0[s], za), (*C0[e], za), (*C1[e], zb), (*C1[s], zb)], n=(*m_, 3), loc=[(0, za, s), (math.dist(C0[s], C0[e]), za, s), (math.dist(C0[s], C0[e]) - i1 + i0, zb, s), (i1 - i0, zb, s)])
        k.use('tar', (.14, .13, .12), .6); flatplane(k, -X0 + q, X0 - q, -Y0 + q, Y0 - q, z1, 1); k.use('clean', (.07, .24, .24), .8); [k.box((0, s * (Y0 + .02), z0), (w + .1, .07, .12)) for s in (-1, 1)]; [k.box((s * (X0 + .02), 0, z0), (.07, d, .12)) for s in (-1, 1)]; [rooflet(k, x, y, z1, n) for n, x, y in (('fan', -3.4, 1.8), ('fan', 1.6, 2.2), ('vent', 4.4, 1.2), ('pipe', -5.4, 2.6), ('hatch', -1.0, -1.4))]
        k.g = 'b'; k.use('bareR', (.3, .29, .28), .7); [k.tube((x, -d / 2 + 1.5, z1), (x, -d / 2 + 1.5, z1 + 1.9), .04, 6) for x in (-2.6, 0, 2.6)]; [k.tube((x, -d / 2 + 1.5, z1 + 1.5), (x, -d / 2 + 2.7, z1), .03, 5) for x in (-2.6, 2.6)]; k.front_pic('diner', 0, z1 + .65, 6.4, y=-d / 2 + 1.44, q=1.8); k.use('clean', (.05, .15, .16), .7).box((0, -d / 2 + 1.50, z1 + 1.21), (6.5, .10, 1.2), no='-y'); k.g = 'r'
    if t == 'tower': tower(k, st)
def tower(k, st):
    """the grain elevator: a low house, a tall tin tower on it, a head house on top, a spout, two round bins at the back"""
    w = d = 14; k.g = 'r'; c = (.40, .40, .36); k.use('tin', c, .5); X = 7.0; zb = 9.0; tw, td, zt = 7.6, 7.0, 19.5
    for s in (-1, 1): k.use('tinR', (.34, .34, .31), .55); k.quad([(s * (X + .3), -X - .3, zb - .1), (s * (X + .3), X + .3, zb - .1), (s * tw / 2, X + .3, zb + 2.6), (s * tw / 2, -X - .3, zb + 2.6)], n=(s, 0, 1), loc=[(-X, 0, s), (X, 0, s), (X, 4, s), (-X, 4, s)])
    k.use('tinR', (.34, .34, .31), .5); [k.quad([(-tw / 2, y0, zb + 2.6), (tw / 2, y0, zb + 2.6), (tw / 2, y1, zb + 2.6), (-tw / 2, y1, zb + 2.6)], n=(0, 0, 1), loc=[(-tw / 2, y0, 7), (tw / 2, y0, 7), (tw / 2, y1, 7), (-tw / 2, y1, 7)]) for y0, y1 in ((-X - .3, -td / 2), (td / 2, X + .3))]; k.use('tin', c, .5)
    for s in (-1, 1): p = [(-X, 0), (X, 0), (tw / 2, 2.62), (-tw / 2, 2.62)]; k.quad([(x, s * X, zb + z) for x, z in p], n=(0, s, 0), loc=[(x, z, 9) for x, z in p])
    def shaft(hw, hd, z0, z1, gh=None):
        for i, (a, b, n) in enumerate((((-hw, -hd), (hw, -hd), (0, -1, 0)), ((hw, -hd), (hw, hd), (1, 0, 0)), ((hw, hd), (-hw, hd), (0, 1, 0)), ((-hw, hd), (-hw, -hd), (-1, 0, 0)))):
            L = math.dist(a, b); P = lambda u, z: (a[0] + (b[0] - a[0]) * u / L, a[1] + (b[1] - a[1]) * u / L, z); R0 = rects(0, L, z0, z1, [gh] if gh and i in (0, 1, 3) else []); [k.use('tin', c, .5).quad([P(u0, q0), P(u1, q0), P(u1, q1), P(u0, q1)], n=n, loc=[(u0 + i * 9, q0, i), (u1 + i * 9, q0, i), (u1 + i * 9, q1, i), (u0 + i * 9, q1, i)]) for u0, u1, q0, q1 in R0]
            if gh and i in (0, 1, 3): g0 = (.3, L - .3, gh[2], gh[3]); k.use('tin', c, .5); [k.quad([P(u0, gh[2]), P(u1, gh[2]), P(u1, gh[3]), P(u0, gh[3])], n=n, loc=[(u0 + i * 9, 0, i), (u1 + i * 9, 0, i), (u1 + i * 9, 3, i), (u0 + i * 9, 3, i)]) for u0, u1 in ((0, .3), (L - .3, L))]; k.use('gom', c, .8).quad([P(g0[0], gh[2]), P(g0[1], gh[2]), P(g0[1], gh[3]), P(g0[0], gh[3])], n=n, loc=[(g0[0], 0, 0), (g0[1], 0, 0), (g0[1], 3, 0), (g0[0], 3, 0)], uvx=[(0, 0), (1, 0), (1, 1), (0, 1)])
    shaft(tw / 2, td / 2, zb + 1.0, zt, (-1, 99, 14.6, 18.6)); hw2, hd2 = 2.5, 3.5; sl = lambda x: zt + (tw / 2 - abs(x)) * .55
    for s in (-1, 1): k.use('tinR', (.33, .33, .30), .5).quad([(s * (tw / 2 + .3), -td / 2 - .3, zt - .16), (s * (tw / 2 + .3), td / 2 + .3, zt - .16), (0, td / 2 + .3, sl(0)), (0, -td / 2 - .3, sl(0))], n=(s, 0, 1), loc=[(-4, 0, s), (4, 0, s), (4, 5, s), (-4, 5, s)]); k.use('tin', c, .5).quad([(-tw / 2, s * td / 2, zt), (tw / 2, s * td / 2, zt), (.01, s * td / 2, sl(0)), (-.01, s * td / 2, sl(0))], n=(0, s, 0), loc=[(0, 0, 0), (tw, 0, 0), (tw / 2, 2, 0), (tw / 2, 2, 0)])
    shaft(1.7, 2.3, zt, 23.0); z2 = 23.0
    for s in (-1, 1): k.use('tinR', (.33, .33, .30), .5).quad([(s * 2.0, -2.6, z2 - .1), (s * 2.0, 2.6, z2 - .1), (0, 2.6, z2 + 1.0), (0, -2.6, z2 + 1.0)], n=(s, 0, 1), loc=[(-3, 0, s), (3, 0, s), (3, 2.3, s), (-3, 2.3, s)]); k.use('tin', c, .5).quad([(-1.7, s * 2.3, z2), (1.7, s * 2.3, z2), (.01, s * 2.3, z2 + .95), (-.01, s * 2.3, z2 + .95)], n=(0, s, 0), loc=[(0, 0, 0), (3.4, 0, 0), (1.7, 1, 0), (1.7, 1, 0)])
    k.push(0, 0, 0)
    for s in (-1, 1): k.push(-0.55 + 0, s * 2.31, 21.0, a=0 if s < 0 else math.pi); window(k, 0 if s < 0 else -1.1, 1.1 if s < 0 else 0, 0, 1.2, 2, 2, (.30, .08, .05), blind=True, y=-.02, trim=.08, deep=.05); k.pop()
    for z in (12.4,): k.push(-.6, -td / 2 - .02, z); window(k, 0, 1.2, 0, 1.3, 2, 2, (.30, .08, .05), blind=True, y=-.02, trim=.08, deep=.05); k.pop()
    k.pop(); k.use('rusty', (.34, .33, .30), .7).tubeP([(tw / 2, -1.0, 17.6), (tw / 2 + .9, -1.0, 16.9), (X - .6, -1.0, 10.9), (X + .9, -1.0, 7.4), (X + 1.0, -1.0, 5.2)], .24, 10); k.use('bareR', (.25, .24, .22), .6); [k.tube((-tw / 2 - .28, s * .24 + 1.0, 9.6), (-tw / 2 - .28, s * .24 + 1.0, zt + .8), .025, 4, caps=False) for s in (-1, 1)]; k.lod = 1; [k.tube((-tw / 2 - .28, .76, z), (-tw / 2 - .28, 1.24, z), .015, 4, caps=False) for z in np.arange(10, zt + .7, .45)]; k.lod = 0
    k.g = 'b'
def building(b, M, size=2048):
    p, st = BP[b], B[b]; k = TK('b_' + b, M, size); k.push(p['x'], -p['z'], 0, a=math.radians(p['a'])); w, d, h = p['w'], p['d'], p['h']; r = k.rng
    for sd in 'lrk': shellwall(k, b, st, sd)
    frontwall(k, b, st); k.g = 'i'; k.use(*st['floor'][:2], .85); X, Y_ = w / 2 - T, d / 2 - T; nx = max(1, int(2 * X / 7)); ys = [-Y_, -Y_ + 1.2, -Y_ + 3.6] + list(np.linspace(-Y_ + 3.6, Y_, max(1, int((2 * Y_ - 3.6) / 7)) + 1))[1:]; dz = [1.0, .62, 0] + [0] * 9   # third number: how much sand has blown in under the door
    for i in range(nx):
        for j in range(len(ys) - 1): x0, x1, y0, y1 = -X + 2 * X * i / nx, -X + 2 * X * (i + 1) / nx, ys[j], ys[j + 1]; P = [(x0, y0, dz[j]), (x1, y0, dz[j]), (x1, y1, dz[j + 1]), (x0, y1, dz[j + 1])]; k.quad([(q[0], q[1], FLOOR) for q in P], n=(0, 0, 1), loc=P)
    fw = S[b]['fw'] / 2 + .1; k.quad([(-fw, -d / 2 + .012, FLOOR - .004), (fw, -d / 2 + .012, FLOOR - .004), (fw, -Y_, FLOOR - .004), (-fw, -Y_, FLOOR - .004)], n=(0, 0, 1), loc=[(-fw, -d / 2, 0), (fw, -d / 2, 0), (fw, -Y_, 0), (-fw, -Y_, 0)]); k.quad([(-fw, -d / 2 + .012, 0), (fw, -d / 2 + .012, 0), (fw, -d / 2 + .012, FLOOR), (-fw, -d / 2 + .012, FLOOR)], n=(0, -1, 0))
    if b in FULL: n0 = len(k.P); put(k, b); clearloot(k, b, n0); extras(k, b, st); debris(k, b); decor(k, b)
    k.g = 'b'; outsides(k, b, st) if b in FULL else None; roof(k, b, st); kd = dict(garage='shade', hardware='shade', store='shade', bank='globe', hotel='globe', diner='globe', clinic='globe', cinema='arm', depot='globe', press='shade').get(b, 'cage'); top = lambda x, y: S[b]['ce'] or zr(b)(x, y) + .02; pw = dict(power=520, feed=900, saw=800, shop=420, mill=620, cinema=420, bank=330, hotel=330, depot=240, clinic=230, diner=190, garage=330).get(b, 260)
    for x, y, z in S[b]['lamps']: lamp(k, x, y, z, min(top(x, y), z + 3.5) if kd != 'arm' else z + .3, kd, pw=pw)
    k.pop(); return k
FULL = set(Y.IDS)
def outsides(k, b, st):
    """what outside walls collect: bills pasted up, boards over a hole, an iron stair on the hotel's back"""
    p = BP[b]; r = np.random.default_rng(sum(map(ord, b)) + 9); k.g = 'b'
    for sd, u, z, n, w in dict(hardware=[('r', -2.6, 1.2, 'poster3', .6), ('r', -1.9, 1.15, 'poster1', .6)], bank=[('l', -5.6, 1.3, 'news', .5)], store=[('r', -6.6, 1.2, 'poster2', .6)], garage=[('r', -5.6, 1.3, 'poster0', .6), ('r', -4.9, 1.25, 'poster3', .6)], press=[('l', -5.6, 1.2, 'news', .55), ('l', -5.0, 1.25, 'news', .55), ('r', -5.6, 1.2, 'poster1', .6)], cinema=[('r', -8.6, 1.2, 'poster0', .8), ('r', -7.6, 1.2, 'poster1', .8), ('r', -6.6, 1.2, 'poster2', .8)], depot=[('l', -3.4, 1.3, 'poster2', .6), ('r', 2.4, 1.3, 'poster3', .6)], mill=[('l', -4.4, 1.3, 'poster0', .6)], feed=[('l', -7.4, 1.4, 'poster3', .6)], water=[('l', 0, 1.3, 'news', .5)]).get(b, []):
        x = dict(l=p['d'] / 2 - u, r=u + p['d'] / 2, k=p['w'] / 2 - u)[sd]; h = w / SG[n][4]; t = r.normal(0, .035); c_, s_ = math.cos(t), math.sin(t)
        with side(k, b, sd): k.pic(n, [(x + c_ * a - s_ * c, -.014, z + h / 2 + s_ * a + c_ * c) for a, c in ((-w / 2, -h / 2), (w / 2, -h / 2), (w / 2, h / 2), (-w / 2, h / 2))], n=(0, -1, 0), q=1.7)
    if st['side'][0] in ('clap', 'clapw', 'barn', 'tin'):
        for sd in 'lrk':
            L = p['w'] if sd == 'k' else p['d']; H = [hole(q, sd, p['w'], p['d']) for q in W[b].get(sd, [])]
            for _ in range(2):
                x, z = r.uniform(1.4, L - 1.4), r.uniform(.6, 3.6)
                if any(h[0] - 1.0 < x < h[1] + 1.0 and h[2] - .6 < z < h[3] + .6 for h in H) or (sd == 'k' and z < 2.6): continue
                with side(k, b, sd): [k.use('wood', tuple(v * r.uniform(.8, 1.15) for v in (.36, .28, .19)), .9).box((x + r.normal(0, .06), -.03, z + j * .2), (r.uniform(.9, 1.5), .03, .17), rot=(0, r.normal(0, .035), 0), no='+y') for j in range(r.integers(2, 4))]
    if b == 'hotel':
        with side(k, b, 'k') as L:
            I = (.10, .085, .075); x0 = L * .62
            for zz in (4.55, 7.35):
                k.use('rusty', I, .8).box((x0, -.62, zz), (4.6, 1.1, .05)); [k.box((x0 + s * 2.25, -.62, zz + e), (.03, 1.1, .03)) for s in (-1, 1) for e in (.5, .95)]; [k.box((x0, -1.15, zz + e), (4.6, .03, .03)) for e in (.5, .95)]; [k.box((x0 - 2.25 + i * .75, -1.15, zz + .48), (.03, .03, .95), no='-z') for i in range(7)]; [k.box((x0 + s * 2.0, -.55, zz - .32), (.05, 1.1, .05), rot=(-.55, 0, 0)) for s in (-1, 1)]
            for z0, z1, s in ((4.6, 7.35, 1), (2.5, 4.55, -1)):
                a_, b_ = Vector((x0 - s * 1.7, -.75, z0)), Vector((x0 + s * .9, -.75, z1)); [k.use('rusty', I, .8).box((a_ + b_) / 2 + Vector((0, e * .3, 0)), ((b_ - a_).length, .04, .14), rot=(0, -math.atan2(b_.z - a_.z, b_.x - a_.x) if s > 0 else math.pi - math.atan2(b_.z - a_.z, b_.x - a_.x), 0)) for e in (-1, 1)]; n = 9; [k.box(a_.lerp(b_, (i + .5) / n), (.22, .58, .025)) for i in range(n)]
def ceilfan(k, x, y, top, r):
    k.push(x, y, 0, a=r.uniform(0, 3)); k.use('brass', (.36, .26, .12), .9).tube((0, 0, top - .55), (0, 0, top), .02, 6).lathe([(.02, top - .74), (.13, top - .70), (.15, top - .62), (.10, top - .55), (.02, top - .54)], 10); k.use('oak', DOAK, .9); [k.box((math.cos(a) * .62, math.sin(a) * .62, top - .645), (.86, .15, .014), rot=(.18, 0, a)) for a in (0, math.pi / 2, math.pi, math.pi * 1.5)]; k.pop()
def decor(k, b):
    k.g = 'i'; [ceilfan(k, x, y, S[b]['ce'], np.random.default_rng(int(x * 7 + 50))) for x, y in dict(hotel=[(1.6, -3.6), (-3.0, 1.4)], diner=[(-1.2, -1.6), (4.6, -.6)], store=[(-3.0, -5.6)], bank=[(0, -.8)], press=[(0, -.6)], depot=[(-2.4, -2.0), (2.4, 2.0)], clinic=[(-1.6, .6)]).get(b, [])]
    k.g = 'i'; r = np.random.default_rng(sum(map(ord, b)) + 5); k.lod = 0
    for sd, u, z, n, w in dict(garage=[('r', -.6, 1.5, 'map', 1.3), ('l', -2.6, 2.9, 'clock', .6), ('k', 2.6, 2.0, 'calendar', .5)], bank=[('l', .4, 1.75, 'map', 1.7), ('k', 1.4, 3.3, 'clock', .7), ('r', -.9, 1.7, 'poster2', .8)], hotel=[('l', -.8, 1.6, 'poster2', .85), ('r', -5.6, 1.6, 'map', 1.3), ('k', .2, 1.75, 'poster1', .7), ('f', -5.6, 1.5, 'poster0', .7)], store=[('k', .0, 2.45, 'clock', .6), ('f', 3.5, 1.6, 'calendar', .5)], power=[('k', 6.0, 3.4, 'clock', .7), ('r', -2.4, 2.0, 'nosmoke', 1.2)], feed=[('r', -4.2, 1.5, 'calendar', .5)], diner=[('l', .3, 1.6, 'poster3', .7), ('r', 1.6, 1.7, 'poster0', .6), ('k', 6.9, 1.75, 'clock', .45)], clinic=[('l', .6, 1.6, 'map', 1.0)], cinema=[('l', -6.0, 1.5, 'poster3', .8), ('r', -9.2, 1.5, 'poster2', .8)], press=[('r', 2.2, 1.5, 'news', .8), ('r', 3.2, 1.5, 'news', .8), ('f', -4.6, 1.5, 'map', 1.0)], shop=[('k', 3.0, 3.0, 'clock', .7), ('l', -2.2, 1.7, 'nosmoke', 1.2)], mill=[('r', -5.2, 1.6, 'calendar', .5), ('k', 3.6, 1.6, 'nosmoke', 1.1)], depot=[('f', -9.0, 1.6, 'poster2', .7), ('f', 9.4, 1.6, 'map', 1.2), ('k', 1.4, 1.8, 'poster0', .7), ('k', -1.4, 1.8, 'poster1', .7)], saw=[('f', -8.9, 1.5, 'calendar', .5)], water=[('l', 0, 2.0, 'map', 1.2), ('r', .9, 2.3, 'nosmoke', 1.1)]).get(b, []): wallpic(k, b, sd, u, z, n, w, frame=None if n in ('clock', 'calendar', 'nosmoke', 'eyes') else (.16, .085, .04))
    for sd, u, n in dict(garage=[('f', -7.0, 2)], hotel=[('r', .1, 4)], diner=[('r', -.6, 3)], clinic=[('l', -.5, 3)], press=[('f', 4.7, 3)], shop=[('f', 6.8, 4)], power=[('l', -7.2, 4)], depot=[('k', -12.4, 3)], bank=[('k', -2.8, 3)], mill=[('f', 5.4, 3)], water=[('f', 5.4, 3)]).get(b, []): hooks(k, b, sd, u, r, n)
    for x, y, z, sx, sy, w in dict(feed=[(0, -2.5, 8.5, 10, 9, 900)], saw=[(0, 0, 6.4, 14, 10, 500)], mill=[(0, 0, 5.6, 9, 9, 380)], cinema=[(0, 1, 6.2, 11, 10, 420), (0, -7.4, 5.8, 11, 3, 160)], garage=[(0, 0, 4.7, 11, 9, 220)], depot=[(0, 0, 3.9, 22, 6, 260)]).get(b, []): soft(k, x, y, z, sx, sy, w)
def debris(k, b):
    """what lies about after some years: sheets of paper, plaster off the walls, leaves, a fallen box"""
    p = BP[b]; X, Y_ = p['w'] / 2 - T, p['d'] / 2 - T; r = np.random.default_rng(len(b) * 77 + int(p['w'])); T_ = [(q[1], q[2], math.radians(q[3]), q[4] / 2 + .12, q[5] / 2 + .12) for q in S[b]['things'] if q[0] not in ('carlift',)] + [(l[1], l[2], math.radians(l[4]), .5, .4) for l in S[b]['loot']]
    def free(x, y): return all(not (abs(math.cos(a) * (x - u) + math.sin(a) * (y - v)) < hw and abs(-math.sin(a) * (x - u) + math.cos(a) * (y - v)) < hd) for u, v, a, hw, hd in T_)
    def spot(edge):
        for _ in range(40):
            x, y = (r.uniform(-X, X), r.uniform(-Y_, Y_)) if not edge else [(r.uniform(-X, X), Y_ - r.random() ** 2 * .7 - .06), (X - r.random() ** 2 * .7 - .06, r.uniform(-Y_, Y_)), (-X + r.random() ** 2 * .7 + .06, r.uniform(-Y_, Y_)), (r.uniform(-X, X), -Y_ + r.random() ** 2 * .6 + .06)][r.integers(4)]
            if free(x, y): return x, y
        return None
    k.lod = 1; paper = dict(press=26, depot=14, bank=16, clinic=8, hotel=9, store=8, hardware=6, garage=4, cinema=12, diner=5).get(b, 3)
    for i in range(paper):
        q = spot(False)
        if not q: continue
        a = r.uniform(0, 6.3); s_ = r.uniform(.8, 1.15); hw, hd = (.21, .28) if b in ('press', 'depot') and r.random() < .5 else (.10, .14); z = [FLOOR + .006 + r.random() * .02 for _ in range(4)]; c = [(q[0] + (math.cos(a) * u - math.sin(a) * v) * s_, q[1] + (math.sin(a) * u + math.cos(a) * v) * s_, zz) for (u, v), zz in zip(((-hw, -hd), (hw, -hd), (hw, hd), (-hw, hd)), z)]; k.pic('news', c, n=(0, 0, 1), q=1.4, m='clean_') if hw > .15 else k.use('porc', (.6, .58, .5), 1).quad(c, n=(0, 0, 1))
    k.use('plas', (.50, .46, .38), .8)
    for i in range(0 if b in ('feed', 'saw', 'mill', 'shop') else 34): q = spot(True); q and k.box((q[0], q[1], FLOOR + .012), (r.uniform(.03, .16), r.uniform(.03, .12), r.uniform(.02, .05)), rot=(r.normal(0, .2), r.normal(0, .2), r.uniform(0, 3)), no='-z')
    k.use('cloth', (.34, .22, .09), .9)
    for i in range(22): x, y = r.normal(0, 1.8), -Y_ + abs(r.normal(0, 1.3)) + .1; abs(x) < X and free(x, y) and k.box((x, y, FLOOR + .01), (.09, .06, .008), rot=(r.normal(0, .3), r.normal(0, .3), r.uniform(0, 3)), no='-z')
    k.lod = 0
def extras(k, b, st):
    """things that hang or belong to a wall, too small to be in anybody's way"""
    p = BP[b]; w, d = p['w'], p['d']; X, Y_ = w / 2 - T, d / 2 - T; r = k.rng; k.lod = 0
    if b == 'store': k.front_pic('fresh', 5.0, 2.9, 1.6, y=Y_ - .03); k.front_pic('calendar', 6.0, 1.6, .5, .66, y=Y_ - .02, m='clean_')
    if b == 'garage': k.front_pic('nosmoke', 5.2, 2.6, 1.1, y=Y_ - .02); k.front_pic('calendar', 3.4, 1.5, .5, .66, y=Y_ - .02, m='clean_')
    if b == 'hotel': k.use('cloth', (.3, .1, .1), .9).pic('rug', [(-6.6, -4.2, FLOOR + .012), (-2.9, -4.2, FLOOR + .012), (-2.9, -1.3, FLOOR + .012), (-6.6, -1.3, FLOOR + .012)], n=(0, 0, 1), q=1.5, m='clean_'); k.front_pic('tickets', 0, 0, .01, .01, y=9) if False else None
    if b == 'press': k.front_pic('nosmoke', 2.4, 2.9, 1.1, y=Y_ - .02)
    if b == 'power':
        k.use('paint', (.26, .30, .29), .7); [k.tubeP([(x, -6.5, 5.9), (x, 7.6, 5.9), (x, 8.2, 5.5), (x, 8.2, 3.1)], .16, 10) for x in (-5.8, 5.8)]; k.use('rusty', (.33, .27, .22), .7).tubeP([(-7.54, 6.6, 0), (-7.54, 6.6, 5.2), (-6.8, 6.6, 5.6), (6.4, 6.6, 5.6)], .11, 8); k.use('brass', (.45, .24, .10), .7); [k.tubeP([(s * 3.9, 3.6, 2.6), (s * 3.9, 4.6, 4.6), (s * 3.0, 7.6, 4.8), (s * 2.0, 8.2, 3.2)], .05, 6) for s in (-1, 1)]; k.front_pic('danger', -7.68, 2.6, .01, .01, y=9) if False else None
    if b == 'water': k.use('paint', (.30, .32, .30), .7); k.tubeP([(-4.7, 2.15, 4.35), (-4.7, 4.9, 4.35), (2.6, 4.9, 4.35), (2.6, 3.4, 4.0)], .16, 10); k.tubeP([(-1.2, 2.55, 4.35), (-1.2, 4.9, 4.35)], .16, 10); k.use('rusty', (.3, .27, .23), .7).tubeP([(6.56, -5.2, 0), (6.56, -5.2, 3.6), (6.56, 5.2, 3.6)], .08, 7)
    if b == 'shop': k.use('paint', (.40, .30, .05), .8).beam((0, -6.8, 5.7), (0, 6.8, 5.7), .34, .2, .03); k.use('paint', BLU).box((0, 2.8, 5.35), (.5, .6, .36)); k.use('bareR', (.2, .2, .2)); [k.tube((s * .05, 2.8, 5.2), (s * .05, 2.8, 2.2), .014, 4, caps=False) for s in (-1, 1)]; k.use('paint', (.40, .30, .05)).box((0, 2.8, 2.1), (.26, .16, .26)); k.use('bareR', (.22, .22, .22)).tubeP([(0, 2.8, 2.0), (0, 2.8, 1.86), (.10, 2.8, 1.76), (.05, 2.8, 1.66), (-.06, 2.8, 1.68)], .03, 6)
    if b == 'mill':
        k.use('tinI', (.42, .42, .38), .7); [k.tubeP(P, .20, 10) for P in ([(-1.2, 5.4, 5.9), (.6, 5.0, 5.4), (2.9, 3.6, 5.0)], [(-1.8, 5.2, 5.9), (-3.4, 3.8, 4.6), (-5.2, 2.0, 2.4)])]; k.use('wood', (.36, .27, .17), .7); [k.box((-6.55, -5.2 + i * .0, z), (.06, 2.0, .2)) for i, z in enumerate((1.2, 1.7))]
    if b == 'saw':
        L_ = [k.use('bareR', (.36, .34, .32)).disc((x, Y_ - .05, z), (0, -1, 0), q, q * .1, 20) for x, z, q in ((-1.4, 2.6, .5), (-.6, 1.9, .34), (-9.0, 2.2, .42))]
    if b == 'depot': k.use('oak', (.2, .1, .05), .9).box((7.32, 3.0, 0), (.01, .01, .01)); k.front_pic('baggage', 8.6, 2.6, 1.7, y=Y_ - .02); k.front_pic('office', -10.6, 2.6, 1.0, y=Y_ - .02)
    if b == 'feed': k.front_pic('hay', 1.0, 2.6, 2.5, y=Y_ - .02)
    if b == 'clinic': k.front_pic('calendar', -1.9, 1.5, .5, .66, y=Y_ - .02, m='clean_')
