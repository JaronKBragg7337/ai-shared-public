# Rift Clash: sixteen champions and the arena's towers and beasts as painted game pieces. Written in the game's own units, then shrunk (one unit = one millimetre)
from f_mats import *
from f_rides1 import loft
srgb=lambda h: tuple(((int(h[i:i+2],16)/255+.055)/1.055)**2.4 for i in(0,2,4))
BONE=(.62,.55,.42); GOLD=(.80,.52,.16); IRON=(.42,.44,.47); LEA=(.13,.06,.03); DARK=(.025,.025,.03); SKIN=(.60,.36,.23)
def vcmats():
    for nm in('vc','vg'):
        s=M_(nm); v=s.n('VertexColor',layer_name='c').outputs; c=v[0]; a=v[1]; m=s.math('LESS_THAN',a,.5); ro=s.math('MULTIPLY',s.math('SUBTRACT',a,s.math('MULTIPLY',.5,s.math('SUBTRACT',1,m))),2)
        if nm=='vg': s.put(c,.3,0,emit=c,k=1); continue
        e=s.edge(.0011); cc=s.mix(1,c,s.ramp(s.noise(190,4),.3,.7,.86,1.08),'MULTIPLY'); cc=s.mix(s.math('MULTIPLY',e,.42),cc,s.mix(.5,c,(1,1,1))); s.put(cc,ro,m,bump=s.noise(420,3),h=.00012)
def C(o,col,rough=.55,metal=0,glow_=False):
    me=o.data; ca=me.color_attributes.get('c') or me.color_attributes.new('c','FLOAT_COLOR','CORNER'); q=(*col[:3],(min(rough,.98)*.5 if metal else .5+min(rough,1)*.5)); ca.data.foreach_set('color',list(q)*len(ca.data)); me.color_attributes.active_color=ca; me.materials.clear(); me.materials.append(bpy.data.materials['vg' if glow_ else 'vc']); return o
def k_(q,l): return tuple(min(1,v*l) for v in q[:3])
class F:
    def __init__(s): s.o=[]
    def B(s,c,r,col,rough=.55,metal=0,seg=12,rings=8,glow=False,rot=(0,0,0)): q=C(ball('vc',c,r,seg,rings,rot),col,rough,metal,glow); s.o.append(q); return q
    def T(s,pts,r,col,rough=.55,metal=0,seg=7,sub=2,glow=False,closed=False,flat=1): q=C(tube('vc',pts,r,seg,sub,closed=closed,flat=flat),col,rough,metal,glow); s.o.append(q); return q
    def L(s,prof,col,rough=.55,metal=0,at=(0,0),seg=14,sy=1,axis='z',z=0,glow=False,smooth=38): 
        q=C(O('vc',lambda k:k.lathe(prof,0,0,0,seg,axis),smooth=smooth),col,rough,metal,glow); move(q,T_(at[0],at[1],z)@Matrix.Diagonal((1,sy,1,1))); s.o.append(q); return q
    def K(s,fn,col,rough=.55,metal=0,glow=False,smooth=0,M=None): q=C(O('vc',fn,smooth=smooth),col,rough,metal,glow); (move(q,M) if M is not None else 0); s.o.append(q); return q
    def S(s,pts,sides,w,col,th=1.6,sub=3,rough=.8): q=C(strip('vc',pts,sides,w,th,sub),col,rough); s.o.append(q); return q
def rock(o,amp,seed): 
    r=random.Random(seed); H={}
    for v in o.data.vertices:
        k=tuple(round(q,1) for q in v.co); H.setdefault(k,Vector((r.uniform(-1,1),r.uniform(-1,1),r.uniform(-1,1)))*amp); v.co+=H[k]
    return o
def octa(k,c,r,h,rz=0,tilt=(0,0)):
    M=T_(*c)@Rz(rz)@Rx(tilt[0])@Ry(tilt[1]); P=[M@Vector((r*math.cos(i*math.pi/3),r*math.sin(i*math.pi/3),0)) for i in range(6)]; a,b=M@Vector((0,0,h)),M@Vector((0,0,-h*.55)); cc=M@Vector((0,0,0))
    for i in range(6): k.poly([P[i],P[(i+1)%6],a],away=cc); k.poly([P[i],P[(i+1)%6],b],away=cc)
def base(f,rim): f.L([(0,0),(50,0),(52,2.5),(52,8),(49.5,11.5),(0,12)],DARK,.45,seg=28); f.L([(52.1,3.6),(53.2,4.2),(53.2,6.8),(52.1,7.4)],rim,.35,1,seg=28)
def up(f,n): [move(q,T_(0,0,12)) for q in f.o[n:]]
def star5(k,x,y,z,R,d): P=[(x+R*(1 if i%2==0 else .45)*math.sin(i*math.pi/5),z+R*(1 if i%2==0 else .45)*math.cos(i*math.pi/5)) for i in range(10)]; [k.poly([(P[i][0],y,P[i][1]),(P[(i+1)%10][0],y,P[(i+1)%10][1]),(x,y-d,z)],toward=(x,y-99,z)) for i in range(10)]
def sword(f,M,col,L=112,w=9,glowy=False):
    f.K(lambda k:(k.prism([(-w/2,14),(w/2,14),(w/2*.86,L*.82),(0,L),(-w/2*.86,L*.82)],-1.7,1.7,1.3)),col if not glowy else k_(col,1.1),.18,0 if glowy else 1,glow=glowy,M=M); f.K(lambda k:(k.box(0,0,9,28,6,5,1.5),k.cyl((0,0,-14),(0,0,10),3,seg=8)),GOLD,.35,1,M=M); q=f.B((0,0,-16),4.4,GOLD,.3,1,8,6); move(q,M)
