# The Data Center: the page's machines are plain boxes at giant size; here they are real size with real fronts. Same seven machines, same colours.
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from i_common import *; from i_common import _py
rnd=random.Random(12); U=rnd.uniform
KW=dict(size=2048,shelf=640,ao_dist=.12)
def mats2():
    M('navy',.42,.35,var=.05,vs=8); M('panel',.55,.2); M('ledg',.4,emit=1); M('glowc',.4,emit=1); M('mesh_',.7,.3)
GRN='#37f27f'; AMB='#ff9d2b'; CY='#3fd0ff'; OFF='#0d2233'
def led(k,x,y,z,w,h,c): k.m('ledg' if c!=OFF else 'dark',c); k.g+=1; k.face([(x-w/2,y,z-h/2),(x+w/2,y,z-h/2),(x+w/2,y,z+h/2),(x-w/2,y,z+h/2)])
def sign(k,name,lines,x,y,z,w,h,bg,fg='#ffffff',px=512,emit=0,font='arialbd.ttf',extra='',tilt=0):
    f=text(lines,px,max(16,int(px*h/w)),name+'.png',bg=bg,fg=fg,font=font,extra=extra); M('sg_'+name,.4,img=f,emit=emit); k.m('sg_'+name); k.g+=1; c,s=math.cos(tilt),math.sin(tilt); k.face([(x-w/2,y-s*(-h/2),z-h/2*c),(x+w/2,y-s*(-h/2),z-h/2*c),(x+w/2,y+s*h/2,z+h/2*c),(x-w/2,y+s*h/2,z+h/2*c)],[(0,0),(1,0),(1,1),(0,1)])
def feet(k,w,d,h=.05):
    k.m('rubber','#101114'); [k.cyl((sx*(w/2-.06),sy*(d/2-.06),0),(sx*(w/2-.06),sy*(d/2-.06),h),.028,.022,12) for sx in (-1,1) for sy in (-1,1)]
def cabinet(k,w,d,h,col='#16263a',z0=.05,t=.035):
    """open-fronted steel cabinet with a frame, a vented roof and side panels"""
    feet(k,w,d,z0); k.m('navy',col); y1=d/2; k.box(-(w-t)/2,0,z0,t,d,h-z0,.006); k.box((w-t)/2,0,z0,t,d,h-z0,.006); k.box(0,0,z0,w-2*t,d,t,.0); k.box(0,0,h-t,w,d,t,.006); k.box(0,y1-.012,z0+t,w-2*t,.012,h-z0-2*t)
    k.m('dark','#0b1017'); k.box(0,0.05,z0+t,w-2*t,.01,h-z0-2*t)
    for s in (-1,1):
        k.m('panel','#1d3049'); [k.box(s*(w/2+.002),0,z0+.12+i*(h-z0-.24)/3+.01,.006,d*.80,(h-z0-.24)/3-.02,.002) for i in range(3)]
def unit(k,x,y,z,w,h,seed,kind=0,col='#0e151f'):
    r=random.Random(seed); k.m('panel',col); k.rbox((x,y+.17,z+h/2),(w,.34,h-.004),.004,1); f=y-.0008; k.m('alu','#8d97a3')
    for s in (-1,1): k.pipe([(x+s*(w/2-.014),f,z+.010),(x+s*(w/2-.014),f-.022,z+.014),(x+s*(w/2-.014),f-.022,z+h-.014),(x+s*(w/2-.014),f,z+h-.010)],.0035,6)
    if kind==0:   # drives, lights
        n=6; bw=(w-.18)/n
        for i in range(n): bx=x-w/2+.045+bw*(i+.5); k.m('dark','#232d3b'); k.box(bx,f-.004,z+.010,bw-.006,.008,h-.020); k.m('alu','#596574'); k.box(bx,f-.009,z+.014,bw-.022,.003,.006)
        for i in range(2): [led(k,x+w/2-.100+j*.026,f-.0012,z+h*(.34+.36*i),.017,.010,r.choice((GRN,GRN,GRN,OFF,AMB if r.random()<.3 else GRN))) for j in range(3)]
    elif kind==1:  # vents, one display
        k.m('mesh_','#05080d'); [k.box(x-w*.13,f-.001,z+.012+i*(h-.024)/4,w*.56,.003,(h-.024)/4*.55) for i in range(4)]; [led(k,x+w/2-.112+j*.026,f-.0012,z+h*.5,.017,.012,r.choice((GRN,GRN,OFF,CY))) for j in range(4)]
    else:   # blank with ports
        for i in range(12): k.m('mesh_','#04060a'); k.box(x-w/2+.055+i*.030,f-.001,z+h*.28,.022,.003,h*.42); led(k,x-w/2+.055+i*.030,f-.0014,z+h*.84,.013,.006,r.choice((GRN,OFF,GRN,AMB)))
