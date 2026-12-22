# The interstate. Eastbound trucks roll across the scale on the south side; an overpass, signs, winter fields.
SY=-17.6
def gantry(x,s,txt,w=7.0):
    B.set((.50,.52,.53),.4,1); y0,y1=(s*1.0,s*13.2); [B.cyl((x,y,-.1),(x,y,7.4),.16,seg=10) for y in (y1,)]; [B.beam((x,y0+s*1.4,z),(x,y1,z),.10,.10) for z in (6.2,7.3)]; [B.beam((x,y0+s*(1.4+i*1.35),6.2 if i%2 else 7.3),(x,y0+s*(1.4+(i+1)*1.35),7.3 if i%2 else 6.2),.05,.05) for i in range(8)]; sign(x-.12 if s<0 else x+.12,s*6.6,8.35,w,2.7,txt,90 if s>0 else -90,False,'#0b5a2b'); solid(x,y1,.5,.5)
gantry(733,-1,'NORTH  [69]|Fort Wayne'); gantry(824,1,'SOUTH  [69]|Jasper  /  Evansville')
sign(727,-14.5,3.1,3.6,2.0,'WEIGH STATION|ALL TRUCKS|OPEN',-90,True,'#0b5a2b'); sign(822,-13.6,1.6,.5,1.2,'MILE|1',-90,True,'#0b5a2b')
# the scale: a long steel deck in the lane, a light, the scale house
slab(757,SY-1.9,783,SY+1.9,'concrete',.05,(1.4,1.35,1.3)); B.set((.34,.35,.36),.5,1); B.box(770,SY,.02,21.5,3.2,.045); B.set((.8,.58,.03),.6); [B.box(770,SY+s*1.7,.04,21.5,.10,.03) for s in (-1,1)]
B.tex('brick',(1.7,1.5,1.35)); B.box(770,-24.6,.0,9,4.6,1.0); B.set((.78,.76,.70),.6); [B.box(770+a,-24.6+b,1.0,.25,.25,1.9) for a in (-4.35,-1.5,1.5,4.35) for b in (-2.15,2.15)]; [glass(*q,1.0,2.9,1.45) for q in ((765.6,-22.35,774.4,-22.35),(765.6,-26.8,774.4,-26.8),(765.55,-26.8,765.55,-22.35),(774.45,-26.8,774.45,-22.35))]; B.set((.22,.24,.26),.6); B.box(770,-24.6,2.9,10.2,6.0,.28,.04); B.tex('oak'); B.box(770,-22.9,1.0,7.6,.6,.06); B.set((.08,.08,.09),.4); [B.box(770+q,-22.9,1.06,.5,.08,.35,.02) for q in (-1.6,1.4)]; lamp(770,-24.6,2.86,2.4,.5,110); INSIDE.append([765.6,-26.8,774.4,-22.4,.7]); solid(770,-24.6,9.4,4.9)
B.set((.10,.10,.11),.5); B.cyl((784.5,SY+2.9,0),(784.5,SY+2.9,3.0),.06,seg=8); B.box(784.4,SY+2.9,2.7,.25,.36,.85,.03); B.set((.05,.75,.25),.3,mat='green'); B.cyl((784.26,SY+2.9,2.92),(784.25,SY+2.9,2.92),.12,seg=14); B.set((.15,.02,.02),.5); B.cyl((784.26,SY+2.9,3.3),(784.25,SY+2.9,3.3),.12,seg=14); sign(752,SY-3.2,1.7,1.4,1.0,'5|MPH',-90,True,'#f4f2ea','#111'); sign(770,-22.2,3.0,4.0,.4,'WEIGH STATION',180,False,'#33424f',frame=False)
# overpass
g=0.; B.tex('precast',(1.25,1.2,1.1)); B.box(801,0,5.6,10.4,46,.9); [B.box(801+s*5.1,0,6.5,.3,46,.85,.03) for s in (-1,1)]; [[B.cyl((801+a,y,0),(801+a,y,4.9),.42,seg=16) for a in (-3.4,0,3.4)] for y in (0,-13.4,13.4)]; [B.box(801,y,4.8,9.4,1.1,.85,.04) for y in (0,-13.4,13.4)]; [solid(801,y,8,1) for y in (0,-13.4,13.4)]; B.set((.12,.12,.125),.9); B.box(801,0,6.5,9.8,150,.03)
for s in (-1,1):
    B.set((.30,.27,.18),.95); y0,y1=s*23,s*78; B.poly([(795.6,y0,6.45),(806.4,y0,6.45),(806.4,y1,6.45),(795.6,y1,6.45)],toward=(801,0,99)); [B.poly([(801+q*5.4,y0,6.45),(801+q*5.4,y1,6.45),(801+q*17,y1,-.6),(801+q*17,y0,-.6)],toward=(801+q*99,y0,50)) for q in (-1,1)]; B.tex('precast',(1.1,1.05,1)); B.poly([(795.6,y0,6.45),(806.4,y0,6.45),(806.4,s*17.2,-.2),(795.6,s*17.2,-.2)],toward=(801,0,50)); [B.poly([(801+q*5.4,y0,6.45),(801+q*5.4,s*17.2,-.2),(801+q*17,y0,-.6)],toward=(801+q*99,0,20)) for q in (-1,1)]
    solid(801,s*50,34,60)
# steel guard rail, delineators, median cable barrier
def guard(x0,x1,y):
    B.set((.60,.62,.63),.35,1); n=round((x1-x0)/2); [B.box(x0+i*2,y,0,.1,.14,.78) for i in range(n+1)]; [B.box((x0+x1)/2,y+q,z,x1-x0,.04,.12,.015) for z,q in ((.50,-.03),(.66,-.03),(.58,.02))]
