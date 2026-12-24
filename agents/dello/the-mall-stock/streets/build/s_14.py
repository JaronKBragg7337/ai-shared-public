import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from s_lib import *; from s_lib import _py; import random, s_13; from s_13 import siding,boards
# ---- Pirate World, the walk-in ship, the Town Square visitor, and the last bits of Ashgrove's rooms
def ship(id):
    n=13.5; s_13.S=n; siding('hull',(.29,.115,.045),.26); siding('hulld',(.085,.042,.024),.26); boards('dk',(.42,.27,.14),.24); wood('spar',(.30,.16,.08),.5,'x',.55,.5); wood('mast',(.34,.19,.09),.5,'z',.55,.5); plain('dkiron',(.045,.046,.050),.48,.25,.35,30); metal('gold',(.80,.55,.18),.3,.2); light('win',(1,.72,.32),1.0); plain('rope',(.34,.26,.16),.95); 
    q=N(M_('sail')); a=q.noise(q.pos((n*.5,)*3),1.2,5,.6); z=s_13.axisv(q,2); f=q.math('FRACT',q.math('DIVIDE',s_13.axisv(q,1),.62)); q.bs('Base Color',q.mix(q.mix((.80,.74,.60),q.ramp(a,(.3,.80),(.7,1.06)),1,'MULTIPLY'),q.ramp(f,(0,.72),(.05,1),(.95,1),(1,.72)),1,'MULTIPLY')); q.bs('Roughness',.95); cloth('flag',(.26,.006,.006),200); L=18.0; k=K('ship'); NU,NV=30,10
    def B(u): return 2.75*((.66+.34*math.sin(u/.45*math.pi/2)) if u<.45 else max(0,1-((u-.45)/.55)**2.6)**.85)
    zb=lambda u:.0+1.0*max(0,(.30-u)/.30)**2+2.6*max(0,(u-.72)/.28)**2.4
    zr=lambda u:4.3+(1.9*max(0,(.36-u)/.36)**.6 if u<.36 else 0)+1.25*max(0,(u-.5)/.5)**2
    def P(u,v,s=1):
        zz=zb(u)+(zr(u)-zb(u))*v; b=B(u)*(min(1,1.16*v**.50*(1-.16*v*v))) ; x=-L/2+L*.90*u+(1.7*v**1.5)*max(0,(u-.55)/.45)**2-.9*(v)*max(0,(.2-u)/.2); return (x,s*b,zz)
    for i in range(NU):
        for j in range(NV):
            u0,u1,v0,v1=i/NU,(i+1)/NU,j/NV,(j+1)/NV
            for s in (-1,1): k.tex('hulld' if j in(6,) or j<3 else 'hull'); k.poly([P(u0,v0,s),P(u1,v0,s),P(u1,v1,s),P(u0,v1,s)],away=(P((u0+u1)/2,.6)[0],0,P(.5,.55)[2]),smooth=True)
    # stern, with the captain's lit windows
    k.tex('hull'); st=[P(0,j/NV,-1) for j in range(NV+1)]+[P(0,j/NV,1) for j in range(NV,-1,-1)]; [k.poly([P(0,j/NV,-1),P(0,j/NV,1),P(0,(j+1)/NV,1),P(0,(j+1)/NV,-1)],toward=(-99,0,3)) for j in range(NV)]
    e=lambda z:(-L/2-.9*((z-1.0)/5.2)-.04); k.tex('win'); [k.poly([(e(4.35)-.03,y-.24,4.35),(e(4.35)-.03,y+.24,4.35),(e(5.15)-.03,y+.24,5.15),(e(5.15)-.03,y-.24,5.15)],toward=(-99,0,5)) for y in (-1.15,-.57,0,.57,1.15)]; k.tex('gold'); [k.beam((e(z)-.05,-1.62,z),(e(z)-.05,1.62,z),.14,.09) for z in (4.22,5.28)]; [k.beam((e(4.2)-.05,y,4.2),(e(5.3)-.05,y,5.3),.07,.07) for y in (-1.45,-.86,-.29,.29,.86,1.45)]; k.tex('win'); k.lathe([(.12,-.25),(.17,0),(.12,.25)],-L/2-1.15,0,6.75,8); k.tex('gold'); k.lathe([(0,.38),(.20,.25),(.12,.25)],-L/2-1.15,0,6.75,8); k.lathe([(.12,-.25),(.18,-.30),(0,-.42)],-L/2-1.15,0,6.75,8); k.cyl((-L/2-.75,0,6.1),(-L/2-1.15,0,6.35),.04,seg=6)
    # decks and rails
    def deck(u0,u1,z,m=14):
        k.tex('dk'); us=[u0+(u1-u0)*i/m for i in range(m+1)]
        def hb(u):
            v=max(0,min(1,(z-zb(u))/(zr(u)-zb(u)))); return P(u,v)
        for a,b in zip(us,us[1:]): A,C=hb(a),hb(b); k.poly([(A[0],-A[1],z),(C[0],-C[1],z),(C[0],C[1],z),(A[0],A[1],z)],toward=(0,0,99))
        return hb
    deck(.0,.985,3.55,24); h=deck(.0,.27,5.05,6); A=h(.27); k.tex('hull'); k.poly([(A[0],-A[1],3.55),(A[0],A[1],3.55),(A[0],A[1],5.05),(A[0],-A[1],5.05)],toward=(99,0,4)); k.tex('hulld'); k.box(A[0]+.04,0,3.55,.10,.9,1.3); k.tex('win'); [k.box(A[0]+.05,s*1.35,4.15,.06,.5,.5) for s in (-1,1)]; [(k.tex('spar'),k.box(A[0]+.25+.24*i,1.9,3.55,.26,.7,1.5-.25*(i+1))) for i in range(5)]; h=deck(.80,.985,4.35,6); A=h(.80); k.tex('hull'); k.poly([(A[0],-A[1],3.55),(A[0],A[1],3.55),(A[0],A[1],4.35),(A[0],-A[1],4.35)],toward=(-99,0,4))
    for s in (-1,1):
        T_=[P(i/24,1,s) for i in range(25)]; k.tex('hulld'); [k.beam(a,b,.24,.14) for a,b in zip(T_,T_[1:]) if (Vector(a)-Vector(b)).length>.05]; k.tex('gold'); G=[P(i/24,.93,s*1.012) for i in range(25)]; [k.beam(a,b,.05,.07) for a,b in zip(G,G[1:]) if (Vector(a)-Vector(b)).length>.05]
        k.tex('hulld')
        for u0,u1,rise in ((.0,.27,.75),(.80,.96,.6)):
            q=[P(u0+(u1-u0)*i/6,1,s) for i in range(7)]; [k.box(p[0],p[1]*.98,p[2],.08,.08,rise) for p in q]; [k.beam((a[0],a[1]*.98,a[2]+rise),(b[0],b[1]*.98,b[2]+rise),.12,.09) for a,b in zip(q,q[1:])]
        for u in (.36,.46,.56,.66):
            p=P(u,.66,s); k.tex('hulld'); k.box(p[0],p[1]-s*.02,p[2]-.30,.62,.12,.60); k.set((.01,.01,.01),.9); k.box(p[0],p[1]+s*.035,p[2]-.24,.50,.03,.48); k.tex('dkiron'); k.cyl((p[0],p[1]-s*.2,p[2]),(p[0],p[1]+s*.72,p[2]+.03),.15,.115,seg=12); k.cyl((p[0],p[1]+s*.66,p[2]+.03),(p[0],p[1]+s*.75,p[2]+.032),.145,seg=12); k.tex('hull'); k.beam((p[0]-.29,p[1]+s*.05,p[2]+.36),(p[0]-.29+.58,p[1]+s*.05,p[2]+.36),.06,.05); k.poly([(p[0]-.29,p[1]+s*.05,p[2]+.36),(p[0]+.29,p[1]+s*.05,p[2]+.36),(p[0]+.29,p[1]+s*.52,p[2]+.60),(p[0]-.29,p[1]+s*.52,p[2]+.60)],toward=(p[0],0,99)); k.poly([(p[0]-.29,p[1]+s*.05,p[2]+.355),(p[0]+.29,p[1]+s*.05,p[2]+.355),(p[0]+.29,p[1]+s*.52,p[2]+.595),(p[0]-.29,p[1]+s*.52,p[2]+.595)],toward=(p[0],s*99,-99))
        p=P(.90,.80,s); k.tex('dkiron'); y=p[1]+s*.16; k.cyl((p[0],y,p[2]+.1),(p[0],y,p[2]-1.5),.055,seg=8); k.tube([(p[0]-.55,y,p[2]-1.05),(p[0]-.35,y,p[2]-1.42),(p[0],y,p[2]-1.55),(p[0]+.35,y,p[2]-1.42),(p[0]+.55,y,p[2]-1.05)],.06,8); k.tex('spar'); k.cyl((p[0]-.45,y,p[2]),(p[0]+.45,y,p[2]),.06,seg=8)
    k.tex('hulld'); k.beam((-L/2+.35,0,-.12),(L*.24,0,-.12),.26,.42); k.prism([(-L/2+.30,-.10),(-L/2+4.6,-.10),(-L/2+4.6,.10),(-L/2+.30,1.25)],-.09,.09); [k.beam((L*.24+(i/6)*3.0,0,-.12+2.6*(i/6)**2.0),(L*.24+((i+1)/6)*3.0,0,-.12+2.6*((i+1)/6)**2.0),.24,.40) for i in range(6)]; k.box(-L/2+.1,0,.5,.9,.16,3.0)
    # masts, yards, sails filled by a wind from behind
    sh=[]
    def sail(x,z0,z1,w0,w1,bel,name):
        def f(sg):
            def g(u,v): w=w0+(w1-w0)*v; y=(u-.5)*w; b=bel*math.sin(math.pi*min(1,max(0,v*.92+.04)))**.8*(1-(2*u-1)**2*.55); foot=.45*(1-(2*u-1)**2)*(1-v)**3; return Vector((x+.16+b+sg*.035,y*(1-.05*math.sin(math.pi*v)),z0+(z1-z0)*v+foot))
            return g
        for sg in (-1,1):
            o=grid(name+str(sg),f(sg),12,8,'sail'); bm=bmesh.new(); bm.from_mesh(o.data); bmesh.ops.recalc_face_normals(bm,faces=bm.faces); bm.faces.ensure_lookup_table(); fl=bm.faces[50].normal.x*sg<0; (bmesh.ops.reverse_faces(bm,faces=bm.faces) if fl else None); bm.to_mesh(o.data); bm.free(); sh.append(o)
    TOP=[]
    for i,(x,H,sc) in enumerate(((-5.2,13.2,.80),(.2,16.6,1.0),(5.0,14.4,.90))):
        base_=5.0 if i==0 else 3.5 if i==1 else 4.3; k.tex('mast'); k.cyl((x,0,base_),(x,0,H*.62),.24*sc+.03,.19*sc,seg=12); k.cyl((x,0,H*.60),(x,0,H),.14*sc,.07,seg=10); k.tex('spar'); k.cyl((x,0,H*.60),(x,0,H*.60+.10),.8*sc,.8*sc,seg=6) if False else None
        zs=[H*.575,H*.90]; lo_=base_+1.3; W=[8.6*sc,6.3*sc]
        for j,z in enumerate(zs): k.tex('spar'); y=W[j]/2; k.cyl((x+.18,-y,z),(x+.18,0,z),.06,.13,seg=8); k.cyl((x+.18,0,z),(x+.18,y,z),.13,.06,seg=8)
        sail(x,lo_+.9,zs[0]-.10,W[0]*.96,W[0]*.90,1.15*sc,'low%d'%i); sail(x,zs[0]+.45,zs[1]-.08,W[0]*.86,W[1]*.90,1.0*sc,'top%d'%i)
        zc=H*.615; k.tex('hulld'); k.lathe([(0,0),(.55,0),(.72,.55),(.66,.55),(.50,.08),(0,.08)],x-.05,0,zc,8,smooth=False); TOP.append((x,H))
        k.tex('rope'); b=P(min(.95,max(.03,(x+L/2)/(L*.90))),1)
        for s in (-1,1): [k.cyl((x-.75+d*.5,s*(b[1]+.05),b[2]+.05),(x,s*.25,zc),.028,seg=4,caps=False) for d in range(4)]; [k.cyl(tuple(Vector((x-.75,s*(b[1]+.05),b[2]+.05)).lerp(Vector((x,s*.25,zc)),t)),tuple(Vector((x+.75,s*(b[1]+.05),b[2]+.05)).lerp(Vector((x,s*.25,zc)),t)),.016,seg=3,caps=False) for t in [q/9 for q in range(1,9)]]
    k.tex('mast'); bow=P(1,1); k.cyl((bow[0]-2.4,0,bow[2]-.5),(bow[0]+3.6,0,bow[2]+1.9),.20,.08,seg=10); tip=(bow[0]+3.5,0,bow[2]+1.86); k.tex('rope'); [k.cyl(a,b,.025,seg=4,caps=False) for a,b in ((tip,(5.0,0,13.6)),((bow[0]+1.7,0,bow[2]+1.1),(5.0,0,8.6)),((5.0,0,14.2),(.2,0,16.0)),((.2,0,16.2),(-5.2,0,13.0)),((-5.2,0,12.8),(-L/2-1.0,0,6.3)))]
    jib=[(bow[0]+3.1,0,bow[2]+1.9),(5.5,0,12.4),(5.9,.0,6.1)]
    for sg in (-1,1): o=grid('jib%d'%sg,lambda u,v,sg=sg:(lambda a,b,c:Vector(a).lerp(Vector(b),v).lerp(Vector(c),u*(1-v*0))+Vector((0,.55*math.sin(math.pi*u)*math.sin(math.pi*v)+sg*.03,0)))(jib[0],jib[1],Vector(jib[2]).lerp(Vector(jib[1]),v)),8,8,'sail'); bm=bmesh.new(); bm.from_mesh(o.data); bmesh.ops.remove_doubles(bm,verts=bm.verts,dist=1e-4); bmesh.ops.recalc_face_normals(bm,faces=bm.faces); bm.faces.ensure_lookup_table(); (bmesh.ops.reverse_faces(bm,faces=bm.faces) if bm.faces[20].normal.y*sg<0 else None); bm.to_mesh(o.data); bm.free(); sh.append(o)
    for (x,H) in TOP:
        k.tex('gold'); k.lathe([(0,-.09),(.09,0),(0,.09)],x,0,H+.05,8); w=1.9 if H>16 else 1.3
        for sg in (-1,1): o=grid('fl',lambda u,v,sg=sg:Vector((x+.05+u*w,.16*math.sin(u*7+x)*u**.7+sg*.02,H-.95*(w/1.9)+.85*(w/1.9)*v-.10*u)),10,2,'flag'); o.data.polygons[0].normal; bm=bmesh.new(); bm.from_mesh(o.data); bm.faces.ensure_lookup_table(); bm.normal_update(); (bmesh.ops.reverse_faces(bm,faces=bm.faces) if bm.faces[5].normal.y*sg<0 else None); bm.to_mesh(o.data); bm.free(); sh.append(o)
    # deck things: hatch, wheel, barrels, loot crate
    k.tex('hulld'); k.box(2.6,0,3.55,1.5,1.4,.18); k.set((.02,.02,.02),.9); k.box(2.6,0,3.72,1.3,1.2,.02); k.tex('spar'); [k.box(2.6-.52+i*.26,0,3.735,.06,1.2,.03) for i in range(5)]; k.tex('mast'); [k.lathe([(0,0),(.24,0),(.31,.4),(.24,.8),(0,.8)],x,y,3.55,10) for x,y in ((-2.2,1.6),(-2.8,1.5),(-2.4,-1.7))]; k.tex('spar'); k.box(-6.6,0,5.05,.3,.5,.8); 
    with k.at(-6.4,0,6.0): k.tex('hulld'); k.lathe([(.48,-.04),(.55,-.04),(.55,.04),(.48,.04),(.48,-.04)],0,0,0,16,'x'); [k.beam((0,math.cos(a)*-.66,math.sin(a)*-.66),(0,math.cos(a)*.66,math.sin(a)*.66),.05,.05) for a in [i*math.pi/4 for i in range(4)]]
    k.tex('spar'); [k.beam((x,-1.7,-1.0),(x,1.7,-1.0),.35,.5) or [k.beam((x,s*1.5,-1.0),(x,s*1.9,1.15),.32,.24) for s in (-1,1)] for x in (-5.0,3.4)]; [k.box(x,0,-.85,.35,.5,.7) for x in (-5.0,3.4)]
    o=[k.build(),*sh]; display(id,o,'Pirate Ship',n,ground='wood',tris_max=14000,view=(-.55,-1.6,.55),size=2048,shelf=768)
