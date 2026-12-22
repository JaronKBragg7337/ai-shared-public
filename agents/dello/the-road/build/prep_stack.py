# side and end pictures of a stickered pack of boards (22 layers), sky for the page, all drawn here except the CC0 sky
import numpy as np; from PIL import Image, ImageDraw, ImageFilter; import os
R=np.random.default_rng(4); OUT='../site/road/assets/tex/'; oak=np.asarray(Image.open(OUT+'oak.webp').convert('RGB')).astype(float); rough=np.asarray(Image.open(OUT+'roughwood.webp').convert('RGB')).astype(float)
def grab(src,w,h,rot=False):
    s=src if not rot else src.transpose(1,0,2); H,W=s.shape[:2]; h2=max(4,min(H,h*2)); y=R.integers(0,H-h2+1); x=R.integers(0,W); s=np.roll(s,-x,1)[y:y+h2]; return np.asarray(Image.fromarray(s.astype(np.uint8)).resize((w,h),Image.LANCZOS)).astype(float)
W,H,N=1024,512,22; lay=H/N; side=np.zeros((H,W,3))+18; 
for i in range(N):
    y0=int(i*lay); hb=int(round(lay*.56)); t=grab(oak,W,hb,oak.shape[0]>0); t=t/t.mean()*np.array([190,150,104])*R.uniform(.84,1.10); sh=np.linspace(1.08,.80,hb)[:,None,None]; j0=R.integers(0,14); j1=W-R.integers(0,14); side[y0:y0+hb,j0:j1]=(t*sh)[:,j0:j1]
    for q in (.0167,.25,.5,.75,.9833): x=int(q*W); side[y0+hb:int((i+1)*lay),max(0,x-6):x+6]=np.array([128,104,76])*R.uniform(.8,1.1)
end=np.zeros((512,512,3))+16
for i in range(N):
    y0=int(i*lay); hb=int(round(lay*.56)); x=0
    while x<512:
        w=int(R.integers(48,92)); w=min(w,512-x); g=grab(rough,max(w-2,2),hb); c=np.array([176,132,88]); wax=R.random()<.5; c=np.array([150,34,28]) if wax and i%1==0 and R.random()<.55 else c; end[y0:y0+hb,x:x+max(w-2,2)]=g/g.mean()*c*R.uniform(.82,1.12); x+=w
    end[y0+hb:int((i+1)*lay)]=np.array([96,78,56])*R.uniform(.6,.9)
for n,a in(('stackside',side),('stackend',end)): Image.fromarray(np.clip(a,0,255).astype(np.uint8)).save(OUT+n+'.webp',quality=84,method=6); print(n,os.path.getsize(OUT+n+'.webp')//1024,'KB')
# sky: the CC0 late-afternoon sky, packed as colour / (1+colour) so bright cloud edges survive
import struct
def hdr(p):
    b=open(p,'rb').read(); i=b.index(b'\n\n')+2; j=b.index(b'\n',i); d=b[i:j].split(); h,w=int(d[1]),int(d[3]); p_=j+1; o=np.empty((h,w,4),np.uint8)
    for y in range(h):
        p_+=4
        for c in range(4):
            x=0
            while x<w:
                n=b[p_]; p_+=1
                if n>128: o[y,x:x+n-128,c]=b[p_]; p_+=1; x+=n-128
                else: o[y,x:x+n,c]=np.frombuffer(b,np.uint8,n,p_); p_+=n; x+=n
    return o[...,:3].astype(np.float32)*np.exp2(o[...,3:].astype(np.float32)-136)
a=hdr('C:/Users/lilli/Projects/hb-render/assets/hdri/qwantani_late_afternoon_puresky_2k.hdr'); i=np.unravel_index(a.sum(2).argmax(),a.shape[:2]); print('sky',a.shape,'sun at u,v',i[1]/a.shape[1],i[0]/a.shape[0],'median',np.median(a[:480].reshape(-1,3),0),'max',a.max())
up=a[:a.shape[0]//2+24]; k=1/np.median(up.sum(2)/3); m=np.clip(up*k*.55,0,None); e=np.sqrt(m/(1+m)); Image.fromarray((e*255+.5).astype(np.uint8)).save(OUT+'sky.webp',quality=88,method=6); print('sky',e.shape,os.path.getsize(OUT+'sky.webp')//1024,'KB')
