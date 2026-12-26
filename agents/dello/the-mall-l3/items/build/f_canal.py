# Canal Street and Harlow Coins, from The Defender: redrawn by code at hand-held quality after defender/canal/build/street.py and behind.py
#   blender -b --python f_canal.py -- <ids>
import sys,os,json; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); import b_violin as BV; from b_violin import *; import l3_common as LC; import e_exhibits as EX
T_=SH.TMP+'/'; ex=lambda f,r=.5,me=0,**k:((1,1,1),r,T_+f+'.png',1,me,dict(ext=True,**k))
MT.update(mahog=((.92,.46,.30),.26,'walnut',1.5,0),mahogd=((.50,.24,.16),.30,'walnut',1.5,0),velvet=((1,1,1),.95,T_+'velvet.png',4.,0),brassd=((.62,.42,.17),.34,0,0,1),plate=ex('plate_harlow',.35,.7),cards=ex('cards',.8),evlabel=ex('ev_label',.7),evseal=ex('ev_seal',.35),roadclosed=ex('road_closed',.6),letters=ex('letters',.6),mirror=((.30,.32,.33),.08,0,0,1),
 ironp=((.045,.056,.051),.40,0,0,.25),ironrim=((.17,.185,.175),.30,0,0,1),whitein=((.74,.72,.66),.45,0,0,0),lampglow=((1.,.90,.70),.3,0,0,0,dict(e=1.)),blue=((.022,.052,.165),.32,0,0,0),bluel=((.034,.075,.215),.30,0,0,0),black=((.030,.030,.032),.5,0,0,0),
 teal=((.20,.33,.35),.14,0,0,0),shade=((1,1,1),.9,T_+'linen_shade.png',5.,0,dict(e=.62)),shadein=((1.,.86,.62),.9,0,0,0,dict(e=.95)),trimc=((.62,.50,.34),.8,0,0,0),white=((.66,.65,.61),.32,0,0,0),orange=((.72,.17,.018),.5,0,0,0),post=((.36,.29,.20),.8,'beech',1.2,0),
 case=((.105,.036,.028),.45,HPIC+'leat.webp',1/.16,0,dict(n=HPIC+'leat_n.webp',ns=.35)),lining=((.34,.10,.12),.95,0,0,0),horn=((.085,.050,.030),.18,0,0,0),tapec=((.80,.78,.72),.5,0,0,0))
for n in('silver','gold','copper'): MT['bed_'+n]=ex('tray_'+n,.95); MT['coins_'+n]=ex('tray_'+n,.36,.55)
_soft=S.box
def lightbox(m,size,T=None,b=.003,grain=None,edge=None,r=None,wear=1.,seg=2):
    """seg=1: a block with plain cut edges (44 triangles instead of about 150). seg=0: no cut edges at all"""
    if seg>1: return _soft(m,size,T,b,grain,edge,r,wear,seg)
    h=np.array(size,float)/2; grain=int(np.argmax(size)) if grain is None else grain; b=min(b,h.min()*.45) if seg else 0.; P=[];N=[];F=[]
    def poly(q,n):
        q=np.array(q); o=len(P); c=np.cross(q[1]-q[0],q[2]-q[0]); q=q if <email>(n)>0 else q[::-1]; P.extend(q); N.extend([np.array(n)/np.linalg.norm(n)]*len(q)); F.extend([(o,o+i,o+i+1) for i in range(1,len(q)-1)])
    def pt(sg,c): v=np.array(sg)*(h-b); v[c]=sg[c]*h[c]; return v      # corner sg, on the face that looks along axis c
    for c in range(3):
        u,v=[i for i in range(3) if i!=c]
        for sc in(-1,1):
            q=[]
            for su,sv in((-1,-1),(1,-1),(1,1),(-1,1)): g=[0,0,0]; g[c]=sc; g[u]=su; g[v]=sv; q.append(pt(g,c))
            n=[0.,0,0]; n[c]=sc; poly(q,n)
        if b:
            for su in(-1,1):
                for sv in(-1,1):
                    g0=[0,0,0]; g0[u]=su; g0[v]=sv; q=[]
                    for sc,ax in((-1,u),(1,u),(1,v),(-1,v)): g=list(g0); g[c]=sc; q.append(pt(g,ax))
                    n=[0.,0,0]; n[u]=su; n[v]=sv; poly(q,n)
    if b: [poly([pt((x,y,z),0),pt((x,y,z),1),pt((x,y,z),2)],(x,y,z)) for x in(-1,1) for y in(-1,1) for z in(-1,1)]
    P=np.array(P)+[0,0,h[2]]; N=np.array(N); S.add(m,P,N,S.boxuv(P,N,grain),np.array(F),np.zeros(len(P)),T,r)
S.box=lightbox
def flat(m,w,h,T,uv=((0,0),(1,0),(1,1),(0,1))):
    """a flat picture, w by h, facing up in its own space"""
    S.add(m,np.array([(-w/2,-h/2,0),(w/2,-h/2,0),(w/2,h/2,0),(-w/2,h/2,0)]),np.tile([0,0,1.],(4,1)),np.array(uv,float),np.array([(0,1,2),(0,2,3)]),np.zeros(4),T,fixuv=True)
def pane(q):
    """one sheet of glass from four corners, seen from outside in counter-clockwise order"""
    me=bpy.data.meshes.new('pane'); me.from_pydata([tuple(p) for p in q],[],[(0,1,2,3)]); o=bpy.data.objects.new('pane',me); bpy.context.scene.collection.objects.link(o); return o
def panes(L):
    vs=[];fs=[]
    for q in L: k=len(vs); vs+=[tuple(p) for p in q]; fs.append((k,k+1,k+2,k+3))
    me=bpy.data.meshes.new('panes'); me.from_pydata(vs,[],fs); o=bpy.data.objects.new('panes',me); bpy.context.scene.collection.objects.link(o); o.hide_render=True; return o
def raised(m,w,h,T,d=.012,rail=.052,md=None):
    """a framed cabinet panel: rails and stiles round a raised field. Stands on z=0, front toward -y"""
    def f():
        for x in(-1,1): S.box(m,(rail,d,h),at(x*(w/2-rail/2),-d/2,0),.0022,2,seg=1)
        for z in(0,h-rail): S.box(m,(w-2*rail,d,rail),at(0,-d/2,z),.0022,0,seg=1)
        iw,ih=w-2*rail,h-2*rail; e=.030; a=np.array([(-iw/2,-.0005,0),(iw/2,-.0005,0),(iw/2,-.0005,ih),(-iw/2,-.0005,ih)]); b=np.array([(-iw/2+e,-d*.72,e),(iw/2-e,-d*.72,e),(iw/2-e,-d*.72,ih-e),(-iw/2+e,-d*.72,ih-e)]); a[:,2]+=rail; b[:,2]+=rail
        for i in range(4):
            j=(i+1)%4; q=np.array([a[i],a[j],b[j],b[i]]); n=np.cross(q[1]-q[0],q[2]-q[0]); n/=np.linalg.norm(n); S.add(md or m,q,np.tile(n,(4,1)),q[:,[2,0]],np.array([(0,1,2),(0,2,3)]),np.zeros(4))
        S.add(m,b,np.tile([0,-1.,0],(4,1)),b[:,[2,0]],np.array([(0,1,2),(0,2,3)]),np.zeros(4))
    S.group(f,T)
def beading(m,w,d,z,prof,open_back=False):
    """a moulding that runs round a block w by d at height z. prof: (outward, up) from bottom to top"""
    P=[];U=[];F=[];c=[(-w/2,-d/2),(w/2,-d/2),(w/2,d/2),(-w/2,d/2)]; k=len(prof); L=np.r_[0,np.cumsum([math.dist(a,b) for a,b in zip(prof,prof[1:])])]
    for s in range(4):
        (x0,y0),(x1,y1)=c[s],c[(s+1)%4]; t=np.array([x1-x0,y1-y0])/math.dist((x0,y0),(x1,y1)); n=np.array([t[1],-t[0]]); ln=math.dist((x0,y0),(x1,y1)); o=len(P)
        for e,(px,py) in((-1,(x0,y0)),(1,(x1,y1))):
            for j,(a,b) in enumerate(prof): q=np.array([px,py])+n*a+t*a*e; P.append((q[0],q[1],z+b)); U.append(((ln+a if e>0 else -a),L[j]))
        for j in range(k-1): F+=[(o+j,o+k+j,o+k+j+1),(o+j,o+k+j+1,o+j+1)]
    P=np.array(P); S.add(m,P,np.tile([0,0,1.],(len(P),1)),np.array(U),np.array(F),np.zeros(len(P)))
def coin_tray(n):
    """a shallow wooden tray, velvet with round beds, real little discs for the coins"""
    w,h=.344,.236; J=json.load(open(T_+'tray_'+n+'.json'))
    def f():
        flat('bed_'+n,w,h,at(0,0,.0085))
        for s in(-1,1): S.box('mahog',(w+.028,.014,.019),at(0,s*(h/2+.007),0),.0022,0,seg=1); S.box('mahog',(.014,h,.019),at(s*(w/2+.007),0,0),.0022,1,seg=1)
        for u,v,r in J:
            k=13; a=np.arange(k)/k*2*PI+.13; c=np.array([(u-.5)*w,(v-.5)*h]); ring=lambda q,z:np.column_stack([c[0]+np.cos(a)*q,c[1]+np.sin(a)*q,np.full(k,z)]); P=np.vstack([ring(r,.0085),ring(r*.985,.0109)]); q=np.vstack([ring(r*.955,0),ring(r*.982,0)]); U=np.column_stack([q[:,0]/w+.5,q[:,1]/h+.5]); i=np.arange(k); j=(i+1)%k
            F=np.concatenate([np.stack([i,j,j+k],1),np.stack([i,j+k,i+k],1),np.array([(k,k+m_,k+m_+1) for m_ in range(1,k-1)])]); S.add('coins_'+n,P,np.tile([0,0,1.],(len(P),1)),U,F,np.zeros(len(P)),fixuv=True)
    return wmesh(take(f),'tray_'+n,wear=.0,weld=1e-6,angle=35)
