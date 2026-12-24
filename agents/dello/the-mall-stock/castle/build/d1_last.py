# castle aisle, last batch: the Kingdom pieces that were still missing. Sizes and what stands on what: Projects/kingdom/blender/build_castle.py + kit.py
#   blender -b --python d1_last.py -- look ids...   quick unbaked pictures (front, back, close) -> TMP/look_<id>.jpg       -- ids...   the real files
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import c3_rooms as R3, c2_furniture as F2, r_lib
from c3_rooms import *
from c2_furniture import shelfcase
LOOK='look' in sys.argv
def grab(mod,fn,id):
    """one of the first batch's makers, but its pieces are kept instead of finished"""
    G={}; s0,f0=mod.small,mod.finish; mod.small=mod.finish=lambda i,obs,**k:G.update(obs=obs)
    try: fn(id)
    finally: mod.small,mod.finish=s0,f0
    return G['obs']
def out(id,obs,close=None,**k):
    if LOOK:
        gpu(); fs=[]
        for i,(v,z) in enumerate(((k.get('view',(-.9,-1.5,.75)),1.08),((.8,1.4,.5),1.08),(close or (.5,-1.6,.9),1.9))): f=TMP+'/lk_%s_%d.webp'%(id,i); r_lib.shot(f,obs,v,z,res=460,samples=20); fs.append(f)
        r_lib.montage(fs,TMP+'/look_%s.jpg'%id,3); print('NOTE',id,sum(tris(o) for o in obs)); return
    finish(id,obs,**{**dict(size=1024,shelf=384,crisp=40),**k})
def coop(c,h,r,n=18,hoops=((.055,.05),(.27,.045),(-.27,.045),(-.055,.05)),rv=.5):
    """a closed barrel standing up, the same shape as the aisle's first one"""
    q=lambda t:r*(.80+.20*math.sin(math.pi*(.06+.88*t))); pr=[(q(i/9),h*i/9) for i in range(10)]; c.staves(pr,n,'oak')
    for z,up in ((.035,-1),(h-.035,1)): c.head(pr[0][0]-.012,z,5,'oak',up=up)
    for R0,a,b in ((pr[0][0],0,.035),(pr[-1][0],h,h-.035)): c.tex('oak',(.8,.8,.8)); c.rev([(R0,a),(R0-.012,a),(R0-.014,b)] if a>b else [(R0-.014,b),(R0-.012,a),(R0,a)],seg=n*2)
    for z,b in hoops: z=z if z>0 else h+z; c.hoop(q((z-b/2)/h)+.0005,q((z+b/2)/h)+.0005,z,b,rivet=rv+z)
    return q
def tap(c,y,z):
    """a turned wooden tap, pushed in from the front, with its key"""
    c.tex('oak',(1.55,1.45,1.25)); c.lathe([(0,-.15),(.014,-.15),(.018,-.115),(.018,-.06),(.029,-.055),(.030,-.040),(.022,-.036),(.022,.06)],0,y+.03,z,16,'y'); c.tex('soot',(.02,.015,.01)); c.cyl((0,y-.121,z),(0,y-.1215,z),.008,seg=10)
    c.tex('oak',(1.55,1.45,1.25)); c.cyl((0,y-.100,z-.030),(0,y-.100,z-.004),.0095,.012,seg=10); c.lathe([(0,-.05),(.012,-.05),(.012,.03),(.018,.034),(.018,.047),(0,.047)],0,y-.055,z,14,'z'); c.board((-.040,y-.055,z+.058),(.040,y-.055,z+.058),.012,.024,'oak',tint=(1.55,1.45,1.25),ch=.003)
