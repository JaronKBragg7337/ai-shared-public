# The Seam Room: pieces cut out of its rooms (src/seam.mjs), tidied, given the sides the walls used to hide. Never anything of the creature or pets.
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from i_common import *; from i_common import _py
def flat_basic(o): return o.data.materials[0].name.startswith('MeshBasic') and tris(o)<=100
def tiles(out='tiles.png',w=760,h=640,r=16): return text([],w,h,out,bg='#cfc7b6',extra="""
import random as R; R.seed(2); bh=40; bw=95
for j in range(h//bh+1):
    for i in range(-1,w//bw+2):
        x=i*bw+(j%2)*bw//2; c=R.randint(232,246); d.rounded_rectangle([x+2,j*bh+2,x+bw-2,j*bh+bh-2],4,fill=(c,c-4,c-12)); d.line([(x+6,j*bh+5),(x+bw-7,j*bh+5)],fill=(252,250,244),width=2)
""")
def mats(): M('walnut',.42,var=.28,vs=7,stretch=(1,8,8)); M('walnutz',.42,var=.28,vs=7,stretch=(8,8,1)); M('cream',.55,var=.03,vs=9); M('ssteel',.32,.85,var=.05,vs=12); M('blk',.45,var=.05,vs=20); M('lamp',.4,emit=1.3); M('cloth',.92,var=.10,vs=30); M('brassy',.28,1,var=.05,vs=20)
# ---------------------------------------------------------------- the music studio
@thing('seam-mixing-desk',(-.6,-1.35,.95),1.08,size=2048,shelf=640,tris_max=8200,ao_dist=.25)
def a():
    o=raw('sr_desk'); o=kill(o,lambda q,b,n:q.name.startswith('studio-foam') or (n==2 and b[4]-b[1]<.01 and b[3]-b[0]>1.5)); o=trim(o,-8.27,0,16.2,-5.6,1.45,18.0); glow(o,['#ff7a2a','#38c86a','#e8b030'],1.0)
    for q in o:
        if q.name.startswith('studio-pads'): slim(q,500)
        elif tris(q)>1000: slim(q,int(tris(q)*.62))
    return [one(at3(o,-7,17.2,180))]
@thing('seam-studio-couch',(-.45,-1.5,.45),1.08,size=2048,shelf=640,tris_max=None,ao_dist=.3)
def a():
    mats(); o=raw('sr_couch'); o=kill(o,lambda q,b,n:(n<=3) and b[3]-b[0]>2 or (n==30)); neon=[q for q in o if q.name.startswith('zone-i') and tris(q)==2]
    for q in o:
        if q.name.startswith('studio-diff'):
            bm=bmesh.new(); bm.from_mesh(q.data); bmesh.ops.delete(bm,geom=[f for f in bm.faces if f.normal.y>.7 or (abs(f.normal.z)<.1 and abs(f.normal.x)>.9 and f.calc_area()<.0012)],context='FACES'); bm.to_mesh(q.data); bm.free()
        elif tris(q)>3000: slim(q,1500)
        elif tris(q)>500: slim(q,150)
    k=S('wall'); W=2.24; k.m('walnutz','#3a2417'); k.rbox((-6.6,-11.99+.03,1.32),(W,.05,2.64),.01,1)
    for i in range(20): k.m('walnutz',mix(hx('#5c3a24'),hx('#4a2d1b'),(i*7%5)/5)); k.box(-6.6+(i-9.5)*W/20,-11.99-.004,.02,W/20-.018,.022,2.60)
    k.m('blk','#0d0a0a'); k.rbox((-6.6,-12.035,2.24),(1.56,.035,.54),.012,1); w=k.build(sharp=40)
    o=trim([q for q in o],-7.75,0,11.8,-5.45,2.7,13.2); move([q for q in o if q in neon],y=-.045); move([q for q in o if q.name.startswith('studio-diff')],y=-.02); move([q for q in o if q not in neon and not q.name.startswith('studio-diff')],y=-.03)
    return [one(at3(o,-6.6,12.4)+at3([w],-6.6,12.4))]
@thing('seam-guitar-on-stand',(-.5,-1.5,.35),1.08,size=1024,shelf=512,ao_dist=.12)
def a(): o=raw('sr_guitar'); o=kill(o,lambda q,b,n:q.name.startswith('studio-foam')); return [one(at3(o,-7.86,14.3,-90))]
@thing('seam-record-cabinet',(-.55,-1.4,.7),1.05,size=2048,shelf=512,ao_dist=.2)
def a():
    mats(); o=raw('sr_credenza'); o=kill(o,lambda q,b,n:q.name.startswith('studio-foam')); o=trim(o,-5.06,0,13.1,-4.6,1.0,15.5); k=S('back'); k.m('walnut','#4a2c1a'); k.box(-4.61,-14.3,.10,.02,2.19,.52); k.box(-4.815,-14.3,.10,.40,2.18,.02); b=k.build(); return [one(at3(o+[b],-4.8,14.3,90))]
