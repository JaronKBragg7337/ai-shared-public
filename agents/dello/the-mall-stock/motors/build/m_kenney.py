# Kenney (kenney.nl, CC0) toy pieces the mall does not have yet: single toy cars, and little scenes put together from the loose pieces
from m_common import *
from m_modkit import label
shelf.PAINT[0]=4; KN='C:/Users/lilli/Projects/heartbeat-observatory/render/assets/kenney/'; KIT=dict(c='car-kit',b='city-kit-commercial',s='city-kit-suburban',r='city-kit-roads',f='furniture-kit',u='retro-urban-kit')
def tidy(obs):
    for o in obs:
        for m in o.data.materials:
            if m and m.use_nodes and not m.get('done'):
                for n in m.node_tree.nodes:
                    if n.type=='BSDF_PRINCIPLED':
                        if not n.inputs['Metallic'].links: n.inputs['Metallic'].default_value=0
                        if not n.inputs['Roughness'].links: n.inputs['Roughness'].default_value=.5
def relit(obs):
    """the park kit is saved as 'needs no light': give it a normal surface with the same picture"""
    for o in obs:
        for m in o.data.materials:
            if not m or any(n.type=='BSDF_PRINCIPLED' for n in m.node_tree.nodes): continue
            nt=m.node_tree; t=next((n for n in nt.nodes if n.type=='TEX_IMAGE'),None); out=next(n for n in nt.nodes if n.type=='OUTPUT_MATERIAL'); b=nt.nodes.new('ShaderNodeBsdfPrincipled'); b.inputs['Roughness'].default_value=.8
            if t: nt.links.new(t.outputs[0],b.inputs['Base Color']); m.name.startswith('tree') and nt.links.new(t.outputs[1],b.inputs['Alpha'])
            nt.links.new(b.outputs[0],out.inputs[0])
def piece(kit,name,x=0,y=0,rz=0,z=0,s=1,pin=None):
    """one kit piece, centred on x,y, standing on z, front to -Y, turned rz degrees"""
    o=load(KN+KIT[kit]+'/'+name+'.glb'); clean(o); bake_in(o); lo,hi=bounds(o); M=Matrix.Translation((x,y,z))@Matrix.Rotation(math.radians(rz),4,'Z')@Matrix.Scale(s,4)@Matrix.Translation((-(lo[0]+hi[0])/2,-(lo[1]+hi[1])/2,-lo[2])); [q.data.transform(M) for q in o]; bpy.context.view_layer.update(); relit(o); tidy(o); return o
def toy(kit,name,L,rz=0,**kw):
    def f(id): o=piece(kit,name,rz=rz); lo,hi=bounds(o); scale_all(o,L/float(max(hi-lo))); bake_in(o); finish(id,o,size=512,shelf=384,ao=.5,ao_dist=.03,view=kw.pop('view',(-1.2,-1.4,.7)),**kw)
    return f
def scene(items,base,scale,name=None,**kw):
    def f(id):
        obs=[]
        for it in items: obs+=piece(*it[:2],**it[2])
        b=base(); obs+=b; scale_all(obs,scale); bake_in(obs); rk_materials(); print('NOTE',id,sum(tris(o) for o in obs)); kw_=dict(size=1024,shelf=512,ao=.55,ao_dist=.03,view=(-.9,-1.5,1.0)); kw_.update(kw); finish(id,obs,**kw_)
    return f