def standing_cask(id):
    c=C('cask2',71); S=.30; h,r=1.0,.36       # low stand: two rails, three boards, so a jug goes under the tap
    for x in (-.24,.24): c.slab(x,0,0,.12,.60,.13,'timber',ch=.010); c.slab(x,0,.13,.10,.56,.12,'timber',ch=.008)
    c.planks(0,0,.25,.76,.62,.05,4,'oak','x',gap=.006,ch=.006,wob=.0015)
    for x in (-.24,.24): [c.nail((x+q,y,.3),(0,0,1),.009) for y in (-.235,-.08,.08,.235) for q in (-.02,.025)]
    with c.at(0,0,S):
        q=coop(c,h,r,18,rv=2.9); zt=.15; tap(c,-q(zt/h)-.006,zt)
        with c.at(rz=17):       # five chalk strokes: five jugs drawn today
            for i in range(5): a=-1.571+.09*(i-1.5) if i<4 else -1.571; z0,z1=.60,.70; rr=q(.65)+.0032; p=[(math.cos(a_)*rr,math.sin(a_)*rr,z) for a_,z in (((a,z0),(a+.006,(z0+z1)/2),(a+.004,z1)) if i<4 else ((-1.571-.21,.615),(-1.571,.65),(-1.571+.21,.688)))]; c.pipe(p,.0035,5,'plain',(.78,.76,.70),flat=.5)
        c.tex('oak',(.55,.5,.45)); c.cyl((.10,.08,h-.037),(.10,.08,h-.012),.030,.026,seg=14); cup(c,-.10,-.06,h-.035,1.0,20)
    jug(c,0,-.445,0,1.12,24,rz=205,seed=4); out(id,c.done(),tris_max=6000,view=(-.75,-1.5,.55),close=(-.5,-1.6,.5))
def small_barrel(id):
    c=C('bar2',73); h,r=.80,.28; q=coop(c,h,r,14,((.05,.045),(.225,.04),(-.225,.04),(-.05,.045)),rv=2.2)
    c.tex('oak',(.55,.5,.45)); a=-1.45; z=h*.5; rr=q(.5); c.cyl((math.cos(a)*(rr-.01),math.sin(a)*(rr-.01),z),(math.cos(a)*(rr+.016),math.sin(a)*(rr+.016),z),.024,.020,seg=14)
    cup(c,-.07,-.05,h-.035,1.0,20); c.R.seed(3); [die(c,x,y,h-.035,a_,k) for x,y,a_,k in ((.075,-.055,20,0),(.115,.01,63,1))]; out(id,c.done(),shelf=320,view=(-.8,-1.5,.95),close=(-.4,-1.3,1.4))
def die(c,x,y,z,rz,k=0,s=.022):
    """a bone die with its spots"""
    F_=[[(0,0)],[(-1,-1),(1,1)],[(-1,-1),(0,0),(1,1)],[(-1,-1),(1,1),(-1,1),(1,-1)],[(-1,-1),(1,1),(-1,1),(1,-1),(0,0)],[(-1,-1),(-1,0),(-1,1),(1,-1),(1,0),(1,1)]]
    with c.at(x,y,z,rz=rz):
        c.m('plain',(.74,.68,.54),.02); c.B.box(0,0,0,s,s,s,b=s*.12); o=s/2+.0002; e=s*.24; sp=(.05,.035,.03); T_=lambda ax,sg,a,b:{0:(sg*o,a,s/2+b),1:(a,sg*o,s/2+b),2:(a,b,s/2+sg*o)}[ax]
        for ax,sg,n in ((2,1,(4,2)[k]),(1,-1,(0,5)[k]),(0,-1,(3,1)[k]),(0,1,2),(1,1,5)):
            for a,b in F_[n]: p=Vector(T_(ax,sg,a*e,b*e)); d=Vector((0,0,0)); d[ax]=sg; c.set(sp,.7); c.cyl(p-d*.0004,p+d*.0002,s*.085,seg=7)
