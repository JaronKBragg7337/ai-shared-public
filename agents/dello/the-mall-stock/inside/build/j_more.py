# The last of the inside aisle: two rainy-street cars and two street lamps by the AIs that were still missing, three cafe machines, five printed parts.
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import i_common; from i_common import *; from i_common import _py
import i_museum as MU, i_print as PR
from i_museum import shell,soften,arches,seams,plate
i_common.THINGS.clear()       # the first batch keeps its own list
# ================================================================ rainy Main Street
def steelwheel(r,w,at,name,rim,disc,cap=None,slots=10):
    """black tyre, pressed steel disc with slots, a small cap"""
    k=S(name); x,y,z=at; s=1 if x>0 else -1; ax=(s,0,0); k.m('tyre','#17181a'); k.turn([(r*.66,-w/2),(r*.88,-w/2),(r*.965,-w*.47),(r,-w*.36),(r,-w*.12),(r*.985,-w*.10),(r*.985,-w*.06),(r,-w*.04),(r,w*.04),(r*.985,w*.06),(r*.985,w*.10),(r,w*.12),(r,w*.36),(r*.965,w*.47),(r*.88,w/2),(r*.70,w*.47)],at,axis=ax,seg=28)
    k.m('chromex',rim); k.turn([(r*.70,w*.44),(r*.67,w*.50),(r*.625,w*.47),(r*.61,w*.30)],at,axis=ax,seg=28); k.m('coat',disc); k.turn([(r*.615,w*.31),(r*.52,w*.36),(r*.34,w*.41),(r*.28,w*.40),(0,w*.40)],at,axis=ax,seg=28); up=Vector((0,0,1)); sd=Vector((0,1,0))
    k.m('tyre','#0b0c0d')
    for i in range(slots): a=i/slots*T; d=sd*math.cos(a)+up*math.sin(a); k.beam(Vector(at)+d*(r*.415)+Vector((s*(w*.385+.0015),0,0)),Vector(at)+d*(r*.53)+Vector((s*(w*.352+.0015),0,0)),r*.105,.006,up=(1,0,0))
    k.m('chromex',cap or rim); k.turn([(r*.27,w*.395),(r*.26,w*.46),(r*.20,w*.52),(r*.08,w*.545),(0,w*.55)],at,axis=ax,seg=22); k.m('tyre','#101113'); k.turn([(0,-w*.3),(r*.67,-w*.3)],at,axis=ax,seg=18); return k.build(at=at,sharp=40)
def rlamp(k,x,y,z,w,h,s,col,mat='lit',bez='#2a2c2f',bm='tyre',d=.03):
    """a flat lamp set in a frame; s=-1 front, 1 back"""
    k.m(bm,bez); k.rbox((x,y,z),(w+.028,d,h+.028),.010,1); k.m(mat,col); k.rbox((x,y+s*(d/2+.001),z),(w,.012,h),.005,1)
def cabin(k,y0b,y0t,y1t,y1b,zb,zt,wb,wt,col):
    """i_museum's cabin with the roof put right: there the upper rings step outwards at the front and back, and the roof sticks out past the glass like a lid. Here they draw in, all round"""
    R=lambda ya,yb,z,w:[(-w,ya,z),(w,ya,z),(w,yb,z),(-w,yb,z)]; k.m('glassd','#10161b'); k.grid([R(y0b,y1b,zb,wb),R(y0t,y1t,zt,wt)],cv=True,cap=(False,True)); k.m('coat',col); G=[]; c=(y0t+y1t)/2; hy=(y1t-y0t)/2
    for z,g in ((zt-.030,.018),(zt-.006,.034),(zt+.014,.024),(zt+.030,-.030),(zt+.041,-.13),(zt+.046,-.26)):       # a rounded oblong: tight corners, so the posts end under it
        w,h=wt+g,hy+.034+g; rr=.040+max(0,-g)*.7; G.append([(sx*(w-rr)+rr*math.cos(q0+j/5*T/4),c+sy*(h-rr)+rr*math.sin(q0+j/5*T/4),z) for sx,sy,q0 in ((1,1,0),(-1,1,T/4),(-1,-1,T/2),(1,-1,T*.75)) for j in range(6)])
    k.grid(G,cv=True,cap=(True,True))
    for s in (-1,1):
        for yb,yt in ((y0b,y0t),(y1b,y1t)): p_,q_=Vector((s*(wb+.002),yb,zb-.01)),Vector((s*(wt-.004),yt+(.012 if yt<c else -.012),zt)); k.beam(p_,p_.lerp(q_,.965),.050,.046)
        ym=y0b*.42+y1b*.58; k.m('coat',col); k.beam((s*(wb+.004),ym,zb-.01),(s*(wt+.004),ym+.02,zt),.06,.03); k.m('chromex','#c2c6ca'); k.pipe([(s*(wb+.012),y0b,zb+.012),(s*(wb+.012),y1b,zb+.012)],.010,5); k.m('coat',col)
def crease(k,b,x,ys,r=.0045):
    """a panel line that really lies on the paint: heights are taken from the body itself, both sides alike"""
    bpy.context.view_layer.update(); n=14
    for s in (-1,1):
        L=[]
        for i in range(n+1):
            y=lerp(ys[0],ys[1],i/n); ok,h,_,_=b.ray_cast((s*x,y,3),(0,0,-1))
            if ok: L.append((s*x,y,h.z+.0004))
        if len(L)>2: k.pipe(L,r,4,ratio=.5)