def coin_case(id):
    """one glass case out of Harlow Coins, as customers see it from the front (-y)"""
    W,D=1.40,.56; zc=.535; zt=.985; zs=.765
    def f():
        S.box('mahogd',(W-.09,D-.09,.10),at(0,0,0),.004,0,seg=1); S.box('mahog',(W,D,.415),at(0,0,.098),.003,0,seg=1); beading('mahog',W,D,.098,[(.0,0),(.018,0),(.018,.030),(.013,.036),(.010,.046),(.0,.050)])
        n=3; pw=(W-.02)/n
        for i in range(n): raised('mahog',pw-.006,.350,at(-W/2+.01+pw*(i+.5),-D/2,.152)); raised('mahog',pw-.006,.350,at(-W/2+.01+pw*(i+.5),D/2,.152,rz=180)); S.lathe('brass',[(0,0),(.006,0),(.006,.008),(.011,.014),(.012,.020),(.008,.025),(0,.026)],at(-W/2+.01+pw*(i+.5)+(.17 if i<2 else -.17),D/2+.012,.345,rx=-90),14,.0008)
        for s in(-1,1): raised('mahog',D-.02,.350,at(s*W/2,0,.152,rz=90*s))
        beading('mahog',W,D,.505,[(0,0),(.006,.002),(.010,.010),(.020,.016),(.022,.022),(.022,.030),(.0,.031)]); S.box('mahog',(W+.03,D+.03,.0045),at(0,0,zc-.0045),.001,0,seg=1)
        S.box('velvet',(W-.034,D-.034,.006),at(0,0,zc-.001),.002,0,seg=1)
        # the brass frame: posts, rails, a rim round the top
        r=.016
        for x in(-1,1):
            for y in(-1,1): S.box('brass',(r,r,zt-zc+.004),at(x*(W/2-r/2),y*(D/2-r/2),zc-.004),.0028,2)
        for z,h in((zc-.003,.017),(zt-.016,.018)):
            for y in(-1,1): S.box('brass',(W-2*r,r-.002,h),at(0,y*(D/2-r/2),z),.0024,0,seg=1)
            for x in(-1,1): S.box('brass',(r-.002,D-2*r,h),at(x*(W/2-r/2),0,z),.0024,1,seg=1)
        # the shelf's brackets and its brass nosing; the shopkeeper's sliding doors with finger pulls and a lock
        S.box('glassedge',(W-.040,.0030,.0062),at(0,-.0508,zs+.0002),.0008,0,seg=1); S.box('brass',(W-.040,.007,.010),at(0,-.052,zs-.010),.0015,0,seg=1); S.box('brass',(W-.040,.007,.010),at(0,.222,zs-.010),.0015,0,seg=1)
        for x in(-1,1): S.box('brass',(.007,.272,.010),at(x*(W/2-.020),.085,zs-.010),.0015,1,seg=1)
        S.box('brass',(.012,.010,zt-zc-.03),at(0,D/2-.012,zc+.013),.002,2,seg=1); [S.lathe('brassd',[(0,0),(.014,0),(.0145,.002),(.012,.003),(.011,.0012),(0,.0010)],at(s*.075,D/2+.001,.75,rx=-90),16,.0003) for s in(-1,1)]; S.lathe('brass',[(0,0),(.010,0),(.010,.005),(.008,.007),(0,.007)],at(0,D/2-.006,.865,rx=-90),14,.0005)
        flat('plate',.30,.050,at(0,-D/2-.0135,.523-.018+.0,rx=90)) if 0 else None
        S.box('brass',(.306,.0040,.054),at(0,-D/2-.0125,.436),.0012,0,seg=1); flat('plate',.300,.050,at(0,-D/2-.0148,.463,rx=90))
        # three small cards in front of each row
        for k,x in enumerate((-.445,0,.445)):
            for (dx,y,z) in((0,-.246,zc+.006),):
                v0,v1=1-(k+1)/3,1-k/3
                def card(): S.box('paper',(.104,.0016,.036),at(0,.0010,0),.0003,0,seg=1); flat('cards',.103,.035,at(0,-.0001,.0180,rx=90),((0,v0),(1,v0),(1,v1),(0,v1)))
                S.group(card,at(x,y+.004,z,rx=-22))
    base=wmesh(take(f),'case',wear=.12,weld=4e-6,angle=36); TR=[coin_tray(n) for n in('silver','gold','copper')]; bpy.context.view_layer.update()
    lowT=[Matrix.Translation((x,-.103,zc+.012))@Matrix.Rotation(math.radians(5),4,'X') for x in(-.445,0,.445)]; hiT=[Matrix.Translation((x,.088,zs+.0055))@Matrix.Rotation(math.radians(6),4,'X') for x in(-.445,0,.445)]
    for i,t in enumerate(TR): t.matrix_world=lowT[i]
    cp={i+1:[hiT[(i+1)%3]@lowT[i].inverted()] for i in range(3)}
    a,b=W/2-.003,D/2-.003; z0,z1=zc+.006,zt-.002; i_=.018
    G=panes([[(-a,-b,z0),(a,-b,z0),(a,-b,z1),(-a,-b,z1)],[(a,-b,z0),(a,b,z0),(a,b,z1),(a,-b,z1)],[(-a,b,z0),(-a,-b,z0),(-a,-b,z1),(-a,b,z1)],[(a,b-.006,z0),(-a,b-.006,z0),(-a,b-.006,z1),(a,b-.006,z1)],[(-a,-b,z1),(a,-b,z1),(a,b,z1),(-a,b,z1)],[(-a+i_,-.050,zs),(a-i_,-.050,zs),(a-i_,.222,zs),(-a+i_,.222,zs)]])
    LC.GLASS_[:]=[(G,(.50,.64,.61),.050,.03)]
    done(id,[base]+TR,cp,size=2048,shelf=1280,q=78,ao=.5,ao_dist=.10,back=.55,under=.3,boost={'bed_silver':3.0,'coins_silver':3.0,'bed_gold':3.0,'coins_gold':3.0,'bed_copper':3.0,'coins_copper':3.0,'plate':2.2,'cards':2.6},view=(-.55,-1.4,.62)); peek(id,'close',(-.18,-.3,.72),2.7,(-.35,-1.2,.95)); peek(id,'trays',(-.32,-.2,.75),5.,(-.2,-1.,1.3)); peek(id,'back',(0,0,.5),1.2,(.7,1.4,.6))
def wall_case(id):
    """the cabinet behind the counter: cupboards below, albums and coin boards on the shelves"""
    W,D=1.42,.40; r_=np.random.default_rng(9)
    def f():
        S.box('mahogd',(W-.06,D-.05,.09),at(0,.02,0),.003,0,seg=1); S.box('mahog',(W,D,.80),at(0,0,.088),.003,2,seg=1); beading('mahog',W,D,.088,[(0,0),(.016,0),(.016,.030),(.010,.042),(0,.046)])
        for i in range(3): x=-W/2+.01+(W-.02)/3*(i+.5); raised('mahog',(W-.02)/3-.006,.715,at(x,-D/2,.142)); S.lathe('brass',[(0,0),(.006,0),(.006,.009),(.012,.016),(.013,.022),(.008,.027),(0,.028)],at(x+(.17 if i==0 else -.17),-D/2-.012,.56,rx=90),16,.0008)
        S.box('mahog',(W+.045,D+.035,.030),at(0,-.005,.886),.007,0); y0=D/2; dp=.24
        for x in(-W/2+.014,-.236,.236,W/2-.014): S.box('mahog',(.026,dp,1.20),at(x,y0-dp/2,.915),.0025,2,seg=1)
        S.box('mahogd',(W-.02,.012,1.20),at(0,y0-.007,.915),.001,2,seg=1)
        for z in(1.300,1.680): S.box('mahog',(W-.05,dp-.008,.024),at(0,y0-dp/2+.003,z),.0025,0,seg=1)
        S.box('mahog',(W+.01,dp+.02,.030),at(0,y0-dp/2-.008,2.112),.004,0,seg=1); beading('mahog',W+.006,dp+.016,2.140,[(0,0),(.006,.004),(.010,.018),(.026,.034),(.034,.040),(.034,.054),(0,.055)]); S.box('mahog',(W+.05,dp+.06,.005),at(0,y0-dp/2-.008,2.193),.001,0,seg=1)
        # albums: cloth spines in the shop's colours, gold bands
        cols=['alb%d'%i for i in range(6)]
        for z,hh in((1.3245,.30),(1.7045,.30)):
            for x0,x1 in((-W/2+.030,-.252),(-.220,.220),(.252,W/2-.030)):
                if (z>1.5 and x0==-.220) or (z<1.5 and x0>0): continue
                x=x0+.004
                while x<x1-.050:
                    w=float(r_.uniform(.030,.052)); h=float(r_.uniform(.245,.292)); c=cols[int(r_.integers(6))]; g=r_.random()
                    if g<.10: x+=.030; continue
                    T=at(x+w/2,y0-.108,z); S.box(c,(w-.002,.180,h),T,.004,2,seg=1); [S.box('goldline',(w-.006,.002,.0035),at(x+w/2,y0-.1985,z+h*k),.0004,0,seg=1) for k in(.14,.18,.82,.86)]; S.box('paper',(w*.62,.0012,.050),at(x+w/2,y0-.1984,z+h*.52),.0003,0,seg=1) if w>.036 else None; x+=w
        def board(n,x,y,z,w,rx):      # a tray stood up to be seen
            h=w*.236/.344; q=lambda:(S.box('mahogd',(w+.026,.014,h+.026),at(0,.008,0),.003,0,seg=1),flat('coins_'+n,w,h,at(0,.0002,h/2+.013,rx=90))); S.group(q,at(x,y,z,rx=rx))
        board('silver',0,y0-.150,1.7045,.372,-12); board('gold',-.0+.471,y0-.150,1.3245,.372,-12)
        board('copper',-.471,y0-.165,.916,.400,-14); board('silver',.471,y0-.165,.916,.400,-14); board('gold',0,y0-.165,.916,.400,-14)
    done(id,[wmesh(take(f),'wall',wear=.12,weld=4e-6,angle=36)],size=2048,shelf=1536,q=82,ao=.55,ao_dist=.12,back=.25,under=.3,boost={'coins_silver':2.6,'coins_gold':2.6,'coins_copper':2.6},view=(-.5,-1.5,.28)); peek(id,'close',(0,-.2,.68),2.6,(-.35,-1.4,.35)); peek(id,'low',(-.2,-.3,.42),2.6,(-.4,-1.3,.5))
