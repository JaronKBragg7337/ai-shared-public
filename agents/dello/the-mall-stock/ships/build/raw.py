# blender: look at pieces cut out of a grabbed place.  raw.py OUT.jpg COLS ANGLES name[:x0,x1,z0,z1[,y0,y1]] ...
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from s_lib import *
a=sys.argv[sys.argv.index('--')+1:]; F=[]; T=os.environ['MALL_TMP']
for i,n in enumerate(a[3:]):
    wipe() if 'wipe' in globals() else bpy.ops.wm.read_factory_settings(use_empty=True)
    n,_,b=n.partition(':')
    if b: A=crop(n,*[float(v) for v in b.split(',')])
    else: A=bring(n,0); lo,hi=bounds(A); print('DBG',n,[round(v,2) for v in hi-lo],sum(tris(o) for o in A))
    p=f'{T}/raw_{i}_{n}.glb'; bpy.ops.object.select_all(action='DESELECT'); [o.select_set(True) for o in A]; bpy.ops.export_scene.gltf(filepath=p,use_selection=True,export_format='GLB'); F.append(p)
sys.argv=['x','--',a[0],a[1],a[2]]+F; exec(open(os.path.dirname(os.path.abspath(__file__))+'/look.py').read())
