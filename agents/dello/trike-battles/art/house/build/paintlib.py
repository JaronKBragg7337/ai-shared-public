# small painting tools shared by the sheets for gear and loot. Works at twice the final size, everything is scaled down at the end
import numpy as np, math, json, os
from PIL import Image, ImageDraw, ImageFont, ImageFilter
HERE=os.path.dirname(os.path.abspath(__file__)); T=os.path.join(HERE,'..','tex')+'/'; Q=2     # Q = dots per final dot
F=lambda s,f='STENCIL.TTF': ImageFont.truetype('C:/Windows/Fonts/'+f,int(s))
rgb=lambda *a: np.array(a,float)
def noise(h,w,s,seed=0,sx=None):
    r=np.random.default_rng(seed); o=np.zeros((h,w)); amp=1; tot=0; sx=sx or s
    while max(s,sx)>=2:
        gh,gw=max(1,round(h/max(s,1))),max(1,round(w/max(sx,1))); g=r.random((gh,gw)); yi=np.arange(h)*gh/h; xi=np.arange(w)*gw/w; y0=yi.astype(int); x0=xi.astype(int); fy=(yi-y0)[:,None]; fx=(xi-x0)[None]; fy=fy*fy*(3-2*fy); fx=fx*fx*(3-2*fx); A=g[y0%gh][:,x0%gw]; B=g[y0%gh][:,(x0+1)%gw]; D=g[(y0+1)%gh][:,x0%gw]; E=g[(y0+1)%gh][:,(x0+1)%gw]
        o+=amp*((A*(1-fx)+B*fx)*(1-fy)+(D*(1-fx)+E*fx)*fy); tot+=amp; amp*=.55; s/=2; sx/=2
    return o/tot
st=lambda x,a,b: np.clip((x-a)/(b-a),0,1)
sm=lambda x,a,b: (lambda t:t*t*(3-2*t))(st(x,a,b))
def mix(a,b,t): t=t[...,None] if np.ndim(t)==2 else t; return a*(1-t)+b*t
def grid(h,w): return np.mgrid[0:h,0:w].astype(float)
def lines(h,w,n,seed,l=(20,160),ang=None):
    im=Image.new('L',(w,h),0); d=ImageDraw.Draw(im); r=np.random.default_rng(seed)
    for _ in range(n): x,y=r.random()*w,r.random()*h; an=(r.random()*math.pi if r.random()<.5 else r.normal(.3,.25)) if ang is None else r.normal(ang,.10); L=r.uniform(*l); d.line([x,y,x+math.cos(an)*L,y+math.sin(an)*L],fill=int(r.uniform(70,255)),width=int(r.choice([1,1,2,2,3])))
    return np.asarray(im)/255.
def rim(h,w,tube=False):
    """how far from the edge. tube = only its two ends count"""
    y,x=grid(h,w); a=np.minimum(x,w-1-x); return a if tube else np.minimum(a,np.minimum(y,h-1-y))
