# Corner Cafe: machines, tables, bins (the food is in i_cafefood.py)
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from i_common import *; from i_common import _py
CG=lambda c='#a9bcbe':P('clearglass',c,.05)
def woods(obs):
    for o in obs:
        n=imgcache(o)
        if n=='dark': grain(o,True)
        elif n=='oak': grain(o,False)
def imgcache(o):
    """which wood: by the average colour of its picture"""
    m=o.data.materials[0] if o.data.materials else None
    for n in (m.node_tree.nodes if m and m.use_nodes else []):
        if n.type=='TEX_IMAGE' and n.image and n.outputs[0].links and n.outputs[0].links[0].to_socket.name in('Base Color','A','Color1','B'):
            px=np.array(n.image.pixels[:40000]).reshape(-1,4).mean(0); s=n.image.size[0]
            if s<700: return ''
            return 'dark' if px[0]<.4 and px[0]>px[2]*1.8 else 'oak' if px[0]>.35 and px[0]>px[2]*1.12 else ''
    return ''
def std(id,wood=False):
    def f():
        obs=raw(id)
        if wood: woods(obs)
        # wells of oil, water: the surface you see is enough
        return [one(obs)]
    return f
EQ=dict(size=1024,shelf=512,tris_max=4600,ao_dist=.25)
for id,src,v in (('cafe-fryer','fryer_basic',(-.9,-1.4,.9)),('cafe-pressure-fryer','fryer_pro',(-.9,-1.4,.9)),('cafe-griddle','grill_flat',(-.9,-1.4,.9)),('cafe-char-grill','grill_char',(-.9,-1.4,1.0)),('cafe-double-plancha','grill_pro',(-.9,-1.4,.7)),('cafe-oven','oven_conv',(-.9,-1.4,.7)),('cafe-deck-oven','oven_deck',(-.9,-1.4,.7)),('cafe-sink','sink_basic',(-.9,-1.4,.95)),('cafe-dishwasher','sink_dw',(-.9,-1.4,.9)),('cafe-prep-station','prep_pro',(-.9,-1.4,.8)),('cafe-bin','can_small',(-.9,-1.4,.7)),('cafe-steel-bin','can_big',(-.9,-1.4,.7)),('cafe-trash-press','can_press',(-.9,-1.4,.7)),('cafe-dumpster','dumpster',(-.9,-1.4,.7))):
    thing(id,v,**EQ)(std(src))
thing('cafe-pantry',(-.9,-1.5,.35),**{**EQ,'tris_max':4800})(std('pantry',True))
thing('cafe-two-seat-table',(-.9,-1.4,.7),**{**EQ,'tris_max':1300,'shelf':384})(std('table_2',True))
thing('cafe-four-seat-table',(-.9,-1.4,.7),**{**EQ,'tris_max':2400,'shelf':384})(std('table_4',True))
def stove(src):
    def f():
        obs=raw(src); pot=[o for o in obs if T3([o])>3000]; [slim(o,1500) for o in pot]; r=[o for o in obs if o not in pot]; j=one(r); slim(j,3400); return [one([j,*pot])]
    return f
thing('cafe-range',(-.9,-1.4,1.0),**{**EQ,'tris_max':None})(stove('stove_2')); thing('cafe-four-burner-range',(-.9,-1.4,1.0),**{**EQ,'tris_max':None})(stove('stove_6'))
def glassobs(obs): return [o for o in obs if o.data.materials and alpha_of(o.data.materials[0])<.5]
@thing('cafe-drip-brewer',(-.9,-1.4,.9),**EQ)
def a():
    obs=raw('coffee_drip'); g=glassobs(obs); cof=P('cof','#2a1408',.07); cg=CG('#8b9a9b')
    pots=[o for o in g]; 
    for o in pots: z=box(o)[0][2]; split_z(o,z+.10,cof,cg)
    dead=[o for o in obs if o not in g and any(abs(box(o)[0][2]-box(p)[0][2])<.01 and (box(o)[1]-box(o)[0])[0]<.2 and (box(o)[1]-box(o)[0])[2]<.12 and (box(o)[1]-box(o)[0])[0]>.15 for p in pots)]
    keep=[o for o in obs if o not in dead]; k=S('lids'); k.m('dark','#17181a')
    for p in pots:
        l,h=box(p); c=(l+h)/2; k.turn([(0,h[2]+.012),(.030,h[2]+.010),(.053,h[2]+.002),(.054,h[2]-.008),(0,h[2]-.008)],(float(c[0]),float(c[1]),0),seg=22); k.pipe([(float(c[0]),float(l[1])-.0+.01,h[2]-.03),(float(c[0]),float(l[1])-.045,h[2]-.045),(float(c[0]),float(l[1])-.05,h[2]-.11),(float(c[0]),float(l[1])-.0,h[2]-.15)],.008,8,sub=4)
    # the raw half-ring handles stand inside the pots: these replace them
    keep=[o for o in keep if not((box(o)[1]-box(o)[0])[1]<.02 and (box(o)[1]-box(o)[0])[0]<.15 and box(o)[0][2]>1.0 and (box(o)[1]-box(o)[0])[2]>.05)]
    return [one([*keep,k.build()])]