for i,c in enumerate(((.040,.070,.125),(.150,.034,.030),(.036,.095,.062),(.135,.072,.036),(.040,.040,.045),(.36,.29,.18))): MT['alb%d'%i]=(c,.62,0,0,0)
MT['goldline']=((.78,.56,.24),.35,0,0,.9)
def bag(id):
    """the coin card, sealed in its evidence bag"""
    W,H=.112,.168; card=None
    K=EX.coin_parts(); K.matrix_world=Matrix.Translation((.001,-.0245,.0046))@Matrix.Rotation(math.radians(4),4,'Z')
    puff=lambda x,y:.0040*max(0,(1-abs(2*x/W)**4)*(1-abs(2*y/H)**4))**.6*(1+.12*math.sin(x*170+y*60)+.10*math.sin(y*120-x*70))+.0003
    def f():
        for s in(1,-1):      # the red seal, across the top on both sides, following the plastic
            n=11; y0,y1=.0680,.0776; P=[];U=[]
            for i in range(n):
                x=-W/2+.0012+(W-.0024)*i/(n-1)
                for k,y in enumerate((y0,y1)): P.append((x,y,.0046+s*(puff(x,y)+.0004))); U.append((i/(n-1) if s>0 else 1-i/(n-1),k))
            F=[q for i in range(n-1) for q in((i*2,i*2+2,i*2+3),(i*2,i*2+3,i*2+1))]; F=np.array(F); S.add('evseal' if s>0 else 'sealred',np.array(P),np.tile([0,0,s*1.],(len(P),1)),np.array(U,float),F if s>0 else F[:,::-1],np.zeros(len(P)),fixuv=True)
        for y in(-H/2+.0019,H/2-.0019): S.box('weld',(W,.0038,.0008),at(0,y,.0042),.0003,0,seg=1)      # the welded ends of the bag
        w,h=.088,.0454; nx,ny=9,4; P=[];U=[]      # the label, stuck on the front
        for j in range(ny):
            for i in range(nx): x=-w/2+w*i/(nx-1); y=.0185+h*j/(ny-1); P.append((x,y,.0046+puff(x,y)+.0003)); U.append((i/(nx-1),j/(ny-1)))
        F=[q for j in range(ny-1) for i in range(nx-1) for q in((j*nx+i,j*nx+i+1,j*nx+nx+i+1),(j*nx+i,j*nx+nx+i+1,j*nx+nx+i))]; F=np.array(F); P=np.array(P); S.add('evlabel',P,np.tile([0,0,1.],(len(P),1)),np.array(U,float),F,np.zeros(len(P)),fixuv=True); S.add('paper',P-[0,0,.0002],np.tile([0,0,-1.],(len(P),1)),np.array(U,float)*.05,F[:,::-1],np.zeros(len(P)))
    lab=wmesh(take(f),'label',weld=1e-6,angle=50)
    def sheet(x0,x1,y0,y1,nx,ny,s,lift=0):
        vs=[];fs=[]
        for j in range(ny):
            for i in range(nx): x=x0+(x1-x0)*i/(nx-1); y=y0+(y1-y0)*j/(ny-1); vs.append((x,y,.0046+s*(puff(x,y)+lift)))
        for j in range(ny-1):
            for i in range(nx-1): a=j*nx+i; q=(a,a+1,a+nx+1,a+nx); fs.append(q if s>0 else q[::-1])
        return vs,fs
    def join(L):
        V_=[];F_=[]
        for v,f_ in L: k=len(V_); V_+=v; F_+=[tuple(q+k for q in g) for g in f_]
        me=bpy.data.meshes.new('film'); me.from_pydata(V_,[],F_); me.polygons.foreach_set('use_smooth',np.ones(len(F_),bool)); o=bpy.data.objects.new('film',me); bpy.context.scene.collection.objects.link(o); o.hide_render=True; return o
    a,b=W/2,H/2; film=join([sheet(-a,a,-b,b,13,17,s) for s in(1,-1)]); e=.0042; seam=join([sheet(-a,-a+e,-b,b,2,17,s,.0001) for s in(1,-1)]+[sheet(a-e,a,-b,b,2,17,s,.0001) for s in(1,-1)]+[sheet(-a+e,a-e,-b,-b+e,13,2,s,.0001) for s in(1,-1)]+[sheet(-a+e,a-e,b-e,b,13,2,s,.0001) for s in(1,-1)])
    LC.GLASS_[:]=[(film,(.66,.72,.74),.075,.08),(seam,(.80,.84,.86),.30,.25)]
    done(id,[K,lab],size=2048,shelf=1024,q=88,normal=True,ao=.35,ao_dist=.004,under=1.,back=1.,boost={'coina':1.5,'coinb':1.5,'evlabel':1.3},ground=True); peek(id,'close',(0,-.15,.5),2.2,(-.35,-.8,1.4)); thumb(id,0,(-.2,-.75,1.5),1.12)
def solid_(m,prof,w,T=None,bev=.006,seg=2,smooth=1):
    """a side view (y,z), pushed out sideways to width w, with softened rims"""
    bm=bmesh.new(); A=[bm.verts.new((-w/2,y,z)) for y,z in prof]; C=[bm.verts.new((w/2,y,z)) for y,z in prof]; n=len(prof); bm.faces.new(A); bm.faces.new(C[::-1]); [bm.faces.new((A[i],C[i],C[(i+1)%n],A[(i+1)%n])) for i in range(n)]; bmesh.ops.recalc_face_normals(bm,faces=bm.faces)
    E=[e for e in bm.edges if len(e.link_faces)==2 and e.calc_face_angle(0)>math.radians(35)]
    if bev: bmesh.ops.bevel(bm,geom=E,offset=bev,segments=seg,profile=.5,affect='EDGES',clamp_overlap=True)
    bmesh.ops.triangulate(bm,faces=bm.faces); bm.normal_update(); bm.verts.index_update(); P=np.array([v.co[:] for v in bm.verts]); N=np.array([v.normal[:] for v in bm.verts]); F=np.array([[v.index for v in f.verts] for f in bm.faces]); bm.free(); S.add(m,P,N,P[:,[0,2]],F,np.zeros(len(P)),T)
