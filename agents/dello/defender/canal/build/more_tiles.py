# More pictures for the land behind the street: grass (the same one the courthouse uses), bare trees, a spruce, a far line of trees, faded wall signs, two small signs.
import sys,os,json,math,random; H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H); from art import *
O=H+'/../../site/lab/the-defender-3d/a/canal/'; TX=H+'/../tex/'; lin=lambda a:np.where(a<=.04045,a/12.92,((a+.055)/1.055)**2.4)
g=Image.open(H+'/../../site/lab/the-defender-3d/a/house/grass.webp').convert('RGB'); g.save(O+'grass.webp',quality=70,method=6); MEAN=[round(float(v),4) for v in lin(np.asarray(g,float)/255).mean((0,1))]
N=1024; A=np.zeros((N,N,4)); R={}
def grow(seed,kind):
    """a bare tree as line pieces [(x0,z0,x1,z1,r0,r1,depth)], about 1 tall"""
    r=random.Random(seed); L=[]; V=lambda *a:np.array(a,float); nz=lambda v:v/np.linalg.norm(v)
    def limb(p,d,ln,R0,lev):
        n=(5,4,3,2,2,1)[lev]; q=p; D=d; R1=R0*(.62,.5,.45,.4,.4,.4)[lev]; pts=[p]; ds=[d]
        for i in range(n):
            D=nz(D+V(r.uniform(-1,1),r.uniform(-1,1),r.uniform(-.4,.9 if lev<3 else .5))*(.05,.13,.18,.22,.26,.3)[lev]); o=q; q=q+D*ln/n; a,b=R0+(R1-R0)*i/n,R0+(R1-R0)*(i+1)/n; L.append((o[0],o[2],q[0],q[2],a,b,q[1])); pts.append(q); ds.append(D)
        if lev>=5: return
        m=(6,5,5,5,4)[lev]
        for i in range(m):
            t=(.42 if lev==0 else .22)+(.98-(.42 if lev==0 else .22))*(i+r.uniform(.2,.8))/m; j=min(n-1,int(t*n)); a=pts[j]+(pts[j+1]-pts[j])*(t*n-j); an=i*2.4+r.uniform(-.6,.6); e=ds[j]; s=nz(np.cross(e,V(0,0,1) if abs(e[2])<.9 else V(1,0,0))); c=np.cross(e,s); u=nz(e*(.80 if lev else .62)+(s*math.cos(an)+c*math.sin(an))*(.75 if kind else .62)+V(0,0,.22)); limb(a,u,ln*r.uniform(.50,.74)*(1-.25*t if lev else 1),(R0+(R1-R0)*t)*.60,lev+1)
        limb(pts[-1],ds[-1],ln*.62,R1*.95,lev+1)
    limb(V(0,0,0),V(0,0,1),.40 if not kind else .34,.0165,0); return L
def treepic(seed,kind,S=512):
    k=4; L=grow(seed,kind); xs=[v for q in L for v in(q[0],q[2])]; zs=[v for q in L for v in(q[1],q[3])]; x0,x1,z1=min(xs),max(xs),max(zs); sc=min((S-6)/(x1-x0),(S-4)/z1); cx=(x0+x1)/2; im=Image.new('L',(S*k,S*k),0); sh=Image.new('L',(S*k,S*k),128); d=ImageDraw.Draw(im); e=ImageDraw.Draw(sh); P=lambda x,z:((S/2+(x-cx)*sc)*k,(S-1-z*sc)*k)
    for a,b,c,z,r0,r1,dp in sorted(L,key=lambda q:q[6]):
        w=max(1.9,2*r0*sc*k); p,q=P(a,b),P(c,z); d.line([p,q],fill=255 if w>2.6 else 215,width=int(round(w))); 
        if w>5: d.ellipse((q[0]-w/2*r1/r0,q[1]-w/2*r1/r0,q[0]+w/2*r1/r0,q[1]+w/2*r1/r0),fill=255)
        g_=int(128+40*max(-1,min(1,dp*4))); e.line([p,q],fill=g_,width=int(round(w))+3)
        if w>8: e.line([(p[0]-w*.22,p[1]),(q[0]-w*.22,q[1])],fill=min(255,g_+46),width=int(w*.3))
    a=np.asarray(im.resize((S,S),Image.BOX),float)/255; s=np.asarray(sh.resize((S,S),Image.BOX),float)/128; n=noise(S,S,9,seed,3)
    return np.dstack([np.clip(c*s*(.86+.28*n),0,255) for c in(118,104,88)]+[a*255])
