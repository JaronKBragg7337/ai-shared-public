# the olive tree's picture sheet: four leaf sprays (two gray-green, two silver undersides), bark, stone pot, soil. 2048 square
from PIL import Image,ImageDraw,ImageFilter
import math,random,numpy as np
T='C:/Users/lilli/AppData/Local/Temp/claude/s/317588541935/scratchpad/ware_fair/'; TEX='C:/Users/lilli/Projects/heartbeat-observatory/lab/kingdom/assets/tex/'
N=2048; H=1344; W=512; SS=2; r=random.Random(9)
def leaf(d,x,y,a,L,w,cols,lo):
    """one narrow leaf from (x,y) along angle a, a little curved; one half darker, pale rib"""
    c=r.uniform(-.10,.10); up=[];dn=[];md=[]
    for i in range(25): t=i/24; q=w/2*max(0,math.sin(math.pi*t**.78))**.72; px=x+math.cos(a)*L*t-math.sin(a)*L*c*t*t; py=y+math.sin(a)*L*t+math.cos(a)*L*c*t*t; b=a+math.atan(2*c*t); md.append((px,py)); up.append((px-math.sin(b)*q,py+math.cos(b)*q)); dn.append((px+math.sin(b)*q,py-math.cos(b)*q))
    k=r.uniform(.84,1.13); col=tuple(int(min(255,v*k)) for v in r.choice(cols)); d.polygon(up+dn[::-1],fill=(*col,255)); d.polygon(md+dn[::-1],fill=(*(int(v*.86) for v in col),255)); d.line(md[:-2],fill=(*(min(255,int(v*1.02)) for v in lo),255),width=max(2,int(w*.07)))
def spray(silver):
    S=Image.new('RGBA',(W*SS,H*SS),(0,0,0,0)); d=ImageDraw.Draw(S); G=[(92,106,72),(104,118,84),(82,96,66),(112,125,92)]; V=[(154,162,138),(166,173,150),(144,152,128)]; h=H*SS; x0=W*SS/2
    path=lambda t:(x0+math.sin(t*2.6+ph)*W*SS*.045*t-math.sin(ph)*0,h*(.985-.80*t)); ph=r.uniform(0,6); L0=h*.225
    n=15; back=[];front=[]
    for i in range(n):
        t=.05+.93*i/(n-1); x,y=path(t)
        for s in(1,-1):
            if r.random()<.10: continue
            f=.72+.28*math.sin(math.pi*min(1,t*.95+.12)); a=-math.pi/2+s*r.uniform(.42,.86)*(1.12-.35*t); (front if r.random()<.55 else back).append((x,y,a,L0*f*r.uniform(.82,1.08)))
    x,y=path(.99); front.append((x,y,-math.pi/2+r.uniform(-.12,.12),L0*.72))
    def put(Q):
        for x,y,a,L in Q:
            sv=r.random()<(.62 if silver else .07); leaf(d,x,y,a,L,L*.205,V if sv else G,(176,180,160) if not sv else (196,200,184))
    put(back); P=[path(i/20) for i in range(21)]; [d.line((*p,*q),fill=(112,104,84,255),width=int(13-9*i/20)) for i,(p,q) in enumerate(zip(P,P[1:]))]; put(front)
    return S.resize((W,H),Image.LANCZOS)
