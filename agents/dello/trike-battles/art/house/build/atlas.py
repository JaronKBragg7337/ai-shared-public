# Paints the one shared sheet: wood, painted boards, tin, steel, brass, cloth, quilt, rug, dials, pictures. Plain python, a few seconds.
# out: tex/col.png (sRGB), tex/nor.png, tex/orm.png (R unused=1, G rough, B metal), tex/cells.json
import numpy as np, json, math, os, sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter
HERE=os.path.dirname(os.path.abspath(__file__)); O=os.path.join(HERE,'..','tex')+'/'; os.makedirs(O,exist_ok=True)
S=2048; C=np.full((S,S,3),.5); H=np.zeros((S,S)); R=np.full((S,S),.7); M=np.zeros((S,S)); K=np.full((S,S),1.); cells={}
F=lambda s,f='georgia.ttf': ImageFont.truetype('C:/Windows/Fonts/'+f,s)
def noise(h,w,s,seed=0,sx=None):
    r=np.random.default_rng(seed); o=np.zeros((h,w)); amp=1; tot=0; sx=sx or s
    while max(s,sx)>=2:
        gh,gw=max(1,round(h/max(s,1))),max(1,round(w/max(sx,1))); g=r.random((gh,gw)); yi=np.arange(h)*gh/h; xi=np.arange(w)*gw/w; y0=yi.astype(int); x0=xi.astype(int); fy=(yi-y0)[:,None]; fx=(xi-x0)[None]; fy=fy*fy*(3-2*fy); fx=fx*fx*(3-2*fx); A=g[y0%gh][:,x0%gw]; B=g[y0%gh][:,(x0+1)%gw]; D=g[(y0+1)%gh][:,x0%gw]; E=g[(y0+1)%gh][:,(x0+1)%gw]
        o+=amp*((A*(1-fx)+B*fx)*(1-fy)+(D*(1-fx)+E*fx)*fy); tot+=amp; amp*=.55; s/=2; sx/=2
    return o/tot
st=lambda x,a,b: np.clip((x-a)/(b-a),0,1)
sm=lambda x,a,b: (lambda t:t*t*(3-2*t))(st(x,a,b))
def put(n,x,y,w,h,c,hh,r,m,k=1.):
    """k = how strong its bumps are"""
    cells[n]=[x,y,w,h]; C[y:y+h,x:x+w]=c; H[y:y+h,x:x+w]=hh; R[y:y+h,x:x+w]=r; M[y:y+h,x:x+w]=m; K[y:y+h,x:x+w]=k
rgb=lambda *a: np.array(a,float)
def mix(a,b,t): t=t[...,None] if np.ndim(t)==2 else t; return a*(1-t)+b*t
def grain(h,w,seed,knots=1):
    """long wood grain, 0..1, darker = the lines"""
    yy,xx=np.mgrid[0:h,0:w].astype(float); r=np.random.default_rng(seed); wob=(noise(h,w,h*1.2,seed+1,w*.5)-.5)*h*.55; kn=np.zeros((h,w))
    for _ in range(knots):
        kx,ky=r.uniform(.1,.9)*w,r.uniform(.25,.75)*h; q=np.exp(-(((xx-kx)/(h*.42))**2+((yy-ky)/(h*.20))**2)); wob+=(yy-ky)*q*.9; kn+=np.exp(-(((xx-kx)/(h*.13))**2+((yy-ky)/(h*.085))**2)**1.5)
    fr=r.uniform(5,8); g=.5+.5*np.sin((yy+wob)/h*2*math.pi*fr+3*(noise(h,w,h*.6,seed+2,w*.6)-.5)); fine=noise(h,w,2.6,seed+3,170); fib=noise(h,w,1.6,seed+4,46)
    return np.clip(.55*g**1.5+.45*st(fine,.25,.75),0,1)*.75+.25*fib,np.clip(kn,0,1)
def edge(h,w,px,seed,amt=3.):
    """0 at the rim of a board, 1 inside, a little uneven like a worn corner"""
    yy,xx=np.mgrid[0:h,0:w].astype(float); n=(noise(h,w,14,seed,60)-.5)*amt*2; d=np.minimum(np.minimum(yy,h-1-yy),np.minimum(xx,w-1-xx)); return np.clip((d+n)/px,0,1)
def nails(c,hh,r,m,h,w,seed,rust=True):
    rr=np.random.default_rng(seed); yy,xx=np.mgrid[0:h,0:w].astype(float)
    for x in(17,w-18):
        for y in(h*.27,h*.73):
            x_,y_=x+rr.uniform(-3,3),y+rr.uniform(-3,3); d=np.hypot(xx-x_,yy-y_); k=d<4.2; c[k]=rgb(.17,.13,.11)*(1.6-.6*(d[k]/4.2))[:,None]; hh+=np.where(d<4.2,.55*(1-(d/4.2)**2),0)-.35*np.exp(-((d-5.5)/1.3)**2); m[k]=.7; r[k]=.55
            s=np.exp(-((yy-y_)/3.5)**2)*np.exp(-np.abs(xx-x_)/26.)*.45; c[:]=mix(c,rgb(.23,.12,.07),s*(.6 if rust else .3))
