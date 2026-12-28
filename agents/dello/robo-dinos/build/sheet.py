# The sheet of lettering, the cockpit screens and the small repeating metal, leather and wood pictures. Plain python.
import numpy as np, json, math, os
from PIL import Image, ImageDraw, ImageFont, ImageFilter
O='C:/Users/lilli/AI-Shared/agents/dello/robo-dinos/out/tex/'; os.makedirs(O,exist_ok=True)
F=lambda s,f='bahnschrift.ttf': ImageFont.truetype('C:/Windows/Fonts/'+f,s)
W,H=2048,1024; im=Image.new('RGBA',(W,H),(235,228,210,0)); d=ImageDraw.Draw(im); cells={}
INK=(238,232,216,255); DK=(20,20,22,255); RED=(190,40,20,255); YL=(235,175,25,255)
def cell(n,x,y,w,h): cells[n]=[x/W,y/H,(x+w)/W,(y+h)/H]; return x,y,w,h
def text(n,x,y,w,h,lines,size,col=INK,f='bahnschrift.ttf',box=None):
    cell(n,x,y,w,h)
    if box: d.rounded_rectangle([x+4,y+4,x+w-5,y+h-5],14,outline=col,width=box)
    ft=F(size,f); tot=len(lines)*size*1.12; yy=y+(h-tot)/2
    for l in lines: b=d.textlength(l,font=ft); d.text((x+(w-b)/2,yy),l,font=ft,fill=col); yy+=size*1.12
text('01',0,0,420,340,['01'],330,f='impact.ttf'); text('02',430,0,420,340,['02'],330,f='impact.ttf'); text('03',0,690,420,334,['03'],320,f='impact.ttf'); text('hb',860,0,760,170,['HEARTBEAT','OBSERVATORY'],78,f='impact.ttf'); text('fw',860,180,760,60,['FORT WAYNE, INDIANA'],46)
text('nostep',0,350,300,120,['NO STEP'],64,box=6); text('lift',310,350,260,120,['LIFT HERE'],48,box=5); text('keep',580,350,420,120,['KEEP CLEAR','HALVES SWING OPEN'],38,YL,box=5); text('open',1010,350,360,120,['PULL TO OPEN'],48,RED,box=5); text('fluid',1380,350,300,120,['HYD FLUID','ONLY'],42,box=4); text('ser',860,250,760,60,['UNIT 7337  /  WALKER CLASS'],44); text('ser2',860,300,500,50,['UNIT 7338  /  FLYER CLASS'],36)
x,y,w,h=cell('haz',0,480,1000,70); 
for i in range(-2,26): d.polygon([(x+i*44,y+h),(x+i*44+22,y+h),(x+i*44+62,y),(x+i*44+40,y)],fill=YL)
d.rectangle([x+w,y,x+w+60,y+h],fill=(0,0,0,0)); d.rectangle([x,y,x+w,y+4],fill=(0,0,0,0))
x,y,w,h=cell('arrow',1010,480,200,70); d.polygon([(x+10,y+25),(x+120,y+25),(x+120,y+5),(x+190,y+35),(x+120,y+65),(x+120,y+45),(x+10,y+45)],fill=INK)
x,y,w,h=cell('ring',1230,480,200,200); d.ellipse([x+8,y+8,x+192,y+192],outline=RED,width=12); d.line([x+100,y+30,x+100,y+170],fill=RED,width=10); d.line([x+30,y+100,x+170,y+100],fill=RED,width=10)
x,y,w,h=cell('tally',0,560,400,120); 
for i in range(9): d.polygon([(x+16+i*42,y+100),(x+30+i*42,y+20),(x+44+i*42,y+100)],fill=INK)
x,y,w,h=cell('heart',1450,480,240,200); pts=[]
for i in range(60): t=i/60*2*math.pi; pts.append((x+120+6.2*16*math.sin(t)**3,y+92-6.0*(13*math.cos(t)-5*math.cos(2*t)-2*math.cos(3*t)-math.cos(4*t))))
d.polygon(pts,fill=RED); d.line([(x+10,y+100),(x+70,y+100),(x+90,y+50),(x+115,y+150),(x+140,y+70),(x+155,y+100),(x+230,y+100)],fill=INK,width=10,joint='curve')
a=np.asarray(im).astype(float); rng=np.random.default_rng(3)
def noise(h,w,s,seed=0,wrap=True):
    r=np.random.default_rng(seed); o=np.zeros((h,w)); amp=1; tot=0
    while s>=2:
        gh,gw=max(1,round(h/s)),max(1,round(w/s)); g=r.random((gh,gw)); yi=np.arange(h)*gh/h; xi=np.arange(w)*gw/w; y0=yi.astype(int); x0=xi.astype(int); fy=(yi-y0)[:,None]; fx=(xi-x0)[None]; fy=fy*fy*(3-2*fy); fx=fx*fx*(3-2*fx); A=g[y0%gh][:,x0%gw]; B=g[y0%gh][:,(x0+1)%gw]; C=g[(y0+1)%gh][:,x0%gw]; D=g[(y0+1)%gh][:,(x0+1)%gw]
        o+=amp*((A*(1-fx)+B*fx)*(1-fy)+(C*(1-fx)+D*fx)*fy); tot+=amp; amp*=.55; s/=2
    return o/tot