@thing('datacenter-rack',(-.75,-1.5,.35),tris_max=None,**KW)
def a():
    mats2(); k=S('rack'); w,d,h=.62,.92,2.02; cabinet(k,w,d,h); z=.10; y=-d/2+.055; i=0
    for hh,kd in ((.088,2),(.088,0),(.088,0),(.133,1),(.088,0),(.088,0),(.133,1),(.088,0),(.088,2),(.133,1),(.088,0),(.088,0),(.133,1),(.088,0),(.088,0),(.133,1)): unit(k,0,y,z,w-.082,hh,i,kd); z+=hh+.0055; i+=1
    k.m('alu','#7c8794'); [k.box(s*(w/2-.046),-d/2+.050,.09,.012,.012,h-.14) for s in (-1,1)]
    k.m('glowc',GRN); k.box(0,-d/2-.004,h-.030,w*.94,.008,.012); k.box(0,-d/2+.2,h,w*.5,.02,.004)
    sign(k,'rk',[('HEARTBEAT 01',.6,.5,None)],0,-d/2-.0095,h-.0115+.001,.22,.018,'#0b1017','#bfe6ff') if 0 else None
    k.m('dark','#0b1017'); [k.box(0,-.02+i*.07,h,w*.62,.03,.003) for i in range(-3,6)]
    # cable bundles down the back
    for j,(x,c) in enumerate(((-.16,'#2f7fd6'),(-.10,'#2f7fd6'),(.06,'#d6a02f'),(.13,'#d9dee4'),(.19,'#c8453a'))): k.m('rubber',c); k.pipe([(x,d/2+.004,1.75-.1*j),(x+.02,d/2+.05,1.55-.1*j),(x*.6,d/2+.045,.9),(x*.5,d/2+.03,.30),(x*.5,d/2-.0,.16)],.0085,6,sub=4)
    return [k.build(sharp=40)]
@thing('datacenter-storage',(-.8,-1.45,.6),tris_max=None,**KW)
def a():
    mats2(); k=S('st'); w,d,h=1.0,.62,1.12; cabinet(k,w,d,h,'#1c3a32'); y=-d/2+.03
    for t in range(4):
        z=.10+t*.243; k.m('panel','#0f1f1a'); k.rbox((0,y+.12,z+.115),(w-.085,.25,.225),.006,1); k.m('glowc',GRN); k.box(0,y-.0075,z+.006,w-.13,.004,.008)
        for i in range(10):
            x=-(w-.17)/2+i*(w-.17)/9; k.m('dark','#26332f'); k.rbox((x,y-.012,z+.128),(.078,.022,.170),.004,1); k.m('alu','#9aa7a2'); k.box(x,y-.030,z+.075,.050,.010,.012,.002); led(k,x-.018,y-.0236,z+.196,.018,.012,GRN if rnd.random()<.85 else AMB); led(k,x+.018,y-.0236,z+.196,.018,.012,OFF if rnd.random()<.6 else GRN); k.m('mesh_','#060b09'); [k.box(x,y-.0242,z+.105+q*.020,.050,.002,.008) for q in range(4)]
    sign(k,'store',[('MEMORY ARRAY',.62,.5,None)],0,-d/2-.0012,h-.0175,.34,.026,'#1c3a32','#9fffce'); return [k.build(sharp=40)]
