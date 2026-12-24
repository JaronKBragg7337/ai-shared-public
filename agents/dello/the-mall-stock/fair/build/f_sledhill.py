# The Tree's sledding hill: the start gate, the fallen log, the snow ramp, the snowy rocks
from f_mats import *
from shelf import _py
from mathutils import noise as mn
V=Vector
def snow_(name='snow'):
    s=M_(name); n=s.noise(3.2,6); f=s.noise(120,3); c=s.mix(s.ramp(n,.32,.68),(.72,.80,.92),(.95,.965,.99)); c=s.mix(1,c,s.ramp(f,.35,.65,.955,1.03),'MULTIPLY'); return s.put(c,.72,0,bump=s.math('ADD',s.math('MULTIPLY',f,.35),s.noise(26,5)),h=.008)
def uvmat(name,file,tint=(1,1,1),rough=.85,gain=1,h=.012,moss=None):
    """a photographed surface laid on by the shape's own uv"""
    s=M_(name); t=s.n('TexImage'); t.image=bpy.data.images.load(RT+file,check_existing=True); c=s.mix(1,t.outputs[0],[q*gain for q in tint],'MULTIPLY')
    if moss: c=s.mix(s.ramp(s.noise(7,6,rough=.7),.55,.72,0,.55),c,moss)
    return s.put(c,rough,0,bump=t.outputs[0],h=h)
def surf(mat,P,F,UV=None,smooth=True,name='s'):
    me=bpy.data.meshes.new(name); me.from_pydata([tuple(p) for p in P],[],F); u=me.uv_layers.new(name='uv')
    if UV:
        for l in me.loops: u.data[l.index].uv=UV[l.vertex_index]
    me.materials.append(bpy.data.materials[mat]); [setattr(p,'use_smooth',smooth) for p in me.polygons]; o=bpy.data.objects.new(name,me); bpy.context.scene.collection.objects.link(o); return o
def grid(mat,fn,nu,nv,uv=None,flip=False,**k):
    """fn(i/nu, j/nv) -> point, one sheet of squares"""
    P=[fn(i/nu,j/nv) for j in range(nv+1) for i in range(nu+1)]; w=nu+1; F=[(j*w+i,j*w+i+1,(j+1)*w+i+1,(j+1)*w+i) for j in range(nv) for i in range(nu)]
    return surf(mat,P,[f[::-1] for f in F] if flip else F,[uv(i/nu,j/nv) for j in range(nv+1) for i in range(nu+1)] if uv else None,**k)
def mound(mat,cx,cy,rx,ry,h,seed=0,rings=9,seg=44,p=1.6,wob=.16,bump=.10,z0=0):
    """a low drift of snow: soft in the middle, an uneven edge that meets the floor"""
    P=[V((cx,cy,z0+h*(1+bump*mn.noise((seed,3,1)))))]; F=[]
    for j in range(1,rings+1):
        t=j/rings
        for i in range(seg):
            a=i/seg*math.tau; e=1+wob*mn.noise((math.cos(a)*1.5+seed,math.sin(a)*1.5,seed*.3))+wob*.45*mn.noise((math.cos(a)*4+seed,math.sin(a)*4,9)); x=cx+rx*e*t*math.cos(a); y=cy+ry*e*t*math.sin(a)
            z=h*(1-t**p)**1.15*(1+bump*2*mn.noise((x*2.3+seed,y*2.3,.5))) if j<rings else 0; P.append(V((x,y,z0+max(0,z))))
    F=[(0,1+i,1+(i+1)%seg) for i in range(seg)]
    for j in range(rings-1):
        for i in range(seg): a=1+j*seg+i; b=1+j*seg+(i+1)%seg; F.append((a,a+seg,b+seg,b))
    return surf(mat,P,F)
def lump(mat,c,r,seed=0,seg=30,rings=16,amp=.10,flat=-.15):
    """a soft lump of lying snow with a flat underside"""
    o=ball(mat,(0,0,0),(1,1,1),seg,rings)
    for v in o.data.vertices:
        q=v.co*1.0; k=1+amp*2*mn.noise(q*1.6+V((seed,seed*.7,0)))+amp*mn.noise(q*3.7+V((0,seed,1))); v.co=V((q.x*k*r[0]+c[0],q.y*k*r[1]+c[1],(max(q.z,flat))*k*r[2]+c[2]))
    return o