# ---- the chamber fireplace: the hall one's little brother, with the royal arms on its hood and logs by the fire
def chamber_fire(id):
    f=grab(R3,R3.fireplace(1.7,2.85,0),id); sh=grab(R3,R3.shield,id); y0,z0=.35,2.03; hy=y0-(.76-.44*(z0-1.88)/(2.85-1.88)); t=math.degrees(math.atan2(.44,2.85-1.88))
    flatten(sh,Matrix.Translation((0,hy-.004,z0))@Matrix.Rotation(math.radians(-t),4,'X')@Matrix.Scale(.74,4)@Matrix.Translation((0,-.012,-.10)))
    c=C('fp2',77); R=random.Random(4)
    for x,z,r in ((.70,.07+.050,.050),(.815,.07+.046,.046),(.757,.07+.137,.045)):       # three split logs waiting on the hearth
        a,b=Vector((x,-.56+R.uniform(0,.03),z)),Vector((x+R.uniform(-.01,.01),-.16+R.uniform(0,.04),z)); c.tex('bark',(1,1,1)); c.cyl(a,b,r,r*.95,14,caps=False)
        for e,sg in ((a,-1),(b,1)): c.tex('logend',(.95,.93,.9)); c.poly([(e.x+math.cos(k/14*math.tau)*r*.99,e.y,e.z+math.sin(k/14*math.tau)*r*.99) for k in range(14)],uv=[(.5+math.cos(k/14*math.tau)*.46,.5+math.sin(k/14*math.tau)*.46) for k in range(14)],toward=(e.x,e.y+sg*9,e.z))
    out(id,f+sh+c.done(),size=2048,shelf=512,tris_max=8800,view=(-.55,-1.5,.25),close=(-.3,-1.6,.5))
# ---- shelves
def tankard(c,x,y,z,s=1,rz=0,col=(1,.9,.8)):
    """a staved oak tankard with two dark bands"""
    with c.at(x,y,z,rz=rz):
        c.rev([(r*s,h*s) for r,h in ((0,.004),(.050,.004),(.054,0),(.055,.01),(.048,.125),(.044,.125),(.049,.02),(0,.018))],0,0,0,16,None,'oak',col=col)
        for h,r in ((.022,.0545),(.100,.0502)): c.tex('iron',(.9,.88,.85)); c.lathe([(r*s,(h-.007)*s),(r*s+.0022,(h-.006)*s),(r*s+.0018,(h+.006)*s),((r-.0006)*s,(h+.007)*s)],0,0,0,16)
        c.pipe(curve([(.048*s,0,.108*s),(.078*s,0,.106*s),(.086*s,0,.075*s),(.078*s,0,.036*s),(.053*s,0,.030*s)],2),.0085*s,6,'oak',tuple(v*.8 for v in col))
def horn(c,x,y,z,s=1,rz=0,col=(.42,.30,.17)): c.rev([(r*s,h*s) for r,h in ((0,.003),(.026,.003),(.029,0),(.030,.008),(.034,.06),(.040,.118),(.037,.118),(.031,.06),(.024,.02),(0,.018))],x,y,z,14,None,'horn',col=col)
def cup_shelf(id):
    c=C('cs',61); w,h,d=1.4,1.5,.32; Z=shelfcase(c,w,h,d,3); c.slab(0,d/2-.010,.045,w-.046,.007,h-.07,'oak',tint=(.45,.42,.38),ch=.0005); R=random.Random(15); X=lambda i,n,m=.115:-w/2+m+(w-2*m)*i/(n-1); q=lambda:tuple(v*R.uniform(.8,1.2) for v in (CLAY[0],)*1)[0]/CLAY[0]
    for i in range(9): cup(c,X(i,9),.055+R.uniform(-.006,.006),Z[2],R.uniform(1.0,1.1),14)       # top row: pewter behind, horn beakers in front
    for i in range(8): horn(c,X(i,8,.17),-.075+R.uniform(-.01,.01),Z[2],R.uniform(.88,1.0),col=(lambda q,w:(.42*q,.30*q*w,.17*q*w*w))(R.uniform(.72,1.25),R.uniform(.88,1.06)))
    for i in range(6):       # middle: oak tankards and two green jugs
        if i in (2,5): k=q(); jug(c,X(i,6,.15),-.01,Z[1],1.12,18,rz=R.uniform(215,325),seed=i,col=tuple(v*k for v in CLAY))
        else: k=R.uniform(.85,1.15); tankard(c,X(i,6,.15),-.045,Z[1],1.15,R.uniform(200,340),(k,.9*k,.8*k)); tankard(c,X(i,6,.15)+.055,.075,Z[1],1.05,R.uniform(200,340),(k*.9,.8*k,.7*k))
    for i in range(4): k=q(); jug(c,X(i,4,.19),-.01,Z[0],R.uniform(1.35,1.5),18,rz=R.uniform(205,335),seed=i+9,glaze=i%2==0,col=tuple(v*k for v in CLAY))
    [bowl(c,-.40,0,Z[3]+.020*j,1.25,22) for j in range(4)]; tankard(c,.42,-.03,Z[3],1.2,235); tankard(c,.27,.03,Z[3],1.2,310,(.85,.75,.65)); jug(c,.0,.01,Z[3],1.1,20,rz=230,seed=3)
    out(id,c.done(),shelf=416,tris_max=9800,view=(-.6,-1.5,.40),close=(.2,-1.6,.55))
