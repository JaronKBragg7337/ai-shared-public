"""A violin maker's workshop, late afternoon. blender -b --factory-startup --python build.py [-- quick]
x = away from the window wall (0), y = away from the camera (back wall 5.0), z = up. Metres."""
import sys,os,time; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); import bpy
from shapes import *; import shapes as S, violin as V
T0=time.time(); QUICK='quick' in sys.argv; OUT='C:/Users/lilli/Projects/hb-render-dello/assets/workshop/'; R=np.random.RandomState(21); W_,D_,H_=4.3,5.0,2.95; WY0,WY1,WZ0,WZ1=1.30,4.05,.99,2.48; TH=.30
def flat(m,o,u,v,n,rep=1.):
    o,u,v=(np.array(q,float) for q in(o,u,v)); P=[o,o+u,o+u+v,o+v]; lu,lv=np.linalg.norm(u),np.linalg.norm(v); add(m,P,[n]*4,[(0,0),(lu,0),(lu,lv),(0,lv)],[(0,1,2),(0,2,3)] if np.cross(u,v)@np.array(n)>0 else [(0,2,1),(0,3,2)])
# ---------- the room ----------
def shell():
    y=-1.2                                                                                        # floor: real boards, each its own piece
    x=.0; 
    while x<W_+.1:
        w=.128+R.rand()*.030; yy=-1.6-R.rand()*1.2
        while yy<D_: L=1.3+R.rand()*1.5; box('floor',(w-.0022,L-.002,.022),at(x+w/2,yy+L/2,-.022+R.normal()*.0006,ry=R.normal()*.10),.0016,1,.012); yy+=L
        x+=w
    flat('dark',(-.4,-3,-.03),(5.4,0,0),(0,8.4,0),(0,0,1))
    # window wall in four pieces around the opening; the reveal is 30 cm deep
    for a,b,c,d in((-3,WY0,0,H_),(WY1,D_+.3,0,H_),(WY0,WY1,0,WZ0),(WY0,WY1,WZ1,H_)): flat('plaster',(0,a,c),(0,b-a,0),(0,0,d-c),(1,0,0)); flat('plaster',(-TH,a,c),(0,b-a,0),(0,0,d-c),(-1,0,0))
    flat('plaster',(-TH,WY0,WZ0),(TH,0,0),(0,0,WZ1-WZ0),(0,1,0)); flat('plaster',(-TH,WY1,WZ0),(TH,0,0),(0,0,WZ1-WZ0),(0,-1,0)); flat('plaster',(-TH,WY0,WZ1),(TH,0,0),(0,WY1-WY0,0),(0,0,-1))
    flat('plaster',(0,D_,0),(W_,0,0),(0,0,H_),(0,-1,0)); flat('plaster',(W_,-3,0),(0,8,0),(0,0,H_),(-1,0,0)); flat('plaster',(0,-3,0),(W_,0,0),(0,0,H_),(0,1,0))
    flat('dark',(-.4,-3.1,H_+.03),(5.2,0,0),(0,8.4,0),(0,0,-1))
    x=0
    while x<W_: w=.17; box('beam',(w-.004,8.2,.024),at(x+w/2,1.0,H_),.002,1); x+=w                # ceiling boards on beams
    for y in(-.6,.55,1.70,2.85,4.0): box('beam',(W_+.2,.145,.19),at(W_/2,y,H_-.19,rx=R.normal()*.5),.010,0,.03)
    # painted boarding round the lower walls, with a rail on top
    def boards(n,L,put):
        w=L/n
        for i in range(n): put((i+.5)*w,w)
    hB=.905
    boards(28,D_-WY1+.0 if 0 else D_,lambda q,w:box('paint',(.013,w-.0025,hB),at(.0065,q,.10),.0028,2,.012) if not(0) else None)
    boards(25,W_,lambda q,w:box('paint',(w-.0025,.013,hB),at(q,D_-.0065,.10),.0028,2,.012))
    box('paint',(.022,D_,.125),at(.011,D_/2,0),.004,1); box('paint',(W_,.022,.125),at(W_/2,D_-.011,0),.004,0)
    for a,b in((0,WY0-.05),(WY1+.05,D_)): box('paint',(.040,b-a,.030),at(.020,(a+b)/2,1.003),.006,1)
    box('paint',(W_,.040,.030),at(W_/2,D_-.020,1.003),.006,0)
def window():
    box('sill',(TH+.075,WY1-WY0+.14,.036),at(-TH/2+.0375,(WY0+WY1)/2,WZ0-.030),.008,1,.02)
    n=3; w=(WY1-WY0)/n; X=-.205; z0,z1=WZ0+.006,WZ1
    for y in np.linspace(WY0,WY1,n+1): box('frame',(.085,.062,z1-z0),at(X,np.clip(y,WY0+.031,WY1-.031),z0),.005,2)
    for z in(z0,z1-.055): box('frame',(.083,WY1-WY0,.055),at(X,(WY0+WY1)/2,z),.005,1)
    for i in range(n):
        a,b=WY0+i*w+(.062 if i==0 else .031),WY0+(i+1)*w-(.062 if i==n-1 else .031); m=(a+b)/2
        op=0
        def sash():
            for y in(-(b-a)/2+.023,(b-a)/2-.023): box('frame',(.040,.046,z1-z0-.118),at(0,y,0),.004,2)
            for z in(0,z1-z0-.118-.050): box('frame',(.039,b-a-.008,.050),at(0,0,z),.004,1)
            box('frame',(.024,.020,z1-z0-.20),at(0,0,.04),.004,2)
            for z in((z1-z0-.118)*.36,(z1-z0-.118)*.68): box('frame',(.024,b-a-.05,.020),at(0,0,z-.01),.004,1)
        group(sash,at(X+.012,m,z0+.058)); 
        lathe('brass',[(0,0),(.011,0),(.011,.004),(.005,.006),(.005,.018),(.010,.022),(.010,.030),(0,.033)],at(X+.034,b-.024,z0+.56,ry=90),18,.001); box('brass',(.007,.075,.013),at(X+.062,b-.050,z0+.553),.003,1)
