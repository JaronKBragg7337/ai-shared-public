# The news studio: the curved anchor desk of our own show, redrawn with a real back, edges and things on it; a swivel chair, a weather screen on wheels, a studio light, lit panels. No people.
#   blender -b --python c_studio.py -- <ids>
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); import b_violin as BV; from b_violin import *; import l3_common as LC
F_='C:/Users/lilli/AI-Shared/agents/dello/defender/house/fonts/'; T_=SH.TMP+'/'
MT.update({'white':((.83,.84,.85),.16,0,0,0),'gloss':((.0075,.0085,.0115),.09,0,0,0),'matte':((.022,.023,.026),.55,0,0,0),'satin':((.030,.031,.035),.34,0,0,0),'chrome':((.80,.82,.85),.13,0,0,1),'alu':((.55,.56,.58),.34,0,0,1),'rubber':((.018,.018,.019),.75,0,0,0),'redtrim':((.42,.012,.020),.35,0,0,0),'mugw':((.86,.86,.84),.14,0,0,0),'coffee':((.035,.014,.006),.08,0,0,0),
 'leath':((.060,.058,.062),.38,HPIC+'leat.webp',1/.30,0,dict(n=HPIC+'leat_n.webp',ns=.42)),'ledblue':((.10,.34,1.),.4,0,0,0,dict(e=1.)),'ledred':((1.,.055,.10),.4,0,0,0,dict(e=1.)),'band':((1,1,1),.25,T_+'band.png',1,0,dict(e=.85,ext=True)),'wx':((1,1,1),.18,T_+'wx.png',1,0,dict(e=.75,ext=True)),'script':((1,1,1),.8,T_+'script.png',1,0,dict(ext=True)),'tablet':((1,1,1),.12,T_+'tablet.png',1,0,dict(e=.7,ext=True)),'badge':((1,1,1),.2,T_+'badge.png',1,0,dict(ext=True)),'lens':((1.,.86,.62),.2,0,0,0,dict(e=1.)),'paint':((.036,.037,.041),.48,0,0,0),'knob':((.38,.012,.016),.3,0,0,0)})