def rolls3(c,x,z,d,R):
    r=.034
    for a,b in ((0,r),(2.05*r,r),(1.02*r,2.72*r)): j=R.uniform(0,.03); scroll(c,(x+a,-d/2+.035+j,z+b),(x+a,d/2-.055,z+b),r,12,(lambda q:(.74*q,.62*q,.40*q))(R.uniform(.80,1.06)))
def books(c,x,z,d,n,R):
    for i in range(n):
        t=R.uniform(.045,.075); H=R.uniform(.22,.30); D_=R.uniform(.19,.23); col=R.choice([(1,.9,.85),(.62,.24,.2),(.42,.52,.42),(.9,.7,.5),(.45,.45,.62)]); y0=-d/2+.05
        c.rev([(t/2,0),(t/2,H)],x+t/2,y0,z,10,None,'leather',col=col,squash=.35); c.slab(x+t/2,y0+D_/2,z,t,D_,H,'leather',tint=col,ch=.003,var=.02); [c.rev([(t/2,-.004),(t/2+.004,0),(t/2,.004)],x+t/2,y0,z+H*q,10,None,'leather',col=tuple(v*.8 for v in col),squash=.45) for q in (.2,.5,.8)]; c.slab(x+t/2,y0+D_/2+.004,z+H-.0015,t*.72,D_-.012,.003,'parch',tint=(.72,.64,.46),ch=.0005); x+=t+.004
    return x
def small_shelf(id):
    c=C('ss',63); w,h,d=1.0,1.5,.32; Z=shelfcase(c,w,h,d,3); c.slab(0,d/2-.010,.045,w-.046,.007,h-.07,'oak',tint=(.45,.42,.38),ch=.0005); R=random.Random(8); L=-w/2+.075
    x=books(c,L,Z[0],d,4,R); [rolls3(c,x+.06+i*.165,Z[0],d,R) for i in range(3)]
    [rolls3(c,L+.03+i*.165,Z[1],d,R) for i in range(2)]; books(c,L+.40,Z[1],d,3,R); z=Z[1]+.0       # a money box with an iron strap beside them
    c.slab(.355,-.02,z,.19,.17,.10,'dwood',ch=.005); c.slab(.355,-.02,z+.101,.20,.18,.030,'dwood',ch=.008); c.strap((.355,-.108,z+.005),(.355,-.108,z+.12),.026,(0,-1,0),th=.003,nails=3,r=.0045); c.slab(.355,-.117,z+.060,.030,.010,.036,'iron',ch=.002)
    books(c,L,Z[2],d,2,R); rolls3(c,L+.20,Z[2],d,R); chamberstick(c,.13,-.05,Z[2],.20,True,2); p=(.31,-.03,Z[2]); c.rev([(0,0),(.036,0),(.038,.008),(.030,.055),(.020,.068),(.023,.075),(.015,.073),(.013,.03),(0,.03)],*p,20,None,'horn',col=(.32,.23,.13)); quill(c,p[0]+.004,p[1],p[2]+.05,(.10,.03,.20))
    scroll(c,(-.36,-.05,Z[3]+.030),(.04,-.03,Z[3]+.030),.029,16); scroll(c,(-.30,.035,Z[3]+.028),(.10,.045,Z[3]+.028),.027,16); books(c,.22,Z[3],d,1,R)
    out(id,c.done(),tris_max=8000,view=(-.65,-1.5,.40),close=(.3,-1.6,.6))
