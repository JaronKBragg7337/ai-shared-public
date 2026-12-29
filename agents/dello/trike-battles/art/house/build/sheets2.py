# the picture sheets for loot.glb (l...) and gear.glb (g...), 1024 each. python sheets2.py [loot] [gear]
import sys; from paintlib import *
RED,TEAL,DEEP,MUST,CREAM,GREEN=(.60,.105,.06),(.13,.40,.42),(.045,.20,.22),(.80,.50,.10),(.80,.74,.60),(.075,.21,.17)
INK=(.10,.085,.08); GOLD=(.86,.63,.27); LIGHT=(.90,.84,.70)
def gearicon(cx,cy,R,n=9): return lambda d,w,h,q: ([d.polygon([((cx+math.cos(a)*r)*q,(cy+math.sin(a)*r)*q) for i in range(n) for a,r in(((i-.30)*2*math.pi/n,R*.78),((i-.19)*2*math.pi/n,R),((i+.19)*2*math.pi/n,R),((i+.30)*2*math.pi/n,R*.78))],fill=255),d.ellipse([(cx-R*.36)*q,(cy-R*.36)*q,(cx+R*.36)*q,(cy+R*.36)*q],fill=0)])
def text(t,cx,cy,size,f='STENCIL.TTF'):
    def g(d,w,h,q): ft=F(size*q,f); d.text((cx*q-d.textlength(t,font=ft)/2,cy*q-size*q*.55),t,font=ft,fill=255)
    return g
