import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from i_common import *; import i_cafex
fs=[]
for id in ('cafe-guest-woman','cafe-guest-man','cafe-cook'):
    reset(); gpu(); stdmats(); obs=[o for o in THINGS[id][0]() if o.type=='MESH']; rk_materials(); 
    zt=boxes([o for o in obs if not o.name.startswith('food')])[1][2]
    for o in obs: clip(o,2,zt-.27,False)
    obs=[o for o in obs if len(o.data.polygons) and not o.name.startswith('food')]
    for i,v in enumerate(((-.25,-1.6,.10),(.7,-1.4,.0))): f=LOOK+id+'_f%d.webp'%i; shot(f,obs,v,1.05,res=420,samples=24); fs.append(f)
grid_sheet(fs,TMP+'/look_face.jpg',420,6); print('BAD []')
