# Where everything outside stands. One list, used by the building script, the ground picture and the page, so they always agree.
# Each place has its own terms: x = right as you walk out, y = metres from the middle of the mall. world() turns them into the mall's own numbers.
import math,random
def frame(a): c,s=math.cos(math.radians(a-90)),math.sin(math.radians(a-90)); return c,s
LOT,YARD,TRAIL,MAIN=frame(-54),frame(-18),frame(234),frame(90)
def world(F,x,y): c,s=F; return x*c-y*s,x*s+y*c
def local(F,X,Y): c,s=F; return X*c+Y*s,-X*s+Y*c
def heading(F,dx,dy): X,Y=world(F,dx,dy); return math.atan2(Y,X)
sm=lambda a,b,v:(lambda t:t*t*(3-2*t))(max(0,min(1,(v-a)/(b-a))))
# ---- a small, steady noise
def h2(i,j,s): n=(i*374761393+j*668265263+s*2147483647)&0xffffffff; n=((n^(n>>13))*1274126177)&0xffffffff; return ((n^(n>>16))&0xffff)/65535
def vn(x,y,s=0): i,j=math.floor(x),math.floor(y); u,v=x-i,y-j; u=u*u*(3-2*u); v=v*v*(3-2*v); return (h2(i,j,s)*(1-u)+h2(i+1,j,s)*u)*(1-v)+(h2(i,j+1,s)*(1-u)+h2(i+1,j+1,s)*u)*v
def fbm(x,y,s=0,o=3): return sum(vn(x*2**k,y*2**k,s+k)*.5**k for k in range(o))/sum(.5**k for k in range(o))
# ---------------------------------------------------------------- the lot, in its own terms
PITCH=2.7
# a row of stalls: [mouth x or y, back, first line, how many, 0 = stalls open sideways / 1 = stalls open toward the door]
ROWS=[(3.5,8.8,54.4,6,0),(14.1,8.8,54.4,6,0),(20.8,26.1,51.7,8,0),(-3.5,-8.8,54.4,6,0),(79.4,84.7,-19.0,16,1)]
ISLES=[(3.6,51.9,14.0,54.2),(3.6,70.8,14.0,73.0),(-7.4,51.9,-3.6,54.2),(-8.8,70.8,-3.6,73.0)]      # x0,y0,x1,y1: kerbed, with a tree or a lamp
DIVIDE=(21.5,46.4,22.9,61.6); BACK=(-21.4,59.9,22.9,61.6)      # in the yard's terms: the planted strips round Summit Motors
PAVE=(-76.,45.6,26.4,85.0); PAVEY=(-21.5,36.8,22.9,61.6); MASK=(-76.,12.,30.,88.)      # paved ground; the last one is the piece of ground the picture covers
STREET=(98.6,4.7)      # middle and half width of the road past the lot
HEAP=(-22.6,73.9,3.7,12.0); HEAP2=(24.4,83.4,2.6,2.2)      # where the plow left its snow: middle and half sizes
LAMPS=[(8.8,53.0),(8.8,71.9),(-6.2,71.9),(26.9,61.0),(26.9,80.0)]; YLAMPS=[(-14,60.7),(0,60.7),(14,60.7)]
TREES=[('bare_a',5.4,53.0,1.0),('bare_b',12.2,53.1,1.0),('bare_b',5.3,71.9,1.05),('bare_a',12.3,71.9,.95),('bare_a',-5.4,53.1,.92)]
def rowpt(r,i,k):
    """middle of stall i in row r; k = 0..1 from mouth to back. gives x,y and the way in"""
    a,b,s,n,ax=r; t=a+(b-a)*k; u=s+(i+.5)*PITCH; return ((t,u,(1 if b>a else -1,0)) if ax==0 else (u,t,(0,1 if b>a else -1)))