CAR=dict(crisp=0,size=2048,shelf=640,tris_max=11500,parts=True,ao_dist=.5)
@thing('museum-midnight-sedan',(-1.0,-1.25,.5),1.05,**CAR)
def a():
    """Fable 5.2: makeCar('sedan'): the long low body with the soft nose, the glasshouse with a separate roof, midnight blue"""
    MU.mats(); C='#21304d'; W=1.80; k=S('body'); k.m('coat',C); P_=soften([(-2.02,.30),(2.05,.30),(2.29,.44),(2.31,.64),(2.24,.80),(1.95,.905),(1.35,.985),(.92,1.01),(-2.02,1.012),(-2.26,.96),(-2.285,.78),(-2.26,.46)]); shell(k,P_,W,mid=.64); b=arches(k.build(sharp=30),W,(-1.38,1.38),.395)
    k=S('t'); cabin(k,-1.02,-.22,.88,1.62,.985,1.405,.775,.625,C); seams(k,W,[[(-.92,.955),(-.93,.42)],[(.10,.965),(.10,.40)],[(.98,.955),(.955,.74),(.93,.58)],[(-.93,.42),(.90,.40)]],'#0c121d')
    k.m('tyre','#15171a'); [k.rbox((s*(W/2+.006),.0,.60),(.020,1.86,.050),.006,1) for s in (-1,1)]; [k.rbox((s*(W/2+.004),y,.60),(.016,.32,.050),.006,1) for s in (-1,1) for y in (-1.99,1.98)]; k.m('chromex','#c6cace'); [k.pipe([(s*(W/2+.0165),-.92,.604),(s*(W/2+.0165),.92,.604)],.0045,5) for s in (-1,1)]
    [k.rbox((s*(W/2+.012),y,.845),(.020,.16,.026),.007,1) for s in (-1,1) for y in (.0,.80)]
    # nose: a black band with the two square lamps, the grille between, amber corners
    yf=-2.30; k.m('tyre','#17191c'); k.rbox((0,yf-.002,.70),(1.62,.05,.175),.02,2); k.m('chromex','#c6cace'); k.rbox((0,yf-.022,.70),(.74,.022,.150),.008,1); k.m('tyre','#101214'); k.rbox((0,yf-.029,.70),(.705,.018,.122),.005,1); k.m('chromex','#8f9498'); [k.box(0,yf-.040,.652+i*.0235,.69,.006,.007) for i in range(5)]; k.box(0,yf-.041,.641,.012,.006,.118)
    for s in (-1,1): rlamp(k,s*.575,yf-.018,.70,.30,.130,-1,'#fff0c8',bez='#c6cace',bm='chromex'); k.m('lit','#ff9a2a'); k.rbox((s*.790,yf+.012,.70),(.075,.055,.120),.010,1)
    # tail: wide red lamps either side of the plate
    yb=2.285
    for s in (-1,1): rlamp(k,s*.60,yb-.002,.835,.34,.125,1,'#d81f14'); k.m('lit','#f4ead8'); k.rbox((s*.475,yb+.0165,.835),(.075,.012,.100),.004,1); k.m('lit','#ff8a24'); k.rbox((s*.745,yb+.0165,.835),(.055,.012,.110),.004,1)
    k.m('tyre','#15171a'); k.rbox((0,yb-.004,.80),(.70,.03,.20),.02,1); plate(k,yb+.0125,.745,'FABLE 52','pf',True)
    # bumpers: dark rubber with a chrome line, plates
    for y,s in ((-2.345,-1),(2.335,1)):
        k.m('tyre','#1d2023'); k.pipe([(-.905,y-s*.42,.455),(-.900,y-s*.14,.455),(-.80,y-s*.02,.455),(0,y+s*.03,.455),(.80,y-s*.02,.455),(.900,y-s*.14,.455),(.905,y-s*.42,.455)],.072,8,sub=3,ratio=1.15,sq=4); k.m('chromex','#c6cace'); k.pipe([(-.90,y-s*.14+s*.068,.492),(-.80,y-s*.02+s*.068,.492),(0,y+s*.03+s*.070,.492),(.80,y-s*.02+s*.068,.492),(.90,y-s*.14+s*.068,.492)],.0075,5,sub=3)
    plate(k,-2.4465,.385,'FABLE 52','pf')
    k.m('chromex','#c6cace'); k.pipe([(.52,2.33,.285),(.52,2.42,.280)],.024,10); k.m('coat',C); [(k.beam((s*.83,-.80,.99),(s*.93,-.80,1.035),.05,.03),k.rbox((s*.955,-.80,1.065),(.125,.060,.090),.022,2)) for s in (-1,1)]; k.m('chromex','#dfe4e8'); [k.rbox((s*.955,-.7685,1.065),(.104,.004,.070),.002,1) for s in (-1,1)]
    k.m('tyre','#15161a'); [k.beam((s*.40+.05,-1.035,1.005),(s*.40-.36,-.74,1.155),.014,.012) for s in (-1,1)]; k.box(0,0,.24,W-.26,4.2,.12); k.pipe([(-.79,-1.12,.99),(-.80,-1.02,1.50)],.0035,5)
    k.m('tyre','#0c121d'); crease(k,b,.73,(-1.12,-2.19)); crease(k,b,.71,(1.70,2.20))
    j=join([b,k.build(sharp=36)],'body'); return [j]+[steelwheel(.33,.21,(s*(W/2-.10),y,.33),'wheel_'+n,'#b6babd','#6d7278','#9fa4a8') for s,y,n in ((1,-1.38,'fl'),(-1,-1.38,'fr'),(1,1.38,'rl'),(-1,1.38,'rr'))]
