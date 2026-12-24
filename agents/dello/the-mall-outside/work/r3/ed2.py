J='C:/Users/lilli/AI-Shared/agents/dello/the-mall-outside/'
def ed(f,L):
    s=open(J+f,encoding='utf8',newline='').read(); nl='\r\n' if '\r\n' in s else '\n'; s=s.replace('\r\n','\n')
    for a,b in L:
        assert s.count(a)==1,(f,s.count(a),a[:90]); s=s.replace(a,b)
    open(J+f,'w',encoding='utf8',newline='').write(s.replace('\n',nl))
ed('build/mall_outside.py',[
("def main_street():\n","""ENDS=(-33.3,30.3); AMBER=[]; RAISE=[]      # where the road work closes Main Street; its lamps; ground that lies higher
def barricade(x,y,face,w=2.35,boards=3,words=None):
    \"\"\"the striped boards that close a road: two steel legs on long feet, an amber lamp on each end\"\"\"
    with B.at(x,y,0,face):
        z0=-.055 if boards==3 else 0; H=1.52 if boards==3 else 1.02
        for s in(-1,1): B.set((.40,.41,.42),.45,1); B.box(s*(w/2-.22),0,z0,.05,.05,H-z0); B.box(s*(w/2-.22),0,z0,.06,1.25,.05); B.set((.07,.065,.06),.9); [B.box(s*(w/2-.22),q*.50,z0+.05,.34,.24,.12,.03) for q in(-1,1)]
        for i in range(boards):
            z=H-.22-i*.42; n=round(w/.21); B.set((.80,.79,.76),.55); B.box(0,-.045,z,w,.03,.20)
            for q in(-1,1):
                yy=-.045+q*.0158; B.set((.86,.23,.03),.5)
                for k in range(0,n+1,2):
                    a=-w/2+(k-.55)*w/n; P=[(a,z),(a+w/n,z),(a+w/n+.20,z+.20),(a+.20,z+.20)]; P=[(min(w/2,max(-w/2,u)),v) for u,v in P]
                    if P[1][0]-P[0][0]+P[2][0]-P[3][0]>.03: B.poly([(u,yy,v) for u,v in P],toward=(0,q*99,z))
        for s in(-1,1):
            B.set((.80,.55,.05),.5); B.box(s*(w/2-.22),-.02,H,.10,.09,.07,.01); B.set((.95,.40,.03),.25); B.lathe([(.075,0),(.09,.03),(.09,.13),(.06,.17),(0,.175)],s*(w/2-.22),-.02,H+.07,10); p=P3(s*(w/2-.22),-.02,H+.16); AMBER.append([r2(p.x),r2(p.y),r2(p.z)])
        if words: B.set((.82,.81,.78),.5); B.box(0,-.075,H-.02,1.22,.02,.34); [B.box(q*.45,-.05,H-.1,.03,.02,.35) for q in(-1,1)]; sign(0,-.088,H+.15,1.12,.25,words,'dark',180,tone='#171310')
def cone(x,y,z=-.055):
    B.set((.05,.05,.05),.8); B.box(x,y,z,.36,.36,.03); q=[(.135,.03),(.098,.24),(.066,.42),(.040,.62),(.026,.70),(0,.70)]
    for i,(a,b) in enumerate(zip(q,q[1:])): B.set((.82,.81,.78) if i in(1,) else (.86,.22,.03),.5); B.lathe([a,b],x,y,z,10)
def bench(x,y,face,z=.07):
    with B.at(x,y,z,face):
        oak(); [B.box(0,-.17+i*.115,.43,1.55,.09,.035,.008) for i in range(4)]; [B.beam((-.775,.25+i*.045,.56+i*.135),(.775,.25+i*.045,.56+i*.135),.028,.09) for i in range(3)]; B.set((.022,.026,.028),.4)
        for s in(-.62,.62): B.box(s,-.17,0,.05,.05,.43); B.box(s,.20,0,.05,.05,.43); B.box(s,.02,.38,.05,.44,.05); B.beam((s,.21,.40),(s,.36,.92),.05,.045); B.box(s,-.02,.63,.05,.42,.035); B.box(s,-.20,.43,.045,.045,.2)
        B.tex('snow'); mm=B.mat; [B.box(0,-.17+i*.115,.462,1.48,.085,.014) for i in(2,3)]
    solid(x,y,1.55,.62,0,.95,face)
def main_street():
"""),
("    for x in(-26,-13,13,26): street_lamp(x,46.7,1)\n    for x in(-19.5,-6.8,6.8,19.5): street_lamp(x,56.4,1)\n","""    for x in(-26,-13,13,26): street_lamp(x,46.7,1); solid(x,46.7,.3,.3,0,3.4)
    for x in(-19.5,-6.8,6.8,19.5): street_lamp(x,56.4,1); solid(x,56.4,.3,.3,0,3.4)
"""),
("    B.set(GREEN,.4); [B.cyl((-7.2+i*1.2,44.6,-.02),(-7.2+i*1.2,44.6,.92),.028,seg=8) for i in range(13)]; [B.beam((-7.2,44.6,z),(7.2,44.6,z),.045,.045) for z in(.45,.92)]; brass(); [B.lathe([(0,.0),(.045,.03),(.045,.06),(0,.10)],-7.2+i*1.2,44.6,.90,8) for i in range(13)]; solid(0,45.1,17,1.1,0,1.0)\n","""    # a railing on both sides, open where the crosswalk is
    for s in(-1,1): B.set(GREEN,.4); [B.cyl((s*(3.0+i*1.05),44.6,-.02),(s*(3.0+i*1.05),44.6,.92),.034 if i==0 else .028,seg=8) for i in range(5)]; [B.beam((s*3.0,44.6,z),(s*7.2,44.6,z),.045,.045) for z in(.45,.92)]; brass(.4); [B.lathe([(0,.0),(.045,.03),(.045,.06),(0,.10)] if i else [(0,-.01),(.06,.03),(.06,.075),(0,.125)],s*(3.0+i*1.05),44.6,.90,8) for i in range(5)]; solid(s*5.1,44.6,4.3,.1,0,1.0)
    # across the road you can walk along the shops; the road work at both ends is where it stops
    RAISE.append([-60,55.62,60,58.6,.07]); solid(-1.5,58.75,65.4,.9,0,3)
    for e,s,f in((ENDS[0],-1,90),(ENDS[1],1,-90)):
        barricade(e,46.25,f,2.2,2); barricade(e,49.05,f); barricade(e,51.6,f,2.35,3,'ROAD CLOSED'); barricade(e,54.15,f); barricade(e,57.05,f,2.2,2); solid(e,51.7,.5,14.2,0,1.4); [cone(e-s*.75,y) for y in(47.95,55.3)]; heap(e+s*3.6,51.5,1.9,4.0,1.7,int(e)&31,9,14,5); heap(e+s*2.9,57.0,1.3,1.3,.8,int(e)&15,6,7,2)
    for x,f in((-29.0,180),(-10.9,180),(12.6,180)): bench(x,57.72,f+180)
"""),
("        verge(36.,s); snowline([(s*(8.6+i*3.4),43.6) for i in range(16)],seed=44+s)\n","""        verge(36.,s,y1=45.0); solid(s*(7.2+(23.3 if s>0 else 26.3)/2),44.15,23.3 if s>0 else 26.3,1.5,0,1.1); berm([(31.2,45.05),(20,45.0),(8.0,45.0)] if s>0 else [(-8.0,45.0),(-20,45.0),(-34.4,45.05)],.62,1.9,seed=44+s,step=1.3); snowline([(s*(34.8+i*3.4),43.9) for i in range(8)],seed=44+s)
"""),
("    return abs(x)<8 and 36<y<45.5","    return abs(x)<8 and 36<y<45.5 or ENDS[0]-.3<x<ENDS[1]+.3 and 44.9<y<58.2"),
("    J['hedge']=[]\n","    J['amber']=AMBER; J['hedge']=[]\n"),
("def outside():\n","""def walks():
    \"\"\"walking lines outside, so the gold line knows the way home from anywhere: [{join: a spot, n: [[x,y,z]...], l: [[i,j]...]}]. Looked up from the solid things and the places where big items stand\"\"\"
    BX=[(c[0],c[1],c[2],c[3],math.cos(c[4]),math.sin(c[4])) for c in SOLID if c[5]<1. and c[6]>.4]+[(s['x'],s['y'],s['w']/2+.1,s['d']/2+.1,math.cos(math.radians(s['h'])+math.pi/2*0),math.sin(math.radians(s['h']))) for s in SLOT if s['on']=='floor' and math.hypot(s['x'],s['y'])>36]
    def tight(x,y,w=.42): return any(abs((x-a)*c+(y-b)*s)<hx+w and abs(-(x-a)*s+(y-b)*c)<hy+w for a,b,hx,hy,c,s in BX)
    def clear(p,q): n=max(2,int(math.dist(p[:2],q[:2])/.2)); return not any(tight(p[0]+(q[0]-p[0])*i/n,p[1]+(q[1]-p[1])*i/n,.36) for i in range(n+1))
    def web(join,L,far):
        i0=[0]; seen={0}; E=[]
        while i0:
            i=i0.pop()
            for j in range(len(L)):
                if j!=i and math.dist(L[i][:2],L[j][:2])<far and abs(L[i][2]-L[j][2])<.3 and clear(L[i],L[j]):
                    if (j,i) not in E and (i,j) not in E: E.append((i,j))
                    if j not in seen: seen.add(j); i0.append(j)
        ids=sorted(seen); m={k:n for n,k in enumerate(ids)}; print('WALK',join,len(ids),'of',len(L),'points',len(E),'lines'); return dict(join=join,n=[[r2(L[k][0]),r2(L[k][1]),L[k][2]] for k in ids],l=[[m[a],m[b]] for a,b in E if a in m and b in m])
    out=[]
    X_=(-32.2,-28.6,-23.2,-16.2,-9.5,-4.6,0,4.6,9.5,16.2,23.2,28.6); L=[(0,38.2,-.05),(0,41.8,-.05),(0,45.9,-.05)]+[(x,46.0,-.05) for x in X_ if x]+[(x,52.2,-.05) for x in X_]+[(x,57.15 if abs(x)>2 else 57.0,.07) for x in X_]; out.append(web('enter-main',[p for i,p in enumerate(L) if i<3 or not tight(*p[:2])],8.2))
    L=[(*OL.world(OL.TRAIL,OL.tc(y) if y>45 else 0,y),-.05) for y in(38.2,42,46,50,54,58,62,66,70,74)]; out.append(web('enter-trail',L,5.4))
    L=[(*OL.world(OL.LOT,0,y),-.05) for y in(38.2,43.0,46.9)]
    for i in range(12):
        for j in range(10):
            p=(*OL.world(OL.LOT,-18+i*4.0,47.4+j*4.05),-.05)
            if not tight(*p[:2]): L.append(p)
    for i in range(11):
        for j in range(6):
            p=(*OL.world(OL.YARD,-20.0+i*4.0,37.6+j*4.3),-.05)
            if not tight(*p[:2]) and min(math.dist(p[:2],q[:2]) for q in L)>2.2: L.append(p)
    out.append(web('enter-lot',L,6.2)); return out
def outside():
"""),
])
ed('build/mall_bake.py',[("frames=FRAME,ware=ware_info()","frames=FRAME,ware=ware_info(),walk=walks(),raise_=RAISE")])
ed('site/mall/js/wareplace.js',[("  // the back lot: out of the door,","  // outside: Main Street and across it, the trail, the parking lot\n  for(const W of p.i.walk||[]){const I=W.n.map(q=>add(q[0],q[1],q[2],'c'));for(const[a,b]of W.l)link(I[a],I[b]);if(p.node[W.join]!==undefined&&I.length)link(p.node[W.join],I[0]);}\n  // the back lot: out of the door,")])
ed('site/mall/js/place.js',[("  floor(x,y,z){const w=".strip()+"this.ware.at(x,y,z);","floor(x,y,z){if(z<2)for(const q of this.i.raise_||[])if(x>q[0]&&x<q[2]&&y>q[1]&&y<q[3])return q[4];const w=this.ware.at(x,y,z);")])
ed('site/mall/js/yard.js',[
("...J.lant.map(([x,y,z])=>[x,z,-y,.95,1,1,'trail']),","...J.lant.map(([x,y,z])=>[x,z,-y,.95,1,1,'trail']),...(J.amber||[]).map(([x,y,z],i)=>[x,z,-y,.85,2+(i*.37)%1*.9,1,'main']),"),
("float n=smoothstep(.25,.9,uNight);if(n<.01)discard;gl_FragColor=vec4(mix(vec3(1.,.80,.56),vec3(1.,.72,.40),k)*g*n*","float n=smoothstep(.25,.9,uNight);vec3 q=mix(vec3(1.,.80,.56),vec3(1.,.72,.40),min(k,1.));if(k>1.5){/* road-work lamps blink, day and night */n=.25+.75*n;n*=smoothstep(.42,.5,abs(fract(uTime*.75+k*2.7)-.5)*2.);q=vec3(1.,.36,.03)*1.5;}if(n<.01)discard;gl_FragColor=vec4(q*g*n*"),
("g=pow(max(1.-r,0.),2.6)*.55+pow(max(1.-r*2.6,0.),2.)*.8*k*2.;","g=pow(max(1.-r,0.),2.6)*.55+pow(max(1.-r*2.6,0.),2.)*.8*min(k,1.)*2.;"),
])
ed('site/mall/js/outside.js',[
("(vn(vec2(vU.x*2.9,hk.z*3.1+iL.x))-.5)*.085","(vn(vec2(vU.x*2.9,hk.z*3.1))-.5)*.085"),
("vec3 sky=mix(leafSky(),uSky*(1.+.35*uNight),sn)","vec3 sky=mix(leafSky()*(1.+.9*uNight),uSky*(1.+.35*uNight),sn)"),
("mix(leafSky(),uSky*(1.+1.1*uNight),sn))*ao","mix(leafSky()*(1.+.35*uNight),mix(uSky,vec3(dot(uSky,vec3(.3,.59,.11))),.35*uNight)*(1.+1.0*uNight),sn))*ao"),
])