@thing('cafe-espresso-machine',(-.75,-1.4,.7),**{**EQ,'tris_max':6500})
def a():
    obs=raw('coffee_dual'); k=S('x'); k.m('chrome','#d9dbdd')
    for x in (-.3,0,.3): k.cyl((x-.05,-.285,1.235),(x-.05,-.257,1.235),.011,seg=12); 
    for i in range(7): k.turn([(0,1.350),(.027,1.350),(.030,1.353),(.038,1.405),(.036,1.405),(.028,1.357),(0,1.357)],(-.36+i*.12,.09,0),seg=16,look=lambda i_,j:('ceramic',(.86,.84,.80)))
    M('ceramic',.12); return [one([*obs,k.build()])]
@thing('cafe-blender',(-.8,-1.4,.55),size=512,shelf=384,tris_max=2200,ao_dist=.08)
def a():
    obs=raw('blender_basic'); obs=[o for o in obs if box(o)[0][2]>.915 and (box(o)[1]-box(o)[0])[0]<.4]; g=glassobs(obs); sm=P('smooth','#c9576d',.12); cg=CG(); jug=g[0]; z=box(jug)[0][2]; split_z(jug,z+.23,sm,cg)
    keep=[o for o in obs if not(abs(box(o)[0][2]-(z+.03))<.012 and o is not jug and (box(o)[1]-box(o)[0])[2]>.1)]; keep=[o for o in keep if box(o)[1][2]>.95+.03 or 1]
    kn=[o for o in keep if (box(o)[1]-box(o)[0])[0]<.08]; [rm(o) for o in kn]; keep=[o for o in keep if o not in kn]
    lo,hi=boxes(keep); k=S('x'); k.m('dark','#1b1c1f'); k.pipe([(.10,0,z+.34),(.165,0,z+.32),(.17,0,z+.17),(.095,0,z+.10)],.013,10,sub=5,ratio=.7); k.cyl((0,0,hi[2]-.002),(0,0,hi[2]+.026),.034,.03,20)
    y=lo[1]; k.m('chrome','#d9dbdd'); k.cyl((0,y+.002,lo[2]+.085),(0,y-.018,lo[2]+.085),.034,.031,24); k.m('dark','#0d0e10'); k.box(0,y-.020,lo[2]+.085,.006,.004,.028)
    for x,c in ((-.075,'#3fa35b'),(.075,'#c23b2e')): k.m('satin',c); k.cyl((x,y+.002,lo[2]+.085),(x,y-.010,lo[2]+.085),.013,.012,16)
    k.m('chrome','#c9cbcd'); 
    for i in range(1,8): zz=z+.05+i*.034; r=.079+.026*((zz-z)/.36); k.m('paint','#eef2f2'); k.box(0,-r-.0012,zz,.03 if i%2 else .05,.0012,.0022)
    return [one([*keep,k.build()])]
@thing('cafe-blender-station',(-.9,-1.4,.6),**EQ)
def a():
    obs=raw('blender_pro'); g=glassobs(obs); g.sort(key=lambda o:box(o)[0][0]); cg=CG(); ms=(P('s1','#6b2a5c',.12),P('s2','#e6b9a0',.12)); z=box(g[0])[0][2]
    for o,m in zip(g,ms): split_z(o,z+.21,m,cg)
    keep=[o for o in obs if o in g or not(abs(box(o)[0][2]-(z+.03))<.012 and (box(o)[1]-box(o)[0])[2]>.1)]; return [one(keep)]
