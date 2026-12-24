# Writes the moving pit crew member. Plain python.   python -B crew_glb.py <id>     (needs <MALL_TMP>/crew_moving.npz and the baked pictures from p_crew.py)
#   site/mall/get/<id>.glb                  the download: body, helmet and wheel gun on 53 bones, with four moves inside
#   site/mall/assets/people/crew_pit.glb    the same man (no tool) in the light format the mall's own people use, so its shared moves fit him
import sys,os,json,struct,math,numpy as np; sys.dont_write_bytecode=True; HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE)
import crew_move as cm; from PIL import Image
id=sys.argv[1]; T=os.environ['MALL_TMP']+'/'; SITE=os.path.dirname(HERE)+'/site/mall/'; Z=dict(np.load(T+'crew_moving.npz')); off=(Z['pos']-Z['stand']); assert off.std(0).max()<2e-4,off.std(0); off=off.mean(0); NAME=cm.NAME
def corners(*A):
    """the same corner written twice is written once"""
    k=np.concatenate([np.round(a*s).astype(np.int64) for a,s in A],1); _,i,j=np.unique(k,axis=0,return_index=True,return_inverse=True); return i,j.ravel()
def top4(w): o=np.argsort(-w,1)[:,:4]; q=np.take_along_axis(w,o,1); q/=np.maximum(q.sum(1,keepdims=True),1e-9); u=np.floor(q*255).astype(int); u[:,0]+=255-u.sum(1); return np.where(u>0,o,0).astype(np.uint8),u.astype(np.uint8)
class Out:
    def __init__(s): s.b=bytearray(); s.V=[]; s.A=[]
    def raw(s,b,**k):
        while len(s.b)%4: s.b.append(0)
        s.V.append(dict(buffer=0,byteOffset=len(s.b),byteLength=len(b),**k)); s.b.extend(b); return len(s.V)-1
    def put(s,a,ct,ty,target=None,mm=False,norm=False): v=s.raw(a.tobytes(),**({'target':target} if target else {})); q=dict(bufferView=v,componentType=ct,type=ty,count=len(a)); mm and q.update(min=[float(x) for x in np.atleast_2d(a.T).T.reshape(len(a),-1).min(0)],max=[float(x) for x in a.reshape(len(a),-1).max(0)]); norm and q.update(normalized=True); s.A.append(q); return len(s.A)-1
def quat(R):
    m=R; t=np.trace(m)
    if t>0: s=math.sqrt(t+1)*2; q=[(m[2,1]-m[1,2])/s,(m[0,2]-m[2,0])/s,(m[1,0]-m[0,1])/s,s/4]
    else:
        i=int(np.argmax(np.diag(m))); j,k=(i+1)%3,(i+2)%3; s=math.sqrt(max(1e-12,1+m[i,i]-m[j,j]-m[k,k]))*2; q=[0]*4; q[i]=s/4; q[3]=(m[k,j]-m[j,k])/s; q[j]=(m[j,i]+m[i,j])/s; q[k]=(m[k,i]+m[i,k])/s
    q=np.array(q); return q/np.linalg.norm(q)
# ---- the download
i,j=corners((Z['pos'],1e5),(Z['nor'],200),(Z['uv'],2e4)); nor=Z['nor'][i]; nor/=np.maximum(np.linalg.norm(nor,axis=1,keepdims=True),1e-9); idx=j.astype(np.uint32 if len(i)>65535 else np.uint16); jo,we=top4(Z['w'][i].astype(float)); o=Out()
at=dict(POSITION=o.put(Z['pos'][i].astype(np.float32),5126,'VEC3',34962,True),NORMAL=o.put(nor.astype(np.float32),5126,'VEC3',34962),TEXCOORD_0=o.put(Z['uv'][i].astype(np.float32),5126,'VEC2',34962),JOINTS_0=o.put(jo,5121,'VEC4',34962),WEIGHTS_0=o.put(we,5121,'VEC4',34962,norm=True)); ii=o.put(idx,5123 if idx.dtype==np.uint16 else 5125,'SCALAR',34963)
W=cm.still_pose(); W={b:m.copy() for b,m in W.items()}
for m in W.values(): m[:3,3]+=off
ibm=o.put(np.stack([np.linalg.inv(W[b]).T for b in NAME]).astype(np.float32).reshape(-1,16),5126,'MAT4'); nodes=[]
f0=cm.Fig(); LOC={}
for b in NAME: p=cm.PAR[b]; L=W[b] if p is None else np.linalg.inv(W[p])@W[b]; LOC[b]=(L[:3,3],quat(L[:3,:3])); c=[NAME.index(x) for x in NAME if cm.PAR[x]==b]; nodes.append(dict(name=b,translation=[round(float(v),6) for v in L[:3,3]],rotation=[round(float(v),7) for v in LOC[b][1]],**({'children':c} if c else {})))
root=[NAME.index(b) for b in NAME if cm.PAR[b] is None]; nodes+=[dict(name='crew',mesh=0,skin=0),dict(name=id,children=[len(NAME),*root])]; AN=[]
for name,sec,F in cm.clips():
    n=len(F); tm=o.put((np.arange(n)/cm.FPS*(sec/((n-1)/cm.FPS))).astype(np.float32),5126,'SCALAR',mm=True); t2=o.put(np.array([0,sec],np.float32),5126,'SCALAR',mm=True); ch=[]; sa=[]
    for b in NAME:
        q=np.array([f.q[b] for f in F]); 
        for k in range(1,n): 
            if q[k]@q[k-1]<0: q[k]=-q[k]
        t=np.array([f.t[b]+(off if cm.PAR[b] is None else 0) for f in F])
        for A,base,path,eps in ((q,LOC[b][1],'rotation',2e-4),(t,LOC[b][0],'translation',2e-4)):
            flat_=np.abs(A-A[0]).max()<eps
            if flat_ and (min(np.abs(A[0]-base).max(),np.abs(A[0]+base).max()) if path=='rotation' else np.abs(A[0]-base).max())<eps*4: continue
            a=A[[0,-1]] if flat_ else A; s=o.put(np.round(np.clip(a,-1,1)*32767).astype(np.int16),5122,'VEC4',norm=True) if path=='rotation' else o.put(a.astype(np.float32),5126,'VEC3'); sa.append(dict(input=t2 if flat_ else tm,output=s,interpolation='LINEAR')); ch.append(dict(sampler=len(sa)-1,target=dict(node=NAME.index(b),path=path)))
    AN.append(dict(name=name,channels=ch,samplers=sa)); print('  move',name,sec,'s',n,'keys',len(ch),'channels')
