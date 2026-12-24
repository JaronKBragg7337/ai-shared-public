# bodies come from a base figure with skin painted everywhere. Where clothes cover it, paint the skin a plain dark cloth colour, so nothing shows if a model is opened up.
import numpy as np,sys,os; from pglb import *; from PIL import Image
def covered(P,N,I,C):
    """which triangles have another layer of the same person just outside them"""
    A,B_,D=P[I[:,0]],P[I[:,1]],P[I[:,2]]; ctr=(A+B_+D)/3; fn=np.cross(B_-A,D-A); fn/=np.maximum(np.linalg.norm(fn,axis=1,keepdims=True),1e-9); vn=N[I].mean(1); fn*=np.sign((fn*vn).sum(1,keepdims=True)+1e-9); e1,e2=B_-A,D-A; hit=np.zeros(len(I),int); need=np.zeros(len(I),int)
    for off in((0,0),(.35,0),(-.2,.3),(-.2,-.3)):
        O=ctr+(A-ctr)*off[0]+(B_-ctr)*off[1]+fn*.0006
        for t in np.nonzero(C)[0]:
            o,d=O[t],fn[t]; near=np.abs(ctr-o).max(1)<.14; k=np.nonzero(near&~C)[0]; need[t]+=1
            if not len(k): continue
            h=np.cross(d,e2[k]); a=(e1[k]*h).sum(1); ok=np.abs(a)>1e-10; f=np.where(ok,1/np.where(ok,a,1),0); s=o-A[k]; u=f*(s*h).sum(1); q=np.cross(s,e1[k]); v=f*(q*d).sum(1); r=f*(e2[k]*q).sum(1); hit[t]+=int((ok&(u>=-.02)&(v>=-.02)&(u+v<=1.02)&(r>0)&(r<.07)).any())
    return hit>=4
def skinlike(im,T,n):
    m=T>=0; tot=np.maximum(np.bincount(T[m],minlength=n),1); c=np.stack([np.bincount(T[m],im[m][:,k].astype(float),minlength=n)/tot for k in range(3)],1); r,g,b=c.T; return (r>g*1.10)&(g>b*1.02)&(r-b>22)&(tot>0),c
def inner(H,C,P,I):
    """keep only skin whose neighbours are covered too, so nothing changes at a collar or a cuff"""
    q=np.round(P*2000).astype(int); _,w=np.unique(q,axis=0,return_inverse=True); w=w.ravel(); W=w[I]; bad=np.zeros(w.max()+1,bool); bad[W[C&~H].ravel()]=True; return H&~bad[W].any(1)
def clean(f,im):
    j,P,U,N,I=load(f); n=im.shape[0]; S=1.69/max(P[:,1].max()-P[:,1].min(),1e-6); P=(P-P.min(0))*S; T,_=raster(P,U,I,n); C,c=skinlike(im,T,len(I)); H=inner(covered(P,N,I,C),C,P,I); m=(T>=0)&H[np.maximum(T,0)]; o=im.copy(); o[m]=(44,40,38); return o,int(H.sum()),int(m.sum())
if __name__=='__main__':
    from put_png import get,put; import shutil; R='../../the-road/site/road/assets/people/'; M='../site/mall/assets/people/'; G='../site/mall/get/person-'; K='../before_1222pm/people/'
    for n in sorted(q[:-4] for q in os.listdir(M) if q.endswith('.glb')):
        src=R+n+'.glb' if os.path.exists(R+n+'.glb') else None
        for tag,d in(('mall',M),('road',R)):
            w=d+n+'.webp'
            if not os.path.exists(w): continue
            b=K+tag+'_'+n+'.clothes.webp'; os.path.exists(b) or shutil.copy(w,b); im=np.asarray(Image.open(b).convert('RGB')); o,h,m=clean(src or M+n+'.glb',im)
            if m>400: Image.fromarray(o).save(w,quality=93,method=6)
            print(tag,n,'triangles',h,'dots',m,os.path.getsize(b)//1024,'->',os.path.getsize(w)//1024,'KB')
        g=G+n+'.glb'
        if os.path.exists(g) and src:
            b=K+'get_'+n+'.glb'; os.path.exists(b) or shutil.copy(g,b); o,h,m=clean(src,np.asarray(get(b))); shutil.copy(b,g); m>400 and put(g,Image.fromarray(o)); print('download',n,m,os.path.getsize(b)//1024,'->',os.path.getsize(g)//1024,'KB')
