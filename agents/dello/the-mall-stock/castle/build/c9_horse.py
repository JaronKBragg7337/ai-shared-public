# castle aisle, round 2: the bay cart horse in harness, sculpted like the oxen, facing -y as the older one did
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from c9_kit import *; from c5_animals import loft3,mix; from c7_yard import ring_loft,fuse,skin; from mathutils.bvhtree import BVHTree
W=(1,1,1); BLK=(.020,.014,.012)
LEA=(.42,.30,.24); LE2=(.62,.42,.30)
def horse_body():
    c=C('horse',101); d=C('horsed',102)
    ring_loft(c,[(0,1.095,1.055,.05,.07),(0,1.100,1.02,.150,.175),(0,1.100,.93,.245,.280),(0,1.112,.76,.300,.348),(0,1.105,.46,.300,.350),(0,1.085,.20,.302,.352),(0,1.070,-.04,.318,.368),(0,1.080,-.26,.292,.388),(0,1.105,-.44,.245,.372),(0,1.120,-.58,.195,.285),(0,1.11,-.66,.08,.14)],W,26)
    fr={1:-.055,-1:.015}; hi={1:.035,-1:-.045}
    for s in (1,-1):
        c.ball(s*.165,.76,1.06,.300,.53,.86,1.12,18,11,'plain',W); c.ball(s*.105,.70,1.335,.165,.95,1.55,.75,14,9,'plain',W); c.ball(s*.150,-.43,1.12,.245,.55,.74,1.28,16,10,'plain',W); c.ball(s*.085,-.605,1.045,.135,.80,.72,1.05,14,9,'plain',W); c.ball(s*.045,-.34,1.40,.13,.7,1.5,.72,12,8,'plain',W)
        o=hi[s]; loft3(c,[(s*.165,.80,1.02),(s*.186,.655+o*.4,.80),(s*.180,.80+o*.7,.63),(s*.172,.925+o,.505),(s*.172,.905+o,.40),(s*.172,.885+o,.255),(s*.172,.878+o,.170),(s*.172,.840+o,.085)],[(.150,.250),(.118,.165),(.072,.098),(.054,.074),(.040,.054),(.039,.047),(.053,.060),(.047,.050)],W,16); c.ball(s*.172,.962+o,.525,.040,.75,.9,1.5,10,7,'plain',W); c.ball(s*.188,.610+o*.4,.80,.085,.75,1,1.1,12,8,'plain',W)
        f=fr[s]; loft3(c,[(s*.150,-.42,1.02),(s*.166,-.395+f*.4,.82),(s*.162,-.420+f*.7,.62),(s*.160,-.432+f,.480),(s*.160,-.422+f,.400),(s*.160,-.412+f,.255),(s*.160,-.420+f,.168),(s*.160,-.462+f,.085)],[(.105,.155),(.084,.112),(.058,.068),(.058,.062),(.041,.047),(.038,.044),(.052,.058),(.046,.050)],W,16); c.ball(s*.160,-.445+f,.487,.050,.95,.9,1.15,12,8,'plain',W); c.ball(s*.168,-.330+f*.3,.86,.075,.7,1,1.2,12,8,'plain',W)
        for x,y in ((.172,.800+o),(.160,-.502+f)):      # hoof, then the long hair over it
            with d.at(s*x,y+.012,0): d.rev([(0,.002),(.076,0),(.078,.008),(.066,.055),(.058,.086),(0,.088)],0,0,0,16,lambda a,t:1+.07*max(0,-math.sin(a)),'horn',col=(.10,.075,.055),squash=1.16)
            for i in range(18):
                a=i/18*math.tau+.2; bk=max(0,math.sin(a)); ca,sa=math.cos(a),math.sin(a); z0=.150+.085*bk+.012*math.sin(i*3.1); p=Vector((s*x+ca*.036,y+.046+sa*.038,z0)); q=Vector((s*x+ca*(.080+.006*bk),y+.022+sa*(.088+.030*bk),.040-.022*bk+.012*math.sin(i*2.7))); d.pipe([p,p.lerp(q,.42)+Vector((ca,sa,0))*.016,p.lerp(q,.78)+Vector((ca,sa,0))*.010,q],[.006,.0185,.0165,.002],4,'plain',tuple(v*d.R.uniform(.7,1.5) for v in BLK),caps=False,flat=1)
        c.ball(s*.058,-1.040,1.590,.092,.56,1.0,1.12,14,9,'plain',W); c.ball(s*.078,-1.090,1.662,.036,.75,1.1,.85,10,7,'plain',W); c.ball(s*.036,-1.300,1.352,.034,.95,1.0,1.1,10,7,'plain',W)
        E=Vector((s*.0905,-1.098,1.630)); d.ball(*E,.0215,.60,1.08,.86,14,9,'glaze',(.016,.008,.005)); lid=[E+Vector((s*(.008-.006*abs(math.cos(a))),math.cos(a)*.0245,math.sin(a)*.0185+.001)) for a in [i/10*math.pi for i in range(11)]]; d.pipe(lid,[.0025]+[.0055]*9+[.0025],5,'plain',(.07,.030,.016))
        d.ball(s*.047,-1.334,1.358,.0165,.62,.52,1.05,10,6,'plain',(.010,.006,.006))
        base=Vector((s*.050,-.955,1.755)); tip=Vector((s*.066,-.985,1.880)); ax=(tip-base); d.pipe([base,base+ax*.30+Vector((s*.006,-.004,0)),base+ax*.62+Vector((s*.005,-.003,0)),tip],[.024,.0315,.024,.003],10,'plain',(.13,.050,.021),flat=.62); d.pipe([base+ax*.16+Vector((s*.004,-.022,0)),base+ax*.42+Vector((s*.008,-.026,0)),base+ax*.72+Vector((s*.006,-.018,0)),base+ax*.92+Vector((0,-.004,0))],[.006,.0165,.011,.002],6,'plain',(.028,.016,.012),flat=1)
    loft3(c,[(0,-.36,1.205),(0,-.60,1.365),(0,-.78,1.530),(0,-.905,1.660),(0,-.965,1.712)],[(.200,.325),(.158,.272),(.118,.205),(.090,.146),(.074,.096)],W,20)
    loft3(c,[(0,.96,1.345),(0,1.045,1.350),(0,1.100,1.300),(0,1.115,1.215)],[(.075,.060),(.050,.044),(.036,.034),(.026,.024)],W,12)
    loft3(c,[(0,-.945,1.735),(0,-1.015,1.665),(0,-1.080,1.580),(0,-1.160,1.485),(0,-1.232,1.398),(0,-1.288,1.332),(0,-1.322,1.292),(0,-1.338,1.274)],[(.068,.072),(.095,.110),(.090,.114),(.066,.082),(.055,.064),(.061,.062),(.050,.045),(.030,.026)],W,20)
    d.pipe([(-.052,-1.262,1.300),(-.036,-1.312,1.277),(0,-1.333,1.268),(.036,-1.312,1.277),(.052,-1.262,1.300)],.0028,4,'plain',(.02,.013,.011))
    base=(.235,.080,.026); top_=(.120,.040,.015); pale=(.36,.155,.062); low=BLK
    def paint(p,n,k):
        N=NZ.noise(p*4)*.5+NZ.noise(p*13)*.25; q=mix(base,top_,(p.z-1.30)/.16+N*.6 if p.y>-.55 else .25+N*.4); q=mix(q,pale,(.92-p.z)/.22*(1 if p.z>.66 else .2)-.1+max(0,-n.z)*.45+N*.3); dap=NZ.noise(p*11); q=tuple(v*(1+.16*max(0,dap)) for v in q)      # a faint dapple
        q=mix(q,low,(.57-p.z)/.13+N*.5)
        cr=(Vector((0,p.y,p.z))-Vector((0,-.62,1.60))).length
        if p.y<-.30 and p.y>-.93 and abs(p.x)<.030 and n.z>.25: q=mix(q,BLK,.9)
        if p.y<-.93:
            m=(p-Vector((0,-1.318,1.305))).length; q=mix(q,(.050,.030,.024),(.125-m)/.055+N*.4)
            e=min((p-Vector((s*.0905,-1.098,1.630))).length for s in(1,-1)); q=mix(q,(.045,.022,.014),(.040-e)/.012)
            st=Vector((p.x,0,0)).length+.6*abs(p.z-1.672); q=mix(q,(.80,.74,.66),(.034+.010*N-st)/.008 if n.y<-.35 else 0)      # a white star on the forehead
        return tuple(max(.008,v*(1+.16*N)) for v in q)
    o=fuse(c.done(),'horseskin',skin('hair',1.35),vox=.0125,it=7,tris=5400,blur=1,paint=paint); return o,d
