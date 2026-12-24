# Two electric kick scooters. Front toward -Y, wheels touch z=0, the middle of the wheelbase is 0,0. Sizes after a common commuter: 1.2 long, bars 1.1 to 1.2 high.
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from r_lib import *; from r_bikes import fender; ITEMS.clear()
X=Vector((1,0,0))
def tire(name,c,R,w,rim,hub,motor=False,seg=40,accent='#c4c7ca'):
    k=S(name); c=Vector(c); h=w/2; ri=R*.60
    k.turn([(ri,-h*.80),(R*.80,-h*1.0),(R*.93,-h*.84),(R*.985,-h*.52),(R*.985,-h*.44),(R*.955,-h*.40),(R*.955,-h*.30),(R,-h*.25),(R,h*.25),(R*.955,h*.30),(R*.955,h*.40),(R*.985,h*.44),(R*.985,h*.52),(R*.93,h*.84),(R*.80,h*1.0),(ri,h*.80)],c,X,seg,look=lambda i,j:('rubber',hx('#19191b')))
    P=lambda a,r,x:c+Vector((x,math.cos(a)*r,math.sin(a)*r))
    k.m('satin',rim); k.turn([(ri,-h*.80),(ri*1.05,-h*.86),(ri*.97,-h*.90),(ri*.86,-h*.70),(ri*.86,h*.70),(ri*.97,h*.90),(ri*1.05,h*.86),(ri,h*.80)],c,X,seg)
    if motor:
        k.m('satin',hub); k.turn([(ri*.87,-h*.62),(ri*.80,-h*.74),(ri*.30,-h*.84),(ri*.24,-h*1.02),(0,-h*1.02)],c,X,seg); k.turn([(ri*.87,h*.62),(ri*.80,h*.74),(ri*.30,h*.84),(ri*.24,h*1.02),(0,h*1.02)],c,X,seg)
        for s in (-1,1):
            k.m('satin',accent); k.turn([(ri*.62,h*.775),(ri*.62,h*.80),(ri*.56,h*.812),(ri*.56,h*.79)],c,X*s,28); k.m('steel','#b9bcc0'); [k.turn([(.0045,0),(.0040,.003),(0,.003)],P(i/6*T,ri*.72,s*h*.755),X*s,6) for i in range(6)]
    else:
        k.m('satin',hub); k.turn([(0,-h*1.02),(ri*.26,-h*1.02),(ri*.30,-h*.80),(ri*.30,h*.80),(ri*.26,h*1.02),(0,h*1.02)],c,X,18)
        for i in range(6):
            a=i/6*T; b=a+.32; k.m('satin',rim); k.pipe([P(a,ri*.24,0),P(lerp(a,b,.35),ri*.52,0),P(b,ri*.90,0)],[h*.46,h*.40,h*.52],8,ratio=.62,up=X,sq=3,sub=2) if 0 else k.pipe([P(a,ri*.24,0),P(lerp(a,b,.4),ri*.56,0),P(b,ri*.90,0)],[.0125,.0100,.0125],8,ratio=1.35,up=X,sq=3)
    k.m('steel','#b9bcc0'); k.cyl(c-X*(h+.030),c+X*(h+.030),.0055,seg=8); return k.build(c)