@thing('museum-slate-sedan',(-1.0,-1.25,.55),1.05,**CAR)
def a():
    """Astra: car(): a short square car, upright windows, chrome bumpers full width, slate green"""
    MU.mats(); C='#34474c'; W=1.62; k=S('body'); k.m('coat',C); P_=soften([(-2.0,.29),(2.0,.29),(2.065,.42),(2.075,.82),(1.99,.915),(1.0,.935),(-1.2,.94),(-1.98,.93),(-2.07,.84),(-2.065,.42)],2); shell(k,P_,W,mid=.62,shr=((0,1),(.03,.985),(.08,.95))); b=arches(k.build(sharp=30),W,(-1.30,1.30),.385)
    k=S('t'); cabin(k,-.98,-.72,.90,1.20,.915,1.325,.715,.645,C); seams(k,W,[[(-.90,.90),(-.91,.40)],[(.12,.90),(.12,.40)],[(.92,.90),(.90,.70),(.90,.56)],[(-.91,.40),(.90,.40)]],'#142024')
    k.m('chromex','#c6cace'); [k.pipe([(s*(W/2+.004),-1.99,.735),(s*(W/2+.004),1.99,.735)],.0095,5) for s in (-1,1)]; [k.rbox((s*(W/2+.014),y,.800),(.020,.14,.022),.007,1) for s in (-1,1) for y in (.02,.80)]; [k.pipe([(s*(.645+.024),-.66,1.329),(s*(.645+.024),.86,1.329)],.0065,5) for s in (-1,1)]
    # bumpers right across, with overriders
    for y,s in ((-2.155,-1),(2.155,1)): k.m('chromex','#c9cdd1'); k.pipe([(-.80,y-s*.34,.43),(-.795,y-s*.05,.43),(-.70,y,.43),(.70,y,.43),(.795,y-s*.05,.43),(.80,y-s*.34,.43)],.056,8,sub=2,ratio=1.15,sq=4); [k.rbox((q*.40,y+s*.045,.435),(.055,.06,.17),.018,2) for q in (-1,1)]; k.m('tyre','#17181a'); [k.rbox((q*.40,y+s*.077,.435),(.030,.008,.12),.003,1) for q in (-1,1)]
    # face: wide flat grille with a lamp at each end
    yf=-2.066; k.m('chromex','#c6cace'); k.rbox((0,yf-.004,.70),(1.50,.030,.225),.015,1); k.m('tyre','#121416'); k.rbox((0,yf-.013,.70),(1.46,.022,.190),.010,1); k.m('chromex','#aeb3b7'); [k.box(0,yf-.0275,.625+i*.0275,.70,.007,.009) for i in range(6)]; k.rbox((0,yf-.031,.70),(.070,.008,.070),.010,1)
    for s in (-1,1): rlamp(k,s*.55,yf-.020,.70,.32,.150,-1,'#ffe6b6',bez='#c6cace',bm='chromex'); k.m('lit','#ff9a2a'); k.rbox((s*.60,yf-.012,.545),(.15,.030,.045),.010,1)
    yb=2.066; k.m('chromex','#c6cace'); [k.rbox((s*.55,yb+.002,.70),(.345,.030,.195),.012,1) for s in (-1,1)]
    for s in (-1,1): k.m('lit','#d2281a'); k.rbox((s*.585,yb+.018,.70),(.225,.014,.160),.006,1); k.m('lit','#ff8a24'); k.rbox((s*.4325,yb+.018,.735),(.060,.014,.090),.005,1); k.m('lit','#f4ead8'); k.rbox((s*.4325,yb+.018,.648),(.060,.014,.056),.005,1)
    plate(k,-2.258,.375,'ASTRA 1','pa'); plate(k,yb+.012,.60,'ASTRA 1','pa',True); k.m('chromex','#c6cace'); k.pipe([(-.20,yb+.022,.735),(-.12,yb+.034,.742),(.12,yb+.034,.742),(.20,yb+.022,.735)],.007,5); k.pipe([(-.46,2.03,.275),(-.46,2.17,.268)],.021,10)
    [(k.pipe([(s*.735,-.74,.935),(s*.87,-.79,.985)],.009,5),k.turn([(0,-.014),(.060,-.012),(.066,0),(.058,.012),(0,.015)],(s*.895,-.795,1.020),axis=(0,-1,0),seg=18)) for s in (-1,1)]; k.m('tyre','#15161a'); [k.beam((s*.34+.04,-1.005,.945),(s*.34-.30,-.905,1.115),.013,.011) for s in (-1,1)]; k.box(0,0,.24,W-.24,3.8,.12)
    k.m('tyre','#142024'); crease(k,b,.67,(-1.03,-1.99)); crease(k,b,.67,(1.28,1.99))
    j=join([b,k.build(sharp=36)],'body'); return [j]+[steelwheel(.34,.18,(s*(W/2-.085),y,.34),'wheel_'+n,'#8d9296','#3b4d52','#cfd3d6',8) for s,y,n in ((1,-1.30,'fl'),(-1,-1.30,'fr'),(1,1.30,'rl'),(-1,1.30,'rr'))]
def bolts(k,r,z,n,col='#7d8288'):
    k.m('iron',col); [k.turn([(.017,0),(.017,.014),(.009,.016),(.009,.030),(0,.031)],(r*math.cos(q),r*math.sin(q),z),seg=6) for q in [(i+.5)/n*T for i in range(n)]]
def hatch(k,y,z,w,h,col):
    k.m('ironb',col); k.rbox((0,y,z),(w,.014,h),.004,1); k.m('iron','#7d8288'); [k.turn([(0,0),(.007,0),(.006,.004),(0,.005)],(0,y-.007,z+q*(h/2-.018)),axis=(0,-1,0),seg=10) for q in (-1,1)]
