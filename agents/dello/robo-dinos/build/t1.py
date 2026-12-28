import sys; sys.path.insert(0,'C:/Users/lilli/AI-Shared/agents/dello/robo-dinos/build')
import bpy; bpy.ops.wm.read_factory_settings(use_empty=True)
from rex_body import *; import look
torso(); neck(); head(); tail()
pk=pack(4096); print('PIXELS PER METRE',round(pk[0]),'islands',len(ISL)) if pk else print('NO PACK')
n=0
def put(g): 
    global n; o=to_obj(g,None,pk); n+=sum(len(p.vertices)-2 for p in o.data.polygons); return o
for g in (FL,mirror(FL),FC): put(g)
f=n; print('frame tris',n)
for g,b,gr,m in PIECES: put(g); m and put(mirror(g))
print('all tris',n,'pieces',len(PIECES)*2)
look.mats(); look.setup(1500,850,32)
O='C:/Users/lilli/AI-Shared/agents/dello/robo-dinos/out/'
look.shots([('a_side',(15,-1,3.6),(0,-.2,3.4),44),('a_front',(5.5,-12.5,3.2),(0,-2.5,4.2),50),('a_head',(2.6,-7.6,5.3),(0,-5.5,5.3),50)],O)
