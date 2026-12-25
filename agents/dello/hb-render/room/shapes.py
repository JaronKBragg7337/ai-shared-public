"""Shapes for HB Render scenes. Metres, z up. Every edge is rounded, every corner carries three small numbers:
wear (how much hands and years rub it, 0..1), open (how much sky it sees, filled in later) and one random number per piece.
A piece = dict(m=material name, P, N, U, F, W, r). Nothing here knows about any one scene."""
import numpy as np, math, json, struct
from mathutils import Vector
from mathutils.geometry import tessellate_polygon
RS=np.random.RandomState(7); PARTS=[]
def seed(k): global RS; RS=np.random.RandomState(k)
def nrm(v): v=np.asarray(v,float); return v/np.maximum(np.linalg.norm(v,axis=-1,keepdims=True),1e-12)
def rot(ax,deg):
    a=math.radians(deg); c,s=math.cos(a),math.sin(a); M=np.eye(4)
    i,j={'x':(1,2),'y':(2,0),'z':(0,1)}[ax]; M[i,i]=c; M[j,j]=c; M[i,j]=-s; M[j,i]=s; return M
def at(x=0,y=0,z=0,rx=0,ry=0,rz=0,s=1):
    M=np.eye(4); M[:3,3]=(x,y,z); S=np.diag([s,s,s,1.]) if np.isscalar(s) else np.diag([*s,1.]); return M@rot('z',rz)@rot('y',ry)@rot('x',rx)@S
def add(m,P,N,U,F,W=None,T=None,r=None,**k):
    P=np.asarray(P,float); N=nrm(N); n=len(P); T=np.eye(4) if T is None else T; A=T[:3,:3]
    P2=P@A.T+T[:3,3]; N2=nrm(<email>(A)); F=np.asarray(F,int)
    if np.linalg.det(A)<0: F=F[:,::-1]
    PARTS.append(dict(m=m,P=P2,N=N2,U=np.asarray(U,float)+RS.rand(2)*(0 if k.get('fixuv') else 7),F=F,W=np.zeros(n) if W is None else np.asarray(W,float),r=RS.rand() if r is None else r,thin=k.get('thin',False)))
    return PARTS[-1]
def boxuv(P,N,grain):
    """picture coordinates in metres: v runs along the grain"""
    g=grain; o=[i for i in range(3) if i!=g]; ax=np.abs(N).argmax(1); U=np.zeros((len(P),2)); U[:,1]=P[:,g]
    for i in range(3):
        k=ax==i
        if i==g: U[k,0]=P[k,o[0]]; U[k,1]=P[k,o[1]]
        else: j=[q for q in o if q!=i][0]; U[k,0]=P[k,j]+(i+1)*.37
    return U
