# tries h_town.py without Blender: a small stand-in for its math, then a flat-colour drawing of each building.   python dry.py <tmp> ids...
import sys,types,math,numpy as np,os; sys.dont_write_bytecode=True
from unittest.mock import MagicMock
class Vector:
    __slots__=('a',)
    def __init__(s,v=(0,0,0)): s.a=np.array([float(x) for x in v])
    x=property(lambda s:s.a[0],lambda s,v:s.a.__setitem__(0,v)); y=property(lambda s:s.a[1],lambda s,v:s.a.__setitem__(1,v)); z=property(lambda s:s.a[2],lambda s,v:s.a.__setitem__(2,v))
    def __iter__(s): return iter(s.a.tolist())
    def __len__(s): return len(s.a)
    def __getitem__(s,i): return float(s.a[i])
    def __setitem__(s,i,v): s.a[i]=v
    def __add__(s,o): return Vector(s.a+Vector(o).a)
    __iadd__=__add__
    def __sub__(s,o): return Vector(s.a-Vector(o).a)
    def __mul__(s,k): return Vector(s.a*k)
    __rmul__=__mul__
    def __truediv__(s,k): return Vector(s.a/k)
    def __neg__(s): return Vector(-s.a)
    def dot(s,o): return float(s.a@Vector(o).a)
    def cross(s,o): return Vector(np.cross(s.a,Vector(o).a))
    length=property(lambda s:float(np.linalg.norm(s.a)))
    def normalized(s): l=s.length; return Vector(s.a/l if l>1e-12 else s.a)
    def lerp(s,o,t): return Vector(s.a+(o.a-s.a)*t)
    def copy(s): return Vector(s.a)
class Matrix:
    def __init__(s,m): s.m=np.array(m,float)
    @staticmethod
    def Identity(n): return Matrix(np.eye(n))
    @staticmethod
    def Translation(v): m=np.eye(4); m[:3,3]=[*v]; return Matrix(m)
    @staticmethod
    def Scale(k,n): m=np.eye(4)*k; m[3,3]=1; return Matrix(m)
    @staticmethod
    def Rotation(a,n,ax):
        c,s=math.cos(a),math.sin(a); m=np.eye(4); i,j={'X':(1,2),'Y':(2,0),'Z':(0,1)}[ax]; m[i,i]=c; m[j,j]=c; m[i,j]=-s; m[j,i]=s; return Matrix(m)
    def __matmul__(s,o): return Matrix(s.m@o.m) if isinstance(o,Matrix) else Vector((s.m@np.r_[o.a,1])[:3])
    def inverted(s): return Matrix(np.linalg.inv(s.m))
    def copy(s): return Matrix(s.m)
