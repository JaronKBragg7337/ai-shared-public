# 3D Printer: the big printer as a model, the printed building parts straight from the page's own bead path, and the brick-by-brick things
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from i_common import *; from i_common import _py
def mats(): M('bead',.94,var=.09,vs=9,bump=.3,bs=60,bd=.006); M('steelx',.35,.85,var=.05,vs=12); M('blk',.5,var=.05,vs=20); M('orange',.4); M('leafy',.6,var=.22,vs=14); M('soil',.95,var=.3,vs=60); M('lamp',.4,emit=1.2); M('brassy',.3,1,var=.05,vs=20); M('plank',.6,var=.25,vs=6,stretch=(1,8,8)); M('cloth',.9,var=.06,vs=20)
def tone(o,col):
    """the page's per-bead light and dark, times the material colour, as our own 'c' colours"""
    me=o.data; a=next((x for x in me.color_attributes if x.name!='c'),None); n=len(me.loops); v=np.ones((n,4),np.float32)
    if a:
        q=np.empty(len(a.data)*4,np.float32); a.data.foreach_get('color',q); q=q.reshape(-1,4)
        if a.domain=='POINT': li=np.empty(n,np.int32); me.loops.foreach_get('vertex_index',li); q=q[li]
        v[:,:3]=np.clip(q[:,:1],.6,1.05)**1.6
    v[:,:3]*=np.array(hx(col)); 
    for x in list(me.color_attributes): me.color_attributes.remove(x)
    c=me.color_attributes.new('c','FLOAT_COLOR','CORNER'); c.data.foreach_set('color',v.reshape(-1)); me.color_attributes.active_color=c; setmat(o,bpy.data.materials['bead']); return o
def part(id,col,rz=0):
    mats(); return move([tone(o,col) for o in raw(id)],rz=rz)
PK=dict(size=1024,shelf=256,normal=False,tris_max=5600,ao_dist=.10)
@thing('printed-planter',(-.7,-1.4,.55),1.06,**PK)
def a():
    o=part('pp_planter','#b5674a'); k=S('p'); k.m('soil','#3a2618'); k.turn([(0,.63),(.30,.625),(.40,.60)],seg=20); r=random.Random(6)
    for i in range(34):
        a_=r.uniform(0,T); q=.30*math.sqrt(r.random()); h=r.uniform(.28,.55); d=Vector((math.cos(a_),math.sin(a_),0)); b=d*q*.6+Vector((0,0,.61)); w=r.uniform(.022,.036); s=Vector((-d.y,d.x,0)); L=r.uniform(.16,.34); k.m('leafy',mix(hx('#3f6b38'),hx('#7fa05a'),r.random())); P=[]
        for j in range(5): t=j/4; c=b+d*L*t*t+Vector((0,0,h*(t-.32*t*t*t))); ww=w*math.sin(math.pi*(.12+.88*t))*(1.1); P.append([c-s*ww,c+Vector((0,0,-ww*.35)),c+s*ww])
        k.grid(P)
    for i in range(7): a_=r.uniform(0,T); q=r.uniform(.05,.24); p=Vector((q*math.cos(a_),q*math.sin(a_),1.10+r.uniform(-.08,.08))); k.m('leafy','#4a7a40'); k.pipe([(p.x*.4,p.y*.4,.62),p],.006,4); k.m('orange',r.choice(['#e8a23a','#d9583a','#f0c75a'])); k.ball(p,(.042,.042,.030),8,5); k.m('soil','#5a3018'); k.ball(p+Vector((0,0,.022)),(.018,.018,.012),6,4)
    f=k.build(sharp=60,recalc=False); f.data.materials; return [one(o,'pot'),f] if 0 else [join(o+[f],'planter')]
