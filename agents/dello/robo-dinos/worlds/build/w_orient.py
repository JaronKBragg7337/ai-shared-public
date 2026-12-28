from wl import *
def build(C):
    """coloured pillars to prove left and right: red +X, green +Y, blue -Y, yellow -X; white strip on the ground pointing +Y"""
    C.name = 'orient'; C.target = .2; mesh('g', [(-300, -300, 0), (300, -300, 0), (300, 300, 0), (-300, 300, 0)], [(0, 1, 2, 3)], flat('g', (.2, .2, .2)), 'GROUND')
    for n, p, c in (('red+X', (40, 0), (1, 0, 0)), ('green+Y', (0, 40), (0, 1, 0)), ('blue-Y', (0, -40), (0, 0, 1)), ('yellow-X', (-40, 0), (1, 1, 0))): B(n).mat(glow(n, c, 1)).box((p[0], p[1], 8), (5, 5, 16)).out('FAR')
    B('s').mat(glow('w', (1, 1, 1), 1)).box((0, 10, .01), (1, 10, .02)).out('GROUND'); B('s2').mat(glow('w2', (1, 0, 1), 1)).box((10, 0, .01), (10, 1, .02)).out('GROUND')
    B('n').mat(glow('cy', (0, 1, 1), 1)).box((-18, 18, 2), (2, 2, 4)).out('NEAR'); sun(90, 45, 3); world(lambda g, d, D: g.com(.1, .1, .1))
