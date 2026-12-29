# The people on the Trikes, step 2 of 2 (no Blender): paints the picture, works out the moves, writes <who>.glb + <who>.webp + hands.json.
#   python go.py p0,p1 [nopaint]
import sys,os,json,math,struct,time; sys.dont_write_bytecode=True
import numpy as np; from PIL import Image
HERE=os.path.dirname(os.path.abspath(__file__)).replace('\\','/'); sys.path.insert(0,HERE); OUT=HERE+'/../../site/lab/trike-battles/a/people/'
from cast import CAST; from moves import Rig,bake,CV,quat,ORDER,rot; from paint import paint
nrm=lambda a:a/np.maximum(np.linalg.norm(a,axis=-1,keepdims=True),1e-9)
def corner_normals(V,F,pid,hard):
    fn=np.cross(V[F[:,1]]-V[F[:,0]],V[F[:,2]]-V[F[:,0]]); un=nrm(fn); key=np.unique(np.c_[np.round(V[F].reshape(-1,3)*2e4).astype(np.int64),np.repeat(pid,3)],axis=0,return_inverse=True)[1].reshape(-1); o=np.argsort(key,kind='stable'); cut=np.r_[0,np.where(np.diff(key[o]))[0]+1,len(o)]; N=np.zeros((len(o),3))
    e=V[F]; ang=np.zeros(F.shape)
    for i in range(3): a=nrm(e[:,(i+1)%3]-e[:,i]); b=nrm(e[:,(i+2)%3]-e[:,i]); ang[:,i]=np.arccos(np.clip((a*b).sum(1),-1,1))
    w=ang.reshape(-1)
    for a,b in zip(cut,cut[1:]):
        c=o[a:b]; f=c//3; u=un[f]; lim=.88 if hard[f[0]] else -.10; m=(u@u.T)>lim; N[c]=(m*w[c][None])@u
    return nrm(N).reshape(-1,3,3)
