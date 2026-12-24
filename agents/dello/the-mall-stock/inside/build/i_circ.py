# Circuit Sim: the parts, eleven times life size so you can hold them; they all share one hole spacing (28 mm), so they really fit the breadboard. Rebuilt smoother than the game's, same colours and shapes
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from i_common import *; from i_common import _py
G=.028; RED,GREEN,YEL,BLUE='#ff2a20','#2fe05a','#ffd23a','#3a78ff'
def mats3():
    M('pin',.28,1,var=.05,vs=80); M('body',.45,var=.04,vs=40); M('shine',.12); M('lens',.10,emit=.55); M('board',.38,var=.05,vs=20); M('cream',.55,var=.04,vs=20); M('copper',.35,1); M('steel',.30,1,var=.06,vs=60)
def pic(k,name,x0,x1,z0,z1,y,**kw): pass
def lab(k,name,lines,c,w,h,bg,fg='#ffffff',px=512,n='-y',emit=0,extra='',font='arialbd.ttf',rough=.45):
    f=text(lines,px,max(24,int(px*h/w)),'ci_'+name+'.png',bg=bg,fg=fg,font=font,extra=extra); M('lb_'+name,rough,img=f,emit=emit); k.m('lb_'+name); x,y,z=c
    P=[(x-w/2,y,z-h/2),(x+w/2,y,z-h/2),(x+w/2,y,z+h/2),(x-w/2,y,z+h/2)] if n=='-y' else [(x-w/2,y-h/2,z),(x+w/2,y-h/2,z),(x+w/2,y+h/2,z),(x-w/2,y+h/2,z)]
    k.g+=1; k.face(P,[(0,0),(1,0),(1,1),(0,1)])
def leg(k,x,y,z1,z0=0,r=.0030): k.m('pin','#c9ccd2'); k.turn([(0,0),(r*.6,0),(r,.004),(r,z1-z0)],(x,y,z0),seg=8)
def led(k,c=RED,z=.030):
    leg(k,-G/2,0,z+.004); leg(k,G/2,0,z+.004); k.m('lens',c); R=.0165; k.turn([(0,z),(R+.0025,z),(R+.0032,z+.001),(R+.0032,z+.0060),(R+.0022,z+.0072),(R,z+.0075),(R,z+.030)]+[(R*math.cos(a),z+.030+R*math.sin(a)) for a in [q/7*math.pi/2 for q in range(1,8)]],seg=28)
def rgb(k,z=.030):
    [leg(k,(i-1.5)*G*.72,0,z+.004,r=.0024) for i in range(4)]; R=.0200; k.m('lens','#e8edf2'); k.turn([(0,z),(R+.0035,z),(R+.0035,z+.0065),(R,z+.0075),(R,z+.030)],seg=28); 
    P=[[((R*math.cos(e))*math.cos(t),(R*math.cos(e))*math.sin(t),z+.030+R*math.sin(e)) for t in [q/27*T for q in range(28)]] for e in [q/7*math.pi/2 for q in range(8)]]
    def lk(i,j): w=j/27*3; a,b=int(w)%3,(int(w)+1)%3; cs=(RED,GREEN,BLUE); return ('lens',mix(mix(hx(cs[a]),hx(cs[b]),w%1),(.85,.9,1),.42))
    k.grid(P,look=lk)
def axial(k,x0,x1,z,ends):   # bent wires both sides
    k.m('pin','#c9ccd2'); [k.pipe([(s*ends,0,0),(s*ends,0,z*.72),(s*(ends-.004),0,z*.95),(s*(ends-.012),0,z),(s*x1,0,z)],.0026,8,sub=3) for s in (-1,1)]
def resistor(k,bands=('#f07a18','#f07a18','#5b2d12','#d8a520'),z=.034):
    axial(k,0,.030,z,G*2); k.m('body','#e6d3a3'); pr=[(0,-.036),(.0085,-.0355),(.0118,-.032),(.0125,-.027),(.0112,-.020),(.0098,-.015),(.0098,.015),(.0112,.020),(.0125,.027),(.0118,.032),(.0085,.0355),(0,.036)]; k.turn(pr,(0,0,z),axis=(1,0,0),seg=26)
    for x,c,r in ((-.026,bands[0],.0128),(-.010,bands[1],.0101),(.002,bands[2],.0101),(.0265,bands[3],.0128)): k.m('body',c); k.turn([(r-.0012,-.0028),(r,-.0024),(r,.0024),(r-.0012,.0028)],(x,0,z),axis=(1,0,0),seg=26)