def flat_(O_):
    """nothing goes under the floor: what would, is flattened onto it, and faces that then lie flat are dropped"""
    for q in O_:
        bm=bmesh.new(); bm.from_mesh(q.data)
        for v in bm.verts:
            if v.co.z<0: v.co.z=0
        bmesh.ops.delete(bm,geom=[f for f in bm.faces if all(v.co.z<1e-6 for v in f.verts)],context='FACES'); bm.to_mesh(q.data); bm.free()
    return O_
# ---------------------------------------------------------------- the start gate
def gate(id):
    snow_(); wood('post',(1.05,.80,.56),1.7,.72,(0,90,0),tex='roughwood',gain=1.35,bump=.006); wood('beam',(1.05,.80,.56),1.7,.72,(0,0,0),tex='roughwood',gain=1.35,bump=.006); wood('dark',(.62,.45,.31),2,.75,(0,0,0),tex='roughwood',gain=1.1); wood('board',(1.0,.72,.45),1.6,.6,(0,0,0),gain=1.75,wear=.4); cloth('red',(.60,.030,.022),scale=7); cloth('gold',(.80,.47,.05),scale=7); metal('iron',(.16,.16,.17),.5,.3,30); wood('cord',(.80,.66,.46),30,.85,gain=1.5); image('sign',TMP+'/sg_longway.png',.62)
    H=3.7; W=2.5; o=[]                                      # the gate's real size on the hill
    for s in(-1,1):
        o.append(O('post',lambda k:k.lathe([(.185,0),(.18,.4),(.168,1.6),(.150,H-.02),(.140,H)],s*W,0,0,18),smooth=50)); x=s*W
        for v in o[-1].data.vertices: a=math.atan2(v.co.y,v.co.x-x); q=1+.030*math.sin(a*3+s)+.018*mn.noise((a*2,v.co.z*1.3,s)); v.co.x=x+(v.co.x-x)*q; v.co.y*=q
        o.append(lump('snow',(x,0,H-.02),(.265,.265,.20),seed=s+4,amp=.07,flat=-.10)); o.append(mound('snow',x,0,.62,.55,.30,seed=s*3+7,seg=30,rings=7))
        o.append(O('dark',lambda k:k.beam((x-s*.02,0,H-1.10),(x-s*.72,0,H-.42),.085,.085)))
        for z in(H-.47,H-.27): o.append(O('cord',lambda k:[k.lathe([(.158,q-.012),(.172,q),(.158,q+.012)],x,0,0,20) for q in(z-.026,z,z+.026)]))
    bz=H-.37; o.append(O('beam',lambda k:k.box(0,0,bz-.10,2*W+.86,.19,.20,.02),bev=.012))
    # snow lying along the beam, thicker in places, broken by the posts
    def ridge(x0,x1,seed,nu=46,nv=12):
        def f(u,v):
            x=x0+(x1-x0)*u; e=min(1,min(u,1-u)*9)**.5; w=(.120+.018*mn.noise((x*3,seed,0)))*(.55+.45*e); h=(.105+.045*mn.noise((x*2.1,seed,4))+.02*mn.noise((x*7,seed,2)))*e; a=(v*1.24-.12)*math.pi; return (x,-w*math.cos(a),bz+.095+h*max(-.25,math.sin(a)))
        return grid('snow',f,nu,nv,flip=True)
    o+=[ridge(-W+.145,W-.145,2),ridge(-W-.43,-W-.13,5,12),ridge(W+.13,W+.43,8,12)]
    # the carved board on two short irons
    o.append(O('board',lambda k:k.box(0,0,bz-.80,2.42,.055,.515,.012),bev=.008))
    for s in(-1,1): k=K('sg'); k.set(mat='sign'); k.poly([(s*-1.18,-s*.0290,bz-.785),(s*1.18,-s*.0290,bz-.785),(s*1.18,-s*.0290,bz-.300),(s*-1.18,-s*.0290,bz-.300)],uv=[(0,0),(1,0),(1,1),(0,1)],toward=(0,-s*9,bz-.5)); o.append(k.build(smooth=False))
    o.append(O('iron',lambda k:[k.cyl((s*1.0,0,bz-.30),(s*1.0,0,bz-.09),.011,seg=8) for s in(-1,1)])); o.append(O('iron',lambda k:[k.box(s*1.0,0,bz-.30,.07,.075,.035,.004) for s in(-1,1)],bev=.004)); o+=[lump('snow',(q,0,bz-.285),(w,.045,.052),seed=q*9,seg=22,rings=10) for q,w in((-.45,.30),(.12,.20),(.55,.22))]
    # pennants on a sagging cord, either side of the board
    for s in(-1,1):
        P=[(s*(1.27+(W-.16-1.27)*t),-.012,bz-.13-.05*math.sin(math.pi*t)) for t in[i/6 for i in range(7)]]; o.append(tube('cord',P,.008,6,2))
        for i in range(4):
            t=(i+.5)/4; x=s*(1.27+(W-.16-1.27)*t); z=bz-.135-.05*math.sin(math.pi*t); m='red' if i%2==0 else 'gold'; c=.05*(1 if i%2 else -1)
            fn=lambda u,v:(x+(u-.5)*.265*(1-v*.985),-.012+c*math.sin(v*2.2)*(.6+u*.5)+.012*math.sin(u*6+i),z-.40*v); q=grid(m,fn,6,8); d=q.modifiers.new('s','SOLIDIFY'); d.thickness=.005; act(q); bpy.ops.object.modifier_apply(modifier='s'); o.append(q)
    finish(id,o,size=1024,shelf=512,q=80,view=(-.55,-1.6,.30),ao_dist=.18,ao=.55,cs=8,boost={'sign':1.9,'snow':.8,'post':.9})
