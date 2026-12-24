import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from s_cosmos import *
A=ground('ceres',(-68,-20,-100,-68),0.0,0,1,1e9); 
for o in A:
    for I,a,b in isles(o):
        d=[b[i]-a[i] for i in range(3)]
        if max(d)>2.2: print('DBG ISLE',o.name[:14],[round(float(v),1) for v in a],[round(float(v),1) for v in b],len(I))
