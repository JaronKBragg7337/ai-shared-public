# Skateboards, a cruiser, a helmet, a set of wheels, skate shoes. Front (nose) toward -Y.
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from r_lib import *
def deck(k,L=.80,W=.2032,kick=(.243,.248),ang=(23,22),conc=.0085,z=.0795,th=.0112,art='deck_doorway',taper=0,n=46,ply=('#d9b98a','#b5452e','#d9b98a')):
    """a 7-ply deck: wheelbase flat, nose and tail bent up on a radius, sides cupped. returns height(y) of its underside"""
    ya,yb=-L/2,L/2; m=8
    def rise(y):
        for s,(st,a) in ((-1,(kick[0],ang[0])),(1,(kick[1],ang[1]))):
            d=y*s-st
            if d>0: R=.115; am=math.radians(a); dl=R*am; return R*(1-math.cos(min(d,dl)/R))+max(0,d-dl)*math.tan(am)
        return 0
    def half(y):
        e=.118; w=W/2*(1-taper*ss(-.1,-L/2,y)-taper*.8*ss(.05,L/2,y)); d=min(y-ya,yb-y)
        return w if d>=e else w*max(0,1-((e-d)/e)**2.35)**(1/2.1)
    ys=[]; 
    for i in range(n): t=i/(n-1); u=2*t-1; ys.append(math.copysign(abs(u)**1,u)*L/2 if abs(u)<.70 else math.copysign(.70+.30*math.sin((abs(u)-.70)/.30*math.pi/2),u)*L/2)
    cup=lambda x,y:conc*(abs(x)/(W/2))**2.2*(1-.55*ss(kick[0]-.03,L/2-.05,abs(y)))
    top=[];bot=[];edge=[]
    for y in ys:
        w=max(half(y),1e-4); r=rise(y); f=lambda x,dz:(x,y,z+r+cup(x,y)+dz)
        top.append([f(w*(2*j/m-1)*.985,th) for j in range(m+1)]); bot.append([f(w*(2*j/m-1)*.985,0) for j in range(m+1)])
    U=lambda i,j:(j/m,1-(ys[i]+L/2)/L)
    def Uw(i,j): return (.5+(top[i][j][0])/W,1-(ys[i]-ya)/L)
    k.m('art'); k.grid(bot,uv=lambda i,j:(1-Uw(i,j)[0],Uw(i,j)[1])); k.m('grip','#29292b'); k.grid(top)
    for s,j in ((-1,0),(1,m)):
        E=[]
        for i,y in enumerate(ys):
            b,t=Vector(bot[i][j]),Vector(top[i][j]); o=Vector((s*max(half(y),0)*.015+s*.0006,0,0)); E.append([b,b.lerp(t,.12)+o,b.lerp(t,.38)+o,b.lerp(t,.62)+o,b.lerp(t,.88)+o,t])
        k.grid(E,look=lambda i,j:('ply',hx(ply[0 if j in(0,1) else 1 if j==2 else 2])))
    return lambda y:z+rise(y)
def truck(k,y,s,zu,ax,hw,col='#b9bcc0',bush='#e08a2e',bolt='#2a2a2c',topz=None):
    """one truck at y; s=-1 front (kingpin faces the middle)"""
    k.m('alu',col); k.rbox((0,y,zu-.004),(.053,.080,.008),.003,2); k.rbox((0,y+s*.012,zu-.011),(.036,.040,.010),.005,2)
    q=[Vector((x,y+dy,ax+dz)) for x,dy,dz in ((-hw,0,0),(-hw*.62,0,.001),(-hw*.30,-s*.004,.007),(0,-s*.008,.012),(hw*.30,-s*.004,.007),(hw*.62,0,.001),(hw,0,0))]; k.pipe(q,[.0078,.0088,.0125,.0160,.0125,.0088,.0078],10,sub=2)
    k.pipe([(0,y+s*.004,ax+.012),(0,y+s*.018,ax+.026),(0,y+s*.026,zu-.012)],[.011,.009,.007],8,sub=2)
    a=Vector((0,-s*.42,-1)).normalized(); c=Vector((0,y-s*.004,zu-.010)); k.m('urethane',bush); k.turn([(0,0),(.0125,0),(.0142,.004),(.0125,.010),(.0100,.011)],c,a,12); k.turn([(.0100,.022),(.0128,.023),(.0132,.028),(.0105,.033),(0,.033)],c,a,12); k.m('steel','#c9ccd0'); k.turn([(0,.033),(.0115,.033),(.0115,.0352),(.0055,.0352),(.0055,.041),(0,.041)],c,a,10)
    k.m('steel','#c4c7ca'); k.cyl((-hw-.037,y,ax),(hw+.037,y,ax),.0040,seg=8)
    if topz:
        for i,x in enumerate((-.0205,.0205)):
            for dy in (-.027,.027): k.m('steel','#d8a53c' if (i==0 and dy*s>0) else bolt); k.turn([(.0048,-.001),(.0048,.0007),(.0030,.0013),(0,.0013)],(x,y+dy,topz),(0,0,1),8); k.cyl((x,y+dy,zu-.013),(x,y+dy,zu-.006),.0042,seg=6)
