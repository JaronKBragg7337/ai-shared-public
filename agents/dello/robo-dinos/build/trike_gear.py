# what goes on its back: the travelling cabin on springs, a load of cargo, a working saddle; and the game cannons and lamps
from trike_limbs import *
G_='carriage'; F0=3.66                      # the cabin floor
Y0,Y1,XW=-.92,1.72,1.0                      # deck: front, back, half width
TEAL,OX,CRM,WAL=(.040,.105,.110),(.22,.040,.026),(.72,.64,.48),(.46,.34,.26)
def turned(g,p,h,r,mat='wood',tint=None,n=9,**k):
    """a turned post: square foot, rings, slim middle"""
    s=[(0,1.25),(.05,1.25),(.055,.85),(.07,1.15),(.09,1.15),(.10,.80),(.45,.98),(.80,.72),(.86,.72),(.875,1.12),(.90,1.12),(.91,.85),(.93,1.25),(1,1.25)]; g.lathe(p,(0,0,1),[(a*h,b*r) for a,b in s],n,mat,**{**k,**(dict(tint=tint) if tint else {})})
def strap(g,y,lift,w=.045,tint=LEATH,b0=0.,b1=1.,n=22,buckle=.47,mat='cloth'):
    a=ay(y); bb=np.linspace(b0,b1,dn(n,18)); a_=np.full(len(bb),a)
    for sg in(1,-1):
        m=A(sg,1,1); g.sweep(TORSO.at(a_,bb)*m+TORSO.nat(a_,bb)*m*lift,[(-w,-.007),(w,-.007),(w,.009),(-w,.009)],N=TORSO.nat(a_,bb)*m,mat=mat,tint=tint)
        if buckle: p,n_=grid(TORSO,a,buckle); g.box(M4(basis(n_*m,(0,1,0)),(p+n_*(lift+.016))*m),.12,.13,.018,'brass',.006); g.box(M4(basis(n_*m,(0,1,0)),(p+n_*(lift+.026))*m),.075,.018,.018,'steel',.005)
def lantern(g,c,s=1.,arm=None):
    """c = where it hangs from"""
    c=np.asarray(c,float); z=A(0,0,1)
    if arm is not None: g.hose([arm,(np.asarray(arm)+c)/2+z*.05*s,c+z*.03*s,c],.010*s,6,'brass',3)
    t=c-z*.05*s; g.hose([c+z*.01*s,c-z*.02*s,t],.006*s,5,'brass',2); g.lathe(t-z*.055*s,z,[(0,.085*s),(.012*s,.088*s),(.040*s,.040*s),(.050*s,.026*s),(.060*s,.012*s)],12,'brass',cap=(1,1)); g.lathe(t-z*.200*s,z,[(0,.050*s),(.03*s,.056*s),(.115*s,.056*s),(.145*s,.046*s)],10,'glow',cap=(0,0)); g.lathe(t-z*.235*s,z,[(0,.045*s),(.010*s,.075*s),(.030*s,.075*s),(.040*s,.055*s)],12,'brass')
    for i in range(4): a=math.pi/4+i*math.pi/2; o=A(math.cos(a),math.sin(a),0)*.070*s; g.cyl(t+o-z*.205*s,t+o-z*.050*s,.0055*s,5,'brass',ch=0)
def cushion(g,m,sx,sy,sz,tint,nx=3,ny=1,mat='cloth'):
    """a buttoned pad: puffed squares side by side"""
    for i in range(nx):
        for k in range(ny): g.box(m@M4(None,((i-(nx-1)/2)*sx/nx,(k-(ny-1)/2)*sy/ny,0)),sx/nx*.995,sy/ny*.995,sz,mat,min(.035,sz*.42),tint=tint)
def plank(g,a,b,w,t,up,tint=WAL,var=.35,mat='wood',**k): c=1-var/2+var*g.rng.random(); g.beam(a,b,w,t,mat,up=up,tint=tuple(x*c for x in tint),**k)
def flat(g,c,x,y,w,h,cell):
    """lettering on a flat board: x = reading direction, y = up"""
    u0,v0,u1,v1=kit.CELLS[cell]; c,x,y=[np.asarray(q,float) for q in(c,x,y)]; V=[c-x*w/2-y*h/2,c+x*w/2-y*h/2,c+x*w/2+y*h/2,c-x*w/2+y*h/2]; g.add(V,[(0,1,2,3)],'decal',uv=[[(u0,1-v1),(u1,1-v1),(u1,1-v0),(u0,1-v0)]])
