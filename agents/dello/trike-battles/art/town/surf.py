# the town's surfaces. Every one reads: loc = where on its own wall, floor or board (metres), col = its colour, world place for weather. Old, sun-bleached, dusty at the foot.
from k import *
import json
SG = json.load(open(EXR + '/signs.json')); WOODG = (.30, .262, .215); WOODD = (.115, .088, .064)
def wn(g, a, b, out=0, z=0): n = g.n('ShaderNodeTexWhiteNoise', noise_dimensions='3D'); g.put(n.inputs[0], g.com(a, b, z)); return n.outputs[out]
def L3(g): return g.sep(g.attr('loc', 'Vector'))
def scl(g, c, k): return g.vm('SCALE', c, scale=k)
def foot(g, c, fn, lo=-.1, hi=.55, amt=.72):   # dust and splashed mud at the bottom of outside walls
    z = g.sep(g.pos())[2]; k = g.mul(g.mr(g.sub(z, g.mul(fn, .75)), lo, hi, 1, 0), amt); return g.mix(k, c, scl(g, DUSTC, g.add(.62, g.mul(fn, .6)))), k
def inkmask(g, png):
    im = bpy.data.images.load(png, check_existing=True); im.colorspace_settings.name = 'Non-Color'; t = g.n('ShaderNodeTexImage', image=im, extension='CLIP'); g.put(t.inputs[0], g.n('ShaderNodeUVMap', uv_map='UV').outputs[0]); return g.sep(t.outputs[0])[0]
def m_brick(name, ghost=None, paint=None, worn=.5, soot=.4, inside=0, ink=(.62, .57, .47)):
    def f(g):
        P = g.pos(); u, v, w = L3(g); c0 = g.attr('col', 'Color'); wb = g.mul(g.sub(g.noise(P, 3, 2), .5), .02); rv = g.m('DIVIDE', g.add(v, wb), .08); row = g.m('FLOOR', rv); fv = g.m('FRACT', rv); ru = g.add(g.m('DIVIDE', u, .23), g.mul(g.m('MODULO', g.m('ABSOLUTE', row), 2), .5)); bi = g.m('FLOOR', ru); fu = g.m('FRACT', ru); e = lambda q, a, b: g.mr(g.m('MINIMUM', q, g.sub(1, q)), a, b, 1, 0); mo = g.m('MAXIMUM', e(fu, .02, .06), e(fv, .06, .16)); t1 = wn(g, bi, row); t2 = wn(g, bi, row, z=3)
        big = g.noise(P, .33, 5, .62); md = g.noise(P, 2.1, 6, .68); fn = g.noise(P, 17, 4, .7); st = g.noise(g.map(P, scale=(2.6, 2.6, .16)), 1.2, 6, .68)
        c = scl(g, c0, g.add(.55, g.add(g.mul(t1, .48), g.mul(fn, .40)))); c = g.mix(g.mul(g.m('GREATER_THAN', t2, .87), .62), c, scl(g, c0, .34)); c = g.mix(g.mul(g.m('LESS_THAN', t2, .10), .45), c, (.42, .30, .21)); sp = g.mul(g.mr(g.add(g.mul(md, .7), g.mul(t1, .3)), .60, .66), .75); c = g.mix(sp, c, g.vm('ADD', scl(g, c0, .75), (.07, .05, .035)))
        c = g.mix(g.mul(mo, .85), c, scl(g, (.36, .315, .255), g.add(.6, g.mul(fn, .6)))); h = g.add(g.mul(mo, -1), g.add(g.mul(t1, .25), g.mul(sp, -.8)))
        if paint: pk = g.mul(g.mr(g.add(g.add(g.mul(md, .55), g.mul(fn, .16)), g.add(g.mul(t1, .14), g.mul(big, .25))), .62 - .16 * worn, .68 - .16 * worn, 1, 0), g.sub(1, g.mul(mo, .25))); c = g.mix(g.mul(pk, .93), c, scl(g, paint, g.add(.66, g.add(g.mul(md, .35), g.mul(fn, .2)))))
        if ghost: k = g.mul(inkmask(g, ghost), g.mr(g.add(g.add(g.mul(md, .5), g.mul(fn, .22)), g.mul(t1, .28)), .50, .74, 1, 0)); c = g.mix(g.mul(k, .78), c, ink)
        c = g.mix(g.mul(g.mr(st, .50, .74), soot), c, scl(g, c0, .22)); c = g.mix(g.mul(g.mr(big, .52, .70), .30), c, (.40, .33, .26))
        if not inside: c, k = foot(g, c, md)
        return g.bsdf(col=c, rough=.9, spec=.25, normal=g.bump(h, .012, .9))
    return mat(name, f)