mu=types.ModuleType('mathutils'); mu.Vector=Vector; mu.Matrix=Matrix; mb=types.ModuleType('mathutils.bvhtree'); mb.BVHTree=object; sys.modules.update({'mathutils':mu,'mathutils.bvhtree':mb,'bpy':MagicMock(),'bmesh':MagicMock()})
T_=sys.argv[1]; ids=sys.argv[2:]; os.environ['MALL_TMP']=T_; H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H); sys.argv=['x','--']; import h_town as HT
MEAN=dict(brick=(.41,.31,.28),ashlar=(.6,.51,.38),asphalt=(.105,.104,.097),walk=(.377,.353,.307),checker=(.35,.33,.3),boards=(.17,.07,.03),silo=(.25,.23,.19),elev=(.33,.29,.22),bark_t=(.08,.06,.045),art=(.25,.2,.12),sign=(.2,.2,.12),pane=(.03,.03,.035),lit=(.7,.4,.15),more=(.4,.38,.3),ghost=(.2,.12,.09),tray_g=(.5,.33,.08),tray_s=(.5,.5,.5),tray_c=(.4,.18,.08))
def render(TR,CO,path,view,W=900,crop=None):
    TR=np.array(TR); d=np.array(view,float); d/=np.linalg.norm(d); r=np.cross([0,0,1],d); r/=np.linalg.norm(r); u=np.cross(d,r); n=np.cross(TR[:,1]-TR[:,0],TR[:,2]-TR[:,0]); n/=np.maximum(np.linalg.norm(n,axis=1,keepdims=True),1e-12); face=n@d; L=np.array([.4,-.6,.7]); L/=np.linalg.norm(L); sh=.45+.4*np.clip(n@L,0,1)+.15*np.clip(n[:,2],0,1); C=np.clip(np.array(CO)*sh[:,None],0,1)**(1/2.2); C[face<0]=(1,0,.6)
    P=np.stack([TR@r,TR@u,TR@d],-1); lo,hi=(P[...,:2].reshape(-1,2).min(0),P[...,:2].reshape(-1,2).max(0)) if crop is None else crop(lambda q:np.array([np.dot(q,r),np.dot(q,u)])); k=(W-20)/max(hi-lo); w,h=[int(v*k)+20 for v in(hi-lo)]; X=(P[...,0]-lo[0])*k+10; Y=h-10-(P[...,1]-lo[1])*k; Z=P[...,2]; zb=np.full((h,w),-1e9); im=np.full((h,w,3),.80)
    for i in range(len(TR)):
        x,y,z=X[i],Y[i],Z[i]; x0,x1=max(int(x.min()),0),min(int(x.max())+1,w-1); y0,y1=max(int(y.min()),0),min(int(y.max())+1,h-1)
        if x1<x0 or y1<y0: continue
        D=(y[1]-y[2])*(x[0]-x[2])+(x[2]-x[1])*(y[0]-y[2])
        if abs(D)<1e-9: continue
        gx,gy=np.meshgrid(np.arange(x0,x1+1)+.5,np.arange(y0,y1+1)+.5); a=((y[1]-y[2])*(gx-x[2])+(x[2]-x[1])*(gy-y[2]))/D; b=((y[2]-y[0])*(gx-x[2])+(x[0]-x[2])*(gy-y[2]))/D; c=1-a-b; m=(a>=-1e-6)&(b>=-1e-6)&(c>=-1e-6)
        if not m.any(): continue
        zz=a*z[0]+b*z[1]+c*z[2]; q=zb[y0:y1+1,x0:x1+1]; m&=zz>q; q[m]=zz[m]; im[y0:y1+1,x0:x1+1][m]=C[i]
    from PIL import Image; Image.fromarray((im*255).astype(np.uint8)).save(path)
def fin(t,id,**kw):
    TR=[];CO=[];made=shown=0; per=[]
    for key,(fn,Ms) in t.same.items():
        k=HT.plain(HT.G['KT']('x')); HT.G['B']=k; [HT.G['P'].__setitem__(n,k) for n in HT.G['P']]; fn(k); V=np.array(k.v) if k.v else np.zeros((0,3)); assert np.isfinite(V).all(),key; tr=[];co=[]
        for f in k.f:
            if f[1]=='glass': continue
            nm=f[1][:-3] if f[1].endswith('_lo') else f[1]; c=np.array(f[2][:3])*np.array(MEAN.get(nm,(1,1,1))); uv=f[3]; assert uv is None or len(uv)==len(f[0]),(key,f[1])
            for i in range(1,len(f[0])-1): tr.append((f[0][0],f[0][i],f[0][i+1])); co.append(c)
        made+=len(tr); shown+=len(tr)*len(Ms); per.append((len(tr)*len(Ms),key[0],str(key[1:2])[:20],len(Ms)))
        for M in Ms: Q=V@M.m[:3,:3].T+M.m[:3,3]; TR+=[Q[list(x)] for x in tr]; CO+=co
    A=np.array(TR); lo,hi=A.reshape(-1,3).min(0),A.reshape(-1,3).max(0); print(id,'size',(hi-lo).round(2),'lo',lo.round(2),'made',made,'shown',shown,'most',sorted(per,reverse=True)[:60]); HT.R_=(A,CO,lo,hi)
    v=np.array(kw.get('view',(-1.,-1.55,.62))); render(TR,CO,T_+'/dry_%s_a.png'%id,v); render(TR,CO,T_+'/dry_%s_b.png'%id,(.9,1.5,.8))
def looks(id,L):
    A,CO,lo,hi=HT.R_
    for n,aim,zoom,view in L[:4]:
        c=(lo+hi)/2+np.array([aim[0],aim[1],aim[2]-.5])*(hi-lo); R=max(hi-lo)/zoom*.75
        render(A,CO,T_+'/dry_%s_%s.png'%(id,n),view,700,lambda pr:(pr(c)-R,pr(c)+R))
HT.Town.finish=fin; HT.looks=looks
for id in ids: HT.ITEMS[id](id)
