# Rainy Main Street: the street furniture, two wet cars and the movie house, after the museum's own street files, finished so they can be seen up close
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from i_common import *; from i_common import _py
FT='C:/Windows/Fonts/'
def mats():
    M('iron',.5,.35,var=.12,vs=40); M('ironb',.42,.25,var=.10,vs=30); M('neon',.3,emit=1.1); M('lit',.4,emit=.95); M('glassd',.05); M('coat',.10,var=.03,vs=8); M('chromex',.12,1); M('tyre',.85,var=.08,vs=60); M('terra',.5,var=.10,vs=5); M('brassy',.26,1,var=.05,vs=20); M('woody',.45,var=.25,vs=7,stretch=(8,8,1)); M('bronze',.35,.9,var=.12,vs=30); M('brick',.85,var=.18,vs=9); M('cement',.9,var=.08,vs=12)
def neon(k,txt,font,size,at,col,r=.009,rz=0,step=.35,glass='neon',spacing=1,seg=5):
    """glass tubes along the outline of the letters. at = middle of the word"""
    c=bpy.data.curves.new('t','FONT'); c.body=txt; c.font=bpy.data.fonts.load(FT+font,check_existing=True); c.size=size; c.align_x='CENTER'; c.align_y='CENTER'; c.space_character=spacing; o=bpy.data.objects.new('t',c); bpy.context.scene.collection.objects.link(o); act(o); bpy.ops.object.convert(target='CURVE'); o=bpy.context.view_layer.objects.active
    from mathutils.geometry import interpolate_bezier as ib
    L=[]
    for s in o.data.splines:
        P=s.bezier_points; n=len(P); pts=[]
        for i in range(n): a,b=P[i],P[(i+1)%n]; d=(a.co-b.co).length; q=ib(a.co,a.handle_right,b.handle_left,b.co,max(2,min(6,int(d/(size*step*.3))+2))); pts+=q[:-1]
        out=[]
        for p in pts:
            if not out or (p-out[-1]).length>r*1.6: out.append(p)
        if len(out)>3: L.append(out)
    X=[p.x for l in L for p in l]; Y=[p.y for l in L for p in l]; cx,cy=(min(X)+max(X))/2,(min(Y)+max(Y))/2; k.stack.append(Matrix.Translation(at)@Matrix.Rotation(rz,4,'Z')); k.m(glass,col)
    for l in L: k.pipe([(p.x-cx,0,p.y-cy) for p in l],r,seg,closed=True)
    k.stack.pop(); rm(o); return max(X)-min(X),max(Y)-min(Y)
# ---------------------------------------------------------------- meter and lamps
@thing('museum-parking-meter',(-.5,-1.5,.35),1.05,size=1024,shelf=384,ao_dist=.06)
def a():
    mats(); k=S('b'); G='#4d5450'; k.m('ironb',G); k.turn([(0,0),(.115,0),(.118,.012),(.10,.030),(.062,.055),(.048,.085),(.040,.12),(.036,.16)],seg=24); k.m('iron','#3a3f3d'); [k.turn([(0,0),(.012,0),(.012,.010),(0,.014)],(.088*math.cos(a_),.088*math.sin(a_),.030),seg=6) for a_ in (.78,2.36,3.93,5.5)]
    k.m('iron','#6a706c'); k.cyl((0,0,.12),(0,0,1.02),.030,.030,18); k.m('ironb',G); k.turn([(.031,0),(.046,.010),(.050,.040),(.046,.075),(.034,.09)],(0,0,.97),seg=20)
    # the head: a rounded iron case with a domed window
    pr=[(-.082,1.05),(.082,1.05),(.098,1.10),(.100,1.24),(.088,1.30)]; arc=[(.088*math.cos(t),1.30+.105*math.sin(t)) for t in [math.pi*i/10 for i in range(11)]]; ring=pr[:-1]+arc+[(-.100,1.24),(-.098,1.10)]
    rows=[[(x*s,y,1.20+(z-1.20)*s) for x,z in ring] for y,s in ((-.062,.90),(-.055,.97),(-.040,1),(.040,1),(.055,.97),(.062,.90))]; k.grid(rows,cv=True); k.g+=1; k.face(rows[0]); k.face(rows[-1][::-1])
    f=text([('EXPIRED',.17,.36,'#ffffff')],400,330,'meter.png',bg='#efe7d2',extra="""
import math
d.rectangle([0,0,w,h*.52],fill=(196,34,28)); d.rectangle([0,h*.52,w,h],fill=(240,232,212))
F=lambda s:ImageFont.truetype('C:/Windows/Fonts/arialbd.ttf',s)
for i in range(13): x=30+i*(w-60)/12; d.line([(x,h*.58),(x,h*(.70 if i%3==0 else .65))],fill=(30,30,30),width=4)
for i,t in enumerate(('0','15','30','45','60')): d.text((30+i*(w-60)/4,h*.77),t,font=F(30),fill=(30,30,30),anchor='mm')
d.text((w/2,h*.91),'MINUTES',font=F(30),fill=(30,30,30),anchor='mm'); d.polygon([(30,h*.50),(18,h*.60),(42,h*.60)],fill=(30,30,30))
"""); M('dial',.15,img=f); 
    for s in (-1,1):   # both sides of the street can read it
        k.stack.append(Matrix.Rotation(0 if s<0 else math.pi,4,'Z')); y=-.0632; k.m('chromex','#b9bdbb'); W=[(-.068,1.262),(.068,1.262)]+[(.068*math.cos(t),1.300+.068*math.sin(t)) for t in [math.pi*i/10 for i in range(11)]]; k.pipe([(x,y+.002,z) for x,z in W],.0055,6,closed=True); k.m('dial'); k.g+=1; k.face([(x,y,z) for x,z in W],[((x+.068)/.136,(z-1.262)/.106) for x,z in W])
        k.m('chromex','#c9ccc9'); k.rbox((.030,y,1.195),(.046,.012,.060),.004,2); k.m('iron','#0f1110'); k.box(.030,y-.0065,1.180,.004,.002,.030); k.m('chromex','#c9ccc9'); k.turn([(0,0),(.022,0),(.022,.010),(.012,.014),(.012,.026),(0,.028)],(-.036,y+.002,1.195),axis=(0,-1,0),seg=18); k.rbox((-.036,y-.026,1.195),(.050,.010,.012),.004,1)
        f2=text([('10c  ONE HOUR',.30,.28,None),('8 AM TO 6 PM',.24,.68,None)],300,120,'meterb.png',bg='#c9a24a',fg='#1c1a14'); M('mplate',.35,.5,img=f2); k.m('mplate'); k.face([(-.055,y-.0002,1.085),(.055,y-.0002,1.085),(.055,y-.0002,1.129),(-.055,y-.0002,1.129)],[(0,0),(1,0),(1,1),(0,1)]); k.stack.pop()
    k.m('chromex','#b9bdbb'); k.turn([(0,0),(.014,0),(.014,.006),(0,.008)],(.099,0,1.17),axis=(1,0,0),seg=14); return [k.build(sharp=42)]