def hair(o,h):
    """mane, forelock and tail, in locks; the mane falls to his left"""
    R=h.R; bv=BVHTree.FromObject(o,bpy.context.evaluated_depsgraph_get()); col=lambda:(lambda k:tuple(v*k for v in (.026,.017,.013)))(R.uniform(.7,2.0))
    n=40
    for i in range(n):
        t=i/(n-1); y=-.955+.60*t; hit=bv.ray_cast(Vector((.0,y,2.2)),Vector((0,0,-1)))[0]
        if hit is None: continue
        L=.33+.10*math.sin(t*3.1)+R.uniform(-.07,.05); L*=1-.45*max(0,t-.75)/.25; P=[hit+Vector((-.012,0,-.012)),hit+Vector((.022,-.004,.016))]
        for j in range(1,4):
            z=hit.z-L*j/3; yy=y+(-.05-.03*math.sin(i*1.7))*j/3*(1-t*.6)+.012*math.sin(i*2.1+j); q=bv.ray_cast(Vector((.8,yy,z)),Vector((-1,0,0)))[0]; x=(q.x if q else P[-1].x)+.008+.012*(i%3)/2+.006*(j<3); P.append(Vector((max(x,P[-1].x*.75),yy,z)))
        w=R.uniform(.022,.030); h.pipe(P,[w*.5,w*.85,w,w*.8,.002],4,'plain',col(),caps=False,flat=.42)
    Z=[bv.ray_cast(Vector((0,-.955+.60*k/9,2.2)),Vector((0,0,-1)))[0]+Vector((.004,0,.006)) for k in range(10)]; h.pipe(Z,[.012]+[.019]*8+[.010],6,'plain',(.030,.020,.015),flat=.8)      # the crest the locks fall from
    for i in range(7): x=(i-3)*.014; h.pipe([(x*.6,-.950,1.775),(x,-1.000,1.782),(x*1.5,-1.060,1.735),(x*1.7+.004*math.sin(i*2),-1.108,1.655+.02*math.cos(i*1.9))],[.012,.017,.015,.002],4,'plain',col(),caps=False,flat=.7)
    dk=Vector((0,1.005,1.340))
    for i in range(30):
        a=i*2.4; r=math.sqrt((i+.5)/30); u,v=math.cos(a)*r,math.sin(a)*r; l=R.uniform(.80,.93)-.18*(r>.8); P=[dk+Vector((u*.030,.030+v*.012,.024+v*.020)),dk+Vector((u*.044,.100+v*.022,-.012+v*.022)),dk+Vector((u*.064,.142+v*.040,-.15)),dk+Vector((u*.092,.158+v*.058,-.42*l/.9)),dk+Vector((u*.070,.150+v*.050,-.72*l/.9)),dk+Vector((u*.026,.145+v*.03,-l-.02))]; w=R.uniform(.021,.030); h.pipe(P,[w*.7,w,w*1.1,w*1.05,w*.72,.002],4,'plain',col(),caps=False,flat=.8)
