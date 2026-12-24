# The Christmas things from The Tree
from f_mats import *
def train(id):
    """the workshop toy train: same colours and shapes as in the game (green cab, red boiler, black funnel, yellow wheels), now turned, sanded and painted, with a wagon of the workshop's blocks"""
    RED=painted_wood('t_red',(.50,.035,.028)); GRN=painted_wood('t_green',(.035,.21,.075)); YEL=painted_wood('t_yellow',(.86,.52,.07),wear=.35); BLU=painted_wood('t_blue',(.04,.13,.42)); TEA=painted_wood('t_teal',(.05,.32,.31)); BLK=painted_wood('t_black',(.022,.022,.024),rough=.3); OAK=wood('t_oak',(1,.86,.66),2.6,.5,rot=(0,0,90)); BRS=metal('t_brass',(.80,.56,.22),.25); CRM=painted_wood('t_cream',(.78,.68,.50)); o=[]
    def wheel(x,y,r,w=.016):
        s=1 if x>0 else -1; prof=[(0,-w/2),(r*.95,-w/2),(r,-w*.32),(r,w*.32),(r*.93,w/2),(r*.80,w/2),(r*.76,w*.30),(r*.34,w*.30),(r*.32,w*.5),(0,w*.5)]; prof=prof if s>0 else [(a,-b) for a,b in prof]
        o.append(O(YEL,lambda k:k.lathe(prof,x,y,r,28,'x'))); cap=[(0,0),(r*.27,0),(r*.27,w*.42),(r*.20,w*.62),(0,w*.68)]; o.append(O(RED,lambda k:k.lathe([(a,b*s) for a,b in cap],x+s*w*.45,y,r,16,'x')))
    def axle(y,r,w): o.append(O(OAK,lambda k:k.cyl((-w,y,r),(w,y,r),.0055,seg=10)))
    # engine. forward is -Y
    o.append(O(OAK,lambda k:k.box(0,0,.030,.092,.300,.020),.004,3))
    for y,r in ((-.105,.026),(-.030,.026),(.080,.034)):
        axle(y,r,.058)
        for s in (1,-1): wheel(s*.058,y,r)
    rod=lambda s:O(CRM,lambda k:k.beam((s*.0745,-.110,.026+.010),(s*.0745,-.022,.026+.010),.004,.009)); o+=[bevel(rod(1),.0012),bevel(rod(-1),.0012)]
    o.append(O(RED,lambda k:k.lathe([(0,-.142),(.030,-.142),(.036,-.139),(.0375,-.134),(.0375,.040),(0,.040)],0,0,.094,32,'y')))
    o.append(O(BLK,lambda k:(k.lathe([(.0378,-.1385),(.0402,-.137),(.0402,-.118),(.0378,-.1165)],0,0,.094,32,'y'))))
    for y in (-.070,-.012): o.append(O(BRS,lambda k:k.lathe([(.0376,y-.003),(.0386,y-.0025),(.0386,y+.0025),(.0376,y+.003)],0,0,.094,32,'y')))
    o.append(O(YEL,lambda k:k.lathe([(0,-.1475),(.012,-.147),(.0145,-.1445),(.0145,-.140)],0,0,.094,20,'y')))
    o.append(O(BLK,lambda k:k.box(0,-.04,.05,.050,.150,.016),.003))
    o.append(O(BLK,lambda k:k.lathe([(.013,.126),(.0125,.160),(.014,.166),(.022,.190),(.0245,.193),(.0245,.200),(.021,.202),(.0175,.198),(.010,.170),(0,.168)],0,-.105,0,24)))
    o.append(O(BRS,lambda k:k.lathe([(.017,.126),(.0172,.134),(.0165,.144),(.012,.152),(.006,.156),(.005,.161),(.003,.164),(0,.1645)],0,-.045,0,24)))
    o.append(O(CRM,lambda k:k.lathe([(.007,.128),(.007,.146),(.0095,.148),(.0095,.153),(.004,.157),(0,.158)],0,0,0,16)))
    # cab: low walls, posts, open windows
    def cab(k):
        for s in (1,-1): k.box(s*.045,.085,.050,.010,.098,.056); k.box(s*.045,.0405,.050,.010,.009,.118); k.box(s*.045,.1295,.050,.010,.009,.118); k.box(s*.045,.085,.156,.010,.098,.012)
        k.box(0,.0405,.050,.082,.009,.070); k.box(0,.1295,.050,.082,.009,.056); k.box(0,.0405,.156,.082,.009,.012); k.box(0,.1295,.156,.082,.009,.012); k.box(0,.0405,.115,.012,.009,.045)
    o.append(O(GRN,cab,.0022,2)); o.append(O(OAK,lambda k:k.box(0,.085,.05,.078,.080,.006)))
    arc=[(-.062,.166),(-.060,.173)]+[(.060*math.sin(a),.1735+.013*math.cos(a)) for a in [math.radians(q) for q in range(-80,81,20)]]+[(.060,.173),(.062,.166)]
    o.append(O(RED,lambda k:k.prism(arc,.022,.150),.002,2,ang=50))
    for s in (1,-1): o.append(O(CRM,lambda k:k.lathe([(0,0),(.019,0),(.019,.0022*s),(.016,.003*s),(0,.003*s)],s*.050,.085,.078,24,'x'))); o.append(O(RED,lambda k:k.prism([(.0+.013*math.sin(q*math.tau/10)*(1 if q%2==0 else .42),.0+.013*math.cos(q*math.tau/10)*(1 if q%2==0 else .42)) for q in range(10)],-.0010,.0010),0,smooth=30)); move(o[-1],T_(s*.0535,.085,.078)@Rz(90))
    cow=[(-.050,.026),(.050,.026),(.050,.036),(-.050,.036)]
    o.append(O(RED,lambda k:[k.poly(p,away=(0,-.155,.034)) for p in (lambda A,B:[A[::-1],B,*[[A[i],A[(i+1)%4],B[(i+1)%4],B[i]] for i in range(4)]])([(-.044,-.150,.030),(.044,-.150,.030),(.044,-.150,.050),(-.044,-.150,.050)],[(-.040,-.186,.012),(.040,-.186,.012),(.022,-.166,.042),(-.022,-.166,.042)])],.002,2))
    # hook and wagon
    o.append(tube(BRS,[(0,.150,.040),(0,.166,.040),(0,.176,.046),(0,.186,.040),(0,.180,.033)],.0024,8,3)); W=.285
    o.append(tube(BRS,[(0,W-.100,.040),(.008,W-.104,.040),(.010,W-.112,.040),(0,W-.118,.040),(-.010,W-.112,.040),(-.008,W-.104,.040)],.0022,8,3,closed=True))
    o.append(O(OAK,lambda k:k.box(0,W,.030,.092,.200,.018),.004,3))
    for y in (W-.062,W+.062):
        axle(y,.026,.058)
        for s in (1,-1): wheel(s*.058,y,.026)
    def sides(k):
        for s in (1,-1): k.box(s*.043,W,.048,.007,.188,.036)
        for s in (1,-1): k.box(0,W+s*.0905,.048,.079,.007,.036)
    o.append(O(BLU,sides,.002,2))
    r=random.Random(4); B=[RED,YEL,GRN,TEA,CRM,BLU]; i=0
    for x,y,z,t in ((-.019,-.062,.0485,4),(.020,-.060,.0485,-7),(-.019,-.018,.0485,-3),(.020,-.020,.0485,6),(-.018,.026,.0485,8),(.020,.024,.0485,-4),(0,.066,.0485,14),(-.004,-.040,.0855,24),(.004,.010,.0855,-12)):
        o.append(O(B[i%6],lambda k:k.box(0,0,0,.036,.036,.036),.003,2)); move(o[-1],T_(x,W+y,z)@Rz(t)); i+=1
    finish(id,o,size=1024,shelf=512,tris_max=8000,view=(-1.35,-1.0,.62),ao_dist=.022,ao=.5)
