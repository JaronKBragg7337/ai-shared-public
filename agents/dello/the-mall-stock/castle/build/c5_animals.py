# castle aisle, batch 5: the ox, the dark ox, the team at the plough, two ewes and the sow, sculpted at the sizes they have in the game
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from c7_yard import *
WW='C:/Users/lilli/Projects/heartbeat-observatory/lab/kingdom/assets/world/'
def loft3(c,pts,rad,col=(1,1,1),seg=16,sub=3):
    """a limb: rings square to the line, rad = (half width across, half depth along the bend)"""
    P=curve(pts,sub); n=len(pts)-1; R=[]
    for i in range(len(P)): t=min(i/sub,n-1e-6); k=int(t); f=t-k; f=f*f*(3-2*f); a=rad[k] if isinstance(rad[k],tuple) else (rad[k],)*2; b=rad[k+1] if isinstance(rad[k+1],tuple) else (rad[k+1],)*2; R.append((a[0]*(1-f)+b[0]*f,a[1]*(1-f)+b[1]*f))
    X=Vector((1,0,0)); G=[]
    for i,p in enumerate(P): t=(P[min(i+1,len(P)-1)]-P[max(i-1,0)]).normalized(); s=(X-t*X.dot(t)).normalized(); u=t.cross(s); G.append([p+s*math.cos(a)*R[i][0]+u*math.sin(a)*R[i][1] for a in (k/seg*math.tau for k in range(seg))])
    c.tex('plain',col)
    for i in range(len(P)-1):
        m=(P[i]+P[i+1])/2
        for k in range(seg): c.poly([G[i][k],G[i][(k+1)%seg],G[i+1][(k+1)%seg],G[i+1][k]],away=m)
    c.poly(G[0],away=P[1]); c.poly(G[-1],away=P[-2])
def cloven(d,x,y,w,h,col=(.045,.036,.030),l=1.5,z=0):
    for t in (1,-1):
        with d.at(x+w*.56*t,y,z): d.rev([(0,0),(w*.60,0),(w*.62,h*.10),(w*.50,h*.8),(w*.44,h),(0,h*1.04)],0,0,0,12,None,'plain',col=col,squash=l)
