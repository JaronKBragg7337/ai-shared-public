# The Mall: a finished person GLB in, a light one out. No motions inside (they are shared, see moves.py), 20 bones, whole numbers for positions and pictures,
# and a few body measures the browser needs to set feet on the floor and hands on handlebars.
#   python light.py in.glb out.glb            read(path) gives the arrays to other scripts
import sys,json,struct,math,numpy as np
CT={5120:np.int8,5121:np.uint8,5122:np.int16,5123:np.uint16,5125:np.uint32,5126:np.float32}; NC={'SCALAR':1,'VEC2':2,'VEC3':3,'VEC4':4,'MAT4':16}
BONES=['pelvis','spine_01','spine_02','spine_03','neck_01','head']+[b+s for s in('_l','_r') for b in('clavicle','upperarm','lowerarm','hand')]+[b+s for s in('_l','_r') for b in('thigh','calf','foot')]
PAR={'spine_01':'pelvis','spine_02':'spine_01','spine_03':'spine_02','neck_01':'spine_03','head':'neck_01',**{b+s:p+(s if p!='spine_03' and p!='pelvis' else '') for s in('_l','_r') for b,p in(('clavicle','spine_03'),('upperarm','clavicle'),('lowerarm','upperarm'),('hand','lowerarm'),('thigh','pelvis'),('calf','thigh'),('foot','calf'))}}
def qm(q): x,y,z,w=q; return np.array([[1-2*(y*y+z*z),2*(x*y-z*w),2*(x*z+y*w)],[2*(x*y+z*w),1-2*(x*x+z*z),2*(y*z-x*w)],[2*(x*z-y*w),2*(y*z+x*w),1-2*(x*x+y*y)]])
def mq(m):
    t=np.trace(m)
    if t>0: s=math.sqrt(t+1)*2; q=[(m[2,1]-m[1,2])/s,(m[0,2]-m[2,0])/s,(m[1,0]-m[0,1])/s,s/4]
    else:
        i=int(np.argmax(np.diag(m))); j,k=(i+1)%3,(i+2)%3; s=math.sqrt(max(1e-12,1+m[i,i]-m[j,j]-m[k,k]))*2; q=[0]*4; q[i]=s/4; q[3]=(m[k,j]-m[j,k])/s; q[j]=(m[j,i]+m[i,j])/s; q[k]=(m[k,i]+m[i,k])/s
    q=np.array(q); return q/np.linalg.norm(q)
def glb(path):
    d=open(path,'rb').read(); jl=struct.unpack('<I',d[12:16])[0]; J=json.loads(d[20:20+jl]); B=d[28+jl:]
    def acc(i):
        a=J['accessors'][i]; bv=J['bufferViews'][a['bufferView']]; dt=np.dtype(CT[a['componentType']]); n=NC[a['type']]; st=bv.get('byteStride') or dt.itemsize*n; o=bv.get('byteOffset',0)+a.get('byteOffset',0); raw=np.frombuffer(B,np.uint8,st*(a['count']-1)+dt.itemsize*n,o); ix=(np.arange(a['count'])[:,None]*st+np.arange(dt.itemsize*n)).ravel(); v=raw[ix].view(dt).reshape(a['count'],n)
        return v.astype(np.float64)/np.iinfo(dt).max if a.get('normalized') else v.copy()
    return J,acc
