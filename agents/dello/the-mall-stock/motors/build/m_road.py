# The Road: the rest of the woods and the lumber road (props.glb and trees.glb, ours)
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from m_common import *
P_='C:/Users/lilli/Projects/heartbeat-observatory/road/assets/props/'
def rd(*pres,f='props'):
    A=load(P_+f+'.glb'); obs=[]
    for p in pres: obs+=family(bpy.data.objects[p])
    return only_these(A,obs)
def W(obs,keys): return [[o] for o in obs if any(k in o.name for k in keys)]
def packs(k,xs,z,widths=(-.60,.60),L=3.05,H=.95,rows=2,seed=4):
    """packs of sawn white oak on stickers, strapped: real layers you can see from the side"""
    R=random.Random(seed)
    for x in xs:
        for y in widths:
            for r in range(rows):
                z0=z+r*(H+.13); 
                for bx in (-L*.38,0,L*.38): k.tex('roughwood',(1.1,.92,.72)); k.box(x+bx,y,z0-.11,.09,1.12,.10)
                k.tex('stackside'); w=1.14; c=(x,y,z0+H/2); hx,hy=L/2,w/2
                for s in (-1,1): k.poly([(x-hx,y+s*hy,z0),(x+hx,y+s*hy,z0),(x+hx,y+s*hy,z0+H),(x-hx,y+s*hy,z0+H)],uv=[(0,0),(L/1.9,0),(L/1.9,1),(0,1)],away=c)
                k.tex('stackend')
                for s in (-1,1): k.poly([(x+s*hx,y-hy,z0),(x+s*hx,y+hy,z0),(x+s*hx,y+hy,z0+H),(x+s*hx,y-hy,z0+H)],uv=[(0,0),(1,0),(1,1),(0,1)],away=c)
                n=6
                for i in range(n): a=(i-(n-1)/2)*(w/n); k.tex('oak',(1.05+R.uniform(-.12,.12),.98+R.uniform(-.12,.10),.86+R.uniform(-.1,.08))); k.box(x+R.uniform(-.012,.012),y+a,z0+H,L,w/n-.008,.026,.003)
                k.set((.06,.06,.065),.55)
                for bx in (-L*.30,L*.30): k.box(x+bx,y,z0+H+.024,.035,w+.012,.006); [k.box(x+bx,y+s*(hy+.003),z0,.035,.006,H+.028) for s in (-1,1)]
def road_v(id,obs,wheels,extra=(),size=1024,view=(-1.3,-1.2,.55),tm=12000,parts=True,shelf=512,ao=.55):
    obs=list(obs)+list(extra); turn(obs,-90); rk_materials(boost={'oak':(1.62,1.58,1.5)}); o=car_parts(obs,wheels) if parts else obs; return finish(id,o,size=size,parts=parts,tris_max=tm,view=view,ao_dist=.6,shelf=shelf,ao=ao)
def thin(obs,keys,ratio):
    """lighter wheels: they are the heaviest thing on a truck"""
    for o in obs:
        if any(k in o.name for k in keys):
            o.data=o.data.copy(); act(o); bm=bmesh.new(); bm.from_mesh(o.data); bmesh.ops.remove_doubles(bm,verts=bm.verts,dist=.0004); bm.to_mesh(o.data); bm.free(); d=o.modifiers.new('d','DECIMATE'); d.ratio=ratio; bpy.ops.object.modifier_apply(modifier='d')
def flat_truck(id):
    """the day-cab tractor hooked to the flatbed, carrying six strapped packs of sawn oak"""
    o=rd('truck_flat','flatbed'); tr=bpy.data.objects['flatbed']; tr.location.x-=4.35; thin(o,['_dr','bed_w','_steer'],.45); k=K('load'); packs(k,(-7.0,-10.25,-13.5),1.52,rows=1); road_v(id,o,[],extra=[k.build()],size=2048,shelf=768,parts=False,view=(-1.5,-1.0,.6),tm=10000)
