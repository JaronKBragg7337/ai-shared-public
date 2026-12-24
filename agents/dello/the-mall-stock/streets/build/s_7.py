import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from s_lib import _py; from s_lib import *; import random
from s_4 import mats
# ---- World 2's moving signs, as things you can stand in a shop
def bulbs(k,pts,r=.018,ax='y',s=-1):
    k.tex('blb'); [k.lathe([(r*.7,0),(r,s*r*.7),(r*.7,s*r*1.5),(0,s*r*1.8)],*p,7,ax) for p in pts]
def smats(): mats(); paint('red',(.36,.022,.016),.28,wear=.25,dirt=.12,spots=0); paint('redd',(.16,.012,.010),.4,wear=.2,spots=0); metal('gld',(.86,.58,.20),.24,.12); light('blb',(1,.80,.46),1.0); paint('blk',(.022,.022,.024),.45,wear=.35,spots=0); paint('navy',(.020,.030,.085),.32,wear=.2,spots=0); metal('stl',(.60,.61,.63),.3,.15)
def letters(txt,font,size,ext=.012,bev=.0025):
    """real raised letters, facing -Y, centred"""
    c=bpy.data.curves.new(txt,'FONT'); c.body=txt; c.font=bpy.data.fonts.load(F+font,check_existing=True); c.size=size; c.extrude=ext; c.bevel_depth=bev; c.bevel_resolution=0; c.resolution_u=3; c.align_x='CENTER'; c.align_y='CENTER'; o=bpy.data.objects.new(txt,c); bpy.context.scene.collection.objects.link(o); act(o); bpy.ops.object.convert(target='MESH'); o=bpy.context.object; o.data.transform(Matrix.Rotation(math.pi/2,4,'X')); return o
def put(o,mat,x,y,z,rz=0): o.data.materials.clear(); o.data.materials.append(M_(mat)); o.matrix_world=Matrix.Translation((x,y,z))@Matrix.Rotation(math.radians(rz),4,'Z'); return o
def palace(id):
    # the cinema's sign, 1:4: a wide lit marquee with rows of bulbs and the tall PALACE blade standing on it
    smats(); k=K('p'); W,D,H=3.0,.62,.56; z=.34; o=[]
    k.tex('blk'); k.box(0,.05,0,2.2,.52,.05,b=.012); [k.box(s*.75,.10,.04,.10,.10,z,b=.01) for s in (-1,1)]
    k.tex('red'); k.box(0,0,z,W,D,H,b=.02); k.tex('gld'); [k.box(0,-.004,z+q,W+.05,D+.045,.045,b=.012) for q in (-.022,H-.022)]; k.box(0,-D/2-.008,z+.105,W-.30,.02,.018,b=.004); k.box(0,-D/2-.008,z+H-.125,W-.30,.02,.018,b=.004); [k.box(s*(W/2-.15),-D/2-.008,z+.105,.018,.02,H-.212,b=.004) for s in (-1,1)]
    P=[(-W/2+.05+i*(W-.10)/33,-D/2-.028,z+q) for i in range(34) for q in (.055,H-.055)]+[(s*(W/2-.07),-D/2-.004,z+.11+i*.085) for s in (-1,1) for i in range(5)]; bulbs(k,P,.0165); [bulbs(k,[(s*(W/2+.028),-D/2+.05+i*.075,z+q) for i in range(8) for q in (.055,H-.055)],.0165,'x',s) for s in (-1,1)]
    k.tex('blb'); [k.lathe([(.022,0),(.026,-.018),(0,-.03)],-W/2+.2+i*.26,q,z-.0,8,'z') for i in range(11) for q in (-.15,.10)]
    f=words('pal',[('GRAND PALACE',.27,.40,(150,20,16),'ariblk.ttf'),('NOW SHOWING',.62,.21,(24,22,22),'arialbd.ttf'),('CLASSICS ON THE BIG SCREEN',.85,.19,(24,22,22),'arialbd.ttf')],2048,260,(255,240,208),extra="[d.line((0,y,w,y),fill=(214,196,160),width=2) for y in (134,186,238)]"); o.append(plane('b',pic('pal',f,.4,em=.75),0,-D/2-.0015,z+H/2,W-.32,H-.24))
    # side boards
    f2=words('pal2',[('TONIGHT',.30,.30,(150,20,16),'ariblk.ttf'),('DOORS 7 PM',.72,.24,(24,22,22),'arialbd.ttf')],512,340,(255,240,208)); o+=[plane('s%d'%s,pic('pal2',f2,.4,em=.75),s*(W/2+.0015),0,z+H/2,D-.10,H-.17,s*90) for s in (-1,1)]
    # blade
    bz=z+H; bw,bd,bh=.50,.16,1.62; k.tex('redd'); k.box(0,.05,bz,.62,.26,.08,b=.012); k.tex('red'); k.box(0,.05,bz+.06,bw,bd,bh,b=.018); k.tex('gld'); k.box(0,.05,bz+.05,bw+.045,bd+.04,.035,b=.01); k.box(0,.05,bz+bh+.045,bw+.045,bd+.04,.035,b=.01)
    for s in (-1,1): k.box(s*(bw/2-.055),.05,bz+.09,.012,bd+.012,bh-.06)
    for i,(r_,h_) in enumerate(((.20,.05),(.15,.07),(.09,.10))): k.tex('gld' if i%2 else 'red'); k.box(0,.05,bz+bh+.08+sum((.05,.07,.10)[:i]),r_*2,bd*(1-.15*i),h_,b=.01)
    k.tex('gld'); k.lathe([(.05,0),(.07,.05),(.05,.10),(.012,.13),(.008,.22),(0,.23)],0,.05,bz+bh+.30,14)
    bulbs(k,[(s*(bw/2-.028),.05-bd/2-.004,bz+.14+i*.0835) for s in (-1,1) for i in range(18)],.0145); bulbs(k,[(s*(bw/2+.004),.05,bz+.14+i*.0835) for s in (-1,) for i in range(18)],.0145,'x',-1); bulbs(k,[(bw/2+.004,.05,bz+.14+i*.0835) for i in range(18)],.0145,'x',1)
    for i,c in enumerate('PALACE'): o.append(put(letters(c,'ariblk.ttf',.27,.012,.003),'gldl',0,.05-bd/2-.012,bz+bh-.115-i*.247))
    light('gldl',(1,.72,.30),.75); finish(id,[k.build(),*o],size=2048,shelf=640,view=(-.55,-1.6,.12),ao_dist=.2,tris_max=11500)
