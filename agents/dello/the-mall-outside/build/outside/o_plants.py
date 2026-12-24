# Paints the plants for the outside, needle by needle: a snowy spruce bough (from above and from below), bare winter twigs, bark.
#   python o_plants.py        writes ../../site/mall/assets/tex/plants.webp (1024 x 1024, with see-through)
# Cells (u right, v down): 0,0 bough from above with snow | 1,0 the same bough from below, green | 0,1 bare twigs | 1,1 left: bark, right: small spruce tip
import math,random,numpy as np,os; from PIL import Image,ImageDraw,ImageFilter
HERE=os.path.dirname(os.path.abspath(__file__)); OUT=HERE+'/../../site/mall/assets/tex/'; R=random.Random(4); S=1536      # each cell is painted at 3x and shrunk
def noise(n,f,oct=4,seed=0):
    r=np.random.RandomState(seed); o=np.zeros((n,n),np.float32); a=1.
    for _ in range(oct):
        g=Image.fromarray((np.pad(r.rand(f,f),((0,1),(0,1)),mode='wrap')*255).astype(np.uint8)).resize((n,n),Image.BICUBIC); o+=a*np.asarray(g,np.float32)/255; a*=.5; f*=2
    return (o-o.min())/(o.max()-o.min())
sm=lambda a,b,v:(lambda t:t*t*(3-2*t))(np.clip((v-a)/(b-a),0,1))
blur=lambda a,r:np.asarray(Image.fromarray((np.clip(a,0,1)*255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(r)),np.float32)/255
# ---- the bough: a stem, side twigs, twigs on those, needles on everything
TW=[]      # (x0,y0,x1,y1,depth) in 0..1
def bough():
    n=21
    for i in range(n):
        t=.05+.86*i/n; w=(.47*min(1,(t+.05)/.20)**.7*(1-t)**.60+.015)
        for s in(-1,1):
            a=s*math.radians(R.uniform(44,60)-14*t); L=w*R.uniform(.62,1.12)*(1.08 if i%2 else .86); x,y=t+R.uniform(-.01,.01),.5; seg=5; px,py=x,y; aa=a
            for k in range(seg):
                aa-=s*math.radians(5.5); qx,qy=px+math.cos(aa)*L/seg,py+math.sin(aa)*L/seg; TW.append((px,py,qx,qy,1))
                if L>.05:
                    for s2 in(-1,1):
                        l2=L*(.36*(1-k/seg)+.07)*R.uniform(.7,1.15); a2=aa+s2*math.radians(R.uniform(36,52)); TW.append((px,py,px+math.cos(a2)*l2,py+math.sin(a2)*l2,2))
                px,py=qx,qy
    for i in range(24): TW.append((i/24*.93,.5,(i+1)/24*.93,.5,0))
bough()
def needles(d,below=False,share=1.,only_tip=False):
    order=sorted(TW,key=lambda t:-t[4])
    for x0,y0,x1,y1,dp in order:
        L=math.hypot(x1-x0,y1-y0); a=math.atan2(y1-y0,x1-x0); n=int(L/.0030*share)+1
        if not only_tip: c=(74,54,38) if dp<2 else (66,58,38); d.line([(x0*S,y0*S),(x1*S,y1*S)],fill=(*c,255),width=[9,6,4][dp])
        for i in range(n):
            t=R.random(); x,y=x0+(x1-x0)*t,y0+(y1-y0)*t
            for s in(-1,1):
                if share<1 and R.random()<.5: continue
                b=a+s*math.radians(R.uniform(20,64)); l=R.uniform(.016,.027)*(1 if dp else .8); k=R.uniform(.62,1.22)*(.74 if below else 1.0); c=R.choice(((44,72,50),(36,64,46),(54,82,54),(60,86,66),(40,62,52))); d.line([(x*S,y*S),((x+math.cos(b)*l)*S,(y+math.sin(b)*l)*S)],fill=(*[min(255,int(q*k)) for q in c],255),width=R.choice((3,4,4)))
def bough_pic(below):
    im=Image.new('RGBA',(S,S),(0,0,0,0)); d=ImageDraw.Draw(im); needles(d,below); a=np.asarray(im,np.float32)/255; A=a[...,3]
    # needles in the middle of the bough sit deeper, so they are darker
    den=blur(A,26); rgb=a[...,:3]*(1.15-.42*den)[...,None]
    if not below:
        # snow lies along the twigs in soft lumps
        t=Image.new('L',(S,S),0); g=ImageDraw.Draw(t)
        for x0,y0,x1,y1,dp in TW: g.line([(x0*S,y0*S),(x1*S,y1*S)],fill=[255,255,190][dp],width=[34,30,17][dp])
        D=blur(np.asarray(t,np.float32)/255,9)*(.30+1.05*noise(S,18,4,3)); m=sm(.47,.58,D); H=blur(np.clip(D,0,1.3)/1.3,5)*1.3; gy,gx=np.gradient(H); sh=np.clip(.86-16*gy-9*gx,.42,1.06); sh*=.94+.10*noise(S,120,2,8); col=np.stack([.80*sh,.845*sh,.93*sh**.90],2)
        rim=sm(.38,.49,D)*(1-m); rgb=rgb*(1-.35*rim)[...,None]; rgb=rgb*(1-m[...,None])+col*m[...,None]; A=np.maximum(A,m)
        im2=Image.fromarray((np.clip(np.dstack([rgb,A]),0,1)*255).astype(np.uint8),'RGBA'); needles(ImageDraw.Draw(im2),False,.10,True); b=np.asarray(im2,np.float32)/255; rgb,A=b[...,:3],b[...,3]
    return rgb,A
# ---- bare twigs, for the ends of the winter trees
def twigs():
    im=Image.new('RGBA',(S,S),(0,0,0,0)); d=ImageDraw.Draw(im)
    def grow(x,y,a,l,w,k):
        n=4
        for i in range(n):
            a+=R.uniform(-.13,.13)-.02*math.sin(a); x2,y2=x+math.cos(a)*l/n,y+math.sin(a)*l/n; c=R.uniform(.8,1.15); q=[int(v*c) for v in(58,52,49)]; d.line([(x*S,y*S),(x2*S,y2*S)],fill=(*q,255),width=max(3,int(w))); 
            if w>6: d.line([(x*S,(y-w*.34/S)*S),(x2*S,(y2-w*.34/S)*S)],fill=(140,146,158,255),width=max(1,int(w*.34)))
            x,y=x2,y2; w*=.93
            if k>0 and i>0:
                for s in(-1,1):
                    if R.random()<.70: grow(x,y,a+s*R.uniform(.34,.80),l*R.uniform(.44,.66),w*.62,k-1)
    grow(.02,.5,.04,.62,15,3); grow(.02,.5,.36,.50,10,3); grow(.02,.5,-.40,.52,10,3); a=np.asarray(im,np.float32)/255; return a[...,:3],a[...,3]
def tip():
    im=Image.new('RGBA',(S//2,S),(0,0,0,0)); return im
def bleed(rgb,A):
    """carry the colour out past the edges, so shrinking never pulls in black"""
    a=A.copy(); c=rgb*a[...,None]
    for r in(3,9,27,81):
        w=blur(a,r); q=np.stack([blur(c[...,i],r) for i in range(3)],2)/np.maximum(w,.004)[...,None]; f=(A<.02)&(w>.012); rgb=np.where(f[...,None]&(a<.02)[...,None],np.clip(q,0,1),rgb); a=np.where(f,1,a); c=rgb*a[...,None]
    return rgb
def cell(rgb,A,n=512):
    rgb=bleed(rgb,A); f=lambda x:np.asarray(Image.fromarray((np.clip(x,0,1)*255+.5).astype(np.uint8)).resize((n,n),Image.LANCZOS),np.float32)/255
    return np.dstack([f(rgb[...,0]),f(rgb[...,1]),f(rgb[...,2]),f(A)])
AT=np.zeros((1024,1024,4),np.float32)
AT[:512,:512]=cell(*bough_pic(False)); R.seed(11); AT[:512,512:]=cell(*bough_pic(True)); R.seed(21); AT[512:,:512]=cell(*twigs())
# bark for the trunks: the oak tree bark we already use, made greyer, with a little snow blown on one side
b=np.asarray(Image.open(OUT+'bark.webp').convert('RGB').resize((512,512),Image.LANCZOS),np.float32)/255; g=b.mean(2,keepdims=True); b=(g*.75+b*.25)*np.array([1.02,.96,.90]); AT[512:,512:,:3]=b*.92; AT[512:,512:,3]=1
Image.fromarray((np.clip(AT,0,1)*255+.5).astype(np.uint8),'RGBA').save(OUT+'plants.webp',quality=80,alpha_quality=70,method=6,exact=True); print('plants',os.path.getsize(OUT+'plants.webp')//1024,'KB','cover',[round(float((AT[y:y+512,x:x+512,3]>.5).mean()),3) for y,x in((0,0),(0,512),(512,0))])
v=Image.new('RGB',(1024,1024),(120,150,190)); p=Image.open(OUT+'plants.webp'); v.paste(p,(0,0),p); v.save(HERE+'/../../work/plants.jpg',quality=90)
