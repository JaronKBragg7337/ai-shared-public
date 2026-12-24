# The Necklace: boats as display models on stands, the lockbox at hand size, the tree, the castaway (rebuilt), the port (building and dock together)
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from i_common import *; from i_common import _py
def woods(): M('walnut',.36,var=.28,vs=22,stretch=(1,9,9)); M('brass',.30,1,var=.08,vs=60); M('bark',.95,var=.35,vs=7,stretch=(3,3,.6)); M('leaf',.7,var=.35,vs=3); M('sand',.95,var=.16,vs=26); M('bone',.62,var=.16,vs=30); M('stone',.95,var=.25,vs=9); M('water',.12,var=.25,vs=9)
def on_stand(obs,sc,L,name,sub,sad,rz=0,h=.055,keelz=None,wide=.26):
    """the boat at 1:n on a walnut base with two cradles and a brass plate"""
    woods(); move(obs,rz=rz); lo,hi=boxes(obs); move(obs,-(lo[0]+hi[0])/2*sc,-(lo[1]+hi[1])/2*sc,-lo[2]*sc+h+.055,sc=sc); k=S('base'); k.m('walnut','#5d3922'); k.rbox((0,0,h/2),(L,wide,h),.012,2); k.m('walnut','#6d452b'); k.rbox((0,0,h+.004),(L-.05,wide-.05,.012),.004,1)
    body=one(obs)
    for x in sad:   # cradle: a plank cut to the hull. find how low the hull is at each y
        w=.10; ys=[-w+w*2*i/8 for i in range(9)]; dg=body.evaluated_get(bpy.context.evaluated_depsgraph_get()) ; zz=[]
        for y in ys: hit,loc,_,_=body.ray_cast(Vector((x,y,h)),Vector((0,0,1))); zz.append(min(loc.z+.004,h+.16) if hit else h+.16)
        k.m('walnut','#5d3922')
        for i in range(8): k.poly([(x-.012,ys[i],h),(x-.012,ys[i+1],h),(x-.012,ys[i+1],zz[i+1]),(x-.012,ys[i],zz[i])]); k.poly([(x+.012,ys[i+1],h),(x+.012,ys[i],h),(x+.012,ys[i],zz[i]),(x+.012,ys[i+1],zz[i+1])]); k.poly([(x-.012,ys[i],zz[i]),(x-.012,ys[i+1],zz[i+1]),(x+.012,ys[i+1],zz[i+1]),(x+.012,ys[i],zz[i])])
        for i,s in ((0,-1),(8,1)): k.poly([(x-.012,ys[i],h),(x+.012,ys[i],h),(x+.012,ys[i],zz[i]),(x-.012,ys[i],zz[i])])
    pw=.30; f=text([(name,.42,.36,None),(sub,.24,.74,None)],600,120,'pl_%s.png'%name[:4].strip(),bg='#c9a050',fg='#2a1c0a',font='georgiab.ttf'); M('plate',.38,.6,img=f); k.m('brass','#b98a3c'); k.box(0,-wide/2-.002,h*.12,pw+.008,.004,h*.76); k.m('plate'); y=-wide/2-.0046; k.face([(-pw/2,y,h*.16),(pw/2,y,h*.16),(pw/2,y,h*.84),(-pw/2,y,h*.84)],[(0,0),(1,0),(1,1),(0,1)])
    return [one([body,k.build(sharp=40)])]
SH=dict(size=2048,shelf=640,tris_max=9000,ao_dist=.10)
def thick(obs,f):
    """ropes are too thin to see on a model: fatten them"""
    for o in obs:
        if not o.name.startswith(('forestay','port_shroud','starboard_shroud','mainsail_seam')): continue
        me=o.data; me.calc_loop_triangles(); 
        for v in me.vertices: pass
        c=np.array([v.co for v in me.vertices]); m=c.mean(0); u,s,vt=np.linalg.svd(c-m,full_matrices=False); d=vt[0]; t=(c-m)@d; ax=m+np.outer(t,d); n=ax+(c-ax)*f
        for v,q in zip(me.vertices,n): v.co=q
