# Plain python, no graphics: gets the clothes pictures ready. Takes off the MakeHuman mark (shirts) and the jeans label, gives look-alike shirts their own colours, and lays the pack's own fold shading over the flat cloth.
#   python p_cloth_paint.py        -> <MALL_TMP>/cloth/<name>.png  + a sheet of what changed
import os,sys,numpy as np; from PIL import Image,ImageFilter,ImageDraw
T=(os.environ.get('MALL_TMP') or 'C:/Users/lilli/AppData/Local/Temp/claude/s/317588541935/scratchpad/ware_motors')+'/cloth/'; os.makedirs(T,exist_ok=True)
PK='C:/Users/lilli/Projects/race-team/game/assets/src/makehuman/pack/clothes/'; K=2048/615
def blur(a,r): 
    b=np.stack([np.asarray(Image.fromarray(a[...,i].astype(np.float32),'F').filter(ImageFilter.GaussianBlur(r)) if 0 else gauss(a[...,i],r)) for i in range(a.shape[2])],2); return b
def gauss(x,r):
    n=int(r*3)+1; k=np.exp(-.5*(np.arange(-n,n+1)/r)**2); k/=k.sum(); p=np.pad(x,n,mode='edge'); L=x.shape[0]+2*n,x.shape[1]+2*n
    f=np.fft.rfft(p,axis=0); f=f*np.fft.rfft(np.roll(np.pad(k,(0,L[0]-len(k))),-n))[:,None]; p=np.fft.irfft(f,L[0],axis=0); f=np.fft.rfft(p,axis=1); f=f*np.fft.rfft(np.roll(np.pad(k,(0,L[1]-len(k))),-n))[None]; p=np.fft.irfft(f,L[1],axis=1); return p[n:-n,n:-n]
def heal(A,box,mask,src,pad=70):
    """fill the masked part of box: soft colour from around it, cloth grain borrowed from the clean patch whose corner is src"""
    x0,y0,x1,y1=box; X0,Y0,X1,Y1=max(0,x0-pad),max(0,y0-pad),min(2048,x1+pad),min(2048,y1+pad); P=A[Y0:Y1,X0:X1].copy(); m=np.zeros(P.shape[:2]); m[y0-Y0:y1-Y0,x0-X0:x1-X0]=mask; w=1-m; low=P*0; got=np.zeros(P.shape[:2])
    for r in (4,8,16,32,64,110):
        n=gauss(w,r); q=np.stack([gauss(P[...,i]*w,r) for i in range(3)],2)/np.maximum(n,1e-5)[...,None]; u=np.clip((n-.02)/.10,0,1)*(1-got); low+=q*u[...,None]; got+=u
    low=low/np.maximum(got,1e-5)[...,None]; low=np.stack([gauss(low[...,i],5) for i in range(3)],2); sx,sy=src; h,w_=m.shape; G=A[sy:sy+h,sx:sx+w_]; G=G-np.stack([gauss(G[...,i],14) for i in range(3)],2); s=np.clip(gauss(m,1.6),0,1); s=np.maximum(s,m)[...,None]; A[Y0:Y1,X0:X1]=P*(1-s)+(low+G)*s
def grow(m,r): return np.asarray(Image.fromarray((m*255).astype(np.uint8)).filter(ImageFilter.MaxFilter(2*r+1)),np.float32)/255
def mark(A,box,src,thr=.10,r=7):
    """the mark = whatever is not the cloth's own colour inside the box"""
    x0,y0,x1,y1=box; P=A[y0:y1,x0:x1]; med=np.median(P.reshape(-1,3),0); d=np.abs(P-med).max(2); m=grow((d>thr).astype(np.float32),r); heal(A,box,m,src); return m.mean()
def label(A,box):
    """the leather label on the jeans keeps its leather and loses its word"""
    x0,y0,x1,y1=box; P=A[y0:y1,x0:x1]; l=P.mean(2); lo=gauss(l,9); m=grow(((lo-l)>.018).astype(np.float32),3); yy,xx=np.mgrid[0:y1-y0,0:x1-x0]; m=m*np.clip(np.minimum.reduce([xx,yy,x1-x0-1-xx,y1-y0-1-yy])/3,0,1); w=1-m; q=np.stack([gauss(P[...,i]*w,5)/np.maximum(gauss(w,5),1e-3) for i in range(3)],2); g=np.random.default_rng(2).normal(0,.008,P.shape[:2])[...,None]; A[y0:y1,x0:x1]=P*(1-m[...,None])+(q+g)*m[...,None]