def quill(c,x,y,z,d):
    """a goose feather, its barb split at the shaft"""
    a=Vector((x,y,z)); b=a+Vector(d); up=Vector((0,-1,.2)).normalized(); s=(b-a).cross(up).normalized(); P=[a.lerp(b,t)+s*(.012*math.sin(t*2.6)) for t in (0,.25,.5,.75,1)]; c.pipe(P,[.0022,.002,.0016,.0012,.0006],5,'plain',(.80,.76,.66))
    Q=[a.lerp(b,.28+.72*i/7)+s*(.012*math.sin((.28+.72*i/7)*2.6)) for i in range(8)]; W=[.004,.016,.021,.022,.021,.018,.012,.001]
    for sg in (-1,1):
        for i in range(7): c.tex('plain',(.80,.78,.72) if sg<0 else (.70,.67,.60)); q=[Q[i],Q[i+1],Q[i+1]+s*sg*W[i+1]-up*.004,Q[i]+s*sg*W[i]-up*.004]; c.poly(q,smooth=True); c.poly(q[::-1],smooth=True)
# ---- the chancellor's bed: the game's narrow bed, the good velvet, a gold cord, and the letter he fell asleep over
def chan_bed(id):
    c=C('cbed',14); w,l,fh,seed=1.0,1.95,.42,14; bedframe(c,w,l,fh); W=w-.10; col=(.040,.135,.070)
    pillow(c,0,.0,fh+.06,W-.05,l-.34,.26,'cloth',LIN,n=12,seed=seed,flat=.5); g=bedcover(c,-W/2-.005,W/2+.005,-l/2+.10,l/2-.60,fh+.155,.30,'velvet',col,.05,seed,nu=30,nv=22,fd=.15)
    tot=W+.01+.60; fur=lambda u,v:(lambda p,a,r:(p.x*(1+.012*math.sin(a)),p.y+.03-math.cos(a)*.085,p.z+math.sin(a)*r+.004))(Vector(g(u,1)),v*math.pi*1.05,.045+.006*NZ.noise(Vector((u*22,v*5,seed)))); c.grid(fur,30,8,'fur',(1,1,1),size=(tot,.24))
    for A in ([g(i/44,.0) for i in range(45)],[g(0,j/20) for j in range(21)],[g(1,j/20) for j in range(21)]): c.pipe([Vector(p)+Vector((0,-.003,0)) for p in A],.0095,5,'gilt',GOLD,caps=False)
    for i in range(1,13):       # little tassels along the foot
        p=Vector(g(i/13,0)); c.rev([(.0,-.045),(.011,-.044),(.008,-.016),(.0085,-.008),(.004,0)],p.x,p.y-.004,p.z,7,None,'gilt',col=GOLD)
    pillow(c,0,l/2-.30,fh+.225,W-.12,.26,.20,'cloth',(.74,.70,.60),n=9,seed=5); pillow(c,0,l/2-.40,fh+.34,.62,.36,.17,'cloth',(.86,.82,.72),rz=3,n=9,seed=8)
    U=lambda x,y:((x+W/2+.005+.30)/tot,(y+l/2-.10+.15)/(l-.70+.15)); on=lambda x,y,h=0:Vector(g(*U(x,y)))+Vector((0,0,h))
    ca,sa=math.cos(.30),math.sin(.30)
    def letter(a,b): u,v=(a-.5)*.21,(b-.5)*.29; p=on(-.10+u*ca-v*sa,-.20+u*sa+v*ca,.007+.018*max(0,(b-.82)/.18)**2); return p
    c.grid(letter,8,10,'writing',(1,1,1),size=(1,1)); s=Vector(letter(.30,.10)); c.ball(s.x,s.y,s.z+.001,.017,1,1,.30,12,5,'plain',(.36,.03,.03),lump=.2,seed=2)
    bz=max(on(.24+a,-.02+b).z for a in (-.09,0,.09) for b in (-.11,0,.11))
    with c.at(.24,-.02,bz-.004,rz=-14): c.slab(0,0,0,.17,.23,.006,'leather',tint=(.62,.24,.2),ch=.002); c.slab(.004,0,.006,.158,.218,.036,'parch',tint=(.72,.64,.46),ch=.001); c.slab(0,0,.042,.17,.23,.006,'leather',tint=(.62,.24,.2),ch=.002); c.slab(-.084,0,.001,.010,.23,.046,'leather',tint=(.55,.2,.17),ch=.004); [c.nail((x,y,.048),(0,0,1),.008,(2.2,1.7,.8)) for x in (-.06,.065) for y in (-.095,.095)]
    out(id,c.done(),shelf=448,tris_max=6200,view=(-1.0,-1.4,.85),close=(.2,-1.2,1.6))
