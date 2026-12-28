# blender -b --factory-startup --python run.py -- id=studio do=look|measure|final|near|pano|ground|light|check|orient w=1024 spp=48 az=205
import sys, os, importlib; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from wl import *; import wl
ID = arg('id'); do = arg('do', 'look').split('+'); w = arg('w', 1024); spp = arg('spp', 48); reset(); C.id = ID; C.final = 'final' in do; mod = importlib.import_module('w_' + ID); t = time.time(); mod.build(C); wrap_fog(); print('BUILT %.0fs' % (time.time() - t), flush=True)
if arg('save', 0): bpy.ops.wm.save_as_mainfile(filepath=ROOT + '/test/%s.blend' % ID)
if 'look' in do or 'check' in do: shoot_check(w, w * 9 // 16, spp, arg('az', 205.0), dist=arg('dist', 16.0), z=arg('z', 1.7), box=arg('box', 1), tag=arg('tag', 'check'))
if 'eye' in do:
    a = math.radians(arg('az', 0.0)); persp((arg('x', 0.0), arg('y', 0.0), arg('z', 1.7)), (arg('x', 0.0) + math.sin(a) * 10, arg('y', 0.0) + math.cos(a) * 10, arg('z', 1.7) + 10 * math.tan(math.radians(arg('up', 5.0)))), arg('fov', 60.0)); shoot(arg('tag', 'eye'), w, w * 9 // 16, spp)
if 'pano' in do: shoot_pano(w, spp)
if 'shafts' in do and getattr(C, 'shaft', 0): SI = standin(); shafts(lambda: persp((math.sin(math.radians(arg('az', 205.0))) * 16, math.cos(math.radians(arg('az', 205.0))) * 16, 1.7), (0, 0, 2.9)), w, w * 9 // 16, spp, 'shcheck'); bpy.data.objects.remove(SI); shafts(pano_cam, w, w // 2, spp, 'shafts')
if 'sky' in do:
    pano_cam(); a = shoot('sky', w, w // 2, spp); q = oiio.ImageOutput.create(EXR + '/%s.exr' % C.id); q.open(EXR + '/%s.exr' % C.id, oiio.ImageSpec(w, w // 2, 3, 'half')); q.write_image(a.astype(np.float32)); q.close(); h = a[: w // 4]; el = (0.5 - (np.arange(len(h)) + .5) / (w // 2)) * math.pi; print('NOTE sky E horizontal', (h.mean(1) * (np.sin(el) * np.cos(el) * math.pi / (w // 2) * math.tau)[:, None]).sum(0))
if 'ground' in do: shoot_ground(w, spp)
AZ = arg('az', 205.0); CK = lambda: persp((math.sin(math.radians(AZ)) * 16, math.cos(math.radians(AZ)) * 16, 1.7), (0, 0, 2.9))
if 'measure' in do or 'fA' in do:
    if getattr(C, 'dapple', 0): C.sun['page_strength'] = C.sun['strength'] * lit_part()
    save_state(*measure(), C.target, getattr(C, 'extra', None))
if 'fA' in do:
    if getattr(C, 'shaft', 0): shafts(pano_cam, 2048, 1024, 256, 'shafts'); SI = standin(); shafts(CK, 1280, 720, 192, 'shcheck'); bpy.data.objects.remove(SI)
    shoot_light(1024, 256); shoot_check(1280, 720, 192, AZ)
def glows():  # night: moon and lamps in the air, each on its own, so the page can draw the lamp glow where the lamp really is
    Ls = [o for o in bpy.data.objects if o.type == 'LIGHT']
    for tag, keep in (('shafts', 'SUN'), ('shlamp', 'L')):
        for o in Ls: o.hide_render = not o.name.startswith(keep)
        for o in coll('NEAR').all_objects: o.hide_render = keep == 'SUN'
        shafts(pano_cam, 2048, 1024, 256, tag)
    for o in Ls + list(coll('NEAR').all_objects): o.hide_render = False
if 'fS' in do: glows()
if 'fB' in do: shoot_pano(4096, arg('fspp', 160))
if 'fC' in do: shoot_ground(4096, arg('gspp', 96))
if 'fW' in do: shoot_wide(arg('gspp', 128))
if ('near' in do or 'fC' in do) and len(coll('NEAR').all_objects): import nearbake; nearbake.go()
print('DONE %.0fs' % (time.time() - t), flush=True)
