import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from s_lib import *
# ---- World 2: the street
def bolts(k,x,y,z,r,n,s=.018,h=.02):
    for i in range(n): a=(i+.5)/n*math.tau; k.cyl((x+math.cos(a)*r,y+math.sin(a)*r,z),(x+math.cos(a)*r,y+math.sin(a)*r,z+h),s,seg=6,smooth=False)
def head(k,x,y,z,on='g',back=True):
    """one three-light signal head, facing -Y, z = middle"""
    k.tex('sig_yel'); k.box(x,y,z-.55,.36,.20,1.10,b=.03)
    for i in (0,1,2): k.box(x,y-.10,z-.53+i*.365,.34,.03,.33,b=.012)
    if back: k.tex('sig_blk'); k.box(x,y+.02,z-.72,.66,.02,1.44,b=.006); k.tex('sig_ref'); [k.box(x+sx*.305,y+.005,z-.70,.03,.008,1.40) for sx in (-1,1)]; [k.box(x,y+.005,z+sz-.015,.62,.008,.03) for sz in (-.695,.695)]
    for i,(c,on_) in enumerate((('g',on=='g'),('y',on=='y'),('r',on=='r'))):
        zc=z-.365+i*.365; k.tex('lens_'+c+('1' if on_ else '0')); k.lathe([(.135,0),(.125,-.022),(.08,-.040),(0,-.047)],x,y-.115,zc,20,'y')
        k.tex('sig_blk'); k.lathe([(.150,0),(.150,-.03),(.137,-.03)],x,y-.112,zc,20,'y')
        n=16
        for a in range(n+1):   # tunnel visor, open at the bottom
            if a==n: break
            a0=-.25*math.pi+a/n*1.5*math.pi; a1=-.25*math.pi+(a+1)/n*1.5*math.pi; l=lambda q:.26*(.55+.45*max(0,math.sin(q)))
            P=[(x+.150*math.cos(a0),y-.115,zc+.150*math.sin(a0)),(x+.150*math.cos(a1),y-.115,zc+.150*math.sin(a1)),(x+.150*math.cos(a1),y-.115-l(a1),zc+.150*math.sin(a1)),(x+.150*math.cos(a0),y-.115-l(a0),zc+.150*math.sin(a0))]; k.poly(P,away=(x,y-.2,zc)); k.poly(P,toward=(x,y-.2,zc))
def sigmats():
    paint('sig_yel',(.62,.36,.02),.42,(.30,.28,.24),.7); plain('sig_blk',(.018,.018,.02),.7); plain('sig_ref',(.86,.70,.05),.5); metal('sig_pole',(.30,.31,.32),.5,.3)
    for c,(on,off) in dict(g=((.06,1,.42),(.02,.10,.06)),y=((1,.62,.06),(.14,.09,.01)),r=((1,.06,.03),(.14,.012,.01))).items(): light('lens_%s1'%c,on,1); glassy('lens_%s0'%c,off,.15)
def signal(id):
    sigmats(); k=K('sig'); k.tex('sig_pole'); X=2.95; k.box(X,0,0,.52,.52,.04,b=.01); bolts(k,X,0,.04,.30*.9,4,.022,.05); k.lathe([(.19,.04),(.17,.10),(.135,.55),(.128,.60)],X,0,0,12,smooth=False); k.lathe([(.128,.6),(.10,6.15),(.11,6.16),(.11,6.2),(.06,6.26),(0,6.28)],X,0,0,12,smooth=False)
    k.box(X,.13,.25,.16,.02,.34,b=.006); k.cyl((X,0,5.9),(X-6.0,0,6.12),.085,.050,12); k.lathe([(0,0),(.05,.01),(.055,.03)],X-6.02,0,6.12,8,'x'); k.cyl((X+.02,0,5.62),(X+.02,0,6.02),.15,.15,12); [k.cyl((X-.02,sy*.09,5.72+q*.12),(X-.02,sy*.2,5.72+q*.12),.018,seg=6) for sy in (-1,1) for q in (0,2)]
    for x in (X-3.0,X-5.5): k.tex('sig_pole'); k.cyl((x,.02,6.15),(x,.02,5.0),.028,seg=8); k.box(x,.05,5.62,.10,.08,.05,b=.01); head(k,x,-.13,5.3)
    k.tex('st_green'); k.box(X-1.45,-.09,5.62,1.35,.012,.30,b=.004)   # the street blade
    k.tex('sig_yel'); k.box(X,-.16,1.05,.13,.06,.20,b=.012); k.tex('sig_pole'); k.cyl((X,-.19,1.12),(X,-.21,1.12),.03,seg=14); k.tex('sig_blk'); k.box(X-.02,-.14,2.35,.40,.10,.42,b=.02); light('walk',(.95,.98,1),1); k.tex('walk')
    for (a,b,c,d) in ((-.02,2.70,.05,.05),(-.02,2.56,.075,.13),(-.055,2.43,.03,.14),(.02,2.43,.03,.14),(-.075,2.57,.025,.10),(.035,2.57,.025,.10)): k.box(X+a,-.193,b-.005,c,.006,d)
    paint('st_green',(.02,.20,.11),.4,wear=.2); o=k.build(); f=words('main','OBSERVATORY AVE',900,200,(12,92,56),(240,244,238),'arialbd.ttf',.52,"d.rectangle((8,8,w-9,h-9),outline=(236,240,234),width=6)"); p=plane('stn',pic('stn',f,.45),X-1.45,-.0975,5.77,1.32,.285); finish(id,[o,p],size=1024,shelf=512,view=(-.6,-1.5,.15))