LAMP=dict(size=1024,shelf=512,ao_dist=.25)
@thing('museum-curved-arm-lamp',(-.4,-1.5,.2),1.03,**LAMP)
def a():
    """Sonnet: makeLamp(): blue-black pole on a stout base, one bent arm, a flat head hanging over the road"""
    MU.mats(); k=S('lamp'); C='#33404d'; D='#2a343f'; k.m('ironb',C); k.rbox((0,0,.0125),(.46,.46,.025),.006,1); bolts(k,.255,.025,4); k.m('ironb',C); k.turn([(.185,.025),(.188,.040),(.180,.060),(.168,.12),(.150,.44),(.146,.49),(.128,.515),(.098,.530),(.089,.545)],seg=20)
    hatch(k,-.156,.27,.115,.20,D); k.m('ironb',C); k.turn([(.0865,.53),(.0835,1.5),(.0740,2.8),(.0635,4.1),(.0575,5.02)],seg=20); [k.turn([(r,z-.018),(r+.010,z-.012),(r+.010,z+.012),(r,z+.018)],seg=20) for r,z in ((.0755,2.60),(.0580,4.93))]
    arm=[(0,0,4.90),(0,0,5.05),(-.045,0,5.20),(-.17,0,5.325),(-.36,0,5.375),(-.60,0,5.365)]; k.pipe(arm,[.050,.048,.045,.042,.040,.038],12,sub=5); k.m('ironb',D); k.pipe([(-.035,0,4.80),(-.17,0,5.02),(-.30,0,5.20),(-.40,0,5.335)],.014,8,sub=4)
    # the head: a flat shell, rounded at the nose, thicker where the arm goes in
    k.m('ironb','#39434e'); X=[-.50,-.56,-.66,-.80,-.95,-1.07,-1.145,-1.17]; W_=[.050,.082,.118,.130,.130,.118,.080,.030]; Hh=[.050,.060,.062,.056,.048,.040,.028,.012]; zc=[5.360,5.352,5.342,5.330,5.320,5.312,5.306,5.302]; m=16; G=[]
    for x,w,h,z in zip(X,W_,Hh,zc): G.append([(x,math.copysign(abs(math.cos(q))**.7,math.cos(q))*w,z+(math.sin(q)*h if math.sin(q)>0 else math.sin(q)*h*.42)) for q in [j/m*T for j in range(m)]])
    k.grid(G,cv=True,cap=(True,True)); k.m('iron','#8b9198'); k.rbox((-.86,0,5.300),(.46,.205,.016),.006,1); k.m('lit','#ffd9a0'); k.grid([[(x,y,5.293-.018*(1-((x+.86)/.205)**2)*(1-(y/.088)**2)) for y in (-.086,-.045,0,.045,.086)] for x in [-1.063+.0508*i for i in range(9)]]); k.m('ironb',D); k.turn([(.026,0),(.026,.028),(.020,.040),(0,.043)],(-.72,0,5.388),seg=14); return [k.build(sharp=40)]
@thing('museum-square-head-lamp',(-.4,-1.5,.2),1.03,**LAMP)
def a():
    """Grok: makeLamp(): plain dark pole, a straight bar out to one side, a square box of light on the end"""
    MU.mats(); k=S('lamp'); C='#3a4248'; D='#1f2427'; k.m('ironb',C); k.rbox((0,0,.011),(.34,.34,.022),.005,1); bolts(k,.185,.022,4); k.m('ironb',C); k.turn([(.125,.022),(.125,.10),(.112,.125),(.094,.140)],seg=8); k.turn([(.092,.12),(.085,1.4),(.078,2.8),(.070,4.125),(.074,4.130),(.074,4.150),(.060,4.165),(0,4.170)],seg=8); hatch(k,-.0845,.62,.085,.19,D)
    s=-1; k.m('ironb',C); k.rbox((s*.0,0,4.045),(.185,.185,.10),.008,1); k.rbox((s*.345,0,4.045),(.56,.072,.072),.006,1); k.m('ironb',D); k.beam((s*.075,0,3.72),(s*.34,0,4.02),.030,.030); k.rbox((s*.085,0,3.70),(.020,.060,.10),.004,1)
    hx_=s*.70; k.m('ironb',D); k.rbox((hx_,0,4.075),(.36,.36,.115),.010,1); k.rbox((hx_,0,4.142),(.30,.30,.022),.005,1); [k.rbox((hx_+(i-3.5)*.036,0,4.164),(.010,.27,.034),.002,1) for i in range(8)]; k.m('ironb',C); [k.rbox((hx_+q*.1735,0,4.012),(.013,.36,.022),.003,1) for q in (-1,1)]; [k.rbox((hx_,q*.1735,4.012),(.334,.013,.022),.003,1) for q in (-1,1)]
    k.m('lit','#ffd8a0'); k.grid([[(hx_+x,y,4.013-.016*(1-(x/.167)**2)*(1-(y/.167)**2)) for y in (-.167,-.09,0,.09,.167)] for x in (-.167,-.09,0,.09,.167)]); k.m('iron','#c9b58a'); [k.box(hx_+x,0,4.0135,.004,.33,.003) for x in (-.056,.056)]; return [k.build(sharp=40)]
# ================================================================ Corner Cafe
EQ=dict(size=1024,shelf=512,ao_dist=.25)
def basket(k,x,y,z,w,d,h,food=None,rz=0,tilt=0):
    """a wire fry basket with a long handle to the front; z = its rim"""
    k.stack.append(Matrix.Translation((x,y,z))@Matrix.Rotation(rz,4,'Z')@Matrix.Rotation(tilt,4,'X')); k.m('chrome','#c9ccce'); hw,hd=w/2,d/2; ti=.012; n=9; q=11
    k.pipe([(-hw,-hd,0),(hw,-hd,0),(hw,hd,0),(-hw,hd,0)],.0036,6,closed=True); k.pipe([(-hw+ti,-hd+ti,-h),(hw-ti,-hd+ti,-h),(hw-ti,hd-ti,-h),(-hw+ti,hd-ti,-h)],.0026,5,closed=True); [k.pipe([(-hw+ti*t,-hd+ti*t,-h*t),(hw-ti*t,-hd+ti*t,-h*t),(hw-ti*t,hd-ti*t,-h*t),(-hw+ti*t,hd-ti*t,-h*t)],.0014,4,closed=True) for t in (.25,.5,.75)]
    for i in range(1,n): a_=-hw+w*i/n; b_=a_*(hw-ti)/hw; k.pipe([(a_,-hd,0),(b_,-hd+ti,-h),(b_,hd-ti,-h),(a_,hd,0)],.0014,4)
    for i in range(1,q): a_=-hd+d*i/q; b_=a_*(hd-ti)/hd; k.pipe([(-hw,a_,0),(-hw+ti,b_,-h),(hw-ti,b_,-h),(hw,a_,0)],.0014,4)
    k.pipe([(-.028,-hd,0),(-.020,-hd-.045,.030),(-.012,-hd-.10,.042)],.0040,6); k.pipe([(.028,-hd,0),(.020,-hd-.045,.030),(.012,-hd-.10,.042)],.0040,6); k.m('dark','#17181a'); k.rbox((0,-hd-.185,.0455),(.034,.185,.022),.009,2); k.m('chrome','#c9ccce'); k.pipe([(-.030,hd,.001),(-.030,hd+.018,.004),(-.030,hd+.022,-.012)],.0032,5); k.pipe([(.030,hd,.001),(.030,hd+.018,.004),(.030,hd+.022,-.012)],.0032,5)
    if food:
        r=random.Random(7)
        for i in range(food):
            a_=r.uniform(0,math.pi); L=r.uniform(.055,.088); lay=i/food; c=Vector((r.uniform(-hw+.045,hw-.045),r.uniform(-hd+.045,hd-.045),-h+.012+lay*h*.78)); dv=Vector((math.cos(a_)*L/2,math.sin(a_)*L/2,r.uniform(-.012,.014))); k.m('fry',mix(hx('#e2a63a'),hx('#f1c865'),r.random())); k.beam(c-dv,c+dv,.0105,.0105)
    k.stack.pop()
