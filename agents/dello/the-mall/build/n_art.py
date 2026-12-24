# Label pictures for the nine new shelf things (n_items.py). Everything is drawn here from nothing: our own made-up names only.   python n_art.py
import os,math,random; import numpy as np; from PIL import Image,ImageDraw,ImageFont,ImageFilter
H_=os.path.dirname(os.path.abspath(__file__)); OUT=(os.environ.get('MALL_TMP') or H_+'/tmp')+'/art/'; os.makedirs(OUT,exist_ok=True); FD=H_+'/../site/mall/fonts/'
TEAL,DTEAL,CREAM,ORANGE,CHAR,INK=(24,92,102),(15,58,66),(243,234,214),(203,92,30),(40,40,43),(22,24,27); GREEN,BRASS,OAK=(26,62,45),(196,154,78),(196,150,96)
def F(px,wide=False): return ImageFont.truetype(FD+('barlow.woff2' if wide else 'barlow-condensed.woff2'),int(px))
def text(d,xy,s,px,fill,wide=False,anchor='mm',track=0):
    """track: extra space between letters, as a share of the letter height"""
    f=F(px,wide)
    if not track: d.text(xy,s,font=f,fill=fill,anchor=anchor); return
    w=[f.getlength(c)+track*px for c in s]; W=sum(w)-track*px; x=xy[0]-(W/2 if anchor[0]=='m' else W if anchor[0]=='r' else 0)
    for c,a in zip(s,w): d.text((x,xy[1]),c,font=f,fill=fill,anchor='l'+anchor[1]); x+=a
def beat(x0,x1,y,h,c=None):
    """our mark: one heartbeat on a flat line"""
    c=(x0+x1)/2 if c is None else c; return [(x0,y),(c-h*1.5,y),(c-h*1.15,y-h*.26),(c-h*.8,y),(c-h*.5,y),(c-h*.28,y+h*.32),(c,y-h),(c+h*.30,y+h*.62),(c+h*.52,y),(c+h*.95,y),(c+h*1.3,y-h*.34),(c+h*1.7,y),(x1,y)]