def diode(k,z=.032):
    axial(k,0,.022,z,G*1.5); k.m('shine','#c45a22'); k.turn([(0,-.026),(.007,-.0255),(.0105,-.021),(.0105,.021),(.007,.0255),(0,.026)],(0,0,z),axis=(1,0,0),seg=22); k.m('body','#15161a'); k.turn([(.0100,-.004),(.0110,-.0036),(.0110,.0036),(.0100,.004)],(.014,0,z),axis=(1,0,0),seg=22)
def cap(k,z=.020):
    leg(k,-G/2,0,z+.004); leg(k,G/2,0,z+.004); k.m('body','#17181b'); k.turn([(0,0),(.0270,0),(.0275,.004),(.0265,.006)],(0,0,z),seg=32); k.m('shine','#173f78'); R=.0265; k.turn([(R,.006),(R-.0022,.0095),(R-.0022,.0110),(R,.0145),(R,.082),(R-.002,.0860),(R-.005,.0868)],(0,0,z),seg=32); k.m('steel','#c9ccd2'); k.turn([(R-.0045,.0866),(R-.0055,.0852),(0,.0852)],(0,0,z),seg=32); k.m('dark','#6b6f76'); [k.beam((-.015*c,-.015*s,z+.0856),(.015*c,.015*s,z+.0856),.0016,.0012) for c,s in ((.71,.71),(.71,-.71))]
    f=text([('100',.20,.34,None),('uF',.16,.52,None),('25V',.13,.72,None)],300,640,'ci_cap.png',bg='#e9e4d2',fg='#173f78',extra="d.rectangle([0,0,w,h*.12],fill='#173f78'); d.rectangle([0,h*.88,w,h],fill='#173f78')"); M('lb_cap',.3,img=f); k.m('lb_cap'); P=[[(math.cos(a)*(R+.0003),math.sin(a)*(R+.0003),z+h) for h in (.018,.080)] for a in [math.radians(-90-28+i*56/8) for i in range(9)]]; k.grid(P,uv=lambda i,j:(i/8,j))
def button(k,z=.018):
    [leg(k,sx*G/2,sy*.022,z+.003) for sx in (-1,1) for sy in (-1,1)]; k.m('body','#1b1d21'); k.rbox((0,0,z+.014),(.068,.068,.028),.004,2); k.m('steel','#c2c6cc'); k.rbox((0,0,z+.0295),(.062,.062,.0035),.0014,1); [k.turn([(0,.0024),(.0028,.0020),(.0034,0),(0,0)],(sx*.024,sy*.024,z+.031),seg=10) for sx in (-1,1) for sy in (-1,1)]; k.m('shine','#e02a24'); k.turn([(.0205,0),(.0205,.012),(.0190,.0145),(.015,.0152),(0,.0146)],(0,0,z+.031),seg=30)
def switch(k,z=.018):
    [leg(k,(i-1)*G,0,z+.003) for i in range(3)]; k.m('steel','#c2c6cc'); k.rbox((0,0,z+.014),(.092,.042,.028),.003,2); k.m('body','#1b1d21'); k.box(0,0,z+.0272,.056,.018,.0015); k.m('cream','#efe9da'); k.rbox((.014,0,z+.037),(.022,.0165,.022),.002,2); [k.box(.014+(i-1.5)*.0045,0,z+.0478,.0018,.0165,.0010) for i in range(4)]