def tractor(id): o=rd('truck_flat'); thin(o,['_dr'],.6); road_v(id,o,W(o,['_dr','_steer']),shelf=768,view=(-1.4,-1.2,.6))
def trailer(id): o=rd('flatbed'); thin(o,['_w'],.6); road_v(id,o,W(o,['_w']),view=(-1.4,-1.1,.6),shelf=768)
def loader(id):
    """boom up, stick down, one log in the grapple"""
    o=rd('kb_base'); D=bpy.data.objects; R=lambda d:math.radians(d)
    for n in ('kb_turret','kb_boom','kb_stick','kb_grapple'): D[n].rotation_mode='XYZ'
    D['kb_turret'].rotation_euler=(0,0,R(28)); D['kb_boom'].rotation_euler=(0,R(-40),0); D['kb_stick'].rotation_euler=(0,R(104),0); D['kb_grapple'].rotation_euler=(0,R(-64),0); bpy.context.view_layer.update()
    g=D['kb_grapple'].matrix_world.copy(); k=K('log'); c=g@Vector((0,0,-1.42)); d=(g.to_3x3()@Vector((1,0,0))).normalized(); a,b=c-d*1.55,c+d*1.65; k.tex('bark',(1.1,1.0,.92)); k.cyl(a,b,.29,.26,18,caps=True,capmat='logend'); print('NOTE grapple',tuple(c)); road_v(id,o,[],extra=[k.build()],parts=False,shelf=768,view=(-1.3,-1.2,.45))
