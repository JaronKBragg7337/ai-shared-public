# clear lenses for the safety glasses: a dark rim stays, the middle is cut out of the picture
import json,numpy as np
from PIL import Image
import os
J={os.path.basename(k)[:-4]:v[0]['tris'] for k,v in json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'lens.json'))).items()}
def fix(im,who):
    im=im.convert('RGBA'); K=4; w,h=im.size; a=np.asarray(im).copy(); clear=np.zeros((h,w)); inside=np.zeros((h,w))
    for t in J[who]:
        p=np.array([[u*w,(1-v)*h] for u,v,_,_ in t]); z=np.array([q[2] for q in t]); x=np.array([q[3] for q in t])
        x0,y0=np.floor(p.min(0)).astype(int)-1; x1,y1=np.ceil(p.max(0)).astype(int)+1; x0=max(x0,0);y0=max(y0,0);x1=min(x1,w);y1=min(y1,h)
        gx,gy=np.meshgrid((np.arange((x1-x0)*K)+.5)/K+x0,(np.arange((y1-y0)*K)+.5)/K+y0)
        d=(p[1,1]-p[2,1])*(p[0,0]-p[2,0])+(p[2,0]-p[1,0])*(p[0,1]-p[2,1])
        if abs(d)<1e-9: continue
        A=((p[1,1]-p[2,1])*(gx-p[2,0])+(p[2,0]-p[1,0])*(gy-p[2,1]))/d; B=((p[2,1]-p[0,1])*(gx-p[2,0])+(p[0,0]-p[2,0])*(gy-p[2,1]))/d; C=1-A-B; m=(A>=0)&(B>=0)&(C>=0)
        Z=A*z[0]+B*z[1]+C*z[2]; X=np.abs(A*x[0]+B*x[1]+C*x[2])
        nose=np.clip((.13-X)/.13,0,1)*.42                  # the frame rises over the nose
        o=m&(Z<.80)&(Z>.14+nose)&(X>.055)&(X<.985)
        r=lambda q:q.reshape(y1-y0,K,x1-x0,K).mean((1,3)); clear[y0:y1,x0:x1]+=r(o.astype(float)); inside[y0:y1,x0:x1]+=r(m.astype(float))
    clear=np.clip(clear,0,1); s=np.clip(inside*1.0,0,1)>.02
    a[s,:3]=(38,38,40); a[...,3]=np.where(clear>0,np.minimum(a[...,3],(255*(1-clear)).astype(int)),a[...,3])
    return Image.fromarray(a,'RGBA'),int((clear>.5).sum())
if __name__=='__main__':
    import shutil
    D=os.path.join(os.path.dirname(os.path.abspath(__file__)),'../site/road/assets/people/'); O=os.path.join(D,'../../../../before_shirts/'); os.makedirs(O,exist_ok=True)
    for who in J:
        src=D+who+'.webp'; keep=O+who+'_lens.webp'
        if not os.path.exists(keep): shutil.copy2(src,keep)
        im,n=fix(Image.open(keep),who); im.save(src,quality=90,method=6,exact=True); print(who,'clear px',n,os.path.getsize(keep),'->',os.path.getsize(src))
