# the ten crew: plain cloth under their clothes, faces and see-through parts untouched
import numpy as np,os; from pglb import *; from facekit import bones; from hidden_skin import covered,skinlike,inner; from PIL import Image
M='../site/mall/assets/people/'; K='../before_1222pm/people/mall_'
for n in sorted(q[:-4] for q in os.listdir(M) if q.startswith('crew_') and q.endswith('.glb')):
    z=Image.open(K+n+'.clothes.webp'); im=np.asarray(z.convert('RGB')); f=M+n+'.glb'; j,P,U,N,I=load(f); B=np.array(bones(f,j)); S=1.69/max(P[:,1].max()-P[:,1].min(),1e-6); P=(P-P.min(0))*S; T,_=raster(P,U,I,im.shape[0]); C,c=skinlike(im,T,len(I)); H=inner(covered(P,N,I,C),C,P,I)&~np.isin(B[I],('head','neck_01','hand_l','hand_r')).any(1); m=(T>=0)&H[np.maximum(T,0)]; o=im.copy(); o[m]=(44,40,38); r=Image.fromarray(o)
    if z.mode=='RGBA': r.putalpha(z.getchannel('A'))
    r.save(M+n+'.webp',quality=91,method=6,exact=True); print(n,z.mode,int(m.sum()),os.path.getsize(M+n+'.webp')//1024,'KB')