@thing('necklace-sailboat',(-.55,-1.5,.35),**SH)
def a():
    obs=raw('nk_sailboat'); thick(obs,1.8)
    for o in nm(obs,'mainsail','jib'):   # cloth with panel lines instead of a plain sheet
        if 'seam' in o.name: continue
        M('sail',.9,var=.10,vs=1.2); setmat(o,bpy.data.materials['sail']); paint(o,lambda p,n,*r:mix(hx('#e6dcc4'),hx('#c9bb9b'),.55*(1 if abs((p.z*1.55+p.x*.25)%1-.5)>.462 else 0)))
    return on_stand(obs,.25,1.5,'SEA SERPENT','30-foot sloop   1:4',(-.42,.42),wide=.30)
@thing('necklace-black-yacht',(-.6,-1.5,.5),**SH)
def a(): obs=raw('nk_blackYacht'); glow(obs,['#2fd4c8']); return on_stand(obs,.2,1.7,"SERPENT'S SHADOW",'12-metre yacht   1:5',(-.55,.50),wide=.30)
@thing('necklace-naia-vessel',(-.6,-1.5,.5),**SH)
def a(): obs=raw('nk_naiaVessel'); glow(obs,['#7fdcff']); return on_stand(obs,.2,1.6,"NAIA'S VESSEL",'11-metre boat   1:5',(-.50,.50),wide=.30)
@thing('necklace-lockbox',(-.65,-1.5,.95),size=1024,shelf=384,tris_max=4600,ao_dist=.05)
def a():
    obs=raw('nk_lockboxNecklace'); obs=drop(obs,nm(obs,'Weaver_micro_sigil')); glow(obs,['#2f62ff','#8fb8ff'],.7); [slim(o,110) for o in nm(obs,'silver_chain')]; ob=one(obs); return move([ob],sc=.38)
@thing('necklace-mahogany-tree',(-.7,-1.5,.18),size=2048,shelf=384,normal=False,tris_max=7600,ao_dist=1.6)
def a():
    woods(); obs=raw('nk_mahoganyTree'); lv=nm(obs,'sunlit','deep'); C=[]
    for o in lv:   # the page's leaf blobs tell us where the crown is
        c=np.array([v.co for v in o.data.vertices]); C.append(c)
    C=np.concatenate(C); obs=drop(obs,lv); R=np.random.default_rng(4); cs=[C[R.integers(len(C))]]
    for _ in range(25): d=np.min([np.linalg.norm(C-q,axis=1) for q in cs],0); cs.append(C[int(np.argmax(d*R.uniform(.6,1,len(C))))])
    wood=one(obs,'wood'); setmat(wood,bpy.data.materials['bark']); slim(wood,1800); paint(wood,lambda p,n,*r:mix(hx('#5a3e2b'),hx('#33241a'),ss(.2,.8,noise.noise(p*1.7)+.5)) if p.z>.35 else mix(hx('#5a3e2b'),hx('#44502c'),.45*ss(.35,0,p.z)))
    M('leafy',.85,var=.55,vs=1.6,var2=(hx('#3c7434'),.50,.60,2.6)); k=S('crown'); k.m('leafy','#1d4425'); K=[]
    for q in cs: r=R.uniform(1.15,1.6); K.append((Vector(q),r)); k.ico(tuple(q),r,1 if 0 else 2)
    core=k.build(sharp=180); jig(core,.42,.75,3); 
    for v in core.data.vertices: pass
    paint(core,lambda p,n,*r:mix(hx('#12301a'),hx('#2a5a2d'),ss(-.6,.9,n.z))); slim(core,2600)
    k=S('lv'); cols=('#3a7a35','#2c6530','#4b8c3a','#5e9a40','#24562a')
    for i in range(1350):
        q,r=K[int(R.integers(len(K)))]; d=Vector(R.normal(size=3)); d.normalize(); d.z=abs(d.z)*.9-.25; d.normalize(); c=q+Vector((d.x,d.y,d.z*.8))*(r*R.uniform(.90,1.18)); a=Vector(R.normal(size=3)); u=d.cross(a).normalized(); v=(d.cross(u)*R.uniform(-1,1)+d*R.uniform(.1,1.1)).normalized(); s=R.uniform(.34,.58); k.m('leaf',cols[int(R.integers(5))]); k.face([c-u*s,c-v*s*.5,c+u*s,c+v*s*.5])
    lv=k.build(sharp=180); [setattr(m,'use_backface_culling',False) for m in lv.data.materials]
    return [wood,core,lv]
