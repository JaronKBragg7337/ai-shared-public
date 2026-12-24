# Drawing helpers: relief from shapes, soft blur, printed text (Barlow, OFL), and our own pen strokes for handwriting.
import math,os,numpy as np
from PIL import Image,ImageDraw,ImageFont,ImageFilter
H_=os.path.dirname(os.path.abspath(__file__)); FD=H_+'/../../../the-mall/site/mall/fonts/'; NF=H_+'/../../../near-and-far/fonts/'
def F(px,kind='c'): return ImageFont.truetype({'c':FD+'barlow-condensed.woff2','b':FD+'barlow.woff2','n':NF+'nunito-semi.ttf','N':NF+'nunito-bold.ttf'}[kind],max(4,int(px)))
def text(d,xy,s,px,fill,kind='c',anchor='mm',track=0):
    f=F(px,kind)
    if not track: d.text(xy,s,font=f,fill=fill,anchor=anchor); return f.getlength(s)
    w=[f.getlength(c)+track*px for c in s]; W=sum(w)-track*px; x=xy[0]-(W/2 if anchor[0]=='m' else W if anchor[0]=='r' else 0)
    for c,a in zip(s,w): d.text((x,xy[1]),c,font=f,fill=fill,anchor='l'+anchor[1]); x+=a
    return W
def blur(a,s):
    """soft blur of a float picture, s in dots"""
    if s<=0: return a
    r=max(1,int(round(s*1.0))); 
    def b1(a,ax):
        n=a.shape[ax]; k=2*r+1; p=[(0,0)]*a.ndim; p[ax]=(r+1,r); c=np.cumsum(np.pad(a.astype(np.float64),p,mode='edge'),ax); i=np.arange(n); return (np.take(c,i+k,ax)-np.take(c,i,ax))/k
    for _ in range(3): a=b1(b1(a,0),1)
    return a
def noise(h,w,cell,seed=0,oct=3,gain=.5):
    r=np.random.default_rng(seed); out=np.zeros((h,w)); amp=1.; tot=0
    for o in range(oct):
        c=max(1.,cell/2**o); g=r.random((int(h/c)+3,int(w/c)+3)); y=np.arange(h)/c; x=np.arange(w)/c; iy=y.astype(int); ix=x.astype(int); fy=(y-iy)[:,None]; fx=(x-ix)[None]; fy=fy*fy*(3-2*fy); fx=fx*fx*(3-2*fx); a=g[iy][:,ix]*(1-fx)+g[iy][:,ix+1]*fx; b=g[iy+1][:,ix]*(1-fx)+g[iy+1][:,ix+1]*fx; out+=amp*(a*(1-fy)+b*fy); tot+=amp; amp*=gain
    return out/tot
def ss(a,b,x): t=np.clip((x-a)/(b-a),0,1); return t*t*(3-2*t)
def sdpoly(X,Y,P):
    """signed distance to a closed outline, positive inside"""
    P=np.asarray(P,float); d=np.full(X.shape,1e9); ins=np.zeros(X.shape,bool)
    for (ax,ay),(bx,by) in zip(P,np.roll(P,-1,0)):
        ex,ey=bx-ax,by-ay; t=np.clip(((X-ax)*ex+(Y-ay)*ey)/max(ex*ex+ey*ey,1e-12),0,1); d=np.minimum(d,(X-ax-t*ex)**2+(Y-ay-t*ey)**2); c=((ay>Y)!=(by>Y))&(X<(bx-ax)*(Y-ay)/((by-ay) if by!=ay else 1e-12)+ax); ins^=c
    d=np.sqrt(d); return np.where(ins,d,-d)
def sdline(X,Y,P):
    d=np.full(X.shape,1e9)
    for (ax,ay),(bx,by) in zip(P,P[1:]): ex,ey=bx-ax,by-ay; t=np.clip(((X-ax)*ex+(Y-ay)*ey)/max(ex*ex+ey*ey,1e-12),0,1); d=np.minimum(d,(X-ax-t*ex)**2+(Y-ay-t*ey)**2)
    return np.sqrt(d)
def curve(P,n=10):
    """a smooth line through points"""
    P=np.asarray(P,float); Q=np.r_[[2*P[0]-P[1]],P,[2*P[-1]-P[-2]]]; out=[]
    for i in range(1,len(Q)-2):
        for t in np.linspace(0,1,n,endpoint=False): a,b,c,d=Q[i-1:i+3]; out.append(.5*((2*b)+(-a+c)*t+(2*a-5*b+4*c-d)*t*t+(-a+3*b-3*c+d)*t**3))
    return np.array(out+[P[-1]])