def bear(id):
    """the workshop bear: same sitting pose, honey fur, red ribbon"""
    def furry(name,col,scale=3.6):
        s=M_(name); t=s.pic(KT+'curly_teddy_natural.webp',scale); g=s.n('RGBToBW',{0:t}).outputs[0]; n=s.noise(520,4); seam=s.ramp(s.math('ABSOLUTE',s.n('SeparateXYZ',{0:s.n('TexCoord').outputs['Object']}).outputs[0]),.0008,.0024,.55,1)
        c=s.mix(1,s.mix(1,col,s.ramp(g,.45,.78,.42,1.28),'MULTIPLY'),s.math('MULTIPLY',seam,s.ramp(n,.3,.7,.8,1.15)),'MULTIPLY'); return s.put(c,.95,0,bump=s.math('ADD',s.math('MULTIPLY',g,1.0),s.math('MULTIPLY',n,.35)),h=.006)
    F=furry('b_fur',(.44,.235,.085)); L=furry('b_light',(.74,.55,.33),5); PAD=velvet('b_pad',(.62,.42,.24)); EYE=plain('b_eye',(.012,.007,.005),.07); NOSE=M_('b_nose'); NOSE=NOSE.put((.018,.012,.010),.55,0,bump=NOSE.noise(500,3,NOSE.pos((.12,1,1))),h=.001); R=M_('b_ribbon'); R=R.put(R.mix(1,(.52,.012,.018),R.ramp(R.noise(700,2,R.pos((.05,1,1))),.3,.7,.8,1.15),'MULTIPLY'),.36,0); BR=metal('b_brass',(.8,.56,.22),.25); o=[]
    B=lambda m,c,r,rot=(0,0,0),s=28,g=18:o.append(ball(m,c,r,s,g,rot))
    B(F,(0,.005,.112),(.083,.072,.108)); B(F,(0,-.030,.095),(.062,.050,.072))                 # body and tummy
    B(F,(0,-.008,.272),(.077,.069,.070),s=32,g=20)
    for s in (1,-1):
        B(F,(s*.056,.004,.332),(.0275,.0145,.0275),(0,s*14,0),18,12); B(PAD,(s*.0565,-.0065,.332),(.0185,.0075,.0185),(0,s*14,0),14,8)
        o.append(tube(F,[(s*.062,-.004,.196),(s*.092,-.022,.158),(s*.100,-.058,.118),(s*.084,-.092,.100)],[.026,.031,.030,.026],16,3)); B(F,(s*.080,-.098,.099),(.0265,.0265,.0265),s=16,g=10); B(PAD,(s*.071,-.112,.092),(.0165,.013,.0175),(20,0,s*30),14,8)
        o.append(tube(F,[(s*.044,-.018,.046),(s*.070,-.072,.042),(s*.084,-.128,.040)],[.040,.040,.033],16,3)); B(F,(s*.086,-.142,.049),(.034,.026,.047),(0,0,s*10),20,14); B(PAD,(s*.0885,-.1595,.050),(.0245,.0115,.0345),(0,0,s*10),18,10)
        B(EYE,(s*.0285,-.0725,.2865),.0088,s=14,g=10)
    B(L,(0,-.066,.258),(.036,.031,.0275),s=22,g=14); B(NOSE,(0,-.0955,.2685),(.0125,.0062,.0088),s=14,g=10)
    for s in (1,-1): o.append(tube(NOSE,[(0,-.0975,.262),(0,-.0975,.2535),(s*.0085,-.0945,.2465),(s*.0165,-.0885,.2485)],.0012,6,4))
    B(F,(0,.078,.055),(.021,.021,.021),s=14,g=8)
    # ribbon round the neck and a bow
    o.append(tube(R,[(.052*math.cos(a),-.008+.049*math.sin(a),.2115-.006*math.sin(a)) for a in [i/14*math.tau for i in range(14)]],.0085,8,2,closed=True,flat=.55)); o+=bow(R,(0,-.071,.205),.043,0,.026,tilt=78,th=.0010)
    B(BR,(0,-.079,.197),(.0065,.0065,.0065),s=12,g=8)
    finish(id,o,size=1024,shelf=512,normal=True,tris_max=5200,view=(-.55,-1.5,.38),ao_dist=.07,ao=.55)
run({'tree-toy-train':train,'tree-toy-bear':bear})