def sparks(id):
    # the SPARKS blade: hangs from an iron arm; here on its own post
    smats(); k=K('s'); k.tex('blk'); k.lathe([(0,0),(.24,0),(.24,.018),(.10,.05),(.045,.09),(.045,.12)],-.42,.0,0,24); k.cyl((-.42,0,.10),(-.42,0,2.52),.028,seg=12); k.lathe([(.028,0),(.045,.02),(.045,.05),(.02,.08),(0,.13)],-.42,0,2.50,12)
    for z in (2.40,.62): k.box(.0,0,z,.88,.028,.028,b=.004); k.tube([(-.42,0,z-.16),(-.30,0,z-.13),(-.20,0,z-.03),(-.18,0,z+.01)],.009,6)
    [k.cyl((q,0,2.30),(q,0,2.41),.007,seg=6) for q in (-.02,.30)]; [k.cyl((q,0,.63),(q,0,.75),.007,seg=6) for q in (-.02,.30)]
    k.tex('navy'); k.box(.14,0,.74,.44,.13,1.56,b=.02); k.tex('gld'); k.box(.14,0,.725,.47,.155,.03,b=.008); k.box(.14,0,2.285,.47,.155,.03,b=.008)
    for sy in (-1,1): [k.box(.14+s*.185,sy*.066,.80,.010,.006,1.44) for s in (-1,1)]; [k.box(.14,sy*.066,q,.38,.006,.010) for q in (.80,2.23)]
    b=[]; 
    for sy in (-1,1): bulbs(k,[(.14+s*.203,sy*.064,.80+i*.111) for s in (-1,1) for i in range(14)],.0115,'y',sy)
    for sy in (-1,1): b+=[put(letters(c,'georgiab.ttf',.215,.010,.0025),'gldl',.14,sy*.072,2.105-i*.232,0 if sy<0 else 180) for i,c in enumerate('SPARKS')]
    light('gldl',(1,.78,.36),.8); finish(id,[k.build(),*b],size=1024,shelf=512,view=(-.7,-1.6,.15),tris_max=6000)