P=lambda k,n,x=0,y=0,rz=0,**kw:(k,n,dict(x=x,y=y,rz=rz,**kw))
def room(wall,floor,W=3.0,D=2.4,H=1.28,band=None):
    """a dollhouse room: floor, back wall, left wall, skirting; the front and right side stay open"""
    def f():
        k=K('room'); t=.06; k.tex('oak',(1.0,1.0,1.0)); k.box(0,0,-.10,W+2*t,D+2*t,.06,.012); 
        if floor=='tile':
            for i in range(10):
                for j in range(8): k.set((.80,.82,.80) if (i+j)%2 else (.28,.42,.44),.35); k.box(-W/2+(i+.5)*W/10,-D/2+(j+.5)*D/8,-.045,W/10,D/8,.045,skip='-x,+x,-z')
        else:
            k.tex('parquet' if floor=='parquet' else 'plank',(1.15,1.05,.95)); k.box(0,0,-.045,W,D,.045)
        k.set(wall,.85); k.box(0,D/2+t/2,-.04,W+2*t,t,H+.04); k.box(-W/2-t/2,0,-.04,t,D,H+.04)
        if band: k.set(band,.8); k.box(0,D/2-.004,.0,W,.012,.46); k.box(-W/2+.004,0,.0,.012,D,.46)
        k.set((.90,.88,.82),.5); k.box(0,D/2-.010,0,W,.025,.07); k.box(-W/2+.010,0,0,.025,D,.07); 
        if band: k.box(0,D/2-.010,.46,W,.028,.025); k.box(-W/2+.010,0,.46,.028,D,.025)
        k.box(0,D/2+t/2,H,W+2*t+.02,t+.02,.03,.005); k.box(-W/2-t/2,0,H,t+.02,D,.03,.005); k.set((.62,.80,.92),.15); k.box(-W/2+.002,-.30,.55,.02,.62,.50); k.set((.92,.90,.85),.5)
        [k.box(-W/2+.012,-.30+q,.53,.035,.035,.54) for q in (-.32,0,.32)]; [k.box(-W/2+.012,-.30,z,.035,.67,.035) for z in (.53,.79,1.05)]; return [k.build()]
    return f
def city_base():
    k=K('b'); k.tex('oak'); k.box(0,0,-.30,9.0,7.0,.22,.05); k.set((.105,.108,.115),.9); k.box(0,0,-.085,8.7,6.7,.05); k.set((.62,.61,.58),.85)
    for x in (-2.45,2.45):
        for y in (-1.75,1.75): k.box(x,y,-.04,3.7,2.95,.05,.02)
    k.set((.85,.80,.55),.7)
    for i in range(14): x=-4.0+i*.62; abs(x)>.62 and k.box(x,0,-.036,.30,.05,.006)
    for i in range(11): y=-3.0+i*.6; abs(y)>.35 and k.box(0,y,-.036,.05,.30,.006)
    k.set((.88,.88,.86),.7); [k.box(s*.95,-.22+j*.11,-.036,.30,.055,.006) for s in (-1,1) for j in range(5)]
    return [k.build()]
def street_base():
    k=K('b'); k.tex('oak'); k.box(0,0,-.24,6.6,4.6,.18,.04); k.set((.125,.27,.075),.95); k.box(0,0,-.07,6.3,4.3,.07); k.set((.115,.118,.125),.9); k.box(0,-.10,-.02,6.3,.80,.025); k.set((.64,.63,.60),.85); [k.box(0,y,-.02,6.3,.16,.04,.01) for y in (.40,-.60)]; k.set((.85,.80,.55),.7); [k.box(-2.9+i*.64,-.10,.004,.30,.03,.004) for i in range(10)]
    k.set((.55,.54,.52),.85); [k.box(x,.72,-.006,.30,.52,.012) for x in (-1.45,.62,2.70)]; [k.box(x,-.92,-.006,.30,.52,.012) for x in (-2.55,-.45,1.62)]; return [k.build()]
def road_base():
    k=K('b'); k.tex('oak'); k.box(0,0,-.075,2.7,1.5,.055,.012); k.set((.125,.27,.075),.95); k.box(0,0,-.022,2.6,1.4,.022); k.set((.095,.098,.105),.9); k.box(0,0,-.006,2.6,.62,.012); k.set((.86,.80,.50),.7); [k.box(-1.15+i*.255,0,.005,.13,.018,.003) for i in range(10)]; k.set((.88,.88,.86),.7); [k.box(0,s*.285,.005,2.6,.014,.003) for s in (-1,1)]; return [k.build()]