def curtain():
    y0,y1=3.12,3.98; zt=2.405; tube('brass',[(.055,2.98,zt+.022),(.055,4.12,zt+.022)],.0075,n=16); 
    for y in(2.975,4.125): lathe('brass',[(0,0),(.012,.001),(.015,.012),(.010,.022),(0,.026)],at(.055,y,zt+.022,rx=90 if y<3 else -90),20,.002)
    def f(u,v):
        s=u*2*math.pi*11; q=.35+.65*v; amp=(.026+.012*np.sin(u*17+1))*(.75+.55*v); y=y0+(y1-y0)*(u+.010*np.sin(s*2+.6)*q)+.018*v*np.sin(u*5); x=.062+amp*np.sin(s+.7*np.sin(u*9))+.010*v*np.sin(u*23+v*2)+.022*v**2; return x,y,zt+.035-v*1.33+.006*np.sin(s)*v
    sheet('linen',f,440,110,uv=(1.75,1.34),thin=True)
    for i in range(12): y=y0+(y1-y0)*(i+.35)/11.6; th=np.linspace(0,2*math.pi,21); tube('brass',np.column_stack([.055+np.cos(th)*.013,np.full(21,y),zt+.018+np.sin(th)*.013]),.0013,n=7,caps=False)
# ---------- the bench ----------
BX,BY0,BY1,BZ=.615,1.12,4.12,.905
def bench():
    L=BY1-BY0; m=(BY0+BY1)/2
    for i,(w,x) in enumerate(((.262,-.254),(.250,.004),(.254,.258))): box('beech',(w-.0012,L-R.rand()*.006,.074),at(BX+x,m,BZ-.074),.0045,1,.020)
    for y in(BY0+.22,m,BY1-.22):
        for x in(BX-.30,BX+.30): box('beech',(.088,.088,BZ-.074),at(x,y,0),.006,2,.02)
        box('beech',(.52,.060,.085),at(BX,y,.15),.005,0); box('beech',(.52,.060,.075),at(BX,y,BZ-.155),.005,0)
    for x in(BX-.30,BX+.30): box('beech',(.050,L-.44,.080),at(x,m,.155),.005,1)
    for i in range(5): box('beech',(.112,L-.36,.018),at(BX-.235+i*.1175,m,.236),.003,1)
    box('beech',(.026,L-.5,.105),at(BX+.345,m,BZ-.182),.004,1)
    for i,y in enumerate((BY0+.72,BY0+1.70)):                                                       # two drawers
        box('beech',(.024,.62,.098),at(BX+.362,y,BZ-.180),.006,1,.02); lathe('brass',[(0,0),(.012,0),(.012,.003),(.006,.006),(.006,.014),(.014,.020),(.015,.027),(.009,.032),(0,.033)],at(BX+.373,y,BZ-.131,ry=90),24,.001)
    def vise():                                                                                     # wooden front vise, near the camera
        box('beech',(.066,.40,.175),at(.045,0,-.168),.008,1,.024); rod('beech',.028,.30,at(-.20,0,-.105,ry=90),28,.003); tube('beech',[(.105,-.165,-.105),(.105,.165,-.105)],.0125,n=20,wear=.7); lathe('beech',[(0,0),(.036,0),(.040,.012),(.040,.036),(.034,.048),(0,.050)],at(.076,0,-.105,ry=90),32,.003,wear=1)
        for y in(-.165,.165): lathe('beech',[(0,-.017),(.013,-.015),(.018,-.006),(.018,.006),(.013,.015),(0,.017)],at(.105,y,-.105,rx=90),18,.002)
    group(vise,at(BX+.385,BY0+.34,BZ))
def sprial(n=1): pass
def shaving(x,y,z,big=1.,kind=None,m='shaving'):
    """what a plane or a gouge leaves: short chips, tight curls, long loose ribbons"""
    q=R.rand(); kind=kind or ('chip' if q<.55 else 'curl' if q<.84 else 'ribbon')
    if kind=='chip': tu,r0,w,g,pt=.22+R.rand()*.42,.007+R.rand()*.010,.003+R.rand()*.007,.0,.004*R.normal()
    elif kind=='curl': tu,r0,w,g,pt=1.1+R.rand()*2.2,.0032+R.rand()*.0045,.003+R.rand()*.006,.0010+R.rand()*.0016,.004+R.rand()*.007
    else: tu,r0,w,g,pt=1.0+R.rand()*1.9,.008+R.rand()*.009,.008+R.rand()*.012,.004+R.rand()*.006,.010+R.rand()*.022
    a0,a1,a2,a3=R.rand(4)*6.28; k1,k2=.10+R.rand()*.16,.05+R.rand()*.10; fl=.55+R.rand()*.45
    def f(u,v):
        a=u*2*math.pi*tu; r=r0*(1+k1*np.sin(a*.7+a0)+k2*np.sin(a*1.9+a1))+g*a/6.28; ww=w*(np.clip(np.minimum(u,1-u)*9,.12,1)**.6)*(1+.16*np.sin(u*tu*17+a2)+.10*np.sin(u*tu*41+a3)); e=(v-.5)*ww
        return r*np.cos(a)+e*.20*np.sin(a*.5+a1),e+pt*u*tu,r*np.sin(a)*fl+e*.16*np.cos(a*.8+a2)
    k=len(S.PARTS); L=tu*r0*6.3; sheet(m,f,int(15*tu)+7,4,uv=(w,L) if 0 else (L,w),thin=True); p=S.PARTS[k]; p['U']=p['U'][:,::-1]; A=(rot('z',R.rand()*360)@rot('x',R.normal()*(16 if kind!='chip' else 60)))[:3,:3]*big; p['P']=p['P']@A.T; n=p['N']@A.T; p['N']=n/np.linalg.norm(n,axis=1,keepdims=True); p['P']+=[x,y,z-p['P'][:,2].min()+.0002]