def harness(o,h):
    bv=BVHTree.FromObject(o,bpy.context.evaluated_depsgraph_get())
    def on(C_,d,far=1.2):       # the skin, coming in from outside towards C_
        C_=Vector(C_); d=Vector(d).normalized(); q,nn,_,_=bv.ray_cast(C_+d*far,-d); return (q,nn) if q is not None else (C_,d)
    def ribbon(P,N,wd,mat='leather',col=LEA,lift=.006,th=.006,w0=None,stitch=None):
        """a strap lying on the skin: P points, N outward normals"""
        L=0; G=[]
        for i,(p,n) in enumerate(zip(P,N)):
            t=(P[min(i+1,len(P)-1)]-P[max(i-1,0)]).normalized(); sd=t.cross(n).normalized(); w=wd/2; L+=(p-P[i-1]).length if i else 0; G.append((p+n*(lift+th)-sd*w*.86,p+n*(lift+th)+sd*w*.86,p+n*(lift*.2)-sd*w,p+n*(lift*.2)+sd*w,L))
        for a,b in zip(G,G[1:]):
            t=TILE.get(mat,1); f=lambda q,uu,k:(h.tex(mat,tuple(v*k for v in col)),h.poly(q,uv=[(uu[0],a[4]/t),(uu[1],a[4]/t),(uu[1],b[4]/t),(uu[0],b[4]/t)],smooth=True))
            f([a[0],a[1],b[1],b[0]],(0,wd/t),1); f([a[2],a[0],b[0],b[2]],(0,.02),.75); f([a[1],a[3],b[3],b[1]],(0,.02),.75)
        return G
    def girth(y,z0,a0,a1,n,wd,tilt=0,**k):
        P=[];N=[]
        for i in range(n+1): a=math.radians(a0+(a1-a0)*i/n); q,nn=on((0,y+tilt*math.sin(a),z0),(math.cos(a),0,math.sin(a))); P.append(q); N.append(Vector((math.cos(a),0,math.sin(a)))*.5+nn*.5); N[-1].normalize()
        return ribbon(P,N,wd,**k),P,N
    # collar: follows the neck where it meets the shoulders; two padded rolls, the wooden hames in the groove between them
    A,B=Vector((0,-.395,1.475)),Vector((0,-.665,.955)); C_=(A+B)/2; V=(A-B).normalized(); X=Vector((1,0,0)); F=X.cross(V).normalized(); F=F if F.y<0 else -F; ring=[]; n=30
    for i in range(n):
        a=i/n*math.tau; d=X*math.cos(a)+V*math.sin(a); q,_=on(C_,d,.7); ring.append((q-C_).length)
    for _ in range(3): ring=[(ring[i-1]+ring[i]*2+ring[(i+1)%n])/4 for i in range(n)]
    ring=[max(r+.004,.175+.10*abs(math.sin(i/n*math.tau))) for i,r in enumerate(ring)]
    def cp(a,out_,fw): i=(a/math.tau*n)%n; k=int(i); r=ring[k%n]*(1-(i-k))+ring[(k+1)%n]*(i-k); return C_+(X*math.cos(a)+V*math.sin(a))*(r+out_)+F*fw
    AA=[i/n*math.tau for i in range(n+1)]; h.pipe([cp(a,.036,-.022) for a in AA],[.056+.012*max(0,-math.sin(a)) for a in AA],9,'leather',(.50,.33,.25),caps=False); h.pipe([cp(a,.030,.042) for a in AA],[.030]*(n+1),7,'leather',(.72,.47,.33),caps=False)
    for i in range(0,n,3): a=AA[i]; h.pipe([cp(a,.058,.046),cp(a,.080,.012)],.0040,3,'rope',(.62,.50,.30))
    for s in (1,-1):
        aa=[math.radians(q) for q in (-62,-45,-25,-5,15,35,55,70)]; H=[cp((a if s>0 else math.pi-a),.074,.022) for a in aa]; H+=[H[-1]+V*.09+X*s*(-.004),H[-1]+V*.185+X*s*.022]; h.pipe(H,[.015,.018,.020,.021,.021,.020,.019,.018,.017,.012],7,'timber',(1.25,1.12,.98),flat=1); h.ball(*H[-1],.0185,seg=9,rings=6,mat='gilt',col=GOLD)
        hk=cp(math.radians(-8) if s>0 else math.pi-math.radians(-8),.100,.022); h.pipe([hk+X*s*(-.012),hk+X*s*.016,hk+X*s*.020+Vector((0,.020,-.012))],.0068,5,'iron',(1.4,1.35,1.3)); rr=cp(math.radians(38) if s>0 else math.pi-math.radians(38),.098,.020); h.pipe([rr+Vector((s*.006+math.cos(q)*.0,math.cos(q)*.019,math.sin(q)*.019)) for q in [i/10*math.tau for i in range(11)]],.0038,4,'iron',(1.5,1.45,1.4),caps=False)
        # the trace: from the hame hook back along his side to the breeching ring
        P=[hk+X*s*.016+Vector((0,.018,-.010))]; N=[X*s]
        for t in [i/7 for i in range(1,8)]: y=-.42+1.02*t; z=hk.z+(.985-hk.z)*t-.020*math.sin(t*math.pi); q,nn=on((0,y,z),(s,0,0)); P.append(q+Vector((s*.012,0,0))); N.append((nn+X*s).normalized())
        P[1]=(P[0]+P[2])/2+X*s*.012; ribbon(P,N,.034,lift=.008,col=LE2)
    h.pipe([cp(math.pi/2,.082,.020)+X*q for q in (-.075,0,.075)],.007,5,'leather',LE2)
    # the cart saddle: a stuffed pad over the back, a wooden bridge with a groove for the chain that carries the shafts
    ys=-.03
    def pad(u,v,k=1): a=math.radians(28+124*u); y=ys-.135+.27*v; q,nn=on((0,y,1.12),(math.cos(a),0,math.sin(a))); e=(1-abs(2*v-1)**4)*(1-abs(2*u-1)**10); return q+Vector((math.cos(a),0,math.sin(a)))*(.006+.034*e*k)
    h.grid(pad,16,6,'leather',(.55,.37,.28),size=(.9,.27),flip=True); girth(ys,1.12,30,150,12,.060,lift=.030,col=(.36,.25,.20))
    T=on((0,ys,1.12),(0,0,1))[0].z
    for sy in (-1,1): h.pipe(curve([(-.150,ys+sy*.030,T+.004),(-.105,ys+sy*.030,T+.052),(0,ys+sy*.030,T+.070),(.105,ys+sy*.030,T+.052),(.150,ys+sy*.030,T+.004)],2),.0165,6,'timber',(1.15,1.02,.9))
    girth(ys-.005,1.10,-150,-30,10,.062)      # belly band
    for s in (1,-1):       # the chain over the bridge and the loops that hold the shafts
        Q=curve([(0,ys,T+.066),(s*.110,ys,T+.044),(s*.215,ys,T-.055),(s*.315,ys,T-.200),(s*.352,ys,T-.330)],2); n_=len(Q)
        for i in range(n_-1): p,q=Q[i],Q[i+1]; e=(q-p); sd=Vector((0,1,0)) if i%2 else e.cross(Vector((0,1,0))).normalized(); m=(p+q)/2; h.pipe([p-e*.12,m+sd*.011,q+e*.12,m-sd*.011,p-e*.12],.0040,3,'iron',(1.4,1.35,1.3),caps=False)
        z=T-.395; h.pipe([(s*.352+math.cos(a)*.056,ys,z+math.sin(a)*.062) for a in [i/14*math.tau for i in range(15)]],.0135,6,'leather',LE2,caps=False)
        q,nn=on((0,ys,z-.07),(s,0,0)); h.pipe([(s*.352,ys,z-.064),q+Vector((s*.012,0,-.02))],.0085,5,'leather',LEA)
    # breeching: a broad band round his quarters, carried by a strap over the croup, and a back strap to the tail
    P=[];N=[]
    for i in range(21): a=math.radians(-68+(316-68*0)*0+ (-0)+ i*(316/20)) if 0 else math.radians(-62+ i*(304/20)); d=Vector((math.sin(a+math.pi) if 0 else math.cos(a),math.sin(a),0)); None
    for i in range(23): a=math.radians(-24+228*i/22); d=Vector((math.cos(a),math.sin(a),0)); q,nn=on((0,.62,.985+.0*i),d); P.append(q); N.append((nn+d).normalized())
    P=[(P[max(i-1,0)]+P[i]*2+P[min(i+1,22)])/4 for i in range(23)]; ribbon(P,N,.075,lift=.012,col=(.50,.34,.26)); 
    girth(.70,1.05,-3,183,16,.036,lift=.008)
    P=[];N=[]
    for i in range(16): y=ys+.13+(.985-ys-.13)*i/15; q,nn=on((0,y,1.1),(0,0,1)); P.append(q); N.append((nn+Vector((0,0,1))).normalized())
    ribbon(P,N,.036,lift=.008)
    for s in (1,-1): q=on((0,.60,.985),(s,0,0))[0]; h.pipe([q+Vector((s*.020,math.cos(a)*.030,math.sin(a)*.030)) for a in [i/12*math.tau for i in range(13)]],.0058,4,'iron',(1.4,1.35,1.3),caps=False)
    # bridle
    Hx=Vector((0,-.632,-.775)); U=Vector((0,-.775,.632)); H0=Vector((0,-.965,1.735)); hp=lambda t,o_=0:H0+Hx*t+U*o_
    def headring(t,a0,a1,n,wd,tl=0,**k):
        P=[];N=[]
        for i in range(n+1): a=math.radians(a0+(a1-a0)*i/n); d=X*math.cos(a)+U*math.sin(a); q,nn=on(hp(t+tl*math.sin(a)),d,.5); P.append(q); N.append((nn+d).normalized())
        return ribbon(P,N,wd,lift=.004,th=.005,**k)
    headring(.365,-90,270,16,.030,col=LE2); headring(.085,-8,188,10,.028,tl=.028,col=LE2); headring(.055,-172,-8,9,.020,tl=.10)
    for s in (1,-1):
        P=[];N=[]
        for i in range(8): t=.03+.445*i/7; q,nn=on(hp(t,-.012+.030*(i/7)),X*s,.5); P.append(q); N.append((nn+X*s).normalized())
        ribbon(P,N,.026,lift=.005,th=.005,col=LE2); b=P[-1]+X*s*.012; h.pipe([b+Hx*math.cos(a)*.030+U*math.sin(a)*.030 for a in [i/12*math.tau for i in range(13)]],.0052,4,'iron',(1.6,1.55,1.5),caps=False)
        for t in (.082,.365): q,nn=on(hp(t,.0),X*s,.5); h.ball(*(q+X*s*.010),.0135,.5,1,1,9,6,'gilt',GOLD)
        rr=cp(math.radians(38) if s>0 else math.pi-math.radians(38),.106,.020); e=on((0,ys,1.12),(s*math.cos(math.radians(52)),0,math.sin(math.radians(52))))[0]+Vector((s*.045,0,.04)); h.pipe(curve([b-U*.028,(s*.150,-1.05,1.345),(s*.225,-.80,1.330),rr],3),.0068,4,'leather',LEA,caps=False,flat=1); h.pipe(curve([rr,((rr.x+e.x)/2+s*.022,(rr.y+e.y)/2,(rr.z+e.z)/2-.030),e],2),.0068,4,'leather',LEA,caps=False)
    P=[]; N=[]
    for i in range(9): a=math.radians(20+140*i/8); d=X*math.cos(a)+Vector((0,.30,.95))*math.sin(a); d.normalize(); q,nn=on(Vector((0,-.930,1.715)),d,.4); P.append(q); N.append((nn+d).normalized())
    ribbon(P,N,.030,lift=.005,th=.005,col=LE2)
def horse(id):
    o,d=horse_body(); bpy.context.view_layer.update(); t=C('mane',103); hair(o,t); h=C('tack',104); harness(o,h); H=h.done(); D=d.done(); M=t.done()
    for q in M+D: act(q); bpy.ops.object.shade_smooth()
    bpy.context.view_layer.update(); A=[o]+D+M+H; P=np.concatenate([np.array([tuple(<email>) for v in q.data.vertices]) for q in A]); e=P.max(0)-P.min(0); print('NOTE raw box',P.min(0).round(3),P.max(0).round(3)); OLD[id]=[round(float(e[0]),3),*OLD[id][1:]]
    out(id,[([o],1),(D,1.5),(M,.75),(H,1.15)],size=1536,shelf=512,view=(-1.35,-1.05,.42),ao_dist=.30,ao=.65)
if __name__=='__main__': run({'kingdom-cart-horse':horse})
