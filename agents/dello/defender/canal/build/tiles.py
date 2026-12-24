# Pictures for Canal Street: repeating surfaces (CC0 photos from Poly Haven, already on this PC) and one sheet of our own signs and small things.
import sys,os,json; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from art import *; import exhibits as ex
P_='C:/Users/lilli/Projects/'; O=H_+'/../../site/lab/the-defender-3d/a/canal/'; os.makedirs(O,exist_ok=True); TX=H_+'/../tex/'; os.makedirs(TX,exist_ok=True); MEAN={}
lin=lambda a:np.where(a<=.04045,a/12.92,((a+.055)/1.055)**2.4)
def tile(n,src,nrm=None,size=512,mean=None,sat=1.,con=1.,q=74,qn=70,flat=0):
    a=np.asarray(Image.open(P_+src).convert('RGB').resize((size,size),Image.LANCZOS),float)
    if flat: a=a-np.stack([blur(np.tile(a[...,i],(3,3)),flat)[size:2*size,size:2*size]-a[...,i].mean() for i in range(3)],-1)
    g=a.mean(2,keepdims=True); a=g+(a-g)*sat; m=a.mean((0,1)); a=m+(a-m)*con
    if mean: a=a*(mean/a.mean())
    im=pic(a); im.save(O+n+'.webp',quality=q,method=6); MEAN[n]=[round(float(v),4) for v in lin(np.asarray(im,float)/255).mean((0,1))]
    if nrm: im=Image.open(P_+nrm).convert('RGB').resize((size,size),Image.LANCZOS); im.save(O+n+'_n.webp',quality=qn,method=6)
    print(n,os.path.getsize(O+n+'.webp')//1024,os.path.getsize(O+n+'_n.webp')//1024 if nrm else '',MEAN[n])
C='cafe-sonnet/build/tex/'; R_='race-team/game/assets/src/tex/'
tile('brick',C+'red_brick_03_diff.jpg',C+'red_brick_03_nor_gl.jpg',mean=150,sat=.55,flat=60)
tile('ashlar',C+'marble_01_diff.jpg',C+'marble_01_nor_gl.jpg',mean=186,sat=.55,flat=90,q=88,qn=88)
tile('asphalt',C+'asphalt_02_diff.jpg',C+'asphalt_02_nor_gl.jpg',mean=88,sat=.6,flat=80,q=60,qn=45)
tile('walk',R_+'dirty_concrete/dirty_concrete_diff_1k.jpg',R_+'brushed_concrete/brushed_concrete_nor_gl_1k.jpg' if os.path.exists(P_+R_+'brushed_concrete/brushed_concrete_nor_gl_1k.jpg') else None,mean=158,sat=.7,con=.62,flat=70,q=80,qn=80)
tile('floor','hb-render/assets/textures/wood_floor_worn_diff_2k.jpg','hb-render/assets/textures/wood_floor_worn_nor_gl_2k.jpg',mean=104,sat=.62,flat=120,q=84,qn=80)
def wallpaper(N=384):
    a=np.full((N,N,3),(222,212,188.)); yy,xx=np.mgrid[:N,:N]; a*=(1+.022*np.where((xx//(N//16))%2==0,1,-1))[...,None]; im=pic(a); big=Image.new('RGB',(N*3,N*3)); d=ImageDraw.Draw(big); [big.paste(im,(i*N,j*N)) for i in range(3) for j in range(3)]; r=np.random.default_rng(3)
    def sprig(cx,cy,s,fl):
        st=[(cx+fl*s*math.sin(t*2.6)*.35,cy+s*(1-t*2)) for t in np.linspace(0,1,24)]; d.line(st,fill=(140,150,112),width=3)
        for i in range(3,22,3): x,y=st[i]; g=fl*(1 if i%2 else -1); d.ellipse((x+g*10-7,y-4,x+g*10+7,y+4),fill=(156,166,126))
        for k in(3,11,23):
            x,y=st[k]
            for j in range(5): g=j/5*math.tau; d.ellipse((x+7*math.cos(g)-6,y+7*math.sin(g)-6,x+7*math.cos(g)+6,y+7*math.sin(g)+6),fill=(190,150,138))
            d.ellipse((x-4,y-4,x+4,y+4),fill=(226,196,130))
    for i in range(4):
        for j in range(4): sprig(i*N+N/4,j*N+N/4,74,1); sprig(i*N-N/4,j*N-N/4,74,-1)
    im=big.crop((N,N,2*N,2*N)).filter(ImageFilter.GaussianBlur(.7)); im.save(O+'paper.webp',quality=90,method=6); MEAN['paper']=[round(float(v),4) for v in lin(np.asarray(im,float)/255).mean((0,1))]; print('paper',os.path.getsize(O+'paper.webp')//1024)
wallpaper()
# ------------------------------------------------------------------ the sheet
A={}
def board(s,w,h,bg,fg,px,kind='c',track=.06,line=None,sub=None,sp=0,wear=.10,seed=1):
    im=Image.new('RGB',(w,h),bg); d=ImageDraw.Draw(im)
    if line: d.rectangle((5,5,w-6,h-6),outline=line,width=3)
    y=h/2 if not sub else h*.40; text(d,(w/2+2,y+3),s,px,tuple(int(v*.35) for v in bg),kind,track=track); text(d,(w/2,y),s,px,fg,kind,track=track)
    if sub: text(d,(w/2,h*.82),sub,sp or px*.3,fg,'c',track=.12)
    a=np.asarray(im,float); n=noise(h,w,46,seed,4); a*=(1-wear*ss(.45,.8,n)+.05*(noise(h,w,7,seed+3)-.5))[...,None]; a*=(1-.10*np.linspace(0,1,h)**3)[:,None,None]; return pic(a)
A['harlow']=board('HARLOW COINS',1000,122,(22,46,36),(226,182,92),92,'c',.13,(190,150,70),seed=2)
A['harlow2']=board('BOUGHT      SOLD      APPRAISED',620,46,(22,46,36),(222,190,120),32,'c',.12,seed=3)
A['barber']=board('CANAL STREET BARBER',620,84,(238,230,212),(150,34,34),58,'c',.06,(40,56,96),seed=4)
A['hard']=board('CANAL HARDWARE & PAINT',760,92,(120,36,28),(244,232,206),56,'c',.06,(230,206,150),seed=5)
A['lunch']=board('THE LUNCH COUNTER',620,84,(34,60,84),(240,226,190),58,'c',.08,(214,180,96),seed=6)
A['drug']=board('CORNER DRUGS',560,84,(232,226,210),(30,74,60),62,'c',.10,(30,74,60),seed=7)
A['shoe']=board('SHOE REPAIR',520,80,(60,38,24),(236,214,166),58,'c',.10,(190,140,70),seed=8)
A['tail']=board('ALTERATIONS',480,74,(42,44,58),(232,222,204),52,'c',.12,(170,160,140),seed=9)
A['music']=board('PIANOS & MUSIC',560,80,(24,24,28),(226,190,110),56,'c',.10,(190,150,80),seed=10)
A['furn']=board('FURNITURE',520,80,(84,28,34),(240,220,176),60,'c',.16,(210,170,100),seed=11)
A['books']=board('BOOKS & PAPER',500,78,(28,52,44),(236,222,186),54,'c',.10,(190,160,100),seed=12)
A['flor']=board('FLORIST',400,78,(236,232,222),(84,112,72),54,'c',.18,(120,150,100),seed=13)
A['bank']=board('HARLAN COUNTY SAVINGS',780,70,(198,186,160),(92,80,60),52,'c',.16,seed=14,wear=.05)
A['rent']=board('FOR RENT',240,120,(244,240,228),(170,34,30),48,'c',.05,(170,34,30),seed=15)
A['canal']=board('CANAL ST',300,66,(22,86,58),(244,244,238),50,'c',.06,(220,224,216),seed=16,wear=.04); A['court']=board('COURT ST',300,66,(22,86,58),(244,244,238),50,'c',.06,(220,224,216),seed=17,wear=.04)
A['lampno']=board('114-C',140,65,(232,226,206),(30,34,38),46,'c',.05,(30,34,38),seed=19,wear=.05); A['closed']=board('CLOSED',220,120,(178,36,30),(250,244,230),50,'c',.06,(250,244,230),seed=18,wear=.03)
def hours():
    im=Image.new('RGB',(200,150),(20,24,24)); d=ImageDraw.Draw(im); text(d,(100,30),'114',44,(226,190,110)); text(d,(100,78),'TUE to SAT',27,(226,214,186)); text(d,(100,114),'10 to 5',27,(226,214,186)); return im
A['hours']=hours()
def coinsign():
    H,c=ex.coin_relief('eagle',300); gy,gx=np.gradient(blur(H,1)); l=1+(gx*.7+gy*.9)*9; g=np.array((206,158,66.))[None,None]*np.clip(l,.4,1.6)[...,None]*(.55+.6*np.clip(H*1.3,0,1))[...,None]; return pic(g)
A['coin']=coinsign()
def display(k,seed,w=300,h=190):
    """what you see through the glass of a shop that is shut for the night: a curtain, a shelf, things waiting"""
    r=np.random.default_rng(seed); base={'cloth':(92,78,64),'dark':(44,40,38),'green':(52,62,54),'cream':(126,114,94)}[k]; a=np.full((h,w,3),base,float); xx=np.arange(w); a*=(1+.20*np.sin(xx/w*math.tau*r.uniform(9,14)+2*np.sin(xx/40.))*.6)[None,:,None]; a*=np.linspace(.55,1.,h)[:,None,None]; im=pic(a); d=ImageDraw.Draw(im); fl=int(h*.80); d.rectangle((0,fl,w,h),fill=(104,80,56)); d.rectangle((0,fl,w,fl+3),fill=(140,110,78)); return im,d,fl,r
def d_shoe():
    im,d,f,r=display('cloth',2)
    for i in range(6): x=22+i*46; y=f+(4 if i%2 else 16); c=[(46,28,20),(24,22,22),(92,50,26)][i%3]; d.polygon([(x,y),(x,y-15),(x+10,y-15),(x+18,y-7),(x+34,y-5),(x+37,y)],fill=c); d.rectangle((x-1,y,x+37,y+3),fill=(20,16,14))
    d.rectangle((60,64,240,70),fill=(120,92,62)); [d.polygon([(x,64),(x,40),(x+10,40),(x+16,56),(x+30,58),(x+31,64)],fill=(60+i*8,36,26)) for i,x in enumerate(range(72,220,42))]; return im
def d_tail():
    im,d,f,r=display('cream',3)
    for x,c in((66,(48,58,84)),(150,(118,40,44)),(232,(62,64,60))): d.line((x,f+8,x,f-24),fill=(70,56,44),width=4); d.ellipse((x-14,f+4,x+14,f+12),fill=(70,56,44)); d.polygon([(x-20,56),(x+20,56),(x+28,74),(x+19,104),(x+25,f-24),(x-25,f-24),(x-19,104),(x-28,74)],fill=c); d.line((x,58,x,f-24),fill=tuple(int(v*.6) for v in c),width=2); d.ellipse((x-6,40,x+6,56),fill=(170,150,120))
    return im
def d_hard():
    im,d,f,r=display('green',4)
    for y in(48,92): d.rectangle((14,y,286,y+5),fill=(150,140,120)); [d.rectangle((x,y-26,x+20,y),fill=[(170,40,32),(214,170,60),(60,90,130),(200,196,186)][int(r.integers(4))]) for x in range(20,280,27)]
    d.rectangle((40,f-46,84,f+4),fill=(150,154,156)); d.polygon([(150,f+4),(170,f-60),(190,f+4)],outline=(176,120,60),width=5); d.ellipse((226,f-40,268,f+4),outline=(120,122,126),width=5); return im
def d_book():
    im,d,f,r=display('dark',5)
    for y in(44,86,128): d.rectangle((14,y,286,y+4),fill=(110,80,52)); x=18; 
    for y in(44,86,128):
        x=18
        while x<276: w=int(r.integers(5,12)); hh=int(r.integers(20,33)); d.rectangle((x,y-hh,x+w-1,y),fill=tuple(int(v) for v in r.choice([(140,46,40),(52,74,104),(70,96,70),(190,160,100),(96,66,92),(204,196,176)]))); x+=w
    [d.polygon([(x,f+10),(x+4,f-22),(x+34,f-22),(x+38,f+10)],fill=c) for x,c in((30,(168,60,44)),(96,(226,214,180)),(170,(60,90,120)),(232,(196,160,80)))]; return im
def d_drug():
    im,d,f,r=display('cream',6)
    for x in(70,150,230): d.polygon([(x-14,f+6),(x-18,f-34),(x-6,f-52),(x-6,f-70),(x+6,f-70),(x+6,f-52),(x+18,f-34),(x+14,f+6)],fill=[(60,120,90),(150,60,40),(60,90,140)][x//80-0 if x<230 else 2]); d.ellipse((x-9,f-84,x+9,f-68),fill=(196,176,120))
    return im
def d_piano():
    im,d,f,r=display('dark',7); d.rectangle((60,60,240,f+6),fill=(36,20,14)); d.rectangle((54,100,246,112),fill=(50,28,18)); d.rectangle((64,112,236,120),fill=(228,222,206)); [d.rectangle((x,112,x+3,117),fill=(14,12,12)) for x in range(68,234,8) if (x//8)%7 not in(2,6)]; d.rectangle((110,64,190,94),fill=(222,212,186)); return im
def d_chair():
    im,d,f,r=display('cloth',8); d.rounded_rectangle((50,f-66,150,f),12,fill=(116,52,44)); d.rounded_rectangle((40,f-40,62,f+4),8,fill=(104,46,40)); d.rounded_rectangle((138,f-40,160,f+4),8,fill=(104,46,40)); d.line((214,f+4,214,f-88),fill=(150,120,70),width=4); d.polygon([(190,f-80),(238,f-80),(226,f-112),(202,f-112)],fill=(214,200,160)); return im
def d_barb():
    im,d,f,r=display('cream',9); d.rectangle((40,30,130,110),fill=(120,130,132)); d.rectangle((170,30,260,110),fill=(120,130,132)); d.rounded_rectangle((70,f-52,118,f-6),8,fill=(120,30,28)); d.rounded_rectangle((200,f-52,248,f-6),8,fill=(120,30,28)); return im
for n,f in dict(shoe=d_shoe,tail=d_tail,hard=d_hard,book=d_book,drug=d_drug,piano=d_piano,chair=d_chair,barb=d_barb).items(): A['d_'+n]=f().filter(ImageFilter.GaussianBlur(.6))
def lit(k,w=110,h=200):
    r=np.random.default_rng(k); a=np.full((h,w,3),(232,184,112),float); yy,xx=np.mgrid[:h,:w]; a*=(.62+.55*np.exp(-(((xx-w*(.3+.4*r.random()))/46.)**2+((yy-h*.55)/70.)**2)))[...,None]; im=pic(a); d=ImageDraw.Draw(im)
    if k==1: s=np.asarray(im,float); m=(yy<h*.46); s[m]=s[m]*.86+np.array((232,214,176))*.10; s*=(1-.10*(((yy//5)%2==0)&m))[...,None]; im=pic(s)
    else:
        s=np.asarray(im,float); e=w*(.30+.10*np.sin(yy/h*2.2)); m=(xx<e)|(xx>w-e); s=np.where(m[...,None],s*(.74+.14*np.sin(xx/3.1))[...,None]*np.array((1.,.92,.80)),s); im=pic(s)
        if k==3: d=ImageDraw.Draw(im); d.rectangle((w*.44,h*.62,w*.60,h*.66),fill=(120,70,40)); d.polygon([(w*.40,h*.62),(w*.64,h*.62),(w*.58,h*.50),(w*.46,h*.50)],fill=(255,226,160))
    return im.filter(ImageFilter.GaussianBlur(.8))
def unlit(k,w=110,h=200):
    yy,xx=np.mgrid[:h,:w]; a=np.full((h,w,3),(34,36,40),float); a*=np.linspace(1.15,.75,h)[:,None,None]
    if k==1: m=yy<h*.38; a[m]=(150,142,122); a[(yy>h*.38-3)&(yy<h*.38+1)]=(110,102,86)
    if k==2: e=w*.27; m=(xx<e)|(xx>w-e); a=np.where(m[...,None],np.array((128,120,106.))*(.85+.18*np.sin(xx/3.4))[...,None],a)
    if k==3: a=np.where(((yy//6)%6<5)[...,None],np.array((112,106,94.))*(.8+.05*((yy//6)%6))[...,None],a)
    return pic(a)
for k in(1,2,3): A['lit%d'%k]=lit(k); A['dim%d'%k]=unlit(k)
def coins_tray(empty=False):
    im=Image.new('RGB',(300,220),(96,26,36)); d=ImageDraw.Draw(im); r=np.random.default_rng(4)
    for i in range(6):
        for j in range(4):
            x,y=30+i*48,34+j*50; d.ellipse((x-19,y-19,x+19,y+19),fill=(56,14,20))
            if not empty: c=[(186,184,176),(196,150,66),(168,110,70),(150,148,142)][int(r.choice(4,p=[.5,.2,.15,.15]))]; d.ellipse((x-16,y-16,x+16,y+16),fill=c); d.ellipse((x-12,y-12,x+12,y+12),outline=tuple(int(v*.72) for v in c),width=2); d.ellipse((x-4,y-7,x+5,y+6),fill=tuple(int(v*.82) for v in c))
    return im
A['coins']=coins_tray(); A['boards']=None
def boards():
    im=Image.new('RGB',(300,160),(40,44,60)); d=ImageDraw.Draw(im); r=np.random.default_rng(8)
    for k in range(3):
        x0=8+k*98; d.rectangle((x0,8,x0+88,152),fill=[(34,58,104),(110,32,36),(34,74,58)][k]); 
        for i in range(4):
            for j in range(6): x,y=x0+13+i*21,26+j*21; d.ellipse((x-8,y-8,x+8,y+8),fill=(188,184,172) if r.random()>.22 else (20,24,36))
    return im
A['boards']=boards(); A['patch']=None
def patch(N=150):
    im=Image.new('RGB',(N,N),(190,154,108)); d=ImageDraw.Draw(im); d.ellipse((2,2,N-3,N-3),fill=(24,54,42)); d.ellipse((8,8,N-9,N-9),outline=(222,180,92),width=5); d.ellipse((N*.30,N*.17,N*.70,N*.57),fill=(222,180,92)); d.ellipse((N*.35,N*.22,N*.65,N*.52),outline=(140,100,40),width=3); text(d,(N/2,N*.38),'H',44,(110,74,24)); text(d,(N/2,N*.68),'HARLOW',30,(236,208,140),track=.04); text(d,(N/2,N*.84),'COINS',22,(236,208,140),track=.08); return im
A['patch']=patch(); A['tag']=ex.tag_pic(200)
j=Image.open(H_+'/../out/jacket_front.png').convert('RGB').resize((420,420),Image.LANCZOS); A['jacket']=j
def keypad():
    w,h=150,200; im=Image.new('RGB',(w,h),(224,220,210)); d=ImageDraw.Draw(im); d.rectangle((12,14,w-13,66),fill=(52,52,54)); d.rectangle((18,20,w-19,60),fill=(150,170,120)); text(d,(w/2,40),'READY',26,(34,44,28),'b'); 
    for i,k in enumerate('1 2 3 4 5 6 7 8 9 * 0 #'.split()): x,y=26+(i%3)*30,92+(i//3)*28; d.rounded_rectangle((x-12,y-10,x+12,y+10),4,fill=(202,198,188),outline=(150,146,136)); text(d,(x,y),k,19,(44,46,50),'b')
    for i in range(4): y=92+i*28; d.rounded_rectangle((110,y-10,138,y+10),4,fill=(94,102,110))
    return im
A['pad']=keypad()
def land(seed,w=180,h=140,sky=((186,206,220),(236,222,196)),g=((96,112,66),(60,84,58))):
    r=np.random.default_rng(seed); a=np.zeros((h,w,3)); t=np.linspace(0,1,h)[:,None,None]; a[:]=np.array(sky[0])*(1-t)+np.array(sky[1])*t; xx=np.arange(w)
    for k,(b,c) in enumerate(((.52,g[1]),(.66,g[0]),(.82,tuple(int(v*.7) for v in g[0])))): y=h*(b+.06*np.sin(xx/w*r.uniform(3,8)+r.uniform(0,6))+.02*np.sin(xx/w*23)); m=np.arange(h)[:,None]>y[None]; a[m]=c
    a+=(noise(h,w,6,seed)-.5)[...,None]*30; return pic(a).filter(ImageFilter.GaussianBlur(.8))
A['pic1']=land(3); A['pic2']=land(6,sky=((214,190,150),(240,214,170)),g=((120,96,52),(92,84,70)))
def quilt(N=220):
    a=np.zeros((N,N,3)); n=10; c=[(226,218,198),(150,70,66),(84,104,128),(206,178,122)]; q=N//n; r=np.random.default_rng(2)
    for i in range(n):
        for j in range(n): a[i*q:(i+1)*q,j*q:(j+1)*q]=c[(i+j)%2*(1+(i*j+i)%3)]
    yy,xx=np.mgrid[:N,:N]; e=np.minimum(np.minimum(xx%q,q-1-xx%q),np.minimum(yy%q,q-1-yy%q)); a*=(.80+.2*ss(0,4,e))[...,None]; return pic(a*(.92+.16*noise(N,N,5,3))[...,None])
A['quilt']=quilt()
def rug(w=300,h=200):
    a=np.full((h,w,3),(112,44,42),float); yy,xx=np.mgrid[:h,:w]; e=np.minimum(np.minimum(xx,w-1-xx),np.minimum(yy,h-1-yy)); a[(e>10)&(e<26)]=(196,170,122); a[(e>13)&(e<23)&(((xx+yy)//7)%2==0)]=(60,66,88); q=np.abs((xx-w/2)/60.)+np.abs((yy-h/2)/52.); a[(q<1)&(q>.82)]=(196,170,122); a[q<.55]=(60,66,88); a[q<.3]=(196,170,122); return pic(a*(.86+.28*noise(h,w,3,5,2))[...,None])
A['rug']=rug()
def lace(w=120,h=240):
    yy,xx=np.mgrid[:h,:w]; a=np.full((h,w,3),(236,230,216),float); a*=(.86+.14*np.sin(xx/w*math.tau*4.5))[...,None]; q=((np.sin(xx/3.)*np.sin(yy/3.))>.55); a[q]*=.90; return pic(a)
A['lace']=lace()
def news(w=130,h=170):
    im=Image.new('RGB',(w,h),(226,220,204)); d=ImageDraw.Draw(im); text(d,(w/2,16),'COUNTY NEWS',18,(40,38,36)); d.rectangle((10,34,72,78),fill=(150,146,138)); [d.line((78,y,120,y),fill=(120,116,108)) for y in range(36,80,5)]; [d.line((10,y,60,y),fill=(120,116,108)) for y in range(88,160,5)]; [d.line((68,y,120,y),fill=(120,116,108)) for y in range(88,160,5)]; return im
A['news']=news()
A['n113']=board('113',260,96,(22,30,36),(240,204,124),86,'b',.16,(190,150,70),seed=21,wear=.02)
def upsign(w=300,h=120):
    im=board('STAIRS',w,h,(238,230,210),(40,44,46),50,'c',.06,(40,44,46),seed=22,wear=.02).convert('RGB'); im=im.resize((w,h)); d=ImageDraw.Draw(im); d.rectangle((14,14,70,h-14),fill=(238,230,210)); d.polygon([(18,h/2),(44,h/2-24),(44,h/2-9),(70,h/2-9),(70,h/2+9),(44,h/2+9),(44,h/2+24)],fill=(150,40,34)); return im
A['up']=upsign(); A['pic3']=land(11,sky=((168,186,204),(230,232,228)),g=((206,208,204),(120,128,128))); A['pic4']=land(19,sky=((120,150,186),(244,206,160)),g=((70,108,122),(84,96,60)))
S,R=pack(A,1536,3); S.save(H_+'/../stage/art.webp',quality=84,method=6); S.save(TX+'art.png'); MEAN['art']=[.2,.17,.12]; print('art',S.size,os.path.getsize(H_+'/../stage/art.webp')//1024)
json.dump(dict(size=S.size,R=R,mean=MEAN),open(TX+'art.json','w'))
# calendars hang on their own so they can be changed: picture 0..1
def calendar(n,top,name,accent):
    w,h=300,430; im=ex.paper(w,h,(250,248,240),4,2); im.paste(top.resize((w-24,170)),(12,14)); d=ImageDraw.Draw(im); text(d,(w/2,204),'NOVEMBER',36,accent,track=.12); x0,y0,cw,ch=14,236,39,32
    for i,c in enumerate('SMTWTFS'): text(d,(x0+cw*(i+.5),y0),c,20,accent,'b')
    for k in range(30): i,j=k%7,k//7; x,y=x0+i*cw,y0+14+j*ch; d.rectangle((x,y,x+cw,y+ch),outline=(176,172,164)); text(d,(x+cw*.5,y+ch*.5),str(k+1),21,accent if i==0 else (40,42,48),'b')
    if name: text(d,(w/2,h-12),name,15,(120,116,108),track=.08)
    im.save(O+n+'.webp',quality=76,method=6); im.save(TX+n+'.png'); print(n,os.path.getsize(O+n+'.webp')//1024)
calendar('cal_shop',land(9,276,170),'CANAL HARDWARE & PAINT',(150,40,34)); calendar('cal_room',land(12,276,170,sky=((214,190,160),(244,222,190)),g=((150,110,56),(110,92,70))),'CORNER DRUGS',(34,74,96))
# the jacket on a hook: the flat one, gathered in and hanging in folds
z=np.load(H_+'/../out/jacket.npz'); f=dict(H=z['H'].astype(float),d=z['d'].astype(float),N=1024,S=.92); Pn,nn,t=ex.outline_mesh(f,.03,8,1.); u=np.c_[(Pn[:,0]+.46)/.92,(.46-Pn[:,1])/.92]; np.savez(TX+'hung.npz',P=Pn,t=t,uv=u)