# ---- boards: 8 bare, 8 painted -----------------------------------------------------------------------------------
w,h=1024,96
for i in range(8):
    x,y=(i%2)*1024,(i//2)*96; g,kn=grain(h,w,100+i*7,[1,2,0,1,2,1,0,3][i]); e=edge(h,w,6,200+i); big=noise(h,w,80,300+i,260)
    base=[(.62,.49,.36),(.56,.45,.35),(.66,.54,.41),(.58,.47,.38),(.63,.50,.36),(.55,.46,.38),(.68,.55,.40),(.60,.47,.35)][i]; c=rgb(*base)[None,None]*(.62+.50*g+.30*(big-.5))[...,None]; c=mix(c,rgb(.24,.15,.09),kn*.75)
    ck=st(noise(h,w,3,400+i,300),.70,.76)*st(big,.45,.6); c=mix(c,rgb(.14,.10,.07),ck*.85); grey=st(noise(h,w,30,500+i,200),.5,.8)*.35; c=mix(c,rgb(.55,.52,.48)*(.7+.4*g)[...,None],grey)
    c*=(.50+.50*e**.8)[...,None]; hi=np.exp(-((e-.55)/.25)**2)*st(noise(h,w,20,600+i,60),.45,.7); c=mix(c,rgb(.80,.68,.52),hi*.35)
    hh=-1.8*(1-e)**2+g*.35-ck*1.1-kn*.2; r=.74-.10*g+.12*grey; m=np.zeros((h,w)); r=np.broadcast_to(r,(h,w)).copy(); nails(c,hh,r,m,h,w,700+i); put('wood%d'%i,x,y,w,h,c,hh,r,m,1.6)
for i in range(8):
    x,y=(i%2)*1024,384+(i//2)*96; g,kn=grain(h,w,130+i*7,1); e=edge(h,w,7,230+i,4.5); big=noise(h,w,80,330+i,260); c=np.broadcast_to(rgb(.86,.85,.82),(h,w,3))*(.93+.10*(big-.5)-.06*(1-g))[...,None]
    wear=[.62,.70,.58,.74,.66,.60,.72,.55][i]; ch=st(noise(h,w,16,430+i,90)*.62+noise(h,w,5,431+i,30)*.24+.34*(1-e),wear,wear+.03); under=rgb(.47,.36,.27)*(.55+.6*g)[...,None]; rim=st(noise(h,w,16,430+i,90)*.62+noise(h,w,5,431+i,30)*.24+.34*(1-e),wear-.025,wear)*(1-ch)
    c=mix(c,rgb(.97,.96,.93),rim*.6); c=mix(c,under,ch); dirt=st(noise(h,w,40,530+i,30),.52,.85); c=c*(1-.20*dirt)[...,None]; c*=(.55+.45*e**.7)[...,None]
    hh=-1.8*(1-e)**2+g*.16*(1-ch)+g*.3*ch-ch*.55; r=.56+.10*(big-.5)+.22*ch+.08*dirt; m=np.zeros((h,w)); nails(c,hh,r,m,h,w,730+i,False); put('pwood%d'%i,x,y,w,h,c,hh,r,m,1.6)
# ---- tin with waves (waves run down = along v), steel, canvas, quilt -----------------------------------------------
w=h=512; yy,xx=np.mgrid[0:h,0:w].astype(float); wav=np.cos(xx/w*2*math.pi*10); b=noise(h,w,150,1); f=noise(h,w,30,2); dr=noise(h,w,200,3,14); ru=st(b*.45+dr*.38+f*.25+.10*(yy/h),.60,.76); ru2=st(noise(h,w,12,5)*.5+ru*.5,.45,.65)*ru
c=rgb(.63,.64,.63)*(.86+.22*(f-.5)+.10*wav)[...,None]; c=mix(c,rgb(.78,.79,.79),st(noise(h,w,60,6),.55,.7)*.35); rust=mix(rgb(.42,.20,.09)[None,None]*np.ones((h,w,1)),rgb(.24,.11,.06),st(noise(h,w,18,7),.35,.65)); c=mix(c,rust,np.clip(ru*.75+ru2*.25,0,1)); r=.42+.18*(f-.5)+.38*ru; m=.85*(1-ru)+.05; hh=wav*3.4+f*.4+ru2*.4
for X in(25.6,230.4,435.2):
    for Y in(24,266,490):
        d=np.hypot(xx-X,yy-Y); k=d<6; c[k]=rgb(.35,.33,.31)*(1.5-.7*d[k]/6)[:,None]; hh+=np.where(d<7,1.2*(1-(d/7)**2),0); s=np.exp(-((xx-X)/4.)**2)*st(yy-Y,0,6)*np.exp(-np.clip(yy-Y,0,None)/50.); c=mix(c,rgb(.36,.17,.08),s*.6)
put('tin',0,768,w,h,c,hh,r,m,1.3)
def scr(count,seed,W,Hh,l=(20,160)):
    im=Image.new('L',(W,Hh),0); d=ImageDraw.Draw(im); r=np.random.default_rng(seed)
    for _ in range(count): x,y=r.random()*W,r.random()*Hh; an=r.random()*math.pi if r.random()<.5 else r.normal(.3,.25); L=r.uniform(*l); d.line([x,y,x+math.cos(an)*L,y+math.sin(an)*L],fill=int(r.uniform(60,255)),width=1 if r.random()<.85 else 2)
    return np.asarray(im)/255.
g=noise(h,w,128,11); f=noise(h,w,32,12); sc=scr(130,14,w,h); ox=st(noise(h,w,90,19),.56,.76); c=rgb(.66,.655,.64)*(1+.30*(g-.5)+.16*(f-.5)+.20*sc)[...,None]; c=mix(c,rgb(.30,.20,.14)*(.7+.6*f)[...,None],ox*.70); put('steel',512,768,w,h,c,g*1.5+f*.8-sc*.35-ox*.4,.50+.35*(g-.5)+.25*(f-.5)-.10*sc+.30*ox,.95-.75*ox,1.)
def weave(h,w,p): yy,xx=np.mgrid[0:h,0:w].astype(float); a=np.abs(np.sin(xx/p*math.pi)); b=np.abs(np.sin(yy/p*math.pi)); q=((xx//p+yy//p)%2); return np.where(q>0,a,b)
wv=weave(h,w,4); f=noise(h,w,60,22); fo=noise(h,w,120,23,40); c=rgb(.84,.81,.75)*(.80+.16*wv+.34*(f-.5)+.16*(fo-.5))[...,None]; stn=st(noise(h,w,110,24),.58,.75); c=mix(c,rgb(.52,.42,.30),stn*.32); put('cloth',1024,768,w,h,c,wv*.8+fo*5+f*2,.90,0.,.8)
# quilt: patchwork, eight squares across, each its own cloth, stitched
QC=[(.55,.13,.09),(.16,.27,.34),(.80,.62,.32),(.72,.66,.54),(.30,.36,.20),(.62,.34,.17),(.44,.20,.26),(.24,.40,.42),(.83,.77,.66)]; r_=np.random.default_rng(5); c=np.zeros((h,w,3)); hh=np.zeros((h,w)); n=6; q=w/n; prev={}
for j in range(n):
    for i in range(n):
        ok=[k for k in range(9) if k not in(prev.get((i-1,j)),prev.get((i,j-1)))]; k=int(r_.choice(ok)); prev[i,j]=k; y0,y1,x0,x1=int(j*q),int((j+1)*q),int(i*q),int((i+1)*q); Y,X=np.mgrid[y0:y1,x0:x1].astype(float); u,v=(X-x0)/q,(Y-y0)/q; a=rgb(*QC[k]); b=rgb(*QC[(k+3)%9]); t=r_.integers(6); p=np.zeros_like(u)
        if t==1: p=(np.sin(u*2*math.pi*5)>.55)*1.
        elif t==2: p=((np.floor(u*6)+np.floor(v*6))%2)*.55
        elif t==3: p=(np.hypot((u*5)%1-.5,(v*5)%1-.5)<.24)*.9
        elif t==4: p=(u+v<1)*1.
        elif t==5: p=(np.sin(v*2*math.pi*7)>.3)*.45
        c[y0:y1,x0:x1]=mix(a[None,None],b,p); d=np.minimum(np.minimum(u,1-u),np.minimum(v,1-v)); hh[y0:y1,x0:x1]=6*np.clip(d/.30,0,1)**.55; s=(np.abs(d-.07)<.012)*(np.sin((u+v)*2*math.pi*9)>-.2); c[y0:y1,x0:x1]=mix(c[y0:y1,x0:x1],rgb(.88,.82,.68),s*.8); hh[y0:y1,x0:x1]-=s*1.2
c*=(.78+.14*weave(h,w,3)+.30*(noise(h,w,70,33)-.5)+.02*hh)[...,None]; put('quilt',1536,768,w,h,c,hh+noise(h,w,40,34)*5,.93,0.,.9)
# ---- shingles, endless wood, painted sheet metal ---------------------------------------------------------------------
c=np.zeros((h,w,3)); hh=np.zeros((h,w)); r=np.full((h,w),.82); rows,cols=5,7; rs=np.random.default_rng(8); ph=h/rows; pw=w/cols; f=noise(h,w,3,41); f2=noise(h,w,50,42)     # courses go down with v, butt end low
for j in range(-1,rows+1):
    for i in range(-1,cols+1):
        x0=(i+(j%2)*.5)*pw; wd=pw-3; top=j*ph-ph*.6; bot=(j+1)*ph+rs.uniform(-3,3); u=(xx-x0)/wd; v=(yy-(bot-ph))/ph; ed=1-.24*np.clip(np.abs(u-.5)*2,0,1)**3.2; k=(u>0)&(u<1)&(yy>top)&(v<ed)
        t=rs.uniform(.62,1.06); ln=.88+.24*noise(h,w,150,900+j*20+i,4)[...] if False else 1.; a=rgb(.74,.72,.70)*t; z=np.clip((yy-top)/(bot-top),0,1)*3.2+.4; rim=np.clip((ed-v)*ph/5,0,1); s=np.clip(np.minimum(u,1-u)*wd/3,0,1); cc=(a[None,None]*(.72+.38*np.clip(v,0,1)+.0*f)[...,None])*(.55+.45*rim*s)[...,None]; c[k]=cc[k]; hh[k]=(z+rim*.8*s)[k]
    b0=(j+1)*ph; sh=np.exp(-np.clip(yy-b0,0,None)/7.)*(yy>=b0)*(yy<b0+ph); c*=(1-.0*sh)[...,None]
c*=(.80+.28*(noise(h,w,60,43,3)-.5)+.40*(f2-.5)+.22)[...,None]; mo=st(noise(h,w,40,44),.62,.78); c=mix(c,rgb(.40,.42,.30)*(.6+.5*f)[...,None],mo*.30); put('shing',0,1280,w,h,c,hh*2.2+noise(h,w,40,45,3)*1.0,r,0.,1.2)
w,h=512,256; g,kn=grain(h,w,61,2); big=noise(h,w,100,62); c=rgb(.62,.49,.36)*(.66+.46*g+.26*(big-.5))[...,None]; c=mix(c,rgb(.26,.16,.10),kn*.6); put('woodg',512,1280,w,h,c,g*.5,.66-.1*g,0.,1.4)
f=noise(h,w,40,71); b=noise(h,w,120,72); ch=st(noise(h,w,30,73)*.7+noise(h,w,7,74)*.3,.70,.72); rm=st(noise(h,w,30,73)*.7+noise(h,w,7,74)*.3,.665,.70)*(1-ch); c=rgb(.86,.85,.83)*(.95+.16*(f-.5)+.16*(b-.5))[...,None]; c=mix(c,rgb(.55,.33,.20),rm*.5); c=mix(c,rgb(.33,.17,.09)*(.7+.7*f)[...,None],ch); sc=scr(60,75,w,h,(10,80)); c=mix(c,rgb(.6,.55,.5),sc*.35); put('ptin',512,1536,w,h,c,b*2+f*.6-ch*1.1,.46+.2*(f-.5)+.4*ch,ch*.3,1.)
# ---- rug, wool, rope, straw -----------------------------------------------------------------------------------------
w,h=512,320; yy,xx=np.mgrid[0:h,0:w].astype(float); u=xx/w; v=yy/h; c=np.broadcast_to(rgb(.46,.12,.08),(h,w,3)).copy(); d=np.minimum(np.minimum(xx,w-1-xx),np.minimum(yy,h-1-yy)); jx=(np.floor(xx/4)*4); jy=(np.floor(yy/4)*4); dj=np.minimum(np.minimum(jx,w-4-jx),np.minimum(jy,h-4-jy))
c[dj<16]=rgb(.10,.15,.20); z=(np.abs((jx+jy)%32-16)<8)&(dj>=16)&(dj<32); c[(dj>=16)&(dj<32)]=rgb(.78,.62,.38); c[z]=rgb(.46,.12,.08); c[(dj>=32)&(dj<40)]=rgb(.10,.15,.20)
for cx in(.27,.5,.73):
    q=np.abs(jx-w*cx)/ (w*.115)+np.abs(jy-h*.5)/(h*.30); c[q<1]=rgb(.78,.62,.38); c[q<.80]=rgb(.10,.17,.22); c[q<.55]=rgb(.66,.28,.12); c[q<.28]=rgb(.82,.72,.52)
for cx in(.155,.385,.615,.845):
    for cy in(.27,.73): q=np.abs(jx-w*cx)/(w*.045)+np.abs(jy-h*cy)/(h*.09); c[q<1]=rgb(.30,.38,.24); c[q<.5]=rgb(.82,.72,.52)
kn=weave(h,w,4); wr=st(noise(h,w,60,81),.50,.75); c*=(.72+.22*kn+.34*(noise(h,w,40,82)-.5)+.14*(noise(h,w,3,83,30)-.5))[...,None]; c=mix(c,rgb(.55,.45,.34),wr*.28); put('rug',1024,1280,w,h,c,kn*1.0+noise(h,w,50,84)*2.5,.95,0.,1.)
w,h=256,192; f=noise(h,w,14,91); f2=noise(h,w,5,92); c=rgb(.88,.82,.70)*(.55+.42*f+.25*f2)[...,None]; put('wool',1024,1600,w,h,c,f*7+f2*3,.97,0.,1.)
w,h=256,96; yy,xx=np.mgrid[0:h,0:w].astype(float); t=np.sin((xx*3/w*8/3+yy/h)*2*math.pi)     # one full wind round the rope for v, eight along
c=rgb(.72,.58,.38)*(.62+.30*(t*.5+.5)+.28*(noise(h,w,3,95,18)-.5))[...,None]; put('rope',1280,1600,w,h,c,t*3,.92,0.,1.)
im=Image.new('RGB',(w*2,h*2),(96,70,34)); d=ImageDraw.Draw(im); r_=np.random.default_rng(9)
for _ in range(900): x,y=r_.random()*w*2,r_.random()*h*2; a=r_.normal(0,.7); L=r_.uniform(20,70); s=r_.uniform(.55,1.1); d.line([x,y,x+math.cos(a)*L,y+math.sin(a)*L],fill=tuple(int(q*s) for q in(205,165,92)),width=3)
c=np.asarray(im.resize((w,h),Image.LANCZOS))/255.; put('straw',1280,1696,w,h,c,c.mean(2)*6,.9,0.,1.)
# ---- brass, iron, leather, printed cloth ----------------------------------------------------------------------------
w=h=256; g=noise(h,w,80,101); f=noise(h,w,14,102); sc=scr(60,103,w,h,(10,90)); tar=st(noise(h,w,50,104),.55,.78); c=rgb(.83,.60,.28)*(1+.22*(g-.5)+.10*(f-.5)+.16*sc)[...,None]; c=mix(c,rgb(.36,.25,.13),tar*.55); put('brass',1536,1280,w,h,c,g+f*.4-sc*.2,.33+.18*(g-.5)+.30*tar,.95-.3*tar,.8)
yy,xx=np.mgrid[0:h,0:w].astype(float); P=np.random.default_rng(6).random((260,2))*w; D1=np.full((h,w),1e9)
for p in P: D1=np.minimum(D1,(xx-p[0])**2+(yy-p[1])**2)
dm=np.sqrt(D1)/11; g=noise(h,w,70,111); f=noise(h,w,12,112); ru=st(noise(h,w,60,113),.6,.8); c=rgb(.245,.24,.245)*(.85+.25*np.clip(dm,0,1.3)*.5+.4*(g-.5)+.2*(f-.5))[...,None]; c=mix(c,rgb(.33,.18,.10),ru*.55); put('iron',1792,1280,w,h,c,dm*1.6+f*.5,.52+.2*(g-.5)+.3*ru,.80-.5*ru,1.)
P=np.random.default_rng(20).random((1500,2))*w; D1=np.full((h,w),1e9); D2=D1.copy()
for p in P: q=(xx-p[0])**2+(yy-p[1])**2; m_=q<D1; D2=np.where(m_,D1,np.minimum(D2,q)); D1=np.where(m_,q,D1)
cr=np.clip((np.sqrt(D2)-np.sqrt(D1))/2.2,0,1)*.55+.45; g=noise(h,w,60,121); wr=st(noise(h,w,70,122),.56,.78); c=rgb(.60,.55,.50)*(.72+.22*cr+.40*(g-.5))[...,None]; c=mix(c,rgb(.86,.74,.60),wr*.35); put('leath',1536,1536,w,h,c,cr*1.4+g*3,.58-.08*cr+.2*wr,0.,.8)
c=np.broadcast_to(rgb(.86,.80,.68),(h,w,3)).copy(); r_=np.random.default_rng(4)
for j in range(5):
    for i in range(5):
        cx,cy=(i+.5+(j%2)*.5)*w/5,(j+.5)*h/5; 
        for ox in(0,-w): 
            q=np.hypot(xx-cx-ox,yy-cy); a=np.arctan2(yy-cy,xx-cx-ox); pet=q<(9+4*np.cos(a*5)); c[pet]=rgb(.62,.20,.13) if (i+j)%2 else rgb(.80,.52,.18); c[q<4]=rgb(.93,.86,.62); lf=(np.hypot((xx-cx-ox-13)/7,(yy-cy-9)/3.5)<1)|(np.hypot((xx-cx-ox+13)/7,(yy-cy-9)/3.5)<1); c[lf]=rgb(.30,.40,.24)
fo=noise(h,w,200,131,22); c*=(.70+.12*weave(h,w,3)+.55*(fo-.30))[...,None]; put('print',1792,1536,w,h,c,fo*9+weave(h,w,3)*.5,.92,0.,.8)
# ---- bottom row: pictures, dials, window, map, sampler, books ---------------------------------------------------------
def draw(n,x,y,w,h,fn,r=.7,m=0.,bump=0.,k=1.):
    im=Image.new('RGB',(w*3,h*3)); fn(ImageDraw.Draw(im),w*3,h*3,im); c=np.asarray(im.resize((w,h),Image.LANCZOS))/255.; put(n,x,y,w,h,c,c.mean(2)*bump,r,m,k); return c
def landscape(kind):
    def f(d,w,h,im):
        r=np.random.default_rng(kind+50); sky=[((236,190,130),(200,110,80)),((190,205,205),(120,150,165)),((60,60,100),(24,26,52)),((240,214,150),(226,160,90)),((205,215,190),(150,180,170)),((250,200,160),(150,90,110))][kind]
        for y in range(h): t=y/h; d.line([0,y,w,y],fill=tuple(int(sky[1][q]*(1-t)+sky[0][q]*t) for q in range(3)))
        d.ellipse([w*.60,h*.18,w*.78,h*.18+w*.18],fill=(255,240,200)); 
        for L in range(3): p=[(0,h)]+[(w*i/8,h*(.50+.14*L)-r.random()*h*.13) for i in range(9)]+[(w,h)]; s=.75-.22*L; d.polygon(p,fill=tuple(int(q*s) for q in sky[1]))
        k=(18,16,20)
        if kind in(0,3): x,y,s=w*.36,h*.72,w*.02; d.ellipse([x-7*s,y-5*s,x+7*s,y+2*s],fill=k); [d.rectangle([x+q*s,y,x+q*s+2*s,y+6*s],fill=k) for q in(-6,-3,2,5)]; d.polygon([(x-6*s,y-3*s),(x-13*s,y+1*s),(x-6*s,y+1*s)],fill=k); d.polygon([(x-6*s,y-7*s),(x-9*s,y-2*s),(x-5*s,y)],fill=k); d.polygon([(x-10*s,y-2*s),(x-15*s,y-6*s),(x-9*s,y-3.4*s)],fill=k); d.polygon([(x+6*s,y-3*s),(x+16*s,y-1*s),(x+6*s,y)],fill=k); d.rectangle([x-3*s,y-9*s,x+3*s,y-5*s],fill=k); d.polygon([(x-4*s,y-9*s),(x,y-12*s),(x+4*s,y-9*s)],fill=k)
        elif kind in(1,4): 
            for q in(.30,.44,.58): x,y,s=w*q,h*.80,w*.03*(1 if q!=.44 else .72); d.ellipse([x-1.3*s,y-7.5*s,x+1.3*s,y-4.8*s],fill=k); d.rounded_rectangle([x-2.2*s,y-4.7*s,x+2.2*s,y+5*s],int(s),fill=k)
        else: x,y=w*.4,h*.7; d.polygon([(x-w*.16,y),(x,y-h*.17),(x+w*.16,y)],fill=k); d.rectangle([x-w*.12,y,x+w*.12,y+h*.16],fill=k); d.rectangle([x-w*.04,y+h*.05,x+w*.03,y+h*.11],fill=(255,200,110))
    return f
for i in range(6): draw('pic%d'%i,i*128,1792,128,160,landscape(i),.6)
def dial(k):
    def f(d,w,h,im):
        d.rectangle([0,0,w,h],fill=(190,140,66)); d.ellipse([6,6,w-6,h-6],fill=(150,104,44)); d.ellipse([22,22,w-22,h-22],fill=(238,228,204)); c=w/2; R_=w/2-26
        for i in range(25): a=math.radians(135+270*i/24); l=30 if i%4==0 else 16; d.line([c+math.cos(a)*R_,c+math.sin(a)*R_,c+math.cos(a)*(R_-l),c+math.sin(a)*(R_-l)],fill=(30,26,24),width=7 if i%4==0 else 4)
        if k!=3: d.arc([40,40,w-40,h-40],20,45,fill=(190,40,24),width=18)
        a=math.radians([170,250,300,0][k])
        if k==3: 
            for q,cl in((0,(190,40,24)),(math.pi,(40,40,46))): d.polygon([(c+math.cos(q-.7)*R_*.72,c+math.sin(q-.7)*R_*.72),(c+math.cos(q-.7+math.pi/2)*16,c+math.sin(q-.7+math.pi/2)*16),(c+math.cos(q-.7-math.pi/2)*16,c+math.sin(q-.7-math.pi/2)*16)],fill=cl)
        else: d.polygon([(c+math.cos(a)*R_*.80,c+math.sin(a)*R_*.80),(c+math.cos(a+1.57)*10,c+math.sin(a+1.57)*10),(c-math.cos(a)*40,c-math.sin(a)*40),(c+math.cos(a-1.57)*10,c+math.sin(a-1.57)*10)],fill=(150,30,20))
        d.ellipse([c-16,c-16,c+16,c+16],fill=(60,48,30)); t=['STEAM','SPEED','HEART','N'][k]; ft=F(34,'bahnschrift.ttf'); d.text((c-d.textlength(t,font=ft)/2,h*.68 if k<3 else 58),t,font=ft,fill=(40,34,30))
    return f
for i in range(4): draw('dial%d'%i,768+i*128,1792,128,128,dial(i),.35,0.)
def tmap(d,w,h,im):
    d.rectangle([0,0,w,h],fill=(222,204,164)); r=np.random.default_rng(2)
    for i in range(6): x=w*(.08+.17*i); d.line([x,0,x+w*.02,h],fill=(186,160,118),width=22)
    for i in range(5): y=h*(.12+.2*i); d.line([0,y,w,y+h*.02],fill=(186,160,118),width=22)
    for i in range(5):
        for j in range(4):
            for q in range(3): x=w*(.115+.17*i)+r.random()*w*.07; y=h*(.155+.2*j)+r.random()*h*.07; d.rectangle([x,y,x+w*.045,y+h*.05],fill=[(170,120,84),(150,136,100),(134,150,120)][q],outline=(90,66,44),width=2)
    p=[(w*.05,h*.9),(w*.25,h*.72),(w*.26,h*.40),(w*.55,h*.36),(w*.60,h*.15),(w*.88,h*.12)]
    for a,b in zip(p,p[1:]):
        n=int(math.dist(a,b)/26)
        for i in range(n): t=i/n; d.line([a[0]+(b[0]-a[0])*t,a[1]+(b[1]-a[1])*t,a[0]+(b[0]-a[0])*(t+.55/n),a[1]+(b[1]-a[1])*(t+.55/n)],fill=(176,40,24),width=9)
    x,y=p[-1]; d.line([x-24,y-24,x+24,y+24],fill=(176,40,24),width=13); d.line([x-24,y+24,x+24,y-24],fill=(176,40,24),width=13)
    for q in(.33,.66): d.line([w*q,0,w*q,h],fill=(196,176,136),width=5); 
draw('map',1280,1792,256,160,tmap,.85)
def sampler(d,w,h,im):
    d.rectangle([0,0,w,h],fill=(228,216,190)); d.rectangle([26,26,w-26,h-26],outline=(150,46,30),width=8)
    for t,y,s in(('HOME',.16,120),('IS WHERE IT WALKS',.52,54)): ft=F(s,'georgiab.ttf'); d.text((w/2-d.textlength(t,font=ft)/2,h*y),t,font=ft,fill=(38,66,74))
    for i in range(9): x=w*(.14+.09*i); y=h*.84; d.ellipse([x-13,y-13,x+13,y+13],fill=[(150,46,30),(200,140,50),(70,96,60)][i%3])
draw('sampler',1536,1792,256,160,sampler,.95,0.,1.)
def rose(d,w,h,im):
    c=w/2; d.rectangle([0,0,w,h],fill=(40,28,18)); R_=w/2-10; col=[(214,92,36),(238,170,60),(70,130,130),(190,54,40)]
    for i in range(12): d.pieslice([c-R_,c-R_,c+R_,c+R_],i*30+1.5,i*30+28.5,fill=col[i%4])
    d.ellipse([c-R_*.56,c-R_*.56,c+R_*.56,c+R_*.56],fill=(40,28,18))
    for i in range(6): d.pieslice([c-R_*.52,c-R_*.52,c+R_*.52,c+R_*.52],i*60+3,i*60+57,fill=[(246,206,110),(232,140,56)][i%2])
    d.ellipse([c-R_*.20,c-R_*.20,c+R_*.20,c+R_*.20],fill=(40,28,18)); d.ellipse([c-R_*.15,c-R_*.15,c+R_*.15,c+R_*.15],fill=(255,238,190))
draw('rose',1792,1792,256,256,rose,.25,0.,1.)
def books(d,w,h,im):
    d.rectangle([0,0,w,h],fill=(24,16,12)); x=4; r=np.random.default_rng(12); P_=[(120,34,26),(30,64,76),(66,84,48),(176,132,60),(84,50,66),(150,90,50),(44,44,60),(190,176,146)]
    while x<w-30:
        b=int(r.uniform(44,96)); t=int(r.uniform(0,h*.18)); q=P_[r.integers(8)]; d.rectangle([x,t,x+b-4,h],fill=q); d.rectangle([x,t,x+8,h],fill=tuple(int(a*.65) for a in q)); d.rectangle([x+b-12,t,x+b-4,h],fill=tuple(int(a*.75) for a in q))
        for y in(.24,.30,.80): d.rectangle([x+8,h*y,x+b-12,h*y+7],fill=(206,172,96))
        x+=b
draw('books',0,1952,512,96,books,.7,0.,2.)
def leaf(d,w,h,im):
    d.rectangle([0,0,w,h],fill=(74,104,48)); d.line([0,h/2,w,h/2],fill=(150,172,96),width=10)
    for i in range(9): x=w*i/9; d.line([x,h/2,x+w*.12,0],fill=(108,136,68),width=6); d.line([x,h/2,x+w*.12,h],fill=(108,136,68),width=6)
draw('leaf',512,1952,128,96,leaf,.6,0.,2.)
def paper(d,w,h,im):
    d.rectangle([0,0,w,h],fill=(206,190,156)); r=np.random.default_rng(3); d.rectangle([20,16,w-20,46],fill=(80,70,60))
    for cx in range(4):
        for i in range(14):
            if cx==1 and 3<i<9: continue
            x=20+cx*(w-30)/4; y=62+i*15; d.line([x,y,x+(w-30)/4-18-(r.random()<.2)*40,y],fill=(120,108,90),width=5)
    x=20+(w-30)/4; d.rectangle([x,62+4*15-8,x+(w-30)/4-18,62+9*15-8],fill=(130,116,96))
draw('paper',640,1952,128,96,paper,.95)
# plain colours: glow (hot white-orange), ember, blue glow, white, plaster
def flat(n,x,y,w,h,c,r=.6,m=0.): put(n,x,y,w,h,rgb(*c),0.,r,m)
flat('glow',768,1920,64,64,(1.,.80,.45),.5); flat('ember',832,1920,64,64,(1.,.36,.08),.6); flat('blue',896,1920,64,64,(.16,.72,.86),.4); flat('white',960,1920,64,64,(.95,.95,.94),.8); flat('black',1024,1920,64,64,(.03,.03,.035),.5); flat('soil',1088,1920,64,64,(.16,.10,.065),.95); flat('enam',1152,1920,64,64,(.93,.93,.91),.16); flat('glass',1216,1920,64,64,(.62,.74,.72),.08)
w,h=512,64; f=noise(h,w,20,141); c=rgb(.88,.84,.74)*(.86+.3*(f-.5))[...,None]; put('plain',768,1984,w,h,c,f*1.,.8,0.,.6)     # soft plain paint or plaster
w,h=256,96; c=np.broadcast_to(rgb(.86,.82,.72),(h,w,3)).copy(); yy,xx=np.mgrid[0:h,0:w].astype(float); k=np.floor(xx/32)%2>0; c[k]=rgb(.62,.17,.11); fo=noise(h,w,60,151); c*=(.76+.12*weave(h,w,3)+.4*(fo-.4))[...,None]; put('stripe',1280,1952,w,h,c,fo*5+weave(h,w,3)*.4,.92,0.,.7)
w,h=256,96; yy,xx=np.mgrid[0:h,0:w].astype(float); br=np.zeros((h,w,3)); hh=np.zeros((h,w)); r_=np.random.default_rng(31)
for j in range(6):
    for i in range(-1,6):
        x0=(i+(j%2)*.5)*w/5; k=(xx>=x0+2)&(xx<x0+w/5)&(yy>=j*16+2)&(yy<j*16+16); br[k]=rgb(.52,.25,.17)*r_.uniform(.65,1.15); hh[k]=2.5
br[hh==0]=rgb(.56,.51,.45); br*=(.8+.5*(noise(h,w,10,152)-.3))[...,None]; put('brick',1536,1952,w,h,br,hh+noise(h,w,6,153),.88,0.,1.)
# ---- write -------------------------------------------------------------------------------------------------------------
N=np.zeros((S,S,3)); N[...]=(.5,.5,1.)
for n,(x,y,w,h) in cells.items():
    q=H[y:y+h,x:x+w]; gx=np.gradient(q,axis=1); gy=np.gradient(q,axis=0); k=K[y,x]*.42; v=np.dstack([-gx*k,gy*k,np.ones_like(q)]); v/=np.linalg.norm(v,axis=2,keepdims=True); N[y:y+h,x:x+w]=v*.5+.5
I=lambda a: Image.fromarray((np.clip(a,0,1)*255+.5).astype('uint8'))
I(C).save(O+'col.png'); I(N).save(O+'nor.png'); I(np.dstack([np.ones((S,S)),R,M])).save(O+'orm.png'); json.dump(cells,open(O+'cells.json','w')); I(C).resize((1400,1400)).save(HERE+'/../out/atlas.jpg',quality=88); print('cells',len(cells))