# ---- tables
def tally(c,x,y,z,rz,l=.24,k=6,seed=0):
    """a split hazel stick with the count cut into its edge"""
    R=random.Random(seed)
    with c.at(x,y,z,rz=rz):
        q=R.uniform(.9,1.25); c.board((-l/2,0,.0055),(l/2,0,.0055),.018,.011,'oak',tint=(1.2*q,1.1*q,.95*q),ch=.002,var=.05)
        for i in range(k): X=-l/2+.03+i*(l-.09)/(k-1)+R.uniform(-.004,.004); c.set((.10,.06,.035),.9); c.poly([(X-.0022,-.0092,.0112),(X+.0022,-.0092,.0112),(X+.0022,.002+.007*(i%3==0),.0112),(X-.0022,.002+.007*(i%3==0),.0112)],toward=(X,0,9)); c.poly([(X-.0022,-.00925,.0025),(X+.0022,-.00925,.0025),(X+.0022,-.00925,.0112),(X-.0022,-.00925,.0112)],toward=(X,-9,0))
def report_table(id):
    c=C('trep',81); h=.76; table(c,1.5,.70,h,3); chamberstick(c,-.55,.15,h,.22,True,1); jug(c,.52,.17,h,1.05,24,rz=215,seed=6); cup(c,.34,.10,h,1,20)
    ca,sa=math.cos(-.06),math.sin(-.06); f=lambda a,b:(lambda u,v:(-.10+u*ca-v*sa,-.06+u*sa+v*ca,h+.002+.030*max(0,(a-.86)/.14)**2+.022*max(0,(.10-b)/.10)**2+.016*max(0,(b-.90)/.10)**2))((a-.5)*.40,(b-.5)*.54); c.grid(f,12,14,'writing',(1,1,1),size=(1,1)); s=Vector(f(.72,.15)); c.ball(s.x,s.y,s.z+.001,.022,1,1,.30,14,5,'plain',(.36,.03,.03),lump=.2,seed=2)
    for k in range(5): tally(c,.32+.030*k,-.20+.026*k,h,8+[0,3,-4,2,-2][k],seed=k,k=5+k%3)
    scroll(c,(-.44,-.26,h+.026),(-.20-.18,.0,h+.026),.025,16); scroll(c,(-.52,-.22,h+.024),(-.47,.04,h+.024),.023,16,tie=(.05,.09,.26))
    p=(.17,.24,h); c.rev([(0,0),(.034,0),(.036,.008),(.027,.052),(.019,.064),(.022,.071),(.014,.069),(.013,.03),(0,.03)],*p,20,None,'horn',col=(.32,.23,.13)); quill(c,p[0]+.003,p[1],h+.045,(.09,.02,.20)); out(id,c.done(),shelf=448,tris_max=5800,view=(-.75,-1.4,.85),close=(-.2,-1.2,1.3))