def mix(a,b,t): t=max(0,min(1,t)); return tuple(p*(1-t)+q*t for p,q in zip(a,b))
def ox_obs(dark=False,tris=6500,tag='ox',yoked=False):
    c=C(tag,81); d=C(tag+'d',82); W=(1,1,1)
    ring_loft(c,[(0,1.12,1.10,.05,.08),(0,1.10,1.05,.16,.22),(0,1.085,.93,.245,.30),(0,1.06,.72,.285,.33),(0,1.02,.45,.315,.355),(0,.995,.15,.335,.378),(0,1.015,-.10,.32,.372),(0,1.055,-.30,.285,.385),(0,1.085,-.46,.24,.365),(0,1.09,-.58,.165,.28),(0,1.08,-.64,.06,.12)],W,24)
    for s in (1,-1):
        c.ball(s*.185,-.36,1.04,.235,.52,.80,1.25,16,10,'plain',W); c.ball(s*.175,.83,1.00,.265,.50,.88,1.16,16,10,'plain',W); c.ball(s*.165,.64,1.27,.115,.85,1.5,.80,14,9,'plain',W); c.ball(s*.12,1.02,1.22,.105,.75,1,1,12,8,'plain',W)
        loft3(c,[(s*.165,-.42,.92),(s*.175,-.405,.70),(s*.178,-.40,.45),(s*.178,-.385,.25),(s*.178,-.395,.13),(s*.178,-.415,.07)],[(.10,.13),(.068,.082),(.052,.056),(.037,.043),(.044,.050),(.048,.058)],W,14); c.ball(s*.178,-.412,.452,.058,1,.95,1.15,12,8,'plain',W)
        loft3(c,[(s*.165,.83,.98),(s*.185,.80,.76),(s*.188,.93,.50),(s*.186,.925,.30),(s*.186,.905,.14),(s*.186,.885,.07)],[(.13,.22),(.088,.135),(.050,.070),(.038,.048),(.045,.052),(.048,.060)],W,14); c.ball(s*.188,.955,.51,.050,.85,1,1.3,12,8,'plain',W)
        for y in (-.415,.885): cloven(d,s*(.178 if y<0 else .186),y-.012,.057,.085,l=1.6)
        with c.at(s*.115,-.905,1.352,rz=s*-10,ry=s*14): c.ball(s*.105,0,0,.125,1.0,.24,.42,14,9,'plain',W)
        c.ball(s*.055,-.985,1.205,.100,.62,.95,1.1,12,8,'plain',W); c.ball(s*.088,-1.008,1.296,.040,.72,1.0,.85,10,7,'plain',W); c.ball(s*.045,-1.205,1.010,.044,1,.9,1,10,7,'plain',W)
        hn=curve([(s*.070,-.890,1.392),(s*.150,-.895,1.425),(s*.245,-.935,1.450),(s*.310,-1.00,1.505),(s*.318,-1.035,1.585)],5); n=len(hn); d.tex('horn',(.86,.72,.50)); c.ball(s*.075,-.893,1.385,.045,1.1,1,.9,10,7,'plain',W)
        for i in range(n-1): t=i/(n-1); d.pipe([hn[i],hn[i+1]],[.036*(1-.82*t**1.25),.036*(1-.82*((i+1)/(n-1))**1.25)],12,'horn',mix((.80,.66,.44),(.10,.075,.055),(t-.60)/.32),caps=i==n-2)
        E=Vector((s*.1115,-1.014,1.300)); d.ball(*E,.0215,.62,1,.86,14,9,'glaze',(.016,.009,.006))
        d.ball(s*.043,-1.2445,1.020,.0135,.85,.45,.75,10,6,'plain',(.012,.008,.008))
    c.ball(0,-.60,.86,.20,.30,.95,1.05,14,9,'plain',W); c.ball(0,-.76,1.01,.16,.20,.95,.95,12,8,'plain',W)
    loft3(c,[(0,-.36,1.15),(0,-.58,1.20),(0,-.78,1.265),(0,-.92,1.31)],[(.215,.28),(.175,.245),(.132,.195),(.105,.13)],W,18)
    loft3(c,[(0,-.875,1.352),(0,-.935,1.318),(0,-1.02,1.228),(0,-1.105,1.122),(0,-1.170,1.040),(0,-1.212,.992),(0,-1.228,.975)],[(.088,.070),(.124,.122),(.114,.126),(.084,.104),(.074,.086),(.080,.074),(.050,.042)],W,18)
    loft3(c,[(0,1.00,1.30),(0,1.12,1.285),(0,1.185,1.18),(0,1.20,.95),(0,1.19,.68)],[.052,.040,.028,.022,.018],W,10,4)
    for i in range(34): a=c.R.uniform(0,6.28); q=c.R.uniform(0,.020); d.pipe([(math.cos(a)*q*.5,1.19+math.sin(a)*q*.5,.72),(math.cos(a)*q*1.7,1.19+math.sin(a)*q*1.9,.56),(math.cos(a)*q*.8,1.185+math.sin(a)*q,.40+c.R.uniform(-.05,.07))],[.008,.0075,.001],4,'plain',tuple(v*c.R.uniform(.7,1.3) for v in (.045,.028,.018)),caps=False)
    d.pipe([(-.062,-1.165,.985),(-.036,-1.222,.962),(0,-1.243,.957),(.036,-1.222,.962),(.062,-1.165,.985)],.0028,5,'plain',(.03,.02,.016))
    base=(.082,.038,.018) if dark else (.33,.145,.050); low=(.030,.018,.012) if dark else (.145,.065,.028); pale=(.15,.080,.044) if dark else (.50,.29,.145); top_=(.045,.022,.012) if dark else (.215,.085,.029); cream=(.42,.31,.21) if dark else (.66,.50,.34)
    def paint(p,n,k):
        N=NZ.noise(p*4.0)*.5+NZ.noise(p*13)*.25; q=mix(base,top_,(p.z-1.22)/.20+N*.7); q=mix(q,pale,(.90-p.z)/.25*(1 if p.z>.62 else .4)+max(0,-n.z)*.5-.15+N*.35); q=mix(q,low,(.50-p.z)/.22+N*.5) if p.z<.62 else q
        if p.y<-.86:
            y=(-1.10-p.y)/.09; q=mix(q,cream,min(1,y)*.95) if p.y<-1.08 else q
            pad=(Vector((p.x*.8,p.y,p.z))-Vector((0,-1.258,1.018))).length; q=mix(q,(.060,.042,.040),(.060-pad)/.010)
            e=min((p-Vector((s*.112,-1.014,1.300))).length for s in(1,-1)); q=mix(q,cream,(.062-e)/.03*.6); q=mix(q,(.035,.022,.016),(.0300-e)/.007)
            if abs(p.x)>.135 and p.y>-.96: q=mix(q,(.16,.09,.055),.35+.5*max(0,-n.y))
        return tuple(max(.01,v*(1+.20*N)) for v in q)
    o=fuse(c.done(),tag+'skin',skin('hair',1.25),vox=.0145,it=6,tris=tris,blur=1,paint=paint); return [o]+d.done()
