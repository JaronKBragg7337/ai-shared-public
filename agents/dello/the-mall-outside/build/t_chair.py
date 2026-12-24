import sys,os,time; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from shelf import *
RD='C:/Users/lilli/AI-Shared/agents/dello/the-road/site/road/assets/props/props.glb'
for id,pre,kw in (('white-oak-chair','chair',dict(size=1024,view=(-1,-1.4,.6))),('forklift','forklift',dict(size=1024,view=(1.3,-1.2,.6)))):
    t=time.time(); reset(); obs=[o for o in load(RD) if o.name==pre or o.name.startswith(pre+'_')]; rk_materials(); finish(id,obs,**kw); print('TOOK',id,round(time.time()-t,1))
