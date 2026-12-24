# Small shapes and a small .glb writer, plain Python (no Blender). glTF axes: x right, y up, z toward the viewer. Metres.
import json,struct,math,io,numpy as np
from PIL import Image
V=lambda *a:np.array(a,float)
def unit(v): v=np.asarray(v,float); return v/np.maximum(np.linalg.norm(v,axis=-1,keepdims=True),1e-12)
class Mesh:
    """pieces of one node, kept apart by material"""
    def __init__(s): s.p={}
    def add(s,mat,pos,nor,uv,tri):
        q=s.p.setdefault(mat,dict(pos=[],nor=[],uv=[],tri=[],n=0)); q['pos'].append(np.asarray(pos,float).reshape(-1,3)); q['nor'].append(unit(np.asarray(nor,float).reshape(-1,3))); q['uv'].append(np.asarray(uv,float).reshape(-1,2)); q['tri'].append(np.asarray(tri,int).reshape(-1,3)+q['n']); q['n']+=len(q['pos'][-1])
    def poly(s,mat,pts,uv,nor=None):
        """flat convex face, counter-clockwise from the outside"""
        p=np.asarray(pts,float); n=np.cross(p[1]-p[0],p[2]-p[0]) if nor is None else nor; k=len(p); s.add(mat,p,np.tile(n,(k,1)),uv if np.ndim(uv)==2 else np.tile(uv,(k,1)),[(0,i,i+1) for i in range(1,k-1)])
    def grid(s,mat,P,UV,flip=False,nor=None):
        P=np.asarray(P,float); h,w=P.shape[:2]
        if nor is None: nor=np.cross(np.gradient(P,axis=1),np.gradient(P,axis=0)); nor=-nor if flip else nor
        i=np.arange(h*w).reshape(h,w); a,b,c,d=i[:-1,:-1].ravel(),i[:-1,1:].ravel(),i[1:,1:].ravel(),i[1:,:-1].ravel(); t=np.r_[np.c_[a,b,c],np.c_[a,c,d]]; t=t[:,::-1] if flip else t; s.add(mat,P.reshape(-1,3),nor.reshape(-1,3),np.broadcast_to(UV,(h,w,2)).reshape(-1,2),t)
    def lathe(s,mat,prof,seg=24,uv=None,at=(0,0,0),axis='z',flat=True,a0=0.,a1=math.tau):
        """prof [(r,h)] turned round an axis; outside = left of the direction of travel when r is to the right. uv(r,h,a,k)->(u,v) or a fixed pair"""
        ang=np.linspace(a0,a1,seg+1)
        for k,((r0,h0),(r1,h1)) in enumerate(zip(prof,prof[1:])):
            nr,nh=(h1-h0),-(r1-r0); c,z=np.cos(ang),np.sin(ang); mk=lambda r,h:np.stack([r*c,r*z,np.full_like(c,h)],1); P=np.stack([mk(r0,h0),mk(r1,h1)]); N=np.stack([np.stack([nr*c,nr*z,np.full_like(c,nh)],1)]*2)
            U=np.stack([[uv(r,h,a,k) if callable(uv) else uv for a in ang] for r,h in((r0,h0),(r1,h1))]) if uv is not None else np.zeros((2,seg+1,2))
            f=(lambda q:q) if axis=='z' else (lambda q:q[...,[0,2,1]]*[1,1,-1]) if axis=='y' else (lambda q:q[...,[2,0,1]]); s.grid(mat,f(P)+V(*at),U,flip=False,nor=f(N))
    def tube(s,mat,pts,r,seg=8,uv=(0,0),closed=False,caps=True):
        p=np.asarray(pts,float); n=len(p); t=unit(np.gradient(p,axis=0) if not closed else np.roll(p,-1,0)-np.roll(p,1,0)); u=np.zeros_like(p); a=V(0,0,1) if abs(t[0][2])<.9 else V(1,0,0); u[0]=unit(a-t[0]*(a@t[0]))
        for i in range(1,n): q=u[i-1]-t[i]*(u[i-1]@t[i]); u[i]=unit(q)
        w=np.cross(t,u); A=np.linspace(0,math.tau,seg+1); N=u[:,None]*np.cos(A)[None,:,None]+w[:,None]*np.sin(A)[None,:,None]; rr=np.broadcast_to(r,(n,)); P=p[:,None]+N*rr[:,None,None]
        if closed: P=np.concatenate([P,P[:1]]); N=np.concatenate([N,N[:1]])
        s.grid(mat,P,np.broadcast_to(uv,(*P.shape[:2],2)),flip=False,nor=N)
        if caps and not closed:
            for e,d in((0,-1),(-1,1)): q=P[e][:-1]; s.poly(mat,q if d>0 else q[::-1],uv,nor=t[e]*d)
    def slab(s,mat,out,z0,z1,b=.0,steps=3,front=None,back=None,side=(0,0),fmat=None,bmat=None):
        """a flat outline (counter-clockwise) with thickness and a rounded edge. front/back: function (x,y)->uv, or a fixed pair"""
        o=np.asarray(out,float); n=len(o); e=np.roll(o,-1,0)-o; en=unit(np.c_[e[:,1],-e[:,0]]); vn=en+np.roll(en,1,0); vn=vn/np.maximum((vn*en).sum(1,keepdims=True),.35); un=unit(vn)
        ring=[]; 
        for k in range(steps+1 if b>0 else 1): a=k/max(steps,1)*math.pi/2; ring.append((b*(1-math.sin(a)) if b>0 else 0,z0+b*(1-math.cos(a)) if b>0 else z0,math.sin(a) if b>0 else 1,-math.cos(a) if b>0 else 0))
        ring+=[(i,z0+z1-z,c,-d) for i,z,c,d in ring[::-1]]; P=np.stack([np.c_[o-vn*i,np.full(n,z)] for i,z,_,_ in ring]); N=np.stack([np.c_[un*c,np.full(n,d)] for _,_,c,d in ring]); P=np.concatenate([P,P[:,:1]],1); N=np.concatenate([N,N[:,:1]],1); s.grid(mat,P,np.broadcast_to(side,(*P.shape[:2],2)),flip=False,nor=N)
        T=ears(o)
        for q,nz,uv,m in((P[-1][:-1],1,front,fmat),(P[0][:-1],-1,back,bmat)): s.add(m or mat,q,np.tile((0,0,nz),(n,1)),[uv(x,y) if callable(uv) else (uv or side) for x,y,_ in q],T if nz>0 else T[:,::-1])
    def move(s,R=None,t=(0,0,0),k=1.):
        for q in s.p.values(): q['pos']=[(p*k@(np.eye(3) if R is None else R).T)+V(*t) for p in q['pos']]; q['nor']=[p@(np.eye(3) if R is None else R).T for p in q['nor']]
        return s