def street_lamp(id):
    """the old iron post with the curled arm, from outside Harlow Coins"""
    def f():
        S.box('ironp',(.38,.38,.055),at(0,0,0),.008,0,seg=2); S.box('ironp',(.33,.33,.06),at(0,0,.05),.010,0,seg=2)
        for a in range(4): c,s=math.cos(a*PI/2+PI/4),math.sin(a*PI/2+PI/4); S.lathe('ironrim',[(.014,0),(.014,.007),(.009,.011),(0,.0115)],at(c*.222,s*.222,.055),6,.0004)
        S.lathe('ironp',[(.158,.105),(.162,.125),(.158,.148),(.146,.155),(.128,.185),(.119,.235),(.113,.60),(.116,.618),(.134,.628),(.141,.650),(.141,.690),(.134,.712),(.112,.725),(.094,.752),(.083,.80),(.078,.86),(.086,.872),(.086,.905),(.076,.918),(.065,.95)],None,24,.003)
        S.lathe('ironp',[(.063,.948),(.055,2.30),(.045,4.46)],None,16,0); S.lathe('ironp',[(.056,2.28),(.068,2.295),(.071,2.325),(.068,2.355),(.056,2.37)],None,20,.002); S.lathe('ironp',[(.046,4.13),(.068,4.17),(.092,4.205),(.098,4.24),(.092,4.275),(.068,4.31),(.046,4.35)],None,24,.002); S.lathe('ironp',[(.045,4.44),(.056,4.450),(.056,4.485),(.040,4.50),(.030,4.52)],None,18,.002)
        for a in range(8): t=(a+.5)/8*2*PI; S.tube('ironp',[(math.cos(t)*r,math.sin(t)*r,z) for r,z in((.118,.24),(.1145,.42),(.1135,.60))],.0075,None,n=6)      # the raised ribs of the foot
        S.box('ironp',(.085,.012,.20),at(0,-.111,.30),.004,2); S.lathe('ironrim',[(0,0),(.007,0),(.007,.004),(0,.0055)],at(.026,-.117,.40,rx=90),10,.0005)           # the little door for the wires
        pts=[(0,0,4.42)]+[(.56-.56*math.cos(t),0,4.62+.56*math.sin(t)) for t in np.linspace(0,PI*.965,22)]+[(1.12,0,4.70)]; S.tube('ironp',pts,.0285,None,n=12)
        q=((.03,4.20),(.16,4.86),(.58,4.72),(.668,5.168)); bz=lambda t:tuple(sum(c*p[i] for c,p in zip(((1-t)**3,3*t*(1-t)**2,3*t*t*(1-t),t**3),q)) for i in(0,1)); S.tube('ironp',[(bz(t)[0],0,bz(t)[1]) for t in np.linspace(0,1,16)],.0135,None,n=8)
        sp=[(.2824+.175*(1-.80*t)*math.cos(2.3666+t*3.2*PI),0,4.8918+.175*(1-.80*t)*math.sin(2.3666+t*3.2*PI)) for t in np.linspace(0,1,46)]; S.tube('ironp',sp,[.0125-.004*i/45 for i in range(46)],None,n=8); S.lathe('ironp',[(0,-.018),(.013,-.013),(.018,0),(.013,.013),(0,.018)],at(sp[-1][0],0,sp[-1][2]),12,0); S.lathe('ironp',[(0,-.024),(.021,-.017),(.024,0),(.021,.017),(0,.024)],at(sp[0][0],0,sp[0][2]),12,0)         # a curl that ties the arm to its brace
        S.lathe('ironp',[(0,-.034),(.028,-.024),(.034,0),(.028,.024),(0,.034)],at(.668,0,5.168,ry=90),16,.002)
        H=at(1.12,0,4.52); S.lathe('ironp',[(.252,-.040),(.240,.004),(.212,.056),(.170,.112),(.120,.155),(.082,.177),(.075,.190),(.057,.200),(.057,.224),(.050,.236),(.030,.250),(.022,.268),(0,.272)],H,40,.002)
        S.lathe('ironrim',[(.246,-.050),(.257,-.055),(.265,-.047),(.262,-.037),(.251,-.034)],H,40,.001); S.lathe('whitein',[(0,.125),(.085,.118),(.150,.092),(.200,.050),(.232,.004),(.247,-.047)],H,40,0); S.lathe('brassd',[(.152,-.026),(.160,-.040),(.172,-.042),(.177,-.030),(.168,-.016),(.150,-.010)],H,32,.001)
        S.lathe('lampglow',[(0,-.244),(.030,-.241),(.062,-.232),(.095,-.215),(.125,-.189),(.148,-.155),(.161,-.118),(.166,-.078),(.163,-.040),(.156,-.010)],H,32,0)
    done(id,[wmesh(take(f),'post',wear=.18,weld=4e-6,angle=42)],size=2048,shelf=1024,q=82,ao=.4,ao_dist=.12,back=1.,under=1.,view=(-.42,-1.5,.12)); peek(id,'lamp',(.25,0,.91),4.2,(-.5,-1.4,-.25)); peek(id,'foot',(-.36,0,.09),4.6,(-.6,-1.3,.5))
def letter_box(id):
    """the round-topped blue letter box on the corner"""
    def f():
        n=14; prof=[(.265,.15),(.265,.975)]+[(.265*math.cos(t),.975+.265*math.sin(t)) for t in np.linspace(0,PI,n+1)[1:-1]]+[(-.265,.975),(-.265,.15)]; solid_('blue',prof,.545,None,.010,2)
        for x in(-1,1):       # the side walls stand a hair proud, the way folded steel does; four feet
            solid_('blue',[(y*1.022,.150+(z-.15)*1.010-.002) for y,z in prof],.012,at(x*.268,0,0),.004,1)
            for y in(-1,1): S.box('ironp',(.055,.055,.165),at(x*.215,y*.205,0),.006,2); S.box('ironp',(.085,.085,.012),at(x*.215,y*.205,0),.003,0,seg=1)
        arc=lambda r0,r1,a,b,k=9:[(-r1*math.cos(t),.975+r1*math.sin(t)) for t in np.linspace(a,b,k)]+[(-r0*math.cos(t),.975+r0*math.sin(t)) for t in np.linspace(b,a,k)]
        solid_('bluel',arc(.262,.280,-.02,.98),.420,None,.004,2); solid_('dark',arc(.262,.2665,.98,1.06,3),.415,None,0)                          # the flap you pull down
        a_=.17; y0,z0=-.280*math.cos(a_),.975+.280*math.sin(a_); S.tube('steel',[(-.14,y0+.004,z0),(-.14,y0-.026,z0+.002),(-.125,y0-.036,z0+.002),(.125,y0-.036,z0+.002),(.14,y0-.026,z0+.002),(.14,y0+.004,z0)],.0075,None,n=10); [S.lathe('steel',[(.016,0),(.016,.004),(.010,.007),(0,.007)],at(s*.14,y0+.001,z0,rx=80),14,.0008) for s in(-1,1)]
        S.box('bluel',(.415,.014,.575),at(0,-.2690,.245),.005,2); S.tube('blue',[(-.214,-.2745,.27),(-.214,-.2745,.795)],.0095,None,n=8); S.lathe('steel',[(0,0),(.017,0),(.017,.004),(.0145,.006),(0,.006)],at(.165,-.2758,.50,rx=90),18,.0008); S.box('dark',(.0026,.0012,.012),at(.165,-.2822,.494),.0003,2,seg=1)
        S.box('white',(.206,.0030,.146),at(0,-.2770,.617),.0008,0,seg=1); flat('letters',.200,.140,at(0,-.27865,.690,rx=90)); [S.lathe('steel',[(0,0),(.004,0),(.0035,.0018),(0,.0024)],at(sx*.0965,-.2784,.690+sz*.0665,rx=90),8,.0002) for sx in(-1,1) for sz in(-1,1)]
        for x in(-1,1): S.box('bluel',(.008,.36,.50),at(x*.2735,0,.30),.003,2)
    done(id,[wmesh(take(f),'box',wear=.10,weld=4e-6,angle=38)],size=2048,shelf=1024,q=82,ao=.5,ao_dist=.10,back=.6,under=.4,boost={'letters':2.4},view=(-.6,-1.4,.42)); peek(id,'close',(0,-.4,.72),2.4,(-.45,-1.3,.45))
def road_closed(id):
    """the wooden barrier across the end of Canal Street"""
    def f():
        for z in(.50,.84):
            S.box('white',(2.30,.032,.20),at(0,0,z),.004,0,seg=2); [flat('stripes',2.292,.192,at(0,s*.01635,z+.100,rx=90,ry=0)@(S.rot('y',180) if s>0 else np.eye(4)),((0,0),(1,0),(1,1),(0,1))) for s in(-1,1)]
        for x in(-.93,.93):
            for s in(-1,1): lean=math.degrees(math.atan2(.27,1.12)); S.box('post',(.075,.034,1.165),at(x,s*.310,0)@S.rot('x',s*lean),.004,2); 
            S.box('post',(.034,.40,.070),at(x+.0555,0,.20),.004,1); [S.lathe('steel',[(.011,0),(.011,.006),(.006,.009),(0,.009)],at(x+.073,s*.165,.235,ry=90),6,.0006) for s in(-1,1)]
            for z in(.60,.94): S.lathe('steel',[(.013,0),(.013,.004),(.008,.0075),(0,.008)],at(x,-.0165-(1.13-z)*.0,z,rx=90),12,.0006)
        for x in(-.45,.45): S.box('post',(.045,.030,.66),at(x,.0315,.80),.003,2); [S.lathe('steel',[(.011,0),(.011,.004),(.006,.007),(0,.0075)],at(x,-.0165,z,rx=90),12,.0006) for z in(.90,.98)]
        S.box('white',(1.24,.014,.31),at(0,.0085,1.115),.003,0,seg=2); flat('roadclosed',1.232,.302,at(0,.00125,1.270,rx=90)); [S.lathe('steel',[(.010,0),(.010,.003),(.006,.006),(0,.0065)],at(x,.0012,z,rx=90),12,.0005) for x in(-.45,.45) for z in(1.150,1.390)]
    done(id,[wmesh(take(f),'barrier',wear=.10,weld=4e-6,angle=38)],drop=False,size=2048,shelf=1536,q=82,ao=.45,ao_dist=.10,back=.6,under=.3,boost={'roadclosed':1.8,'stripes':1.5},view=(-.5,-1.5,.38)); peek(id,'close',(-.1,-.1,.78),2.4,(-.45,-1.3,.3)); peek(id,'back',(0,0,.5),1.2,(.6,1.4,.4))