n=noise(H,W,40,7); a[...,3]*=np.clip((n-.27)*10,0,1)*.94; Image.fromarray(a.astype('uint8')).save(O+'decals.png'); json.dump(cells,open(O+'cells.json','w'))
# screens
s=Image.new('RGB',(768,256),(2,8,12)); d=ImageDraw.Draw(s); C=(70,220,235); O2=(255,150,40)
for k in range(3):
    x=k*256; d.rectangle([x+6,6,x+249,249],outline=(20,70,80),width=2)
    if k==1:
        for r in(28,56,84): d.ellipse([x+128-r,132-r,x+128+r,132+r],outline=(24,90,100),width=2)
        d.line([x+128,40,x+128,224],fill=(24,90,100)); d.line([x+36,132,x+220,132],fill=(24,90,100)); d.polygon([(x+128,118),(x+138,144),(x+118,144)],fill=C); d.pieslice([x+44,48,x+212,216],-120,-80,fill=(16,60,66)); [d.ellipse([x+px-4,py-4,x+px+4,py+4],fill=O2) for px,py in((90,84),(170,98),(150,60))]; d.text((x+14,12),'SCAN',font=F(22),fill=C)
    elif k==0:
        d.text((x+14,12),'LEGS',font=F(22),fill=C)
        for i in range(6): v=[.9,.82,.88,.61,.93,.77][i]; d.rectangle([x+20,52+i*31,x+236,70+i*31],outline=(24,90,100)); d.rectangle([x+22,54+i*31,x+22+212*v,68+i*31],fill=C if v>.7 else O2)
    else:
        d.text((x+14,12),'HEART',font=F(22),fill=C); p=[]
        for i in range(220): t=i%74; q=0 if t<28 else -14 if t<32 else 62 if t<37 else -26 if t<42 else 0 if t<54 else 12*math.sin((t-54)/14*math.pi) if t<68 else 0; p.append((x+18+i,150-q))
        d.line(p,fill=O2,width=3); d.text((x+18,196),'7337',font=F(36),fill=C)
s.save(O+'screens.jpg',quality=90)
# repeating pictures, 512 across
N=512
def nrmmap(h,k): gx=np.roll(h,-1,1)-np.roll(h,1,1); gy=np.roll(h,-1,0)-np.roll(h,1,0); n=np.dstack([-gx*k,gy*k,np.ones_like(h)]); n/=np.linalg.norm(n,axis=2,keepdims=True); return Image.fromarray(((n*.5+.5)*255).astype('uint8'))
def orm(ao,r,m): return Image.fromarray((np.clip(np.dstack([np.broadcast_to(ao,r.shape),r,np.broadcast_to(m,r.shape)]),0,1)*255).astype('uint8'))
def scr(count,seed,l=(20,160),depth=1.):
    im=Image.new('L',(N*3,N*3),0); d=ImageDraw.Draw(im); r=np.random.default_rng(seed)
    for _ in range(count):
        x,y=r.random(2)*N+N; an=r.random()*math.pi if r.random()<.5 else r.normal(.3,.25); L=r.uniform(*l); v=int(r.uniform(60,255)); q=(x,y,x+math.cos(an)*L,y+math.sin(an)*L)
        for ox in(-N,0,N):
            for oy in(-N,0,N): d.line([q[0]+ox,q[1]+oy,q[2]+ox,q[3]+oy],fill=v,width=1 if r.random()<.85 else 2)
    return np.asarray(im)[N:2*N,N:2*N]/255.*depth
