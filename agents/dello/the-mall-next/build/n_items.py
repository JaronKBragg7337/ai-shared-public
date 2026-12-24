# Nine small things that belong on three shelves: Spokes (bikes), Last Light Garage (track), From The Road (road). The front of each faces -Y.
#   export MALL_TMP=<temp folder>; python n_art.py        the label pictures, first
#   blender -b --python n_items.py -- look bike-bottle    quick pictures, nothing written to the site
#   blender -b --python n_items.py -- make bike-bottle    the shelf file, download, iPhone file, thumbnail and meta   (no ids = all nine)
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from n_lib import *
TEAL,DTEAL,CREAM,ORANGE,CHAR,GREEN,BRASS='#1b6069','#123f47','#f0e6cf','#cb5c1e','#2a2a2d','#1c4030','#c79a4b'
VW=[(-.55,-1.5,.5),(1.3,-.7,.35),(.5,1.4,.7)]
def mm(p): return [(a*.001,b*.001,*c) for a,b,*c in p]
def bright(): M('chrome',.20,.72); M('steel',.30,.70); M('alu',.36,.75)
# ------------------------------------------------------------------ Spokes
@item('bike-bottle',views=VW,thumb=th((-.22,-1.55,.42)),size=2048,shelf=768,ao_dist=.03,ao=.45)
def a():
    FLAT['wrap']=(.2325,.2); DENS['wrap']=1.25; M('wrap',.36,img=ART+'n_bottle.png'); M('soft',.5); k=N('bottle')
    k.m('wrap'); k.wrap(mm([(33.2,.6),(35.2,2.2),(36.6,5.5),(37,10),(37,60),(37,114),(36.5,118),(34.2,123),(33.5,127.5),(34.2,132),(36.5,137),(37,141),(37,149),(36.4,154),(34.6,159),(32.4,163)]),0,.2,seg=40)
    k.m('satin','#c9cec8'); k.turn(mm([(33.2,.6),(31.5,.2),(29.5,.9),(26,3.4),(0,4.4)]),seg=40)
    k.m('satin',DTEAL); k.ribs(mm([(32.2,162.2,0),(34.4,162.8,0),(34.6,164.4,1),(34.6,175,1),(33.6,177.2,.5),(31.6,178.4,0)]),n=22,depth=.0019,seg=3); k.turn(mm([(31.6,178.4),(27,180.6),(20,183.4),(14.6,186.2),(13.2,188.2),(12.9,190.6),(11.9,191.4),(9.6,191.4)]),seg=36)
    k.m('soft',ORANGE); k.turn(mm([(9.4,190.2),(9.4,193.2),(12.6,194.2),(13.2,195.6),(12.6,197),(9.8,197.9),(9,200),(8.6,204.2),(7.6,205.8),(4.6,206),(3.6,205),(3.2,201)]),seg=24); k.m('matte','#1a0d06'); k.turn(mm([(3.2,201),(0,200.8)]),seg=12); o=k.build(sharp=42); o.data.transform(Matrix.Scale(.97,4,(0,0,1))); return [o]
@item('bike-pump',views=VW,thumb=th((-.6,-1.5,.55)),size=2048,shelf=640,ao_dist=.05,ao=.5)
def a():
    bright(); FLAT.update(barrel=(.1,.17),dial=(.05,.05)); DENS.update(barrel=1.15,dial=1.7); M('barrel',.30,.55,img=ART+'n_pump.png'); M('dial',.10,img=ART+'n_dial.png'); M('cast',.55,var=.06,vs=300); M('woodg',.42,var=.16,vs=30,stretch=(1.2,14,14)); k=N('pump')
    # cast foot: two wings to stand on, one toe behind, rubber under each
    foot=smooth_pts([(-.066,-.016),(-.069,.004),(-.060,.017),(-.030,.021),(-.017,.036),(0,.045),(.017,.036),(.030,.021),(.060,.017),(.069,.004),(.066,-.016),(.044,-.024),(.030,-.044),(0,-.056),(-.030,-.044),(-.044,-.024)],2)
    k.m('cast','#33363a'); k.slab(foot,.0035,.0115,.0026,1); k.turn(mm([(34,10.5),(30,13),(24.5,17),(21.5,23),(20.5,31),(19.6,34),(16.6,34.6)]),seg=24)
    k.m('rubber','#17181a'); [k.cyl((x,y,0),(x,y,.0048),.0135,seg=8) for x,y in ((-.052,-.001),(.052,-.001),(0,.030),(0,-.042))]
    for s in (-1,1):
        for i in range(4): k.m('cast','#4a4e53'); k.box(s*(.043+i*.0062),-.001,.0108,.0028,.024,.0022,0,skip='-z')
    k.m('barrel'); k.wrap(mm([(15.9,33),(15.9,203)]),.033,.203,(0,0,0),seg=24)
    k.m('satin','#202225'); k.ribs(mm([(16,200,0),(18.6,200.6,0),(19.4,202,1),(19.4,216,1),(18.4,218.4,0),(12,221,0),(8,221.6,0),(7.4,224.4,0),(5,224.8,0)]),n=14,depth=.0012,seg=2); k.m('chrome','#d6d8da'); k.cyl((0,0,.222),(0,0,.268),.0050,seg=12,caps=False)
    # handle: a metal hub, two turned oak grips
    z=.278; k.m('satin','#202225'); k.turn(mm([(5.2,-15),(9.6,-13.6),(11.4,-9),(11.4,8),(9.6,12.6),(0,13.6)]),(0,0,z),seg=14)
    for s in (-1,1):
        k.m('satin','#202225'); k.turn(mm([(9.4,0),(9.4,13),(10.4,14),(10.4,16)]),(0,0,z),(s,0,0),12); k.m('woodg','#b98a52'); k.turn(mm([(9.6,15.6),(10.8,17),(12.7,28),(12.2,43),(11.6,49),(12.4,56),(10.6,62),(5,63.8),(0,64)]),(0,0,z),(s,0,0),14)
    # the gauge looks up at you from between the wings
    ax=Vector((0,-.76,.65)).normalized(); c=Vector((0,-.0340,.0318)); k.m('satin','#202225'); k.turn(mm([(12,-14),(21,-8),(25.6,-2),(26.8,1),(26.8,8.6),(26,10.4),(24.2,10.8),(23.6,9.2)]),c,ax,26)
    u=Vector((1,0,0)); v=ax.cross(u); R=.0238; q=[(0,0)]+[(math.cos(i/28*T),math.sin(i/28*T)) for i in range(28)]; k.m('dial'); k.g+=1; P=lambda a:c+ax*.0092+(u*a[0]+v*a[1])*R; U=lambda a:(.5+a[0]*.485,.5+a[1]*.485)
    for i in range(28): a_,b_=q[1+i],q[1+(i+1)%28]; k.face([P(q[0]),P(a_),P(b_)],[U(q[0]),U(a_),U(b_)])
    k.keep.add(k.g)
    # hose: out of the foot, up one side, over behind the rod, down to its clip
    k.m('steel','#c9a45a'); k.cyl((.018,.012,.022),(.031,.0125,.022),.0062,seg=8)
    k.m('rubber','#1b1c1e'); k.pipe([(.029,.0125,.022),(.0385,.013,.027),(.0405,.013,.045),(.036,.012,.110),(.0335,.012,.180),(.0285,.0155,.226),(.011,.0215,.2495),(-.011,.0215,.2495),(-.0275,.0155,.228),(-.0305,.010,.200),(-.0300,.006,.176)],.0042,6,sub=3)
    a=Vector((-.0300,.0055,.178)); k.m('steel','#c9a45a'); k.turn(mm([(4.4,-1),(6.2,0),(6.2,7),(5,8.4)]),a,(0,-.02,-1),8); k.m('satin',ORANGE); k.turn(mm([(5,6),(8.2,7.4),(9,11),(9,34),(8.2,37),(7,38),(7,46),(6.2,47.4),(3,47.4),(2.8,44)]),a,(0,-.02,-1),12); k.m('satin','#202225'); k.rbox(a+Vector((-.0085,-.0065,-.0165)),(.0062,.0115,.036),.0022,1,Matrix.Rotation(math.radians(-7),4,'Y')); k.turn(mm([(9.2,21.6),(10,22.4),(10,27.6),(9.2,28.4)]),a,(0,-.02,-1),12)
    k.m('satin','#202225'); k.rbox((-.0205,.003,.149),(.013,.0085,.011),.002,1); return [k.build(sharp=40)]
