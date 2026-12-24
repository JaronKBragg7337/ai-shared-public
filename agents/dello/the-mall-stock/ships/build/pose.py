import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from s_lib import *
import numpy as np
for n,nrm,at in(('voyager',(0,0,1),(-.38,0,.93)),('pioneer',(0,-1,0),(-.11,-.73,0))):
    A=bring(n,0); P=np.array([v.co[:] for o in A for v in o.data.vertices]); at=np.array(at); f=np.array(nrm,float); x=np.array((1.,0,0)); R=[]
    for roll in range(-90,91,5):
        for tip in range(-30,46,5):
            a=math.radians(roll); u=x*math.cos(a)+np.cross(f,x)*math.sin(a); t=math.radians(tip)   # u up, f to visitor; tip>0: the message looks down
            up=u*math.cos(t)-(-f)*math.sin(t)*-1 if False else u*math.cos(t)+f*math.sin(t); fw=f*math.cos(t)-u*math.sin(t)
            z=(P-at)@up; y=(P-at)@fw; s=(P-at)@np.cross(up,fw); need=-z.min()+.3; R.append((round(need,2),roll,tip,round(z.max()-z.min(),1),round(y.max()-y.min(),1),round(s.max()-s.min(),1),round(float(up@x),2)))
    R.sort(); print('DBG',n,R[:14]); print('DBG dish still up',[r for r in R if r[6]>.6][:10]); print('DBG as is',[r for r in R if r[1]==0])