def gouge(T,L=.13,w=.012,kind=0):
    def f():
        h=[(0,0),(.0075,.001),(.0088,.012),(.0125,.040),(.0118,.066),(.0088,.090),(.0098,.101),(.0082,.112),(0,.1125)]; lathe(['walnut','beech','beech','oxblood'][kind%4],[(a,b*1.02) for a,b in h],at(0,0,0),20,.001); rod('brass',.0086,.011,at(0,0,.104),20,.0008); rod('steel',.0036,.034,at(0,0,.110),12,.0004)
        def bl(u,v): q=(u-.5)*2; s=w*(.45+.55*np.clip(v*1.6,0,1)); return q*s/2,-(1-q**2)*s*.24+.001,.138+v*(L-.02)
        sheet('steel',bl,9,7,W=lambda u,v:(v>.9)*1.); sheet('steel',lambda u,v:tuple(a-(b) for a,b in zip(bl(1-u,v),(0,.0016,0))),9,7)
    group(f,T)
def plane(T,s=1.,m='brass'):
    """a little arched thumb plane"""
    def f():
        a=np.linspace(0,2*math.pi,37)[:-1]; e=np.column_stack([np.cos(a)*.0125,np.sin(a)*.0235]); slab(m,e,.013,at(0,0,.0005),.0016,smooth=60); slab('steel',[(-.0085,-.0016),(.0085,-.0016),(.0085,.0016),(-.0085,.0016)],.030,at(0,-.001,.008,rx=-38),.0004); slab('walnut',[(-.009,-.006),(.009,-.006),(.009,.004),(-.009,.004)],.016,at(0,-.006,.010,rx=-38),.002); lathe(m,[(0,0),(.0045,0),(.0045,.005),(.0065,.007),(.0065,.011),(0,.013)],at(0,.0145,.013),18,.0008)
    group(f,T@at(s=s))
def jar(T,r=.032,h=.085,fill=.6,col='amber',lid='brass',brush=False,n=44):
    def f():
        t=.0022; lathe('glass',[(0,0),(r,0),(r,h*.80),(r*.80,h*.90),(r*.80,h),(r*.80-t,h),(r*.80-t,h*.905),(r-t,h*.79),(r-t,t*1.6),(0,t*1.6)],None,n,.0022,wear=0)
        if fill>0: lathe(col,[(0,t*1.6+.0002),(r-t-.0003,t*1.6+.0002),(r-t-.0003,h*.79*fill),(r-t-.0012,h*.79*fill-.0008),(0,h*.79*fill-.0010)],None,n,.0012,wear=0)
        if lid: lathe(lid,[(0,h-.004),(r*.80+.0012,h-.004),(r*.80+.0012,h+.008),(0,h+.008)],None,n,.0014)
        if brush: b=at(.004,.002,h*.18,rx=14,ry=9); lathe('oxblood',[(0,.045),(.0036,.046),(.0042,.09),(.0030,.13),(.0042,.175),(0,.180)],b,14,.0006); rod('brass',.0046,.018,b@at(0,0,.030),16,.0004); lathe('bristle',[(0,0),(.0030,.004),(.0052,.018),(.0044,.032),(0,.033)],b,14,.0005)
    group(f,T)
def gluepot(T):
    def f():
        lathe('iron',[(0,0),(.046,0),(.056,.010),(.060,.040),(.058,.066),(.062,.069),(.062,.074),(.054,.074),(.052,.066),(.052,.02),(0,.02)],None,48,.002); lathe('copper',[(0,.018),(.036,.020),(.0425,.040),(.0425,.082),(.050,.084),(.050,.0865),(.0405,.0865),(.0395,.082),(.0395,.052),(0,.052)],None,48,.0012); lathe('glue',[(0,.0545),(.0392,.0545),(.0393,.0575),(0,.0565)],None,40,.001,wear=0)
        th=np.linspace(0,math.pi,25); tube('iron',np.column_stack([np.cos(th)*.062,np.zeros(25),.070+np.sin(th)*.085]),.0026,n=10); b=at(-.012,.006,.060,rx=-17,ry=-19); lathe('beech',[(0,.046),(.0055,.047),(.0066,.09),(.0048,.13),(.0068,.180),(0,.186)],b,16,.0006); rod('steel',.0070,.020,b@at(0,0,.028),18,.0004); lathe('bristle',[(0,-.008),(.0050,-.004),(.0078,.012),(.0068,.030),(0,.031)],b,16,.0005)
    group(f,T)
def lamp(T):
    def f():
        lathe('enamel',[(.026,.178),(.030,.172),(.034,.140),(.060,.120),(.118,.070),(.163,.012),(.168,0),(.166,-.001),(.160,.010),(.114,.066),(.056,.115),(.026,.132)],None,72,.002); lathe('brass',[(0,.170),(.022,.170),(.024,.188),(.017,.200),(.017,.222),(.008,.230),(0,.231)],None,32,.002); tube('cord',[(0,0,.23),(.002,0,.55),(0,0,.98)],.0032,n=10); lathe('bulb',[(0,.028),(.012,.030),(.024,.040),(.030,.056),(.029,.072),(.018,.092),(.0135,.106),(.0135,.128),(0,.128)],None,32,.002,wear=0)
    group(f,T)
