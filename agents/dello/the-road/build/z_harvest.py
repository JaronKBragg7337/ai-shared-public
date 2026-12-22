# The woods. Landing on the north side of a gravel logging road; trees fall west, the skidder pulls east to the landing.
FELL=[(34,18),(30,28),(28,38.5),(31,49),(42,53),(41,43.5),(39,33.5),(42,23.5)]
LAND=(62,13)                       # knuckleboom; saw bed at y 18, stems dropped at y 22, truck lane at y 5
clear=lambda x,y: not any(a-25<x<a+2.5 and b-2.8<y<b+2.8 for a,b in FELL) and not(44<x<100 and 2<y<40) and not(-90<x<104 and abs(y)<6) and not(26<x<54 and 9<y<60) and not(8<x<30 and -16<y<-6)
forest(-88,7,140,90,330,clear); forest(-88,-76,140,-6,300,clear)
for x,y in ((3,13),(-3,21),(6.5,25.9),(1,37),(10,43),(-6,49),(57,44),(61,50),(1,54)): tree(x,y,1.0)      # keepers left standing in the cut, for seed
for i,(x,y) in enumerate(FELL): spot('fell%d'%i,x,y)
B.set((.02,.16,.62),.7)
# sorted piles, waiting
logpile(84,20,3.4,8,.25,4); logpile(84,27,3.4,6,.29,3); logpile(91,21.5,3.4,7,.19,4); sign(84,15.6,1.5,1.5,.5,'SAWLOGS',0,True,'#efe9d6','#222'); sign(84,30.4,1.5,1.5,.5,'VENEER',0,True,'#efe9d6','#222'); sign(91,17.4,1.5,1.5,.5,'PALLET',0,True,'#efe9d6','#222')
# crew corner: fuel tank on a trailer, tool box, barrel, spill kit, benches made of slabs, first aid
B.set((.70,.70,.68),.35); B.lathe([(0,-1.1),(.45,-1.1),(.52,-.95),(.52,.95),(.45,1.1),(0,1.1)],92,11.5,1.05,16,'x'); B.set((.1,.1,.11),.5); B.box(92,11.5,.40,2.6,1.1,.12); [B.cyl((92,11.5+s*.62,.33),(92,11.5+s*.78,.33),.33,seg=14) for s in (-1,1)]; B.set((.75,.05,.03),.4); B.box(92,10.97,1.0,.5,.01,.22); solid(92,11.5,2.8,1.6)
barrel(94.6,10.6,(.10,.10,.11)); barrel(95.3,11.1); B.set((.55,.57,.6),.35,1); B.box(89.2,10.8,0,1.2,.55,.6,.03); B.set((.85,.5,.02),.5); B.box(89.2,10.8,.6,.45,.3,.35,.03)
for x,rz in ((76.6,15),(79.3,-10)):
    with B.at(x,10.4,0,rz): B.tex('roughwood',(1.1,1,.85)); B.box(0,0,.40,1.7,.34,.08); B.tex('bark'); [B.cyl((s*.6,0,0),(s*.6,0,.40),.17,seg=10,capmat='logend') for s in (-1,1)]
    solid(x,10.4,1.7,.5)
B.set((.80,.12,.05),.4); B.box(78,10.2,0,.45,.3,.32,.02); B.set((.92,.92,.9),.4); B.box(78,10.2,.32,.46,.31,.08,.02)      # the cooler
B.set((.12,.32,.42),.5); B.box(97,16,0,1.15,1.15,2.15,.03); B.set((.80,.82,.82),.5); B.box(97,16,2.15,1.22,1.22,.14,.05); B.set((.18,.42,.55),.5); B.box(97,15.41,.12,.85,.03,1.95); solid(97,16,1.2,1.2)
sign(101,-5.2,2.1,2.6,1.35,'TIMBER HARVEST|Hard hats past this sign|Stay 2 tree lengths back',0,True,'#f3f0e4','#1b1b1b'); sign(48,8.6,1.75,1.5,1.1,'STOP|Trees falling',0,True,'#c81e1e'); sign(-22,-5.4,1.9,2.2,1.0,'UPPER LANDING|0.6 mi',0,True,'#efe9d6','#222')
[cone(x,y) for x,y in ((46.6,8.9),(49.6,8.9),(80.5,2.9),(55.5,2.9))]
# old stone and downed wood
rr=random.Random(5)
for _ in range(60):
    x,y=rr.uniform(-60,130),rr.choice([-1,1])*rr.uniform(8,50)
    if not clear(x,y) or 44<x<100 and 0<y<36: continue
    g=float(ground(x,y)); B.set(tuple(c*rr.uniform(.7,1.1) for c in (.23,.22,.20)),.9); s=rr.uniform(.25,.8); B.box(x,y,g-.25*s,s*1.4,s,s*.75,s*.22)
for _ in range(34):
    x,y,a=rr.uniform(-60,130),rr.choice([-1,1])*rr.uniform(9,46),rr.uniform(0,3.1)
    if not clear(x,y) or 40<x<100 and 0<y<38: continue
    g=float(ground(x,y)); l=rr.uniform(3,7); B.tex('bark',(.7,.72,.66)); B.cyl((x,y,g+.12),(x+math.cos(a)*l,y+math.sin(a)*l,float(ground(x+math.cos(a)*l,y+math.sin(a)*l))+.10),.17,.09,8,capmat='logend')
# the water bar and culvert keep mud out of the creek
B.set((.45,.46,.47),.5,1); B.cyl((22,-4.8,-.12),(22,4.8,-.12),.24,seg=14,caps=False)
[pole(x,-9.0) for x in (108,140)]
def GROUND():
    global R,M,S,F
    F[:]=1-.0*PX; yard=rect(44,3,99,33,3); R=np.maximum(R,rect(66,1.5,100,9.5,2)*.95); R=np.maximum(R,rect(74,8,99,16,2)*.75)
    M=np.maximum(M,yard*.9); M=np.maximum(M,path([(60,22),(50,28),(40,30),(34,29)],2.6)); M=np.maximum(M,path([(50,28),(46,38),(40,46),(38,54)],2.3)); M=np.maximum(M,path([(56,22),(46,20),(38,20)],2.3)); M*=(1-R*.8); F=F*(1-.6*yard)
    S=np.clip((fbm(PX,PY,16,9)-.50)*5,0,1)*np.clip((fbm(PX,PY,3,12)-.30)*3,0,1)*.85