def human(id,p,s,wp):
    f=F(); base(f,s if sum(s)>.25 else p); n=len(f.o); hv=id in('ironclad','chainwarden'); robe=id in('arcanist','dawnpriest'); dk=k_(p,.45); r=random.Random(id)
    if robe:
        N=32; V_=[];FF=[]; R=[(47,2),(43,14),(33,46),(26,78),(23,92)]
        for q,z in R:
            for i in range(N): a=i/N*math.tau; m=1+.085*math.cos(a*9)*(1-(z-2)/95); V_.append((q*m*math.cos(a),q*.80*m*math.sin(a)+2,z))
        for j in range(len(R)-1):
            for i in range(N): FF.append((j*N+i,j*N+(i+1)%N,(j+1)*N+(i+1)%N,(j+1)*N+i))
        FF.append(tuple(range(N))[::-1]); me=bpy.data.meshes.new('robe'); me.from_pydata(V_,[],FF); me.uv_layers.new(name='uv'); [setattr(q,'use_smooth',len(q.vertices)==4) for q in me.polygons]; q=bpy.data.objects.new('robe',me); bpy.context.scene.collection.objects.link(q); f.o.append(C(q,p if id=='arcanist' else k_(s,.92),.8)); f.S([(0,-17.5,92),(0,-24,50),(0,-36.5,8)],[(1,0,0)]*3,[12,15,19],s if id=='arcanist' else GOLD,1.6)
    else:
        for x in(1,-1):
            f.T([(x*12,0,78),(x*15,-3,44),(x*17,2,14)],[12.5,10,8] if not hv else [14,12.5,10.5],dk if sum(dk)>.03 else (.05,.04,.045),.7,sub=2); f.B((x*17,-7,8),(10.5,18.5,9.5) if not hv else (13,21,11),LEA if not hv else p,.6,1 if hv else 0,10,6); f.B((x*15,-12.6 if not hv else -14.6,46),(8,5.2,9.5) if not hv else (10.5,6.4,12),s,.35,1,12,8); f.L([(10.4,25),(12.4,28),(12.4,32),(10.6,34)] if not hv else [(13,22),(15.2,26),(15.2,31),(13.2,33)],s,.4,1,at=(x*16,-.4),seg=16)
        f.L([(23,94),(27,82),(34 if hv else 30,62),(32 if hv else 28,60),(20,80)],k_(p,.7),.5 if hv else .75,1 if hv else 0,seg=14,sy=.78,smooth=0 if hv else 38)
    B=1.13 if hv else 1; f.L([(0,86),(20*B,86),(23*B,96),(29*B,116),(31*B,130),(25*B,144),(11,151),(0,151)],p,.32 if hv or id=='mirrorblade' else .62,1 if hv or id=='mirrorblade' else 0,seg=16,sy=.72); f.L([(23*B,87),(26*B,89),(26*B,96),(23.6*B,98)],LEA if not hv else GOLD,.5,1 if hv else 0,seg=16,sy=.76); f.K(lambda k:k.box(0,-20.5*B,87,11,4,11,1.6),GOLD,.3,1)
    # chest: a badge of its own
    y=-21.5*B
    if id=='ironclad': f.K(lambda k:k.prism([(-12,138),(12,138),(12,120),(0,106),(-12,120)],y-4,y+6,2),GOLD,.35,1)
    elif id=='arcanist': f.K(lambda k:octa(k,(0,y-2,126),6,8),s,.2,glow=True)
    elif id=='dawnpriest': f.K(lambda k:star5(k,0,y-.5,124,13,3),GOLD,.3,1)
    elif id in('emberlash','gunslinger'): [f.S([(x*22,-13,142),(x*2,y-1.5,120),(-x*18,-17,100)],[(0,0,1)]*3,7,LEA if id=='gunslinger' else k_(s,1.6),1.6) for x in((1,-1) if id=='emberlash' else (1,))]
    elif id=='frostfletch': f.K(lambda k:octa(k,(0,y-1,126),5,9),s,.2,glow=True)
    else: f.K(lambda k:octa(k,(0,y,126),7,9),s,.25,1 if id!='nocturneblade' else 0,glow=id in('nocturneblade','chainwarden'))
    # arms: right one forward for the weapon
    hand=Vector((41,-32,98)); a1=[(31*B,0,134),(43*B,-12,112),tuple(hand)]; a2=[(-31*B,0,134),(-45*B,-4,110),(-42,-18,88)]; AR=[10,8.6,7] if not hv else [13,12,11]
    if robe or id=='frostfletch': [f.T(a,[10,12,15] if robe else AR,p if id!='dawnpriest' else k_(s,.92),.8,sub=2) for a in(a1,a2)]
    else: [f.T(a,AR,dk if id!='gunslinger' else (.75,.68,.55),.7,sub=2) for a in(a1,a2)]
    big=wp=='gauntlet'
    for a in(a1,a2):
        h=Vector(a[2]); d=(h-Vector(a[1])).normalized(); f.B(h+d*(3 if not big else 8),7.2 if not big else 17,(SKIN if id not in('ironclad','nocturneblade','chainwarden') else s if big else dk),.5,1 if big else 0,10,7)
        if not robe: f.T([Vector(a[1]).lerp(h,.35),h-d*2],[9.6 if not hv else 13.5,8.6 if not hv else 13],s if sum(s)>.12 else LEA,.4,1 if sum(s)>.12 else 0,8,1)
    if not robe and id!='gunslinger':
        for x in(1,-1): f.B((x*34*B,0,139),(16.5*B,16*B,12*B),s if sum(s)>.12 else k_(p,.7),.35,1,12,7); f.B((x*36*B,0,133),(17.5*B,17*B,8),p if not hv else GOLD,.4,1 if hv else 0,12,6)
    if id in('ironclad','emberlash','nocturneblade','mirrorblade','dawnpriest','arcanist','gunslinger'): f.S([(0,15,146),(0,24,108),(0,33,54),(0,37,18)],[(1,0,0)]*4,[42,54,66,72],{'ironclad':(.36,.03,.03),'emberlash':(.10,.03,.02),'nocturneblade':(.05,.03,.09),'mirrorblade':(.10,.17,.42),'dawnpriest':(.70,.42,.10),'arcanist':(.03,.07,.26),'gunslinger':(.16,.08,.04)}[id],2.2)
    # head
    f.T([(0,1,148),(0,0,158)],[8,7.6],SKIN if not hv else DARK,.6,sub=1); hz=168
    skin=SKIN if id not in('nocturneblade',) else (.42,.30,.34); f.B((0,-1,hz),(14,15,17.5),skin,.55,0,14,10); [f.B((x*5.2,-14.6,hz+2),(2.3,1.5,2.6),(.03,.02,.02),.2,0,6,5) for x in(1,-1)]; f.B((0,-16,hz-3.4),(2.2,2.6,3),k_(skin,.95),.55,0,6,5); f.T([(-4,-12.9,hz-9.2),(-1.6,-13.6,hz-10.3),(1.6,-13.6,hz-10.3),(4,-12.9,hz-9.2)],.75,(.20,.05,.04),.6,seg=5,sub=2)
    def hood(c,R=1.0,trim=None):
        q=f.B((0,3,hz+2),(19*R,20*R,22*R),c,.85,0,16,12); bm=bmesh.new(); bm.from_mesh(q.data); bmesh.ops.delete(bm,geom=[w for w in bm.faces if w.calc_center_median().y<-6 and abs(w.calc_center_median().x)<14 and hz-20<w.calc_center_median().z<hz+16],context='FACES'); bm.to_mesh(q.data); bm.free(); d=q.modifiers.new('s','SOLIDIFY'); d.thickness=1.8; act(q); bpy.ops.object.modifier_apply(modifier='s'); f.T([(0,20,hz+8),(0,27,hz-6),(0,24,hz-24)],[8,7,4],c,.85)
    if id=='ironclad':
        f.L([(16.5,-17),(18.5,-10),(19,4),(16.5,14),(9,21),(0,23)],IRON,.25,1,z=hz,seg=16,sy=1.04); f.K(lambda k:(k.box(0,-17.5,hz-1,24,6,5,.6),[k.box(x,-19,hz-13,1.6,3,8,0) for x in(-6,0,6)]),DARK,.8); f.K(lambda k:k.prism([(-20,hz+12),(-14,hz+26),(0,hz+33),(16,hz+28),(24,hz+8),(14,hz+16),(0,hz+21),(-12,hz+18)],-2.6,2.6,1),GOLD,.3,1,M=Rz(90))
    elif id=='emberlash':
        for i in range(17): a=i*2.4; q=.35+.65*i/16; f.T([(11*q*math.cos(a),4+11*q*math.sin(a),hz+13-6*q),(15*q*math.cos(a+.3),7+15*q*math.sin(a+.3),hz+24-6*q),(13*q*math.cos(a+.7),13+13*q*math.sin(a+.7),hz+36+r.uniform(-4,7)-9*q)],[5.2,4.2,.5],((.95,.16,.02),(1,.36,.04),(.80,.06,.01))[i%3],.5,glow=i%3==1,seg=5)
    elif id in('nocturneblade','frostfletch','chainwarden'):
        hood({'nocturneblade':(.045,.03,.09),'frostfletch':(.36,.62,.76),'chainwarden':(.07,.09,.11)}[id])
        if id=='nocturneblade': f.B((0,-4,hz-7),(14.8,14,9),k_(s,.5),.8,0,12,7); [f.B((x*5.2,-15.6,hz+2.2),(2.9,1.6,1.9),s,.3,0,6,5,glow=True) for x in(1,-1)]
        if id=='frostfletch':
            for i in range(16): a=i/16*math.tau; f.B((15.5*math.sin(a),-8.5,hz+1+17.5*math.cos(a)),5.2+r.uniform(-.6,.8),(.88,.92,.95),.95,0,6,5)
        if id=='chainwarden': f.L([(15.6,-14),(17,-4),(17,6),(14.5,9)],IRON,.35,1,z=hz,seg=14,sy=1.02); [f.B((x*5.6,-17.2,hz+1),(3.2,1.6,1.7),s,.3,0,6,5,glow=True) for x in(1,-1)]
    elif id=='arcanist':
        c=(.03,.08,.30); f.L([(0,5),(33,3),(33.5,5),(17,9),(15.5,20),(11,34),(6,46)],c,.85,z=hz,seg=20); f.T([(0,0,hz+44),(2,3,hz+54),(9,6,hz+59)],[6.2,3.6,.6],c,.85); f.L([(17.2,8.5),(17.4,10),(16.8,14),(16.2,14.5)],s,.4,1,z=hz,seg=18); [f.T([(x,-13,hz-7),(x*1.05,-20,hz-20),(x*.7,-22,hz-34-(8-abs(x))*.8)],[4.6,4,.6],(.80,.80,.78),.9,seg=6) for x in(-8,-4,0,4,8)]
    elif id=='mirrorblade':
        for i in range(13): a=math.radians(-20+220*i/12); f.T([(6*math.cos(a),4+5*math.sin(a),hz+15),(15.5*math.cos(a),3+15*math.sin(a),hz+4),(17*math.cos(a),7+16*math.sin(a),hz-18),(14*math.cos(a),12+14*math.sin(a),hz-38)],[4.5,5.2,4.8,1],(.72,.74,.80),.45,seg=5)
        f.L([(15.6,6),(17,7),(17,10.5),(15.6,11)],s,.2,1,z=hz,seg=18,sy=1.05); [f.K(lambda k:k.prism([(0,0),(10,5),(24,24),(12,16),(1,10)],-1,1,.4),s,.2,1,M=T_(x*15.5,-2,hz+5)@Rz(70 if x>0 else 110)) for x in(1,-1)]
    elif id=='gunslinger':
        c=(.10,.05,.02); f.L([(0,9),(34,10.5),(35,12),(17,13.5),(15.5,25),(12,29),(0,27.5)],c,.8,z=hz-1,seg=22,sy=.92); f.L([(16.6,13),(17.2,14),(16.9,18),(16.2,18.5)],GOLD,.35,1,z=hz-1,seg=18,sy=.94); [f.T([(0,-17.4,hz-6.4),(x*7,-17,hz-8),(x*13,-13.5,hz-4)],[2.6,2.4,.5],(.20,.09,.03),.8,seg=5) for x in(1,-1)]; f.L([(12,-19),(14,-17),(13,-11),(11,-12)],(.45,.04,.03),.9,z=hz,seg=12)
    elif id=='dawnpriest':
        for i in range(13): a=math.radians(-15+210*i/12); f.T([(5*math.cos(a),4+5*math.sin(a),hz+15),(15.5*math.cos(a),3+15*math.sin(a),hz+3),(17*math.cos(a),8+15*math.sin(a),hz-20),(15*math.cos(a),12+13*math.sin(a),hz-46)],[4.5,5.2,4.6,1],(.72,.44,.12),.5,seg=5)
        f.T([(24*math.sin(i/20*math.tau),12,hz+6+24*math.cos(i/20*math.tau)) for i in range(20)],1.7,GOLD,.25,1,6,1,closed=True); f.K(lambda k:[k.prism([(-2.6,25),(2.6,25),(0,38 if i%2 else 45)],-1,1,.3) for i in(0,)] and None or [[k.poly([(math.sin(a+t)*25,12+y,hz+6+math.cos(a+t)*25) for t in(-.10,.10)]+[(math.sin(a)*(38 if i%2 else 46),12,hz+6+math.cos(a)*(38 if i%2 else 46))],toward=(math.sin(a)*30,12+y*99,hz+6+math.cos(a)*30)) for y in(1,-1)] for i,a in[(i,i/12*math.tau) for i in range(12)]],(1,.72,.25),.4,glow=True)
    # weapon
    H=T_(*hand)
    if wp=='sword': sword(f,H@Rx(24)@Ry(10),(.72,.74,.78) if id=='mirrorblade' else (1,.30,.04),118,11 if id=='mirrorblade' else 9,id=='emberlash')
    elif wp=='axe':
        M=H@Rx(8); f.K(lambda k:k.cyl((0,0,-74),(0,0,78),3.4,seg=8),LEA,.6,M=M,smooth=40); P=[(0,42),(10,38),(26,24),(34,30),(38,50),(34,70),(26,76),(10,62),(0,58)]; [f.K(lambda k:k.prism([(x*a,b+6) for a,b in P],-2.6,2.6,2),IRON,.22,1,M=M) for x in(1,-1)]; f.L([(0,40),(6,40),(7,48),(7,62),(5,70),(0,82)],GOLD,.3,1,seg=10); move(f.o[-1],M)
    elif wp=='staff':
        M=H@Rx(3); move(f.T([(0,0,-92),(1,0,-30),(-1,0,30),(0,0,72)],[3.4,3.2,3,3.4],LEA if id!='dawnpriest' else (.78,.70,.55),.55,seg=8),M)

        if id=='dawnpriest': f.L([(9,0),(11,2),(11,5),(9,7)],GOLD,.3,1,z=72,seg=16); q=f.o[-1]; move(q,M); g=f.B((0,0,88),9.5,(1,.78,.32),.3,0,14,9,True); move(g,M); t=f.T([(18*math.sin(a),0,88+18*math.cos(a)) for a in[i/16*math.tau for i in range(16)]],1.8,GOLD,.25,1,6,1,closed=True); move(t,M)
        else: g=f.K(lambda k:octa(k,(0,0,84),11,17),s,.2,glow=True); move(g,M); [move(f.T([(9*math.cos(a),9*math.sin(a),66),(15*math.cos(a),15*math.sin(a),80),(11*math.cos(a),11*math.sin(a),96)],[2.4,2,.5],GOLD,.3,1,5),M) for a in(0,2.09,4.18)]
    elif wp=='bow':
        M=T_(-42,-20,90)@Rz(0); f.T([(0,14,-54),(0,-6,-44),(0,-15,-16),(0,-13,0),(0,-15,16),(0,-6,44),(0,14,54)],[1.4,2.6,3.6,3.2,3.6,2.6,1.4],(.50,.74,.84),.35,1,7,3); move(f.o[-1],M); f.T([(0,13,-53),(0,13,53)],.7,(.85,.9,.92),.6,seg=4,sub=1); move(f.o[-1],M); f.L([(0,0),(7,0),(8.5,34),(7,35),(6,30),(0,30)],LEA,.7,seg=10); q=f.o[-1]; MQ=T_(6,17,108)@Ry(24)@Rx(-8); move(q,MQ); [move([f.T([(x,y,24),(x,y,48)],.8,(.6,.5,.35),.7,seg=4,sub=1),f.K(lambda k:[k.poly([(x-3,y,40),(x+3,y,40),(x+3,y,47),(x-3,y,49)],toward=(x,s_*99,45)) for s_ in(1,-1)],(.8,.92,.96),.8)],MQ) for x,y in((-3,0),(2,3),(3,-3))]
    elif wp=='dagger' and id=='gunslinger':
        for h,sx in((hand,1),(Vector((-42,-18,88)),-1)): M=T_(*h)@Rx(6 if sx>0 else -18); f.K(lambda k:(k.cyl((0,-4,8),(0,-40,8),2.7,3.0,seg=10),k.lathe([(3,-41),(4,-40),(4,-36),(3,-35)],0,0,8,10,'y'),k.box(0,2,5,6,14,7,1.5)),IRON,.3,1,M=M,smooth=35); f.K(lambda k:(k.box(0,-14,2.4,5,22,4,1),k.prism([(0,6),(8,8),(14,-12),(6,-13)],-2.8,2.8,1)) and None,LEA,.5,M=M@Rz(90) if 0 else M)
    elif wp=='dagger': [sword(f,T_(*h)@Rx(a)@Ry(b),(.62,.60,.68),58,8) for h,a,b in((hand,62,8),(Vector((-42,-18,88)),110,-10))]
    elif wp=='gauntlet':
        for j,(x0,y0,z0) in enumerate(((44,-46,84),)):
            for i in range(9): t=i/8; c=Vector((x0+4*math.sin(t*3),y0-3-6*t,z0-8-64*t if t<.95 else 16)); a=i%2*90; q=f.T([(5.6*math.cos(b),0,8*math.sin(b)) for b in[m/10*math.tau for m in range(10)]],1.9,IRON,.35,1,5,1,closed=True); move(q,T_(*c)@Rz(a+20))
        f.K(lambda k:octa(k,(44,-55,18),7,8),s,.3,1)
    up(f,n); return f