def m_clap(name, worn=.5, step=.17, ghost=None, ink=(.60, .55, .46)):
    """boards one over the other, paint coming off in flakes"""
    def f(g):
        P = g.pos(); u, v, w = L3(g); c0 = g.attr('col', 'Color'); rv = g.m('DIVIDE', v, step); row = g.m('FLOOR', rv); fv = g.m('FRACT', rv); t0 = wn(g, row, w); ln = g.add(3.2, g.mul(t0, 1.4)); ru = g.add(g.m('DIVIDE', u, ln), g.mul(t0, 7.3)); bi = g.m('FLOOR', ru); fu = g.m('FRACT', ru); t1 = wn(g, bi, row, z=1); t2 = wn(g, bi, row, z=5); jn = g.mr(g.mul(g.m('MINIMUM', fu, g.sub(1, fu)), ln), .004, .016, 1, 0)
        q = g.com(u, g.add(v, g.mul(t1, 3)), w); gr = g.noise(g.map(q, scale=(1.1, 26, 1)), 1.7, 5, .68); md = g.noise(P, 1.7, 6, .70); fn = g.noise(g.map(q, scale=(5, 14, 5)), 1.5, 5, .74); big = g.noise(P, .30, 4, .6); st = g.noise(g.map(P, scale=(3, 3, .2)), 1.2, 6, .68); z = g.sep(P)[2]
        raw = g.mix(gr, WOODD, WOODG); raw = scl(g, raw, g.add(.75, g.mul(t1, .5))); pt = scl(g, c0, g.add(.72, g.add(g.mul(t1, .16), g.mul(md, .26)))); pt = g.mix(.14, pt, (.50, .46, .40)); lo = g.add(g.mr(z, .2, 1.5, .09, 0), g.mul(g.sub(t2, .5), .20)); pk = g.add(g.add(g.mul(md, .40), g.mul(fn, .38)), g.add(g.mul(big, .22), lo)); pe = g.mr(pk, .62 - .16 * worn, .655 - .16 * worn); c = g.mix(pe, pt, raw); c = g.mix(g.mul(g.mul(g.mr(pk, .58 - .16 * worn, .62 - .16 * worn), g.sub(1, pe)), .35), c, scl(g, c0, .45))
        if ghost: k = g.mul(inkmask(g, ghost), g.mr(g.add(g.mul(md, .5), g.mul(fn, .5)), .50, .70, 1, 0)); c = g.mix(g.mul(k, .78), c, ink)
        sh = g.mr(fv, .80, .97); lip = g.mr(fv, .0, .05, 1, 0); c = scl(g, c, g.sub(1, g.add(g.mul(sh, .52), g.mul(lip, .16)))); c = g.mix(g.mul(jn, .8), c, (.03, .022, .016)); c = g.mix(g.mul(g.mr(st, .54, .74), .38), c, scl(g, WOODD, .8)); c, k = foot(g, c, md)
        return g.bsdf(col=c, rough=.82, spec=.3, normal=g.bump(g.add(g.mul(g.sub(1, fv), 1.0), g.add(g.mul(gr, .12), g.mul(pe, -.12))), .02, .8))
    return mat(name, f)
def m_barn(name, worn=.6, wd=.21, ghost=None, ink=(.62, .57, .47), inside=0):
    """upright boards with gaps and faded paint"""
    def f(g):
        P = g.pos(); u, v, w = L3(g); c0 = g.attr('col', 'Color'); ru = g.m('DIVIDE', u, wd); bi = g.m('FLOOR', ru); fu = g.m('FRACT', ru); t1 = wn(g, bi, w); t2 = wn(g, bi, w, z=5); gap = g.mr(g.mul(g.m('MINIMUM', fu, g.sub(1, fu)), wd), .005, .014, 1, 0); q = g.com(g.add(u, g.mul(t1, 9)), v, w); gr = g.noise(g.map(q, scale=(24, 1.0, 1)), 1.7, 5, .68); md = g.noise(P, 1.5, 6, .7); fn = g.noise(g.map(q, scale=(13, 3.2, 1)), 1.6, 5, .74); big = g.noise(P, .3, 4, .6); z = g.sep(P)[2]
        raw = scl(g, g.mix(gr, WOODD, WOODG), g.add(.70, g.mul(t1, .6)));
        if inside: c = g.mix(g.mul(t2, .35), scl(g, raw, .95), (.25, .17, .10)); c = g.mix(g.mul(g.mr(md, .52, .7), .4), c, (.07, .052, .038))
        else:
            pt = scl(g, c0, g.add(.66, g.add(g.mul(t1, .34), g.mul(md, .22)))); pk = g.add(g.add(g.mul(fn, .44), g.mul(md, .30)), g.add(g.add(g.mul(big, .22), g.mul(t2, .12)), g.mr(z, .2, 2.4, .10, 0))); pe = g.mr(pk, .64 - .16 * worn, .72 - .16 * worn); c = g.mix(g.mul(pe, .9), pt, raw)
        if ghost: k = g.mul(inkmask(g, ghost), g.mr(g.add(g.mul(md, .4), g.mul(fn, .6)), .44, .62, 1, 0)); c = g.mix(g.mul(k, .8), c, ink)
        c = g.mix(g.mul(gap, .92), c, (.018, .014, .010)); kn = g.voro(g.com(g.mul(u, 5), g.mul(v, 1.1), w), 1.0, 'F1', dims='2D'); c = g.mix(g.mul(g.mr(kn, .035, .08, 1, 0), .7), c, (.05, .034, .022))
        if not inside: c, k = foot(g, c, md)
        return g.bsdf(col=c, rough=.86, spec=.25, normal=g.bump(g.add(g.mul(gap, -1.2), g.add(g.mul(gr, .16), g.mul(t1, .3))), .02, .8))
    return mat(name, f)