def park_base():
    k=K('b'); k.tex('oak'); k.lathe([(0,-.17),(2.10,-.17),(2.14,-.13),(2.14,-.05),(2.08,-.045)],seg=48); k.set((.135,.29,.080),.95); k.lathe([(2.08,-.045),(2.04,0),(0,.0)],seg=48); k.set((.66,.56,.40),.95); n=14
    for i in range(n): a,b=[-2.0+4.0*q/n for q in (i,i+1)]; f=lambda x:.42*math.sin(x*1.3)-.25; k.poly([(a,f(a)-.24,.012),(b,f(b)-.24,.012),(b,f(b)+.24,.012),(a,f(a)+.24,.012)],toward=(0,0,9))
    return [k.build()]
if __name__=='__main__':
    run({'toy-ambulance':toy('c','ambulance',.18),'toy-police-car':toy('c','police',.16),'toy-garbage-truck':toy('c','garbage-truck',.21),'toy-flatbed':toy('c','truck-flat',.17),'toy-digger':toy('c','tractor-shovel',.15),'toy-future-racer':toy('c','race-future',.16),'toy-van':toy('c','van',.16),
     'toy-city-block':scene([P('b','building-skyscraper-a',-3.2,1.75,s=1.28),P('b','building-skyscraper-e',-1.55,1.95,s=1.28),P('b','building-skyscraper-c',1.55,1.75,s=1.28),P('b','building-a',3.5,1.95,s=1.42),P('b','building-c',-3.5,-1.45,s=1.42),P('b','building-b',-1.75,-1.45,s=1.42),P('b','building-e',1.85,-1.45,s=1.42),P('b','building-d',3.62,-1.45,s=1.42),P('s','tree-small',.95,-2.9),P('s','tree-small',4.0,-2.9),P('s','tree-large',-1.1,-2.6),P('s','tree-small',-4.0,2.9),P('s','tree-large',2.6,1.0)],city_base,.05,tris_max=11000,ao_dist=.035,view=(-.9,-1.5,.95)),
     'toy-suburb':scene([P('s','building-type-h',-2.25,1.42),P('s','building-type-k',-.25,1.45),P('s','building-type-m',1.75,1.42),P('s','building-type-g',-1.75,-1.62,180),P('s','building-type-i',.35,-1.62,180),P('s','building-type-c',2.35,-1.62,180),*[P('s','tree-large',x,y) for x,y in ((-1.2,1.75),(.55,1.80),(2.85,1.75),(-2.95,-1.55),(-.55,-1.75))],*[P('s','tree-small',x,y) for x,y in ((-3.0,.75),(.95,.72),(1.25,-1.0),(-.95,-1.05))],P('s','planter',-.25,.68),P('c','sedan',-1.6,-.28,90,s=.17),P('c','van',1.5,.10,-90,s=.17)],street_base,.062,tris_max=11000,ao_dist=.035,view=(-.8,-1.5,1.1)),
     'toy-road-set':scene([P('r','sign-highway-detailed',.55,.46,90),P('r','light-curved-double',-.95,-.52,0),P('r','light-square',.95,-.56,180),P('r','road-sign-stop',-.45,-.44,90),P('r','road-sign-warning',.30,-.44,90),P('r','road-sign-street',-1.12,.42),P('r','construction-barrier',-.55,.16,0),P('r','construction-barrier',-.55,-.16,0),P('r','construction-light',-.55,.0),*[P('r','construction-cone',x,y) for x,y in ((-.30,.20),(-.10,.16),(.10,.12))],P('r','construction-fence',-.20,.52,90),P('r','construction-fence',-.62,.52,90),P('r','dumpster',1.05,.50,90),P('r','electricity-pole',-.56,-.62,0),P('r','electricity-pole',.02,-.62,0),P('c','taxi',.75,-.14,90,s=.085)],road_base,.14,tris_max=8000,ao_dist=.02,view=(-.9,-1.5,.9)),
     'toy-room-living':scene([P('f','rugrounded',.05,-.25),P('f','loungesofa',.10,.92),P('f','pillowblue',-.18,.86,0,z=.24),P('f','loungechair',1.05,-.15,-90),P('f','tablecoffee',.05,-.18),P('f','books',.20,-.18,20,z=.23),P('f','plantsmall2',-.10,-.16,0,z=.23),P('f','sidetable',-1.28,-.20,90),P('f','televisionvintage',-1.28,-.20,90,z=.38),P('f','bookcaseopen',1.02,1.04),P('f','lamproundfloor',-.62,1.00),P('f','pottedplant',-1.22,.95),P('f','radio',.95,1.04,0,z=.88,s=.8)],room((.62,.50,.36),'parquet',band=(.32,.20,.12)),.10,view=(1.0,-1.45,.95)),
     'toy-room-bedroom':scene([P('f','beddouble',.05,.60),P('f','sidetabledrawers',.98,1.05),P('f','lampsquaretable',.98,1.05,0,z=.38),P('f','sidetable',-.80,1.05),P('f','plantsmall1',-.90,1.05,0,z=.38),P('f','rugsquare',.05,-.45),P('f','bookcaseclosedwide',-1.32,.30,90) if 0 else P('f','bookcaseclosed',-1.34,.55,90),P('f','loungechairrelax',.98,-.45,-60),P('f','bear',-.95,-.70,40),P('f','coatrackstanding',-1.25,-.98),P('f','speakersmall',1.22,1.05,0,z=.0)],room((.46,.56,.66),'plank',band=(.80,.80,.78)),.10,view=(1.0,-1.45,.95)),
     'toy-room-bathroom':scene([P('f','bathtub',-.15,.86),P('f','showerround',1.15,.86),P('f','toilet',-1.22,.62,90),P('f','washer',-1.26,-.32,90),P('f','dryer',-1.26,-.76,90),P('f','ruground',.10,-.25,s=.85),P('f','trashcan',-1.28,.18,90,s=.7),P('f','plantsmall3',-1.26,-.76,0,z=.47),P('f','bench',.95,-.35,-90),P('f','cardboardboxopen',.80,-.95,15,s=.8)],room((.70,.78,.76),'tile',band=(.86,.88,.86)),.10,view=(1.0,-1.45,.95)),
     'toy-room-study':scene([P('f','rugrectangle',.10,-.15),P('f','desk',.15,.95),P('f','computerscreen',.05,1.04,0,z=.38),P('f','computerkeyboard',.05,.86,0,z=.38),P('f','computermouse',.28,.86,0,z=.38),P('f','lampsquaretable',.42,1.02,0,z=.38),P('f','chairdesk',.10,.50,180),P('f','bookcaseopen',-.66,1.04),P('f','bookcaseclosed',-1.10,1.04),P('f','bookcaseopenlow',1.02,1.04),P('f','radio',1.02,1.04,0,z=.40),P('f','loungedesignchair',.95,-.30,-90),P('f','cardboardboxclosed',-1.25,-.90,12),P('f','cardboardboxopen',-.92,-.96,-20),P('f','pottedplant',1.32,.98,s=.9) if 0 else P('f','pottedplant',-1.24,.42,s=.9)],room((.34,.42,.36),'parquet',band=(.25,.17,.11)),.10,view=(1.0,-1.45,.95)),
     'toy-tower':toy('b','building-skyscraper-d',.30),'toy-corner-building':toy('b','building-n',.22),'toy-house-porch':toy('s','building-type-t',.16),'toy-house-wide':toy('s','building-type-b',.18),
     'toy-park':scene([P('u','tree-park-large',-1.10,.95),P('u','tree-park-pine-large',1.05,1.0),P('u','tree-park-large',1.25,-1.15,40,s=.8),P('u','tree-shrub',-.10,1.35,s=.7),P('u','tree-shrub',-1.45,-1.15,s=.6),P('u','detail-bench',-.35,.42,0),P('u','detail-bench',.55,-1.02,180),P('u','detail-dumpster-closed',1.62,.10,-90,s=.6)],park_base,.07,alpha=True)})