@thing('cafe-lounge-table',(-.9,-1.4,.8),size=1024,shelf=512,tris_max=None,ao_dist=.25)
def a():
    marble=PIC+'marble.png'; _py("""
import sys; import numpy as np; from PIL import Image,ImageFilter
rng=np.random.default_rng(4); N=512
def nz(s): a=rng.random((s,s)); return np.asarray(Image.fromarray((a*255).astype('uint8')).resize((N,N),Image.BICUBIC),float)/255
f=sum(nz(s)/2**i for i,s in enumerate((4,8,16,32,64,128))); f=(f-f.min())/(f.max()-f.min()); g=sum(nz(s)/2**i for i,s in enumerate((5,11,23,47,95))); g=(g-g.min())/(g.max()-g.min())
v=np.exp(-((f-.5)/.018)**2)*.75+np.exp(-((g-.55)/.012)**2)*.45; c=np.stack([.93-.05*g-.42*v,.915-.05*g-.42*v,.885-.05*g-.40*v],2); Image.fromarray((np.clip(c,0,1)*255).astype('uint8')).filter(ImageFilter.GaussianBlur(.6)).save(sys.argv[1])""",marble)
    M('marb',.10,img=marble); M('brass',.24,1,var=.06,vs=40); k=S('t'); k.m('brass','#c59a45')
    k.turn([(0,0),(.315,0),(.322,.006),(.318,.016),(.27,.028),(.13,.040),(.092,.060),(.074,.11),(.062,.24),(.060,.40),(.070,.54),(.10,.600),(.17,.622),(.17,.630),(0,.630)],seg=44)
    k.turn([(.500,.632),(.507,.636),(.507,.664),(.500,.668),(.492,.6685)],seg=56)
    top=[[Vector((r*math.cos(a),r*math.sin(a),h)) for a in [i/56*T for i in range(56)]] for r,h in ((.0,.631),(.499,.631),(.501,.634),(.501,.666),(.498,.6695),(.25,.670),(0,.670))]
    k.m('marb'); G=top; n=56
    for i in range(len(G)-1):
        for j in range(n):
            q=[G[i][j],G[i][(j+1)%n],G[i+1][(j+1)%n],G[i+1][j]]; q=[p for x,p in enumerate(q) if all((p-w).length>1e-7 for w in q[:x])]
            if len(q)>2: k.g+=0 if j or i else 1; k.face(q,[(p.x*.95+.5,p.y*.95+.5) for p in q])
    return [k.build(sharp=40)]
@thing('cafe-extinguisher',(-.7,-1.4,.35),size=512,shelf=384,tris_max=None,ao_dist=.08)
def a():
    """the cafe's red bottle, finished: valve, gauge, pin, hose and a label you can read"""
    lab=text([('FIRE',.17,.13,'#ffffff'),('EXTINGUISHER',.10,.27,'#ffffff'),('1  PULL THE PIN',.062,.46,'#1a1a1a'),('2  AIM AT THE BASE',.062,.57,'#1a1a1a'),('3  SQUEEZE',.062,.68,'#1a1a1a'),('4  SWEEP',.062,.79,'#1a1a1a')],512,512,'ext.png',bg='#f4f1e8',extra="d.rectangle([0,0,w,int(h*.35)],fill='#1c1c1e'); d.rectangle([0,int(h*.88),w,h],fill='#b3211b')")
    M('lab',.45,img=lab); M('redp',.24,var=.03,vs=30); k=S('b'); k.m('redp','#b01c18'); k.turn([(0,0),(.060,0),(.069,.004),(.0715,.012),(.072,.03),(.072,.305),(.070,.325),(.063,.346),(.050,.362),(.032,.373),(.022,.378),(.020,.392),(0,.392)],seg=36)
    k.m('dark','#141416'); k.turn([(.0726,.0),(.0745,.002),(.0745,.020),(.0726,.022)],seg=36,close=True)
    n=16; k.m('lab'); a0,a1=math.radians(-90-72),math.radians(-90+72); k.grid([[Vector((.0728*math.cos(a),.0728*math.sin(a),z)) for z in (.085,.265)] for a in [lerp(a0,a1,i/n) for i in range(n+1)]],uv=lambda i,j:(i/n,j))
    k.m('brushed','#c9c2b0'); k.cyl((0,0,.388),(0,0,.412),.017,seg=18); k.box(0,0,.408,.034,.044,.026,.004); k.cyl((0,-.022,.421),(0,-.031,.421),.0155,seg=22); k.m('gloss','#f4f1e8'); k.cyl((0,-.031,.421),(0,-.0318,.421),.0135,seg=22); k.m('satin','#2c8a3e'); k.box(.002,-.0322,.4245,.012,.0006,.005); k.m('satin','#c02a20'); k.box(0,-.0325,.4175,.002,.0006,.009)
    k.m('satin','#161617'); k.pipe([(.0,.018,.438),(0,-.02,.447),(0,-.075,.462),(0,-.105,.462)],[.011,.012,.0115,.009],8,sub=3,ratio=.34); k.pipe([(0,.012,.408),(0,-.03,.404),(0,-.072,.388),(0,-.100,.372)],[.010,.0115,.011,.009],8,sub=3,ratio=.38)
    k.m('chrome','#d8dadb'); k.pipe([(-.024,.004,.440),(.024,.004,.440)],.002,6); k.pipe([(.036+.012*math.cos(a),.004,.440+.012*math.sin(a)) for a in [i/16*T for i in range(16)]],.0016,6,closed=True); k.m('satin','#e2b21e'); k.box(.0,.016,.425,.036,.0025,.012)
    k.m('rubber','#17171a'); k.pipe([(.016,.004,.415),(.055,.004,.420),(.083,.004,.385),(.088,.002,.30),(.087,0,.20)],.0085,10,sub=5); k.m('dark','#101012'); k.turn([(0,-.005),(.0125,-.005),(.0125,.03),(.0145,.032),(.019,.10),(.0165,.10),(.012,.04),(0,.04)],(.087,0,.20),axis=(0,0,-1),seg=18)
    k.m('satin','#8f1613'); k.box(.070,0,.150,.012,.030,.022,.003)
    return [k.build(sharp=42)]