@thing('museum-acorn-lamp',(-.4,-1.5,.2),1.03,size=1024,shelf=512,ao_dist=.25)
def a():
    mats(); k=S('b'); C='#1c3227'; k.m('ironb',C); k.turn([(0,0),(.27,0),(.275,.03),(.25,.07),(.25,.12),(.235,.15),(.21,.20),(.205,.55),(.215,.58),(.215,.63),(.185,.67),(.14,.72),(.115,.80),(.105,.86),(.115,.89),(.105,.92),(.088,.95)],seg=28)
    k.m('ironb','#25402f'); [k.rbox((.232*math.cos(a_),.232*math.sin(a_),.37),(.05,.05,.30),.02,1,Matrix.Rotation(a_,4,'Z')) for a_ in [i/8*T for i in range(8)]]
    n=16; k.m('ironb',C); k.grid([[((r*(1-.07*(j%2)))*math.cos(j/n*T),(r*(1-.07*(j%2)))*math.sin(j/n*T),z) for j in range(n)] for r,z in ((.088,.94),(.080,2.0),(.066,3.55))],cv=True)
    k.turn([(.066,3.50),(.085,3.52),(.092,3.56),(.080,3.61),(.075,3.70),(.10,3.76),(.135,3.80),(.15,3.86),(.16,3.92),(.19,3.96),(.195,4.00),(.17,4.03),(0,4.03)],seg=24); k.m('brassy','#8f7a45'); k.turn([(.093,1.02),(.10,1.03),(.10,1.06),(.093,1.07)],seg=24,close=True)
    k.m('lit','#ffdfa0'); k.turn([(.155,4.02),(.215,4.12),(.262,4.25),(.272,4.38),(.255,4.50),(.20,4.63)],seg=24,sub=2); k.m('ironb',C); k.turn([(.21,4.60),(.225,4.615),(.215,4.64),(.16,4.72),(.09,4.79),(.05,4.81),(.045,4.84),(.030,4.85),(.028,4.88),(.036,4.90),(.022,4.94),(0,4.98)],seg=22)
    k.pipe([(-.36,0,3.40),(.36,0,3.40)],.018,8); [k.ball((s*.37,0,3.40),.032,10,7) for s in (-1,1)]; return [k.build(sharp=40)]
@thing('museum-globe-lamp',(-.4,-1.5,.2),1.03,size=1024,shelf=512,ao_dist=.25)
def a():
    mats(); k=S('b'); C='#23262a'; k.m('ironb',C); k.turn([(0,0),(.30,0),(.30,.05),(.27,.08),(.26,.16),(.22,.22),(.19,.28),(.18,.60),(.20,.64),(.20,.68),(.15,.74),(.12,.82),(.11,1.05),(.125,1.08),(.125,1.12),(.10,1.16),(.085,1.22)],seg=8); k.turn([(.085,1.20),(.075,2.4),(.060,4.70)],seg=16)
    k.m('bronze','#a07a48'); [k.turn([(r,z),(r+.02,z+.015),(r+.02,z+.05),(r,z+.065)],seg=20) for r,z in ((.080,1.20),(.070,2.55),(.060,4.55))]; k.turn([(.06,4.68),(.11,4.72),(.16,4.78),(.17,4.83),(.14,4.86),(0,4.86)],seg=20)
    k.m('lit','#ffe3b0'); k.ball((0,0,5.16),(.225,.225,.31),20,14); k.m('ironb',C)
    for i in range(4): a_=i/4*T+T/8; k.pipe([(r*math.cos(a_),r*math.sin(a_),z) for r,z in ((.15,4.84),(.225,4.96),(.262,5.16),(.225,5.36),(.08,5.50))],.012,6,sub=3)
    k.pipe([(.265*math.cos(i/24*T),.265*math.sin(i/24*T),5.16) for i in range(24)],.011,6,closed=True); k.m('bronze','#a07a48'); k.turn([(.10,5.47),(.12,5.49),(.09,5.54),(.05,5.57),(.03,5.62),(.045,5.66),(.025,5.72),(0,5.80)],seg=18)
    # the little arm for a flower basket or a flag, and the leaves on the pole
    k.m('ironb',C); [k.pipe([(0,0,3.75),(s*.22,0,3.80),(s*.42,0,3.95),(s*.50,0,4.12),(s*.42,0,4.22),(s*.34,0,4.14)],.014,6,sub=3) for s in (-1,1)]; k.turn([(.066,3.70),(.085,3.72),(.085,3.80),(.066,3.82)],seg=16); return [k.build(sharp=40)]
