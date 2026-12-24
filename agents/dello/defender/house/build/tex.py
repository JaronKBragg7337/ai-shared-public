# The Defender, courthouse: surface pictures. Everything repeats cleanly. python tex.py
import numpy as np,os; from PIL import Image,ImageDraw,ImageFont,ImageFilter
H=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); O=H+'/../site/lab/the-defender-3d/a/house/'; os.makedirs(O,exist_ok=True)
P='C:/Users/lilli/Projects/'; CF=P+'cafe-sonnet/build/tex/'; W2=P+'hb-world2-phase3/engine/hub/assets/textures/'
def noise(n,f,oct=5,seed=0,fy=None):
    r=np.random.RandomState(seed); out=np.zeros((n,n)); a=1; fx=f; fy=fy or f
    for _ in range(oct):
        fx_,fy_=min(fx,n),min(fy,n); g=r.rand(fy_,fx_)
        def ax(m): x=np.arange(n)/n*m; i=x.astype(int); t=x-i; return i%m,(i+1)%m,t*t*(3-2*t)
        x0,x1,tx=ax(fx_); y0,y1,ty=ax(fy_); A=g[np.ix_(y0,x0)]; B=g[np.ix_(y0,x1)]; C=g[np.ix_(y1,x0)]; D=g[np.ix_(y1,x1)]
        out+=a*((A*(1-tx)+B*tx)*(1-ty)[:,None]+(C*(1-tx)+D*tx)*ty[:,None]); a*=.5; fx*=2; fy*=2
    return (out-out.min())/(out.max()-out.min())
s2l=lambda a:np.where(a<=.04045,a/12.92,((a+.055)/1.055)**2.4); l2s=lambda a:np.where(a<=.0031308,a*12.92,1.055*np.clip(a,1e-9,None)**(1/2.4)-.055)
MEAN={}
def save(a,n,q=80,lin=False):
    a=np.clip(a,0,1); a=l2s(a) if lin else a
    if a.ndim==2: a=np.repeat(a[...,None],3,2)
    Image.fromarray((np.clip(a,0,1)*255+.5).astype(np.uint8)).save(O+n+'.webp',quality=q,method=6)
    if not n.endswith('_n'): MEAN[n]=[round(float(v),4) for v in s2l(a).mean((0,1))]
def normal(h,n,k,size=None,q=78):
    dx=(np.roll(h,-1,1)-np.roll(h,1,1))*k; dy=(np.roll(h,-1,0)-np.roll(h,1,0))*k; v=np.stack([-dx,dy,np.ones_like(h)],2); v/=np.linalg.norm(v,axis=2,keepdims=True); im=Image.fromarray(((v*.5+.5)*255+.5).astype(np.uint8))
    if size: im=im.resize((size,size),Image.LANCZOS)
    im.save(O+n+'_n.webp',quality=q,method=6)