def m_ashlar(name, bw=1.05, bh=.46):
    def f(g):
        P = g.pos(); u, v, w = L3(g); c0 = g.attr('col', 'Color'); rv = g.m('DIVIDE', v, bh); row = g.m('FLOOR', rv); fv = g.m('FRACT', rv); ru = g.add(g.m('DIVIDE', u, bw), g.mul(g.m('MODULO', g.m('ABSOLUTE', row), 2), .5)); bi = g.m('FLOOR', ru); fu = g.m('FRACT', ru); d = g.m('MINIMUM', g.mul(g.m('MINIMUM', fu, g.sub(1, fu)), bw), g.mul(g.m('MINIMUM', fv, g.sub(1, fv)), bh)); jt = g.mr(d, .006, .020, 1, 0); t = wn(g, bi, row); a = g.noise(P, 1.3, 7, .66); b = g.noise(P, 11, 5, .72); st = g.noise(g.map(P, scale=(2.4, 2.4, .13)), 1.2, 6, .7); big = g.noise(P, .3, 4)
        c = scl(g, c0, g.add(.58, g.add(g.mul(t, .22), g.add(g.mul(a, .34), g.mul(b, .22))))); c = g.mix(g.mul(g.mr(st, .47, .72), .55), c, (.115, .098, .078)); c = g.mix(g.mul(g.mr(a, .60, .72), .3), c, (.40, .31, .20)); c = g.mix(g.mul(jt, .72), c, (.07, .058, .045)); c, k = foot(g, c, a); return g.bsdf(col=c, rough=.88, spec=.25, normal=g.bump(g.add(g.mul(jt, -1), g.mul(b, .14)), .02, .9))
    return mat(name, f)
def m_plaster(name, holes=.4, inside=0, back='lath', stain=.45, crack=.7):
    def f(g):
        P = g.pos(); u, v, w = L3(g); c0 = g.attr('col', 'Color'); a = g.noise(P, .75, 7, .66); b = g.noise(P, 8, 5, .72); big = g.noise(P, .33, 5, .62); st = g.noise(g.map(P, scale=(2.2, 2.2, .14)), 1.2, 6, .7); w1 = g.vm('ADD', P, scl(g, g.noise(P, 1.2, 5, .65, out=1), .7)); e = g.voro(w1, .62, 'DISTANCE_TO_EDGE'); ck = g.mul(g.mul(g.mr(e, .004, .016, 1, 0), g.mr(g.noise(P, .5, 3), .46, .58)), crack)
        c = scl(g, c0, g.add(.70, g.add(g.mul(a, .30), g.mul(b, .20)))); c = g.mix(g.mul(g.mr(st, .48, .74), stain), c, scl(g, (.21, .155, .10), g.add(.7, g.mul(a, .5)))); c = g.mix(g.mul(g.mr(big, .55, .70), stain * .6), c, (.36, .29, .20))
        hk = g.add(g.mul(a, .75), g.mul(b, .25)); fell = g.mr(hk, .735 - .13 * holes, .745 - .13 * holes)
        if back == 'lath': t = g.m('FRACT', g.m('DIVIDE', v, .055)); under = g.mix(g.mr(t, .74, .84), scl(g, (.27, .19, .12), g.add(.6, g.mul(b, .7))), (.03, .022, .016))
        else: rv = g.m('DIVIDE', v, .08); row = g.m('FLOOR', rv); ru = g.add(g.m('DIVIDE', u, .23), g.mul(g.m('MODULO', g.m('ABSOLUTE', row), 2), .5)); fu, fv = g.m('FRACT', ru), g.m('FRACT', rv); mo = g.m('MAXIMUM', g.mr(g.m('MINIMUM', fu, g.sub(1, fu)), .02, .06, 1, 0), g.mr(g.m('MINIMUM', fv, g.sub(1, fv)), .06, .16, 1, 0)); under = g.mix(mo, scl(g, (.33, .14, .085), g.add(.55, g.mul(wn(g, g.m('FLOOR', ru), row), .7))), (.33, .28, .22))
        c = g.mix(g.mul(ck, .7), c, (.09, .068, .048)); c = g.mix(fell, c, under); rim = g.mul(g.mr(hk, .72 - .13 * holes, .735 - .13 * holes), g.sub(1, fell)); c = g.mix(g.mul(rim, .5), c, (.52, .47, .39))
        if not inside: c, k = foot(g, c, a)
        else: vz = g.mr(g.sub(v, g.mul(a, .35)), -.1, .35, 1, 0); c = g.mix(g.mul(vz, .5), c, (.17, .125, .085))
        return g.bsdf(col=c, rough=.9, spec=.2, normal=g.bump(g.add(g.mul(fell, -1), g.add(g.mul(ck, -.5), g.mul(b, .10))), .018, .9))
    return mat(name, f)
