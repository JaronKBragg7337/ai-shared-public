# See the finished people without the graphics card: reads <who>.glb + <who>.webp exactly the way the page does (clips in the rig's extras, 30 pictures a
# second, straight blend between them) and draws them with plain sun and sky.
#   python look.py out.jpg strip p0:run,p0:climb [side,front] [n=8]      one clip as a strip of n pictures, one row a view
#   python look.py out.jpg sheet p0,p1,p2 front,q,side,back [clip=stand] [ph=0]
#   python look.py out.jpg face p0,p1
import sys,os,json,struct,math; sys.dont_write_bytecode=True
import numpy as np; from PIL import Image,ImageDraw
HERE=os.path.dirname(os.path.abspath(__file__)).replace('\\','/'); SITE=HERE+'/../../site/lab/trike-battles/a/people/'
CT={5120:np.int8,5121:np.uint8,5122:np.int16,5123:np.uint16,5125:np.uint32,5126:np.float32}; NC=dict(SCALAR=1,VEC2=2,VEC3=3,VEC4=4,MAT4=16)
def qm(q):
    x,y,z,w=q[...,0],q[...,1],q[...,2],q[...,3]; return np.stack([1-2*(y*y+z*z),2*(x*y-z*w),2*(x*z+y*w),2*(x*y+z*w),1-2*(x*x+z*z),2*(y*z-x*w),2*(x*z-y*w),2*(y*z+x*w),1-2*(x*x+y*y)],-1).reshape(q.shape[:-1]+(3,3))
class Glb:
    def __init__(s,path):
        d=open(path,'rb').read(); s.kb=len(d)/1024; jl=struct.unpack('<I',d[12:16])[0]; J=s.J=json.loads(d[20:20+jl]); B=d[28+jl:]
        def rd(i):
            a=J['accessors'][i]; bv=J['bufferViews'][a['bufferView']]; dt=np.dtype(CT[a['componentType']]); n=NC[a['type']]; o=bv.get('byteOffset',0)+a.get('byteOffset',0); st=bv.get('byteStride') or dt.itemsize*n; c=a['count']
            r=np.frombuffer(B,np.uint8,st*(c-1)+dt.itemsize*n,o); r=r[(np.arange(c)[:,None]*st+np.arange(dt.itemsize*n)).ravel()].view(dt).reshape(c,n)
            if a.get('normalized'): r=np.maximum(r.astype('f8')/np.iinfo(dt).max,-1)
            return r
        s.nodes=J['nodes']; n=len(s.nodes); s.par=[-1]*n
        for i,nd in enumerate(s.nodes):
            for c in nd.get('children',[]): s.par[c]=i
        s.T=np.array([nd.get('translation',[0,0,0]) for nd in s.nodes],float); s.Q=np.array([nd.get('rotation',[0,0,0,1]) for nd in s.nodes],float); s.S=np.array([nd.get('scale',[1,1,1]) for nd in s.nodes],float)
        mi=next(i for i,nd in enumerate(s.nodes) if 'mesh' in nd); pr=J['meshes'][s.nodes[mi]['mesh']]['primitives'][0]; A=pr['attributes']; s.V=rd(A['POSITION']).astype(float); s.N=rd(A['NORMAL']).astype(float); s.U=rd(A['TEXCOORD_0']).astype(float); s.W=rd(A['WEIGHTS_0']).astype(float); s.Jn=rd(A['JOINTS_0']).astype(int); s.F=rd(pr['indices']).astype(int).reshape(-1,3); sk=J['skins'][s.nodes[mi]['skin']]; s.joints=sk['joints']; s.IB=rd(sk['inverseBindMatrices']).reshape(-1,4,4).transpose(0,2,1).astype(float)
        ri=next(i for i,nd in enumerate(s.nodes) if 'clips' in nd.get('extras',{})); s.ex=s.nodes[ri]['extras']; s.clips={c[0]:dict(s=c[1],n=c[2],secs=c[3],loop=c[4]) for c in (json.loads(s.ex['clips']) if isinstance(s.ex['clips'],str) else s.ex['clips'])}; s.tr=[]
        an=J['animations'][0]
        for c in an['channels']: sm=an['samplers'][c['sampler']]; s.tr.append((c['target']['node'],c['target']['path'],rd(sm['input'])[:,0].astype(float),rd(sm['output']).astype(float)))
        s.frames=max(len(t[2]) for t in s.tr); s.order=[]; seen=set()
        def go(i): s.order.append(i); [go(c) for c in s.nodes[i].get('children',[])]
        [go(i) for i in range(n) if s.par[i]<0]
        s.name={nd.get('name'):i for i,nd in enumerate(s.nodes)}
    def world(s,clip,p):
        C=s.clips[clip]
        if C['loop']: q=(p%1)*C['n']; a=int(q)%C['n']; b=(a+1)%C['n']; f=q-int(q)
        else: q=min(1,max(0,p))*(C['n']-1); a=int(q); b=min(C['n']-1,a+1); f=q-a
        a+=C['s']; b+=C['s']; T,Q=s.T.copy(),s.Q.copy()
        for nd,path,t,o in s.tr:
            if path=='scale': continue
            va,vb=[(o[0] if len(t)==1 else np.array([np.interp(k/30,t,o[:,j]) for j in range(o.shape[1])]) if len(t)<s.frames else o[min(k,len(o)-1)]) for k in(a,b)]
            if path=='rotation':
                if va@vb<0: vb=-vb
                v=va+(vb-va)*f; Q[nd]=v/np.linalg.norm(v)
            else: T[nd]=va+(vb-va)*f
        M=np.zeros((len(T),4,4)); R=qm(Q)
        for i in s.order:
            m=np.eye(4); m[:3,:3]=R[i]*s.S[i]; m[:3,3]=T[i]; M[i]=m if s.par[i]<0 else M[s.par[i]]@m
        return M
    def pose(s,clip,p):
        M=s.world(clip,p); K=M[s.joints]@s.IB; A=np.einsum('vk,vkij->vij',s.W,K[s.Jn]); return np.einsum('vij,vj->vi',A[:,:3,:3],s.V)+A[:,:3,3],np.einsum('vij,vj->vi',A[:,:3,:3],s.N)