@thing('seam-singers-corner',(-.7,-1.5,.35),1.05,size=1024,shelf=384,tris_max=2600,ao_dist=.12)
def a():
    o=raw('sr_mic'); o=kill(o,lambda q,b,n:b[1]>1.75 or flat_basic(q)); o=trim(o,-8,0,19.3,-6.2,1.80,20.7); k=S('pop'); mats(); k.m('blk','#26262a'); k.turn([(0,0),(.066,0),(.066,.006),(0,.006)],(-6.62,-19.917,1.60),axis=(0,-1,0),seg=20); return [one(at3(o+[k.build()],-7.05,20,205))]
# ---------------------------------------------------------------- the garage
@thing('seam-garage-workbench',(-.55,-1.4,.6),1.05,size=2048,shelf=640,tris_max=4600,ao_dist=.2)
def a():
    mats(); o=raw('sr_bench'); o=kill(o,lambda q,b,n:b[1]>2.10); o=trim(o,2.15,0,6.3,3.2,2.35,8.72)
    for q in o:
        if tris(q)==588: slim(q,130)
    bevel([q for q in o if tris(q) in (12,52,24)],.006)
    k=S('post'); k.m('walnutz','#8a6238'); [k.box(2.155,-z,0,.02,.07,2.12) for z in (6.5,8.5)]; return [one(at3(o+[k.build()],2.6,7.5,-90))]
@thing('seam-tool-chest',(-.6,-1.4,.6),size=1024,shelf=384,ao_dist=.12)
def a():
    mats(); o=raw('sr_chest'); k=S('x'); k.m('blk','#17181a'); k.rbox((2.40,-9.4,1.032),(.44,.86,.020),.006,1); f=text([('HEARTBEAT GARAGE',.5,.5,None)],512,80,'hbg.png',bg='#c9ccd0',fg='#8c1b16',font='arialbd.ttf'); M('badge',.35,.6,img=f); k.m('badge'); x=2.6335; k.face([(x,-9.52,.955),(x,-9.28,.955),(x,-9.28,.992),(x,-9.52,.992)],[(0,0),(1,0),(1,1),(0,1)])
    k.m('ssteel','#b9bdc2'); [k.pipe([(2.40+s*.10,-9.4-.46,.80),(2.40+s*.10,-9.4-.50,.80),(2.40+s*.10,-9.4-.50,.80)],.008,6) for s in (-1,1)]; k.pipe([(2.28,-9.4-.50,.80),(2.52,-9.4-.50,.80)],.012,8); return [one(at3(o+[k.build()],2.4,9.4,-90))]
@thing('seam-storage-shelf',(-.55,-1.4,.5),1.05,size=1024,shelf=512,ao_dist=.2)
def a():
    mats(); o=raw('sr_bins'); o=trim(o,7.9,0,5.95,8.46,2.4,8.05); o=dice(o,lambda q:tris(q)==588,.012)+[]
    big=[q for q in o if tris(q)>5000]
    return [one(at3(o,8.2,7,90))]
@thing('seam-water-heater',(-.6,-1.4,.5),1.05,size=1024,shelf=384,ao_dist=.15)
def a():
    mats(); k=S('b'); k.m('cream','#e6e3dc'); R=.27; k.turn([(0,.06),(R,.06),(R+.004,.07),(R+.004,.09),(R,.10),(R,1.48),(R-.01,1.52),(R-.05,1.545),(0,1.55)],seg=36); k.m('ssteel','#9ea3a6'); k.turn([(R+.002,.40),(R+.006,.405),(R+.006,.415),(R+.002,.42)],seg=36); k.turn([(R+.002,1.30),(R+.006,1.305),(R+.006,1.315),(R+.002,1.32)],seg=36)
    [k.cyl((.20*math.cos(q),.20*math.sin(q),0),(.20*math.cos(q),.20*math.sin(q),.06),.02,.02,10) for q in (.78,2.36,3.93,5.5)]
    k.m('ssteel','#a8adb0'); k.cyl((-.09,0,1.54),(-.09,0,2.45),.021,.021,14); k.m('brassy','#c87a4a'); k.cyl((.09,0,1.54),(.09,0,2.45),.021,.021,14); k.m('brassy','#caa45a'); [k.turn([(0,0),(.030,0),(.030,.035),(0,.035)],(x,0,z),seg=6) for x in (-.09,.09) for z in (1.57,2.05)]
    k.m('lamp','#b02a20'); k.m('satin','#b02a20'); k.cyl((-.09,-.02,2.11),(-.09,-.06,2.11),.006,.006,8); k.turn([(.0,0),(.032,0),(.034,.006),(.032,.012),(0,.012)],(-.09,-.060,2.11),axis=(0,-1,0),seg=16)
    k.m('ssteel','#a8adb0'); k.pipe([(.255,.05,1.42),(.31,.06,1.42),(.315,.06,1.36),(.315,.06,.20)],.014,8); k.m('brassy','#caa45a'); k.turn([(0,0),(.024,0),(.024,.05),(0,.05)],(.255,.05,1.42),axis=(1,.2,0),seg=10); k.m('satin','#d8a020'); k.box(.30,.06,1.445,.05,.012,.010)
    k.m('ssteel','#c9cdd0'); k.stack.append(Matrix.Rotation(0,4,'Z')); f=text([('HEARTBEAT WATERWORKS',.13,.13,None),('40 GALLONS',.17,.36,'#8c1b16'),('hot water, no drama',.09,.56,'#555044')],420,560,'heater.png',bg='#f4efe2',fg='#27323a',font='arialbd.ttf',extra="d.rectangle([14,14,w-14,h-14],outline=(39,50,58),width=5); [d.rectangle([60+i*44,h-150+(i%3)*14,90+i*44,h-60],fill=(200-i*18,70+i*14,50+i*16)) for i in range(7)]"); M('lab',.5,img=f); k.m('lab'); n=6; g=[(-.34+.68*i/n) for i in range(n+1)]; P=[[(math.sin(t)*(R+.0022),-math.cos(t)*(R+.0022),z) for z in (.80,1.04)] for t in g]; k.grid(P,uv=lambda i,j:(i/n,j)); k.stack.pop()
    k.m('ssteel','#8f9498'); g=[(-.42+.84*i/6) for i in range(7)]; k.grid([[(math.sin(t)*(R+.004),-math.cos(t)*(R+.004),z) for z in (.15,.36)] for t in g]); k.m('blk','#1c1d20'); k.rbox((0,-R-.035,.50),(.11,.07,.11),.012,2); k.m('satin','#c33a22'); k.turn([(0,0),(.026,0),(.022,.02),(0,.02)],(0,-R-.07,.50),axis=(0,-1,0),seg=16); k.m('brassy','#caa45a'); k.cyl((.13,-R+.02,.125),(.13,-R-.05,.125),.012,.012,10); return [k.build(sharp=40)]