def onbench():
    z=BZ
    # felt cloth, then the finished violin on it, lying a little askew
    def cloth(u,v): return (u-.5)*.40+.006*np.sin(v*9),(v-.5)*.74+.008*np.sin(u*7),.0042+.0034*np.exp(-((u-.18)/.05)**2)*np.sin(v*6)**2+.0030*np.exp(-((v-.86)/.04)**2)*np.cos(u*5)**2+.0016*np.sin(u*13+v*5)*np.sin(v*17)
    sheet('felt',cloth,90,120,at(.700,2.60,z,rz=7),uv=(.4,.74)); 
    group(lambda:V.violin(),at(.735,2.335,z+.0235,rz=9,ry=-1.5))
    # a back plate being carved, and the long bent tools around it
    V.plate; group(lambda:V.plate('maple',0,1,81,260),at(.640,1.545,z+.001,rz=-14)); box('beech',(.30,.46,.016),at(.665,1.74,z,rz=-14),.003,1) if 0 else None
    gouge(at(.905,1.86,z+.0125,rx=90,rz=52),.13,.017,2); gouge(at(.93,1.66,z+.0125,rx=90,rz=72),.12,.010,1); gouge(at(.49,1.28,z+.0125,rx=90,rz=198),.12,.014,0)
    plane(at(.735,1.985,z,rz=28),1.25); plane(at(.815,2.035,z,rz=-46),1.0); plane(at(.865,1.975,z,rz=80),.8)
    box('steel',(.026,.30,.0012),at(.935,2.40,z,rz=-4),.0004,1); slab('ebony',[(0,0),(.004,0),(.004,.004),(0,.004)],.001,at(.9,2.2,z),.0002)
    lathe('pencil',[(0,0),(.0012,.004),(.0037,.018),(.0037,.150),(0,.150)],at(.875,2.20,z+.0038,rx=-90,rz=24),6,.0003)
    # ribs on their mould, held by a ring of small wooden clamps
    def mould():
        O=V.outline(-.0036); slab('spruce',O,.016,at(0,0,.010),.001,smooth=50); O1,O2=V.outline(-.0026),V.outline(-.0036); q=len(O1)
        for Q,s in((O1,1),(O2,-1)): d=nrm(np.roll(Q,-1,0)-np.roll(Q,1,0))*s; e=np.stack([d[:,1],-d[:,0]],1); C=np.vstack([Q,Q[:1]]); E=np.vstack([e,e[:1]]); P=np.vstack([np.column_stack([C,np.zeros(q+1)]),np.column_stack([C,np.full(q+1,.032)])]); a=np.arange(q); F=np.concatenate([np.stack([a,a+1,a+q+2],1),np.stack([a,a+q+2,a+q+1],1)]); L=np.r_[0,np.cumsum(np.linalg.norm(np.diff(C,axis=0),axis=1))]; add('maple',P,np.vstack([np.column_stack([E,np.zeros(q+1)])]*2),np.column_stack([P[:,2],np.tile(L,2)]),F if s>0 else F[:,::-1],np.repeat([.0,1.],q+1))
        O=V.outline(0); d=nrm(np.roll(O,-1,0)-np.roll(O,1,0)); n=len(O); s=np.r_[0,np.cumsum(np.linalg.norm(np.diff(np.vstack([O,O[:1]]),axis=0),axis=1))]; k=34
        for i in range(k):
            j=int(np.searchsorted(s,(i+.5)/k*s[-1]))%n; an=math.degrees(math.atan2(-d[j][0],d[j][1])); M=at(O[j][0],O[j][1],.024,rz=an+R.normal()*3)
            box('beech' if i%3 else 'walnut',(.034,.0095,.0085),M@at(.004,0,.0035,ry=-5),.0014,0); box('beech' if i%3 else 'walnut',(.034,.0095,.0085),M@at(.004,0,-.0130,ry=5),.0014,0); th=np.linspace(0,2*math.pi,17); tube('steel',np.column_stack([.006+np.cos(th)*.0035,np.zeros(17),np.sin(th)*.0095]),.0009,M,n=6,caps=False)
    group(mould,at(.635,3.340,z,rz=-6)); 
    # glue, varnish, brushes
    gluepot(at(.905,3.085,z,rz=40)); jar(at(.300,2.14,z),.034,.095,.62,'amber','brass'); jar(at(.262,2.240,z),.027,.075,.75,'red','brass'); jar(at(.355,2.225,z),.022,.060,.50,'honey',None,True); jar(at(.29,3.78,z),.038,.110,0,'amber',None,True); jar(at(.27,2.045,z),.024,.068,.35,'honey','iron')
    for i in range(7): c=[(-.0205,0),(-.0115,0),(-.006,.007),(.006,.007),(.0115,0),(.0205,0),(.0195,.018),(.0170,.031),(0,.036),(-.0170,.031),(-.0195,.018)]; slab('maple',c,.0045,at(.900+R.rand()*.075,2.75+R.rand()*.11,z+i%2*.0046,rz=R.rand()*360),.0005)
    for i in range(6): lathe('ebony',[(0,0),(.0026,0),(.0036,.034),(.0052,.0355),(.0052,.0375),(.0036,.039),(.0066,.046),(.004,.0525),(0,.053)],at(.86+R.rand()*.09,2.93+R.rand()*.07,z+.0055,rx=90,rz=R.rand()*360),14,.0005)
    lathe('mug',[(0,0),(.034,0),(.040,.004),(.041,.088),(.0395,.090),(.0375,.088),(.0365,.010),(0,.008)],at(.93,3.42,z),44,.002); lathe('tea',[(0,.066),(.0370,.066),(.0372,.0675),(0,.067)],at(.93,3.42,z),36,.0008,wear=0); th=np.linspace(-1.35,1.35,17); tube('mug',np.column_stack([.030+np.cos(th)*.032,np.zeros(17),.046+np.sin(th)*.028]),.0050,at(.93,3.42,z,rz=-60),n=12)
    # rack of gouges at the back of the bench, handles up against the light
    box('walnut',(.052,.86,.018),at(.262,1.66,z+.062),.003,1); 
    for y in(1.25,2.07): box('walnut',(.048,.018,.064),at(.262,y,z),.003,2)
    for i in range(17): gouge(at(.262+(.010 if i%2 else -.010),1.285+i*.0465,z+.214+R.rand()*.012,rx=180,rz=R.rand()*360),.10+R.rand()*.03,.007+R.rand()*.013,R.randint(4))
    for i in range(90 if QUICK else 260):
        x,y=(.64+R.normal()*.15,1.72+R.normal()*.20) if i%4 else(.36+R.rand()*.60,1.2+R.rand()*2.6)
        if .36<x<.985 and BY0+.03<y<BY1-.05 and not(.47<x<.95 and 2.14<y<3.02): 
            on=abs((x-.72))<.12 and 1.50<y<1.95; shaving(x,y,z+(.017 if on and i%4 else 0),1.)