@thing('printed-ribbon-fence',(-.6,-1.45,.55),1.05,**PK)
def a(): return part('pp_fence','#d0b384')
@thing('printed-dome',(-.6,-1.45,.45),1.05,**dict(PK,ao_dist=.2))
def a(): return part('pp_dome','#e4ddcf')
@thing('printed-door-arch',(-.7,-1.45,.35),1.05,**dict(PK,ao_dist=.15,tris_max=9000))
def a(): o=part('pp_door','#e4ddcf'); return o
@thing('printed-window-wall',(-.7,-1.45,.35),1.05,**dict(PK,ao_dist=.15,tris_max=9000))
def a(): return part('pp_window','#d0b384')
@thing('printed-stairs',(-.95,-1.3,.6),1.05,**dict(PK,ao_dist=.2))
def a(): return part('pp_stairs','#b9b3a7',180)
@thing('printed-vault',(-.8,-1.35,.45),1.05,**dict(PK,ao_dist=.25))
def a(): return part('pp_vault','#d0b384')
@thing('printed-twist-vase',(-.6,-1.45,.45),1.05,**dict(PK,ao_dist=.15))
def a(): o=part('pp_vase','#b5674a'); return move(o,sc=.5)
@thing('printed-column',(-.6,-1.45,.35),1.05,**PK)
def a(): return part('pp_pillar','#e4ddcf')
S3=1/3
@thing('world-printer',(-.65,-1.4,.45),1.05,size=2048,shelf=448,normal=False,tris_max=8500,ao_dist=.2)
def a():
    """the compact printer, a third of its size, with the page's green layered form half done on the bed and a thread of filament from the spool"""
    mats(); o=raw('pr_machine'); o=kill(o,lambda q,b,n:b[1]<-.1 or (n==2)); spool=[q for q in o if B3(q)[1]>6.2 and B3(q)[0]>2.7]; o=[q for q in o if q not in spool]
    m1={'bed':P('bedm','#3a4a44',.18),'plate':P('platem','#6e8f86',.10)}
    for q in o:
        b=B3(q)
        if tris(q)==12 and b[3]-b[0]>4: setmat(q,m1['plate'] if b[1]>.5 else m1['bed'])
    # carriage (orange) sits part way along: the page's own rest place is the middle
    knot=raw('pr_heroknot'); knot=sorted(knot,key=lambda q:B3(q)[1]); keep=knot[:15]; drop(knot,knot[15:]); K0=one(keep,'knot'); slim(K0,5200); setmat(K0,P('green','#3fbf62',.35)); top=B3(K0)[4]; move([K0],z=.56,y=-.28); top+=.56
    car=[q for q in o if B3(q)[1]>4.0 and B3(q)[4]<6 and B3(q)[3]-B3(q)[0]<6.4]; body=[q for q in o if q not in car]
    lowest=min(B3(q)[1] for q in car); dz=(top+.02)-lowest; move(car,z=dz)
    k=S('fil'); k.m('blk','#1b1c1e'); hx_=[B3(q) for q in car if abs((B3(q)[0]+B3(q)[3])/2)<.2 and B3(q)[3]-B3(q)[0]<.8]; hz=max(b[4] for b in hx_); hy=-sum((b[2]+b[5])/2 for b in hx_)/len(hx_)
    k.m('orange','#39c063'); k.pipe([(2.95,1.95,6.75),(2.3,1.6,7.35),(1.2,.9,6.6),(.25,hy+.2,hz+.9),(0,hy,hz)],.022,6,sub=6); f=k.build()
    bd=one(body+car+spool+[K0,f],'body'); return [move([bd],sc=S3)[0]]
@thing('printed-market-stall',(-.7,-1.4,.5),1.05,size=1024,shelf=384,normal=False,ao_dist=.3)
def a():
    mats(); o=raw('pr_stall'); k=S('g'); k.m('plank','#4a2c1a'); k.box(0,0,.12,2.30,.96,.50); r=random.Random(2)
    for x,c in ((-.80,'#c8452e'),(-.27,'#e2a83a'),(.27,'#6f9a48'),(.80,'#d8763a')):
        k.m('plank','#a87a48'); 
        for y0,y1 in ((-.40,-.36),(.02,.06)): k.box(x,(y0+y1)/2,.64,.46,.04,.13)
        for sx in (-1,1): k.box(x+sx*.21,-.17,.64,.04,.42,.13)
        k.m('orange',c)
        for i in range(4):
            for j in range(3): k.ball((x-.135+i*.09,-.29+j*.12,.70+(.012 if (i+j)%2 else 0)),.050,8,6)
    return [one(o+[k.build()])]