def rot(ax,deg): a=math.radians(deg); c,s=math.cos(a),math.sin(a); return np.array({'x':[[1,0,0],[0,c,-s],[0,s,c]],'y':[[c,0,s],[0,1,0],[-s,0,c]],'z':[[c,-s,0],[s,c,0],[0,0,1]]}[ax])
def ears(o):
    """cut a simple outline into triangles"""
    I=list(range(len(o))); T=[]; X=lambda a,b,c:(b[0]-a[0])*(c[1]-a[1])-(b[1]-a[1])*(c[0]-a[0])
    while len(I)>3:
        best=None
        for k in range(len(I)):
            a,b,c=I[k-1],I[k],I[(k+1)%len(I)]; A,B,C=o[a],o[b],o[c]
            if X(A,B,C)<=1e-14: continue
            if any(X(A,B,o[q])>=-1e-15 and X(B,C,o[q])>=-1e-15 and X(C,A,o[q])>=-1e-15 for q in I if q not in(a,b,c)): continue
            m=min(np.linalg.norm(A-B),np.linalg.norm(B-C)); 
            if best is None or np.linalg.norm(A-C)<best[0]: best=(np.linalg.norm(A-C),k,(a,b,c))
        if best is None: break
        T.append(best[2]); I.pop(best[1])
    if len(I)==3: T.append(tuple(I))
    return np.array(T)
def rrect(w,h,r,seg=5,cx=0,cy=0):
    P=[]
    for x,y,a in((1,-1,-90),(1,1,0),(-1,1,90),(-1,-1,180)):
        for k in range(seg+1): q=math.radians(a+90*k/seg); P.append((cx+x*(w/2-r)+r*math.cos(q),cy+y*(h/2-r)+r*math.sin(q)))
    return np.array(P)
def circ(r,n=24,cx=0,cy=0): a=np.arange(n)/n*math.tau; return np.c_[cx+r*np.cos(a),cy+r*np.sin(a)]
def weld(q,tol=1e-6):
    pos,nor,uv,tri=np.concatenate(q['pos']),np.concatenate(q['nor']),np.concatenate(q['uv']),np.concatenate(q['tri']); k=np.c_[np.round(pos/tol/20),np.round(nor*60),np.round(uv*8192)].astype(np.int64); _,f,inv=np.unique(k,axis=0,return_index=True,return_inverse=True); tri=inv.ravel()[tri]; tri=tri[(tri[:,0]!=tri[:,1])&(tri[:,1]!=tri[:,2])&(tri[:,0]!=tri[:,2])]; seen,ix=np.unique(tri.ravel(),return_index=True); o=seen[np.argsort(ix)]; mp=np.zeros(len(f),int); mp[o]=np.arange(len(o)); return pos[f][o],nor[f][o],uv[f][o],mp[tri]
