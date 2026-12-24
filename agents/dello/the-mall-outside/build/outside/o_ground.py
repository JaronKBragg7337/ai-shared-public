# Paints the ground pictures.   python o_ground.py
#  lotmask.webp   the whole lot from above: red = snow (half = its edge), green = wet, blue = dark tar (low) to dried salt (high)
#  snow_n.webp    soft wind-pressed snow, as bumps       footpath.webp + footpath_n.webp   a trodden path with boot prints
import math,random,os,numpy as np; from PIL import Image,ImageDraw,ImageFilter; from o_layout import *
HERE=os.path.dirname(os.path.abspath(__file__)); OUT=HERE+'/../../site/mall/assets/tex/'
def noise(w,h,f,oct=4,seed=0):
    r=np.random.RandomState(seed); o=np.zeros((h,w),np.float32); a=1.; fx,fy=f if isinstance(f,tuple) else (f,max(1,round(f*h/w)))
    for _ in range(oct):
        g=np.pad(r.rand(fy,fx),((2,2),(2,2)),mode='wrap'); im=Image.fromarray((g*65535).astype(np.uint16).astype(np.int32),'I').convert('F').resize((int(w*(fx+4)/fx),int(h*(fy+4)/fy)),Image.BICUBIC); q=np.asarray(im,np.float32)/65535; ox,oy=int(2*w/fx),int(2*h/fy); o+=a*q[oy:oy+h,ox:ox+w]; a*=.5; fx*=2; fy*=2
    return (o-o.min())/(o.max()-o.min())
S=lambda a,b,v:(lambda t:t*t*(3-2*t))(np.clip((v-a)/(b-a),0,1))
def normal(h,k,wrap=True):
    gx=(np.roll(h,-1,1)-np.roll(h,1,1))*k; gy=(np.roll(h,-1,0)-np.roll(h,1,0))*k; l=np.sqrt(gx*gx+gy*gy+1); return np.stack([-gx/l*.5+.5,-gy/l*.5+.5,1/l*.5+.5],2)