@thing('datacenter-network-switch',(-.7,-1.45,.35),tris_max=None,**{**KW,'shelf':448})
def a():
    mats2(); k=S('sw'); k.m('navy','#22324a'); k.turn([(0,0),(.25,0),(.255,.008),(.25,.020),(.10,.032),(.05,.05),(.036,.07),(.036,1.02),(0,1.02)],seg=32); w,h,z=.62,.30,.98; y=-.13
    k.m('navy','#1a3350'); k.rbox((0,0,z+h/2),(w,.26,h),.012,2); k.m('panel','#0b131e'); k.box(0,y-.003,z+.018,w-.04,.006,h-.036,.002)
    ports=[]
    for r in range(4):
        for c in range(12):
            x=-.250+c*.0455; zz=z+.034+r*.060; k.m('mesh_','#02040a'); k.box(x,y-.0068,zz,.032,.004,.026); led(k,x-.009,y-.0068,zz+.035,.011,.008,rnd.choice((GRN,GRN,OFF,AMB))); led(k,x+.009,y-.0068,zz+.035,.011,.008,rnd.choice((GRN,OFF,CY))); ports.append((x,zz))
    cs=['#2f7fd6','#e0a021','#d8453a','#7a5ac8','#35a56a','#dfe4ea']; rnd.shuffle(ports)
    for i,(x,zz) in enumerate(ports[:16]): c=cs[i%6]; k.m('satin',c); k.box(x,y-.022,zz+.002,.024,.036,.020,.003); tx=(-1 if x<0 else 1)*(.040+.006*(i%4)); k.pipe([(x,y-.038,zz+.012),(x*1.02,y-.085-.004*(i%5),zz-.005),(x*.9,y-.10-.005*(i%4),z-.10-.02*(i%5)),(tx,-.055-.004*(i%3),z-.36),(tx*1.05,-.050,.50),(tx*1.1,-.060,.055)],.0055,4,sub=1)
    k.m('dark','#101216'); [k.turn([(.052,-.012),(.072,-.012),(.072,.012),(.052,.012)],(0,-.03,q),seg=20,close=True) for q in (.32,.60)]
    sign(k,'net',[('48 LINES OPEN',.62,.5,None)],0,y-.0070,z+h-.022,.24,.024,'#0b131e','#c9b8ff'); k.m('dark','#0b131e'); [k.box(s*(w/2+.0005),0,z+.06+i*.035,.003,.18,.014) for s in (-1,1) for i in range(6)]
    return [k.build(sharp=40)]