def spruce(seed,w=256,h=512):
    r=random.Random(seed); k=3; im=Image.new('RGBA',(w*k,h*k),(38,54,40,0)); d=ImageDraw.Draw(im); 
    d.line([(w*k/2,h*k),(w*k/2,h*k*.1)],fill=(62,50,40,255),width=7*k)
    for i in range(2300):
        t=r.random()**.72; y=h*k*(.02+.95*t); R=w*k*.47*(t**.86)*(.72+.28*abs(math.sin(t*34)))+3; a=r.uniform(-1,1); x=w*k/2+R*a; ln=R*.16+9*k; sg=1 if a>0 else -1; c=r.uniform(.6,1.25)*(1-.32*abs(math.sin(t*34+1.2))); col=(int(40*c),int(60*c),int(44*c),255)
        for j in range(5): dx=sg*ln*r.uniform(.4,1); dy=ln*r.uniform(.05,.55); d.line([(x,y),(x+dx*.6,y+dy)],fill=col,width=int(1.5*k))
    q=np.asarray(im.resize((w,h),Image.LANCZOS),float).copy(); q[...,:3]=np.where(q[...,3:]>8,q[...,:3],(40,58,43)); return q
def line_of_trees(w=768,h=180):
    """a far wood in winter: a soft grey-brown haze of twigs with a few evergreens"""
    r=random.Random(4); k=3; im=Image.new('L',(w*k,h*k),0); d=ImageDraw.Draw(im); C=Image.new('RGB',(w*k,h*k),(104,94,86)); e=ImageDraw.Draw(C)
    for i in range(150):
        x=r.uniform(0,w*k); H_=h*k*r.uniform(.5,.96); ev=r.random()<.16
        for off in(-w*k,0,w*k):
            X=x+off
            if ev: d.polygon([(X,h*k-H_*.92),(X-H_*.17,h*k),(X+H_*.17,h*k)],fill=255); e.polygon([(X,h*k-H_*.92-4),(X-H_*.17-4,h*k),(X+H_*.17+4,h*k)],fill=(58,72,58))
            else:
                R=H_*r.uniform(.26,.36); c=r.uniform(.8,1.12); e.ellipse((X-R*1.1,h*k-H_*1.04,X+R*1.1,h*k),fill=(int(108*c),int(96*c),int(86*c))); rr=random.Random(i); d.line([(X,h*k),(X,h*k-H_*.4)],fill=255,width=int(H_*.035)+1)
                for j in range(95): a=rr.uniform(.12,math.pi-.12); l=R*rr.uniform(.6,1.2); bx,by=X+rr.uniform(-.25,.25)*R,h*k-H_*rr.uniform(.34,.52); d.line([(bx,by),(bx+math.cos(a)*l,by-math.sin(a)*l*1.35)],fill=rr.randint(120,230),width=k)
    a=np.asarray(im.filter(ImageFilter.GaussianBlur(k*.8)).resize((w,h),Image.BOX),float); a=np.clip(a*1.25,0,255); a[int(h*.80):]=np.maximum(a[int(h*.80):],np.linspace(80,255,h-int(h*.80))[:,None]); return np.dstack([np.asarray(C.filter(ImageFilter.GaussianBlur(k*2)).resize((w,h),Image.BOX),float),a])
