# The things you pick up and turn. python exhibits.py [name...]   -> site/lab/the-defender-3d/a/exhibits/*.glb
# Real size, middle at 0,0,0, front toward +z, top toward +y.
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from gl import *; from art import *
OUT=H_+'/../../site/lab/the-defender-3d/a/exhibits/'; os.makedirs(OUT,exist_ok=True); TX=H_+'/../out/'
def sw(c,n=12): return Image.new('RGB',(n,n),tuple(int(v) for v in c))
def at(R,n,A): x,y,w,h=R[n]; return ((x+w/2)/A.width,(y+h/2)/A.height)
def paper(w,h,c=(246,243,234),seed=1,k=5): n=noise(h,w,60,seed,4)*2-1; g=np.random.default_rng(seed).normal(0,1.2,(h,w)); return pic(np.array(c)[None,None]+(n*k+g)[...,None])
def done(nodes,off=True):
    """middle of the whole thing to 0"""
    a=np.concatenate([p for m in nodes.values() for q in m.p.values() for p in q['pos']]); c=(a.max(0)+a.min(0))/2; [m.move(t=-c) for m in nodes.values()]; return nodes
# ------------------------------------------------------------------ a plain tan canvas work jacket, laid flat
def jacket_relief(N=1024,S=.92,back=False):
    """a drawing of the jacket as height (metres), colour, and outline distance. x right, y up, middle at 0"""
    ax=(np.arange(N)+.5)/N*S-S/2; X,Y=np.meshgrid(ax,-ax); px=S/N; n1=noise(N,N,N*.16,3,4)*2-1; n2=noise(N,N,N*.16,9,4)*2-1; Xw,Yw=X+n1*.006,Y+n2*.006
    m=lambda P:[(-x,y) for x,y in P][::-1]
    bodyR=[(0,.335),(.075,.345),(.10,.335),(.17,.312),(.262,.272),(.285,.20),(.272,.10),(.275,-.05),(.281,-.20),(.284,-.335),(.262,-.352),(.13,-.358),(0,-.356)]
    body=curve(bodyR[1:-1],5).tolist(); body=np.array([(0,.335)]+body+[(0,-.356)]); body=np.r_[body[::-1],[(-x,y) for x,y in body[1:-1]]]
    sl=curve([(.168,.313),(.262,.274),(.318,.215),(.352,.08),(.388,-.08),(.421,-.235),(.424,-.262)],6).tolist()+[(.330,-.284)]+curve([(.322,-.262),(.305,-.12),(.283,.03),(.272,.12),(.25,.18)],6).tolist(); sl=np.array(sl)
    dB=sdpoly(Xw,Yw,body); dR=sdpoly(Xw,Yw,sl); dL=sdpoly(Xw,Yw,[(-x,y) for x,y in sl]); dS=np.maximum(dR,dL); d=np.maximum(dB,dS)
    puff=lambda d,w,t:t*np.sqrt(np.clip(1-(1-np.clip(d/w,0,1))**2,0,1))
    side=np.where(X>0,1.,-1.); aX=np.abs(X)
    # sleeves: where along the sleeve are we (0 shoulder .. 1 cuff) and across it
    A0,A1=np.array((.262,.21)),np.array((.376,-.272)); ax_=unit(A1-A0); L=np.linalg.norm(A1-A0); u=((aX-A0[0])*ax_[0]+(Y-A0[1])*ax_[1])/L; v=((aX-A0[0])*-ax_[1]+(Y-A0[1])*ax_[0])
    ph=n1*5+side*1.3; wr=lambda f,a,w,k:a*np.maximum(0,np.sin((u*f+v*k*side+n1*.7+n2*.3)*math.tau))**1.6*w
    elbow=np.exp(-((u-.46)/.17)**2); cuffw=np.exp(-((u-.86)/.09)**2); HS=puff(dS,.040,.030)+(wr(7.5,.0075,elbow,1.6)+wr(11,.0045,cuffw,.6)+wr(4,.004,np.exp(-((u-.14)/.14)**2),-3.2))*ss(0,.02,dS)
    # body: broad soft folds hanging from the shoulders, small pulls at the armpit and the hem
    f1=np.sin((aX*13+np.where(X>0,.10,.55)+n1*.55+Y*1.7)*math.tau*.5)**2; f2=np.maximum(0,np.sin(((aX-.24)*20+(Y-.14)*26+n2*.8)*math.tau*.36))**2*np.exp(-(((aX-.215)/.075)**2+((Y-.10)/.11)**2)); HB=puff(dB,.055,.036)+(.0055*f1*ss(.30,.05,Y)*ss(-.36,-.18,Y)+.0075*f2+.0055*(n1*.6+n2*.4))*ss(0,.035,dB)
    HB+=.0035*np.sin((aX*34+n2*1.2)*math.tau*.5)*np.exp(-((Y+.325)/.022)**2)*ss(0,.02,dB)
    inB=dB>0; H=np.where(inB,HB,HS); arm=sdline(aX,Y,curve([(.168,.313),(.206,.25),(.222,.17),(.25,.105),(.276,.10)],8)); H=np.where((dS>0)&(aX>.16)&(Y>.10),np.maximum(HB*ss(.03,-.0,-dB),HS*.9),H); H=np.maximum(H,0)*(d>0)
    # sewn parts, each a small step up with stitching along the edge
    ST=np.zeros((N,N)); SE=np.zeros((N,N)); C=np.ones((N,N)); step=lambda sd,t:t*ss(-.0012,.0012,sd)
    def stitch(sd,o,two=True):
        for q in ((o,o+.0065) if two else (o,)): ST[:]=np.maximum(ST,np.exp(-((sd-q)/.0011)**2)*(sd>-.001))
    def seam(sd,w=.0016): SE[:]=np.maximum(SE,np.exp(-(sd/w)**2))
    seam(np.where(dB>.004,arm,1)); stitch(np.where((aX<.27)&(dB>.004),arm+.0,1),.004)
    if not back:
        pl=sdpoly(X,Y,[(-.006,-.40),(.044,-.40),(.044,.30),(-.006,.30)]); H+=step(np.minimum(pl,dB),.0032)*(Y<.29); stitch(np.where((Y<.285)&inB,pl,1),.004,False); C*=1
        for s in(1,-1):      # chest pocket with a flap, and a big lower pocket with a slanted mouth
            p=[(s*x,y) for x,y in((.078,.075),(.196,.075),(.196,.192),(.078,.192))]; q=sdpoly(X,Y,p); H+=step(q,.0022); stitch(q,.003); fl=[(s*x,y) for x,y in((.074,.160),(.137,.142),(.200,.160),(.200,.205),(.074,.205))]; q=sdpoly(X,Y,fl); H+=step(q,.0034); stitch(q,.003)
            p=[(s*x,y) for x,y in((.066,-.268),(.236,-.268),(.236,-.120),(.196,-.052),(.066,-.052))]; q=sdpoly(X,Y,p); H+=step(q,.0028); stitch(q,.0035)
    else:
        yk=sdpoly(X,Y,curve([(-.24,.215),(0,.185),(.24,.215)],8).tolist()+[(.3,.4),(-.3,.4)]); H+=step(np.minimum(yk,dB),.0022); stitch(np.where(inB,yk,1),.004)
        for s in(1,-1): q=np.abs(aX-.155-(.31-Y)*.015); seam(np.where(inB&(Y<.2),q,1)); stitch(np.where(inB&(Y<.2),q,1),.004)
    hem=sdpoly(X,Y,[(-.3,-.40),(.3,-.40),(.3,-.312),(-.3,-.312)]); H+=step(np.minimum(hem,dB),.0024); stitch(np.where(inB,hem,1),.004)
    cf=np.where(~inB&(dS>0),(u-.905)*L,-1); H+=step(np.minimum(cf,dS),.0026); stitch(np.where(~inB,cf,1),.004)
    lin=np.zeros((N,N),bool)
    if not back:   # the neck opening shows the lining at the back; two collar leaves lie over it
        nk=sdpoly(X,Y,curve([(-.078,.335),(-.05,.262),(.018,.222),(.062,.262),(.078,.335)],8).tolist()+[(.05,.352),(-.05,.352)]); lin=nk>0; H=np.where(lin,.010+.003*n1,H)
        for s in(1,-1): q=[(s*x+(.010 if s>0 else .006),y) for x,y in((.012,.222),(.060,.176),(.118,.236),(.112,.300),(.086,.345),(.052,.352),(.066,.300),(.048,.262))]; q=sdpoly(X,Y,q); co=step(q,.0075)+.005*ss(0,.02,q); H=np.where(q>-.001,np.maximum(H,.024)+co,H); stitch(q,.0045,False); lin&=~(q>0); d=np.maximum(d,q); seam(np.where(np.abs(q)<.003,q,1),.0018)
    else:
        q=sdpoly(X,Y,curve([(-.095,.312),(0,.290),(.095,.312)],8).tolist()+[(.082,.352),(0,.362),(-.082,.352)]); H=np.where(q>-.001,np.maximum(H,.026)+step(q,.006),H); stitch(q,.0045,False); d=np.maximum(d,q)
    H=H-.0011*SE-.0007*ST+.0006*(blur(ST,3)-.0)
    # colour: duck canvas, a little paler where it folds and rubs, darker in the creases and at the cuffs
    big=blur(H,14*N/1024); oc=np.clip((big-H)/.010,-.6,1); rub=np.clip((H-blur(H,6*N/1024))/.0022,0,1); base=np.array((194,160,114.)); mott=noise(N,N,N*.09,21,4)*2-1; k=1-.30*np.clip(oc,0,1)+.05*rub+.035*mott; pk=np.clip(blur(ST,4)*(noise(N,N,6,5,2)-.45)*1.6,-.2,.25); k=k+pk*.30-.20*SE
    grime=np.exp(-((u-.97)/.06)**2)*~inB*(dS>0)+.6*np.exp(-((Y+.34)/.02)**2)*inB; k-=.07*np.clip(grime,0,1)*(1+mott); yy,xx=np.mgrid[:N,:N]; wv=(((yy+xx)%4<2)*2.-1)*1.6+np.random.default_rng(4).normal(0,1.7,(N,N))
    c=base[None,None]*k[...,None]; c=c*(1-ST[...,None]*.55)+np.array((226,198,152.))*ST[...,None]*.55; c+=wv[...,None]
    if not back:
        qx=np.abs(((X+Y)/.03)%1-.5); qy=np.abs(((X-Y)/.03)%1-.5); ql=np.minimum(qx,qy); LC=np.array((74,54,40.))[None,None]*(.55+.35*ss(0,.12,ql)+.1*n1)[...,None]*ss(.36,.24,Y)[...,None]**.5; lab=sdpoly(X,Y,[(-.026,.296),(.026,.296),(.026,.322),(-.026,.322)])>0; LC=np.where(lab[...,None],np.array((214,206,190.)),LC); c=np.where(lin[...,None],LC,c); H=np.where(lin,H-.0008*(1-ss(0,.12,ql)),H)
    c=np.where((d>0)[...,None],c,base*.72); return dict(H=H,c=c,d=d,dB=np.where(inB|(d>np.maximum(dB,dS)+1e-9),np.maximum(d*(d>np.maximum(dB,dS)+1e-9),dB),dB),dS=np.where(aX>.20,dS,-np.abs(aX-.20)),X=X,Y=Y,S=S,N=N,lin=lin)