def read(path):
    """pos, nor, uv, w (verts x 20 bones), idx, P (joint places), R (joint turns, 3x3), all standing at rest in metres: x = their left, y up, z = where they face"""
    J,acc=glb(path); N=J['nodes']; par={c:i for i,n in enumerate(N) for c in n.get('children',[])}
    def loc(n):
        m=np.eye(4)
        if 'matrix' in n: return np.array(n['matrix']).reshape(4,4).T
        m[:3,:3]=qm(n.get('rotation',[0,0,0,1]))*np.array(n.get('scale',[1,1,1])); m[:3,3]=n.get('translation',[0,0,0]); return m
    def world(i): m=loc(N[i]); return world(par[i])@m if i in par else m
    sk=J['skins'][0]; W={N[j]['name']:world(j) for j in sk['joints']}; I=acc(sk['inverseBindMatrices']).reshape(-1,4,4).transpose(0,2,1); p=J['meshes'][0]['primitives'][0]; at=p['attributes']; pos=acc(at['POSITION']).astype(float); nor=acc(at['NORMAL']).astype(float); uv=acc(at['TEXCOORD_0']).astype(float); jo=acc(at['JOINTS_0']).astype(int); we=acc(at['WEIGHTS_0']).astype(float); idx=acc(p['indices']).ravel().astype(int)
    M=np.stack([W[N[j]['name']]@I[k] for k,j in enumerate(sk['joints'])]); we/=we.sum(1,keepdims=True); S=(M[jo]*we[...,None,None]).sum(1); ph=np.c_[pos,np.ones(len(pos))]; pos=np.einsum('nij,nj->ni',S,ph)[:,:3]; nor=np.einsum('nij,nj->ni',S[:,:3,:3],nor); nor/=np.maximum(np.linalg.norm(nor,axis=1,keepdims=True),1e-9)
    nm=[N[j]['name'] for j in sk['joints']]; w=np.zeros((len(pos),len(BONES)))
    for k in range(4):
        for a,n in enumerate(nm):
            m=jo[:,k]==a
            if m.any():
                b=n if n in BONES else 'pelvis'
                if n not in BONES and we[m,k].max()>.01: print('! weight on',n)
                w[m,BONES.index(b)]+=we[m,k]
    P=np.stack([W[b][:3,3] for b in BONES]); R=np.stack([qm(mq(W[b][:3,:3]/np.linalg.norm(W[b][:3,:3],axis=0))) for b in BONES]); return dict(pos=pos,nor=nor,uv=uv,w=w,idx=idx,P=P,R=R,J=J)
def measure(A):
    P=A['P']; pos=A['pos']; dom=A['w'].argmax(1); i=BONES.index; r=lambda v:[round(float(x),4) for x in v]; out={}
    for s in 'lr':
        f=pos[(dom==i('foot_'+s))|((dom==i('calf_'+s))&(pos[:,1]<P[i('foot_'+s)][1]))]-P[i('foot_'+s)]; pick=set()
        for a in range(-70,71,10):
            for b in (-14,0,14): u=np.array([math.sin(math.radians(b)),-math.cos(math.radians(a)),math.sin(math.radians(a))]); pick.add(int((f@u).argmax()))
        out['sole_'+s]=[r(f[k]) for k in sorted(pick)]; lo,hi=f[:,2].min(),f[:,2].max(); bz=lo+(hi-lo)*.70; near=f[abs(f[:,2]-bz)<.02]; out['ball_'+s]=r([(near[:,0].min()+near[:,0].max())/2,near[:,1].min(),bz])
    body=np.isin(dom,[i(b) for b in('pelvis','spine_01','spine_02','spine_03','thigh_l','thigh_r')]); hy=P[i('thigh_l')][1]; lev=lambda a,b,m=body:pos[m&(pos[:,1]>a)&(pos[:,1]<b)]
    out['hipw']=round(float(np.percentile(np.abs(lev(hy-.16,hy+.10)[:,0]),98)),4); th=lev(hy-.16,hy-.03); out['butt']=round(float(P[i('thigh_l')][2]-np.percentile(th[:,2],3)),4); sz=P[i('spine_02')][2]
    out['belly']=round(float(np.percentile(lev(hy+.06,hy+.24)[:,2],97)-sz),4); cy=P[i('spine_03')][1]; ch=lev(cy+.02,cy+.20); ch=ch[abs(ch[:,0])<.14]; out['chest']=round(float(np.percentile(ch[:,2],97)-sz),4); out['tall']=round(float(pos[:,1].max()-min(P[i('foot_l')][1]+out['sole_l'][k][1] for k in range(len(out['sole_l'])))),4); return out