def beast(id,p,s,wp):
    f=F(); base(f,s); n=len(f.o); dk=k_(p,.6)
    f.o.append(C(loft('vc',[(-46,86,8,10),(-36,88,22,24),(-10,86,27,28),(18,92,29,31),(36,104,22,25),(48,116,15,17)],n=14,sub=2),p,.75)); f.o.append(C(loft('vc',[(40,112,14,15),(54,122,15,15),(70,120,12,11),(86,113,8,7.5),(94,111,4.5,4.5)],n=12,sub=2),k_(s,.8),.65))
    for x in(1,-1):
        f.T([(x*17,-24,92),(x*22,-32,54),(x*19,-22,26),(x*20,-28,8)],[13,9.5,7,7],p,.75); f.T([(x*17,30,90),(x*24,22,56),(x*20,38,30),(x*21,30,8)],[15,11,6.5,7],p,.75)
        for y in(-32,26): f.B((x*20,y-4,5),(9.5,13,6.5),LEA,.6,0,9,6)
        f.B((x*11.6,-62,127),(2.6,3,2.8),(1,.75,.2),.3,0,7,5,True); f.T([(x*9,-46,132),(x*22,-38,148),(x*32,-44,168),(x*30,-54,186)],[4.4,3.6,2.8,.6],(.20,.11,.05),.7,seg=6); f.T([(x*21,-39,147),(x*18,-56,160)],[2.8,.5],(.20,.11,.05),.7,seg=5); f.T([(x*31,-43,167),(x*44,-40,178)],[2.6,.5],(.20,.11,.05),.7,seg=5); f.T([(x*12,-44,130),(x*24,-36,132)],[4.5,.8],p,.75,seg=6,flat=.5)
    r=random.Random(5)
    def leaf(k,c,d,L,w):
        c=Vector(c); d=Vector(d).normalized(); a=d.cross(Vector((0,0,1))).normalized(); u=a.cross(d); m=c+d*L*.45+u*L*.12; e=c+d*L; [k.poly([c,m+a*w*q-u*1.5,e,m],away=c-u*99) for q in(1,-1)]; [k.poly([c,m+a*w*q-u*1.5,e,m-u*3],toward=c-u*99) for q in(1,-1)]
    for j,col in enumerate((s,k_(p,1.3),k_(s,.7))): f.K(lambda k:[leaf(k,(17*math.cos(a)*(.7+.3*t),-46+24*t+r.uniform(-3,3),112+17*math.sin(a)-6*t),(math.cos(a)*.9,.55,math.sin(a)*.9+.1),24+r.uniform(-4,6),7) for i in range(14) for a,t in[((i+j/3)/14*math.tau,((i*7+j)%5)/4)]]+[leaf(k,(r.uniform(-9,9),q*13-8+j*4,114-q*2.5),(r.uniform(-.5,.5),.8,.75),20,6) for q in range(4)],col,.7)
    f.T([(0,40,92),(0,60,96),(4,78,84),(8,92,92)],[8,6.5,5,2],dk,.75); f.K(lambda k:[leaf(k,(8,90,92),(math.cos(a)*.6,.7,math.sin(a)*.7),26,8) for a in(0,1.2,2.4,3.6,4.8)],s,.7); up(f,n); return f