def floorbits():
    for i in range(140 if QUICK else 620):
        q=R.rand(); x,y=(1.12+abs(R.normal())*.30,1.75+R.normal()*.45) if q<.72 else(1.0+R.rand()*2.2,.7+R.rand()*3.4); shaving(x,y,.0004,1.05+R.rand()*.3)
    def stool():
        lathe('leather',[(0,.632),(.120,.634),(.158,.628),(.172,.612),(.168,.594),(.150,.588),(0,.588)],None,64,.004); lathe('beech',[(0,.556),(.150,.556),(.164,.564),(.164,.588),(0,.588)],None,56,.004); 
        for i in range(26): a=i/26*2*math.pi; lathe('brass',[(0,0),(.0052,.0004),(.0038,.0024),(0,.0034)],at(math.cos(a)*.1665,math.sin(a)*.1665,.600,rz=math.degrees(a))@rot('y',90),10,.0006)
        for i in range(3): a=i/3*2*math.pi+.5; p,q=np.array([math.cos(a)*.105,math.sin(a)*.105,.560]),np.array([math.cos(a)*.205,math.sin(a)*.205,0]); t=np.linspace(0,1,24)[:,None]; tube('beech',p+(q-p)*t,.0165+.0075*np.sin(t[:,0]*math.pi)**1.5-.003*t[:,0],n=20,wear=.25)
        for i in range(3):
            a,b=i/3*2*math.pi+.5,(i+1)/3*2*math.pi+.5; h=.20+i*.035; k=(.560-h)/.560; r=.105+.100*k; tube('beech',[(math.cos(a)*r,math.sin(a)*r,h),(math.cos(b)*r,math.sin(b)*r,h)],.0098,n=14,wear=.5)
    group(stool,at(1.56,2.30,0,rz=20))
def leaves(m,at_,n,sp,sz,seed):
    r=np.random.RandomState(seed); P=[];N=[];U=[];F=[]
    for i in range(n):
        c=np.array(at_)+r.normal(size=3)*sp; L=sz*(.7+.6*r.rand()); a=nrm(r.normal(size=3)+[0,0,-.5]); u=nrm(np.cross(a,r.normal(size=3))); w=np.cross(a,u); t=np.linspace(0,1,6); hw=np.sin(t*math.pi)**.75*(1-.35*t)*L*.42; o=len(P)
        for j in range(6): mid=c+a*L*t[j]+w*(.10*L*math.sin(t[j]*3)); P+=[mid-u*hw[j]+w*hw[j]*.35,mid,mid+u*hw[j]+w*hw[j]*.35]; N+=[nrm(w-u*.3),w,nrm(w+u*.3)]; U+=[(0,t[j]),(.5,t[j]),(1,t[j])]
        for j in range(5):
            for q in(0,1): k=o+j*3+q; F+=[(k,k+1,k+4),(k,k+4,k+3)]
    return add(m,P,N,U,F,thin=True)
def foliage(m,base,out,size,r):
    """leaves that hang on something: base = where each stem joins, out = which way it grows. Stem and blade are one piece, bent by its own weight."""
    B=np.asarray(base,float); n=len(B); A=np.asarray(out,float)+r.normal(size=(n,3))*.22; A/=np.linalg.norm(A,axis=1,keepdims=True); L=np.asarray(size,float)*(.72+.5*r.rand(n)); up=np.tile([0,0,1.],(n,1))+r.normal(size=(n,3))*.45
    U_=np.cross(A,up); U_/=np.linalg.norm(U_,axis=1,keepdims=True); W=np.cross(U_,A); T=np.array([0,.10,.20,.34,.52,.72,.89,1.]); H=np.array([.012,.010,.012,.20,.27,.215,.10,.004]); q=len(T); P=[];N=[];U=[]; sag=.10+.22*r.rand(n)
    for j in range(q):
        mid=B+A*(L*T[j])[:,None]-np.array([0,0,1.])*(sag*L*T[j]**2)[:,None]; w=(L*H[j])[:,None]; P+=[mid-U_*w+W*w*.32,mid,mid+U_*w+W*w*.32]; N+=[W+U_*.3,W,W-U_*.3]; U+=[np.tile((x,T[j]),(n,1)) for x in(0,.5,1)]
    P,N,U=(np.stack(x,1).reshape(n*q*3,-1) for x in(P,N,U)); N/=np.linalg.norm(N,axis=1,keepdims=True); f=np.array([t for j in range(q-1) for k in(0,1) for t in((j*3+k,j*3+k+1,j*3+k+4),(j*3+k,j*3+k+4,j*3+k+3))]); F=(f[None]+np.arange(n)[:,None,None]*q*3).reshape(-1,3); return add(m,P,N,U,F,thin=True)
def sill():
    lathe('clay',[(0,0),(.050,0),(.066,.092),(.074,.094),(.076,.118),(.070,.120),(.066,.104),(0,.102)],at(-.075,1.60,WZ0+.008),48,.003); lathe('soil',[(0,.106),(.0655,.104),(.066,.106),(0,.110)],at(-.075,1.60,WZ0+.008),30,.001,wear=0); r=np.random.RandomState(5)
    for i in range(26):
        a=r.rand()*6.28; ln=.09+r.rand()*.13; b=np.array([-.075,1.60,WZ0+.115]); e=b+[math.cos(a)*ln*.75,math.sin(a)*ln*.95,ln*(1.15-r.rand()*.5)]; mid=(b+e)/2+[0,0,ln*.22]; t=np.linspace(0,1,9)[:,None]; c=(1-t)**2*b+2*t*(1-t)*mid+t*t*e; tube('stem',c,.0013,n=6); rr=.024+r.rand()*.017; k=16; ph=np.linspace(0,2*math.pi,k+1); ed=rr*(1+.07*np.sin(ph*7)-.35*np.exp(-((ph-math.pi)/.35)**2)); M=np.eye(4); n=nrm(nrm(e-b)*.5+[0.25,-.35*0,.55]+r.normal(size=3)*.35); u=nrm(np.cross(n,[0,0,1.]+r.normal(size=3)*.1)); v=np.cross(n,u); P=[e]+[e+(u*math.sin(q)+v*math.cos(q))*d*1.0-n*d*d*3.2*(1+.4*math.sin(q*3)) for q,d in zip(ph,ed)]; P=np.array(P); add('leaf',P,np.tile(n,(len(P),1))+(P-e)*9,np.column_stack([(P-e)@u,(P-e)@v]),[(0,j+1,j+2) for j in range(k)],thin=True)
    lathe('mug',[(0,0),(.020,0),(.031,.030),(.033,.062),(.018,.095),(.015,.120),(.020,.132),(.018,.133),(.013,.120),(.015,.095),(.030,.060),(0,.01)],at(-.06,1.835,WZ0+.008),44,.0015)