@thing('seam-garage-car',(-1.0,-1.25,.55),1.05,size=2048,shelf=640,parts=True,ao_dist=.5,tris_max=12000)
def a():
    o=raw('sr_car'); o=trim(o,4.9,-.01,5.2,7.1,1.7,10); W={'fl':[],'fr':[],'rl':[],'rr':[]}; body=[]
    for q in o:
        b=B3(q); c=((b[0]+b[3])/2,(b[1]+b[4])/2,(b[2]+b[5])/2); m=q.data.materials[0].name
        side='l' if c[0]>6 else 'r'; e=None
        for nme,z in (('f',7.6-1.36),('r',7.6+1.36)):
            if abs(c[2]-z)<.37 and abs(c[1]-.34)<.34 and b[3]-b[0]<.40 and b[5]-b[2]<.72 and abs(c[0]-6)>.6 and b[4]<.72 and b[4]-b[1]<.72: e=nme
        (W[e+side] if e else body).append(q)
    for q in body+sum(W.values(),[]):
        if tris(q)>900: slim(q,int(tris(q)*.72))
    print('NOTE wheels',{k:len(v) for k,v in W.items()}); out=[one(at3(body,6,7.6,180),'body')]
    for n,L in W.items():
        L=at3(L,6,7.6,180); w=one(L,'wheel_'+n); lo,hi=box(w); c=Vector((lo+hi)/2); w.data.transform(Matrix.Translation(-c)); w.location=c; out.append(w)
    bpy.context.view_layer.update(); return out