@thing('cafe-twin-fryer',(-.8,-1.4,.9),1.05,**dict(EQ,shelf=512,tris_max=8200))
def a():
    """fryer_twin: the cafe's own cabinet and two wells; its flat baskets swapped for wire ones: one down in the oil, one hung up to drain"""
    o=raw('fryer_twin'); o=kill(o,lambda q,b,n:(n==12 and b[1]>1.09 and b[4]<1.12) or (b[1]>1.13 and b[4]<1.17 and n<200) or n==2); M('fry',.8,var=.14,vs=60); M('oil',.06,var=.10,vs=10); k=S('x')
    for x in (-.23,.23):
        k.m('dark','#2a2c2e'); k.box(x,-.02,1.0885,.345,.425,.004); k.m('oil','#b8741c'); k.box(x,-.02,1.0925,.325,.405,.003); r=random.Random(int(x*100)); k.m('chrome','#c4c8ca'); [k.rbox((x+s*.1705,-.02,1.0985),(.012,.435,.014),.003,1) for s in (-1,1)]; [k.rbox((x,-.02+s*.2115,1.0985),(.329,.012,.014),.003,1) for s in (-1,1)]
    k.m('oil','#dba545')
    for i in range(16): k.ball((-.23+r.uniform(-.13,.13),-.02+r.uniform(-.16,.16),1.0955),(.007+.008*r.random(),)*2+(.004,),7,4)       # it is bubbling
    basket(k,-.23,-.015,1.135,.27,.30,.045,34); k.m('chrome','#c4c8ca'); k.pipe([(.05,.318,1.33),(.05,.262,1.332),(.41,.262,1.332),(.41,.318,1.33)],.0055,8); basket(k,.23,.095,1.312,.27,.30,.115,58)
    return [one(o+[k.build(sharp=45)])]
@thing('cafe-two-group-espresso',(-.75,-1.4,.7),1.05,**dict(EQ,tris_max=6800))
def a():
    """coffee_esp: two groups. Cups warming on top, a milk jug under the steam wand"""
    o=raw('coffee_esp'); o=kill(o,lambda q,b,n:n==32 or n==96); M('ceramic',.12); M('ssteel',.2,.95,var=.04,vs=20); k=S('x'); CE=(.86,.84,.80); cup_=lambda x,y,z:k.turn([(0,.002),(.022,.002),(.025,0),(.027,.003),(.036,.040),(.038,.055),(.036,.055),(.028,.010),(0,.009)],(x,y,z),seg=18)
    k.m('ceramic',CE); z=1.350
    for i in range(3): [k.turn([(0,.003),(.030,.003),(.033,0),(.038,.002),(.058,.010),(.058,.0125),(.036,.006),(0,.006)],(-.30+i*.135,.10,z+j*.0095),seg=22) for j in range(3+i%2)]
    [cup_(.11+i*.090,.055+q*.090,z) for i in range(3) for q in (0,1)]; [cup_(.155+i*.090,.100,z+.0545) for i in range(2)]; k.m('chrome','#c9ccce'); k.pipe([(-.385,-.205,1.352),(-.385,-.205,1.385),(-.385,.315,1.385),(.385,.315,1.385),(.385,-.205,1.385),(.385,-.205,1.352)],.0045,7)
    k.m('chrome','#c9ccce'); k.turn([(0,-.004),(.040,-.004),(.042,.006),(.042,.022),(.039,.026),(.035,.025),(.034,.021)],(-.20,-.226,1.275),axis=(0,-1,0),seg=26); k.m('ceramic',(.88,.86,.80)); k.turn([(.0345,.0205),(0,.0205)],(-.20,-.226,1.275),axis=(0,-1,0),seg=26)
    g=lambda q,a_:(-.20+q*math.cos(a_),-.2470,1.275+q*math.sin(a_)); k.m('dark','#1b1c1e'); [k.beam(g(.026,a_),g(.031,a_),.0018,.0008,up=(0,1,0)) for a_ in [math.radians(225-27*i) for i in range(11)]]; k.m('veg','#c8321f') if 'veg' in bpy.data.materials else k.m('satin','#c8321f'); k.beam(g(-.007,math.radians(70)),g(.024,math.radians(70)),.0026,.0012,up=(0,1,0)); k.m('dark','#1b1c1e'); k.turn([(.0035,0),(.003,.002),(0,.002)],(-.20,-.2470,1.275),axis=(0,-1,0),seg=10)
    k.m('ssteel','#c2c6c9'); c=(.425,-.325,.9185); k.m('chrome','#c9ccce'); k.pipe([(.372,-.215,1.175),(.380,-.262,1.178),(.398,-.305,1.150),(.414,-.322,1.08),(.424,-.325,.985)],.0062,8,sub=5); k.turn([(.0062,0),(.0085,-.003),(.0075,-.013),(.003,-.017),(0,-.017)],(.424,-.325,.990),seg=10); k.m('dark','#17181a'); k.turn([(.0065,-.022),(.0105,-.020),(.0105,.020),(.0065,.022)],(.416,-.3225,1.070),axis=(-.12,-.05,1),seg=12); k.m('chrome','#c9ccce'); k.turn([(0,-.004),(.017,-.004),(.018,.004),(.012,.010),(0,.010)],(.372,-.226,1.175),axis=(0,-1,0),seg=16); k.m('ssteel','#c2c6c9'); k.turn([(0,.003),(.040,.003),(.042,0),(.044,.006),(.043,.035),(.034,.080),(.033,.092),(.038,.104),(.036,.104),(.031,.092),(.032,.080),(.040,.036),(0,.030)],c,seg=24); k.pipe([(c[0]+.030,c[1]-.010,c[2]+.092),(c[0]+.062,c[1]-.020,c[2]+.090),(c[0]+.066,c[1]-.022,c[2]+.050),(c[0]+.044,c[1]-.014,c[2]+.026)],.0042,7,sub=4)
    return [one(o+[k.build(sharp=42)])]