@item('bike-lock',views=VW,thumb=th((-.6,-1.5,.45)),size=2048,shelf=768,ao_dist=.05,ao=.5)
def a():
    bright(); FLAT['bar']=(.176,.04); DENS['bar']=1.35; M('bar',.5,img=ART+'n_lock.png'); M('coat',.46,var=.05,vs=120,rvar=.06); k=N('lock'); X,zc,rs=.0585,.193,.0078; H,D=.021,.0215
    k.m('coat',TEAL); k.pipe([(-X,0,.040),(-X,0,.09),(-X,0,.15)]+[(-X*math.cos(i/16*math.pi),0,zc+X*math.sin(i/16*math.pi)) for i in range(17)]+[(X,0,.15),(X,0,.09),(X,0,.040)],rs,14,caps=False)
    # crossbar: a rounded square tube, flat underneath so it stands
    sec=lambda hy,hz,n=28,e=5.2:[(hy*math.copysign(abs(math.cos(t))**(2/e),math.cos(t)),hz*math.copysign(abs(math.sin(t))**(2/e),math.sin(t))) for t in [(i+.5)/n*T for i in range(n)]]
    st=[(-.0895,.55),(-.0888,.80),(-.0868,.94),(-.0835,1.03),(-.0700,1.035),(-.0690,.99),(.0690,.99),(.0700,1.035),(.0835,1.03),(.0868,.94),(.0888,.80),(.0895,.55)]
    k.m('satin','#232527'); k.grid([[(x,y*s,H+z*s*(1 if z>0 or s<1 else 1/s)) for y,z in sec(D,H)] for x,s in st],cv=True,cap=(True,True),look=lambda i,j:('rubber',hx('#17181a')) if i<5 or i>5 else ('satin',hx('#232527')))
    S1=sec(D,H,56); fr=sorted([p for p in S1 if p[0]<-D*.93],key=lambda p:p[1]); w=.0685; k.m('bar'); k.grid([[(-w+2*w*i/2,-D*.99-.00035-(-p[0]-D)*-1*0+(D+p[0])*.99,H+p[1]*.99) for p in fr] for i in range(3)],uv=lambda i,j:(.11+.78*i/2,.5+fr[j][1]/.0425)); k.keep.add(k.g)
    for s in (-1,1): k.m('rubber','#17181a'); k.turn(mm([(14,-3),(14.2,1),(13.2,3.4),(11.4,5.6),(10.8,11),(9.8,12.6),(7.8,13)]),(s*X,0,2*H-.0006),seg=18); k.m('steel','#c4c7ca'); k.turn(mm([(8.4,12.4),(8.9,13),(8.9,16),(8.2,16.8),(7.6,16.8)]),(s*X,0,2*H-.0006),seg=16)
    # the key is in it, with a second one on the ring
    c=Vector((0,-D*.99,H)); f=(0,-1,0); k.m('steel','#b9bcbf'); k.turn(mm([(10.6,-1),(10.6,1.2),(9.8,2.1),(8.2,2.1),(7.8,1.3)]),c,f,24); k.m('alu','#8e9194'); k.turn(mm([(7.8,1.3),(0,1.3)]),c,f,20)
    def key(MM):
        k.stack.append(MM); k.m('steel','#cfd1d3'); k.slab([(-.0036,0),(.0036,0),(.0036,.020),(-.0036,.020)],-.0010,.0010,.0004,1); k.m('satin',ORANGE); k.slab([(p[0],p[1]+.0275) for p in smooth_pts([(-.0068,-.0100),(.0068,-.0100),(.0120,-.002),(.0095,.0078),(0,.0108),(-.0095,.0078),(-.0120,-.002)],2)],-.0021,.0021,.0010,1); k.m('dark','#1a0f08'); [k.turn([(.0030,0),(0,0)],(0,.0322,z),(0,0,z),10) for z in (-.00215,.00215)]; k.stack.pop()
    B=lambda o,x,y,z:Matrix.Translation(o)@Matrix((x,y,z)).transposed().to_4x4()
    t_=math.radians(38); X_=Vector((math.sin(t_),0,math.cos(t_))); key(B(c+Vector((0,.012,0)),X_,Vector((0,-1,0)),X_.cross(Vector((0,-1,0)))))
    top=zc+X; q=Vector((.004,-.0105,top-.056)); TM=B(q,Vector((.985,-.17,0)).normalized(),Vector((.02,.115,.99)).normalized(),Vector((.17,.985,-.12)).normalized())@Matrix.Rotation(math.radians(4),4,'Z'); FLAT['tag']=FLAT['tagb']=(.048,.076); DENS['tag']=1.5
    M('tag',.8,img=ART+'n_tag.png'); M('tagb',.8,img=ART+'n_tag_b.png'); o=[(p[0],p[1]-.030) for p in rr(.048,.076,.005,3)]
    for m,zz,w in (('tag',-.0004,-1),('tagb',.0004,1)): k.m(m); k.g+=1; k.keep.add(k.g); P=[(p[0],p[1],zz) for p in o]; U=[(.5+p[0]/.048*(1 if w<0 else -1),.5+(p[1]+.030)/.076) for p in o]; k.stack.append(TM); k.face(P[::w],U[::w]); k.stack.pop()
    k.m('matte','#e4d6b4'); k.stack.append(TM); k.grid([[(p[0],p[1],z) for p in o] for z in (-.0004,.0004)],cv=True); k.stack.pop()
    h=TM@Vector((0,.0025,0)); k.m('matte','#8a5a30'); k.pipe([h+Vector((0,-.0022,0)),h+Vector((.001,-.0012,.010)),Vector((.0035,-rs-.0016,top-.012)),Vector((.0030,-rs*.8,top+.0055)),Vector((.0020,0,top+rs+.0010)),Vector((.0010,rs*.8,top+.0055)),Vector((0,rs+.0016,top-.010)),h+Vector((-.002,.0040,.012)),h+Vector((0,.0022,0))],.0008,5,sub=2); return [k.build(sharp=40)]
