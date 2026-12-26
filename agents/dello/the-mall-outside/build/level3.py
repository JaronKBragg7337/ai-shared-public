# What is on level 3. To add a shop: take a bay out of HOLD, write its shell() below, run mall_level.py again. See NEW-FLOOR.md.
# sides: 0 faces the lot, 1 east, 2 between east and Main Street, 3 west, 4 between west and the lot. Bays: x = -8, 0, 8. A shop can be 8, 16 or 24 wide.
HOLD={(2,8):1,(3,-8):1,(4,-8):1,(4,8):1}
WIDE={0:(-4,4),2:(-4,),3:(4,)}
# ===== SHOPS
OAKD=(.80,.52,.33)      # the courtroom's darker oak
def dk(k=1): B.tex('oak',tuple(q*k for q in OAKD))
def heroTable(x,y,h=.95):
    """a small turned table for the one thing a shop is proudest of: round top, turned column, three feet"""
    dk(.95); B.lathe([(0,h-.045),(.20,h-.045),(.272,h-.034),(.285,h-.022),(.285,h-.010),(.276,h-.002),(.262,h),(0,h)],x,y,0,40)
    dk(.8); P=[(.060,.10),(.075,.13),(.082,.18),(.060,.215),(.066,.235),(.046,.26),(.040,.34),(.052,.50),(.058,.58),(.044,.66),(.040,.70),(.060,.735),(.060,.755),(.040,.78),(.042,.82),(.10,h-.075),(.125,h-.045)]
    B.lathe(P,x,y,0,24)
    for k in range(3):
        a=math.radians(90+120*k); c,q=math.cos(a),math.sin(a); g=lambda r,t,z:(x+c*r-q*t,y+q*r+c*t,z)
        L=[(.04,.200,.050,.095),(.12,.185,.048,.072),(.20,.125,.044,.056),(.265,.062,.042,.046),(.315,.036,.046,.036)]
        for (r0,z0,w0,d0),(r1,z1,w1,d1) in zip(L,L[1:]):
            A,E,C,D=g(r0,-w0/2,z0),g(r0,w0/2,z0),g(r1,w1/2,z1),g(r1,-w1/2,z1); lo=lambda v,z,d:(v[0],v[1],max(0,z-d)); m=(r0+r1)/2
            B.poly([A,E,C,D],toward=g(m,0,9)); B.poly([A,D,lo(D,z1,d1),lo(A,z0,d0)],toward=g(m,-9,(z0+z1)/2)); B.poly([E,C,lo(C,z1,d1),lo(E,z0,d0)],toward=g(m,9,(z0+z1)/2))
        B.poly([g(.315,-.023,.036),g(.315,.023,.036),g(.315,.023,0),g(.315,-.023,0)],toward=g(9,0,.02))
def caseStand(x,y,w,h,tag,t):
    """a panelled oak stand, for things that belong in a courtroom"""
    dk(.75); B.box(x,y,0,w+.05,w+.05,.09,.008); dk(1.0); B.box(x,y,.09,w-.05,w-.05,h-.13,.006); dk(.85); B.box(x,y,h-.04,w+.03,w+.03,.04,.010)
    for k in range(4):
        with B.at(x,y,0,90*k):
            e=w/2-.025; dk(.88); [B.box(q*(e-.045),-e-.006,.10,.09,.022,h-.145,.004) for q in(-1,1)]; B.box(0,-e-.006,.10,w-.23,.022,.09,.004); B.box(0,-e-.006,h-.13,w-.23,.022,.08,.004)
    solid(x,y,w,w,0,h+.3); slot(x,y,h,w,w,t,180,tag,'plinth')
def lean_panels(a,b,z0,z1,at,rz,n):
    """a panelled oak wall: at = where its middle stands, rz = which way it is turned"""
    with B.at(*at,0,rz): dk(.9); panelled(a,b,z0,z1,-.03,n,.10,.02); dk(1.1); B.box((a+b)/2,-.035,z1,b-a,.09,.07,.01); B.box((a+b)/2,-.03,z0-.16,b-a,.075,.16,.01)
def benchseat(x,y,w,rz=0,n=2):
    with B.at(x,y,0,rz): oak(); B.box(0,0,.40,w,.46,.07,.02); B.set(INK,.5); [B.box(d,0,0,.06,.38,.40) for d in(-w/2+.15,w/2-.15)]; solid(0,0,w,.46,0,.5); [seat((i-(n-1)/2)*w/n,0,.47,180) for i in range(n)]
