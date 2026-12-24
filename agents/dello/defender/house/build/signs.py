# The Defender, courthouse: one picture sheet for everything printed: seal, flags, clock face, papers, lists, labels. 2048 x 1024. python signs.py
import os,math,json,random; from PIL import Image,ImageDraw,ImageFont,ImageFilter; import numpy as np
H=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); O=H+'/../site/lab/the-defender-3d/a/house/'; S=2; W,HH=2048*S,1024*S
im=Image.new('RGB',(W,HH),(210,200,180)); R={}; rnd=random.Random(4)
def F(n,s,wt=None):
    f=ImageFont.truetype(H+'/fonts/'+{'g':'EBGaramond.ttf','b':'barlow.ttf','c':'barlow-condensed.ttf'}[n],int(s*S))
    if wt:
        try: f.set_variation_by_axes([wt])
        except Exception: pass
    return f
def reg(n,x,y,w,h,bg=(240,234,220)):
    R[n]=[x,y,w,h]; c=Image.new('RGB',(w*S,h*S),bg); return c,ImageDraw.Draw(c)
def put(n,c): x,y,w,h=R[n]; im.paste(c,(x*S,y*S))
def ctext(d,x,y,t,f,fill): b=d.textbbox((0,0),t,font=f); d.text((x*S-(b[2]+b[0])/2,y*S-(b[3]+b[1])/2),t,font=f,fill=fill)
def ring(c,cx,cy,r,t,f,fill,top=True,gap=1.0):
    """letters round a circle"""
    ws=[f.getlength(ch)*gap+1.5*S for ch in t]; tot=sum(ws); a=-tot/2/(r*S)
    for ch,w in zip(t,ws):
        am=a+w/2/(r*S); a+=w/(r*S); g=Image.new('L',(int(f.size*2),int(f.size*2)),0); gd=ImageDraw.Draw(g); b=gd.textbbox((0,0),ch,font=f); asc=f.getbbox('H'); gd.text((f.size-(b[0]+b[2])/2,f.size-(asc[1]+asc[3])/2),ch,font=f,fill=255)
        if top: th=am; px,py=cx*S+math.sin(th)*r*S,cy*S-math.cos(th)*r*S; rot=-math.degrees(th)
        else: th=-am; px,py=cx*S+math.sin(-th)*r*S,cy*S+math.cos(th)*r*S; rot=math.degrees(-th)
        g=g.rotate(rot,Image.BICUBIC); c.paste(Image.new('RGB',g.size,fill),(int(px-f.size),int(py-f.size)),g)