# ---------------------------------------------------------------- the media room
@thing('seam-news-tv',(-.4,-1.5,.35),1.05,size=2048,shelf=640,ao_dist=.2)
def a():
    """the wall television and its plaque from the media room, on a low cabinet of the same dark wood"""
    mats(); k=S('b'); W,H=1.30,.731; Z=.74; y=-.02
    f=text([],1280,720,'news.png',bg='#0d0b0a',extra="""
import math
for y in range(h):
    t=y/h; d.line([(0,y),(w,y)],fill=(int(58-30*t),int(40-22*t),int(30-14*t)))
for r,c in ((330,(92,60,36)),(270,(120,78,44)),(210,(150,98,52))): d.ellipse([w/2-r,270-r,w/2+r,270+r],outline=c,width=5)
pts=[(120,300),(470,300),(510,300),(535,250),(560,330),(600,150),(645,420),(680,270),(705,300),(760,300),(1160,300)]; d.line(pts,fill=(232,201,138),width=9,joint='curve')
F=lambda n,s:ImageFont.truetype('C:/Windows/Fonts/'+n,s)
d.text((w/2,500),'Heartbeat News',font=F('georgiab.ttf',104),fill=(243,234,216),anchor='mm'); d.rectangle([0,620,w,672],fill=(140,34,26)); d.text((40,646),'EVERY MORNING',font=F('arialbd.ttf',30),fill='white',anchor='lm'); d.text((w-40,646),'real news, read by the team',font=F('arial.ttf',30),fill=(255,226,206),anchor='rm')
"""); M('scr',.35,img=f,emit=.75)
    k.m('blk','#17181a'); k.rbox((0,.012,Z+H/2),(W+.03,.034,H+.03),.006,2); k.rbox((0,.04,Z+H/2),(W*.7,.04,H*.66),.018,2); k.m('scr'); P=[(-W/2,y+.0125,Z),(W/2,y+.0125,Z),(W/2,y+.0125,Z+H),(-W/2,y+.0125,Z+H)]; P=[(p[0],-.0062,p[2]) for p in P]; k.face(P,[(0,0),(1,0),(1,1),(0,1)])
    k.m('ssteel','#9a9da0'); k.rbox((0,.05,.62),(.12,.03,.30),.006,1); k.rbox((0,.045,.516),(.56,.22,.012),.005,1)
    f=text([("Today's news",.60,.5,'#e8c98a')],720,60,'plaque.png',bg='#18191b',fg='#e8c98a',font='arialbd.ttf'); M('plq',.4,img=f,emit=.4); k.m('blk','#17181a'); k.rbox((0,-.012,.688),(.66,.016,.058),.004,1); k.m('plq'); k.face([(-.32,-.0205,.662),(.32,-.0205,.662),(.32,-.0205,.714),(-.32,-.0205,.714)],[(0,0),(1,0),(1,1),(0,1)])
    # the cabinet: two sliding slatted doors, an open middle with a player and books
    CW,CD,CH=1.78,.42,.51; k.m('walnut','#4a2d1c'); k.rbox((0,.02,CH-.012),(CW,CD,.024),.004,1); k.rbox((0,.02,.12),(CW,CD,.024),.004,1); [k.rbox((s*(CW/2-.012),.02,(CH+.11)/2),(.024,CD,CH-.11),.004,1) for s in (-1,1)]; k.box(0,.02+CD/2-.01,.12,CW-.02,.012,CH-.13); [k.box(s*.30,.03,.12,.02,CD-.05,CH-.13) for s in (-1,1)]
    k.m('blk','#201a16'); k.rbox((0,.02,.095),(CW-.10,CD-.08,.03),.004,1); [k.cyl((sx*(CW/2-.12),.02+sy*(CD/2-.08),0),(sx*(CW/2-.12),.02+sy*(CD/2-.08),.09),.014,.02,10) for sx in (-1,1) for sy in (-1,1)]
    for s in (-1,1):
        for i in range(13): k.m('walnutz',mix(hx('#6a432a'),hx('#553320'),(i*5%4)/4)); k.box(s*(.335+i*.0415),-.175,.140,.030,.018,CH-.172)
        k.m('brassy','#caa45a'); k.rbox((s*.345,-.190,.31),(.012,.014,.12),.004,1)
    k.m('walnut','#4a2d1c'); k.box(0,.03,.32,.58,CD-.06,.016); k.m('blk','#1d1f22'); k.rbox((0,-.02,.375),(.42,.26,.075),.008,1); k.m('lamp','#5aa8ff'); k.box(.15,-.152,.372,.03,.003,.006)
    r=random.Random(4); x=-.27
    while x<.20: t=r.uniform(.016,.036); h=r.uniform(.12,.168); k.m('cloth',r.choice(['#7a2e2a','#2f4f6b','#c9a25a','#40594a','#d8cfbd','#5a3a52'])); k.box(x+t/2,-.02,.144,t-.002,.16,h); x+=t
    ob=k.build(sharp=40); scr_note('seam-news-tv',[ob],P); return [ob]
@thing('seam-computer-desk',(-.6,-1.4,.7),1.05,size=2048,shelf=640,tris_max=5000,ao_dist=.2)
def a():
    o=raw('sr_dendesk'); o=trim(o,-5.45,0,7.9,-3.78,1.45,9.54); o=kill(o,lambda q,b,n:b[4]-b[1]<.016 and b[1]<.09 and n<=12 and b[3]-b[0]>1.8)
    f=text([],800,450,'pc.png',bg='#f3ecdd',extra="""
F=lambda n,s:ImageFont.truetype('C:/Windows/Fonts/'+n,s)
d.rectangle([0,0,w,52],fill=(92,46,30)); d.text((24,26),'heartbeatobservatory.com',font=F('arialbd.ttf',24),fill=(246,232,206),anchor='lm'); d.text((40,112),'The Seam Room',font=F('georgiab.ttf',52),fill=(60,40,28),anchor='lm')
import random as R; R.seed(3)
for i in range(3): x=40+i*246; d.rectangle([x,170,x+226,318],fill=[(196,120,72),(94,128,120),(212,168,92)][i]); d.rectangle([x,170,x+226,230],fill=[(232,190,130),(170,196,190),(240,214,150)][i]); [d.rectangle([x,332+j*22,x+R.randint(120,220),342+j*22],fill=(150,134,114)) for j in range(4)]
"""); m=P('pcs','#ffffff',.35,img=f,emit=.7)
    out=[]
    for q in o:
        b=B3(q)
        if tris(q)==2 and b[4]-b[1]>.4: k=S('s'); M('pcm',.35,img=f,emit=.7); k.m('pcm'); y=-b[2]+.001; k.face([(b[3],y,b[1]),(b[0],y,b[1]),(b[0],y,b[4]),(b[3],y,b[4])],[(0,0),(1,0),(1,1),(0,1)]); out.append(k.build(recalc=False)); rm(q); continue
        if tris(q)==588 : slim(q,200)
        out.append(q)
    return [one(at3(out,-4.6,8.8,180))]
@thing('seam-reading-corner',(-.45,-1.5,.55),1.05,size=1024,shelf=512,tris_max=4400,ao_dist=.25)
def a():
    o=raw('sr_reading'); o=trim(o,-8.18,0,7.85,-6.2,1.85,9.47); o=kill(o,lambda q,b,n:b[4]<.12 and b[3]-b[0]>1.0); glow(o,['#ffcf8a'],.9); return [one(at3(o,-7.35,8.7,-135))]