@thing('printed-cottage',(-.7,-1.4,.5),1.05,size=2048,shelf=512,ao_dist=.3)
def a():
    mats(); o=raw('pr_cottage')
    for q in o:
        if alpha_of(q.data.materials[0])<.9: setmat(q,P('win','#8fc7dd',.12))
    k=S('g'); k.m('plank','#c9b083'); k.box(0,0,0,2.70,2.10,1.90); k.m('plank','#3a2216')
    for x in (-.78,.78): k.pipe([(x+.225*math.cos(a_),-1.225,1.15+.225*math.sin(a_)) for a_ in [i/20*T for i in range(20)]],.026,6,closed=True); k.box(x,-1.224,.93,.028,.024,.44); k.box(x,-1.224,1.136,.44,.024,.028)
    k.m('brassy','#caa45a'); k.ball((.20,-1.275,1.00),.032,10,7); return [one(o+[k.build()])]
@thing('printed-boat',(-.8,-1.35,.5),1.05,size=1024,shelf=512,tris_max=9500,ao_dist=.2)
def a():
    mats(); o=raw('pr_boat'); o=kill(o,lambda q,b,n:n==12 and b[1]>.95 and b[3]-b[0]<.06)
    k=S('hull'); k.m('plank','#4a2a18'); P_=[]   # an inner skin so the hull is closed between the beads
    for r in range(7):
        t=r/6; row=[]
        for sd in (-1,1):
            q_=[]
            for i in range(17): q=-1+i/8; full=max(0,1-q*q)**.58; w=(.08+t*.58-.02)*full; q_.append((q*1.50,sd*w,.08+t*.58+.2*abs(q)**2.7))
            row.append(q_)
        P_.append(row)
    for sd in (0,1): k.grid([P_[r][sd] for r in range(7)]); k.grid([[(x,y*.93,z+.02) for x,y,z in P_[r][sd]] for r in range(7)])
    k.grid([P_[0][0],P_[0][1]]); k.m('plank','#8a5c36'); [k.box(x,0,.17,.16,.62*(1-(x/1.7)**2),.025) for x in (-.9,-.6,-.3,0,.3,.6,.9)]
    k.m('plank','#4a2c1a'); k.cyl((.12,0,.10),(.12,0,2.62),.045,.03,10); k.pipe([(.12,-.02,1.02),(1.25,-.10,1.08)],.026,8); k.m('cloth','#efe4c8'); W_=[]
    for i in range(9):
        t=i/8; z=1.10+1.42*t; L=1.10*(1-t)**.85; W_.append([(.14+L*u,-.03-.16*math.sin(math.pi*u)*(1-t*.6),z-.02*u) for u in [j/7 for j in range(8)]])
    k.grid(W_); k.m('cloth','#c2543a'); k.grid([[(p[0],p[1]-.004,p[2]) for p in W_[i]] for i in (3,4)]); k.m('cloth','#d8a23a'); k.grid([[(.12,0,2.60),(.12,0,2.48)],[(-.14,-.03,2.57),(-.14,-.03,2.51)],[(-.36,.0,2.54),(-.36,.0,2.54)]])
    k.m('blk','#c9b48a'); k.pipe([(.12,0,2.56),(-1.50,0,.92)],.006,4); k.pipe([(.12,0,2.56),(1.50,0,.92)],.006,4); return [one(o+[k.build(sharp=50,recalc=False)])]