def fill_out(c,ok,n=10):
    """spread the edge colour outward so no background shows at the rim"""
    c=c.copy(); ok=ok.copy()
    for _ in range(n):
        s=np.zeros_like(c); w=np.zeros(ok.shape)
        for dy,dx in((0,1),(0,-1),(1,0),(-1,0)): r=np.roll(ok,(dy,dx),(0,1)); s+=np.roll(c,(dy,dx),(0,1))*r[...,None]; w+=r
        g=~ok&(w>0); c[g]=(s[g]/w[g][:,None]); ok|=g
    return c
def outline_mesh(R,cell,sm,zf,flip=False):
    """a net over the outline: dots just outside are pulled onto the edge"""
    N,S,d=R['N'],R['S'],R['d']; g=int(S/cell); H=blur(R['H'],sm*N/1024); gy,gx=np.gradient(blur(d,2)); samp=lambda a,x,y:a[np.clip(((S/2-y)/S*N).astype(int),0,N-1),np.clip(((x+S/2)/S*N).astype(int),0,N-1)]
    ax=np.linspace(-S/2+.002,S/2-.002,g+1); X,Y=np.meshgrid(ax,ax[::-1]); ds=samp(d,X,Y); ins=ds>.0004; x,y=X.copy(),Y.copy()
    for _ in range(4):
        o=(ds<=.0004)&(ds>-cell*1.5); q=samp(d,x,y); a,b=samp(gx,x,y),-samp(gy,x,y); l=np.maximum(np.hypot(a,b),1e-9); x=np.where(o,x+a/l*np.maximum(-q+.0002,0)*1.,x); y=np.where(o,y+b/l*np.maximum(-q+.0002,0)*1.,y)
    keep=[]; idx=lambda r,c:r*(g+1)+c
    for r in range(g):
        for c in range(g):
            k=ins[r:r+2,c:c+2]
            if k.sum()>=1:
                q=[(r,c),(r+1,c),(r+1,c+1),(r,c+1)]; 
                for t in((0,1,2),(0,2,3)) if ins[r,c]==ins[r+1,c+1] else ((0,1,3),(1,2,3)):
                    T=[q[i] for i in t]
                    if any(ins[i] for i in T):
                        p=[np.array((x[i],y[i])) for i in T]; ar=(p[1][0]-p[0][0])*(p[2][1]-p[0][1])-(p[1][1]-p[0][1])*(p[2][0]-p[0][0]); m=sum(p)/3
                        if ar>cell*cell*.02 and samp(d,np.array(m[0]),np.array(m[1]))>-.001: keep.append([idx(*i) for i in T])
    edge=~ins; h=np.where(edge,0,samp(H,x,y)); P=np.stack([x,y,h*zf],-1).reshape(-1,3); t=np.array(keep); 
    fn=np.cross(P[t[:,1]]-P[t[:,0]],P[t[:,2]]-P[t[:,0]]); n=np.zeros_like(P); [np.add.at(n,t[:,i],fn) for i in range(3)]; e=edge.ravel(); a,b=samp(gx,x,y).ravel(),-samp(gy,x,y).ravel(); out=-unit(np.c_[a,b,np.zeros_like(a)]); n=unit(n); n=np.where(e[:,None],unit(out*.8+n*.6),n); return P,n,t