def arrows(cx,cy,s): return lambda d,w,h,q: [d.polygon([(x*q+a*s*q,cy*q+b*s*q) for a,b in((0,-1),(.62,-.25),(.24,-.25),(.24,.55),(-.24,.55),(-.24,-.25),(-.62,-.25))],fill=255) for x in(cx-s*.85,cx+s*.85)]+[d.rectangle([(cx-s*1.6)*q,(cy+s*.72)*q,(cx+s*1.6)*q,(cy+s*.92)*q],fill=255)]
def boltic(cx,cy,s): return lambda d,w,h,q: d.polygon([((cx+a*s)*q,(cy+b*s)*q) for a,b in((.18,-1),(-.52,.12),(-.06,.12),(-.20,1),(.52,-.16),(.06,-.16))],fill=255)
def border(ins,wd,r=10): return lambda d,w,h,q: d.rounded_rectangle([ins*q,ins*q,w-ins*q,h-ins*q],r*q,outline=255,width=int(wd*q))
def multi(*fs): return lambda d,w,h,q:[f(d,w,h,q) for f in fs]
def common(s,big=1.):
    s.add('iron',worn(rust(bare(Pic(128,128),DARK,11,.5,40),12,.5,.62),13,3.2,(.56,.55,.54))); s.add('iront',worn(rust(bare(Pic(112,80),DARK,14,.48,30),15,.4,.66),16,3.,(.56,.55,.54),True))
    s.add('steel',worn(rust(bare(Pic(128,128),STEEL,21,.36,50),22,.55,.60),23,3.)); s.add('steelt',worn(rust(bare(Pic(112,80),STEEL,24,.34,34),25,.45,.63),26,3.,tube=True))
    b=bare(Pic(112,112),(.78,.55,.24),31,.32,40,.22); b.over(st(noise(b.h,b.w,30*Q,32),.52,.75)*.6,(.34,.22,.10),.55); s.add('brass',worn(b,33,3.,(.98,.80,.46),r=.22)); b=bare(Pic(112,64),(.78,.55,.24),34,.32,24,.22); b.over(st(noise(b.h,b.w,26*Q,35),.54,.78)*.5,(.34,.22,.10),.55); s.add('brasst',worn(b,36,3.,(.98,.80,.46),True,.22))
    p=Pic(96,32); y,x=grid(p.h,p.w); t=np.sin((x/p.w*8+y/p.h)*2*math.pi); p.c=rgb(.74,.60,.39)*(.58+.34*(t*.5+.5)+.30*(noise(p.h,p.w,2*Q,41,14*Q)-.5))[...,None]; p.H=t*2.4*Q; p.r[:]=.93; s.add('ropet',p)
    p=leather(224,22,(.36,.19,.10),51,1.2); p.stitch([(3,4),(221,4)],gap=6,wd=1.1); p.stitch([(3,18),(221,18)],gap=6,wd=1.1); [p.nail([(x,11)],1.7,(.03,.02,.02),0.,-.6) for x in(150,164,178,192)]; s.add('strap',p)
    p=Pic(48,40); bare(p,(.78,.55,.24),55,.3,10); worn(p,56,3.,(.98,.80,.46),r=.2); a=p.mask(lambda d,w,h,q:d.rounded_rectangle([9*q,9*q,w-9*q,h-9*q],3*q,fill=255)); p.over(a,(.07,.045,.03),.8,0.); p.H-=a*3*Q; a=p.mask(lambda d,w,h,q:d.rectangle([22*q,3*q,26*q,h-6*q],fill=255)); p.over(a,(.80,.62,.34),.3,.95); p.H+=a*3*Q; s.add('buckle',p)
    p=Pic(224,28); y,x=grid(p.h,p.w); k=((x+y)//(17*Q))%2; q=paint(224,28,MUST,61,1.,1,chips=.66); q.over(k*st(noise(p.h,p.w,18*Q,62)*.6+noise(p.h,p.w,4*Q,63)*.4,.33,.38)*(1-q.m),(.06,.055,.055),.5); s.add('haz',q)
    p=Pic(80,56); y,x=grid(p.h,p.w); u=y/p.h; core=np.exp(-((((u*2)%1)-.5)/.20)**2); n=noise(p.h,p.w,14*Q,64,40*Q); p.c=mix(mix(rgb(.02,.30,.36)[None,None],rgb(.10,.78,.88),core*.8+.3*n),rgb(.75,1.,1.),np.clip(core-.55,0,1)*1.6); en=np.exp(-rim(p.h,p.w,True)/(6*Q)); p.c*=(1-.75*en)[...,None]; p.e=.50+.5*core-.3*en; p.r[:]=.12; s.add('cellt',p)
def loot():
    s=Sheet(); common(s)
    p=boards(400,256,4,101,(.74,.60,.43)); a=p.mask(lambda d,w,h,q:d.rectangle([0,66*q,w,126*q],fill=255)); n=noise(p.h,p.w,30*Q,103)*.6+noise(p.h,p.w,5*Q,104)*.4; p.over(a*st(n,.40,.47)*.80,mix(rgb(*TEAL)[None,None]*(.75+.5*n[...,None]),rgb(*TEAL),.3),.6)     # an old painted band
    p.stencil(multi(arrows(82,168,30),text('THIS WAY UP',258,166,38)),INK,105,.33); p.stencil(text('CINDER CREEK',200,97,27),LIGHT,107,.20); p.shade(.55,12).dirt(108,.45); s.add('cf',p)
    p=boards(260,256,4,121,(.74,.60,.43)); a=p.mask(lambda d,w,h,q:d.rectangle([0,66*q,w,126*q],fill=255)); n=noise(p.h,p.w,30*Q,123)*.6+noise(p.h,p.w,5*Q,124)*.4; p.over(a*st(n,.40,.47)*.80,rgb(*TEAL)*.95,.6); p.stencil(gearicon(130,176,42),INK,125,.35); p.shade(.55,12).dirt(128,.45); s.add('cs',p)
    for i in range(2): p=boards(400,58,1,140+i*9,(.72,.58,.42)); p.dirt(145+i,.35); s.add('plank%d'%i,p)
    p=boards(256,40,1,161,(.52,.40,.29)); p.dirt(162,.4); s.add('post',p); p=boards(300,58,1,171,(.42,.235,.14),dark=(.12,.06,.03)); p.dirt(172,.35); s.add('dplank',p)
    p=worn(rust(bare(Pic(72,72),DARK,181,.5,12),182,.45,.62),183,4.,(.58,.57,.55)); p.nail([(20,20),(52,52)],6.,(.36,.35,.35)); s.add('corner',p)
    p=worn(bare(Pic(224,20),(.50,.50,.50),185,.35,20),186,2.); s.add('band',p)
    im=Image.new('RGB',(192*Q,144*Q),(88,62,30)); d=ImageDraw.Draw(im); r_=np.random.default_rng(9)
    for i in range(1500): x,y=r_.random()*192*Q,r_.random()*144*Q; a=r_.uniform(0,3.14); L=r_.uniform(14,46)*Q; k=.45+.65*i/1500; d.line([x,y,x+math.cos(a)*L*.5,y+math.sin(a)*L*.5,x+math.cos(a+.3)*L,y+math.sin(a+.3)*L],fill=tuple(int(q*k*r_.uniform(.85,1.1)) for q in(222,182,104)),width=int(1.3*Q))
    p=Pic(192,144); p.c=np.asarray(im)/255.; p.H=p.c.mean(2)*7*Q; p.r[:]=.9; s.add('straw',p)
    # a heap of small scrap, painted: bits of plate, nuts, wire
    p=Pic(224,224); im=Image.new('RGB',(p.w,p.h),(30,24,21)); hi=Image.new('L',(p.w,p.h),0); d=ImageDraw.Draw(im); dh=ImageDraw.Draw(hi); r_=np.random.default_rng(12); col=[(150,146,140),(118,112,108),(150,84,48),(112,58,34),(170,120,52),(60,118,120),(166,48,30),(84,80,78),(196,190,178)]
    for i in range(520):
        x,y=r_.random()*p.w,r_.random()*p.h; a=r_.uniform(0,6.28); k=.35+.75*i/520; c=tuple(int(min(255,q*k*r_.uniform(.8,1.15))) for q in col[r_.integers(9)]); t=r_.random(); L,W=r_.uniform(8,26)*Q*(1.2-.5*i/520),r_.uniform(4,13)*Q*(1.2-.5*i/520); ca,sa=math.cos(a),math.sin(a); g=int(255*(.15+.85*i/520))
        if t<.62: P=[(x+ca*u*L-sa*v*W,y+sa*u*L+ca*v*W) for u,v in((-.5,-.5),(.5,-.5),(.5,.5),(-.5,.5))]; d.polygon([(a_+2*Q,b_+3*Q) for a_,b_ in P],fill=(12,9,8)); d.polygon(P,fill=c,outline=tuple(min(255,int(q*1.5)) for q in c)); dh.polygon(P,fill=g)
        elif t<.80: R=r_.uniform(3,7)*Q; d.ellipse([x-R+2,y-R+3*Q,x+R+2,y+R+3*Q],fill=(12,9,8)); d.ellipse([x-R,y-R,x+R,y+R],fill=c,outline=tuple(min(255,int(q*1.5)) for q in c)); d.ellipse([x-R*.4,y-R*.4,x+R*.4,y+R*.4],fill=(20,15,13)); dh.ellipse([x-R,y-R,x+R,y+R],fill=g)
        else: d.line([x,y+2*Q,x+ca*L*1.4,y+sa*L*1.4+2*Q],fill=(12,9,8),width=3*Q); d.line([x,y,x+ca*L*1.4,y+sa*L*1.4],fill=c,width=2*Q); dh.line([x,y,x+ca*L*1.4,y+sa*L*1.4],fill=g,width=2*Q)
    p.c=np.asarray(im)/255.; p.H=np.asarray(hi)/255.*9*Q; p.r[:]=.55; p.m[:]=.45; p.dirt(191,.3); s.add('heap',p)
    p=paint(300,116,RED,201,1.2,3); p.stencil(text('TOOLS',150,60,50),LIGHT,203,.36); p.nail([(14,14),(286,14),(14,102),(286,102)],3.4,(.45,.44,.42)); s.add('tbf',p); p=paint(224,116,RED,211,1.3,4); [p.groove(30,y,194,y,3.,1.3,.25) for y in(38,78)]; s.add('tb',p)
    p=paint(140,44,CREAM,221,.9,1); p.stencil(boltic(24,22,15),(.75,.22,.06),222,.25); p.stencil(text('POWER',86,23,27),INK,223,.3); p.nail([(6,6),(134,6),(6,38),(134,38)],2.2); s.add('clf',p)
    # the safe
    p=paint(320,404,GREEN,231,1.,5,chips=.715,grime=.5); p.stencil(multi(border(16,3.2,16),border(24,1.4,12)),GOLD,233,.30,.4)
    for cx,cy,ax,ay in((34,34,1,1),(286,34,-1,1),(34,370,1,-1),(286,370,-1,-1)): p.stencil(lambda d,w,h,q:[d.arc([(cx-R)*q,(cy-R)*q,(cx+R)*q,(cy+R)*q],*((0,90) if ax>0 and ay>0 else (90,180) if ay>0 else (270,360) if ax>0 else (180,270)),fill=255,width=int(1.8*q)) for R in(18,27)]+[d.ellipse([(cx+ax*9-3.5)*q,(cy+ay*9-3.5)*q,(cx+ax*9+3.5)*q,(cy+ay*9+3.5)*q],fill=255)],GOLD,235,.28,.4)
    p.nail([(8,y) for y in range(20,400,45)]+[(312,y) for y in range(20,400,45)],3.2,(.30,.32,.28)); s.add('sf',p)
    p=paint(232,320,GREEN,241,1.1,5,chips=.71,grime=.55); p.stencil(border(14,2.,10),GOLD,243,.30,.4); p.nail([(x,8) for x in range(16,230,40)]+[(x,312) for x in range(16,230,40)],3.2,(.30,.32,.28)); s.add('ss',p)
    p=Pic(100,100); bare(p,(.80,.80,.79),251,.22,14); a=p.mask(lambda d,w,h,q:d.ellipse([6*q,6*q,w-6*q,h-6*q],fill=255)); p.over(a,(.045,.045,.05),.35,.1)
    def ticks(d,w,h,q):
        for i in range(50): a=i*math.pi/25; r0=43; r1=36 if i%5 else 31; d.line([(50+math.cos(a)*r0)*q,(50+math.sin(a)*r0)*q,(50+math.cos(a)*r1)*q,(50+math.sin(a)*r1)*q],fill=255,width=int((1. if i%5 else 1.8)*q))
        for i in range(10): a=i*math.pi/5-math.pi/2; t=str(i*10 if i else 0); ft=F(9*q,'bahnschrift.ttf'); d.text(((50+math.cos(a)*24)*q-d.textlength(t,font=ft)/2,(50+math.sin(a)*24)*q-5*q),t,font=ft,fill=255)
    p.stencil(ticks,(.92,.90,.84),253,.0,.15); s.add('sdial',p)
    # canvas bag, laid out all the way round; top of the picture = the neck
    p=cloth(300,200,(.74,.61,.40),261,2.2,1.4,.5); H,W=p.h,p.w; y,x=grid(H,W); p.H+=9*Q*np.sin(x/W*2*math.pi*13+noise(H,W,60*Q,262)*5)*st(1-y/H,.62,1.)**1.2; p.c*=(1-.30*st(1-y/H,.6,1.)*(.5+.5*np.sin(x/W*2*math.pi*13+noise(H,W,60*Q,262)*5)))[...,None]
    a=p.mask(lambda d,w,h,q:d.polygon([(178*q,92*q),(236*q,86*q),(242*q,146*q),(182*q,150*q)],fill=255)); pt=cloth(300,200,(.36,.45,.44),266,2.6,.6,.2); p.c=mix(p.c,pt.c,a); p.H+=a*1.8*Q; p.stitch([(182,96),(232,91),(238,142),(186,146),(182,96)],(.88,.78,.56),7,1.4); p.stencil(gearicon(84,118,34),(.22,.13,.09),268,.34); p.stitch([(0,186),(300,186)],(.86,.74,.52),7,1.4); [p.stitch([(x0,70),(x0+2,200)],(.80,.68,.46),7,1.3) for x0 in(4,150)]; p.dirt(269,.55,low=.25); s.add('bagc',p)
    s.add('leather',leather(96,96,(.40,.21,.11),271)); s.add('red',cloth(80,80,(.46,.10,.07),281,2.2,.5)); s.add('teal',paint(88,72,TEAL,291,1.4,1)); s.add('must',paint(88,72,MUST,295,1.4,1)); s.add('rust',rust(rust(bare(Pic(96,80),(.55,.52,.49),298,.45),299,.85,.42),297,.6,.55))
    p=Pic(24,24,(.045,.043,.042)); p.r[:]=.75; s.add('black',p); s.pack(); s.save('l')
def gear():
    s=Sheet(); common(s)
    # ram 1: a skin of odd plates, welded and riveted. u = from the head to the tip
    p=Pic(320,232); r=np.random.default_rng(301); L=[(0,0,118,96),(118,0,214,70),(214,0,320,110),(0,96,84,232),(84,96,214,170),(118,70,214,96),(84,170,190,232),(190,170,320,232),(214,110,320,170)]; K=[None,TEAL,None,RED,None,None,MUST,None,(.42,.40,.38)]
    for i,((x0,y0,x1,y1),c) in enumerate(zip(L,K)):
        w,h=x1-x0,y1-y0; q=paint(w,h,c,310+i,1.8,2,chips=.63,streak=.7) if c else rust(bare(Pic(w,h),(.56,.53,.50),310+i,.42,24),330+i,.8,.50); q.shade(.30,5); sl=(slice(y0*Q,y1*Q),slice(x0*Q,x1*Q)); p.c[sl]=q.c; p.H[sl]=q.H+r.uniform(-1,1)*Q; p.r[sl]=q.r; p.m[sl]=q.m
    for x0,y0,x1,y1 in L:   # weld beads along the seams, rivets inside
        for a,b in(((x0,y0),(x1,y0)),((x0,y0),(x0,y1))):
            n=int(math.dist(a,b)/3.4); y,x=grid(p.h,p.w); 
            if min(a[0],a[1],b[0],b[1])>=0 and not(a[1]==0==b[1]) and not(a[0]==0==b[0]): d=np.abs((y if a[1]==b[1] else x)-(a[1] if a[1]==b[1] else a[0])*Q)/(2.6*Q); al=(x if a[1]==b[1] else y); ok=(al>=(a[0] if a[1]==b[1] else a[1])*Q)&(al<=(b[0] if a[1]==b[1] else b[1])*Q); k=np.clip(1-d*d,0,1)*ok; p.H+=k*2.6*Q*(.65+.35*np.cos(al/(3.4*Q)*2*math.pi)); p.over(np.clip(k*2,0,1)*.8,(.30,.27,.26),.5,.8); p.over(k*(np.cos(al/(3.4*Q)*2*math.pi)>.3)*.6,(.62,.58,.54),.35,.9)
        if (x1-x0)>60: p.nail([(x0+10,y0+10),(x1-10,y0+10),(x0+10,y1-10),(x1-10,y1-10)],3.4,(.42,.38,.35))
    s.add('ram1',p)
    p=Pic(320,232); bare(p,(.46,.465,.49),341,.36,30,.2); y,x=grid(p.h,p.w); r=np.random.default_rng(342)     # ram 2: forged, hammer marks, ground bright and blued at the tip
    for _ in range(420): cx,cy,R=r.random()*p.w,r.random()*p.h,r.uniform(5,10)*Q; q=np.clip(1-((x-cx)**2+(y-cy)**2)/R**2,0,1); p.H-=q*1.5*Q; p.c*=(1-.10*q)[...,None]
    u=x/p.w; tip=st(u,.66,.96); p.c=mix(p.c,rgb(.72,.71,.70),tip*.75); p.r=p.r*(1-tip)+.22*tip
    for c0,wd,cl in((.60,.05,(.62,.42,.20)),(.67,.04,(.36,.22,.40)),(.73,.045,(.16,.26,.46))): p.over(np.exp(-((u+.02*np.sin(y/p.h*6.28)-c0)/wd)**2)*.5,cl)
    p.over(lines(p.h,p.w,60,344,(20*Q,90*Q),0.)*tip*.7,(.90,.89,.87),.2); rust(p,345,.35,.66); s.add('ram2',p)
    p=Pic(320,232); bare(p,(.10,.125,.14),351,.30,34,.3); n=noise(p.h,p.w,24*Q,353)     # ram 3: dark steel with brass let into it
    def inlay(d,w,h,q): [d.line([(x0*q,0),((x0+26)*q,h*.25),(x0*q,h*.5),((x0+26)*q,h*.75),(x0*q,h)],fill=255,width=int(wd*q)) for x0,wd in((26,7),(42,2.4),(118,5),(131,2.),(204,5),(217,2.))]
    a=p.mask(inlay); a=a*st(n,.22,.27); p.over(a,(.90,.66,.30),.22,.98); p.H-=np.asarray(Image.fromarray((a*255).astype('uint8')).filter(ImageFilter.GaussianBlur(1.*Q)))/255.*1.6*Q; p.over(st(grid(p.h,p.w)[1]/p.w,.74,.95)*.7,(.62,.62,.62),.18,1.); p.over(lines(p.h,p.w,40,355,(10*Q,60*Q))*.5,(.5,.5,.5),.3,1.); s.add('ram3',p)
    for n,c,sd in(('red',RED,401),('cream',CREAM,411),('teal',TEAL,421),('deep',DEEP,431)): s.add(n,paint(136,120,c,sd,1.3,2)); s.add(n+'t',paint(120,84,c,sd+5,1.2,1,True))
    for i,(c,ink) in enumerate(((CREAM,(.52,.10,.06)),(TEAL,LIGHT),(DEEP,GOLD))): p=paint(112,150,c,441+i*9,1.4,2); p.stencil(text(str(i+1),56,84,74),ink,445+i,.33); p.nail([(12,138),(100,138),(56,14)],4.,(.42,.41,.39)); s.add('num%d'%(i+1),p)
    p=Pic(144,72); y,x=grid(p.h,p.w); k=np.cos(x/p.w*2*math.pi*7); w_=st(k,-.1,.5); n=noise(p.h,p.w,10*Q,471,40*Q); p.c=mix(rgb(.05,.06,.07)[None,None],mix(rgb(.03,.42,.50)[None,None],rgb(.45,.97,1.),st(k,.3,1.)*(.6+.6*n)),w_); p.e=w_*(.35+.65*st(k,.2,1.)); p.H=w_*4*Q; p.r[:]=.2; s.add('coilt',p)
    p=Pic(96,96); y,x=grid(p.h,p.w); d=np.hypot(x-p.w/2,y-p.h/2)/(p.w/2); rg=.5+.5*np.cos(d*24); p.c=mix(rgb(.03,.35,.42)[None,None],rgb(.70,1.,1.),np.clip(1-d*1.25,0,1)**1.2+.25*rg*(d<.9)); p.e=np.clip(1.05-d*.85,0,1); p.over((d>.93)*1.,(.05,.05,.05)); p.e*=(d<.93); p.r[:]=.1; s.add('lens',p)
    # wrench: one picture for its whole side, jaws at the right end
    p=Pic(300,96); bare(p,(.50,.50,.515),481,.33,60,.25); rust(p,482,.35,.66); worn(p,483,3.); a=p.mask(lambda d,w,h,q:d.rounded_rectangle([96*q,40*q,196*q,56*q],7*q,fill=255)); p.H-=a*2.6*Q; p.c*=(1-.25*a)[...,None]; p.stencil(text('HEARTBEAT',146,49,13,'bahnschrift.ttf'),(.78,.77,.75),485,.1,.2); p.over(st(grid(p.h,p.w)[1]/p.w,.80,.93)*.5,(.80,.79,.77),.24); s.add('wr',p)
    p=cloth(96,64,(.50,.12,.07),491,2.,.5,.4); y,x=grid(p.h,p.w); t=((x+y*.5)/(13*Q))%1; p.H+=t*4*Q; p.c*=(1-.45*np.exp(-t/.10))[...,None]; p.dirt(492,.4); s.add('tapet',p)
    # the pack, laid out all the way round: middle of the outside at u=.25, the back that rests on you at u=.75. top of the picture = the opening
    p=cloth(400,232,(.63,.43,.22),501,2.2,1.,.45); H,W=p.h,p.w; y,x=grid(H,W); 
    a=p.mask(lambda d,w,h,q:d.rounded_rectangle([48*q,112*q,152*q,214*q],9*q,fill=255)); sh=np.asarray(Image.fromarray((a*255).astype('uint8')).filter(ImageFilter.GaussianBlur(4*Q)))/255.; p.c*=(1-.42*sh*(1-a))[...,None]; pt=cloth(400,232,(.56,.37,.19),505,2.2,1.,.4); p.c=mix(p.c,pt.c,a); p.H+=sh*7*Q; p.stitch([(54,118),(54,208),(146,208),(146,118)],gap=6,wd=1.3)
    a=p.mask(lambda d,w,h,q:d.polygon([(44*q,106*q),(156*q,106*q),(156*q,136*q),(100*q,150*q),(44*q,136*q)],fill=255)); l=leather(400,232,(.38,.20,.10),507); sh=np.asarray(Image.fromarray((a*255).astype('uint8')).filter(ImageFilter.GaussianBlur(3*Q)))/255.; p.c*=(1-.45*sh*(1-a))[...,None]; p.c=mix(p.c,l.c,a); p.H=p.H*(1-a)+(l.H+9*Q)*a; p.r=p.r*(1-a)+l.r*a; p.stitch([(49,110),(49,132),(100,145),(151,132),(151,110)],gap=6,wd=1.2); p.nail([(100,138)],4.6,(.80,.58,.26),.95)
    [p.stitch([(x0,2),(x0,230)],gap=6,wd=1.2) for x0 in(10,190,210,390)]; [p.groove(x0,0,x0,232,3,2,.35) for x0 in(4,196)]; a=p.mask(lambda d,w,h,q:d.polygon([(236*q,60*q),(284*q,56*q),(288*q,104*q),(240*q,106*q)],fill=255)); pt=cloth(400,232,(.20,.36,.37),509,2.6,.5,.2); p.c=mix(p.c,pt.c,a); p.H+=a*1.5*Q; p.stitch([(240,64),(280,60),(284,100),(244,102),(240,64)],(.88,.78,.56),6,1.3); p.dirt(511,.5,low=.25); s.add('pw',p)
    # flap: thick leather, stitched, with the little three-horned head pressed into it
    p=leather(216,150,(.42,.22,.11),521,1.3); p.stitch([(8,4),(8,140),(208,140),(208,4)],gap=7,wd=1.5)
    def head(d,w,h,q):
        P=lambda L_:[((108+a)*q,(74+b)*q) for a,b in L_]; d.polygon(P([(math.cos(t)*44,math.sin(t)*36-6) for t in np.linspace(math.pi*.96,math.pi*2.04,15)]+[(26,14),(12,40),(0,48),(-12,40),(-26,14)]),fill=255); [d.polygon(P([(s_*10,4),(s_*20,-2),(s_*30,-44)]),fill=0) for s_ in(1,-1)]; d.polygon(P([(-5,26),(5,26),(0,8)]),fill=0); [d.ellipse([(108+s_*13-3)*q,(74+14)*q,(108+s_*13+3)*q,(74+20)*q],fill=0) for s_ in(1,-1)]
    a=p.mask(head); b=np.asarray(Image.fromarray((a*255).astype('uint8')).filter(ImageFilter.GaussianBlur(1.*Q)))/255.; p.H-=b*4.5*Q; p.c*=(1-.50*b)[...,None]; p.over(st(b,.3,.5)*(1-st(b,.6,.9))*.35,(.78,.52,.30)); s.add('flap',p)
    p=cloth(160,72,(.24,.36,.35),531,2.6,.8,.3); y,x=grid(p.h,p.w); [p.over(np.exp(-(((x/p.w)-c0)/.016)**2),(.74,.62,.40)) for c0 in(.16,.21,.79,.84)]; s.add('rollt',p)
    p=Pic(64,64); y,x=grid(p.h,p.w); d=np.hypot(x-p.w/2,y-p.h/2)/(p.w/2); an=np.arctan2(y-p.h/2,x-p.w/2)/(2*math.pi); t=(d*5-an)%1; p.c=rgb(.26,.38,.37)*(.45+.65*np.sin(t*math.pi))[...,None]; p.H=np.sin(t*math.pi)*4*Q; p.r[:]=.95; s.add('spiral',p)
    s.add('leather',leather(112,96,(.38,.20,.10),541)); s.add('canvas',cloth(112,96,(.60,.42,.22),545,2.2,.8)); s.add('enamt',paint(72,48,(.88,.87,.82),551,.8,0,True,.72)); s.add('rust',rust(rust(bare(Pic(96,72),(.55,.52,.49),555,.45),556,.85,.42),557,.6,.55))
    p=Pic(24,24,(.045,.043,.042)); p.r[:]=.75; s.add('black',p); s.pack(); s.save('g')
if __name__=='__main__':
    a=sys.argv[1:] or ['loot','gear']; [globals()[n]() for n in a]