def reading_lamp(id):
    """the lamp from Mrs. Whitcomb's night table"""
    def f():
        S.lathe('brassd',[(0,0),(.066,0),(.070,.004),(.070,.012),(.062,.017),(.050,.0185),(0,.0185)],None,36,.0008)
        S.lathe('teal',[(.040,.017),(.046,.022),(.052,.034),(.074,.066),(.087,.105),(.088,.142),(.077,.180),(.056,.212),(.036,.236),(.027,.252),(.026,.262),(.031,.267),(.0318,.270),(.031,.274),(.020,.277)],None,40,0)
        for z,r in((.072,.0778),(.196,.0675)): S.lathe('brass',[(r-.004,z-.0032),(r+.0002,z-.0022),(r+.0008,z),(r-.0002,z+.0022),(r-.005,z+.0032)],None,40,0)
        S.lathe('brass',[(.019,.275),(.021,.278),(.019,.284),(.0085,.289),(.0085,.306),(.0165,.311),(.0185,.318),(.0185,.352),(.015,.358),(0,.358)],None,24,.0008); S.tube('brass',[(.017,0,.334),(.034,0,.334)],.0022,None,n=8); S.lathe('ebony',[(0,0),(.0045,.001),(.0055,.005),(.0045,.009),(0,.010)],at(.033,0,.334,ry=90),12,.0008)
        S.lathe('lampglow',[(.010,.356),(.014,.366),(.026,.386),(.031,.404),(.029,.420),(.018,.433),(0,.437)],None,20,0)
        zb,zt,rb,rt=.318,.528,.150,.088; k=40
        S.lathe('shade',[(rb,zb),(rt,zt)],None,k,0); S.lathe('shadein',[(rt-.0016,zt),(rb-.0016,zb)],None,k,0)
        for r,z in((rb,zb),(rt,zt)): S.tube('trimc',[(math.cos(t)*(r-.0004),math.sin(t)*(r-.0004),z) for t in np.linspace(0,2*PI,k+1)],.0030,None,n=6,caps=False)
        for a in range(3): t=a*2*PI/3+.5; S.tube('brass',[(math.cos(t)*.012,math.sin(t)*.012,.500),(math.cos(t)*rt*.96,math.sin(t)*rt*.96,zt-.004)],.0016,None,n=6)
        S.tube('brass',[(.020,0,.350),(.040,0,.372),(.040,0,.440),(.020,0,.486),(0,0,.496),(-.020,0,.486),(-.040,0,.440),(-.040,0,.372),(-.020,0,.350)],.0015,None,n=6); S.lathe('brass',[(.0045,.494),(.0065,.502),(.0045,.510),(.0075,.518),(.0065,.527),(0,.533)],None,16,.0006)
        for i in range(24): t=i/24*2*PI; S.tube('trimc',[(math.cos(t)*rb*1.002,math.sin(t)*rb*1.002,zb+.002),(math.cos(t)*rt*1.002,math.sin(t)*rt*1.002,zt-.002)],.0009,None,n=4,caps=False)
    done(id,[wmesh(take(f),'lamp',wear=.05,weld=1e-6,angle=40)],size=1024,shelf=768,q=84,ao=.35,ao_dist=.03,back=1.,under=.8,view=(-.35,-1.5,.22)); peek(id,'close',(0,-.2,.35),2.3,(-.4,-1.3,.45)); peek(id,'under',(0,0,.7),1.8,(-.3,-1.2,-.5))
def spectacles(id):
    """folded reading glasses in their open, worn case"""
    n=30; rim=[(.0270*math.copysign(abs(math.cos(t))**.88,math.cos(t)),.0205*math.copysign(abs(math.sin(t))**.88,math.sin(t))*(.92 if math.sin(t)<0 else 1)) for t in np.linspace(0,2*PI,n+1)]; Z=.0245
    def tray(T,lid=False):
        def g():
            o=[(sx*.0,0) for sx in(1,)]; L,W,h=.172,.074,(.020 if not lid else .013); r=.022
            def ringp(l,w,rr,z): return [(cx+rr*math.cos(t),cy+rr*math.sin(t),z) for cx,cy,a in((l/2-rr,w/2-rr,0),(-l/2+rr,w/2-rr,PI/2),(-l/2+rr,-w/2+rr,PI),(l/2-rr,-w/2+rr,1.5*PI)) for t in np.linspace(a,a+PI/2,7)]
            rows=[(-.010,.004,.0,'case'),(-.002,.0012,.0,'case'),(0,.005,0,'case'),(0,h-.0012,0,'case'),(-.0008,h,0,'case'),(-.0026,h,0,'case')]; P=[ringp(L+2*a,W+2*a,r+a,z) for a,z,_,_ in rows]; k=len(P[0])
            def skin(m,R,cap0=False,cap1=False,uvs=1.):
                V_=np.array([q for a in R for q in a]); F=[t for i in range(len(R)-1) for j in range(k) for t in((i*k+j,i*k+(j+1)%k,(i+1)*k+(j+1)%k),(i*k+j,(i+1)*k+(j+1)%k,(i+1)*k+j))]; F+=[(0,j+1,j) for j in range(1,k-1)] if cap0 else []; e=(len(R)-1)*k; F+=[(e,e+j,e+j+1) for j in range(1,k-1)] if cap1 else []
                an=np.arctan2(V_[:,1],V_[:,0]); flatp=np.abs(V_[:,2]-V_[:,2].min())<.002; U=np.where(flatp[:,None],V_[:,:2],np.column_stack([an*.055,V_[:,2]])); S.add(m,V_,np.tile([0,0,1.],(len(V_),1)),U,np.array(F),np.zeros(len(V_)))
            P[0]=[(x,y,0) for x,y,_ in P[0]]; P[1]=[(x,y,.0014) for x,y,_ in P[1]]; skin('case',P,cap0=True); skin('lining',[ringp(L-.0052,W-.0052,r-.0026,h),ringp(L-.0064,W-.0064,r-.0032,.006),ringp(L-.014,W-.014,r-.007,.0032)],cap1=True)
        S.group(g,T)
    def f():
        tray(np.eye(4)); tray(at(0,.0375,.0205)@S.rot('x',112)@at(0,.037,0)@at(0,0,0),True)
        S.tube('brassd',[(-.055,.0385,.0200),(.055,.0385,.0200)],.0022,None,n=8)
        for s in(-1,1):
            S.tube('horn',[(s*.0355+x,y-.002,Z+.0000) for x,y in rim],.0019,None,n=8,caps=False)
            S.tube('horn',[(s*.0610,.0065,Z),(s*.0665,.0085,Z-.0006),(s*.0675,.0110,Z-.0025),(s*.0640,.0135,Z-.0042-.0008*s),(s*.02,.0150+s*.0016,Z-.0058-.0010*s),(-s*.030,.0150+s*.0016,Z-.0066-.0010*s),(-s*.048,.0118+s*.0016,Z-.0070-.0010*s),(-s*.0615,.0030+s*.0016,Z-.0076-.0010*s)],[.0018,.0019,.0019,.0018,.0016,.0017,.0021,.0019],None,n=8); S.lathe('brass',[(0,-.0022),(.0011,-.0022),(.0011,.0022),(0,.0022)],at(s*.0668,.0095,Z-.0012),8,.0002)
            S.tube('horn',[(s*.0100,-.004,Z),(s*.0085,-.0085,Z-.0025),(s*.0100,-.0130,Z-.0040)],[.0009,.0009,.0009],None,n=6); S.lathe('bone',[(0,-.0012),(.0026,-.0006),(.0026,.0006),(0,.0012)],at(s*.0100,-.0132,Z-.0042)@S.rot('y',90-s*25),10,.0003)
        S.tube('horn',[(-.0098,.0050,Z),(-.0055,.0080,Z+.0006),(0,.0092,Z+.0008),(.0055,.0080,Z+.0006),(.0098,.0050,Z)],.0020,None,n=8)
    ob=wmesh(take(f),'case',wear=.10,weld=1e-6,angle=45); L=[]
    for s in(-1,1): c=(s*.0355,-.002,Z+.0008); r=[(s*.0355+x*.97,y*.97-.002,Z) for x,y in rim[:-1]]; L+=[[c,r[i],r[(i+1)%n]] for i in range(n)]
    vs=[];fs=[]
    for q in L: k=len(vs); vs+=q; fs.append((k,k+1,k+2))
    me=bpy.data.meshes.new('lens'); me.from_pydata(vs,[],fs); bm=bmesh.new(); bm.from_mesh(me); bmesh.ops.remove_doubles(bm,verts=bm.verts,dist=1e-6); [setattr(q,'smooth',True) for q in bm.faces]; bm.to_mesh(me); bm.free(); o=bpy.data.objects.new('lens',me); bpy.context.scene.collection.objects.link(o); o.hide_render=True; LC.GLASS_[:]=[(o,(.62,.72,.74),.12,.03)]
    done(id,[ob],size=1024,shelf=768,q=86,normal=True,ao=.4,ao_dist=.008,back=.8,under=.8,view=(-.45,-1.2,.85)); peek(id,'close',(0,-.2,.35),2.,(-.35,-1.,1.1))