def golem(id,p,s,wp):
    f=F(); base(f,s); n=len(f.o); sd=3 if id=='stonewarden' else 11; r=random.Random(sd); st=lambda fn,c=p,a=2.6:(rock(f.K(fn,c,.88,smooth=25),a,r.randrange(999)))
    st(lambda k:k.box(0,0,92,64,46,58,9)); st(lambda k:k.box(0,2,66,42,34,30,7),k_(p,.8)); st(lambda k:k.box(0,-8,150,36,32,27,6),k_(p,1.12),2); st(lambda k:k.box(0,-15,168,40,24,10,4),k_(p,.9),1.6); f.K(lambda k:[k.box(x*8.5,-24.5,159,7,3,4,.5) for x in(1,-1)],s,.3,glow=True)
    for x in(1,-1):
        st(lambda k:k.box(x*21,2,28,26,28,42,6),k_(p,.92)); st(lambda k:k.box(x*23,-4,0,33,42,30,7)); st(lambda k:k.box(x*45,0,124,34,38,34,9),k_(p,1.1)); st(lambda k:k.box(x*52,-2,92,24,26,36,6),k_(p,.85)); st(lambda k:k.box(x*55,-10,48,36,36,48,8)); st(lambda k:k.box(x*55,-14,26,40,40,27,8),k_(p,1.05))
        f.K(lambda k:k.box(x*55,-10,74,39,39,7,1.5),(.35,.24,.12) if sd==3 else (.12,.10,.16),.4,1); f.K(lambda k:[octa(k,(x*(44+7*i),6+5*i,160-6*i),5.5-i,17-4*i,20*i,(r.uniform(-12,12),x*(14+10*i))) for i in range(2)],s,.3,glow=True)
    f.K(lambda k:(octa(k,(0,-25,120),11,17),octa(k,(-12,-23,110),6,10,0,(0,-25)),octa(k,(12,-23,111),6,10,0,(0,25))),s,.25,glow=True)
    if sd==3:            # moss and a lantern keeper's rune
        for i in range(16): a=r.uniform(0,6.28); f.B((r.uniform(-30,30),r.uniform(-12,20),150 if i%4 else 177),(r.uniform(6,11),r.uniform(5,9),3.2),(.12,.24,.05),.95,0,7,5) if i%4 or 1 else 0
        [f.B((x*46+r.uniform(-10,10),r.uniform(-10,12),158),(9,8,3),(.14,.27,.06),.95,0,7,5) for x in(1,-1) for _ in range(3)]
    else: f.K(lambda k:[k.poly([(x0,-23.8,z0),(x0+w,-23.8,z0+2),(x0+w*.6,-23.8,z0-16)],toward=(0,-99,z0)) for x0,z0,w in((-26,142,5),(18,140,6),(-20,108,4))],s,.4,glow=True); f.K(lambda k:[k.lathe([(4.6,0),(3.6,12),(0,28)],x,y,176,6) for x,y in((-13,-8),(13,-8),(-7,2),(7,2),(0,-12))],(.30,.26,.36),.4,1)
    up(f,n); return f
