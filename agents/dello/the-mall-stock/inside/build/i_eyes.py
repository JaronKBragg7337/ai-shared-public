import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from i_common import *; from mathutils.bvhtree import BVHTree
for rid in ('pp_woman','pp_man','pp_cook'):
    reset(); obs=raw(rid,60); sk=max((o for o in obs),key=lambda o:(box(o)[1]-box(o)[0])[2]); ey=[o for o in obs if box(o)[0][2]>1.4 and (box(o)[1]-box(o)[0])[0]<.2 and not o.name.startswith('food')][0]
    P_=np.array([tuple(v.co) for v in ey.data.vertices]); mx=P_[:,0]; c=(mx.min()+mx.max())/2; E=[]
    for side in (mx<c,mx>=c):
        Q=P_[side]; A=np.concatenate([2*Q,np.ones((len(Q),1))],1); s_=np.linalg.lstsq(A,(Q**2).sum(1),rcond=None)[0]; C=Vector(s_[:3]); R=math.sqrt(s_[3]+C.dot(C)); E.append((C,R,Vector(Q.mean(0))))
    u=(E[1][0]-E[0][0]).normalized(); fw=sum(((e[2]-e[0]).normalized() for e in E),Vector()).normalized(); up=u.cross(fw); up=up if up.z>0 else -up; fw=up.cross(u); fw=fw if fw.y<0 else -fw
    bt=BVHTree.FromPolygons([v.co for v in sk.data.vertices],[tuple(p.vertices) for p in sk.data.polygons])
    for C,R,m in E[1:]:
        print('NOTE',rid,'R',round(R,4))
        for j in range(12,-11,-2):
            r=[]
            for i in range(-10,22,2) if 1 else ():
                o=C+u*(i*.002)+up*(j*.002)+fw*.08; h=bt.ray_cast(o,-fw,.2); r.append('%4d'%round((h[0]-C).dot(fw)*1000) if h[0] else '  --')
            print('NOTE %4d'%(j*2),' '.join(r))
print('BAD []')