SPR=[('cs1.L',-.52),('cs2.L',1.28)]
def carriage():
    lo=kit.DET<1
    # ============ the frame that is strapped to the back ============
    g=piece('carr_frame','hips',G_,False); yy=np.linspace(1.58,-.54,14); aa=[ay(y) for y in yy]; bR=.205
    for sg in(1,-1):
        m=A(sg,1,1); N=[TORSO.nat(a,bR)*m for a in aa]; Q=[TORSO.at(a,bR)*m for a in aa]
        g.sweep([q+n*.040 for q,n in zip(Q,N)],[(-.15,-.022),(.15,-.022),(.165,0),(.13,.030),(-.13,.030),(-.165,0)],N=N,mat='cloth',tint=LEATH); g.sweep([q+n*.105 for q,n in zip(Q,N)],[(-.045,-.045),(.045,-.045),(.045,-.030),(.018,-.020),(.018,.022),(.045,.030),(.045,.045),(-.045,.045),(-.045,.030),(-.018,.022),(-.018,-.020),(-.045,-.030)],N=N,mat='dark')
    for y in(1.28,.38,-.52):
        p,n=grid(TORSO,ay(y),bR); z=p[2]+.175; g.beam((-.60,y,z),(.60,y,z),.10,.09,'dark'); 
        for sg in(1,-1): g.box(M4(None,(sg*p[0]*1.02,y,z-.055)),.13,.14,.05,'steel',.01); g.bolts((sg*p[0]*1.02,y,z+.045),(0,0,1),.04,4,r=.012)
    for (nm,y) in SPR:   # outriggers with the lower spring eye
        z=grid(TORSO,ay(y),bR)[0][2]+.175; lz=2.985
        for sg in(1,-1):
            g.hose([(sg*.52,y,z),(sg*.74,y,z-.02),(sg*.88,y,z-.14),(sg*.93,y,lz)],.042,9,'steel',3); g.beam((sg*.60,y,z-.25),(sg*.90,y,lz-.02),.06,.05,'dark'); g.beam((sg*.62,y,z-.02),(sg*.60,y,z-.27),.05,.05,'dark'); g.box(M4(None,(sg*.93,y,lz-.045)),.14,.13,.05,'dark',.012)
    strap(g,-.50,.050); strap(g,.20,.050); strap(g,1.98,.056,b0=.0,b1=1.,w=.040,buckle=.36)
    for sg in(1,-1): m=A(sg,1,1); yq=np.linspace(1.55,1.98,5); g.sweep([TORSO.at(ay(y),.205)*m+TORSO.nat(ay(y),.205)*m*.075 for y in yq],[(-.03,-.006),(.03,-.006),(.03,.008),(-.03,.008)],N=[TORSO.nat(ay(y),.205)*m for y in yq],mat='cloth',tint=LEATH)
    # ============ springs: a coil round a damper, lower half on the body, upper half on the cabin ============
    for nm,y in SPR:
        a,b=A(.93,y,2.985),A(.86,y,3.545); u=nrm(b-a); L=np.linalg.norm(b-a); A1,B1=nm+'_a',nm+'_b'; PIST.append((A1,'hips',a,B1,'cabin',b)); s1=piece('spring_%s'%nm,A1,G_); s1.lathe(a,u,[(0,.052),(.02,.085),(.045,.098),(.060,.098),(.065,.050),(L*.52,.050),(L*.52,.030)],16,'dark',cap=(1,0)); coil(s1,a+u*.062,b-u*.070,.078,.0155,5.2,'steel',per=8,n=4); s1.cyl(a-A(0,.075,0),a+A(0,.075,0),.034,12,'brass')
        s2=piece('damper_%s'%nm,B1,G_); s2.lathe(b,-u,[(0,.052),(.02,.085),(.045,.098),(.060,.098),(.066,.026),(L*.66,.026)],16,'steel',cap=(1,1)); s2.cyl(b-A(0,.075,0),b+A(0,.075,0),.034,12,'brass')
    # ============ floor ============
    g=piece('cabin_floor','cabin',G_,False)
    for x in(-.86,-.30,.30,.86): g.beam((x,Y0+.02,F0-.10),(x,Y1-.02,F0-.10),.075,.10,'dark')
    for y in(Y0+.06,-.52,.38,1.28,Y1-.06): g.beam((-XW+.02,y,F0-.085),(XW-.02,y,F0-.085),.07,.075,'dark')
    n=19; dy=(Y1-Y0)/n
    for i in range(n): plank(g,(-XW,Y0+dy*(i+.5),F0-.018),(XW,Y0+dy*(i+.5),F0-.018),dy-.010,.036,(0,0,1),(.62,.50,.40),c=.005)
    for sg in(1,-1): g.box(M4(None,(sg*(XW+.012),(Y0+Y1)/2,F0-.045)),.030,Y1-Y0+.05,.115,'steel',.008); g.box(M4(None,(sg*(XW+.030),(Y0+Y1)/2,F0-.012)),.014,Y1-Y0+.06,.022,'brass',.004)
    for y in(Y0,Y1): g.box(M4(None,(0,y,F0-.045)),2*XW+.05,.030,.115,'steel',.008)
    # ============ half walls, posts, rails, benches ============
    g=piece('cabin_body','cabin',G_,False); HP_=1.62; D0,D1=-.06,.42   # the way in, on the left, between the benches
    posts=[(XW-.05,Y0+.05),(XW-.05,D0),(XW-.05,D1),(XW-.05,Y1-.05),(-XW+.05,Y0+.05),(-XW+.05,.18),(-XW+.05,Y1-.05)]
    for x,y in posts: turned(g,(x,y,F0),HP_,.036,tint=WAL)
    def wall(p,q,out):
        p=A(*p,0); q=A(*q,0); d=nrm(q-p); L=np.linalg.norm(q-p); o=A(*out,0); fl=lambda h: .045*min(1,h/.55); m=lambda t,h,e=0.: p+d*t+o*(fl(h)+e)+A(0,0,F0+h)
        for h0,h1 in((.0,.20),(.20,.40),(.40,.60)): plank(g,m(.035,(h0+h1)/2+.01),m(L-.035,(h0+h1)/2+.01),h1-h0-.008,.026,nrm(o+A(0,0,-.09)) if False else o,TEAL,.22,'paint',c=.006)
        g.beam(m(.02,.615),m(L-.02,.615),.060,.050,'wood',up=(0,0,1),tint=WAL); g.beam(m(.02,.02,.016),m(L-.02,.02,.016),.045,.05,'steel',up=(0,0,1)); g.hose([m(.0,.88),m(L/2,.88),m(L,.88)],.021,8,'brass',2)
        k=max(2,int(L/.125)); 
        for i in range(1,k): t=L*i/k; c=m(t,.64); g.lathe(c,(0,0,1),[(0,.017),(.03,.011),(.12,.018),(.20,.010),(.23,.015)],5,'brass' if i%4==0 else 'wood',cap=(0,0),**({} if i%4==0 else dict(tint=WAL)))
        k=max(1,int(L/.5))
        for i in range(k+1): t=.05+(L-.10)*i/k; g.beam(m(t,.03,.020),m(t,.585,.020),.040,.016,'brass' if False else 'steel',up=d,c=.004)
    e=.05; wall((XW-e,Y0+.05),(XW-e,D0),(1,0)); wall((XW-e,D1),(XW-e,Y1-.05),(1,0)); wall((-XW+e,Y0+.05),(-XW+e,.18),(-1,0)); wall((-XW+e,.18),(-XW+e,Y1-.05),(-1,0)); wall((-XW+e,Y0+.05),(XW-e,Y0+.05),(0,-1)); wall((-XW+e,Y1-.05),(XW-e,Y1-.05),(0,1))
    zt=F0+HP_
    for sg in(1,-1): g.beam((sg*(XW-.05),Y0-.12,zt+.035),(sg*(XW-.05),Y1+.12,zt+.035),.085,.075,'wood',up=(0,0,1),tint=WAL)
    for y in(Y0+.05,Y1-.05): g.beam((-XW-.08,y,zt+.03),(XW+.08,y,zt+.03),.075,.075,'wood',up=(0,0,1),tint=WAL)
    for x,y in posts:   # curved braces under the beams
        for dd in(1,-1):
            if (y<Y0+.1 and dd<0) or (y>Y1-.1 and dd>0): continue
            g.hose([(x,y,zt-.26),(x,y+dd*.05,zt-.13),(x,y+dd*.13,zt-.04),(x,y+dd*.24,zt+.0)],.015,5,'dark',2)
    SEATS.clear()
    for y,fc,bk in((-.56,1,Y0+.10),(1.36,-1,Y1-.10)):     # benches: fc = the way the sitter looks along +y / -y
        zc=F0+.40; g.box(M4(None,(0,y,F0+.19)),1.74,.44,.34,'wood',.012,tint=(.50,.38,.30)); g.box(M4(None,(0,y+fc*.235,F0+.355)),1.78,.05,.05,'brass',.012)
        for x in(-.58,0,.58): g.box(M4(None,(x,y+fc*.226,F0+.18)),.46,.012,.20,'paint',.004,tint=TEAL); g.lathe((x,y+fc*.232,F0+.18),(0,fc,0),[(0,.018),(.02,.018),(.026,.010)],8,'brass')
        cushion(g,M4(None,(0,y+fc*.01,zc)),1.74,.46,.115,OX,6,1); cushion(g,M4(rx(fc*9),(0,bk+fc*.055,F0+.72)),1.74,.10,.50,OX,6,1); g.box(M4(rx(fc*9),(0,bk+fc*.005,F0+.74)),1.80,.028,.56,'wood',.008,tint=WAL); g.hose([(-.88,bk-fc*.03,F0+1.01),(0,bk-fc*.03,F0+1.01),(.88,bk-fc*.03,F0+1.01)],.024,8,'brass',2)
        for x in(-.60,0,.60): SEATS.append(([x,round(y-fc*.02,3),round(zc+.0575+.10,3)],'back' if fc>0 else 'forward'))
    # rolled canvas blinds under the eaves, one on each open side
    for sg in(1,-1):
        for y0,y1 in(((Y0+.10,D0-.05),(D1+.05,Y1-.10)) if sg>0 else ((Y0+.10,.13),(.23,Y1-.10))):
            x=sg*(XW+.015); g.lathe((x,y0,zt-.075),(0,1,0),[(0,.030),(.012,.056),(y1-y0-.012,.056),(y1-y0,.030)],10,'cloth',tint=CRM)
            for t in(.2,.8): y=y0+(y1-y0)*t; g.lathe((x,y-.015,zt-.075),(0,1,0),[(0,.060),(.03,.060)],10,'cloth',cap=(0,0),tint=LEATH); g.box(M4(None,(x+sg*.062,y,zt-.085)),.008,.022,.030,'brass',.003)
    c=A(0,.40,zt+.50); g.beam((-.40,.40,zt+.52),(.40,.40,zt+.52),.05,.05,'wood',tint=WAL); lantern(g,c,1.15)
    for sx in(1,-1):
        for y,o in((Y0,-1),(Y1,1)): lantern(g,(sx*(XW+.10),y+o*.17,zt-.10),1.05,arm=(sx*(XW-.05),y+o*.02,zt-.02))
    # a sign on each side, over the way in
    for sg in(1,-1):
        c=A(sg*(XW+.055),.18,zt-.165); g.box(M4(None,c),.024,.74,.185,'wood',.008,tint=(.30,.17,.11)); flat(g,c+A(sg*.0135,0,0),(0,sg,0),(0,0,1),.68,.152,'hb')
        for q in(-.28,.28): g.cyl(c+A(-sg*.004,q,.09),c+A(-sg*.03,q,.20),.006,5,'brass',ch=0)
    # ============ shingled roof ============
    g=piece('cabin_roof','cabin',G_,False); XE,HR=1.30,.60; ZR=zt+.10+HR*.905; ya,yb=Y0-.30,Y1+.30
    pr=lambda s: (s*XE,ZR-HR*(1-(1-s)**1.55)); tn=lambda s:nrm(A(XE,0,-HR*1.55*max(1e-3,(1-s))**.55))
    S=np.linspace(0,1,9)
    for sg in(1,-1):   # boards under, rafters
        V=[]; 
        for s_ in S: x,z=pr(s_); V+=[(sg*x,ya+.02,z-.012),(sg*x,yb-.02,z-.012)]
        F=[(2*i,2*i+1,2*i+3,2*i+2) for i in range(8)]; F=F if sg<0 else [f[::-1] for f in F]; V=np.array(V); n0=np.cross(V[F[0][1]]-V[F[0][0]],V[F[0][2]]-V[F[0][0]]); F=[f[::-1] for f in F] if n0[2]>0 else F; g.add(V,F,'wood',tint=(.70,.55,.42))
        for y in np.linspace(ya+.10,yb-.10,4 if lo else 7): g.sweep([A(sg*pr(s_)[0],y,pr(s_)[1]-.045) for s_ in np.linspace(.02,.985,5 if lo else 8)],[(-.024,-.032),(.024,-.032),(.024,.03),(-.024,.03)],N=[(0,0,1)]*(5 if lo else 8),mat='wood',tint=WAL)
        rows=7 if lo else 11; ed=1.0/rows
        for r in range(rows):
            s1=1.02-r*ed; s0=max(0.,s1-ed*1.45); y=ya-.0+(-.07 if r%2 else 0)*g.rng.random(); base=(.86,.66,.50)
            while y<yb-.02:
                w=min((.19 if lo else .115)+.085*g.rng.random(),yb-y); 
                if yb-y-w<.05: w=yb-y
                j=.012*(g.rng.random()-.5); s1_=s1+j; x1,z1=pr(min(s1_,1.)); x0,z0=pr(s0); d=nrm(A(x1-x0,0,z1-z0)); 
                if s1_>1: x1+=d[0]*(s1_-1)*XE; z1+=d[2]*(s1_-1)*XE
                n_=A(-d[2],0,d[0]); h1=.034+.010*g.rng.random(); a0,a1=y+.004,y+w-.004; c=.62+.62*g.rng.random(); t=(base[0]*c,base[1]*c,base[2]*c) if g.rng.random()>.10 else (.50*c,.56*c,.34*c)
                P0=A(x0,0,z0)+n_*.004; P1=A(x1,0,z1); V=[P0+A(0,a0,0),P0+A(0,a1,0),P1+n_*h1+A(0,a1,0),P1+n_*h1+A(0,a0,0),P1+A(0,a1,0),P1+A(0,a0,0)]; V=[q*A(sg,1,1) for q in V]; F=[(0,1,2,3),(3,2,4,5),(0,3,5),(1,4,2)]; F=F if sg<0 else [f[::-1] for f in F]; V=np.array(V); f=F[0]; q=np.cross(V[f[1]]-V[f[0]],V[f[2]]-V[f[0]]); F=F if q[2]>0 else [f[::-1] for f in F]; g.add(V,F,'wood',tint=t); y+=w
        for y,o in((ya,-1),(yb,1)):   # curved boards on the gable ends
            g.sweep([A(sg*pr(s_)[0],y+o*.012,pr(s_)[1]-.030) for s_ in np.linspace(0,1.0,9)],[(-.018,-.085),(.018,-.085),(.018,.055),(-.018,.055)],N=[(0,0,1)]*9,mat='paint',tint=TEAL); g.lathe(A(sg*XE,y+o*.012-.03,pr(1.)[1]-.045),(0,1,0),[(0,.030),(.006,.045),(.054,.045),(.06,.030)],10,'brass')
        x,z=pr(1.0); g.hose([(sg*(x+.03),ya,z+.0),(sg*(x+.03),(ya+yb)/2,z-.0),(sg*(x+.03),yb,z)],.020,8,'brass',3)
    for i in range(1): g.lathe((0,ya-.03,ZR+.012),(0,1,0),[(0,.040),(.01,.060),(yb-ya+.05,.060),(yb-ya+.06,.040)],10,'brass')
    for y in np.linspace(ya+.25,yb-.25,5): g.lathe((0,y,ZR+.012),(0,1,0),[(0,.060),(.01,.072),(.04,.072),(.05,.060)],10,'brass',cap=(0,0))
    for y,o in((Y0+.05,-1),(Y1-.05,1)):   # gable boards with a round window
        s_=np.linspace(-.76,.76,17); po=[(-.98,zt+.06)]+[(math.copysign(pr(abs(q))[0],q),pr(abs(q))[1]-.075) for q in s_]+[(.98,zt+.06)]; m=M4(np.stack([A(1,0,0),A(0,0,1),A(0,-1,0)],1),(0,y+.014,0)); ho=[(math.cos(a)*.125,zt+.30+math.sin(a)*.125) for a in np.arange(16)*math.pi/8]; g.plate(m,[(x,z) for x,z in po],.028,'paint',.004,holes=[ho],tint=TEAL); g.lathe((0,y-.030,zt+.30),(0,1,0),[(0,.118),(0,.150),(.010,.160),(.050,.160),(.060,.150),(.060,.118)],18,'brass',cap=(0,0))
        for a in(0,90): g.box(M4(ry(a),(0,y,zt+.30)),.25,.018,.014,'brass',.003)
    for y,o in((ya,-1),(yb,1)):   # three little horns on each end of the ridge, after the animal that carries it
        c=A(0,y+o*.01,ZR+.03)
        for sx in(1,-1): g.sweep([c+A(sx*.02,0,.0),c+A(sx*.085,o*.05,.10),c+A(sx*.115,o*.13,.20),c+A(sx*.105,o*.23,.27)],circ(.026,8),mat='brass',scale=[1.1,.9,.6,.08])
        g.sweep([c+A(0,o*.01,-.05),c+A(0,o*.09,-.02),c+A(0,o*.16,.04)],circ(.024,8),mat='brass',scale=[1.1,.8,.08]); g.lathe(c-A(0,.045,0),(0,1,0),[(0,.05),(.01,.078),(.08,.078),(.09,.05)],12,'brass')
    # ============ steps down the left side ============
    g=piece('cabin_steps','cabin',G_,False); yc=(D0+D1)/2; a=A(1.045,yc,F0-.03); b=A(1.50,yc,1.27); d=nrm(b-a); L=np.linalg.norm(b-a); hw=.215
    for sg in(1,-1):
        g.beam(a+A(0,sg*hw,0),b+A(0,sg*hw,0),.030,.095,'dark',up=(0,1,0)); g.lathe(b+A(0,sg*hw,0)-d*.02,d,[(0,.030),(.01,.050),(.05,.050),(.06,.034)],10,'rubber')
        ou=nrm(np.cross(A(0,1,0),d)); ou=ou if ou[0]>0 else -ou; w_=A(0,sg*(hw+.012),0); g.hose([a+w_+A(-.05,0,.90),a+w_+A(.07,0,.89),a+w_+d*.10+ou*.20+A(0,0,.45),a+w_+d*L*.30+ou*.185,a+w_+d*L*.62+ou*.185,a+w_+d*L*.80+ou*.17,a+w_+d*L*.86+ou*.02],.0145,8,'brass',4)
        for q in(.30,.62): g.cyl(a+w_+d*L*q,a+w_+d*L*q+ou*.185,.010,6,'steel')
    n=9
    for i in range(n): c=a+d*L*(.085+.108*i); g.box(M4(None,c+A(.005,0,0)),.150,2*hw-.02,.030,'wood',.007,tint=(.66,.50,.38)); g.box(M4(None,c+A(.078,0,.002)),.012,2*hw-.03,.034,'brass',.003)
    for q in(.30,.66): g.cyl(a+d*L*q+A(-.03,-hw,0),a+d*L*q+A(-.03,hw,0),.014,8,'steel')
    for sg in(1,-1): c=a+d*L*.30+A(-.03,sg*.12,0); g.cyl(c,c+A(-.09,0,.01),.018,7,'steel'); g.cyl(c+A(-.09,0,.01),c+A(-.125,0,.012),.034,9,'rubber')
    # ============ luggage behind ============
    g=piece('cabin_rack','cabin',G_,False); ye=2.34; z=F0-.06
    for x in(-.70,-.24,.24,.70): g.beam((x,Y1-.02,z),(x,ye,z),.045,.05,'dark'); g.beam((x,Y1+.02,z-.24),(x,ye-.12,z-.02),.03,.03,'steel') if abs(x)>.5 else 0
    for i in range(5): plank(g,(-.76,Y1+.085+.118*i,z+.038),(.76,Y1+.085+.118*i,z+.038),.098,.024,(0,0,1),(.62,.50,.40))
    g.hose([(-.76,Y1+.03,z+.30),(-.76,ye-.05,z+.30),(-.70,ye,z+.30),(.70,ye,z+.30),(.76,ye-.05,z+.30),(.76,Y1+.03,z+.30)],.016,8,'brass',3)
    for x,y in((-.76,ye-.08),(.76,ye-.08),(-.25,ye),(.25,ye),(-.70,ye),(.70,ye)): g.cyl((x,y,z),(x,y,z+.30),.012,7,'brass')
    zz=z+.05
    def trunk(c,sx,sy,sz,t):
        c=A(*c); g.box(M4(None,c+A(0,0,sz*.36)),sx,sy,sz*.72,'cloth',.02,tint=t); g.lathe(c+A(-sx/2,0,sz*.70),(1,0,0),[(0,sy*.46),(.012,sy*.5),(sx-.012,sy*.5),(sx,sy*.46)],14,'cloth',tint=t)
        for q in(-.32,.32): g.box(M4(None,c+A(q*sx,0,sz*.36)),.045,sy+.014,sz*.74,'cloth',.006,tint=LEATH); g.lathe(c+A(q*sx-.022,0,sz*.70),(1,0,0),[(0,sy*.512),(.045,sy*.512)],14,'cloth',cap=(0,0),tint=LEATH); g.box(M4(None,c+A(q*sx,sy/2+.012,sz*.60)),.055,.014,.05,'brass',.004)
        g.box(M4(None,c+A(0,sy/2+.008,sz*.66)),.08,.016,.07,'brass',.005)
    trunk((-.33,Y1+.31,zz),.72,.42,.44,(.12,.055,.03)); g.box(M4(None,(.33,Y1+.30,zz+.15)),.50,.44,.30,'wood',.012,tint=(.80,.62,.45))
    for x in(.10,.56): g.box(M4(None,(x,Y1+.30,zz+.15)),.035,.455,.315,'steel',.005)
    for k,(x,y,zq,t) in enumerate(((.20,Y1+.22,zz+.385,(.30,.06,.04)),(.20,Y1+.40,zz+.385,(.06,.15,.15)))): g.lathe((x-.16,y,zq),(1,0,0),[(0,.035),(.008,.082),(.012,.085),(.56,.085),(.564,.082),(.572,.035)],12,'cloth',tint=t); [g.lathe((x-.16+q,y,zq),(1,0,0),[(0,.090),(.03,.090)],12,'cloth',cap=(0,0),tint=LEATH) for q in(.10,.44)]
    coil(g,A(-.33,Y1+.31,zz+.53),A(-.33,Y1+.31,zz+.62),.13,.019,3.2,'cloth',per=12,n=6,tint=(.55,.42,.24))
    # water barrel and tools hung on the right side
    c=A(-XW-.19,1.10,F0-.02); g.lathe(c-A(0,.27,0),(0,1,0),[(0,.135),(.03,.150),(.27,.178),(.51,.150),(.54,.135)],16,'wood',tint=(.72,.54,.40))
    for q in(.05,.19,.35,.49): r=.152+.022*(1-abs(q-.27)/.22); g.lathe(c+A(0,q-.27-.015,0),(0,1,0),[(0,r),(.004,r+.006),(.026,r+.006),(.03,r)],16,'steel',cap=(0,0))
    g.lathe(c+A(-.13,-.17,-.12),nrm(A(-.7,0,-.7)),[(0,.016),(.05,.016),(.055,.024),(.075,.024)],8,'brass')
    for y in(.93,1.27): g.hose([(-XW+.0,y,F0+.02),(-XW-.19,y,F0+.175),(-XW-.375,y,F0-.02),(-XW-.19,y,F0-.215),(-XW+.0,y,F0-.10)],.013,6,'dark',4)