@item('bike-saddle',views=[(-1.1,-1.3,.6),(1.5,-.5,.45),(.3,-.6,1.4)],thumb=th((-1.2,-1.2,.62)),size=2048,shelf=768,normal=True,ao_dist=.07,ao=.6)
def a():
    bright(); from n_shape import saddle_xy; M('leather',.42,var=.05,vs=60,rvar=.07,img=ART+'n_saddle.png'); relief('leather',ART+'n_saddle_h.png',.55,.0009); FLAT['leather']=(.34,.34); DENS['leather']=1.1; M('edge',.8,var=.12,vs=300); M('oakw',.42,img=TEXDIR+'oak.webp',var=.07,vs=40); M('copper',.30,1,var=.08,vs=200); Z=.170
    nt,ns=22,10; k=N('saddle')
    def top(t,s):
        x,y=saddle_xy(t,s); z=interp([0,.12,.4,.62,.82,1],[-.0055,-.0010,-.0045,-.0020,.0065,.0080],t)-interp([0,.4,.75,1],[.0055,.0060,.0110,.0120],t)*abs(s)**2.6-.0035*ss(.22,.42,t)*ss(1,.80,t)*math.exp(-(s*interp([0,.5,1],[.022,.034,.07],t)/.0075)**2); return Vector((x,y,z+Z))
    G=[[top(i/nt,-1+2*j/ns) for j in range(ns+1)] for i in range(nt+1)]; uv=lambda p,q=Vector((0,0)):(.5+(p.x+q.x)/.34,.5+(p.y+q.y)/.34); g0=k.g; k.m('leather'); k.grid(G,uv=lambda i,j:uv(G[i][j]))
    # the sides fold down: deep flaps along the thighs, short at the back
    E=[(i,j) for i,j in [(0,j) for j in range(ns)]+[(i,ns) for i in range(nt)]+[(nt,j) for j in range(ns,0,-1)]+[(i,0) for i in range(nt,0,-1)]]; n=len(E); B=[G[i][j] for i,j in E]; O=[]
    for q in range(n): d=B[(q+1)%n]-B[q-1]; O.append(Vector((d.y,-d.x,0)).normalized())
    dep=[interp([0,.05,.18,.36,.52,.66,.8,.92,1],[.0150,.0195,.0260,.0305,.0295,.0245,.0200,.0185,.0175],i/nt) for i,j in E]; R=[B]; Ls=[0]*n; UV=[[uv(p) for p in B]]
    for f,ox,dz in ((0,.0026,.0022),(0,.0044,.0062),(.45,.0046,0),(1,.0020,0)):
        r=[b+o*(ox+(.0050*f*ss(.024,.036,dd)))-Vector((0,0,dz+(0 if not f else .0062+(dd-.0062)*f-0))) for b,o,dd in zip(B,O,dep)]; Ls=[l+(a-b).length for l,a,b in zip(Ls,r,R[-1])]; R.append(r); UV.append([uv(b,(o*l).xy) for b,o,l in zip(B,O,Ls)])
    k.grid([x+x[:1] for x in R],uv=lambda i,j:UV[i][j%n]); k.weld(g0); I=[p-o*.0034+Vector((0,0,.0002)) for p,o in zip(R[-1],O)]; k.m('edge','#c08a55'); k.grid([R[-1]+R[-1][:1],I+I[:1]]); k.m('edge','#4a2c18'); I2=[b-o*.0040-Vector((0,0,.010)) for b,o in zip(B,O)]; k.grid([I+I[:1],I2+I2[:1]])
    # copper rivets
    def riv(q,dz,r=.0044): p=B[q]+O[q]*.0046-Vector((0,0,dz)); k.m('copper','#c98255'); k.turn([(r,-.0006),(r*.90,.0007),(r*.50,.0017),(0,.0020)],p,O[q],9)
    for i,(a_,b_) in enumerate(E):
        if a_==nt and b_ in (1,3,5,7,9): riv(i,.0095)
        if a_==0 and b_ in (2,5,8): riv(i,.0095,.0036)
    for i,(a_,b_) in enumerate(E):
        if a_==2 and b_ in (0,ns): riv(i,.0115,.0036)
    # rails, back frame, nose bolt
    k.m('steel','#c9ccce')
    for s in (-1,1): k.pipe([(s*.0055,-.108,Z-.0175),(s*.0100,-.094,Z-.0250),(s*.0160,-.062,Z-.0445),(s*.0175,-.035,Z-.0490),(s*.0175,.030,Z-.0490),(s*.0220,.056,Z-.0430),(s*.0340,.083,Z-.0230),(s*.0400,.098,Z-.0135)],.0034,8,sub=2)
    k.m('dark','#1c1c1e'); k.pipe([(-.052,.086,Z-.0135),(-.034,.103,Z-.0125),(0,.112,Z-.0115),(.034,.103,Z-.0125),(.052,.086,Z-.0135)],.0062,6,sub=2,ratio=.5); k.rbox((0,-.104,Z-.0165),(.018,.020,.011),.003,1)
    # the stand: a turned oak foot, a steel post, a clamp on the rails
    k.m('oakw',(2.1,1.42,.80)); k.turn(mm([(0,0),(57,0),(60,1.6),(61,5),(60,9),(57.6,11),(54,12.2),(30,14.4),(20,16.2),(17.4,18.6),(16.6,21),(0,21)]),seg=32); k.m('chrome','#cfd2d4'); k.cyl((0,0,.020),(0,0,Z-.054),.0095,seg=16,caps=False); k.m('dark','#202225'); k.turn(mm([(9.4,0),(12.6,.6),(12.6,7),(9.4,8)]),(0,0,.0205),seg=16); k.rbox((0,0,Z-.0555),(.046,.034,.010),.003,1); k.rbox((0,0,Z-.0430),(.046,.030,.008),.003,1); k.m('steel','#c9ccce'); k.turn(mm([(6.4,0),(6.4,3.4),(5.4,4.4),(3.4,4.4),(3,2.6),(0,2.6)]),(0,0,Z-.0390),seg=6); return [grain(k.build(sharp=44),'oakw',0,.13)]