L=Image.new('RGBA',(N,H),(0,0,0,0)); [L.paste(spray(i>1),(W*i,0)) for i in range(4)]
a=np.asarray(L).astype(float); al=a[...,3:]/255; rgb=a[...,:3]*al
def blur(x,s): return np.dstack([np.asarray(Image.fromarray(np.clip(x[...,i]*(255 if x.shape[2]==1 else 1),0,255).astype('uint8')).filter(ImageFilter.GaussianBlur(s))).astype(float)/(255 if x.shape[2]==1 else 1) for i in range(x.shape[2])])
acc,aw=rgb.copy(),al.copy()
for s in(3,9,30,90): b=blur(rgb,s); bw=blur(al,s); m=np.clip(1-aw,0,1)*(bw>.004); acc+=m*b/np.maximum(bw,1e-4); aw=np.clip(aw+m,0,1)
C=np.zeros((N,N,4),np.uint8); C[:H,:,:3]=np.clip(acc,0,255); C[:H,:,3]=np.clip(al[...,0]*255*1.1,0,255); C[H:,:,3]=255; C[H:,:,:3]=90; O=np.zeros((N,N,3),np.uint8); O[...,0]=255; O[...,1]=168; O[H:,:,1]=240
def tile(f,w,h,tint,gray=.6,con=1.0,rep=1):
    q=Image.open(f).convert('RGB').resize((w//rep,w//rep),Image.LANCZOS); s=Image.new('RGB',(w,h)); [s.paste(q,(x,y)) for x in range(0,w,w//rep) for y in range(0,h,w//rep)]; v=np.asarray(s).astype(float); g=v.mean(2,keepdims=True); v=v*(1-gray)+g*gray; v=(v/v.mean()-1)*con+1; return np.clip(v*np.array(tint)[None,None],0,255)
def fbm(w,h,s0,seed,oc=5):
    g=np.random.default_rng(seed); o=np.zeros((h,w))
    for i in range(oc): k=max(2,int(s0*2**i)); o+=np.asarray(Image.fromarray((g.random((max(2,k*h//w),k))*255).astype('uint8')).resize((w,h),Image.BICUBIC)).astype(float)/255/2**i
    return (o-o.min())/(o.max()-o.min())
import glob,os
bark=[p for p in('C:/Users/lilli/AI-Shared/agents/dello/the-road/site/road/assets/textures/bark.webp',TEX+'rough_wood.webp') if os.path.exists(p)]
from sys import argv
B=tile(argv[1],704,704,(120,110,96),.86,.95); f=fbm(704,704,3,4)[...,None]; B=B*(.72+.55*f); lich=np.clip((fbm(704,704,7,8)-.60)/.12,0,1)[...,None]; B=B*(1-lich*.45)+np.array((158,160,140))*lich*.45; C[H:,:704,:3]=np.clip(B,0,255)
# the pot: pale cast stone, darker and mossy low down, water marks from the rim
pw,ph_=1024,512; f=fbm(pw,ph_,4,2,7)[...,None]; g=fbm(pw,ph_,60,3,3)[...,None]; v=np.linspace(0,1,ph_)[:,None,None]; P=np.array((168,162,148))*(.80+.30*f)*(.88+.24*g); pit=np.clip((fbm(pw,ph_,90,6,2)-.80)/.05,0,1)[...,None]; P*=1-.22*pit
run=np.asarray(Image.fromarray((np.random.default_rng(5).random((6,90))*255).astype('uint8')).resize((pw,ph_),Image.BICUBIC)).astype(float)[...,None]/255; P*=1-.22*np.clip((run-.62)/.3,0,1)*np.clip(1-v*1.3,0,1); ms=np.clip((v-.62)/.38,0,1)*np.clip((f-.35)/.4,0,1); P=P*(1-ms*.45)+np.array((92,98,70))*ms*.45; P*=1-.25*np.clip((v-.90)/.1,0,1); C[H:H+ph_,704:1728,:3]=np.clip(P,0,255); O[H:H+ph_,704:1728,1]=215
s=fbm(320,320,20,12,4)[...,None]; S=np.array((58,42,30))*(.45+1.1*s); peb=np.clip((fbm(320,320,34,14,2)-.70)/.08,0,1)[...,None]; S=S*(1-peb*.6)+np.array((120,108,92))*peb*.6; C[H:H+320,1728:,:3]=np.clip(S,0,255)
C[1700:1800,1728:,:3]=(96,86,70); C[1800:1900,1728:,:3]=(46,34,44); O[1800:1900,1728:,1]=90; C[1900:,1728:,:3]=(70,82,58)
Image.fromarray(C).save(T+'olive_c.png'); Image.fromarray(O).save(T+'olive_orm.png'); Image.fromarray(np.zeros((64,64,3),np.uint8)).save(T+'olive_e.png'); Image.fromarray(np.where(C[...,3:]>110,C[...,:3],235).astype(np.uint8)).resize((1024,1024)).save(T+'olive_look.jpg')