def hue(A,to,trim,collar,only=None):
    """blue cloth, orange trim and dark blue collar in other colours; the light and dark of the weave stay"""
    r,g,b=A[...,0],A[...,1],A[...,2]; l=.3*r+.59*g+.11*b; S=np.ones(l.shape,bool)
    if only is not None: S=only
    blue=(b>r*1.9)&(b>g*1.15)&S; dark=blue&(r<.08)&(b/np.maximum(g,1e-3)>1.75); org=(r>.72)&(b<.38)&(g<.72)&S
    def put(m,c,ref,k=1.0): m=gauss(m.astype(np.float32),.8)[...,None]; q=np.array(c)[None,None]*(1+k*(l/ref-1))[...,None]; return m,np.clip(q,0,1)
    out=A.copy()
    for m,c,ref,k in ((blue&~dark,to,float(np.median(l[blue&~dark])),1.0),(dark,collar,float(np.median(l[dark])) if dark.any() else .2,1.0),(org,trim,float(np.median(l[org])),.4)): 
        if c is None: continue
        s,q=put(m,c,max(ref,.05),k); out=out*(1-s)+q*s
    return out
def pulse(A,cx,cy,W,col,t,rot=0,flip=False):
    """our own mark: one heartbeat line"""
    S=4; P=[(-.5,0),(-.20,0),(-.14,-.05),(-.08,0),(-.04,.06),(.02,-.30),(.09,.20),(.13,0),(.20,0),(.26,-.07),(.33,0),(.5,0)]; n=int(W*1.2); im=Image.new('L',(n*S,n*S),0); D=ImageDraw.Draw(im); Q=[((.5+x*W/n)*n*S,(.5+y*W/n)*n*S) for x,y in P]; D.line(Q,fill=255,width=int(t*S),joint='curve'); [D.ellipse([q[0]-t*S/2,q[1]-t*S/2,q[0]+t*S/2,q[1]+t*S/2],fill=255) for q in Q]; im=im.rotate(rot,Image.BICUBIC).resize((n,n),Image.LANCZOS); m=np.asarray(im,np.float32)[...,None]/255*.93; x0,y0=int(cx-n/2),int(cy-n/2); A[y0:y0+n,x0:x0+n]=A[y0:y0+n,x0:x0+n]*(1-m)+np.array(col)*m
def folds(A,n,k=.75,s=.55,where=None):
    """the pack's own shading picture (creases) and a little light from its bump picture, so plain cloth does not look like plastic"""
    ao=np.asarray(Image.open(PK+n+'/'+n+'_ao.png').convert('L').resize((2048,2048),Image.LANCZOS),np.float32)/255; nm=np.asarray(Image.open(PK+n+'/'+n+'_normal.png').convert('RGB').resize((2048,2048),Image.LANCZOS),np.float32)/255*2-1; d=nm[...,1]*.8-nm[...,0]*.35; q=(1-k+k*np.clip(ao*1.06,0,1))*np.clip(1+s*d,.6,1.4); q=q if where is None else np.where(where,q,1); return np.clip(A*q[...,None],0,1)
B=lambda *b:tuple(int(round(v*K)) for v in b)
YY,XX=[v/K for v in np.mgrid[0:2048,0:2048]]
def job(n,out,fn): 
    im=Image.open(PK+n+'/'+n+'_diffuse.png'); a=np.asarray(im.convert('RGB'),np.float32)/255; b=fn(a.copy()); Image.fromarray((np.clip(b,0,1)*255+.5).astype(np.uint8)).save(T+out+'.png'); print(out,'ready',flush=True); return a,b
def leather(A,reg):
    """find the label inside a region by its colour"""
    x0,y0,x1,y1=reg; P=A[y0:y1,x0:x1]; m=(P[...,0]>P[...,2]*1.12)&(P[...,0]>.42)&(P[...,0]<.85); m=gauss(m.astype(np.float32),5)>.6; ys,xs=np.where(m); box=(x0+int(np.percentile(xs,1))+2,y0+int(np.percentile(ys,1))+2,x0+int(np.percentile(xs,99))-2,y0+int(np.percentile(ys,99))-2); print('  label at',box); label(A,box); return box