def write(A,path,extra=None):
    pos,P,R=A['pos'],A['P'],A['R']; lo=pos.min(0); sc=float((pos.max(0)-lo).max())/65535; out=bytearray(); V=[]; AC=[]
    def put(b,ct,ty,n,target=None,stride=None,**k):
        while len(out)%4: out.append(0)
        v=dict(buffer=0,byteOffset=len(out),byteLength=len(b)); target and v.update(target=target); stride and v.update(byteStride=stride); out.extend(b); V.append(v); AC.append(dict(bufferView=len(V)-1,componentType=ct,type=ty,count=n,**k)); return len(AC)-1
    n=len(pos); q=np.zeros((n,4),np.uint16); q[:,:3]=np.round((pos-lo)/sc); nq=np.zeros((n,4),np.int8); nq[:,:3]=np.round(A['nor']*127); uq=np.round(np.clip(A['uv'],0,1)*65535).astype(np.uint16)
    o=np.argsort(-A['w'],1)[:,:4]; ww=np.take_along_axis(A['w'],o,1); ww/=ww.sum(1,keepdims=True); wq=np.floor(ww*255).astype(int); wq[:,0]+=255-wq.sum(1); o=np.where(wq>0,o,0)
    # the same corner written twice is written once; then corners are put in the order they are drawn
    key=np.concatenate([q[:,:3],nq[:,:3].astype(int)//6,uq//24],1); _,first,inv=np.unique(key,axis=0,return_index=True,return_inverse=True); idx=first[inv.ravel()][A['idx']]; tri=idx.reshape(-1,3); tri=tri[(tri[:,0]!=tri[:,1])&(tri[:,1]!=tri[:,2])&(tri[:,0]!=tri[:,2])]; seen,ix=np.unique(tri.ravel(),return_index=True); order=seen[np.argsort(ix)]; mp=np.zeros(n,int); mp[order]=np.arange(len(order)); tri=mp[tri]; q,nq,uq,o,wq=[a[order] for a in(q,nq,uq,o,wq)]; n=len(order)
    at=dict(POSITION=put(q.tobytes(),5123,'VEC3',n,34962,8,min=[int(v) for v in q[:,:3].min(0)],max=[int(v) for v in q[:,:3].max(0)]),NORMAL=put(nq.tobytes(),5120,'VEC3',n,34962,4,normalized=True),TEXCOORD_0=put(uq.tobytes(),5123,'VEC2',n,34962,normalized=True),JOINTS_0=put(o.astype(np.uint8).tobytes(),5121,'VEC4',n,34962),WEIGHTS_0=put(wq.astype(np.uint8).tobytes(),5121,'VEC4',n,34962,normalized=True)); ii=put(tri.astype(np.uint16).tobytes(),5123,'SCALAR',tri.size,34963)
    D=np.diag([sc,sc,sc,1.]); D[:3,3]=lo; ib=[]
    for k in range(len(BONES)): m=np.eye(4); m[:3,:3]=R[k].T; m[:3,3]=-R[k].T@P[k]; ib.append((m@D).T)
    im=put(np.array(ib,np.float32).tobytes(),5126,'MAT4',len(BONES)); nodes=[]
    for k,b in enumerate(BONES):
        p=BONES.index(PAR[b]) if b in PAR else None; t=P[k] if p is None else R[p].T@(P[k]-P[p]); rot=R[k] if p is None else R[p].T@R[k]; nd=dict(name=b,translation=[round(float(v),6) for v in t],rotation=[round(float(v),7) for v in mq(rot)]); c=[BONES.index(x) for x in BONES if PAR.get(x)==b]; c and nd.update(children=c); nodes.append(nd)
    nodes+= [dict(name='skin',mesh=0,skin=0),dict(name='person',children=[0,len(BONES)],extras={**measure(A),**(extra or {})})]
    J=dict(asset=dict(version='2.0',generator='the-mall light.py'),extensionsUsed=['KHR_mesh_quantization'],extensionsRequired=['KHR_mesh_quantization'],scene=0,scenes=[dict(nodes=[len(BONES)+1])],nodes=nodes,skins=[dict(joints=list(range(len(BONES))),inverseBindMatrices=im,skeleton=0)],meshes=[dict(primitives=[dict(attributes=at,indices=ii)])],accessors=AC,bufferViews=V)
    while len(out)%4: out.append(0)
    J['buffers']=[dict(byteLength=len(out))]; js=json.dumps(J,separators=(',',':')).encode(); js+=b' '*(-len(js)%4); open(path,'wb').write(struct.pack('<III',0x46546C67,2,28+len(js)+len(out))+struct.pack('<II',len(js),0x4E4F534A)+js+struct.pack('<II',len(out),0x004E4942)+bytes(out)); return n,tri.shape[0],len(js)+len(out)+28
if __name__=='__main__':
    A=read(sys.argv[1]); print(sys.argv[1].split('/')[-1],*write(A,sys.argv[2]),json.dumps({k:v for k,v in measure(A).items() if 'sole' not in k}))