def watch_table(id):
    c=C('twat',83); h=.76; table(c,1.7,.75,h,3); jug(c,-.50,.12,h,1.12,24,rz=200,seed=2); cup(c,-.22,-.15,h,1,22); cup(c,.30,.20,h,1,22); loaf(c,.56,-.08,h,.12,30,seed=2); chamberstick(c,0,.18,h,.20,True,3)
    die(c,.09,-.06,h,18,0,.024); die(c,.155,-.125,h,57,1,.024); wedge(c,.36,-.20,h,.13,.07,rz=150)
    c.board((.60,-.27,h+.004),(.74,-.235,h+.004),.022,.003,'steel',tint=(.42,.42,.44),ch=.001,taper=.35,var=.02); c.board((.51,-.2925,h+.008),(.60,-.27,h+.008),.022,.016,'timber',tint=(.6,.5,.42),ch=.004)       # a knife by the bread
    for i,(x,y) in enumerate(((-.36,-.22),(-.335,-.255),(-.385,-.245))): c.tex('coin',(.9,.72,.5)); c.cyl((x,y,h),(x,y,h+.0025),.013,seg=12)       # three small coins on the game
    out(id,c.done(),shelf=448,tris_max=7000,view=(-.75,-1.4,.80),close=(.1,-1.2,1.2))
# ---- the pig yard's trough: hollowed from one log, today's scraps in it
def turnip(c,x,y,z,r,a,tilt):
    q=1+.12*math.sin(a*3)
    with c.at(x,y,z,rz=math.degrees(a),rx=math.degrees(tilt)): c.rev([(0,-2.1*r),(.05*r,-1.7*r),(.14*r,-1.15*r),(.55*r,-.72*r),(.90*r,-.30*r),(1.0*r,.02*r)],0,0,0,14,None,'plain',col=(.68*q,.62*q,.47*q)); c.rev([(1.0*r,.02*r),(.93*r,.34*r),(.66*r,.62*r),(.24*r,.72*r)],0,0,0,14,None,'plain',col=(.34*q,.085,.17)); c.rev([(.24*r,.72*r),(.17*r,.80*r),(.15*r,1.02*r),(0,1.04*r)],0,0,0,8,None,'greens',col=(.26,.36,.12))