@thing('datacenter-tape-library',(-.7,-1.5,.35),tris_max=None,**KW)
def a():
    mats2(); k=S('tp'); w,d,h=.96,.62,1.86; cabinet(k,w,d,h,'#2c2540'); M('violet',.35,emit=.55); M('tapeg',.18,.2); k.m('panel','#0b0912'); k.box(0,-d/2+.26,.09,w-.08,.02,h-.14); y=-d/2+.03
    k.m('violet','#4a34b0'); k.box(0,-d/2+.245,.11,w-.10,.006,h-.30)
    def reel(x,z,r,ang=0,full=.8):
        k.m('dark','#16121f'); k.turn([(0,.0),(r*full,.0),(r*full,.030),(0,.030)],(x,y+.045,z),axis=(0,-1,0),seg=40); k.m('alu','#c9c4d8')
        for yy in (y+.047,y+.011):
            k.turn([(r*.30,0),(r*.30,.004),(r*.12,.004),(r*.12,0)],(x,yy,z),axis=(0,-1,0),seg=30,close=True); k.turn([(r*.90,0),(r,0),(r,.004),(r*.90,.004)],(x,yy,z),axis=(0,-1,0),seg=40,close=True)
            for q in range(3): a=ang+q/3*T; c=Vector((x,yy-.002,z)); u=Vector((math.cos(a),0,math.sin(a))); k.beam(c+u*r*.26,c+u*r*.94,.004,r*.34,up=(0,1,0)) if 0 else k.beam(c+u*r*.26,c+u*r*.94,r*.34,.004,up=(0,1,0))
        k.m('ledg',GRN); k.turn([(0,.004),(r*.075,.004),(r*.075,0)],(x,y+.007,z),axis=(0,-1,0),seg=14)
    reel(-.215,1.36,.185,.3,.82); reel(.215,1.36,.185,1.1,.46); reel(-.215,.80,.185,.9,.60); reel(.215,.80,.185,.1,.74)
    k.m('tapeg','#3a2a1c')
    for zc in (1.36,.80):
        k.m('alu','#a9a4b8'); [k.turn([(.016,0),(.016,.036),(0,.036)],(x,y+.044,zc-.235),axis=(0,-1,0),seg=14) for x in (-.13,.13)]; k.m('panel','#241d36'); k.rbox((0,y+.022,zc-.232),(.15,.05,.060),.006,1); k.m('tapeg','#3a2a1c'); [k.beam((sx*.375,y+.024,zc-.06),(sx*.140,y+.024,zc-.245),.012,.002,up=(0,1,0)) for sx in (-1,1)]; k.beam((-.13,y+.024,zc-.252),(.13,y+.024,zc-.252),.012,.002,up=(0,0,1))
    k.m('panel','#1a1528'); k.rbox((0,y+.03,.30),(w-.10,.07,.32),.008,1)
    for i in range(14): x=-.375+i*.0577; k.m('satin',rnd.choice(('#6a4de0','#8b78d8','#3b3260','#d8c6ff','#3b3260'))); k.rbox((x,y-.008,.30),(.046,.020,.24),.004,1); k.m('gloss','#efe9ff'); k.box(x,y-.0192,.35,.030,.002,.045)
    sign(k,'tape',[('TAPE LIBRARY',.62,.5,None)],0,-d/2-.0012,h-.0175,.34,.026,'#2c2540','#d8c6ff'); return [k.build(sharp=40)]
@thing('datacenter-cooler',(-.8,-1.45,.45),tris_max=None,parts=True,**KW)
def a():
    mats2(); k=S('body'); w,d,h=1.1,.80,1.86; feet(k,w,d); k.m('navy','#17394a'); k.rbox((0,0,.05+(h-.05)/2),(w,d,h-.05),.016,2); y=-d/2; R=.40; cz=1.22
    k.m('panel','#0f2733'); k.box(0,y-.004,.10,w-.08,.008,.50,.002); k.box(0,y-.004,.68,w-.08,.008,1.10,.002)
    k.m('mesh_','#061018'); [k.box(0,y-.008,.135+i*.036,w-.18,.004,.016) for i in range(12)]
    k.m('mesh_','#040b10'); k.turn([(0,.0),(R,.0)],(0,y-.009,cz),axis=(0,-1,0),seg=48); k.m('alu','#7fb6c6'); k.turn([(R,0),(R+.035,0),(R+.035,.030),(R+.018,.045),(R,.045)],(0,y-.006,cz),axis=(0,-1,0),seg=52,close=True)
    k.m('chrome','#c8d6da'); [k.pipe([(math.cos(a)*r,y-.052,cz+math.sin(a)*r) for a in [i/44*T for i in range(44)]],.0032,5,closed=True) for r in (.10,.18,.26,.34)]; [k.pipe([(math.cos(a)*.03,y-.056,cz+math.sin(a)*.03),(math.cos(a)*(R+.01),y-.054,cz+math.sin(a)*(R+.01))],.0032,5) for a in [i/8*T+.2 for i in range(8)]]; k.m('satin','#1b3f50'); k.turn([(0,.012),(.040,.010),(.045,0),(0,0)],(0,y-.052,cz),axis=(0,-1,0),seg=24)
    k.m('ledg',CY); k.box(-.40,y-.010,1.725,.012,.004,.012); sign(k,'cool',[('18.0 C',.7,.5,None)],.36,y-.0095,1.735,.17,.055,'#04141b','#7ff0ff',emit=.8,font='consolab.ttf')
    k.m('dark','#0c2029'); [k.box(0,-.25+i*.07,h-.001,w*.7,.035,.004) for i in range(8)]
    k.m('brushed','#b9793f'); [k.pipe([(x,d/2-.01,.35),(x,d/2+.05,.35),(x,d/2+.05,.9),(x,d/2+.05,1.5),(x,d/2-.01,1.5)],.018,10) for x in (-.3,-.2)]
    f=S('fan'); f.m('brushed','#a9dbe8'); c=Vector((0,y-.030,cz)); 
    for q in range(5):
        a0=q/5*T; f.grid([[c+Vector((math.cos(a0+s*lerp(.30,.52,t)+t*.35)*lerp(.06,.375,t),(-.014+.028*(s+.5))*1.0,math.sin(a0+s*lerp(.30,.52,t)+t*.35)*lerp(.06,.375,t))) for s in (-.5,-.17,.17,.5)] for t in (0,.25,.5,.75,1)])
    f.m('satin','#1b3f50'); f.turn([(0,.016),(.060,.016),(.066,.008),(.066,-.016),(0,-.016)],tuple(c),axis=(0,-1,0),seg=24)
    return [k.build(sharp=40),f.build(at=tuple(c),sharp=60)]