def frond_pic():
    f=TMP+'/frond.png'; _py("""
import sys,math,random; from PIL import Image,ImageDraw
f=sys.argv[1]; W,H=512,2048; im=Image.new('RGBA',(W,H),(40,74,22,0)); d=ImageDraw.Draw(im); r=random.Random(4)
for i in range(74):
    t=i/74; y=H-60-t*(H-190); L=(W*.47)*math.sin(math.pi*min(1,.16+t*.86))**.75*r.uniform(.9,1.04)
    for s in (-1,1):
        x=W/2; ex=x+s*L; ey=y-L*(.42+.5*t)+r.uniform(-14,14); w=17*(1-.35*t); g=r.uniform(.75,1.2); c=(int((58+40*t)*g),int((104+34*t)*g),int(30*g),255); mx,my=(x+ex)/2,(y+ey)/2-10; d.polygon([(x,y+w*.7),(mx,my+w*.75),(ex,ey),(mx,my-w*.75),(x,y-w*.7)],fill=c); d.line([(x,y),(mx,my),(ex,ey)],fill=(int(c[0]*1.25),int(c[1]*1.2),40,255),width=3)
d.line([(W/2,H),(W/2,90)],fill=(150,132,62,255),width=15); im.save(f)
""",f); return f
def palm(id):
    pic('frond',frond_pic(),.75,alpha=True); n=N(M_('trunk')); z=n.t.nodes.new('ShaderNodeSeparateXYZ'); n.t.links.new(n.pos(),z.inputs[0]); w=n.math('ADD',z.outputs[2],n.math('MULTIPLY',n.noise(n.pos(),3,3),.05)); f=n.math('FRACT',n.math('DIVIDE',w,.115)); c=n.mix((.40,.30,.18),n.ramp(f,(0,.35),(.14,.85),(.8,1.08),(1,.55)),1,'MULTIPLY'); c=n.mix(c,n.ramp(n.noise(n.pos((9,9,1)),6,5,.7),(.3,.72),(.7,1.12)),1,'MULTIPLY'); n.bs('Base Color',c); n.bs('Roughness',.95); plain('nut',(.16,.08,.035),.75,0,.4,20); stone('sandy',(.66,.54,.36),.95)
    H=4.7; C=lambda t:Vector((.75*t**1.8,.12*math.sin(t*3),H*t)); k=K('p'); k.tex('trunk'); m=22; seg=14
    for i in range(m):
        a,b=C(i/m),C((i+1)/m); ra=.21-.10*(i/m)+(.10*(1-i/2.5) if i<2.5 else 0); rb=.21-.10*((i+1)/m)+(.10*(1-(i+1)/2.5) if i<1.5 else 0)
        for j in range(seg): q=lambda c,r,s:(c.x+math.cos(s/seg*math.tau)*r,c.y+math.sin(s/seg*math.tau)*r,c.z); k.poly([q(a,ra*1.05,j),q(a,ra*1.05,j+1),q(b,rb,j+1),q(b,rb,j)],away=(a+b)/2,smooth=True)
    T_=C(1); k.tex('nut'); [k.lathe([(.105*math.sin(i/7*math.pi),-.12*math.cos(i/7*math.pi)) for i in range(8)],T_.x+math.cos(a)*.17,T_.y+math.sin(a)*.17,T_.z-.13-.05*(j%2),12) for j,a in enumerate((.4,1.9,3.1,4.6,5.5))]; k.tex('trunk'); k.lathe([(.11,-.05),(.16,.06),(.10,.22),(0,.26)],T_.x,T_.y,T_.z,12); o=[k.build()]; r=random.Random(6); V=[];F_=[];U=[]
    for i in range(15):
        ring_=i%3; az=i*2.39996; L=r.uniform(2.1,2.5)*(1,.95,.8)[ring_]; up=(.35,.75,1.2)[ring_]+r.uniform(-.1,.1); drop_=(1.75,1.55,1.25)[ring_]; d=Vector((math.cos(az),math.sin(az),0)); sd=Vector((-d.y,d.x,0)); p=T_+Vector((0,0,.08))+d*.06; a=up; S_=9; pts=[]
        for j in range(S_+1): pts.append((p.copy(),a)); st=L/S_; p=p+(d*math.cos(a)+Vector((0,0,math.sin(a))))*st; a-=drop_/S_*(1+.4*j/S_)
        for sg in (-1,1):
            b0=len(V)
            for j,(q,a) in enumerate(pts): nn=Vector((0,0,1))*math.cos(a)-d*math.sin(a); w_=.44; e=q+(sd*sg*math.cos(.5)-nn*math.sin(.5))*w_; V+=[q,e]; U+=[(.5,j/S_),(.5+.5*sg,j/S_)]
            for j in range(S_): i0=b0+j*2; F_.append((i0,i0+1,i0+3,i0+2))
    def sheet_(flip):
        me=bpy.data.meshes.new('fr'); me.from_pydata([v+(Vector((0,0,-.004)) if flip else Vector((0,0,0))) for v in V],[],[f[::-1] if flip else f for f in F_]); u=me.uv_layers.new(name='uv'); [setattr(u.data[li],'uv',U[me.loops[li].vertex_index]) for li in range(len(me.loops))]; me.materials.append(M_('frond')); [setattr(p,'use_smooth',True) for p in me.polygons]; q=bpy.data.objects.new('fr%d'%flip,me); bpy.context.scene.collection.objects.link(q); return q
    a=sheet_(False); a.data.update(); b=sheet_(True); finish(id,[*o,a,b],size=2048,shelf=512,alpha=True,shared='frond',ao=.35,view=(-.8,-1.6,.1))