def wraith(id,p,s,wp):
    f=F(); base(f,s if id!='stormcaller' else p); n=len(f.o); N=40; V_=[];FF=[]; r=random.Random(len(id)); W={'stormcaller':8,'bloodrune':10,'voidcaller':5}[id]; pk=[(49,5),(44,14),(33,40),(25,72),(21,98),(26,122),(23,136),(10,148)]
    for q,z in pk:
        g=max(0,1-z/110)
        for i in range(N): a=i/N*math.tau+(g*.5); m=1+(.15*g+.02)*math.cos(a*W+z*.03); V_.append((q*m*math.cos(a),q*.82*m*math.sin(a)+3,z+(9*g*g*math.sin(a*W*.5) if z>5 else 7*max(0,math.sin(a*W)))))
    for j in range(len(pk)-1):
        for i in range(N): FF.append((j*N+i,j*N+(i+1)%N,(j+1)*N+(i+1)%N,(j+1)*N+i))
    me=bpy.data.meshes.new('w'); me.from_pydata(V_,[],FF); me.uv_layers.new(name='uv'); [setattr(q,'use_smooth',True) for q in me.polygons]; q=bpy.data.objects.new('w',me); bpy.context.scene.collection.objects.link(q); f.o.append(C(q,k_(p,.85),.6)); f.L([(0,3),(38,3),(30,24),(0,26)],k_(p,.25),.9,seg=20)
    f.S([(0,-20.5,130),(0,-22.5,86),(0,-32,40),(0,-41,12)],[(1,0,0)]*4,[14,13,16,20],k_(s,.8),1.6); f.L([(24,70),(26.5,72),(26.5,78),(24.4,80)],GOLD if id!='voidcaller' else (.3,.25,.4),.3,1,seg=20,sy=.84); [move(f.o[-1],T_(0,3,0))]
    for x in(1,-1):
        E=(x*52,-22,104) if id!='stormcaller' or x<0 else (40,-34,112); f.T([(x*20,2,136),(x*38,-6,118),E],[9,13,18],k_(p,.95),.65,seg=10,sub=3); h=Vector(E)+(Vector(E)-Vector((x*38,-6,118))).normalized()*5; f.B(h,(6.5,8,6),s if id!='bloodrune' else (.55,.40,.38),.4,0,8,6,glow=id=='voidcaller'); f.B((x*24,3,137),(14,13,8),k_(s,.75),.5,0,10,6)
    hz=164; f.B((0,0,hz),(13.5,14.5,17),(.72,.76,.82) if id=='stormcaller' else (.60,.42,.42) if id=='bloodrune' else (.03,.012,.05),.5,0,14,10); [f.B((x*5.4,-13.8,hz+2),(2.6,1.8,3.2 if id!='voidcaller' else 5),(.6,.95,1) if id=='stormcaller' else (1,.12,.18) if id=='bloodrune' else s,.3,0,6,5,True) for x in(1,-1)]
    q=f.B((0,4,hz+3),(19,20,22),k_(p,.8 if id!='stormcaller' else .7),.7,0,16,12); bm=bmesh.new(); bm.from_mesh(q.data); bmesh.ops.delete(bm,geom=[w for w in bm.faces if w.calc_center_median().y<-6 and abs(w.calc_center_median().x)<14 and w.calc_center_median().z<hz+17],context='FACES'); bm.to_mesh(q.data); bm.free(); d=q.modifiers.new('s','SOLIDIFY'); d.thickness=1.8; act(q); bpy.ops.object.modifier_apply(modifier='s')
    if id!='voidcaller': f.T([(28*math.cos(i/24*math.tau),4+28*math.sin(i/24*math.tau),hz+30) for i in range(24)],2.2,s if id=='bloodrune' else (.5,.92,1),.3,0,6,1,True,True)
    if id=='stormcaller':
        M=T_(41,-38,110); [move(q_,M) for q_ in(f.T([(0,0,-104),(1,0,-30),(0,0,70)],[3,3,2.8],(.75,.80,.86),.3,1,8),f.K(lambda k:k.prism([(-4,70),(7,86),(1,87),(9,112),(-9,90),(-2,88),(-9,72)],-2.4,2.4,1),(.65,.97,1),.2,glow=True))]; [f.T([(30*math.cos(a),4+30*math.sin(a),z),(36*math.cos(a+.7),4+34*math.sin(a+.7),z+10),(30*math.cos(a+1.5),4+30*math.sin(a+1.5),z+14)],[.6,3.4,.6],(.85,.92,.96),.8,seg=6) for a,z in((.4,46),(2.4,60),(4.4,38))]
    elif id=='bloodrune':     # the ledger, open and floating
        M=T_(0,-46,106)@Rx(-28); f.K(lambda k:(k.box(-14,0,0,27,36,3,.8),k.box(14,0,0,27,36,3,.8)),(.22,.02,.03),.5,M=M@Ry(0)); f.K(lambda k:[k.poly([(x0,-16,h0),(x1,-16,h1),(x1,16,h1),(x0,16,h0)],toward=(0,0,99),smooth=True) for x0,h0,x1,h1 in((-26,4,-14,7.5),(-14,7.5,0,4.2),(0,4.2,14,7.5),(14,7.5,26,4))],(.80,.70,.55),.9,M=M,smooth=60); f.K(lambda k:[octa(k,(x,y,15+4*math.sin(x)),2.2,5,0) for x,y in((-15,5),(14,-4),(0,10))],s,.3,glow=True,M=M); f.K(lambda k:[k.poly([(x-7,y,8.2-abs(abs(x)-14)*.2),(x+7,y,8.2-abs(abs(x)-14)*.2),(x+7,y+1.6,8.2),(x-7,y+1.6,8.2)],toward=(0,0,99)) for x in(-14,14) for y in(-10,-5,0,5)],(.55,.02,.04),.6,M=M)
    else:                    # hollow masks that sing around it
        for a,z,q_ in((.2,150,1),(2.0,96,.85),(3.6,140,.9),(5.2,70,.8)):
            M=T_(44*math.cos(a),4+40*math.sin(a)-6,z)@Rz(math.degrees(a)*0)@Matrix.Scale(q_,4); g=C(ball('vc',(0,0,0),(10,6,13),12,8),(.70,.60,.80),.4); move(g,M); f.o.append(g); e=f.K(lambda k:[k.poly([(x*4+2.4*math.cos(t),-6.3+abs(x)*.6,2+2.6*math.sin(t)) for t in[i/8*math.tau for i in range(8)]],toward=(0,-99,0)) for x in(1,-1)]+[k.poly([(3*math.cos(t),-5.6,-6+3.6*math.sin(t)) for t in[i/8*math.tau for i in range(8)]],toward=(0,-99,0))],s,.3,glow=True,M=M); f.T([(44*math.cos(a),4+40*math.sin(a)-2,z-10),(38*math.cos(a+.3),4+36*math.sin(a+.3),z-30),(28*math.cos(a+.5),4+26*math.sin(a+.5),z-42)],[4,2.6,.5],k_(p,.8),.6)
        [f.T([(8*math.cos(a),4+8*math.sin(a),hz+20),(16*math.cos(a),4+16*math.sin(a),hz+34),(12*math.cos(a+.6),4+12*math.sin(a+.6),hz+48)],[4,2.8,.5],k_(p,.8),.6,seg=6) for a in(.3,1.5,2.7,3.9,5.1)]
    up(f,n); return f
def small(id,p,s,wp):
    f=F(); base(f,s); n=len(f.o); g=k_(s,.62)
    for x in(1,-1): f.T([(x*11,0,44),(x*13,-2,24),(x*14,0,8)],[9,7,6],LEA,.7); f.B((x*15,-8,7),(10,17,8),(.10,.05,.03),.6,0,10,6); f.T([(x*21,0,74),(x*32,-10,62),(x*(26),-28,62)],[7.5,6.5,5.5],p,.75); f.B((x*25,-32,62),6.5,g,.55,0,9,6); f.T([(x*20,2,106),(x*38,6,114),(x*54,8,126)],[8.5,6.5,.8],g,.55,seg=8,flat=.45); f.B((x*9.5,-21,108),(5.4,3.6,6),(1,.85,.25),.2,0,9,6,True); f.B((x*9.5,-24.2,108),(2,1.6,3.6),DARK,.2,0,6,5)
    f.B((0,0,60),(25,21,29),p,.75,0,16,10); f.L([(23,42),(26,44),(26,51),(24,52)],LEA,.6,seg=16,sy=.86); f.K(lambda k:k.box(0,-22,42,10,4,10,1.4),GOLD,.3,1); f.B((0,-2,104),(26,23,21),g,.55,0,16,11); f.B((0,-25,101),(4.6,6,4.6),k_(g,.85),.5,0,8,6); f.T([(-11,-21,94),(0,-24,91.5),(12,-20.5,96)],[1.3,1.5,1.0],(.06,.10,.05),.6,seg=5)
    f.L([(0,17),(24,14),(25,16),(14,20),(12,31),(0,32)],(.16,.08,.03),.75,z=100,seg=18); f.L([(14.2,20),(15,21),(14,25),(13,25.5)],GOLD,.3,1,z=100,seg=16); f.K(lambda k:k.box(0,24,44,34,18,38,4),(.22,.12,.05),.75); [f.T([(x*9,33,60),(x*9,36,80)],[4,4],GOLD if x>0 else IRON,.3,1,8,1) for x in(1,-1)]; f.K(lambda k:octa(k,(0,34,92),7,10),(.45,1,.55),.3,glow=True)
    # the trap in its hands, jaws open
    M=T_(0,-40,62)@Rx(18); [move(q,M) for q in(f.T([(17*math.cos(a),17*math.sin(a),0) for a in[i/18*math.tau for i in range(18)]],2.1,IRON,.35,1,6,1,closed=True),f.K(lambda k:[k.lathe([(2.4,0),(0,9)],17*math.cos(a),17*math.sin(a),1,5) for a in[i/12*math.tau for i in range(12)]],IRON,.3,1),f.B((0,0,1),(8,8,2.6),(.45,1,.55),.3,0,12,6,True),f.K(lambda k:(k.box(0,0,-2,34,4,2.4,.5),k.box(0,0,-2.2,4,34,2.4,.5)),IRON,.4,1))]
    up(f,n); return f