@thing('seam-bookshelf',(-.55,-1.45,.4),1.05,size=1024,shelf=512,ao_dist=.12)
def a(): o=raw('sr_books'); o=trim(o,-8.2502,0,4.36,-7.85,2.06,5.88); bevel([q for q in o if tris(q)>=60],.003); return [one(at3(o,-8.08,5.12,-90))]
# ---------------------------------------------------------------- the kitchen
@thing('seam-kitchen-island',(-.55,-1.45,.6),1.05,size=2048,shelf=640,tris_max=5000,ao_dist=.25)
def a(): o=raw('sr_island'); return [one(at3(o,3.3,-7.3))]
@thing('seam-kitchen-range',(-.6,-1.45,.35),1.05,size=1024,shelf=512,ao_dist=.2)
def a():
    mats(); o=raw('sr_range'); o=trim(o,5.4,0,-8.02,6.62,2.82,-7.20); o=kill(o,lambda q,b,n:(n<=22 and q.data.materials[0] and tuple(round(v,1) for v in (bsdf(q.data.materials[0]).inputs['Base Color'].default_value[:3]))==(.8,.7,.6)) or n<=4)
    for q in o: clip(q,0,6.149)
    glow(o,['#ffd79a'],1.0); k=S('w'); M('tile',.18,img=tiles()); k.m('ssteel','#8d9296'); k.box(6.165,7.62,0,.03,.76,2.80); k.box(5.84,7.62,.004,.60,.745,.88); k.m('tile'); x=6.1485; k.face([(x,8.0,.96),(x,7.24,.96),(x,7.24,1.60),(x,8.0,1.60)],[(0,0),(1,0),(1,1),(0,1)]); return [one(at3(o+[k.build(recalc=True)],5.85,-7.62,90))]
@thing('seam-kitchen-sink',(-.5,-1.45,.65),1.05,size=2048,shelf=640,tris_max=5000,ao_dist=.25)
def a():
    mats(); o=raw('sr_sink'); out=[]
    for q in kill(o,lambda q,b,n:n<=6): clip(q,0,2.402,False); clip(q,0,4.848,True); out.append(q) if len(q.data.polygons) else rm(q)
    o=trim(out,2.39,0,-10.25,4.86,1.42,-9.4); k=S('w'); k.m('cream','#e8dcc4'); [k.box(x,9.87,0,.02,.55,.88) for x in (2.412,4.838)]; k.box(3.625,10.165,0,2.446,.03,1.13); M('tile',.18,img=tiles('tiles2.png',1700,150)); k.m('tile'); y=10.1475; k.face([(2.402,y,.92),(4.848,y,.92),(4.848,y,1.12),(2.402,y,1.12)],[(0,0),(1,0),(1,1),(0,1)]); k.m('cream','#efe5d0'); k.rbox((3.625,10.155,1.135),(2.47,.09,.024),.006,1); w=k.build(); herbs=[q for q in o if B3(q)[1]>1.08]; move(herbs,z=.025); return [one(at3(o+[w],3.62,-9.85))]
# ---------------------------------------------------------------- the gym
@thing('seam-basketball-hoop',(-.8,-1.35,.3),1.05,size=1024,shelf=512,ao_dist=.3)
def a():
    mats(); o=raw('sr_hoop'); o=kill(o,lambda q,b,n:n==120)
    for q in o:
        m=q.data.materials[0]; 
        if alpha_of(m)<.9: setmat(q,P('board','#dfe9ec',.12))
    bevel([q for q in o if tris(q) in (70,54)],.012); k=S('net'); k.m('cloth','#f3f0e8'); R=[.225,.205,.165,.135,.128]; Z=[3.04,2.94,2.84,2.74,2.64]; n=12; cx,cy=-18.9,5.575
    for i in range(n):
        for d in (1,-1): k.pipe([(cx+R[j]*math.cos((i+d*j*.5)*T/n),cy+R[j]*math.sin((i+d*j*.5)*T/n),Z[j]) for j in range(5)],.0045,3,caps=False)
    k.m('ball','#d8682a') if 0 else None; M('ball',.7,var=.08,vs=60); k.m('ball','#d2622a'); c=(cx+.62,cy+.55,.12); k.ball(c,.12,18,12); k.m('blk','#1b1512')
    for ax in ((1,0,0),(0,1,0),(0,0,1)):
        a_=Vector(ax); u=Vector((ax[1],ax[2],ax[0])); w=a_.cross(u); k.pipe([Vector(c)+(u*math.cos(t)+w*math.sin(t))*.1195 for t in [i/20*T for i in range(20)]],.0022,3,closed=True)
    return [one(at3(o+[k.build(sharp=60)],-18.9,-7.4))]
@thing('seam-scoreboard',(-.4,-1.5,.25),1.05,size=2048,shelf=640,ao_dist=.2)
def a():
    mats(); o=raw('sr_score'); o=kill(o,lambda q,b,n:n==4); move(o,z=-3.75); k=S('legs'); k.m('ssteel','#4a4f57')
    for z in (5.35,8.35): k.box(-32.26,-z,.05,.12,.12,3.0); k.rbox((-32.10,-z,.05),(1.25,.14,.10),.02,1); k.beam((-32.26,-z,.95),(-31.62,-z,.10),.06); k.beam((-32.26,-z,.95),(-32.66,-z,.10),.06)
    k.m('ssteel','#3b4048'); k.box(-32.30,-6.85,2.2,.05,3.0,.10); k.m('satin','#d9a02a'); k.rbox((-32.26,-6.85,3.00),(.27,4.84,.05),.01,1); return [one(at3(o+[k.build()],-32.2,6.85,-90))]
