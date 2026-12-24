# draws the picture sheets for the shelves of s_15.py: python s_15_art.py <folder>   (each 2048 x 1008: it fills the top half of the piece's picture)
import sys,math,random,json; from PIL import Image,ImageDraw,ImageFont,ImageFilter,ImageChops
import numpy as np
OUT=sys.argv[1]+'/'; F='C:/Windows/Fonts/'; W,H=2048,1008
def font(n,z): return ImageFont.truetype(F+n,z)
def text(d,xy,t,fn,z,c,w,anchor='mm'):
    while z>7 and d.textlength(t,font=font(fn,z))>w: z-=1
    d.text(xy,t,font=font(fn,z),fill=c,anchor=anchor); return z
def wrap(d,t,fn,z,w):
    L=[]; cur=''
    for q in t.split():
        if d.textlength((cur+' '+q).strip(),font=font(fn,z))>w and cur: L.append(cur); cur=q
        else: cur=(cur+' '+q).strip()
    return L+[cur]
def rgb(h): return tuple(int(h[i:i+2],16) for i in (0,2,4))
def grain(im,k=6,seed=1):
    r=np.random.default_rng(seed); a=np.asarray(im).astype(np.float32); n=r.normal(0,k,(a.shape[0],a.shape[1],1)); return Image.fromarray(np.clip(a+n,0,255).astype(np.uint8))