def ox(dark):
    def f(id): finish(id,ox_obs(dark),size=1024,shelf=512,view=(-1.35,-1.05,.42),ao_dist=.35)
    return f
def team(id):
    """the game's yoke, beam and plough, with the two sculpted oxen under it"""
    import c4_people as cp
    reset(); bpy.ops.import_scene.gltf(filepath=WW+'farm_team.glb'); o=max((q for q in bpy.data.objects if q.type=='MESH' and q.name!='Icosphere'),key=lambda q:len(q.data.polygons)); bpy.context.view_layer.update(); me=o.data.copy(); me.transform(o.matrix_world); K={'beam':('rough_wood.webp',.85,0,(1.45,1.3,1.1)),'plank':('old_planks_02.webp',.85,0,(1.3,1.2,1.05)),'iron':('rusty_metal_04.webp',.6,.6,(1,1,1)),'steel':(None,.35,1,(.6,.6,.58))}
    bm=bmesh.new(); bm.from_mesh(me); nm=[m.name.split('.')[0] for m in me.materials]; bmesh.ops.delete(bm,geom=[f for f in bm.faces if nm[f.material_index] not in K],context='FACES'); bm.to_mesh(me); bm.free(); me.transform(Matrix.Translation((5.25,-112.45,0)))
    if me.color_attributes: me.color_attributes[0].name='c'
    g=bpy.data.objects.new('gear',me)
    for q in list(bpy.data.objects):
        if q.name!=g.name: bpy.data.objects.remove(q)
    bpy.context.scene.collection.objects.link(g); bpy.context.view_layer.update()
    for m,k in zip(me.materials,nm):
        if k in K: f,r,mt,dy=K[k]; cp.paper(m,TX+f if f else None,r,mt,dy,vc=bool(me.color_attributes) and k!='steel')
    A=[]
    for sx,dark in ((-.52,False),(.52,True)):
        Q=ox_obs(dark,3300,'oxa' if sx<0 else 'oxb'); [q.data.transform(Matrix.Translation((sx,0,0))) for q in Q]; A+=Q
    P=np.array([tuple(v.co) for v in me.vertices]); print('INFO gear',P.min(0).round(2),P.max(0).round(2)); finish(id,A+[g],size=2048,shelf=704,view=(-1.35,-1.0,.55),ao_dist=.4)