def bandstand(id):
    """the white bandstand from the square: eight sides, green roof, a step up at the front"""
    R=3.30; ap=R*math.cos(PI/8); side=2*R*math.sin(PI/8); O=S.rot('z',22.5); V8=[(math.cos(PI/8+i*PI/4),math.sin(PI/8+i*PI/4)) for i in range(8)]
    face=lambda i,r=0.,z=0.:at(0,0,0,rz=i*45)@at(0,-ap-r,z)      # the middle of side i, its front toward -y; side 0 is the front
    def f():
        S.lathe('stonec',[(R+.10,0),(R+.10,.085),(R+.055,.11),(R+.055,.12)],O,8,.006); S.lathe('white',[(R+.02,.118),(R+.02,.20)],O,8,0); S.lathe('white',[(R+.02,.60),(R+.02,.655),(R+.09,.675),(R+.11,.70),(R+.11,.742),(R+.10,.75),(R-.02,.75)],O,8,.006); S.lathe('stonec',[(R-.02,.11),(R-.02,.66)],O,8,0)
        P=np.array([[x*(R+.0),y*(R+.0),.7505] for x,y in V8]); S.add('deck',P,np.tile([0,0,1.],(8,1)),P[:,:2]/6.8+.5,np.array([(0,i,i+1) for i in range(1,7)]),np.zeros(8),fixuv=True)
        for i in range(8):
            if i: flat('skirt',side-.02,.42,face(i,.004,.40)@S.rot('x',90))
            for s_ in(-1,1): S.box('white',(.085,.028,.42),face(i,.014,.19)@at(s_*(side/2-.045),0,0),.004,2,seg=1)
            S.box('white',(.075,.075,.42),at(V8[i][0]*(R-.012),V8[i][1]*(R-.012),.19,rz=45*i+22.5),0,2,seg=0)      # closes the corner of the skirt
            # post at corner i: square foot, slimmer turned middle, square head
            x,y=V8[i]; T=at(x*R*.945,y*R*.945,0,rz=45*i+22.5); S.box('white',(.165,.165,.16),T@at(0,0,.75),.006,2,seg=1); S.box('white',(.135,.135,.90),T@at(0,0,.90),.008,2,seg=1); S.lathe('white',[(.060,1.80),(.074,1.815),(.074,1.84),(.052,1.87),(.050,1.95),(.060,2.25),(.055,2.70),(.047,2.86),(.062,2.885),(.062,2.905),(.050,2.925)],T,14,0); S.box('white',(.130,.130,.40),T@at(0,0,2.92),.008,2,seg=1)
            # rails and balusters, open at the front
            Tm=at(0,0,0,rz=i*45)@at(0,-ap*.945,0); L=side*.945-.135
            if i:
                S.box('white',(L,.078,.052),Tm@at(0,0,1.632),.008,0,seg=1); S.box('white',(L,.046,.050),Tm@at(0,0,.862),.005,0,seg=1); n=11
                for j in range(n): S.box('white',(.034,.034,.722),Tm@at((j+1-(n+1)/2)*L/(n+.6),0,.911),0,2,seg=0)
            # the arched brackets under the beam, both ways out of every post, and the scalloped edge
            Bk=[(0,0),(.42,0),(.42,-.045)]+[(.42-.375*math.sin(t),-.045-.375*(1-math.cos(t))) for t in np.linspace(.12,PI/2,8)]+[(.045,-.50),(0,-.50)]
            for s_ in(-1,1): solid_('white',[(s_*(-L/2+a_),b_) for a_,b_ in Bk],.034,Tm@at(0,0,3.19)@S.rot('z',90) if 0 else Tm@at(0,0,3.19)@np.array([[0,1.,0,0],[1.,0,0,0],[0,0,1.,0],[0,0,0,1.]]),0,1)
            m=9; q=side*1.0/m; T2=face(i,.030,3.17)
            for j in range(m): c=(j+.5-m/2)*q; p=[(c-q/2,0,0),(c+q/2,0,0)]+[(c+q/2*math.cos(t),0,-.052-q*.42*math.sin(t)) for t in np.linspace(0,PI,8)]; p=np.array(p); S.add('white',p,np.tile([0,-1.,0],(len(p),1)),p[:,[0,2]],np.array([(0,k+1,k) for k in range(1,len(p)-1)])[:,[0,2,1]] if 0 else np.array([(0,k,k+1) for k in range(1,len(p)-1)])[:,::-1],np.zeros(len(p)),T2)
        S.lathe('white',[(R+.02,3.155),(R+.045,3.16),(R+.045,3.19),(R+.02,3.20),(R+.02,3.36),(R+.055,3.375),(R+.12,3.42),(R+.14,3.46)],O,8,.004); S.lathe('white',[(R-.20,3.44),(R-.20,3.155),(R+.02,3.155)],O,8,0)
        S.lathe('creamc',[(.02,4.10),(1.4,3.88),(R-.20,3.44)][::1],O,8,0); [S.tube('white',[(x*.06,y*.06,4.075),(x*1.4,y*1.4,3.860),(x*(R-.22),y*(R-.22),3.425)],.030,None,n=5) for x,y in V8]
        S.lathe('brass',[(.055,4.02),(.060,4.05),(.030,4.08),(0,4.09)],None,16,.002); S.tube('brass',[(0,0,4.05),(0,0,3.62)],.009,None,n=8); S.lathe('brass',[(.030,3.585),(.045,3.60),(.045,3.625),(.012,3.65)],None,16,.002); S.lathe('lampglow',[(0,3.335),(.055,3.345),(.105,3.385),(.128,3.45),(.115,3.52),(.075,3.575),(.042,3.592)],None,20,0)
        # the green roof, a little bell shaped, with a rib on every corner and seams between
        Rf=[(3.78,3.455),(3.80,3.475),(3.78,3.500),(3.05,3.735),(2.30,4.045),(1.62,4.420),(1.04,4.790)]; S.lathe('roofg',Rf,O,8,0); S.lathe('white',[(R-.02,3.445),(3.77,3.452)][::1],O,8,0)
        for i in range(8):
            x,y=V8[i]; S.tube('roofg',[(x*r,y*r,z+.012) for r,z in Rf[2:]],.026,None,n=6)
            t0=(i+.5)*PI/4+PI/8
            for d in(-.27,0,.27): S.tube('roofg',[(math.cos(t0)*r*math.cos(PI/8)-math.sin(t0)*d*r*.76,math.sin(t0)*r*math.cos(PI/8)+math.cos(t0)*d*r*.76,z+.006) for r,z in Rf[2:]],.012,None,n=4,caps=False)
        S.lathe('white',[(1.06,4.755),(1.06,4.82),(1.00,4.84),(1.00,5.25),(1.06,5.275),(1.10,5.30)],O,8,.004)
        for i in range(8):
            T=at(0,0,0,rz=i*45)@at(0,-math.cos(PI/8),4.865); w=.60; S.box('dark',(w-.04,.004,.345),T@at(0,-.004,.010),.0005,0,seg=1); [S.box('white',(w-.03,.030,.010),T@at(0,-.016,.045+j*.054)@S.rot('x',35),0,0,seg=0) for j in range(6)]
            for a_,b_,z_,h_ in((0,w,0,.028),(0,w,.337,.028)): S.box('white',(b_,.030,h_),T@at(a_,-.012,z_),0,0,seg=0)
            for s_ in(-1,1): S.box('white',(.030,.030,.365),T@at(s_*(w/2),-.012,0),0,2,seg=0)
        R2=[(1.40,5.290),(1.42,5.305),(1.40,5.325),(1.02,5.480),(.66,5.700),(.32,5.990),(.075,6.260)]; S.lathe('roofg',R2,O,8,0); S.lathe('white',[(1.08,5.292),(1.40,5.290)],O,8,0); [S.tube('roofg',[(x*r,y*r,z+.008) for r,z in R2[2:]],.017,None,n=6) for x,y in V8]
        S.lathe('goldline',[(.085,6.235),(.090,6.262),(.055,6.290),(.040,6.330),(.072,6.375),(.098,6.430),(.098,6.470),(.072,6.525),(.036,6.560),(.028,6.600),(.040,6.625),(.028,6.650),(.012,6.760),(0,6.860)],None,16,0)
        for j in range(4): S.box('stonec',(2.02,.34+.0,.1875*(4-j)-.0),at(0,-ap-.06-.17-j*.30,0),.010,0,seg=1)
        for s_ in(-1,1):
            x=s_*1.03; S.box('white',(.105,.105,1.02),at(x,-ap-1.20,0),.007,2,seg=1); S.lathe('white',[(.050,1.015),(.066,1.03),(.066,1.045),(.045,1.06),(.060,1.095),(.045,1.135),(0,1.150)],at(x,-ap-1.20,0),12,0)
            for z0,z1,r in((1.60,.93,.030),(.98,.33,.020)): S.tube('white',[(x,-ap*.945-.05,z0),(x,-ap-1.17,z1)],r,None,n=8)
            for j in range(4): t=(j+1)/5; y0=-ap*.945-.05; y1=-ap-1.17; S.box('white',(.030,.030,.62),at(x,y0+(y1-y0)*t,.985+(.335-.985)*t),0,2,seg=0)
    done(id,[wmesh(take(f),'stand',wear=.06,weld=2e-5,angle=36)],size=2048,shelf=1024,q=76,ao=.5,ao_dist=.7,back=.9,under=.8,view=(-.45,-1.5,.35)); peek(id,'close',(0,-.4,.30),2.3,(-.4,-1.4,.25)); peek(id,'inside',(0,0,.42),2.2,(-.25,-1.5,-.12)); peek(id,'roof',(0,0,.78),2.2,(-.5,-1.3,.7))
