# python pack.py full|lite : puts shapes, sheet and baked light together into house.glb / house_s.glb, then reads it back
import sys, numpy as np; import contextlib; from flat import *; from PIL import Image, ImageFilter
what=sys.argv[1]; lite=what=='lite'; OUT=HERE+'/../out/'; A_=HERE+'/../../../site/lab/trike-battles/a/house/'; T=HERE+'/../tex/'; M=load(OUT+'geo_%s.npz'%what); S=1024 if lite else 2048
srgb=lambda a: np.where(a<=.0031308,a*12.92,1.055*np.clip(a,0,None)**(1/2.4)-.055)
li=np.load(OUT+'li_%s.npy'%what).astype(np.float32); ao=np.load(OUT+'ao_%s.npy'%what).astype(np.float32)
def calm(a):
    """takes out single bright dots left by the baking"""
    L=a.max(2); st=np.stack([np.roll(np.roll(L,i,0),j,1) for i in(-1,0,1) for j in(-1,0,1)]); md=np.partition(st,4,axis=0)[4]; k=L>md*1.55+.004; f=np.where(k,md*1.05/np.maximum(L,1e-6),1.); print('dots calmed',int(k.sum())); return a*f[...,None]
li=calm(calm(li)); TOP=2.   # the glow picture holds light up to this strong (KHR_materials_emissive_strength)
e=(np.clip(li,0,None))*float(json.load(open(OUT+'light.json'))['gain'] if os.path.exists(OUT+'light.json') else 1.); lum=e.max(2,keepdims=True); e=e*np.where(lum>.35,(.35+(1-.35)*(1-np.exp(-(lum-.35)/(1-.35))))/np.maximum(lum,1e-6),1.)/TOP
# things that glow by themselves get their own colour here
col=(np.asarray(Image.open(T+'col.png').convert('RGB'))/255.)**2.2
g=np.nonzero(M.glow>0)[0]
for i in g:
    u=M.U1[i]*S; x0,y0=np.floor(u.min(0)-1).astype(int); x1,y1=np.ceil(u.max(0)+1).astype(int); x0,y0=max(x0,0),max(y0,0); X,Y=np.meshgrid(np.arange(x0,min(x1,S)),np.arange(y0,min(y1,S)))
    if not X.size: continue
    a,b,c=u; d=(b[0]-a[0])*(c[1]-a[1])-(c[0]-a[0])*(b[1]-a[1]); q=np.dstack([X+.5,Y+.5]); 
    if abs(d)<1e-9: w=np.full(X.shape+(3,),1/3.); m=np.ones(X.shape,bool)
    else: w1=((q[...,0]-a[0])*(c[1]-a[1])-(c[0]-a[0])*(q[...,1]-a[1]))/d; w2=((b[0]-a[0])*(q[...,1]-a[1])-(q[...,0]-a[0])*(b[1]-a[1]))/d; w=np.dstack([1-w1-w2,w1,w2]); m=(w>-.35).all(2)
    uv=(w@M.U0[i])*2048; c_=col[np.clip(uv[...,1].astype(int),0,2047),np.clip(uv[...,0].astype(int),0,2047)]*M.tint[i]*M.glow[i]; R=e[y0:y0+X.shape[0],x0:x0+X.shape[1]]; R[m]=c_[m]
aoi=.20+.80*np.clip(ao,0,1)**.9     # never quite black: with a wall taken away people see the backs of things
I=lambda a: Image.fromarray((np.clip(a,0,1)*255+.5).astype('uint8'))
em=I(srgb(e)); aim=I(aoi); em.save(OUT+'em_%s.png'%what); aim.save(OUT+'ao_%s.png'%what)
rs=lambda n,s: Image.open(T+n+'.png').convert('RGB').resize((s,s),Image.LANCZOS) if s<2048 else Image.open(T+n+'.png').convert('RGB')
G=Glb(); s0=1024 if lite else 2048; tc=G.image(rs('col',s0),84 if lite else 93,'color'); tn=G.image(rs('nor',1024 if lite else 2048),86 if lite else 88,'normal'); to=G.image(rs('orm',512 if lite else 1024),80,'rough_metal'); te=G.image(em,90,'glow'); ta=G.image(aim.resize((S//2,S//2),Image.BOX) if not lite else aim,80,'soft_dark')
base=dict(pbrMetallicRoughness=dict(baseColorTexture=dict(index=tc),metallicRoughnessTexture=dict(index=to),metallicFactor=1,roughnessFactor=1),normalTexture=dict(index=tn,scale=1.),occlusionTexture=dict(index=ta,texCoord=1,strength=1.),emissiveTexture=dict(index=te,texCoord=1),emissiveFactor=[1,1,1],extensions=dict(KHR_materials_emissive_strength=dict(emissiveStrength=TOP))); G.ex.add('KHR_materials_emissive_strength')
m0=G.material(name='house',**base); m1=G.material(name='team',pbrMetallicRoughness=dict(baseColorFactor=[1,1,1,1],metallicFactor=0,roughnessFactor=.85))
print('light percentiles',[round(float(np.percentile(lum,q)),3) for q in(50,80,95,99)])
order=['cradle','deck','room','seat','lever_L','lever_R','chest','lid','lamp','ladder_L','ladder_R','flag','flag2']+['h%d_%s'%(i,n) for i in(1,2,3) for n in('wall_f','wall_b','wall_l','wall_r','roof')]
for n in order:
    oi=M.names.index(n); k=M.ob==oi; o=M.org[oi]; G.mesh(n,M.P[k]-o,M.N[k],m1 if n[:4]=='flag' else m0,M.U0[k],M.U1[k],np.repeat(M.tint[k][:,None],3,1),at=o,bits=(14,8,13))
G.write(A_+('house_s.glb' if lite else 'house.glb'))
