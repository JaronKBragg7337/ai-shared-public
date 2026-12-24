# The Triangle: the teleport tool, and the stand it charges on. A hair-dryer-friendly wonder-tool: cream enamel, brass, dark walnut, a warm light inside.
# The barrel runs along Y, the mouth faces -Y, the hand holds it below. Its barrel line is x=0, z=BZ.
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from r_lib import *
BZ=.122; Y=Vector((0,1,0))
def shape(R,k,rc=.44,arc=9,ed=4):
    """a triangle with truly round corners (point up), blended with a circle: R = middle to flat side, k 0 round .. 1 triangle"""
    q=R*rc; o=[]; C=[(math.cos(t)*2*(R-q),math.sin(t)*2*(R-q),t) for t in (math.pi/2,math.pi/2+T/3,math.pi/2+2*T/3)]
    for i,(x,y,t) in enumerate(C):
        A=[(x+q*math.cos(t+math.radians(d)),y+q*math.sin(t+math.radians(d))) for d in [-60+120*j/(arc-1) for j in range(arc)]]; o+=A; X_,Y_,t2=C[(i+1)%3]; e=(X_+q*math.cos(t2-math.pi/3),Y_+q*math.sin(t2-math.pi/3)); o+=[(lerp(A[-1][0],e[0],j/ed),lerp(A[-1][1],e[1],j/ed)) for j in range(1,ed)]
    r=[]
    for x,y in o: a=math.atan2(y,x); r.append((lerp(math.cos(a)*R,x,k),lerp(math.sin(a)*R,y,k)))
    return r