def pot(k,z=.016,a=.7):
    [leg(k,(i-1)*G,.0,z+.003) for i in range(3)]; k.m('steel','#c2c6cc'); k.turn([(0,0),(.046,0),(.0475,.0015),(.0475,.006),(.046,.0075)],(0,0,z),seg=36); k.m('shine','#2a5fd0'); k.turn([(.046,.0070),(.0480,.010),(.0480,.024),(.046,.0270),(0,.0270)],(0,0,z),seg=40)
    k.m('cream','#f3efe4'); n=36; P=[[((R:=r*(1+.045*(1 if j%3==0 else 0)*fl))*math.cos(t:=j/n*T),R*math.sin(t),z+h) for j in range(n)] for r,h,fl in ((.0335,.0272,1),(.0330,.034,1),(.0305,.060,1),(.0285,.0625,.4),(.0001,.0632,0))]; k.grid(P,cv=True); k.m('body','#1b1d21'); k.beam((math.cos(a)*.006,math.sin(a)*.006,z+.0634),(math.cos(a)*.027,math.sin(a)*.027,z+.0628),.0042,.0022)
    for i in range(11): t=math.radians(-135+27*i)+a-math.radians(0); k.m('cream','#ffffff'); k.beam((math.cos(t)*.0385,math.sin(t)*.0385,z+.0272),(math.cos(t)*.0445,math.sin(t)*.0445,z+.0272),.0014,.0008)
def ldr(k,z=.030):
    [leg(k,s*G/2,0,z+.003) for s in (-1,1)]; k.m('cream','#e9ddbd'); k.turn([(0,0),(.030,0),(.0315,.002),(.0315,.0085),(.030,.010),(.0275,.0104)],(0,0,z),seg=32); f=text([],512,512,'ci_ldr.png',bg='#e2a93a',extra="n=9; [d.line([(w*.12,h*(.12+i*.095)),(w*.88,h*(.12+i*.095))],fill='#5a2c16',width=13) for i in range(n)]; [d.line([(w*(.88 if i%2 else .12),h*(.12+i*.095)),(w*(.88 if i%2 else .12),h*(.215+i*.095))],fill='#5a2c16',width=13) for i in range(n-1)]"); M('lb_ldr',.25,img=f); k.m('lb_ldr'); n=32; k.g+=1; k.face([(math.cos(i/n*T)*.0276,math.sin(i/n*T)*.0276,z+.0104) for i in range(n)],[(.5+.5*math.cos(i/n*T),.5+.5*math.sin(i/n*T)) for i in range(n)])
def npn(k,z=.030):
    [leg(k,(i-1)*G*.75,0,z+.003,r=.0026) for i in range(3)]; k.m('body','#17181b'); R=.0265; pr=[(R*math.cos(a),R*math.sin(a)) for a in [math.radians(-38+i*256/18) for i in range(19)]]; k.stack.append(Matrix.Translation((0,0,z))@Matrix.Rotation(math.radians(90),4,'X')); k.stack.pop(); n=len(pr)
    k.grid([[(p[0]*s,p[1]*s,z+h) for p in pr] for s,h in ((.96,0),(1,.0015),(1,.049),(.96,.0508))],cv=True); k.g+=1; k.face([(p[0]*.96,p[1]*.96,z+.0508) for p in pr]); k.face([(p[0]*.96,p[1]*.96,z) for p in pr][::-1]); y=pr[0][1]; lab(k,'npn',[('NPN',.34,.30,None),('E  B  C',.20,.76,None)],(0,y-.0006,z+.026),.036,.034,'#17181b','#d8d8d4',px=300)
def motor(k,z=.052,prop=True):
    R=.034; k.m('steel','#c8ccd2'); k.turn([(0,-.046),(R-.002,-.046),(R,-.044),(R,.040),(R-.002,.043),(.012,.043),(.0115,.049),(.008,.050),(0,.050)],(0,0,z),axis=(1,0,0),seg=36); k.m('body','#1f2126'); k.turn([(0,-.058),(R-.006,-.058),(R-.0005,-.054),(R+.0008,-.050),(R+.0008,-.034),(R-.0005,-.032)],(0,0,z),axis=(1,0,0),seg=36); k.m('copper','#c98a4a'); [k.rbox((-.061,s*.015,z+.004),(.010,.006,.0016),.0005,1) for s in (-1,1)]
    lab(k,'mot',[('MOTOR  3-6 V',.42,.5,None)],(0,-R-.0004,z),.050,.013,'#e8c53a','#1a1a1a',px=480); k.m('body','#1f2126'); k.rbox((0,0,.010),(.070,.060,.020),.004,1); [k.rbox((0,s*.026,.022),(.05,.006,.016),.002,1) for s in (-1,1)]; k.m('pin','#c9ccd2'); k.cyl((.048,0,z),(.080,0,z),.0026,.0026,10)