@thing('printed-cart',(-.75,-1.35,.6),1.05,size=1024,shelf=384,normal=False,tris_max=5600,ao_dist=.2)
def a():
    mats(); o=raw('pr_cart'); o=kill(o,lambda q,b,n:b[3]>1.3 or n>=100); k=S('g'); k.m('plank','#3d2415'); k.box(0,0,.56,2.12,.98,.26); [k.box(0,s*.6,.72,2.28,.05,.56) for s in (-1,1)]; [k.box(s*1.12,0,.72,.06,1.24,.56) for s in (-1,1)]
    for x in (-.78,.78):
        k.m('steelx','#7f8a86'); k.cyl((x,-.84,.34),(x,.84,.34),.035,.035,12); k.m('plank','#4a2c1a'); [k.box(x,s*.42,.33,.10,.09,.25) for s in (-1,1)]
        for s in (-1,1):
            c=(x,s*.74,.34); k.m('plank','#6b3f25'); k.turn([(.27,-.055),(.34,-.055),(.34,.055),(.27,.055)],c,axis=(0,1,0),seg=28,close=True); k.m('plank','#8a5834'); k.turn([(0,-.075),(.075,-.075),(.075,.075),(0,.075)],c,axis=(0,1,0),seg=14)
            for i in range(8): a_=i/8*T; k.beam((c[0]+.05*math.cos(a_),c[1],c[2]+.05*math.sin(a_)),(c[0]+.29*math.cos(a_),c[1],c[2]+.29*math.sin(a_)),.045)
            k.m('steelx','#7f8a86'); k.turn([(.342,-.045),(.350,-.045),(.350,.045),(.342,.045)],c,axis=(0,1,0),seg=28,close=True)
    k.m('plank','#6b3f25'); [k.pipe([(1.05,s*.30,.66),(1.7,s*.30,.80),(2.15,s*.26,1.02)],.030,8,sub=3) for s in (-1,1)]; k.cyl((2.12,-.36,1.01),(2.12,.36,1.01),.028,.028,10); r=random.Random(9)
    for i in range(26): k.m('leafy',r.choice(['#d98a2e','#c96a24','#e0a23c'])); k.ball((r.uniform(-.92,.92),r.uniform(-.42,.42),1.16+r.uniform(-.03,.07)),(.13,.13,.105),10,7) 
    k.m('soil','#6a4a28'); k.box(0,0,.82,2.14,1.14,.28); return [one(o+[k.build()])]
def tank(k,x,col,txt,fn):
    k.m('satin',col); R=.52; k.turn([(0,-.88),(.30,-.86),(.46,-.80),(R,-.68),(R,.68),(.46,.80),(.30,.86),(0,.88)],(0,x,.72),axis=(1,0,0),seg=32)
    k.m('steelx','#8c9693'); [k.turn([(R+.002,-.045),(R+.030,-.045),(R+.030,.045),(R+.002,.045)],(s*.46,x,.72),axis=(1,0,0),seg=32,close=True) for s in (-1,1)]
    k.m('blk','#26282b')
    for s in (-1,1): k.box(s*.46,x,0,.12,.90,.08); [k.beam((s*.46,x+q*.38,.06),(s*.46,x+q*.40,.42),.09) for q in (-1,1)]
    k.m('brassy','#c9983e'); k.turn([(0,0),(.095,0),(.095,.05),(.06,.07),(.06,.18),(.08,.20),(.08,.24),(0,.24)],(0,x,1.22),seg=18); k.m('orange','#c33a22'); k.pipe([(.13*math.cos(a_),x+.13*math.sin(a_),1.49) for a_ in [i/18*T for i in range(18)]],.016,6,closed=True); [k.beam((-.12*math.cos(a_),x-.12*math.sin(a_),1.49),(.12*math.cos(a_),x+.12*math.sin(a_),1.49),.018) for a_ in (0,T/4)]
    f=text([(txt,.52,.5,None)],700,240,fn,bg='#f4efe2',fg='#1f2a30',font='arialbd.ttf',extra="d.rectangle([10,10,w-10,h-10],outline=(31,42,48),width=8)"); m='t_'+fn[:4]; M(m,.5,img=f); k.m(m); g=[math.radians(-28+56*i/6) for i in range(7)]
    return m,g,R