@thing('datacenter-mainframe',(-.85,-1.45,.35),tris_max=None,**KW)
def a():
    """ZEUS: the big one in the middle of the room, with its gold crown"""
    mats2(); M('gold',.22,1,var=.05,vs=20); M('goldg',.35,emit=.9); k=S('z'); w,h=1.30,2.42; feet(k,w,w,.06); k.m('navy','#16202f'); k.rbox((0,0,.06+(h-.06)/2),(w,w,h-.06),.020,2)
    k.m('gold','#e0b13c'); [k.rbox((0,0,z),(w+.045,w+.045,t),.010,2) for z,t in ((h+.018,.050),(.10,.030))]; [k.rbox((sx*(w/2+.002),sy*(w/2+.002),h/2+.03),(.030,.030,h-.12),.006,1) for sx in (-1,1) for sy in (-1,1)]
    for i in range(4):   # crown points
        k.stack.append(Matrix.Rotation(i*math.pi/2,4,'Z')); [k.prism([(x-.11,h+.04),(x+.11,h+.04),(x,h+.04+hh)],-w/2-.018,-w/2+.012,.004) for x,hh in ((-.44,.14),(-.22,.17),(0,.24),(.22,.17),(.44,.14))]; k.stack.pop()
    for s in (0,1,2,3):
        k.stack.append(Matrix.Rotation(s*math.pi/2,4,'Z')); y=-w/2-.002
        if s in (0,2):
            k.m('panel','#070c13'); k.box(0,y-.004,.22,w-.16,.010,h-.74,.003); rr=random.Random(s+4)
            for r in range(19):
                for c in range(13): q=rr.random(); led(k,-.468+c*.078,y-.0098,.275+r*.082,.050,.026,OFF if q<.38 else AMB if q>.95 else GRN)
            k.m('glowc',GRN); k.box(0,y-.010,.235,w-.24,.003,.012)
            sign(k,'zeus%d'%s,[('ZEUS-AI',.62,.5,None)],0,y-.0045,h-.37,w-.16,.26,'#0b1018','#ffe27a',px=1024,emit=.8,font='ariblk.ttf',extra="u=h/100; [d.polygon([(cx+14*u*m,12*u),(cx-12*u*m,56*u),(cx+2*u*m,56*u),(cx-14*u*m,92*u),(cx+16*u*m,42*u),(cx+2*u*m,42*u)],fill='#ffd94a') for cx,m in ((w*.12,1),(w*.88,-1))]")
        else:
            k.m('panel','#0d1522'); [k.box(-.27+.54*q,y-.003,.22,.50,.008,h-.44,.003) for q in (0,1)]; k.m('mesh_','#05080d'); [k.box(-.27+.54*q,y-.007,.30+i*.052,.42,.004,.022) for q in (0,1) for i in range(12)]; k.m('gold','#e0b13c'); [k.box(x,y-.014,1.35,.014,.016,.16,.003) for x in (-.045,.045)]
        k.stack.pop()
    return [k.build(sharp=40)]