R_=[('ironclad','7d8ba8','e0b24a','h',1.12,'axe'),('emberlash','e2582c','2b1a16','h',1,'sword'),('stonewarden','6b7b6a','c9d6a8','c',1.25,'gauntlet'),('thornheart','3f8b52','8fd18f','b',1.15,'none'),('nocturneblade','4a3d6b','c04a8a','h',.98,'dagger'),('gravelord','5a4a6b','9b7fc7','c',1.3,'gauntlet'),('arcanist','3f6fd4','8fd0ff','h',.98,'staff'),('stormcaller','6fd8e8','f0f6ff','e',1,'staff'),('bloodrune','a01f3c','f2b8c6','e',1,'none'),('mirrorblade','c8ccd8','6f8fd8','h',1,'sword'),('frostfletch','7fd4f0','e8f7ff','h',.96,'bow'),('gunslinger','d9a441','4a3520','h',.98,'dagger'),('voidcaller','8a3fd4','d99bff','e',1.05,'none'),('chainwarden','4f5f6f','8ad0c0','h',1.2,'gauntlet'),('dawnpriest','f0d68a','fff8e0','h',.98,'staff'),('hexwarden','5fb08a','d0f0c0','s',.85,'none')]
def champ(id,p,s,sh,sc,wp):
    def g(iid):
        vcmats(); f={'h':human,'b':beast,'c':golem,'e':wraith,'s':small}[sh](id,srgb(p),srgb(s),wp); o=[q for q in f.o if q.data.polygons]; [move(q,Matrix.Scale(.001*(1 if sh in 'cb' else sc),4)) for q in o]; print('NOTE',id,sum(tris(q) for q in o)); finish(iid,o,size=1024,shelf=512,q=72,tris_max=3600,view=(-.65,-1.5,.35),ao_dist=.03,ao=.6,cs=8)
    return g
def scaled(f,k): o=[q for q in f.o if q.data.polygons]; [move(q,Matrix.Scale(k,4)) for q in o]; return o
BL,RE=srgb('3f8fe0'),srgb('e04a4a')
def brick(f,prof,col,seg,seed,sy=1): q=f.L(prof,col,.88,seg=seg,smooth=0); return rock(q,1.5,seed)
def tower(c,stone):
    def g(id):
        vcmats(); f=F(); r=random.Random(4); st=srgb(stone)
        f.L([(0,0),(168,0),(170,8),(164,14),(0,14)],DARK,.5,seg=32); f.L([(170.4,3),(172,4),(172,9),(170.4,10)],c,.4,1,seg=32)
        for j,(R0,R1,z0,h) in enumerate([(140,134,14,30),(132,122,46,30),(116,112,78,20)]): brick(f,[(0,z0),(R0,z0),(R0+2,z0+4),(R1+2,z0+h-3),(R1-4,z0+h),(0,z0+h)],k_(st,.92+.06*j),16,j)
        for j in range(8): z=100+j*37.5; R=88-2.7*j; q=brick(f,[(R-4,z),(R,z+2.5),(R-2.5,z+34),(R-6,z+37)],k_(st,(.96,1.04,.90)[j%3]),12,20+j); move(q,Rz(15*(j%2)))
        for i in range(4): a=i*90+45; M=Rz(a); f.K(lambda k:k.prism([(80,100),(128,100),(120,150),(88,250),(74,300),(66,300)],-13,13,4),k_(st,1.08),.85,M=M); f.K(lambda k:(k.box(-0+92,0,210,6,10,44,2),),c,.3,glow=True,M=M)
        brick(f,[(62,396),(70,402),(90,430),(94,434),(94,452),(84,456),(0,456)],k_(st,1.05),16,50); f.K(lambda k:[k.box(84,0,452,18,24,26,4) for _ in(0,)],st,.85); q=f.o.pop(); bpy.data.objects.remove(q)
        [f.K(lambda k:k.box(84,0,450,18,25,27,4),k_(st,1.0+.05*(i%2)),.85,M=Rz(i*45)) for i in range(8)]
        f.L([(88.5,404+30),(97,436),(97,443),(93,445)],GOLD,.3,1,seg=24); [f.K(lambda k:k.prism([(30,456),(54,456),(48,486),(56,512),(46,520),(34,488)],-5,5,2),GOLD,.3,1,M=Rz(i*90)) for i in range(4)]; f.K(lambda k:octa(k,(0,0,516),32,58),c,.2,glow=True); f.K(lambda k:[k.poly([(-24,-118,14),(24,-118,14),(24,-118,60),(14,-118,82),(0,-118,90),(-14,-118,82),(-24,-118,60)],toward=(0,-999,0))],(.06,.035,.02),.8); f.K(lambda k:k.prism([(-31,14),(-24,14),(-24,60),(-14,82),(0,91),(14,82),(24,60),(24,14),(31,14),(31,62),(18,90),(0,101),(-18,90),(-31,62)],-126,-112,2),k_(st,1.15),.85)
        o=scaled(f,.00034); finish(id,o,size=1024,shelf=512,q=72,view=(-.7,-1.5,.35),ao_dist=.05,ao=.6,cs=8)
    return g
def nexus(id):
    vcmats(); f=F(); st=srgb('8fa0b8'); c=BL
    for j,(R0,z0,h) in enumerate([(340,0,26),(306,26,24),(262,50,22)]): q=brick(f,[(0,z0),(R0,z0),(R0+2,z0+5),(R0-4,z0+h-4),(R0-10,z0+h),(0,z0+h)],k_(st,.86+.08*j),20,j)
    f.L([(262.5,58),(268,60),(268,66),(262,68)],GOLD,.3,1,seg=36); brick(f,[(130,72),(134,78),(108,140),(92,190),(100,206),(116,212),(116,224),(0,224)],k_(st,1.05),14,9)
    for i in range(5): a=i*72; M=Rz(a+36-90); f.K(lambda k:k.prism([(180,70),(236,70),(230,120),(214,220),(178,330),(150,392),(146,380),(160,300),(176,200)],-15,15,5),k_(st,1.0),.85,M=M); f.K(lambda k:k.prism([(188,90),(240,90),(236,126),(196,126)],-18,18,3),GOLD,.3,1,M=M); f.K(lambda k:k.box(233-14,0,140,8,12,56,2),c,.3,glow=True,M=M)
    f.K(lambda k:(octa(k,(0,0,300),92,150)),c,.2,glow=True); [f.K(lambda k:octa(k,(128,0,262+20*(i%2)),17,34,0,(0,8)),k_(c,1.3),.2,glow=True,M=Rz(i*60)) for i in range(6)]; f.T([(118*math.cos(i/28*math.tau),118*math.sin(i/28*math.tau),318+14*math.sin(i/28*math.tau*2)) for i in range(28)],5,GOLD,.25,1,7,1,closed=True)
    o=scaled(f,.00042); finish(id,o,size=1024,shelf=512,q=72,view=(-.7,-1.5,.55),ao_dist=.06,ao=.6,cs=8)