def screen(x,y,z,w,h,t,face=180,rz=0,frame=.05,ink=(.012,.013,.015)):
    """a flat screen: a dark frame and a picture the page draws (signs.js)"""
    with B.at(x,y,0,rz): B.set(ink,.3); B.box(0,0,z-h/2-frame,w+2*frame,.07,h+2*frame,.012)
    s=math.radians(rz); sign(x+.045*math.sin(s),y-.045*math.cos(s),z,w,h,t,'screen',180+rz)
def shops_here():
    global B
    # ============================================================ the courtroom of The Defender, the whole south side
    with side(0):
        hw=11.72; H=4.6; c=shell('defender','The Defender',0,LV,0,w=24,floor=('oak',(.62,.44,.30)),walls=((.60,.52,.38),.85),back=0,ceil=(.80,.76,.68),frame=(.075,.045,.026),band=(.05,.032,.02),sty='gold',H=H,lights=6,open_=5.0,watt=62,tone='#f3c777',lit=(1,.86,.66))
        wins=[(x-.75,x+.75,1.35,4.05) for x in(-9.6,-6.4,-3.2,0,3.2,6.4,9.6)]; backwall(0,0,hw,H,wins,lambda:B.set((.60,.52,.38),.85),wains=lambda:dk(.95),wz=1.18,frame=(.16,.085,.045))
        for x in(-8,-4.8,-1.6,1.6,4.8,8,-11.45,11.45): dk(1.05); B.box(x,DP-.07,0,.42,.12,H,.012); brass(.3); B.box(x,DP-.135,H-.50,.46,.02,.05); B.box(x,DP-.135,.62,.46,.02,.03)      # pilasters between the windows
        # carpet in the well, a runner down the middle of the public side
        B.tex('carpet',(.14,.19,.24)); Q([(2.25,2.35),(hw-.03,2.35),(hw-.03,11.4),(2.25,11.4)],.008); B.tex('carpet',(.30,.10,.07)); Q([(-6.6,5.95),(1.9,5.95),(1.9,7.05),(-6.6,7.05)],.008)
        # the judge's wall: oak panels nearly to the ceiling, a raised middle, the county's name
        lean_panels(-5.4,5.4,.16,2.75,(hw,5.9),-90,9)
        with B.at(hw-.03,5.9,0,-90): dk(1.0); B.box(0,-.10,0,5.6,.20,3.72,.015); dk(1.15); B.box(0,-.16,3.72,6.0,.40,.16,.02); B.box(0,-.13,3.52,5.8,.28,.20,.02); [B.box(s*2.62,-.23,0,.34,.10,3.52,.015) for s in(-1,1)]; brass(.25); [B.box(s*2.62,-.285,3.30,.38,.02,.05) for s in(-1,1)]; sign(0,-.215,2.72,3.9,.42,'HARLAN COUNTY','gold',180); sign(0,-.215,3.15,1.1,.26,'EST. 1887','gold',180)
        lean_panels(-5.4,5.4,.16,1.18,(-hw,5.9),90,9)
        # ceiling beams
        for x in(-9.2,-5.5,-1.85,1.85,5.5,9.2): dk(.9); B.box(x,(DP+.27)/2,H-.24,.24,DP-.3,.23,0,skip='+z')
        for y in(3.2,8.4): dk(.85); B.box(0,y,H-.18,2*hw,.20,.17,0,skip='+z')
        # furniture
        slot(10.52,5.9,.008,4.9,2.4,1.9,90,'judge','floor'); slot(10.62,2.35,.008,1.6,1.8,1.6,90,'witness','floor'); slot(6.35,10.05,.008,6.1,2.7,1.5,180,'jury','floor'); slot(8.35,7.35,.008,1.9,1.0,1.3,90,'clerk','floor'); slot(8.30,4.55,.008,1.1,1.1,1.1,90,'reporter','floor')
        for i,y in enumerate((3.55,6.55)): slot(4.75,y,.008,2.4,1.0,.9,-90,'table%d'%i,'floor'); [slot(3.85,y+d,.008,.7,.7,1.1,-90,'chair','floor') for d in(-.55,.55)]
        slot(6.35,5.05,.008,.75,.65,1.4,-90,'lectern','floor'); slot(2.05,5.05,0,4.2,.3,1.2,-90,'bar','floor')
        for x in(-.35,-1.75,-3.15,-4.55): slot(x,4.6,0,2.45,.7,1.1,-90,'pew','floor'); slot(x,8.45,0,2.45,.7,1.1,-90,'pew','floor'); [seat(x+.02,y+d,.46,-90) for y in(4.6,8.45) for d in(-.6,.6)]
        [slot(x,y,3.12,1.2,1.2,1.45,0,'chandelier','hang') for x,y in((-3.7,5.8),(5.5,5.8))]; slot(-hw+.05,8.4,3.0,.7,.1,.7,-90,'clock','wall')
        # the evidence corner: things to take home
        table(-8.7,3.1,2.4,.95,.86,4,'oak','evidence',1,180,.5); table(-8.7,6.1,2.4,.95,.86,3,'oak','evidence2',1,180,.5); caseStand(-5.95,1.75,.56,.92,'gavel',.4); slot(-hw+.30,3.6,0,1.95,.5,1.1,-90,'hallbench','floor'); seat(-hw+.34,3.1,.46,-90); seat(-hw+.34,4.1,.46,-90); slot(-4.6,1.5,0,1.8,.4,1.1,180,'rope','floor'); slot(-hw+.05,6.2,1.42,.9,.12,.95,-90,'jacket','wall'); slot(-10.4,10.6,0,.72,.72,1.35,205,'judgechair','floor'); slot(-9.0,10.5,0,.7,.7,1.05,175,'jurychair','floor'); slot(-7.7,10.6,0,.7,.7,1.05,150,'counselchair','floor')
        # who is in court today: x, y and the way they look (0 = to the back windows, 90 = to the public seats, -90 = to the judge)
        for n_,x_,y_,f_ in(('court-judge',7.35,5.80,90),('court-bailiff',8.85,2.95,90),('court-reporter',7.30,4.45,80),('court-clerk',7.35,7.45,95),('court-prosecutor',5.70,3.0,80),('court-defense',5.70,7.15,100),('court-detective',.55,10.75,180),('court-guard',-2.1,1.35,180)): post('cast:'+n_,x_,y_,f_)
        sign(-hw+.02,1.75,2.5,1.5,2.1,'casefile','poster',-90); c.__exit__(None)
    with side(1):
        # ============================================================ the violin maker
        hw=3.72; c=shell('violin','The Violin Maker',1,LV,-8,floor=('oak',(.98,.76,.52)),walls=((.74,.66,.52),.9),back=0,ceil=(.84,.79,.70),wains=((.085,.150,.115),.5),frame=(.20,.11,.055),band=(.13,.065,.035),tone='#ffdca6',watt=120,lit=(1,.80,.56),lights=4)
        backwall(1,-8,hw,4.2,[(-1.7,1.7,1.05,3.45)],lambda:B.set((.74,.66,.52),.9),lambda:B.set((.085,.150,.115),.5),1.0,frame=(.20,.11,.055),bars=4)
        for z in(4.02,): [(B.tex('plank',(1.5,1.1,.8)),B.box(0,y,z,2*hw,.18,.18,0,skip='+z')) for y in(2.4,5.2,8.0,10.8)]
        slot(0,DP-.62,0,3.1,1.0,1.0,180,'bench','floor'); [slot(x,DP-.62,.905,w,.4,.6,180,'onbench%d'%i,'table') for i,(x,w) in enumerate(((-.95,.9),(-.10,.5),(.55,.35),(1.05,.35)))]; slot(.75,DP-1.75,0,.5,.5,.7,180,'stool','floor'); seat(.75,DP-1.75,.66,0)
        slot(-hw+.27,8.3,0,2.0,.5,1.15,-90,'cabinet','floor'); slot(-hw+.27,8.3,1.055,1.4,.3,.35,-90,'oncabinet','table')
        with B.at(-hw+.02,4.4,0,90): oak(.7); [B.box(0,-.17,z,2.6,.34,.035,.006) for z in(1.95,2.6)]; [B.box(q,-.02,1.75,.05,.04,1.1) for q in(-1.2,0,1.2)]; R_=random.Random(4); [(B.tex('oak',(1.3+.5*R_.random(),1.05+.35*R_.random(),.75+.25*R_.random())),B.box(-1.2+i*.105,-.17,z,.075,.30,.10+.42*R_.random(),.004)) for z in(1.985,2.635) for i in range(24)]
        [slot(hw-.05,y,1.38,.30,.14,.72,90,'violins','wall') for y in(3.0,4.0,5.0,6.0)]
        with B.at(hw-.01,4.5,0,-90): oak(.75); B.box(0,-.02,2.02,4.0,.035,.10,.008); B.box(0,-.02,1.28,4.0,.03,.05,.008)
        slot(hw-.75,9.2,0,.6,.6,1.45,120,'cello','floor'); slot(-2.68,DP-.05,1.50,.66,.12,.88,180,'drawing','wall'); table(-.2,6.2,1.9,.85,.82,3,'oak','tools'); slot(-.2,6.2,2.62,.45,.45,.7,0,'lamp','hang'); slot(0,DP-.8,2.75,.45,.45,.7,0,'lamp','hang')
        heroTable(0,2.7); solid(0,2.7,.62,.62,0,1.3); slot(0,2.7,.95,.5,.5,.75,180,'hero','plinth'); rug(0,2.9,2.9,2.3,(.36,.12,.07)); c.__exit__(None)
        # ============================================================ pictures made with our own renderer
        c=shell('prints','The Print Room',1,LV,0,floor=('parquet',(.95,.86,.76)),walls=((.84,.82,.78),.85),back=0,frame=(.05,.05,.055),band=(.05,.05,.055),tone='#f7ead2',watt=60,lit=(1,.90,.76)); hw=3.72
        backwall(1,0,hw,4.2,[(-1.1,1.1,1.0,3.3)],lambda:B.set((.84,.82,.78),.85),frame=(.05,.05,.055),bars=2)
        [slot(s*(hw-.04),y,1.28,1.05,.12,1.0,90*s,'frame','wall') for y in(2.0,4.2,6.4,8.6) for s in(-1,1)]; [(B.set(INK,.35),B.cyl((s*(hw-.62),y,3.98),(s*(hw-.50),y,3.80),.05,seg=10),lamp(s*(hw-.55),y,3.8,.2,.2,60,shape=False,tilt=(0,-38*s))) for y in(2.0,4.2,6.4,8.6) for s in(-1,1)]
        benchseat(0,4.0,1.9,90); benchseat(0,7.4,1.9,90); sign(-2.45,DP-.02,2.1,1.9,1.35,'howmade','poster',180); sign(2.45,DP-.02,2.1,1.9,1.35,'art10','art',180); c.__exit__(None)
        # ============================================================ Harlow Coins, the shop from The Defender's first case, right beside the courtroom
        CG=(.050,.120,.086); OX=(.085,.022,.030); OK=(.13,.062,.033); PAPER=(.80,.77,.70)
        hw=3.72; c=shell('coins','Harlow Coins',1,LV,8,floor=('parquet',(.70,.50,.36)),walls=((.72,.66,.52),.85),back=0,ceil=(.84,.80,.68),frame=CG,band=CG,sty='gold',tone='#f0c667',watt=70,lit=(1,.82,.58),lights=4,wains=(CG,.5),open_=2.6)
        backwall(1,8,hw,4.2,[(-1.15,1.15,1.15,3.45)],lambda:B.set((.72,.66,.52),.85),wains=lambda:B.set(CG,.5),wz=1.0,frame=CG,bars=3)
        for i in range(6):      # pressed tin overhead
            for j in range(9):
                a,b,y0,y1=-hw+i*2*hw/6,-hw+(i+1)*2*hw/6,.34+j*(DP-.36)/9,.34+(j+1)*(DP-.36)/9; B.set((.88,.84,.72),.5); e=.11; O_=[(a+.03,y0+.03,4.196),(b-.03,y0+.03,4.196),(b-.03,y1-.03,4.196),(a+.03,y1-.03,4.196)]; I_=[(a+e,y0+e,4.165),(b-e,y0+e,4.165),(b-e,y1-e,4.165),(a+e,y1-e,4.165)]
                for k in range(4): q=(k+1)%4; B.poly([O_[k],O_[q],I_[q],I_[k]],away=((a+b)/2,(y0+y1)/2,9))
                B.poly(I_,toward=((a+b)/2,(y0+y1)/2,-9))
        for s in(-1,1):      # the two window stages: velvet, and things to pick up
            B.set(OK,.4); B.box(s*2.55,.78,0,2.1,.95,.62,.01); B.set(OX,.95); B.box(s*2.55,.78,.62,2.04,.90,.014,.004); solid(s*2.55,.78,2.1,.95,0,.9); B.set((.16,.076,.040),.38); panelled(s*2.55-1.05,s*2.55+1.05,.05,.58,.300,3,.07); panelled(s*2.55-1.05,s*2.55+1.05,.05,.58,1.260,3,.07,s=1); [slot(s*2.55+q,.80,.634,.60,.7,.75,180,'window','table') for q in(-.68,0,.68)]
        # the glass cases, and the wall of albums behind them
        slot(-2.42,DP-.30,0,1.55,.50,2.25,180,'wallcase','floor')
        slot(-1.55,4.55,0,1.7,.75,1.2,-90,'case','floor'); slot(-1.55,7.15,0,1.7,.75,1.2,-90,'case','floor')
        with B.at(-hw+.02,5.8,0,90):
            B.set(OK,.38); B.box(0,-.20,0,5.6,.40,.90,.01); B.set((.16,.076,.040),.38); panelled(-2.8,2.8,.09,.86,-.405,8,.06); B.set(OK,.38); B.box(0,-.21,.90,5.7,.46,.035,.008); solid(0,-.2,5.6,.42,0,2.6); R_=random.Random(9)
            for z in(1.36,1.80,2.24): B.set(OK,.4); B.box(0,-.13,z,5.6,.26,.03,.004)
            for x in(-2.8,-1.4,0,1.4,2.8): B.box(x,-.13,.935,.035,.26,1.75,.004)
            B.box(0,-.15,2.66,5.75,.32,.06,.012)
            for z in(.935,1.39,1.83,2.27):
                x=-2.74
                while x<2.72:
                    if any(abs(x-q)<.07 for q in(-1.4,0,1.4)): x+=.075; continue
                    if R_.random()<.12: x+=R_.uniform(.08,.24); continue
                    w_=R_.uniform(.032,.060); h_=R_.uniform(.23,.31); B.set(R_.choice([(.030,.055,.10),(.11,.024,.022),(.028,.075,.05),(.10,.055,.028),(.030,.030,.034),(.30,.24,.15)]),.6); B.box(x+w_/2,-.12,z,w_-.004,.19,h_,.003); x+=w_
        # boards of coins on the other wall, a long low bench under them
        for i,y in enumerate((3.2,5.1,7.0)):
            with B.at(hw-.02,y,0,-90): B.set(OK,.38); B.box(0,-.02,1.32,1.44,.04,1.08,.008); sign(0,-.045,1.86,1.32,.96,'coins%d'%i,'poster',180); B.set(INK,.35); B.cyl((0,-.30,2.72),(0,-.04,2.66),.012,seg=8); B.set((.55,.40,.18),.3,1); B.cyl((-.34,-.30,2.72),(.34,-.30,2.72),.035,seg=12); lamp(0,-.30,2.70,.6,.05,26,shape=False,tilt=(-14,0))
        benchseat(hw-.36,5.1,1.9,-90); slot(hw-.05,9.2,1.30,.35,.14,.5,90,'keypad','wall')
        # the safe in the corner, its door shut
        with B.at(2.85,DP-.62,0,0):
            B.set((.035,.055,.048),.45); B.box(0,0,.05,.92,.86,1.34,.02); B.set((.05,.078,.068),.4); B.box(0,-.445,.13,.80,.035,1.18,.012); B.set((.70,.50,.20),.35,1); [B.box(0,-.466,z,.70,.006,.012) for z in(.22,1.20)]; [B.box(q,-.466,.22,.012,.006,.99) for q in(-.344,.344)]; B.lathe([(0,-.52),(.055,-.52),(.062,-.50),(.062,-.462)][::-1],-.12,0,.78,20,'y'); B.cyl((.16,-.46,.70),(.16,-.54,.70),.022,seg=12); [B.cyl((.16,-.525,.70),(.16+.13*math.cos(a),-.525,.70+.13*math.sin(a)),.009,seg=7) for a in(.5,2.6,4.7)]; [B.lathe([(0,0),(.05,0),(.05,.05),(0,.05)],x,y,0,12) for x in(-.38,.38) for y in(-.34,.34)]; solid(0,0,.95,.95,0,1.7)
        slot(2.85,DP-.62,1.39,.7,.6,.6,200,'onsafe','table')
        table(1.55,8.7,1.7,.8,.80,2,OK,'desk',1,180,.5)
        for y in(2.9,5.8,8.7):      # milk glass globes on brass stems
            B.set((.50,.35,.15),.35,1); B.cyl((-.1,y,4.17),(-.1,y,3.40),.010,seg=7); B.lathe([(0,4.17),(.08,4.17),(.08,4.14),(0,4.13)],-.1,y,0,14); B.lathe([(0,3.42),(.065,3.42),(.07,3.35),(0,3.35)],-.1,y,0,14); B.set((1,.90,.72),.3,mat='glow'); B.lathe([(.15*math.sin(k/9*math.pi),3.22-.15*math.cos(k/9*math.pi)) for k in range(10)],-.1,y,0,20); lamp(-.1,y,3.0,.2,.2,110,c=(1,.84,.60),shape=False); lamp(-.1,y,3.62,.3,.3,46,c=(1,.86,.64),shape=False,tilt=(180,0))
        rug(.55,4.4,1.9,2.6,(.15,.040,.045)); post('cast:coin-dealer',-2.55,5.85,-90); post('cast:canal-neighbor',-1.15,9.75,205); slot(-2.25,10.55,0,1.0,1.0,1.2,205,'armchair','floor'); seat(-2.25,10.50,.45,205); slot(-3.20,10.35,0,.5,.5,1.8,200,'readlamp','floor'); slot(-3.05,-.50,0,.65,.55,1.4,180,'letterbox','floor'); slot(3.10,-.50,0,.8,.8,4.7,180,'streetlamp','floor'); c.__exit__(None)
    with side(2):
        # ============================================================ the news studio
        hw=7.72; H=4.6; c=shell('studio','The News Studio',2,LV,-4,w=16,floor=((.030,.034,.042),.18),walls=((.075,.088,.115),.8),back=((.075,.088,.115),.8),ceil=(.035,.038,.045),frame=(.03,.032,.036),band=(.022,.030,.050),H=H,lights=4,open_=4.6,watt=44,tone='#dbe8ff',lit=(.96,.95,1.0))
        B.set((.055,.062,.078),.3); B.cyl((0,7.9,0),(0,7.9,.12),3.7,seg=64); B.set((.35,.66,1),.4,mat='cove'); B.cyl((0,7.9,.02),(0,7.9,.05),3.72,seg=64,caps=False)      # the round floor
        slot(0,7.6,.12,3.0,1.0,1.0,180,'desk','floor'); [slot(x,8.45,.12,.65,.65,1.3,180,'chair','floor') for x in(-.75,.75)]; [seat(x,8.45,.60,180) for x in(-.75,.75)]; slot(.95,7.52,.985,.14,.12,.15,200,'mug','table')
        screen(0,DP-.10,2.35,5.6,3.0,'news0'); [screen(s*4.75,DP-.75,2.35,2.6,3.0,'news%d'%(1 if s<0 else 2),rz=-24*s) for s in(-1,1)]
        for s in(-1,1): B.set((.018,.020,.025),.5); [B.box(s*(6.55+i*.34),10.9-i*.5,0,.20,.30,3.9-.25*i,.01) for i in range(3)]; B.set((.35,.66,1) if s<0 else (1,.22,.16),.4,mat='neonb' if s<0 else 'neona'); [B.box(s*(6.43+i*.34),10.74-i*.5,.10,.03,.02,3.6-.25*i) for i in range(3)]
        B.set((.05,.05,.055),.4); [B.cyl((-hw+.4,y,4.15),(hw-.4,y,4.15),.035,seg=10) for y in(3.6,6.0,8.4)]; R_=random.Random(8)      # the pipes the lights hang from
        for y in(3.6,6.0): 
            for i in range(7):
                x=-5.4+i*1.8; B.set((.02,.02,.022),.45); B.box(x,y,3.94,.05,.05,.22); B.cyl((x,y-.10,3.72),(x+.02,y+.20,3.58),.13,seg=14); B.set((1,.93,.82),.3,mat='glow'); B.cyl((x+.021,y+.204,3.578),(x+.022,y+.208,3.576),.11,seg=14)
        [lamp(x,5.2,3.6,.5,.5,170,c=(1,.95,.88),shape=False,tilt=(34,0)) for x in(-2.4,0,2.4)]; [slot(x,4.9,0,1.0,1.0,2.2,f,'light','floor') for x,f in((-4.4,302),(4.4,58))]; slot(-6.0,8.6,0,1.6,.9,2.2,228,'screen','floor'); slot(6.1,8.7,0,1.9,.6,2.8,135,'panels','floor');
        for s in(-1,1):      # the side walls: charcoal slats with a line of light and the station's name
            B.set((.030,.034,.044),.55); [B.box(s*(hw-.035),.75+i*.185,.12,.05,.085,3.55,.006) for i in range(53) if not(17<=i<=35)]; B.set((.022,.026,.036),.6); B.box(s*(hw-.03),5.57,.12,.04,3.55,3.55,.01); B.set((.35,.66,1),.4,mat='cove'); [B.box(s*(hw-.07),y,.12,.02,.03,3.55) for y in(3.77,7.37)]
            sign(s*(hw-.06),5.57,2.45,3.0,.62,'HEARTBEAT','neon',90*s); sign(s*(hw-.06),5.57,1.80,1.7,.62,'NEWS','neon',90*s)
        plinth(5.9,2.3,.6,.6,.95,(.05,.055,.065),'mug2',.4); benchseat(-2.7,2.6,1.9,180); benchseat(2.7,2.6,1.9,180); B.set((.02,.02,.022),.5); B.box(0,.42,3.62,1.7,.10,.52,.03); sign(0,.365,3.88,1.5,.40,'ON AIR','neon',180); sign(0,.475,3.88,1.5,.40,'ON AIR','neon',0); c.__exit__(None)
    with side(3):
        # ============================================================ a small cinema for the films we make
        hw=7.72; H=4.65; c=shell('cinema','The Little Cinema',3,LV,4,w=16,floor=('funcarpet',(1.3,.75,.62)),walls=('carpet',(1.1,.17,.14)),back=('carpet',(.55,.09,.08)),ceil=(.16,.06,.05),frame=(.30,.19,.07),band=(.24,.035,.03),sty='gold',H=H,lights=2,front=True,open_=3.6,watt=34,tone='#ffe0a0',lit=(1,.62,.36))
        B.set((.010,.010,.011),.7); B.box(0,DP-.07,.62,6.9,.10,3.9,.02); CUR[0]='cinema'; sign(0,DP-.135,2.57,6.56,3.69,'film','film',180)
        for s in(-1,1):      # curtains
            for i in range(9): B.tex('carpet',((.85,.10,.08) if i%2 else (.60,.065,.055))); B.cyl((s*(3.62+i*.17),DP-.22-(.05 if i%2 else 0),.05),(s*(3.62+i*.17),DP-.22-(.05 if i%2 else 0),4.62),.105,seg=8,caps=False)
        B.set((.03,.02,.02),.6); B.box(0,DP-.55,0,2*hw,1.05,.42,.02); brass(.3); B.box(0,DP-1.085,.36,2*hw,.02,.04); solid(0,DP-.55,2*hw,1.05,0,1.2)
        for r in range(4):
            for i in range(8): cineseat((-3.55+i*.62)+(.76 if i>3 else -.0)+.55*0,2.9+r*1.45,(r+i)%2)
        B.set((1,.80,.56),.4,mat='cove'); [can(x,y,H-.01,w=150,r=.11) for x in(-4.9,-1.65,1.65,4.9) for y in(3.0,5.6,8.2)]; B.set((1,.80,.56),.4,mat='cove'); B.box(0,DP-1.09,.10,13,.02,.03)
        for s in(-1,1): [(B.set((.30,.19,.07),.35,1),B.box(s*(hw-.05),y,2.05,.10,.16,.34,.01),B.set((1,.72,.42),.3,mat='glow'),B.box(s*(hw-.075),y,2.38,.05,.12,.03),lamp(s*(hw-.25),y,2.5,.15,.15,60,c=(1,.60,.34),shape=False)) for y in(2.2,5.0,7.8)]
        with B.at(-hw+.02,1.72,0,90):      # the snack counter: popcorn to take in with you
            dk(.62); B.box(0,-.40,.10,2.3,.62,.93,.01); B.set((.02,.02,.02),.6); B.box(0,-.38,0,2.2,.56,.10); B.set((.16,.070,.036),.36); panelled(-1.15,1.15,.14,.98,-.716,5,.07); B.set((.045,.040,.042),.18); B.box(0,-.41,1.03,2.4,.72,.045,.012); brass(.3); B.box(0,-.775,1.035,2.4,.012,.03)
            slot(-.62,-.40,1.075,.75,.62,1.05,180,'popper','table'); [slot(x,-.44,1.075,.24,.24,.32,180,'snack','table') for x in(.12,.48,.84)]; solid(0,-.40,2.4,.72,0,1.3); sign(0,-.05,2.72,1.7,.46,'POPCORN','neon',180)
        slot(5.7,1.75,0,1.0,1.0,1.8,-20,'projector','floor'); slot(6.75,3.7,0,.75,.8,1.15,90,'seat','floor')
        for y in(3.6,6.4): [sign(s*(hw-.02),y,1.75,1.0,1.45,'film%d'%(1+(0 if s<0 else 2)+(0 if y<5 else 1)),'poster',90*s) for s in(-1,1)]
        c.__exit__(None)
    with side(4):
        # ============================================================ the next shop: still being built, on purpose
        hw=3.72; c=shell('next','What Moves In Next?',4,LV,0,floor=('concrete',(1.0,.98,.94)),walls=((.66,.63,.57),.95),back=0,ceil=(.46,.45,.43),frame=(.40,.33,.22),band=(.42,.29,.12),sty='dark',tone='#16110a',lights=2,watt=60)
        backwall(4,0,hw,4.2,[(-2.6,-.5,1.0,3.3),(.5,2.6,1.0,3.3)],lambda:B.set((.66,.63,.57),.95),frame=(.30,.30,.31),bars=2)
        for s in(-1,1): B.tex('roughwood',(1.35,1.15,.90)); [B.box(s*(hw-.05),y,0,.09,.045,4.2) for y in(1.0,1.6,2.2,2.8,3.4,4.0,4.6)]; [B.box(s*(hw-.05),2.8,z,.09,3.7,.045) for z in(0,2.05,4.15)]
        for x,y,r in((-1.5,5.4,6),(1.45,7.4,-14)):      # boards on trestles
            with B.at(x,y,0,r):
                B.tex('roughwood',(1.25,1.05,.80)); [[B.beam((sx*.75+a,sy*.30,0),(sx*.75,sy*.05,.78),.05,.035) for a in(-.14,.14) for sy in(-1,1)] for sx in(-1,1)]; [B.box(sx*.75,0,.76,.07,.75,.05) for sx in(-1,1)]; B.tex('oak',(1.25,1.0,.72)); [B.box(0,-.30+i*.20,.815,2.1,.19,.028,.004) for i in range(4)]; solid(0,0,2.1,.85,0,1.0)
        with B.at(-1.5,5.4,0,6): sign(0,.02,.848,.01,.01,'','dark') if False else None
        B.set((.72,.55,.12),.5); [B.beam((2.75+sx*.24,9.9,0),(2.75+sx*.16,10.75,2.3),.05,.035) for sx in(-1,1)]; [B.beam((2.75-.23+.01*i,9.98+i*.105,.28+i*.29),(2.75+.23-.01*i,9.98+i*.105,.28+i*.29),.06,.03) for i in range(7)]; solid(2.75,10.3,.6,1.0,0,2)      # a ladder
        for x,y,q in((-2.9,8.6,(.75,.18,.10)),(-2.55,8.9,(.12,.35,.30)),(-3.05,9.0,(.82,.62,.18)),(1.0,7.35,(.16,.30,.52))):
            z=0 if x<0 else .845; B.set((.62,.63,.64),.3,1); B.lathe([(.105,0),(.108,.01),(.105,.02),(.105,.20),(.112,.205),(.108,.215),(.095,.205)],x,y,z,18); B.set(q,.35); B.lathe([(.098,.198),(0,.198)],x,y,z,18); z or solid(x,y,.24,.24,0,.3)
        for x,y in((-1.5,5.4),(1.45,7.4)): B.set(INK,.4); B.cyl((x,y,2.55),(x,y,4.2),.007,seg=5,caps=False); B.lathe([(.02,.12),(.03,.05),(.17,-.02),(.16,-.02),(.02,.04)],x,y,2.5,16); B.set((1,.9,.72),.3,mat='glow'); B.lathe([(0,-.05),(.035,-.03),(.04,.0),(.03,.03),(0,.04)],x,y,2.47,10); lamp(x,y,2.42,.12,.12,170,c=(1,.86,.66),shape=False)
        B.set((.84,.82,.78),.8); B.box(-hw+.03,8.0,.9,.03,2.9,2.05); sign(-hw+.055,8.0,1.92,2.8,1.95,'nextplan','poster',-90); B.box(hw-.03,8.0,.9,.03,2.9,2.05); sign(hw-.055,8.0,1.92,2.8,1.95,'growing','poster',90); slot(-2.35,1.75,0,2.6,.8,1.6,160,'roadclosed','floor'); c.__exit__(None)
