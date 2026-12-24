# the joiner's apron was a flat brown board: this gives it waxed canvas, hems with stitching, a chest pocket with a pencil, two big pockets and a waist tie.
import numpy as np,sys; from pglb import *; from PIL import Image,ImageFilter
rng=np.random.default_rng(4)
def noise(n,s):
    a=np.asarray(Image.fromarray((rng.random((s,s))*255).astype('uint8')).resize((n,n),Image.BICUBIC)).astype(np.float32)/255; return a
def paint(P,U,I,im):
    n=im.shape[0]; T,W=raster(P,U,I,n); c=im.astype(np.float32); base=np.array([91,84,69.]); m=(T>=0)&(np.abs(c-base).max(-1)<14)
    # only triangles that are mostly this colour
    tot=np.bincount(T[T>=0],minlength=len(I)); hit=np.bincount(T[m],minlength=len(I)); good=(hit>tot*.9)&(tot>30); ctr=P[I].mean(1); good&=(ctr[:,2]>.02)&(tot>0); M=(T>=0)&good[np.maximum(T,0)]
    x,y=W[...,0],W[...,1]; ys=y[M]; top,bot=np.percentile(ys,99.8),np.percentile(ys,.2); print('apron dots',M.sum(),'from',bot,'to',top,'x',x[M].min(),x[M].max())
    # half width at every height
    H=np.zeros_like(x); b=np.linspace(bot,top,40); hw=np.array([np.abs(x[M&(np.abs(y-q)<.03)]).max() if (M&(np.abs(y-q)<.03)).any() else .1 for q in b]); H=np.interp(y,b,hw)
    col=np.empty_like(c); g=noise(n,24)*.5+noise(n,90)*.3+noise(n,400)*.2; wv=.5+.5*np.sin(x*2*np.pi/.007)*np.sin(y*2*np.pi/.007); k=(.74+.42*g+.05*wv)[...,None]; col[:]=np.array([112,80,50.])*k
    # worn lighter at the belly and pocket mouths, sawdust low down
    wear=np.exp(-((y-(bot+.52*(top-bot)))/.10)**2)*np.exp(-(x/.12)**2)*.16; col*=1+wear[...,None]; dust=(noise(n,300)>.74)*np.clip(noise(n,20)-.35,0,1)*.9; col+=(np.array([205,170,120.])-col)*dust[...,None]*.5
    def line(d,w): return np.clip(1-np.abs(d)/w,0,1)
    px=.0036; edge=np.minimum(np.minimum(H-np.abs(x),top-y),y-bot)
    col*=(1-.24*((edge<.014)).astype(np.float32))[...,None]; dash=(np.sin((x+y)*2*np.pi/.016)>-.35); st=line(edge-.018,px)*dash; THR=np.array([222,188,128.]); col+=(THR-col)*st[...,None]*.8
    def pocket(x0,x1,y0,y1,flap=False):
        nonlocal col
        i=(x>x0)&(x<x1)&(y>y0)&(y<y1); d=np.minimum(np.minimum(x-x0,x1-x),np.minimum(y-y0,y1-y)); o=np.maximum(np.maximum(x0-x,x-x1),np.maximum(y0-y,y-y1)); col*=(1-.42*np.clip(1-o/.008,0,1)*(o>0))[...,None]; col[i]*=1.10; col[i&(y>y1-.016)]*=.80; s=line(d-.006,px)*dash*i; col+=(THR-col)*s[...,None]*.8; s2=line(y-(y1-.018),px)*dash*i; col+=(THR-col)*s2[...,None]*.7
        for cx in(x0+.006,x1-.006): r=np.hypot(x-cx,y-(y1-.007)); col[r<.0045]=(196,146,74)
    h=top-bot; wy=bot+.60*h; pocket(-.060,.050,top-.175,top-.060); 
    for a,b_,cc,hh in((-.040,-.031,(226,170,44),.052),(-.022,-.015,(178,44,34),.040)):      # a pencil and a marker standing in the chest pocket
        q=(x>a)&(x<b_)&(y>top-.062)&(y<top-.062+hh); col[q]=cc; q2=(x>a)&(x<b_)&(y>top-.062+hh-.010)&(y<top-.062+hh); col[q2]=(60,48,38) if cc[0]>200 else (30,28,28)
    pocket(-.150,-.012,wy-.235,wy-.060); pocket(.012,.150,wy-.235,wy-.060)
    t=np.abs(y-wy)<.016; col[t]*=.70; col+=(THR-col)*((line(np.abs(y-wy)-.013,px)*dash)[...,None])*.6
    # a folding rule in the right hand pocket
    q=(x>.108)&(x<.128)&(y>wy-.062)&(y<wy-.016); col[q]=(228,196,96); col[q&(np.mod(y,.008)<.0022)]=(50,42,30)
    sh=1-.16*np.clip((np.abs(x)/np.maximum(H,.01))**4,0,1); col*=sh[...,None]; out=im.copy().astype(np.float32); out[M]=np.clip(col[M],0,255); 
    # carry the colour a little past the edges so no dark line shows
    F=M.copy(); 
    for _ in range(3):
        for dy,dx in((0,1),(0,-1),(1,0),(-1,0)):
            S=np.roll(F,(dy,dx),(0,1)); new=S&~F&(T<0); out[new]=np.roll(out,(dy,dx),(0,1))[new]; F|=new
    return out.astype('uint8')
if __name__=='__main__':
    R='../../the-road/site/road/assets/people/'; M_='../site/mall/assets/people/'; j,P,U,N,I=load(R+'joiner.glb')
    for d,o in((R,'road'),(M_,'mall')):
        im=np.asarray(Image.open(d+'joiner.webp').convert('RGB')); Image.fromarray(paint(P,U,I,im)).save('shots_tmp/joiner_%s.png'%o)