# ------------------------------------------------------------------ Last Light Garage
@item('track-oil',views=VW,thumb=th((-.45,-1.5,.42)),size=2048,shelf=768,normal=True,ao_dist=.06,ao=.5)
def a():
    M('hdpe',.40,var=.03,vs=40,rvar=.05); FLAT.update(lab=(.150,.128),labb=(.150,.128)); DENS.update(lab=1.5,labb=.9); M('lab',.33,img=ART+'n_oil.png'); M('labb',.40,img=ART+'n_oil_back.png'); O=(-.050,0)
    def jug(P):
        x,y,z=P[...,0],P[...,1],P[...,2]; b=rbx(P,(0,0,.086),(.0990,.0590,.0860),.020); sh=rbx(P,(-.034,0,.168),(.054,.036,.022),.021)
        nk=cone(P,(O[0],0,.176),(O[0],0,.216),.0400,.0235); b=smin(smin(b,sh,.030),nk,.030); h=np.minimum.reduce([cone(P,p,q,.0160,.0160,.92,(1,0,0)) for p,q in zip(HP,HP[1:])]); d=smin(b,h,.016)
        d=smax(d,-rbx(P,(0,-.0640,.0880),(.0785,.0062,.0670),.0050),.0016); d=smax(d,-rbx(P,(0,.0640,.0880),(.0785,.0062,.0670),.0050),.0016)       # flat places for the labels
        d=smax(d,-rbx(P,(0,0,-.002),(.080,.042,.0050),.004),.002); rib=np.where((z>.020)&(z<.150),.0009*np.cos(np.clip((y/.0045),-3.14,3.14))+.0009,0)*(np.abs(y)<.0141); return d+np.where(x>.09,-rib*0,0)
    HP=[tuple(p) for p in curve([Vector(q) for q in ((-.020,0,.186),(.012,0,.2215),(.045,0,.2325),(.070,0,.2235),(.0808,0,.198),(.0815,0,.150))],4)[0]]; hi=skin('jug',jug,(-.105,-.066,-.004),(.105,.066,.262),.0016,4); V=vco(hi); Nn=vno(hi); V=V+Nn*(.00055*np.exp(-(V[:,1]/.0011)**2)*(np.abs(Nn[:,1])<.5)*(V[:,2]>.01))[:,None]; setco(hi,V)
    c=np.tile(np.array(hx('#c9561b'),np.float32),(len(V),1)); st=(V[:,0]>.094)&(np.abs(V[:,1]+.026)<.0062)&(V[:,2]>.022)&(V[:,2]<.150); c[st]=hx('#e39a5e'); mk=(V[:,0]>.094)&(np.abs(V[:,1]+.013)<.0050)&(V[:,2]>.022)&(V[:,2]<.150)&(np.abs((V[:,2]-.016)%.024-.012)<.0010); c[mk]=hx('#2a2a2d'); vcol(hi,c); vmat(hi,['hdpe'],np.zeros(len(V),int)); lo=light(hi,2700); lo=cook('jug',hi,lo,out=.0045)
    k=N('bits'); r_=rr(.150,.128,.008,4)
    for m,s in (('lab',-1),('labb',1)): k.m(m); k.g+=1; k.keep.add(k.g); y=s*.05835; P=[(p[0],y,.088+p[1]) for p in r_]; U=[(.5-s*p[0]/.150,.5+p[1]/.128) for p in r_]; w=1 if s<0 else -1; k.face(P[::w],U[::w])
    k.m('satin','#1f1f22'); k.turn(mm([(22,0),(26,.4),(26,4.6),(24.4,5)]),(O[0],0,.2205),seg=30); k.ribs(mm([(24.4,5,0),(25.8,6,1),(25.8,22.4,1),(24.6,24.8,.5),(22.4,25.8,0)]),(O[0],0,.2205),n=15,depth=.0018,seg=3); k.turn(mm([(22.4,25.8),(20.8,25.1),(0,25.1)]),(O[0],0,.2205),seg=30); return [lo,k.build(sharp=38)]