def jacket():
    f=jacket_relief(); b=jacket_relief(back=True); TA,TN=[],[]
    for R,w in((f,896),(b,512)): c=fill_out(R['c'],R['d']>0); TA.append(pic(c).resize((w,w),Image.LANCZOS)); det=R['H']-blur(R['H'],16); TN.append(nmap(np.where(R['d']>.002,det,0),R['S']/R['N'],1.0).resize((w*5//8,)*2,Image.LANCZOS))
    np.savez_compressed(TX+'jacket.npz',H=f['H'].astype(np.float16),d=f['d'].astype(np.float16),c=f['c'].astype(np.uint8),bc=b['c'].astype(np.uint8),bd=b['d'].astype(np.float16)); pic(f['c']).save(TX+'jacket_front.png')
    A=Image.new('RGB',(1408,896),(170,132,86)); A.paste(TA[0],(0,0)); A.paste(TA[1],(896,0)); Nn=Image.new('RGB',(880,560),(128,128,255)); Nn.paste(TN[0],(0,0)); Nn.paste(TN[1],(560,0)); M=Mesh(); S=f['S']
    
    for dk,cell,dz in(('dB',.0245,0),('dS',.0225,-.0015)): g_=dict(f); g_['d']=f[dk]; P,n,t=outline_mesh(g_,cell,5,1.0); P=P+[0,0,dz]; M.add('cloth',P,n,np.c_[(P[:,0]+S/2)/S*896/1408,(S/2-P[:,1])/S],t)
    
    for dk,cell,dz in(('dB',.044,0),('dS',.034,-.0015)): fb=dict(b); fb['d']=f[dk]; fb['H']=b['H']*.35; P,n,t=outline_mesh(fb,cell,8,1.0); P=P*[1,1,-1]+[0,0,dz]; n=n*[1,1,-1]; M.add('cloth',P,n,np.c_[(896+(S/2-P[:,0])/S*512)/1408,(S/2-P[:,1])/S*512/896],t[:,::-1])
    Hs=blur(f['H'],5)
    B=Mesh(); H=f['H']; hz=lambda x,y:H[int((S/2-y)/S*1024),int((x+S/2)/S*1024)]
    for x,y,r in[(.019,v,.0085) for v in(.20,.11,.02,-.07,-.16,-.25,-.334)]+[(.137,.158,.0070),(-.137,.158,.0070)]: z=Hs[int((S/2-y)/S*1024),int((x+S/2)/S*1024)]+.0012; B.lathe('brass',[(r,0),(r,.0016),(r*.86,.0026),(r*.70,.0021),(0,.0024)],12,(0,0),(x,y,z))
    write(OUT+'jacket.glb',done({'jacket':M,'buttons':B}),{'cloth':dict(tex='a',nrm='n',rough=.93,ns=.9),'brass':dict(color=(.55,.40,.20),rough=.38,metal=.7)},{'a':webp(A,62),'n':webp(Nn,55)})
# ------------------------------------------------------------------ the coin, in its card, in the bag
def coin_relief(face,N=512):
    a=(np.arange(N)+.5)/N*2-1; X,Y=np.meshgrid(a,-a); r=np.hypot(X,Y); H=np.zeros((N,N)); rng=np.random.default_rng(2)
    def dome(sd,w,t,over=None): h=t*np.sqrt(np.clip(1-(1-np.clip(sd/w,0,1))**2,0,1)); H[:]=np.maximum(H,h) if over is None else np.where(sd>0,np.maximum(H,over+h),H)
    def cap(p,q,w0,w1,t,base=0.,edge=.35):
        p,q=np.array(p,float),np.array(q,float); e=q-p; k=np.clip(((X-p[0])*e[0]+(Y-p[1])*e[1])/(e@e),0,1); w=w0+(w1-w0)*k; sd=w-np.hypot(X-p[0]-k*e[0],Y-p[1]-k*e[1]); h=base+t*np.sqrt(np.clip(1-(1-np.clip(sd/w,0,1))**2,0,1)); m=sd>0; H[m]=np.maximum(H[m]*.0+h[m],0) if edge is None else np.maximum(h[m],H[m]*0+base)
    def words(s,px,y,k='b',t=.42,track=0,arc=None):
        L=Image.new('L',(N*2,N*2)); d=ImageDraw.Draw(L)
        if arc is None: text(d,(N,N-y*N),s,px*N,255,k,track=track)
        else:
            f=F(px*N,k); W=[f.getlength(c)/N+track*px for c in s]; A=arc+sum(W)/2/y
            for c,w in zip(s,W): A-=w/2/y; g=Image.new('L',(int(px*N*2),)*2); ImageDraw.Draw(g).text((g.width/2,g.height/2),c,font=f,fill=255,anchor='mm'); g=g.rotate(math.degrees(A)-90,resample=Image.BICUBIC); L.paste(255,(int(N+y*math.cos(A)*N-g.width/2),int(N-y*math.sin(A)*N-g.height/2)),g); A-=w/2/y
        m=np.asarray(L.resize((N,N),Image.LANCZOS),float)/255; H[:]=np.maximum(H,t*np.clip(blur(m,1.2)*1.25,0,1))
    if face=='eagle':
        for s in(-1,1):
            lead=curve([(s*.07,.20),(s*.24,.40),(s*.44,.47),(s*.62,.36),(s*.76,.16)],8); n=11
            for i in range(n):          # long feathers, tip first so the inner ones lie over them
                t=1-i/(n-1); p=lead[int(t*(len(lead)-1))]; g=math.radians(-90+s*(8+52*t)); l=.30+.20*math.sin(t*2.4); cap(p,(p[0]+math.cos(g)*l,p[1]+math.sin(g)*l),.034,.027,.17,.24+.012*i)
            for i in range(9): t=1-i/8; p=lead[int(t*(len(lead)-1)*.92)]; g=math.radians(-90+s*(8+48*t)); l=.16+.08*math.sin(t*2.6); cap(p,(p[0]+math.cos(g)*l,p[1]+math.sin(g)*l),.036,.030,.17,.40+.008*i)
            for p,q in zip(lead[::3],lead[3::3]): cap(p,q,.036,.036,.20,.50)
        for i in(-2,2,-1,1,0): cap((i*.022,-.10),(i*.085,-.44+abs(i)*.035),.034,.046,.18,.30+.03*(2-abs(i)))
        for s in(-1,1): cap((s*.055,-.16),(s*.115,-.33),.036,.022,.22,.44); [cap((s*.115,-.33),(s*.115+j*.045,-.385),.013,.010,.12,.40) for j in(-1,0,1)]
        br=curve([(-.38,-.36),(-.16,-.40),(.12,-.385),(.36,-.43)],10); [cap(p,q,.012,.012,.14,.22) for p,q in zip(br,br[1:])]
        for i in range(3,len(br)-1,4):
            for s in(-1,1): p=br[i]; g=s*1.0+(-.1); cap(p,(p[0]+math.cos(g)*.085,p[1]+math.sin(g)*.075),.010,.021,.13,.20)
        cap((0,-.12),(0,.17),.085,.125,.34,.46); 
        for j in range(7):
            for i in range(-3,4): x,y=(i+(j%2)*.5)*.036,-.15+j*.05; cap((x,y),(x,y-.026),.017,.012,.055,.66+.05*(1-abs(i)/4))
        cap((0,.2),(.03,.36),.085,.062,.30,.50); cap((.03,.375),(.065,.38),.066,.05,.30,.55); cap((.10,.375),(.165,.345),.030,.008,.20,.52); m=np.hypot(X-.075,Y-.395)<.012; H[m]=.45
        words('1889',.17,-.70,'b',.46,.06)
        for i in range(13): a_=math.radians(90+(i-6)*17.); cx,cy=.80*math.cos(a_),.80*math.sin(a_); P=[(cx+(.050 if k%2==0 else .021)*math.cos(a_+k*math.pi/5),cy+(.050 if k%2==0 else .021)*math.sin(a_+k*math.pi/5)) for k in range(10)]; sd=sdpoly(X,Y,P); H[:]=np.maximum(H,.34*ss(0,.018,sd))
    else:
        for s in(-1,1):
            st=curve([(s*.06,-.60),(s*.38,-.50),(s*.60,-.20),(s*.62,.18),(s*.42,.52),(s*.20,.64)],10); [cap(p,q,.014,.012,.14,.22) for p,q in zip(st,st[1:])]
            for i in range(3,len(st)-2,3):
                t=unit(st[i+1]-st[i-1]); g=math.atan2(t[1],t[0])
                for w in(-.62,.62): cap(st[i],(st[i][0]+math.cos(g+w)*.125,st[i][1]+math.sin(g+w)*.125),.014,.027,.20,.22)
        cap((-.07,-.64),(.07,-.58),.03,.03,.2,.3); words('ONE',.26,.13,'b',.5,.06); words('DOLLAR',.18,-.13,'b',.5,.05); None
    for i in range(96): a_=i/96*math.tau; m=np.hypot(X-.915*math.cos(a_),Y-.915*math.sin(a_)); H[:]=np.maximum(H,.40*np.sqrt(np.clip(1-(m/.020)**2,0,1)))
    H[:]=np.maximum(H,.62*ss(.940,.955,r)); H[:]=np.minimum(H,.74+.18*(H-.74).clip(0)); H[:]=blur(H,N/512*1.0)
    # wear: small knocks and thin scratches; dark in the low places, bright on what gets touched
    k=noise(N,N,N*.05,3,3); sc=np.zeros((N,N))
    for i in range(46): p=rng.uniform(-.8,.8,2); g=rng.uniform(0,math.tau); q=p+np.array((math.cos(g),math.sin(g)))*rng.uniform(.05,.3); sc=np.maximum(sc,np.exp(-(sdline(X,Y,[p,q])/.0035)**2)*rng.uniform(.3,1))
    H2=H-.02*sc-.05*np.clip(k-.62,0,1); low=np.clip((blur(H,N/512*9)-H)/.16,0,1); near=np.clip(blur((H>.12).astype(float),N/512*7)-(H>.12),0,1); tone=noise(N,N,N*.3,8,3); dk=np.clip(.75*low+.55*near+.35*ss(.72,.95,r)*(H<.3)+.25*ss(.5,.8,tone),0,1); c=np.array((214,210,200.))[None,None]*(1-dk[...,None])+np.array((84,74,62.))*dk[...,None]; c+=(sc*18+(k-.5)*16)[...,None]; return H2,c
def coin():
    N=512; K=.0635; px=lambda m:int(m/K*N); card=lambda s:paper(N,N,(243,241,234),s,4)
    b=card(5); d=ImageDraw.Draw(b); hand(b,(px(.0058),px(.0100)),'E.N. thank you',px(.0072),(34,46,120),w=.085,seed=3); hand(b,(px(.0215),px(.0608)),'10/17',px(.0068),(34,46,120),w=.085,seed=6)
    f=card(6); hand(f,(px(.0215),px(.0098)),'1889',px(.0062),(70,70,74),w=.075,seed=5)
    for im in(b,f):
        a=np.asarray(im,float); g=np.arange(N); e=np.minimum.outer(np.minimum(g,N-1-g),np.full(N,N)); e=np.minimum(e,e.T); a*=(1-.10*np.exp(-e/7.)*(.5+noise(N,N,30,2)))[...,None]; im.paste(pic(a))
    lab=paper(640,330,(250,249,244),9,2).resize((640,330)); d=ImageDraw.Draw(lab); ink=(28,30,36); d.rectangle((0,0,640,64),fill=(176,34,30)); text(d,(320,33),'EVIDENCE',56,(255,250,240),track=.12); text(d,(24,92),'HARLAN COUNTY',30,ink,anchor='lm',track=.03)
    for i,t in enumerate(('ITEM','FOUND','SEALED BY')): y=150+i*58; text(d,(24,y),t,25,(90,92,98),anchor='lm'); d.line((150,y+15,616,y+15),fill=(120,122,128),width=2)
    text(d,(158,148),'Coin in a card holder',31,(28,34,84),'n',anchor='lm'); scribble(lab,(170,214),150,36,(28,34,84),4); scribble(lab,(170,272),190,40,(28,34,84),8)
    HA,cA=coin_relief('eagle'); HB,cB=coin_relief('one'); it={'back':b,'front':f,'lab':lab,'edge':sw((150,146,138)),'cardw':sw((238,235,226)),'staple':sw((176,178,182)),'fold':sw((226,223,214))}; A,R=pack({k:(v.resize((v.width*7//8,v.height*7//8),Image.LANCZOS) if v.width>99 else v) for k,v in it.items()},930); NM=Image.new('RGB',(960,480)); NM.paste(nmap(HA*.00042,.0381/N,1.5).resize((480,480),Image.LANCZOS),(0,0)); NM.paste(nmap(HB*.00042,.0381/N,1.5).resize((480,480),Image.LANCZOS),(480,0)); A.save(TX+'coin_atlas.png'); NM.save(TX+'coin_n.png')
    C=Mesh(); r=.0186; z=.00125; q=lambda s,x0:(lambda x,y:((x0+240+s*x/r*236)/960,(240-y/r*236)/480))
    CA=Image.new('RGB',(960,480)); CA.paste(pic(cA).resize((480,480),Image.LANCZOS),(0,0)); CA.paste(pic(cB).resize((480,480),Image.LANCZOS),(480,0)); CA=CA.resize((768,384),Image.LANCZOS); o=circ(r,56); uA,uB=q(1,0),q(-1,480)
    for zz,u,nz in((z,uA,1),(-z,uB,-1)): P=np.r_[[[0,0,zz]],np.c_[o,np.full(56,zz)]]; C.add('coin',P,np.tile((0,0,nz),(57,1)),[u(x,y) for x,y,_ in P],[(0,1+i,1+(i+1)%56) if nz>0 else (0,1+(i+1)%56,1+i) for i in range(56)])
    for i in range(56): a0,a1=o[i],o[(i+1)%56]; C.add('coin',[(*a0,-z),(*a1,-z),(*a1,z),(*a0,z)],[(*a0,0),(*a1,0),(*a1,0),(*a0,0)],[uA(*(a0*.985)),uA(*(a1*.985)),uA(*(a1*.96)),uA(*(a0*.96))],[(0,1,2),(0,2,3)])
    H=Mesh(); h=K/2; t=.0007; hole=.0190; n=56; ca=circ(hole,n); 
    def sq(p): m=max(abs(p[0]),abs(p[1])); return p/m*h
    so=np.array([sq(p) for p in ca]); 
    for i in range(n):          # put real corners in the square
        if abs(abs(so[i][0])-abs(so[i][1]))<.0016: so[i]=np.sign(so[i])*h
    ub,uf=uvbox(R,'back',A,-h,h,-h,h,True),uvbox(R,'front',A,-h,h,-h,h)
    for s,u in((1,uf),(-1,ub)):
        for i in range(n): j=(i+1)%n; q_=[so[i],so[j],ca[j],ca[i]]; q_=q_ if s>0 else q_[::-1]; H.add('card',[(*p,s*t) for p in q_],[(0,0,s)]*4,[u(*p) for p in q_],[(0,1,2),(0,2,3)])
    for i in range(n):
        j=(i+1)%n; H.add('card',[(*so[i],-t),(*so[j],-t),(*so[j],t),(*so[i],t)],[(*unit(so[i]+so[j]),0)]*4,at(R,'fold',A),[(0,1,2),(0,2,3)]); H.add('card',[(*ca[j],-t),(*ca[i],-t),(*ca[i],t),(*ca[j],t)],[(*-ca[j],0),(*-ca[i],0),(*-ca[i],0),(*-ca[j],0)],at(R,'fold',A),[(0,1,2),(0,2,3)])
    H.p['card']['uv']=[np.broadcast_to(u,(len(p),2)) if np.ndim(u)==1 or len(u)!=len(p) else u for u,p in zip(H.p['card']['uv'],H.p['card']['pos'])]
    for x,y,g in((-.0262,0,90),(.0262,.001,86),(.0,-.0256+.0006,0)) if False else ((-.0258,-.002,88),(.0258,.001,93)):
        for s in(1,-1): a=math.radians(g); e=V(math.cos(a),math.sin(a),0)*.0052; c_=V(x,y,s*(t+.00022)); H.tube('metal',[c_-e-V(0,0,s*.0004),c_-e*.92,c_+e*.92,c_+e-V(0,0,s*.0004)],.00028,5,(0,0),caps=False)
    [m.move(rot('z',4),(.001,-.0245,0)) for m in(C,H)]
    # the bag: two soft sheets, a red strip where it is sealed, a label on the front
    W_,H_b=.112,.168; nx,ny=11,15; B=Mesh(); L=Mesh(); gx,gy=np.meshgrid(np.linspace(-1,1,nx),np.linspace(1,-1,ny)); cx,cy=gx*W_/2,gy*H_b/2; puff=.0042*(np.clip(1-np.abs(gx)**4,0,1)*np.clip(1-np.abs(gy)**4,0,1))**.6*(1+.14*np.sin(cx*170+cy*60)+.12*np.sin(cy*120-cx*70))*ss(-1.0,-.55,gy)**.2; puff=np.where(gy>.55,puff*.45,puff); Z=puff
    bt=np.zeros((420,280,4)); wn=noise(420,280,46,7,4); ln=np.abs(wn-.5); cr=np.exp(-(ln/.010)**2)*ss(.45,.75,noise(420,280,90,3,2)); ln2=np.abs(noise(420,280,70,17,3)-.48); cr=np.maximum(cr,.8*np.exp(-(ln2/.008)**2)*ss(.4,.7,noise(420,280,80,13,2))); yy,xx=np.mgrid[:420,:280]; e=np.minimum(np.minimum(xx,279-xx),np.minimum(yy,419-yy)); eg=np.exp(-((e-9)/1.6)**2)*.5+(e<4)*.35; bt[...,:3]=244; bt[...,3]=np.clip(.05+.62*cr+eg*1.2,0,.85)*255; seal=(yy>16)&(yy<40); bt[seal]=[186,40,34,255]; bt[(yy>=40)&(yy<43)]=[250,246,238,150]
    im=Image.fromarray(bt.astype(np.uint8),'RGBA'); d=ImageDraw.Draw(im); text(d,(140,28),'SEALED  EVIDENCE  SEALED',19,(255,244,232,255),track=.10); bw=webp(im,34,exact=True,alpha_quality=55)
    UV=np.stack([(gx+1)/2,(1-gy)/2],-1); B.grid('bag',np.stack([cx,cy,Z+.0004],-1),UV,flip=True); B.grid('bag',np.stack([cx,cy,-Z-.0004],-1),UV*[-1,1]+[1,0])
    w,h2=.088,.0454; y0=.0190; g2x,g2y=np.meshgrid(np.linspace(-w/2,w/2,7),np.linspace(y0+h2,y0,4)); u=uvbox(R,'lab',A,-w/2,w/2,y0,y0+h2); zz=.0042*np.ones_like(g2x)*(1-.35*(g2x/(w/2))**2)+.0008; P=np.stack([g2x,g2y,zz],-1); L.grid('card',P,[[u(x,y) for x,y in zip(a,b_)] for a,b_ in zip(g2x,g2y)],flip=True); L.grid('card',P-V(0,0,.0002),np.tile(at(R,'cardw',A),(4,7,1)))
    write(OUT+'coin.glb',done({'coin':C,'coin_card':H,'coin_label':L,'coin_bag':B}),{'coin':dict(tex='c',nrm='n',rough=.40,metal=.62),'card':dict(tex='a',rough=.9),'metal':dict(color=(.62,.63,.65),rough=.35,metal=.7),'bag':dict(tex='b',rough=.12,alpha='BLEND',double=True)},{'c':webp(CA,40),'n':webp(NM,38),'a':webp(A,44),'b':bw})
# ------------------------------------------------------------------ a brass key
def key():
    t=paper(300,520,(236,222,186),4,6); d=ImageDraw.Draw(t); d.rounded_rectangle((10,10,289,509),24,outline=(150,60,44),width=5); T=t.rotate(90,expand=True); hand(T,(150,112),'114',74,(36,40,60),w=.085,seed=4); hand(T,(150,222),'Canal',74,(36,40,60),w=.085,seed=9); t=T.rotate(-90,expand=True)
    A,R=pack({'t':t,'e':sw((214,198,160)),'r':sw((156,84,52))},420); M=Mesh(); G_=Mesh(); K_=Mesh(); u=(0,0)
    r0,r1=.0120,.0046; th=.0011; b=.0004; ox,oy=0,0
    # the round head with its hole, a raised rim, then the blade with cuts
    K_.lathe('brass',[(r1,-th),(r0-b,-th),(r0,-th+b),(r0,th-b),(r0-b,th),(r0-.0022,th),(r0-.0027,th-.00025),(r1+.002,th-.00025),(r1+.0015,th),(r1,th)],40,u); K_.lathe('brass',[(r1,th),(r1,-th)],40,u)
    K_.lathe('brass',[(r1+.0015,-th-.0000),(r0-.0022,-th-.00004)],40,u)
    bl=[(-.0042,-.0112),(-.0042,-.0165),(-.0034,-.0178),(-.0034,-.0390),(-.0016,-.0418),(.0006,-.0408)]; cut=[(.0010,-.0392),(.0036,-.0366),(.0036,-.0356),(.0014,-.0338),(.0014,-.0328),(.0030,-.0312),(.0030,-.0302),(.0006,-.0282),(.0006,-.0272),(.0022,-.0256),(.0022,-.0246),(.0012,-.0230),(.0012,-.0220),(.0038,-.0196),(.0038,-.0178),(.0046,-.0165),(.0046,-.0110)]
    K_.slab('brass',np.array(bl+cut),-.00095,.00095,.00022,2)
    for s in(1,-1): K_.poly('dark',[(-.0022,-.0400,s*.00100),(-.0012,-.0400,s*.00100),(-.0012,-.0170,s*.00100),(-.0022,-.0170,s*.00100)][::s],u,(0,0,s)); K_.poly('dark',[(-.0002,-.0205,s*.00100),(.0004,-.0205,s*.00100),(.0004,-.0170,s*.00100),(-.0002,-.0170,s*.00100)][::s],u,(0,0,s))
    K_.move(rot('z',-7),(.003,-.0165,.0)); a=np.linspace(0,math.tau*1.93,64); rr=.0128; G_.tube('steel',np.c_[rr*np.cos(a),rr*np.sin(a),np.linspace(-.0009,.0009,64)],.00085,7,u); G_.move(t=(.0010,.0005,0),R=rot('y',14))
    # the paper tag on a loop of string
    w,h=.030,.052; o=np.array([(-w/2,-h/2),(w/2,-h/2),(w/2,h/2-.008),(w/2-.008,h/2),(-w/2+.008,h/2),(-w/2,h/2-.008)]); f=uvbox(R,'t',A,-w/2,w/2,-h/2,h/2); fb=uvbox(R,'t',A,-w/2,w/2,-h/2,h/2,True); M.slab('tag',o,-.0002,.0002,0,1,f,at(R,'e',A),at(R,'e',A))
    for s in(1,-1): M.lathe('tag',[(.0021,s*.0003),(.0042,s*.0003)] if s<0 else [(.0042,s*.0003),(.0021,s*.0003)],18,at(R,'r',A),(0,h/2-.0075,0)); q=circ(.0021,14,0,h/2-.0075); M.poly('dark',[(*p,s*.00032) for p in q][::s],u,(0,0,s))
    top=V(0,h/2-.0075,0); 
    Rz=rot('z',24)@rot('x',-6); off=V(-.0235,-.0420,.0024); M.move(Rz,off); tp=Rz@top+off; s1=curve([tp+V(0,0,-.0004),tp+V(.004,.007,.0012),V(-.0105,-.0135,.0036),V(-.0088,-.0088,.0012),V(-.0095,-.0125,-.0022),tp+V(.001,.006,-.0018),tp+V(0,0,.0004)],6); M.tube('string',s1,.00052,5,u)
    write(OUT+'key.glb',done({'key':K_,'key_ring':G_,'key_tag':M}),{'brass':dict(color=(.62,.43,.16),rough=.34,metal=.68),'dark':dict(color=(.13,.09,.05),rough=.7),'steel':dict(color=(.62,.63,.65),rough=.28,metal=.75),'tag':dict(tex='a',rough=.9),'string':dict(color=(.78,.72,.60),rough=1)},{'a':webp(A,78)})
# ------------------------------------------------------------------ the empty coin tray
def tray():
    W_,H_t,D=.300,.226,.024; cols,rows=5,4; p=.0535; r=.0212; T=Mesh(); N=256
    vel=lambda s,c:pic(np.array(c)[None,None]*(1+.20*(noise(N,N,40,s,4)[...,None]-.5)+.10*(np.random.default_rng(s).random((N,N,1))-.5)))
    cell=np.asarray(vel(3,(104,28,38)),float); a=(np.arange(N)+.5)/N-.5; X,Y=np.meshgrid(a*p,-a*p); q=np.hypot(X,Y); cell*=(1+.35*np.exp(-((q-r-.0008)/.0007)**2))[...,None]; flo=cell*0+np.asarray(vel(5,(78,20,29)),float); flo*=(1-.50*ss(r-.006,r,q)-.10*ss(.004,-.004,Y+.012))[...,None]*(1+.18*np.exp(-((q-.0150)/.0005)**2))[...,None]
    g=np.arange(512); wood=np.zeros((96,512,3)); wn=noise(96,512*1,60,11,4); gr=np.sin((np.mgrid[:96,:512][0]*.22+wn*9))*.5+.5; wood[:]=np.array((128,78,44.)); wood*=(1+.30*(gr-.5)+.35*(wn-.5))[...,None]
    pl=Image.new('RGB',(256,64),(176,138,70)); d=ImageDraw.Draw(pl); d.rectangle((3,3,252,60),outline=(120,88,38),width=2); text(d,(128,33),'HARLOW COINS',36,(58,38,12),track=.05); A,R=pack({'c':pic(cell),'f':pic(flo),'w':pic(wood),'p':pl,'k':sw((40,12,18)),'b':sw((52,46,42))},640)
    uc=[uvbox(R,'c',A,-p/2,p/2,-p/2,p/2),uvbox(R,'f',A,-p/2,p/2,-p/2,p/2)]; n=24; zt,zf=.004,-.0042; ci=circ(r,n); so=np.array([c/max(abs(c))*p/2 for c in ci])
    for i in range(n):
        if abs(abs(so[i][0])-abs(so[i][1]))<.004: so[i]=np.sign(so[i])*p/2
    for a_ in range(cols):
        for b_ in range(rows):
            x,y=(a_-(cols-1)/2)*p,(b_-(rows-1)/2)*p-.0
            for i in range(n):
                j=(i+1)%n; q_=[so[i],so[j],ci[j],ci[i]]; T.add('felt',[(u+x,v+y,zt) for u,v in q_],[(0,0,1),(0,0,1),(*-ci[j]*20,.8),(*-ci[i]*20,.8)],[uc[0](*c) for c in q_],[(0,1,2),(0,2,3)]); T.add('felt',[(ci[j][0]+x,ci[j][1]+y,zf),(ci[i][0]+x,ci[i][1]+y,zf),(ci[i][0]+x,ci[i][1]+y,zt),(ci[j][0]+x,ci[j][1]+y,zt)],[(*-ci[j],0),(*-ci[i],0),(*-ci[i],0),(*-ci[j],0)],[uc[1](*(ci[j]*.99)),uc[1](*(ci[i]*.99)),uc[1](*(ci[i]*.90)),uc[1](*(ci[j]*.90))],[(0,1,2),(0,2,3)])
            T.add('felt',np.c_[ci+[x,y],np.full(n,zf)],[(0,0,1)]*n,[uc[1](*c) for c in ci],[(0,i,i+1) for i in range(1,n-1)])
    iw,ih=cols*p,rows*p; t=(W_-iw)/2; hz=D/2
    def rail(a_,b_,inn,o):       # an oak rail with rounded top: outer edge a-b, inner edge set in by t
        a_,b_,inn=map(np.array,(a_,b_,inn)); d_=unit(b_-a_); L=np.linalg.norm(b_-a_); prof=[(0,-hz),(0,hz-.003),(.0012,hz-.0009),(.0035,hz),(t-.0035,hz),(t-.0012,hz-.0009),(t,hz-.003),(t,zt-.001)]; nn=[(-1,0),(-1,0),(-.7,.7),(0,1),(0,1),(.7,.7),(1,0),(1,0)]; ln=0
        P=[];N_=[];U=[]; x0,y0,w,h=R['w']
        for k,((s,z),(m,mz)) in enumerate(zip(prof,nn)): e0,e1=a_+inn*s+d_*s,b_+inn*s-d_*s; P.append([(*e0,z),(*e1,z)]); N_.append([(*(inn*m),mz)]*2); v=(y0+2+(h-4)*k/7)/A.height; U.append([((x0+2)/A.width,v),((x0+2+(w-4)*L/.3)/A.width,v)])
        T.grid('wood',np.array(P),np.array(U),flip=False,nor=np.array(N_,float))
    hw,hh=iw/2+t,ih/2+t; rail((-hw,-hh),(hw,-hh),(0,1),0); rail((hw,-hh),(hw,hh),(-1,0),0); rail((hw,hh),(-hw,hh),(0,-1),0); rail((-hw,hh),(-hw,-hh),(1,0),0); T.poly('wood',[(hw,-hh,-hz),(-hw,-hh,-hz),(-hw,hh,-hz),(hw,hh,-hz)],at(R,'b',A),(0,0,-1))
    pw,ph=.044,.0062; u=uvbox(R,'p',A,-pw/2,pw/2,-ph/2,ph/2); P_=Mesh(); P_.poly('plate',[(-pw/2,-hh+t/2-ph/2,hz+.0004),(pw/2,-hh+t/2-ph/2,hz+.0004),(pw/2,-hh+t/2+ph/2,hz+.0004),(-pw/2,-hh+t/2+ph/2,hz+.0004)],[u(-pw/2,-ph/2),u(pw/2,-ph/2),u(pw/2,ph/2),u(-pw/2,ph/2)],(0,0,1))
    write(OUT+'tray.glb',done({'tray':T,'tray_plate':P_}),{'felt':dict(tex='a',rough=1),'wood':dict(tex='a',rough=.42),'plate':dict(tex='a',rough=.35,metal=.5)},{'a':webp(A,72)})
# ------------------------------------------------------------------ the alarm keypad
def alarm():
    w,h,D=.118,.158,.026; N=int(w*5200); M_=int(h*5200); f=np.full((M_,N,3),(228,224,214.)); f+=(noise(M_,N,90,3,3)-.5)[...,None]*7+np.random.default_rng(1).normal(0,1.3,(M_,N,1)); im=pic(f); d=ImageDraw.Draw(im); X=lambda x:N/2+x*5200; Y=lambda y:M_/2-y*5200
    d.rounded_rectangle((X(-.049),Y(.068),X(.049),Y(.026)),16,fill=(58,58,60)); d.rounded_rectangle((X(-.049),Y(.068),X(.049),Y(.026)),16,outline=(170,166,156),width=3); text(d,(X(-.047),Y(-.0705)),'HARLOW COINS   114 CANAL ST',17,(116,112,104),anchor='lm',track=.03)
    for i,(t,c) in enumerate((('READY',(70,190,96)),('ARMED',(120,44,38)),('TROUBLE',(130,104,40)))): y=.0195; x=-.036+i*.032; d.ellipse((X(x)-7,Y(y)-7,X(x)+7,Y(y)+7),fill=c,outline=(90,88,84),width=2); text(d,(X(x)+14,Y(y)),t,17,(84,82,78),anchor='lm')
    keys='1 2 3 4 5 6 7 8 9 * 0 #'.split(); side=('ON','OFF','STAY','AWAY'); K_={}
    for k in keys+list(side):
        s=Image.new('RGB',(92,66),(206,203,194) if k in keys else (96,104,112)); q=ImageDraw.Draw(s); text(q,(46,34),k,50 if k in keys else 30,(44,46,50) if k in keys else (240,240,236),'b' if k in keys else 'c')
        a=np.asarray(s,float); m=noise(66,92,20,ord(k[0])+7,2); a-=(10*ss(.45,.8,m))[...,None]; s=pic(a)
        K_['k'+k]=s
    A,R=pack({'f':im,**K_,'s':sw((222,218,208)),'ks':sw((186,183,174)),'kd':sw((84,90,98)),'b':sw((168,164,154))},760); B=Mesh(); o=rrect(w,h,.010,5); B.slab('plastic',o,-D/2,D/2-.004,.0045,4,uvbox(R,'f',A,-w/2,w/2,-h/2,h/2),at(R,'b',A),at(R,'s',A)); z=D/2-.004; S=Mesh()
    bw,bh=.0172,.0122
    for i,k in enumerate(keys+list(side)):
        c,r_=(i%3,i//3) if i<12 else (3,i-12); x,y=-.0345+c*.0230,.0040-r_*.0176-.0; u=uvbox(R,'k'+k,A,x-bw/2,x+bw/2,y-bh/2,y+bh/2); B.slab('rubber',rrect(bw,bh,.0028,3,x,y),z-.0006,z+.0030,.0011,2,u,None,at(R,'ks' if i<12 else 'kd',A))
    sc=Image.new('RGB',(512,192),(150,170,120)); a=np.asarray(sc,float); yy,xx=np.mgrid[:192,:512]; a*=(1-.16*(np.hypot((xx-256)/256,(yy-96)/96)/1.4)**2)[...,None]; sc=pic(a); d=ImageDraw.Draw(sc); text(d,(256,64),'READY',84,(34,44,28),'b',track=.06); text(d,(256,142),'FRONT DOOR CLOSED',40,(34,44,28),'b',track=.02)
    q=[(-.044,.0315),(.044,.0315),(.044,.0625),(-.044,.0625)]; S.poly('screen',[(*p,z+.0003) for p in q],[(0,1),(1,1),(1,0),(0,0)],(0,0,1))
    write(OUT+'alarm.glb',done({'alarm':B,'alarm_screen':S}),{'plastic':dict(tex='a',rough=.55),'rubber':dict(tex='a',rough=.75),'screen':dict(tex='s',rough=.18,emit=(.10,.12,.07))},{'a':webp(A,72),'s':webp(sc,70)})
# ------------------------------------------------------------------ a phone
def phone():
    w,h,D=.0725,.1490,.0079; B=Mesh(); S=Mesh(); o=rrect(w,h,.0118,8); u=(0,0); B.slab('frame',o,-D/2,D/2,.0022,5,None,None,u,'glass','back'); q=rrect(w-.0062,h-.0062,.0092,7); f=lambda x,y:(x/(w-.0062)+.5,.5-y/(h-.0062)); S.add('screen',np.c_[q,np.full(len(q),D/2+.00012)],[(0,0,1)]*len(q),[f(*p) for p in q],ears(q))
    g=lambda x,y,wd,hh,z,b,m,r:B.slab(m,rrect(wd,hh,r,6,x,y),-D/2-z,-D/2+.0004,b,3,None,None,u)
    g(.0185,.0550,.0285,.0305,.0014,.0009,'back',.0085)
    for x,y in((.0118,.0615),(.0252,.0615),(.0118,.0485)): B.lathe('frame',[(.0052,.0006),(.0052,0),(.0044,-.0007),(.0040,-.0007)][::-1],22,u,(x,y,-D/2-.0014)); B.lathe('glass',[(.0041,0),(0,0)][::-1],22,u,(x,y,-D/2-.0018)); B.lathe('lens',[(.0019,0),(0,0)][::-1],14,u,(x,y,-D/2-.00185))
    B.lathe('flash',[(.0022,0),(0,0)][::-1],14,u,(.0252,.0485,-D/2-.00150))
    for sx,y,l in((1,.026,.0110),(-1,.034,.0085),(-1,.020,.0085)): B.slab('frame',rrect(.0010,l,.0004,2,sx*(w/2+.0002),y),-.0013,.0013,.0003,2,None,None,u)
    B.slab('dark',rrect(.0088,.0026,.0012,5,0,-h/2-.00000),-.0013,.0013,0,1,None,None,u) if False else None
    im=np.zeros((512,256,3)); yy,xx=np.mgrid[:512,:256]; im[:]=(1-yy/512.)[...,None]*np.array((40,50,66.))+(yy/512.)[...,None]*np.array((20,24,32.)); m={'frame':dict(color=(.23,.25,.28),rough=.34,metal=.6),'glass':dict(color=(.012,.013,.016),rough=.08),'back':dict(color=(.065,.085,.115),rough=.42),'lens':dict(color=(.03,.035,.08),rough=.05),'flash':dict(color=(.9,.86,.74),rough=.4),'screen':dict(tex='s',rough=.14)}
    write(OUT+'phone.glb',done({'phone':B,'phone_screen':S}),m,{'s':webp(pic(im),80)})
# ------------------------------------------------------------------ the photo lineup
def lineup():
    W_,H_l=.2159,.2794; k=4200; N,M_=int(W_*k),int(H_l*k); im=paper(N,M_,(250,249,245),3,2); d=ImageDraw.Draw(im); ink=(30,32,38); X=lambda m:m*k; text(d,(N/2,X(.0165)),'HARLAN COUNTY SHERIFF',44,ink,track=.06); text(d,(N/2,X(.0265)),'PHOTO LINEUP',62,ink,track=.10); d.line((X(.015),X(.0365),N-X(.015),X(.0365)),fill=ink,width=4); fr=[]
    fw,fh=.0540,.0720
    for i in range(6):
        c,r=i%3,i//3; x=.0170+c*.0640; y=.0445+r*.0930; g=np.zeros((int(fh*k),int(fw*k),3)); yy=np.linspace(0,1,g.shape[0])[:,None,None]; g[:]=np.array((206,212,218.))*(1-yy)+np.array((184,190,197.))*yy; im.paste(pic(g),(int(X(x)),int(X(y)))); d.rectangle((X(x),X(y),X(x+fw),X(y+fh)),outline=(70,74,82),width=4); d.ellipse((X(x+fw/2)-30,X(y+fh+.0085)-30,X(x+fw/2)+30,X(y+fh+.0085)+30),outline=ink,width=4); text(d,(X(x+fw/2),X(y+fh+.0085)),str(i+1),46,ink); fr.append([round(v,4) for v in(x/W_,y/H_l,(x+fw)/W_,(y+fh)/H_l)])
    for x,t,w in((.015,'WITNESS',.092),(.128,'DATE',.040)): text(d,(X(x),X(.2560)),t,28,(80,84,92),anchor='lm'); d.line((X(x+.024),X(.2590),X(x+.024+w-.012),X(.2590)),fill=(90,94,100),width=3)
    text(d,(N/2,X(.2705)),'The person may or may not be shown on this page.',26,(80,84,92),'b'); g=14; gx,gy=np.meshgrid(np.linspace(-1,1,11),np.linspace(1,-1,g)); z=.0030*gx**2+.0045*np.clip(gx+gy*-1-.9,0,2)**1.6; P=np.stack([gx*W_/2,gy*H_l/2,z],-1); UV=np.stack([(gx+1)/2,(1-gy)/2],-1); S=Mesh(); B=Mesh(); S.grid('sheet',P,UV,flip=True); B.grid('back',P-V(0,0,.00025),UV)
    write(OUT+'lineup.glb',done({'lineup_sheet':S,'lineup_back':B}),{'sheet':dict(tex='a',rough=.85),'back':dict(color=(.90,.89,.86),rough=.9)},{'a':webp(im,66)},extras=dict(frames=fr)); print('FRAMES u0,v0,u1,v1 from the top left',fr); im.save(TX+'lineup.png')
# ------------------------------------------------------------------ the yellow tag from the pole
def tag_pic(w=560):
    h=int(w*1.72); im=paper(w,h,(244,196,42),8,9); d=ImageDraw.Draw(im); ink=(26,24,20); k=w/560; X=lambda v:v*k
    text(d,(w/2,X(196)),'HARLAN COUNTY',X(74),ink,track=.04); text(d,(w/2,X(270)),'STREET LIGHTING',X(66),ink,track=.04); d.rectangle((X(40),X(318),w-X(40),X(325)),fill=ink); pen=(24,34,96)
    for i,(t,v) in enumerate((('LAMP','114-C'),('REPORTED OUT','NOV 2'),('REPAIRED','NOV 12'))): y=X(384+i*186); text(d,(X(44),y),t,X(50),ink,anchor='lm',track=.03); hand(im,(X(150),y+X(122)),v,X(86),pen,w=.105,seed=5+i); d.line((X(44),y+X(134),w-X(44),y+X(134)),fill=(90,72,20),width=max(2,int(X(4))))
    a=np.asarray(im,float); e=noise(h,w,int(w*.2),4,4); a*=(1-.16*ss(.58,.8,e))[...,None]; yy,xx=np.mgrid[:h,:w]; ed=np.minimum(np.minimum(xx,w-1-xx),np.minimum(yy,h-1-yy)); a*=(1-.18*np.exp(-ed/(6*k)))[...,None]; im=pic(a); d=ImageDraw.Draw(im); return im
def tag():
    im=tag_pic(); w,h=.078,.078*1.72; M=Mesh(); A,R=pack({'t':im,'e':sw((206,162,34)),'b':pic(np.asarray(paper(140,240,(226,180,44),2,10),float)),'g':sw((150,152,156))},580); c=.010; o=np.array([(-w/2,-h/2),(w/2,-h/2),(w/2,h/2-c),(w/2-c,h/2),(-w/2+c,h/2),(-w/2,h/2-c)]); f=uvbox(R,'t',A,-w/2,w/2,-h/2,h/2); fb=uvbox(R,'b',A,-w/2,w/2,-h/2,h/2,True)
    gx,gy=np.meshgrid(np.linspace(-1,1,7),np.linspace(1,-1,11)); x=gx*(w/2)*np.where((gy==1),1-c/(w/2),1.); y=gy*h/2; y=np.where((np.abs(gx)==1)&(gy==1),h/2-c*0,y); bend=lambda x,y:.0022*(x/(w/2))**2+.0035*np.clip(-y/(h/2)-.35,0,1)**2; x=np.where(gy==1,gx*(w/2-c),x)
    P=np.stack([x,y,bend(x,y)],-1); M.grid('tag',P,[[f(*p) for p in zip(a,b)] for a,b in zip(x,y)],flip=True); M.grid('tag',P-V(0,0,.0006),[[fb(*p) for p in zip(a,b)] for a,b in zip(x,y)])
    ey=h/2-.0125
    for s in(1,-1): pr=[(.0062,.0004),(.0058,.0011),(.0042,.0011),(.0034,.0003)]; M.lathe('eye',[(r,s*z-(0 if s>0 else .0006)) for r,z in(pr if s>0 else pr[::-1])],20,(0,0),(0,ey,0)); q=circ(.0035,16,0,ey); M.poly('hole',[(*p,.00035 if s>0 else -.00095) for p in q][::s],(0,0),(0,0,s))
    T=Mesh(); a=np.linspace(-math.pi/2,math.pi*1.5,26); T.tube('wire',np.c_[.004*np.sin(a*1)*.6+.0,ey+.0165+.0165*np.sin(a),.0085*np.cos(a)],.0009,6,(0,0)); h_=np.linspace(0,1,22)
    for g in(0,math.pi): T.tube('wire',np.c_[.0011*np.cos(h_*15+g),ey+.0325+h_*.015,.0011*np.sin(h_*15+g)],.0008,5,(0,0))
    write(OUT+'tag.glb',done({'tag':M,'tag_wire':T}),{'tag':dict(tex='a',rough=.62),'eye':dict(color=(.60,.61,.63),rough=.35,metal=.7),'hole':dict(color=(.05,.045,.03),rough=1),'wire':dict(color=(.42,.43,.44),rough=.45,metal=.6)},{'a':webp(A,74)})
# ------------------------------------------------------------------ the case folder
def folder():
    W_,H_f=.298,.226; mk=lambda s,c=(226,196,142):paper(512,392,c,s,9); f=mk(3); d=ImageDraw.Draw(f); a=np.asarray(f,float); yy,xx=np.mgrid[:392,:512]; a*=(1-.10*np.exp(-np.abs(yy-376)/3.)-.05*np.exp(-np.abs(yy-368)/2.))[...,None]; ed=np.minimum(np.minimum(xx,511-xx),yy); a*=(1-.10*np.exp(-ed/5.)*(noise(392,512,30,5)+.3))[...,None]; f=pic(a)
    lab=paper(384,80,(250,249,243),2,2); d=ImageDraw.Draw(lab); d.rectangle((0,0,384,11),fill=(170,44,36)); text(d,(192,47),'CASE FILE',50,(32,34,40),track=.10)
    st=np.full((64,256,3),(244,242,234.)); st*=(1-.22*(np.arange(64)%7==0))[:,None,None]; A,R=pack({'f':f,'e':sw((206,176,122)),'p':paper(256,196,(249,247,240),6,3),'st':pic(st)},620); M=Mesh(); L=Mesh(); e=at(R,'e',A)
    def leaf(o,z,b,uv,ub,th=.0004): return M.slab('card',o,z,z+th,0,1,uv,ub,e)
    r=.006; hw,hh=W_/2,H_f/2; front=np.array([(-hw,-hh),(hw,-hh),(hw,hh-.012),(hw-.004,hh-.008),(-hw+.004,hh-.008),(-hw,hh-.012)]); tx0,tx1=.030,.128; back=np.array([(-hw,-hh),(hw,-hh),(hw,hh-r),(hw-r,hh),(tx1+.010,hh),(tx1,hh+.0125),(tx0,hh+.0125),(tx0-.010,hh),(-hw+r,hh),(-hw,hh-r)])
    uf=uvbox(R,'f',A,-hw,hw,-hh,hh+.014); ub=uvbox(R,'f',A,-hw,hw,-hh,hh+.014,True); up=uvbox(R,'p',A,-hw,hw,-hh,hh)
    # the front leaf bows a little over the pages
    gx,gy=np.meshgrid(np.linspace(-hw,hw,9),np.array([hh-.008,.07,.03,-.02,-.07,-.100,-.1075,-.1105,-hh])); zf=lambda x,y:np.interp(y,[-hh,-.1105,-.1075,-.05,.03,hh],[.0004,.0046,.0066,.0082,.0088,.0074])+.0005*np.sin(x*18); P=np.stack([gx,gy,zf(gx,gy)],-1); M.grid('card',P,[[uf(*p) for p in zip(a_,b_)] for a_,b_ in zip(gx,gy)],flip=True); leaf(back,-.0008,0,uf,ub)
    for i,(dx,dy,g,z) in enumerate(((0.,0.,0.,.0006),(.002,.0022,.5,.0014),(-.003,.0010,-.7,.0023),(.001,.0034,.2,.0034),(.004,.0016,.9,.0045),(-.001,.0030,-.3,.0054))):
        w,h=.279,.2159; o=np.array([(-w/2,-h/2),(w/2,-h/2),(w/2,h/2),(-w/2,h/2)])@rot('z',g)[:2,:2].T+[dx,dy-.0010]; M.poly('card',[(*p,z) for p in o],[up(*p) for p in o],(0,0,1)); M.poly('card',[(o[2][0],o[2][1],z-.0009),(o[2][0],o[2][1],z),(o[3][0],o[3][1],z),(o[3][0],o[3][1],z-.0009)],at(R,'st',A),(0,1,0)); M.poly('card',[(o[1][0],o[1][1],z-.0009),(o[1][0],o[1][1],z),(o[2][0],o[2][1],z),(o[2][0],o[2][1],z-.0009)][::-1],at(R,'st',A),(1,0,0)); M.poly('card',[(o[3][0],o[3][1],z-.0009),(o[3][0],o[3][1],z),(o[0][0],o[0][1],z),(o[0][0],o[0][1],z-.0009)][::-1],at(R,'st',A),(-1,0,0))
    q=[(tx0+.004,hh+.0008),(tx1-.004,hh+.0008),(tx1-.004,hh+.0108),(tx0+.004,hh+.0108)]; L.poly('label',[(*p,.0003) for p in q],[(0,1),(1,1),(1,0),(0,0)],(0,0,1))
    write(OUT+'folder.glb',done({'folder':M,'folder_label':L}),{'card':dict(tex='a',rough=.88,double=True),'label':dict(tex='l',rough=.8)},{'a':webp(A,74),'l':webp(lab,80)})
if __name__=='__main__':
    for n in sys.argv[1:] or ['jacket','coin','key','tray','alarm','phone','lineup','tag','folder']: globals()[n]()