def sign_pic():
    _py("""
import sys; from PIL import Image,ImageDraw,ImageFont,ImageFilter; import random,math
W,H=1024,224; im=Image.new('RGB',(W,H)); d=ImageDraw.Draw(im); R=random.Random(4)
for y in range(H): t=y/H; d.line([(0,y),(W,y)],fill=(int(178-42*t),int(124-34*t),int(74-24*t)))
o=Image.new('RGBA',(W,H),(0,0,0,0)); g=ImageDraw.Draw(o)
for i in range(120):
    y=R.uniform(0,H); a=R.uniform(1,5); p=R.uniform(0,6); g.line([(x,y+a*math.sin(x/170+p)) for x in range(0,W+20,20)],fill=(58,32,12,R.randint(16,58)),width=R.choice([1,2,2,3]))
im.paste(o,(0,0),o); d=ImageDraw.Draw(im); d.rounded_rectangle([12,12,W-13,H-13],20,outline=(62,35,14),width=7); f=ImageFont.truetype('C:/Windows/Fonts/georgiab.ttf',124)
d.text((W/2+3,H/2-1),'The long way',font=f,fill=(226,190,140),anchor='mm'); d.text((W/2,H/2-5),'The long way',font=f,fill=(48,26,10),anchor='mm'); im.save(sys.argv[1])
""",TMP+'/sg_longway.png')
# ---------------------------------------------------------------- the fallen log
def log(id):
    snow_(); uvmat('bark','bark.webp',(1.05,.90,.74),.92,1.25,.02,moss=(.13,.15,.07)); uvmat('ends','logend.webp',(1.12,.95,.74),.8,1.15,.006); wood('stub',(.95,.72,.50),2,.8,tex='roughwood',gain=1.4)
    L=4.3; r0,r1=.42,.335; R=random.Random(6); cz=lambda t:.40+.10*t; ax=lambda t:V((-L/2+L*t,.05*math.sin(t*3),cz(t))); rad=lambda t,a:(r0+(r1-r0)*t)*(1+.030*math.sin(a*2+1)+.020*math.sin(a*3+t*7)+.045*mn.noise((math.cos(a)*1.6,math.sin(a)*1.6,t*6)))+.012*mn.noise((math.cos(a)*7,math.sin(a)*7,t*11))
    P=lambda t,a,k=1:ax(t)+V((0,math.cos(a)*rad(t,a)*k,math.sin(a)*rad(t,a)*k)); o=[grid('bark',lambda u,v:P(u,v*math.tau),44,40,uv=lambda u,v:(v*2,u*L/1.1),flip=True)]
    for e,t in((-1,0),(1,1)):       # cut faces, a little dished
        n=40; Q=[ax(t)+V((e*-.004,0,0))]+[P(t,i/n*math.tau,1) for i in range(n)]; U=[(.5,.5)]+[(.5+.485*math.cos(i/n*math.tau),.5+.485*math.sin(i/n*math.tau)) for i in range(n)]; F=[(0,1+i,1+(i+1)%n)[::e] for i in range(n)]; o.append(surf('ends',Q,F,U,False))
    # what is left of the branches: tapering, bent, snapped off
    for i,(t,a,l,r) in enumerate(((.13,62,.62,.060),(.27,128,.46,.048),(.41,48,.78,.066),(.55,112,.52,.050),(.68,70,.40,.044),(.80,138,.56,.052),(.90,40,.34,.040),(.35,-18,.30,.050),(.63,196,.34,.046))):
        a=math.radians(a); b=P(t,a,.86); d=V((.35+.2*math.sin(i*2),math.cos(a),math.sin(a))).normalized(); e=V((R.uniform(-.12,.12),R.uniform(-.1,.1),R.uniform(.0,.12))); pts=[b,b+d*l*.35,b+d*l*.7+e*.5,b+d*l+e]
        q=tube('bark',pts,[r*1.25,r*.95,r*.78,r*.62],10,3); 
        for lp in q.data.loops: c=q.data.vertices[lp.vertex_index].co; q.data.uv_layers[0].data[lp.index].uv=(math.atan2(c.y-b.y,c.z-b.z)/math.tau,(c-b).length/1.1)
        o.append(q); o.append(tube('stub',[pts[-1]-d*.004,pts[-1]+d*.035,pts[-1]+d*(.07+R.uniform(0,.03))+V((.01,0,.008))],[r*.60,r*.42,r*.08],7,1))
        if a>.6 and a<2.4: up=V((0,0,1))-d*d.z; up=(up.normalized() if up.length>.05 else V((0,1,0)))*r*.62; o.append(tube('snow',[b+d*l*f_+e*g_+up*h_ for f_,g_,h_ in((.30,0,.8),(.46,.1,1.05),(.62,.3,1),(.78,.6,.7))],[r*.25,r*.74,r*.66,r*.18],10,3))
    # snow lying along the top, thick and thin, open where the bark shows
    def lay(t0,t1,seed,th=.13,wd=64,nu=54,nv=16,side=0):
        def f(u,v):
            t=t0+(t1-t0)*u; e=min(1,min(u,1-u)*7)**.55; w=math.radians(wd)*(.72+.32*mn.noise((t*5,seed,0))+.12*mn.noise((t*15,seed,7)))*(.35+.65*e); a=math.pi/2+math.radians(side)+w*(v*2-1); q=1-abs(v*2-1)**2.6; h=(th*(1+.55*mn.noise((t*7,v*1.2,seed)))+.02*mn.noise((t*23,v*4,seed)))*e*q-.018*(1-q); return P(t,a)+V((0,math.cos(a),math.sin(a)*1.15))*h
        return grid('snow',f,nu,nv,flip=True)
    o+=[lay(.015,.36,1),lay(.385,.70,4,.115,58),lay(.725,.985,8,.125,60,42)]
    o+=[mound('snow',.02,-.02,2.62,.90,.31,seed=2,seg=72,rings=12,wob=.18,bump=.16)]
    finish(id,flat_(o),size=1024,shelf=512,q=80,view=(-.75,-1.6,.62),ao_dist=.35,ao=.62,cs=8,boost={'ends':1.25,'snow':.72,'bark':1.1})
