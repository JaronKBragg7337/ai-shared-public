# draws the cartons, crates and wrapped pallets of the warehouse: one picture, eight cells
import numpy as np,sys
from PIL import Image,ImageDraw,ImageFont,ImageFilter
R=np.random.default_rng(4); S=512; W=Image.new('RGB',(S*4,S*2)); FT=sys.argv[2] if len(sys.argv)>2 else None
def noise(n,oct=5):
    a=np.zeros((n,n))
    for o in range(oct):
        k=2**(o+2); g=Image.fromarray((R.random((k,k))*255).astype('u1')).resize((n,n),3); a+=np.asarray(g)/255/2**o
    a-=a.min(); return a/a.max()
def kraft(c=(176,132,88),g=.10):
    n=noise(S); f=np.asarray(Image.fromarray((R.random((S,S//24))*255).astype('u1')).resize((S,S),2))/255; b=np.array(c)[None,None]*(1-g/2+g*n[...,None])*(.97+.05*f[...,None]); return Image.fromarray(b.clip(0,255).astype('u1'))
def edge(im,k=.35,w=26):
    a=np.asarray(im).astype(float); d=np.minimum(np.minimum.outer(np.arange(S),np.arange(S)),np.minimum.outer(np.arange(S)[::-1],np.arange(S)[::-1])); d=np.minimum(d,np.minimum(np.add.outer(np.arange(S),np.zeros(S)),np.add.outer(np.zeros(S),np.arange(S)))); d=np.minimum(d,S-1-np.maximum.outer(np.arange(S),np.arange(S))); m=1-k*np.exp(-d/w); return Image.fromarray((a*m[...,None]).clip(0,255).astype('u1'))
font=lambda n:ImageFont.truetype('C:/Windows/Fonts/arialbd.ttf',n)
def arrows(d,x,y,c):
    for o in(0,46): d.polygon([(x+o,y+26),(x+o+17,y),(x+o+34,y+26),(x+o+23,y+26),(x+o+23,y+60),(x+o+11,y+60),(x+o+11,y+26)],fill=c)
    d.line((x-4,y+68,x+86,y+68),fill=c,width=6)
def label(d,x,y,w=120,h=86):
    d.rectangle((x,y,x+w,y+h),fill=(232,230,222)); q=x+8
    while q<x+w-10: b=int(R.integers(2,6)); d.rectangle((q,y+h*.5,q+b,y+h-6),fill=(30,30,32)); q+=b+int(R.integers(2,6))
    for i in range(3): d.rectangle((x+6,y+5+i*h*.14,x+6+int(R.integers(20,w-14)),y+8+i*h*.14),fill=(80,80,84))
def tape(im,box,c=(196,160,108)):
    o=Image.new('RGBA',im.size,(0,0,0,0)); ImageDraw.Draw(o).rectangle(box,fill=(*c,150)); return Image.alpha_composite(im.convert('RGBA'),o).convert('RGB')
def carton(k):
    im=kraft((172,128,84) if k==0 else (188,146,100)); im=tape(im,(0,0,S,46)) if k==0 else tape(im,(S//2-30,0,S//2+30,S)); d=ImageDraw.Draw(im); d.line((0,50,S,50),fill=(96,66,38),width=5) if k==0 else d.line((S//2,0,S//2,S),fill=(110,78,46),width=4); c=(86,58,34)
    arrows(d,390,400,c); label(d,40,330) if k==0 else label(d,340,70,130,96)
    if k==0: d.text((40,120),'HEARTBEAT',font=font(58),fill=c); d.text((40,186),'OBSERVATORY',font=font(44),fill=c)
    else: d.text((36,390),'OPEN ME',font=font(54),fill=c)
    return edge(im)
def stack():
    im=Image.new('RGB',(S,S)); d=ImageDraw.Draw(im); y=0
    for r in range(4):
        h=S//4; off=(r%2)*64; x=-off
        while x<S:
            w=int(R.choice([128,170,150])); t=R.uniform(.86,1.06); q=kraft(tuple(int(v*t) for v in(182,138,92))).crop((0,0,w,h)); a=np.asarray(q).astype(float); yy=np.minimum(np.arange(h),np.arange(h)[::-1])[:,None]; xx=np.minimum(np.arange(w),np.arange(w)[::-1])[None]; m=1-.62*np.exp(-np.minimum(yy,xx)/4.5); a=a*m[...,None]; im.paste(Image.fromarray(a.clip(0,255).astype('u1')),(x,y)); d.rectangle((x+w//2-9,y+3,x+w//2+9,y+34),fill=(192,156,104))
            if R.random()<.5: label(d,x+14,y+58,58,46)
            x+=w
        y+=h
    return im
def wrap(c):
    b=stack(); a=np.asarray(b).astype(float); g=a.mean(2,keepdims=True); a=a*.35+g*np.array(c)[None,None]/255*.55; n=noise(S,3); st=np.asarray(Image.fromarray((R.random((S,40))*255).astype('u1')).resize((S,S),3).rotate(8,resample=2))/255; st=np.abs(st-.5)*2; hl=np.clip((1-st)*1.4-.72,0,1)[...,None]; a=a+hl*70*(.5+.5*n[...,None])+22; return edge(Image.fromarray(a.clip(0,255).astype('u1')),.3,20)
def crate():
    im=Image.new('RGB',(S,S)); px=np.asarray(im).astype(float)
    def plank(w,h,v=False):
        n=np.asarray(Image.fromarray((R.random((h,max(2,w//60)))*255).astype('u1')).resize((w,h),3))/255; n2=np.asarray(Image.fromarray((R.random((max(2,h//5),max(2,w//90)))*255).astype('u1')).resize((w,h),3))/255; t=R.uniform(.82,1.08); a=np.array([186,146,98])[None,None]*t*(.80+.16*n[...,None]+.16*n2[...,None]); m=np.minimum(np.arange(h),np.arange(h)[::-1])[:,None]; a=a*(1-.6*np.exp(-m/3.))[...,None]; return Image.fromarray(a.clip(0,255).astype('u1'))
    for i in range(7): im.paste(plank(S,S//7+1),(0,i*S//7))
    f=54
    for y in(0,S-f): im.paste(plank(S,f),(0,y))
    for x in(0,S-f): im.paste(plank(S,f).rotate(90,expand=True),(x,0))
    d=ImageDraw.Draw(im); diag=plank(int(S*1.3),f).rotate(45,expand=True,resample=2); m=Image.new('L',(int(S*1.3),f),255).rotate(45,expand=True,resample=2); o=Image.new('RGB',(S,S)); inner=Image.new('L',(S,S),0); q=Image.new('L',(S,S),0); q.paste(m,((S-m.width)//2,(S-m.height)//2)); ImageDraw.Draw(inner).rectangle((f,f,S-f,S-f),fill=255); o.paste(diag,((S-diag.width)//2,(S-diag.height)//2)); im.paste(o,(0,0),Image.fromarray(np.minimum(np.asarray(q),np.asarray(inner))))
    for x in(16,38):
        for y in range(20,S,70): d.ellipse((x,y,x+6,y+6),fill=(70,60,50)); d.ellipse((S-x-6,y,S-x,y+6),fill=(70,60,50))
    d.text((92,92),'FRAGILE',font=font(48),fill=(120,30,22)); return edge(im,.3,14)
def white():
    im=kraft((206,200,188),.05); d=ImageDraw.Draw(im); d.rectangle((0,0,S,70),fill=(30,66,54)); d.rectangle((0,70,S,78),fill=(196,150,76)); d.text((28,8),'THE MALL',font=font(50),fill=(240,228,204)); d.text((40,200),'EVERYTHING',font=font(56),fill=(30,66,54)); d.text((40,262),'IS FREE',font=font(56),fill=(30,66,54)); arrows(d,390,400,(30,66,54)); return edge(im)
def top():
    im=kraft((180,136,92)); im=tape(im,(0,S//2-28,S,S//2+28)); d=ImageDraw.Draw(im); d.line((0,S//2,S,S//2),fill=(110,78,46),width=4); return edge(im,.4,14)
C=[carton(0),carton(1),wrap((200,214,224)),wrap((120,150,190)),crate(),white(),stack(),top()]
for i,c in enumerate(C): W.paste(c,((i%4)*S,(i//4)*S))
W.resize((1024,512),1).save(sys.argv[1],quality=80,method=6)