# ---- the county seal: an oak on a hill, a river, the year. Ours, nobody else's
c,d=reg('seal',0,0,600,600,(24,48,38)); G=(203,160,84); GL=(232,200,130); DG=(20,42,33); CR=(236,226,200)
cir=lambda r,**k:d.ellipse([(300-r)*S,(300-r)*S,(300+r)*S,(300+r)*S],**k)
cir(300,fill=G); cir(290,fill=(150,112,52)); cir(284,fill=G)
for i in range(96): a=i/96*math.tau; x,y=300+math.cos(a)*287,300+math.sin(a)*287; d.ellipse([(x-5)*S,(y-5)*S,(x+5)*S,(y+5)*S],fill=GL)
cir(276,fill=DG); cir(202,fill=G); cir(196,fill=CR); f=F('g',50,700); ring(c,300,300,239,'SEAL OF HARLAN COUNTY',f,GL); ring(c,300,300,239,'· EST. 1891 ·',F('g',42,700),GL,False)
inner=Image.new('RGB',c.size,(214,222,214)); e=ImageDraw.Draw(inner)
for i in range(170): y=104+i*1.2; k=i/170; e.rectangle([0,y*S,600*S,(y+2)*S],fill=(int(150+90*k),int(182+45*k),int(196+10*k)))
for i in range(24): a=-math.pi*i/23; e.line([(300*S,330*S),((300+math.cos(a)*260)*S,(330+math.sin(a)*260)*S)],fill=(238,222,170),width=5*S)
e.ellipse([(300-62)*S,(330-62)*S,(300+62)*S,(330+62)*S],fill=(240,206,120))
hill=lambda pts,col:e.polygon([(x*S,y*S) for x,y in pts],fill=col)
hill([(90,360)]+[(90+i*4.2,338-24*math.sin(i/100*math.pi*1.7+.3)) for i in range(101)]+[(510,520),(90,520)],(104,138,104)); hill([(90,400)]+[(90+i*4.2,368-26*math.sin(i/100*math.pi*1.2+1.5)) for i in range(101)]+[(510,520),(90,520)],(60,98,68))
for k,col in((0,(66,112,136)),(1,(120,164,180)),(2,(66,112,136)),(3,(120,164,180)),(4,(52,96,120))): hill([(90+i*4.2,420+k*15+5*math.sin(i*.34+k)) for i in range(101)]+[(510,540),(90,540)],col)
hill([(286,392),(292,300),(284,262),(300,280),(316,258),(309,302),(316,392),(332,402),(270,402)],(70,46,28))
for x,y,r in((300,236,56),(252,256,42),(348,256,42),(268,212,42),(332,212,42),(300,186,40),(230,276,26),(370,276,26)): e.ellipse([(x-r)*S,(y-r)*S,(x+r)*S,(y+r)*S],fill=(38,78,46))
for _ in range(260): a=rnd.random()*math.tau; q=rnd.random()**.5*92; x,y=300+math.cos(a)*q*1.02,232+math.sin(a)*q*.72; r=rnd.random()*7+4; e.ellipse([(x-r)*S,(y-r)*S,(x+r)*S,(y+r)*S],fill=rnd.choice([(52,98,54),(70,118,62),(44,88,50),(92,138,72)]))
m=Image.new('L',c.size,0); ImageDraw.Draw(m).ellipse([(300-190)*S,(300-190)*S,(300+190)*S,(300+190)*S],fill=255); c.paste(inner,(0,0),m); put('seal',c)
# ---- flags
c,d=reg('us',600,0,560,295,(236,232,224)); sh=295/13
for i in range(0,13,2): d.rectangle([0,i*sh*S,560*S,(i+1)*sh*S],fill=(168,28,44))
d.rectangle([0,0,224*S,sh*7*S],fill=(30,40,88))
def star(x,y,r,col): d.polygon([((x+math.sin(k*math.pi/5)*(r if k%2==0 else r*.39))*S,(y-math.cos(k*math.pi/5)*(r if k%2==0 else r*.39))*S) for k in range(10)],fill=col)
for r in range(9):
    for q in range(6 if r%2==0 else 5): star(224/12*(1+2*q+(r%2)),sh*7/10*(r+1),6.6,(245,243,238))
