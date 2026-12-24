# Pictures for the things in the "rides" list: deck graphics, wicker, arcade art. Drawn here from nothing. python r_art.py
import os,math,random; import numpy as np; from PIL import Image,ImageDraw,ImageFilter
OUT=os.environ['MALL_TMP']+'/art/'; os.makedirs(OUT,exist_ok=True); W,H=1024,4096; T=math.tau
def bg(a,b,w=W,h=H): t=np.linspace(0,1,h)[:,None,None]; A=np.array(a)[None,None]; B=np.array(b)[None,None]; return Image.fromarray(np.broadcast_to(A+(B-A)*t,(h,w,3)).astype(np.uint8).copy())
def wear(im,seed,k=.05):
    r=np.random.default_rng(seed); a=np.asarray(im,np.float32); n=np.asarray(Image.fromarray((r.random((im.height//16,im.width//16))*255).astype(np.uint8)).resize(im.size,Image.BICUBIC),np.float32)/255; g=r.random((im.height,im.width)); return Image.fromarray(np.clip(a*(1-k+2*k*n[...,None])+(g[...,None]-.5)*8,0,255).astype(np.uint8))
def out(im,n,seed=1,size=(512,2048)): wear(im,seed).resize(size,Image.LANCZOS).save(OUT+n+'.png'); print(n)
def tri(cx,cy,r,rot=-90): return [(cx+r*math.cos(math.radians(rot+k*120)),cy+r*math.sin(math.radians(rot+k*120))) for k in range(3)]
def poly(cx,cy,r,n,rot=-90): return [(cx+r*math.cos(math.radians(rot)+k*T/n),cy+r*math.sin(math.radians(rot)+k*T/n)) for k in range(n)]
# 1 Doorway: a triangle you could walk through, light spilling out
im=bg((13,34,56),(10,78,86)); d=ImageDraw.Draw(im); random.seed(4)
for _ in range(260): x,y=random.random()*W,random.random()*H*.62; r=random.choice((3,3,4,6,9)); d.ellipse((x-r,y-r,x+r,y+r),fill=(240,226,190))
C=[(16,58,78),(20,92,100),(34,140,132),(110,184,146),(238,196,96),(244,150,58),(232,92,46)]
for i,c in enumerate(C): r=1500-i*165; d.polygon(tri(W/2,1900,r),fill=c)
d.polygon(tri(W/2,1900,360),fill=(255,244,214)); base=1900+360*.5
d.polygon([(W/2-312,base),(W/2+312,base),(W+500,H),(-500,H)],fill=(255,236,190))
for k in range(1,9): y=base+(H-base)*(k/9)**1.9; h=8+k*7; d.rectangle((0,y,W,y+h),fill=(238,176,84))
d.polygon([(0,H),(0,base+300),(230,base+2),(-400,base+2),(-400,H)],fill=(13,48,68)); d.polygon([(W,H),(W,base+300),(W-230,base+2),(W+400,base+2),(W+400,H)],fill=(13,48,68)); d.polygon([(W/2-312,base+1),(W/2+312,base+1),(W,base+300+560),(W,H),(0,H),(0,base+300+560)],fill=(255,236,190))
for k in range(1,9): y=base+(H-base)*(k/9)**1.9; h=8+k*7; e=min(W/2,312+(y-base)*(200/860)); d.rectangle((W/2-e,y,W/2+e,y+h),fill=(238,176,84))
fy=base+150; ink=(16,40,60); d.polygon([(W/2-34,fy),(W/2+34,fy),(W/2+150,fy+560),(W/2+20,fy+560)],fill=(226,166,88)); d.ellipse((W/2-44,fy-330,W/2+44,fy-242),fill=ink); d.rounded_rectangle((W/2-54,fy-232,W/2+54,fy-80),radius=40,fill=ink); d.rounded_rectangle((W/2-46,fy-120,W/2-6,fy+8),radius=16,fill=ink); d.rounded_rectangle((W/2+6,fy-120,W/2+46,fy+8),radius=16,fill=ink)
out(im,'deck_doorway',1)
# 2 Tree to chair
im=bg((244,232,206),(236,214,176)); d=ImageDraw.Draw(im); d.ellipse((60,560,964,1464),fill=(232,110,54)); [d.ellipse((60-g,560-g,964+g,1464+g),outline=(232,110,54),width=16) for g in (50,110,180)]; br=(94,58,34); lt=(150,98,56)
def chair(x,y,s,c,c2):
    q=lambda a,b,e,f,k=c:d.rounded_rectangle((x+a*s,y+b*s,x+e*s,y+f*s),radius=.018*s,fill=k)
    q(.10,0,.18,1.52); q(.72,0,.80,1.52); [q(.10,.05+i*.16,.80,.13+i*.16,c2 if i%2 else c) for i in range(4)]; q(.04,.72,.92,.84,c2); q(.04,.80,.12,1.6); q(.84,.80,.92,1.6); q(.10,1.12,.86,1.18,c)
chair(225,1130,600,br,lt)
random.seed(8); tx=W/2

for k in range(7):
    a=(k-3)/3; Q=[(tx+a*100*(1-t)+a*430*t**1.6+a*40*math.sin(t*3),3340+t*(560-abs(a)*330)) for t in np.linspace(0,1,24)]
    for i,(x,y) in enumerate(Q): r=34*(1-i/26); d.ellipse((x-r,y-r,x+r,y+r),fill=br)
d.polygon([(tx-120,3400),(tx+120,3400),(tx+84,2500),(tx-84,2500)],fill=br); [d.line((tx-80+i*32,2560+random.randint(0,90),tx-96+i*38,3360),fill=lt,width=8) for i in range(6)]
for x,y,r,c in ((tx,2500,320,(38,86,58)),(tx-230,2720,220,(52,112,70)),(tx+235,2700,230,(30,72,52)),(tx-150,2400,200,(74,140,82)),(tx+140,2390,195,(58,122,74)),(tx,2790,210,(66,130,78))): d.ellipse((x-r,y-r,x+r,y+r),fill=c)
for _ in range(120): a=random.random()*T; q=random.random()**.5*430; x,y=tx+math.cos(a)*q,2590+math.sin(a)*q*.72; r=random.randint(10,26); d.ellipse((x-r,y-r*.6,x+r,y+r*.6),fill=random.choice(((120,178,96),(94,156,84),(232,170,70))))
out(im,'deck_tree',2)
# 3 Heartbeat
im=bg((222,58,50),(170,26,52)); d=ImageDraw.Draw(im)
for j in range(0,H,64):
    for i in range(0,W+64,64): r=26*max(0,(j/H-.35))**.8*1.3; x=i+(32 if (j//64)%2 else 0); d.ellipse((x-r,j-r,x+r,j+r),fill=(128,14,44))
B=[(0,0),(.20,0),(.235,.07),(.27,0),(.33,0),(.352,-.10),(.40,.44),(.452,-.40),(.49,.06),(.52,0),(.58,0),(.625,.12),(.67,0),(.80,0),(.835,.07),(.87,0),(1,0)]
L=[(W/2+b*W*.92,a*H) for a,b in B]
for w,c,o in ((150,(96,8,36),26),(110,(255,240,214),0),(44,(250,176,60),0)): P=[(x+o,y+o) for x,y in L]; d.line(P,fill=c,width=w,joint='curve'); [d.ellipse((x-w/2,y-w/2,x+w/2,y+w/2),fill=c) for x,y in P]
out(im,'deck_heartbeat',3)
# 4 Pentagon star (the long cruiser)
im=bg((36,24,72),(118,34,92)); d=ImageDraw.Draw(im); cx,cy=W/2,1780
for k in range(40):
    if k%2: a,b=k/40*T,(k+1)/40*T; d.polygon([(cx,cy),(cx+6000*math.cos(a),cy+6000*math.sin(a)),(cx+6000*math.cos(b),cy+6000*math.sin(b))],fill=(66,34,98))
for r,c in ((520,(248,196,84)),(480,(36,24,72)),(452,(238,112,72)),(416,(36,24,72))): d.polygon(poly(cx,cy,r,5),fill=c)
P=poly(cx,cy,416,5); S=[P[(2*k)%5] for k in range(5)]
d.line(S+S[:2],fill=(248,196,84),width=44,joint='curve'); d.polygon(poly(cx,cy,159,5,90),fill=(255,240,214)); d.polygon(poly(cx,cy,104,5,90),fill=(238,112,72)); d.polygon(poly(cx,cy,52,5,90),fill=(36,24,72))
for s,y0 in ((1,2480),(-1,1080)):
    for i in range(7): y=y0+s*i*190; r=150-i*16; d.line(poly(cx,y,r,5)+poly(cx,y,r,5)[:2],fill=[(248,196,84),(238,112,72),(120,206,196)][i%3],width=20,joint='curve')
for _ in range(120): x,y=np.random.random()*W,np.random.random()*H; r=random.choice((4,5,8)); d.ellipse((x-r,y-r,x+r,y+r),fill=(255,232,190))
out(im,'deck_pentagon',4)
# wicker weave, tiles both ways
n=512; y,x=np.mgrid[0:n,0:n]/n; k=8; a=x*k; b=y*k*2; over=((np.floor(a)+np.floor(b))%2); s=np.sin(math.pi*(b%1))**.5; bend=np.where(over>0,np.sin(math.pi*(a%1)),.35*np.abs(np.cos(math.pi*(a%1)))+.1); v=(.30+.70*bend)*(.35+.65*s); f=.92+.08*np.sin(b*22+np.sin(a*3)*2); c=np.array((214,160,96)); Image.fromarray(np.clip(v[...,None]*f[...,None]*c,0,255).astype(np.uint8)).save(OUT+'wicker.png')
# tray paper: cream with little triangles, pentagons and hearts of light
im=Image.new('RGB',(2048,1396),(250,242,224)); d=ImageDraw.Draw(im); random.seed(2); cs=[(217,86,47),(72,150,140),(226,170,60)]
for j in range(9):
    for i in range(13):
        x=80+i*158+(79 if j%2 else 0); y=70+j*158; c=cs[(i+j*2)%3]
        if (i+j)%2: d.line(tri(x,y+8,44)+tri(x,y+8,44)[:2],fill=c,width=11,joint='curve')
        else: d.line(poly(x,y,38,5)+poly(x,y,38,5)[:2],fill=c,width=11,joint='curve')
im.resize((1024,698),Image.LANCZOS).save(OUT+'liner.png')
# food pictures: salmon and tuna stripes, coffee art
def fish(n,base,line,k,seed):
    random.seed(seed); im=Image.new('RGB',(1024,512),base); d=ImageDraw.Draw(im)
    for i in range(-6,k+6):
        x0=i/k*1024+random.uniform(-14,14); d.line([(x0+260*(abs(t-.5)*2)**1.5+18*math.sin(t*7+i),t*512) for t in [q/24 for q in range(25)]],fill=line,width=random.randint(9,20),joint='curve')
    a=np.asarray(im.filter(ImageFilter.GaussianBlur(3)),np.float32); r=np.random.default_rng(seed); g=np.asarray(Image.fromarray((r.random((16,64))*255).astype(np.uint8)).resize((1024,512),Image.BICUBIC),np.float32)/255; Image.fromarray(np.clip(a*(.90+.2*g[...,None]),0,255).astype(np.uint8)).resize((512,256),Image.LANCZOS).save(OUT+n+'.png')
fish('salmon',(244,116,50),(255,206,168),13,1); fish('tuna',(196,38,50),(224,92,98),9,2)
n=1024; y,x=np.mgrid[0:n,0:n]; X=(x/n*2-1); Y=-(y/n*2-1); r=np.hypot(X,Y); wob=.018*np.sin(X*17+Y*9)+.012*np.sin(Y*23-X*11)
def H(s,dy): a=X/s*1.02+wob; b=(Y-dy)/s; return (a*a+b*b-.30)**3-a*a*b**3*1.5
m=np.zeros((n,n))
for s,dy,v in ((1.12,-.04,1),(.93,-.03,0),(.76,-.03,1),(.58,-.02,0),(.42,-.01,1)): m=np.where(H(s,dy)<0,v,m)
m=np.where((np.abs(X+wob*.5)<.012+.02*np.clip(-Y,0,1))&(Y<.36)&(Y>-.66),1,m); mi=Image.fromarray((m*255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(5)); m=np.asarray(mi,np.float32)/255
br=np.stack([np.interp(r,[0,.6,1],q) for q in ((176,160,116),(108,92,58),(52,42,24))],-1); rg=np.random.default_rng(3); nn=np.asarray(Image.fromarray((rg.random((90,90))*255).astype(np.uint8)).resize((n,n),Image.BICUBIC),np.float32)/255; c=br*(.90+.2*nn[...,None]); c=c*(1-m[...,None]*.95)+np.array((252,241,220))*m[...,None]*.95; Image.fromarray(np.clip(c,0,255).astype(np.uint8)).resize((512,512),Image.LANCZOS).save(OUT+'latte.png')