# ---------- the back of the room ----------
def cabinet():
    X0,W,D,H=.10,1.86,.40,1.02; cx=X0+W/2; y=D_-.03-D/2; nx,nz=7,5
    box('walnut',(W+.05,D+.04,.032),at(cx,y-.01,H),.007,0,.02); box('walnut',(W+.03,D+.02,.085),at(cx,y,0),.005,0)
    for x in(X0+.014,X0+W-.014): box('walnut',(.028,D,H-.085),at(x,y,.085),.004,2)
    box('dark',(W-.06,D-.05,H-.10),at(cx,y+.02,.09),.002,0); w,h=(W-.056)/nx,(H-.085)/nz
    for i in range(nx):
        for k in range(nz):
            o=max(0,R.normal()-.9)*.05; x,z=X0+.028+(i+.5)*w,.085+k*h; box('walnut' if R.rand()>.12 else 'boards',(w-.0075,.020,h-.0075),at(x,y-D/2-o+.002,z+.004,rz=R.normal()*.25),.0035,0,.014); lathe('brass',[(0,0),(.0075,0),(.0075,.0025),(.004,.005),(.004,.010),(.0095,.015),(.0100,.020),(.006,.024),(0,.0245)],at(x,y-D/2-o-.008,z+h*.48,rx=90),20,.0008); box('paper',(.050,.0008,.021),at(x,y-D/2-o-.0082,z+h*.70),.0002,0); 
            if o>.012: box('walnut',(w-.02,o,h-.03),at(x,y-D/2-o/2+.012,z+.008),.001,1)
    z=H+.032
    for i,(x,r,h,f,c,l) in enumerate(((.24,.045,.15,.7,'amber','brass'),(.35,.038,.12,.5,'red','brass'),(.455,.050,.17,.35,'honey','iron'),(.57,.030,.10,.8,'dye','brass'),(.65,.034,.125,.6,'amber','iron'))): jar(at(x,y+.05+R.normal()*.03,z),r,h,f,c,l)
    x=1.42
    for i in range(9):
        t=.018+R.rand()*.026; hh=.17+R.rand()*.09; dd=.125+R.rand()*.03; c=['bookr','bookg','bookb','leather','bookk'][R.randint(5)]; bk=at(x+t/2,y+.06,z,ry=(9 if i==8 else 0)); x+=t+.0008
        def book():
            q=S.RS.rand(); th=np.linspace(-1,1,9); sp=[(a*(t/2-.0002),-dd/2-.0035*(1-a*a)) for a in th]+[(t/2-.0002,-dd/2+.004),(-t/2+.0002,-dd/2+.004)]; slab(c,sp,hh,None,.0012,smooth=60,r=q)
            for s_ in(-1,1): box(c,(.0028,dd,hh),at(s_*(t/2-.0015),0,0),.0009,2,.006,r=q)
            box('paper',(t-.0062,dd-.010,hh-.009),at(0,-.001,.0045),.0008,2)
            if q>.35:
                for h in((.16,.19,.80,.83) if q>.7 else (.70,.73)): slab('gilt',[(a*(t/2-.0004),-dd/2-.0035*(1-a*a)-.00035) for a in th]+[(t/2-.0008,-dd/2+.001),(-t/2+.0008,-dd/2+.001)],.0016,at(0,0,hh*h),.0003)
        group(book,bk)
    group(lambda:V.scroll('maple',at(0,0,.022),1.),at(.86,y-.02,z)@at(rx=0,rz=-62,s=1.65)); box('maple',(.05,.09,.030),at(.86,y-.02,z,rz=-62),.004,1)
    lathe('brass',[(0,0),(.052,0),(.054,.006),(.018,.016),(.010,.030),(.010,.105),(.016,.112),(.024,.116),(.024,.128),(0,.128)],at(1.12,y+.02,z),44,.002); rod('wax',.0105,.145,at(1.12,y+.02,z+.120),24,.003); tube('ebony',[(1.12,y+.02,z+.264),(1.1212,y+.02,z+.274)],.0008,n=6)
    # instruments on the wall: one rail, five violins by the neck, each its own varnish
    zr=2.165; box('walnut',(1.90,.030,.075),at(1.10,D_-.017,zr),.006,0,.016)
    for i,(t,b,n) in enumerate((('v_top','v_back','v_neck'),('spruce','maple','maple'),('v2_top','v2_back','v2_neck'),('v3_top','v3_back','v3_neck'),('v2_top','v_back','v2_neck'))):
        x=.32+i*.385; 
        for s in(-1,1): tube('brass',[(x+s*.0135,D_-.030,zr+.036),(x+s*.0145,D_-.078,zr+.034),(x+s*.0150,D_-.096,zr+.046)],.0033,n=10)
        M=at(x,D_-.092,zr+.028-.520,rz=R.normal()*1.5,ry=R.normal()*1.0)@np.array([[1,0,0,0],[0,0,-1,0],[0,1,0,0],[0,0,0,1.]])@at(rx=2.4); group(lambda:V.violin(t,b,n,strings=i!=1,fittings=i!=1,chin=i%2==0),M)
    lathe('ebony',[(0,0),(.150,0),(.165,.010),(.168,.030),(.156,.040),(.146,.030),(0,.029)],at(2.44,D_-.002,2.17,rx=90),72,.003); lathe('paper',[(0,.0292),(.146,.0292),(.146,.0296),(0,.0297)],at(2.44,D_-.002,2.17,rx=90),60,.0001,wear=0)
    C=at(2.44,D_-.034,2.17)
    for h in range(12): a=h/12*2*math.pi; box('ebony',(.006 if h%3 else .009,.0008,.022 if h%3 else .030),C@rot('y',math.degrees(a))@at(0,.0005,.104),.0002,2)
    for deg,L,w in((302,.072,.0085),(30*4.6+140,.112,.0055)): box('ebony',(w,.0012,L+.018),C@rot('y',deg)@at(0,-.003,-.018),.0004,2)
