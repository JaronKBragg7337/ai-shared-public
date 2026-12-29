# the ground from straight above, light and shadows on it, the things themselves not in it. blender ... --python gshot.py -- do=ground|pad w=4096 spp=40   | do=look v=... (whole town, real shaders)
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bake import *
VIEWS = dict(main=((-104, -2.0, 7.5), (0, 0, 3.5), 62), main2=((60, 3, 7.5), (0, 0, 3), 62), sq=((13, -15, 6), (-2, 2, 2), 66), sq2=((-15, -13.5, 1.75), (3, 1, 1.6), 68), mill=((3, -58, 7.5), (-6, 40, 5), 62), over=((-70, -86, 62), (0, 6, 0), 58), over2=((92, 78, 55), (0, 10, 0), 58), depot=((48, 104, 8), (10, 78, 2.5), 62), cars=((68, 100, 5), (54, 87, 1.6), 62), edge=((-96, 96, 8), (-120, 112, 4), 66), road=((116, 1, 6), (150, -2, 4), 66), tower=((8, -44, 6), (34, -64, 7), 66), back=((-62, 48, 8), (-46, 24, 2), 66), foot=((-52, -4, 1.75), (-30, 10, 2.4), 70), foot2=((50, 5, 1.75), (34, -12, 3.2), 72), down=((0, 0, 300), (0, .01, 0), 60), south=((-70, -38, 8), (-45, -14, 2), 66), car1=((58, 80, 2), (58, 88, 1.4), 74))
if __name__ == '__main__':
    t = time.time(); do = arg('do', 'ground').split('+'); w, spp = arg('w', 4096), arg('spp', 40); K_ = scene([]); 
    if 'pad' in do: C.pad = 1; m = bpy.data.materials['dirt']; [setattr(n, 'image', gimg('g_p' + n.image.name[3])) for n in m.node_tree.nodes if n.type == 'TEX_IMAGE' and n.image and n.image.name.startswith('g_m')]; [g_.__setattr__('operation', 'DIVIDE') for g_ in []]; [n.inputs[1].__setattr__('default_value', 80.0) for n in m.node_tree.nodes if n.type == 'MATH' and n.operation == 'DIVIDE' and abs(n.inputs[1].default_value - 320) < .1]
    gm, gm2, tw, lm = deadleaf(); (arg('loose', 1)) and loose(C, gm, gm2, tw); k = K_['o_rock']; q = k.out('GROUND', lambda p: p['m'] in k.sheet, 'sand', bk=False); q.visible_shadow = q.visible_diffuse = False; wrap_fog()
    if 'ground' in do or 'pad' in do: vis('NEAR', False); gcam(80.0 if 'pad' in do else 320.0); cam_obj().data.clip_start = 88 if 'ground' in do else 99.88; q.visible_camera = 'ground' in do; shoot('pad' if 'pad' in do else 'ground', w, w, spp)
    if 'look' in do:
        for v in arg('v', 'over,main').split(','): p, l, f = VIEWS[v]; persp(p, l, f); shoot('v_' + v, arg('lw', 1200), arg('lw', 1200) * 9 // 16, arg('lspp', 20))
    print('DONE %.0fs' % (time.time() - t), flush=True)