# ------------------------------------------------------------------ From The Road
@item('road-wood-oil',views=VW,thumb=th((-.4,-1.5,.6)),size=2048,shelf=768,ao_dist=.04,ao=.5)
def a():
    FLAT['wrap']=(.314,.108); DENS['wrap']=1.2; M('wrap',.34,img=ART+'n_woodoil.png'); M('tin',.36,.8,var=.07,vs=70,rvar=.10); M('brass',.30,.85,var=.08,vs=90,rvar=.10); M('oil',.07); k=N('tin')
    k.m('tin','#b8b5ab'); k.turn(mm([(0,2.4),(44,2.2),(46,1),(47.2,0),(49,.1),(50,1.3),(50,3),(49.2,4.2),(48.4,4.8)]),seg=44); k.m('wrap'); k.wrap(mm([(48.4,4.8),(48.4,112.8)]),.0048,.1128,seg=44)
    k.m('tin','#b8b5ab'); k.turn(mm([(48.4,112.8),(49.2,113.4),(50,114.8),(50,116.6),(49,117.9),(47.4,117.9),(46.4,116.8),(46,114.8),(44.6,114.4),(40,115.6),(30,119.6),(23.6,122.6),(20.6,125),(19.4,128.6),(17.4,129)]),seg=44)
    k.m('brass',BRASS); k.ribs(mm([(17.6,128.8,0),(19,129,0),(19.6,130,1),(19.6,143,1),(19,145,.5),(17.6,146.2,0),(15.6,146.4,0),(14.8,145.6,0),(0,145.6,0)]),n=26,depth=.0010,seg=2)
    # one drip somebody did not wipe
    a=math.radians(-58); D_=lambda r,z,o=0:Vector((math.cos(a+o)*r,math.sin(a+o)*r,z))*.001; k.m('oil','#8a4c12'); k.pipe([D_(24,122.6),D_(31,119.6),D_(40,116),D_(45,115.4),D_(48,118),D_(50.3,116.4),D_(50.2,113),D_(48.9,110),D_(48.9,98),D_(48.9,90),D_(48.8,87.6)],[.0010,.0021,.0024,.0022,.0019,.0019,.0018,.0017,.0016,.0024,.0008],8,sub=2,ratio=.55,up=(math.cos(a)*.7,math.sin(a)*.7,.7)); return [k.build(sharp=40)]
@item('road-hand-plane',views=[(-1.1,-1.2,.6),(1.5,-.2,.35),(-.6,1.5,.7)],thumb=th((-1.25,-1.0,.6)),size=2048,shelf=768,ao_dist=.05,ao=.6)
def a():
    M('iron',.38,.62,var=.10,vs=55,rvar=.10); M('jap',.40,var=.07,vs=500); M('oakw',.34,img=TEXDIR+'oak.webp',var=.07,vs=40); M('brass',.28,.85,var=.08,vs=90,rvar=.08); M('blade',.28,.66,var=.06,vs=80,rvar=.06); k=N('plane'); L,W=.1225,.0330
    side=lambda y:interp([-L,-.100,-.075,-.050,-.030,-.005,.015,.040,.062,.085,L],[.0110,.0115,.0150,.0290,.0440,.0505,.0490,.0370,.0215,.0130,.0110],y)
    # sole and cheeks: one casting. ground bright outside, painted inside
    ys=[-.0985,-.084,-.074,-.066,-.059,-.052,-.045,-.038,-.030,-.021,-.011,0,.011,.021,.030,.039,.048,.057,.067,.080,.0985]; ol=[(W-.024+.024*math.sin(a),-L+.024-.024*math.cos(a)) for a in [i/4*math.pi/2 for i in range(5)]]; r=ol+[(W,y) for y in ys[1:-1]]+[(x,-y) for x,y in ol[::-1]]; o=[(0,-L)]+r+[(0,L)]+[(-x,y) for x,y in r[::-1]]; n=len(o); nn=[]
    for i in range(n): d=Vector(o[(i+1)%n])-Vector(o[i-1]); nn.append(Vector((d.y,-d.x)).normalized())
    R=[]
    for ins,zf in ((.0012,lambda h:0),(0,lambda h:.0010),(0,lambda h:h-.0012),(.0010,lambda h:h),(.0030,lambda h:h),(.0038,lambda h:h-.0012),(.0040,lambda h:.0052),(.0060,lambda h:.0044)): R.append([Vector((*(Vector(p)-q*ins),zf(side(p[1])))) for p,q in zip(o,nn)])
    k.grid(R,cv=True,look=lambda i,j:('iron',hx('#a3a6a7')) if i<4 else ('jap',hx(GREEN))); k.m('iron','#a3a6a7'); k.face(R[0][::-1]); k.m('jap',GREEN); k.face(R[-1])
    # frog, blade, chip breaker, lever cap, all lying at 45 degrees
    A=Vector((0,-.0150,.0050)); d=Vector((0,1,1)).normalized(); u=Vector((0,-1,1)).normalized(); BM=Matrix.Translation(A)@Matrix((Vector((1,0,0)),d,u)).transposed().to_4x4()
    k.m('jap',GREEN); k.stack.append(Matrix.Rotation(math.radians(90),4,'Z')); k.prism([(-.006,.0045),(.050,.0045),(.050,.016),(.0560,.060),(.0500,.0665)],-.0225,.0225,.0016); k.stack.pop()
    k.stack.append(BM); k.m('blade','#b9bcbd'); k.slab([(-.0255,0),(.0255,0),(.0255,.158),(.0243,.1645),(.0205,.1700),(.0135,.1735),(.0050,.1747),(-.0050,.1747),(-.0135,.1735),(-.0205,.1700),(-.0243,.1645),(-.0255,.158)],0,.0022,.0005,1); k.m('blade','#a9adae')
    k.grid([[(x,y,z+e) for x,e in ((-.0252,0),(-.0252,1.4e-3),(.0252,1.4e-3),(.0252,0))] for y,z in ((.0035,.0022),(.0070,.0048),(.0130,.0052),(.0230,.0024),(.0400,.0022),(.1180,.0022),(.1290,.0022))],cv=True,cap=(True,True))
    cap=[(.0225,.0100),(.0230,.030),(.0215,.050),(.0165,.068),(.0135,.082),(.0150,.095),(.0165,.106),(.0130,.1145)]; prof=lambda y:.0052+.0060*ss(.010,.024,y)-.0010*ss(.09,.114,y); FLAT['lev']=(.050,.1045); M('lev',.26,.8,var=.05,vs=80,img=ART+'n_lever.png'); k.m('lev',BRASS)
    P=[[(x*w,y,prof(y)-(.0062 if abs(x)>1 else .0016 if abs(x)==1 else 0)) for x in (-1.0001,-1,-.86,0,.86,1,1.0001)] for w,y in cap]; k.grid(P,uv=lambda i,j:(.5+P[i][j][0]/.050,(P[i][j][1]-.010)/.1045)); k.m('brass',BRASS); k.face([P[-1][0],P[-1][1],P[-1][2],P[-1][4],P[-1][5],P[-1][6]]); k.face([P[0][6],P[0][5],P[0][4],P[0][2],P[0][1],P[0][0]])
    k.m('brass','#b98b3e'); k.rbox((0,.1080,.0150),(.0215,.0290,.0052),.0022,2,Matrix.Rotation(math.radians(9),4,'X')); k.m('blade','#c6c9ca'); k.turn(mm([(7.2,-1),(7.2,1.6),(6.2,2.8),(0,3.2)]),(0,.0560,.0112),(0,0,1),14); k.m('dark','#1b1b1c'); k.box(0,.0560,.0140,.0118,.0014,.0006,skip='-z')
    k.stack.pop()
    # adjusting wheel
    k.m('brass',BRASS); k.ribs([(.0060,-.006,0),(.0135,-.0055,0),(.0145,-.0045,1),(.0145,.0045,1),(.0135,.0055,0),(.0070,.006,0),(.0060,.0085,0),(0,.0085,0)],(0,.0665,.0400),(0,1,-.12),n=18,depth=.0012,seg=2); k.m('blade','#a9adae'); k.cyl((0,.048,.0420),(0,.063,.0402),.0036,seg=8)
    # oak handle: thick where the palm sits, a horn over the hand, a foot in front
    F=[(47,4.4),(47.6,9),(53,19),(58,32),(61.5,46),(65,60),(69.5,73),(72.5,84),(73.5,93),(75.5,100),(81,105),(90,107.6)]; Bk=[(105,4.4),(105.4,9),(100,20),(94.6,33),(92.6,47),(94,61),(99,74),(106.5,85),(114.5,92.5),(118.5,98.5),(115.5,103.6),(107,107)]; Wd=[10.5,11.6,12.4,12.8,12.9,12.9,12.6,12,11.2,10.4,8.4,4.6]; m=16; S_=[]
    for (y0,z0),(y1,z1),w in zip(F,Bk,Wd): c=Vector((0,(y0+y1)/2,(z0+z1)/2)); ax=Vector((0,(y1-y0)/2,(z1-z0)/2)); c=c+Vector((0,3.6,-1.5*(z0/105))); S_.append([(c+ax*math.copysign(abs(math.cos(t))**.80,math.cos(t))+Vector((w,0,0))*math.copysign(abs(math.sin(t))**.80,math.sin(t)))*.001 for t in [j/m*T for j in range(m)]])
    k.m('oakw',(1.55,.88,.40)); k.grid(S_,cv=True,cap=(False,True)); k.m('brass',BRASS); k.turn(mm([(5.6,-1),(5.6,.7),(4.6,1.4),(0,1.4)]),(0,.1021,.1052),(0,.03,1),12)
    # the round knob in front
    k.m('oakw',(1.55,.88,.40)); k.turn(mm([(17.6,4.4),(18.4,6),(17.6,9),(13.6,12.6),(11.4,17),(11.2,22),(13,28),(16.6,33),(18.8,39),(18.6,45),(15.6,50),(10,52.8),(5.8,53.4),(0,53.4)]),(0,-.0790,0),seg=22); k.m('brass',BRASS); k.turn(mm([(5.4,52.6),(5.4,54),(4.4,54.7),(0,54.7)]),(0,-.0790,0),seg=12)
    # a curl of oak it has just made: out of the mouth, up and over
    M('shav',.7,var=.10,vs=40,stretch=(2,30,30)); k.m('shav','#e8c793'); q=[(-.0300,.0050),(-.0335,.0062),(-.0370,.0090)]; c0=(-.0440,.0165)
    for i in range(24): t=i/23; a_=math.radians(-48)+t*T*1.75; r=lerp(.0112,.0046,t**.8); q.append((c0[0]+r*math.cos(a_)+.0020*t,c0[1]+r*math.sin(a_)))
    k.grid([[(-.0150+j*.0095+.0085*(i/26)**1.4,p[0]+(j-1.5)*.0010*(i/26),p[1]+(j-1.5)*.0006*(i/26)) for j in range(4)] for i,p in enumerate(q)]); k.keep.add(k.g); return [grain(k.build(sharp=36),'oakw',2,.10)]