def prop(z=.052):
    k=S('prop'); k.m('shine','#e8432e'); k.turn([(0,.066),(.0075,.067),(.0085,.070),(.0080,.078),(.004,.083),(0,.084)],(0,0,z),axis=(1,0,0),seg=18)
    for b in range(3):
        a0=b/3*T; k.grid([[(.073+w*(.30-.18*t)*.055,)+(lambda r,a:(math.cos(a)*r,z+math.sin(a)*r))(lerp(.006,.050,t),a0+w*(.55-.16*t)*(.35+.9*math.sin(math.pi*min(1,.18+t*.72))) ) for w in (-.5,-.2,.2,.5)] for t in (0,.2,.4,.6,.8,.93,1)])
    return k.build(at=(0,0,z),sharp=60)
def buzzer(k,z=.022):
    [leg(k,s*G,0,z+.003) for s in (-1,1)]; k.m('body','#1a1b1f'); k.turn([(0,0),(.0375,0),(.0385,.0015),(.0385,.036),(.0365,.0390),(.0100,.0395),(.0085,.0385),(.0080,.033),(0,.033)],(0,0,z),seg=40); lab(k,'bz',[('+',.9,.46,None)],(.024,0,z+.0397),.011,.011,'#1a1b1f','#f2f2ee',px=96,n='z')
def battery(k):
    w,d,h=.150,.092,.262; k.m('body','#1b1c20'); k.rbox((0,0,h/2),(w,d,h),.007,2); f=text([('9V',.40,.33,None),('BLOCK BATTERY',.10,.63,None)],640,680,'ci_bat.png',bg='#e08a1e',fg='#fff6e6',extra="d.rectangle([0,h*.80,w,h],fill='#1b1c20'); F=ImageFont.truetype('C:/Windows/Fonts/arialbd.ttf',50); d.text((w*.07,h*.86),'CIRCUIT SIM',font=F,fill='#e08a1e'); d.polygon([(w*.86,h*.82),(w*.80,h*.905),(w*.845,h*.905),(w*.83,h*.98),(w*.90,h*.885),(w*.855,h*.885)],fill='#ffd23a')"); M('lb_bat',.35,img=f)
    for s in (-1,1): k.m('lb_bat'); y=s*(d/2+.0006); P=[(-s*-1*0-w/2+.008,y),(w/2-.008,y)]; a,b=(P[0],P[1]) if s<0 else (P[1],P[0]); k.g+=1; k.face([(a[0],y,.012),(b[0],y,.012),(b[0],y,.176),(a[0],y,.176)],[(0,0),(1,0),(1,1),(0,1)])
    k.m('body','#e08a1e'); [k.box(s*(w/2+.0004),0,.012,.001,d-.016,.164) for s in (-1,1)]; k.m('body','#2b2d33'); k.rbox((0,0,h+.003),(w-.010,d-.010,.010),.003,1); k.m('steel','#d2d6da'); k.turn([(0,0),(.016,0),(.016,.010),(.0135,.012),(0,.0115)],(-.037,0,h+.007),seg=20)
    k.turn([(.012,.002),(.013,.0),(.016,0),(.0195,.010),(.0185,.0125),(.0150,.0120),(.0130,.004),(0,.004)],(.037,0,h+.007),seg=6); lab(k,'pm',[('+            -',.8,.46,None)],(0,-.034,h+.0084),.11,.014,'#2b2d33','#e8e8e4',px=300,n='z')