def ghost(top,mid,low,w,h,panel,ink,seed):
    """old paint on brick. It only makes the wall lighter: colour = how much lighter, black = the bare wall"""
    im=Image.new('RGB',(w*2,h*2),panel); d=ImageDraw.Draw(im); d.rectangle((14,14,w*2-15,h*2-15),outline=ink,width=7); text(d,(w,h*.36),top,int(h*.30),ink,'c',track=.12); text(d,(w,h*1.02),mid,int(h*.74),ink,'c',track=.06); text(d,(w,h*1.66),low,int(h*.27),ink,'c',track=.10)
    a=np.asarray(im.resize((w,h),Image.LANCZOS),float); n=noise(h,w,60,seed,4); m=noise(h,w,6,seed+5,2); bed=np.ones((h,w)); yy,xx=np.mgrid[:h,:w]; course=8.5; row=(yy/course).astype(int); bed[(yy%course)<1.3]=.35; bed[((xx+(row%2)*11)%22)<1.3]=.5
    a*=(ss(.16,.62,n)*(.55+.6*m)*bed)[...,None]; e=np.minimum(np.minimum(xx,w-1-xx),np.minimum(yy,h-1-yy)); a*=np.clip(e/6,0,1)[...,None]; return np.dstack([a,np.full((h,w),255.)])
def small(lines,w,h,bg,fg,px):
    im=Image.new('RGB',(w*2,h*2),bg); d=ImageDraw.Draw(im); d.rectangle((9,9,w*2-10,h*2-10),outline=fg,width=5)
    for i,(s,p) in enumerate(lines): text(d,(w,h*2*(i+.5+.18*(1 if len(lines)>1 else 0)*(1-2*i/(max(1,len(lines)-1))))/len(lines)),s,int(p*2),fg,'c',track=.05)
    a=np.asarray(im.resize((w,h),Image.LANCZOS),float); a*=(1-.10*ss(.5,.8,noise(h,w,40,3,4)))[...,None]; return np.dstack([a,np.full((h,w),255.)])
def put(n,x,y,a): h,w=a.shape[:2]; A[y:y+h,x:x+w]=a; R[n]=[x,y,w,h]
put('tree1',0,0,treepic(5,0)); put('tree2',512,0,treepic(23,1)); put('spruce',0,512,spruce(2)); put('wood',256,512,line_of_trees())
put('ghost1',256,692,ghost('HARLAN COUNTY','DAIRY','FRESH MILK TO YOUR DOOR',512,150,(24,30,36),(150,142,122),7)); put('ghost2',256,842,ghost('CANAL HOUSE','HOTEL','ROOMS BY THE DAY OR WEEK',512,150,(44,26,18),(150,138,108),11))
put('grass',768,692,small([('NEW GRASS',34),('Please keep off',24)],256,130,(238,234,220),(38,74,48),30)); put('closed',768,822,small([('ROAD CLOSED',34)],256,64,(236,232,222),(24,24,26),34)); put('grain',768,976,small([('HARLAN GRAIN CO.',30)],256,48,(152,147,134),(58,62,60),35)); put('harlan',768,886,small([('HARLAN',62)],256,90,(196,204,204),(40,58,74),62))
im=Image.fromarray(np.clip(A,0,255).round().astype(np.uint8),'RGBA'); im.save(TX+'more.png'); im.save(O+'more.webp',quality=82,method=6,exact=True,alpha_quality=80); json.dump(dict(size=[N,N],R=R,grass=MEAN),open(TX+'more.json','w')); print('more',os.path.getsize(O+'more.webp')//1024,'KB grass',os.path.getsize(O+'grass.webp')//1024,'KB',MEAN)
P=Image.new('RGB',(N,N),(150,172,196)); P.paste(im.convert('RGB'),(0,0),im.split()[3]); P.save(H+'/../../out/more.jpg',quality=88)