def dragon(id):
    vcmats(); f=F(); p=srgb('d2532a'); b=(.72,.42,.16); r=random.Random(8); f.L([(0,0),(150,0),(153,6),(150,16),(0,18)],DARK,.5,seg=32); f.L([(153.2,5),(155,6),(155,11),(153,12)],GOLD,.35,1,seg=32); [rock(f.K(lambda k:k.box(x,y,12,w,w*.8,h,6),(.14,.12,.11),.9,smooth=20),5,i) for i,(x,y,w,h) in enumerate(((40,20,90,46),(-46,34,80,34),(4,-34,84,26),(-20,64,70,24)))]
    f.o.append(C(loft('vc',[(-90,64,8,8),(-60,72,24,24),(-20,84,44,42),(24,104,50,48),(56,128,38,38),(76,160,24,26),(86,200,19,22),(96,236,18,20),(108,256,17,17)],n=14,sub=3),p,.45)); f.o.append(C(loft('vc',[(96,252,17,16),(116,262,24,20),(140,258,20,15),(168,248,14,11),(190,244,11,9),(200,242,5,5)],n=12,sub=2),p,.45)); f.o.append(C(loft('vc',[(112,240,15,8),(140,232,14,7),(170,227,10,5),(184,226,4,3)],n=10,sub=2),k_(p,.7),.5))
    f.K(lambda k:[k.lathe([(2.6,0),(0,-10 if s_>0 else 9)],x*(11-2*i*.6),-(150+i*13),240 if s_>0 else 231,5) for s_ in(1,-1) for x in(1,-1) for i in range(3)],BONE,.4)
    for i in range(12): t=i/11; z=[262,254,240,220,196,170,146,132,122,112,100,86][i]; y=[-98,-84,-70,-62,-52,-34,-14,4,22,42,60,78][i]; f.K(lambda k:k.prism([(-8,0),(9,0),(12,17-6*abs(t-.45)*2)],-2.4,2.4,1),b,.4,M=T_(0,y+[2,8,8,6,4,2,0,0,0,0,0,0][i],z)@Rz(90)@Ry(0))
    for x in(1,-1):
        f.B((x*17,-124,268),(5,6,5),(1,.8,.15),.2,0,8,6,True); f.T([(x*12,-104,272),(x*22,-84,288),(x*26,-62,310)],[7,5,.8],BONE,.4,seg=7); f.T([(x*20,-108,254),(x*34,-92,252)],[5,.6],b,.4,seg=5)
        f.T([(x*34,-34,92),(x*56,-50,60),(x*50,-66,32)],[20,14,10],p,.45); f.T([(x*34,38,80),(x*62,26,56),(x*56,38,30)],[24,17,10],p,.45); [f.T([(x*(50+q*9),-68+abs(q)*3,30),(x*(52+q*13),-86,24)],[6,1],BONE,.4,seg=5) for q in(-1,0,1)]; [f.T([(x*(56+q*9),34,30),(x*(58+q*13),16,24)],[6,1],BONE,.4,seg=5) for q in(-1,0,1)]
        S_=(x*34,2,130); E_=(x*92,18,214); W_=(x*132,-6,262); tips=[(x*206,-14,250),(x*200,40,176),(x*166,72,120),(x*108,76,92),(x*44,52,92)]; f.T([S_,E_,W_],[13,10,7],p,.45); [f.T([W_,tuple((Vector(W_)+Vector(t))/2+Vector((0,-4,10))),t],[5.5,4,1.4],p,.45,seg=6) for t in tips[:4]]; k=K('m'); k.set(mat='vc')
        for a_,b_ in zip(tips,tips[1:]):
            for j in range(4):
                t0,t1=j/4,(j+1)/4; q=lambda T,t:Vector(W_).lerp(Vector(T),t)+Vector((0,-4*math.sin(math.pi*t),10*math.sin(math.pi*t))); m=lambda t:(q(a_,t)+q(b_,t))/2+Vector((-x*8*t*t,4*t,9*t*t)); 
                for P0,P1 in((lambda t:q(a_,t),m),(m,lambda t:q(b_,t))): k.poly([P0(t0),P1(t0),P1(t1),P0(t1)] if j else [P0(t1),P1(t1),P0(0)],smooth=True)
        w=k.build(); d=w.modifiers.new('s','SOLIDIFY'); d.thickness=2.4; act(w); bpy.ops.object.modifier_apply(modifier='s'); f.o.append(C(w,b,.6))
    f.T([(0,84,66),(20,118,48),(62,128,30),(98,96,26),(112,54,34)],[15,12,9,6,2],p,.45,seg=9,sub=3); f.K(lambda k:k.prism([(0,-16),(26,0),(0,16),(5,0)],-2,2,.5),b,.5,M=T_(110,56,35)@Rz(-80)); f.K(lambda k:[k.poly([(x-5,-6,z),(x+5,-6,z),(x+3,-6,z+8),(x-3,-6,z+8)],toward=(0,-9,z)) for x,z in()],b)
    f.o=[q for q in f.o if q.data.polygons]; o=scaled(f,.0006); finish(id,o,size=1024,shelf=512,q=72,tris_max=7000,view=(-.75,-1.5,.35),ao_dist=.05,ao=.6,cs=8)
def baron(id):
    vcmats(); f=F(); p=srgb('8a3fd4'); f.L([(0,0),(118,0),(121,5),(118,14),(0,16)],DARK,.5,seg=30); f.L([(121.2,4),(123,5),(123,10),(121,11)],(.62,.3,.9),.35,1,seg=30); [rock(f.K(lambda k:k.box(66*math.cos(a),60*math.sin(a),8,44,38,20+9*(i%3),5),(.10,.085,.13),.9,smooth=20),5,i) for i,a in enumerate([q/7*math.tau for q in range(7)])]
    f.o.append(C(tube('vc',[(0,10,10),(14,30,80),(4,36,150),(-10,14,214),(-6,-24,262),(0,-58,268)],[56,50,46,42,38,30],18,4),p,.5)); f.o.append(C(tube('vc',[(0,-34,14),(12,-14,84),(4,-8,150),(-10,-24,206),(-6,-50,238)],[26,26,25,24,18],12,4),(.62,.50,.62),.6))
    f.o.append(C(loft('vc',[(44,268,34,30),(66,276,44,36),(92,276,40,28),(112,272,28,18),(122,270,12,8)],n=14,sub=2),p,.5)); f.B((0,-92,250),(30,28,14),(.32,.02,.06),.4,0,14,8); [f.B((x*(12+11*(i%2)),-96+8*i-(4 if i<2 else 0),292-5*(i%2)-1.5*i),(5.4,4.4,5),(1,.72,.1),.2,0,8,6,True) for x in(1,-1) for i in range(4)]
    for i in range(12): a=math.radians(-115+230*i/11); f.K(lambda k:k.lathe([(4.6,0),(0,-26 if i%2 else -18)],0,0,0,6),BONE,.4,smooth=40,M=T_(33*math.sin(a),-86-30*math.cos(a),260)@Rx(12))
    for x in(1,-1):
        f.T([(x*30,-56,286),(x*58,-40,318),(x*62,-66,350)],[11,8,1],BONE,.4,seg=8); f.T([(x*34,-60,262),(x*56,-84,246),(x*42,-112,232)],[9,7,1],(.30,.12,.45),.4,seg=7)
        for i,(z,y) in enumerate(((84,26),(126,30),(168,22),(208,6))): f.T([(x*40,y,z),(x*76,y-14,z+16),(x*88,y-44,z-6),(x*82,y-62,z-24)],[8,6.5,5,.8],k_(p,.65),.5,seg=7)
    for i in range(8): t=i/7; P=[(12,80,60),(16,82,92),(10,82,126),(2,76,160),(-6,62,192),(-10,46,222),(-8,22,254),(-4,-6,286)][i]; f.K(lambda k:k.prism([(-10,0),(10,0),(4,26)],-3,3,1),BONE,.4,M=T_(*P)@Rz(-90)@Ry(-40+70*t-20))
    o=scaled(f,.00062); finish(id,o,size=1024,shelf=512,q=72,tris_max=6000,view=(-.65,-1.5,.35),ao_dist=.05,ao=.6,cs=8)