def lcd(k,z=.030,stand=False):
    w,d=.53,.24; k.m('board','#1748a8'); k.rbox((0,0,z+.006),(w,d,.012),.003,1); k.m('body','#1b1c20'); k.rbox((0,-.010,z+.026),(.43,.150,.030),.004,2); lab(k,'lcd',[('HELLO, WORLD!',.30,.33,None),('BUILT BY HAND :)',.30,.70,None)],(0,-.010,z+.0414),.394,.122,'#8fd12a','#1c3208',px=1024,n='z',emit=.45,font='consolab.ttf'); [leg(k,-.210+i*G,d/2-.014,z+.018,r=.0026) for i in range(16)]
    k.m('copper','#d8b25a'); [k.turn([(.0050,-.0002),(.0095,-.0002),(.0095,.0135),(.0050,.0135)],(sx*(w/2-.016),sy*(d/2-.016),z-.0006),seg=16,close=True) for sx in (-1,1) for sy in (-1,1)]; k.m('body','#14151a'); [k.rbox((-.10+i*.09,d/2-.036,z+.015),(.030,.012,.008),.002,1) for i in range(4)]
def bread(k,z0=0,cols=30):
    """returns hole(col,row) -> x,y on top; rows a-j and rails"""
    w,d,h=.92,.54,.080; k.m('cream','#f1ece0'); k.rbox((0,0,z0+h/2),(w,d,h),.006,2); k.m('cream','#d9d2c0'); k.box(0,0,z0+h-.004,w-.02,.030,.0045)
    ry=[-.168+i*G for i in range(5)]; rows=[-.028*(5-i)-.014+.0 for i in range(5)]+[.028*(i+1)+.014 for i in range(5)]; rails=(-.246,-.218,.218,.246)
    X=lambda c:(c-15.5)*G; k.m('dark','#17130f'); s=.0052
    f=text([],1840,1080,'ci_bb.png',bg='#f1ece0',extra="""
F=ImageFont.truetype('C:/Windows/Fonts/arialbd.ttf',30); sx=w/.92; sy=h/.54; X=lambda c:w/2+(c-15.5)*.028*sx; Y=lambda y:h/2-y*sy
for y,c in ((-.262,'#2458c8'),(-.202,'#d8332a'),(.202,'#2458c8'),(.262,'#d8332a')): d.line([(X(.4),Y(y)),(X(30.6),Y(y))],fill=c,width=5)
rows=[-.028*(5-i)-.014 for i in range(5)]+[.028*(i+1)+.014 for i in range(5)]
for i,y in enumerate(rows):
    for x in (X(.05),X(30.95)): d.text((x-9,Y(y)-17),'abcdefghij'[i],font=F,fill='#8a8374')
for c in range(1,31):
    if c%5==0 or c==1:
        for y in (-.182,.182): t=str(c); b=d.textbbox((0,0),t,font=F); d.text((X(c)-b[2]/2,Y(y)-18),t,font=F,fill='#8a8374')
def hole(x,y): d.rectangle([x-9,y-9,x+9,y+9],fill='#17130f'); d.line([(x-11,y+11),(x+11,y+11),(x+11,y-11)],fill='#ffffff',width=3)
[hole(X(c),Y(y)) for c in range(1,31) for y in rows]; [hole(X(c),Y(y)) for c in range(1,31) if c%6 for y in (-.246,-.218,.218,.246)]
d.rectangle([X(.5),Y(.014),X(30.5),Y(-.014)],fill='#cfc7b3')
"""); M('lb_bb',.5,img=f); k.m('lb_bb'); k.g+=1; z=z0+h+.0006; a,b=w/2-.004,d/2-.004; u,v=.004/.92,.004/.54; k.face([(-a,-b,z),(a,-b,z),(a,b,z),(-a,b,z)],[(u,v),(1-u,v),(1-u,1-v),(u,1-v)])
    return X,rows,rails,z0+h