PAINT=[((.50,.50,.49),16),((.30,.31,.32),15),((.115,.12,.125),15),((.016,.016,.018),16),((.21,.010,.009),8),((.012,.038,.12),8),((.045,.06,.075),6),((.24,.20,.145),4),((.02,.05,.035),4),((.13,.03,.022),3)]
def cars():
    """[kind, x, y, heading, colour, snow, far?] in world terms"""
    R=random.Random(20); out=[]; pick=lambda:R.choices([p[0] for p in PAINT],[p[1] for p in PAINT])[0]; last=None
    full={0:(1,2,3,5),1:(0,1,3,4,5),2:(1,2,4,5,6),3:(1,2,4,5),4:(0,1,3,4,5,6,8,9,10,12,13,14)}
    for ri,row in enumerate(ROWS):
        for i in full[ri]:
            x,y,d=rowpt(row,i,.5); kind=R.choices(('sedan','suv','hatch','pickup'),(30,38,17,15))[0]; kind=('suv' if kind=='sedan' else 'sedan') if kind==last else kind; last=kind; back=R.random()<.20; dx,dy=d if not back else(-d[0],-d[1]); j=R.uniform(-.13,.13); q=R.uniform(-.25,.12); x+=j*(d[1]!=0)+q*d[0]; y+=j*(d[0]!=0)+q*d[1]; X,Y=world(LOT,x,y); h=heading(LOT,dx,dy)+math.radians(R.uniform(-1.6,1.6)); c=pick()
            if out and c==out[-1][4]: c=pick()
            out.append([kind,X,Y,h,c,round(max(0,R.uniform(-.55,1.0)),2),0])
    # the far side of the big lot, behind Summit Motors: seen over the hedge, never walked to
    for x0,y0,n,step,fill in((-73,82.0,17,2.7,.62),(-70,74.5,14,2.7,.45),(-66,63.0,9,2.7,.5)):
        for i in range(n):
            if R.random()<fill: X,Y=world(LOT,x0+i*step,y0); out.append([R.choices(('sedan','suv','hatch','pickup'),(30,38,17,15))[0],X,Y,heading(LOT,0,1 if R.random()<.7 else -1),pick(),round(max(0,R.uniform(-.4,1.0)),2),1])
    # parked across the road
    for x,y in((-26,107),(-23.2,107),(-14.6,107),(-6,107),(-3.3,107),(5.1,107),(11,107),(-60,108),(-54.5,108),(-51.7,108),(33,113)): X,Y=world(LOT,x,y); out.append([R.choice(('sedan','suv','hatch','pickup')),X,Y,heading(LOT,0,1),pick(),round(max(0,R.uniform(-.3,1.)),2),1])
    return out
# ---------------------------------------------------------------- the trail
TW=1.25
def tc(y): y=max(y,45); return 3.4*math.sin((y-45)/10.5)+.02*(y-45)
def tdir(y): dx=tc(y+.25)-tc(y-.25); l=math.hypot(dx,.5); return dx/l,.5/l
def tpt_(s,d): x=tc(s); u,v=tdir(s); return x+v*d,s-u*d      # s metres out, d to the right of the middle
def tpt(s,d):
    """past eight metres the side rows run on in parallel, or they would fold over each other on the inside of the bend"""
    q=3.2+4.8*sm(46,52,s); k=max(-q,min(q,d)); x,y=tpt_(s,k); return x+(d-k),s+(y-s)*sm(44.4,50.5,s)
def thalf(s): return TW+3.0*sm(67,71.5,s)+(7.0-TW)*(1-sm(44.2,45.6,s))
TEND=77.0; POND=(6.,103.,24.,21.)
def tground(s,d):
    """how high the snow lies"""
    a=abs(d); w=thalf(s); k=sm(w-.02,w+1.15,a)*(1-.55*sm(76.4,78.4,s)*(1-sm(w,w+2,a))); x,y=tpt(s,d); h=-.05+.012*fbm(x*1.3,y*1.3,5)*(1-k)+k*(.17+.17*fbm(x*.45,y*.45,7)); h+=sm(w+1.5,w+7,a)*(.55*(fbm(x*.13+3,y*.13,9)-.38)); h+=.13*math.exp(-((a-w-1.0)/.55)**2)*(.35+1.1*vn(s*.55,1.7 if d>0 else 8.3,3))
    e=max(sm(20,26,a),sm(79,84,s)); return h*(1-e)+(-.075)*e