def scuttle(id):
    vcmats(); f=F(); p=srgb('4fb0a0'); f.L([(0,0),(76,0),(78,3),(76,8),(0,9)],DARK,.5,seg=28); f.L([(78.2,2.5),(79.4,3),(79.4,6),(78.2,6.6)],p,.35,1,seg=28); q=f.B((0,0,30),(48,40,26),p,.35,0,22,12)
    for v in q.data.vertices: v.co.z=max(v.co.z,24); v.co.z+=2.4*math.cos(math.hypot(v.co.x,v.co.y)*.32)*(1 if v.co.z>26 else 0)
    f.B((0,0,25),(45,37,9),(.70,.62,.42),.6,0,20,7); f.L([(9,54),(10.4,55),(9,57),(0,58)],GOLD,.3,1,seg=12); [f.B((x*19*math.cos(a)*1.3,19*math.sin(a),50-abs(math.sin(a))*3),(4.6,4.2,2.4),(.85,.80,.55),.4,0,8,5) for x,a in((1,.4),(1,2.7),(1,4.1),(1,5.4))]
    for x in(1,-1):
        for i in range(3): y=-12+15*i; f.T([(x*34,y,26),(x*58,y+3*i-4,36),(x*66,y+6*i-6,10)],[5.4,4.6,1.4],k_(p,.75),.45,seg=7)
        f.T([(x*30,-24,28),(x*46,-44,34),(x*34,-60,34)],[6,5.6,7],k_(p,.8),.45,seg=8); f.B((x*30,-66,36),(10,13,8),p,.4,0,10,7); f.T([(x*32,-72,40),(x*26,-88,42),(x*16,-92,38)],[5,3.4,.7],k_(p,1.15),.4,seg=6); f.T([(x*24,-72,32),(x*18,-82,31),(x*13,-88,33)],[3.8,2.6,.6],k_(p,1.15),.4,seg=6); f.T([(x*11,-32,34),(x*12,-38,48)],[2.6,2.2],k_(p,.8),.45,sub=1); f.B((x*12,-39,52),6.6,(.95,.93,.86),.2,0,10,7); f.B((x*12.4,-45,52.6),(3,1.6,3.6),DARK,.15,0,7,5)
    o=scaled(f,.001); finish(id,o,size=1024,shelf=512,q=74,tris_max=3600,view=(-.65,-1.5,.6),ao_dist=.03,ao=.6,cs=8)
def minions(id):
    vcmats(); f=F()
    def shift(n,x,y): [move(q,T_(x,y,0)) for q in f.o[n:]]
    def pad(c): f.L([(0,0),(30,0),(31.5,2),(31.5,6),(30,8),(0,8)],DARK,.5,seg=22); f.L([(31.6,2.4),(32.6,3),(32.6,5),(31.6,5.6)],c,.4,1,seg=22)
    def feet(): [f.B((x*8,-3,12),(7,11,6),LEA,.7,0,9,6) for x in(1,-1)]
    def face(z,c): f.B((0,0,z),(14,13.5,13.5),(.55,.36,.26),.6,0,14,9); [f.B((x*5,-12.6,z),(2.2,1.4,3),(1,.95,.8),.2,0,6,5,True) for x in(1,-1)]
    def melee(c,cd):
        pad(c); feet(); f.L([(0,12),(15,12),(18,20),(17,40),(11,50),(0,51)],c,.55,seg=14,sy=.85); face(62,c); f.L([(15,-2),(16,3),(14,11),(7,17),(0,18)],IRON,.3,1,z=62,seg=14); f.K(lambda k:k.box(0,-15.4,52,4,3,16,1),IRON,.3,1); [f.T([(x*17,0,44),(x*23,-8,34),(x*20,-18,32)],[5,4.4,4],cd,.6) for x in(1,-1)]; q=f.K(lambda k:k.prism([(-2.6,0),(2.6,0),(2.2,30),(0,36),(-2.2,30)],-1,1,.6),(.7,.72,.76),.2,1,M=T_(20,-19,34)@Rx(20)); f.K(lambda k:k.box(20,-19,31,10,3,3,.6),GOLD,.3,1); f.L([(0,-4),(4,-3.4),(13,-.6),(14,1),(0,2)],c,.4,1,axis='y',seg=16); move(f.o[-1],T_(-21,-22,34)); f.B((-21,-26,34),4,GOLD,.3,1,8,6)
    def caster(c,cd):
        pad(c); f.L([(0,8),(22,8),(20,14),(13,34),(10,46),(0,47)],c,.7,seg=16); face(58,c); f.L([(0,1),(19,2),(19,3.6),(12,6),(8,20),(3,32),(0,35)],cd,.75,z=60,seg=16); f.T([(11,0,42),(20,-6,40),(22,-13,40)],[4.6,5,6],cd,.7); f.T([(-11,0,42),(-19,-6,36),(-17,-14,32)],[4.6,5,6],cd,.7); f.T([(23,-15,9),(23,-15,62)],1.7,LEA,.6,sub=1); f.K(lambda k:octa(k,(23,-15,70),6,10),k_(c,1.5),.2,glow=True)
    def siege(c,cd):
        pad(c); f.K(lambda k:(k.box(0,2,16,32,40,16,3)),(.20,.11,.05),.7); [f.L([(0,-3.4),(12,-3.4),(13,-2),(13,2),(12,3.4),(0,3.4)],(.12,.07,.04),.6,axis='x',seg=16) or move(f.o[-1],T_(x*18,y,21)) for x in(1,-1) for y in(-9,14)]; [f.L([(0,3.5),(5,3.5),(4.6,5.4),(0,6)],GOLD,.3,1,axis='x',seg=10) or move(f.o[-1],T_(18,y,21)) for y in(-9,14)]; q=f.L([(0,22),(9,22),(11,14),(9.6,0),(8,-24),(10,-27),(10,-32),(7,-32),(6,-22),(0,-20)],IRON,.35,1,axis='y',seg=14); move(q,T_(0,0,40)@Rx(-14)); f.K(lambda k:(k.box(0,3,30,24,30,8,2)),c,.5); q=f.L([(10.6,-12),(12,-11),(12,-7),(10.6,-6)],c,.4,1,axis='y',seg=14); move(q,T_(0,0,40)@Rx(-14)); f.B((0,20,56),(8,8,8),(.55,.36,.26),.6,0,10,7); f.L([(9,0),(9.6,2),(6,8),(0,10)],IRON,.3,1,z=57,at=(0,20),seg=12); f.T([(0,20,34),(0,20,50)],[9,7],c,.6,sub=1)
    for j,(c,cd) in enumerate(((BL,k_(BL,.5)),(RE,k_(RE,.5)))):
        for i,m in enumerate((melee,caster,siege)): n=len(f.o); m(c,cd); shift(n,(i-1)*72+(0 if j==0 else 36),(-36 if j==0 else 34))
    o=scaled(f,.001); finish(id,o,size=1024,shelf=512,q=72,tris_max=9000,view=(-.6,-1.5,.8),ao_dist=.03,ao=.6,cs=8)
def inhib(id):
    vcmats(); f=F(); st=srgb('b88f8f'); c=RE
    for j,(w,z,h) in enumerate(((230,0,18),(206,18,16),(170,34,12))): rock(f.K(lambda k:k.box(0,0,z,w,w,h,5),k_(st,.86+.08*j),.88),1.5,j)
    f.K(lambda k:octa(k,(0,0,140),62,124),c,.2,glow=True); [f.K(lambda k:k.prism([(64,46),(98,46),(94,90),(78,150),(56,190),(66,140),(70,90)],-9,9,3),k_(st,1.05),.85,M=Rz(45+90*i)) for i in range(4)]; [f.K(lambda k:k.prism([(66,46),(101,46),(99,66),(68,66)],-11,11,2),GOLD,.3,1,M=Rz(45+90*i)) for i in range(4)]; f.K(lambda k:[k.box(s_*92 if a else 0,0 if a else s_*92,40,10 if a else 60,60 if a else 10,9,2) for s_ in(1,-1) for a in(0,1)],GOLD,.35,1)
    o=scaled(f,.00065); finish(id,o,size=1024,shelf=512,q=72,view=(-.7,-1.5,.6),ao_dist=.05,ao=.6,cs=8)
I={'rift-'+a[0]:champ(*a) for a in R_}; I.update({'rift-tower-blue':tower(BL,'8fa0b8'),'rift-tower-red':tower(RE,'b88f8f'),'rift-nexus':nexus,'rift-crystal':inhib,'rift-dragon':dragon,'rift-baron':baron,'rift-scuttle':scuttle,'rift-minions':minions})
if __name__=='__main__': run(I)