def nmap(H,px,scale=1.):
    """height in metres, px = metres per dot -> normal picture (y up)"""
    gy,gx=np.gradient(H*scale,px); n=np.stack([-gx,gy,np.ones_like(H)],-1); n/=np.linalg.norm(n,axis=-1,keepdims=True); return Image.fromarray(np.clip(n*127.5+127.5,0,255).round().astype(np.uint8))
def pic(a): return Image.fromarray(np.clip(np.asarray(a),0,255).round().astype(np.uint8))
# our own hand: strokes in a box, x 0..w, y 0 (line) .. 1 (tall letter). Lists of points become smooth lines; a tuple list with 's' stays straight
G={'t':(.42,[[(.2,.95),(.18,.4),(.2,.08),(.34,.02),(.44,.1)],[(.02,.62),(.4,.66)]]),'h':(.52,[[(.1,1.0),(.09,.5),(.08,.02)],[(.08,.3),(.2,.52),(.34,.52),(.38,.3),(.38,.04),(.5,.03)]]),
 'a':(.52,[[(.42,.5),(.24,.56),(.08,.36),(.1,.1),(.24,.03),(.38,.18),(.43,.5)],[(.42,.5),(.4,.2),(.42,.04),(.54,.06)]]),'n':(.52,[[(.08,.54),(.09,.3),(.08,.02)],[(.08,.3),(.2,.53),(.34,.52),(.38,.3),(.38,.04),(.5,.03)]]),
 'k':(.48,[[(.1,1.0),(.09,.5),(.08,.02)],[(.4,.56),(.2,.34),(.11,.27)],[(.17,.33),(.3,.14),(.46,.02)]]),'y':(.5,[[(.06,.54),(.09,.24),(.2,.14),(.34,.26),(.42,.54)],[(.42,.54),(.36,.1),(.24,-.32),(.08,-.36),(.04,-.2),(.3,.0),(.5,.08)]]),
 'o':(.46,[[(.26,.54),(.08,.42),(.07,.14),(.22,.02),(.38,.16),(.38,.42),(.24,.54),(.2,.5)]]),'u':(.52,[[(.07,.54),(.07,.18),(.18,.03),(.32,.12),(.4,.36)],[(.42,.55),(.4,.2),(.42,.04),(.54,.06)]]),'l':(.24,[[(.1,1.0),(.08,.4),(.1,.06),(.22,.03)]]),
 'E':(.56,[[(.5,.93),(.28,.95),(.1,.92)],[(.1,.93),(.08,.5),(.09,.04)],[(.09,.04),(.3,.02),(.52,.05)],[(.09,.5),(.26,.51),(.42,.52)]]),'N':(.66,[[(.1,.02),(.11,.5),(.1,.95)],[(.1,.95),(.34,.46),(.54,.04)],[(.54,.04),(.55,.5),(.57,.98)]]),
 'O':(.66,[[(.36,.95),(.12,.78),(.07,.4),(.2,.05),(.42,.05),(.58,.36),(.54,.78),(.34,.95),(.28,.92)]]),'V':(.6,[[(.05,.95),(.17,.5),(.28,.03)],[(.28,.03),(.42,.5),(.56,.97)]]),'C':(.58,[[(.52,.8),(.38,.95),(.16,.82),(.07,.45),(.18,.1),(.36,.03),(.54,.14)]]),
 '0':(.54,[[(.3,.95),(.12,.78),(.08,.42),(.18,.06),(.34,.05),(.46,.4),(.42,.8),(.28,.95)]]),'1':(.34,[[(.06,.76),(.14,.85),(.2,.95)],[(.2,.95),(.19,.5),(.18,.02)]]),'2':(.54,[[(.08,.74),(.16,.93),(.34,.93),(.42,.72),(.3,.42),(.08,.05)],[(.08,.05),(.28,.05),(.5,.04)]]),
 '4':(.56,[[(.34,.95),(.2,.6),(.06,.34)],[(.06,.34),(.28,.34),(.52,.36)],[(.38,.62),(.37,.3),(.36,.0)]]),'7':(.5,[[(.06,.92),(.24,.93),(.45,.93)],[(.45,.93),(.3,.5),(.2,.02)]]),'8':(.54,[[(.4,.84),(.24,.96),(.11,.8),(.2,.58),(.38,.4),(.42,.16),(.26,.02),(.09,.14),(.14,.38),(.34,.58),(.42,.8),(.36,.9)]]),
 '9':(.52,[[(.42,.78),(.26,.95),(.1,.76),(.14,.52),(.3,.5),(.42,.74)],[(.43,.86),(.4,.4),(.34,.02)]]),'/':(.4,[[(.36,1.04),(.2,.5),(.03,-.08)]]),'-':(.4,[[(.05,.42),(.2,.44),(.34,.43)]]),'.':(.24,[[(.08,.03),(.1,.05),(.09,.02)]]),' ':(.36,[]),"'":(.18,[[(.1,1.),(.08,.8)]])}