def scooter(id,R,base,col,acc,mat,rubber,glow,tilt=14.5,decktop=.158,W=.172,trim='#c4c7ca',top=1.13,hub='#2b2d31',grip='#1c1c1e',edge=None):
    F=Vector((0,-base/2,R)); B=Vector((0,base/2,R)); ha=math.radians(90-tilt); da=Vector((0,math.cos(ha),math.sin(ha))); pe=Vector((0,math.sin(ha),-math.cos(ha))); O=F+pe*.012+da*(R+.105); HT=O+da*.055; HB=O-da*.055; k=S('body'); w=W/2; tw=.052; hh=.062; edge=edge or trim
    # deck: one smooth tray, tapering into the neck in front and the rear arms behind
    y0,y1=F.y+R+.125,B.y-R-.030; G=[]; n=16
    sec=lambda y,ww,zt,h,q=5:[Vector((math.copysign(abs(math.cos(a))**(2/q),math.cos(a))*ww,y,zt-h/2+math.copysign(abs(math.sin(a))**(2/q),math.sin(a))*h/2)) for a in [(j+.5)/20*T for j in range(20)]]
    for i in range(n+1): t=i/n; y=lerp(y0-.045,y1+.055,t); G.append(sec(y,w*interp([0,.10,.21,.27,.76,.82,.94,1],[.34,.70,.98,1,1,.99,.80,.52],t),decktop+.012*ss(.12,0,t),hh*interp([0,.12,.9,1],[.9,1,1,.75],t)))
    k.m(mat,col); k.grid(G,cv=True,cap=(True,True),look=lambda i,j:(mat,hx(col)) if not j in(0,9,10,19) or 0 else (mat,hx(col)))
    # rubber mat with ribs
    m=[]; L0,L1=y0+.028,y1-.004; N_=26
    for i in range(N_+1): t=i/N_; y=lerp(L0,L1,t); ww=(w-.012)*interp([0,.06,.94,1],[.80,1,1,.86],t); m.append([Vector((x*ww,y,decktop+dz)) for x,dz in ((-1,-.004),(-1,.0028),(-.96,.0045),(.96,.0045),(1,.0028),(1,-.004))])
    k.m('rubber',rubber); k.grid(m,cv=True,cap=(True,True)); 
    for i in range(9): y=lerp(L0+.05,L1-.05,i/8); k.m('rubber',rubber); k.rbox(Vector((0,y,decktop+.0052)),(W-.060,.012,.0032),.0014,1)
    q=Vector((0,(L0+L1)/2,decktop+.0074)); k.m('satin',acc)     # the triangle on the deck
    tri=lambda r,z:[q+Vector((r*math.cos(a),r*math.sin(a),z)) for a in (-math.pi/2,-math.pi/2+T/3,-math.pi/2+2*T/3)]
    A_,B_=tri(.052,0),tri(.034,0); [k.poly([A_[i],A_[(i+1)%3],B_[(i+1)%3],B_[i]],toward=q+Vector((0,0,1))) for i in range(3)]
    # light strips along both sides
    for s in (-1,1): k.m('satin',edge); k.rbox(Vector((s*(w-.0015),(L0+L1)/2,decktop-.030)),(.007,(L1-L0)*.90,.020),.003,1); k.m('glow',glow); k.rbox(Vector((s*(w+.0015),(L0+L1)/2,decktop-.030)),(.004,(L1-L0)*.86,.008),.0015,1)
    # neck and head
    k.m(mat,col); nb=Vector((0,y0-.028,decktop-.024)); k.pipe([Vector((0,y0+.05,decktop-.030)),nb,nb.lerp(O,.45)+Vector((0,.018,-.012)),O.lerp(nb,.10)],[.044,.044,.038,.034],14,sub=4,sq=3.4,ratio=.92,up=(0,1,.0) if 0 else (0,0,1))
    k.pipe([HB,HB+da*.004,HB+da*.012,HT-da*.012,HT-da*.004,HT],[.027,.031,.0315,.0315,.031,.027],18); k.m('satin',acc); k.pipe([HT-da*.016,HT-da*.010],.0322,18)
    # rear arms, mudguard, light, stand
    for s in (-1,1): k.m(mat,col); k.pipe([Vector((s*.052,y1+.030,decktop-.030)),Vector((s*(tw+.006),y1+.080,decktop-.034)),B+Vector((s*(tw+.006),-.030,.004)),B+Vector((s*(tw+.006),.018,0))],[.020,.0185,.0170,.0150],10,sub=3,ratio=.55,up=X); k.m('satin',acc); k.turn([(.0155,0),(.0155,.007),(.012,.010),(0,.010)],B+X*s*(tw+.012),X*s,14)
    fender(k,B,R+.016,.078,-8,142,mat,col); a=math.radians(6); p=B+Vector((0,math.cos(a)*(R+.028),math.sin(a)*(R+.028)))
    k.m('glow','#ff3a24'); k.rbox(p,(.052,.012,.018),.004,2,Matrix.Rotation(a,4,'X')); [k.pipe([B+Vector((s*(tw+.004),0,.0)),B+Vector((s*.037,math.cos(1.05)*(R+.012),math.sin(1.05)*(R+.012)))],.0042,6) for s in (-1,1) if not k.m('steel',trim) is None]
    k.m('steel',trim); k.pipe([Vector((w-.02,-.02,decktop-.060)),Vector((w+.018,.035,decktop-.075)),Vector((w+.030,.075,decktop-.080))],[.0055,.005,.0045],7)
    bd=k.build(); k=S('steer')
    # fork
    k.m(mat,col); cr=F+pe*.012+da*(R+.034); k.pipe([HB,cr],[.024,.026],14); k.rbox(cr,(tw*2+.034,.044,.030),.012,2,Matrix.Rotation(math.radians(-tilt),4,'X'))
    for s in (-1,1): k.pipe([cr+X*s*tw,cr.lerp(F,.5)+X*s*(tw+.003),F+X*s*(tw+.004)+da*.01,F+X*s*(tw+.004)-da*.012],[.0165,.0155,.0145,.0110],10,ratio=1.35,sub=2,up=(0,1,0)); k.m('satin',acc); k.turn([(.0135,0),(.0135,.006),(.010,.009),(0,.009)],F+X*s*(tw+.0165),X*s,14); k.m(mat,col)
    fender(k,F,R+.014,.074,62,186,mat,col)
    # stem, folding latch, bars
    tz=lambda z:HT+da*((z-HT.z)/da.z); S0,S1=HT,tz(top-.030); k.m(mat,col); k.pipe([HT+da*.001,HT+da*.006,HT+da*.040,HT+da*.046],[.029,.0325,.0325,.0285],16); k.m('satin',acc); k.pipe([HT+da*.030+Vector((0,.030,0)),HT+da*.052+Vector((0,.048,0)),HT+da*.112+Vector((0,.030,0))],[.0085,.0105,.0075],8,sub=3,ratio=.6,up=X)
    k.m(mat,col); k.pipe([HT+da*.044,HT+da*.10,S1-da*.08,S1],[.0255,.0225,.0215,.0215],16); c=tz(top); bar=[(0,0,0),(.05,0,0),(.12,-.004,.003),(.20,.010,.004),(.268,.036,.000)]; R_=[c+Vector(p) for p in bar]; L=[Vector((-p.x,p.y,p.z)) for p in R_[::-1]]+R_[1:]; k.m('satin','#232326'); k.pipe(L,.0125,10,sub=3); k.rbox(c-da*.012,(.060,.052,.058),.016,3,Matrix.Rotation(math.radians(-tilt),4,'X'))
    # screen that looks at you
    sc=c+Vector((0,.010,.030)); Q=Matrix.Rotation(math.radians(24),4,'X'); k.m('gloss','#0d0f12'); k.rbox(sc,(.078,.056,.016),.0075,3,Q); M3=lambda x,y,z:sc+Q.to_3x3()@Vector((x,y,z)); k.m('glow',glow); arc=lambda r0,r1,a0,a1,z:[k.poly([M3(math.cos(a)*r+(-.012),math.sin(a)*r-.002,z) for a,r in ((lerp(a0,a1,i/12),r0),(lerp(a0,a1,(i+1)/12),r0),(lerp(a0,a1,(i+1)/12),r1),(lerp(a0,a1,i/12),r1))],toward=M3(0,0,1)) for i in range(12)]; arc(.0155,.0185,-.6,3.74,.0084); k.m('glow','#fff3dc'); [k.poly([M3(x0,y0_,.0084),M3(x1,y0_,.0084),M3(x1,y1_,.0084),M3(x0,y1_,.0084)],toward=M3(0,0,1)) for x0,x1,y0_,y1_ in ((-.0165,-.0075,-.0055,-.0035),(-.0165,-.0075,.0015,.0035),(-.0095,-.0075,-.0045,.0025),(.012,.030,.006,.009),(.012,.025,-.001,.002),(.012,.028,-.008,-.005))]
    for s in (-1,1):
        a,b=[Vector((s*p.x,p.y,p.z)) for p in (R_[-1].lerp(R_[-2],1.55) if 0 else R_[-2].lerp(R_[-1],-.55),R_[-1])]; k.m('rubber',grip); g=[a.lerp(b,t) for t in (0,.03,.06,.35,.7,.92,.97,1.03)]; g=[p+Vector((0,-.006*math.sin(min(1,i/7)*math.pi),0)) for i,p in enumerate(g)]; k.pipe(g,[.015,.0185,.0165,.0172,.0165,.0168,.019,.015],12); k.m('satin',acc); k.pipe([a.lerp(b,-.05),a.lerp(b,.0)],.0165,12)
    GR=Vector((-(R_[-2].lerp(R_[-1],.25)).x,(R_[-2].lerp(R_[-1],.25)).y-.004,R_[-1].z+.002))
    l=c+Vector((.155,.0,.002)); k.m('satin','#232326'); k.rbox(l,(.030,.034,.030),.008,2); k.m('steel',trim); k.pipe([l+Vector((0,-.018,-.004)),l+Vector((.030,-.042,-.010)),l+Vector((.105,-.036,-.012))],[.007,.008,.006],7,sub=4,ratio=.6); r=c+Vector((-.150,.002,.0)); k.m('satin','#232326'); k.rbox(r,(.030,.036,.032),.008,2); k.m('satin',acc); k.rbox(r+Vector((-.012,.020,-.008)),(.018,.020,.010),.004,2)
    bl=c+Vector((.098,.002,.014)); k.m('steel','#c9a24a'); k.turn([(.019,0),(.019,.004),(.016,.012),(.008,.017),(0,.018)],bl,(0,.2,1),14)
    # headlight, cable, bag hook
    h=tz(top-.105)+pe*-.024; k.m('satin','#232326'); fw=Vector((0,-1,-.06)).normalized(); up=da; tr=lambda r,d,rd=0:[h+X*(r*math.cos(a))+up*(r*math.sin(a))+fw*d for a in [math.pi/2+i*T/3+o for i in range(3) for o in (-.34,-.12,.12,.34)]]
    k.grid([tr(.020,-.016),tr(.036,.004),tr(.036,.014),tr(.032,.018)],cv=True,cap=(True,True)); k.m('glow','#fff0cc'); k.grid([tr(.029,.0172),tr(.027,.0198),tr(.010,.0215)],cv=True,cap=(False,True))
    k.m('rubber','#19191b'); k.pipe([l+Vector((-.012,-.010,-.012)),c+Vector((.070,-.070,-.09)),tz(.80)+Vector((.022,-.045,0)),tz(.48)+Vector((.026,-.028,0)),cr+Vector((.026,.020,.02))],.0034,6,sub=5); k.m('satin',acc); k.pipe([tz(.72)-pe*-.020,tz(.72)+pe*.052+Vector((0,0,-.004)),tz(.72)+pe*.060+Vector((0,0,.022))],.0048,6,sub=3)
    st=k.build(O); note(id,ride=dict(type='scooter',deck=round(decktop+.0045,3),bars=[round(v,3) for v in GR],wheel_r=R,base=base,steer_tilt=tilt),steer_origin=[round(v,3) for v in O],axle_f=[round(v,3) for v in F],axle_r=[round(v,3) for v in B])
    return [bd,st,tire('wheel_f',F,R,.058 if R<.12 else .066,trim,hub),tire('wheel_r',B,R,.058 if R<.12 else .066,trim,hub,motor=True,accent=acc)]
V=[(-1.4,-.75,.45),(1.2,-1.2,.35),(-.8,1.3,.7)]; KW=dict(parts=True,centre=False,size=1024,shelf=512,ao_dist=.2,views=V)
@item('scooter-ember',thumb=th((-1.45,-.85,.42)),**KW)
def a(): return scooter('scooter-ember',.108,.90,'#f1e7d3','#e2622a','paint','#3b2a22','#ffb45a',trim='#c9a24a',hub='#33302e',grip='#7a4322',edge='#c9a24a')
@item('scooter-night',thumb=th((-1.35,-.95,.42)),**KW)
def a(): return scooter('scooter-night',.127,.94,'#1f3040','#58cdb8','satin','#15181c','#7df3dc',tilt=15.5,decktop=.172,W=.180,trim='#8f979f',top=1.17,hub='#1c2026',edge='#121a22')
if __name__=='__main__': run()