load=lambda f,n=1024:np.asarray(Image.open(f).convert('RGB').resize((n,n),Image.LANCZOS),np.float32)/255
rs=np.random.RandomState(11)
# ---- oak: the grain of a real white oak veneer (Poly Haven, CC0), stained the honey brown of a 1900s courthouse, with the flecks of quarter-sawn boards
N=1024; g=s2l(load(CF+'white_oak_veneer_diff.jpg')).mean(2); lo=np.asarray(Image.fromarray((g*255*3).clip(0,255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(90)),np.float32)/255/3; d=np.clip(g/np.maximum(lo,.02),.4,1.7); d=(d/d.mean())
fine=noise(N,256,3,5,8); d=d**1.5*(.90+.20*fine); band=noise(N,6,3,6,1); fl=Image.new('L',(N,N),0); dr=ImageDraw.Draw(fl)
for _ in range(1500):
    x,y=rs.rand(2)*N; 
    if band[int(y),int(x)]<.50: continue
    L=rs.gamma(3,7)+6; w=rs.rand()*1.6+.7; a=(rs.rand()-.5)*.55+.12; c,s=np.cos(a),np.sin(a); pts=[(x-c*L,y-s*L),(x+s*w,y-c*w),(x+c*L,y+s*L),(x-s*w,y+c*w)]
    for ox in(-N,0,N):
        for oy in(-N,0,N): 
            if -60<x+ox<N+60 and -60<y+oy<N+60: dr.polygon([(p+ox,q+oy) for p,q in pts],fill=int(60+rs.rand()*110))
fl=np.asarray(fl.filter(ImageFilter.GaussianBlur(.8)),np.float32)/255; t=np.clip((d-.45)/1.1,0,1)+fl*.16; A,B,C=(np.array(v) for v in((.150,.068,.025),(.300,.150,.058),(.440,.245,.108))); t=np.clip(t,0,1)[...,None]
oak=np.where(t<.5,A+(B-A)*t*2,B+(C-B)*(t-.5)*2); oak*=1+(noise(N,3,3,9)[...,None]-.5)*.16; save(oak,'oak',80,True); normal(d*.5+fl*.3,'oak',1.1,512)
# ---- limestone: buff grey, fine grain, a few shells
n1,n2,n3=noise(N,5,5,21),noise(N,128,3,22),rs.rand(N,N); L=.60+(n1-.5)*.09+(n2-.5)*.16+(noise(N,300,2,24)-.5)*.16+(n3-.5)*.08; fk=noise(N,90,2,23); L-=np.clip(fk-.74,0,1)*.7; lime=np.stack([L*1.0,L*.925,L*.79],2); lm5=lime[::2,::2]
save(lime[:512,:512]*0+np.asarray(Image.fromarray((l2s(np.clip(lime,0,1))*255).astype(np.uint8)).resize((512,512),Image.LANCZOS),np.float32)/255,'lime',78)
# ---- ashlar: the same stone in blocks. 2.88 m square, six courses of 48 cm
px=N/2.88; crs=6; ch=N/crs; Y,X=np.mgrid[0:N,0:N].astype(np.float32); r=(Y//ch).astype(int); off=(r%2)*(N/6); bx=((X+off)//(N/3)).astype(int)%3; ex=(X+off)%(N/3); ey=Y%ch; e=np.minimum(np.minimum(ex,N/3-ex),np.minimum(ey,ch-ey))/px; tint=np.random.RandomState(3).rand(crs,3,3); tb=tint[r,bx]; ash=lime*(.93+.13*tb[...,:1])*(1+(tb[...,1:2]-.5)*np.array([.05,0,-.06])); j=np.clip((e-.004)/.004,0,1); ash=ash*(.50+.50*j[...,None]); st=noise(N,40,4,31,3); ash*=1-.10*np.clip(st-.55,0,1)[...,None]*2; save(ash,'ashlar',78,True); normal(np.clip((e-.003)/.010,0,1)*1.0+(n2-.5)*.10,'ashlar',2.2,1024,70)
# ---- terrazzo: small chips, ground flat. 1.5 m square
from math import tau
base=np.stack([np.full((N,N),c) for c in(.77,.715,.615)],2)+(noise(N,64,3,1)[...,None]-.5)*.05; pal=np.array([(.88,.84,.76),(.50,.44,.36),(.62,.50,.38),(.80,.72,.60),(.36,.33,.29),(.58,.55,.49),(.25,.25,.23)]); M=15000; Pp=rs.rand(M,2)*N; Wd=rs.rand(M)**2.4*6.0+1.1; col=pal[rs.choice(7,M,p=[.30,.14,.12,.22,.06,.12,.04])]*(rs.rand(M,1)*.18+.9); im=Image.fromarray((base*255).astype(np.uint8)); dr=ImageDraw.Draw(im)
for i in np.argsort(-Wd):
    k=rs.randint(4,8); a0=rs.rand()*tau; pts=[(Pp[i][0]+np.cos(a0+j/k*tau)*Wd[i]*(.6+.6*rs.rand()),Pp[i][1]+np.sin(a0+j/k*tau)*Wd[i]*(.6+.6*rs.rand())) for j in range(k)]
    for ox in(-N,0,N):
        for oy in(-N,0,N):
            if -12<Pp[i][0]+ox<N+12 and -12<Pp[i][1]+oy<N+12: dr.polygon([(a+ox,b+oy) for a,b in pts],fill=tuple(int(v*255) for v in col[i]))
ta=np.asarray(im.filter(ImageFilter.GaussianBlur(.6)),np.float32)/255; save(ta*.66+ta.mean((0,1))*.34,'terr',80)
# ---- marble for the hall walls: warm white with soft grey-brown veins
n1=noise(N,3,6,2); n2=noise(N,4,6,3); v=np.abs(np.sin((X/N*2+Y/N*1)*np.pi*2+(n1-.5)*9)); v2=np.abs(np.sin((X/N*1-Y/N*3)*np.pi*2+(n2-.5)*12)); ve=np.exp(-v*13)*.55*n2+np.exp(-v2*22)*.40*n1; cl=(noise(N,4,5,8)-.5)*.13; m=np.stack([.80-ve*.40+cl,.735-ve*.40+cl,.645-ve*.36+cl],2); m=m*1.10; m-=np.stack([(noise(N,2,6,14)-.5)*k for k in(.10,.13,.17)],2)+((rs.rand(N,N)-.5)*.02)[...,None]; save(m,'marb',78)
# ---- carpet: cut loop, one tone, a small woven lattice. Grey: the building tints it
n=512; Y,X=np.mgrid[0:n,0:n].astype(np.float32); lp=np.sin(X/n*tau*64)*np.sin(Y/n*tau*64+np.sin(X/n*tau*64)*.6); c=.70+rs.rand(n,n)*.24+lp*.05; u=(X/n*4)%1-.5; w=(Y/n*4)%1-.5; dia=np.abs(np.abs(u)+np.abs(w)-.5); c=np.where(dia<.030,c*1.075,c); c=np.where(np.hypot(u,w)<.075,c*1.24,c); c=np.where((np.abs(np.abs(u)+np.abs(w)-.30)<.018),c*.90,c); c=np.asarray(Image.fromarray((np.clip(c*.80,0,1)*255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(.5)),np.float32)/255; save(c,'carp',72); normal(lp*.5+c,'carp',1.2,512,70)
# ---- leather: pebbled grain
n=512; G=64; jit=np.random.RandomState(8).rand(G,G,2); Y,X=np.mgrid[0:n,0:n].astype(np.float32)/n*G; f1=np.full((n,n),9.); f2=f1.copy()
for i in(-1,0,1):
    for k in(-1,0,1): cx=np.floor(X)+k; cy=np.floor(Y)+i; q=jit[cy.astype(int)%G,cx.astype(int)%G]; dd=np.hypot(cx+q[...,0]-X,cy+q[...,1]-Y); f2=np.minimum(np.maximum(f1,dd),f2); f1=np.minimum(f1,dd)
h=np.clip((f2-f1)*2.2,0,1); normal(h,'leat',.9,512,72); save((.80+.13*h+(noise(n,6,4,3)-.5)*.16),'leat',72)
# ---- outside ground (ambientCG and Poly Haven, CC0)
gr=load(W2+'Grass005_color.webp',512); l=gr.mean(2,keepdims=True); gr=l+(gr-l)*.62; save(gr*np.array([1.02,.94,.95]),'grass',70)
co=load(W2+'Concrete034_color.webp',512); l=co.mean(2,keepdims=True); save((.66+(l-l.mean())*1.1+(rs.rand(512,512,1)-.5)*.09)*np.array([1.,.97,.91]),'conc',72)
aS=load(CF+'asphalt_02_diff.jpg',512); l=aS.mean(2,keepdims=True); save(np.clip(.29+(l-l.mean())*.9,0,1)*np.array([1.,1.,1.02]),'asph',72)
# ---- the unevenness of real surfaces: red = slow cloudiness, green = the skin of rolled paint
n=256; a=noise(n,4,6,31); a=(a-a.min())/(a.max()-a.min()); b=noise(n,48,3,32)*.6+rs.rand(n,n)*.4; b=(b-b.min())/(b.max()-b.min()); Image.fromarray((np.stack([a,b,a],2)*255).astype(np.uint8)).save(O+'det.webp',quality=80,method=6); print('det',os.path.getsize(O+'det.webp'),a.mean(),b.mean())
# ---- a spray of leaves with clear edges, for the street trees
n=256; S=n*4; im=Image.new('RGBA',(S,S),(60,82,34,0)); dr=ImageDraw.Draw(im); rl=np.random.RandomState(12)
for i in range(230):
    a=rl.rand()*tau; q=(rl.rand()**.62)*S*.46; cx,cy=S/2+np.cos(a)*q,S/2+np.sin(a)*q; b=a+rl.normal()*.9; L_=S*(.050+.035*rl.rand()); W_=L_*.52; j=.55+.75*rl.rand()*(.55+.45*(i/230)); c=tuple(int(np.clip(v*j,0,1)*255) for v in(.40+.10*rl.rand(),.50,.20)); P=[]
    for t in range(9): u=t/8; P.append((u*2-1,np.sin(u*np.pi)**.8))
    P=P+[(x,-y) for x,y in P[::-1]]; dr.polygon([(cx+np.cos(b)*x*L_-np.sin(b)*y*W_,cy+np.sin(b)*x*L_+np.cos(b)*y*W_) for x,y in P],fill=(*c,255)); dr.line([(cx-np.cos(b)*L_,cy-np.sin(b)*L_),(cx+np.cos(b)*L_,cy+np.sin(b)*L_)],fill=tuple(int(v*.72) for v in c)+(255,),width=5)
im=im.resize((n,n),Image.LANCZOS); im.save(O+'leaf.webp',quality=72,alpha_quality=80,method=6); print('leaf',os.path.getsize(O+'leaf.webp'),'cover',(np.asarray(im)[...,3]>127).mean())
import json; json.dump(MEAN,open(H+'/out/mean.json','w')); print(MEAN); print({f:os.path.getsize(O+f)//1024 for f in sorted(os.listdir(O)) if f.endswith('.webp')})
