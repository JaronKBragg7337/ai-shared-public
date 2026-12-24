import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from s_lib import *
import numpy as np
for n in sys.argv[sys.argv.index('--')+1:]:
    A=bring(n,0)
    for o in A: lo,hi=bounds([o]); print('DBG',n,o.name,tris(o),[round(v,2) for v in lo],[round(v,2) for v in hi])
    P=[(o.name,v.co.copy()) for o in A for v in o.data.vertices]; best=(-9,None)
    for d in range(-180,181,10):   # turn about the record's own normal
        for t in(0,-10): pass
    print('DBG far',sorted([(round(p.length,1),nm,[round(q,1) for q in p]) for nm,p in P],reverse=True)[:40:4])