# ---------------------------------------------------------------- neon
@thing('museum-neon-signs',(-.35,-1.5,.2),1.05,size=2048,shelf=512,normal=False,tris_max=5000,ao_dist=.12)
def a():
    """a shop window with four signs in it"""
    mats(); k=S('b'); W,H=2.5,2.0; k.m('woody','#3a2418'); z0=.12
    for s in (-1,1): k.rbox((s*(W/2-.05),0,z0+H/2),(.10,.12,H),.012,2); k.rbox((s*(W/2-.05),0,.06),(.16,.46,.12),.02,2)
    k.rbox((0,0,z0+.05),(W-.18,.12,.10),.012,2); k.rbox((0,0,z0+H-.05),(W+.06,.15,.12),.012,2); k.rbox((0,0,z0+.80),(W-.18,.075,.045),.008,1); k.rbox((-.10,0,z0+.44),(.045,.075,.68),.008,1); k.m('glassd','#141b22'); k.box(0,.03,z0+.08,W-.16,.012,H-.16)
    y=-.030; w,h=neon(k,"Rosie's",'BRUSHSCI.TTF',.92,(0,y,z0+1.42),'#ff2f6a',.0125); k.m('neon','#ffc55a'); k.pipe([(-.86,y,z0+1.02),(-.3,y,z0+.965),(.25,y,z0+.975),(.92,y,z0+1.05)],.0115,6,sub=5)
    neon(k,'OPEN','arialbd.ttf',.30,(-.66,y,z0+.44),'#35c7ff',.0105); k.m('neon','#ff4a38'); k.pipe([(-.66+.46*math.copysign(abs(math.cos(t))**.55,math.cos(t)),y,z0+.44+.245*math.copysign(abs(math.sin(t))**.55,math.sin(t))) for t in [i/28*T for i in range(28)]],.0115,6,closed=True)
    neon(k,'PIZZA','impact.ttf',.27,(.68,y,z0+.27),'#3cff7a',.0095,spacing=1.1)
    # a coffee cup with steam, a slice
    k.m('neon','#ffa02a'); k.pipe([(.20,y,z0+.68),(.225,y,z0+.55),(.29,y,z0+.50),(.40,y,z0+.50),(.465,y,z0+.55),(.49,y,z0+.68)],.0095,6,sub=3); k.pipe([(.17,y,z0+.68),(.52,y,z0+.68)],.0095,6); k.pipe([(.475,y,z0+.65),(.555,y,z0+.64),(.56,y,z0+.57),(.455,y,z0+.545)],.0085,6,sub=4); k.m('neon','#dfeaf2'); 
    k.m('neon','#ffd23c'); k.pipe([(.78,y,z0+.66),(1.02,y,z0+.70),(.98,y,z0+.48)],.0095,6,closed=True); k.m('neon','#ff4a38'); [k.pipe([(x+.022*math.cos(t),y,z+.022*math.sin(t)) for t in [i/8*T for i in range(8)]],.0075,5,closed=True) for x,z in ((.88,z0+.645),(.955,z0+.64),(.955,z0+.57))]
    # wires, holders, the black boxes that feed them
    k.m('glassd','#1b1d20'); 
    for x,z in ((-.95,z0+1.80),(.95,z0+1.80),(-.40,z0+1.80),(.40,z0+1.80)): k.cyl((x,-.02,z),(x,-.02,z+.10),.003,.003,4)
    [k.rbox((x,-.035,z0+.115),(.20,.06,.055),.008,1) for x in (-.66,.68)]; k.pipe([(-.66,-.03,z0+.14),(-.63,-.028,z0+.17),(-.66,-.028,z0+.20)],.004,4); [k.cyl((x,y,z),(x,.03,z),.006,.006,5) for x,z in ((-1.10,z0+.44),(-.22,z0+.44),(.42,z0+.40),(.95,z0+.40),(-.80,z0+1.45),(.80,z0+1.45),(-.86,z0+1.02),(.92,z0+1.05),(.33,z0+.68))]
    k.m('brassy','#b08a48'); [k.turn([(0,0),(.012,0),(.012,.006),(0,.008)],(s*(W/2-.05),-.06,z),axis=(0,-1,0),seg=10) for s in (-1,1) for z in (z0+.15,z0+H-.16)]; return [k.build(sharp=50)]