put('us',c)
c,d=reg('county',600,300,560,295,(28,62,50)); d.rectangle([0,0,560*S,14*S],fill=G); d.rectangle([0,281*S,560*S,295*S],fill=G); cs=Image.open(H+'/out/_seal.png') if 0 else None
c2=im.crop((0,0,600*S,600*S)).resize((230*S,230*S),Image.LANCZOS); m=Image.new('L',c2.size,0); ImageDraw.Draw(m).ellipse([2,2,230*S-2,230*S-2],fill=255); c.paste(c2,(165*S,32*S),m); put('county',c)
# ---- clock face (the hands are real parts)
c,d=reg('clock',1160,0,300,300,(243,237,222)); d.ellipse([4*S,4*S,296*S,296*S],outline=(40,34,28),width=3*S)
for i in range(60): a=i/60*math.tau; r0=138 if i%5 else 128; d.line([((150+math.sin(a)*r0)*S,(150-math.cos(a)*r0)*S),((150+math.sin(a)*143)*S,(150-math.cos(a)*143)*S)],fill=(30,26,22),width=(2 if i%5 else 6)*S)
for i in range(1,13): a=i/12*math.tau; ctext(d,150+math.sin(a)*106,150-math.cos(a)*106,['I','II','III','IIII','V','VI','VII','VIII','IX','X','XI','XII'][i-1],F('g',34,700),(28,24,20))
ctext(d,150,196,'Harlan County',F('g',15,500),(80,70,58)); put('clock',c)
# ---- the case list by the courtroom door
c,d=reg('cases',1160,300,420,300,(20,34,44)); d.rectangle([0,0,420*S,46*S],fill=(34,70,62)); d.text((16*S,8*S),"TODAY'S CASES",font=F('b',25),fill=(245,238,220)); d.text((300*S,13*S),'WED DEC 23',font=F('c',19),fill=(214,196,150))
for i,(t,n,r,s) in enumerate((('9:00','State, case 26-0417','Ctrm 1','JURY TRIAL'),('9:00','Small claims, first call','Ctrm 2','CALL'),('10:30','Estate hearing','Ctrm 2','HEARING'),('11:00','Traffic, morning list','Ctrm 2','CALL'),('1:15','State, case 26-0417','Ctrm 1','TRIAL, CONT.'),('2:00','Name change petitions','Ctrm 2','HEARING'),('3:30','Juror orientation','Rm J','ALL JURORS'))):
    y=56+i*34; d.rectangle([8*S,y*S,412*S,(y+30)*S],fill=(28,46,58) if i%2 else (24,40,50)); d.text((16*S,(y+3)*S),t,font=F('b',19),fill=(236,206,130)); d.text((72*S,(y+4)*S),n,font=F('c',20),fill=(232,236,236)); d.text((268*S,(y+4)*S),r,font=F('c',19),fill=(170,196,196)); d.text((326*S,(y+5)*S),s,font=F('c',17),fill=(150,210,170))
put('cases',c)
# ---- papers
def para(d,x,y,w,n,lh=9,f=None,col=(70,66,62)):
    for i in range(n):
        L=w*(rnd.uniform(.82,1) if (i+1)%5 else rnd.uniform(.3,.6)); xx=x
        while xx<x+L: q=rnd.uniform(6,24); d.rectangle([xx*S,(y+i*lh)*S,min(x+L,xx+q)*S,(y+i*lh+3)*S],fill=col); xx+=q+3.5
def sheet(n,x,y,w,h,title,bg=(246,242,232)):
    c,d=reg(n,x,y,w,h,bg); ctext(d,w/2,14,title,F('g',13,700),(30,28,26)); ctext(d,w/2,28,'Harlan County Circuit Court',F('g',9,500),(60,56,52)); para(d,14,42,w-28,int((h-56)/9)); return c,d