s2l=lambda a:np.where(a<=.04045,a/12.92,((np.maximum(a,0)+.055)/1.055)**2.4); l2s=lambda a:np.where(a<=.0031308,a*12.92,1.055*np.power(np.maximum(a,1e-8),1/2.4)-.055)
def frags(X,z,F,W,H):
    """all dots of all triangles: which triangle, three weights, place on the picture"""
    P=X[F]; lo=np.maximum(np.floor(P.min(1)).astype(int),0); hi=np.minimum(np.ceil(P.max(1)).astype(int)+1,[W,H]); ok=((hi-lo)>0).all(1)&(z[F]>.05).all(1); D=(P[:,1,0]-P[:,0,0])*(P[:,2,1]-P[:,0,1])-(P[:,2,0]-P[:,0,0])*(P[:,1,1]-P[:,0,1]); ok&=np.abs(D)>1e-6; out=[]; sz=(hi-lo).max(1); last=0
    for S in(3,6,12,24,48,96,200,500,1200):
        ix=np.where(ok&(sz>last)&(sz<=S))[0]; last=S
        for ch in np.array_split(ix,max(1,len(ix)*S*S//3000000+1)):
            if not len(ch): continue
            g=np.arange(S); x=lo[ch,0,None,None]+g[None,None,:]; y=lo[ch,1,None,None]+g[None,:,None]; a,b,c=[P[ch,i][:,None,None] for i in range(3)]; d=D[ch][:,None,None]; fx,fy=x+.5,y+.5
            w1=((fx-a[...,0])*(c[...,1]-a[...,1])-(c[...,0]-a[...,0])*(fy-a[...,1]))/d; w2=((b[...,0]-a[...,0])*(fy-a[...,1])-(fx-a[...,0])*(b[...,1]-a[...,1]))/d; w0=1-w1-w2; m=(w0>=-1e-5)&(w1>=-1e-5)&(w2>=-1e-5)&(x<W)&(y<H); i,j,k=np.where(m); out.append((ch[i],np.stack([w0[m],w1[m],w2[m]],-1),(y+0*x)[m],(x+0*y)[m]))
    if not out: return np.zeros(0,int),np.zeros((0,3)),np.zeros(0,int),np.zeros(0,int)
    return [np.concatenate([o[i] for o in out]) for i in range(4)]
SUN=np.array([-.5,.75,.6]); SUN=SUN/np.linalg.norm(SUN)
def box(x0,y0,z0,x1,y1,z1):
    c=np.array([[x,y,z] for x in(x0,x1) for y in(y0,y1) for z in(z0,z1)],float); q=[(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)]; V,F,N=[],[],[]
    for f in q: v=c[list(f)]; n=np.cross(v[1]-v[0],v[2]-v[0]); n/=np.linalg.norm(n); n=n if n@(v.mean(0)-c.mean(0))>0 else -n; o=len(V)*4; V.append(v); N.append(np.tile(n,(4,1))); F+=[(o,o+1,o+2),(o,o+2,o+3)]
    return np.concatenate(V),np.array(F),np.concatenate(N)
def draw(parts,W,H,yaw,pit,dist,target,fov=30,floor=None,ss=2,bg=(.80,.80,.77)):
    """parts: (V,N,F,U,tex) or (V,N,F,None,colour)"""
    W*=ss; H*=ss; t=np.array(target,float); fw=np.array([math.sin(yaw)*math.cos(pit),math.sin(pit),math.cos(yaw)*math.cos(pit)]); eye=t+fw*dist; r=np.cross([0,1,0],fw); r/=np.linalg.norm(r); u=np.cross(fw,r); fo=H/2/math.tan(math.radians(fov/2)); img=np.tile(s2l(np.array(bg)),(H*W,1)); zb=np.full(H*W,1e9)
    pr=lambda V:(lambda q:(np.stack([W/2+q@r/np.maximum(-(q@fw),1e-3)*fo,H/2-q@u/np.maximum(-(q@fw),1e-3)*fo],-1),-(q@fw)))(V-eye)
    if floor is not None:
        gx,gy=np.meshgrid(np.arange(W)+.5,np.arange(H)+.5); d=(-fw[None]*1.+((gx.ravel()-W/2)/fo)[:,None]*r-((gy.ravel()-H/2)/fo)[:,None]*u); k=(floor-eye[1])/np.where(np.abs(d[:,1])<1e-6,1e-6,d[:,1]); hit=(k>0)&(k<60); p=eye+d*k[:,None]; g=(np.abs((p[:,0]/.2)%1-.5)>.47)|(np.abs((p[:,2]/.2)%1-.5)>.47); c=np.where(g[:,None],.30,.40)*np.array([1,.96,.88]); fade=np.clip(1-np.hypot(p[:,0]-t[0],p[:,2]-t[2])/4,0,1)[:,None]; img=np.where(hit[:,None],c*fade+img*(1-fade),img); zb=np.where(hit,k,1e9)
        for V,N,F,U,T in parts:          # a plain sun shadow on the floor
            k_=np.maximum(V[:,1]-floor,0)/SUN[1]; X,z=pr(V-SUN*k_[:,None]*1.0+np.array([0,0,0])); ti,w,y,x=frags(X,z,F,W,H); i=y*W+x; m=np.zeros(H*W,bool); m[i]=True; m&=hit&(zb<1e8); img[m]*=.55; zb2=zb
            hit&=~m
    for V,N,F,U,T in parts:
        X,z=pr(V); ti,w,y,x=frags(X,z,F,W,H)
        if not len(ti): continue
        zf=z[F[ti]]; iz=(w/zf).sum(1); zz=1/iz; w=w/zf*zz[:,None]
        if U is not None: uv=np.einsum('nk,nkj->nj',w,U[F[ti]]); n=T.shape[0]; tx=T[np.clip((uv[:,1]*n).astype(int),0,n-1),np.clip((uv[:,0]*n).astype(int),0,n-1)]; k=tx[:,3]>.4
        else: tx=np.tile(np.array([*T,1.]),(len(ti),1)); k=np.ones(len(ti),bool)
        i=(y*W+x)[k]; zz=zz[k]; tx=tx[k]; nn=np.einsum('nk,nkj->nj',w[k],N[F[ti[k]]]); nn/=np.maximum(np.linalg.norm(nn,axis=1,keepdims=True),1e-9); o=np.lexsort((-zz,)); i,zz,tx,nn=i[o],zz[o],tx[o],nn[o]; best=np.full(H*W,-1); best[i]=np.arange(len(i)); s_=np.where(best>=0)[0]; b=best[s_]; q=zz[b]<zb[s_]; s_,b=s_[q],b[q]; zb[s_]=zz[b]; nn=nn[b]; vd=fw; nn=np.where((nn@vd)[:,None]<-.25,-nn,nn)
        L=np.clip(nn@SUN,0,1)[:,None]*np.array([1,.91,.76])*2.2+((.5+.5*nn[:,1:2])*np.array([.95,.97,1.0])+(.5-.5*nn[:,1:2])*np.array([.50,.42,.34]))*.85; img[s_]=tx[b,:3]*L*.47
    a=img.reshape(H//ss,ss,W//ss,ss,3).mean((1,3)); a=a*(2.51*a+.03)/(a*(2.43*a+.59)+.14)*1.12; return Image.fromarray((np.clip(l2s(a),0,1)*255).astype('u1'))
def tex(who):
    a=np.asarray(Image.open(SITE+who+'.webp').convert('RGBA'),'f4')/255; return np.dstack([s2l(a[...,:3]),a[...,3]])
def props(clip):
    """what a move touches, as plain blocks (page axes)"""
    b=[]
    if clip=='climb': b=[box(-.20,-1,.27,-.17,3.2,.30),box(.17,-1,.27,.20,3.2,.30)]          # rungs are added per picture, they move
    if clip in('drive','sit'): b=[box(-.24,.10,-.54,.24,.46,-.12),box(-.24,.46,-.60,.24,.95,-.53)]+([box(-.355,.10,0,-.325,1.06,.03),box(.325,.10,0,.355,1.06,.03)] if clip=='drive' else [])
    if clip in('sleep','wake'): b=[box(-.41,-.18,-.98,.45,0,1.0)]+([box(-.41,.80,-.98,.45,.95,1.0),box(-.46,.72,-.4,-.44,1.0,.95)] if clip=='wake' else [])
    if clip=='pry': b=[box(-.5,0,.62,.5,.98,1.1)]
    if clip=='crouch': b=[box(-.40,0,.36,.40,.05,.91),box(-.40,0,.36,.40,.50,.38),box(-.40,0,.89,.40,.50,.91),box(-.40,0,.36,-.38,.50,.91),box(.38,0,.36,.40,.50,.91)]
    if clip=='gunner': b=[box(-.10,.9,.52,.10,1.25,1.2),box(-.235,1.08,.405,-.205,1.22,.435),box(.205,1.08,.405,.235,1.22,.435),box(-.05,0,.6,.05,.9,.7)]
    return b
LIFT=dict(climb=.6)
def floor_of(clip): return None if clip=='climb' else -.5 if clip in('sleep','wake') else 0.
VIEW=dict(front=0,side=math.pi/2,back=math.pi,q=.7,lside=-math.pi/2,bq=2.4,top=.0)
def held(G,who,clip,p):
    f=SITE+'hands.json'
    if clip not in('swing','pry') or not os.path.exists(f): return []
    h=json.load(open(f)).get(who); M=G.world(clip,p)[G.name['hand_r']]; R=qm(np.array(h['turn'])); a=np.array(h['grip']); bs=[box(-.012,-.09,-.012,.012,.40,.012),box(-.035,.40,-.012,.035,.47,.012)] if clip=='swing' else [box(-.012,-.07,-.012,.012,.62,.012),box(-.012,.60,-.012,.012,.66,.035)]
    return [((v@R.T+a)@M[:3,:3].T+M[:3,3],n@R.T@M[:3,:3].T,f_,None,(.30,.31,.33)) for v,f_,n in bs]
def shot(G,T,clip,p,view,W=230,H=400,dist=None,target=None,pr=True,fov=30,who=None):
    V,N=G.pose(clip,p); P=held(G,who,clip,p) if who else []; hg=1.0
    if pr: P+=[(v,n,f,None,(.32,.24,.16)) for v,f,n in props(clip)]
    if clip=='climb' and pr:
        for k in range(-3,9): y=k*.3-(p*.6)%.3; v,f,n=box(-.17,y-.013,.272,.17,y+.013,.298); P.append((v,n,f,None,(.35,.35,.36)))
    lie=clip in('sleep','wake','down'); tg=target or ((0,.05,-.1) if clip in('sleep','wake') else (0,.65,-.6) if lie else (0,.95,0)); d=dist or (4.4 if clip!='down' else 5.6); pit=.12
    if view=='top': pit=1.2
    return draw([*P,(V,N,G.F,G.U,T)],W,H,VIEW[view],pit,d,tg,fov,floor_of(clip))
def grid(rows,path,labels=None):
    w=sum(i.size[0] for i in rows[0]); h=sum(r[0].size[1] for r in rows); im=Image.new('RGB',(max(sum(i.size[0] for i in r) for r in rows),h),'white'); y=0; d=ImageDraw.Draw(im)
    for j,r in enumerate(rows):
        x=0
        for i in r: im.paste(i,(x,y)); x+=i.size[0]
        if labels: d.text((4,y+3),labels[j],fill=(20,20,20))
        y+=r[0].size[1]
    im.save(path,quality=90); print(path,im.size)
def job(a):
    who,clip,p,v,kw=a; G=Glb(SITE+who+'.glb'); return shot(G,tex(who),clip,p,v,who=who,**kw)
if __name__=='__main__':
    from multiprocessing import Pool
    out,what,who=sys.argv[1:4]; kw=dict(a.split('=') for a in sys.argv[4:] if '=' in a); pos=[a for a in sys.argv[4:] if '=' not in a]; J=[]; lab=[]; base=kw.get('dir')
    if what=='strip':
        n=int(kw.get('n',8)); vs=(pos[0] if pos else 'side,front').split(','); W=int(kw.get('w',230)); H=int(kw.get('h',400))
        for w in who.split(','):
            a,c=w.split(':'); G=Glb(SITE+a+'.glb'); lp=G.clips[c]['loop']
            for v in vs: J.append([(a,c,(i/n if lp else i/(n-1)),v,dict(W=W,H=H)) for i in range(n)]); lab.append(a+' '+c+' '+v)
    elif what=='face':
        for a in who.split(','):
            G=Glb(SITE+a+'.glb'); hd=G.world('stand',0)[G.name['head']][:3,3]+np.array([0,.09,.03]); J.append([(a,'stand',0,v,dict(W=420,H=460,dist=float(kw.get('d',1.0)),target=tuple(hd),pr=False)) for v in(pos[0] if pos else 'front,q,side,back').split(',')]); lab.append(a)
    else:
        vs=(pos[0] if pos else 'front,q,side,back').split(','); H=int(kw.get('h',520)); W=int(kw.get('w',250)); cs=kw.get('clip','stand').split(',')
        for a in who.split(','): J.append([(a,c,float(kw.get('ph',0)),v,dict(W=W,H=H)) for c in cs for v in vs]); lab.append(a)
    fl=[j for r in J for j in r]
    with Pool(min(6,len(fl))) as P: res=P.map(job,fl,1)
    rows=[]; k=0
    for r in J: rows.append(res[k:k+len(r)]); k+=len(r)
    grid(rows,out,lab)