def m_pwood(name, worn=.45):
    """painted wood: frames, doors, counters. grain runs along loc.x"""
    def f(g):
        P = g.pos(); L = g.attr('loc', 'Vector'); c0 = g.attr('col', 'Color'); r = g.attr('r'); gr = g.noise(g.map(L, scale=(1.2, 18, 18)), 1.6, 5, .66); md = g.noise(P, 3.4, 6, .72); fn = g.noise(P, 21, 4, .7); raw = g.mix(gr, WOODD, WOODG); pt = scl(g, c0, g.add(.72, g.add(g.mul(md, .3), g.mul(r, .12)))); k = g.add(g.add(g.mul(md, .55), g.mul(fn, .20)), g.mul(gr, .25)); pe = g.mr(k, .66 - .18 * worn, .69 - .18 * worn); c = g.mix(g.mul(pe, .92), pt, raw); e = edges(g, .02); c = g.mix(g.mul(g.mul(e, g.mr(md, .34, .55)), .8), c, scl(g, raw, 1.1)); up = g.sep(g.nor())[2]; c = g.mix(g.mul(g.mul(g.mr(up, .6, .95), g.mr(md, .3, .6)), .45), c, scl(g, DUSTC, .85)); return g.bsdf(col=c, rough=.62, spec=.35, normal=g.bump(g.add(g.mul(pe, -.6), g.mul(gr, .3)), .003, .6))
    return mat(name, f)
def m_oak(name, rough=.45, dark=1.0):
    """varnished wood, dusty on top"""
    def f(g): P = g.pos(); L = g.attr('loc', 'Vector'); c0 = g.attr('col', 'Color'); r = g.attr('r'); gr = g.noise(g.map(g.vm('ADD', L, scl(g, (3, 7, 5), r)), scale=(1.0, 13, 13)), 1.6, 6, .66); md = g.noise(P, 2.6, 6, .7); c = scl(g, c0, g.add(.42, g.add(g.mul(gr, .75), g.mul(r, .18)))); up = g.sep(g.nor())[2]; e = edges(g, .02); c = g.mix(g.mul(g.mul(e, g.mr(md, .36, .6)), .5), c, (.36, .25, .15)); c = g.mix(g.mul(g.mul(g.mr(up, .6, .95), g.mr(md, .26, .6)), .42), c, scl(g, DUSTC, .8)); return g.bsdf(col=c, rough=rough, spec=.4, normal=g.bump(gr, .002, .4))
    return mat(name, f)
def m_floorb(name, wd=.15, dust=.6):
    """floorboards running along loc.y"""
    def f(g): P = g.pos(); u, v, w = L3(g); c0 = g.attr('col', 'Color'); ru = g.m('DIVIDE', u, wd); bi = g.m('FLOOR', ru); fu = g.m('FRACT', ru); t0 = wn(g, bi, 3); ln = g.add(2.2, g.mul(t0, 1.5)); rv = g.add(g.m('DIVIDE', v, ln), g.mul(t0, 5)); bj = g.m('FLOOR', rv); fv = g.m('FRACT', rv); t1 = wn(g, bi, bj, z=2); gap = g.m('MAXIMUM', g.mr(g.mul(g.m('MINIMUM', fu, g.sub(1, fu)), wd), .003, .009, 1, 0), g.mr(g.mul(g.m('MINIMUM', fv, g.sub(1, fv)), ln), .003, .009, 1, 0)); gr = g.noise(g.map(g.com(g.add(u, g.mul(t1, 7)), v, 0), scale=(20, 1.1, 1)), 1.7, 6, .68); md = g.noise(P, .9, 6, .68); fn = g.noise(P, 7, 5, .72); c = scl(g, c0, g.add(.38, g.add(g.mul(gr, .62), g.mul(t1, .42)))); c = g.mix(g.mul(gap, .85), c, (.022, .016, .011)); c = g.mix(g.mul(g.mr(md, .52, .72), .45), c, (.065, .048, .034)); dk = g.mul(g.mr(g.add(g.mul(md, .55), g.mul(fn, .45)), .40, .66), dust); dk = g.m('MAXIMUM', dk, g.mr(g.add(g.mul(w, g.m('LESS_THAN', w, 1.5)), g.mul(g.sub(g.add(g.mul(fn, .5), g.mul(md, .5)), .5), 1.1)), .42, .95)); c = g.mix(dk, c, scl(g, DUSTC, g.add(.62, g.mul(fn, .5)))); return g.bsdf(col=c, rough=g.mixf(dk, .62, .92), spec=.3, normal=g.bump(g.add(g.mul(gap, -1), g.mul(gr, .15)), .008, .7))
    return mat(name, f)