c,d=reg('legalpad',1160,600,150,210,(250,232,140)); d.rectangle([0,0,150*S,14*S],fill=(110,44,34)); [d.line([(0,(30+i*11)*S),(150*S,(30+i*11)*S)],fill=(150,180,200),width=S) for i in range(17)]; d.line([(24*S,14*S),(24*S,210*S)],fill=(214,120,110),width=S)
hf=F('g',12,500)
for i,t in enumerate(('light on the corner?','how far to window','2:17, ask again','who had the key','photo 4, check date','call clerk before 4')): d.text(((28+rnd.random()*4)*S,(18.5+i*22)*S),t,font=hf,fill=(36,46,96))
put('legalpad',c)
for n,x,t in(('paper1',1320,'Motion in Limine'),('paper2',1480,'Witness Statement'),('paper3',1640,'Exhibit List')): c,d=sheet(n,x,600,150,210,t); put(n,c)
c,d=reg('board',1590,0,280,300,(150,112,70)); npx=np.asarray(c,np.float32); npx=npx+np.random.RandomState(1).normal(0,13,npx.shape[:2])[...,None]; c=Image.fromarray(npx.clip(0,255).astype(np.uint8)); d=ImageDraw.Draw(c)
for x,y,w,h,bg,t in((10,10,76,98,(248,244,234),'JUROR PARKING'),(96,14,70,60,(250,226,130),'Lost: one glove'),(176,8,94,120,(248,246,240),'COURT HOLIDAYS'),(12,120,72,92,(214,232,238),'LEGAL AID, ROOM 6'),(94,84,74,100,(250,248,242),'NOTICE OF SALE'),(180,140,88,70,(246,214,204),'QUIET PLEASE'),(20,222,96,66,(250,248,240),'BUS TIMES'),(128,196,80,94,(228,240,214),'BLOOD DRIVE JAN 9')):
    a=Image.new('RGBA',(w*S,h*S),(*bg,255)); q=ImageDraw.Draw(a); q.text((5*S,4*S),t,font=F('c',11),fill=(40,34,30)); para(q,5,20,w-10,int((h-26)/7),7,col=(110,104,98)); a=a.rotate(rnd.uniform(-3,3),expand=True,resample=Image.BICUBIC); c.paste(a,(x*S,y*S),a); d.ellipse([(x+w/2-3)*S,(y+3)*S,(x+w/2+3)*S,(y+9)*S],fill=rnd.choice([(180,40,40),(40,80,150),(220,180,60)]))