# ---------------------------------------------------------------- the Roxy
def pic(name,img,rough=.4,emit=0): M(name,rough,img=img,emit=emit); return name
@thing('museum-roxy-theater',(-.55,-1.5,.35),1.05,size=2048,shelf=768,normal=False,tris_max=9000,ao_dist=.10)
def a():
    mats(); k=S('b'); CR,TE,DK,GO='#d9cbb0','#6f8f8a','#5a1a20','#d8a84a'; X=lambda x:x-6.5; Y=lambda z:-z
    k.m('cement','#8b8a86'); k.box(0,-.6,-.30,14.2,9.6,.30,.03); k.m('cement','#77766f'); k.box(0,-3.9,-.02,14.0,2.8,.04)
    # building: brick sides, terracotta front with steps
    k.m('brick','#7a4a3a'); k.box(0,2.1,0,12.9,3.9,9.6); k.m('cement','#4a4744'); k.box(0,2.1,9.6,12.5,3.5,.05); k.m('terra',CR); k.box(0,.10,4.3,13,.40,5.9); k.box(0,.05,10.2,8.0,.5,.95,.02); k.box(0,.0,11.15,4.6,.6,.85,.02); k.box(0,-.02,12.0,2.2,.6,.55,.02)
    k.m('terra',TE); [k.box(0,.0+o,z,w,.66,.12) for w,z,o in ((13.1,10.12,.10),(8.1,11.06,.05),(4.7,11.90,.0),(2.3,12.46,-.02))]
    for i in range(9):   # flutes
        for s in (-1,1): x=s*(2.35+i*.12); k.m('terra',mix(hx(CR),(1,1,1),.12)); k.box(x,-.16,4.9,.07,.12,5.1-.0*i)
    for s in (-1,1):
        k.m('terra',DK); k.box(s*5.0,-.115,5.2,1.9,.05,4.2); k.m('terra',CR); [k.box(s*5.0,-.17,5.2+j*.7,1.7,.08,.09) for j in range(7)]; k.m('lit','#f2b56a'); k.box(s*5.0,-.15,6.25,1.1,.05,2.0); k.m('terra',CR); [k.box(s*5.0+dx,-.20,6.2,.07,.07,2.1) for dx in (-.55,0,.55)]; [k.box(s*5.0,-.20,z,1.2,.07,.07) for z in (6.2,6.9,7.6,8.25)]
    k.m('terra',DK); k.box(0,-.10,0,13,.05,3.3); k.m('terra',TE); k.box(0,-.13,0,13,.07,.55)
    # doors, booth, posters
    for x in (3.75,4.85,8.15,9.25):
        x=X(x); k.m('brassy',GO); k.box(x,-.22,0,1.02,.12,2.65); k.m('lit','#e9a552'); [k.box(x+s*.245,-.292,.30,.40,.012,2.15) for s in (-1,1)]; k.m('brassy',GO); [k.cyl((x+s*.05,-.33,1.0),(x+s*.05,-.33,1.55),.025,.025,6) for s in (-1,1)]; k.box(x,-.285,.02,.90,.02,.20)
    k.m('terra',DK); k.turn([(0,0),(.74,0),(.74,1.05),(.80,1.08),(.80,1.16),(0,1.16)],(0,-1.15,.02),seg=8); k.m('lit','#ffd79a'); k.turn([(.62,1.16),(.62,2.35)],(0,-1.15,.02),seg=8); k.m('brassy',GO); [k.cyl((.66*math.cos(a_),-1.15+.66*math.sin(a_),1.16),(.66*math.cos(a_),-1.15+.66*math.sin(a_),2.40),.030,.030,6) for a_ in [i/8*T for i in range(8)]]; k.turn([(.80,2.38),(.86,2.42),(.86,2.56),(.5,2.72),(0,2.78)],(0,-1.15,.02),seg=8); k.m('terra',DK); k.turn([(.665,.0),(.665,.30)],(0,-1.15,1.18),seg=8)
    pic('tick',text([('TICKETS',.72,.5,None)],300,70,'tick.png',bg='#5a1a20',fg='#ffe2a0'),.4,.6); k.m('tick'); k.face([(-.27,-1.99,2.46),(.27,-1.99,2.46),(.27,-1.99,2.58),(-.27,-1.99,2.58)],[(0,0),(1,0),(1,1),(0,1)])
    PO=["""
for y in range(h): t=y/h; d.line([(0,y),(w,y)],fill=(int(20+30*t),int(34+60*t),int(62+70*t)))
import random as R; R.seed(1); [d.line([(x:=R.randint(0,w),y:=R.randint(0,h)),(x-8,y+34)],fill=(120,160,190),width=2) for _ in range(90)]
d.polygon([(w*.2,h*.42),(w*.5,h*.22),(w*.8,h*.42)],fill=(200,50,40)); d.line([(w*.5,h*.42),(w*.5,h*.72)],fill=(30,20,20),width=8); d.ellipse([w*.42,h*.46,w*.58,h*.56],fill=(236,196,150)); d.polygon([(w*.36,h*.84),(w*.44,h*.56),(w*.56,h*.56),(w*.64,h*.84)],fill=(232,190,70))
""","""
for y in range(h): t=y/h; d.line([(0,y),(w,y)],fill=(int(120+110*t),int(40+90*t),int(40+30*t)))
d.ellipse([w*.24,h*.24,w*.76,h*.62],fill=(250,214,120)); d.polygon([(0,h*.74),(w*.3,h*.46),(w*.55,h*.7),(w*.78,h*.5),(w,h*.72),(w,h),(0,h)],fill=(54,24,40)); d.rectangle([w*.44,h*.60,w*.56,h*.80],fill=(20,12,20))
""","""
d.rectangle([0,0,w,h],fill=(24,60,58)); [d.pieslice([w*.5-600,h*.5-600,w*.5+600,h*.5+600],i*20,i*20+10,fill=(38,92,84)) for i in range(18)]; d.ellipse([w*.26,h*.28,w*.74,h*.66],fill=(236,226,196)); d.ellipse([w*.34,h*.36,w*.66,h*.6],fill=(24,60,58)); d.rectangle([w*.47,h*.22,w*.53,h*.72],fill=(210,70,50))
""","""
for y in range(h): t=y/h; d.line([(0,y),(w,y)],fill=(int(18+20*t),int(18+14*t),int(44+50*t)))
import random as R; R.seed(5); [d.ellipse([x:=R.randint(0,w),y:=R.randint(0,int(h*.6)),x+4,y+4],fill=(240,236,210)) for _ in range(70)]; d.ellipse([w*.58,h*.12,w*.86,h*.31],fill=(244,232,190)); d.polygon([(w*.12,h*.84),(w*.12,h*.55),(w*.3,h*.42),(w*.48,h*.55),(w*.48,h*.84)],fill=(10,10,24)); d.rectangle([w*.24,h*.6,w*.36,h*.72],fill=(255,200,90))
"""]
    for i,(x,t) in enumerate(((1.05,'RAIN CHECK'),(2.35,'THE LONG ROAD HOME'),(10.65,'CLOCKWORK'),(11.95,'STARS OVER MAIN'))):
        n='po%d'%i; pic(n,text([(t,.09,.10,'#fff0cc'),('COMING SOON' if i else 'TONIGHT 7 & 9',.055,.93,'#fff0cc')],300,440,n+'.png',extra=PO[i],font='georgiab.ttf'),.3,.35); x=X(x); k.m('brassy',GO); k.box(x,-.17,.80,1.12,.10,1.75); k.m(n); y=-.2215; k.face([(x-.48,y,.88),(x+.48,y,.88),(x+.48,y,2.47),(x-.48,y,2.47)],[(0,0),(1,0),(1,1),(0,1)])
    # marquee: a wide canopy with letter boards on three sides
    PT=[(2.2,.05),(4.1,2.9),(8.9,2.9),(10.8,.05)]; Q=[(X(x),Y(z)) for x,z in PT]; k.m('terra',DK)
    def ringz(z,g): c=(0,-1.2); return [(c[0]+(x-c[0])*g,(y-c[1])*g+c[1] if y<-.3 else y,z) for x,y in Q]
    k.grid([ringz(z,g) for z,g in ((3.30,1.0),(3.36,1.03),(3.46,1.03),(3.50,1.0),(4.50,1.0),(4.54,1.03),(4.66,1.03),(4.72,.99))],cv=True,cap=(True,True))
    k.m('lit','#ffcf80'); 
    for i in range(4):
        for j in range(10): x=-2.9+j*5.8/9; y=-.45-i*.62; (k.turn([(0,0),(.055,-.01),(.055,-.05),(0,-.09)],(x,y,3.30),seg=6) if abs(x)<3.9+y*.62 else None)
    B=[('mqL',Q[0],Q[1],[('HOLIDAY',.34,.28,None),('CLASSICS',.34,.70,None)],640,200),('mqF',Q[1],Q[2],[('NOW SHOWING',.24,.20,'#b3261e'),('RAIN CHECK   7 & 9',.40,.64,None)],960,220),('mqR',Q[2],Q[3],[('ALL MONTH',.34,.28,None),('LONG',.34,.70,None)],640,200)]
    for n,p,q,L,w,h in B:
        pic(n,text(L,w,h,n+'.png',bg='#fff6df',fg='#16130f',font='impact.ttf',extra="[d.line([(0,h*q),(w,h*q)],fill=(214,204,180),width=3) for q in (.02,.46,.50,.98)]"),.4,.85); p,q=Vector((*p,0)),Vector((*q,0)); d=(q-p).normalized(); nn=Vector((d.y,-d.x,0)); a_,b_=p+d*.10+nn*.012,q-d*.10+nn*.012; k.m(n); k.face([(a_.x,a_.y,3.56),(b_.x,b_.y,3.56),(b_.x,b_.y,4.45),(a_.x,a_.y,4.45)],[(0,0),(1,0),(1,1),(0,1)])
    for z,c in ((3.41,'#ff3a3a'),(4.60,'#ff3a3a')): P_=ringz(z,1.045); k.m('neon',c); k.pipe(P_,.045,6)
    k.m('lit','#ffd98a'); P_=ringz(3.52,1.02)
    for a_,b_,n in ((0,1,9),(1,2,16),(2,3,9)): 
        for z in (3.53,4.47): [k.ball(tuple(Vector(P_[a_]).lerp(Vector(P_[b_]),(i+.5)/n)+Vector((0,-.03,z-3.52))),.045,5,4) for i in range(n)]
    # the tall sign
    k.m('terra',DK); y0,y1=-1.85,-.10; k.box(0,(y0+y1)/2,4.72,.46,y1-y0,6.4,.02); k.box(0,(y0+y1)/2-.05,11.1,.34,1.45,.30,.02); k.m('brassy',GO); [k.box(s*.235,(y0+y1)/2,z,.03,1.80,.08) for s in (-1,1) for z in (4.80,11.0)]
    for s in (-1,1):
        for i,ch in enumerate('ROXY'): neon(k,ch,'arialbd.ttf',1.62,(s*.275,(y0+y1)/2,10.15-i*1.50),'#ff3340',.045,rz=s*math.pi/2,step=.8,seg=5)
        k.m('neon','#ffc04a'); k.pipe([(s*.27,y0+.08,4.95),(s*.27,y0+.08,10.92),(s*.27,y1-.10,10.92),(s*.27,y1-.10,4.95)],.030,5,closed=True)
    k.m('lit','#ffd98a'); [k.ball((0,y0-.03,4.95+i*.30),.060,5,4) for i in range(21)]; [k.pipe([(s*(1.15+i*.28),-.27,5.2),(s*(1.15+i*.28),-.27,9.6-i*.55)],.030,5) for s in (-1,1) for i in range(3)] if k.m('neon','#35c7ff') else None
    o=k.build(sharp=40); move([o],sc=1/6); lo,hi=box(o); k=S('plinth'); k.m('woody','#3a2418'); w,d=hi[0]-lo[0]+.06,hi[1]-lo[1]+.06; cy=(lo[1]+hi[1])/2; k.rbox((0,cy,lo[2]-.028),(w,d,.06),.012,2); pic('pl',text([('THE ROXY, MAIN STREET',.44,.5,None)],600,70,'pl_rox.png',bg='#c9a050',fg='#2a1c0a',font='georgiab.ttf'),.38); k.m('pl'); y=cy-d/2-.0012; k.face([(-.20,y,lo[2]-.048),(.20,y,lo[2]-.048),(.20,y,lo[2]-.006),(-.20,y,lo[2]-.006)],[(0,0),(1,0),(1,1),(0,1)]); return [o,k.build()]