def small_trough(id):
    c=C('tr2',87); l,r,n,m=1.2,.27,16,8; top=.48; R=random.Random(5)
    sec=lambda k,r_:(math.cos(math.pi+k/n*math.pi)*r_,math.sin(math.pi+k/n*math.pi)*r_); jig=lambda x,k:1+.05*NZ.noise(Vector((x*2+9,k*.4,1))); P=lambda x,k:(x,sec(k,r*jig(x,k))[0],top+sec(k,r*jig(x,k))[1]); X=[-l/2+l*i/m for i in range(m+1)]; c.tex('bark')
    for i in range(m):
        for k in range(n): c.poly([P(X[i],k),P(X[i+1],k),P(X[i+1],k+1),P(X[i],k+1)],uv=[(k*.053,X[i]/1.1),(k*.053,X[i+1]/1.1),((k+1)*.053,X[i+1]/1.1),((k+1)*.053,X[i]/1.1)],away=((X[i]+X[i+1])/2,0,top+.05),smooth=True)
    hw,e=.19,.11; I=[(-hw,top),(-hw*.88,top-.12),(-hw*.52,top-.19),(0,top-.205),(hw*.52,top-.19),(hw*.88,top-.12),(hw,top)]; c.tex('timber',(.95,.88,.80))
    for (y0,z0),(y1,z1) in zip(I,I[1:]): c.poly([(-l/2+e,y0,z0),(l/2-e,y0,z0),(l/2-e,y1,z1),(-l/2+e,y1,z1)],uv=[(y0,-l/2),(y0,l/2),(y1,l/2),(y1,-l/2)],toward=(0,0,top+.2),smooth=True)
    for x in (-l/2+e,l/2-e): c.poly([(x,y,z) for y,z in I],uv=[(y,z) for y,z in I],toward=(0,0,top))
    c.tex('timber',(1.05,1,.95))
    for i in range(m):
        for sg in (1,-1): x0,x1=X[i],X[i+1]; yo=lambda x:abs(P(x,0 if sg<0 else n)[1])*sg; c.poly([(x0,yo(x0),top),(x1,yo(x1),top),(x1,sg*hw,top),(x0,sg*hw,top)],uv=[(0,x0/1.3),(0,x1/1.3),(.07,x1/1.3),(.07,x0/1.3)],toward=(0,0,9))
    for sg in (1,-1): c.poly([(sg*l/2,-hw,top),(sg*l/2,hw,top),(sg*(l/2-e),hw,top),(sg*(l/2-e),-hw,top)],uv=[(-.1,0),(.1,0),(.1,.09),(-.1,.09)],toward=(0,0,9)); q=[P(sg*l/2,k) for k in range(n+1)]; c.tex('logend',(.78,.80,.80)); c.poly(q,uv=[(.5+y/.60,.52+(z-top)/.60) for _,y,z in q],toward=(sg*9,0,.3)); c.tex('timber',(1.05,1,.95))
    zf=top-.125; c.grid(lambda u,v:((u-.5)*(l-2*e)*.99,(v-.5)*hw*1.76,zf+.022*NZ.noise(Vector((u*7,v*3,2)))+.012*NZ.noise(Vector((u*17,v*9,4)))),16,6,'bread',(.36,.25,.115),size=(1,.3))       # a mash of bran
    for i in range(15):       # cabbage leaves, turnip ends and crusts on it
        x,y=R.uniform(-.42,.42),R.uniform(-.115,.115); z=zf+.008
        if i%3==0: a0=R.uniform(0,6.28); c.grid(lambda u,v:(x+math.cos(a0+(u-.5)*2.2)*.085*v,y*.7+math.sin(a0+(u-.5)*2.2)*.075*v,z+.012+.030*v*v+.012*math.sin(u*9+i)*v),6,4,'greens',R.choice([(.20,.36,.09),(.28,.42,.13),(.14,.28,.07)])); c.grid(lambda u,v:(x+math.cos(a0+(u-.5)*2.2)*.085*v,y*.7+math.sin(a0+(u-.5)*2.2)*.075*v,z+.0105+.030*v*v+.012*math.sin(u*9+i)*v),6,4,'greens',(.17,.27,.09),flip=True)
        elif i%3==1: turnip(c,x,y,z+.012,R.uniform(.030,.038),R.uniform(0,6.28),R.uniform(.9,1.9))
        else: c.ball(x,y,z+.006,R.uniform(.022,.034),1.2,.8,.7,9,5,'bread',(.46,.26,.10),lump=.35,seed=i)
    for x in (-l/2+.24,l/2-.24):
        c.slab(x,0,0,.15,.60,.10,'timber',ch=.01)
        for sy in (1,-1): c.board((x,sy*.262,.09),(x,sy*.182,.265),.13,.08,'timber',(0,sy,.7),ch=.01)
    out(id,c.done(),view=(-.8,-1.4,.95),close=(-.2,-1.1,1.6))
if __name__=='__main__':
    T_={'kingdom-standing-cask':standing_cask,'kingdom-chamber-fireplace':chamber_fire,'kingdom-cup-shelf':cup_shelf,'kingdom-small-shelf':small_shelf,'kingdom-small-barrel':small_barrel,'kingdom-chancellors-bed':chan_bed,'kingdom-report-table':report_table,'kingdom-watch-table':watch_table,'kingdom-small-trough':small_trough}
    if LOOK: sys.argv=[a for a in sys.argv if a!='look']
    run(T_)