# ---------------------------------------------------------------- the ramp
def ramp(id):
    snow_(); s=M_('packed'); n=s.noise(5,6); f=s.noise(90,4); s.put(s.mix(1,s.mix(s.ramp(n,.3,.7),(.60,.72,.88),(.80,.88,.96)),s.ramp(f,.3,.7,.93,1.05),'MULTIPLY'),.42,0,bump=f,h=.006); wood('stake',(1.05,.80,.56),2,.7,(0,90,0),tex='roughwood',gain=1.4); paint('tip',(.90,.36,.03),.45,.3,(.5,.34,.2),tone=.1)
    r=1.05; Lh=r*1.5; Wh=r*1.2; HH=.80
    def h(u,v):                                    # the hill's own formula for the kicker, with the sled tracks pressed in
        q=max(0,1-abs(v)**2.2)*max(0,.5+.5*u)**1.6*(1 if u<.72 else max(0,(1-u)/.28)**.62)*HH
        x=v*Wh; tr=0
        for c in(-.30,.30): d=(x-c-.03*math.sin(u*3))/.050; tr+=math.exp(-d**4)*.034-.016*math.exp(-((abs(d)-1.55)/.45)**2)
        tr*=min(1,(u+1)*2.2)*(1 if u<.70 else max(0,(.78-u)/.08)); lump_=(.030*mn.noise((x*2.2,u*3.2,3))+.012*mn.noise((x*7,u*9,1)))*min(1,q*9)*(1 if u<.72 else 1.5)
        return max(0,q+lump_-tr*min(1,q*14))
    N,MM=78,70
    def fn(a,b):                                   # the square is pressed into a rounded shape, and the snow thins out to nothing at its edge
        a,b=a*2-1,b*2-1; d=max(abs(a),abs(b)); k=d/max(1e-6,(abs(a)**2.7+abs(b)**2.7)**(1/2.7)); g=math.atan2(b,a); k*=1+d**3*(.10*mn.noise((math.cos(g)*1.7,math.sin(g)*1.7,6))+.035*mn.noise((math.cos(g)*5,math.sin(g)*5,2))); u,v=a*k*1.07,b*k*1.10
        return (v*Wh,u*Lh,(h(u,v)*(1-d**9)+.055*(1-d**5)) if d<.9999 else 0)
    P=lambda i,j:fn(i/N,j/MM); V_=[P(i,j) for j in range(MM+1) for i in range(N+1)]; w=N+1; F1=[];F2=[]
    for j in range(MM):
        for i in range(N):
            q=(j*w+i,(j+1)*w+i,(j+1)*w+i+1,j*w+i+1); x=sum(V_[k][0] for k in q)/4; u=sum(V_[k][1] for k in q)/4/Lh
            (F1 if min(abs(x-c-.03*math.sin(u*3)) for c in(-.30,.30))<.050 and u<.74 else F2).append(q)
    o=surf('snow',V_,F2+F1); o.data.materials.append(bpy.data.materials['packed'])
    for k,p in enumerate(o.data.polygons): p.material_index=1 if k>=len(F2) else 0
    act(o); bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT'); bpy.ops.mesh.delete_loose(); bpy.ops.mesh.normals_make_consistent(inside=False); bpy.ops.object.mode_set(mode='OBJECT')
    O_=[o]
    for s_ in(-1,1):                               # the orange-tipped marker stakes that line the run
        x=s_*1.02; y=.62; O_.append(O('stake',lambda k:k.cyl((x,y,0),(x+.02*s_,y,.86),.030,.026,seg=10))); O_.append(O('tip',lambda k:k.cyl((x+.0155*s_,y,.66),(x+.0202*s_,y,.872),.0315,.0285,seg=12),bev=.004)); O_.append(lump('snow',(x+.02*s_,y,.868),(.042,.042,.034),seed=s_,seg=14,rings=8)); O_.append(mound('snow',x,y,.24,.22,.10,seed=s_*2+3,seg=22,rings=5))
    for i,(x,y,r_) in enumerate(((-.62,1.36,.11),(-.30,1.46,.075),(.48,1.42,.13),(.86,1.18,.085),(.12,1.50,.06),(-1.05,.05,.07),(1.12,-.10,.09))): O_.append(lump('snow',(x,y,r_*.42),(r_,r_*.9,r_*.72),seed=i*3+1,seg=16,rings=10,amp=.16,flat=-.6))
    finish(id,flat_(O_),size=1024,shelf=512,q=80,view=(-.9,-1.5,.72),ao_dist=.22,ao=.55,cs=8,boost={'tip':1.6,'stake':1.4})
