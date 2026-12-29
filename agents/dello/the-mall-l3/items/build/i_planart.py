import sys
from PIL import Image,ImageDraw
import numpy as np
U='C:/Users/lilli/AI-Shared/agents/dello/the-mall-next/site/mall/assets/up/'; L='C:/Users/lilli/AI-Shared/agents/dello/the-mall-l3/items/looks/'
W,H,S=1700,500,46; y,x=np.mgrid[0:H,0:W]; bg=np.zeros((H,W,3),np.float32); bg[:]=(18,58,98); bg*=(1-.18*((x/W-.5)**2+(y/H-.5)**2)*2)[...,None]
g=((x%23==0)|(y%23==0)); bg[g]+=(7,12,16); g=((x%115==0)|(y%115==0)); bg[g]+=(12,18,24); out=Image.fromarray(np.clip(bg,0,255).astype('uint8')); d=ImageDraw.Draw(out); base=446; LN=(150,190,216)
def lines(who,flip=0):
    a=Image.open(L+'plan_%s.png'%who).convert('RGBA'); a=a.rotate(180) if flip else a; n=np.asarray(a,np.float32)/255; al=n[...,3:]; n=n[...,:3]*al; e=np.zeros(n.shape[:2],np.float32)
    for dy,dx in((0,1),(1,0),(1,1),(1,-1)): e=np.maximum(e,np.abs(n-np.roll(n,(dy,dx),(0,1))).max(2))
    e=np.clip((e-.10)*3.2,0,1)*.80; o=np.abs(al[...,0]-np.roll(al[...,0],1,0))+np.abs(al[...,0]-np.roll(al[...,0],1,1)); e=np.maximum(e,np.clip(o,0,1)); k=S/120; m=Image.fromarray((np.clip(e+al[...,0]*.10,0,1)*255).astype('uint8')); return m.resize((int(m.width*k),int(m.height*k)),Image.LANCZOS)
def put(m,x,y): out.paste(Image.new('RGB',m.size,(214,234,248)),(x,y),m.point(lambda v:min(255,int(v*1.35))))
def dim(a,b,y):
    d.line([(a,y),(b,y)],fill=LN,width=1)
    for q,s in((a,1),(b,-1)): d.line([(q,y-6),(q,y+6)],fill=LN,width=1); d.polygon([(q,y),(q+s*9,y-3),(q+s*9,y+3)],fill=LN)
r,t,f=lines('rex'),lines('trike'),lines('flyer',1); X=(34,742,1184); put(r,X[0],base-r.height+9); put(t,X[1],base-t.height+9); put(f,X[2],base-f.height+9); d.line([(26,base),(1190,base)],fill=LN,width=2)
for m,a in((r,X[0]),(t,X[1]),(f,X[2])): dim(a+9,a+m.width-9,base+22)
h=1.75*S; x=702; c=(255,196,110); d.ellipse([x-4.5,base-h,x+4.5,base-h+10],fill=c); d.rounded_rectangle([x-7.5,base-h+12,x+7.5,base-h*.45],4,fill=c); d.rectangle([x-7,base-h*.47,x-1.5,base],fill=c); d.rectangle([x+1.5,base-h*.47,x+7,base],fill=c)
d.rectangle([8,8,W-9,H-9],outline=(120,166,198),width=2); out.save(U+'robotplan.webp',quality=88,method=6); print(r.size,t.size,f.size,[round(q/W,3) for q in X]); out.save(L+'plan.jpg',quality=88)