@thing('printed-fuel-tanks',(-.75,-1.35,.6),1.05,size=1024,shelf=512,ao_dist=.2)
def a():
    mats(); k=S('b')
    for y,c,t,f in ((-.62,'#e0a020','FUEL GAS','gas_.png'),(.62,'#7fcde8','HYDROGEN','hyd_.png')):
        m,g,R=tank(k,y,c,t,f); G=[[(x,y-math.cos(q-.35)*(R+.003),.72+math.sin(q-.35+.0)*(R+.003)) for x in (-.34,.34)] for q in [math.radians(-8+ i*42/6)+.35 for i in range(7)]]; k.m(m); k.grid(G,uv=lambda i,j:(j,i/6))
    k.m('steelx','#8c9693'); k.pipe([(-.86,-.62,.72),(-1.05,-.62,.72),(-1.05,-.2,.72),(-1.05,.2,.72),(-1.05,.62,.72),(-.86,.62,.72)],.028,10); k.m('brassy','#c9983e'); k.turn([(.0,-.07),(.055,-.07),(.055,.07),(0,.07)],(-1.05,0,.72),axis=(0,1,0),seg=6); return [k.build(sharp=40)]
@thing('printed-battery',(-.65,-1.4,.65),1.05,size=1024,shelf=512,ao_dist=.15)
def a():
    """battery and wire together: the wire runs from the battery to a lamp"""
    mats(); k=S('b'); k.m('satin','#2446a8'); k.rbox((0,0,.43),(1.5,.90,.74),.05,3); k.m('satin','#19306f'); k.rbox((0,0,.77),(1.52,.92,.10),.03,2); k.rbox((0,0,.06),(1.52,.92,.12),.03,2)
    for i in range(6): x=-.68+i*.05; k.rbox((x,-.452,.42),(.022,.02,.52),.008,1); k.rbox((-x,-.452,.42),(.022,.02,.52),.008,1)
    f=text([('BATTERY',.20,.84,'#f4efe2')],640,420,'bat.png',bg='#2446a8',extra="d.polygon([(350,30),(210,200),(300,200),(250,330),(430,140),(330,140),(390,30)],fill=(255,205,70)); d.text((70,60),'+',font=ImageFont.truetype('C:/Windows/Fonts/arialbd.ttf',110),fill='white'); d.text((510,60),'-',font=ImageFont.truetype('C:/Windows/Fonts/arialbd.ttf',110),fill='white')"); M('bat',.45,img=f); k.m('bat'); k.face([(-.38,-.452,.16),(.38,-.452,.16),(.38,-.452,.66),(-.38,-.452,.66)],[(0,0),(1,0),(1,1),(0,1)])
    for s,c in ((-1,'#c33a22'),(1,'#1d1e22')): k.m('orange',c); k.turn([(.125,.82),(.15,.82),(.15,.85),(.125,.86)],(s*.42,0,0),seg=22,close=True); k.m('brassy','#caa45a'); k.turn([(0,.82),(.105,.82),(.10,.94),(.085,.96),(0,.96)],(s*.42,0,0),seg=20)
    k.m('satin','#19306f'); k.pipe([(-.20,.0,.82),(-.20,.0,.92),(.20,.0,.92),(.20,.0,.82)],.022,8)
    # wires and a lamp
    k.m('orange','#2f62d8'); k.pipe([(-.42,0,.95),(-.44,-.18,1.02),(-.52,-.50,.80),(-.60,-.66,.25),(-.30,-.80,.03),(.10,-.76,.03),(.33,-.74,.04)],.024,8,sub=5); k.m('orange','#26282d'); k.pipe([(.42,0,.95),(.46,-.18,1.02),(.60,-.52,.78),(.72,-.70,.25),(.70,-.80,.04),(.62,-.78,.04)],.024,8,sub=5)
    k.m('brassy','#caa45a'); [k.turn([(0,-.03),(.05,-.03),(.05,.03),(0,.03)],(s*.42,0,.955),axis=(0,1,0),seg=14) for s in (-1,1)]; k.m('plank','#7a4f30'); k.rbox((.48,-.78,.03),(.34,.26,.06),.012,1); k.m('brassy','#caa45a'); k.turn([(0,.06),(.075,.06),(.075,.10),(.05,.11),(.05,.17),(0,.17)],(.48,-.78,0),seg=18); k.m('lamp','#ffd98a'); k.turn([(.045,.165),(.055,.20),(.095,.27),(.105,.32),(.09,.375),(.05,.41),(0,.42)],(.48,-.78,0),seg=18,sub=2); return [k.build(sharp=40)]
if __name__=='__main__': main('print')