# ---------------------------------------------------------------- the cars. page x (front) -> our -y
def shell(k,prof,W,shr=((0,1),(.05,.985),(.14,.95)),mid=.62):
    """the side outline carried across the width, with rounded shoulders"""
    st=[]; hw=W/2
    for s in (-1,1):
        L=[(s*(hw-e),q) for e,q in ((0,.955),(.03,.985),(.09,1.0))]; st+=L if s<0 else L[::-1]
    n=len(prof); k.grid([[(x,-px*(1-(1-q)*.35),mid+(z-mid)*q) for px,z in prof] for x,q in st],cv=True,cap=(True,True))
def soften(P,it=2):
    for _ in range(it):
        Q=[]
        for i in range(len(P)): a,b=Vector(P[i]),Vector(P[(i+1)%len(P)]); L=(b-a).length; t=min(.25,.10/L); Q+=[tuple(a.lerp(b,t)),tuple(a.lerp(b,1-t))]
        P=Q
    return P
def wheel(r,w,at,name,hub):
    k=S(name); x,y,z=at; s=1 if x>0 else -1; ax=(s,0,0); k.m('tyre','#17181a'); k.turn([(r*.66,-w/2),(r*.90,-w/2),(r,-w*.36),(r,w*.36),(r*.90,w/2),(r*.66,w/2)],at,axis=ax,seg=26); k.m('tyre','#cfc8b8'); k.turn([(r*.70,w/2+.001),(r*.80,w/2+.002)],at,axis=ax,seg=26); k.m('chromex','#c2c6ca'); k.turn([(r*.67,w*.44),(r*.62,w*.50),(r*.56,w*.40),(r*.42,w*.36),(r*.34,w*.46),(r*.20,w*.56),(0,w*.60)],at,axis=ax,seg=24); k.m('coat',hub); k.turn([(r*.565,w*.405),(r*.425,w*.365)],at,axis=ax,seg=24); k.m('tyre','#101113'); k.turn([(0,-w*.3),(r*.67,-w*.3)],at,axis=ax,seg=18); return k.build(at=at,sharp=40)