def onair(id):
    smats(); k=K('o'); k.tex('blk'); k.box(0,0,.0,.40,.115,.02,b=.006); [k.cyl((s*.13,0,.015),(s*.13,0,.05),.012,seg=10) for s in (-1,1)]; k.box(0,0,.045,.44,.10,.175,b=.014); k.tex('stl'); k.box(0,-.047,.058,.415,.012,.150,b=.006); [k.lathe([(.006,0),(.005,-.003),(0,-.004)],s*.200,-.053,q,8,'y') for s in (-1,1) for q in (.066,.200)]
    f=words('air',[('ON AIR',.5,.62,(255,238,224),'ariblk.ttf')],1024,340,(214,18,12),extra="d.rounded_rectangle((18,18,w-19,h-19),28,outline=(255,214,196),width=9)"); k.tex('blk'); k.tube([(.16,.045,.07),(.19,.09,.05),(.21,.12,.008),(.30,.16,.006)],.004,6); finish(id,[k.build(),plane('f',pic('air',f,.25,em=1.0),0,-.0535,.133,.375,.125)],size=512,shelf=384,view=(-.5,-1.6,.35))
def ticker(id):
    smats(); W=2.6; k=K('t'); k.tex('blk'); k.box(0,0,1.10,W+.10,.16,.40,b=.018); [k.box(s*.95,.0,.03,.07,.07,1.10,b=.008) for s in (-1,1)]; [k.box(s*.95,0,0,.10,.56,.04,b=.012) for s in (-1,1)]; k.box(0,0,.30,1.9,.04,.04,b=.006); k.tex('stl'); k.box(0,-.080,1.118,W+.05,.012,.022,b=.004); k.box(0,-.080,1.460,W+.05,.012,.022,b=.004); k.tex('seam'); [k.box(-1.1+i*.2,.081,1.18+j*.07,.12,.004,.02) for i in range(12) for j in range(4)]; plain('seam',(.004,.004,.004),.7)
    f=words('tick',[('WHB NEWS   \u2022   LIVE WITH VEX & JOE   \u2022   EVERY MORNING',.47,.60,(255,150,30),'consolab.ttf')],2600,310,(12,9,7),extra="")
    _py("""
import sys; from PIL import Image; f=sys.argv[1]; im=Image.open(f).convert('RGB'); w,h=im.size; c=10; s=im.resize((w//c,h//c),Image.LANCZOS); out=Image.new('RGB',(w,h),(9,8,8)); from PIL import ImageDraw; d=ImageDraw.Draw(out)
for y in range(h//c):
    for x in range(w//c):
        r,g,b=s.getpixel((x,y)); v=max(r,g,b); col=(min(255,int(r*1.25)),int(g*1.05),b) if v>60 else (34,20,12); d.ellipse((x*c+1,y*c+1,x*c+c-2,y*c+c-2),fill=col)
out.save(f)""",f)
    finish(id,[k.build(),plane('f',pic('tick',f,.35,em=.95),0,-.0815,1.301,W+.03,.31)],size=2048,shelf=768,view=(-.45,-1.6,.25))