def cineseat(x,y,v=0):
    """one folding cinema seat, looking at the screen (+y): a round-shouldered cushion in a walnut shell, with a brass number plate"""
    r=(.55,.055,.045) if v else (.48,.048,.040); half=[(.225,0),(.238,.30),(.238,.80),(.222,.90),(.180,.965),(.095,1.0)]; O=half+[(-a,t) for a,t in half[::-1]]
    f=lambda a,t,k=1.:(a*k,-.205-.075*t-.030*math.sin(math.pi*min(1,t*1.15)),.42+.63*t); g=lambda a,t,k=1.:(a*k,-.285-.085*t,.30+.77*t)
    with B.at(x,y,0,0):
        dk(.50); B.box(0,.02,.335,.45,.40,.04,.006); B.set(r,.85);
        with B.at(0,.04,0,90): B.prism([(-.23,.372),(.180,.366),(.216,.378),(.236,.404),(.238,.434),(.222,.462),(.185,.480),(.10,.486),(-.23,.476)],-.232,.232,.012,True)
        T=[0,.30,.55,.80,.90,.965,1.0]; W=lambda t:next(a+(b-a)*(t-t0)/(t1-t0) for (a,t0),(b,t1) in zip(half,half[1:]) if t0<=t<=t1)
        for t0,t1 in zip(T,T[1:]): a,b=W(t0),W(t1); B.poly([f(-a,t0),f(a,t0),f(b,t1),f(-b,t1)],toward=(0,9,.7)); a2,b2=a+.012,b+.012; dk(.62); B.poly([g(a2,t0),g(-a2,t0),g(-b2,t1),g(b2,t1)],toward=(0,-9,.7)); B.set(r,.85)
        n=len(O); dk(.62)
        for i in range(n-1): (a,t),(b,q)=O[i],O[i+1]; e=(a+b)/2; k=1.045; B.poly([f(a,t),f(b,q),g(b,q,k),g(a,t,k)],toward=(e*40,-.3,.7+(t+q)*9 if abs(e)<.2 else .7))
        brass(.35); B.box(0,-.372,.945,.07,.012,.035,.004); dk(.50); [(B.box(s*.29,.0,0,.050,.40,.56,.016),B.box(s*.29,.01,.555,.070,.46,.045,.018)) for s in(-1,1)]; seat(0,.02,.47,0); solid(0,-.05,.62,.5,0,.9)