def van(id):
    """the plain white delivery van from Canal Street, drawn along x with its nose to +x, then turned to face the front"""
    lerp=lambda tb,x:float(np.interp(x,[q[0] for q in tb],[q[1] for q in tb])); ZT=[(-2.75,2.17),(-2.725,2.265),(-2.66,2.318),(-2.5,2.342),(-1.4,2.362),(0,2.362),(.85,2.335),(1.10,2.292),(1.28,2.215),(1.41,2.095),(1.90,1.365),(1.97,1.292),(2.08,1.255),(2.28,1.205),(2.48,1.135),(2.60,1.050),(2.675,.930),(2.712,.790),(2.722,.660)]
    zt=lambda x:lerp(ZT,x); zb=.40; Wx=lambda x:1.-.135*max(0,(x-1.25)/1.47)**2.2-.03*max(0,(-2.55-x)/.20)**2; ys=lambda x,z:Wx(x)*(1.-.085*max(0,(z-1.22)/1.12)**1.55-.035*max(0,(.80-z)/.40)**2)
    CR=.040; rc=lambda x:min(.115,(zt(x)-zb)*.38)
    def ring(x):
        r=rc(x); z1=zt(x); w=ys(x,z1-r); zj=z1-CR*((w-r)/w)**2-r; out=[(0.,zb),(ys(x,zb)-.07,zb),(ys(x,zb)-.018,zb+.016),(ys(x,zb+.06),zb+.06)]; out+=[(ys(x,z),z) for z in np.linspace(zb+.06,zj,8)[1:]]; out+=[(w-r+r*math.cos(t),zj+r*math.sin(t)) for t in np.linspace(0,PI/2,6)[1:]]; out+=[((w-r)*q,z1-CR*((w-r)*q/w)**2) for q in(.75,.5,.25,0)]; return out
    X=[-2.75,-2.725,-2.66,-2.5,-2.2,-1.72,-1.2,-.6,0,.6,.95,1.10,1.20,1.28,1.345,1.41,1.55,1.73,1.90,1.935,1.97,2.08,2.18,2.28,2.38,2.48,2.545,2.60,2.64,2.675,2.70,2.712,2.722]
    def bodyparts():
        bm=bmesh.new(); R=[]
        for x in X: h=ring(x); R.append([bm.verts.new((x,y,z)) for y,z in h]+[bm.verts.new((x,-y,z)) for y,z in h[-2:0:-1]])
        n=len(R[0]); [bm.faces.new((R[i][j],R[i+1][j],R[i+1][(j+1)%n],R[i][(j+1)%n])) for i in range(len(R)-1) for j in range(n)]; bm.faces.new(R[0]); bm.faces.new(R[-1]); bmesh.ops.recalc_face_normals(bm,faces=bm.faces); me=bpy.data.meshes.new('vb'); bm.to_mesh(me); bm.free(); o=bpy.data.objects.new('vb',me); bpy.context.scene.collection.objects.link(o)
        cs=[]
        for wx in(1.72,-1.72):
            for s in(-1,1):
                bm=bmesh.new(); bmesh.ops.create_cone(bm,cap_ends=True,segments=40,radius1=.450,radius2=.450,depth=.62,matrix=Matrix.Translation((wx,s*.93,.385))@Matrix.Rotation(PI/2,4,'X')); m2=bpy.data.meshes.new('c'); bm.to_mesh(m2); bm.free(); c=bpy.data.objects.new('c',m2); bpy.context.scene.collection.objects.link(c); md=o.modifiers.new('b','BOOLEAN'); md.operation='DIFFERENCE'; md.solver='EXACT'; md.object=c; cs.append(c)
        bpy.context.view_layer.update(); m3=bpy.data.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get())); o.modifiers.clear(); o.data=m3; [bpy.data.objects.remove(c) for c in cs]; bpy.context.view_layer.update()
        bm=bmesh.new(); bm.from_mesh(o.data); bmesh.ops.triangulate(bm,faces=bm.faces); bm.normal_update(); G={'vwhite':[],'black':[]}
        for f in bm.faces: well=any(all(abs(math.hypot(v.co.x-wx,v.co.z-.385)-.450)<.004 or abs(abs(v.co.y)-.62)<.002 for v in f.verts) for wx in(1.72,-1.72)); G['black' if well or f.normal.z<-.9 else 'vwhite'].append([tuple(v.co) for v in f.verts])
        for m,L in G.items(): P=np.array(L).reshape(-1,3); N=np.repeat(np.cross(P[1::3]-P[0::3],P[2::3]-P[0::3]),3,0); S.add(m,P,N,P[:,[0,2]],np.arange(len(P)).reshape(-1,3),np.zeros(len(P)))
        bm.free(); bpy.data.objects.remove(o); bpy.context.view_layer.update(); print('VAN body',{m:len(L) for m,L in G.items()},flush=True)
    def patch(m,U,Vv,fn,off):      # a sheet that lies on the body: fn(u,v) -> point
        nu,nv=len(U),len(Vv); P=np.array([fn(u,v) for v in Vv for u in U]); g=P.reshape(nv,nu,3); du=np.gradient(g,axis=1); dv=np.gradient(g,axis=0); n=np.cross(du,dv); n/=np.linalg.norm(n,axis=2,keepdims=True)+1e-12
        if (n.reshape(-1,3)*(P-[P[:,0].mean()*.6,0,1.2])).sum()<0: n=-n; fl=True
        else: fl=False
        F=np.array([q for j in range(nv-1) for i in range(nu-1) for q in((j*nu+i,j*nu+i+1,j*nu+nu+i+1),(j*nu+i,j*nu+nu+i+1,j*nu+nu+i))]); P=P+n.reshape(-1,3)*off; S.add(m,P,n.reshape(-1,3),P[:,[0,2]],F[:,::-1] if fl else F,np.zeros(len(P)))
    def line(m,pts,s,w=.0045):      # a gap between panels: a thin dark cord lying in the skin
        q=[]; 
        for (a,b),(c,d) in zip(pts,pts[1:]): k=max(2,int(math.hypot(c-a,d-b)/.16)); q+=[(a+(c-a)*t,b+(d-b)*t) for t in np.arange(k)/k]
        q.append(pts[-1]); S.tube(m,[(x,s*(ys(x,z)-.0008),z) for x,z in q],w,None,n=4,caps=False)
    def f():
        bodyparts()
        # the windshield, with a black border, and its wipers
        def ws(u,v,x0,x1,w0,w1): x=x0+(x1-x0)*v; w=(w0+(w1-w0)*v); y=u*w; W_=ys(x,zt(x)-rc(x)); return (x,y,zt(x)-CR*(y/W_)**2)
        uu=np.linspace(-1,1,13); vv=np.linspace(0,1,7); patch('black',uu,vv,lambda u,v:ws(u,v,1.900,1.438,.866,.756),.0035); patch('vglass',uu,vv,lambda u,v:ws(u,v,1.868,1.466,.824,.726),.0065)
        S.box('black',(.075,1.70,.012),at(1.955,0,1.290)@S.rot('y',34),.004,1,seg=1)
        for y0,y1 in((-.52,.02),(.16,.70)): p=lambda y,x,o:(x+o*.8,y,zt(x)-CR*(y/.95)**2+o*.6); S.tube('black',[p(y0,1.925,.022),p(y0+.30,1.80,.024),p(y1-.12,1.700,.022)],.0065,None,n=6); S.tube('black',[p(y0+.10,1.80+.03,.012),p(y1,1.655,.012)],.0050,None,n=5)
        for s in(-1,1):
            # door windows: black frame, dark glass; the pillar slants with the windshield
            fr=lambda z:1.735-(z-1.36)*.62; bx=lambda x0,x1a,z0,z1:(lambda u,v:(lambda z:(lambda x:(x,s*ys(x,z),z))(x0+(min(x1a,fr(z)-.0)-x0)*u))(z0+(z1-z0)*v))
            patch('black',np.linspace(0,1,8),np.linspace(0,1,6),bx(.690,1.66,1.335,2.070),.0030); patch('vglass',np.linspace(0.035,.955,8),np.linspace(.05,.94,6),bx(.690,1.66,1.335,2.070),.0062)
            # panel gaps: the cab door, the side door, the fuel flap
            line('gap',[(.630,2.12),(.630,.62),(1.18,.62)],s); line('gap',[(.630,2.12),(1.235,2.12),(1.835,1.33),(1.90,1.05),(1.90,.86)],s); line('gap',[(-.62,2.16),(-.62,.62)],s); line('gap',[(-.62,2.16),(.56,2.16),(.56,.62),(-.62,.62)],s) if s<0 else line('gap',[(-.95,1.02),(-.95,1.20),(-1.13,1.20),(-1.13,1.02),(-.95,1.02)],s)
            S.tube('black',[(x,s*(ys(x,1.18)+.002),1.18) for x in np.linspace(-2.45,-.68,8)],.010,None,n=5) if s<0 else None
            for x,z in((.74,1.16),)+(((-.50,1.16),) if s<0 else ()): S.box('black',(.150,.030,.034),at(x,s*(ys(x,z)+.008),z),.009,0); S.box('black',(.17,.006,.060),at(x,s*(ys(x,z)+.0005),z-.014),.002,0,seg=1)
            # the long rubber strip, and black lips round the wheels
            for x0,x1 in((-1.20,1.20),(-2.70,-2.24),(2.22,2.52)): xs=np.linspace(x0,x1,max(3,int((x1-x0)/.3)+2)); S.tube('black',[(x,s*(ys(x,.66)+.004),.66) for x in xs],.030,None,n=8,flat=(.45,1.5))
            for wx in(1.72,-1.72): S.tube('black',[(wx+.456*math.cos(t),s*(ys(wx+.456*math.cos(t),.385+.456*math.sin(t))+.001),.385+.456*math.sin(t)) for t in np.linspace(-.02,PI+.02,25)],.0145,None,n=6)
            # mirror on its arm
            M_=at(1.64,s*1.075,1.40,rz=-s*8); S.box('black',(.085,.155,.255),M_@at(0,s*.055,0),.022,2,seg=2); S.box('mirror',(.002,.118,.205),M_@at(-.0435,s*.055,.025),.0006,2,seg=1); S.tube('black',[(1.63,s*.945,1.40),(1.64,s*1.06,1.435)],.020,None,n=8); S.tube('black',[(1.60,s*.930,1.58),(1.64,s*1.07,1.575)],.014,None,n=8)
            # head lamp, turn light, tail light
            H=at(2.691,s*.655,.795)@S.rot('z',s*8)@S.rot('y',-20); S.box('black',(.075,.330,.215),H,.022,1,seg=2); S.box('headl',(.030,.262,.165),H@at(.030,-s*.014,.025),.014,1,seg=1); S.lathe('chrome',[(.052,0),(.060,.006),(.055,.012),(.045,.006)],H@at(.0445,-s*.040,.108,ry=90),18,0); S.lathe('lampw',[(.043,0),(.034,.007),(0,.011)],H@at(.0445,-s*.040,.108,ry=90),16,0); S.box('amberl',(.030,.050,.165),H@at(.028,s*.128,.025),.008,2,seg=1)
            S.box('black',(.030,.135,.395),at(-2.742,s*.868,.915),.012,2,seg=2); S.box('redl',(.026,.110,.215),at(-2.752,s*.868,1.075),.010,2,seg=2); S.box('amberl',(.026,.110,.065),at(-2.752,s*.868,1.004),.008,1,seg=1); S.box('headl',(.026,.110,.065),at(-2.752,s*.868,.933),.008,1,seg=1)
            # back doors
            S.box('black',(.010,.640,.560),at(-2.7505,s*.435,1.445),.004,1,seg=1); S.box('vglass',(.010,.585,.505),at(-2.7535,s*.435,1.4725),.004,1,seg=1); [S.box('black',(.026,.030,.095),at(-2.752,s*.905,z),.006,2,seg=1) for z in(.76,1.42,1.90)]; S.box('gap',(.002,.0065,1.66),at(-2.7502,s*.888,.60),.0004,2,seg=1) if 0 else None
        S.box('gap',(.004,.008,1.60),at(-2.7505,0,.62),.0008,2,seg=1); S.box('black',(.022,.150,.034),at(-2.758,-.095,1.16),.008,1); S.box('black',(.018,.52,.135),at(-2.752,-.30,.72),.004,1,seg=1); S.box('platew',(.006,.42,.105),at(-2.7625,-.30,.735),.002,1,seg=1)
        # nose: grille with slats, badge-free; bumpers front and back; the hood's edge
        S.box('black',(.040,.900,.205),at(2.719,0,.775)@S.rot('y',-17),.010,1,seg=1); [S.box('gloss2',(.024,.850,.014),at(2.729-.0131*i,0,.798+i*.042)@S.rot('y',-17),.004,1,seg=1) for i in range(4)]
        plan=np.array([[0,1.,0,0],[0,0,1.,0],[1.,0,0,0],[0,0,0,1.]])     # a side view (y,z) pushed along x becomes a floor plan (x,y) pushed up
        fb=[(2.30,.985),(2.55,.962),(2.725,.915),(2.790,.800),(2.820,.450),(2.830,0)]; fb=fb+[(x,-y) for x,y in fb[-2::-1]]; solid_('black',fb+[(2.30,-.60),(2.30,.60)],.235,at(0,0,.500)@plan,.022,2)
        rb_=[(-2.40,1.022),(-2.72,1.008),(-2.805,.975),(-2.850,.870),(-2.862,.45),(-2.864,0)]; rb_=rb_+[(x,-y) for x,y in rb_[-2::-1]]; solid_('black',rb_+[(-2.40,-.60),(-2.40,.60)],.205,at(0,0,.480)@plan,.020,2)
        S.box('gap',(.012,.62,.060),at(2.826,0,.455),.004,1,seg=1); S.box('platew',(.006,.42,.095),at(2.832,0,.530),.002,1,seg=1)
        hood=[]; 
        for y in np.linspace(-.84,.84,13): x=1.995+.02*(y/.84)**2; hood.append((x,y,zt(x)-CR*(y/ys(x,zt(x)-rc(x)))**2+.0005))
        S.tube('gap',hood,.0045,None,n=4,caps=False)
        for s in(-1,1): S.tube('gap',[(x,s*(ys(x,zt(x)-rc(x))-rc(x)*.55),zt(x)-CR-.0145) for x in np.linspace(2.02,2.55,8)],.0040,None,n=4,caps=False) if 0 else None
        for s in(-1,1): S.box('black',(.30,.020,.010),at(1.72,s*.62,.385),.001,0,seg=1) if 0 else None
        S.box('black',(3.0,1.10,.06),at(0,0,.35),.01,0,seg=1); [S.tube('black',[(wx,-.80,.36),(wx,.80,.36)],.045,None,n=10) for wx in(1.72,-1.72)]
    def wheel():
        S.lathe('tyre',[(.225,-.100),(.250,-.112),(.315,-.120),(.345,-.108),(.357,-.090),(.360,-.045),(.360,.045),(.357,.090),(.345,.108),(.315,.120),(.250,.112),(.225,.100)],None,36,0)
        for z in(-.030,.030): S.lathe('gap',[(.3605,z-.006),(.3606,z+.006)],None,36,0)
        S.lathe('steelw',[(.226,-.095),(.226,.090),(.236,.104),(.230,.112),(.216,.108),(.210,.090),(.204,.062),(.186,.050),(.150,.056),(.112,.072),(.080,.078),(.070,.074),(0,.074)],None,30,0)
        S.lathe('gloss2',[(.056,.070),(.056,.086),(.046,.100),(0,.106)],None,16,0)
        for i in range(10): t=i/10*2*PI; S.lathe('gap',[(.019,.0),(0,.002)],at(math.cos(t)*.158,math.sin(t)*.158,.0555),8,0)
        for i in range(5): t=(i+.5)/5*2*PI; S.lathe('chrome',[(.010,0),(.010,.012),(.006,.016),(0,.016)],at(math.cos(t)*.088,math.sin(t)*.088,.074),6,0)
    b=wmesh(take(f),'van',wear=0,weld=2e-5,angle=33); w=wmesh(take(wheel),'wheel',wear=0,weld=1e-5,angle=36); Q=Matrix.Rotation(-PI/2,4,'Z'); W_=lambda x,s:<email>((x,s*.872,.360))@Matrix.Rotation(-s*PI/2,4,'X'); b.matrix_world=Q; w.matrix_world=W_(1.72,1); i0=W_(1.72,1).inverted()
    done(id,[b,w],{1:[W_(x,s)@i0 for x,s in((1.72,-1),(-1.72,1),(-1.72,-1))]},size=2048,shelf=1024,q=82,ao=.5,ao_dist=.30,back=1.,under=.25,view=(-.85,-1.3,.42)); peek(id,'close',(0,-.42,.45),2.3,(-.5,-1.4,.30)); peek(id,'side',(0,0,.5),1.15,(-1.5,-.15,.18)); peek(id,'back',(0,0,.5),1.15,(.75,1.4,.40)); peek(id,'wheel',(-.35,-.30,.2),4.5,(-1.4,-.5,.25))