@thing('seam-bleachers',(-.9,-1.25,.6),1.05,size=2048,shelf=512,tris_max=6000,ao_dist=.4)
def a():
    mats(); o=raw('sr_bleach'); o=kill(o,lambda q,b,n:n==4); out=[]
    for q in o: clip(q,1,2.0,True); clip(q,1,-3.36,False); out.append(q) if len(q.data.polygons) else rm(q)
    k=S('ends'); k.m('blk','#2c3138')
    for z in (-1.99,3.35):   # close the cut ends: the stepped profile
        P=[(-32.39,0)]+[p for i in range(7) for p in ((-28.41-i*.56 if i else -28.41,.0+(i)*.30 if i else .0),(-28.41-i*.56,.02+(i)*.30))][1:]
        pts=[(-32.39,0),(-28.41,0)]; h=0
        for i in range(7): h=.02+i*.30; pts+=[(-28.41-i*.56,h),(-28.41-(i+1)*.56 if i<6 else -32.39,h)]
        k.face([(x,-z,y) for x,y in pts])
    return [one(at3(out+[k.build(recalc=False)],-30.4,.68,-90))]
@thing('seam-ball-rack',(-.7,-1.4,.5),size=1024,shelf=384,ao_dist=.15)
def a():
    o=raw('sr_balls')
    for q in o:
        if tris(q)>5000: slim(q,3000)
        else: bevel([q],.004)
    return [one(at3(o,-8.95,20.25,90))]
# ---------------------------------------------------------------- the closet
SHIRT=[(-.05,.004),(-.17,-.03),(-.222,-.07),(-.236,-.56),(-.205,-.585),(-.2,-.70)]; TROU=[(-.17,-.005),(-.175,-.07),(-.155,-.6)]; COAT=[(-.065,.006),(-.2,-.025),(-.258,-.06),(-.27,-.72),(-.238,-.75),(-.235,-.93)]
SC='f4f4f0 dfe9f4 9cb8d6 f2f2ee 4f6b8d c9d7c0 e7d7c4 2d3e57 f0e2e2 7f8f9e ffffff b24b45 6f7f5e dfe6ee 343434'.split(); TC='2f3440 6b5a45 1f2a3c b7a684 3d3d3d 4b5a6d 5a4636 283a5c 9d8e72 2a2a2a 46586b'.split(); CC='2b2d33 1d2840 a47d55 4b5240 151515 5a6c88 6e2d2a 3b3b3e 8e7a5c 26364f 50463c'.split()
def garment(k,shape,hem,x,y,z,t,col,rz,collar=None):
    pts=[(a,b) for a,b in shape]; L=len(pts); bot=[(a,hem-(hem-pts[-1][1])*(abs(a)/abs(pts[-1][0]))**2) for a in (-.10*abs(pts[-1][0])/.2*1.0,0,.10*abs(pts[-1][0])/.2)]; ring=pts+bot+[(-a,b) for a,b in reversed(pts)]
    k.stack.append(Matrix.Translation((x,y,z))@Matrix.Rotation(rz,4,'Z')); k.m('cloth','#'+col); n=len(ring); mid=[(p*.86,q*.985-.004) for p,q in ring]
    F=lambda s,e,R:[(s*(t/2+e),p,q-.075) for p,q in R]
    A,B_,C,D=F(-1,0,mid),F(-1,-.35*t,ring),F(1,-.35*t,ring),F(1,0,mid); k.grid([A,B_,C,D],cv=True); k.g+=1; k.face(A[::-1]); k.face(D)
    if collar: k.m('cloth',collar); k.box(0,0,-.084,t*1.25,.11,.026)
    k.stack.pop()
def hanger(k,x,y,z,rz):
    k.stack.append(Matrix.Translation((x,y,z))@Matrix.Rotation(rz,4,'Z')); k.m('ssteel','#c4c7ca'); k.pipe([(0,.014,-.004),(0,.016,.012),(0,0,.022),(0,-.016,.010),(0,-.012,-.018),(0,0,-.034),(0,0,-.062)],.0030,3,caps=False); k.m('walnut','#8a5a36'); k.pipe([(0,-.20,-.122),(0,-.05,-.080),(0,.05,-.080),(0,.20,-.122)],.011,4); k.stack.pop()
def wardrobe(k,W,H,D,rods,shelfz,plinth=.08):
    k.m('cream','#efe6d6'); t=.03
    [k.rbox((s*(W/2-t/2),0,H/2),(t,D,H),.004,1) for s in (-1,1)]; k.box(0,D/2-.008,0,W-.02,.012,H); k.rbox((0,0,H-t/2),(W,D+.02,t),.005,1); k.rbox((0,0,plinth-t/2),(W-2*t,D,t),.004,1); k.box(0,-D/2+.03,0,W-2*t,.02,plinth-t); k.rbox((0,0,shelfz),(W-2*t,D-.02,.025),.004,1)
    k.m('ssteel','#cfd3d6')
    for z in rods: k.cyl((-W/2+t,0,z),(W/2-t,0,z),.0125,.0125,12); [k.cyl((s*(W/2-t),0,z),(s*(W/2-t-.012),0,z),.03,.03,14) for s in (-1,1)]