def line(d,p,c,w): d.line(p,fill=c,width=int(w),joint='curve'); [d.ellipse((x-w/2,y-w/2,x+w/2,y+w/2),fill=c) for x,y in p]
def grain(im,seed,k=.03,g=5):
    r=np.random.default_rng(seed); a=np.asarray(im.convert('RGB'),np.float32); n=np.asarray(Image.fromarray((r.random((im.height//24+2,im.width//24+2))*255).astype(np.uint8)).resize(im.size,Image.BICUBIC),np.float32)/255; return Image.fromarray(np.clip(a*(1-k+2*k*n[...,None])+(r.random((im.height,im.width))[...,None]-.5)*g,0,255).astype(np.uint8))
def out(im,n): im.save(OUT+n+'.png'); print(n,im.size)
def rot_text(im,xy,s,px,fill,ang,**k):
    t=Image.new('L',(int(px*len(s)*.9)+80,int(px*1.6)),0); text(ImageDraw.Draw(t),(t.width/2,t.height/2),s,px,255,**k); t=t.rotate(ang,expand=True,resample=Image.BICUBIC); im.paste(Image.new('RGB',t.size,fill),(int(xy[0]-t.width/2),int(xy[1]-t.height/2)),t)

def bottle():
    # wrap: 232 mm round, 200 mm high, front in the middle. The printed colour's top edge is the heartbeat itself.
    W,H=2320,2000; im=Image.new('RGB',(W,H),(226,230,224)); d=ImageDraw.Draw(im); y=1190; f=beat(-W/2,W*1.5,y,270,W/2)
    d.polygon(f+[(W*1.5,H),(-W/2,H)],fill=TEAL); d.rectangle((0,H-310,W,H),fill=DTEAL); line(d,[(x,yy-46) for x,yy in f],ORANGE,15)
    text(d,(W/2,y+320),'SPOKES',268,CREAM,track=.04); text(d,(W/2,H-250),'BIKE SHOP AT THE MALL',62,CREAM,track=.12)
    # the clear strip at the back with its marks
    for q in (0,W): d.rounded_rectangle((q-170,y+70,q+170,H+60),radius=60,fill=(214,221,215))
    for i,ml in enumerate((100,200,300,400)): yy=H-190-i*150; d.rectangle((0,yy-4,110,yy+4),fill=DTEAL); d.rectangle((0,yy-79,60,yy-73),fill=DTEAL); text(d,(W-16,yy),str(ml)+' ml',58,DTEAL,anchor='rm')
    text(d,(W*.27,H-120),'620 ml  /  21 oz',62,CREAM,track=.05); text(d,(W*.73,H-120),'squeeze. ride. refill.',62,CREAM,track=.04); out(grain(im,1,.004,2),'n_bottle')
def dial():
    N=768; im=Image.new('RGB',(N,N),(247,243,232)); d=ImageDraw.Draw(im); c=N/2; P=lambda a,r:(c+r*math.cos(a),c+r*math.sin(a)); A=lambda v:math.radians(135+270*v/160)
    d.ellipse((6,6,N-6,N-6),outline=(30,32,34),width=10); d.arc((92,92,N-92,N-92),135+270*80/160,135+270*120/160,fill=(38,120,124),width=30)
    for v in range(0,161,5): b=v%20==0; line(d,[P(A(v),c-26),P(A(v),c-(92 if b else 66 if v%10==0 else 52))],INK,9 if b else 5)
    for v in range(0,161,20): x,y=P(A(v),c-134); text(d,(x,y),str(v),68,INK)
    text(d,(c,c+104),'PSI',74,INK,track=.08); line(d,beat(c-130,c+130,c+214,46),(203,60,34),8); text(d,(c,c+290),'SPOKES',46,DTEAL,track=.14)
    a=A(3); q=[P(a,c-70),P(a+1.35,26),P(a+math.pi,80),P(a-1.35,26)]; d.polygon(q,fill=(200,52,28)); d.ellipse((c-34,c-34,c+34,c+34),fill=(34,36,38)); d.ellipse((c-12,c-12,c+12,c+12),fill=(170,172,174)); out(im,'n_dial')
def lock():
    # wrap for the crossbar: 176 mm long, front face 40 mm high
    W,H=2112,480; im=Image.new('RGB',(W,H),(31,33,35)); d=ImageDraw.Draw(im); d.rectangle((0,H-64,W,H-44),fill=TEAL); d.rectangle((0,44,W,64),fill=TEAL)
    text(d,(W*.285,H*.5+4),'SPOKES',178,CREAM,track=.06); line(d,beat(W*.60,W*.845,H*.56,92),ORANGE,14); out(grain(im,3,.03,5),'n_lock')
def helmet():
    # u: right round the head, front in the middle. v: straight up, 0.27 m. Pale shell, dark jaw, one burnt-orange sweep that starts on the chin and climbs to the back
    W,H=4096,1536; im=Image.new('RGB',(W,H),(238,232,218)); d=ImageDraw.Draw(im); X=lambda u:W/2+u*W/2; Y=lambda v:H*(1-v); U=np.linspace(-1,1,321)
    def band(top,bot,c): d.polygon([(X(u),Y(top(abs(u)))) for u in U]+[(X(u),Y(bot(abs(u)))) for u in U[::-1]],fill=c)
    st=lambda a,b,x:(lambda t:t*t*(3-2*t))(min(1,max(0,(x-a)/(b-a)))); lo=lambda u:.235+.31*st(.20,1.0,u); hi=lambda u:.335+.50*st(.16,1.0,u)
    band(lo,lambda u:-.01,CHAR); band(hi,lo,ORANGE); band(lambda u:lo(u)+.012,lambda u:lo(u)-.012,(238,232,218)); band(lambda u:hi(u)+.050,lambda u:hi(u)+.028,CHAR)
    for sd in (-1,1):
        rot_text(im,(X(sd*.635),Y((hi(.635)+lo(.635))/2+.004)),'22',290,(238,232,218),sd*13); rot_text(im,(X(sd*.335),Y(.135)),'LAST LIGHT',150,(238,232,218),sd*3,track=.08)
    line(d,beat(X(-.115),X(.115),Y(.835),96),ORANGE,17); out(grain(im,4,.01,2),'n_helmet')
def visor():
    W,H=1536,512; t=np.linspace(0,1,H)[:,None,None]; a=np.array((30,24,26))*(1-t)+np.array((16,17,22))*t; im=Image.fromarray(np.broadcast_to(a,(H,W,3)).astype(np.uint8).copy()); d=ImageDraw.Draw(im); d.rectangle((0,0,W,150),fill=ORANGE); d.rectangle((0,150,W,166),fill=CREAM); text(d,(W/2,82),'LAST LIGHT',124,CREAM,track=.12); out(im,'n_visor')
def sunset(d,cx,cy,r,c,bg,n=5):
    """the Last Light mark: a sun going down behind stripes"""
    d.pieslice((cx-r,cy-r,cx+r,cy+r),180,360,fill=c)
    for i in range(n): y=cy-r*.62+i*r*.62/n*1.0; h=r*(.035+.022*i); d.rectangle((cx-r-2,y,cx+r+2,y+h),fill=bg)
def oil(back=False):
    # jug label, 150 x 128 mm
    W,H=1500,1280; im=Image.new('RGB',(W,H),(236,226,204)); d=ImageDraw.Draw(im)
    if not back:
        d.rectangle((0,0,W,H*.60),fill=INK); sunset(d,W/2,H*.60,392,(238,132,48),INK,6); d.rectangle((0,H*.60,W,H*.60+16),fill=ORANGE)
        text(d,(W/2,140),'LAST LIGHT',236,CREAM,track=.05); text(d,(W/2,292),'GARAGE',78,(238,132,48),track=.55); text(d,(80,H*.745),'5W-30',250,INK,anchor='lm',track=.01); text(d,(80,H*.905),'MOTOR OIL',118,ORANGE,anchor='lm',track=.05)
        line(d,beat(W*.60,W-80,H*.755,92),ORANGE,14); text(d,(W-80,H*.905),'1 GALLON',88,INK,anchor='rm',track=.06)
    else:
        d.rectangle((0,0,W,190),fill=INK); text(d,(W/2,98),'HOW TO CHANGE YOUR OIL',118,CREAM,track=.04); 
        for i,s in enumerate(('1. Warm the engine, then shut it off.','2. Drain the old oil into a pan.','3. New filter. A little oil on its rubber ring.','4. Pour. Wait a minute. Check the stick.','5. Take the old oil to be recycled.')): text(d,(80,300+i*128),s,70,INK,wide=True,anchor='lm')
        d.rectangle((80,H-300,W-80,H-292),fill=ORANGE); sunset(d,250,H-70,170,ORANGE,(236,226,204),5); text(d,(W-80,H-190),'LAST LIGHT GARAGE',92,ORANGE,anchor='rm',track=.04); text(d,(W-80,H-96),'one last lap before dark',72,INK,anchor='rm',wide=True)
    out(grain(im,6+back,.02,4),'n_oil_back' if back else 'n_oil')
def leaf(d,cx,cy,s,c,vein,rot=0):
    """a white oak leaf: round lobes, no points"""
    P=[]; R=math.radians(rot); 
    prof=[(0,.02),(.06,.05),(.13,.16),(.19,.22),(.25,.17),(.30,.12),(.36,.24),(.43,.34),(.50,.27),(.54,.17),(.61,.29),(.68,.38),(.75,.30),(.79,.19),(.86,.24),(.93,.20),(.98,.09),(1,0)]
    pts=[]; n=len(prof)
    def cat(a,b,c_,d_,t): return .5*((2*b)+(c_-a)*t+(2*a-5*b+4*c_-d_)*t*t+(3*b-a-3*c_+d_)*t**3)
    for i in range(n-1):
        q=[prof[max(0,min(n-1,i+k))] for k in (-1,0,1,2)]
        for t in np.linspace(0,1,6)[:-1]: pts.append((cat(*[a[0] for a in q],t),cat(*[a[1] for a in q],t)))
    pts.append((1,0)); T=lambda u,v:(cx+s*((u-.5)*math.sin(R)+v*math.cos(R)),cy-s*((u-.5)*math.cos(R)-v*math.sin(R)))
    d.polygon([T(u,v) for u,v in pts]+[T(u,-v) for u,v in pts[::-1]],fill=c); line(d,[T(-.16,0),T(.93,0)],vein,s*.018)
    for u,v,e in ((.12,.17,.10),(.32,.28,.13),(.56,.31,.14),(.78,.18,.10)): [line(d,[T(u,0),T(u+e,k*v)],vein,s*.011) for k in (-1,1)]
def woodoil():
    # wrap for the tin: 314 mm round, 108 mm high, front in the middle
    W,H=3140,1080; im=Image.new('RGB',(W,H),GREEN); d=ImageDraw.Draw(im); br=BRASS
    for y,w in ((34,12),(60,5),(H-60,5),(H-34,12)): d.rectangle((0,y-w/2,W,y+w/2),fill=br)
    cx=W/2; d.ellipse((cx-390,H/2-390,cx+390,H/2+390),fill=br); d.ellipse((cx-376,H/2-376,cx+376,H/2+376),fill=(240,229,203)); d.ellipse((cx-352,H/2-352,cx+352,H/2+352),outline=GREEN,width=6)
    leaf(d,cx,H/2-152,300,(58,98,58),(226,214,180),0); text(d,(cx,H/2+66),'OAK OIL',188,GREEN,track=.03); text(d,(cx,H/2+190),'RUBBED IN BY HAND',58,(122,82,40),track=.08); line(d,beat(cx-130,cx+130,H/2+262,36),(170,92,40),7)
    for sx in (-1,1):   # either side: the tree on the left, the chair on the right
        x=cx+sx*640; text(d,(x,H*.80),'FROM THE' if sx<0 else 'ROAD',124,br,track=.06); 
    x=cx-640; d.rectangle((x-20,H*.40,x+20,H*.66),fill=br); [d.ellipse((x+a-r,H*b-r,x+a+r,H*b+r),fill=br) for a,b,r in ((0,.24,125),(-105,.34,98),(105,.34,98),(0,.37,110),(-60,.22,80),(62,.22,80))]
    x=cx+640; q=lambda a,b,c,e:d.rounded_rectangle((x+a,H*b,x+c,H*e),radius=9,fill=br); q(-118,.16,-92,.67); q(92,.16,118,.67); [q(-104,v,104,v+.032) for v in (.19,.255,.32)]; q(-134,.43,134,.475); [q(a,.46,a+26,.67) for a in (-60,34)]; q(-104,.575,104,.592)
    bx=60; w=W*.215; text(d,(bx,190),'HOW TO USE',98,br,anchor='lm',track=.04)
    for i,s in enumerate(('Sand it smooth.','Wipe on a thin coat.','Wait ten minutes.','Rub off what is left.','Hang rags flat to dry.')): text(d,(bx,310+i*102),s,64,CREAM,wide=True,anchor='lm')
    text(d,(bx,880),'750 ml',104,br,anchor='lm',track=.03)
    text(d,(W-60,190),'WHAT IT IS',98,br,anchor='rm',track=.04)
    for i,s in enumerate(('Plant oil and beeswax','for the oak that came','down the road from','the woods to your','kitchen table.')): text(d,(W-60,310+i*102),s,64,CREAM,wide=True,anchor='rm')
    text(d,(W-60,880),'HEARTBEAT',92,br,anchor='rm',track=.08); out(scuff(grain(im,9,.025,4),(170,168,160),5,30),'n_woodoil')
def pump():
    # wrap for the barrel: 100 mm round, 170 mm high, front in the middle; the words climb the barrel
    W,H=1000,1700; im=Image.new('RGB',(W,H),(26,104,114)); d=ImageDraw.Draw(im); d.rectangle((0,70,W,88),fill=ORANGE); d.rectangle((0,H-88,W,H-70),fill=ORANGE)
    t=Image.new('L',(1560,300),0); q=ImageDraw.Draw(t); text(q,(830,150),'SPOKES',226,255,track=.07); line(q,beat(1200,1500,166,74),255,12); t=t.rotate(90,expand=True); im.paste(Image.new('RGB',t.size,CREAM),(W//2-150,112),t); out(grain(im,12,.02,3),'n_pump')
def tag():
    W,H=480,760
    for n,bk in (('n_tag',0),('n_tag_b',1)):
        im=Image.new('RGB',(W,H),(238,226,200)); d=ImageDraw.Draw(im); d.rectangle((26,150,W-26,H-26),outline=TEAL,width=7); d.ellipse((W/2-34,46,W/2+34,114),fill=(206,150,90))
        if not bk: d.rectangle((26,150,W-26,330),fill=TEAL); text(d,(W/2,242),'U-LOCK',142,CREAM,track=.04); text(d,(W/2,410),'14 mm',128,INK); text(d,(W/2,500),'hardened steel',56,INK,wide=True); line(d,beat(90,W-90,626,66),ORANGE,10)
        else: text(d,(W/2,240),'Lock the frame',58,INK,wide=True); text(d,(W/2,310),'and one wheel',58,INK,wide=True); text(d,(W/2,380),'to something',58,INK,wide=True); text(d,(W/2,450),'that stays put.',58,INK,wide=True); text(d,(W/2,630),'SPOKES',110,TEAL,track=.06)
        out(grain(im,21+bk,.03,6),n)
def saddle():
    """seen from above, 0.34 m square, nose at the bottom. colour, and a height picture for the grain and the stitches"""
    N=2048; px=N/.34; r=np.random.default_rng(3); g=np.zeros((N,N),np.float32)
    for sc,a in ((7,.55),(13,.6),(30,.35)): n=np.asarray(Image.fromarray((r.random((N//sc,N//sc))*255).astype(np.uint8)).resize((N,N),Image.BICUBIC),np.float32)/255; g+=a*np.abs(n-.5)*2
    g=(g-g.min())/(g.max()-g.min()); low=np.asarray(Image.fromarray((r.random((14,14))*255).astype(np.uint8)).resize((N,N),Image.BICUBIC),np.float32)/255
    h=Image.fromarray(np.clip(150+70*g,0,255).astype(np.uint8)); d=ImageDraw.Draw(h); c=np.stack([np.clip(k*(.86+.20*low+.10*g),0,255) for k in (150,84,40)],-1); im=Image.fromarray(c.astype(np.uint8)); e=ImageDraw.Draw(im)
    from n_shape import saddle_edge
    P=[(N/2+x*px,N/2-y*px) for x,y in saddle_edge(-.0085) if y>-.104]; k=next(i for i in range(len(P)) if math.dist(P[i-1],P[i])>.02*px); P=P[k:]+P[:k]
    line(d,P,96,9)
    seg=[]; 
    for a,b in zip(P,P[1:]): n=max(1,int(math.dist(a,b)/2)); seg+=[(a[0]+(b[0]-a[0])*i/n,a[1]+(b[1]-a[1])*i/n) for i in range(n)]
    st=int(.0052*px/2); i=0
    while i+st<len(seg): a,b=seg[i],seg[min(len(seg)-1,i+int(st*.68))]; line(d,[a,b],250,9); line(e,[a,b],(232,205,160),8); i+=st
    # a heartbeat pressed into the back of the seat
    B=beat(N/2-.040*px,N/2+.040*px,N/2-.092*px,.0125*px); line(d,B,60,11); line(e,B,(84,44,20),9); h=h.filter(ImageFilter.GaussianBlur(1.6)); out(im,'n_saddle'); out(h.convert('RGB'),'n_saddle_h')
def scuff(im,c,seed,band,n=260,size=9):
    """bare metal showing along the top and bottom edges, where a label gets knocked"""
    r=random.Random(seed); d=ImageDraw.Draw(im)
    for _ in range(n): x=r.random()*im.width; e=r.random()**2.6*band; y=e if r.random()<.5 else im.height-e; a=r.uniform(.4,1)*size*(1-.6*e/band); d.polygon([(x+a*r.uniform(.5,1.6)*math.cos(t),y+a*r.uniform(.3,.8)*math.sin(t)) for t in (0,1.2,2.4,3.6,5)],fill=c)
    return im
def lever():
    W,H=512,1024; im=Image.new('L',(W,H),244); d=ImageDraw.Draw(im); d.text((W/2,H*.70),'FROM THE',font=F(76),fill=70,anchor='mm'); d.text((W/2,H*.70+88),'ROAD',font=F(120),fill=70,anchor='mm'); line(d,beat(112,W-112,H*.335,52),70,10); out(im.filter(ImageFilter.GaussianBlur(1.2)).convert('RGB'),'n_lever')
def glove():
    # laid on the back of the hand from above: x -60..80 mm, y -120..150 mm, 10 px a millimetre. fingers up
    W,H=1400,2700; im=Image.new('RGB',(W,H),(38,38,42)); d=ImageDraw.Draw(im); P=lambda x,y:(600+x*10,1500-y*10)
    d.polygon([P(*q) for q in ((-40,48),(-26,57),(-8,62),(10,63),(29,58),(41,46),(35,14),(27,-24),(23,-50),(-23,-50),(-27,-22),(-36,18))],fill=ORANGE); d.polygon([P(*q) for q in ((-28.5,-13),(-34,14),(-36,23),(37,23),(33,8),(28.5,-13))],fill=(38,38,42)); 
    x0,x1=P(-33,5)[0],P(33,5)[0]; line(d,beat(x0,x1,P(0,4)[1],128),CREAM,24)
    for a,b in (((-40,48),(-36,18)),((41,46),(35,14)),((-27,-22),(-23,-50)),((27,-24),(23,-50))): line(d,[P(*a),P(*b)],CREAM,9)
    d.rectangle((*P(-60,-97.5),*P(80,-102.5)),fill=ORANGE); out(grain(im,31,.05,3),'n_glove')
if __name__=='__main__': bottle(); dial(); lock(); helmet(); visor(); oil(); oil(True); woodoil(); lever(); pump(); tag(); saddle(); glove()
