# blender -b --factory-startup --python run.py -- do=look b=hardware v=f,i w=960 spp=24
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from env import *; import wl
do = arg('do', 'look'); t = time.time(); reset(); C.id = 'tw'; sky_(C); M_ = mats(); print('MATS %.0fs' % (time.time() - t), flush=True)
if do == 'look':
    BS = arg('b', 'hardware').split(','); BS = Y.IDS if BS == ['all'] else BS; ground_plain(); tot = 0
    for b in BS:
        k = building(b, M_); k.pack(); o = k.out('NEAR', lambda p: p['g'] not in ('c',)); n = k.tris(lambda p: p['g'] != 'c'); ns = k.tris(lambda p: p['g'] != 'c' and not p['lod']); tot += n; print('NOTE', b, 'tris', n, 'small', ns, 'charts', len(k.P), 'px/m %.1f' % k.den, 'full %.2f' % k.fill, flush=True)
    lights(); wrap_fog(); c = bpy.context.scene.cycles; c.diffuse_bounces = 4; print('BUILT %.0fs tris %d' % (time.time() - t, tot), flush=True)
    for b in BS:
        for v in arg('v', 'f,i').split(','): p, l, f = bview(b, v); persp(p, l, f); shoot('%s_%s' % (b, v), arg('w', 960), arg('w', 960) * 9 // 16, arg('spp', 24))
print('DONE %.0fs' % (time.time() - t), flush=True)
