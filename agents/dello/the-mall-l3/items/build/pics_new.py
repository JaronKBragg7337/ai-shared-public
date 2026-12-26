# pictures for the Little Cinema pieces and the armchair: popcorn, film, plates, sign, fabrics. Our own drawing code; letters Barlow Condensed (OFL)
import sys; sys.dont_write_bytecode=True; sys.path.insert(0,'C:/Users/lilli/AI-Shared/agents/dello/defender/canal/build'); from art import *; import numpy as np,math,json; from PIL import Image,ImageDraw,ImageFilter
T=sys.argv[1]+'/'; rng=np.random.default_rng(11)
def per(n,s,seed,st=(1,1)):
    """noise that repeats at the edges, 0..1"""
    r=np.random.default_rng(seed).random((n,n)); fy,fx=np.meshgrid(np.fft.fftfreq(n)*st[1],np.fft.fftfreq(n)*st[0],indexing='ij'); g=np.exp(-2*(math.pi*s)**2*(fx**2+fy**2)); a=np.real(np.fft.ifft2(np.fft.fft2(r)*g)); a-=a.min(); return a/a.max()
def out(a,n): Image.fromarray(np.clip(a,0,255).astype(np.uint8)).save(T+n)
# plush for the cinema seat (one tile = 20 cm), tweed for the armchair (one tile = 12 cm)
n=768; g=.80+.13*(per(n,1.1,1)-.5)*2+.10*(per(n,26,2)-.5)*2+.05*(per(n,4,3,(1,.35))-.5)*2; out((g*255)[...,None]*np.ones(3),'plush.png')
n=720; y,x=np.mgrid[:n,:n]; c=12; col=(x//60)%2; d=np.where(col==0,x+y,x-y)%c; tw=np.where(d<c/2,1.,.80); edge=np.abs(d-c/2)<1.2; f=tw*(1-.10*edge)*(.90+.20*per(n,1.2,4))*(.95+.10*per(n,40,5)); a=np.stack([f*w for w in(.96,1.,.90)],-1)*225; sl=per(n,1.6,6,(1,.3)); a[sl>.86]=a[sl>.86]*.6+np.array([235,214,160])*.4; out(a,'tweed.png')
# number plate for the seat, plate for the projector
def brass(w,h,seed):
    q=np.repeat(noise(h,1,1,seed,2),w,1)*.5+noise(h,w,60,seed+1,2)*.5; return np.array([206,164,88.])[None,None]*(.84+.24*q)[...,None]
a=brass(480,240,3); im=pic(a); d=ImageDraw.Draw(im); d.rounded_rectangle((14,14,466,226),34,outline=(84,58,24),width=6); text(d,(240,122),'12',170,(44,28,12),track=.04); im.save(T+'numplate.png')
a=brass(900,360,7); im=pic(a); d=ImageDraw.Draw(im); d.rounded_rectangle((16,16,884,344),26,outline=(70,48,20),width=5); text(d,(450,118),'LITTLE CINEMA',118,(40,26,12),track=.07); d.line((150,196,750,196),fill=(70,48,20),width=4); text(d,(450,262),'35 MM PROJECTOR  NO. 1',62,(48,32,14),track=.07); im.save(T+'projplate.png')
# 35 mm film: four frames long (35 x 76 mm)
W,H=700,1520; a=np.ones((H,W,3))*np.array([46,31,23.]); im=pic(a); d=ImageDraw.Draw(im)
for k in range(4):
    y0=k*380; d.rounded_rectangle((112,y0+22,588,y0+358),10,fill=(96,62,40)); d.rectangle((118,y0+230,582,y0+352),fill=(62,40,27)); d.ellipse((400-k*16,y0+66,470-k*16,y0+136),fill=(168,122,82)); d.polygon([(118,y0+300),(230,y0+170),(330,y0+270),(420,y0+200),(582,y0+310),(582,y0+352),(118,y0+352)],fill=(48,31,22))
    for i in range(4): yy=y0+47+i*95; [d.rounded_rectangle((x0,yy-19,x0+56,yy+19),9,fill=(150,140,128)) for x0 in(38,606)]
im.save(T+'film35.png')
# the arched sign of the popcorn machine: .56 x .17 m
K=3400; W,H=int(.56*K),int(.17*K); a=np.ones((H,W,3))*np.array([176,20,20.])*(.93+.10*noise(H,W,160,2,2))[...,None]; im=pic(a); d=ImageDraw.Draw(im); R=(.28**2+.12**2)/(.24); cx,cy=W/2,(R)*K
def arcline(r,w,c): d.arc((cx-r*K,cy-r*K,cx+r*K,cy+r*K),180,360,fill=c,width=int(w*K))
arcline(R-.0245,.0024,(236,190,92)); G=(252,202,84)
def on_arc(word,r,px,c,sh=None,step=1.):
    f=F(px,'c'); w=[f.getlength(q)*step for q in word]; tot=sum(w); s=-tot/2
    for q,wd in zip(word,w):
        th=(s+wd/2)/(r*K); L=Image.new('RGBA',(int(px*1.6),)*2,(0,0,0,0)); e=ImageDraw.Draw(L); m=L.size[0]/2
        if sh: e.text((m+px*.035,m+px*.045),q,font=f,fill=sh,anchor='mm')
        e.text((m,m),q,font=f,fill=c,anchor='mm',stroke_width=int(px*.012),stroke_fill=c); L=L.rotate(-math.degrees(th),resample=Image.BICUBIC); im.paste(L,(int(cx+r*K*math.sin(th)-m),int(cy-r*K*math.cos(th)-m)),L); s+=wd
on_arc('POPCORN',R-.078,int(.092*K),G,(92,6,8),1.17); text(d,(W/2,H-34),'FRESH  AND  WARM',52,(250,232,190),track=.16)
def star(x,y,r): d.polygon([(x+(r if i%2==0 else r*.42)*math.sin(i*math.pi/5),y-(r if i%2==0 else r*.42)*math.cos(i*math.pi/5)) for i in range(10)],fill=G)
for s in(-1,1): star(W/2+s*W*.40,H-60,30)
im.save(T+'popsign.png')
# a striped front for the base: cream and red with a gold edge, .50 x .13 m
W,H=1500,390; im=Image.new('RGB',(W,H),(178,22,22)); d=ImageDraw.Draw(im)
for i in range(10): d.rectangle((i*150,0,i*150+74,H),fill=(238,224,192))
d.rounded_rectangle((420,62,1080,328),60,fill=(160,16,18),outline=(236,190,92),width=9); text(d,(750,196),'HOT',190,G,track=.10); im.save(T+'popbase.png')
# the drift of popcorn: every lump is known, so the shape and its picture match. .52 x .42 m
KX,KY=.52,.42; px=2900; W,H=int(KX*px),int(KY*px); P=[]
for t in range(26000):
    p=rng.random(2)*[KX,KY]
    if all((p[0]-q[0])**2+(p[1]-q[1])**2>.0142**2 for q in P): P.append(p)
im=Image.new('RGB',(W,H),(120,84,34)); d=ImageDraw.Draw(im); L=[]
for i in rng.permutation(len(P)):
    x,y=P[i]*px; r=.0104*px; b=rng.random()**1.6; base=np.array([252,243,216])*(1-.05*b)+np.array([-4,-14,-44])*b; lob=[]; k=int(rng.integers(3,6)); t0=rng.random()*6.28
    for j in range(k): a=t0+j*6.28/k+rng.normal()*.45; q=r*rng.uniform(.22,.62); lob.append((x+math.cos(a)*q,y+math.sin(a)*q,r*rng.uniform(.36,.66)))
    d.ellipse((x-r*.7,y-r*.7,x+r*.7,y+r*.7),fill=(196,150,78))
    for u,v,q in lob: d.ellipse((u-q*1.10+3,v-q*1.10+4,u+q*1.10+3,v+q*1.10+4),fill=(178,136,72))          # the shadow side, warm
    for n_,(u,v,q) in enumerate(lob):
        for f_,c_ in((1.,(.90,.84,.66)),(.86,(.97,.94,.84)),(.62,(1.,.995,.96)),(.34,(1.02,1.02,1.02))): z=q*f_; o_=q*(1-f_)*.45; d.ellipse((u-z-o_,v-z-o_,u+z-o_,v+z-o_),fill=tuple(int(min(255,c)) for c in base*np.array(c_)))
    if rng.random()<.16: u,v,q=lob[0]; w_=q*.34; d.ellipse((x-w_,y-w_*.6,x+w_,y+w_*.6),fill=(150,88,34))
im.filter(ImageFilter.GaussianBlur(2.2)).resize((W//2,H//2),Image.LANCZOS).save(T+'popheap.png'); json.dump([[float(a),float(b)] for a,b in P],open(T+'popheap.json','w')); print('lumps',len(P))
S=Image.new('RGB',(1500,900),(60,60,60)); x=0
for f,p,w in(('popsign',(0,0),900),('popbase',(0,290),500),('numplate',(520,290),220),('projplate',(760,290),340),('film35',(1120,0),180),('popheap',(0,440),540),('plush',(560,440),420),('tweed',(1000,440),420)): q=Image.open(T+f+'.png').convert('RGB'); S.paste(q.resize((w,int(q.size[1]*w/q.size[0])),Image.LANCZOS),p)
S.save('../looks/tmp_pics.jpg',quality=90)