def tri(a,R,k): return max((x*math.cos(a)+y*math.sin(a)) for x,y in shape(R,k)) if k>.6 else R*(1+k*.12)
def ring(y,R,k,rc=.44): return [Vector((x,y,BZ+z)) for x,z in shape(R,k,rc)]
def tool(enamel,wood,metal,glow,band):
    M('enamel',.16); M('walnut',.38,var=.20,vs=38,stretch=(7,1.1,7),var2=(tuple(v*.45 for v in hx(wood)),.50,.72,11)); M('walnutv',.38,var=.20,vs=38,stretch=(6,6,1.0),var2=(tuple(v*.45 for v in hx(wood)),.50,.72,9)); M('brass',.20,1,var=.04,vs=70); M('glowh',.3,emit=1); M('glowm',.35,emit=.55); M('glowi',.3,emit=1)
    k=S('gun_body'); 
    # enamel body: round at the back, easing into a triangle toward the mouth
    pr=[(.0985,.004,0),(.0980,.012,0),(.0950,.0205,0),(.0880,.0268,.05),(.0760,.0312,.12),(.058,.0338,.22),(.038,.0340,.32),(.018,.0325,.40),(.004,.0300,.46),(-.006,.0272,.50),(-.0085,.0255,.50),(-.0085,.0200,.50)]
    k.m('enamel',enamel); k.grid([ring(y,R,t) for y,R,t in pr],cv=True,look=lambda i,j:('brass',hx(metal)) if i<1 else ('enamel',hx(enamel)),cap=(True,False))
    for y,R,t,h in ((.0720,.0318,.14,.0036),(.0010,.0296,.47,.0045)): k.m('brass',metal); k.grid([ring(y+d,R+o,t) for d,o in ((-h*.5,-.001),(-h*.5,.0014),(-h*.2,.0024),(h*.2,.0024),(h*.5,.0014),(h*.5,-.001))],cu=True,cv=True)
    # walnut tail cap with a brass button
    k.m('walnut',wood); k.turn([(.0212,.0925),(.0218,.0960),(.0205,.1040),(.0150,.1100),(.0085,.1122),(0,.1125)],(0,0,BZ),Y,28); k.m('brass',metal); k.turn([(.0072,.1110),(.0072,.1140),(.0050,.1156),(0,.1158)],(0,0,BZ),Y,16)
    # the light chamber: glowing core seen between three brass rails
    k.m('glowm',glow); k.turn([(.0135,-.006),(.0165,-.012),(.0172,-.026),(.0165,-.040),(.0135,-.046)],(0,0,BZ),Y,20); 
    for i in range(3): a=math.pi/2+i*T/3; p=Vector((math.cos(a),0,math.sin(a))); k.m('brass',metal); k.pipe([Vector((0,-.006,BZ))+p*.0205,Vector((0,-.047,BZ))+p*.0205],.0022,6)
    k.turn([(.0120,-.0445),(.0230,-.0445),(.0245,-.0465),(.0230,-.0500),(.0190,-.0515)],(0,0,BZ),Y,24)
    # horn: brass outside, opening to a triangle, warm light down inside
    ho=[(-.0490,.0170,.10),(-.056,.0172,.25),(-.068,.0190,.50),(-.082,.0228,.75),(-.096,.0282,.92),(-.107,.0338,1),(-.1135,.0378,1),(-.1165,.0392,1),(-.1185,.0386,1),(-.1183,.0370,1)]; hi=[(-.1183,.0370,1),(-.1130,.0352,1),(-.104,.0305,1),(-.092,.0245,.95),(-.080,.0200,.85),(-.070,.0170,.7),(-.066,.0060,.5)]
    k.grid([ring(y,R,t) for y,R,t in ho],cv=True); gl=[hx('#5a2c08'),hx('#b8660c'),hx('#ef9a1c'),hx('#ffbe3c'),hx('#ffdc80'),hx('#fff2cc')]
    k.grid([ring(y,R,t) for y,R,t in hi],cv=True,cap=(False,True),look=lambda i,j:('brass',hx(metal)) if i<1 else ('glowi',(1,1,1)))
    for r in (.030,.0215): k.m('brass',metal); y=-.1085 if r>.025 else -.094; k.pipe(ring(y,r*.985,1),.0011,5,closed=True)
    # sight: a little open triangle on top, a round window on each side with a heartbeat in it
    top=lambda y:BZ+interp([-.006,.018,.058,.095],[.0360,.0415,.0392,.0205],y); z=top(.040); k.m('brass',metal); k.rbox(Vector((0,.040,z-.0015)),(.010,.034,.006),.002,2); t=[Vector((math.cos(a)*r,.030,z+.0105+math.sin(a)*r)) for a,r in [(math.pi/2+i*T/3+o,.0115 if o==0 else .0095) for i in range(3) for o in (-.35,0,.35)]]; k.pipe(t,.0015,6,closed=True)
    for s in (-1,1):
        n=Vector((s*math.cos(math.radians(24)),0,-math.sin(math.radians(24)) if 0 else math.sin(math.radians(24)))).normalized(); 
        a=math.radians(24); c=Vector((s*math.cos(a)*tri(a,.0338,.27)*.955,.042,BZ+math.sin(a)*tri(a,.0338,.27)*.955)); k.m('brass',metal); k.turn([(.0165,-.004),(.0172,.0030),(.0160,.0046),(.0142,.0046),(.0138,.0030)],c,n,28); k.m('gloss','#12242a'); k.turn([(.0140,.0032),(.007,.0038),(0,.0040)],c,n,24)
        u=Vector((0,-1,0)); v=n.cross(u); v=v if v.z>0 else -v; k.m('glowh',glow); W=[(-.0115,0),(-.0055,0),(-.0038,.0022),(-.0022,0),(-.0010,-.0020),(.0008,.0072),(.0028,-.0058),(.0042,0),(.0062,.0014),(.0078,0),(.0115,0)]; pt=[c+n*.0044+u*x*-s*-1+v*y for x,y in W]; k.pipe(pt,.00065,4)
    # grip: walnut, leaned back, swells for the palm, soft dips for the fingers
    ax=Vector((0,.30,-1)).normalized(); fr=Vector((0,-1,-.30)).normalized(); g0_=Vector((0,.034,BZ-.022)); G=[]; L=.092; N_=22
    for i in range(N_+1):
        t=i/N_; c=g0_+ax*(t*L); d=interp([0,.10,.30,.60,.88,1],[.0235,.0190,.0180,.0200,.0185,.0205],t); w=interp([0,.10,.35,.65,.9,1],[.0165,.0135,.0142,.0155,.0140,.0155],t); R=[]
        for j in range(24):
            a=j/24*T; ca,sa=math.cos(a),math.sin(a); f=.0017*math.cos(t*T*3.1+.4)*max(0,sa)**2*ss(.12,.24,t)*ss(.98,.85,t); q=2.35; m=(abs(ca)**q+abs(sa)**q)**(-1/q); R.append(c+Vector((ca*m*w,0,0))+fr*(sa*m*(d+f)))
        G.append(R)
    k.m('walnutv',wood); k.grid(G,cv=True,cap=(True,True)); k.m('brass',metal)
    e=g0_+ax*L; bt=lambda r,o,ww=1:[e+ax*o+Vector((math.cos(a)*(abs(math.cos(a))**2.35+abs(math.sin(a))**2.35)**(-1/2.35)*.0155*r,0,0))+fr*(math.sin(a)*(abs(math.cos(a))**2.35+abs(math.sin(a))**2.35)**(-1/2.35)*.0205*r) for a in [j/24*T for j in range(24)]]
    k.grid([bt(1.0,-.002),bt(1.10,-.001),bt(1.12,.002),bt(1.10,.0055),bt(.96,.0078),bt(.4,.0088)],cv=True,cap=(True,True)); k.grid([bt(1.02,-L*.925),bt(1.04,-L*.915),bt(1.04,-L*.89),bt(1.02,-L*.88)],cv=True) if 0 else None
    for s in (-1,1):   # triangle inlay on the grip
        c=g0_+ax*(L*.50)+Vector((s*.0152,0,0)); T3_=[c+fr*(math.cos(a)*.0085)-ax*(math.sin(a)*.0085) for a in (math.pi/2,math.pi/2+T/3,math.pi/2+2*T/3)]; k.pipe(T3_,.0011,5,closed=True)
    # button lever: a cream paddle, no trigger guard
    k.m('enamel',band); p0=Vector((0,.008,BZ-.0285)); k.pipe([p0+Vector((0,.004,.004)),p0+Vector((0,-.001,-.006)),p0+Vector((0,.002,-.018)),p0+Vector((0,-.003,-.029))],[.0050,.0062,.0068,.0048],10,sub=4,ratio=.55,up=(0,1,.1)); k.m('brass',metal); k.pipe([p0+Vector((-.008,.004,.0045)),p0+Vector((.008,.004,.0045))],.0034,8)
    # charge pins under the tail
    b=paint(k.build(sharp=42),lambda p,n,c:mix(gl[min(4,int(u))],gl[min(5,int(u)+1)],u%1) if (u:=5*ss(-.1183,-.074,p.y))<5 else gl[5],['glowi']); r=S('gun_ring'); r.m('brass',metal); yy=-.026
    A=[(-.0050,.0222,0),(-.0056,.0236,.35),(-.0050,.0300,1),(-.0030,.0322,1),(.0030,.0322,1),(.0050,.0300,1),(.0056,.0236,.35),(.0050,.0222,0)]; r.grid([ring(yy+y,R,t,.36) for y,R,t in A],cu=True,cv=True,look=lambda i,j:('brass',hx(metal)) if i!=3 else ('enamel',hx(enamel)))
    for i in range(3): a=math.pi/2+i*T/3; p=Vector((0,yy,BZ))+Vector((math.cos(a),0,math.sin(a)))*.0455; r.m('glowh',glow); r.pipe([p+Vector((0,-.0062,0)),p+Vector((0,-.0050,0)),p+Vector((0,.0050,0)),p+Vector((0,.0062,0))],[.0030,.0044,.0044,.0030],10)
    return [b,r.build((0,yy,BZ))]
