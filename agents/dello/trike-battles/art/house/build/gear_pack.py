# python gear_pack.py gear loot : writes gear.glb and loot.glb
import sys, numpy as np; from flat import *; from PIL import Image
OUT=HERE+'/../out/'; A_=HERE+'/../../../site/lab/trike-battles/a/house/'; T=HERE+'/../tex/'; CE=json.load(open(T+'cells.json')); S=1024
if 'far' in sys.argv:
    M=load(OUT+'geo_far.npz'); ao=np.load(OUT+'ao_far.npy'); col=(np.asarray(Image.open(T+'col.png').convert('RGB'))/255.)**2.2; G=Glb(); m=G.material(name='far',pbrMetallicRoughness=dict(baseColorFactor=[1,1,1,1],metallicFactor=0,roughnessFactor=.8)); m1=G.material(name='team',pbrMetallicRoughness=dict(baseColorFactor=[1,1,1,1],metallicFactor=0,roughnessFactor=.85)); mean={n:col[y+4:y+h-4,x+4:x+w-4].reshape(-1,3).mean(0) for n,(x,y,w,h) in CE.items()}; box=[(x/2048,y/2048,(x+w)/2048,(y+h)/2048,n) for n,(x,y,w,h) in CE.items()]
    def cellof(u): c=u.mean(0); return next(n for a,b,c_,d,n in box if a<=c[0]<=c_ and b<=c[1]<=d)
    base=np.array([mean[cellof(u)] for u in M.U0])*M.tint
    for oi,n in enumerate(M.names):
        k=M.ob==oi; o=M.org[oi]; C=base[k][:,None]*(.12+.88*np.clip(ao[k],0,1)**.9)[...,None]; C=np.where((M.glow[k]>0)[:,None,None],1.,C); G.mesh(n,M.P[k]-o,M.N[k],m1 if n[:4]=='flag' else m,None,None,C,at=o,bits=(12,7,8))
    G.write(A_+'house_far.glb')
for what in [a for a in sys.argv[1:] if a!='far']:
    M=load(OUT+'geo_%s.npz'%what); ao=np.load(OUT+'ao_%s.npy'%what); G=Glb(); rs=lambda n,s: Image.open(T+n+'.png').convert('RGB').resize((s,s),Image.LANCZOS)
    # only the parts of the sheet these things use, so nothing heavy is carried along
    used=np.zeros((S//8,S//8),bool); im={}
    uv=M.U0; lo=np.floor(uv.min(1)*S/8-1).astype(int).clip(0); hi=np.ceil(uv.max(1)*S/8+1).astype(int)
    for (x0,y0),(x1,y1) in zip(lo,hi): used[y0:y1,x0:x1]=True
    mask=np.kron(used,np.ones((8,8),bool))
    def cut(n,fill,s=S): a=np.asarray(rs(n,S)).copy(); a[~mask]=fill; i=Image.fromarray(a); return i if s==S else i.resize((s,s),Image.LANCZOS)
    em=np.zeros((256,256,3),np.uint8); col=np.asarray(rs('col',256))
    for c in('glow','ember','blue'): x,y,w,h=[v//8 for v in CE[c]]; em[y:y+h,x:x+w]=col[y:y+h,x:x+w]
    m=G.material(name=what,pbrMetallicRoughness=dict(baseColorTexture=dict(index=G.image(cut('col',128),86,'color')),metallicRoughnessTexture=dict(index=G.image(cut('orm',(255,128,0),512),82,'rough_metal')),metallicFactor=1,roughnessFactor=1),normalTexture=dict(index=G.image(cut('nor',(128,128,255)),86,'normal')),emissiveTexture=dict(index=G.image(Image.fromarray(em),80,'glow',True)),emissiveFactor=[1,1,1],extensions=dict(KHR_materials_emissive_strength=dict(emissiveStrength=2.2))); G.ex.add('KHR_materials_emissive_strength'); par={}
    for oi,n in enumerate(M.names):
        k=M.ob==oi; o=M.org[oi]; C=M.tint[k][:,None]*(np.clip(ao[k],0,1)**.85)[...,None]; C=np.where((M.glow[k]>0)[:,None,None],1.,C); pn=None; at=o
        if n.startswith('th') and n[3:5] in('_t',): kk=n[2]; pn=par['thumper'+kk] if n.endswith('_turn') else par['th%s_turn'%kk]; at=o-M.org[M.names.index('thumper'+kk if n.endswith('_turn') else 'th%s_turn'%kk)]
        par[n]=G.mesh(n,M.P[k]-o,M.N[k],m,M.U0[k],None,C,parent=pn,at=at,bits=(13,8,12))
    G.write(A_+what+'.glb')