def dock(id):
    [wood('dw_'+a,(.21,.135,.08),.4,a,.85,1,.45) for a in 'xyz']; plain('rope',(.50,.39,.24),.95,0,.3,120); plain('dkiron',(.045,.046,.050),.48,.25,.35,30); light('lit',(1,.72,.32),1.1); metal('brs',(.62,.42,.16),.4,.5); k=K('d'); L,W,H=4.2,2.0,.95; r=random.Random(5); k.tex('dw_x'); [k.box(r.uniform(-.03,.03),-W/2+.14+i*.246,H,L+r.uniform(-.06,.10),.228,.055,b=.007) for i in range(8)]; k.tex('dw_y'); [k.box(x,0,H-.17,.14,W-.1,.17,b=.01) for x in (-1.8,0,1.8)]
    k.tex('dw_z'); P=[(x,s*(W/2+.02),r.uniform(1.42,1.62)) for x in (-1.8,0,1.8) for s in (-1,1)]; [k.cyl((x,y,0),(x+.01,y,h),.115,.10,seg=12) for x,y,h in P]; k.tex('rope'); [k.lathe([(.108,-.05),(.135,-.035),(.112,-.018),(.135,0),(.112,.018),(.135,.035),(.108,.05)],x,y,1.25,14) for x,y,h in P]
    for s in (-1,1):
        for a,b in ((-1.8,0),(0,1.8)): k.tex('rope'); k.tube([(a+(b-a)*t,s*(W/2+.02),1.25-.26*math.sin(math.pi*t)) for t in [i/8 for i in range(9)]],.02,6)
    k.tex('dw_x'); [k.beam((a,s*(W/2-.06),.20),(b,s*(W/2-.06),.80),.10,.05,(0,1,0)) for s in (-1,1) for a,b in ((-1.75,-.1),(1.75,.1))]; k.tex('dkiron'); x,y,h=P[0]; k.tube([(x,y,h-.05),(x,y,h+.30),(x-.0,y-.22,h+.38),(x,y-.32,h+.30)],.014,8); k.tex('brs'); k.lathe([(0,.24),(.03,.22),(.085,.17),(.075,.16)],x,y-.32,h+.02,12); k.lathe([(.075,-.02),(.085,-.04),(0,-.05)],x,y-.32,h+.04,12); k.tex('lit'); k.lathe([(.062,-.02),(.072,.07),(.062,.18)],x,y-.32,h+.02,12); k.tex('dkiron'); [k.cyl((x+math.cos(a)*.074,y-.32+math.sin(a)*.074,h),(x+math.cos(a)*.074,y-.32+math.sin(a)*.074,h+.19),.005,seg=5) for a in [i*math.pi/3 for i in range(6)]]
    k.tex('rope'); [k.lathe([(.17-.0+.022*math.cos(b),.026*math.sin(b)) for b in [i/6*math.tau for i in range(7)]],.95,.45,H+.085+j*.045,20) for j in range(3)]; k.tex('dkiron'); [k.box(1.35+s*0,-.55,H+.05,.10,.30,.03) or k.cyl((1.35,-.72,H+.14),(1.35,-.38,H+.14),.022,seg=8) for s in (0,)]; k.box(1.35,-.55,H+.07,.05,.14,.08); finish(id,[k.build()],size=1024,shelf=512,ao_dist=.5)