def slasher(id):
    """the cut-up table by the landing: logs lie across the frame, the long bar swings down through them against a measuring stop"""
    red='sl_red'; painted(red,(.52,.045,.025),.45,wear=.55,rust=.35,grime=.5,gh=.7,edge=.015); painted('sl_yel',(.80,.42,.02),.42,wear=.45,rust=.2,grime=.2,gh=.5,edge=.012); bare('sl_steel',(.30,.30,.30),.40,.85,rust=.35); rubber('sl_hose',grime=.2)
    k=K('slasher'); k.c=(1,1,1,1); M_=lambda m:(setattr(k,'mat',m),setattr(k,'c',(1,1,1,1)))
    M_(red)
    for y in (-.62,.62): k.box(0,y,.58,6.2,.16,.22,.02); k.box(0,y,.50,6.0,.26,.02,.004); k.box(0,y,.80,6.0,.26,.02,.004)
    for x in (-2.7,-.95,.95,2.7):
        k.box(x,0,.0,.18,1.75,.12,.015); [k.box(x,s*.62,.10,.16,.14,.42,.012) for s in (-1,1)]; k.box(x,0,.60,.12,1.2,.14,.01); [k.beam((x,s*.18,.62),(x,s*.60,.14),.07,.07) for s in (-1,1)]; [k.box(x,s*.92,.0,.34,.24,.035,.006) for s in (-1,1)]
    for x in (-2.55,-1.15,1.15,2.55):
        for s in (-1,1): k.beam((x,s*.70,.78),(x,s*1.02,1.72),.13,.09); k.beam((x,s*.70,.60),(x,s*.88,1.15),.06,.16)
    M_('sl_steel')
    for x in (-2.0,-.55,.55,2.0): k.box(x,0,.82,.10,1.36,.05,.008)
    for s in (-1,1): k.box(0,s*.62,.822,5.9,.10,.014,.003)
    k.set((.10,.10,.105),.5)
    for x in (-2.7,-.95,.95,2.7):
        for s in (-1,1):
            for q in (-.05,.05): k.cyl((x+q,s*.92,.035),(x+q,s*.92,.065),.018,seg=6)
    # measuring stop with painted feet
    M_(red); k.box(3.02,0,.55,.08,1.3,.62,.01); k.set((.88,.86,.80),.5); k.box(.0,-.735,.62,5.4,.012,.12)
    for i in range(18): k.set((.05,.05,.05),.5); k.box(2.55-i*.3048,-.744,.62,.016,.006,.12 if i%2==0 else .07)
    # the saw: post, swinging arm, motor, guard, chain bar
    M_(red); k.box(.30,1.02,.0,.34,.34,.05,.008); k.box(.30,1.02,.05,.20,.20,1.10,.015); k.beam((.30,1.02,.45),(.30,.68,.60),.12,.12); [k.box(.30+s*.13,1.02,1.02,.03,.24,.32,.006) for s in (-1,1)]
    k.set((.35,.35,.35),.35,1); k.cyl((.12,1.02,1.22),(.48,1.02,1.22),.045,seg=14)
    A=lambda t,u=0:Vector((.30,1.02-t*math.cos(math.radians(16))+u*math.sin(math.radians(16))*-1,1.22+t*math.sin(math.radians(16))*-1+u*math.cos(math.radians(16))))
    M_('sl_yel'); k.beam(A(-.42),A(.52),.16,.16); k.beam(A(.18,.17),A(.62,.17),.30,.24); k.beam(A(.56,.0),A(.78,.0),.10,.34)
    k.set((.06,.06,.065),.5); k.cyl(A(.40,.17)+Vector((.15,0,0)),A(.40,.17)+Vector((.33,0,0)),.11,seg=18); [k.beam(A(.24+i*.06,.295),A(.265+i*.06,.295),.24,.012) for i in range(6)]
    M_('sl_steel'); a,b=A(.70),A(1.98); k.beam(a,b,.012,.17); k.set((.12,.12,.125),.45,1); k.beam(A(.70,.09),A(1.98,.09),.022,.018); k.beam(A(.70,-.09),A(1.98,-.09),.022,.018); k.cyl(b+Vector((-.011,0,0)),b+Vector((.011,0,0)),.092,seg=20)
    n=22
    for i in range(n): t=.74+i*(1.22/n); [k.beam(A(t,s*.100),A(t+.022,s*.100),.026,.018) for s in (-1,1)]
    # lifting cylinder and hoses
    k.set((.07,.07,.075),.4); k.cyl((.30,1.12,.35),A(-.34,-.05).lerp(Vector((.30,1.12,.35)),.45),.045,seg=12); k.set((.72,.73,.74),.18,1); k.cyl((.30,1.12,.35),A(-.34,-.05),.022,seg=10)
    M_('sl_hose')
    for dx in (-.05,.05): P=[Vector((.30+dx,1.13,.62)),Vector((.30+dx,1.30,.95)),Vector((.30+dx,1.28,1.40)),A(-.1,.25)+Vector((dx,0,0)),A(.2,.25)+Vector((dx,0,0))]; k.tube(P,.014,6)
    # one log on the table, sawn half through, a cut block already off
    k.tex('bark',(1.1,1.0,.92)); r=.27; z=.87+r; k.cyl((-2.75,-.05,z),(.285,-.02,z),r*1.04,r,24,capmat='logend'); k.tex('bark',(1.1,1.0,.92)); k.cyl((.318,-.02,z),(2.55,.02,z),r,r*.95,24,capmat='logend'); 
    k.tex('oak',(1.15,.98,.72)); R=random.Random(2)
    for i in range(4): q=[(.62-.14*i,.0),(.44-.11*i,.05+.03*i),(.18,.10+.025*i),(0,.12+.025*i)]
    k.lathe([(.55,0),(.40,.055),(.20,.12),(0,.15)],.30,-.02,0,18)
    road_v(id,[k.build()],[],parts=False,shelf=768,view=(-1.2,-1.3,.65),ao=.5)
if __name__=='__main__':
    shelf.PAINT[0]=24
    run({'road-flatbed-truck':flat_truck,'road-day-cab-tractor':tractor,'road-flatbed-trailer':trailer,'road-log-loader':loader,'road-slasher-saw':slasher})