@thing('necklace-castaway-skeleton',(-.55,-1.4,.95),size=1024,shelf=384,normal=False,tris_max=7000,ao_dist=.12)
def a():
    """rebuilt: the same pose on the same mound, with bones that look like bones. Head to the right, chain and stone still in his hand"""
    woods(); k=S('b'); B='#d9cfb6'; DB='#b8a888'
    def bone(a,b,r,k1=1.7,k2=1.5):
        a,b=Vector(a),Vector(b); d=(b-a).normalized(); L=(b-a).length; s=d.cross(Vector((0,0,1))).normalized(); k.m('bone',B); n=9; P=[a+(b-a)*(i/(n-1)) for i in range(n)]
        up=d.cross(s); G=[]
        for i,p in enumerate(P): t=i/(n-1); q=r*(.78+.0*t)+r*(k1-.78)*max(0,1-t/.16)**1.4+r*(k2-.78)*max(0,1-(1-t)/.16)**1.4; G.append([p+(s*math.cos(x)+up*math.sin(x))*q for x in [j/8*T for j in range(8)]])
        k.grid(G,cv=True)
        for p,q in ((a,k1),(b,k2)): [k.ball(tuple(p+s*r*.62*e),r*q*.62,8,5) for e in (-1,1)]
    # skull, on its side, looking at us
    sk=Matrix.Translation((.98,-.02,.150))@Matrix.Rotation(math.radians(24),4,'X')@Matrix.Rotation(math.radians(-28),4,'Z'); k.stack.append(sk); k.m('bone',B)
    G=[]
    for i in range(15):
        ph=i/14*math.pi; row=[]
        for j in range(20):
            th=j/20*T; x=math.sin(ph)*math.cos(th); y=math.sin(ph)*math.sin(th); z=math.cos(ph); X=x*.076; Y=y*.096; Z=z*.080
            if z<-.1: X*=1-.30*ss(-.1,-.9,z); Y=Y*(1-.10*ss(-.1,-.9,z))
            if y<-.3 and -.55<z<.05: Y+=.006
            row.append((X,Y,Z+.02))
        G.append(row)
    k.grid(G,cv=True); k.rbox((0,-.066,-.052),(.074,.050,.052),.016,2)       # upper jaw
    [k.pipe([(s*.030,-.092,-.026),(s*.062,-.070,-.030),(s*.074,-.028,-.026),(s*.072,.012,-.020)],.0085,7,sub=3) for s in (-1,1)]; k.pipe([(-.058,-.076,.030),(-.032,-.098,.034),(0,-.093,.026),(.032,-.098,.034),(.058,-.076,.030)],.0095,7,sub=3)
    k.m('bone','#1c1712'); [k.ball((s*.031,-.0845,.004),.0195,12,8) for s in (-1,1)]; k.prism([(-.011,-.036),(.011,-.036),(.004,-.006),(-.004,-.006)],-.0935,-.080)
    k.m('bone','#e6dcc0'); [k.rbox((lerp(-.030,.030,i/7),-.0905+.010*abs(i/7-.5)*2,-.082),(.0074,.009,.014),.0025,1) for i in range(8)]
    k.m('bone',DB); k.stack.append(Matrix.Translation((0,.01,-.022))@Matrix.Rotation(math.radians(16),4,'X')); k.pipe([(-.062,-.005,-.022),(-.056,-.028,-.070),(-.030,-.082,-.094),(0,-.094,-.098),(.030,-.082,-.094),(.056,-.028,-.070),(.062,-.005,-.022)],.0115,8,sub=3); k.m('bone','#e6dcc0'); [k.rbox((lerp(-.028,.028,i/6),-.0905+.012*abs(i/6-.5)*2,-.080),(.0074,.008,.014),.0025,1) for i in range(7)]; k.stack.pop(); k.stack.pop()
    # spine, ribs, breastbone
    sp=[(.86-i*.0585,.004*math.sin(i*1.3),.085+.018*math.sin(i*.42)) for i in range(23)]
    for i,p in enumerate(sp): k.m('bone',B if i%3 else DB); r=.016+.0007*i; k.turn([(0,-.021),(r,-.021),(r*.86,0),(r,.021),(0,.021)],p,axis=(1,0,0),seg=9); (k.beam((p[0],p[1],p[2]+r*.7),(p[0]-.014,p[1],p[2]+r*2.0),.008,.011) if 1<i<21 else None)
    for i in range(10):
        x=.735-i*.047; R0=(.080,.105,.122,.132,.138,.140,.138,.130,.118,.100)[i]; z0=.085
        for s in (-1,1): k.m('bone',B if (i+s)%4 else DB); full=1.0 if i<7 else .72; k.pipe([(x-.045*t**1.2,s*R0*math.sin(t*math.pi*.93),z0-.012+.170*(1-math.cos(t*math.pi*.93))/2*(R0/.138)) for t in [q/8*full for q in range(9)]],.0072,6,sub=2)
    k.m('bone',DB); k.pipe([(.72,0,.215),(.62,0,.245),(.50,0,.250),(.42,0,.238)],.011,7,sub=2)
    for s in (-1,1): k.m('bone',B); k.pipe([(.735,s*.012,.205),(.752,s*.075,.190),(.742,s*.155,.140)],.0075,6,sub=3); k.grid([[(.62-.10*v+.05*u*(1-v),s*(.085+.085*u*(1-v*.8)),.082+.006*math.sin(u*3)) for u in (0,.5,1)] for v in (0,.35,.7,1)])
    # pelvis
    for s in (-1,1): k.m('bone',B); k.grid([[(-.42-.13*v+.02*math.cos(u*3),s*(.022+.115*math.sin(u*math.pi*.62)*(1-.45*v)),.075+.085*math.cos(u*math.pi*.6)*(1-.7*v)) for u in [q/6 for q in range(7)]] for v in [q/5 for q in range(6)]]); k.pipe([(-.50,s*.085,.095),(-.56,s*.080,.065),(-.585,s*.030,.060),(-.57,0,.062)],.014,7,sub=3)
    # arms, legs, hands, feet
    bone((.735,-.165,.130),(.45,-.330,.070),.0155); bone((.45,-.330,.070),(.205,-.400,.060),.0105); bone((.45,-.312,.064),(.205,-.378,.054),.0090)
    bone((.735,.165,.130),(.50,.350,.068),.0155); bone((.50,.350,.068),(.250,.440,.050),.0105); bone((.50,.335,.064),(.255,.418,.046),.0090)
    bone((-.52,-.105,.090),(-.94,-.165,.075),.0205,1.9,1.8); bone((-.94,-.165,.075),(-1.34,-.225,.050),.0165); bone((-.94,-.185,.066),(-1.34,-.250,.046),.0085)
    bone((-.52,.105,.090),(-.92,.235,.070),.0205,1.9,1.8); bone((-.92,.235,.070),(-1.31,.350,.045),.0165); bone((-.92,.215,.062),(-1.31,.328,.042),.0085)
    def hand(c,d,s,n=5,L=.085):
        c=Vector(c); d=Vector(d).normalized(); u=Vector((-d.y,d.x,0)); k.m('bone',DB); [k.rbox(tuple(c+u*(.012*(i%3-1))+d*(.012*(i//3))),(.012,.012,.012),.004,1) for i in range(6)]; k.m('bone',B)
        for i in range(n):
            a=(i-(n-1)/2)*.17; e=(d*math.cos(a)+u*math.sin(a)*s); p=c+d*.026+u*s*(i-(n-1)/2)*.012; 
            for l,r in ((L*.42,.0052),(L*.27,.0045),(L*.20,.0040)): q=p+e*l; k.cyl(tuple(p),tuple(q-e*.004),r,r*.8,6); p=q; p.z-=.004
    hand((.195,-.392,.062),(-1,-.12,0),1); hand((.240,.432,.052),(-1,.35,0),1); hand((-1.365,-.235,.052),(-1,-.5,0),1,L=.10); hand((-1.335,.348,.048),(-1,.55,0),1,L=.10)
    # the silver chain and its stone, still in his hand; a scrap of cloth
    M('silver',.25,1,var=.08,vs=90); M('gem',.10,emit=.35); k.m('silver','#c4ccd4'); pts=curve([Vector(q) for q in ((.10,-.385,.075),(.075,-.450,.064),(.115,-.520,.050),(.205,-.545,.042),(.285,-.505,.044),(.270,-.440,.056),(.190,-.392,.078))],5)[0]
    for i in range(0,len(pts)-1): a,b=Vector(pts[i]),Vector(pts[i+1]); k.stack.append(Matrix.Translation((a+b)/2)@(b-a).to_track_quat('X','Z').to_matrix().to_4x4()@Matrix.Rotation(math.pi/2*(i%2),4,'X')); k.pipe([(math.cos(q)*.0115,math.sin(q)*.0068,0) for q in [j/8*T for j in range(8)]],.0021,4,closed=True); k.stack.pop()
    k.turn([(.0205,0),(.0245,.004),(.0205,.008)],(.150,-.545,.040),axis=(0,-.35,1),seg=18,close=True); k.m('gem','#2450d8'); k.ball((.150,-.546,.043),.0185,10,6)
    b=k.build(sharp=46); k=S('m'); k.m('sand','#cdb88c'); n=46; k.grid([[((r:=(i/9)**.8)*math.cos(a:=j/n*T)*1.44*(1+(.09*math.sin(a*3+1)+.05*math.sin(a*7)+.02*math.sin(a*13))*r**4)-.12,r*math.sin(a)*.72*(1+(.12*math.sin(a*2)+.07*math.sin(a*5+2)+.03*math.sin(a*11))*r**4),.004+.095*(1-r*r)**1.2+(.016*noise.noise(Vector((r*math.cos(a)*7,r*math.sin(a)*4,2)))+.007*math.sin(9*r*math.sin(a)+2*r*math.cos(a)))*(1-r**6)) for j in range(n)] for i in range(10)],cv=True)
    rr=random.Random(8)   # what the tide left
    for (x,y,c,q) in ((-.75,-.42,'#e8d9c4',.030),(.42,.40,'#d99a86',.026),(-.20,.46,'#efe6d4',.022),(.62,-.46,'#c98a74',.024),(-1.12,.10,'#e8d9c4',.026)): k.m('bone',c); k.stack.append(Matrix.Translation((x,y,.045))@Matrix.Rotation(rr.uniform(0,6),4,'Z')@Matrix.Rotation(.5,4,'X')); k.grid([[(q*(.25+.75*t)*math.sin(w)*(1+.05*(j%2)),q*1.5*t*math.cos(w*.8),q*.55*math.sin(t*3.1)) for j,w in enumerate([-1.1+2.2*e/8 for e in range(9)])] for t in (0,.35,.7,1)]); k.stack.pop()
    k.m('rag','#3f5230') if 0 else k.m('bone','#46562f'); [k.pipe([(-.95+i*.05+.03*math.sin(i*2+j),.30+j*.03+.02*math.sin(i*1.3),.050+.006*(i%2)) for i in range(7)],.007,4,ratio=.4) for j in range(3)]; mound=k.build(sharp=180)
    k=S('c'); M('rag',.95,var=.2,vs=60); k.m('rag','#5a4a3c'); R=random.Random(2); k.grid([[(-.42+.62*u+.03*math.sin(v*7),-.30+.56*v+.03*math.sin(u*9),.108+.055*math.exp(-((v-.53)/.30)**2)+.012*math.sin(u*11+v*5)) for v in [q/9 for q in range(10)]] for u in [q/9 for q in range(10)]]); rag=k.build(sharp=180)
    bm=bmesh.new(); bm.from_mesh(rag.data); bmesh.ops.delete(bm,geom=[f for f in bm.faces if (abs(f.calc_center_median().x+.11)>.22 or abs(f.calc_center_median().y+.02)>.20) and R.random()<.55],context='FACES'); bm.to_mesh(rag.data); bm.free()
    return [mound,b,rag]
@thing('necklace-port',(-.7,-1.5,.5),size=2048,shelf=640,tris_max=9000,ao_dist=.15)
def a():
    """the chandler's house and the dock on one base, 1:5"""
    woods(); h=raw('nk_port'); [setmat(q,P('plaster','#dccba6',.92)) for q in h if q.name.startswith('lime_plaster')]; [setmat(q,P('foot','#8f8676',.95)) for q in h if q.name.startswith('stone_found')]; glow(h,['#ffb04d'],.8); d=raw('nk_dock'); lo,hi=boxes(d); move(d,x=.0,y=-3.95,z=-.30); H=one(h,'house'); D=one(d,'dock'); k=S('land'); k.m('stone','#8d8374'); k.box(0,.35,-.62,8.2,4.9,.60,.05); k.m('sand','#c5b083')
    k.box(0,.35,-.03,8.1,4.8,.04,.03); rr=random.Random(3)
    for i in range(27): x=-4.0+i*.31; k.m('stone',rr.choice(('#8d8374','#7a7164','#a0968a'))); k.rbox((x,-2.10+rr.uniform(-.03,.03),-.33),(.29,.18,.62),.04,1)
    k.m('water','#1f5a66'); k.box(0,-4.05,-1.42,8.2,4.0,.55,.0)
    G=[[(-4.1+8.2*i/22,-6.05+4.0*j/12,-.86+.05*math.sin(i*1.1+j*.8)+.035*math.sin(j*1.9-i*.5)) for j in range(13)] for i in range(23)]; k.m('water','#2a7480'); k.grid(G)
    def barrel(x,y,z,s=1): k.m('walnut','#7a5434'); k.turn([(0,0),(.25*s,0),(.30*s,.22*s),(.31*s,.40*s),(.30*s,.58*s),(.25*s,.80*s),(.22*s,.80*s),(.22*s,.77*s),(0,.77*s)],(x,y,z),seg=14); k.m('stone','#3a3a3c'); [k.turn([(r*s,z0*s),(r*s+.012,z0*s),(r*s+.012,(z0+.05)*s),(r*s,(z0+.05)*s)],(x,y,z),seg=14,close=True) for r,z0 in ((.287,.12),(.298,.60))]
    def crate(x,y,z,s,rz): k.stack.append(Matrix.Translation((x,y,z))@Matrix.Rotation(rz,4,'Z')); k.m('walnut','#94683e'); k.box(0,0,0,s,s,s,.01); k.m('walnut','#6b4727'); [k.box(sx*(s/2-.03),-s/2-.012,0,.07,.024,s) for sx in (-1,1)]; [k.box(0,-s/2-.012,q,s,.024,.07) for q in (0,s-.07)]; k.beam((-s/2+.05,-s/2-.012,.06),(s/2-.05,-s/2-.012,s-.06),.024,.07); k.stack.pop()
    barrel(2.0,-2.45+.55,.01); barrel(2.65,-1.75,.01); barrel(-2.7,-3.6,.36); crate(3.2,-1.55,.01,.62,.2); crate(3.15,-1.5,.63,.45,-.3); crate(2.6,-3.3,.36,.55,.4)
    k.m('sand','#b79a68'); [k.pipe([(-2.1+math.cos(q)*r,-3.3+math.sin(q)*r,.40+i*.05) for q in [j/16*T for j in range(16)]],.032,6,closed=True) for i,r in enumerate((.30,.28,.25))]
    b=k.build(sharp=40); o=[H,D,b]; move(o,sc=.2); lo,hi=boxes(o); move(o,z=-lo[2]+.05); k=S('base'); k.m('walnut','#4d2f1c'); lo,hi=boxes(o); w,dd=hi[0]-lo[0]+.07,hi[1]-lo[1]+.07; cy=(lo[1]+hi[1])/2; k.rbox((0,cy,.028),(w,dd,.056),.012,2); f=text([('THE CHANDLERY AND ITS DOCK',.42,.36,None),('the old Caribbean port   1:5',.24,.74,None)],720,100,'pl_port.png',bg='#c9a050',fg='#2a1c0a',font='georgiab.ttf'); M('plate',.38,.6,img=f); k.m('plate'); y=cy-dd/2-.0012; k.face([(-.18,y,.006),(.18,y,.006),(.18,y,.052),(-.18,y,.052)],[(0,0),(1,0),(1,1),(0,1)])
    return [one(o+[k.build(sharp=40)])]
if __name__=='__main__': main('neck')
