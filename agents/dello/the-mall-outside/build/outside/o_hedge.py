# Paints the leaves of a clipped hedge, seen from the front, leaf by leaf. Joins up on all four sides, nothing mirrored.
#   python o_hedge.py      writes ../../site/mall/assets/tex/hedge.webp (512 x 512 for 0.62 m; the see-through part says how far out each leaf sits)
import math,random,os,numpy as np; from PIL import Image,ImageDraw,ImageFilter
HERE=os.path.dirname(os.path.abspath(__file__)); T=HERE+'/../../site/mall/assets/tex/'; S=1536; R=random.Random(12)
col=Image.new('RGB',(S,S),(9,13,8)); hgt=Image.new('L',(S,S),0); dc,dh=ImageDraw.Draw(col),ImageDraw.Draw(hgt)
def leaf(x,y,a,l,w,h,c):
    """a small oval leaf: a light half and a dark half, a pale line down the middle"""
    ca,sa=math.cos(a),math.sin(a); P=[(0,0),(.16,.30),(.38,.50),(.62,.47),(.84,.27),(1,0)]; f=lambda t,s:(x+ca*t*l-sa*s*w,y+sa*t*l+ca*s*w)
    up=-ca      # which half faces the sky
    for s in(-1,1):
        k=1.0+.24*s*up; pts=[f(t,s*q) for t,q in P]; fill=tuple(int(min(255,v*k)) for v in c)
        for ox in(-S,0,S):
            for oy in(-S,0,S):
                q=[(p[0]+ox,p[1]+oy) for p in pts]
                if max(p[0] for p in q)<0 or min(p[0] for p in q)>S or max(p[1] for p in q)<0 or min(p[1] for p in q)>S: continue
                dc.polygon(q,fill=fill); dh.polygon(q,fill=int(h*255)); m=[(f(.04,0)[0]+ox,f(.04,0)[1]+oy),(f(.9,0)[0]+ox,f(.9,0)[1]+oy)]
                if s==1: dc.line(m,fill=tuple(int(min(255,v*1.18)) for v in c),width=2)
def sprig(x,y,h):
    """one shoot pointing out at you: pairs of leaves round the tip, the newest smallest"""
    a0=R.random()*6.28; n=R.choice((3,4,4,5)); base=R.choice(((46,68,36),(40,62,36),(52,74,40),(44,64,42),(58,76,40),(50,66,34))); br=R.uniform(.80,1.16)*(.34+.72*h**1.15); lean=(R.uniform(-9,9),R.uniform(-9,9))
    if R.random()<.006: base=(84,70,40)      # a leaf the frost got
    for i in range(n):
        t=i/(n-1); L=lerp(58,22,t)*R.uniform(.86,1.14); W=L*.50
        for q in(0,1):
            a=a0+i*1.571+q*math.pi+R.uniform(-.22,.22); k=br*(.70+.42*t)*R.uniform(.92,1.08); g=lerp(4,1,t); leaf(x+lean[0]*t+math.cos(a)*g,y+lean[1]*t+math.sin(a)*g,a,L,W,min(1,h*(.80+.20*t)),[v*k for v in base])
lerp=lambda a,b,t:a+(b-a)*t
H=sorted([R.random()**.72*.86+.14 for _ in range(2150)])
for h in H: sprig(R.random()*S,R.random()*S,h)
a=np.asarray(col,np.float32)/255; h=np.asarray(hgt,np.float32)/255
def blur(q,r): p=np.pad(q,((r*3,)*2,(r*3,)*2),mode='wrap'); o=np.asarray(Image.fromarray((p*255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(r)),np.float32)/255; return o[r*3:-r*3,r*3:-r*3]
sh=np.clip(1.06-1.5*np.maximum(0,blur(np.roll(h,(12,-3),(0,1)),9)-h),.35,1.1); a=np.clip(a*sh[...,None],0,1)      # leaves above throw shade on the ones below
n=512; f=lambda x:np.asarray(Image.fromarray((np.clip(x,0,1)*255+.5).astype(np.uint8)).resize((n,n),Image.LANCZOS),np.float32)/255
o=np.dstack([f(a[...,i]) for i in range(3)]+[np.clip(f(h),.02,1)]); Image.fromarray((o*255+.5).astype(np.uint8),'RGBA').save(T+'hedge.webp',quality=80,alpha_quality=70,method=6,exact=True); print('hedge',os.path.getsize(T+'hedge.webp')//1024,'KB','height',round(float(h.mean()),2),[round(float((h>t).mean()),2) for t in(.35,.6,.8)])
v=Image.fromarray((o[...,:3]*255).astype(np.uint8)); w=Image.new('RGB',(1536,1024)); [w.paste(v,(i*512,j*512)) for i in range(2) for j in range(2)]; w.paste(Image.fromarray((o[...,3]*255).astype(np.uint8)).convert('RGB'),(1024,0)); w.save(HERE+'/../../work/r3/hedge.jpg',quality=90)