def wheel(name,c,r,w,col,out=1,core='#f4efe4',lean=None,bear='#c8322a',k=None,nut=True,sg=28):
    """a urethane wheel with its bearing; out=+1 when its outside faces +X"""
    own=k is None; k=k or S(name); h=w/2; k.m('urethane',col); s=out
    k.turn([(r*.50,-h*.86),(r*.62,-h*.98),(r*.80,-h*.96),(r*.93,-h*.80),(r,-h*.50),(r,h*.50),(r*.93,h*.80),(r*.80,h*.96),(r*.62,h*.98),(r*.50,h*.86)],c,(s,0,0),sg)
    k.m('satin',core); k.turn([(r*.50,h*.86),(r*.44,h*.70),(.0112,h*.62)],c,(s,0,0),20); k.turn([(.0112,-h*.62),(r*.44,-h*.70),(r*.50,-h*.86)],c,(s,0,0),20)
    k.m('satin',bear); k.turn([(.0098,h*.64),(.0058,h*.64)],c,(s,0,0),14); k.turn([(.0058,-h*.64),(.0098,-h*.64)],c,(s,0,0),14); k.m('steel','#c4c7ca'); k.turn([(.0112,h*.56),(.0112,h*.66),(.0098,h*.66),(.0098,h*.60)],c,(s,0,0),14); k.turn([(.0098,-h*.60),(.0098,-h*.66),(.0112,-h*.66),(.0112,-h*.56)],c,(s,0,0),14); (k.turn([(.0060,h*.60),(.0060,h*.78),(0,h*.78)],c,(s,0,0),6) if nut else (k.m('matte','#0c0c0d'),k.turn([(.0058,h*.6),(.0040,h*.6),(.0040,h*.2),(0,h*.2)],c,(s,0,0),12),k.m('steel','#c4c7ca'))); k.turn([(0,-h*.70),(.0055,-h*.70),(.0055,-h*.6)],c,(s,0,0),8)
    return k.build(c) if own else None
def board(art,wcol,truckcol='#b9bcc0',bush='#e08a2e',L=.80,W=.2032,base=.42,r=.0265,ww=.033,zu=.0795,ply=('#d9b98a','#b5452e','#d9b98a'),**kw):
    M('art',.22,img=ART+art+'.png'); k=S('deck'); hz=deck(k,L=L,W=W,z=zu,art=art,ply=ply,**kw); hw=W/2-.035; obs=[]
    for s in (-1,1): truck(k,s*base/2,s,zu,r,hw,truckcol,bush,topz=zu+.0112)
    obs.append(k.build()); x=hw+.0175
    for n,sx,sy in (('wheel_fl',1,-1),('wheel_fr',-1,-1),('wheel_rl',1,1),('wheel_rr',-1,1)): obs.append(wheel(n,(sx*x,sy*base/2,r),r,ww,wcol,sx))
    return obs
def skthumb(id,obs):
    # one stands on its tail showing the art, one is ready to roll
    a=posed(obs,rx=-80,rz=14); lo=min((<email>).z for o in a for v in o.data.vertices); [setattr(o,'matrix_world',Matrix.Translation((-.13,.02,-lo))@o.matrix_world) for o in a]; b=posed(obs,(.15,.16,0),rz=-9); shot(SITE+'assets/thumb/%s.webp'%id,a+b,(.10,-1.5,.36),1.16); [bpy.data.objects.remove(o) for o in a+b]