def light3(id):
    sigmats(); k=K('h'); head(k,0,0,.98,'r',False); k.tex('sig_blk'); k.box(0,0,1.53,.22,.14,.03,b=.01); k.tex('sig_pole'); k.cyl((0,.02,.03),(0,.02,.45),.03,seg=12); k.lathe([(0,0),(.24,0),(.24,.02),(.20,.035),(.05,.05),(.045,.09)],0,.02,0,28); k.lathe([(.05,0),(.05,.05),(.03,.07)],0,.02,1.55,12); o=k.build(); finish(id,[o],size=1024,shelf=512,view=(-.8,-1.5,.35))
def lamp(id):
    k=K('lamp'); k.tex('cast'); n=16
    def flut(z0,z1,r0,r1,d):
        for i in range(n*2):
            a0,a1=i/(2*n)*math.tau,(i+1)/(2*n)*math.tau; R=lambda r,j:r*(1 if j%2 else 1-d); q=lambda r,a,z:(r*math.cos(a),r*math.sin(a),z); k.poly([q(R(r0,i),a0,z0),q(R(r0,i+1),a1,z0),q(R(r1,i+1),a1,z1),q(R(r1,i),a0,z1)],away=(0,0,(z0+z1)/2),smooth=False)
    k.lathe([(0,0),(.30,0),(.30,.06),(.26,.09),(.26,.13),(.235,.15)],0,0,0,16,smooth=False); flut(.15,.66,.235,.15,.10); k.lathe([(.16,.66),(.18,.69),(.18,.73),(.14,.76),(.115,.84),(.13,.87),(.10,.91)],0,0,0,20); flut(.91,3.52,.098,.068,.14)
    k.lathe([(.07,3.52),(.105,3.55),(.105,3.59),(.075,3.62),(.07,3.70),(.13,3.80),(.17,3.86),(.17,3.90),(.15,3.92)],0,0,0,20); [k.box(math.cos(a)*.09,math.sin(a)*.09,.09,.02,.02,.02) for a in (0,)]
    k.tex('acorn'); k.lathe([(.145,3.92),(.20,4.02),(.225,4.14),(.215,4.27),(.17,4.38)],0,0,0,24); k.tex('cast'); k.lathe([(.18,4.375),(.185,4.40),(.15,4.44),(.09,4.52),(.05,4.56),(.035,4.60),(.045,4.63),(.02,4.68),(.008,4.76),(0,4.77)],0,0,0,20)
    for i in range(8): a=i/8*math.tau; k.tube([(math.cos(a)*r,math.sin(a)*r,z) for r,z in ((.150,3.92),(.208,4.02),(.232,4.14),(.222,4.27),(.178,4.385))],.006,5)
    paint('cast',(.018,.045,.032),.42,(.10,.13,.11),.5,0,.3); n_=N(M_('acorn')); g=n_.ramp(n_.noise(n_.pos(),3,2),(.3,(1,.74,.42)),(.7,(1,.86,.62))); n_.bs('Base Color',g); n_.bs('Emission Color',g); n_.b.inputs['Emission Strength'].default_value=1; finish(id,[k.build()],size=1024,shelf=512,view=(-.8,-1.5,.2))