def box(m,size,T=None,b=.003,grain=None,edge=None,r=None,wear=1.,seg=2):
    """a block with rounded edges, standing on z=0, centred in x and y"""
    h=np.array(size,float)/2; b=min(b,h.min()*.45); e=min(edge if edge else max(.010,b*2.2),(h-b).min()*.6); P=[];N=[];F=[];W=[]
    grain=int(np.argmax(size)) if grain is None else grain; ring={}
    for a in range(3):
        u,v=(a+1)%3,(a+2)%3
        for s in(-1,1):
            q=lambda i:[-h[i]+b,-h[i]+b+e,h[i]-b-e,h[i]-b]; o=len(P); qu,qv=q(u),q(v)
            for j in range(4):
                for i in range(4): p=np.zeros(3); p[a]=s*h[a]; p[u]=qu[i]; p[v]=qv[j]; P.append(p); n=np.zeros(3); n[a]=s; N.append(n); W.append(wear if(i in(0,3) or j in(0,3)) else 0.)
            for j in range(3):
                for i in range(3):
                    k=o+j*4+i; t=[(k,k+1,k+5),(k,k+5,k+4)]; F+=[x if s>0 else x[::-1] for x in t]
            ring[a,s]=o
    def corner(a,s,su,sv): return ring[a,s]+(3 if sv>0 else 0)*4+(3 if su>0 else 0)
    for a in range(3):                       # rounded strips along axis a, between faces u and v
        u,v=(a+1)%3,(a+2)%3
        for su in(-1,1):
            for sv in(-1,1):
                rows=[]
                for k in range(seg+1):
                    t=k/seg*math.pi/2
                    for sa in(-1,1):
                        n=np.zeros(3); n[u]=su*math.cos(t); n[v]=sv*math.sin(t); p=np.zeros(3); p[a]=sa*(h[a]-b); p[u]=su*(h[u]-b)+n[u]*b; p[v]=sv*(h[v]-b)+n[v]*b; rows.append(len(P)); P.append(p); N.append(n); W.append(wear)
                for k in range(seg):
                    i0,i1,j0,j1=rows[k*2],rows[k*2+1],rows[k*2+2],rows[k*2+3]; t=[(i0,i1,j1),(i0,j1,j0)]; F+=[x if su*sv<0 else x[::-1] for x in t]
    for sx in(-1,1):                         # corners
        for sy in(-1,1):
            for sz in(-1,1):
                S=np.array([sx,sy,sz]); o=len(P)
                for d in((1,0,0),(0,1,0),(0,0,1),(.577,.577,.577)): n=np.array(d)*S; P.append(S*(h-b)+n*b); N.append(n); W.append(wear)
                t=[(o,o+1,o+3),(o+1,o+2,o+3),(o+2,o,o+3)]; F+=[x if sx*sy*sz>0 else x[::-1] for x in t]
    P=np.array(P); N=np.array(N); U=boxuv(P,N,grain); P[:,2]+=h[2]; return add(m,P,N,U,F,W,T,r)
def soften(prof,b,seg=3):
    """round every sharp corner of an outline [(r,z)...]"""
    p=[np.array(q,float) for q in prof]; out=[(p[0],0.)]
    for i in range(1,len(p)-1):
        a,c,d=p[i-1],p[i],p[i+1]; u,v=a-c,d-c; lu,lv=np.linalg.norm(u),np.linalg.norm(v)
        if lu<1e-9 or lv<1e-9: continue
        u/=lu; v/=lv; ang=math.acos(np.clip(u@v,-1,1)); bend=math.pi-ang
        if bend<.30: out.append((c,0.)); continue
        k=min(b/math.tan(ang/2) if ang<math.pi-.01 else 0,lu*.45,lv*.45); s,e=c+u*k,c+v*k; cr=u[0]*v[1]-u[1]*v[0]
        for j in range(seg+1): t=j/seg; out.append(((1-t)**2*s+2*t*(1-t)*c+t*t*e,1. if cr>0 else 0.))
    out.append((p[-1],0.)); return out
def lathe(m,prof,T=None,n=40,b=.0015,r=None,wear=1.,uvs=1.):
    """spin an outline [(radius, z)...], bottom to top, around z"""
    q=soften(prof,b); R=np.array([a for a,_ in q]); w=np.array([c for _,c in q])*wear; d=np.gradient(R,axis=0); d[0]=R[1]-R[0]; d[-1]=R[-1]-R[-2]; d=nrm(d); L=np.r_[0,np.cumsum(np.linalg.norm(np.diff(R,axis=0),axis=1))]; k=len(R); th=np.arange(n+1)/n*2*math.pi; c,s=np.cos(th),np.sin(th)
    P=np.stack([np.outer(R[:,0],c),np.outer(R[:,0],s),np.outer(R[:,1],np.ones(n+1))],2).reshape(-1,3); N=np.stack([np.outer(d[:,1],c),np.outer(d[:,1],s),np.outer(-d[:,0],np.ones(n+1))],2).reshape(-1,3); rm=max(R[:,0].max(),1e-4)
    U=np.stack([np.tile(th*rm,k),np.repeat(L,n+1)],1)*uvs; F=[]
    for i in range(k-1):
        for j in range(n):
            a=i*(n+1)+j; e=a+n+1
            if R[i,0]>1e-7: F.append((a,a+1,e+1))
            if R[i+1,0]>1e-7: F.append((a,e+1,e))
    return add(m,P,N,U,F,np.repeat(w,n+1),T,r)