def m_check(name, a=(.52, .49, .42), b=(.055, .05, .048), sz=.32, dust=.45):
    def f(g): P = g.pos(); u, v, w = L3(g); ru, rv = g.m('DIVIDE', u, sz), g.m('DIVIDE', v, sz); bu, bv = g.m('FLOOR', ru), g.m('FLOOR', rv); fu, fv = g.m('FRACT', ru), g.m('FRACT', rv); od = g.m('ABSOLUTE', g.m('MODULO', g.add(bu, bv), 2)); t = wn(g, bu, bv); jt = g.mr(g.mul(g.m('MINIMUM', g.m('MINIMUM', fu, g.sub(1, fu)), g.m('MINIMUM', fv, g.sub(1, fv))), sz), .003, .010, 1, 0); md = g.noise(P, 1.0, 6, .7); fn = g.noise(P, 9, 5, .72); c = scl(g, g.mix(od, a, b), g.add(.74, g.add(g.mul(t, .22), g.mul(fn, .22)))); c = g.mix(g.mul(g.m('GREATER_THAN', t, .965), .9), c, (.22, .17, .125)); w1 = g.vm('ADD', P, scl(g, g.noise(P, 2, 4, .6, out=1), .3)); ck = g.mul(g.mr(g.voro(w1, 1.3, 'DISTANCE_TO_EDGE'), .003, .012, 1, 0), g.mr(g.noise(P, .6, 3), .52, .62)); c = g.mix(g.mul(g.m('MAXIMUM', jt, ck), .7), c, (.06, .048, .036)); dk = g.mul(g.mr(g.add(g.mul(md, .55), g.mul(fn, .45)), .40, .68), dust); dk = g.m('MAXIMUM', dk, g.mr(g.add(g.mul(w, g.m('LESS_THAN', w, 1.5)), g.mul(g.sub(g.add(g.mul(fn, .5), g.mul(md, .5)), .5), 1.1)), .42, .95)); c = g.mix(dk, c, scl(g, DUSTC, g.add(.6, g.mul(fn, .5)))); return g.bsdf(col=c, rough=g.mixf(dk, .30, .9), spec=.45, normal=g.bump(g.mul(jt, -1), .003, .5))
    return mat(name, f)
def m_cfloor(name, oil=.6, dust=.6):
    """concrete floor with joints, oil and drifts of dust"""
    def f(g): P = g.pos(); u, v, w = L3(g); jt = lambda q, s: g.mr(g.mul(g.m('MINIMUM', g.m('FRACT', g.m('DIVIDE', q, s)), g.sub(1, g.m('FRACT', g.m('DIVIDE', q, s)))), s), .006, .02, 1, 0); a = g.noise(P, .55, 6, .66); b = g.noise(P, 6, 6, .72); w1 = g.vm('ADD', P, scl(g, g.noise(P, .9, 5, .65, out=1), .9)); ck = g.mul(g.mr(g.voro(w1, .45, 'DISTANCE_TO_EDGE'), .003, .014, 1, 0), g.mr(g.noise(P, .4, 3), .46, .58)); c = scl(g, g.attr('col', 'Color'), g.add(.52, g.add(g.mul(a, .45), g.mul(b, .35)))); ol = g.mul(g.mr(g.add(g.mul(g.noise(P, .8, 5, .66), .8), g.mul(b, .2)), .56, .64), oil); c = g.mix(g.mul(ol, .8), c, (.032, .027, .022)); c = g.mix(g.mul(g.m('MAXIMUM', g.m('MAXIMUM', jt(g.add(u, .4), 3.4), jt(g.add(v, .7), 3.4)), ck), .75), c, (.05, .042, .034)); dk = g.mul(g.mr(g.add(g.mul(g.noise(P, .7, 6, .68, dist=.3), .6), g.mul(b, .4)), .44, .66), dust); dk = g.m('MAXIMUM', dk, g.mr(g.add(g.mul(w, g.m('LESS_THAN', w, 1.5)), g.mul(g.sub(g.add(g.mul(b, .5), g.mul(a, .5)), .5), 1.1)), .42, .95)); c = g.mix(dk, c, scl(g, DUSTC, g.add(.6, g.mul(b, .55)))); return g.bsdf(col=c, rough=g.mixf(ol, .85, .35), spec=.35, normal=g.bump(b, .004, .4))
    return mat(name, f)
def m_dirtf(name, straw=.6):
    def f(g): P = g.pos(); a = g.noise(P, .6, 6, .66); b = g.noise(P, 7, 6, .74); s1 = g.voro(g.map(g.vm('ADD', P, scl(g, g.noise(P, 1.5, 3, out=1), .5)), rot=(0, 0, .7), scale=(26, 2.4, 1)), 1, 'F1', dims='2D'); s2 = g.voro(g.map(g.vm('ADD', P, scl(g, g.noise(P, 1.7, 3, out=1), .5)), rot=(0, 0, -.9), scale=(26, 2.4, 1)), 1, 'F1', dims='2D'); c = scl(g, g.mix(g.mr(a, .35, .65), (.17, .115, .070), (.29, .205, .130)), g.add(.62, g.mul(b, .7))); sk = g.mul(g.m('MAXIMUM', g.mr(s1, .10, .24, 1, 0), g.mr(s2, .10, .24, 1, 0)), g.mul(g.mr(g.noise(P, .9, 5, .7), .40, .60), straw)); c = g.mix(sk, c, scl(g, (.52, .40, .20), g.add(.6, g.mul(b, .6)))); return g.bsdf(col=c, rough=.95, spec=.15, normal=g.bump(g.add(g.mul(b, .6), sk), .02, .8))
    return mat(name, f)
