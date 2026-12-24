# Paints the fronts of the low buildings across the road: eight pictures, 512 x 256 each.   python o_town.py
# See-through part of the picture = how brightly it shines after dark (255 = not at all, 128 = fully lit).
import random,os; from PIL import Image,ImageDraw,ImageFont,ImageFilter; import numpy as np
HERE=os.path.dirname(os.path.abspath(__file__)); K=3; W,H=512,256; S=Image.new('RGBA',(W*4,H*2)); F=lambda n:ImageFont.truetype('C:/Windows/Fonts/arialbd.ttf',int(n*K))
class P:
    def __init__(s,wall,seed,m): s.R=random.Random(seed); s.c=Image.new('RGB',(W*K,H*K),wall); s.a=Image.new('L',(W*K,H*K),255); s.d=ImageDraw.Draw(s.c); s.g=ImageDraw.Draw(s.a); s.m=m      # m = metres across
    def r(s,x0,y0,x1,y1,col,lit=0): b=(x0*K,y0*K,x1*K-1,y1*K-1); s.d.rectangle(b,fill=col); s.g.rectangle(b,fill=255-lit)
    def text(s,x,y,t,n,col,lit=127):
        f=F(n); w=s.d.textlength(t,font=f); p=(x*K-w/2,y*K-n*K*.62); s.d.text(p,t,font=f,fill=col); s.g.text(p,t,font=f,fill=255-lit)
    def shop(s,x0,x1,y0,y1,lit=1.,warm=(214,176,118)):
        """a shop window with things in it"""
        n=max(2,round((x1-x0)/26)); s.r(x0-2,y0-2,x1+2,y1,(52,54,56)); q=int(118*lit); w=(x1-x0)/n
        for i in range(n):
            a,b=x0+i*w+1,x0+(i+1)*w-1; k=s.R.uniform(.86,1.06); s.r(a,y0,b,y1-3,tuple(int(c*k) for c in warm),q)
            for _ in range(4): u=s.R.uniform(a+1,b-5); h=s.R.uniform(8,(y1-y0)*.62); s.r(u,y1-3-h,min(b,u+s.R.uniform(3,8)),y1-3,tuple(int(c*s.R.uniform(.25,.8)) for c in s.R.choice(((190,120,80),(90,110,120),(150,140,110),(120,60,50)))),int(q*.55))
    def door(s,x,y0,y1,w=15,col=(44,48,50),lit=100): s.r(x-w/2-2,y0-2,x+w/2+2,y1,(70,70,70)); s.r(x-w/2,y0,x+w/2,y1,col); s.r(x-w/2+2.5,y0+3,x+w/2-2.5,y1-7,(196,166,116),lit)
    def win(s,x,y,w,h,lit): s.r(x-w/2-2,y-2,x+w/2+2,y+h+2,(196,192,184)); s.r(x-w/2,y,x+w/2,y+h,(222,184,120) if lit else (50,60,70),112 if lit else 0); s.r(x-.8,y,x+.8,y+h,(196,192,184)); s.r(x-w/2,y+h/2-.8,x+w/2,y+h/2+.8,(196,192,184))
    def bricks(s,col,x0=0,y0=0,x1=W,y1=H):
        s.r(x0,y0,x1,y1,col)
        for y in range(int(y0),int(y1),4):
            for x in range(int(x0)-4,int(x1),9): k=s.R.uniform(.82,1.14); s.d.rectangle(((x+(y//4%2)*4.5)*K,y*K,(x+(y//4%2)*4.5+8)*K,(y+3.2)*K),fill=tuple(int(c*k) for c in col))
    def siding(s,col,y0,y1,step=6):
        for y in range(int(y0),int(y1),step): k=s.R.uniform(.96,1.03); s.r(0,y,W,y+step-1,tuple(int(c*k) for c in col)); s.r(0,y+step-1,W,y+step,tuple(int(c*.80) for c in col))
    def snowcap(s,y=0,h=7):
        for x in range(0,W,6): s.d.ellipse(((x-6)*K,(y-6)*K,(x+12)*K,(y+h+s.R.uniform(-2,2))*K),fill=(214,220,230))
    def done(s,i):
        n=np.asarray(s.c,np.float32); g=np.random.RandomState(i).rand(H*K//6,W*K//6)*255; g=np.asarray(Image.fromarray(g.astype(np.uint8)).resize((W*K,H*K),Image.BICUBIC),np.float32)/255; n=n*(.90+.18*g[...,None]); y=np.linspace(0,1,H*K)[:,None,None]; n*=1-.22*np.clip((y-.86)/.14,0,1); o=Image.fromarray(np.clip(n,0,255).astype(np.uint8)); o.putalpha(s.a); S.paste(o.resize((W,H),Image.LANCZOS),(i%4*W,i//4*H))
# 0: a row of four shops under one long roof
p=P((168,158,142),1,21); p.r(0,40,W,96,(88,84,78)); p.siding((150,142,128),40,96,7)
for i,(t,c) in enumerate((('LAUNDRY',(232,238,240)),('PIZZA',(250,120,70)),('TIRES',(250,214,110)),('DONUTS',(248,150,170)))): x=64+i*128; p.shop(x-54,x+20,128,244); p.door(x+40,132,250,26); p.text(x,68,t,24,c); p.r(x-62,104,x+62,118,((62,84,72),(120,44,36),(40,58,88),(110,60,70))[i]); p.r(i*128,96,i*128+5,256,(134,126,114))
p.snowcap(0,42); p.done(0)
# 1: a big plain store with glass doors in the middle
p=P((146,136,122),2,17); p.siding((150,141,127),0,256,16); p.r(150,10,362,256,(104,56,44)); p.text(256,56,'HARDWARE',34,(255,238,205)); p.shop(172,340,120,250); p.door(238,150,252,24); p.door(272,150,252,24); p.r(156,96,356,108,(60,60,58)); [p.r(x,130,x+34,190,(70,78,84),20) for x in(24,84,390,450)]; p.snowcap(0,9); p.done(1)
# 2: a small gas station shop, wide windows, a bright band on top
p=P((214,208,196),3,15); p.r(0,0,W,58,(24,72,104)); p.r(0,52,W,60,(236,196,70),90); p.text(150,30,'GAS + COFFEE',30,(255,250,235)); p.shop(24,330,96,238,1.,(226,206,164)); p.door(378,100,250,34); p.r(430,100,490,238,(120,60,48)); p.r(436,108,484,232,(196,72,52),110); p.text(460,170,'ICE',18,(255,255,255)); p.snowcap(0,8); p.done(2)
# 3: a long low brick office, half its lights on
p=P((120,76,58),4,22); p.bricks((124,80,62)); [p.win(28+i*41.5,92,28,86,p.R.random()<.5) for i in range(12) if i!=6]; p.door(277,104,250,34,(38,56,50)); p.r(0,40,W,52,(176,168,152)); p.r(240,74,314,90,(176,168,152)); p.snowcap(0,20); p.done(3)
# 4: two old frame houses side by side
p=P((186,188,184),5,13); p.siding((178,184,186),0,256); p.r(250,0,W,256,(150,160,142)); [ (p.r(250,y,W,y+5,(158,168,150)),p.r(250,y+5,W,y+6,(122,130,114))) for y in range(0,256,6)]; [p.win(x,y,24,46,l) for x,y,l in((44,48,1),(112,48,0),(190,48,1),(300,44,0),(372,44,1),(456,44,0),(44,160,1),(190,160,1),(300,158,1),(456,158,1))]; p.door(114,156,252,28,(96,38,30),60); p.door(376,156,252,28,(44,60,84),60); p.r(70,140,160,150,(206,204,196)); p.r(334,138,420,148,(206,204,196)); p.r(246,0,254,256,(212,212,206)); p.snowcap(0,10); p.done(4)
# 5: two storeys of brick, a bar below, people living above
p=P((104,62,50),6,14); p.bricks((116,66,52)); [p.win(40+i*72,34,30,66,p.R.random()<.55) for i in range(7)]; p.r(0,124,W,150,(30,44,42)); p.text(140,138,'CORNER GRILL',20,(255,170,80)); p.text(400,138,'BOOKS',20,(240,230,205)); p.shop(20,196,162,246,.9,(220,150,84)); p.door(232,162,252,26,(90,36,28)); p.door(290,162,252,26,(38,50,66)); p.shop(320,494,162,246,.8); p.r(0,8,W,18,(170,160,144)); p.snowcap(0,9); p.done(5)
# 6: metal garage with three big doors
p=P((150,154,152),7,18); [p.r(x,0,x+3,256,(128,132,131)) for x in range(0,W,11)]; [(p.r(34+i*156,84,34+i*156+126,250,(216,214,206)),[p.r(34+i*156,y,34+i*156+126,y+2,(168,168,162)) for y in range(104,250,21)],p.r(44+i*156,108,34+i*156+116,122,(200,180,130),90 if i!=1 else 0)) for i in range(3)]; p.text(256,44,'AUTO REPAIR',32,(200,44,34),60); p.snowcap(0,9); p.done(6)
# 7: plain wall for the sides and backs
p=P((132,122,110),8,14); p.siding((136,126,113),0,256,9); p.snowcap(0,8); p.done(7)
S.save(HERE+'/../../site/mall/assets/tex/town.webp',quality=80,method=6,exact=True); print('town',os.path.getsize(HERE+'/../../site/mall/assets/tex/town.webp')//1024,'KB'); q=S.convert('RGB'); q.save(HERE+'/../../work/town.jpg')
