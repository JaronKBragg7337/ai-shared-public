# Which big things standing on the floor can you walk straight through?
import json,math
M=json.load(open('site/mall/assets/core/mall.json')); S=json.load(open('site/mall/assets/stock.json')); I=S['items']
I=I if isinstance(I,dict) else {i['id']:i for i in I}
def hit(x,y,z):
    for a,b,hx,hy,t,z0,z1 in [(q[0],q[1],q[2],q[3],q[4],q[5],q[6]) for q in M['solid']]:
        c,s=math.cos(t),math.sin(t); dx,dy=x-a,y-b
        if abs(dx*c+dy*s)<hx and abs(-dx*s+dy*c)<hy and z0<z+1.4 and z1>z+.3: return True
    return False
from collections import Counter
print(Counter((s['on']) for s in M['slots']))
for q in S['place']:
    i,id=q[0],q[1]; s=M['slots'][i]; it=I[id]; k=q[3] if len(q)>3 else 1; z=[v*k for v in it['size']]
    if s['on'] in('hang','wall') or z[2]+s['z']%5.5<.45: continue
    if max(z[0],z[1])<.35: continue
    if not hit(s['x'],s['y'],5.5 if s['z']>4 else 0): print(i,id,s['on'],s['tag'],[round(v,2) for v in z],round(s['z'],2),'copies',len(q[2]) if len(q)>2 and q[2] else 0)