def save(a,n,q=80): Image.fromarray((np.clip(a,0,1)*255+.5).astype(np.uint8)).save(OUT+n+'.webp',quality=q,method=6); print(n,a.shape[:2],os.path.getsize(OUT+n+'.webp')//1024,'KB')
# ------------------------------------------------------------ the lot
W,H=1536,1100; x0,y0,x1,y1=MASK; X,Y=np.meshgrid(x0+(np.arange(W)+.5)/W*(x1-x0),y0+(np.arange(H)+.5)/H*(y1-y0)); c36,s36=math.cos(math.radians(36)),math.sin(math.radians(36)); UU,VV=X*c36+Y*s36,-X*s36+Y*c36      # the yard's own terms
def box(px,py,a,b,c,d,r=.6): cx,cy,hx,hy=(a+c)/2,(b+d)/2,(c-a)/2-r,(d-b)/2-r; qx,qy=np.abs(px-cx)-hx,np.abs(py-cy)-hy; return np.hypot(np.maximum(qx,0),np.maximum(qy,0))+np.minimum(np.maximum(qx,qy),0)-r
pave=np.minimum(box(X,Y,*PAVE,2.),box(UU,VV,*PAVEY,1.5)); pave=np.minimum(pave,box(X,Y,-9,34,9.5,47,1.)); d=-pave      # d<0: snow
for r in ISLES: d=np.minimum(d,box(X,Y,*r,1.))
for r in(DIVIDE,BACK): d=np.minimum(d,box(UU,VV,*r,.6))

for hx,hy,ha,hb in(HEAP,HEAP2): d=np.minimum(d,(np.hypot((X-hx)/ha,(Y-hy)/hb)-1)*min(ha,hb))      # where the plow left its heaps
n1,n2,n3=noise(W,H,26,4,1),noise(W,H,70,4,2),noise(W,H,8,4,3); drive=np.zeros_like(X); track=np.zeros_like(X)
def lane(c,lo,hi,ax):
    global drive,track
    p,q=(X,Y) if ax==0 else (Y,X); on=S(lo-2,lo+1,q)*(1-S(hi-1,hi+2,q)); w=(noise(W,H,(9,5),2,int(abs(c)*7)+3)-.5)*.7; e=np.abs(p-c-w); drive=np.maximum(drive,on*(1-S(1.3,1.9,e))); track=np.maximum(track,on*np.exp(-((e-.78)/.20)**2))
for c in(-1.75,1.75): lane(c,52,79,0)
for c in(15.8,19.1): lane(c,50,79,0)
for c in(47.7,50.4): lane(c,-9,25,1)
for c in(74.7,77.7): lane(c,-20,25,1)
stall=np.zeros_like(X)
for a,b,s,n,ax in ROWS: lo,hi=min(a,b),max(a,b); p,q=(X,Y) if ax==0 else (Y,X); stall=np.maximum(stall,((p>lo)&(p<hi)&(q>s)&(q<s+n*PITCH)).astype(np.float32))
stall=np.asarray(Image.fromarray((stall*255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(5)),np.float32)/255
# old snow the plow missed: thin, broken, never where cars drive
left=S(.56,.82,n1*.55+n2*.45+.10*stall)*(1-drive)*(1-.8*track); snow=.5-d/2.; snow=np.maximum(snow,left*.66*(.8+.4*n2)); snow=np.where(d>1.2,np.maximum(snow-.0,0),snow)
wet=np.clip(S(3.4,.2,d)*(.35+.9*n1)+.55*track*S(.35,.7,n3)+S(.60,.74,n3)*.75*(1-stall*.5)+.10*n2,0,1)*(d>-.3)
salt=.5+.30*drive*(1-track)*(.5+n1)+.14*(n2-.5)+.12*(n3-.5)-.16*track
# rubber and oil where engines stand, tar poured into the long cracks
for a,b,s,n,ax in ROWS:
    for i in range(n): x,y,_=rowpt((a,b,s,n,ax),i,.60); salt-=.20*np.exp(-(((X-x)/.42)**2+((Y-y)/.55)**2))*(.4+.6*h2(i,int(a*10),4))
R=random.Random(6); t=Image.new('L',(W*2,H*2),0); g=ImageDraw.Draw(t); PXM=W*2/(x1-x0)
def crack(x,y,a,L):
    p=[]; 
    for _ in range(int(L/.45)): a+=R.uniform(-.34,.34); x+=math.cos(a)*.45; y+=math.sin(a)*.45; p.append(((x-x0)*PXM,(y-y0)*PXM))
    g.line(p,fill=255,width=3,joint='curve')
for y in(52.9,61.7,70.4,79.0): crack(-20,y,0,46)
for x in(-9.5,0.2,8.8,17.5): crack(x,46,math.pi/2,38)
for _ in range(26): crack(R.uniform(-20,24),R.uniform(47,82),R.uniform(0,6.28),R.uniform(3,9))
t=np.asarray(t.resize((W,H),Image.LANCZOS),np.float32)/255; salt=np.clip(salt,0,1)*(1-np.clip(t*1.25,0,1)*.92)
save(np.stack([np.clip(snow,0,1),wet,np.clip(salt,0,1)],2),'lotmask',86)
# ------------------------------------------------------------ snow, close up
N=512; h=noise(N,N,5,3,21)*1.0+noise(N,N,(6,14),3,22)*.55+noise(N,N,60,3,23)*.10+noise(N,N,200,1,24)*.035; save(normal(h,9),'snow_n',82)
# ------------------------------------------------------------ the footpath: 3 m across (left to right) by 6 m along (top to bottom)
PW,PH=512,1024; K=2; hgt=np.zeros((PH*K,PW*K),np.float32); px=PW*K/3.; R=random.Random(12)
def sole(L=.30):
    """one boot pressed into snow, drawn once, in metres: rounded heel, narrow waist, wide toe"""
    n=int(L*1.5*px); yy,xx=np.mgrid[0:n,0:n]; u=(xx-n/2)/px; v=(yy-n/2)/px; t=np.clip(.5-v/L,-.2,1.2); wd=np.interp(t,[-.2,0,.04,.12,.26,.42,.58,.74,.88,.96,1.,1.2],[-.02,0,.020,.036,.040,.033,.043,.054,.044,.026,0,-.02])*1.02; c=.006*np.sin(np.clip(t,0,1)*3.1); e=wd-np.abs(u-c); e=np.minimum(e,np.minimum(t,1-t)*L*1.4); m=S(-.006,.016,e); tr=.5+.5*np.sin(v*2*np.pi/.030+np.abs(u)*70); return m*(.82+.18*tr*(np.abs(t-.44)>.08)),S(-.05,-.004,e)*(1-S(-.004,.012,e))
M_,RIM=sole()
def step(x,y,a,k,flip,old):
    s=k; f=lambda q:np.asarray(Image.fromarray((q*255).astype(np.uint8)).resize((int(q.shape[1]*s),int(q.shape[0]*s)),Image.BICUBIC).rotate(a,Image.BICUBIC).filter(ImageFilter.GaussianBlur(old*5)),np.float32)/255; A,B=f(M_ if flip>0 else M_[:,::-1]),f(RIM); n=A.shape[0]; iy=(int(y*px)-n//2+np.arange(n))%(PH*K); ix=int(x*px)-n//2+np.arange(n); ok=(ix>=0)&(ix<PW*K); q=np.ix_(iy,ix[ok]); d=R.uniform(.55,1.0)*(1-.55*old); keep=1-A[:,ok]*.85; hgt[q]=hgt[q]*keep-A[:,ok]*d+B[:,ok]*.26*(1-old)
wx=lambda x:(x-1.5)/1.5; X_=np.linspace(-1.5,1.5,PW*K); base=noise(PW*K,PH*K,(6,12),4,31)
lanes=[(R.gauss(0,.42),R.choice((1,-1)),1-i/11) for i in range(12)]      # people coming and going: the first ones are half filled in, the last are fresh
for lane_,dr,old in lanes:
    y=R.uniform(0,.7); side=1; k=R.choice((.80,.90,.98,1.04)); m=round(6/(.66*k)); st=6/m; w0,w1=R.uniform(0,6.28),R.uniform(.04,.12)
    for i in range(m//2*2): step(1.5+lane_+w1*math.sin(w0+i/m*6.283)+side*R.uniform(.07,.12),(y+i*6/(m//2*2)+R.uniform(-.05,.05))%6,(0 if dr>0 else 180)+R.uniform(-10,10)-side*dr*6,k,side,max(0,old)**1.3); side=-side
tread=(1-S(.80,1.28,np.abs(X_)+(noise(PW*K,PH*K,(5,10),3,33)-.5)*.5)); hh=hgt*.050*(.55+.45*tread)+base*.055+noise(PW*K,PH*K,(40,80),3,34)*.018*(1+tread)-tread*.03; f=lambda a:np.asarray(Image.fromarray(a).resize((PW,PH),Image.LANCZOS),np.float32)
hs=f(hh.astype(np.float32)); save(normal(hs,PW/3./2*1.2),'footpath_n',82); pr=np.clip(-f(hgt),0,1); tr=f(tread.astype(np.float32)); col=np.array([.905,.918,.945])[None,None]*(1-.10*tr-.13*pr*(.6+.4*tr)-.05*(1-f(base.astype(np.float32)))*tr)[...,None]; dirt=f(noise(PW*K,PH*K,(22,44),4,35).astype(np.float32)); dm=S(.60,.80,dirt)*tr*.20; col=col*(1-dm[...,None])+np.array([.62,.585,.54])*dm[...,None]; save(col,'footpath',80)
