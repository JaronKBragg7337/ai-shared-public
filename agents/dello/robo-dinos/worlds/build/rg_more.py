# what years leave behind: sand blown against walls, planks, plates, hoses and scrap lying flat (the flat things live only in the ground picture)
from rg_k import *
from rg_layout import *
def drifts(k):
    """low sand against the windy sides (west and south) of heavy things. Same surface as the ground, so the edge can't be seen"""
    r = R_(91); k.mat(bpy.data.materials['dirt'], q=.75); H = HALL
    def strip(p, q, n, hmax=.42, wmax=1.7):
        p, q, n = [np.array(v, float) for v in (p, q, n)]; L = np.linalg.norm(q - p); m = max(4, int(L / .85)); u = np.linspace(0, 1, m + 1); sd = r.uniform(0, 90); f = .5 + .5 * np.clip(fbm(np.stack([u * L + sd, u * 0, u * 0], 1), .35, 3) * 2.4, -1, 1); e = np.minimum(1, np.minimum(u, 1 - u) * L / 1.3) ** .8; h = hmax * (.18 + .82 * f) * e; w = wmax * (.45 + .55 * f) * (.55 + .45 * e); t = np.array([0, .22, .5, .78, 1.0]); V = np.zeros((m + 1, 5, 3)); V[..., :2] = (p[None] + (q - p)[None] * u[:, None])[:, None] + n[None, None] * (t[None] * w[:, None])[..., None]; V[..., 2] = h[:, None] * (1 - t[None]) ** 1.7 - .035 * t[None] - .012; k.patch(V, np.stack(np.broadcast_arrays((u * L)[:, None], (t * wmax)[None]), -1), n=(0, 0, 1), smooth=True, loc=V * 0)
    def around(x, y, a, hw, hd, keep, **kw):
        c = corners(x, y, a, hw, hd)
        for i in range(4):
            p, q = np.array(c[i]), np.array(c[(i + 1) % 4]); n = (p + q) / 2 - np.array([x, y]); n /= np.linalg.norm(n); windy = n @ np.array([-.75, -.66])
            if windy > .25 and r.random() < keep: a0, a1 = sorted(r.uniform(0, 1, 2)) if r.random() < .3 else (0, 1); a0, a1 = (a0, a1) if a1 - a0 > .3 else (0, 1); strip(p + (q - p) * a0, p + (q - p) * a1, n, **kw)
    for x, y, l, a, L, c, n in CONT:
        if l == 0: around(x, y, R(a), L / 2 - .02, CW / 2 - .03, .85)
    for x, y, a, n, lv in BLK: around(x, y, R(a), n * .9, .43, .8, hmax=.34, wmax=1.2)
    x, y, a = PLAT; around(x, y, R(a), 4.45, 2.95, .9); x, y, a = CABIN; around(x, y, R(a), 2.9, 1.1, .5, hmax=.2, wmax=.9)
    strip((H['x0'] - .16, H['y1']), (H['x0'] - .16, H['y0'] + 1), (-1, 0), .55, 2.1); strip((H['x0'] - .3, H['y1'] + .16), (H['x1'], H['y1'] + .16), (0, 1), .25, 1.2)
    for x, y, a in WRECKS: around(x, y, R(a), 3.0, .85, 1, hmax=.55, wmax=1.6)
def litter(M):
    k = K('litter'); r = R_(77); WD = (.30, .215, .13)
    def plank(x, y): k.push(x, y, 0, a=r.uniform(0, 6.3)); L = r.uniform(.8, 3.2); s = r.uniform(.55, 1.15); k.mat(M['wood'], tuple(v * s for v in WD)).box((0, 0, .02), (L, r.uniform(.12, .24), .035), rot=(0, r.normal(0, .006), 0)); k.pop()
    def plate(x, y): k.push(x, y, 0, a=r.uniform(0, 6.3)); c = [(.20, .19, .175), (.10, .14, .17), (.26, .10, .05), (.19, .21, .19)][r.integers(4)]; k.mat(M['ribC'] if r.random() < .5 else M['rusty'], c).box((0, 0, .025), (r.uniform(.9, 2.4), r.uniform(.5, 1.15), .02), rot=(r.normal(0, .02), r.normal(0, .015), 0)); k.pop()
    def scrap(x, y):
        for i in range(r.integers(3, 9)): k.push(x + r.normal(0, .7), y + r.normal(0, .7), 0, a=r.uniform(0, 6.3)); k.mat([M['rusty'], M['wood'], M['rubber'], M['paint']][r.integers(4)], [(.16, .10, .06), WD, (.03, .03, .03), (.22, .05, .03)][r.integers(4)]).box((0, 0, .03), (r.uniform(.1, .5), r.uniform(.05, .22), .05)); k.pop()
    def hose(x, y, a, L, c, rad=.028, wob=.22): P, D = wander((x, y, rad), (math.cos(a), math.sin(a), 0), L, int(L / .28), wob, r); P[:, 2] = rad; k.stack = []; k.T = I4; k.mat(M['rubber'], c).tubeP(P, rad, 6)
    def coil(x, y, c, rad=.028): t = np.linspace(0, 5.3 * math.tau, 110); q = .55 + .06 * np.sin(t * 1.7 + x) + .008 * t; k.stack = []; k.T = I4; k.mat(M['rubber'], c).tubeP(np.stack([x + np.cos(t) * q, y + np.sin(t) * q, .03 + t * .0006], 1), rad, 5)
    near = [(PLAT[0] + 5, PLAT[1] + 3.6, 3), (-13, -40.5, 2), (12, -36, 4), (24, -35, 3), (-31, -49, 3), (18.5, 37, 2), (17.6, 48, 2), (-3.5, 46, 2), (-29, 46.5, 3), (-37, 55, 3), (28, 43, 2), (31.5, 31.5, 3), (-52, 33.5, 2), (-59, 8, 2), (-46, -27, 2), (12, -58.6, 2), (44, 23.6, 2), (57, 24, 2), (-39, 3.2, 2), (21, 26, 2)]
    for x, y, n in near:
        for _ in range(n): u = r.random(); (plank if u < .52 else plate if u < .74 else scrap)(x + r.normal(0, 2.0), y + r.normal(0, 1.6))
    for i in range(16): a = r.uniform(0, 6.3); d = r.uniform(34, 92); (plank if i % 3 else plate)(math.sin(a) * d, math.cos(a) * d)
    for x, y in ((57, -17), (60, 2), (66, -10), (72, 8), (76, -4), (81, -14), (69, -20)): [scrap(x + r.normal(0, 1.5), y + r.normal(0, 1.5)) for _ in range(2)]
    hose(-12, 21, -1.2, 13, (.04, .07, .16)); hose(5.0, 29, -1.9, 17, (.30, .10, .03), .022); hose(12.3, 27, -.9, 12, (.03, .03, .032)); hose(20.6, 33, -1.8, 15, (.03, .03, .032), .035, .12); coil(-10.6, 21.4, (.04, .07, .16)); coil(12.8, 24.4, (.30, .10, .03), .022); coil(27.5, -5, (.03, .03, .032))
    return k