class Pic:
    """one cell being painted: colour, height, roughness, metal, glow"""
    def __init__(s,w,h,c=(.5,.5,.5)): s.w,s.h=w*Q,h*Q; s.c=np.zeros((s.h,s.w,3))+rgb(*c); s.H=np.zeros((s.h,s.w)); s.r=np.full((s.h,s.w),.7); s.m=np.zeros((s.h,s.w)); s.e=np.zeros((s.h,s.w))
    def over(s,k,c=None,r=None,m=None):
        if c is not None: s.c=mix(s.c,c if np.ndim(c)==3 else rgb(*c),k)
        if r is not None: s.r=s.r*(1-k)+r*k
        if m is not None: s.m=s.m*(1-k)+m*k
    def dirt(s,seed,k=.35,c=(.17,.12,.08),low=.0):
        y,x=grid(s.h,s.w); n=noise(s.h,s.w,60*Q,seed); f=noise(s.h,s.w,9*Q,seed+1); d=np.exp(-rim(s.h,s.w)/(14*Q)); a=np.clip(st(n*.7+f*.3+.22*d+low*(y/s.h),.50,.85),0,1)*k; s.over(a,c,.9,0.); return s
    def shade(s,k=.35,px=9):
        """soft dark along the rim, as if something sat against it"""
        s.c=s.c*(1-k*np.exp(-rim(s.h,s.w)/(px*Q)))[...,None]; return s
    def nail(s,P,R=3.,c=(.20,.16,.13),m=.8,up=1.):
        y,x=grid(s.h,s.w)
        for px,py in P:
            d=np.hypot(x-px*Q,y-py*Q)/(R*Q); k=np.clip((1-d)*4,0,1); s.over(np.exp(-((d-1.15)/.35)**2)*.55,(.07,.05,.04)); s.over(k,mix(rgb(*c)*.75,np.minimum(rgb(*c)*2.0,1),np.clip(.55-((x-px*Q)+(y-py*Q))/(R*Q)*.35,0,1)*np.ones((s.h,s.w))),.45,m); s.H+=np.where(d<1,up*2.2*Q*np.sqrt(np.clip(1-d*d,0,1))*R/3.,0)-.8*Q*np.exp(-((d-1.2)/.3)**2)
        return s
    def groove(s,x0,y0,x1,y1,wd=2.,dp=1.6,dark=.6):
        y,x=grid(s.h,s.w); a,b=rgb(x0*Q,y0*Q),rgb(x1*Q,y1*Q); L=np.hypot(*(b-a)); t=np.clip(((x-a[0])*(b-a)[0]+(y-a[1])*(b-a)[1])/L**2,0,1); d=np.hypot(x-a[0]-t*(b-a)[0],y-a[1]-t*(b-a)[1])/(wd*Q*.5); k=np.exp(-d*d); s.H-=k*dp*Q; s.over(k*dark,(.05,.04,.035)); return s
    def mask(s,fn):
        """something drawn with PIL, 0..1. fn(draw, width, height, Q)"""
        im=Image.new('L',(s.w,s.h),0); fn(ImageDraw.Draw(im),s.w,s.h,Q); return np.asarray(im)/255.
    def stencil(s,fn,c,seed=5,wear=.36,blur=.6,k=.92):
        a=s.mask(fn); a=np.asarray(Image.fromarray((a*255).astype('uint8')).filter(ImageFilter.GaussianBlur(blur*Q)))/255.; n=noise(s.h,s.w,26*Q,seed)*.6+noise(s.h,s.w,5*Q,seed+1)*.4; a=a*st(n,wear,wear+.07); s.over(a*k,c); s._st=a; return s
    def stitch(s,P,c=(.86,.76,.55),gap=9,wd=1.7,r=.85):
        """a row of thread along a line, pulled a little into the cloth"""
        a=s.mask(lambda d,w,h,q:[d.line([tuple(np.array(P[i])*q+(np.array(P[i+1])-np.array(P[i]))*q*t),tuple(np.array(P[i])*q+(np.array(P[i+1])-np.array(P[i]))*q*min(1,t+.58*gap/max(1,np.hypot(*(np.array(P[i+1])-np.array(P[i]))))))],fill=255,width=int(wd*q)) for i in range(len(P)-1) for t in np.arange(0,1-.3*gap/max(1,np.hypot(*(np.array(P[i+1])-np.array(P[i])))),gap/max(1,np.hypot(*(np.array(P[i+1])-np.array(P[i])))))]); b=s.mask(lambda d,w,h,q:[d.line([tuple(np.array(P[i])*q),tuple(np.array(P[i+1])*q)],fill=255,width=int(wd*q*2.6)) for i in range(len(P)-1)]); b=np.asarray(Image.fromarray((b*255).astype('uint8')).filter(ImageFilter.GaussianBlur(1.6*Q)))/255.; s.c*=(1-.38*b*(1-a))[...,None]; s.H-=b*2.2*Q; s.over(a,c,r,0.); s.H+=a*1.6*Q; return s
STEEL,DARK=(.60,.595,.58),(.23,.225,.23)
def bare(p,c=STEEL,seed=1,r=.38,scr=60,mot=.25):
    """raw metal over the whole cell"""
    h,w=p.h,p.w; g=noise(h,w,70*Q,seed); f=noise(h,w,14*Q,seed+1); sc=lines(h,w,scr,seed+2,(10*Q,70*Q)); br=noise(h,w,2*Q,seed+3,60*Q); p.c=rgb(*c)*(1+mot*(g-.5)*1.4+.14*(f-.5)+.12*(br-.5)+.28*sc)[...,None]; p.r=r+.30*(g-.5)+.14*(f-.5)-.10*sc; p.m=np.full((h,w),.96); p.H=g*2+f*.8-sc*.8*Q; return p