def mcu(k,z0=0):
    w,d=.69,.535; k.m('board','#0f6a5a'); k.rbox((0,0,z0+.042),(w,d,.014),.003,1); k.m('rubber','#222428'); [k.cyl((sx*.31,sy*.23,z0),(sx*.31,sy*.23,z0+.036),.016,.018,12) for sx in (-1,1) for sy in (-1,1)]
    f=text([],1380,1070,'ci_mcu.png',bg='#0f6a5a',extra="""
import random as R; R.seed(6); X=lambda x:w/2+x*2000; Y=lambda y:h/2-y*2000
for i in range(60):
    x,y=R.uniform(120,w-120),R.uniform(120,h-120); p=[(x,y)]
    for q in range(3): a=R.choice((0,45,90,135,180,225,270,315)); import math; L=R.uniform(40,150); x+=math.cos(math.radians(a))*L; y+=math.sin(math.radians(a))*L; p.append((min(w-60,max(60,x)),min(h-60,max(60,y))))
    d.line(p,fill='#1a8572',width=7,joint='curve'); [d.ellipse([u-9,v-9,u+9,v+9],fill='#c9b27a',outline='#0f6a5a') for u,v in (p[0],p[-1])]
F=ImageFont.truetype('C:/Windows/Fonts/arialbd.ttf',84); G=ImageFont.truetype('C:/Windows/Fonts/arialbd.ttf',30); H=ImageFont.truetype('C:/Windows/Fonts/arialbd.ttf',36)
d.rounded_rectangle([X(-.155),Y(.075),X(.035),Y(-.055)],20,fill='#0f6a5a'); d.text((X(-.150),Y(.070)),'BRAIN 28',font=F,fill='#f2f5ee'); d.text((X(-.148),Y(.014)),'CIRCUIT SIM LEARNER BOARD',font=G,fill='#d6e8dc'); d.text((X(-.148),Y(-.012)),'HEARTBEAT OBSERVATORY',font=G,fill='#d6e8dc')
top=['13','12','11','10','9','8','7','6','5','4','3','2','TX','RX']
def lab(t,x,y): im2=Image.new('RGBA',(90,40),(0,0,0,0)); e=ImageDraw.Draw(im2); e.text((2,2),t,font=G,fill='#f2f5ee'); r=im2.rotate(90,expand=True); im.paste(r,(int(x)-20,int(y)),r)
for i,t in enumerate(top): lab(t,X(-.243+i*.0305+(.012 if i>7 else 0)),Y(.205))
for i,t in enumerate(['RST','3V3','5V','GND','GND','VIN']): lab(t,X(-.243+i*.0305),Y(-.150))
for i in range(6): lab('A%d'%i,X(.035+i*.0305),Y(-.150))
d.rectangle([10,10,w-10,h-10],outline='#d6e8dc',width=5)
"""); M('lb_mcu',.35,img=f); k.m('lb_mcu'); k.g+=1; z=z0+.0496; a,b=w/2-.004,d/2-.004; k.face([(-a,-b,z),(a,-b,z),(a,b,z),(-a,b,z)],[(.006,.007),(.994,.007),(.994,.993),(.006,.993)])
    k.m('body','#17181b')
    for x0,n,y in ((-.243,8,.243),(.013,6,.243),(-.243,6,-.243),(.035,6,-.243)):
        L=(n-1)*.0305; k.m('body','#17181b'); k.rbox((x0+L/2,y,z+.016),(L+.030,.028,.033),.002,1); k.m('dark','#050505'); [k.box(x0+i*.0305,y,z+.0318,.011,.011,.0012) for i in range(n)]
    k.m('steel','#cdd1d6'); k.rbox((-.29,.150,z+.030),(.150,.125,.060),.004,2); k.m('dark','#0a0a0b'); k.box(-.3655,.150,z+.012,.0012,.090,.038); k.m('body','#17181b'); k.rbox((-.285,-.155,z+.022),(.150,.085,.044),.004,1); k.turn([(.0,0),(.034,0),(.036,.002),(.036,.055)],(-.325,-.155,z+.040),axis=(-1,0,0),seg=24); k.m('dark','#050505'); k.turn([(0,.0),(.024,0)],(-.3806,-.155,z+.040),axis=(-1,0,0),seg=20)
    cx,cy=.150,-.055; k.m('body','#1c1d21'); k.rbox((cx,cy,z+.022),(.330,.066,.028),.003,1); k.m('steel','#c9ccd2'); [k.beam((cx-.150+i*.0231,cy+s*.036,z+.024),(cx-.150+i*.0231,cy+s*.041,z),.010,.003,up=(1,0,0)) for i in range(14) for s in (-1,1)]; lab(k,'chip',[('MEGA-THINK 28P',.42,.34,None),('SAME BRAIN AS THE SIM',.24,.74,None)],(cx,cy,z+.0364),.22,.040,'#1c1d21','#b9bcc2',px=700,n='z'); k.m('dark','#08080a'); k.turn([(0,.0003),(.006,.0003)],(cx-.152,cy,z+.0364),seg=12)
    k.m('steel','#cdd1d6'); k.rbox((.05,.115,z+.013),(.062,.024,.026),.0115,3); k.m('body','#1c1d21'); k.rbox((-.30,.245-.008,z+.010),(.034,.034,.020),.003,1); k.m('shine','#e02a24'); k.turn([(.010,0),(.010,.006),(0,.007)],(-.30,.237,z+.020),seg=16); k.m('steel','#cdd1d6'); [k.turn([(.019,0),(.019,.032),(.016,.035),(0,.0345)],(x,-.055+.0,z),seg=20) for x in (-.085,-.135)]
    for x,y,c in ((.245,.105,GREEN),(.245,.075,YEL),(.245,.045,YEL)): k.m('lens',c); k.rbox((x,y,z+.005),(.020,.011,.010),.002,1)
    k.m('body','#b89a6a'); [k.rbox((x,y,z+.004),(.016,.009,.008),.0015,1) for x,y in ((.12,.11),(.16,.11),(.12,.08),(.16,.08),(-.03,.15),(.0,.15),(.20,.15))]