def rod(m,rad,length,T=None,n=24,b=.0012,**k): return lathe(m,[(0,0),(rad,0),(rad,length),(0,length)],T,n,b,**k)
def tube(m,path,rad,T=None,n=12,caps=True,r=None,wear=0.,flat=None):
    """a round bar along a path; rad = number or one per point; flat=(a,b) makes it a strap of that section"""
    X=np.asarray(path,float); k=len(X); R=np.broadcast_to(np.asarray(rad,float),(k,)); t=nrm(np.gradient(X,axis=0)); u=np.cross(t[0],[0,0,1.]); u=u if np.linalg.norm(u)>.05 else np.cross(t[0],[1.,0,0]); u=nrm(u); A=[]
    for i in range(k): u=nrm(u-t[i]*(u@t[i])); A.append(u)
    A=np.array(A); B=np.cross(t,A); th=np.arange(n+1)/n*2*math.pi; ca,sa=(1,1) if flat is None else flat; P=(X[:,None]+(A[:,None]*np.cos(th)[None,:,None]*ca+B[:,None]*np.sin(th)[None,:,None]*sa)*R[:,None,None]).reshape(-1,3); N=(A[:,None]*np.cos(th)[None,:,None]/ca+B[:,None]*np.sin(th)[None,:,None]/sa).reshape(-1,3); L=np.r_[0,np.cumsum(np.linalg.norm(np.diff(X,axis=0),axis=1))]; U=np.stack([np.tile(th*R.max(),k),np.repeat(L,n+1)],1); F=[]
    for i in range(k-1):
        for j in range(n): a=i*(n+1)+j; e=a+n+1; F+=[(a,a+1,e+1),(a,e+1,e)]
    P=list(P); N=list(N); U=list(U)
    if caps:
        for i,s in((0,-1),(k-1,1)):
            o=len(P); P.append(X[i]); N.append(t[i]*s); U.append((0,0))
            for j in range(n+1): P.append(P[i*(n+1)+j]); N.append(t[i]*s); U.append((math.cos(th[j])*R[i],math.sin(th[j])*R[i]))
            for j in range(n): F.append((o,o+1+j,o+2+j) if s>0 else (o,o+2+j,o+1+j))
    return add(m,P,N,U,F,np.full(len(P),wear),T,r)