def rust(p,seed,k=.55,at=.60,c0=(.42,.20,.09),c1=(.24,.11,.06)):
    h,w=p.h,p.w; n=noise(h,w,50*Q,seed)*.62+noise(h,w,9*Q,seed+1)*.38; a=st(n+.10*np.exp(-rim(h,w)/(10*Q)),at,at+.12)*k; p.over(a,mix(rgb(*c0)[None,None],rgb(*c1),noise(h,w,10*Q,seed+2)),.85,.05); p.H+=a*noise(h,w,3*Q,seed+3)*2.; return p
def worn(p,seed,wd=4.,c=(.80,.79,.76),tube=False,r=.26):
    """edges rubbed bright on bare metal"""
    h,w=p.h,p.w; d=rim(h,w,tube)/Q; n=noise(h,w,24*Q,seed); f=noise(h,w,4*Q,seed+1); k=st(wd*(.35+1.5*n)-d+(f-.5)*5,-1.,2.); p.over(k*.9,c,r,.98); p.H-=np.exp(-d/2.)*1.6*Q; return p
def paint(w,h,col,seed,wear=1.,dents=3,tube=False,chips=.70,grime=.4,prim=(.30,.17,.12),scr=26,streak=.5,mets=STEEL):
    """a painted steel plate that has been used: rubbed edges, chips, dents, scratches, streaks"""
    p=Pic(w,h); bare(p,mets,seed); B=(p.c.copy(),p.r.copy(),p.m.copy()); h,w=p.h,p.w; y,x=grid(h,w); r_=np.random.default_rng(seed+50); n1=noise(h,w,80*Q,seed+4); n2=noise(h,w,22*Q,seed+5); n3=noise(h,w,5*Q,seed+6); d=rim(h,w,tube)/Q
    ew=wear*(-.6+13.*np.clip(n2*1.7-.45,0,1.4)**1.7*st(n1,.25,.6)); dent=np.zeros((h,w))
    for _ in range(dents): cx,cy,R=r_.random()*w,r_.random()*h,r_.uniform(9,26)*Q; q=((x-cx)**2+((y-cy)*r_.uniform(.8,1.5))**2)/R**2; dent+=np.exp(-q*1.4)*r_.uniform(.6,1.3)*R*.16
    ck=.10*np.exp(-((dent/(Q*3)-.55)/.25)**2)*(dent>.2*Q)
    bk=np.maximum(st(ew-d+(n3-.5)*5,0,.9),st(n2*.62+n3*.38+.06*np.exp(-d/14)+ck,chips,chips+.012)); pk=np.maximum(st(ew+1.6-d+(n3-.5)*5,0,.9),st(n2*.62+n3*.38+.06*np.exp(-d/14)+ck,chips-.014,chips-.004))*(1-bk); sc=lines(h,w,scr,seed+7,(8*Q,60*Q)); deep=st(sc,.80,.95)
    pc=rgb(*col)*(.96+.26*(n1-.5)+.10*(n3-.5))[...,None]; pc=mix(pc,np.minimum(rgb(*col)*1.5+.10,1),np.clip(sc*.5,0,1)); pc=mix(pc,rgb(*col)*.62,st(noise(h,w,40*Q,seed+8),.55,.85)*.35); p.c=pc; p.r=.44+.22*(n1-.5)+.10*(n3-.5); p.m=np.zeros((h,w)); p.over(pk,prim,.75,0.); k=np.maximum(bk,deep*.8); p.c=mix(p.c,B[0],k); p.r=p.r*(1-k)+B[1]*k; p.m=p.m*(1-k)+B[2]*k
    ol=st(noise(h,w,16*Q,seed+9),.45,.7)*bk*.55; p.over(ol,(.30,.16,.09),.85,.1)
    if streak: s=bk.copy(); a=np.zeros((h,w)); 
    if streak:
        for i in range(1,26): a=np.maximum(a,np.roll(s,i*2*Q//2,0)*(1-i/26.)); 
        p.over(np.clip(a-bk,0,1)*streak*.45*st(noise(h,w,3*Q,seed+10,3*Q),.35,.65),(.33,.18,.10),.8,0.)
    p.H=n1*1.5+(1-bk)*.9*Q-dent-deep*.7*Q-np.exp(-d/2.2)*1.8*Q*(0 if tube else 1); p.dirt(seed+20,grime); return p
def grain(h,w,seed,knots=1):
    yy,xx=grid(h,w); r=np.random.default_rng(seed); wob=(noise(h,w,h*1.2,seed+1,w*.5)-.5)*h*.55; kn=np.zeros((h,w))
    for _ in range(knots):
        kx,ky=r.uniform(.1,.9)*w,r.uniform(.25,.75)*h; q=np.exp(-(((xx-kx)/(h*.42))**2+((yy-ky)/(h*.20))**2)); wob+=(yy-ky)*q*.9; kn+=np.exp(-(((xx-kx)/(h*.13))**2+((yy-ky)/(h*.085))**2)**1.5)
    g=.5+.5*np.sin((yy+wob)/h*2*math.pi*r.uniform(4,7)+3*(noise(h,w,h*.6,seed+2,w*.6)-.5)); fine=noise(h,w,2.6*Q,seed+3,150*Q); fib=noise(h,w,1.6*Q,seed+4,40*Q)
    return np.clip(.55*g**1.5+.45*st(fine,.25,.75),0,1)*.75+.25*fib,np.clip(kn,0,1)
def boards(w,h,n,seed,base=(.70,.56,.40),nails=True,gap=1.6,dark=(.24,.15,.09)):
    """n boards lying side by side, each its own piece of wood"""
    p=Pic(w,h); H,W=p.h,p.w; r=np.random.default_rng(seed); e=[round(H*i/n) for i in range(n+1)]
    for i in range(n):
        a,b=e[i],e[i+1]; hh=b-a; g,kn=grain(hh,W,seed+i*13,int(r.integers(0,3))); t=r.uniform(.80,1.12); c=rgb(*base)*rgb(1,r.uniform(.95,1.02),r.uniform(.90,1.04))*t; c=c*(.66+.48*g)[...,None]; c=mix(c,rgb(*dark),kn*.75); y,x=grid(hh,W); d=np.minimum(y,hh-1-y)/Q; wr=noise(hh,W,30*Q,seed+i*7+1); f=noise(hh,W,5*Q,seed+i*7+2); ed=np.clip((d-gap*.5+(f-.5)*2.2)/(2.6+3*wr),0,1); ck=st(noise(hh,W,2.4*Q,seed+i*7+3,220*Q),.72,.77)*st(wr,.42,.6)
        c=mix(c,rgb(.15,.10,.07),ck*.85); hi=np.exp(-((ed-.7)/.25)**2)*st(wr,.45,.7); c=mix(c,rgb(.86,.74,.56),hi*.45); c=c*(.30+.70*ed**.7)[...,None]; p.c[a:b]=c; p.H[a:b]=-(1-ed)**2*3.2*Q+g*.9*Q-ck*1.6*Q+r.uniform(-.5,.5)*Q; p.r[a:b]=.76-.10*g
        if nails: p._n=getattr(p,'_n',[])+[(q,(a+hh*f_)/Q) for q in(8,w-9) for f_ in(.28,.72)]
    if nails: p.nail(p._n,2.2)
    return p
def cloth(w,h,col,seed,weave=2.4,fold=1.,stain=.35):
    p=Pic(w,h); H,W=p.h,p.w; y,x=grid(H,W); q=weave*Q; a=np.abs(np.sin(x/q*math.pi)); b=np.abs(np.sin(y/q*math.pi)); wv=np.where(((x//q+y//q)%2)>0,a,b); n=noise(H,W,60*Q,seed); f=noise(H,W,110*Q,seed+1,34*Q); g=noise(H,W,10*Q,seed+2); p.c=rgb(*col)*(.76+.17*wv+.36*(n-.5)+.18*(f-.5)+.14*(g-.5))[...,None]; s=st(noise(H,W,70*Q,seed+3),.55,.75); p.over(s*stain,rgb(*col)*.45); p.H=wv*.7*Q+(f*7+n*4)*fold; p.r=np.full((H,W),.92); return p
def leather(w,h,col,seed,wear=1.):
    p=Pic(w,h); H,W=p.h,p.w; y,x=grid(H,W); r=np.random.default_rng(seed); N=int(w*h/11); P=r.random((N,2))*[W,H]; D1=np.full((H,W),1e9); D2=D1.copy(); R=int(9*Q)
    for px,py in P:
        x0,x1,y0,y1=max(0,int(px)-R),min(W,int(px)+R),max(0,int(py)-R),min(H,int(py)+R); q=(x[y0:y1,x0:x1]-px)**2+(y[y0:y1,x0:x1]-py)**2; a=D1[y0:y1,x0:x1]; b=D2[y0:y1,x0:x1]; m=q<a; b[:]=np.where(m,a,np.minimum(b,q)); a[:]=np.where(m,q,a)
    cr=np.clip((np.sqrt(np.minimum(D2,1e4))-np.sqrt(np.minimum(D1,1e4)))/(1.3*Q),0,1); g=noise(H,W,50*Q,seed+1); d=rim(H,W)/Q; ew=st(3.5*wear*(.3+1.6*noise(H,W,20*Q,seed+2))-d,-2,2.5); p.c=rgb(*col)*(.84+.11*cr+.42*(g-.5))[...,None]; wr=st(noise(H,W,46*Q,seed+3),.56,.78)*.35; p.over(np.maximum(ew*.7,wr),np.minimum(rgb(*col)*1.75+.10,1)); cz=lines(H,W,14,seed+4,(10*Q,50*Q)); p.over(cz*.4,rgb(*col)*.5); p.r=.58-.08*cr+.18*wr; p.H=cr*.6*Q+g*3-cz*.8*Q-np.exp(-d/1.8)*1.8*Q; return p
class Sheet:
    def __init__(s,size=1024): s.S=size; Z=size; s.C=np.full((Z,Z,3),.4); s.N=np.zeros((Z,Z,3))+rgb(.5,.5,1.); s.R=np.full((Z,Z),.7); s.M=np.zeros((Z,Z)); s.E=np.zeros((Z,Z,3)); s.cells={}; s.sky=[[0,0,Z]]; s.L=[]
    def add(s,n,p,k=1.): s.L.append((n,p,k))
    def pack(s,pad=3):
        """tallest first, each in the lowest place it fits"""
        Z=s.S; sky=[(0,0,Z)]
        for n,p,k in sorted(s.L,key=lambda q:(-q[1].h,-q[1].w)):
            w,h=p.w//Q,p.h//Q; W,H=w+2*pad,h+2*pad; best=None
            for j in range(len(sky)):
                x=sky[j][0]
                if x+W>Z: break
                y=0; q=j; left=W
                while left>0: y=max(y,sky[q][1]); left-=sky[q][2]; q+=1
                if y+H<=Z and (best is None or y<best[0]): best=(y,x)
            assert best,'no room for '+n
            y,x=best; ns=[]
            for sx,sy,sw in sky:
                e=sx+sw
                if e<=x or sx>=x+W: ns.append((sx,sy,sw)); continue
                if sx<x: ns.append((sx,sy,x-sx))
                if e>x+W: ns.append((x+W,sy,e-x-W))
            ns.append((x,y+H,W)); ns.sort(); sky=ns; s.cells[n]=[x+pad,y+pad,w,h]; s.put(p,k,x+pad,y+pad,w,h,pad)
        print('sheet filled to',round(max(q[1] for q in sky)/Z*100),'% high,',round(sum(q[1].w*q[1].h for q in s.L)/Q/Q/Z/Z*100),'% used')
    def put(s,p,k,x,y,w,h,pad):
        dn=lambda a: a.reshape(h,Q,w,Q,*a.shape[2:]).mean((1,3)); H=p.H/Q; gx=np.gradient(H,axis=1)/1.; gy=np.gradient(H,axis=0); v=np.dstack([-gx*k*1.1,gy*k*1.1,np.ones_like(H)]); v/=np.linalg.norm(v,axis=2,keepdims=True); c=np.clip(p.c,0,1); L=[(s.C,dn(c**2.2)**(1/2.2)),(s.N,dn(v)*.5+.5),(s.R,dn(np.clip(p.r,.05,1))),(s.M,dn(np.clip(p.m,0,1))),(s.E,dn(c**2.2*np.clip(p.e,0,1)[...,None])**(1/2.2))]
        iy=np.clip(np.arange(-pad,h+pad),0,h-1); ix=np.clip(np.arange(-pad,w+pad),0,w-1)
        for A,B in L: A[y-pad:y+h+pad,x-pad:x+w+pad]=B[iy][:,ix]
    def save(s,pre):
        I=lambda a: Image.fromarray((np.clip(a,0,1)*255+.5).astype('uint8')); I(s.C).save(T+pre+'col.png'); I(s.N).save(T+pre+'nor.png'); I(np.dstack([np.ones_like(s.R),s.R,s.M])).save(T+pre+'orm.png'); I(s.E).save(T+pre+'em.png'); json.dump(s.cells,open(T+pre+'cells.json','w')); I(s.C).save(HERE+'/../out/%satlas.jpg'%pre,quality=90)