im=[o.raw(open(T+'%s_%s.jpg'%(id,k),'rb').read()) for k in ('c','orm')]
J=dict(asset=dict(version='2.0',generator='Heartbeat Observatory, The Mall',copyright='CC0 1.0. Body and clothes start from MakeHuman (CC0); painted, posed and set moving by Heartbeat Observatory'),scene=0,scenes=[dict(nodes=[len(nodes)-1])],nodes=nodes,skins=[dict(joints=list(range(len(NAME))),inverseBindMatrices=ibm,skeleton=root[0])],meshes=[dict(name='crew',primitives=[dict(attributes=at,indices=ii,material=0)])],
 materials=[dict(name=id,doubleSided=True,pbrMetallicRoughness=dict(baseColorTexture=dict(index=0),metallicRoughnessTexture=dict(index=1)))],textures=[dict(source=0,sampler=0),dict(source=1,sampler=0)],samplers=[dict(magFilter=9729,minFilter=9987)],images=[dict(bufferView=v,mimeType='image/jpeg') for v in im],animations=AN,accessors=o.A,bufferViews=o.V)
while len(o.b)%4: o.b.append(0)
J['buffers']=[dict(byteLength=len(o.b))]; js=json.dumps(J,separators=(',',':')).encode(); js+=b' '*(-len(js)%4); g=SITE+'get/%s.glb'%id; open(g,'wb').write(struct.pack('<III',0x46546C67,2,28+len(js)+len(o.b))+struct.pack('<II',len(js),0x4E4F534A)+js+struct.pack('<II',len(o.b),0x004E4942)+bytes(o.b)); mt=HERE+'/meta/%s.json'%id; md=json.load(open(mt)); md['get_kb']=round(os.path.getsize(g)/1024); md['moves']=[a['name'] for a in AN]; json.dump(md,open(mt,'w')); print('  download',md['get_kb'],'KB',len(i),'corners',len(idx)//3,'triangles')
# ---- the mall's own people format
sys.path.insert(0,'C:/Users/lilli/AI-Shared/agents/dello/the-mall-next/build'); import light
A0=light.read(cm.RIG); keep=np.repeat(Z['gun'].reshape(-1,3).max(1)<.5,3); B=light.BONES; w=np.zeros((keep.sum(),len(B))); full=Z['w'][keep].astype(float)
def home(b):
    while b not in B: b=cm.PAR[b] or 'pelvis'
    return b
for k,b in enumerate(NAME): w[:,B.index(home(b))]+=full[:,k]
w/=w.sum(1,keepdims=True); ib=cm.acc(cm.J['skins'][0]['inverseBindMatrices']).reshape(-1,4,4).transpose(0,2,1); W0=cm.still_pose(); S=np.einsum('nk,kij->nij',full/full.sum(1,keepdims=True),np.stack([(W0[b]@ib[k])[:3,:3] for k,b in enumerate(NAME)])); nr=np.einsum('nij,nj->ni',np.linalg.inv(S),Z['nor'][keep]); nr/=np.maximum(np.linalg.norm(nr,axis=1,keepdims=True),1e-9)
os.makedirs(SITE+'assets/people',exist_ok=True); A=dict(pos=Z['rest'][keep].astype(float),nor=nr,uv=Z['uv'][keep].astype(float),w=w,idx=np.arange(keep.sum()),P=A0['P'],R=A0['R']); print('  people file',light.write(A,SITE+'assets/people/crew_pit.glb')); Image.open(T+id+'_c.jpg').convert('RGB').resize((1024,1024),Image.LANCZOS).save(SITE+'assets/people/crew_pit.webp',quality=82,method=6)
