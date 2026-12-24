# close pictures of the finished files (get/<id>.glb), as a visitor would hold them.   blender -b --python j_close.py -- out.jpg [cols] id@vx,vy,vz@zoom@ax,ay,az ...     a = where to look, in half-sizes from the middle
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from i_common import *; import i_common as IC
G=os.environ.get('GETDIR') or SITE+'get/'
a=sys.argv[sys.argv.index('--')+1:]; out=a.pop(0); cols=int(a.pop(0)) if a[0].isdigit() else 4; fs=[]
for i,q in enumerate(a):
    p=q.split('@'); v=tuple(float(x) for x in p[1].split(',')) if len(p)>1 and p[1] else (-.9,-1.5,.75); z=float(p[2]) if len(p)>2 else 1.05; m=tuple(float(x) for x in p[3].split(',')) if len(p)>3 else (0,0,0)
    reset(); gpu(); bpy.ops.import_scene.gltf(filepath=G+p[0]+'.glb'); obs=[o for o in bpy.context.scene.objects if o.type=='MESH']; f=LOOK+'c%02d_%s.webp'%(i,p[0]); shot(f,obs,v,z,res=520,samples=24,aim=m); fs.append(f); print('LOOKED',p[0],flush=True)
IC.grid_sheet(fs,TMP+'/'+out,520,cols); print('BAD []')
