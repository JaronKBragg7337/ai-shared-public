from nat import *
def build(C):
    """a row of natural pieces to look at, not a world"""
    C.name = 'kit'; C.target = .2; rng = R_(5)
    mesh('g', [(-300, -300, 0), (300, -300, 0), (300, 300, 0), (-300, 300, 0)], [(0, 1, 2, 3)], flat('g', (.16, .15, .13), .8), 'GROUND'); sun(215, 45, 3.5, (1, .95, .87), 1.0); world(lambda g, d, D: g.vm('SCALE', g.mix(g.mr(g.sep(d)[2], -.1, .6), (.75, .8, .85), (.35, .5, .8)), scale=.8))
    lf = m_leaf('fern', (.045, .11, .018), (.12, .19, .035), .45, .3, 0, 0, .3); st = m_plain('stem', (.06, .05, .025), (.14, .11, .05)); bl = m_leaf('big', (.03, .09, .022), (.07, .16, .035), .3, .25, 9, .3); br = m_bark('bark'); pl = m_leaf('palm', (.04, .10, .02), (.10, .17, .035), .35, .25, 0, .1); lt = m_litter('lit', [(.10, .05, .02), (.16, .09, .04), (.07, .04, .02), (.20, .13, .06), (.05, .035, .02), (.13, .10, .05)])
    w = arg('kit', 1)
    if w == 1:
        fern(rng, 13, 1.1).obj('f1', [lf, st]).location = (-5, 0, 0); fern(rng, 9, .8, 1).obj('f2', [lf, st]).location = (-3, .5, 0); bigleaf(rng).obj('b1', [bl, st]).location = (-1.4, 0, 0); bigleaf(rng, 12, 1.6, .7, .2, 'lance', .7).obj('b2', [bl, st]).location = (.6, .5, 0); palm(rng).obj('p1', [pl, st, br]).location = (3.6, 1.2, 0)
        shrub(rng, 1.8).obj('s1', [bl, st]).location = (6, 0, 0); tuft(rng).obj('t1', [pl]).location = (-2.2, -2, 0); litterpatch(rng).obj('l1', [lt, st]).location = (0, -2.4, 0); litterpatch(rng, 260, 1.4).obj('l2', [lt, st]).location = (1.4, -2.6, 0); cluster(rng).obj('c1', [bl, st]).location = (3, -2, .6); treefern(rng, 3.2).obj('tf', [lf, st, br]).location = (-7.5, 4, 0)
    if w == 2:
        (V, F, U), ends, top = trunk(rng, .95, 26); mesh('tr', V, F, br, 'FAR', True, uv=U).location = (0, 6, 0); b = MB()
        for a, e in ends: b.add(*groot(rng, (math.cos(a) * (e - .5), 6 + math.sin(a) * (e - .5), .12), a, rng.uniform(4, 8), .17))
        b.obj('roots', [br]); rk = m_rock('rock', moss=(.035, .06, .012), mossy=.4, wet=.3); r2 = m_rock('rock2', layers=.7, dust=(.4, .33, .25)); rockobj('r1', rng, rk, sq=(1.2, .9, .8)).location = (-5, 0, .3); rockobj('r2', rng, r2, sq=(1.2, .9, .9), layered=.05).location = (5, 0, .4); rockobj('r3', rng, r2, sq=(.4, .3, .3)).location = (3, -1, .1)
    if w == 3:
        nd = m_leaf('needle', (.012, .035, .014), (.03, .065, .022), .5, .1, 0, 0, 0); sn = flat('snow', (.85, .87, .9), .6); b, P, E, S = firpoints(rng, 14, 3.0); b.obj('ft', [lf, br]).location = (0, 6, 0); kit = [spray(rng).obj('sp%d' % i, [nd, br, sn]) for i in range(4)] + [spray(rng, snow=.05).obj('ss%d' % i, [nd, br, sn]) for i in range(3)]; o = scatter('fir', kit, P, E, S * 1.0, None, 'FAR'); o.location = (0, 6, 0); spray(rng).obj('one', [nd, br, sn]).location = (-3, -2, 1); spray(rng, snow=.05).obj('two', [nd, br, sn]).location = (2.4, -2, 1)