def clock(id):
    # the station clock, on a post: its hands really turn
    smats(); R=.46; z=2.35; k=K('body'); k.tex('blk'); k.lathe([(0,0),(.27,0),(.27,.03),(.22,.05),(.20,.16),(.13,.20),(.085,.30),(.070,.34)],0,0,0,28); k.lathe([(.055,.32),(.050,1.0),(.075,1.02),(.075,1.06),(.050,1.08),(.045,1.70),(.085,1.75),(.10,1.82),(.06,1.90)],0,0,0,22); k.tex('gld'); k.lathe([(.078,1.028),(.082,1.04),(.078,1.052)],0,0,0,22); k.tex('blk')
    k.lathe([(R*.93,-.13),(R+.035,-.13),(R+.05,-.10),(R+.03,-.07),(R+.03,.07),(R+.05,.10),(R+.035,.13),(R*.93,.13)],0,0,z,48,'y'); k.tex('gld'); [k.lathe([(R*.955,s*.131),(R*.975,s*.138),(R*.995,s*.131)],0,0,z,48,'y') for s in (-1,1)]; k.tex('blk'); [k.lathe([(R*.935,s*.128),(R*.935,s*.10)],0,0,z,48,'y') for s in (-1,1)]
    for s in (-1,1): k.tube([(s*.05,0,1.80),(s*.22,0,1.80),(s*.30,0,1.86),(s*.25,0,1.93),(s*.20,0,1.90)],.012,7)
    k.lathe([(.09,0),(.06,.05),(.09,.07),(.04,.12),(.05,.16),(0,.24)],0,0,z+R+.02,16); k.tex('gld'); k.lathe([(.022,0),(.030,.03),(0,.07)],0,0,z+R+.25,12)
    f=words('clk',[('HEARTBEAT',.33,.055,(40,34,28),'georgiab.ttf'),('STATION',.385,.036,(40,34,28),'georgia.ttf')],1024,1024,(255,248,228),extra="""
import math
c=512
for i in range(60):
    a=i/60*2*math.pi; big=i%5==0; r0=440 if big else 462; r1=492; W_=16 if big else 5; d.line((c+math.sin(a)*r0,c-math.cos(a)*r0,c+math.sin(a)*r1,c-math.cos(a)*r1),fill=(30,26,22),width=W_)
fo=ImageFont.truetype(F+'georgiab.ttf',104)
for i in range(1,13): a=i/12*2*math.pi; d.text((c+math.sin(a)*378,c-math.cos(a)*378),str(i),font=fo,fill=(30,26,22),anchor='mm')
"""); m=pic('clk',f,.35,em=.35); o=[disc('f1',m,0,-.112,z,R*.97,48)]
    def hand(nm,parts):
        h=K(nm); 
        parts(h,-1)
        q=h.build(); q.location=(0,0,z); return q
    def hh(h,s): h.tex('hnd'); y=s*.117; h.beam((0,y,-.05),(0,y,.20),.022,.005,(0,1,0)); h.lathe([(.030,s*.115),(.030,s*.121)],0,0,.215,14,'y'); h.lathe([(.030,s*.121),(0,s*.121)],0,0,.215,14,'y'); h.poly([(-.014,y,.235),(.014,y,.235),(0,y,.29)],toward=(0,s*9,.2))
    def mh(h,s): h.tex('hnd'); y=s*.123; h.beam((0,y,-.07),(0,y,.36),.015,.004,(0,1,0)); h.poly([(-.0075,y+s*.002,.36),(.0075,y+s*.002,.36),(0,y+s*.002,.405)],toward=(0,s*9,.2)); h.lathe([(.026,s*.120),(.026,s*.126),(0,s*.126)],0,0,0,14,'y')
    def sh(h,s): h.tex('sec'); y=s*.129; h.beam((0,y,-.11),(0,y,.395),.005,.003,(0,1,0)); h.lathe([(.020,s*.127),(.020,s*.131),(0,s*.131)],0,0,-.085,12,'y'); h.lathe([(.014,s*.126),(.014,s*.133),(0,s*.133)],0,0,0,12,'y')
    H=[hand('hour',hh),hand('minute',mh),hand('second',sh)]
    # one face; the back is a closed iron cover with a small brass-handled door
    k.tex('blk'); k.lathe([(R*.95,.115),(R*.80,.135),(R*.3,.15),(0,.152)],0,0,z,40,'y'); k.box(0,.142,z-.13,.20,.03,.26,b=.01); k.tex('gld'); k.lathe([(.012,.155),(.016,.175),(0,.185)],.07,0,z,10,'y')
    plain('hnd',(.015,.014,.014),.4); plain('sec',(.55,.03,.02),.35)
    for h,a in zip(H,(304,60,150)): h.rotation_euler=(0,math.radians(a),0)
    bd=join([k.build(),*o],'body'); finish(id,[bd,*H],size=1024,shelf=512,parts=True,view=(-.55,-1.6,.10))
IT={'grand-palace-marquee':palace,'sparks-blade-sign':sparks,'on-air-light':onair,'news-ticker-sign':ticker,'station-post-clock':clock}
if __name__=='__main__': run(IT); sheet(list(IT),DW+'src/sheet_7.jpg')