@thing('cafe-street-car',(-1.0,-1.25,.55),size=1024,shelf=512,parts=True,ao_dist=.5)
def a():
    obs=raw('car'); N={o.name.split('.')[0]:o for o in obs}
    for o in obs: 
        if o.name.startswith(('arch','wheel_','plate_')): pass
    old=[o for o in obs if o.name.startswith(('arch','wheel_'))]; [rm(o) for o in old]; obs=[o for o in obs if o not in old]
    gl=next(o for o in obs if o.name.startswith('glass')); gl.data.transform(Matrix.Diagonal((1.020,1,1,1))); setmat(gl,P('win','#0c1216',.05)); k=S('x'); W=1.62
    # windscreen and back window follow the roof line; pillars, seams, handles, lamps
    def bez(p,c,q,t): return ((1-t)**2*p[0]+2*t*(1-t)*c[0]+t*t*q[0],(1-t)**2*p[1]+2*t*(1-t)*c[1]+t*t*q[1])
    for A in (((1.1,0),(.8,.5),(.45,.56)),((-1.05,0),(-.9,.5),(-.55,.56))):
        pts=[bez(*A,t) for t in [.10+.72*i/6 for i in range(7)]]; row=[]
        for i,(y,z) in enumerate(pts):
            y0,z0=pts[max(i-1,0)]; y1,z1=pts[min(i+1,6)]; d=Vector((y1-y0,z1-z0)).normalized(); nn=Vector((d.y,-d.x)); nn=nn if nn.x*(1 if A[0][0]>0 else -1)>0 else -nn; q=(y+nn.x*.058,z+nn.y*.058); w=.70-.05*i/6; row.append([Vector((x*w,q[0]+.25,q[1]+.97)) for x in (-1,-.5,0,.5,1)])
        k.m('gloss','#0c1216'); k.grid(row)
    k.m('dark','#131416')
    for s in (-1,1):
        x=s*(W/2+.012); k.box(x,.30,1.02,.012,.055,.44); 
        for y in (-.52,.30,.98): k.box(s*.9115,y,.52,.004,.008,.40)
        k.m('chrome','#cfd1d3'); [k.rbox((s*.918,y,.86),(.014,.12,.022),.006) for y in (.16,.84)]; k.m('dark','#131416'); k.box(s*.9105,.0,.355,.012,2.0,.06)
    k.m('chrome','#cfd1d3'); [k.box(0,-2.292,.565+i*.033,.84,.012,.010) for i in range(4)]
    low=next(o for o in obs if o.name.startswith('lower'))
    for x in (-1,1):
        for y in (-1.36,1.38): c=S('cut'); c.m('dark','#0b0b0c'); c.cyl((x*.60,y,.40),(x*1.1,y,.40),.392,seg=30); boolean(low,c.build(sharp=40))
    b=one([*obs,k.build(sharp=40)]); ws=[]
    for n,x,y in (('wheel_fl',1,-1.36),('wheel_fr',-1,-1.36),('wheel_rl',1,1.38),('wheel_rr',-1,1.38)):
        a_=S(n+'a'); a_.m('dark','#0b0b0c'); a_.turn([(.392,.908),(.392,.60),(0,.60)],(0,y,.40),axis=(x,0,0),seg=30); arch=a_.build(sharp=40,recalc=False)
        t=K(n)
        with t.at(rz=90): t.tire(0,0,0,.33,.22,side=-1 if x>0 else 1,seg=26,rim=(.80,.81,.83))
        w=t.build(); w.location=(x*.835,y,.33); ws.append(w); b=one([b,arch])
    bpy.context.view_layer.update(); return [b,*ws]
if __name__=='__main__': main('cafe')