SEATS=[]
def cargo():
    g=piece('cargo','hips','cargo',False); yy=np.linspace(1.50,-.50,12); bR=.205
    for sg in(1,-1):
        m=A(sg,1,1); N=[TORSO.nat(ay(y),bR)*m for y in yy]; Q=[TORSO.at(ay(y),bR)*m for y in yy]; g.sweep([q+n*.036 for q,n in zip(Q,N)],[(-.12,-.02),(.12,-.02),(.12,.022),(-.12,.022)],N=N,mat='rubber'); g.sweep([q+n*.095 for q,n in zip(Q,N)],[(-.04,-.04),(.04,-.04),(.04,.04),(-.04,.04)],N=N,mat='dark')
    z=3.42
    for y in(1.35,.45,-.42): p=grid(TORSO,ay(y),bR)[0]; g.beam((-.98,y,z),(.98,y,z),.09,.08,'dark'); [g.beam((sg*p[0],y,p[2]+.10),(sg*p[0],y,z),.10,.10,'steel') for sg in(1,-1)]
    for x in(-.92,-.46,0,.46,.92): g.beam((x,-.52,z+.06),(x,1.48,z+.06),.10,.035,'steel')
    z+=.08; strap(g,-.50,.050); strap(g,.20,.050); strap(g,1.98,.056,w=.040,buckle=.36)
    def crate(x,y,zz,sx,sy,sz,t,m='paint',r=0.):
        M=M4(rz(r),(x,y,zz+sz/2)); g.box(M,sx,sy,sz,m,.022,tint=t)
        for a in(-1,1):
            for b in(-1,1): g.box(M@M4(None,(a*(sx/2-.018),b*(sy/2-.018),0)),.065,.065,sz+.016,'steel',.007)
        for a in(-1,1): g.box(M@M4(None,(0,a*(sy/2+.006),sz*.12)),.18,.018,.045,'dark',.005); g.box(M@M4(None,(a*(sx/2+.006),0,sz*.12)),.018,.18,.045,'dark',.005)
    crate(-.44,-.12,z,.86,.70,.58,(.45,.42,.20)); crate(.46,-.14,z,.80,.66,.46,(.55,.12,.05)); crate(.44,-.12,z+.46,.64,.54,.34,(.78,.70,.52),r=6); crate(-.40,-.12,z+.58,.70,.50,.30,(.80,.62,.45),'wood',-5)
    def keg(c,d,r,L,t,m='paint'):
        d=nrm(d); c=A(*c)-d*L/2; g.lathe(c,d,[(0,r*.86),(.012,r*.97),(L*.10,r),(L*.32,r),(L*.335,r*1.045),(L*.36,r*1.045),(L*.375,r),(L*.625,r),(L*.64,r*1.045),(L*.665,r*1.045),(L*.68,r),(L*.90,r),(L-.012,r*.97),(L,r*.86)],18,m,tint=t); g.lathe(c+d*(L-.004),d,[(0,.035),(.02,.035),(.026,.022)],8,'brass')
        for q in(.02,.98): g.lathe(c+d*(L*q-.012),d,[(0,r*.99),(.005,r*1.03),(.02,r*1.03),(.024,r*.99)],18,'steel',cap=(0,0))
    for i,(x,y,t) in enumerate(((-.62,.72,(.06,.17,.18)),(-.06,.70,(.62,.34,.05)),(.52,.72,(.06,.17,.18)),(-.36,1.24,(.62,.34,.05)),(.24,1.24,(.30,.05,.03)))): keg((x,y,z+.40),(0,0,1),.262,.80,t)
    keg((.0,.98,z+1.02),(1,0,0),.215,.86,(.55,.50,.40))
    # fuel cans on both sides, hung on racks off the ribs
    for sg in(1,-1):
        g.beam((sg*1.00,-.42,z-.06),(sg*1.00,1.35,z-.06),.05,.05,'dark')
        for i,y in enumerate((-.20,.02,.24,.46)): t=((.42,.05,.03),(.13,.15,.07))[i%2]; g.box(M4(None,(sg*1.10,y,z+.13)),.17,.19,.40,'paint',.03,tint=t); g.box(M4(None,(sg*1.10,y,z+.36)),.03,.13,.03,'dark',.008); g.lathe((sg*1.10,y-.05,z+.32),nrm(A(0,-.5,1)),[(0,.028),(.05,.028)],8,'brass')
        g.hose([(sg*1.20,-.32,z+.20),(sg*1.205,.13,z+.20),(sg*1.20,.58,z+.20)],.012,6,'cloth',2,tint=(.75,.35,.05)); g.box(M4(None,(sg*1.10,.13,z-.09)),.22,.94,.03,'steel',.006)
    for y,h,hw in((-.28,.90,.885),(.02,.90,.885),(.62,.815,.80),(.82,.815,.80),(1.24,.815,.53)):
        P_=[(-hw,y,z),(-hw,y,z+h*.55),(-hw,y,z+h*.97),(-hw+.03,y,z+h+.008),(0,y,z+h+.012),(hw-.03,y,z+h+.008),(hw,y,z+h*.97),(hw,y,z+h*.55),(hw,y,z)]; N=[(-1,0,0)]*2+[(-1,0,.3),(-.3,0,1),(0,0,1),(.3,0,1),(1,0,.3)]+[(1,0,0)]*2; g.sweep(P_,[(-.026,-.004),(.026,-.004),(.026,.006),(-.026,.006)],N=N,mat='cloth',tint=(.75,.33,.04)); g.box(M4(None,(hw+.008,y,z+h*.35)),.020,.07,.10,'steel',.005)