def pics():
    """everything written or drawn on the studio's screens and papers, drawn here"""
    SH._py(r"""
import sys,math,numpy as np; from PIL import Image,ImageDraw,ImageFont,ImageFilter
F,T=sys.argv[1:]; fn=lambda s,w=700,c=True: (lambda f:(f.set_variation_by_axes([w]) if hasattr(f,'set_variation_by_axes') else 0,f)[1])(ImageFont.truetype(F+('barlow-condensed.ttf' if c else 'barlow.ttf'),s))
def font(s,w=700,c=True):
    f=ImageFont.truetype(F+('barlow-condensed.ttf' if c else 'barlow.ttf'),s)
    try: f.set_variation_by_axes([w])
    except Exception: pass
    return f
def badge(S,x,y,r,lw=None):
    d=ImageDraw.Draw(S); lw=lw or max(2,int(r*.045)); d.rounded_rectangle([x-r,y-r,x+r,y+r],int(r*.36),fill=(12,26,70),outline=(245,247,250),width=lw); d.text((x,y-r*.42),'HBN',font=font(int(r*.80),800),fill=(250,250,252),anchor='mm'); p=[(-.78,.32),(-.36,.32),(-.22,.02),(.0,.70),(.17,-.02),(.32,.32),(.78,.32)]; d.line([(x+a*r,y+b*r) for a,b in p],fill=(232,38,52),width=int(r*.13),joint='curve')
# the light band on the front of the desk: deep blue, a red line through the middle, fine dots like a real panel
W,H=2048,232; y=np.linspace(0,1,H)[:,None]; c0,c1=np.array([10,30,104]),np.array([5,12,44]); a=(c0*(1-y)+c1*y)[:,None,:]*np.ones((1,W,1)); x=np.linspace(-1,1,W)[None,:,None]; a=a*(1.12-.42*x**2); g=np.exp(-((y-.5)/.10)**2)[...,None]; a=a+g*np.array([120,10,28])*.75; g=(np.abs(y-.5)<.020)[...,None]; a=np.where(g,np.array([255,52,66]),a); S=Image.fromarray(np.clip(a,0,255).astype(np.uint8)); b=np.asarray(S,np.float32); b[::4]*=.86; b[:,::4]*=.86; b[:,::256]*=.55; S=Image.fromarray(b.astype(np.uint8)); S.save(T+'band.png')
# weather screen
W,H=1920,1080; yy,xx=np.mgrid[0:H,0:W]; u,v=xx/W,yy/H; a=np.stack([14+26*(1-v)+18*u,40+62*(1-v)+18*u,112+104*(1-v)],2); a*=(1-.25*((u-.5)**2+(v-.5)**2)*2)[...,None]; S=Image.fromarray(np.clip(a,0,255).astype(np.uint8)); d=ImageDraw.Draw(S,'RGBA')
for i in range(-20,60): d.line([(i*60,0),(i*60-500,H)],fill=(255,255,255,6),width=2)
def sun(x,y,r,rays=True):
    if rays:
        for i in range(12): q=i/12*2*math.pi; d.line([(x+math.cos(q)*r*1.32,y+math.sin(q)*r*1.32),(x+math.cos(q)*r*1.72,y+math.sin(q)*r*1.72)],fill=(255,205,70,255),width=max(3,int(r*.16)))
    d.ellipse([x-r,y-r,x+r,y+r],fill=(255,196,48,255)); d.ellipse([x-r*.82,y-r*.82,x+r*.82,y+r*.82],fill=(255,214,92,255))
def cloud(x,y,r,c=(236,242,250,255)):
    for a_,b_,q in((-1.05,.15,.62),(-.35,-.32,.86),(.55,-.10,.72),(1.15,.22,.52)): d.ellipse([x+(a_-q)*r,y+(b_-q)*r,x+(a_+q)*r,y+(b_+q)*r],fill=c)
    d.rounded_rectangle([x-1.6*r,y+.10*r,x+1.62*r,y+.78*r],int(.34*r),fill=c)
def rain(x,y,r):
    cloud(x,y-.2*r,r,(196,208,226,255))
    for i in range(4): d.line([(x+(-1.0+i*.65)*r,y+.85*r),(x+(-1.2+i*.65)*r,y+1.45*r)],fill=(92,176,255,255),width=max(3,int(r*.16)))
d.rectangle([96,92,112,196],fill=(232,38,52,255)); d.text((140,144),'THE WEATHER',font=font(128,800),fill='white',anchor='lm'); d.text((142,240),'Mostly sunny, a light wind',font=font(58,500),fill=(196,216,246,255),anchor='lm')
sun(400,560,140); cloud(520,650,120); d.text((800,560),'72\u00b0',font=font(330,800),fill='white',anchor='lm'); d.text((812,742),'Feels like a good day for a walk',font=font(50,500),fill=(196,216,246,255),anchor='lm')
x0=1330 if 0 else 96; w=(W-192-4*22)/5
for i,(n,k,hi,lo) in enumerate((('MON','s',72,54),('TUE','c',69,52),('WED','r',61,49),('THU','c',66,50),('FRI','s',74,55))):
    x=96+i*(w+22); d.rounded_rectangle([x,828,x+w,1010],18,fill=(8,22,70,150)); d.text((x+34,876),n,font=font(56,700),fill='white',anchor='lm'); d.text((x+34,956),'%d\u00b0'%hi,font=font(76,800),fill='white',anchor='lm'); d.text((x+142,962),'%d\u00b0'%lo,font=font(54,500),fill=(160,186,226,255),anchor='lm'); q=x+w-78
    sun(q,918,34) if k=='s' else cloud(q-4,916,40) if k=='c' else rain(q-4,900,38)
badge(S,W-190,170,86); S.save(T+'wx.png')
# running order (the page on the desk)
S=Image.new('RGB',(850,1100),(246,244,238)); d=ImageDraw.Draw(S); badge(S,96,98,46); d.text((168,98),'RUNNING ORDER',font=font(64,800),fill=(24,28,44),anchor='lm'); d.line([(50,168),(800,168)],fill=(200,40,50),width=5); y=206
for i,(t,m) in enumerate((('Open, hello, today is Friday','0:40'),('The big story','3:10'),('Around the world','4:00'),('Good news from the neighborhood','2:20'),('Science corner','2:45'),('Weather','1:30'),('Break','1:00'),('A story that makes you smile','2:15'),('One more look at the weather','0:30'),('Good night','0:20'))): d.text((56,y+18),str(i+1),font=font(38,700),fill=(200,40,50),anchor='lm'); d.text((116,y+18),t,font=font(36,500,False),fill=(34,36,44),anchor='lm'); d.text((796,y+18),m,font=font(36,600,False),fill=(90,92,104),anchor='rm'); d.line([(50,y+58),(800,y+58)],fill=(216,212,202),width=2); y+=78
d.line([(380,410),(640,404)],fill=(40,70,160),width=5); d.text((116,1020),'Smile. Slow down. Look up.',font=font(46,600),fill=(40,70,160),anchor='lm'); S.save(T+'script.png')
S=Image.new('RGB',(1100,800),(12,20,48)); d=ImageDraw.Draw(S); d.rectangle([0,0,1100,96],fill=(20,40,110)); d.text((36,48),'NEXT: WEATHER',font=font(66,800),fill='white',anchor='lm'); d.text((1064,48),'1:30',font=font(66,800),fill=(255,120,120),anchor='rm')
for i,t in enumerate(('Good evening. Here is','what the sky is up to','this week: sunshine','today, a little rain on','Wednesday, and a fine','warm Friday.')): d.text((44,170+i*100),t,font=font(84,600),fill=(240,244,252) if i<3 else (140,156,196),anchor='lm')
S.save(T+'tablet.png')
S=Image.new('RGB',(512,512),(219,219,214)); badge(S,256,256,190,14); S.save(T+'badge.png')
""",F_,T_)
def bx2(m,size,T=None,b=.002):
    """a plain block with a small cut on every edge: 44 triangles"""
    h=np.array(size,float)/2; b=min(b,h.min()*.45); P=[];idx={}
    for a in range(3):
        for s in(-1,1):
            u,v=(a+1)%3,(a+2)%3
            for su in(-1,1):
                for sv in(-1,1): p=np.zeros(3); p[a]=s*h[a]; p[u]=su*(h[u]-b); p[v]=sv*(h[v]-b); S_=[0,0,0]; S_[a]=s; S_[u]=su; S_[v]=sv; idx[a,tuple(S_)]=len(P); P.append(p)
    Q=[]
    for a in range(3):
        u,v=(a+1)%3,(a+2)%3
        for s in(-1,1):
            g=[]; 
            for su,sv in((-1,-1),(1,-1),(1,1),(-1,1)): S_=[0,0,0]; S_[a]=s; S_[u]=su; S_[v]=sv; g.append(idx[a,tuple(S_)])
            Q.append(g)
        for su in(-1,1):
            for sv in(-1,1):
                g=[]
                for f,e in((u,-1),(u,1),(v,1),(v,-1)): S_=[0,0,0]; S_[a]=e; S_[u]=su; S_[v]=sv; g.append(idx[f,tuple(S_)])
                Q.append(g)
    for sx in(-1,1):
        for sy in(-1,1):
            for sz in(-1,1): Q.append([idx[a,(sx,sy,sz)] for a in range(3)])
    P=np.array(P); F=[]
    for g in Q:
        c=P[g].mean(0); n=np.cross(P[g[1]]-P[g[0]],P[g[2]]-P[g[0]]); g=g if n@c>0 else g[::-1]; F+=[(g[0],g[i],g[i+1]) for i in range(1,len(g)-1)]
    U=S.boxuv(P,nrm(P),int(np.argmax(size))); P=P+[0,0,h[2]]; return S.add(m,P,P,U,F,np.zeros(len(P)),T)