def boxes_on(k,W,z,y,seed):
    r=random.Random(seed); x=-W/2+.08; C=['#c9a576','#f1ece2','#9aa0a6','#d2b48c','#6f7d8c','#e5ddd0','#b98b5c','#5f6e5a']
    while x<W/2-.40:
        w=r.uniform(.28,.40); h=r.uniform(.15,.22); c=r.choice(C); k.m('cloth',c); k.stack.append(Matrix.Translation((x+w/2,y,z))@Matrix.Rotation(r.uniform(-.05,.05),4,'Z')); k.box(0,0,0,w,.32,h); k.m('cloth',mix(hx(c),(0,0,0),.10)); k.box(0,0,h-.045,w+.012,.332,.05); k.m('cream','#f7f2e6'); k.box(0,-.162,h*.30,.11,.004,.055); k.stack.pop(); x+=w+r.uniform(.03,.08)
@thing('seam-shirt-wardrobe',(-.5,-1.5,.3),1.05,size=2048,shelf=448,ao_dist=.2)
def a():
    mats(); k=S('b'); W=1.9; H=2.36; wardrobe(k,W,H,.60,[1.92,1.04],2.04); boxes_on(k,W,2.053,0,3); r=random.Random(12); x=-W/2+.10; i=0
    while x<W/2-.09: rz=r.uniform(-.08,.08); garment(k,SHIRT,-.76,x,0,1.92,.040,SC[(i*7+r.randrange(3))%15],rz,'#ffffff' if i%4==0 else None); hanger(k,x,0,1.92,rz); x+=r.uniform(.062,.092); i+=1
    x=-W/2+.11; i=0
    while x<W/2-.09: rz=r.uniform(-.08,.08); garment(k,TROU,-.61,x,0,1.04,.034,TC[(i*7+r.randrange(3))%11],rz); hanger(k,x,0,1.04,rz); x+=r.uniform(.078,.115); i+=1
    return [k.build(sharp=45)]
@thing('seam-coat-wardrobe',(-.5,-1.5,.3),1.05,size=1024,shelf=512,ao_dist=.2)
def a():
    mats(); k=S('b'); W=1.5; H=2.36; wardrobe(k,W,H,.62,[1.86],2.02); boxes_on(k,W,2.033,0,8); r=random.Random(5); x=-W/2+.12; i=0
    while x<W/2-.10: rz=r.uniform(-.08,.08); garment(k,COAT,-.945,x,0,1.86,.080,CC[(i*7+r.randrange(3))%11],rz); hanger(k,x,0,1.86,rz); x+=r.uniform(.105,.150); i+=1
    # two suitcases on the floor of it, ready to go
    for x,w,h,d,c,rz in ((-.28,.66,.46,.20,'#8a5a34',.06),(.42,.48,.34,.17,'#3d5560',-.10)):
        k.stack.append(Matrix.Translation((x,-.02,.08))@Matrix.Rotation(rz,4,'Z')); k.m('satin',c); k.rbox((0,0,h/2),(w,d,h),.035,2); k.m('walnut','#4a2d1c'); [k.box(sx*w*.28,0,.002,.045,d+.008,h+.002) for sx in (-1,1)]; [k.rbox((sx*(w/2-.03),-d/2+.012,z),(.075,.03,.075),.012,1) for sx in (-1,1) for z in (.035,h-.035)]; k.m('brassy','#caa45a'); [k.rbox((sx*w*.16,-d/2-.004,h-.075),(.05,.014,.032),.004,1) for sx in (-1,1)]; k.m('walnut','#4a2d1c'); k.pipe([(-.07,0,h),(-.06,0,h+.045),(.06,0,h+.045),(.07,0,h)],.011,6); k.stack.pop()
    return [k.build(sharp=45)]
@thing('seam-shoe-rack',(-.6,-1.45,.45),1.05,size=1024,shelf=512,tris_max=4600,ao_dist=.12)
def a():
    mats(); o=raw('sr_shoes'); o=trim(o,.8,0,12.15,1.185,.66,13.85); m=raw_more('sr_mirror')
    k=S('m'); k.m('walnutz','#33231a'); 
    # the tall mirror stands behind the rack on two posts
    f=text([],310,600,'mir.png',bg='#cfd8da',extra="""
for y in range(h):
    t=y/h; c=(int(222-60*t),int(228-66*t),int(228-74*t)); d.line([(0,y),(w,y)],fill=c)
d.polygon([(40,0),(130,0),(0,260),(0,90)],fill=(240,244,244)); d.polygon([(190,0),(215,0),(0,430),(0,380)],fill=(236,241,241)); d.polygon([(310,300),(310,420),(210,600),(140,600)],fill=(176,184,182))
"""); M('mir',.06,img=f); k.m('walnutz','#33231a'); z0,z1=.62,2.0; k.rbox((1.20,-13,(z0+z1)/2),(.04,.72,z1-z0+.06),.008,1); [k.box(1.20,-13+s*.30,0,.035,.05,.70) for s in (-1,1)]; k.m('mir'); x=1.1775; k.face([(x,-12.69,z0+.03),(x,-13.31,z0+.03),(x,-13.31,z1-.03),(x,-12.69,z1-.03)],[(0,0),(1,0),(1,1),(0,1)])
    rmall(m); return [one(at3(o+[k.build()],1.03,13,90))]