def saddle():
    g=piece('saddle','hips','saddle',False); y0=-.10; TOP=lambda y: float(TORSO.at(ay(y),0.)[2]); z=TOP(y0)+.05
    aa=np.linspace(ay(.72),ay(-.56),12); bb=np.linspace(0,.40,9)
    for sg in(1,-1):   # blanket
        u,v=np.meshgrid(aa,bb,indexing='ij'); Q=(TORSO.at(u,v)+TORSO.nat(u,v)*.052)*A(sg,1,1); V=Q.reshape(-1,3); F=[(i*9+k,(i+1)*9+k,(i+1)*9+k+1,i*9+k+1) for i in range(11) for k in range(8)]; n=np.cross(V[F[0][1]]-V[F[0][0]],V[F[0][3]]-V[F[0][0]]); F=F if n[2]>0 else [f[::-1] for f in F]; A1=[f for j,f in enumerate(F) if (j//8) in(1,9)]; A2=[f for j,f in enumerate(F) if (j//8) not in(1,9)]; g.add(V,A2,'cloth',tint=TEAL); g.add(V,A1,'cloth',tint=CRM); g.add(V-A(0,0,.012),[f[::-1] for f in F],'cloth',tint=LEATH)
        e=[(TORSO.at(a,.40)+TORSO.nat(a,.40)*.052)*A(sg,1,1) for a in aa]; g.sweep(e,[(-.02,-.008),(.02,-.008),(.02,.012),(-.02,.012)],N=[TORSO.nat(a,.40)*A(sg,1,1) for a in aa],mat='brass')
        for a in aa[::1]: p=(TORSO.at(a,.40)+TORSO.nat(a,.40)*.045)*A(sg,1,1); g.sweep([p,p-A(-sg*.012,0,.06),p-A(-sg*.01,0,.13)],circ(.010,5),mat='cloth',tint=CRM,scale=[.7,1.3,1.0])
    strap(g,-.36,.070); strap(g,.40,.070)
    for sg in(1,-1):   # tree
        g.hose([(sg*.27,-.52,z-.02),(sg*.28,-.40,z+.15),(sg*.28,.05,z+.18),(sg*.28,.42,z+.15),(sg*.25,.58,z+.0)],.028,10,'steel',4)
        # running board to stand on, hung on two bars, and a tool box behind it
        c=A(sg*1.13,-.06,2.52); g.box(M4(None,c),.26,.62,.030,'dark',.008); [g.box(M4(None,c+A(0,-.24+.08*i,.020)),.22,.030,.016,'steel',.004) for i in range(7)]; g.box(M4(None,c+A(sg*.125,0,.03)),.018,.62,.06,'brass',.005)
        for y in(-.30,.18): g.hose([(sg*.30,y,z+.15),(sg*.72,y,z-.02),(sg*1.02,y,z-.32),(sg*1.12,y,2.52)],.018,8,'steel',4)
        c=A(sg*1.02,.50,2.90); g.box(M4(ry(sg*18),c),.20,.42,.30,'cloth',.03,tint=(.13,.06,.03)); g.box(M4(ry(sg*18),c+A(sg*.03,0,.13)),.225,.44,.07,'cloth',.02,tint=LEATH); [g.box(M4(ry(sg*18),c+A(sg*.108,q,.05)),.016,.035,.16,'brass',.004) for q in(-.12,.12)]
    prof=[(-.44,.34),(-.34,.29),(-.10,.235),(.16,.235),(.34,.30),(.46,.52),(.53,.84)]; P_=[(0,y,z+q) for y,q in prof]; N=[(0,.35,1),(0,.25,1),(0,.05,1),(0,-.15,1),(0,-.7,1),(0,-1,.35),(0,-1,.15)]; g.sweep(P_,[(-.26,-.06),(-.14,-.02),(.14,-.02),(.26,-.06),(.28,-.115),(.15,-.095),(-.15,-.095),(-.28,-.115)],N=N,mat='cloth',tint=(.13,.055,.028),scale=[.60,.85,1,1.05,1.02,.95,.85])
    HD=(.27,.115,.050)   # padding: seat, two side rolls, a high back of four rolls
    cushion(g,M4(rx(3),(0,-.015,z+.262)),.36,.40,.085,HD,2,2)
    for sg in(1,-1): g.box(M4(rx(4)@ry(sg*-16),(sg*.225,-.02,z+.285)),.115,.52,.115,'cloth',.05,tint=HD); g.box(M4(rx(-14)@rz(sg*14),(sg*.205,.405,z+.62)),.10,.13,.44,'cloth',.045,tint=HD)
    for i in range(4): g.box(M4(rx(-14),(0,.375+.034*i,z+.40+.135*i)),.33-.012*i,.10,.125,'cloth',.042,tint=HD)
    for sg in(1,-1):   # wide leather skirts hanging over the blanket
        yq=np.linspace(-.34,.30,7); g.sweep([(sg*.285,.0-.02,z+.165),(sg*.52,-.02,z+.045),(sg*.74,-.02,z-.13),(sg*.90,-.02,z-.33)],[(-.30,-.009),(.30,-.009),(.30,.009),(-.30,.009)],N=[(sg*.4,0,1),(sg*.55,0,1),(sg*.8,0,1),(sg*1.1,0,1)],mat='cloth',tint=(.15,.062,.030),scale=[.80,.95,1,.86]); g.bolts((sg*.40,-.02,z+.118),(sg*.5,0,1),.07,5,r=.012,mat='brass')
    g.hose([(-.25,.50,z+.26),(-.27,.60,z+.62),(-.17,.655,z+1.00),(.17,.655,z+1.00),(.27,.60,z+.62),(.25,.50,z+.26)],.024,10,'steel',5); g.cyl((0,.10,z+.02),(0,.10,z+.16),.09,14,'dark')
    # pommel with three little horns, and the reins
    c=A(0,-.52,z+.30); g.cyl(A(0,-.50,z),c,.035,12,'steel'); g.lathe(c,(0,0,1),[(0,.05),(.02,.085),(.06,.085),(.09,.05)],16,'brass')
    for sx in(1,-1): g.sweep([c+A(sx*.03,0,.05),c+A(sx*.09,-.03,.13),c+A(sx*.115,-.10,.20)],circ(.026,8),mat='steel',tint=BONE,scale=[1.1,.8,.10]); g.hose([c+A(sx*.05,.02,.06),(sx*.26,-.72,z+.12),(sx*.42,-1.10,z-.04),(sx*.44,-1.55,2.88)],.013,6,'cloth',4,tint=LEATH)
    g.cyl(c+A(-.16,.02,.045),c+A(.16,.02,.045),.019,10,'rubber'); lantern(g,A(.40,.70,z+.86),1.0,arm=(.255,.62,z+.78)); g.lathe((-.24,.80,z+.10),(1,0,0),[(0,.05),(.01,.105),(.47,.105),(.48,.05)],14,'cloth',tint=OX); [g.lathe((x,.80,z+.10),(1,0,0),[(0,.110),(.03,.110)],14,'cloth',cap=(0,0),tint=LEATH) for x in(-.15,.12)]
def cannons():
    c=P('gun.L'); X,Yc,Z=c; g=piece('mount.L','chest','guns'); p,n=grid(TORSO,ay(-1.02),.16); p2,n2=grid(TORSO,ay(-.86),.40)
    g.lathe(p-n*.01,n,[(0,.15),(.05,.15),(.07,.11)],20,'dark'); g.bolts(p+n*.040,n,.125,7,r=.012); g.lathe(p2,n2,[(0,.09),(.05,.09),(.07,.06)],16,'dark'); g.hose([p+n*.05,p+A(.12,-.05,.22),A(.72,-1.22,3.26),A(X-.16,Yc,Z-.02)],.062,12,'steel',5); g.hose([p2+n2*.05,p2+A(.10,-.10,.18),A(.98,-1.20,3.02),A(X-.10,Yc,Z-.16)],.036,10,'dark',4); g.drum(c,(1,0,0),.125,.26,'steel',22,8,cap2='brass')
    g=piece('gun.L','gun.L','guns'); y=Yc
    oc=[(math.cos(a)*q,math.sin(a)*q*1.02) for a,q in zip(np.radians(np.arange(8)*45+22.5),[.215]*8)]; g.plate(M4(np.stack([A(1,0,0),A(0,0,1),A(0,-1,0)],1),(X+.02,y+.30,Z+.03)),oc,.52,'paint',.030,tint=(.50,.44,.33)); g.plate(M4(np.stack([A(1,0,0),A(0,0,1),A(0,-1,0)],1),(X+.02,y+.36,Z+.03)),[(a*.80,b*.80) for a,b in oc],.10,'dark',.02)
    for i in range(3): g.lathe(A(X+.02,y+.19-.145*i,Z+.03),(0,-1,0),[(0,.205),(.006,.236),(.036,.236),(.042,.205)],8,'steel' if i%2 else 'brass',up=(math.sin(math.radians(22.5)),0,math.cos(math.radians(22.5))),cap=(0,0))
    for sg in(1,-1): g.box(M4(None,(X+.02+sg*.215,y+.04,Z+.03)),.012,.26,.075,'glow',.005); [g.box(M4(None,(X+.02+sg*.222,y-.06+.05*i,Z+.03)),.012,.014,.095,'dark',.003) for i in range(5)]
    g.lathe(A(X+.02,y+.02,Z+.24),(0,0,1),[(0,.11),(.02,.12),(.13,.12),(.15,.09)],16,'dark'); g.lathe(A(X+.02,y+.02,Z+.285),(0,0,1),[(0,.121),(.045,.121)],16,'glow',cap=(0,0)); g.hose([A(X-.10,y+.30,Z+.0),A(X-.26,y+.36,Z-.10),A(.86,-1.02,3.10),A(.62,-.95,2.95)],.030,8,'rubber',5,rib=3)
    g=piece('barrel.L','barrel.L','guns'); o=A(X+.02,y-.20,Z+.03); d=(0,-1,0); g.lathe(o,d,[(0,.105),(.62,.105),(.63,.12),(.70,.165),(.86,.185),(.90,.185),(.92,.165),(.90,.135),(.74,.110)],20,'dark',cap=(1,0)); g.lathe(o+A(0,-.75,0),d,[(0,.112),(.004,0)],16,'glow',cap=(0,0)); g.lathe(o+A(0,-.86,0),d,[(0,.187),(.006,.196),(.034,.196),(.040,.187)],20,'brass',cap=(0,0))
    for i in range(5): g.lathe(o+A(0,-.09-.105*i,0),d,[(0,.108),(.004,.128),(.040,.128),(.044,.108)],18,'glow',cap=(0,0)); g.lathe(o+A(0,-.045-.105*i,0),d,[(0,.10),(.004,.150),(.036,.150),(.040,.10)],18,'steel',cap=(0,0))
    for a in(45,135,225,315): q=A(math.cos(math.radians(a)),0,math.sin(math.radians(a)))*.158; g.cyl(o+q,o+q+A(0,-.62,0),.013,6,'steel')
def lamps():
    """round work lamps on a bar across the top of the frill, so they shine where it looks"""
    fp=lambda th,q,off=0.: ap(HM,frillp(th,q,off)); n=nrm(R3@FN_); g=piece('lampbar','head','lamps',False); g.hose([fp(t,.76,.075) for t in(-27,-14,0,14,27)],.024,8,'steel',4)
    for t in(-27,0,27): g.lathe(fp(t,.76,.010),n,[(0,.05),(.02,.05),(.03,.03),(.065,.026)],12,'dark')
    for i,(t,r) in enumerate(((7,.105),(20,.090))):
        g=piece('lamp_%s.L'%'ab'[i],'head','lamps'); c=fp(t,.80,.14); d=nrm(hd(0,1,.10)); g.lathe(c-d*.10,d,[(0,r*.35),(.03,r*.75),(.09,r*1.02),(.15,r*1.06),(.165,r*1.06),(.165,r*.95),(.145,r*.93)],20,'dark',cap=(1,0)); g.lathe(c+d*.046,d,[(0,r*.94),(.003,0)],18,'glow2',cap=(0,0)); g.lathe(c+d*.050,d,[(0,r*1.0),(.004,r*1.09),(.018,r*1.09),(.022,r*.98),(.010,r*.93)],20,'brass',cap=(0,0)); g.box(M4(R3/HS,c-d*.02-A(0,0,r*1.05)),.05,.05,.08,'steel',.008)
        for a in(0,90): g.box(M4(np.stack([nrm(np.cross(d,(0,0,1))),nrm(np.cross(np.cross(d,(0,0,1)),d)),d],1)@rz(a),c+d*.062),r*1.9,.010,.010,'dark',.002)
def writing():
    G={g.name:g for g,_,_,_ in PIECES}; D_=lambda nm,cage,a,b,w,h,cell,rot=0.,lift=.02: decal(G[nm],cage,a,b,w,h,cell,rot,lift+.0035,bone=G[nm].bone)
    D_('side_c.L',TORSO,ay(-.19),.507,.42,.094,'hb',0,.046); D_('blade_b.L',TORSO,ay(-1.37),.375,.27,.218,'03',0,.122); D_('thigh_c.L',THIGH,.265,.47,.30,.243,'03',90,.055); D_('side_a.L',TORSO,ay(.42),.585,.40,.032,'fw',0,.012)
    D_('low_b.L',TORSO,ay(-.42),.835,.20,.095,'lift',0,.016); D_('low_a.L',TORSO,ay(.34),.725,.36,.026,'ser',0,.012); D_('shin_a.L',SHIN,.44,.40,.19,.076,'nostep',90,.026); D_('ankle.L',META,.52,.41,.19,.076,'nostep',90,.042); D_('chest_a.L',TORSO,ay(-.78),.20,.34,.028,'haz',90,.012); D_('back_c.L',TORSO,ay(-.545),.20,.40,.030,'haz',90,.012)
    D_('frill_top',FRILL,.5,.30,.20,.166,'heart',180,.020); D_('rump.L',TORSO,ay(2.02),.52,.13,.13,'ring',0,.010); D_('cheek.L',SKULL,.085,(S_K[2]+S_K[3])/2+.02,.11,.095,'heart',14,.018); D_('uparm_c.L',UARM,.24,.46,.22,.066,'tally',90,.054); kit.CELLS['nostep_f']=[kit.CELLS['nostep'][i] for i in(2,1,0,3)]; D_('tail_b.L',TAIL,TAIL.s_y(2.78),.36,.20,.08,'nostep_f',0,.034); D_('low_a.L',TORSO,ay(.78),.80,.30,.024,'haz',90,.012); D_('armhand.L',HANDC,.45,.40,.14,.056,'fluid',90,.040)