@item('track-helmet',views=[(-.75,-1.4,.45),(1.5,.1,.25),(.8,1.4,.5)],thumb=th((-.85,-1.35,.40)),size=2048,shelf=768,ao_dist=.09,ao=.5)
def a():
    bright(); M('shell',.11,img=ART+'n_helmet.png'); M('visor',.045,.35,img=ART+'n_visor.png'); FLAT['visor']=(.36,.092); DENS.update(shell=1.25,visor=1.25,pad=.35,trim=.45,mesh=.5); M('trim',.75); M('mesh',.85); M('gl',.13); M('pad',.95,var=.10,vs=500); zc,zh=.150,.120; k=N('helmet')
    # the head shape: how far it reaches forward, back and sideways at each height
    zs=[0,.012,.030,.050,.070,.090,.108,.125,.150]; Fr=[.1550,.1635,.1745,.1795,.1765,.1665,.1555,.1505,.1490]; Ba=[.1150,.1165,.1210,.1295,.1390,.1475,.1535,.1572,.1590]; Si=[.1035,.1050,.1080,.1120,.1160,.1195,.1218,.1232,.1240]
    def P(a,z,o=0):
        if z>zc: c=min(1,(z-zc)/zh); m=max(0,1-c*c)**.5; f,b,w=Fr[-1]*m*(1+.03*c*m),Ba[-1]*m**.94,Si[-1]*m**.96
        else: f,b,w=interp(zs,Fr,z),interp(zs,Ba,z),interp(zs,Si,z)
        co,si=math.cos(a),math.sin(a); q=2+.18*ss(.10,.03,z)*(1 if co>0 else 0); q=1/(abs(co)**q+abs(si)**q)**(1/q); p=Vector((w*si*q,-(f if co>0 else b)*co*q,z))
        return p+Nn(a,z)*o if o else p
    def Nn(a,z):
        e=1e-3; z=min(z,zc+zh-.0008); u=P(a+e,z)-P(a-e,z); v=P(a,min(z+e,zc+zh-.0002))-P(a,max(z-e,0)); n=u.cross(v); return n.normalized() if n.length>1e-12 else Vector((0,0,1))
    zb=lambda a:.0060+.0115*ss(.55,1.0,abs(a)/math.pi)+.0060*ss(.30,.0,abs(a)/math.pi); nA=40; A=[(j/nA*2-1)*math.pi for j in range(nA+1)]
    zz=[zc+zh*math.cos(t*math.pi/2) for t in (.0004,.12,.24,.37,.50,.64,.78,.90,1.0)]; low=[.80,.62,.46,.32,.19,.08,0]; Z=lambda i,a:zz[i] if i<len(zz) else zb(a)+(zc-zb(a))*low[i-len(zz)]
    k.m('shell'); G=[[P(a,Z(i,a)) for a in A] for i in range(len(zz)+len(low))]; k.grid(G,uv=lambda i,j:(j/nA,Z(i,A[j])/.27)); k.m('trim','#17171a'); k.pipe([P(a,zb(a),-.0012) for a in A[:-1]],.0042,4,closed=True)
    k.m('pad','#1d1d20'); I=[[P(a,zb(a)+dz,-o) for a in A[::2]] for o,dz in ((.004,-.0010),(.026,.0040),(.044,.070))]; k.grid(I); k.keep.add(k.g); k.face([p for p in I[-1][:-1]]); k.keep.add(k.g)
    # visor: a dark curved window in a rubber seal, with a sun strip across the top
    am=math.radians(83); z0,z1=.1040,.1945; nu=24; U_=[math.copysign(1-(1-abs(u))**1.9,u) for u in [2*i/nu-1 for i in range(nu+1)]]; E=lambda u:max(0,1-abs(u)**5.5)**(1/2.6)
    def vz(u,v,g=0): m=.1485-.004*(1-u*u)*0; e=E(u); return m+(z1+g-m)*e*v if v>0 else m+(m-z0+g)*e*v
    def sheet(o,g,ga,rows): return [[P(u*(am+ga),vz(u,v,g),oo) for u in U_] for v,oo in rows]
    k.m('trim','#141416'); k.grid(sheet(0,.0042,.030,[(1.0,-.001),(1.0,.0018),(-1.0,.0018),(-1.0,-.001)])); k.m('visor'); V_=[(1.0,.0010),(1.0,.0034),(.95,.0043),(.32,.0048),(-.34,.0048),(-.945,.0043),(-1.0,.0034),(-1.0,.0010)]; k.grid(sheet(0,0,0,V_),uv=lambda i,j:(.5+U_[j]*.5,.5+V_[i][0]*E(U_[j])*.5))
    # hinge covers, lock tab, screws
    for s in (-1,1):
        a=s*math.radians(81); n=Nn(a,.1485); c=P(a,.1485); k.m('gl','#2a2a2d'); k.turn(mm([(20.5,-2.5),(20.5,4.8),(18.4,6.7),(8.6,7.4)]),c,n,20); k.m('gl',ORANGE); k.turn(mm([(8.6,7.3),(7.8,8.7),(0,9)]),c,n,12); k.m('steel','#c9ccce')
        a=s*math.radians(142); k.turn(mm([(7,-1),(7,1.6),(4.2,2.2),(4.2,6.5),(6.2,7),(6,9.4),(0,9.8)]),P(a,.0780),Nn(a,.0780),9)
    n=Nn(0,.1030); c=P(0,.1030,.0040); k.m('gl',ORANGE); k.rbox(c,(.030,.0060,.0105),.0024,1,Matrix((Vector((1,0,0)),-n,Vector((1,0,0)).cross(-n))).transposed().to_4x4())
    # vents: a raised lip round a dark mesh floor
    def vent(a,z,w,h,col,e=3.2,m=18,tilt=0,up=.0042):
        R=Vector((P(a,z).x,P(a,z).y)).length; sl=max(.35,Nn(a,z).xy.length); R_=[]
        for ins,o in ((0,-.0006),(.0009,up*.8),(.0022,up),(.0038,up),(.0052,.0007)):
            r=[]
            for i in range(m): t=i/m*T; x=(w/2-ins)*math.copysign(abs(math.cos(t))**(2/e),math.cos(t)); y=(h/2-ins)*math.copysign(abs(math.sin(t))**(2/e),math.sin(t)); y+=x*tilt; r.append(P(a+x/R,z+y*sl,o))
            R_.append(r)
        k.m('gl',col); k.grid(R_,cv=True,look=lambda i,j:('gl',hx(col)) if i<3 else ('mesh',hx('#0b0b0c'))); k.m('mesh','#0b0b0c'); k.face(R_[-1]); return R_
    vent(0,.0555,.070,.0240,'#2a2a2d'); [vent(s*math.radians(31),.0570,.040,.0200,'#2a2a2d',2.8,14,s*.20) for s in (-1,1)]; [vent(s*math.radians(19),.2270,.021,.034,'#2a2a2d',3.4,14) for s in (-1,1)]
    k.m('gl','#2a2a2d'); [k.pipe([P(x/.17,.0555+dz,.0026) for x in (-.031,0,.031)],.0011,4,caps=False) for dz in (-.0030,.0030)]
    # the lip at the back that lets the air off
    uu=[-1,-.93,-.80,-.60,-.35,-.12,.12,.35,.60,.80,.93,1]; W_=lambda u:(1-abs(u)**9*.55 if abs(u)<1 else 0); S_=[(.2450,.0002),(.2370,.0030),(.2270,.0072),(.2160,.0110),(.2060,.0140),(.2045,.0128),(.2090,.0004)]; k.m('gl','#2a2a2d'); k.grid([[P(math.pi+u*.62,z-.012*u*u,o*W_(u)-(.0004 if abs(u)<1 else .0025)) for u in uu] for z,o in S_]); return [k.build(sharp=40)]