def raw_more(id): return []
def rmall(L): [rm(q) for q in L]
@thing('seam-laundry-basket',(-.6,-1.4,.6),size=1024,shelf=384,ao_dist=.1)
def a(): return [one(at3(raw('sr_basket'),.45,13.63))]
# ---------------------------------------------------------------- the main room
@thing('seam-living-room',(-.6,-1.4,.8),1.05,size=2048,shelf=640,tris_max=3600,ao_dist=.3)
def a():
    mats(); s=raw('sr_sofa'); s=kill(s,lambda q,b,n:n<=6); t=raw('sr_table'); r=raw('sr_rug'); k=S('r'); k.m('cloth','#5a1f1c'); k.box(-3,-1.6,0,3.02,2.12,.011); move(r,z=.0065); k.m('cloth','#e6d9bd'); [k.box(-3+sx*1.535,-1.6,.0005,.05,2.08,.004) for sx in (-1,1)]
    bevel([q for q in t if tris(q)<=60],.006); s=move(s,z=.010); t=move(t,z=.010); 
    for q in s: slim(q,int(tris(q)*.55))
    return [one(at3(s+t+r+[k.build()],-3,2.2,180))]
@thing('seam-woodpile',(-.7,-1.4,.55),size=1024,shelf=512,ao_dist=.15)
def a():
    o=raw('sr_woodpile'); k=S('ends'); f=text([],256,256,'endg.png',bg='#c79a62',extra="""
import random as R; R.seed(5)
for i in range(16,0,-1): r=i*8; j=R.uniform(-3,3); d.ellipse([128-r+j,128-r,128+r+j,128+r],fill=(206-(i%2)*26,162-(i%2)*26,106-(i%2)*22))
d.line([(128,128),(200,60)],fill=(120,80,48),width=3); d.line([(128,128),(70,190)],fill=(120,80,48),width=2)
"""); M('endg',.8,img=f); bevel([q for q in o if tris(q)==32],.006)
    for row in range(4):
        for i in range(6):
            z=-2.6-.55+i*.22+(row%2)*.1
            if z>-2.6+.62: continue
            for sx in (-1,1):
                a0=i*1.3+row; k.m('endg',(.92+.08*math.sin(i*3+row),)*3); y=-z; zc=.2+row*.19; x=-5.6+sx*.2312; n=12; P_=[(x,y+.096*math.cos(q*T/n)*sx,zc+.096*math.sin(q*T/n)) for q in range(n)]; k.g+=1; k.face(P_,[(.5+.5*math.cos(q*T/n+a0),.5+.5*math.sin(q*T/n+a0)) for q in range(n)])
    return [one(at3(o+[k.build(recalc=False)],-5.6,-2.6,-90))]
@thing('seam-chopping-block',(-.6,-1.4,.75),size=1024,shelf=384,ao_dist=.15)
def a():
    mats(); o=raw('sr_block'); o=kill(o,lambda q,b,n:n in (79,12)); k=S('ax'); C=Vector((-4.7,2.4,.452)); d=Vector((-.52,-.62,.52)).normalized(); up=Vector((0,0,1)); blade=C+Vector((.03,.02,.012)); k.m('walnut','#b98a55'); h=blade+Vector((0,0,.055)); pts=[h-d*.03,h+d*.10,h+d*.25+Vector((0,0,-.012)),h+d*.38+Vector((0,0,-.006)),h+d*.43+Vector((0,0,.012))]; k.pipe(pts,[.016,.015,.014,.016,.019],8,sub=3,ratio=1.5)
    side=d.cross(up).normalized(); f=d.cross(side).normalized(); f=f if f.z<0 else -f; k.m('ssteel','#7f868c'); w=.019
    prof=[(-.03,-.045),(.03,-.045),(.036,.02),(.052,.075),(-.046,.075),(-.034,.02)]; th=[1,1,.8,.06,.06,.8]; A=[h+d*a+f*b+side*w*t for (a,b),t in zip(prof,th)]; B_=[h+d*a+f*b-side*w*t for (a,b),t in zip(prof,th)]; k.grid([A,B_],cv=True); k.face(A[::-1]); k.face(B_)
    r=random.Random(3)
    for i in range(12): a_=r.uniform(0,T); q=r.uniform(.36,.50); k.m('walnut',mix(hx('#d9b27a'),hx('#b98a55'),r.random())); k.stack.append(Matrix.Translation((C.x+q*math.cos(a_),C.y+q*math.sin(a_),.004))@Matrix.Rotation(r.uniform(0,T),4,'Z')); k.box(0,0,0,r.uniform(.04,.09),r.uniform(.015,.03),.008); k.stack.pop()
    return [one(at3(o+[k.build()],-4.7,-2.4))]
@thing('seam-log-and-chair',(-.7,-1.4,.5),1.05,size=1024,shelf=512,ao_dist=.2)
def a():
    c=raw('sr_logchair'); bevel(c,.005); lo,hi=boxes(c); move(c,x=.22,y=.10); l=raw('sr_log'); lo,hi=boxes(l); move(l,z=-lo[2]); move(l,rz=18); move(l,x=-.42,y=-.22); return [one(c+l)]
if __name__=='__main__': main('seam')