@thing('cafe-prep-counter',(-.8,-1.4,.8),1.05,**dict(EQ,tris_max=7600))
def a():
    """prep_basic: the free one every cafe starts with. A tomato half cut on the board, one crate on the shelf"""
    o=raw('prep_basic'); o=kill(o,lambda q,b,n:n==210); M('veg',.35,var=.10,vs=30); M('veg2',.55,var=.12,vs=30); M('crate',.6,var=.22,vs=7,stretch=(1,8,8)); k=S('x'); z=.9635
    for i,(x,y) in enumerate(((-.265,-.045),(-.235,-.060),(-.203,-.050))): k.m('veg','#c23320'); k.turn([(0,0),(.029,0),(.031,.003),(.029,.0065)],(x,y,z+.0035*i),axis=(-.25,.02,1),seg=18); k.m('veg2','#e2745a'); k.turn([(.0265,.0068),(0,.0068)],(x,y,z+.0035*i),axis=(-.25,.02,1),seg=18)
    k.m('veg','#c23320'); k.ball((-.105,-.055,z+.029),(.033,.033,.029),18,12); k.m('veg2','#4f7a35'); [k.beam((-.105,-.055,z+.0585),(-.105+.020*math.cos(q),-.055+.020*math.sin(q),z+.055),.007,.002) for q in [i/5*T for i in range(5)]]; k.m('veg','#c23320'); k.ball((-.300,.010,z+.029),(.032,.032,.029),18,12)
    zc=.2345; k.m('crate','#b78a56'); k.box(-.18,-.02,zc,.42,.30,.014); [k.box(-.18,-.02+s*.150,zc+.014+j*.062,.42,.012,.052) for s in (-1,1) for j in range(2)]; [k.box(-.18+s*.204,-.02,zc+.014+j*.062,.012,.288,.052) for s in (-1,1) for j in range(2)]; k.m('crate','#a1764a'); [k.box(-.18+sx*.186,-.02+sy*.134,zc+.012,.022,.020,.122) for sx in (-1,1) for sy in (-1,1)]
    r=random.Random(4)
    for i in range(21):
        lay=i>=14; a_,b_=(i%5,i//5) if not lay else ((i-14)%4+.5,(i-14)//4+.5); c=(-.18-.148+a_*.074+r.uniform(-.010,.010),-.02-.090+b_*.090+r.uniform(-.010,.010),zc+(.052 if not lay else .098)+r.uniform(-.006,.006)); L=r.uniform(.040,.050); k.m('veg2',mix(hx('#c29a62'),hx('#94693c'),r.random())); k.ball(c,(L,L*r.uniform(.72,.86),L*r.uniform(.66,.78)),11,8,rot=Matrix.Rotation(r.uniform(0,3.1),4,'Z')@Matrix.Rotation(r.uniform(-.4,.4),4,'Y'))
    M('leaf',.42,var=.20,vs=40); bc=Vector((.30,-.10,.985))
    for i in range(24):       # torn lettuce, ruffled at the edge
        ring=0 if i<11 else 1 if i<19 else 2; a_=i*2.399+r.uniform(-.2,.2); d=Vector((math.cos(a_),math.sin(a_),0)); sd=Vector((-d.y,d.x,0)); q0=(.040,.020,.004)[ring]; ln=r.uniform(.050,.066); rise=(.020,.040,.052)[ring]; w=r.uniform(.026,.036); ph=r.uniform(0,6); G=[]
        for u in range(6):
            t=u/5; ce=bc+d*(q0+ln*t*(.95-.25*ring))+Vector((0,0,(-.012,.004,.012)[ring]+rise*math.sin(t*2.2))); ww=w*math.sin(math.pi*(.18+.74*t)); G.append([ce+sd*(ww*v)+Vector((0,0,.010*abs(v)**2+.0055*math.sin(ph+v*7+t*6)*abs(v))) for v in (-1,-.6,-.2,.2,.6,1)])
        k.m('leaf',mix(hx('#6fa03c'),hx('#a9c65e'),r.random())); k.grid(G)
    for i in range(4): a_=i*1.7+.4; k.m('veg','#c23320'); k.ball(bc+Vector((.045*math.cos(a_),.045*math.sin(a_),.036)),(.0135,.0135,.0135),10,7)
    M('ceramic',.12); k.m('ceramic',(.84,.81,.76)); [k.turn([(0,.003),(.050,.003),(.054,0),(.060,.004),(.092,.016),(.092,.020),(.060,.010),(0,.009)],(.25,.0,zc+j*.012),seg=26) for j in range(7)]; return [one(o+[k.build(sharp=42)])]
# ================================================================ 3D Printer
PK=PR.PK
@thing('printed-curved-wall',(-.5,-1.5,.55),1.05,**dict(PK,ao_dist=.2,tris_max=None,uv_angle=50,crisp=0))
def a(): return PR.part('pp_curve','#d0b384')
@thing('printed-gable',(-.6,-1.45,.4),1.05,**dict(PK,ao_dist=.15,uv_angle=50,crisp=0))
def a(): return PR.part('pp_gable','#b5674a')
def pm(): PR.mats(); M('printm',.30,.82,var=.06,vs=14); M('printd',.42,.70,var=.06,vs=16); M('printr',.82,var=.08,vs=40); M('sup',.85,var=.08,vs=30); M('printw',.34,.5,var=.04,vs=12)
@thing('printed-wheel',(-.9,-1.3,.45),1.05,size=1024,shelf=384,ao_dist=.12,tris_max=9400)
def a():
    """createWheel: tyre ring, hub and six bars through it, laid up in rounds the way the page prints it. Half the page's size: 80 cm"""
    pm(); s=.5; R,r=.62*s,.18*s; zc=.8*s; at=(0,0,zc); k=S('w'); ax=(0,-1,0); k.m('printr','#1b1d1f'); P_=[]; n=20
    for i in range(n+1):       # the tyre's section, stepped like stacked beads
        q=math.pi*(-.80+1.60*i/n); P_.append((R+math.cos(q)*r*1.0,math.sin(q)*r)); 
        if i<n: q2=math.pi*(-.80+1.60*(i+.5)/n); P_.append((R+math.cos(q2)*(r-.0035),math.sin(q2)*(r-.0035)))
    k.turn(P_,at,axis=ax,seg=56)
    for i in range(30):       # tread blocks
        a_=i/30*T; d=Vector((math.cos(a_),0,math.sin(a_))); 
        for sd in (-1,1): a2=a_+sd*.052; d=Vector((math.cos(a2),0,math.sin(a2))); t_=Vector((-d.z,0,d.x)); k.rbox(tuple(Vector(at)+d*(R+r*.955)+Vector((0,sd*.034,0))),(.050,.052,.016),.004,1,rot=Matrix((t_,(0,1,0),d)).transposed().to_4x4())
    k.m('printm','#9da8a3'); k.turn([(R-r*.80,-.062),(R-r*.55,-.070),(R-r*.55,-.058),(R-r*.98,-.050),(R-r*.98,.050),(R-r*.55,.058),(R-r*.55,.070),(R-r*.80,.062),(R-r*1.12,.052),(R-r*1.12,-.052)],at,axis=ax,seg=48,close=True)
    H=.17*s; k.turn([(0,-H),(.17*s,-H),(.2*s,-H+.010),(.2*s,H-.010),(.17*s,H),(.10*s,H),(.09*s,H-.012),(0,H-.012)],at,axis=ax,seg=32); [k.turn([(.2*s,y-.003),(.2*s+.0035,y),(.2*s,y+.003)],at,axis=ax,seg=32) for y in (-.045,-.030,-.015,0,.015,.030,.045)]
    for i in range(6): a_=(i+.5)/6*T; d=Vector((math.cos(a_),0,math.sin(a_))); k.pipe([Vector(at)+d*(.085),Vector(at)+d*(.150),Vector(at)+d*(R-r*1.02)],[.030,.021,.025],8,ratio=1.25,sq=4,up=(0,1,0))
    k.m('brassy','#c9964c'); [k.turn([(.011,0),(.011,.008),(.006,.010),(0,.011)],(math.cos(q)*.066,-H+.0,zc+math.sin(q)*.066),axis=ax,seg=6) for q in [(i+.5)/6*T for i in range(6)]]; k.turn([(0,0),(.026,0),(.024,.014),(.012,.020),(0,.021)],(0,-H+.010,zc),axis=ax,seg=18)
    k.m('sup','#8a6f52'); [k.rbox((q*.135,0,.026),(.045,.17,.052),.005,1) for q in (-1,1)]; [k.beam((q*.115,0,.040),(q*.19,0,.105),.12,.035) for q in (-1,1)]; return [k.build(sharp=40)]
@thing('printed-thruster',(-1.1,-1.1,.55),1.05,size=1024,shelf=448,ao_dist=.2,tris_max=7000)
def a():
    """createThruster: steel chamber, dark bell, brass mounting ring, three printed feet. The page's plain cone gets a real bell's curve, pipes and bolts"""
    pm(); k=S('t'); zc=.60; ax=(0,-1,0); at=(0,0,zc); k.m('printm','#9da8a3'); k.turn([(0,-.575),(.33,-.575),(.36,-.555),(.36,-.20),(.365,-.19),(.365,-.17),(.36,-.16),(.36,.18),(.345,.27),(.29,.38),(.215,.475),(.185,.525),(.185,.56)],at,axis=ax,seg=40)
    for y in (-.46,-.36,-.06,.04,.14): k.turn([(.36,y-.012),(.372,y-.006),(.372,y+.006),(.36,y+.012)],at,axis=ax,seg=40)
    k.m('printd','#5b5f61'); k.turn([(.186,.535),(.225,.60),(.300,.71),(.385,.85),(.455,1.00),(.510,1.16),(.548,1.32),(.560,1.335),(.545,1.345),(.528,1.335),(.490,1.16),(.436,1.00),(.366,.85),(.282,.71),(.208,.60),(.165,.54),(0,.54)],at,axis=ax,seg=44); [k.turn([(q-.004,y-.010),(q+.013,y-.006),(q+.015,y+.006),(q+.004,y+.010)],at,axis=ax,seg=44) for q,y in ((.300,.71),(.385,.85),(.455,1.00),(.510,1.16))]
    k.m('brassy','#b9854a'); k.turn([(.160,.545),(.150,.552),(0,.552)],at,axis=ax,seg=30); k.m('printd','#17191a'); [k.turn([(.0085,.5525),(0,.5535)],(q_*math.cos(a_),0,zc+q_*math.sin(a_)),axis=ax,seg=7) for q_,m_ in ((.045,6),(.085,12),(.125,18)) for a_ in [i/m_*T for i in range(m_)]]       # the plate the fuel comes through
    n=22       # cooling pipes down the bell
    k.m('printm','#a9b3b0')
    for i in range(n): a_=i/n*T; e=lambda q,y:(math.cos(a_)*q,-y,zc+math.sin(a_)*q); k.pipe([e(.199,.545),e(.236,.60),e(.310,.71),e(.394,.85),e(.463,1.00),e(.517,1.16),e(.550,1.30)],.0085,5)
    k.m('brassy','#c9964c'); k.turn([(0,-.74),(.455,-.74),(.48,-.72),(.48,-.58),(.455,-.56),(.36,-.555),(0,-.555)],at,axis=ax,seg=44); k.m('printm','#c6ccca'); [k.turn([(.026,0),(.026,.018),(.014,.022),(.014,.036),(0,.037)],(math.cos(q)*.42,.0+.56,zc+math.sin(q)*.42),axis=ax,seg=6) for q in [(i+.5)/12*T for i in range(12)]]; [k.turn([(.026,0),(.026,.018),(0,.020)],(math.cos(q)*.42,.739,zc+math.sin(q)*.42),axis=(0,1,0),seg=6) for q in [(i+.5)/12*T for i in range(12)]]
    # two feed pipes with valves
    for sg,c in ((-1,'#5f9ec2'),(1,'#c9643a')):
        d=Vector((sg*math.cos(.95),0,math.sin(.95))); p=lambda q,y:tuple(d*q+Vector((0,-y,zc))); k.m('brassy','#c9964c'); k.pipe([p(.40,-.56),p(.47,-.46),p(.485,-.30),p(.485,-.02),p(.45,.10),p(.37,.13)],.036,10,sub=4); k.m('orange',c); k.turn([(.036,-.045),(.056,-.040),(.056,.040),(.036,.045)],p(.485,-.16),axis=ax,seg=14); k.m('printm','#9da8a3'); k.pipe([p(.52,-.16),p(.60,-.16)],.012,8); k.m('orange',c); k.pipe([Vector(p(.605,-.16))+Vector((0,1,0))*.050*math.cos(q)+d.cross(Vector((0,1,0)))*.050*math.sin(q) for q in [i/16*T for i in range(16)]],.0085,6,closed=True); k.beam(Vector(p(.605,-.16))-Vector((0,.05,0)),Vector(p(.605,-.16))+Vector((0,.05,0)),.010)
    k.m('sup','#8a6f52')
    for y,q,w in ((-.36,.372,.42),(.08,.372,.42)):       # printed cradles
        g=[math.radians(-90+v) for v in (-38,-26,-13,0,13,26,38)]; pr=[(math.cos(a_)*q,zc+math.sin(a_)*q) for a_ in g]; k.prism([(-w/2-.08,0),(w/2+.08,0),(w/2+.05,.05),pr[-1]]+pr[::-1][1:]+[(-w/2-.05,.05)],-y-.05,-y+.05); [k.rbox((0,-y,.028+.036*i),(w+.165-.012*i,.106,.006),.002,1) for i in range(5)]
    return [k.build(sharp=40)]
@thing('printed-wing',(-.5,-1.35,.85),1.05,size=1024,shelf=448,normal=False,ao_dist=.12,tris_max=6000)
def a():
    """createWing: seven panels side by side, each shorter and set further back, light and dark in turn. The page's flat slabs are given a wing's real section"""
    pm(); k=S('w'); n=7; span=3.6; w=span/n; m=14; zt=.34; NACA=lambda t:.6*(.2969*math.sqrt(t)-.126*t-.3516*t*t+.2843*t**3-.1036*t**4)
    def ring(x,c,ys,z,k_=1):
        th=.21*c/1.35*2.0*k_; U=[];L=[]
        for i in range(m+1): t=(1-math.cos(math.pi*i/m))/2; y=ys-c/2+t*c; cam=.045*c*math.sin(math.pi*t); U.append((x,y,z+cam+NACA(t)*th*5*.5)); L.append((x,y,z+cam-NACA(t)*th*5*.5*.75))
        return U+L[::-1][1:-1]
    for i in range(n):
        t=i/(n-1); c0,c1=lerp(1.35,.42,t),lerp(1.35,.42,min(1,(i+.92)/(n-1))) if i<n-1 else .36; x0=-span/2+w*i; mt,cl=(('printm','#9da8a3'),('printw','#dfe7e8'))[i%2]; k.m(mt,cl); y0,y1=.42*t,.42*min(1.06,(i+.92)/(n-1)); G=[]; q=6
        for j in range(q+1): f=j/q; G.append(ring(x0+.004+(w-.008)*f,lerp(c0,c1,f),lerp(y0,y1,f),zt+.05*(i+f)/n))
        k.grid(G,cv=True,cap=(True,True))
        for j in range(1,q): f=j/q; ln=ring(x0+.004+(w-.008)*f,lerp(c0,c1,f),lerp(y0,y1,f),zt+.05*(i+f)/n,1.035); k.m('printd','#59635f' if i%2==0 else '#96a1a3'); k.pipe(ln,.0022,3,closed=True); k.m(mt,cl)
        k.m('printd','#34383a'); a_=ring(x0+.0,c0*.985,y0,zt+.05*i/n,.94); k.pipe(a_,.006,4,closed=True) if i else None
    # the root: spar ends and a flange, so you see where it bolts on
    k.m('brassy','#c9964c'); [k.cyl((-span/2-.16,y,zt+.055),(-span/2+.04,y,zt+.055),r_,r_,16) for y,r_ in ((-.30,.050),(.12,.036))]; k.m('printd','#34383a'); [k.cyl((-span/2-.161,y,zt+.055),(-span/2-.158,y,zt+.055),r_*.62,r_*.62,16) for y,r_ in ((-.30,.050),(.12,.036))]
    k.m('lit' if 'lit' in bpy.data.materials else 'lamp','#e23a24'); k.ball((span/2+.004,.43,zt+.060),(.018,.050,.018),10,7)
    k.m('sup','#8a6f52')       # two printed trestles hold it off the floor
    for x,c,y in ((-1.18,1.16,.05),(.92,.66,.31)): z1=zt-.035+.05*(x+1.8)/3.6; k.rbox((x,y,.020),(.20,c*.80,.040),.006,1); [k.beam((x,y+s*c*.34,.03),(x,y+s*c*.16,z1-.010),.055,.045) for s in (-1,1)]; k.rbox((x,y,z1-.012),(.085,c*.46,.030),.006,1); [k.rbox((x,y,.046+i*.012),(.19-.012*i,c*.80-.02*i,.005),.0015,1) for i in range(3)]
    return [k.build(sharp=32)]
if __name__=='__main__': import j_run; j_run.main('more')