def cabin(k,y0b,y0t,y1t,y1b,zb,zt,wb,wt,col,pill=True):
    """glass, then roof and posts in the car's colour. y0=front (minus), y1=back; b=bottom, t=top. The upper rings draw in all round, so the roof never sticks out past the glass"""
    R=lambda ya,yb,z,w:[(-w,ya,z),(w,ya,z),(w,yb,z),(-w,yb,z)]; k.m('glassd','#10161b'); k.grid([R(y0b,y1b,zb,wb),R(y0t,y1t,zt,wt)],cv=True,cap=(False,True)); k.m('coat',col); G=[]; c=(y0t+y1t)/2; hy=(y1t-y0t)/2
    for z,g in ((zt-.030,.018),(zt-.006,.034),(zt+.014,.024),(zt+.030,-.030),(zt+.041,-.13),(zt+.046,-.26)):       # a rounded oblong: tight corners, so the posts end under it
        w,h=wt+g,hy+.034+g; rr=.040+max(0,-g)*.7; G.append([(sx*(w-rr)+rr*math.cos(q0+j/5*T/4),c+sy*(h-rr)+rr*math.sin(q0+j/5*T/4),z) for sx,sy,q0 in ((1,1,0),(-1,1,T/4),(-1,-1,T/2),(1,-1,T*.75)) for j in range(6)])
    k.grid(G,cv=True,cap=(True,True))
    for s in (-1,1):
        for yb,yt in ((y0b,y0t),(y1b,y1t)): p_,q_=Vector((s*(wb+.002),yb,zb-.01)),Vector((s*(wt-.004),yt+(.012 if yt<c else -.012),zt)); k.beam(p_,p_.lerp(q_,.965),.050,.046)
        ym=y0b*.42+y1b*.58; k.m('coat',col); k.beam((s*(wb+.004),ym,zb-.01),(s*(wt+.004),ym+.02,zt),.06,.03) if pill else None; k.m('chromex','#c2c6ca'); k.pipe([(s*(wb+.012),y0b,zb+.012),(s*(wb+.012),y1b,zb+.012)],.010,5); k.m('coat',col)