def plan():
    """the maker's drawing of the violin, pinned to the wall, a little curled"""
    w,h=.44,.62
    def f(u,v): return (u-.5)*w,-.004-.020*np.clip((v-.72)/.28,0,1)**2*(.4+.6*np.abs(u-.45))-.0016*np.sin(u*7),h*(1-v)
    sheet('plan',f,24,24,at(2.24,D_,1.31,ry=1.1),uv=(1.,-1.),fixuv=True,thin=True)
    for u in(.03,.97): lathe('brass',[(0,0),(.0050,.0004),(.0040,.0026),(0,.0036)],at(2.24+(u-.5)*w+.011,D_-.0055,1.31+h*.975,rx=90),18,.0006)
def motes(n):
    """dust hanging in the air: each fleck is a real thing the sun can hit"""
    r=np.random.RandomState(77); P=[];N=[];F=[]
    for i in range(n):
        while True:                                                       # only where the sun comes through: a fleck in the shade is just a dark speck
            c=np.array([r.rand()**1.4*W_,-1.2+r.rand()*6.,.35+r.rand()*2.3])
            if WY0<c[1]-0.445*c[0]<WY1 and WZ0<c[2]+0.379*c[0]<WZ1: break
        sz=(.00016+.00026*r.rand()**3)*(1 if r.rand()<.96 else 2.6); a=nrm(r.normal(size=3)); u=nrm(np.cross(a,r.normal(size=3))); v=np.cross(a,u); k=len(P); P+=[c+u*sz,c+v*sz*.8,c-u*sz,c-v*sz*.8]; N+=[a]*4; F+=[(k,k+1,k+2),(k,k+2,k+3)]
    add('mote',P,N,np.zeros((len(P),2)),F,thin=True)
def woodrack():
    """tone wood drying: wedges of spruce and maple, ends toward us"""
    X0,X1,Y=2.86,4.20,D_-.24; 
    for x in(X0,X1): box('beam',(.055,.42,2.20),at(x,Y,0),.006,2,.02)
    for k,z in enumerate((.12,.62,1.10,1.55,1.96)):
        box('beam',(X1-X0,.42,.030),at((X0+X1)/2,Y,z),.005,0,.02); x=X0+.036; top=(.40,.38,.36,.31,.17)[k]
        while x<X1-.17:
            w=.120+R.rand()*.022; m='spruce_end' if R.rand()<.55 else 'maple_end'; zz=z+.030; q=0
            while zz<z+.030+top*(.62+.38*R.rand()): h=.021+R.rand()*.015; box(m,(w-.004,.36+R.rand()*.05,h-.0008),at(x+w/2+R.normal()*.0035,Y-.015+R.normal()*.013,zz,rz=R.normal()*1.1,ry=(1.6 if q%2 else -1.6)),.0013,1,.006); zz+=h; q+=1
            x+=w+.004
def cello():
    def f():
        k=len(S.PARTS); V.violin('v3_top','v3_back','v3_neck',chin=False,ribs=.0545)
    M=at(2.33,4.05,.235,rz=24)@np.array([[1,0,0,0],[0,0,-1,0],[0,1,0,0],[0,0,0,1.]])@at(rx=9,s=2.10); group(f,M)
    p=(<email>([0,-.01,.027,1]))[:3]; q=(<email>([0,-.115,.027,1]))[:3]; tube('steel',[p,q],.0048,n=14)
    # a plain wooden stand behind it
    def st():
        for s in(-1,1): tube('walnut',[(s*.20,-.10,.012),(s*.06,.12,.36),(s*.045,.17,.88)],[.013,.014,.012],n=14,wear=.4)
        box('walnut',(.30,.04,.035),at(0,.045,.19),.008,0); box('walnut',(.16,.035,.05),at(0,.17,.86),.012,0)
    group(st,at(2.29,4.14,0,rz=24))
