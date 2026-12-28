import sys; sys.path.insert(0,'C:/Users/lilli/AI-Shared/agents/dello/robo-dinos/build')
import bpy; bpy.ops.wm.read_factory_settings(use_empty=True)
from rex_gear import *; import look
arg=sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else []
torso(); neck(); head(); tail(); leg(); arm(); pod(); ramp(); cannons(); lamps(); fins(); horns(); club(); blade(); saddle(); carriage(); cargo()
pk=pack(4096); print('PIXELS PER METRE',round(pk[0]),'islands',len(ISL)) if pk else print('NO PACK')
n=0
hide=set((arg[0] if arg else 'lamps,horns,club,blade,saddle,carriage,cargo').split(','))
cnt={}
def put(g): 
    global n; o=to_obj(g,None,pk); t=sum(len(p.vertices)-2 for p in o.data.polygons); n+=t; return o,t
for g in (FL,mirror(FL),FC): put(g)
print('frame tris',n)
for g,b,gr,m in PIECES:
    for h in ([g,mirror(g)] if m else [g]):
        o,t=put(h); cnt[gr]=cnt.get(gr,0)+t; o.hide_render=gr in hide or 'armour' in hide and gr not in('guns','fins','saddle','carriage','cargo','lamps','horns','club','blade')
print('all tris',n,'pieces',len(PIECES),cnt)
look.mats(); look.setup(1500,850,32)
O='C:/Users/lilli/AI-Shared/agents/dello/robo-dinos/out/'
L={'side':('b_side',(17,-1,3.0),(0,-.1,2.9),44),'front':('b_front',(6.5,-12.5,2.2),(0,-1.0,3.0),42),'head':('b_head',(2.9,-8.0,5.0),(.1,-5.4,4.9),50),'leg':('b_leg',(6.5,-3.5,1.8),(.9,-.3,2.0),45),'back':('b_back',(8,9,6.5),(0,0,3.6),40),'top':('b_top',(5,-6,10),(0,-.2,3.6),40),'pod':('b_pod',(1.2,-6.0,3.9),(0,-1.8,3.7),40),'three':('b_three',(9.5,-11,3.2),(0,-.6,2.9),40)}
look.shots([L[k] for k in (arg[1].split(',') if len(arg)>1 else ['three','side','head','leg'])],O)