def ewe(grazing):
    def f(id):
        c=C('fl',83); h=C('dk',84); d=C('ewd',85); W=(1,1,1); R=c.R
        rows=[(0,.53,.445,.07,.08),(0,.52,.385,.142,.152),(0,.51,.24,.175,.188),(0,.50,.05,.180,.194),(0,.51,-.12,.174,.192),(0,.53,-.235,.140,.168),(0,.555,-.31,.085,.11)]; ring_loft(c,rows,W,20)
        neck=[(0,-.20,.52),(0,-.315,.43),(0,-.385,.325)] if grazing else [(0,-.22,.56),(0,-.305,.655),(0,-.345,.735)]; nr=[(.125,.14),(.090,.10),(.062,.068)]; loft3(c,neck,nr,W,14); c.ball(0,.455,.46,.044,.8,.7,2.3,10,8,'plain',W)
        for i in range(420):       # locks of wool all over
            a=R.uniform(0,math.tau); t=R.uniform(.35,5.8); j=int(t); q=t-j; r0,r1=rows[j],rows[j+1]; e=[u*(1-q)+v*q for u,v in zip(r0,r1)]; c.ball(math.cos(a)*e[3],e[2],e[1]+math.sin(a)*e[4],R.uniform(.017,.030),1,1,1,7,5,'plain',W)
        NP=curve(neck,5)
        for i in range(120): k=R.randrange(2,len(NP)); a=R.uniform(0,math.tau); r=(.112-.050*k/(len(NP)-1)); t=(NP[min(k,len(NP)-1)]-NP[k-1]).normalized(); u=Vector((1,0,0)); v=t.cross(u); p=NP[k]+u*math.cos(a)*r+v*math.sin(a)*r; c.ball(*p,R.uniform(.013,.022),1,1,1,7,5,'plain',W)
        if grazing: H=[(0,-.375,.335),(0,-.415,.300),(0,-.452,.235),(0,-.474,.165),(0,-.482,.110),(0,-.482,.088)]; ey,ear=Vector((.052,-.442,.262)),(.050,-.385,.330)
        else: H=[(0,-.325,.770),(0,-.368,.760),(0,-.425,.712),(0,-.472,.660),(0,-.503,.622),(0,-.512,.606)]; ey,ear=Vector((.052,-.412,.738)),(.050,-.340,.775)
        loft3(h,H,[(.045,.040),(.058,.060),(.050,.057),(.036,.043),(.031,.034),(.016,.016)],W,16)
        for i in range(60): a=R.uniform(0,math.tau); q=R.uniform(0,.062); p=Vector(H[0])+Vector((math.cos(a)*q,math.sin(a)*q*.7+.016,(.036 if not grazing else .034)-q*.45)); c.ball(*p,R.uniform(.012,.019),1,1,1,7,5,'plain',W)
        for s in (1,-1):
            with h.at(s*ear[0],ear[1],ear[2],ry=s*18,rz=s*8): h.ball(s*.052,0,0,.058,1,.26,.42,12,8,'plain',W)
            h.ball(s*(ey.x-.008),ey.y,ey.z,.019,.7,1,.9,10,7,'plain',W); E=Vector((s*ey.x,ey.y,ey.z)); d.ball(*E,.0112,.62,1,.86,12,8,'glaze',(.42,.27,.06)); d.ball(*(E+Vector((s*.0055,-.0005,0))),.0062,.45,1.3,.5,10,6,'glaze',(.008,.006,.005))
            nz=Vector(H[-2]); f_=(Vector(H[-1])-Vector(H[-3])).normalized(); d.ball(*(nz+f_*.024+Vector((s*.0125,-.012 if grazing else -.004,0 if grazing else .010))),.0050,1.2,.6,.6,8,5,'plain',(.10,.05,.045))
            fy,by=-.205,.30; loft3(h,[(s*.085,fy,.42),(s*.087,fy,.25),(s*.087,fy-.004,.12),(s*.087,fy-.010,.045)],[(.045,.055),(.027,.030),(.0195,.022),(.0225,.025)],W,12); h.ball(s*.087,fy-.004,.215,.027,1,1,1.2,10,7,'plain',W)
            loft3(h,[(s*.088,by,.46),(s*.092,by-.02,.33),(s*.094,by+.045,.215),(s*.094,by+.032,.11),(s*.094,by+.022,.045)],[(.032,.040),(.036,.046),(.023,.029),(.0185,.021),(.022,.025)],W,12)
            for y in (fy-.012,by+.018): cloven(d,s*(.087 if y<0 else .094),y+.004,.026,.040)
            for q,y,z in ((.080,fy,.345),(.088,by,.36)):
                for i in range(12): a=R.uniform(0,6.28); c.ball(s*q+math.cos(a)*.045,y+math.sin(a)*.058,z+R.uniform(-.015,.03),R.uniform(.015,.022),1,1,1,7,5,'plain',W)
        def wool(p,n,k): N=NZ.noise(p*9)*.5+NZ.noise(p*34)*.5; q=mix((.80,.72,.58),(.62,.51,.37),(.42-p.z)/.16+N*.6); return tuple(v*(1+.10*N) for v in q)
        def face(p,n,k): N=NZ.noise(p*30); q=mix((.055,.046,.042),(.030,.025,.023),(.2-p.z)/.1); q=mix(q,(.12,.085,.075),.8 if abs(p.x)>.07 and n.y<-.2 else 0); return tuple(v*(1+.3*N) for v in q)
        fl=fuse(c.done(),'fleece',skin('wool'),vox=.0085,it=2,tris=6200,blur=1,paint=wool); fc=fuse(h.done(),'face',skin('hair',1.6),vox=.0052,it=5,tris=2600,blur=1,paint=face)
        finish(id,[fl,fc]+d.done(),size=1024,shelf=448,view=(-1.35,-1.0,.45),ao_dist=.10,ao=.7)
    return f