def chest(id):
    [wood('cw_'+a,(.36,.20,.09),.45,a,.6,1,.35) for a in 'xyz']; plain('dkiron',(.045,.046,.050),.48,.25,.35,30); metal('gold',(.92,.62,.16),.25,.25); plain('dkiron',(.045,.046,.050),.48,.25,.35,30); n=N(M_('coins')); v=n.t.nodes.new('ShaderNodeTexVoronoi'); v.inputs['Scale'].default_value=24; n.t.links.new(n.pos(),v.inputs[0]); n.bs('Base Color',n.mix(n.ramp(v.outputs['Distance'],(0,(1.0,.70,.20)),(.42,(.85,.55,.13)),(.60,(.30,.15,.03))),n.ramp(n.noise(n.pos(),40,2),(.3,.75),(.7,1.1)),1,'MULTIPLY')); n.bs('Metallic',.9); n.bs('Roughness',.3); k=K('c'); W,D,H=.92,.62,.50; t=.03; r=random.Random(2); k.tex('cw_x')
    for i in range(4): [k.box(0,s*(D/2-t/2),.02+i*.12,W-.02,t,.116,b=.004) for s in (-1,1)]; k.tex('cw_y'); [k.box(s*(W/2-t/2),0,.02+i*.12,t,D-.06,.116,b=.004) for s in (-1,1)]; k.tex('cw_x')
    k.box(0,0,0,W,D,.03,b=.006); k.tex('dkiron'); 
    for x in (-.29,.29): [k.box(x,s*(D/2+.005),0,.07,.014,H+.005,b=.003) for s in (-1,1)]; [k.cyl((x,-D/2-.012,z),(x,-D/2-.020,z),.011,seg=8) for z in (.06,.25,.44)]
    [k.box(sx*(W/2-.02),sy*(D/2-.02),z,.075,.075,.06,b=.006) for sx in (-1,1) for sy in (-1,1) for z in (0,H-.06)]
    with k.at(0,D/2,H,rx=-62):   # the lid, open
        P_=lambda a:(-D/2-math.cos(a)*(D/2),math.sin(a)*(D/2)*.75); m=8
        for i in range(m):
            a,b=math.pi*i/m,math.pi*(i+1)/m; p,q=P_(a),P_(b); k.tex('cw_x'); k.poly([(-W/2,p[0],p[1]),(W/2,p[0],p[1]),(W/2,q[0],q[1]),(-W/2,q[0],q[1])],away=(0,-D/2,0)); k.poly([(-W/2+.02,-D/2+(p[0]+D/2)*.9,p[1]*.9),(W/2-.02,-D/2+(p[0]+D/2)*.9,p[1]*.9),(W/2-.02,-D/2+(q[0]+D/2)*.9,q[1]*.9),(-W/2+.02,-D/2+(q[0]+D/2)*.9,q[1]*.9)],toward=(0,-D/2,0))
            k.tex('dkiron'); [k.poly([(x-.035,-D/2+(p[0]+D/2)*1.02,p[1]*1.03),(x+.035,-D/2+(p[0]+D/2)*1.02,p[1]*1.03),(x+.035,-D/2+(q[0]+D/2)*1.02,q[1]*1.03),(x-.035,-D/2+(q[0]+D/2)*1.02,q[1]*1.03)],away=(x,-D/2,0)) for x in (-.29,.29)]
            for s in (-1,1): k.tex('cw_y'); k.poly([(s*W/2,p[0],p[1]),(s*W/2,q[0],q[1]),(s*W/2,-D/2,0)],toward=(s*9,-D/2,.1)); k.poly([(s*(W/2-.02),p[0],p[1]),(s*(W/2-.02),q[0],q[1]),(s*(W/2-.02),-D/2,0)],toward=(0,-D/2,.1))
        k.tex('dkiron'); k.box(0,-D-.01,-.10,.13,.02,.16,b=.004)
    hz=lambda x,y:H-.135+.13*math.exp(-(x*x/.07+y*y/.03))+.014*nz(x*14,y*14)
    for i in range(210):   # coins heaped up
        x,y=r.gauss(0,.20),r.gauss(0,.12); 
        if abs(x)>W/2-.08 or abs(y)>D/2-.08: continue
        z=hz(x,y)+r.random()*.010; k.tex('gold')
        with k.at(x,y,z,rx=r.uniform(-32,32),ry=r.uniform(-32,32)): k.cyl((0,0,0),(0,0,.006),.026,seg=9)
    for i,(x,y,c) in enumerate(((-.12,-.08,(.55,.02,.03)),(.16,-.10,(.02,.32,.14)),(.05,.04,(.05,.10,.50)))): k.set(c,.12); k.lathe([(0,-.03),(.032,.005),(.022,.02),(0,.02)],x,y,hz(x,y)+.032,8,smooth=False)
    k.set((.86,.82,.74),.25); [k.lathe([(.011*math.sin(j/4*math.pi),-.011*math.cos(j/4*math.pi)) for j in range(5)],-.30+i*.016,-.24-.0*i+.05*math.sin(i*.5),H-.055+.02*math.sin(i*.35),6) for i in range(20)]; bed=grid('bed',lambda u,v:Vector(((u-.5)*(W-.06),(v-.5)*(D-.06),hz((u-.5)*(W-.06),(v-.5)*(D-.06)))),18,12,'coins'); finish(id,[k.build(),bed],size=1024,shelf=512,ao_dist=.2,view=(-.55,-1.4,.95))