def fingers(P,seed):
    """a left glove lying palm down, fingers toward +y, thumb toward +x"""
    r=random.Random(seed); FN=[((.0290,.049),.078,6,.0110),((.0095,.055),.088,1,.0113),((-.0110,.053),.081,-4,.0109),((-.0300,.043),.063,-11,.0100)]; C=[]; d=None
    for (x,y),L,ang,rr_ in FN:
        ang=math.radians(ang+r.uniform(-1.6,1.6)); dx,dy=math.sin(ang),math.cos(ang); h=r.uniform(.8,1.25); pts=[(x-dx*.014,y-dy*.014,.0155),(x+dx*L*.40,y+dy*L*.40,.0165+.0070*h),(x+dx*L*.74,y+dy*L*.74,.0122+.0026*h),(x+dx*(L-.004),y+dy*(L-.004),.0072)]; C.append((pts,rr_)); f=np.minimum.reduce([cone(P,a,b,ra,rb,.84) for a,b,ra,rb in zip(pts,pts[1:],(rr_,rr_*.98,rr_*.95),(rr_*.98,rr_*.95,rr_*.86))]); d=f if d is None else smin(d,f,.0022)
    return d,C
def one(seed,mir):
    C=[]
    def f(P):
        P=P.astype(np.float32); d,c=fingers(P,seed); C[:]=c; x,y,z=P[...,0],P[...,1],P[...,2]; bow=.0036*(1-(x/.045)**2); Q=P.copy(); Q[...,2]=z-bow; w=.0355+.0055*np.clip((y+.05)/.09,0,1); Q[...,0]=x*(.0440/w); pm=rbx(Q,(0,.002,.0132),(.0440,.052,.0120),.0112); d=smin(d,pm,.0095)
        th=np.minimum(cone(P,(.024,-.030,.0140),(.0570,.000,.0165),.0150,.0126,.88),cone(P,(.0570,.000,.0165),(.0715,.038,.0110),.0126,.0104,.88)); d=smin(d,th,.0100); wr=cone(P,(0,-.036,.0142),(0,-.074,.0138),.0345,.0300,.42); d=smin(d,wr,.0140)
        cf=smax(cone(P,(0,-.070,.0140),(0,-.150,.0182),.0305,.0430,.44),-(y+.1060),.0015); d=smin(d,cf,.0050); inn=cone(P,(0,-.080,.0142),(0,-.150,.0182),.0278,.0408,.42); return smax(d,-inn,.0012)
    hi=skin('glove%d'%seed,f,(-.066,-.112,-.002),(.092,.158,.044),.00115,3); V=vco(hi); n=vno(hi); x,y,z=V.T; up=ss_(.0,.35,n[:,2]); back=n[:,2]>-.12
    # cloth: soft wrinkles, creases over the joints, a gathered wrist, a strap, and seams on the outside
    q=noise3(V*np.array((1,2.2,1)),70,seed,3); q2=noise3(V*np.array((.45,1.9,1)),120,seed+20,2); D=(.0016*q+.0009*q2)*(.40+.60*(y<.045))*(.15+.85*ss_(-.098,-.080,y)); fold=np.zeros(len(V)); band=np.zeros(len(V),bool)
    seam=np.zeros(len(V))
    for pts,r_ in C:
        p=np.array(pts); a,b=p[0,:2],p[-1,:2]; L=np.linalg.norm(b-a); e=(b-a)/L; s_=(V[:,:2]-a)@e; w=np.abs((V[:,:2]-a)@np.array((e[1],-e[0]))); near=(w<r_*1.35)&(s_>.012)&(s_<L+.02); zc_=np.interp(s_,[0,.40*L,.74*L,L],p[:,2])
        for j in (.40,.74): g=np.exp(-((s_-j*L)/.0075)**2); fold+=near*g*np.cos((s_-j*L)/.0030*1.7+q*2.2)*.00115*up
        band|=near&(s_>.50*L)&(s_<.645*L)
        seam=np.maximum(seam,near*(np.abs(z-zc_)<.0010)*(np.abs(n[:,2])<.62))
    g=np.exp(-((y+.058)/.0085)**2); fold+=g*np.cos(y/.0046*T)*.0009; sm=np.maximum(seam,(y<.048)&(y>-.100)&(np.abs(z-.0135)<.0010)&(np.abs(n[:,2])<.5)&(np.abs(x)>.02)); D=D+fold+sm*.0011
    st=(up>.2)*(z>.0165)*ss_(.0112,.0100,np.abs(y+.0780))*ss_(-.0225,-.0210,x)*ss_(.0345,.0330,x); D=np.where(st>.02,D*.25,D)+st*.0024; ed=(st>.98)&((np.abs(np.abs(y+.0780)-.0078)<.0006)|(np.abs(x-.0305)<.0006)); D-=ed*.0006
    setco(hi,V+n*D[:,None]); mt=np.where(back,0,1); mt=np.where(band&back,4,mt); mt=np.where((y<-.080)&((n[:,1]>.5)|((n[:,2]<-.2)&(z>.012))|((n[:,2]>.2)&(z<.012))),1,mt); mt=np.where(st>.35,2,mt); mt=np.where(sm>0,3,mt)
    me=hi.data; uv=me.uv_layers.new(name='uv'); L=np.empty(len(me.loops),np.int64); me.loops.foreach_get('vertex_index',L); uv.data.foreach_set('uv',np.stack([(x[L]+.060)/.140,(y[L]+.120)/.270],1).astype(np.float32).ravel()); vmat(hi,['back','palm','strap','thread','band'],mt); fcol(hi,[(1,1,1),hx('#37322f'),hx('#d9ccae'),hx('#7d7260'),hx('#cb5c1e')],ed,hx('#a5642f')); calm=V+n*(np.where(st>.02,D,fold*.7+(D-fold)*.25))[:,None]; lo=light(hi,1725,calm); lo=cook('g%d'%seed,hi,lo,out=.0028,sides=lambda c,n:2 if c.y<-.070 and (n.x*c.x*.3+n.z*(c.z-.0148)<-.0002 or n.y>.6) else 0 if n.z>0 else 1)
    if mir: lo.data.transform(Matrix.Scale(-1,4,(1,0,0))); lo.data.flip_normals()
    return lo