def write(path,mesh,s,Q,T,meta,extras):
    V,N,U,Jn,Wt,F=mesh; B=bytearray(); views=[]; acc=[]
    def add(a,ty,target=None,norm=False,mm=False,stride=None):
        while len(B)%4: B.append(0)
        v=dict(buffer=0,byteOffset=len(B),byteLength=a.nbytes); v.update(dict(target=target) if target else {}); v.update(dict(byteStride=stride) if stride else {}); B.extend(a.tobytes()); views.append(v); ct={'f4':5126,'u2':5123,'i2':5122,'u1':5121,'i1':5120}[a.dtype.str[1:]]; n={'SCALAR':1,'VEC2':2,'VEC3':3,'VEC4':4,'MAT4':16}[ty]; d=dict(bufferView=len(views)-1,componentType=ct,count=len(a) if ty!='SCALAR' else a.size,type=ty); d.update(dict(normalized=True) if norm else {})
        if mm: d.update(min=np.atleast_1d(a.min(0)).astype(float).tolist(),max=np.atleast_1d(a.max(0)).astype(float).tolist())
        acc.append(d); return len(acc)-1
    n8=np.zeros((len(N),4),'i1'); n8[:,:3]=np.round(N*127); A=dict(POSITION=add(V.astype('f4'),'VEC3',34962,mm=True),NORMAL=add(n8,'VEC3',34962,True,stride=4),TEXCOORD_0=add(U.astype('f4'),'VEC2',34962),JOINTS_0=add(Jn.astype('u1'),'VEC4',34962),WEIGHTS_0=add(Wt.astype('u1'),'VEC4',34962,True)); idx=add(F.astype('u2').ravel(),'SCALAR',34963)
    nb=len(s.names); G=np.array([CV@m for m in s.rest]); ib=np.linalg.inv(G).transpose(0,2,1).reshape(-1,16).astype('f4'); IB=add(ib,'MAT4'); par=[s.ix[s.par[b]] if s.par[b] else -1 for b in s.names]; nodes=[dict(name=extras.pop('name')+'_rig',extras=extras,children=[1+i for i in range(nb) if par[i]<0]+[nb+1])]
    for i,b in enumerate(s.names):
        L=np.linalg.inv(G[par[i]])@G[i] if par[i]>=0 else G[i]; nd=dict(name=b,translation=[round(float(x),6) for x in L[:3,3]],rotation=[round(float(x),6) for x in quat(L[:3,:3])]); c=[1+j for j in range(nb) if par[j]==i]; nd.update(dict(children=c) if c else {}); nodes.append(nd)
    nodes.append(dict(name=nodes[0]['name'][:-4],mesh=0,skin=0)); t=add((np.arange(len(Q))/30).astype('f4'),'SCALAR',mm=True); smp,chn=[],[]
    for i,b in enumerate(s.names):
        q=Q[:,i]
        if np.abs(q-q[0]).max()<2e-4: nodes[1+i]['rotation']=[round(float(x),6) for x in q[0]]; continue
        smp.append(dict(input=t,output=add(np.round(np.clip(q,-1,1)*32767).astype('i2'),'VEC4',norm=True),interpolation='LINEAR')); chn.append(dict(sampler=len(smp)-1,target=dict(node=1+i,path='rotation')))
    smp.append(dict(input=t,output=add(T.astype('f4'),'VEC3'),interpolation='LINEAR')); chn.append(dict(sampler=len(smp)-1,target=dict(node=1+s.ix['pelvis'],path='translation')))
    J=dict(asset=dict(version='2.0',generator='trike-battles people'),extensionsUsed=['KHR_mesh_quantization'],extensionsRequired=['KHR_mesh_quantization'],scene=0,scenes=[dict(nodes=[0])],nodes=nodes,meshes=[dict(name='person',primitives=[dict(attributes=A,indices=idx,material=0)])],materials=[dict(name='person',doubleSided=True,alphaMode='MASK',pbrMetallicRoughness=dict(metallicFactor=0,roughnessFactor=.78))],skins=[dict(joints=[1+i for i in range(nb)],inverseBindMatrices=IB,skeleton=1)],animations=[dict(name='all',samplers=smp,channels=chn)],accessors=acc,bufferViews=views)
    while len(B)%4: B.append(0)
    J['buffers']=[dict(byteLength=len(B))]; js=json.dumps(J,separators=(',',':')).encode(); js+=b' '*(-len(js)%4); open(path,'wb').write(struct.pack('<III',0x46546C67,2,28+len(js)+len(B))+struct.pack('<II',len(js),0x4E4F534A)+js+struct.pack('<II',len(B),0x4E4942)+bytes(B))
def slip(s,W,meta):
    """how far a planted foot drifts against the ground going by, in mm, with the page's own blending"""
    r={}
    for c,S,ref in(('walk',1.16,'ball'),('jog',1.9,'ball'),('run',2.6,'ball'),('carry',1.0,'ball')):
        st,n=next((m[1],m[2]) for m in meta if m[0]==c); w=0
        for q in 'lr':
            p=np.array([W[st+i][s.ix['ball_'+q]][:3,3] for i in range(n)]); on=p[:,2]<s.BZ+.006; f=-p[:,1]+S*np.arange(n)/n; g=f[on]; g=g-np.round((g-g[0])/S)*S; w=max(w,(g.max()-g.min())*1000 if len(g) else 0)
        r[c]=round(w)
    return r