def outside():
    r=np.random.RandomState(31)
    def lawn(u,v): x=-13.7*(1-u)-.32; y=-6+20*v; return x,y,-.55+.05*np.sin(x*1.3+y*.6)+.035*np.sin(y*2.1-x)
    sheet('grass',lawn,60,80,uv=(13.,20.))
    P=[];N=[];F=[];n=9000 if QUICK else 26000                                                         # blades, thick near the house
    for i in range(n):
        d=.5+7.5*r.rand()**1.6; x,y=-d,.2+6.8*r.rand(); z=-.55+.05*math.sin(x*1.3+y*.6)+.035*math.sin(y*2.1-x); h=.05+.09*r.rand()+(.10 if r.rand()<.05 else 0); a=r.rand()*6.28; w=.0032+.0025*r.rand(); u=np.array([math.cos(a),math.sin(a),0])*w; l=np.array([r.normal(),r.normal(),0])*h*.33; k=len(P); P+=[(x-u[0],y-u[1],z),(x+u[0],y+u[1],z),(x+l[0]*.35+u[0]*.7,y+l[1]*.35+u[1]*.7,z+h*.6),(x+l[0]*.35-u[0]*.7,y+l[1]*.35-u[1]*.7,z+h*.6),(x+l[0],y+l[1],z+h)]; nn=nrm([-math.sin(a),math.cos(a),.35]); N+=[nn]*5; F+=[(k,k+1,k+2),(k,k+2,k+3),(k+3,k+2,k+4)]
    add('blade',P,N,np.zeros((len(P),2)),F,thin=True)
    # a clipped hedge: leaves on its outside, facing out, a few new shoots standing above the cut
    n=9000 if QUICK else 24000; y=14.5*r.rand(n)-.3; top=.40+.035*np.sin(y*1.7)+.03*np.sin(y*4.3+1); face=r.rand(n)<.60; z=np.where(face,-.5+(top+.5)*r.rand(n)**.8,top+r.normal(size=n)*.018); x=np.where(face,-5.98+r.normal(size=n)*.035+.05*np.sin(y*2.9+z*5),-6.0-.66*r.rand(n)); o=np.where(face[:,None],[1,0,.25],[.15,0,1.])+r.normal(size=(n,3))*.45
    foliage('hedge_leaf',np.stack([x,y,z],1),o,np.full(n,.082),r); box('hedge_leaf',(.62,15.,1.),at(-6.34,7.,-.62),.05,1)
    P=[];O=[]
    for i in range(110):
        b=np.array([-6.0-.5*r.rand(),14.*r.rand(),.38]); h=.05+.13*r.rand()**2; e=b+[r.normal()*.02,r.normal()*.02,h+.04]; tube('stem',[b,(b+e)/2+r.normal(size=3)*.004,e],.0022,n=5)
        for t in np.linspace(.45,1,4): a=r.rand()*6.28; P.append(b+(e-b)*t); O.append([math.cos(a),math.sin(a),.7])
    foliage('hedge_leaf',P,O,np.full(len(P),.06),r)
    def bow(a,b,ra,rb,lift=.10,n=10):
        t=np.linspace(0,1,n)[:,None]; L=np.linalg.norm(b-a); m=(a+b)/2+np.array([0,0,L*lift])+r.normal(size=3)*L*.06; c=(1-t)**2*a+2*t*(1-t)*m+t*t*b; tube('bark',c,ra+(rb-ra)*t[:,0],n=9 if ra>.012 else 5); return c
    def along(c,t): x=t*(len(c)-1); i=min(int(x),len(c)-2); return c[i]+(c[i+1]-c[i])*(x-i),nrm(c[i+1]-c[i])
    def tree(tr,limbs,per,twigs,lv,reach=1.,tall=1.,leaf=.068):
        """trunk, limbs, branches, twigs, and leaves only on the twigs"""
        P=[];O=[]; top=tr+np.array([.08,-.1,1.9*tall]); tk=bow(tr,top+[0,0,.9*tall],.105*tall,.045*tall,0.,14)
        for i in range(limbs):
            a=i*2.4+r.normal()*.25; h=.62+.38*(i+.5)/limbs; b,_=along(tk,h); d=np.array([math.cos(a),math.sin(a),.55+.5*r.rand()]); le=(1.25-.45*i/limbs)*(.85+.3*r.rand())*reach; lc=bow(b,b+nrm(d)*le,.036,.010,.10)
            for j in range(per):
                t=.28+.72*(j+r.rand()*.5)/per; b,g=along(lc,min(t,1)); s_=nrm(np.cross(g,[0,0,1.]))*(1 if j%2 else -1); d=nrm(g*.75+s_*.8+np.array([0,0,.18])+r.normal(size=3)*.22); bc=bow(b,b+d*(.56-.26*t)*(.8+.4*r.rand())*reach,.0085,.0032,.06,8)
                for k in range(twigs):
                    u=.25+.75*(k+.6*r.rand())/twigs; b,g=along(bc,min(u,1)); s_=nrm(np.cross(g,[0,0,1.])+1e-6)*(1 if k%2 else -1); d=nrm(g*.8+s_*.75+r.normal(size=3)*.25+np.array([0,0,-.05])); tc=bow(b,b+d*(.17+.10*r.rand())*(1.1-.35*u)*max(1.,leaf/.068*.8),.0026,.0012,.04,6)
                    for q in range(lv):
                        v=.22+.78*(q+.5)/lv; b,g=along(tc,v); s_=nrm(np.cross(g,[0,0,1.])+1e-6)*(1 if q%2 else -1); P.append(b); O.append(g*.7+s_*(.85 if q<lv-1 else 0)+np.array([0,0,-.28]))
        foliage('tree_leaf',P,O,np.full(len(P),leaf),r); return len(P)
    q=(6,5,4,6) if QUICK else (13,9,6,8); print('leaves on the tree',tree(np.array([-3.1,4.15,-.55]),*q,1.32,1.02))                       # the one you see
    q=(6,5,3,5) if QUICK else (12,8,5,6); tree(np.array([-10.5,9.4,-.8]),*q,2.3,1.35,.15); tree(np.array([-14.5,17.5,-.9]),*q,2.9,1.6,.19)     # two further off
    tree(np.array([-3.5,.35,-.45]),6,5,3,5)                                                                                     # one off to the side: only its shade comes in
def cord():
    # one finished violin and one still white, hanging to dry in the window
    tube('steel',[(.150,1.18,2.445),(.150,2.95,2.430)],.0013,n=7)
    for x,y,nm,rz in((.150,2.62,('v2_top','v2_back','v2_neck'),62),(.150,2.93,('spruce','maple','maple'),78)):
        z=2.434; tube('steel',[(x,y,z),(x,y,z-.035)],.0011,n=6); M=at(x,y,z-.030-.556,rz=rz)@np.array([[1,0,0,0],[0,0,-1,0],[0,1,0,0],[0,0,0,1.]])@at(rx=1.5); 
        group(lambda:V.violin(*nm,strings=False,fittings=False),M)
S.seed(5); V.FINE=1.; shell(); window(); curtain(); bench(); onbench(); V.FINE=.5; floorbits(); sill(); cabinet(); woodrack(); plan(); motes(2500 if QUICK else 6000); cello(); lamp(at(.98,2.02,1.86)); outside(); cord()
print('PARTS',len(S.PARTS),'corners',sum(len(p['P']) for p in S.PARTS),round(time.time()-T0,1),'s')
if not QUICK: see(S.PARTS,10,.35,skip=('blade','hedge_leaf','mote','plan','gilt','glass','amber','red','honey','dye','grass','bark','tree_leaf','leaf','stem','shaving','linen','string','bristle','v_top','v_back','v_neck','v2_top','v2_back','v2_neck','v3_top','v3_back','v3_neck','spruce','maple','bulb','pencil')); print('open done',round(time.time()-T0,1),'s')
print('TRIS',glb(S.PARTS,OUT+('room_quick.glb' if QUICK else 'room.glb')),'file',round(os.path.getsize(OUT+('room_quick.glb' if QUICK else 'room.glb'))/1e6,1),'MB',sorted({p['m'] for p in S.PARTS}))
