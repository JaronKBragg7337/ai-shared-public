# draws the leaf pictures: a full sprig of broad leaves (3 colour moods) and a thick pine bough
import random,math,sys; from PIL import Image,ImageDraw,ImageFilter
D='C:/Users/lilli/AI-Shared/agents/dello/the-mall-stock/streets/src/'
def leaf(L,W,c,seed):
    S=3; r=random.Random(seed); im=Image.new('RGBA',(int(L*S*1.1),int(W*S*1.3)),(0,0,0,0)); d=ImageDraw.Draw(im); cy=im.height/2; x0=L*S*.05
    n=26; top=[]; bot=[]; bend=r.uniform(-.10,.10)*W*S
    for i in range(n+1):
        t=i/n; w=math.sin(math.pi*t**.80)**.9*W*S/2*(1+.05*math.sin(i*2.1)); y=cy+bend*math.sin(math.pi*t); top.append((x0+t*L*S,y-w)); bot.append((x0+t*L*S,y+w))
    d.polygon(top+bot[::-1],fill=(*c,255)); dk=tuple(int(v*.80) for v in c); lt=tuple(min(255,int(v*1.22+8)) for v in c)
    d.polygon([(x,min(y,cy+bend*math.sin(math.pi*(i/n)))) for i,(x,y) in enumerate(top)]+[(x0+(n-i)/n*L*S,cy+bend*math.sin(math.pi*((n-i)/n))) for i in range(n+1)],fill=(*dk,255))
    for k in range(3,n-2,3):
        mx=x0+k/n*L*S; my=cy+bend*math.sin(math.pi*k/n); e=min(n,k+3); d.line([(mx,my),(top[e][0],top[e][1]*.86+my*.14)],fill=(*lt,150),width=2); d.line([(mx,my),(bot[e][0],bot[e][1]*.86+my*.14)],fill=(*lt,150),width=2)
    d.line([(x0+i/n*L*S,cy+bend*math.sin(math.pi*i/n)) for i in range(n+1)],fill=(*lt,255),width=4)
    return im.resize((im.width//S,im.height//S),Image.LANCZOS)
def sprig(name,cols,seed,W=1024,H=1024,n=230):
    r=random.Random(seed); big=(W/n**.5)*1.62; im=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(im)
    for i in range(9): a=i/9*math.tau+r.random()*.5; x=W/2+math.cos(a)*W*.36; y=H/2+math.sin(a)*H*.36; d.line([(W/2,H/2),((W/2+x)/2+r.uniform(-30,30),(H/2+y)/2+r.uniform(-30,30)),(x,y)],fill=(74,56,34,255),width=7)
    P=[]
    for i in range(n): t=math.sqrt((i+.5)/n); a=i*2.39996+r.uniform(-.2,.2); q=t*(.445+.035*math.sin(a*5+seed)+.025*math.sin(a*9)); P.append((W/2+math.cos(a)*q*W,H/2+math.sin(a)*q*H,a,t))
    r.shuffle(P)
    for k,(x,y,a,t) in enumerate(P):
        f=.55+.58*k/n; c=r.choice(cols); c=tuple(min(255,int(v*f*r.uniform(.92,1.08))) for v in c); L=r.uniform(.8,1.2)*big; l=leaf(L,L*r.uniform(.42,.52),c,seed*100+k).rotate(-math.degrees(a+r.uniform(-.7,.7)),expand=True,resample=Image.BICUBIC); im.alpha_composite(l,(max(0,min(W-l.width,int(x-l.width/2))),max(0,min(H-l.height,int(y-l.height/2)))))
    im.save(D+name)
def pine(name,seed):
    W=H=1024; r=random.Random(seed); im=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(im)
    def twig(x0,y0,a,L,nl,w):
        n=int(L/5); 
        for i in range(n):
            t=i/n; x=x0+math.cos(a)*L*t; y=y0+math.sin(a)*L*t
            for s in (-1,1):
                b=a+s*r.uniform(.45,.95); l=nl*(1-.45*t)*r.uniform(.75,1.1); g=r.uniform(.6,1.2); d.line([(x,y),(x+math.cos(b)*l,y+math.sin(b)*l)],fill=(int(52*g),int(88*g),int(50*g),255),width=6)
        d.line([(x0,y0),(x0+math.cos(a)*L,y0+math.sin(a)*L)],fill=(92,66,40,255),width=w)
    for i in range(8): x=70+i*108; [twig(x,H/2,s*r.uniform(.75,1.0),(330-24*abs(i-2)),74,7) for s in (-1,1)]
    twig(20,H/2,0,900,84,13); im.save(D+name)
sprig('leaf_1.png',[(104,142,52),(92,130,46),(118,152,62)],1); sprig('leaf_2.png',[(128,156,58),(140,164,70),(112,144,50)],2,n=200); sprig('leaf_3.png',[(196,124,44),(178,92,36),(206,150,60)],3); pine('needle_1.png',1)