@thing('datacenter-console',(-.8,-1.4,.65),tris_max=None,**KW)
def a():
    mats2(); k=S('c'); w=1.5; pr=[(-.36,.0),(.32,0),(.32,.74),(.16,.78),(-.40,.70),(-.40,.655),(-.27,.62)]     # side view: (toward the back, up)
    k.m('navy','#202c40'); k.stack.append(Matrix.Rotation(math.radians(90),4,'Z')); k.prism(pr,-w/2,w/2,.012); k.stack.pop()
    k.m('glowc','#2bffd0'); k.box(0,-.4015,.672,w-.06,.003,.010); k.m('panel','#121b29'); [k.box(-.48+i*.48,-.338,.06,.44,.008,.50,.003) for i in range(3)]; k.m('alu','#8d97a3'); [k.box(-.48+i*.48,-.350,.50,.12,.014,.014,.003) for i in range(3)]
    sl=math.atan2(.08,.56); top=Matrix.Translation((0,-.12,.742))@Matrix.Rotation(sl,4,'X'); k.stack.append(top); k.m('dark','#0a0f17'); k.rbox((-.12,-.075,.008),(.50,.16,.016),.005,1)
    for r in range(5):
        for c in range(14):
            if r==0 and 3<=c<=9:
                if c==3: k.m('satin','#3a4658'); k.rbox((-.12+(-6.5+6)*.0335,-.075-.056,.0205),(.0335*7-.005,.022,.010),.003,1)
                continue
            k.m('satin','#2bffd0' if (r,c)==(4,0) else '#3a4658' if (r+c)%9 else '#5a6b84'); k.rbox((-.12+(c-6.5)*.0335,-.075+(r-2)*.028,.0205),(.028,.0225,.010),.003,1)
    for i in range(8): k.m('ledg',(GRN,CY,AMB,'#2bffd0')[i%4]); k.rbox((.28+(i%4)*.075,-.12+(i//4)*.075,.012),(.045,.040,.020),.006,1)
    k.m('alu','#c9ced5'); k.turn([(0,.030),(.018,.030),(.022,.026),(.024,0),(0,0)],(.52,.06,.002),seg=20); k.stack.pop()
    # the slanted screen with the Memory Linker's web of dots
    extra="import random as R; R.seed(4); P=[(R.uniform(.06,.94)*w,R.uniform(.30,.92)*h) for _ in range(34)]; [d.line([p,q],fill='#0f8f7c',width=2) for i,p in enumerate(P) for q in P[i+1:] if (p[0]-q[0])**2+(p[1]-q[1])**2<(w*.17)**2]; [d.ellipse([x-r,y-r,x+r,y+r],fill=c) for (x,y) in P for r,c in [(R.choice((6,8,11)),R.choice(('#2bffd0','#7dffd9','#ffe27a','#3fd0ff')))]]; d.line([(0,int(h*.215)),(w,int(h*.215))],fill='#1fbfa2',width=3)"
    k.m('navy','#202c40'); sc=Matrix.Translation((0,.16,1.12))@Matrix.Rotation(math.radians(-14),4,'X'); k.stack.append(sc); k.rbox((0,.022,0),(1.32,.044,.72),.014,2); sign(k,'link',[('MEMORY LINKER',.115,.115,None)],0,-.0012,0,1.24,.64,'#061422','#7dffd9',px=1240,emit=.75,extra=extra); k.stack.pop()
    k.m('alu','#7c8794'); [k.beam((x,.20,.72),(x,.205,.90),.05,.02) for x in (-.35,.35)]; return [k.build(sharp=40)]
if __name__=='__main__': main('data')