def sow(id):
    c=C('sow',86); d=C('sowd',87); W=(1,1,1); R=c.R
    ring_loft(c,[(0,.45,.765,.05,.06),(0,.44,.715,.135,.150),(0,.43,.56,.180,.198),(0,.415,.30,.205,.218),(0,.405,.05,.212,.222),(0,.415,-.18,.198,.214),(0,.43,-.36,.178,.198),(0,.43,-.47,.140,.165),(0,.42,-.53,.07,.09)],W,24)
    loft3(c,[(0,-.38,.45),(0,-.50,.445),(0,-.59,.395),(0,-.655,.335),(0,-.710,.290),(0,-.735,.272)],[(.160,.170),(.145,.158),(.115,.132),(.082,.094),(.062,.064),(.060,.060)],W,18)
    ax=Vector((0,-.86,-.51)).normalized(); S_=Vector((0,-.740,.268)); loft3(c,[S_,S_+ax*.012,S_+ax*.020],[(.063,.060),(.069,.065),(.060,.056)],W,18,2)
    for s in (1,-1):
        c.ball(s*.12,-.30,.42,.15,.62,.9,1.15,14,9,'plain',W); c.ball(s*.125,.56,.42,.17,.62,.95,1.15,14,9,'plain',W); c.ball(s*.080,-.53,.375,.075,.8,1.1,1,12,8,'plain',W); c.ball(s*.098,-.592,.448,.028,.7,1,.8,10,7,'plain',W)
        with c.at(s*.092,-.500,.575,rz=s*-20,rx=30,ry=s*30): c.ball(s*.030,-.072,.010,.105,.66,1.0,.20,14,9,'plain',W)
        loft3(c,[(s*.120,-.30,.34),(s*.128,-.295,.215),(s*.128,-.285,.115),(s*.128,-.300,.045)],[(.070,.085),(.047,.055),(.031,.034),(.033,.038)],W,14)
        loft3(c,[(s*.120,.57,.38),(s*.130,.53,.25),(s*.134,.610,.155),(s*.134,.592,.045)],[(.090,.135),(.060,.078),(.034,.042),(.033,.038)],W,14)
        for x,y in ((.128,-.308),(.134,.584)): cloven(d,s*x,y+.004,.036,.046,(.10,.075,.055),1.35)
        for i in range(6): c.ball(s*.055,-.14+i*.105,.205+.004*(i%2),.021,1,1,1.0,8,6,'plain',W); d.pipe([(s*.056,-.14+i*.105,.190),(s*.057,-.14+i*.105,.172)],[.0075,.006],8,'plain',(.62,.33,.28))
        E=Vector((s*.1125,-.606,.452)); d.ball(*E,.0098,.6,1,.8,12,8,'glaze',(.05,.028,.016)); nn=Vector((0,-.51,.86)).normalized(); d.ball(*(S_+ax*.0215+Vector((s*.0215,0,0))),.0118,.72,.5,1.1,10,7,'plain',(.10,.030,.028))
    d.pipe([(-.045,-.735,.232),(0,-.806,.190),(.045,-.735,.232)],.0026,5,'plain',(.20,.09,.08)) if 0 else None
    T=[(0,.765,.505),(0,.800,.520)]+[(math.sin(k*.8)*.026*(1-k*.03),.812+k*.0036,.500+math.cos(k*.8)*.026*(1-k*.03)) for k in range(1,12)]; T=curve(T,2); d.pipe(T,[.0115*(1-.72*i/(len(T)-1)) for i in range(len(T))],8,'plain',(.66,.42,.34))
    def paint(p,n,k):
        N=NZ.noise(p*7)*.55+NZ.noise(p*24)*.35; q=mix((.60,.345,.255),(.47,.255,.18),(p.z-.52)/.12+N*.5); q=mix(q,(.66,.33,.27),(-.66-p.y)/.08); q=mix(q,(.30,.20,.13),(.20-p.z)/.13+N*.9-.1); e=min((p-Vector((s*.1125,-.606,.452))).length for s in(1,-1)); q=mix(q,(.30,.15,.12),(.0175-e)/.006)
        b=NZ.noise(Vector((p.x*2.2+3,p.y*2.2,p.z*2.2))); q=mix(q,(.10,.075,.065),(b-.30)/.05*.85 if p.y>-.45 else 0)      # a few dark patches
        return tuple(max(.01,v*(1+.14*N)) for v in q)
    o=fuse(c.done(),'sowskin',skin('hair',1.1),vox=.0088,it=6,tris=5200,blur=1,paint=paint); finish(id,[o]+d.done(),size=1024,shelf=448,view=(-1.35,-1.05,.42),ao_dist=.16)
if __name__=='__main__': run({'kingdom-ox':ox(False),'kingdom-dark-ox':ox(True),'kingdom-ox-team':team,'kingdom-ewe':ewe(False),'kingdom-ewe-grazing':ewe(True),'kingdom-sow':sow})