def webp(im,q=80,**k): b=io.BytesIO(); im.save(b,'WEBP',quality=q,method=6,**k); return b.getvalue()
def write(path,nodes,mats,pics,quant=True,extras=None):
    """nodes {name: Mesh}; mats {name: dict(color,rough,metal,tex,nrm,ns,alpha,double,emit)}; pics {name: webp bytes}"""
    B=bytearray(); BV=[]; AC=[]
    def view(b,target=None):
        while len(B)%4: B.append(0)
        v=dict(buffer=0,byteOffset=len(B),byteLength=len(b)); target and v.update(target=target); B.extend(b); BV.append(v); return len(BV)-1
    def acc(a,ct,ty,target,**k): AC.append(dict(bufferView=view(a.tobytes(),target),componentType=ct,type=ty,count=len(a),**k)); return len(AC)-1
    mi={m:i for i,m in enumerate(mats)}; pi={p:i for i,p in enumerate(pics)}; ME=[]; ND=[]; tris=verts=0; ext={'EXT_texture_webp','KHR_mesh_quantization'}
    for n,m in nodes.items():
        P=[]
        for k,q in m.p.items():
            pos,nor,uv,tri=weld(q); tris+=len(tri); verts+=len(pos); N=np.zeros((len(pos),4),np.int8); N[:,:3]=np.round(nor*127); uv=np.clip(uv,0,1)
            if quant: Q=np.zeros((len(pos),4),np.int16); Q[:,:3]=np.round(pos*32767); BV_=None; i=acc(Q,5122,'VEC3',34962,normalized=True,min=[int(v) for v in Q[:,:3].min(0)],max=[int(v) for v in Q[:,:3].max(0)]); BV[AC[i]['bufferView']]['byteStride']=8
            else: Q=pos.astype(np.float32); i=acc(Q,5126,'VEC3',34962,min=[float(v) for v in Q.min(0)],max=[float(v) for v in Q.max(0)])
            j=acc(N,5120,'VEC3',34962,normalized=True); BV[AC[j]['bufferView']]['byteStride']=4; u=acc(np.round(uv*65535).astype(np.uint16),5123,'VEC2',34962,normalized=True); t=acc(tri.astype(np.uint16).ravel(),5123,'SCALAR',34963); P.append(dict(attributes=dict(POSITION=i,NORMAL=j,TEXCOORD_0=u),indices=t,material=mi[k]))
        ME.append(dict(name=n,primitives=P)); ND.append(dict(name=n,mesh=len(ME)-1))
    MT=[]
    for n,d in mats.items():
        pb=dict(baseColorFactor=[*d.get('color',(1,1,1)),d.get('opacity',1)],roughnessFactor=d.get('rough',.7),metallicFactor=d.get('metal',0)); m=dict(name=n,pbrMetallicRoughness=pb)
        if 'tex' in d: pb['baseColorTexture']=dict(index=pi[d['tex']])
        if 'nrm' in d: m['normalTexture']=dict(index=pi[d['nrm']],scale=d.get('ns',1))
        if d.get('alpha'): m['alphaMode']=d['alpha']
        if d.get('alpha')=='MASK': m['alphaCutoff']=.5
        if d.get('double'): m['doubleSided']=True
        if d.get('emit'): m['emissiveFactor']=list(d['emit'])
        MT.append(m)
    IM=[dict(name=n,mimeType='image/webp',bufferView=view(b)) for n,b in pics.items()]; top=len(ND); nm=path.replace('\\','/').split('/')[-1][:-4]; ND.append(dict(name=nm,children=list(range(top)),**(dict(extras=extras) if extras else {})))
    J=dict(asset=dict(version='2.0',generator='The Defender, canal/build/gl.py'),extensionsUsed=sorted(ext),extensionsRequired=sorted(ext),scene=0,scenes=[dict(nodes=[top])],nodes=ND,meshes=ME,materials=MT,accessors=AC,bufferViews=BV)
    if IM: J.update(images=IM,samplers=[dict(magFilter=9729,minFilter=9987,wrapS=33071,wrapT=33071)],textures=[dict(sampler=0,extensions=dict(EXT_texture_webp=dict(source=i))) for i in range(len(IM))])
    while len(B)%4: B.append(0)
    J['buffers']=[dict(byteLength=len(B))]; js=json.dumps(J,separators=(',',':')).encode(); js+=b' '*(-len(js)%4); d=struct.pack('<III',0x46546C67,2,28+len(js)+len(B))+struct.pack('<II',len(js),0x4E4F534A)+js+struct.pack('<II',len(B),0x004E4942)+bytes(B); open(path,'wb').write(d); al=np.concatenate([np.concatenate(q['pos']) for m in nodes.values() for q in m.p.values()]); print('%-12s %5.1f KB  %5d triangles  %5d points  size %s  middle %s  %s'%(nm,len(d)/1024,tris,verts,np.round(np.ptp(al,0)*1000).astype(int).tolist(),np.round((al.max(0)+al.min(0))/2*1000,1).tolist(),{k:len(v)//1024 for k,v in pics.items()}))