def m_tar(name):
    def f(g): P = g.pos(); u, v, w = L3(g); a = g.noise(P, .42, 6, .66); b = g.noise(P, 5, 6, .74); fn = g.noise(P, 38, 3, .8); rl = g.m('DIVIDE', u, 1.0); sm_ = g.mr(g.m('MINIMUM', g.m('FRACT', rl), g.sub(1, g.m('FRACT', rl))), .008, .03, 1, 0); t = wn(g, g.m('FLOOR', rl), 1); w1 = g.vm('ADD', P, scl(g, g.noise(P, .8, 4, .6, out=1), .5)); pv = g.sep(g.voro(w1, .42, 'F1', out='Color', dims='2D')); pe = g.voro(w1, .42, 'DISTANCE_TO_EDGE', dims='2D'); pt = g.m('GREATER_THAN', pv[0], .70); c = scl(g, (.135, .128, .118), g.add(.55, g.add(g.mul(b, .40), g.add(g.mul(fn, .22), g.mul(t, .22))))); c = g.mix(g.mul(pt, .75), c, scl(g, g.mix(pv[1], (.050, .048, .046), (.20, .185, .165)), g.add(.7, g.mul(b, .5)))); c = g.mix(g.mul(g.m('MAXIMUM', sm_, g.mul(pt, g.mr(pe, .02, .05, 1, 0))), .7), c, (.028, .026, .025)); dk = g.mr(g.add(g.mul(a, .62), g.mul(b, .38)), .47, .66); c = g.mix(g.mul(dk, .72), c, scl(g, DUSTC, g.add(.60, g.mul(fn, .4)))); return g.bsdf(col=c, rough=.92, spec=.2, normal=g.bump(g.add(g.mul(b, .5), g.mul(sm_, .5)), .015, .7))
    return mat(name, f)
def m_shingle(name, rw=.22, rh=.20, gone=.05):
    """loc.x along the eave, loc.y up the slope"""
    def f(g): P = g.pos(); u, v, w = L3(g); rv = g.m('DIVIDE', v, rh); row = g.m('FLOOR', rv); fv = g.m('FRACT', rv); ru = g.add(g.m('DIVIDE', u, rw), g.mul(wn(g, row, w), 3)); bi = g.m('FLOOR', ru); fu = g.m('FRACT', ru); t1 = wn(g, bi, row, z=1); t2 = wn(g, bi, row, z=4); c0 = g.attr('col', 'Color'); a = g.noise(P, .6, 6, .68); b = g.noise(P, 14, 4, .7); gap = g.mr(g.m('MINIMUM', fu, g.sub(1, fu)), .02, .07, 1, 0); drop = g.mul(t2, .35); lip = g.mr(fv, g.add(.02, drop), g.add(.16, drop), 1, 0); c = scl(g, c0, g.add(.50, g.add(g.mul(t1, .62), g.mul(b, .26)))); c = g.mix(g.mul(g.mr(t2, .80, .84), .5), c, (.32, .27, .21)); c = scl(g, c, g.sub(1, g.add(g.mul(lip, .45), g.mul(gap, .6)))); gn = g.mr(g.add(g.mul(t1, .35), g.mul(a, .65)), .70 - gone, .705 - gone); c = g.mix(gn, c, scl(g, (.10, .075, .055), g.add(.6, g.mul(b, .8)))); c = g.mix(g.mul(g.mr(a, .52, .70), .34), c, DUSTC); return g.bsdf(col=c, rough=.92, spec=.2, normal=g.bump(g.add(g.sub(g.mul(t1, .5), g.mul(fv, 1.0)), g.mul(gap, -1)), .02, .8))
    return mat(name, f)
def m_ceil(name, kind='tin', holes=.25):
    def f(g):
        P = g.pos(); u, v, w = L3(g); c0 = g.attr('col', 'Color'); a = g.noise(P, .5, 6, .66); b = g.noise(P, 7, 5, .7); s = .6; ru, rv = g.m('DIVIDE', u, s), g.m('DIVIDE', v, s); fu, fv = g.m('FRACT', ru), g.m('FRACT', rv); e = g.mul(g.m('MINIMUM', g.m('MINIMUM', fu, g.sub(1, fu)), g.m('MINIMUM', fv, g.sub(1, fv))), s); du, dv = g.sub(fu, .5), g.sub(fv, .5); rd = g.mul(g.m('SQRT', g.add(g.mul(du, du), g.mul(dv, dv))), s)
        c = scl(g, c0, g.add(.74, g.add(g.mul(a, .26), g.mul(b, .14)))); h = 0
        if kind == 'tin': rg = g.m('MAXIMUM', g.mr(e, .004, .014, 1, 0), g.m('MAXIMUM', g.mul(g.mr(e, .045, .055), g.mr(e, .062, .072, 1, 0)), g.mul(g.mr(rd, .10, .11), g.mr(rd, .125, .135, 1, 0)))); c = scl(g, c, g.sub(1, g.mul(rg, .36))); h = rg
        c = g.mix(g.mul(g.mr(g.noise(P, .8, 6, .7), .52, .70), .55), c, (.30, .20, .115)); hk = g.add(g.mul(a, .7), g.mul(b, .3)); gn = g.mr(hk, .72 - .13 * holes, .73 - .13 * holes); t = g.m('FRACT', g.m('DIVIDE', v, .07)); c = g.mix(gn, c, g.mix(g.mr(t, .7, .8), scl(g, (.24, .17, .11), g.add(.6, g.mul(b, .7))), (.02, .016, .012))); return g.bsdf(col=c, rough=.75, spec=.3, normal=g.bump(g.add(g.mul(h, .6), g.mul(gn, -1)), .012, .8))
    return mat(name, f)