def ss_(a,b,x): t=np.clip((x-a)/(b-a),0,1); return t*t*(3-2*t)
@item('track-gloves',views=[(-.5,-1.5,.9),(1.4,-.8,.5),(0,-.45,1.5)],thumb=th((-.45,-1.35,1.05)),size=1024,shelf=512,normal=True,ao_dist=.05,ao=.6)
def a():
    M('back',.90,var=.05,vs=260,img=ART+'n_glove.png'); M('palm',.95,var=.10,vs=200); M('strap',.6); M('thread',.8); M('band',.88,var=.05,vs=260); a_,b_=one(3,False),one(8,True); [o.data.transform(Matrix.Scale(.935,4)) for o in (a_,b_)]
    a_.matrix_world=Matrix.Translation((.058,.0,0))@Matrix.Rotation(math.radians(180+7),4,'Z'); b_.matrix_world=Matrix.Translation((-.041,.010,.0080))@Matrix.Rotation(math.radians(-9),4,'Y')@Matrix.Rotation(math.radians(180-15),4,'Z'); bpy.context.view_layer.update()
    b_.data.transform(b_.matrix_world); b_.matrix_world=Matrix(); W=vco(b_); Y=W[:,1]-.010; W[:,2]-=(.0080+.156*(W[:,0]+.041))*np.maximum(ss_(-.028,-.095,Y),.8*ss_(.050,.100,Y)); setco(b_,W)      # it lies over the other thumb, but its fingers and cuff hang down to the shelf
    bpy.context.view_layer.update(); return [join([a_,b_],'gloves')]
if __name__=='__main__': run()