def lamps(k,yf,z,xs,r): 
    for x in xs: k.m('chromex','#d0d3d6'); k.turn([(0,-.03),(r+.018,-.03),(r+.018,.02),(r,.028)],(x,yf,z),axis=(0,-1,0),seg=20); k.m('lit','#fff0c8'); k.turn([(r,.022),(r*.6,.036),(0,.042)],(x,yf,z),axis=(0,-1,0),seg=20)
def plate(k,y,z,txt,n,back=False): pic(n,text([(txt,.60,.5,None)],300,110,n+'.png',bg='#e9dfc2',fg='#27323a',extra="d.rectangle([5,5,w-5,h-5],outline=(39,50,58),width=5)"),.45); k.m(n); s=1 if not back else -1; k.face([(-.16*s,y,z),(.16*s,y,z),(.16*s,y,z+.115),(-.16*s,y,z+.115)],[(0,0),(1,0),(1,1),(0,1)])
def arches(b,W,ys,r):
    for y in ys:
        for s in (-1,1): c=S('cut'); c.m('tyre','#0c0d0e'); c.turn([(0,-.20),(r,-.20),(r,.20),(0,.20)],(s*(W/2),y,.33),axis=(1,0,0),seg=28); boolean(b,c.build())
    return b
def seams(k,W,L,col):
    k.m('tyre',col); [k.pipe([(s*(W/2+.0008),y,z) for y,z in P_],.0045,3,caps=False) for s in (-1,1) for P_ in L]
@thing('museum-rain-sedan',(-1.0,-1.25,.5),1.05,size=2048,shelf=640,tris_max=11500,parts=True,ao_dist=.5)
def a():
    mats(); C='#6e1218'; W=1.78; k=S('body'); k.m('coat',C); P_=soften([(-2.3,.30),(2.3,.30),(2.36,.46),(2.36,.72),(2.22,.86),(1.0,.97),(-1.75,1.00),(-2.3,.95),(-2.38,.62)]); shell(k,P_,W); b=arches(k.build(sharp=30),W,(-1.45,1.45),.395)
    k=S('t'); cabin(k,-1.06,-.44,.95,1.72,.955,1.42,.76,.60,C); seams(k,W,[[(-.98,.88),(-1.0,.40)],[(.02,.93),(.02,.38)],[(.98,.92),(1.02,.72),(.98,.55)],[(-1.0,.40),(1.0,.38)]],'#2a0709')
    k.m('chromex','#c6cace'); [k.pipe([(s*(W/2+.004),-2.05,.70),(s*(W/2+.006),0,.71),(s*(W/2+.004),2.1,.69)],.013,5) for s in (-1,1)]; [k.rbox((s*(W/2+.018),y,.80),(.022,.15,.024),.008,1) for s in (-1,1) for y in (-.14,.86)]
    for y,s in ((-2.42,-1),(2.44,1)): k.pipe([(-.90,y-s*.22,.44),(-.80,y-s*.03,.44),(0,y+s*.03,.44),(.80,y-s*.03,.44),(.90,y-s*.22,.44)],.062,8,sub=3,ratio=1.2); [k.rbox((q*.42,y+s*.03,.46),(.07,.10,.19),.02,1) for q in (-1,1)]
    k.rbox((0,-2.375,.64),(1.00,.03,.17),.015,1); k.m('glassd','#15171a'); [k.box(0,-2.394,.575+i*.034,.94,.008,.016) for i in range(5)]; lamps(k,-2.36,.665,(-.70,.70),.085); k.m('lit','#e02418'); [k.rbox((s*.70,2.385,.70),(.22,.05,.11),.02,2) for s in (-1,1)]; k.m('chromex','#c6cace'); [k.rbox((s*.70,2.372,.70),(.26,.05,.15),.02,1) for s in (-1,1)]; k.pipe([(0,-1.10,.974),(0,-1.7,.920),(0,-2.20,.872)],.010,5); plate(k,-2.50,.50,'RAIN 52','ps'); plate(k,2.515,.50,'RAIN 52','ps',True)
    k.m('chromex','#c6cace'); [(k.pipe([(s*.80,-.82,.98),(s*.93,-.86,1.03)],.010,5),k.rbox((s*.955,-.86,1.06),(.10,.05,.075),.02,2)) for s in (-1,1)]; k.m('tyre','#15161a'); [k.beam((s*.42,-1.06,.985),(s*.05,-.93,1.085),.014,.012) for s in (-1,1)]; k.box(0,0,.24,W-.24,4.3,.12); j=join([b,k.build(sharp=36)],'body')
    return [j]+[wheel(.345,.20,(s*(W/2-.095),y,.345),'wheel_'+n,C) for s,y,n in ((1,-1.45,'fl'),(-1,-1.45,'fr'),(1,1.45,'rl'),(-1,1.45,'rr'))]