g=noise(N,N,128,1); f=noise(N,N,32,2); sm=noise(N,N,10,3); sc=scr(150,4)
al=np.clip(.80+.30*(g-.5)+.14*(f-.5)-.30*np.clip((noise(N,N,90,9)-.60)*5,0,1)+.18*sc,0,1); Image.fromarray((np.dstack([al,al*.985,al*.965])*255).astype('uint8')).save(O+'metal_a.jpg',quality=88)
orm(1.,.62+.55*(g-.5)+.35*(f-.5)+.20*(sm-.5)-.10*sc+.35*np.clip((noise(N,N,90,9)-.60)*5,0,1),1-.55*np.clip((noise(N,N,90,9)-.63)*6,0,1)).save(O+'metal_o.jpg',quality=88); nrmmap(g*3+f*1.0+sm*.35-sc*.22,.9).save(O+'metal_n.jpg',quality=90)
# inside paint: panels, rivets, scuffs
yy,xx=np.mgrid[0:N,0:N]; h=np.zeros((N,N)); 
for q in(0,256): h-=np.exp(-((xx-q+N/2)%N-N/2)**2/5.)*1.5
for q in(128,): h-=np.exp(-((yy-q+N/2)%N-N/2)**2/5.)*1.5
for q in(0,256):
    for k in range(0,N,32):
        for o in(-14,14): D=((xx-q-o+N/2)%N-N/2)**2+((yy-k-16+N/2)%N-N/2)**2; h+=np.clip(1.25-D/9,0,1)*1.2
chip=np.clip((noise(N,N,60,12)-.66)*10,0,1); gr=noise(N,N,100,13); al=np.clip(.93+.10*(gr-.5)+.05*(f-.5)-.12*sc*.6+.16*np.minimum(h,0)/1.5,0,1); c=np.dstack([al*.80,al*.82,al*.72])*(1-chip[...,None])+np.array([.42,.41,.39])*chip[...,None]; Image.fromarray((np.clip(c,0,1)*255).astype('uint8')).save(O+'inner_a.jpg',quality=88); orm(1.,.52+.3*(gr-.5)-.12*sc+.1*chip,chip*.9).save(O+'inner_o.jpg',quality=88); nrmmap(h*1.1+gr*1.5+f*.4-chip*.6,.8).save(O+'inner_n.jpg',quality=90)
# leather and heavy cloth
v=np.zeros((N,N)); r=np.random.default_rng(20); P=r.random((900,2))*N; D1=np.full((N,N),1e9); D2=D1.copy()
for p in P: q=((xx-p[0]+N/2)%N-N/2)**2+((yy-p[1]+N/2)%N-N/2)**2; m=q<D1; D2=np.where(m,D1,np.minimum(D2,q)); D1=np.where(m,q,D1)
cr=np.clip((np.sqrt(D2)-np.sqrt(D1))/3.2,0,1); al=np.clip(.74+.22*cr+.22*(gr-.5)+.10*(f-.5),0,1); Image.fromarray((np.dstack([al]*3)*255).astype('uint8')).save(O+'cloth_a.jpg',quality=88); orm(1.,.74-.10*cr+.18*(gr-.5),0.).save(O+'cloth_o.jpg',quality=88); nrmmap(cr*1.6+gr*1.5,.8).save(O+'cloth_n.jpg',quality=90)
# wood
st=noise(N,N,64,30); g2=np.zeros((N,N)); x2=(xx/N*2*math.pi); w_=noise(N,N,200,31)*26; g2=.5+.5*np.sin((yy+w_)/N*2*math.pi*22+2*np.sin(x2)); fine=np.repeat(noise(N,1,4,33),N,1)*.6+np.asarray(Image.fromarray((noise(N,N,6,34)*255).astype('uint8')).resize((N*1,N)).filter(ImageFilter.BoxBlur(9)))/255.*.4
al=np.clip(.62+.20*(g2-.5)+.55*(fine-.5)+.2*(st-.5),0,1); Image.fromarray((np.clip(np.dstack([al*.62,al*.42,al*.26])*1.25,0,1)*255).astype('uint8')).save(O+'wood_a.jpg',quality=88); orm(1.,.66+.25*(fine-.5),0.).save(O+'wood_o.jpg',quality=88); nrmmap(fine*3+g2*.6,.8).save(O+'wood_n.jpg',quality=90)
print('sheets',len(os.listdir(O)))