def slab(m,poly,h,T=None,b=.0015,r=None,wear=1.,smooth=35,grain=1):
    """a flat outline [(x,y)...] counter-clockwise, h thick, with rounded edges"""
    Q=np.asarray(poly,float); n=len(Q); d=np.roll(Q,-1,0)-Q; d=nrm(d); en=np.stack([d[:,1],-d[:,0]],1); pn=np.roll(en,1,0); vn=nrm(en+pn); cs=np.maximum((vn*en).sum(1),.35); inn=Q-vn*(b/cs)[:,None]; P=[];N=[];F=[];W=[]
    tri=tessellate_polygon([[Vector((x,y,0)) for x,y in inn]])
    for z,s in((h,1),(0,-1)):
        o=len(P); P+=[(x,y,z) for x,y in inn]; N+=[(0,0,s)]*n; W+=[0.]*n
        for t in tri:
            a,c,e=(inn[i] for i in t); cw=(c[0]-a[0])*(e[1]-a[1])-(c[1]-a[1])*(e[0]-a[0]); t=t if cw>0 else t[::-1]; F.append(tuple(o+i for i in(t if s>0 else t[::-1])))
    lv=[(0,0.,-1.),(b*.3,-.7,-.7),(b,-1,0),(h-b,-1,0),(h-b*.3,-.7,.7),(h,0.,1.)]
    for i in range(n):                       # one strip per side, so sharp corners stay crisp and gentle ones stay smooth
        j=(i+1)%n; o=len(P); sm=lambda q:vn[q] if (en[q]@pn[q])>math.cos(math.radians(smooth)) else en[i]
        for q in(i,j):
            for z,ou,nz in lv: ho=(0 if nz in(-1.,1.) else(.7 if abs(nz)==.7 else 1.)); p=inn[q]+(Q[q]-inn[q])*(0 if ho==0 else(.7 if ho==.7 else 1.)); s=sm(q); P.append((*p,z)); N.append((s[0]*max(ho,.001),s[1]*max(ho,.001),nz if ho<1 else 0)); W.append(wear if ho<1 else wear*.4)
        for k in range(5): a=o+k; e=a+6; F+=[(a,e,e+1),(a,e+1,a+1)]
    P=np.array(P,float); return add(m,P,N,boxuv(P,nrm(N),grain),F,W,T,r)
def sheet(m,fn,nu,nv,T=None,r=None,uv=(1,1),W=None,**k):
    """a surface P(u,v) for u,v in 0..1"""
    u,v=np.meshgrid(np.linspace(0,1,nu),np.linspace(0,1,nv)); P=np.stack(fn(u,v),-1); du=np.gradient(P,axis=1); dv=np.gradient(P,axis=0); N=np.cross(du,dv).reshape(-1,3); F=[]
    i=(np.arange(nv-1)[:,None]*nu+np.arange(nu-1)).ravel(); F=np.concatenate([np.stack([i,i+1,i+nu+1],1),np.stack([i,i+nu+1,i+nu],1)]); return add(m,P.reshape(-1,3),N,np.stack([u*uv[0],v*uv[1]],-1).reshape(-1,2),F,None if W is None else np.broadcast_to(W(u,v),u.shape).ravel(),T,r,**k)
def spline(p,n,closed=False):
    """a smooth line through points"""
    p=np.asarray(p,float); q=np.vstack([p[-1],p,p[0],p[1]]) if closed else np.vstack([2*p[0]-p[1],p,2*p[-1]-p[-2]]); m=len(p) if closed else len(p)-1; out=[]
    for i in range(m):
        a,b,c,d=q[i:i+4]; t=np.linspace(0,1,n,endpoint=False)[:,None]; out.append(.5*((2*b)+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-a-3*c+d)*t**3))
    return np.vstack(out+([] if closed else [p[-1:]]))
def group(f,T):
    """run f, then move everything it made"""
    k=len(PARTS); f()
    for p in PARTS[k:]: A=T[:3,:3]; p['P']=p['P']@A.T+T[:3,3]; p['N']=nrm(p['N']@np.linalg.inv(A)); p['F']=p['F'][:,::-1] if np.linalg.det(A)<0 else p['F']