MT.update(vwhite=((.74,.735,.70),.20,0,0,0),vglass=((.014,.017,.020),.05,0,0,0),gap=((.012,.012,.013),.7,0,0,0),headl=((.70,.72,.74),.08,0,0,0),lampw=((.95,.95,.90),.08,0,0,0),amberl=((.80,.26,.02),.15,0,0,0),redl=((.42,.012,.012),.14,0,0,0),platew=((.74,.74,.70),.4,0,0,0),gloss2=((.10,.10,.105),.25,0,0,.6),tyre=((.024,.024,.025),.82,0,0,0),steelw=((.50,.50,.51),.32,0,0,.8),chrome=((.72,.72,.73),.12,0,0,1))
MT.update(stonec=((.42,.39,.34),.85,0,0,0),creamc=((.60,.575,.50),.7,0,0,0),roofg=((.060,.145,.105),.42,0,0,0),skirt=ex('skirt',.6),deck=ex('deck',.75)); MT['sealred']=((.50,.022,.016),.35,0,0,0); MT['weld']=((.70,.73,.74),.3,0,0,0); MT['glassedge']=((.36,.58,.50),.15,0,0,0); MT['stripes']=ex('stripes',.55)
ITEMS={'canal-coin-case':coin_case,'canal-coin-wall-case':wall_case,'exhibit-coin-bag':bag,'canal-street-lamp':street_lamp,'canal-letter-box':letter_box,'canal-road-closed':road_closed,'canal-reading-lamp':reading_lamp,'canal-spectacles':spectacles,'canal-bandstand':bandstand,'canal-van':van}
if __name__=='__main__': run(ITEMS,os.environ.get('TAG','canal'))
