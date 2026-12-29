# rough pictures of the plain shapes in a few seconds, no Blender. python dry.py view[,view] [show=h1] [hide=a,b] [det=.5] [size=WxH]
import sys, time; import numpy as np; from PIL import Image
import hk, json; arg=sys.argv[1:]; opt=dict(a.split('=') for a in arg if '=' in a); hk.DET=float(opt.get('det','1')); hk.HERE
from hk import *; import levels as LV, plan
at=np.asarray(Image.open(HERE+'/../tex/col.png').convert('RGB')).astype(float)/255.; sm_=np.asarray(Image.open(HERE+'/../tex/col.png').convert('RGB').resize((512,512),Image.BOX)).astype(float)/255.
D=plan.D
V={'out':((8.5,-9.5,7.2),(0,1.0,5.9),40),'outr':((-9,9.5,7.6),(0,1.4,6.4),40),'side':((13,1.7,6.8),(0,1.7,6.6),44),'front':((0,-13,6.6),(0,1,6.6),44),'back':((-1.5,14,7.),(0,2,6.6),44),'top':((-2.4,-1.8,11.4),(.1,1.8,5.7),38),'top2':((3.0,5.6,10.6),(-.2,1.6,5.8),38),'over':((0.01,1.7,15),(0,1.7,5),50),'eye':((0,.35,6.85),(-.3,3.2,6.25),20),'eyeb':((.0,3.1,6.85),(.2,0.2,6.2),20),'eyel':((-.6,1.6,6.9),(1.9,1.6,6.1),18),'eyer':((.8,1.6,6.9),(-1.9,1.7,6.2),18),'seat':((2.6,-3.2,7.4),(0,.2,5.9),36),'low':((5,-7,1.7),(0,1,5.6),38),'chest':((.6,2.0,6.9),(-1.5,2.7,5.5),28),'stove':((.2,1.7,6.9),(1.7,2.9,6.0),28),'porch':((2.8,7.2,7.2),(0,3.4,6.0),36),'roof':((4.5,-4.0,10.8),(0,1.5,8.2),40)}
VIS={'top':'lf','top2':'lb'}
def shot(G,view,lv,out,hide=(),size=(1000,640),V_=None):
    cam,to,lens=V_ or V[view]; W_,H_=size; cam=np.array(cam,float); f=nrm(np.array(to,float)-cam); r=nrm(np.cross(f,(0,0,1))); u=np.cross(r,f); k=lens/36*W_; zb=np.full((H_,W_),1e9); im=np.ones((H_,W_,3))*A(.62,.70,.78); T3=[];UV=[];CO=[]
    for n,g in G.items():
        if n in hide or (n[:2] in('h1','h2','h3') and n[:2]!=lv): continue
        if view in VIS and (n.endswith('_roof') or any(n.endswith('_wall_'+q) for q in VIS[view])): continue
        for p in g.P:
            X=p['V']
            for f_,uv in zip(p['F'],p['U0']):
                for j in range(1,len(f_)-1): T3.append(X[[f_[0],f_[j],f_[j+1]]]); UV.append(uv[[0,j,j+1]]); CO.append((*p['tint'],1. if p['glow'] else 0.))
    T3=np.array(T3); UV=np.array(UV); CO=np.array(CO); Q=T3-cam; z=Q@f; sx=W_/2+Q@r/np.maximum(z,.02)*k; sy=H_/2-Q@u/np.maximum(z,.02)*k; ar=(sx[:,1]-sx[:,0])*(sy[:,2]-sy[:,0])-(sx[:,2]-sx[:,0])*(sy[:,1]-sy[:,0]); nn=np.cross(T3[:,1]-T3[:,0],T3[:,2]-T3[:,0]); nn/=np.maximum(np.linalg.norm(nn,axis=1,keepdims=True),1e-12); lit=.42+.50*np.clip(nn@nrm(A(.45,-.55,.70)),0,1)+.18*np.clip(nn@nrm(A(-.7,.5,.3)),0,1)
    ok=(z.min(1)>.05)&(ar<0)&(sx.max(1)>0)&(sx.min(1)<W_)&(sy.max(1)>0)&(sy.min(1)<H_)
    for i in np.nonzero(ok)[0]:
        x0,x1=max(0,int(sx[i].min())),min(W_-1,int(sx[i].max())+1); y0,y1=max(0,int(sy[i].min())),min(H_-1,int(sy[i].max())+1)
        if x1<x0 or y1<y0: continue
        X,Y=np.meshgrid(np.arange(x0,x1+1)+.5,np.arange(y0,y1+1)+.5); a=ar[i]; w0=((sx[i,1]-X)*(sy[i,2]-Y)-(sx[i,2]-X)*(sy[i,1]-Y))/a; w1=((sx[i,2]-X)*(sy[i,0]-Y)-(sx[i,0]-X)*(sy[i,2]-Y))/a; w2=1-w0-w1; m=(w0>=0)&(w1>=0)&(w2>=0)
        if not m.any(): continue
        iz=w0/z[i,0]+w1/z[i,1]+w2/z[i,2]; zz=1/iz; S=zb[y0:y1+1,x0:x1+1]; m&=zz<S
        if not m.any(): continue
        S[m]=zz[m]; q=((w0/z[i,0])[...,None]*UV[i,0]+(w1/z[i,1])[...,None]*UV[i,1]+(w2/z[i,2])[...,None]*UV[i,2])*zz[...,None]; q=q[m]; den=np.sqrt(abs((UV[i,1]-UV[i,0])[0]*(UV[i,2]-UV[i,0])[1]-(UV[i,2]-UV[i,0])[0]*(UV[i,1]-UV[i,0])[1])*2048*2048/max(-a,1e-6)); tx=at if den<2.5 else sm_; s=tx.shape[0]; c=tx[np.clip((q[:,1]*s).astype(int),0,s-1),np.clip((q[:,0]*s).astype(int),0,s-1)]; c=(c**2.2*CO[i,:3]*(3. if CO[i,3] else lit[i]*1.25))**(1/2.2); im[y0:y1+1,x0:x1+1][m]=np.clip(c,0,1)
    Image.fromarray((im*255).astype('uint8')).save(out,quality=88); return len(T3)
if __name__=='__main__':
    t0=time.time(); lvs=opt.get('show','h1').split(','); G=LV.make(tuple(lvs)); tot={n:g.tris() for n,g in G.items()}; com=sum(v for n,v in tot.items() if n[0]!='h' or n[2:3]!='_'); print('triangles: same for all',com,{l:sum(v for n,v in tot.items() if n.startswith(l+'_')) for l in lvs}); print({n:v for n,v in tot.items()},round(time.time()-t0,1),'s')
    bad=[n for n,g in G.items() for p in g.P if not np.isfinite(p['V']).all()]; print('bad',set(bad)) if bad else 0
    for v in [a for a in arg if '=' not in a][0].split(',') if [a for a in arg if '=' not in a] else []:
        for l in lvs: shot(G,v,l,HERE+'/../out/d_%s_%s.jpg'%(l,v),opt.get('hide','').split(','),tuple(int(q) for q in opt.get('size','1000x640').split('x'))); print('drew',l,v,round(time.time()-t0,1),'s')