V=[(-.9,-1.5,.75),(1.2,-.8,-.55),(1.5,-.2,.12)]; KW=dict(parts=True,size=1024,shelf=768,ao_dist=.10,thumb=skthumb,views=V)
@item('skateboard-doorway',**KW)
def a(): return board('deck_doorway','#f3e9d2','#c0c3c7','#e08a2e')
@item('skateboard-tree',**KW)
def a(): return board('deck_tree','#d9652f','#4c4e52','#3d7a4d',ply=('#d9b98a','#3d7a4d','#d9b98a'))
@item('skateboard-heartbeat',**KW)
def a(): return board('deck_heartbeat','#f4efe4','#c0c3c7','#c8322a',ply=('#d9b98a','#d9b98a','#c8322a'))
@item('cruiser-pentagon',**KW)
def a(): return board('deck_pentagon','#48b7a8','#c9a24a','#d9562f',L=.965,W=.235,base=.62,r=.034,ww=.048,zu=.094,kick=(.36,.355),ang=(9,17),conc=.007,taper=.24,ply=('#d9b98a','#5a3a8a','#d9b98a'),n=50)
@item('skate-wheels',size=1024,ao_dist=.05,views=[(-.6,-1.5,1.0)],thumb=th((-.5,-1.5,.95)))
def a():
    k=S('wheels'); r=.027
    for i,(x,y,z,c) in enumerate(((-.030,.0,.0165,'#48b7a8'),(.028,.012,.0165,'#e8743a'),(-.002,.052,.0165,'#f3e9d2'))): k.stack.append(Matrix.Translation((x,y,z))@Matrix.Rotation(math.radians(-90),4,'Y')); wheel('',(0,0,0),r,.033,c,1,k=k,nut=False,sg=40); k.stack.pop()
    k.stack.append(Matrix.Translation((.004,-.036,r))@Matrix.Rotation(math.radians(-72),4,'Z')); wheel('',(0,0,0),r,.033,'#f2c14a',1,k=k,nut=False,sg=40); k.stack.pop(); return [k.build()]
@item('skate-helmet',size=1024,ao_dist=.12,views=[(-.9,-1.5,.55),(1.5,.3,.25)],thumb=th((-1.0,-1.3,.55)))
def a():
    n,m=40,14; A,B,Cc=.112,.135,.128  # half width, half length, crown height
    def rim(a): y=-math.cos(a); return -.030-.030*ss(.2,.9,y)+.020*math.exp(-((y+.95)/.35)**2)-.012*math.exp(-((y-.12)/.22)**2)
    def P(a,t,o):
        # t 0 at the crown, 1 at the edge
        zr=rim(a)/Cc; th=lerp(0,math.acos(max(-1,min(1,zr))),t); sx,cz=math.sin(th),math.cos(th); q=2.25; c,s=math.cos(a),math.sin(a); k=(abs(s)**q+abs(c)**q)**(-1/q); y=-c*k*sx*(B+o); y*=1.05 if y>0 else 1; return Vector((s*k*sx*(A+o),y,cz*(Cc+o) if cz>0 else cz*Cc))
    k=S('shell'); G=[[P(i/n*T,max(j/m,1e-3),0) for j in range(m+1)]+[P(i/n*T,1,-.004)+Vector((0,0,-.002)),P(i/n*T,1,-.012)+Vector((0,0,.003))]+[P(i/n*T,max(1-j/8,1e-3),-.013)+Vector((0,0,.004 if j<1 else 0)) for j in range(1,9)] for i in range(n)]
    k.m('paint','#2f6f73'); k.grid(G,cu=True,look=lambda i,j:('paint',hx('#2f6f73')) if j<m-1 else ('satin',hx('#f0e6cf')) if j<m+1 else ('matte',hx('#1c1c1e'))); o=k.build(sharp=50)
    c=S('cut'); c.m('matte','#121214')
    for y,x,l,w in ((-.075,0,.030,.010),(-.062,.040,.030,.009),(-.062,-.040,.030,.009),(.010,.026,.040,.0095),(.010,-.026,.040,.0095),(.075,.0,.030,.010),(.066,.044,.028,.009),(.066,-.044,.028,.009)):
        z=math.sqrt(max(0,1-(x/A)**2-(y/B)**2))*Cc; nn=Vector((x/A**2,y/B**2,z/Cc**2)).normalized(); f=Vector((0,1,0)); f=(f-nn*f.dot(nn)).normalized(); s=f.cross(nn); p=Vector((x,y,z)); R=Matrix((s,f,nn)).transposed().to_4x4(); bm=bmesh.new(); bmesh.ops.create_uvsphere(bm,u_segments=12,v_segments=6,radius=1); bmesh.ops.scale(bm,vec=(w,l*.62,.030),verts=bm.verts); bm.transform(Matrix.Translation(p)@R); c.add(bm)
    k=S('tri'); k.m('satin','#f0e6cf'); N_=7; tp=lambda u,v,o:P((u-.5+v*.5)*.42,.80-v*.24,o); k.grid([[tp((1-j/N_)*i/N_,j/N_,.0020) for i in range(N_+1)]+[tp((1-j/N_)*i/N_,j/N_,.0002) for i in range(N_,-1,-1)] for j in range(N_+1)],cv=True)
    k.m('steel','#c9ccd0'); [k.turn([(.0045,-.001),(.0045,.0012),(.002,.0022),(0,.0022)],P(math.pi/2*s+dy,.86,.0),(s,0,.15),8) for dy in (-.40,.40) for s in (-1,1)]
    o=join([boolean(o,c.build()),k.build()],'helmet'); R=Matrix.Rotation(math.radians(9.5),4,'X'); o.data.transform(R); lo=min(v.co.z for v in o.data.vertices); o.data.transform(Matrix.Translation((0,0,-lo))); k=S('straps'); k.m('matte','#26262a')
    for s in (-1,1):   # straps lie loose on the shelf, clipped in front
        for y,e in ((-.055,0),(.030,1)): k.pipe([(s*.092,y,.030),(s*.080,y-.01,.010),(s*(.070-.02*e),-.075-.015*e,.0025+.002*e),(s*.052+.01,-.150,.0025+.002*e),(s*.020+.02,-.176,.004)],.0085,4,sub=4,ratio=.14,up=(0,0,1))
    k.m('satin','#e8743a'); k.rbox((.02,-.177,.005),(.044,.024,.009),.004,2); return [join([o,k.build()],'helmet')]