put('board',c)
# ---- signs on plates
def plate(n,x,y,w,h,t,sz,bg=(38,34,28),fg=(232,204,140),f='g',wt=600): c,d=reg(n,x,y,w,h,bg); d.rectangle([3*S,3*S,(w-3)*S,(h-3)*S],outline=fg,width=S); ctext(d,w/2,h/2,t,F(f,sz,wt),fg); put(n,c)
for i,(n,t) in enumerate((('p_ct1','COURTROOM 1'),('p_ct2','COURTROOM 2'),('p_jury','JURY ROOM'),('p_clerk','CLERK OF COURT'),('p_chambers','CHAMBERS'),('p_records','RECORDS'))): plate(n,1870,i*36,178,34,t,18)
c,d=reg('exit',1870,216,178,84,(16,96,58)); ctext(d,89,40,'EXIT',F('b',62),(240,255,244)); put('exit',c)
c,d=reg('rules',1590,300,220,300,(246,242,230)); d.rectangle([0,0,220*S,48*S],fill=(34,62,52)); ctext(d,110,24,'BEFORE YOU GO IN',F('b',21),(246,236,206))
for i,t in enumerate(('Empty your pockets','Bags on the table','Phones off in court','No food past the rail','No pictures inside','Ask us anything')): d.ellipse([16*S,(70+i*37)*S,(30)*S,(84+i*37)*S],fill=(176,132,62)); d.text((40*S,(62+i*37)*S),t,font=F('c',23),fill=(40,38,34))
put('rules',c)
c,d=reg('tag',1820,300,110,150,(236,206,130)); d.text((8*S,6*S),'EVIDENCE',font=F('b',19),fill=(150,30,30)); [d.line([(8*S,(46+i*17)*S),(102*S,(46+i*17)*S)],fill=(90,70,40),width=S) for i in range(6)]; d.text((10*S,30*S),'No.  4',font=F('g',13,600),fill=(40,40,90)); put('tag',c)
c,d=reg('monitor',1820,455,228,140,(228,232,232)); d.rectangle([0,0,228*S,16*S],fill=(40,72,88)); d.text((6*S,2*S),'Clerk of Court  |  Record',font=F('c',11),fill=(240,240,236)); d.rectangle([0,16*S,56*S,140*S],fill=(206,214,216)); para(d,6,24,44,10,11,col=(96,110,116)); para(d,64,26,154,11,10,col=(90,94,98)); put('monitor',c)
c,d=reg('spines',1800,600,248,100,(60,34,26)); x=0
while x<248: w=rnd.choice([11,13,15,18]); col=rnd.choice([(110,40,34),(44,66,54),(150,110,64),(52,58,84),(170,140,96),(90,58,40)]); d.rectangle([x*S,0,(x+w)*S-1,100*S],fill=col); [d.rectangle([(x+1)*S,y*S,(x+w-1)*S,(y+2)*S],fill=(214,178,96)) for y in(12,30,82)]; d.rectangle([(x+2)*S,16*S,(x+w-2)*S,28*S],fill=tuple(int(v*.55) for v in col)); d.line([(x*S,0),(x*S,100*S)],fill=(20,14,12),width=S); x+=w
put('spines',c)
c,d=reg('whiteboard',1800,705,248,130,(244,246,244)); fw=F('g',15,600)
for x,y,t,col in((12,8,'1. Did it happen?',(40,60,120)),(12,32,'2. Was it this person?',(40,60,120)),(12,56,'3. Did they mean to?',(40,60,120)),(150,34,'window??',(170,50,44)),(140,86,'7 - 5',(40,40,44)),(20,94,'lunch: 12:30',(60,110,70))): d.text((x*S,y*S),t,font=fw,fill=col)
d.arc([140*S,26*S,216*S,60*S],10,370,fill=(170,50,44),width=S*2); put('whiteboard',c)
c,d=reg('direct',1460,0,130,300,(14,16,15)); d.text((65*S,14*S),'DIRECTORY',font=F('g',17,600),fill=(226,206,150),anchor='mm')
for i,(a_,b_) in enumerate((('Courtroom 1','1'),('Courtroom 2','1'),('Clerk of Court','1'),('Records','1'),('Security','1'),('Jury Room','1'),('Law Library','2'),('Legal Aid','2'),('Commissioners','2'),('Marriage Licenses','2'),('Treasurer','2'),('Judge\'s Chambers','1'),('Boiler Room','B'))): d.text((9*S,(38+i*19.5)*S),a_,font=F('g',11.5,500),fill=(236,232,220),anchor='lm'); d.text((121*S,(38+i*19.5)*S),b_,font=F('g',11.5,500),fill=(236,232,220),anchor='rm')
put('direct',c)
# ---- two paintings of the county, made of soft layers of hills
def paint(n,x,y,w,h,seed,dusk):
    r=np.random.RandomState(seed); a=np.zeros((h*S,w*S,3)); Y,X=np.mgrid[0:h*S,0:w*S]/(h*S); sky0,sky1=(np.array((.52,.62,.68)),np.array((.92,.82,.62))) if not dusk else (np.array((.42,.48,.58)),np.array((.90,.66,.42))); t=np.clip(Y/.55,0,1)[...,None]; a[:]=sky0*(1-t)+sky1*t
    for k in range(7): cy=.06+.34*r.rand(); cx=r.rand()*w/h; a+=(np.exp(-(((X-cx)/.35)**2+((Y-cy)/.03)**2))*.22)[...,None]*np.array((1,.95,.85))
    for i in range(6):
        b=.42+i*.085; ph=r.rand(5)*6; ln=b+sum(np.sin(X*(2.2+k*2.7)+ph[k])*(.045/(k+1)) for k in range(5)); k=i/5; col=np.array((.52,.58,.60))*(1-k)+np.array((.24,.30,.14) if i<5 else (.34,.27,.12))*k; m=Y>ln; tex=1+(r.rand(h*S,w*S)-.5)*.12+.16*np.sin(X*90+Y*40+ph[0]*9)*k; a=np.where(m[...,None],col*tex[...,None]*(1.12-.5*np.clip(Y-ln,0,.4))[...,None],a)
    rv=np.abs(X-(.9+.35*np.sin(Y*7)))<(Y-.62)*.30; a=np.where((rv&(Y>.62))[...,None],np.array((.66,.72,.70))*(1.05-.3*Y)[...,None],a)
    for _ in range(60): cx,cy=r.rand()*w/h,.60+r.rand()*.32; q=.012+.05*(cy-.55); m=((X-cx)/q)**2+((Y-cy)/(q*1.25))**2<1; a[m]=np.array((.16,.22,.09))*(.8+.5*r.rand())
    c=Image.fromarray((np.clip(a*np.array((1,.97,.88)),0,1)*255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(1.6)).filter(ImageFilter.ModeFilter(5)); R[n]=[x,y,w,h]; im.paste(c,(x*S,y*S))
paint('hills1',0,605,560,340,5,False); paint('hills2',565,605,560,340,9,True)
# ---- what you see through the courtroom windows: sky and the tops of trees, out of focus
R['view']=[1130,840,918,184]; r=np.random.RandomState(6); w,h=918,184; Y,X=np.mgrid[0:h,0:w].astype(np.float32); t=(Y/h)[...,None]; a=np.array((.56,.72,.90))*(1-t)+np.array((.90,.93,.95))*t; v=Image.fromarray((a*255).astype(np.uint8)); d=ImageDraw.Draw(v)
for k in range(12): cx,cy=r.rand()*w,20+r.rand()*70; [d.ellipse([cx+q*16-26-r.rand()*20,cy-9-r.rand()*8,cx+q*16+26+r.rand()*20,cy+9+r.rand()*8],fill=(246,247,247)) for q in range(-2,3)]
v=v.filter(ImageFilter.GaussianBlur(3)); d=ImageDraw.Draw(v)
for k in range(90): cx=r.rand()*w; cy=h-26-r.rand()*26-10*math.sin(cx*.021); q=9+r.rand()*17; t=.86+.2*r.rand(); d.ellipse([cx-q,cy-q*.8,cx+q,cy+q],fill=(int(158*t),int(154*t),int(150*t)))   # bare trees far off
v=v.filter(ImageFilter.GaussianBlur(4)); d=ImageDraw.Draw(v); x=-10
while x<w:   # the old shops across the street
    bw=62+r.rand()*70; bh=24+r.rand()*30; t=[(150,98,78),(176,150,120),(128,84,70),(186,172,148),(142,110,90)][r.randint(5)]; y0=h-bh; d.rectangle([x,y0,x+bw,h],fill=t); d.rectangle([x-1,y0-4,x+bw+1,y0],fill=tuple(int(c*.72+60) for c in t)); d.rectangle([x,y0,x+bw,y0+1.5],fill=tuple(int(c*.6) for c in t))
    m=int(bw//17); [d.rectangle([x+(i+.5)*bw/m-3.2,y0+8,x+(i+.5)*bw/m+3.2,y0+19],fill=(64,70,80)) for i in range(m)]; r.rand()>.5 and d.rectangle([x+bw*.7,y0-13,x+bw*.7+8,y0-3],fill=(128,86,72)); x+=bw+(0 if r.rand()>.25 else 16)
def twig(x,y,a,l,q):
    x2,y2=x+math.cos(a)*l,y-math.sin(a)*l; d.line([(x,y),(x2,y2)],fill=(112,100,90) if q>1.5 else (134,124,116),width=max(1,int(q+.5)))
    if l>4.5: [twig(x2,y2,a+e+r.normal()*.12,l*(.66+.14*r.rand()),q*.66) for e in((-.45,.42) if r.rand()>.35 else (-.6,.02,.55))]
for cx in(70,205,372,520,668,842): twig(cx+r.rand()*30,h,math.pi/2+r.normal()*.05,30+r.rand()*9,5.2)
v=v.filter(ImageFilter.GaussianBlur(1.5)).resize((w*S,h*S),Image.LANCZOS); im.paste(v,(1130*S,840*S))
im=im.resize((2048,1024),Image.LANCZOS); im.save(O+'signs.webp',quality=82,method=6); im.save(H+'/out/signs.png'); json.dump(R,open(H+'/out/signs.json','w')); print(os.path.getsize(O+'signs.webp')//1024,'KB',len(R))