guard(784,812,-12.4); guard(790,818,12.4); B.set((.55,.56,.57),.4,1); [B.box(x,0,0,.06,.06,.85) for x in range(728,832,4)]; [B.beam((728,0,z),(796,0,z),.012,.012) for z in (.55,.68,.8)]
# farm: barn, silo, bins, wind pump; field of cut corn on the north side
def gz(x,y): return float(ground(x,y))
with B.at(752,52,gz(752,52)): B.tex('plank',(5.2,1.5,1.0)); B.box(0,0,0,16,11,5.4); B.tex('iron',(.75,.78,.78)); P_=[(-6.0,5.2),(-3.6,8.0),(0,9.6),(3.6,8.0),(6.0,5.2)]; [B.poly([(-8.4,a[0],a[1]),(8.4,a[0],a[1]),(8.4,b[0],b[1]),(-8.4,b[0],b[1])],away=(0,0,4)) for a,b in zip(P_,P_[1:])]; B.tex('plank',(5.2,1.5,1.0)); [B.poly([(s*8,q[0]*.92,q[1]-.1) for q in P_],toward=(s*99,0,6)) for s in (-1,1)]; B.set((.82,.81,.77),.7); B.box(0,-5.54,.1,3.8,.05,3.8); [B.beam((s*1.9,-5.6,.1),(-s*1.9,-5.6,3.9),.16,.05,up=(0,1,0)) for s in (-1,1)]
with B.at(764,56,gz(764,56)): B.tex('concrete',(3.0,2.9,2.7)); B.cyl((0,0,0),(0,0,15),2.3,seg=20,caps=False); B.set((.62,.64,.65),.35,1); B.lathe([(2.35,15),(1.8,16.2),(.8,16.9),(0,17.1)],0,0,0,20)
for x in (739,734): 
    with B.at(x,57,gz(x,57)): B.set((.62,.64,.65),.35,1); B.lathe([(2.4,0),(2.4,5.4),(.5,7.2),(0,7.2)],0,0,0,18); [B.lathe([(2.43,z),(2.43,z+.05)],0,0,0,18) for z in (1.1,2.2,3.3,4.4)]
with B.at(772,44,gz(772,44)): B.set((.80,.79,.75),.75); B.box(0,0,0,9,8,5.4); B.set((.20,.20,.21),.9); [B.poly([(-4.8,s*4.4,5.3),(4.8,s*4.4,5.3),(4.8,0,8.6),(-4.8,0,8.6)],toward=(0,s*99,99)) for s in (-1,1)]; B.set((.80,.79,.75),.75); [B.poly([(s*4.5,-4,5.4),(s*4.5,4,5.4),(s*4.5,0,8.5)],toward=(s*99,0,5)) for s in (-1,1)]; B.set((.10,.13,.16),.12); [B.box(a,-4.02,z,1,.05,1.4) for a in (-2.8,0,2.8) for z in (1,3.4) if (a,z)!=(0,1)]; B.set((.12,.25,.35),.5); B.box(0,-4.03,.1,1,.05,2.1)
rr=random.Random(4); B.set((.50,.38,.18),.95)
for i in range(1500):
    x=rr.uniform(696,790); y=22+round(rr.uniform(0,17)/.76)*.76+rr.uniform(-.05,.05); z=gz(x,y); a=rr.uniform(-.09,.09); B.cyl((x,y,z-.05),(x+a,y+rr.uniform(-.06,.06),z+rr.uniform(.14,.34)),.016,.012,3,caps=False)
fence([(700,19.5),(740,19.5),(785,19.5)]); fence([(815,19.5),(845,20)])
# our own billboard
with B.at(716,-24,gz(716,-24),-68): B.set((.40,.41,.42),.45,1); [B.cyl((a,.3,-.2),(a,.3,7.6),.16,seg=10) for a in (-3,3)]
WALL.append(dict(x=716,y=-24,z=gz(716,-24)+6.0,w=11,h=4.2,t='HEARTBEAT|OBSERVATORY|Fort Wayne, Indiana',rz=-68,bg='#101b2d',fg='#ffe9c4')); 
with B.at(716,-24,gz(716,-24)+6.0,-68): B.set((.35,.36,.37),.5,1); B.box(0,.06,-2.2,11.2,.10,4.4)
forest(695,24,852,90,34,lambda x,y: y>66 or x<704 or x>822,md=4); forest(695,-76,852,-30,60,lambda x,y: abs(x-801)>20,md=4)
def GROUND():
    global R,M,S,F
    F[:]=rect(690,62,860,95,6)*.8+rect(690,-80,860,-44,8)*.8; S=np.clip((fbm(PX,PY,18,9)-.36)*4,0,1)*np.clip((fbm(PX,PY,3,12)-.25)*3,0,1); R=np.maximum(R,rect(756,-28,784,-19,1.5)*.9); M=np.maximum(M,rect(694,21,794,41,2)*.35*(.5+.5*np.sin(PY*8.3)))
def EXTRA_ROAD(P):
    # the truck lane that swings out to the scale and back
    xs=np.arange(733,816.1,1.5); off=lambda x: 8.1+(-SY-8.1)*float(win(x,733,752,794,815)); 
    for a,b in zip(xs,xs[1:]): q=[(x,float(cy(x))-off(x)+s*1.95,.05) for x,s in ((a,-1),(b,-1),(b,1),(a,1))]; P.mat='lane1'; P.c=(1,1,1,1); P.poly(q,uv=[(x,s) for x,s in ((a,0),(b,0),(b,3.9),(a,3.9))],toward=(a,0,99))