def lean(obs):
    return obs
V=[(-1.3,-1.0,.35),(-.35,-1.5,.15),(1.3,.9,.4)]; KW=dict(parts=True,centre=False,ground=False,size=1024,shelf=640,ao_dist=.04,views=V)
def pose(id,obs): shot(SITE+'assets/thumb/%s.webp'%id,obs,(-1.15,-1.15,.28),1.12,dark=.35,expo=.65)
def tl(id): note(id,barrel_z=BZ,ring_origin=[0,-.026,BZ],mouth=[0,-.1185,BZ],grip=[0,.050,.070],lever=[0,.008,BZ-.047])
@item('triangle-cream',thumb=pose,**KW)
def a(): tl('triangle-cream'); return tool('#f3e8d0','#5b331c','#d9a441','#ffb347','#d9562f')
@item('triangle-midnight',thumb=pose,**KW)
def a(): tl('triangle-midnight'); return tool('#1d4a4c','#7a4a28','#d98a5a','#ffc46a','#f3e8d0')
@item('triangle-stand',thumb=th((-.75,-1.4,.42),1.1,dark=.3,expo=.6),views=V,size=1024,shelf=512,ao_dist=.06,centre=False)
def a():
    # the tool lies across it, side on, with a lit doorway behind
    wood='#5b331c'; metal='#d9a441'; M('enamel',.16); M('walnut',.38,var=.20,vs=38,stretch=(1.1,7,7),var2=(tuple(v*.45 for v in hx(wood)),.50,.72,11)); M('brass',.20,1,var=.04,vs=70); M('glowh',.3,emit=1); M('felt',.96,var=.12,vs=500); HZ=.150; Y0=.004
    k=S('stand'); top=lambda R,z:[Vector((x,-y,z)) for x,y in shape(R,1,.34,11,5)]
    k.m('walnut',wood); k.grid([top(.076,0),top(.0800,.0020),top(.0805,.006),top(.0805,.0105),top(.0800,.0110),top(.0800,.019),top(.0770,.0232),top(.0700,.0240),top(.0680,.0215)],cv=True,cap=(True,False),look=lambda i,j:('brass',hx(metal)) if i==2 else ('walnut',hx(wood))); k.m('felt','#27555a'); k.grid([top(.0680,.0215),top(.010,.0215)],cv=True,cap=(False,True))
    def loop(off,r=.026):   # rounded triangle in the XZ plane
        P=[(-.112+off*1.6,.034+off),(0,.282-off*2.2),(.112-off*1.6,.034+off)]; o=[]
        for i in range(3):
            a,b,d=[Vector((*P[(i+q)%3],0)) for q in (-1,0,1)]
            for q in range(8): t=q/7; u=(a-b).normalized()*r*1.4; v=(d-b).normalized()*r*1.4; w=b+u*(1-t)**2+v*t**2; o.append(Vector((w.x,.058,w.y)))
        return o
    k.m('brass',metal); k.pipe(loop(0),.0068,10,closed=True,sq=3); k.m('glowh','#ffb347'); k.pipe(loop(.0066),.0026,6,closed=True); k.m('walnut',wood); [k.rbox(Vector((s*.060,.058,.0275)),(.036,.024,.014),.005,2) for s in (-1,1)]
    for x,r in ((-.060,.0205),(.086,.0300)):   # two brass forks lined with felt: one under the horn, one under the tail
        zb=HZ-r-.004; k.m('brass',metal); k.turn([(.015,.021),(.015,.0245),(.009,.0275),(.0050,.034),(.0044,.06),(.0044,zb-.012),(.0075,zb-.006),(.0075,zb)],(x,Y0,0),(0,0,1),16)
        P=[Vector((x,Y0+math.cos(a)*(r+.0045),HZ+math.sin(a)*(r+.0045))) for a in [math.radians(d) for d in range(200,341,14)]]; k.pipe(P,[.0036]+[.0046]*(len(P)-2)+[.0036],8,ratio=1); [k.ball(p,(.0066,.0056,.0056),10,7) for p in (P[0],P[-1])]; k.m('felt','#27555a'); k.pipe([Vector((x,Y0+math.cos(a)*(r+.0012),HZ+math.sin(a)*(r+.0012))) for a in [math.radians(d) for d in range(206,335,16)]],.0020,6)
    k.m('enamel','#f3e8d0'); k.turn([(.0115,.0215),(.0115,.0285),(.0095,.0310),(0,.0315)],(0,-.088,0),(0,0,1),20); k.m('glowh','#ffb347'); k.turn([(.0140,.0217),(.0140,.0232),(.0120,.0232)],(0,-.088,0),(0,0,1),24)
    M('cord',.9,var=.3,vs=900); k.m('cord','#d9562f'); k.pipe([Vector(p) for p in ((.040,.076,.010),(.055,.098,.006),(.095,.108,.0035),(.128,.085,.0035),(.118,.045,.0035),(.135,.010,.0035),(.160,.006,.0035))],.0030,7,sub=5)
    note('triangle-stand',tool_at=[0,Y0,round(HZ-BZ,4)],tool_turn_z_deg=-90,why='turn the tool -90 degrees about Z, put its 0,0,0 here: it rests on both forks, mouth toward -X'); return [k.build(sharp=42)]
def fit():
    reset(); gpu(); stdmats(); g=tool('#f3e8d0','#5b331c','#d9a441','#ffb347','#d9562f'); s=ITEMS['triangle-stand'][0](); p=posed(g,(0,.004,.150-BZ),rz=-90); shot(TMP+'/look_fit.jpg',p+s,(-.5,-1.5,.35),res=900)
if '--' in sys.argv and 'fit' in sys.argv: fit()
elif __name__=='__main__': run()