def m_steel(name, flute=0, rough=.34):
    def f2(g):
        P = g.pos(); u, v, w = L3(g); c0 = g.attr('col', 'Color'); a = g.noise(P, .8, 6, .66); b = g.noise(P, 9, 5, .72); st = g.noise(g.map(P, scale=(6, 6, .2)), 1.2, 6, .7); br = g.noise(g.map(g.com(u, v, w), scale=(1, 60, 1)), 2, 3, .6); c = scl(g, c0, g.add(.70, g.add(g.mul(br, .22), g.mul(a, .22)))); c = g.mix(g.mul(g.mr(st, .52, .72), .40), c, (.16, .115, .075)); rk = g.mr(g.add(g.mul(a, .5), g.mul(b, .5)), .60, .66); q = g.m('DIVIDE', u, 1.22); sj = g.mr(g.mul(g.m('MINIMUM', g.m('FRACT', q), g.sub(1, g.m('FRACT', q))), 1.22), .006, .016, 1, 0); h = g.mul(b, .06)
        if flute: t = g.m('ABSOLUTE', g.sub(g.m('FRACT', g.m('DIVIDE', v, flute)), .5)); fl = g.mr(t, .08, .40); c = scl(g, c, g.add(.62, g.mul(fl, .46))); h = g.add(h, fl)
        c = g.mix(g.mul(sj, .6), c, (.05, .045, .04)); c = g.mix(g.mul(rk, .75), c, (.17, .078, .036)); c, k = foot(g, c, a, amt=.6); return g.bsdf(col=c, rough=g.mixf(rk, rough, .85), metal=g.mul(g.sub(1, rk), .45), spec=.5, normal=g.bump(h, .012, .6))
    return mat(name, f2)
def m_glassO(name):
    """old glass from outside: dark room behind, sky on it, dust and rain marks"""
    def f(g): P = g.pos(); a = g.noise(P, .9, 6, .7); st = g.noise(g.map(P, scale=(5, 5, .35)), 1.2, 6, .72); x, y, z = g.sep(P); sk = g.mr(g.add(g.sep(g.attr('loc', 'Vector'))[1], g.mul(g.sub(a, .5), .8)), .3, 2.8); c = g.mix(sk, (.030, .033, .034), (.115, .135, .150)); d = g.mr(g.add(g.mul(a, .5), g.mul(st, .5)), .40, .66); c = g.mix(g.mul(d, .62), c, (.27, .22, .155)); return g.bsdf(col=c, rough=g.mixf(d, .12, .7), spec=.6)
    return mat(name, f)
def m_glassI(name, st=1.0):
    """the same glass from inside: daylight in the dust on it"""
    def f(g): P = g.pos(); a = g.noise(P, .9, 6, .7); b = g.noise(g.map(P, scale=(5, 5, .35)), 1.2, 6, .72); k = g.add(.35, g.mul(g.add(g.mul(a, .5), g.mul(b, .5)), 1.35)); return g.emis(g.mix(g.mr(a, .35, .65), (.90, .95, 1.0), (1.0, .90, .72)), g.mul(k, st))
    return mat(name, f)
def m_sign(name, glow_=0, rough=.6):
    im = bpy.data.images.load(EXR + '/signs.png', check_existing=True)
    def f(g):
        t = g.n('ShaderNodeTexImage', image=im); g.put(t.inputs[0], g.n('ShaderNodeUVMap', uv_map='UV').outputs[0]); P = g.pos(); md = g.noise(P, 2.0, 7, .72); fn = g.noise(P, 15, 5, .7); st = g.noise(g.map(P, scale=(3.4, 3.4, .2)), 1.3, 6, .68); c = scl(g, t.outputs[0], g.add(.74, g.add(g.mul(md, .28), g.mul(fn, .12))))
        if glow_: return g.bsdf(col=c, rough=.3, emit=c, emits=glow_)
        c = g.mix(.10, c, (.45, .40, .33)); c = g.mix(g.mul(g.mr(g.add(g.mul(md, .62), g.mul(fn, .38)), .585, .625), .85), c, scl(g, WOODG, g.add(.6, g.mul(fn, .6)))); c = g.mix(g.mul(g.mr(st, .56, .76), .5), c, (.13, .08, .048)); return g.bsdf(col=c, rough=rough, spec=.35)
    return mat(name, f)
def m_clean(name):   # small printed things indoors: hardly worn
    im = bpy.data.images.load(EXR + '/signs.png', check_existing=True)
    def f(g): t = g.n('ShaderNodeTexImage', image=im); g.put(t.inputs[0], g.n('ShaderNodeUVMap', uv_map='UV').outputs[0]); P = g.pos(); a = g.noise(P, 2.4, 6, .7); c = scl(g, t.outputs[0], g.add(.70, g.mul(a, .45))); c = g.mix(g.mul(g.mr(a, .5, .7), .25), c, scl(g, DUSTC, .8)); return g.bsdf(col=c, rough=.6)
    return mat(name, f)
