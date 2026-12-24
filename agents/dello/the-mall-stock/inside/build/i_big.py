# big look: i_big.py look <module> id id ...  -> TMP/big_<module>.jpg   (id:vx,vy,vz for another side)
import sys,os,importlib; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from i_common import *
a=sys.argv[sys.argv.index('--')+1:]; mod=a[1]; importlib.import_module(mod); fs=[]
for q in a[2:]:
    id,_,v=q.partition(':'); fn,view,zoom,tk,kw=THINGS[id]; view=tuple(float(x) for x in v.split(',')) if v else view; reset(); gpu(); stdmats(); random.seed(5); obs=[o for o in fn() if o.type=='MESH']; bpy.context.view_layer.update(); rk_materials(); f=LOOK+'big_%d_%s.webp'%(len(fs),id); shot(f,obs,view,zoom,res=640,samples=32,**tk); fs.append(f)
grid_sheet(fs,TMP+'/big_%s.jpg'%mod,640,3); print('BAD []')