def wire(k,a,b,c,h=.07,r=.0042):
    a,b=Vector(a),Vector(b); k.m('shine',c); k.pipe([a+Vector((0,0,.006)),a+Vector((0,0,h*.55)),a.lerp(b,.22)+Vector((0,0,h)),a.lerp(b,.78)+Vector((0,0,h)),b+Vector((0,0,h*.55)),b+Vector((0,0,.006))],r,7,sub=4); k.m('pin','#c9ccd2'); [k.cyl(tuple(q),tuple(q+Vector((0,0,.010))),.0026,.0026,6) for q in (a,b)]
SM=dict(size=512,shelf=256,ao_dist=.03); V=(-.7,-1.5,.75)
def single(id,fn,v=V,**kw):
    @thing(id,v,**{**SM,**kw})
    def f(): mats3(); k=S('b'); fn(k); return [k.build(sharp=42)]
single('circuit-led',led); single('circuit-resistor',resistor); single('circuit-capacitor',cap,(-.45,-1.5,.6)); single('circuit-button',button); single('circuit-knob',pot); single('circuit-buzzer',buzzer); single('circuit-battery',battery,(-.7,-1.5,.55),size=1024,shelf=384); single('circuit-lcd',lcd,(-.35,-1.3,1.15),size=1024,shelf=512)
@thing('circuit-motor',(-.5,-1.5,.55),parts=True,**{**SM,'shelf':384})
def a(): mats3(); k=S('body'); motor(k); return [k.build(sharp=42),prop()]
@thing('circuit-breadboard',(-.45,-1.3,1.1),size=2048,shelf=640,tris_max=5000,ao_dist=.05)
def a():
    """the first circuit anybody builds: battery, resistor, button, light"""
    mats3(); k=S('b'); X,R,RL,z=bread(k); at=lambda fn,x,y,zz=0,rz=0,**kw:(k.stack.append(Matrix.Translation((x,y,z+zz))@Matrix.Rotation(rz,4,'Z')),fn(k,**kw),k.stack.pop())
    at(resistor,X(9),R[3]); at(led,X(12),R[2]+G/2,rz=math.pi/2); at(button,X(19)+G/2,0); at(led,X(26),R[7]+G/2,rz=math.pi/2,c=GREEN); at(cap,X(3)+G/2,R[7])
    wire(k,(X(7),RL[1],z),(X(7),R[1],z),'#e0322a'); wire(k,(X(12),R[0],z),(X(17),R[1],z),'#f2b52a',.06); wire(k,(X(21),RL[0],z),(X(21),R[1],z),'#23262b'); wire(k,(X(23),R[6],z),(X(26),R[9],z),'#2e78e8',.06); wire(k,(X(2),RL[3],z),(X(2),R[9],z),'#3aa655',.05)
    k.stack.append(Matrix.Translation((.60,.02,0))@Matrix.Rotation(math.radians(0),4,'Z')); battery(k); k.stack.pop(); k.m('shine','#e0322a'); k.pipe([(.563,.02,.285),(.545,-.02,.33),(.47,-.10,.30),(.43,-.18,.17),(X(29),RL[1]+.002,z+.05),(X(29),RL[1],z+.006)],.0045,7,sub=5); k.m('shine','#23262b'); k.pipe([(.637,.02,.285),(.62,-.05,.335),(.50,-.16,.33),(.44,-.23,.19),(X(30),RL[0],z+.05),(X(30),RL[0],z+.006)],.0045,7,sub=5)
    return [k.build(sharp=42)]