def lift(A,cx,cy,r):
    """a painted shadow of a button that is not there any more: same weave, the brightness of the cloth around it"""
    yy,xx=np.mgrid[0:2048,0:2048]; d=np.hypot(xx-cx,yy-cy); g=np.abs(A-A[5,1200]).max(2)<.04; g=gauss(g.astype(np.float32),1.5)>.5; P=(~g).astype(np.float32); y0,y1,x0,x1=cy-120,cy+120,cx-120,cx+120; S=np.s_[y0:y1,x0:x1]; a=A[S]; p=P[S]; dd=d[S]; m=np.clip((r-dd)/5,0,1)*p; o=p*(dd>r)*(xx[S]<cx+12); i=p*(dd<r-4)
    f=lambda w,k:np.stack([gauss(a[...,c]*w,k) for c in range(3)],2)/np.maximum(gauss(w,k),1e-4)[...,None]; t,l=f(o,16),f(i,7); k=np.clip(t/np.maximum(l,.02),1,4); A[S]=np.clip(a*(1-m[...,None])+a*k*m[...,None],0,1); return A
if __name__=='__main__':
    R={}
    def f1(a): print('  mark',mark(a,B(438,96,535,189),B(20+40,60))); leather(a,B(285,268,350,302)); return folds(a,'female_casualsuit01')
    def f2(a): print('  mark',mark(a,B(438,96,535,189),B(60,60))); a=hue(a,(.74,.33,.26),(.93,.87,.74),(.47,.13,.11),(YY<247)|((XX<62)&(YY<264))|((XX>300)&(XX<440)&(YY<251.5))|((XX>447)&(YY>352))); r=np.hypot(XX-483.5,YY-265); l=a.mean(2); m=gauss(((r<22)&((r>10.9)|((r>8.5)&(l<.22)))).astype(np.float32),1.6)[...,None]; a=a*(1-m)+np.array([.17,.235,.40])*m; b=lift(folds(a,'female_casualsuit02',.7,.5),1390,1468,37); return np.where((r<22)[...,None],a,b)
    def f3(a): return folds(a,'female_sportsuit01')
    E=[('female_casualsuit01','tee-jeans-w',f1),('female_sportsuit01','sport-w',f3)]
    def m2(a): print('  mark',mark(a,B(305,62,385,145),B(30,60))); leather(a,B(285,250,350,285)); a=hue(a,(.14,.28,.19),(.86,.80,.62),(.06,.14,.09),(YY<249)|(XX>481)|((XX>453)&(YY>373))); return folds(a,'male_casualsuit02')
    def m3(a): leather(a,B(325,0,385,38)); return folds(a,'male_casualsuit03',.55,.45)
    def m4(a): print('  mark',mark(a,B(300,60,385,145),B(30,60))); leather(a,B(305,255,360,285)); a=hue(a,(.82,.59,.20),(.12,.16,.27),(.12,.16,.27),YY<246); return folds(a,'male_casualsuit04')
    def m6(a):
        for b in ((122,72,180,100),(272,76,384,124),(452,92,466,112)): q=B(*b); print('  mark',mark(a,q,B(300,150),.07,6))
        leather(a,B(290,268,345,298)); a[YY<252]=np.clip(a[YY<252]*1.13,0,1); j=folds(a,'male_casualsuit06',.75,.55); a=np.where((YY<252)[...,None],folds(a,'male_casualsuit06',.36,.50),j); RED=(.72,.17,.10); pulse(a,137*K,86*K,38*K,RED,6.5); pulse(a,328*K,101*K,104*K,RED,13); return a
    E+=[('female_casualsuit02','tee-shorts-w',f2),('male_casualsuit02','long-sleeve',m2),('male_casualsuit03','striped-shirt',m3),('male_casualsuit04','tee-mustard',m4),('male_casualsuit06','white-tee',m6)]
    def m5(a): leather(a,(766,1165,876,1235)); return a
    E+=[('male_casualsuit05','green-jacket',m5)]      # already in the mall; only the label is changed
    want=sys.argv[1:]; S=[]
    for n,o,fn in E:
        if want and o not in want: continue
        a,b=job(n,o,fn); S+=[a,b]
    im=Image.new('RGB',(4*600,300*((len(S)//2+1)//2)*2+0))
    for i,a in enumerate(S): im.paste(Image.fromarray((np.clip(a,0,1)*255).astype(np.uint8)).resize((598,598),Image.LANCZOS),(i%4*600,i//4*600))
    im.save(T+'_sheet.jpg',quality=88)