def see(parts,rays=20,far=.9,skip=(),grid=.009):
    """how open every corner is: 1 = nothing near, 0 = deep in a gap (dust and dirt collect there)"""
    from mathutils.bvhtree import BVHTree
    V=[];Fa=[];o=0
    for p in parts:
        if p['m'] in skip or p['thin']: continue
        V.append(p['P']); Fa.append(p['F']+o); o+=len(p['P'])
    V=np.vstack(V); Fa=np.vstack(Fa); t=BVHTree.FromPolygons(V.tolist(),Fa.tolist()); i=np.arange(rays)+.5; ph=math.pi*(1+5**.5)*i; ct=np.sqrt(1-i/rays); st=np.sqrt(1-ct**2); D=np.stack([st*np.cos(ph),st*np.sin(ph),ct],1)
    for p in parts:
        if p['m'] in skip: continue
        n=p['N']; a=np.where(np.abs(n[:,:1])<.9,[[1.,0,0]],[[0,1.,0]]); u=nrm(np.cross(a,n)); v=np.cross(n,u); O=np.zeros(len(n))
        key=np.column_stack([np.round(p['P']/grid),np.round(n*1.6)]).astype(np.int64); _,first,back=np.unique(key,axis=0,return_index=True,return_inverse=True); o=np.zeros(len(first))   # neighbours a few millimetres apart share one answer
        for j,q in enumerate(first):
            s=Vector(p['P'][q]+n[q]*.0015); g=0.
            for d in D: h=t.ray_cast(s,Vector(u[q]*d[0]+v[q]*d[1]+n[q]*d[2]),far); g+=1. if h[0] is None else (h[3]/far)**.6
            o[j]=g/rays
        O=o[back.ravel()]
        p['O']=O
def glb(parts,path):
    """one file, one mesh per material; the three numbers travel as COLOR_0 (wear, open, random)"""
    by={}
    for p in parts: by.setdefault(p['m'],[]).append(p)
    bin_=bytearray(); J=dict(asset=dict(version='2.0',generator='Heartbeat Observatory shapes.py',extras=dict(hbCorner=True)),scene=0,scenes=[dict(nodes=[])],nodes=[],meshes=[],materials=[],accessors=[],bufferViews=[],buffers=[])
    def put(a,ct,ty,tg):
        while len(bin_)%4: bin_.append(0)
        J['bufferViews'].append(dict(buffer=0,byteOffset=len(bin_),byteLength=a.nbytes,target=tg)); bin_.extend(a.tobytes()); e=dict(bufferView=len(J['bufferViews'])-1,componentType=ct,count=len(a),type=ty)
        if ty=='VEC3' and ct==5126: e['min']=a.min(0).tolist(); e['max']=a.max(0).tolist()
        if ct==5121: e['normalized']=True
        J['accessors'].append(e); return len(J['accessors'])-1
    up=lambda a:np.stack([a[:,0],a[:,2],-a[:,1]],1).astype('<f4'); tot=0
    for m,L in by.items():
        P=np.vstack([p['P'] for p in L]); N=np.vstack([p['N'] for p in L]); U=np.vstack([p['U'] for p in L]); C=np.vstack([np.stack([p['W'],p.get('O',np.ones(len(p['P']))),np.full(len(p['P']),p['r']),np.ones(len(p['P']))],1) for p in L]); o=0; F=[]
        for p in L: F.append(p['F']+o); o+=len(p['P'])
        F=np.vstack(F).astype('<u4'); tot+=len(F); i=len(J['materials']); J['materials'].append(dict(name=m,pbrMetallicRoughness=dict(metallicFactor=0,roughnessFactor=.6)))
        J['meshes'].append(dict(name=m,primitives=[dict(attributes=dict(POSITION=put(up(P),5126,'VEC3',34962),NORMAL=put(up(N),5126,'VEC3',34962),TEXCOORD_0=put((U*[1,-1]).astype('<f4'),5126,'VEC2',34962),COLOR_0=put((np.clip(C,0,1)*255+.5).astype('u1'),5121,'VEC4',34962)),indices=put(F.reshape(-1),5125,'SCALAR',34963),material=i)])); J['nodes'].append(dict(mesh=i,name=m)); J['scenes'][0]['nodes'].append(i)
    while len(bin_)%4: bin_.append(0)
    J['buffers']=[dict(byteLength=len(bin_))]; j=json.dumps(J,separators=(',',':')).encode(); j+=b' '*(-len(j)%4)
    open(path,'wb').write(struct.pack('<III',0x46546C67,2,28+len(j)+len(bin_))+struct.pack('<II',len(j),0x4E4F534A)+j+struct.pack('<II',len(bin_),0x4E4942)+bytes(bin_)); return tot