def shelter(id):
    k=K('sh'); L=4.1; D=1.35; k.tex('alu')
    for x in (-L/2+.05,0,L/2-.05): k.box(x,D/2-.06,0,.08,.08,2.42,b=.008); k.box(x,D/2-.06,0,.18,.18,.015)
    for x in (-L/2+.05,L/2-.05): k.box(x,-D/2+.12,0,.08,.08,2.38,b=.008); k.box(x,-D/2+.12,0,.18,.18,.015)
    for x0,x1 in ((-L/2+.09,-.04),(.04,L/2-.09)):
        for z in (.28,1.30,2.26): k.box((x0+x1)/2,D/2-.06,z,x1-x0,.045,.045)
    for s in (-1,1):
        for z in (.28,2.26): k.box(s*(L/2-.05),.03,z,.045,D-.26,.045)
    k.tex('pane'); 
    for x0,x1 in ((-L/2+.09,-.04),(.04,L/2-.09)):
        for z0,z1 in ((.325,1.30),(1.345,2.26)): k.box((x0+x1)/2,D/2-.06,z0,x1-x0,.012,z1-z0)
    k.box(L/2-.05,.03,.325,.012,D-.26,1.935)
    k.tex('navy'); P=[(-D/2-.12,2.52),(-D/2-.12,2.46),(D/2,2.40),(D/2,2.62)]
    prof=[(-D/2-.18,2.44),(D/2+.04,2.40),(D/2+.04,2.50),(.25,2.60),(-D/2-.18,2.54)]
    with k.at(rz=90): k.prism([(y,z) for y,z in prof],-L/2-.12,L/2+.12,b=.012)
    k.tex('strip'); k.box(0,-.05,2.408,L-.7,.10,.02)
    k.tex('slat'); 
    for i in range(5): k.box(-.45,.16+i*.075,.44,2.5,.062,.03,b=.006)
    for i in range(3): k.box(-.45,.545,.58+i*.10,2.5,.025,.075,b=.006)
    k.tex('alu'); 
    for x in (-1.45,-.45,.55): k.box(x,.32,.40,.05,.40,.035); k.box(x,.34,0,.05,.06,.42); k.box(x,.55,.40,.05,.03,.52)
    k.tex('postr'); k.box(-L/2+.05,.03,.45,.10,D-.36,1.74,b=.01)
    k.tex('alu'); k.cyl((L/2+.42,-D/2+.1,0),(L/2+.42,-D/2+.1,2.95),.035,seg=12); k.lathe([(.09,0),(.09,.02),(.05,.04)],L/2+.42,-D/2+.1,0,14); k.tex('navy'); k.box(L/2+.42+.0,-D/2+.045,2.32,.62,.03,.60,b=.008); k.box(L/2+.42,-D/2+.045,1.25,.30,.03,.48,b=.006)
    k.tex('binm'); k.lathe([(0,0),(.19,0),(.20,.03),(.22,.78),(.235,.80),(.235,.86),(.17,.90),(.16,.90)],L/2-.45,-.30,0,18); k.tex('sig_blk'); k.lathe([(.16,.885),(0,.885)],L/2-.45,-.30,0,18)
    metal('alu',(.55,.56,.58),.38,.2); nn=N(M_('pane')); nn.bs('Base Color',nn.mix((.36,.46,.50),(.52,.62,.65),nn.noise(nn.pos((.6,.6,.6)),1.4,2))); nn.bs('Roughness',.06); paint('navy',(.022,.045,.115),.4,wear=.4); light('strip',(1,.95,.86),1); wood('slat',(.40,.22,.10),.5,'x',.5,1); plain('postr',(.05,.05,.06),.4); paint('binm',(.05,.11,.09),.45,wear=.5); plain('sig_blk',(.012,.012,.013),.8)
    o=k.build(); f=words('bus',[('BUS',.34,.40,(255,255,255),'arialbd.ttf'),('LOOP 1',.72,.22,(250,200,60),'arialbd.ttf')],420,400,(18,44,104)); f2=words('busT',[('LOOP 1',.12,.10,(20,40,100),'arialbd.ttf'),('Station',.30,.075,(30,30,30),'arial.ttf'),('Main Street',.42,.075,(30,30,30),'arial.ttf'),('Courthouse',.54,.075,(30,30,30),'arial.ttf'),('Grand Palace',.66,.075,(30,30,30),'arial.ttf'),('every 12 minutes',.86,.07,(150,30,30),'ariali.ttf')],300,480,(246,244,236))
    f3=words('poster',[('CLASSICS ON',.12,.055,(255,220,140),'georgiab.ttf'),('THE BIG SCREEN',.19,.055,(255,220,140),'georgiab.ttf'),('THE GRAND PALACE',.90,.05,(255,240,210),'georgiab.ttf')],600,1040,(74,14,20),extra="""
for i in range(18):
    import math; a=math.pi*(1+i/17); d.polygon([(w/2,h*.80),(w/2+math.cos(a)*w*1.2,h*.80+math.sin(a)*w*1.2),(w/2+math.cos(a+.09)*w*1.2,h*.80+math.sin(a+.09)*w*1.2)],fill=(110,26,24))
d.rectangle((w*.2,h*.36,w*.8,h*.74),fill=(250,238,205)); d.rectangle((w*.23,h*.38,w*.77,h*.72),fill=(24,22,34))
d.ellipse((w*.38,h*.45,w*.62,h*.45+w*.24),fill=(250,226,150)); d.polygon([(w*.23,h*.72),(w*.42,h*.60),(w*.55,h*.66),(w*.66,h*.58),(w*.77,h*.68),(w*.77,h*.72)],fill=(58,40,66))
""")
    X=L/2+.42; Y=-D/2+.045; ps=[plane('a',pic('pa',f,.4),X,Y-.0165,2.62,.58,.56),plane('b',pic('pa',f,.4),X,Y+.0165,2.62,.58,.56,180),plane('c',pic('pb',f2,.4),X,Y-.0165,1.49,.28,.45),plane('d',pic('pc',f3,.15,em=.22),-L/2+.1015,.03,1.32,D-.42,1.62,90),plane('e',pic('pc',f3,.15,em=.22),-L/2-.0015,.03,1.32,D-.42,1.62,-90)]
    finish(id,[o,*ps],size=1024,shelf=512,view=(-.75,-1.5,.35))