def hand(im,xy,s,px,ink,w=.075,slant=.10,seed=1,anchor='l',wob=.018,press=.35):
    """write s by hand on a picture; xy = left end of the line the letters stand on (or its middle), px = height of a tall letter"""
    r=np.random.default_rng(seed); k=3; W=sum(G[c][0]+.07 for c in s)*px; x=xy[0]-(W/2 if anchor=='m' else 0); m=Image.new('L',(im.width*k,im.height*k),0) if False else None
    x0,y0=int(max(0,xy[0]-(W/2 if anchor=='m' else 0)-px)),int(max(0,xy[1]-px*1.5)); x1,y1=int(min(im.width,x0+W+2.4*px)),int(min(im.height,xy[1]+px*.8)); L=Image.new('L',((x1-x0)*k,(y1-y0)*k),0); d=ImageDraw.Draw(L); base=0.
    for c in s:
        gw,st=G[c]; base=base*.7+r.normal(0,wob*1.2); sc=1+r.normal(0,wob*1.3); th=r.normal(0,wob)
        for q in st:
            q=np.array(q)+r.normal(0,wob*.6,(len(q),2)); q=curve(q,12 if len(q)>2 else 24); X=x+((q[:,0]+slant*q[:,1])*sc-th*q[:,1])*px; Y=xy[1]-(q[:,1]*sc+base+th*q[:,0])*px; n=len(X); pr=1-press*np.abs(np.linspace(-1,1,n))**2.2+r.normal(0,.05)
            for i in range(n-1):
                for t in np.linspace(0,1,4): a=X[i]+(X[i+1]-X[i])*t; b=Y[i]+(Y[i+1]-Y[i])*t; rr=w*px*k*.5*pr[i]; d.ellipse(((a-x0)*k-rr,(b-y0)*k-rr,(a-x0)*k+rr,(b-y0)*k+rr),fill=255)
        x+=(gw+.07+r.normal(0,wob*.7))*px
    L=L.resize((x1-x0,y1-y0),Image.LANCZOS); a=np.asarray(L,float)/255; g=noise(*a.shape,3,seed,2); a=a*(.80+.28*g); L=pic(np.clip(a,0,1)*255); im.paste(Image.new('RGB',L.size,ink),(x0,y0),L); return x
def scribble(im,xy,wd,px,ink,seed):
    """a signature nobody can read"""
    r=np.random.default_rng(seed); n=9; X=np.linspace(0,wd,n)+r.normal(0,wd/n*.35,n); Y=r.normal(0,.36,n)*px*np.linspace(1.2,.4,n); Y[0]=-px*.8; q=curve(np.c_[X+xy[0],Y+xy[1]-px*.3],10); d=ImageDraw.Draw(im); d.line([tuple(p) for p in q],fill=ink,width=max(1,int(px*.09)),joint='curve')
def pack(items,W,pad=4,bg=(128,128,128)):
    """put pictures into one; returns the picture and {name:(x,y,w,h)}"""
    R={}; x=y=pad; row=0
    for n,im in sorted(items.items(),key=lambda t:-t[1].height):
        if x+im.width+pad>W: x=pad; y+=row+pad*2; row=0
        R[n]=(x,y,im.width,im.height); x+=im.width+pad*2; row=max(row,im.height)
    H=y+row+pad; H=(H+3)//4*4; A=Image.new('RGB',(W,H),bg)
    for n,(x,y,w,h) in R.items():
        im=items[n].convert('RGB')
        for q in range(pad,0,-1): A.paste(im.resize((w+2*q,h+2*q),Image.BILINEAR),(x-q,y-q))
        A.paste(im,(x,y))
    return A,R
def uvbox(R,n,A,x0,x1,y0,y1,flipx=False):
    """(x,y) on the thing -> place in the packed picture. y up"""
    x,y,w,h=R[n]; W,H=A.size
    def f(px,py): u=(px-x0)/(x1-x0); u=1-u if flipx else u; return ((x+.5+u*(w-1))/W,(y+.5+(1-(py-y0)/(y1-y0))*(h-1))/H)
    return f