@item('skate-shoes',size=1024,normal=True,ao_dist=.06,views=[(-.9,-1.5,.75),(1.5,-.3,.35),(0,-.5,1.5)],thumb=th((-1.25,-1.0,.8)))
def a():
    M('suede',.92,var=.16,vs=160,bump=.25,bs=900,bd=.0004); M('canvas',.9,var=.08,vs=300,bump=.3,bs=1400,bd=.0004); M('sole',.7,var=.04,vs=80); M('lace',.9,var=.1,vs=600); res=[]
    LL=.285
    def shoe(side,name):
        k=S(name); n=30
        yy=[-LL/2+LL*(.5-.5*math.cos(math.pi*(i/(n-1)))) for i in range(n)]        # toe (-) to heel (+)
        t=lambda y:(y+LL/2)/LL
        W=lambda y:interp([0,.04,.12,.28,.45,.65,.82,.94,1],[.004,.028,.043,.052,.047,.037,.036,.030,.004],t(y)); X=lambda y:side*interp([0,.25,.5,.75,1],[-.010,-.003,.004,.002,0],t(y))
        H=lambda y:interp([0,.05,.16,.30,.42,.55,.70,.86,.97,1],[.020,.040,.049,.058,.074,.092,.088,.086,.094,.088],t(y))
        # sole
        G=[]
        for y in yy: w=W(y)+.0045; x=X(y); e=.004*ss(.80,1,t(y))+.007*ss(.22,0,t(y)); G.append([(x-w*.93,y*1.022,e),(x-w,y*1.022,e+.005),(x-w,y*1.022,.017),(x-w,y*1.022,.0205),(x-w,y*1.022,.026),(x-w*.96,y*1.02,.0275),(x+w*.96,y*1.02,.0275),(x+w,y*1.022,.026),(x+w,y*1.022,.0205),(x+w,y*1.022,.017),(x+w,y*1.022,e+.005),(x+w*.93,y*1.022,e)])
        k.grid(G,cv=True,cap=(True,True),look=lambda i,j:('sole',hx('#c4793a' if j in(0,10,11) else '#d9652f' if j in(2,8) else '#f1e9d8')))
        # upper: one skin that goes up the side, over the collar and down inside where the foot goes
        O=lambda y:ss(.46,.50,t(y))*ss(.985,.955,t(y)); U=[]
        for y in yy:
            w,x,h,o=W(y),X(y),H(y),O(y); ring=[]
            for s in (1,-1):
                side_=[]
                for q in range(9):
                    a=q/8; top=lerp(0,.62,o); ww=w*lerp(math.cos(a*math.pi/2)**.55 if a<1 else 0,lerp(1,.80,a**1.5),o); zz=.024+(h-.024)*lerp(math.sin(a*math.pi/2)**.85,a,o); side_.append(Vector((x+s*ww,y,zz)))
                inn=[Vector((x+s*w*lerp(0,f,o),y,lerp(h,z,o))) for f,z in ((.70,h+.002),(.60,h-.006),(.58,.050),(.45,.034))]
                ring.append(side_+inn)
            U.append(ring[0]+ring[1][::-1])
        nj=len(U[0])
        def lk(i,j):
            j2=min(j,nj-1-j); tt=t(yy[i]); 
            if j2>=9: return ('canvas',hx('#e9d9b8'))
            if tt<.27: return ('suede',hx('#27555a'))
            if tt>.90 and j2>=3: return ('suede',hx('#e2a63d'))
            if j2>=7 and tt>.5: return ('canvas',hx('#e9d9b8'))
            return ('suede',hx('#2f6f73' if tt<.52 else '#27555a' if j2<3 and tt>.80 else '#2f6f73'))
        k.grid(U,cv=True,cap=(True,True),look=lk)
        zt=lambda y:H(y)
        # tongue and laces, stitched toe
        k.m('canvas','#e9d9b8'); ty=[.30,.36,.42,.48,.53,.56]; k.grid([[Vector((X(-LL/2+a*LL)+u*.021*(1+.2*b),-LL/2+a*LL,zt(-LL/2+min(a,.50)*LL)+.0035+max(0,a-.48)*.36+dz-abs(u)**2*.005)) for u,dz in ((-1,0),(-.5,.0),(0,.001),(.5,0),(1,0),(1,-.004),(0,-.004),(-1,-.004))] for b,a in enumerate(ty)],cv=True,cap=(True,True))
        k.m('suede','#2f6f73')
        for i in range(5):
            a=.315+i*.046; y=-LL/2+a*LL; z=zt(y)+.0065; x=X(y); w=.024+.0012*i
            k.m('lace','#f4ecd8'); k.pipe([(x-w,y+(.004 if i%2 else -.004),z-.0065),(x-w*.55,y,z+.0012),(x,y,z+.0025),(x+w*.55,y,z+.0012),(x+w,y-(.004 if i%2 else -.004),z-.0065)],.0036,6,sub=2,ratio=.45,up=(0,0,1)); k.m('steel','#c9b06a'); [k.ball((x+s*(w+.0005),y-(s*(.004 if i%2 else -.004)),z-.0065),(.0036,.0036,.0024),8,5) for s in (-1,1)]
        yb=-LL/2+.545*LL; zb=zt(yb)+.012; k.m('lace','#f4ecd8')
        for s in (-1,1): k.pipe([(0,yb,zb),(s*.014,yb-.004,zb+.008),(s*.030,yb-.008,zb+.004),(s*.026,yb-.016,zb-.004),(0,yb-.004,zb)],.0026,5,sub=4); k.pipe([(0,yb,zb),(s*.012,yb-.018,zb-.004),(s*.030,yb-.034,zb-.014),(s*.036,yb-.050,zb-.026)],.0024,5,sub=3)
        k.ball((0,yb,zb),(.005,.006,.005),8,6)
        for off in (0,.0045): k.m('lace','#f4ecd8'); k.pipe([Vector((X(-LL/2+.27*LL)+math.copysign(abs(math.cos(a))**.55,math.cos(a))*W(-LL/2+.27*LL)*1.006,-LL/2+.27*LL+off,.024+(H(-LL/2+.27*LL)-.024)*max(0,math.sin(a))**.85+.0004)) for a in [math.pi*q/14 for q in range(15)]],.0007,4)
        return k.build(sharp=50)
    a,b=shoe(1,'l'),shoe(-1,'r'); a.location=(.066,.012,0); b.location=(-.066,-.02,0); b.rotation_euler=(0,0,math.radians(9)); a.rotation_euler=(0,0,math.radians(-5)); bpy.context.view_layer.update(); return [join([a,b],'shoes')]
run()