def newsstand(id):
    k=K('ns'); W,D=3.4,2.3; y0=-D/2; k.tex('slab'); k.box(0,0,0,W+.4,D+.4,.07,b=.015)
    def panelwall(x,y,w,rz,z0=.07,h=2.5):
        with k.at(x,y,z0,rz=rz):
            k.tex('grn'); k.box(0,0,0,w,.07,h); 
            for z,hh in ((0,.12),(.95,.07),(h-.12,.12)): k.tex('grn2'); k.box(0,-.05,z,w,.04,hh,b=.008)
            m=max(1,round(w/.62)); 
            for i in range(m+1): k.box(-w/2+.035+i*(w-.07)/m,-.05,0,.07,.04,h,b=.008)
    panelwall(0,D/2-.04,W,180); panelwall(-W/2+.04,0,D,-90); panelwall(W/2-.04,0,D,90)
    k.tex('grn'); k.box(0,y0+.08,.07,W-.1,.10,.90); k.tex('grn2'); [k.box(-W/2+.06+i*(W-.12)/4,y0+.02,.07,.07,.04,.90,b=.008) for i in range(5)]; k.box(0,y0+.02,.07,W-.1,.04,.10,b=.008)
    k.tex('ctr'); k.box(0,y0+.12,.97,W+.06,.62,.05,b=.012)
    k.tex('grn'); k.box(0,y0+.03,2.18,W,.10,.42,b=.01); k.tex('gold'); k.box(0,y0-.022,2.20,2.5,.012,.36,b=.004)
    # roof: shallow hip with a little cornice
    k.tex('grn2'); k.box(0,0,2.57,W+.24,D+.24,.09,b=.02); k.tex('shing'); hx,hy=W/2+.18,D/2+.18; z=2.66; T=[(-.8,0,z+.62),(.8,0,z+.62)]
    k.poly([(-hx,-hy,z),(hx,-hy,z),T[1],T[0]],away=(0,0,0)); k.poly([(-hx,hy,z),(hx,hy,z),T[1],T[0]],away=(0,0,0)); k.poly([(-hx,-hy,z),(-hx,hy,z),T[0]],away=(0,0,0)); k.poly([(hx,-hy,z),(hx,hy,z),T[1]],away=(0,0,0)); k.poly([(-hx,-hy,z),(hx,-hy,z),(hx,hy,z),(-hx,hy,z)],away=(0,0,9)); k.tex('grn2'); k.cyl((-.82,0,z+.62),(.82,0,z+.62),.035,seg=8); [k.lathe([(.05,0),(.05,.05),(.02,.08),(.045,.13),(0,.19)],s*.8,0,z+.62,12) for s in (-1,1)]
    # awning, striped, scalloped front
    N_=17; aw=W+.1
    for i in range(N_):
        x0=-aw/2+i*aw/N_; x1=x0+aw/N_; k.tex('awn_a' if i%2 else 'awn_b'); A,B=(y0-.02,2.20),(y0-.95,1.92)
        k.poly([(x0,A[0],A[1]),(x1,A[0],A[1]),(x1,B[0],B[1]),(x0,B[0],B[1])],toward=(0,-3,9)); k.poly([(x0,A[0],A[1]-.012),(x1,A[0],A[1]-.012),(x1,B[0],B[1]-.012),(x0,B[0],B[1]-.012)],toward=(0,0,-9))
        s=[(x0,B[1]),(x1,B[1]),(x1,B[1]-.13)]+[(x0+(x1-x0)*(.5+.5*math.cos(t*math.pi/6)),B[1]-.13-.05*math.sin(t*math.pi/6)) for t in range(1,6)]+[(x0,B[1]-.13)]; k.poly([(a,B[0],b) for a,b in s],toward=(0,-9,1.9)); k.poly([(a,B[0]+.004,b) for a,b in s],toward=(0,9,1.9))
    k.tex('iron_'); [k.tube([(s*(aw/2-.03),y0-.02,1.72),(s*(aw/2-.03),y0-.93,1.91)],.012,6) for s in (-1,1)]
    o=[k.build()]; C={'news':('THE OBSERVER',(244,239,226),(26,26,26),'georgiab.ttf'),'sports':('SPORTS',(29,79,143),(255,255,255),'arialbd.ttf'),'comics':('COMICS',(242,194,48),(176,32,26),'arialbd.ttf'),'puzzles':('PUZZLES',(47,107,74),(255,255,255),'georgiab.ttf')}
    import random; r=random.Random(3); cov={}
    for q,(t,bg,fg,fn) in C.items():
        for v in (0,1):
            ex="import random; r=random.Random(%d)\n"%(len(q)*7+v*7)
            if q=='news': ex+="d.line((20,h*.2,w-20,h*.2),fill=(40,40,40),width=3); d.rectangle((24,h*.24,w*.62,h*.52),fill=(120,122,124)); d.ellipse((w*.2,h*.28,w*.45,h*.28+w*.25),fill=(196,196,190))\nfor c in range(3):\n    for j in range(26):\n        y=h*.56+j*h*.016; d.line((24+c*(w-48)/3,y,24+(c+1)*(w-48)/3-14-r.random()*20,y),fill=(120,118,112),width=3)\nfor j in range(16): y=h*.25+j*h*.017; d.line((w*.66,y,w-26-r.random()*20,y),fill=(120,118,112),width=3)"
            elif q=='sports': ex+="d.ellipse((w*.18,h*.34,w*.82,h*.34+w*.64),fill=%s); d.arc((w*.05,h*.3,w*.55,h*.3+w*.8),-60,60,fill=(255,255,255),width=7); d.arc((w*.48,h*.3,w*.98,h*.3+w*.8),120,240,fill=(255,255,255),width=7)"%("(222,118,44)" if v else "(238,238,230)")
            elif q=='comics': ex+="import math\nP=[]\nfor i in range(24): a=i/24*math.tau; R=w*(.42 if i%%2 else .28); P.append((w/2+math.cos(a)*R,h*.62+math.sin(a)*R))\nd.polygon(P,fill=%s); d.ellipse((w*.32,h*.5,w*.68,h*.5+w*.36),fill=(255,255,255))"%("(214,52,38)" if v else "(40,96,180)")
            else: ex+="s=w*.7/9\nfor a in range(9):\n    for b in range(9): d.rectangle((w*.15+a*s,h*.36+b*s,w*.15+a*s+s-3,h*.36+b*s+s-3),fill=(20,30,24) if r.random()<.25 else (245,245,238))"
            cov[q,v]=words('cv_%s%d'%(q,v),[(t,.12,.13 if q!='news' else .10,fg,fn),('10c' if v else 'NEW',.95,.05,fg,fn)],300,410,bg,extra=ex)
    s=K('st'); s.tex('papr'); keys=list(C); pl=[]; m=0
    for i,q in enumerate(keys):
        x=1.2-i*.80
        for j in range(5): s.box(x+r.uniform(-.012,.012),y0-.02+r.uniform(-.01,.01),1.02+j*.026,.40,.30,.024)
        t=plane('t%d'%i,pic('cv_%s0'%q,cov[q,0],.7),x,y0-.02,1.1515,.40,.30); t.matrix_world=Matrix.Translation((x,y0-.02,1.1515))@Matrix.Rotation(math.radians(-90),4,'X'); pl.append(t)
        for v,dx in ((0,-.19),(1,.19)): pl.append(plane('f%d%d'%(i,v),pic('cv_%s%d'%(q,v),cov[q,v],.6),x+dx-.02,y0-.035,.50,.33,.44,0,-7))
    s.tex('iron_'); 
    for z in (.27,): s.box(0,y0-.065,z,W-.3,.03,.03); s.box(0,y0-.075,z+.05,W-.3,.008,.05)
    for row in range(3):
        s.tex('ctr'); s.box(0,D/2-.13,1.15+row*.48-.03,W-.3,.10,.02)
        for i in range(9): q=keys[(i+row*2)%4]; v=(i+row)%2; pl.append(plane('b%d%d'%(row,i),pic('cv_%s%d'%(q,v),cov[q,v],.6),-1.36+i*.34,D/2-.135,1.15+row*.48+.19,.29,.39,0,-6))
    s.tex('bulb'); s.lathe([(0,0),(.05,.03),(.06,.08),(.03,.12)],0,-.2,2.28,12); s.tex('iron_'); s.lathe([(.14,.10),(.05,.18),(.015,.2),(.015,.32)],0,-.2,2.25,14); s.tex('ctr'); s.lathe([(0,0),(.15,0),(.15,.03),(0,.03)],.3,.15,.75,16); [s.cyl((.3+math.cos(a)*.10,.15+math.sin(a)*.10,.75),(.3+math.cos(a)*.17,.15+math.sin(a)*.17,.07),.014,seg=6) for a in (.8,2.4,3.9,5.5)]
    s.tex('redm'); s.box(-1.25,y0-.0,1.02,.0001,.0001,.0001) if False else None
    o.append(s.build()); f=words('nss','NEWSSTAND',1400,200,(24,62,46),(246,214,130),'georgiab.ttf',.66,"d.rectangle((8,8,w-9,h-9),outline=(214,170,84),width=5)"); pl.append(plane('sg',pic('nss',f,.5),0,y0-.0295,2.38,2.42,.33))
    paint('grn',(.022,.092,.055),.5,(.20,.15,.09),.35,0,.3); paint('grn2',(.030,.118,.070),.45,(.22,.17,.10),.5,0,.2); stone('slab',(.42,.41,.39)); wood('ctr',(.34,.19,.09),.5,'x',.45); metal('gold',(.75,.52,.22),.35); cloth('awn_a',(.035,.15,.095),500); cloth('awn_b',(.80,.76,.66),500); plain('iron_',(.03,.03,.032),.5); plain('papr',(.72,.69,.62),.9,0,.2,40); light('bulb',(1,.84,.55),1)
    n=N(M_('shing')); b=n.t.nodes.new('ShaderNodeTexBrick'); b.inputs['Scale'].default_value=1; b.inputs['Brick Width'].default_value=.16; b.inputs['Row Height'].default_value=.11; b.inputs['Mortar Size'].default_value=.006; b.inputs['Color1'].default_value=(.085,.088,.085,1); b.inputs['Color2'].default_value=(.045,.05,.048,1); b.inputs['Mortar'].default_value=(.012,.012,.012,1); n.t.links.new(n.pos(),b.inputs[0]); n.bs('Base Color',b.outputs[0]); n.bs('Roughness',.92)
    finish(id,o+pl,size=2048,shelf=768,view=(-.75,-1.5,.35))
IT={'traffic-signal':signal,'traffic-light':light3,'acorn-street-lamp':lamp,'bus-shelter':shelter,'newsstand':newsstand}
if __name__=='__main__': run(IT); sheet(list(IT),DW+'src/sheet_3.jpg')