# ---------------------------------------------------------------- the rocks
def rocks(id):
    snow_(); s=M_('rock'); a=s.noise(2.2,8,rough=.65); b=s.noise(17,6,rough=.7); g=s.noise(150,3); c=s.mix(s.ramp(a,.3,.7),(.115,.115,.125),(.30,.285,.265)); c=s.mix(s.ramp(b,.52,.70,0,.7),c,(.40,.385,.36)); c=s.mix(1,c,s.ramp(g,.3,.7,.72,1.28),'MULTIPLY'); c=s.mix(s.ramp(s.noise(6,6,rough=.75),.60,.70,0,.55),c,(.30,.31,.16)); s.put(c,.88,0,bump=s.math('ADD',b,s.math('MULTIPLY',g,.25)),h=.02)
    o=[]
    def rock(x,y,r,seed,sq=.80,rz=0,cap=1):
        bm=bmesh.new(); bmesh.ops.create_icosphere(bm,subdivisions=4,radius=1); R=random.Random(seed); C=[]
        for i in range(15):                                 # flat broken faces: planes cut off a lump
            d=V((R.gauss(0,1),R.gauss(0,1),R.gauss(.15,.8))).normalized(); C.append((d,R.uniform(.62,.90)))
        for v in bm.verts:
            q=v.co.normalized(); k=min([1.02]+[h/max(1e-3,q.dot(d)) for d,h in C if q.dot(d)>.05]); k*=1+.05*mn.noise(q*2.6+V((seed,0,0)))+.025*mn.noise(q*7+V((0,seed,0))); v.co=q*k*r; v.co.z*=sq
        me=bpy.data.meshes.new('rock'); bm.to_mesh(me); bm.free(); me.uv_layers.new(name='uv'); me.materials.append(bpy.data.materials['rock']); q=bpy.data.objects.new('rock',me); bpy.context.scene.collection.objects.link(q); lift=r*sq*.42; me.transform(T_(x,y,lift)@Rz(rz)); shadeauto(q,28); act(q); bpy.ops.object.modifier_add(type='DECIMATE'); q.modifiers[-1].ratio=.62; bpy.ops.object.modifier_apply(modifier=q.modifiers[-1].name); o.append(q)
        bm=bmesh.new(); bmesh.ops.create_icosphere(bm,subdivisions=5,radius=1)
        for v in bm.verts:
            z=v.co.normalized(); k=min([1.02]+[h/max(1e-3,z.dot(d)) for d,h in C if z.dot(d)>.05]); k*=1+.05*mn.noise(z*2.6+V((seed,0,0)))+.025*mn.noise(z*7+V((0,seed,0))); v.co=z*k*r; v.co.z*=sq
        base={v:v.co.copy() for v in bm.verts}
        for _ in range(3): bmesh.ops.smooth_vert(bm,verts=bm.verts[:],factor=.5,use_axis_x=True,use_axis_y=True,use_axis_z=True)
        bm.normal_update(); t={}
        for v in bm.verts:
            z=v.normal.z-.44-.26*mn.noise(base[v]*(2.6/r)+V((0,0,seed)))-.10*mn.noise(base[v]*(7/r)+V((seed,0,0))); t[v]=max(-.25,min(1,z/.34))
        for _ in range(3): t={v:(t[v]+sum(t[e.other_vert(v)] for e in v.link_edges)/len(v.link_edges))/2 for v in bm.verts}
        for v in bm.verts: k=t[v]; th=(.150*(1-(1-k)**2.2)*(1+.35*mn.noise(base[v]*(2/r)+V((seed+3,0,0)))) if k>0 else .16*k)*r**.8; n_=v.normal; v.co=base[v]+(n_*.55+V((0,0,.6)))*th
        bmesh.ops.delete(bm,geom=[f for f in bm.faces if all(t[v]<-.03 for v in f.verts)],context='FACES'); bmesh.ops.delete(bm,geom=[v for v in bm.verts if not v.link_faces],context='VERTS')
        mc=bpy.data.meshes.new('cap'); bm.to_mesh(mc); bm.free(); mc.uv_layers.new(name='uv'); mc.materials.append(bpy.data.materials['snow']); mc.transform(T_(x,y,lift)@Rz(rz)); [setattr(f,'use_smooth',True) for f in mc.polygons]; c=bpy.data.objects.new('cap',mc); bpy.context.scene.collection.objects.link(c); act(c); bpy.ops.object.modifier_add(type='DECIMATE'); c.modifiers[-1].ratio=.30; bpy.ops.object.modifier_apply(modifier=c.modifiers[-1].name); o.append(c)
    rock(-.12,.12,.98,3,.84,20); rock(.92,-.40,.55,11,.78,70); rock(-1.02,-.42,.44,7,.74,130); rock(.42,-.86,.24,19,.75,40)
    o+=[mound('snow',-.05,-.02,1.66,1.22,.27,seed=4,seg=64,rings=11,wob=.18,bump=.16)]
    finish(id,flat_(o),size=1024,shelf=512,q=80,view=(-.7,-1.6,.62),ao_dist=.35,ao=.6,cs=8,boost={'snow':.75,'rock':1.1})
if __name__=='__main__': sign_pic(); run({'tree-sled-gate':gate,'tree-snowy-log':log,'tree-snow-ramp':ramp,'tree-snowy-rocks':rocks})