def pines():
    """[kind,x,y,z,heading,size] near the trail, in world terms"""
    R=random.Random(9); out=[]; near=[(-5.4,50.2,.70),(6.6,48.8,.62),(9.4,54.2,.86),(-4.9,57.2,.92),(-9.4,54.6,1.0),(11.2,61.4,1.04),(-6.8,63.4,1.04),(9.7,69.6,1.12),(-8.6,71.4,.98),(-12.2,49.0,.84),(13.6,50.4,.90),(-14.6,60.6,1.14),(15.8,57.4,1.08),(14.8,66.6,.98),(-13.6,68.0,1.10),(8.4,78.4,.80),(-7.6,79.8,.88),(-3.9,83.0,.60),(17.4,75.0,1.18),(-17.6,75.4,1.16),(5.0,59.6,.40),(-3.7,68.2,.34),(-19.5,54.2,1.1),(20.5,62.4,1.12)]
    for i,(x,y,k) in enumerate(near): X,Y=world(TRAIL,x,y); d=x-tc(y); out.append(['spruce_'+'abc'[(i*2+i//3)%3],X,Y,tground(y,d)-.03 if y<84 and abs(d)<26 else -.07,R.uniform(0,6.28),k*R.uniform(.95,1.08)])
    return out
def lawn():
    """trees on the snowy ground beside the lot and round the building"""
    L=[]; R=random.Random(31)
    for k,x,y,s in(('spruce_a',31.4,50.6,.92),('spruce_c',33.6,56.8,1.0),('spruce_b',31.2,66.6,.86),('spruce_c',35.0,73.4,1.06),('spruce_a',32.2,80.6,.90),('spruce_b',18.4,40.2,.62),('bare_a',23.8,38.4,1.1),('bare_b',37.5,63.0,1.2)): X,Y=world(LOT,x,y); L.append([k,X,Y,-.07,R.uniform(0,6.28),s])
    for k,x,y,s in(('spruce_b',-25.5,42.0,.80),('spruce_c',-27.0,49.5,.98),('spruce_a',-25.8,57.0,.86),('bare_a',-30.5,53.5,1.15),('spruce_c',-33.0,45.0,1.05)): X,Y=world(YARD,x,y); L.append([k,X,Y,-.07,R.uniform(0,6.28),s])
    return L
def hedges():
    """clipped hedges, cut into pieces of about a metre and a half: [x,y,z,heading,[length,height,half width],[metres along,left end,right end]]"""
    L=[]
    for k,(F,a,b,z,w,h) in enumerate(((LOT,(-21.2,86.9),(24.6,86.9),.0,.95,1.02),(LOT,(28.6,48.0),(28.6,84.6),.0,.95,1.0),(YARD,(-20.6,60.8),(20.2,60.8),.10,.84,.82),(YARD,(22.2,47.4),(22.2,58.6),.10,.80,.80),(MAIN,(8.35,37.3),(8.35,43.2),.06,.86,.78),(MAIN,(-8.35,43.2),(-8.35,37.3),.06,.86,.78))):
        T=math.hypot(b[0]-a[0],b[1]-a[1]); n=round(T/1.5); d=((b[0]-a[0])/T,(b[1]-a[1])/T); hd=heading(F,*d)
        for i in range(n): X,Y=world(F,a[0]+d[0]*T*(i+.5)/n,a[1]+d[1]*T*(i+.5)/n); L.append([X,Y,z,hd,[T/n,h,w/2],[k*31.7+T*i/n,1 if i==0 else 0,1 if i==n-1 else 0]])
    return L
def bushes():
    L=[]; R=random.Random(8); return L      # clipped hedges stand here now
    for i in range(27): X,Y=world(LOT,-20.6+i*1.72+R.uniform(-.2,.2),86.9+R.uniform(-.12,.12)); L.append([X,Y,.02,R.uniform(0,6.28),R.uniform(1.05,1.35)])
    for i in range(21): X,Y=world(LOT,28.6+R.uniform(-.15,.15),48.6+i*1.78); L.append([X,Y,.02,R.uniform(0,6.28),R.uniform(1.0,1.3)])
    for i in range(24): X,Y=world(YARD,-20.2+i*1.74,60.75); L.append([X,Y,.12,R.uniform(0,6.28),R.uniform(.82,1.02)])
    for i in range(6): X,Y=world(YARD,22.2,48.0+i*1.9); L.append([X,Y,.12,R.uniform(0,6.28),R.uniform(.76,.92)])
    return L
def poles():
    """wooden power poles along the near side of the road"""
    return [world(LOT,x,91.6) for x in range(-150,151,38)]

# ---------------------------------------------------------------- across the road: [middle x, front y, width, depth, height, front picture 0-7]
# past the shops on Main Street
MTOWN=[(-46.5,60.5,16,12,6.9,5),(-64,64,12.5,11,6.2,4),(-80,65,12.5,11,6.4,4),(-97,64,13,11,6.2,4),(-114,64.5,12.5,11,6.4,4),(-131,63.5,18,12,4.6,1),(-150,64,12.5,11,6.2,4),(44,60.5,17,12,4.5,1),(62.5,64,12.5,11,6.3,4),(79,65,12.5,11,6.2,4),(97,63,20,12,4.6,0)]
TOWN=[(-98,112,22,14,4.6,3),(-74,114,17,14,5.4,1),(-52,115,21,15,4.4,0),(-29,113,13,12,6.4,4),(-11,114,19,14,4.6,3),(9,116,12,12,6.8,5),(27,118,15,10,4.2,2),(47,113,18,14,5.0,1),(68,115,14,12,6.6,4),(88,112,22,15,4.4,0),(110,114,15,13,6.6,5)]
def fill():
    """bare and evergreen trees further off, as flat pictures: [x, y, height, picture 0-3]"""
    R=random.Random(77); L=[]
    for i in range(40): x,y=world(LOT,R.uniform(-120,125),R.uniform(128,150)); L.append([x,y,R.uniform(8,13),R.choice((2,3,2,3,0))])
    for i in range(14): x,y=world(LOT,R.choice((-1,1))*R.uniform(14,110),R.uniform(104.5,108)); L.append([x,y,R.uniform(6.5,9),R.choice((2,3))])
    for i in range(16): x,y=world(LOT,R.uniform(38,62),R.uniform(40,96)); L.append([x,y,R.uniform(8,13),R.choice((0,1,1,2,3))])
    for i in range(18): x,y=world(YARD,-R.uniform(37,70),R.uniform(30,74)); L.append([x,y,R.uniform(8,13),R.choice((0,1,1,2,3))])
    n=0
    while n<120:      # the woods round the trail, thinner where the pond opens the view
        a=R.uniform(-1.25,1.25); r=R.uniform(26,78); x=math.sin(a)*r; y=50+math.cos(a)*r; q=((x-POND[0])/(POND[2]+3))**2+((y-POND[1])/(POND[3]+2))**2
        if q<1 or abs(x-tc(y))<11 and y<90 or y<46: continue
        X,Y=world(TRAIL,x,y)
        if Y>30 and X>-70: continue
        L.append([X,Y,R.uniform(9,15),R.choice((0,1,1,0,1,2,3))]); n+=1
    for x in(-104,-89,-72,-55.5,53.5,71,88,112): L.append([x+R.uniform(-1,1),R.uniform(60,63),R.uniform(7,9.5),R.choice((2,3))])
    for i in range(26): s=R.choice((-1,1)); L.append([s*R.uniform(20,112),R.uniform(78,96),R.uniform(9,14),R.choice((0,1,2,3,2))])
    for i in range(30): x,y=world(WARE,R.uniform(-62,-44),R.uniform(60,132)); L.append([x,y,R.uniform(9,14),R.choice((0,1,1,2,3))])
    for i in range(26): x,y=world(WARE,R.uniform(-60,4),R.uniform(136,150)); L.append([x,y,R.uniform(9,14),R.choice((0,1,0,2,3))])
    for i in range(26): x,y=world(WARE,R.uniform(-41,-27),R.uniform(39,81)); L.append([x,y,R.uniform(9,14),R.choice((0,1,1,0,2))])
    for x in(-106,-123,-141,-158): L.append([x+R.uniform(-1,1),R.uniform(60,63),R.uniform(7,9.5),R.choice((2,3))])
    return [q for q in L if clear(q[0],q[1])]
WARE=frame(162)
def clear(x,y):
    """the warehouse and its back lot stand here now"""
    a,b=local(WARE,x,y); return not(35<b<131.5 and (-42 if b>82.5 else -25.5)<a<min(22,(45.5-.309*b)/.951))
