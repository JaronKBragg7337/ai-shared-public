# Pictures for the arcade: air hockey ice, pool balls, cue, two arcade cabinets, plush box. Drawn here from nothing. python r_art2.py
import os,math,random; import numpy as np; from PIL import Image,ImageDraw,ImageFilter,ImageFont
OUT=os.environ['MALL_TMP']+'/art/'; T=math.tau; F=lambda n,s:ImageFont.truetype('C:/Windows/Fonts/'+n,s)
def tri(cx,cy,r,rot=-90,n=3): return [(cx+r*math.cos(math.radians(rot)+k*T/n),cy+r*math.sin(math.radians(rot)+k*T/n)) for k in range(n)]
def ln(d,p,c,w,closed=True): p=list(p)+([p[0],p[1]] if closed else []); d.line(p,fill=c,width=w,joint='curve'); [d.ellipse((x-w/2,y-w/2,x+w/2,y+w/2),fill=c) for x,y in (p[0],p[-1])]
def beat(x0,x1,y,h): c=(x0+x1)/2; return [(x0,y),(c-h*1.5,y),(c-h*1.15,y-h*.28),(c-h*.8,y),(c-h*.5,y),(c-h*.28,y+h*.32),(c,y-h),(c+h*.30,y+h*.62),(c+h*.52,y),(c+h*.95,y),(c+h*1.3,y-h*.36),(c+h*1.7,y),(x1,y)]
def glowline(im,p,c,w,closed=False,g=26,k=.8):
    m=Image.new('L',im.size,0); ln(ImageDraw.Draw(m),p,255,w,closed); b=np.asarray(m.filter(ImageFilter.GaussianBlur(g)),np.float32)/255*k*2.2; b=np.clip(b,0,k)[...,None]; a=np.asarray(im,np.float32); a=a*(1-b)+np.array(c)*b; s=np.asarray(m,np.float32)[...,None]/255; hot=np.array(c)*.45+255*.55; a=a*(1-s)+hot*s; return Image.fromarray(np.clip(a,0,255).astype(np.uint8))
# 1. air hockey playing surface, 1.06 x 2.24 m, tiny air holes every inch
w,h=1696,3584; px=w/1.06; im=Image.new('RGB',(w,h),(238,243,240)); d=ImageDraw.Draw(im); O,Te,N,G=(232,92,40),(28,142,140),(24,42,66),(240,178,60); C=(w/2,h/2)
for y0,c in ((h,O),(0,Te)):   # goal creases and side tints
    for r,a in ((.36,.16),): e=r*px; m=Image.new('L',im.size,0); ImageDraw.Draw(m).ellipse((C[0]-e,y0-e,C[0]+e,y0+e),fill=int(255*a*2)); im.paste(Image.new('RGB',im.size,c),(0,0),m)
    d=ImageDraw.Draw(im); e=.36*px; d.ellipse((C[0]-e,y0-e,C[0]+e,y0+e),outline=c,width=26)
for s,c in ((1,O),(-1,Te)):
    y=C[1]+s*.60*px; d.line((0,y,w,y),fill=c,width=30)
    for sx in (-1,1): x=C[0]+sx*.27*px; yy=C[1]+s*.40*px; ln(d,tri(x,yy,.085*px,-90 if s>0 else 90),c,22)
d.line((0,C[1],w,C[1]),fill=N,width=34); e=.235*px; d.ellipse((C[0]-e,C[1]-e,C[0]+e,C[1]+e),fill=N); d.ellipse((C[0]-e*.90,C[1]-e*.90,C[0]+e*.90,C[1]+e*.90),outline=G,width=16)
im=glowline(im,beat(C[0]-e*.80,C[0]+e*.80,C[1]+20,e*.42),(255,150,60),26,g=20); d=ImageDraw.Draw(im); st=.0254*px*1.5
nx,ny=int(w/st),int(h/st)
for i in range(nx):
    for j in range(ny): x,y=(i+.5)*w/nx,(j+.5)*h/ny; q=im.getpixel((int(x),int(y))); d.ellipse((x-5.5,y-5.5,x+5.5,y+5.5),fill=tuple(int(v*.52) for v in q))