def visitor(id):
    o=load('C:/Users/lilli/Projects/heartbeat-observatory/engine/hub/assets/heartbeat-town-realism-v1.glb'); print('NAMES',[q.name for q in o][:60]); keep=[]
    for q in o:
        p=q; ok=False
        while p: ok|=p.name.startswith('Avatar'); p=p.parent
        if ok: keep.append(q)
    for q in o:
        if q not in keep: bpy.data.objects.remove(q,do_unlink=True)
    o=turn(keep,180); lo,hi=ext(o); print('AV',lo,hi,[(q.name,tris(q)) for q in o]); display(id,o,'Town Square Visitor',4,ground='stone',H=.04,m=.075,tris_max=None,size=1024,shelf=448,view=(-.45,-1.6,.35))
def wship(cut):
    def g(id):
        o=load(RAW+('ship-cut' if cut else 'ship-out')+'.glb'); o=flatten(o); j=join(o,'s'); t=tris(j); print('WSHIP',id,t,ext([j])); 
        import bmesh; bm=bmesh.new(); bm.from_mesh(j.data); bmesh.ops.remove_doubles(bm,verts=bm.verts[:],dist=.0005); seen=set(); kill=[]   # the game's drawn panel lines are thin straight strips that hang off the curved hull: out
        for v in bm.verts:
            if v in seen: continue
            st=[v]; seen.add(v); isl=[]
            while st:
                u=st.pop(); isl.append(u)
                for e in u.link_edges:
                    w=e.other_vert(u)
                    if w not in seen: seen.add(w); st.append(w)
            d=sorted(max(u.co[i] for u in isl)-min(u.co[i] for u in isl) for i in range(3)); c=sum((u.co for u in isl),Vector())/len(isl)
            if d[2]>1.2 and d[1]<.03 and d[0]<.015: print('STRIP',[round(x,3) for x in d],[round(x,2) for x in c]); kill+=isl
        bmesh.ops.delete(bm,geom=kill,context='VERTS'); bm.to_mesh(j.data); bm.free()
        from s_2 import shell
        shell(j); print('SHELL',tris(j))
        if cut and tris(j)>8200: act(j); d=j.modifiers.new('d','DECIMATE'); d.ratio=8200/tris(j); bpy.ops.object.modifier_apply(modifier='d'); print('THIN',tris(j))   # thin only the ship: thinning the base with it bakes dark
        lo,hi=ext([j]); k=K('mount'); k.set((.05,.06,.065),.5,.3); X,Y=(lo[0]+hi[0])/2-1.08,(lo[1]+hi[1])/2-10.6; k.cyl((X,Y,lo[2]+2.05),(X,Y,lo[2]+3.5),.26,.34,seg=16)   # the chin gun hung in the air; this is the post it turns on
        display(id,[j,k.build()],'Walk-In Ship'+(', Opened Up' if cut else ''),20,ground='stone',tris_max=10500,size=2048,shelf=576 if cut else 640,view=(-1.0,-1.3,.8))
    return g