def m_cloth(name): return mat(name, lambda g: (lambda P: g.bsdf(col=g.mix(g.mul(g.mr(g.noise(P, 1.3, 6, .7), .45, .68), .4), g.vm('SCALE', g.attr('col', 'Color'), scale=g.add(.55, g.mul(g.noise(P, 3, 6, .68), .85))), DUSTC), rough=.92, normal=g.bump(g.noise(P, 2.6, 5, .62), .05, .7)))(g.pos()))
def m_sack(name): return mat(name, lambda g: (lambda P: g.bsdf(col=g.vm('SCALE', g.mix(g.mr(g.noise(P, 1.6, 6, .7), .38, .66), (.42, .33, .205), (.25, .185, .115)), scale=g.add(.6, g.add(g.mul(g.noise(P, 40, 2, .7), .4), g.mul(g.attr('r'), .3)))), rough=.95, normal=g.bump(g.noise(P, 5, 5, .65), .04, .8)))(g.pos()))
def m_hay(name): return mat(name, lambda g: (lambda P, L: (lambda s, b: g.bsdf(col=g.vm('SCALE', g.mix(s, (.30, .20, .085), (.60, .455, .215)), scale=g.add(.5, g.add(g.mul(b, .55), g.mul(g.attr('r'), .25)))), rough=.95, normal=g.bump(s, .05, .9)))(g.noise(g.map(L, scale=(3.0, 26, 26)), 1.5, 5, .75), g.noise(P, 2.2, 5, .7)))(g.pos(), g.attr('loc', 'Vector')))
def m_break(name): return mat(name, lambda g: (lambda P: g.bsdf(col=g.vm('SCALE', g.attr('col', 'Color'), scale=g.add(.45, g.mul(g.noise(P, 9, 5, .75), 1.1))), rough=.95))(g.pos()))
def mats():
    E = EXR + '/ghost_'; M = dict(paint=m_metal('paint', .30), rusty=m_metal('rusty', .95, chalk=.45, edge=.9), clean=m_metal('clean', .12, .40, chalk=.15, edge=.5, dirt=.4, streak=.6), tin=m_metal('tin', .50, ribs=.25, depth=.035, chalk=.5, edge=0, dirt=.9), tinR=m_metal('tinR', .62, ribs=.25, depth=.035, chalk=.55, edge=0, dirt=.8), tinI=m_metal('tinI', .24, ribs=.25, depth=.035, chalk=.2, edge=0, dirt=.45, streak=.7), bare=m_bare('bare'), bareR=m_bare('bareR', .5, .9), conc=m_conc('conc'), wood=m_wood('wood'), rubber=m_rubber('rubber'),
        brick=m_brick('brick'), brickI=m_brick('brickI', inside=1, paint=(.50, .47, .40), worn=.42, soot=.2), brickIr=m_brick('brickIr', inside=1, soot=.3), brickP=m_brick('brickP', paint=(.60, .55, .44), worn=.55), clap=m_clap('clap', .45), clapw=m_clap('clapw', .72), barn=m_barn('barn'), barnI=m_barn('barnI', inside=1), ashlar=m_ashlar('ashlar'), stucco=m_plaster('stucco', .35, back='brick'), plas=m_plaster('plas', .30, inside=1), pwood=m_pwood('pwood'), pwoodw=m_pwood('pwoodw', .75), oak=m_oak('oak'), floorb=m_floorb('floorb'), check=m_check('check'), checkr=m_check('checkr', (.55, .50, .41), (.24, .050, .038), .32), checkg=m_check('checkg', (.52, .53, .48), (.10, .20, .17), .30), cfloor=m_cfloor('cfloor'), dirtf=m_dirtf('dirtf'), tar=m_tar('tar'), shingle=m_shingle('shingle'), ceil=m_ceil('ceil'), ceilp=m_ceil('ceilp', 'plain', .35), steel=m_steel('steel'), steelf=m_steel('steelf', .16), glO=m_glassO('glO'), glI=m_glassI('glI', 2.3), sign=m_sign('sign'), signg=m_sign('signg', 1.6), clean_=m_clean('clean_'), cloth=m_cloth('cloth'), sack=m_sack('sack'), hay=m_hay('hay'), brk=m_break('brk'),
        lamp=glow('lampf', (1, .74, .42), 9), dark=flat('darkv', (.016, .014, .013), .9), glass=flat('glassd', (.018, .024, .028), .12), brass=m_bare('brass', .34, .18), porc=flat('porc', (.62, .61, .57), .25), gob=m_brick('gob', E + 'garage.png'), goh=m_brick('goh', E + 'hotel.png', ink=(.70, .64, .52)), goc=m_brick('goc', E + 'cinema.png', ink=(.66, .50, .22)), gop=m_brick('gop', E + 'power.png'), gow=m_brick('gow', E + 'water.png'), gos=m_clap('gos', .5, ghost=E + 'store.png', ink=(.28, .07, .04)), gof=m_barn('gof', ghost=E + 'feed.png'), gom=m_mask('gom', E + 'mill.png', None, (.06, .075, .08), .45, ribs=.25), gosh=m_mask('gosh', E + 'shop.png', None, (.60, .56, .46), .5, ribs=.25), gotw=m_mask('gotw', E + 'tower.png', None, (.075, .10, .12), .45))
    return M