im.resize((1024,2164),Image.LANCZOS).save(OUT+'hockey.png')
# 2. pool balls: 16 little maps, 4 x 4
col=[(248,243,228),(242,182,24),(28,66,158),(206,40,34),(84,44,130),(236,108,28),(22,112,72),(128,28,36),(20,20,24)]; cw,ch=512,256; im=Image.new('RGB',(cw*4,ch*4)); f=F('seguibl.ttf',58)
for b in range(16):
    c=Image.new('RGB',(cw,ch),col[0]); d=ImageDraw.Draw(c)
    if 1<=b<=8: c.paste(col[b],(0,0,cw,ch))
    if b>8: d.rectangle((0,ch*.5-ch*.17,cw,ch*.5+ch*.17),fill=col[b-8])
    for u in (.25,.75):
        x,y=cw*u,ch/2
        if b: d.ellipse((x-38,y-38,x+38,y+38),fill=(250,246,234)); d.text((x,y-1),str(b),font=f if b<10 else F('seguibl.ttf',48),fill=(24,24,28),anchor='mm')
        else: d.polygon(tri(x,y,15),fill=(206,60,40))
    im.paste(c,(b%4*cw,b//4*ch))
im.save(OUT+'balls.png')
# 3. cue: u round, v along (0 = butt end)
w,h=512,2048; im=Image.new('RGB',(w,h),(222,184,128)); d=ImageDraw.Draw(im); r=np.random.default_rng(1)
for y0,y1,c in ((0,40,(28,26,28)),(40,520,(58,32,22)),(520,560,(236,226,200)),(560,980,(30,46,60)),(980,1010,(236,226,200)),(1990,2010,(200,160,90)),(2010,2048,(28,26,28))): d.rectangle((0,y0,w,y1),fill=c)
for y in range(562,980,7): d.line((0,y,w,y),fill=(196,186,160),width=2)
for k in range(5):
    x=(k-.5)*w/4*1.0+w/8
    for a,c in ((60,(58,32,22)),(44,(226,96,44)),(34,(58,32,22))): d.polygon([(x-a,1010),(x+a,1010),(x,1010+a*13.5)],fill=c)
    y=290; ln(d,tri(x,y,44),(226,176,84),9)
im.resize((256,1024),Image.LANCZOS).save(OUT+'cue.png')
# 4. arcade cabinets
def noise_(w,h,n,seed): r=np.random.default_rng(seed); return np.asarray(Image.fromarray((r.random((max(2,h//n),max(2,w//n)))*255).astype(np.uint8)).resize((w,h),Image.BICUBIC),np.float32)/255
def cab(n,bg,bg2,c1,c2,c3,ink):
    W,H=1024,2120; t=np.linspace(0,1,H)[:,None,None]; im=Image.fromarray(np.broadcast_to(np.array(bg)*(1-t)+np.array(bg2)*t,(H,W,3)).astype(np.uint8).copy()); d=ImageDraw.Draw(im); cx,cy=W*.56,H*.62
    for i,c in enumerate((c1,c2,c3,bg2,c1,c2,c3)): d.polygon(tri(cx,cy,980-i*118),fill=c)
    d.polygon(tri(cx,cy,980-7*118),fill=ink)
    for i,c in enumerate((c1,c2,c3)): d.polygon([(cx-60+i*0,0),(W,0),(W,0)],fill=c)
    y=cy+30; im=glowline(im,beat(0,W,y,150),c3 if sum(c3)>420 else (255,225,170),22,g=30,k=.9); d=ImageDraw.Draw(im); random.seed(3)
    for _ in range(70): x,yy=random.random()*W,random.random()*H*.33; s=random.choice((5,7,10)); d.polygon(tri(x,yy,s,random.random()*120),fill=random.choice((c1,c2,c3)))
    im.save(OUT+n+'_side.png')
    w,h=1400,480; t=np.linspace(0,1,h)[:,None,None]; im=Image.fromarray(np.broadcast_to(np.array(c1)*.95*(1-t)+np.array(c2)*t,(h,w,3)).astype(np.uint8).copy()); d=ImageDraw.Draw(im)
    for i in range(24): a=i/24*T; b=a+T/48; d.polygon([(w/2,h*1.05),(w/2+1500*math.cos(a),h*1.05+1500*math.sin(a)),(w/2+1500*math.cos(b),h*1.05+1500*math.sin(b))],fill=tuple(int(q*.9+c*.1+8) for q,c in zip(c2,(255,)*3)))
    f=F('BAUHS93.TTF',236)
    for o,c in ((16,ink),(0,(255,246,222))): d.text((w/2+o*.5,h*.44+o),'HEARTBEAT',font=f,fill=c,anchor='mm',stroke_width=14 if o else 10,stroke_fill=ink)
    im2=glowline(im,beat(60,w-60,h*.83,58),(255,240,190),12,g=12); im2.save(OUT+n+'_marq.png')
    w,h=1024,400; im=Image.new('RGB',(w,h),ink); d=ImageDraw.Draw(im); [d.polygon(tri(w*.72,h*.60,620-i*90),fill=c) for i,c in enumerate((tuple(int(a*.55+b*.45) for a,b in zip(ink,c1)),ink,tuple(int(a*.55+b*.45) for a,b in zip(ink,c2)),ink,tuple(int(a*.55+b*.45) for a,b in zip(ink,c3)),ink))]; [d.ellipse((w*.215-r,h*.55-r,w*.215+r,h*.55+r),outline=c,width=8) for r,c in ((130,c1),(108,c2))]; im.save(OUT+n+'_deck.png')
    w,h=960,720; y,x=np.mgrid[0:h,0:w]; r=np.hypot((x/w-.5)*1.1,(y/h-.5)*1.2); a=np.array((70,190,215))*np.exp(-(r/.42)**2)[...,None]+np.array((10,34,66))*1.1; a*=(.93+.07*np.sin(y/h*T*120))[...,None]; Image.fromarray(np.clip(a,0,255).astype(np.uint8)).save(OUT+n+'_scr.png')
cab('arcA',(250,236,204),(244,214,160),(228,84,40),(240,164,48),(30,140,138),(26,40,62))
cab('arcB',(28,30,66),(16,20,44),(232,72,122),(120,84,214),(86,214,190),(14,16,36))