def ctable(id):
    from s_4 import mats; mats(); k=K('t'); k.tex('wal_x'); k.box(0,0,.36,1.15,.60,.035,b=.01); k.box(0,0,.13,1.0,.46,.02,b=.005); k.tex('wal_z'); [k.beam((sx*.50,sy*.23,0),(sx*.52,sy*.245,.365),.045,.045) for sx in (-1,1) for sy in (-1,1)]; k.tex('wal_x'); [k.box(0,s*.245,.30,1.02,.02,.06) for s in (-1,1)]; r=random.Random(3)
    for i,(w,d,h) in enumerate(((.28,.21,.022),(.25,.19,.026))): k.set(BK[i*4+1],.5); k.box(-.28+i*.012,.04,.396+[0,.022][i],w,d,h,b=.002)
    k.set((.18,.30,.32),.25); k.lathe([(0,0),(.05,0),(.13,.05),(.15,.075),(.142,.075),(.12,.05),(0,.012)],.22,.02,.396,24); 
    for i in range(5): a=i*1.257; k.set([(.62,.10,.04),(.70,.42,.06),(.30,.40,.08)][i%3],.4); k.lathe([(.038*math.sin(j/7*math.pi),-.036*math.cos(j/7*math.pi)) for j in range(8)],.22+.06*math.cos(a),.02+.06*math.sin(a),.396+.075,12)
    for i in range(3): k.set((.72,.69,.62),.7); k.box(-.18+i*.03,0,.152+i*.008,.30,.22,.007)
    finish(id,[k.build()],size=512,shelf=384)