RR=4.02
def rrect(r0,r1,z0,z1,b=.004,n=3):
    o=[]
    for cx,cz,a in((r1-b,z0+b,-90),(r1-b,z1-b,0),(r0+b,z1-b,90),(r0+b,z0+b,180)): o+=[(cx+b*math.cos(math.radians(a+90*i/n)),cz+b*math.sin(math.radians(a+90*i/n))) for i in range(n+1)]
    return o
def arc(m,prof,a0,a1,n=40,pic=False,caps=True):
    """sweep a closed outline (radius, height) round the desk's curve. The public side is -y"""
    q=np.array(prof,float); k=len(q); A=np.linspace(a0,a1,n+1); P=np.vstack([np.column_stack([q[:,0]*math.sin(a),RR-q[:,0]*math.cos(a),q[:,1]]) for a in A]); L=np.r_[0,np.cumsum(np.linalg.norm(np.diff(np.vstack([q,q[:1]]),axis=0),axis=1))]; F=[]
    for i in range(n):
        for j in range(k): b=(j+1)%k; F+=[(i*k+j,i*k+b,i*k+k+b),(i*k+j,i*k+k+b,i*k+k+j)]
    U=np.vstack([np.column_stack([np.full(k,a*4.),L[:k]]) for a in A])
    if pic: U=np.vstack([np.column_stack([np.full(k,(a-a0)/(a1-a0)),(q[:,1]-q[:,1].min())/np.ptp(q[:,1])]) for a in A])
    F=np.array(F); c=np.array([q[:,0].mean(),q[:,1].mean()]); a=A[0]; g=F[len(F)//2]; i=len(F)//2//2//k; j=(len(F)//2//2)%k; mid=P[g].mean(0); am=(A[i]+A[i+1])/2; cen=np.array([c[0]*math.sin(am),RR-c[0]*math.cos(am),c[1]]); n_=np.cross(P[g[1]]-P[g[0]],P[g[2]]-P[g[0]]); F=F if n_@(mid-cen)>0 else F[:,::-1]
    if caps:
        for e,a_ in((0,a0),(n,a1)):
            o=e*k; t=np.array([math.cos(a_),math.sin(a_),0])*(1 if e else -1); C=[(o,o+j,o+j+1) for j in range(1,k-1)]; g=C[len(C)//2]; F=np.vstack([F,C if np.cross(P[g[1]]-P[g[0]],P[g[2]]-P[g[0]])@t>0 else [c_[::-1] for c_ in C]])
    return S.add(m,P,np.tile([0,0,1.],(len(P),1)),U,F,np.zeros(len(P)),fixuv=pic)
def pol(r,a,z=0,dr=0): return at(r*math.sin(a),RR-r*math.cos(a),z,rz=math.degrees(a)+dr)
def face(m,w,h,T,thick=0):
    """a flat picture, w by h, facing up in its own space"""
    P=np.array([(-w/2,-h/2,0),(w/2,-h/2,0),(w/2,h/2,0),(-w/2,h/2,0)]); S.add(m,P,np.tile([0,0,1.],(4,1)),[(0,0),(1,0),(1,1),(0,1)],[(0,1,2),(0,2,3)],np.zeros(4),T,fixuv=True)
def mug(T,rz=0):
    def f():
        S.lathe('mugw',[(0,.0),(.036,0),(.0395,.004),(.0405,.012),(.0405,.092),(.0398,.0955),(.0380,.0955),(.0370,.092),(.0370,.066),(0,.066)],None,32,.0008); S.lathe('coffee',[(.0371,.0800),(0,.0800)][::-1] if 0 else [(0,.0800),(.0371,.0800)],None,28,.0001); S.lathe('ledred' if 0 else 'redtrim',[(.0408,.016),(.0410,.017),(.0410,.023),(.0408,.024)],None,32,.0001)
        S.tube('mugw',[(-.039,0,.078),(-.055,0,.080),(-.067,0,.068),(-.069,0,.050),(-.062,0,.032),(-.050,0,.023),(-.039,0,.024)],.0058,n=10,flat=(.75,1.25))
    S.group(f,T@at(rz=rz))
def desk(id):
    pics(); A=1.5/4
    def f():
        arc('white',rrect(3.375,4.030,.764,.802,.0085,4),-A-.006,A+.006,44); arc('chrome',rrect(4.026,4.034,.772,.7885,.0025,2),-A-.004,A+.004,44); arc('gloss',rrect(3.972,3.998,.060,.764,.002,1),-A,A,44)
        arc('chrome',rrect(3.998,4.012,.262,.276,.003,2),-A+.012,A-.012,44); arc('chrome',rrect(3.998,4.012,.624,.638,.003,2),-A+.012,A-.012,44); arc('band',[(4.002,.276),(4.0055,.276),(4.0055,.624),(4.002,.624)],-A+.012,A-.012,44,pic=True); arc('chrome',rrect(3.996,4.014,.050,.072,.004,2),-A,A,44)
        arc('matte',rrect(3.86,3.93,0,.060,.002,1),-A+.015,A-.015,30); arc('ledblue',rrect(3.930,3.936,.026,.044,.001,1),-A+.02,A-.02,36)
        for i in(-1,0,1):   # fine seams where the black glass panels meet
            for z0,z1 in((.076,.258),(.642,.760)): S.box('matte',(.0022,.0016,z1-z0),pol(3.9984,i*A*.5,z0),.0003,2,seg=1)
        for s in(-1,1):
            S.box('gloss',(.030,.600,.760),pol(3.685,s*(A-.0037),0),.003,2); S.box('chrome',(.034,.604,.012),pol(3.685,s*(A-.0037),.0),.002,1,seg=1)
        # behind: a little chest of three drawers in the middle, a shelf for cables, two screens let in low
        S.box('satin',(.40,.44,.60),pol(3.70,0,.150),.003,2)
        for i in range(3): z=.158+i*.196; S.box('gloss',(.384,.018,.188),pol(3.476,0,z),.002,0); S.tube('chrome',[(-.07,0,0),(-.07,.022,0),(.07,.022,0),(.07,0,0)],.0042,pol(3.468,0,z+.140),n=8)
        S.box('matte',(.36,.40,.150),pol(3.70,0,0),.002,0,seg=1); arc('matte',rrect(3.80,3.97,.640,.655,.002,1),-A+.02,A-.02,24)
        for a in(-.215,.215):
            arc('chrome',rrect(3.52,3.535,.110,.125,.004,2),a-.10,a+.10,10); [S.box('satin',(.018,.42,.018),pol(3.74,a+q*.10,.108),.003,1,seg=1) for q in(-1,1)]      # foot rail
        # on top
        z=.8024
        for a,q in((-.165,3),(.150,-5)): 
            for i in range(3): S.box('paper',(.216,.279,.0009),pol(3.60+.004*i,a+.0012*i,z+i*.0011,q+i*2.2-3),.0002,1,seg=1)
            face('script',.214,.277,pol(3.60+.008,a+.0024,z+.0034,q+1.4+180))
        mug(pol(3.64,-.108,z),60); mug(pol(3.66,.205,z),115)
        T=pol(3.62,-.225,z,188); S.group(lambda:(S.box('satin',(.252,.186,.0075),None,.0028),face('tablet',.232,.168,at(0,0,.0077))),T)
        S.tube('gloss',[(0,-.064,0),(0,.050,0),(0,.062,0),(0,.070,0)],[.0042,.0042,.0030,.0008],pol(3.56,.205,z+.0045,68),n=10); S.tube('chrome',[(0,-.012,0),(0,-.006,0)],.0046,pol(3.56,.205,z+.0045,68),n=10)
    done(id,[wmesh(take(f),'desk',wear=.0,angle=34)],size=2048,shelf=1024,q=82,ao=.5,ao_dist=.25,boost={'band':1.5,'script':2.4,'tablet':2.2}); peek(id,'close',(-.12,-.2,.95),3.,(-.5,-1.3,.8)); peek(id,'back',(0,0,.55),1.25,(.6,1.4,.75)); peek(id,'papers',(-.10,.1,1.),4.5,(.3,1.3,1.1))
def chair(id):
    """a round studio chair: quilted inside, smooth outside, on a chrome trumpet foot. Faces -y"""
    def f():
        S.lathe('chrome',[(0,0),(.232,0),(.236,.004),(.230,.010),(.170,.018),(.095,.030),(.052,.056),(.036,.100),(.030,.170),(.028,.340),(.060,.352),(.150,.362),(.150,.372),(0,.372)],None,48,.003)
        # the shell
        n=97; ph=np.radians(np.linspace(-122,122,n)); K=16; tip=lambda t:np.sqrt(np.clip(1-(np.clip(np.abs(t)-.965,0,1)/.035)**2,.0,1)); P=[];U=[]; L=0
        def prof(p,t):
            e=float(tip(t)); hb=.5+.5*math.cos(p*.86); zt=.600+.215*max(0,hb)**1.6; zb=.385; th=.040*max(e,.02); h=(zt-zb)/2; mz=(zt+zb)/2; R0=.300+.008*math.cos(2*p); out=[]; ks=22
            for j in range(ks):
                a=j/ks*2*PI; c,s=math.cos(a),math.sin(a); ce=math.copysign(abs(c)**.45,c); se_=math.copysign(abs(s)**.30,s); z=mz+se_*h*(.90+.10*e); lean=.030*(z-zb)/(zt-zb)
                q=1.; 
                if c<0: w_=abs(math.sin((t*.5+.5)*K*PI)); q=.62+.42*w_**.55*(1-abs(s)**6)
                r=R0+lean+ce*th*q; out.append((r*math.sin(p),r*math.cos(p)*.98+.01,z))
            return out
        for i in range(n): t=i/(n-1)*2-1; P.append(prof(ph[i],t))
        k=len(P[0]); P=np.array(P).reshape(-1,3); F=[]
        for i in range(n-1):
            for j in range(k): b=(j+1)%k; F+=[(i*k+j,i*k+b,i*k+k+b),(i*k+j,i*k+k+b,i*k+k+j)]
        F=np.array(F); g=F[(n//2*k)*2]; F=F if np.cross(P[g[1]]-P[g[0]],P[g[2]]-P[g[0]])@np.array([0,1.,0])>0 else F[:,::-1]; U=np.array([(i/(n-1)*1.32,j/k*.62) for i in range(n) for j in range(k)]); S.add('leath',P,np.tile([0,0,1.],(len(P),1)),U,F,np.zeros(len(P)))
        # red piping along the outside top edge and down the front
        E=[]; 
        for i in range(2,n-2,2): t=i/(n-1)*2-1; q=prof(ph[i],t); E.append(np.array(q[4])+[0,0,.0010])
        S.tube('redtrim',E,.0040,n=6)
        # the seat
        def pad(rx,ry,h,z,cr,m='leath',nu=48,nv=11,e=.5,fr=0):
            Q=[];V_=[];G=[]
            for j in range(nv):
                v=-PI/2+PI*j/(nv-1)
                for i in range(nu): u=i/nu*2*PI; r=max(math.cos(v),0)**e; s=math.copysign(abs(math.sin(v))**e,math.sin(v)); x=rx*r*math.copysign(abs(math.cos(u))**.82,math.cos(u)); y=ry*r*math.copysign(abs(math.sin(u))**.82,math.sin(u)); Q.append((x,y-.035,z+h/2*s+(cr*(1-r*r) if s>0 else 0)-fr*max(0,(-y/ry-.45))**2)); V_.append((x,y+(0 if s>0 else .9)))
            for j in range(nv-1):
                for i in range(nu): b=(i+1)%nu; G+=[(j*nu+i,j*nu+b,j*nu+nu+b),(j*nu+i,j*nu+nu+b,j*nu+nu+i)]
            S.add(m,np.array(Q),np.tile([0,0,1.],(len(Q),1)),np.array(V_),np.array(G),np.zeros(len(Q)))
        pad(.262,.292,.105,.445,.022,fr=.03); S.tube('redtrim',[(.262*math.copysign(abs(math.cos(a))**.82,math.cos(a))*.992,.292*math.copysign(abs(math.sin(a))**.82,math.sin(a))*.992-.035,.478-.03*max(0,-math.copysign(abs(math.sin(a))**.82,math.sin(a))-.45)**2) for a in np.linspace(0,2*PI,49)],.0036,n=6,caps=False); S.lathe('satin',[(0,.366),(.215,.366),(.225,.374),(.225,.396),(0,.396)],at(0,-.01,0),40,.004)
    done(id,[wmesh(take(f),'chair',wear=0,angle=48)],size=2048,shelf=768,q=82,normal=True,ao=.6,ao_dist=.16); peek(id,'close',(0,-.2,.68),2.,(-.6,-1.4,.75)); peek(id,'back',(0,0,.55),1.25,(.7,1.4,.5))
def screen(id):
    pics(); W,H=1.44,.81; z=1.02
    def f():
        S.box('satin',(W+.030,.042,H+.030),at(0,0,z-.015),.006,0); S.box('gloss',(W+.010,.004,H+.010),at(0,-.0215,z-.005),.0015,0); face('wx',W-.012,H-.012,at(0,-.0238,z+H/2,rx=90)); S.box('matte',(.78,.040,.50),at(0,.038,z+.15),.010,0); [bx2('rubber',(.62,.003,.006),at(0,.0590,z+.24+i*.016),.0008) for i in range(9)]; S.box('ledred',(.006,.002,.003),at(.60,-.0238,z-.0045),.0005,seg=1)
        for s in(-1,1):
            S.box('alu',(.050,.030,1.42),at(s*.20,.078,.10),.004,2); S.box('satin',(.052,.86,.036),at(s*.38,.03,.070),.008,1); S.box('satin',(.030,.020,.10),at(s*.20,.062,z+.20),.002,2,seg=1); S.box('satin',(.030,.020,.10),at(s*.20,.062,z+.54),.002,2,seg=1)
            for y in(-.36,.42):   # wheels
                S.lathe('rubber',[(0,-.012),(.030,-.012),(.0345,-.008),(.0345,.008),(.030,.012),(0,.012)],at(s*.38,y+.012,.0345,ry=90),24,.002); S.lathe('alu',[(0,-.0135),(.012,-.0135),(.012,.0135),(0,.0135)],at(s*.38,y+.012,.0345,ry=90),12,.001); [S.box('satin',(.004,.030,.052),at(s*.38+q*.0165,y+.006,.030),.001,2,seg=1) for q in(-1,1)]; S.box('satin',(.042,.036,.006),at(s*.38,y+.004,.0665),.002,0,seg=1)
        S.box('satin',(.81,.060,.036),at(0,.078,.070),.006,0); S.box('alu',(.36,.024,.040),at(0,.078,.60),.004,0); S.box('white',(.60,.26,.018),at(0,-.055,.780),.006,0); [S.box('satin',(.018,.22,.030),at(s*.20,-.030,.752),.003,1,seg=1) for s in(-1,1)]
        S.group(lambda:(S.box('satin',(.050,.150,.018),None,.006),[S.box('rubber',(.010,.006,.002),at((i%3-1)*.013,.050-(i//3)*.011,.0178),.0008,seg=1) for i in range(12)],S.box('knob',(.010,.006,.002),at(.013,.066,.0178),.0008,seg=1)),at(.17,-.07,.798,rz=-24)); S.tube('rubber',[(.10,.060,z+.18),(.11,.085,z+.02),(.13,.100,.86),(.16,.098,.60),(.19,.100,.30),(.17,.108,.13),(.26,.115,.112)],.0042,n=8); mug(at(-.18,-.05,.798),150)
    done(id,[wmesh(take(f),'screen',wear=0,angle=34)],size=2048,shelf=1536,q=82,ao=.5,ao_dist=.2,boost={'wx':1.9}); peek(id,'close',(0,-.3,.75),1.9,(-.4,-1.5,.2)); peek(id,'back',(0,0,.5),1.15,(.7,1.4,.4)); peek(id,'shelf',(.1,-.3,.45),4,(-.5,-1.3,.8))
def curve_(p,k=3):
    p=np.array(p,float); q=np.vstack([2*p[0]-p[1],p,2*p[-1]-p[-2]]); out=[]
    for i in range(1,len(q)-2):
        for t in np.arange(k)/k: a,b,c,d=q[i-1:i+3]; out.append(.5*((2*b)+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-a-3*c+d)*t**3))
    o=np.array(out+[p[-1]]); o[:,2]=np.maximum(o[:,2],.0052); return o.tolist()
def light(id):
    """a studio light with a stepped glass lens and four doors, on a three-legged stand"""
    def f():
        zc=1.80
        for i in range(3):
            a=math.radians(90+i*120); c,s=math.cos(a),math.sin(a); S.tube('alu',[(c*.024,s*.024,.665),(c*.47,s*.47,.022)],.0110,n=10); S.tube('alu',[(c*.022,s*.022,.255),(c*.245,s*.245,.345)],.0070,n=8); S.lathe('rubber',[(0,0),(.016,0),(.019,.006),(.019,.030),(.013,.042),(0,.042)],at(c*.475,s*.475,0),14,.002); S.box('satin',(.034,.030,.036),at(c*.245,s*.245,.330,rz=math.degrees(a)),.004,2,seg=1)
        S.lathe('alu',[(0,.12),(.0165,.12),(.0165,1.03),(0,1.03)],None,18,.001); S.lathe('alu',[(0,1.0),(.0130,1.0),(.0130,1.48),(0,1.48)],None,16,.001); S.lathe('chrome',[(0,1.4),(.0098,1.4),(.0098,1.62),(0,1.62)],None,16,.001)
        for z,r in((.235,.026),(.640,.029),(1.000,.026),(1.455,.0215)): S.lathe('satin',[(0,z),(r,z),(r,z+.055),(0,z+.055)],None,20,.004)
        def tknob(z,r,a): S.group(lambda:(S.lathe('chrome',[(0,0),(.0042,0),(.0042,.030),(0,.030)],at(r-.004,0,0,ry=90),10,.0004),S.lathe('knob',[(0,-.024),(.0062,-.022),(.0078,-.012),(.0062,0),(.0078,.012),(.0062,.022),(0,.024)],at(r+.030,0,0),12,.0006)),at(0,0,z,rz=a))
        tknob(1.028,.026,-50); tknob(1.482,.0215,-20); tknob(.668,.029,-80)
        S.lathe('satin',[(0,1.560),(.021,1.560),(.023,1.566),(.023,1.606),(.014,1.612),(0,1.612)],None,18,.002); tknob(1.585,.021,200)
        # yoke
        x=.176; S.tube('satin',[(-x,0,zc),(-x,0,1.66),(-x+.020,0,1.622),(-x+.055,0,1.612),(x-.055,0,1.612),(x-.020,0,1.622),(x,0,1.66),(x,0,zc)],.012,n=8,flat=(.42,1.35)); 
        for s in(-1,1): S.lathe('knob' if s>0 else 'satin',[(0,0),(.024,0),(.027,.004),(.027,.018),(.022,.022),(.010,.026),(0,.026)],at(s*x+s*.006,0,zc,ry=s*90),16,.002); S.lathe('chrome',[(0,0),(.008,0),(.008,.034),(0,.034)],at(s*(x-.034),0,zc,ry=s*90),12,.0004)
        def head():      # its own space: light goes out along -y
            R=lambda z:at(0,-z,0,rx=90)      # lathe axis: +z of the lathe points to -y
            B_=at(0,0,0,rx=90); L_=lambda m,p,n=30,b=.002:S.lathe(m,p,B_,n,b)
            L_('paint',[(0,-.150),(.060,-.150),(.084,-.140),(.098,-.120),(.104,-.100)]); 
            for i in range(6): z=-.100+i*.0145; L_('paint',[(.104,z),(.122,z+.0012),(.122,z+.0062),(.104,z+.0075)],30,0)
            L_('paint',[(.104,-.013),(.118,-.008),(.1215,.002),(.1215,.086),(.128,.090),(.142,.092),(.144,.096),(.144,.118),(.140,.122),(.124,.122),(.122,.119),(.122,.106)]); L_('alu',[(.1225,.108),(.116,.110),(.113,.108),(.113,.100)],36,.001)
            q=[(0,.118)]; r0=0
            for i in range(8): r1=.0135*(i+1)+.006; q+=[(r1-.0025,.1195-.0008*i),(r1,.1105)]; 
            L_('lens',(q+[(.114,.104)])[::-1],36,0)
            S.box('paint',(.292,.008,.292),at(0,-.128,-.146),.002,0,seg=1) if 0 else [S.box('satin',s_,at(x_,-.127,z_-s_[2]/2),.0015,seg=1) for s_,x_,z_ in(((.300,.010,.014),0,.143),((.300,.010,.014),0,-.143),((.014,.010,.300),-.143,0),((.014,.010,.300),.143,0))]
            def door(w0,w1,l,T): 
                o=[(-w0/2,0),(w0/2,0),(w1/2,l),(-w1/2,l)]; S.slab('paint',o,.0022,T,.0006); S.group(lambda:S.tube('satin',[(-w0*.42,.0,0),(w0*.42,.0,0)],.0042,n=8),T)
            for k_,w0,w1,l,an in((0,.272,.330,.185,38),(180,.272,.330,.185,46),(90,.262,.190,.150,52),(270,.262,.190,.150,58)): door(w0,w1,l,at(0,-.131,0,ry=k_)@at(0,0,.145)@at(rx=90+an) if 0 else at(0,-.131,0)@S.rot('y',k_)@at(0,0,.143)@S.rot('x',180-an))
            S.box('satin',(.060,.060,.028),at(0,.080,.112),.005,1); S.tube('satin',[(-.050,.030,.112),(-.050,.030,.150),(-.040,.030,.162),(.040,.030,.162),(.050,.030,.150),(.050,.030,.112)],.0062,n=8); S.box('badge',(.0001,.0001,.0001),at(0,.1,0),.00001,seg=1) if 0 else None
            [S.box('dark',(.034,.004,.0045),at((i-1)*.046,.1475,-.030+j*.014),.0006,0,seg=1) for i in range(3) for j in range(5)] if 0 else None
        S.group(head,at(0,0,zc,rx=11)); S.tube('rubber',curve_([(0,.145,1.752),(.004,.185,1.735),(.020,.190,1.64),(.030,.120,1.50),(.024,.060,1.30),(.022,.030,1.05),(.030,.030,.85),(.034,.060,.60),(.070,.110,.25),(.120,.160,.03),(.200,.200,.0055),(.300,.140,.0055),(.290,.030,.0055),(.205,.020,.0055),(.200,.110,.0056),(.290,.215,.0055),(.400,.230,.0055)],3),.0050,n=6)
    LC.PLANE_[:]=['lens']; done(id,[wmesh(take(f,fine=1.),'light',wear=0,angle=34)],size=2048,shelf=1024,q=82,ao=.5,ao_dist=.12,view=(-.9,-1.5,.35)); peek(id,'close',(0,-.1,.84),3.2,(-.7,-1.3,.15)); peek(id,'back',(0,0,.8),2.6,(.8,1.3,.4))
def panels(id):
    """three dark slatted panels with blue and red light between them, cut down from the 4.2 m ones behind the desk"""
    H=2.60
    def f():
        for k_,x in enumerate((-.60,0,.60)):
            y=.10*abs(k_-1) if 0 else (0,.12,0)[k_]; bx2('matte',(.500,.022,H-.05),at(x,y+.030,.05),.002); [bx2('satin',(.044,.034,H-.05),at(x-.2175+i*.0621,y,.05),.004) for i in range(8)]; S.box('satin',(.520,.30,.05),at(x,y+.03,0),.006,0); S.box('satin',(.510,.066,.018),at(x,y+.008,H),.004,0)
        for x,m in((-.90,'ledb2'),(-.30,'ledr2'),(.30,'ledb2'),(.90,'ledr2')): y=.055; bx2('satin',(.050,.024,H-.12),at(x,y,.07),.003); bx2(m,(.036,.014,H-.18),at(x,y-.012,.10),.005)
        [S.box('satin',(1.70,.03,.05),at(0,.165,z),.004,0,seg=1) for z in(.55,1.95)]; [S.box('satin',(.05,.30,.018),at(x,.30,.0),.004,1,seg=1) for x in(-.60,.60)]; [S.tube('satin',[(x,.43,.012),(x,.175,.95)],.011,n=8) for x in(-.60,.60)]
    done(id,[wmesh(take(f),'panels',wear=0,angle=34)],size=1024,shelf=512,q=82,ao=.5,ao_dist=.10); peek(id,'close',(-.25,-.3,.5),3)
MT.update(ledb2=((.012,.085,.62),.4,0,0,0,dict(e=1.)),ledr2=((.62,.008,.018),.4,0,0,0,dict(e=1.)))
ITEMS={'studio-anchor-desk':desk,'studio-chair':chair,'studio-screen':screen,'studio-light':light,'studio-lit-panels':panels}
if __name__=='__main__': run(ITEMS,os.environ.get('TAG','studio'))