PAL=[('1f3a4d','e8dcc0','d9822b'),('7a2320','f0e2c4','e0b04a'),('2f4a36','eee4cc','d6a23c'),('d8b25a','2a2a30','8a2a22'),('efe6d2','23405a','c2502c'),('4a2f4f','f0dfc6','d98a6a'),('c4572e','f4e8d0','20323c'),('20242c','e9dcbc','b83a2c'),('6f8f8a','f6efdf','26343a'),('b9c4c0','2c3a40','a8402c'),('8a5a34','f3e6cc','2b3b2f'),('35507a','f2e8d4','e3b84e')]
PAL=[tuple(rgb(c) for c in p) for p in PAL]
TITLES=['The Night Bus','Loop One','Long Way Home','Bread at Dawn','How Clocks Work','Street Lamps of the World','The Lighthouse Cat','Moons and How to Reach Them','Three Rivers','The Paper Boat','Knots and Sails','Walking on Ceres','Nine Blue Kites','Letters from Ashgrove','The Bridge Crew','Rain on Berry Street','A Map of Nearly Everything','The Clock and the Dog','One Hundred Soups','Stars for Beginners','The Engine That Hummed','Winter Garden','Small Boats, Big Water','Bees in the Bandstand','The Corner Shop','Trees by Their Leaves','A House in Pieces','Radio After Dark','The Slow Train','Pies and Other Good News','What the Tide Left','Tools of the Trade']
def motif(d,k,x,y,w,h,p,s=1):
    """a small flat drawing in the box x,y,w,h"""
    a,b,c=p; cx,cy=x+w/2,y+h/2; u=min(w,h)
    if k==0: d.ellipse((cx-u*.34,cy-u*.34,cx+u*.34,cy+u*.34),fill=c); d.rectangle((x+w*.08,cy+u*.10,x+w*.92,cy+u*.16),fill=b); d.rectangle((x+w*.08,cy+u*.24,x+w*.92,cy+u*.28),fill=b)
    elif k==1: d.polygon([(cx-u*.32,cy+u*.34),(cx-u*.32,cy-u*.02),(cx,cy-u*.34),(cx+u*.32,cy-u*.02),(cx+u*.32,cy+u*.34)],fill=b); d.rectangle((cx-u*.08,cy+u*.08,cx+u*.08,cy+u*.34),fill=c); [d.rectangle((cx+q*u*.2-u*.06,cy-u*.0,cx+q*u*.2+u*.06,cy+u*.12),fill=a) for q in (-1,1)]
    elif k==2: d.polygon([(cx-u*.36,cy+u*.16),(cx+u*.36,cy+u*.16),(cx+u*.22,cy+u*.34),(cx-u*.22,cy+u*.34)],fill=c); d.polygon([(cx-u*.02,cy-u*.36),(cx-u*.02,cy+u*.12),(cx-u*.30,cy+u*.12)],fill=b); d.polygon([(cx+u*.04,cy-u*.24),(cx+u*.04,cy+u*.12),(cx+u*.26,cy+u*.12)],fill=b)
    elif k==3:
        for i in range(9): t=math.pi*(i+.5)/9; d.polygon([(cx,cy+u*.3),(cx-math.cos(t-.09)*u*.55,cy+u*.3-math.sin(t-.09)*u*.55),(cx-math.cos(t+.09)*u*.55,cy+u*.3-math.sin(t+.09)*u*.55)],fill=b)
        d.pieslice((cx-u*.24,cy+u*.06,cx+u*.24,cy+u*.54),180,360,fill=c)
    elif k==4: d.ellipse((cx-u*.34,cy-u*.34,cx+u*.34,cy+u*.34),outline=b,width=max(2,int(u*.05))); d.line((cx,cy,cx,cy-u*.24),fill=c,width=max(2,int(u*.05))); d.line((cx,cy,cx+u*.16,cy+u*.08),fill=c,width=max(2,int(u*.05))); [d.ellipse((cx+math.cos(t)*u*.27-u*.018,cy+math.sin(t)*u*.27-u*.018,cx+math.cos(t)*u*.27+u*.018,cy+math.sin(t)*u*.27+u*.018),fill=b) for t in [j*math.pi/6 for j in range(12)]]
    elif k==5:
        d.rectangle((cx-u*.02,cy-u*.02,cx+u*.02,cy+u*.36),fill=b)
        for i in range(4): q=cy+u*(.22-i*.17); r=u*(.22-i*.03); [d.ellipse((cx+(s_*r*.5)-r*.5,q-r*.28,cx+(s_*r*.5)+r*.5,q+r*.28),fill=c if (i+(s_>0))%2 else b) for s_ in (-1,1)]
    elif k==6:
        for i in range(5): q=cy-u*.28+i*u*.14; P=[(x+w*.06+j*(w*.88)/24,q+math.sin(j*.8+i)*u*.035) for j in range(25)]; d.line(P,fill=b if i%2 else c,width=max(2,int(u*.035)))
    elif k==7:
        r_=random.Random(3); d.ellipse((cx-u*.06,cy-u*.30,cx+u*.34,cy+u*.10),fill=c); d.ellipse((cx-u*.14,cy-u*.34,cx+u*.24,cy+u*.04),fill=a)
        for i in range(16): q=(x+r_.uniform(.06,.94)*w,y+r_.uniform(.04,.96)*h); z=u*r_.uniform(.008,.02); d.ellipse((q[0]-z,q[1]-z,q[0]+z,q[1]+z),fill=b)
        d.polygon([(x,y+h),(x,cy+u*.28),(cx-u*.1,cy+u*.14),(cx+u*.12,cy+u*.30),(x+w,cy+u*.18),(x+w,y+h)],fill=b)
    elif k==8:   # street lamps
        d.rectangle((x,cy+u*.33,x+w,cy+u*.36),fill=b); [(d.rectangle((cx+q*u*.36-u*.015,cy-u*.12+abs(q)*u*.08,cx+q*u*.36+u*.015,cy+u*.33),fill=b),d.ellipse((cx+q*u*.36-u*.09,cy-u*.28+abs(q)*u*.08,cx+q*u*.36+u*.09,cy-u*.10+abs(q)*u*.08),fill=c)) for q in (-1,0,1)]
    elif k==9:   # nine kites
        for i in range(9): qx,qy=x+w*(.18+.32*(i%3))+(i//3%2)*u*.06,cy-u*.32+i//3*u*.32; e=u*.11; d.polygon([(qx,qy-e),(qx+e*.7,qy),(qx,qy+e*1.2),(qx-e*.7,qy)],fill=b if i%2 else c); d.line((qx,qy+e*1.2,qx-e*.5,qy+e*1.9),fill=b,width=2)
    elif k==10:   # a bridge
        d.rectangle((x,cy+u*.12,x+w,cy+u*.17),fill=b); [d.rectangle((cx+q*u*.30-u*.03,cy-u*.30,cx+q*u*.30+u*.03,cy+u*.36),fill=b) for q in (-1,1)]; [d.line((cx+q*u*.30,cy-u*.28,cx+q*u*.30+j*u*.09,cy+u*.13),fill=c,width=2) for q in (-1,1) for j in range(-3,4)]
    elif k==11:   # rain over roofs
        [d.line((x+w*(.1+.13*i)+(j%2)*7,cy-u*.36+j*u*.13,x+w*(.1+.13*i)+(j%2)*7-u*.03,cy-u*.29+j*u*.13),fill=b,width=3) for i in range(7) for j in range(4)]; [d.polygon([(x+w*q/4,cy+u*.36),(x+w*q/4,cy+u*.24),(x+w*(q+.5)/4,cy+u*.14),(x+w*(q+1)/4,cy+u*.24),(x+w*(q+1)/4,cy+u*.36)],fill=c if q%2 else b) for q in range(4)]
    elif k==12:   # a folded map
        [d.polygon([(cx+(q-1.5)*u*.2-u*.1,cy-u*.30+(q%2)*u*.05),(cx+(q-1.5)*u*.2+u*.1,cy-u*.30+((q+1)%2)*u*.05),(cx+(q-1.5)*u*.2+u*.1,cy+u*.26+((q+1)%2)*u*.05),(cx+(q-1.5)*u*.2-u*.1,cy+u*.26+(q%2)*u*.05)],fill=b if q%2 else tuple(int(v*.86) for v in b)) for q in range(4)]; d.line([(cx-u*.32,cy+u*.16),(cx-u*.14,cy-u*.04),(cx+u*.06,cy+u*.10),(cx+u*.26,cy-u*.18)],fill=c,width=4); d.ellipse((cx+u*.21,cy-u*.23,cx+u*.31,cy-u*.13),fill=c)
    elif k==13:   # a bowl of soup
        d.pieslice((cx-u*.34,cy-u*.34,cx+u*.34,cy+u*.34),0,180,fill=b); d.rectangle((cx-u*.14,cy+u*.31,cx+u*.14,cy+u*.36),fill=b); [d.line([(cx+q*u*.16+math.sin(j*.9)*u*.03,cy-u*.06-j*u*.035) for j in range(9)],fill=c,width=4) for q in (-1,0,1)]
    elif k==14:   # a cog
        [d.polygon([(cx+math.cos(t+e)*R*u,cy+math.sin(t+e)*R*u) for e,R in ((-.17,.24),(-.12,.36),(.12,.36),(.17,.24))],fill=b) for t in [j*math.pi/5 for j in range(10)]]; d.ellipse((cx-u*.28,cy-u*.28,cx+u*.28,cy+u*.28),fill=b); d.ellipse((cx-u*.12,cy-u*.12,cx+u*.12,cy+u*.12),fill=c)
def books():
    im=Image.new('RGB',(W,H),(40,34,28)); d=ImageDraw.Draw(im); r=random.Random(7); S=[]
    for i in range(32):   # spines, 64 x 480, words run from top to bottom
        p=PAL[(i*5+i//12)%12]; a,b,c=p; t=Image.new('RGB',(480,64),a); q=ImageDraw.Draw(t); st=i%4; q.rectangle((0,0,480,2),fill=tuple(int(v*.7) for v in a)); q.rectangle((0,61,480,64),fill=tuple(int(v*.7) for v in a))
        if st==0: [q.rectangle((z,3,z+5,60),fill=c) for z in (26,36,442,452)]
        elif st==1: q.rectangle((0,0,74,64),fill=c); q.rectangle((78,0,81,64),fill=b)
        elif st==2: q.rectangle((60,9,400,54),fill=b); q.rectangle((64,12,396,51),outline=c,width=2)
        else: [q.rectangle((z,3,z+2,60),fill=b) for z in (20,24,458,462)]
        fn=['georgiab.ttf','arialbd.ttf','georgia.ttf','bahnschrift.ttf'][(i//2)%4]; x0,x1={0:(52,432),1:(94,424),2:(72,390),3:(36,420)}[st]; text(q,((x0+x1)/2,31),TITLES[i],fn,36,a if st==2 else b,x1-x0)
        if st in(1,3): q.ellipse((436,22,454,40),fill=c)
        im.paste(t.rotate(-90,expand=True),(i*64,0)); S.append(a)
    for i in range(24):   # covers, 170 x 256
        p=PAL[(i*7+3)%12]; a,b,c=p; x,y=i%12*170,484+i//12*262; w,h=170,256; d.rectangle((x,y,x+w,y+h),fill=a); k=[7,0,1,3,4,8,2,7,6,2,6,7,9,1,10,11,12,4,13,7,14,5,2,3][i]; low=i%3==1
        my=y+(18 if low else 92); motif(d,k,x+14,my,w-28,140,p); fn=['georgiab.ttf','arialbd.ttf','georgiab.ttf'][i%3]; z=25; Z=wrap(d,TITLES[i],fn,z,w-26)
        while len(Z)>3: z-=1; Z=wrap(d,TITLES[i],fn,z,w-22)
        ty=y+(168 if low else 20)
        for j,l in enumerate(Z): text(d,(x+w/2,ty+13+j*(z+1)),l,fn,z,b,w-20)
        d.rectangle((x,y,x+3,y+h),fill=tuple(int(v*.72) for v in a))
    im=grain(im,3); im.save(OUT+'sheet_books.png'); json.dump(dict(spine=S,cover=[PAL[(i*7+3)%12][0] for i in range(24)]),open(OUT+'sheet_books.json','w'))
def records():
    im=Image.new('RGB',(W,H),(30,26,24)); d=ImageDraw.Draw(im); T=['FIRST LIGHT','NIGHT BUS','ASHGROVE','LOOP 1','LONG WAY HOME','THE GAZETTE','BERRY STREET','THREE RIVERS','CERES','SLOW ELEVATOR','TIN ROOF','HARBOR LAMPS']; C=[]
    for i in range(12):
        x,y=i%6*340,i//6*340; p=PAL[(i*5+4)%12]; a,b,c=p; w=338; d.rectangle((x,y,x+w,y+w),fill=a); C.append(a)
        if i==0: [d.pieslice((x-40,y+70,x+w+40,y+w+150),180+q*15,187+q*15,fill=b) for q in range(12)]; d.ellipse((x+w/2-62,y+178,x+w/2+62,y+302),fill=c); d.rectangle((x,y+262,x+w,y+w),fill=a); [d.rectangle((x,y+270+q*16,x+w,y+274+q*16),fill=b) for q in range(4)]
        elif i==1: motif(d,7,x+10,y+70,w-20,262,p); [d.rectangle((x+90+q*34,y+262,x+112+q*34,y+286),fill=a) for q in range(5)]
        elif i==2: [motif(d,1,x+16+q*104,y+130+(q%2)*26,100,130,(a,[b,c,b][q],[c,b,c][q])) for q in range(3)]; d.rectangle((x,y+272,x+w,y+280),fill=b)
        elif i==3: [d.ellipse((x+w/2-q,y+196-q,x+w/2+q,y+196+q),outline=b if q%40 else c,width=9) for q in range(20,130,20)]
        elif i==4: d.polygon([(x+w/2-12,y+120),(x+w/2+12,y+120),(x+w-20,y+w),(x+20,y+w)],fill=b); [d.rectangle((x+w/2-3-q,y+140+q*9,x+w/2+3+q,y+158+q*11),fill=c) for q in range(0,18,4)]; d.ellipse((x+w/2+46,y+84,x+w/2+100,y+138),fill=c)
        elif i==5: [d.rectangle((x+24+(q%2)*150,y+100+q//2*30,x+24+(q%2)*150+134,y+110+q//2*30),fill=b) for q in range(14)]; d.rectangle((x+24,y+130,x+158,y+226),fill=c)
        elif i==6: [d.line((x+q*22-60,y+90,x+q*22,y+w),fill=b,width=4) for q in range(3,19)]; motif(d,0,x+80,y+140,180,150,(a,a,c))
        elif i==7: [d.line([(x+j*14,y+130+q*70+math.sin(j*.45+q)*20) for j in range(25)],fill=[b,c,b][q],width=24) for q in range(3)]
        elif i==8: d.ellipse((x+50,y+92,x+288,y+330),fill=b); [d.ellipse((x+q[0]-q[2],y+q[1]-q[2],x+q[0]+q[2],y+q[1]+q[2]),fill=c) for q in ((130,170,22),(210,230,34),(120,260,16),(220,150,12),(170,200,8))]
        elif i==9: [d.rectangle((x+60,y+100+q*28,x+w-60,y+120+q*28),fill=c if q==3 else b) for q in range(8)]
        elif i==10: [d.polygon([(x+q*26,y+w),(x+q*26+13,y+110+abs(q-6.5)*12),(x+q*26+26,y+w)],fill=b if q%2 else c) for q in range(13)]
        else: [(d.rectangle((x+40+q*62,y+140+q%2*20,x+46+q*62,y+300),fill=b),d.ellipse((x+27+q*62,y+118+q%2*20,x+59+q*62,y+150+q%2*20),fill=c)) for q in range(5)]; d.rectangle((x,y+300,x+w,y+306),fill=b)
        text(d,(x+w/2,y+44),T[i],['ariblk.ttf','georgiab.ttf','bahnschrift.ttf'][i%3],42,b,w-36); d.rectangle((x+w-46,y+w-22,x+w-14,y+w-12),fill=b) if i%2 else None
        d.rectangle((x,y,x+w,y+w),outline=tuple(int(v*.75) for v in a),width=2)
    # one disc, then the divider cards
    cx,cy,R=162,844,160; d.ellipse((cx-R,cy-R,cx+R,cy+R),fill=(16,16,18)); [d.ellipse((cx-q,cy-q,cx+q,cy+q),outline=(30,30,33) if q%12 else (44,44,48)) for q in range(62,156,3)]
    for a0 in (30,210): d.pieslice((cx-150,cy-150,cx+150,cy+150),a0,a0+14,fill=(38,38,42))
    [d.ellipse((cx-q,cy-q,cx+q,cy+q),outline=(20,20,22)) for q in range(62,150,4)]; d.ellipse((cx-56,cy-56,cx+56,cy+56),fill=(196,120,40)); text(d,(cx,cy-24),'HEARTBEAT','arialbd.ttf',14,(40,20,10),90); text(d,(cx,cy+28),'SIDE ONE','arialbd.ttf',12,(40,20,10),90); d.ellipse((cx-5,cy-5,cx+5,cy+5),fill=(8,8,8))
    for i,t in enumerate(['NEW IN','JAZZ','SOUL','FOLK','ROCK','BLUES','LOCAL','DANCE']): x,y=350+i%4*220,700+i//4*70; d.rectangle((x,y,x+210,y+60),fill=(238,228,204)); text(d,(x+105,y+31),t,'arialbd.ttf',40,(60,32,20),190)
    for i in range(12): d.rectangle((350+i*60,860,350+i*60+54,1004),fill=PAL[i][0]); d.rectangle((350+i*60+20,870,350+i*60+30,994),fill=PAL[i][1])
    grain(im,3).save(OUT+'sheet_records.png'); json.dump(C,open(OUT+'sheet_records.json','w'))
def plates():
    im=Image.new('RGB',(W,H),(232,226,212)); d=ImageDraw.Draw(im); r=random.Random(5); s2=2
    for i in range(8):
        n=500*s2; p=Image.new('RGB',(n,n),(236,230,216)); q=ImageDraw.Draw(p); c=n/2; ring=lambda R,w,col: q.ellipse((c-R*c,c-R*c,c+R*c,c+R*c),outline=col,width=int(w*c)); blue,rust,green,gold,navy=(44,84,132),(176,74,36),(62,96,58),(200,148,48),(28,42,74)
        if i==0: ring(.98,.05,blue); ring(.88,.015,blue); ring(.60,.012,blue); [q.ellipse((c+math.cos(t)*.75*c-16,c+math.sin(t)*.75*c-16,c+math.cos(t)*.75*c+16,c+math.sin(t)*.75*c+16),fill=blue) for t in [j*math.tau/24 for j in range(24)]]; [q.polygon([(c,c),(c+math.cos(t-.16)*.30*c,c+math.sin(t-.16)*.30*c),(c+math.cos(t)*.44*c,c+math.sin(t)*.44*c),(c+math.cos(t+.16)*.30*c,c+math.sin(t+.16)*.30*c)],fill=blue) for t in [j*math.tau/8 for j in range(8)]]; q.ellipse((c-26,c-26,c+26,c+26),fill=gold)
        elif i==1: q.ellipse((0,0,n,n),fill=(202,112,60)); q.ellipse((c-.60*c,c-.60*c,c+.60*c,c+.60*c),fill=(222,146,92)); ring(.985,.03,(120,58,28)); [ring(.62+j*.09,.01,(168,84,42)) for j in range(4)]
        elif i==2:
            ring(.98,.03,green)
            for j in range(18): t=j*math.tau/18; x,y=c+math.cos(t)*.76*c,c+math.sin(t)*.76*c; u=(math.cos(t+1.1),math.sin(t+1.1)); v=(-u[1],u[0]); q.polygon([(x-u[0]*52,y-u[1]*52),(x+v[0]*17,y+v[1]*17),(x+u[0]*52,y+u[1]*52),(x-v[0]*17,y-v[1]*17)],fill=green if j%2 else (108,140,84))
            ring(.58,.012,green)
        elif i==3: ring(.99,.22,navy); ring(.76,.02,gold); ring(.985,.02,gold)
        elif i==4:
            [q.ellipse((x-z,y-z,x+z,y+z),fill=(92,84,74)) for x,y,z in [(r.uniform(0,n),r.uniform(0,n),r.choice((2,3,3,5))) for _ in range(900)]]; ring(.99,.05,(120,92,62))
        elif i==5:
            for j in range(36): t0=j*10; q.pieslice((8,8,n-8,n-8),t0,t0+5,fill=rust)
            q.ellipse((c-.78*c,c-.78*c,c+.78*c,c+.78*c),fill=(236,230,216)); ring(.74,.012,rust); ring(.99,.02,rust)
        elif i==6: q.ellipse((0,0,n,n),fill=(128,164,158)); q.ellipse((c-.62*c,c-.62*c,c+.62*c,c+.62*c),fill=(158,188,180)); ring(.985,.03,(196,176,140)); [ring(.66+j*.10,.006,(108,144,138)) for j in range(3)]
        else:
            ring(.98,.04,gold); ring(.60,.012,gold)
            for j in range(10):
                t=j*math.tau/10; x,y=c+math.cos(t)*.77*c,c+math.sin(t)*.77*c; [q.ellipse((x+math.cos(a)*22-14,y+math.sin(a)*22-14,x+math.cos(a)*22+14,y+math.sin(a)*22+14),fill=gold if j%2 else rust) for a in [e*math.tau/6 for e in range(6)]]; q.ellipse((x-11,y-11,x+11,y+11),fill=(96,56,30))
        # a soft shine where the well of the plate begins
        sh=Image.new('L',(n,n),0); k=ImageDraw.Draw(sh); k.ellipse((c-.64*c,c-.64*c,c+.64*c,c+.64*c),outline=90,width=int(.05*c)); sh=sh.filter(ImageFilter.GaussianBlur(16)); p=Image.composite(Image.new('RGB',(n,n),(90,80,66)),p,sh.point(lambda v:int(v*.55))); im.paste(p.resize((500,500),Image.LANCZOS),(i%4*506+4,i//4*504+2))
    grain(im,1.5).save(OUT+'sheet_plates.png')
def cloth():
    """16 folded fabrics, 512 x 252: left 416 the cloth, right 92 how its layers look from the side"""
    im=Image.new('RGB',(W,H),(60,56,50)); r=np.random.default_rng(4); C=[]
    def tone(a,k): return np.clip(a*k,0,255)
    base=dict(den0='2c3c58',den1='4a6484',den2='1c2230',kn0='7a2a2e',kn1='d8cdb6',kn2='2f4a36',kn3='b8862a',kn4='5a6a7a',tee0='e9e4d8',tee1='23262c',tee2='a8b4bc',tee3='9a4a34',sh0='dfe6ea',sh1='8a2a26',sh2='3a5a48',sh3='e6d6b4')
    for i,(k,h) in enumerate(base.items()):
        w,hh=416,250; yy,xx=np.mgrid[0:hh,0:w].astype(np.float32); c=np.array(rgb(h),np.float32); L=np.ones((hh,w),np.float32); X=None
        if k[:3]=='den': tw=((xx+yy*1.0)%5<2.2); L=np.where(tw,1.16,.88)+r.normal(0,.06,(hh,w)); st=((yy>28)&(yy<31)&(xx%9<6)); 
        elif k[:2]=='kn':
            p=11; q=8; u=(xx%p)/p-.5; v=((yy+np.abs(u)*9)%q)/q; L=.66+.52*np.sin(np.pi*v)**.7*(1-np.abs(np.abs(u)-.25)*1.6); L[:, :]*=np.where((yy>206),np.where(xx%p<p*.42,.70,1.10),1)   # a ribbed hem near the fold
        elif k[:3]=='tee': L=1+r.normal(0,.025,(hh,w))+.02*np.sin(xx*1.7)
        else: L=1+r.normal(0,.02,(hh,w))
        a=c[None,None]*L[...,None]
        if k=='tee0': m=((xx//26)%2==1); a=np.where(m[...,None],np.array(rgb('2c3e5e'),np.float32),a)
        if k=='tee3': m=(np.abs(yy-214)<9)|(np.abs(yy-190)<4); a=np.where(m[...,None],np.array(rgb('e8dcc0'),np.float32),a)
        if k=='sh0': m=((xx%22)<3); a=np.where(m[...,None],np.array(rgb('5a7ea6'),np.float32)*L[...,None],a)
        if k in('sh1','sh2'):
            d1=np.array(rgb('1c1c22' if k=='sh1' else 'd8d0b4'),np.float32); f=(((xx%64)<24).astype(np.float32)+((yy%64)<24).astype(np.float32))*.34; a=a*(1-f[...,None])+d1*f[...,None]; m=((xx%64>42)&(xx%64<45))|((yy%64>42)&(yy%64<45)); a=np.where(m[...,None],a*.55+np.array([220,200,150])*.45,a)
        if k=='sh3': m=(((xx+13*(yy//26%2))%26-13)**2+((yy%26)-13)**2)<9; a=np.where(m[...,None],np.array(rgb('8a4a2a'),np.float32),a)
        if k[:3]=='den': a=np.where(st[...,None],np.array(rgb('c08a48'),np.float32),a)
        a*=(1+.05*np.sin(xx/w*6.0+i)[...,None]*np.sin(yy/hh*3)[...,None])
        n=dict(den=3,kn0=3).get(k[:3],4) if k[:2]!='kn' else 2; n={'d':4,'k':3,'t':4,'s':5}[k[0]]; y2,x2=np.mgrid[0:hh,0:92].astype(np.float32); f=(y2/hh*n+.10*np.sin(x2/92*2.2+i))%1; e=.40+.72*np.sin(np.pi*np.clip(f,0,1))**.55; b=(c if k not in('tee0',) else c)[None,None]*e[...,None]*(1+r.normal(0,.03,(hh,92)))[...,None]
        x,y=i%4*512,i//4*252; im.paste(Image.fromarray(np.clip(a,0,255).astype(np.uint8)),(x,y)); im.paste(Image.fromarray(np.clip(b,0,255).astype(np.uint8)),(x+418,y)); C.append(rgb(h))
    im.save(OUT+'sheet_cloth.png'); json.dump(dict(names=list(base),rgb=C),open(OUT+'sheet_cloth.json','w'))
def tv():
    """the picture on the TV house, channel by channel, as city.js draws it (512 x 256 there), here four times as fine with the dots of a big outdoor screen"""
    CH=[('CH 1','NEWS','ff4646'),('CH 2','SHOWS','5fe6ff'),('CH 3','MOVIES','ffd27a'),('CH 4','MUSIC','ff7bd8'),('CH 5','SCIENCE','7bd88f'),('CH 6','SPACE','9fb8ff')]
    for n,(ch,name,col) in enumerate(CH):
        c=rgb(col); k=4; im=Image.new('RGB',(2048,1024),tuple(int(a*.82+b*.18) for a,b in zip((4,7,12),c))); d=ImageDraw.Draw(im); d.text((26*k,40*k),'HEARTBEAT TV',font=font('arialbd.ttf',34*k),fill=(255,255,255),anchor='lm'); d.text((486*k,40*k),ch,font=font('ariblk.ttf',30*k),fill=c,anchor='rm'); z=96*k
        while d.textlength(name,font=font('ariblk.ttf',z))>470*k: z-=4
        d.text((256*k,136*k),name,font=font('ariblk.ttf',z),fill=c,anchor='mm'); d.text((256*k,218*k),'WALK IN TO WATCH',font=font('arialbd.ttf',26*k),fill=(207,216,227),anchor='mm')
        a=np.asarray(im.resize((2048,1008),Image.LANCZOS)).astype(np.float32); yy,xx=np.mgrid[0:1008,0:2048]; g=np.where((xx%256<2)|(yy%252<2),.62,1.0)*np.where((xx%8<1)|(yy%8<1),.80,1.04); Image.fromarray(np.clip(a*g[...,None],0,255).astype(np.uint8)).save(OUT+'sheet_tv%d.png'%(n+1))
for q in (sys.argv[2:] or ['books','records','plates','cloth','tv']): globals()[q]()
