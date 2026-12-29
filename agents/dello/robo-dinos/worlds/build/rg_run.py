# blender -b --factory-startup --python rg_run.py -- do=look v=me,back,... w=1024 spp=48 | do=ground w=4096 spp=64 | do=bake size=2048 spp=96
import sys, os, shutil; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from wl import *; import wl, w_range
do = arg('do', 'look').split('+'); w = arg('w', 1024); spp = arg('spp', 48); reset(); C.id = 'range'; C.final = 0; C.groundshot = 'ground' in do or 'pad' in do; C.pad = 'pad' in do; C.lite = arg('lite', 1 if 'bake' in do or 'export' in do else 0); t = time.time(); shutil.copy(EXR + '/plain_state.json', EXR + '/range_state.json'); w_range.build(C); wrap_fog(); print('BUILT %.0fs' % (time.time() - t), flush=True)
from rg_run_views import VIEWS
if 'look' in do:
    for v in arg('v', 'me,back,top,hallin').split(','): p, l, f = VIEWS[v]; persp(p, l, f); shoot('v_' + v, w, w * 9 // 16 if v != 'down' else w, spp)
if 'ground' in do: vis('NEAR', False); ground_cam(320.0); c = cam_obj().data; c.clip_start = 88; bpy.data.objects['sand'].visible_camera = True; c.clip_end = 260; [setattr(o, 'visible_camera', False) for o in coll('FAR').all_objects if o.name.startswith('trees')]; shoot('ground', w, w, spp)
if 'pad' in do: vis('NEAR', False); ground_cam(80.0); o_ = cam_obj(); o_.location = (0, 14, 100); c = o_.data; c.clip_start = 88; c.clip_end = 260; bpy.data.objects['sand'].visible_camera = True; shoot('pad', w, w, spp)
if 'bake' in do: import rg_bake; rg_bake.go(arg('size', 2048), spp)
if 'export' in do: import rg_bake; rg_bake.export()
print('DONE %.0fs' % (time.time() - t), flush=True)