def make(who,dopaint=True):
    t0=time.time(); sp=CAST[who]; Z=np.load(HERE+'/out/%s.npz'%who); J=json.loads(str(Z['info'])); k=sp['tall']/(J['top']-J['ground']); s=Rig(Z,k); V=Z['V'].astype('f8')*k; V[:,2]-=s.g; F=Z['F']; pid=Z['pid']; W0=Z['W']; b0=J['bones']
    for q in 'lr':          # the resting hand has its fingers spread wide: bring them together
        n=s.fr[q][0][:,2]; dr=lambda f:(lambda d:nrm(d-n*(d@n)))(s.H0['%s_03_%s'%(f,q)]-s.H0['%s_01_%s'%(f,q)]); mid=dr('middle')
        for f in('index','ring','pinky'): d=dr(f); an=math.degrees(math.atan2(<email>(d,mid),d@mid))*(.80 if f!='pinky' else .72); o=s.H0['%s_01_%s'%(f,q)]; w=W0[:,[i for i,b in enumerate(b0) if b.startswith(f) and b.endswith('_'+q)]].sum(1)[:,None]; V=V+w*((V-o)@rot(n,an).T+o-V)
    names=[n for n in s.names]+[]; W=np.zeros((len(V),len(names)))
    for j,b in enumerate(b0): W[:,s.ix[s.remap[b]]]+=W0[:,j]
    # fingers bend at the knuckles: a finger point close to the knuckle belongs half to the palm already
    o=np.argsort(-W,axis=1)[:,:4]; w=np.take_along_axis(W,o,1); w/=w.sum(1,keepdims=True); q=np.floor(w*255).astype(int); q[np.arange(len(q)),0]+=255-q.sum(1); H=s.H; pel=H['pelvis']; SZ=s.SHZ; inn=lambda *n:np.isin(pid,[J['names'].index(x) for x in n if x in J['names']])
    vb=np.zeros(len(V),int); vb[F.ravel()]=np.repeat(np.arange(len(F)),3); body=W[:,[s.ix[b] for b in names if b.startswith(('spine','pelvis','clavicle','thigh'))]].sum(1)>.6; at=lambda x,z,rx,rz:body&(np.abs(np.abs(V[:,0])-x)<rx)&(np.abs(V[:,2]-z)<rz); notteam=~np.isin(np.arange(len(V)),F[inn('team','gear','hood')].ravel())
    chest=float(-V[at(.125*s.f,SZ-.125*s.f,.05,.05)&notteam][:,1].min()); m=at(0,pel[2]+.42*(SZ-pel[2]),.10,.06)&notteam; belly=float(pel[1]-V[m][:,1].min()); seat=float(np.quantile(V[at(0,pel[2]-.02,.13,.07)&notteam][:,1],.97)-pel[1]); s.J['chest']=dict(chest=chest,belly=belly,seat=seat)
    if 'scarf_3' in s.ix: q3=V[W[:,s.ix['scarf_3']]>.95]; s.J['tip']=q3[q3[:,2]<q3[:,2].min()+.07].mean(0).tolist()
    N=corner_normals(V,F,pid,Z['hard']); U=Z['U'].copy(); U[...,1]=1-U[...,1]
    kk=np.c_[F.reshape(-1),np.round(U.reshape(-1,2)*8192).astype(int),np.round(N.reshape(-1,3)*40).astype(int)]; _,fi,inv=np.unique(kk,axis=0,return_index=True,return_inverse=True); inv=inv.reshape(-1); vi=F.reshape(-1)[fi]; ax=lambda a:np.stack([a[:,0],a[:,2],-a[:,1]],-1)
    Q,T,meta,WW=bake(s); bx=J['box']; team=[round(bx[0]-.001,5),round(1-bx[3]-.001,5),round(bx[2]+.001,5),round(1-bx[1]+.001,5)]
    F2=inv.reshape(-1,3); F2=F2[(F2[:,0]!=F2[:,1])&(F2[:,1]!=F2[:,2])&(F2[:,0]!=F2[:,2])]
    write(OUT+who+'.glb',(ax(V[vi]),ax(N.reshape(-1,3)[fi]),U.reshape(-1,2)[fi],o[vi],q[vi],F2),s,Q,T,meta,dict(name=who,clips=json.dumps(meta),ground=0,team=team))
    if dopaint: im=paint(who,sp,dict(V=V,F=F,U=U,S=Z['S'],pid=pid,N=N,C=Z['C'],ao=Z['ao'].astype('f4')[::-1],W=W),J,s,k); Image.fromarray(im).save(OUT+who+'.webp',quality=90,method=6,alpha_quality=80)
    F0,kd=s.fr['r']; hr=s.rest[s.ix['hand_r']]; g=H['hand_r']+F0[:,0]*kd*.86+F0[:,2]*.026; inv_=np.linalg.inv(hr); R=np.stack([np.cross(F0[:,1],F0[:,0]),F0[:,1],F0[:,0]],1); lp=(inv_@np.r_[g,1])[:3]; lq=quat(hr[:3,:3].T@R)
    F1,kl=s.fr['l']; hl=s.rest[s.ix['hand_l']]; gl=H['hand_l']+F1[:,0]*kl*.86+F1[:,2]*.026; Rl=np.stack([np.cross(F1[:,1],F1[:,0]),F1[:,1],F1[:,0]],1)
    b=s.rest[s.ix['spine_03']]; zb=SZ-.06*s.f; m=at(0,zb,.06,.05)&notteam; by=float(V[m][:,1].max()); bp=(np.linalg.inv(b)@np.r_[0,by+.004,zb,1])[:3]; bq=quat(b[:3,:3].T@CV[:3,:3].T); r6=lambda a:[round(float(x),5) for x in a]
    hands=dict(what=sp['what'],tall=sp['tall'],hand='hand_r',grip=r6(lp),turn=r6(lq),hand_l='hand_l',grip_l=r6((np.linalg.inv(hl)@np.r_[gl,1])[:3]),turn_l=r6(quat(hl[:3,:3].T@Rl)),back='spine_03',pack=r6(bp),pack_turn=r6(bq),eyes=round((J['ez']*k-s.g),3),shoulder=round(SZ,3))
    kb=[os.path.getsize(OUT+who+x)//1024 if os.path.exists(OUT+who+x) else 0 for x in('.glb','.webp')]; print(who,'tris',len(F2),'points',len(vi),'bones',len(s.names),'pictures',len(Q),'KB',kb,'slip mm',slip(s,WW,meta),'team',team,'chest',s.J['chest'],'%.1fs'%(time.time()-t0)); return who,hands
def one(a): return make(*a)
if __name__=='__main__':
    from multiprocessing import Pool
    who=sys.argv[1].split(','); os.makedirs(OUT,exist_ok=True)
    with Pool(min(6,len(who))) as P: res=P.map(one,[(w,'nopaint' not in sys.argv) for w in who],1)
    f=OUT+'hands.json'; D=json.load(open(f)) if os.path.exists(f) else {}; D.update(dict(res)); D['about']="Bone places are in that bone's own space (add your thing to the bone as a child). grip + turn: origin in the fist, +y comes out on the thumb side (the long way of a wrench or crowbar), +z the way the knuckles point. pack + pack_turn: between the shoulder blades on top of the clothes, +y up, -z away from the back (so the back side of a pack is toward -z), like the house maker's packs."; D['clips']={c:n for c,n in (('sit',dict(hips=[0,.56,-.34])),('drive',dict(hips=[0,.52,-.34],levers=[[.34,.92,.02],[-.34,.92,.02]])),('climb',dict(ladder=.28,rungs='0.3 apart; at the start of the loop a rung is level with the origin',up=.6)),('gunner',dict(handles=[[.22,1.15,.42],[-.22,1.15,.42]])),('pry',dict(tip=[.16,1.0,.62])),('sleep',dict(origin='on the mattress under the hips, head toward -z, face up')),('wake',dict(end='sitting on the edge at x -.255, feet on a floor .5 below, facing -x')),('swing',dict(hit=.5)),('down',dict(end='on the back, hips .74 behind the origin')))}; json.dump({k:D[k] for k in sorted(D)},open(f,'w'),indent=1)