@thing('museum-rain-pickup',(-1.0,-1.25,.6),1.05,size=2048,shelf=640,tris_max=11500,parts=True,ao_dist=.5)
def a():
    mats(); C='#2f5a5c'; W=1.80; k=S('body'); k.m('coat',C); P_=soften([(-2.62,.34),(2.52,.34),(2.62,.55),(2.50,.90),(1.6,1.04),(.62,1.10),(-.62,1.10),(-.66,1.05),(-2.65,1.05)],1); shell(k,P_,W-.12,mid=.70); b=k.build(sharp=30)
    c=S('cut'); c.m('woody','#7a5836'); c.box(0,1.66,.70,W-.32,1.80,.8); boolean(b,c.build()); b=arches(b,W-.12,(-1.75,1.70),.44)
    k=S('t'); cabin(k,-1.18,-.60,.50,.62,1.07,1.76,.74,.62,C,False)
    for s in (-1,1):   # round fenders over the wheels
        for y,L in ((-1.75,.70),(1.70,.62)):
            k.m('coat',C); n=15; G_=[]
            for i in range(n): t=math.pi*(-.06+1.12*i/(n-1)); G_.append([(s*(W/2-.10+dx),y-math.cos(t)*(L*q),.40+math.sin(t)*(.52*q)) for dx,q in ((-.10,1.0),(.06,1.0),(.115,.955),(.135,.88),(.125,.80))])
            k.grid(G_)
        k.m('tyre','#1b1d1f'); k.rbox((s*(W/2-.02),0,.36),(.24,1.95,.05),.015,1)
    seams(k,W-.12,[[(-.86,1.04),(-.88,.45)],[(.52,1.04),(.52,.45)],[(-.88,.45),(.52,.45)]],'#122426'); k.m('chromex','#c6cace'); [k.rbox((s*(W/2-.04),.34,.93),(.022,.16,.026),.008,1) for s in (-1,1)]
    # tall round grille, lamps on the fenders, bumpers
    k.rbox((0,-2.575,.70),(.62,.07,.38),.09,3); k.m('glassd','#15171a'); [k.box(-.24+i*.06,-2.622,.555,.022,.012,.29) for i in range(9)]; lamps(k,-2.585,.74,(-.60,.60),.100); k.m('chromex','#c6cace')
    for y,s in ((-2.74,-1),(2.76,1)): k.pipe([(-.92,y-s*.16,.47),(-.75,y,.47),(.75,y,.47),(.92,y-s*.16,.47)],.055,8,sub=2,ratio=1.3); [k.box(q*.45,y-s*.09,.43,.05,.20,.08) for q in (-1,1)]
    k.m('lit','#e02418'); [k.turn([(0,.034),(.045,.030),(.055,0)],(s*.72,2.655,.80),axis=(0,1,0),seg=14) for s in (-1,1)]; plate(k,-2.835,.42,'MAIN 08','pp'); plate(k,2.832,.42,'MAIN 08','pp',True)
    # bed: boards, chrome rail, two crates under a wet sheet of canvas
    k.m('woody','#7a5836'); [k.box(-.60+i*.20,1.66,.70,.185,1.76,.018) for i in range(7)]; k.m('coat','#3d7072'); [k.rbox((s*.80,1.66,1.075),(.10,1.98,.05),.02,2) for s in (-1,1)]; k.m('woody','#a5794a')
    for x,y,z,w,d,h in ((-.32,1.15,.72,.60,.50,.40),(.36,1.20,.72,.55,.60,.32)):
        k.box(x,y,z,w,d,h); k.m('woody','#7c5630'); [k.box(x,y+s*(d/2+.008),z+q*h,w+.02,.016,.06) for s in (-1,1) for q in (.04,.42,.80)]; [k.box(x+s*(w/2+.008),y,z+q*h,.016,d+.02,.06) for s in (-1,1) for q in (.04,.42,.80)]; k.m('woody','#a5794a')
    k.m('chromex','#c6cace'); [(k.pipe([(s*.78,-.92,1.10),(s*.98,-.98,1.22)],.010,5),k.turn([(0,-.015),(.075,-.012),(.080,0),(.070,.012),(0,.014)],(s*1.0,-.985,1.27),axis=(0,-1,0),seg=16)) for s in (-1,1)]; k.m('tyre','#15161a'); [k.beam((s*.40,-1.185,1.10),(s*.06,-1.05,1.25),.014,.012) for s in (-1,1)]; k.box(0,0,.30,1.2,4.9,.12); j=join([b,k.build(sharp=36)],'body')
    return [j]+[wheel(.385,.22,(s*(W/2-.13),y,.385),'wheel_'+n,'#d9cfb6') for s,y,n in ((1,-1.75,'fl'),(-1,-1.75,'fr'),(1,1.70,'rl'),(-1,1.70,'rr'))]
if __name__=='__main__': main('museum')