@thing('circuit-board',(-.45,-1.3,1.1),size=2048,shelf=768,tris_max=4800,ao_dist=.05)
def a(): mats3(); k=S('b'); mcu(k); return [k.build(sharp=42)]
@thing('circuit-parts-tray',(-.4,-1.3,1.15),size=2048,shelf=640,tris_max=8000,ao_dist=.08)
def a():
    """all fourteen, in a wooden hobby tray"""
    mats3(); M('walnut',.45,var=.28,vs=16,stretch=(1,8,8)); k=S('b'); W,D,H,t=.94,.66,.075,.014; k.m('walnut','#8a5e38'); k.box(0,0,0,W,D,t); [k.rbox((0,s*(D/2-t/2),H/2),(W,t,H),.003,1) for s in (-1,1)]; [k.rbox((s*(W/2-t/2),0,H/2),(t,D,H),.003,1) for s in (-1,1)]
    k.m('matte','#2f4a44'); k.box(0,0,t,W-2*t,D-2*t,.002); k.m('walnut','#9a6c42'); [k.box(0,y,t,W-2*t,.009,H*.62) for y in (-.105,.105)]; [k.box(x,y,t,.009,.2,H*.62) for x,y in ((-.27,-.215),(-.09,-.215),(.09,-.215),(.27,-.215),(-.27,0),(-.09,0),(.09,0),(.27,0),(-.16,.215))]
    def put(fn,x,y,rz=0,**kw): k.stack.append(Matrix.Translation((x,y,t+.002))@Matrix.Rotation(rz,4,'Z')); fn(k,**kw); k.stack.pop()
    for i,c in enumerate((RED,GREEN,YEL,BLUE)): put(led,-.40+(i%2)*.075,-.255+(i//2)*.075,c=c)
    put(rgb,-.18,-.215); [put(resistor,.0,-.255+i*.040,rz=0,bands=b) for i,b in enumerate((('#f07a18','#f07a18','#5b2d12','#d8a520'),('#d8332a','#d8332a','#5b2d12','#d8a520'),('#5b2d12','#17181b','#f07a18','#d8a520')))]; [put(diode,.18,-.245+i*.055) for i in range(2)]; put(button,.36,-.215)
    put(cap,-.36,0); put(switch,-.18,0); put(pot,0,0); put(ldr,.18,0); put(npn,.36,0); put(buzzer,-.225,.205); put(motor,-.36,.215); 
    k.stack.append(Matrix.Translation((.16,.215,t+.002))@Matrix.Scale(.86,4)); lcd(k); k.stack.pop(); k.stack.append(Matrix.Translation((.0,0,0))); k.stack.pop()
    f=text([('CIRCUIT SIM   HOBBY PARTS',.56,.5,None)],900,90,'ci_tray.png',bg='#e8d9b8',fg='#3a2616'); M('lb_tray',.6,img=f); k.m('lb_tray'); y=-D/2-.0006; k.g+=1; k.face([(-.20,y,.018),(.20,y,.018),(.20,y,.058),(-.20,y,.058)],[(0,0),(1,0),(1,1),(0,1)])
    o=k.build(sharp=42); pr=prop(); pr.data.transform(Matrix.Translation((-.36,.215,t+.002))@Matrix.Translation(pr.location)); pr.location=(0,0,0); return [o,pr]
if __name__=='__main__': main('circ')