def media(id):
    from s_4 import mats,front,knob; mats(); k=K('m'); W,D,H=1.6,.42,.52; k.tex('wal_x'); k.box(0,0,H-.03,W,D,.03,b=.006); k.box(0,0,.12,W-.04,D-.02,.02); k.box(0,.02,.32,.52,D-.06,.018); k.tex('wal_z'); [k.box(s*(W/2-.015),0,.12,.03,D,H-.15,b=.003) for s in (-1,1)]; [k.box(s*.27,0,.13,.02,D-.02,H-.16) for s in (-1,1)]; k.box(0,D/2-.01,.12,W-.05,.01,H-.15); [k.beam((sx*(W/2-.14),sy*.14,.12),(sx*(W/2-.10),sy*.17,0),.035,.035) for sx in (-1,1) for sy in (-1,1)]
    for s in (-1,1): front(k,s*.525,-D/2+.004,.15,.47,.33); knob(k,s*.33,-D/2-.002,.33)
    k.tex('blk'); k.box(0,-.02,.342,.40,.26,.06,b=.006); k.box(-.08,-.03,.145,.24,.22,.05,b=.006); k.tex('steel'); k.lathe([(.016,0),(.016,-.012),(0,-.013)],.13,-.15,.372,12,'y'); 
    k.tex('blk'); k.box(0,.05,H,.42,.22,.018,b=.004); k.box(0,.09,H+.018,.10,.03,.07); k.box(0,.06,H+.075,1.22,.045,.70,b=.008); k.tex('dglass'); k.box(0,.034,H+.092,1.18,.006,.665); f=words('tv','',640,360,(18,40,66),extra="""
for y in range(h): t=y/h; d.line([(0,y),(w,y)],fill=(int(250-150*(1-t)),int(170-70*(1-t)),int(110+40*(1-t))))
d.ellipse((400,120,470,190),fill=(255,236,180)); d.polygon([(0,250),(120,150),(230,240),(330,170),(470,260),(640,190),(640,360),(0,360)],fill=(60,74,90)); d.polygon([(0,300),(200,250),(420,300),(640,260),(640,360),(0,360)],fill=(34,58,44))
for x in (80,150,260,520,570): d.polygon([(x-16,320),(x,250),(x+16,320)],fill=(20,38,30))"""); p=plane('scr',pic('scr',f,.25,em=.75),0,.0305,H+.42,1.15,.64); r=random.Random(5); books(k,-.74,-.52,-.06,H,.24,r); k.set((.70,.32,.12),.5); k.lathe([(0,0),(.045,0),(.065,.06),(.03,.15),(.036,.18),(.028,.18),(.02,.15),(0,.12)],.70,0,H,18); finish(id,[k.build(),p],size=1024,shelf=512)
def shopc(id):
    from s_4 import mats,front; mats(); k=K('sc'); W,D,H=2.4,.65,1.05; k.tex('oak_x'); k.box(0,.02,.06,W-.02,D-.04,H-.07); k.set((.03,.03,.03),.8); k.box(0,.05,0,W-.10,D-.12,.06)
    for i in range(3): front(k,-W/2+.40+i*.80,-D/2+.006,.12,.74,.86,m='oak_x',rail=.08)
    k.tex('oak_x'); k.box(0,-D/2+.006,.065,W,.03,.05,b=.004); k.box(0,-D/2-.006,H-.055,W+.01,.045,.055,b=.012); k.tex('counter'); k.box(0,0,H,W+.06,.72,.045,b=.012); T=H+.045
    k.tex('blk'); k.box(.72,.05,T,.40,.40,.10,b=.01); k.tex('steel'); k.box(.72,-.155,T+.015,.34,.012,.06,b=.003); k.tex('blk'); 
    with k.at(.72,.10,T+.10,rx=0): k.box(0,.05,0,.10,.10,.10,b=.01)
    with k.at(.72,.10,T+.19,rx=-18): k.box(0,0,0,.36,.03,.25,b=.008)
    with k.at(.72,.10,T+.19,rx=-18): k.tex('dglass'); k.box(0,-.016,.015,.33,.004,.22)
    k.tex('oak_x'); k.box(-.10,-.05,T,.34,.24,.05,b=.006); r=random.Random(4)
    for i in range(12): k.set([(.62,.08,.05),(.85,.55,.10),(.12,.32,.45),(.30,.45,.12)][i%4],.35); k.lathe([(.022*math.sin(j/6*math.pi),-.018*math.cos(j/6*math.pi)) for j in range(7)],-.23+(i%4)*.085+r.uniform(-.01,.01),-.13+(i//4)*.08,T+.062,8)
    k.set((.60,.45,.28),.9); [k.box(-.72+i*.004,.06+i*.012,T+i*.004,.30,.20,.0035) for i in range(7)]; k.tex('brass'); k.lathe([(0,.0),(.045,0),(.045,.008),(.012,.012)],.24,-.16,T,18); k.lathe([(.042,.014),(.038,.034),(.014,.048),(0,.05)],.24,-.16,T,18); k.lathe([(0,.062),(.006,.058),(.005,.048)],.24,-.16,T,8); finish(id,[k.build()],size=1024,shelf=512,ao_dist=.3)
IT={'pirate-ship-model':ship,'pirate-palm-tree':palm,'pirate-dock':dock,'pirate-loot-chest':chest,'town-square-visitor':visitor,'walk-in-ship-model':wship(False),'walk-in-ship-opened-model':wship(True),'ashgrove-coffee-table':ctable,'ashgrove-media-unit':media,'ashgrove-shop-counter':shopc}
if __name__=='__main__': run(IT); sheet(list(IT),DW+'src/sheet_14.jpg')
