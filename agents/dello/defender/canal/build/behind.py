import re
# Everything behind the fronts, so a building is a building from any side and the land goes on. Part 'back'. Read by street.py (same names in reach).
# Each building gets sides, a back and a roof. Then: the back lots, the square in front of the courthouse, the streets round it, a far edge of fields and woods.
MORE=json.load(open(TX+'more.json')); MR=MORE['R']; rb=random.Random(77); CH=float(re.search(r'\bZC *= *([\d.]+)',open(HERE+'/../../house/build/'+next(f for f in('front.py','kit.py','parts.py','build.py') if re.search(r'\bZC *= *[\d.]+',open(HERE+'/../../house/build/'+f,encoding='utf8').read())),encoding='utf8').read()).group(1))
def muv(n,fx,fy): x,y,w,h=MR[n]; W,H=MORE['size']; return ((x+.5+fx*(w-1))/W,1-(y+.5+(1-fy)*(h-1))/H)
def more(n,q,mat='more',tint=(1,1,1),toward=None,flip=False): B.tex(mat,tint); B.poly(q,uv=[muv(n,1-a if flip else a,b) for a,b in((0,0),(1,0),(1,1),(0,1))],toward=toward)
def vn(c): B.set(c,.7,0,'vn')                 # small dark things: lit by a formula, so they take no room in the light picture
def bar(x0,y0,x1,y1,z,h,t):                   # a thin rail between two points: front, back and top
    d=Vector((x1-x0,y1-y0,0)).normalized(); n=Vector((-d.y,d.x,0))*t/2; a,b=Vector((x0,y0,z)),Vector((x1,y1,z)); u=Vector((0,0,h)); c=(a+b)/2+u/2
    for s in(-1,1): B.poly([a+n*s,b+n*s,b+n*s+u,a+n*s+u],toward=c+n*s*99)
    B.poly([a-n+u,b-n+u,b+n+u,a+n+u],toward=c+u*99)
def fw(x,z,ww,wh,k,arch=False,frame=WHITE,sill=True):
    """a window that is a flat picture with a frame, a sill and a lintel"""
    T=(x,-9,z); vc(tuple(v*.9 for v in frame),.6); B.poly(quad(x-ww/2-.07,x+ww/2+.07,z-.05,z+wh+.07,-.014),toward=T); art(k,quad(x-ww/2,x+ww/2,z,z+wh,-.024),'lit' if k.startswith('lit') else 'pane',toward=T); vc(tuple(v*.8 for v in frame),.6); B.poly(quad(x-ww/2,x+ww/2,z+wh/2-.025,z+wh/2+.025,-.032),toward=T); vc(STONE,.85)
    if sill: B.poly(quad(x-ww/2-.12,x+ww/2+.12,z-.14,z-.03,-.09),toward=T); B.poly([(x-ww/2-.12,-.09,z-.03),(x+ww/2+.12,-.09,z-.03),(x+ww/2+.12,0,z-.03),(x-ww/2-.12,0,z-.03)],toward=(x,0,99))
    B.poly(quad(x-ww/2-.14,x+ww/2+.14,z+wh+.05,z+wh+.24,-.03),toward=T)
def back_door(x,z=0,w=.95,h=2.1,col=(.10,.12,.11),lamp=False,step=.18):
    T=(x,-9,1); vc(tuple(v*.6 for v in WHITE),.6); B.poly(quad(x-w/2-.09,x+w/2+.09,z+step,z+step+h+.09,-.012),toward=T); vc(col,.5); B.poly(quad(x-w/2,x+w/2,z+step,z+step+h,-.022),toward=T); vc(tuple(v*.7 for v in col),.5); [B.poly(quad(x-w/2+.12,x+w/2-.12,z+step+a,z+step+b,-.027),toward=T) for a,b in((.16,.86),(1.02,h-.14))]
    vc(DSTONE,.9); B.box(x,-.32,z,w+.5,.62,step,0,'+y,-z')
def downspout(x,z0,z1): vc((.24,.24,.235),.5); B.cyl((x,-.07,z0),(x,-.07,z1),.045,seg=5,caps=False); B.box(x,-.09,z1,.24,.20,.22,0,'+y')
def shell(w,h,ct,dep,tint,mat='brick',l=None,r=None,b=0,seed=1,back='flat',sidew=0,chim=1,roofz=None,plain=False):
    """the rest of a building whose front is already there. l, r, b: how high the left, right and back walls start (0 = the ground, None = hidden by a neighbour). h = top of the front wall, ct = top of its cornice"""
    R=random.Random(seed); pr=.26; rz=roofz or h-.62; rk_=rz-.22; dk=tuple(v*.94 for v in tint); lerp=lambda y:rz+(rk_-rz)*y/dep
    if plain:      # the outer streets: nobody ever stands where these roofs or backs could be seen, so they are simple, but whole
        B.tex(mat,dk); [B.poly([(x,0,z0),(x,dep,z0),(x,dep,h-.3),(x,0,h)],toward=(x+s*99,3,h)) for x,s,z0 in((0,-1,l),(w,1,r)) if z0 is not None]; B.poly([(0,dep,0),(w,dep,0),(w,dep,h-.3),(0,dep,h-.3)],toward=(w/2,99,2)); vc((.10,.098,.095),.9); B.poly([(0,.0,h-.1),(w,.0,h-.1),(w,dep,h-.35),(0,dep,h-.35)],toward=(w/2,0,99)); fl=2 if h>9.6 else 1
        for x,s,z0 in((0,-1,l),(w,1,r)):
            if z0==0 and sidew:
                with (B.at(0,dep,0,-90) if s<0 else B.at(w,0,0,90)): [fw(dep*(i+.5)/sidew,4.1+f*(h-4.3)/fl,.95,1.55,R.choice(['dim1','dim2','dim3','lit2' if R.random()<.4 else 'dim1'])) for f in range(fl) for i in range(sidew)]
        if chim: x,y=w*R.uniform(.12,.88),dep*R.uniform(.15,.5); B.tex('brick',tuple(v*.9 for v in DRED)); B.box(x,y,h-.5,.62,.92,1.6,0,'-z')
        return
    k=R.uniform(.50,.74); B.tex('asphalt',(k*1.02,k,k*.97)); n=2 if dep>9 else 1
    for i in range(n): a,c=dep*i/n,dep*(i+1)/n; B.poly([(0,a,lerp(a)),(w,a,lerp(a)),(w,c,lerp(c)),(0,c,lerp(c))],toward=(w/2,a,99))
    B.tex(mat,dk); B.poly([(0,pr,rz-.02),(w,pr,rz-.02),(w,pr,ct-.03),(0,pr,ct-.03)],toward=(w/2,99,ct)); vc(tuple(v*.8 for v in STONE),.9); B.box(w/2,pr/2+.045,ct-.05,w,pr+.05,.05,0,'-z')
    for x,s,z0 in((0,-1,l),(w,1,r)):
        if z0 is None: continue
        X=x-s*.24; O=(x+s*99,dep/2,h); I_=(x-s*99,dep/2,h); St=[(0,dep*.36,h),(dep*.36,dep*.70,h-.27),(dep*.70,dep,h-.52)]
        B.tex(mat,dk); B.poly([(x,0,h-.02),(x,pr,h-.02),(x,pr,ct-.03),(x,0,ct-.03)],toward=O)
        for i,(a,c,t) in enumerate(St):
            B.tex(mat,dk); B.poly([(x,a,z0),(x,c,z0),(x,c,t),(x,a,t)],toward=O); B.poly([(X,a,lerp(a)-.03),(X,c,lerp(c)-.03),(X,c,t),(X,a,t)],toward=I_)
            z_=St[i+1][2] if i<2 else lerp(c)-.3; B.poly([(x,c,z_),(X,c,z_),(X,c,t),(x,c,t)],toward=(x,99,t)); vc(tuple(v*.85 for v in STONE),.9); B.box(x-s*.12,(a+c)/2+.02,t,.34,c-a+.04,.07,0,'-z')
        if z0>2.4 and h-z0>2.6:       # high above a lower neighbour: a couple of windows in the bare wall
            with (B.at(0,dep,0,-90) if s<0 else B.at(w,0,0,90)):
                for i in range(2): u=dep*(.34+.30*i); fw(u,max(z0+1.5,h-2.9),.85,1.35,R.choice(['dim1','dim2','dim3']),sill=True)
        elif z0<=2.4 and sidew:
            with (B.at(0,dep,0,-90) if s<0 else B.at(w,0,0,90)):
                fl=2 if h>9.6 else 1; fh=(h-4.3)/fl
                for f in range(fl):
                    for i in range(sidew): fw(dep*(i+.5)/sidew,4.1+f*fh,.95,1.55,R.choice(['dim1','dim2','dim3','dim2','lit2' if R.random()<.4 else 'dim1']))
                for i in range(1,sidew): fw(dep*(i+.5)/sidew,1.25,.95,1.5,R.choice(['dim1','dim2']))
    if b is not None:
        with B.at(w,dep,0,180):
            zt=rk_+.02; B.tex(mat,tuple(v*.88 for v in tint)); B.poly(quad(0,w,b,zt),toward=(w/2,-9,2)); vc((.26,.26,.255),.5); B.box(w/2,-.07,zt-.08,w+.1,.16,.14,0,'+y')
            if back!='none':
                fl=2 if h>9.6 else 1; n=max(2,round(w/3.1)); fh=(zt-3.9)/fl; dn=R.randrange(n)
                for f in range(fl):
                    for i in range(n):
                        if R.random()<.10: continue
                        fw(w*(i+.5)/n+R.uniform(-.1,.1),4.0+f*fh,R.choice([.85,.95]),1.5,R.choice(['dim1','dim2','dim3','dim2','dim3','lit1' if R.random()<.25 else 'dim1']))
                if b<1:
                    for i in range(n):
                        x=w*(i+.5)/n
                        if i==dn: back_door(x,col=R.choice([(.10,.12,.11),(.20,.05,.04),(.06,.08,.12),(.24,.20,.14)]))
                        elif R.random()<.75: fw(x,1.5,.9,1.1,R.choice(['dim1','dim3']))
                downspout(.35 if R.random()<.5 else w-.35,b,zt)
    for i in range(chim):             # chimneys, a hatch, pipes: what a roof carries
        x,y=w*R.uniform(.12,.88),dep*R.uniform(.35,.85); z=lerp(y); B.tex('brick',tuple(v*.9 for v in DRED)); B.box(x,y,z-.1,.62,.92,1.35,0,'-z'); vc(STONE,.9); B.box(x,y,z+1.25,.76,1.06,.10,0,'-z'); vc((.05,.045,.04),.9); B.poly([(x-.2,y-.32,z+1.355),(x+.2,y-.32,z+1.355),(x+.2,y+.32,z+1.355),(x-.2,y+.32,z+1.355)],toward=(x,y,99))
    x,y=w*R.uniform(.25,.75),dep*R.uniform(.30,.55); z=lerp(y); vc((.30,.31,.31),.5,0); B.box(x,y,z-.05,.95,.95,.38,.02,'-z'); x,y=w*R.uniform(.2,.8),dep*R.uniform(.6,.85); vc((.36,.37,.37),.45,1); B.box(x,y,lerp(y)-.05,1.25,.95,.85,.02,'-z'); vc((.09,.09,.09),.6); B.poly([(x-.5,y-.482,lerp(y)+.15),(x+.5,y-.482,lerp(y)+.15),(x+.5,y-.482,lerp(y)+.68),(x-.5,y-.482,lerp(y)+.68)],toward=(x,y-9,z)); vc((.13,.13,.13),.7)
    for i in range(2): x,y=w*R.uniform(.1,.9),dep*R.uniform(.3,.9); B.cyl((x,y,lerp(y)-.05),(x,y,lerp(y)+.55),.055,seg=5)
def fblock(w,h,tint,mat,n,fl,seed,lits={},col=GREEN,dep=11,l=0,r=0,sw=0,shop=True,awn=None,b=0):
    """a building of the outer streets: a plain front plus its shell"""
    R=random.Random(seed); T=(w/2,-9,2); base=3.7; fh=(h-base-.7)/fl; wall((0,0),(w,0),0,h,lambda:B.tex(mat,tint),T[:2])
    if shop:
        vc(col,.6); B.poly(quad(.35,w-.35,0,3.2,-.03),toward=T); m=max(2,round(w/2.7)); d=R.randrange(m)
        for i in range(m):
            a=.55+(w-1.1)*i/m+.08; c=.55+(w-1.1)*(i+1)/m-.08
            if i==d: c0=(a+c)/2; vc(tuple(v*1.4 for v in col),.5); B.poly(quad(c0-.5,c0+.5,.1,2.35,-.045),toward=T); art('dim1',quad(c0-.34,c0+.34,.9,2.2,-.055),'pane',toward=T); art('dim2',quad(a,c,2.45,3.0,-.045),'pane',toward=T)
            else: art(R.choice(['d_shoe','d_tail','d_hard','d_book','d_drug','d_piano','d_chair','d_barb']),quad(a,c,.62,2.35,-.045),'pane',toward=T); art('dim1',quad(a,c,2.45,3.0,-.045),'pane',toward=T)
        vc(tuple(v*1.5 for v in col),.6); B.poly(quad(.3,w-.3,3.05,3.55,-.09),toward=T); B.poly([(.3,-.09,3.55),(w-.3,-.09,3.55),(w-.3,0,3.55),(.3,0,3.55)],toward=(w/2,0,99))
        if awn: vc(awn,.95); B.poly([(.4,-.05,3.0),(w-.4,-.05,3.0),(w-.4,-1.15,2.35),(.4,-1.15,2.35)],toward=(w/2,-9,99)); B.poly(quad(.4,w-.4,2.1,2.35,-1.15),toward=T)
    else:
        for i in range(n): x=w*(i+.5)/n; fw(x,1.2,1.05,1.7,R.choice(['dim1','dim2','dim3'])) if i!=n//2 else back_door(x,0,1.1,2.3,col)
    vc(STONE,.85); B.box(w/2,-.05,base-.12,w,.12,.18,0,'+y')
    for f in range(fl):
        for i in range(n): fw(w*(i+.5)/n,base+f*fh+fh*.24,.98,fh*.56,lits.get((f,i)) or R.choice(['dim1','dim2','dim3','dim2']))
    vc(R.choice([STONE,(.30,.34,.27),(.44,.38,.29),(.26,.31,.33)]),.75); mold([(0,h-.55),(.06,h-.5),(.08,h-.3),(.30,h-.18),(.34,h-.06),(0,h+.02)],0,w); shell(w,h,h+.03,dep,tint,mat,l,r,b,seed+400,sidew=sw,chim=seed%2,plain=True)
def flamp(x,y,face,on=True):
    """a street lamp of the outer streets: the same shape as the old iron ones, far fewer pieces"""
    a=math.radians(face)
    with B.at(x-1.12*math.cos(a),y-1.12*math.sin(a),G0,face):
        vn((.030,.036,.034)); B.cyl((0,0,0),(0,0,.9),.13,.08,6,caps=False); B.cyl((0,0,.9),(0,0,4.4),.06,.045,5,caps=False); B.tube([(0,0,4.4),(.08,0,4.95),(.34,0,5.17),(.78,0,5.17),(1.04,0,4.98),(1.12,0,4.76)],.032,4); B.lathe([(.25,4.48),(.17,4.63),(.06,4.72),(0,4.78)],1.12,0,0,8); B.set((1,.93,.8),.3,mat='glowB'); B.lathe([(0,4.27),(.10,4.29),(.16,4.36),(.17,4.47)],1.12,0,0,8)
    light('B',x,y,G0+4.45,1350,.10)
def card(x,y,h,kind,rz=None,z=None,wide=1.15):
    """a tree at a distance: three crossed pictures"""
    z=G0 if z is None else z; asp=MR[kind][2]/MR[kind][3]; r=h*asp/2*wide; a0=rb.uniform(0,180) if rz is None else rz; c=rb.uniform(.82,1.12); n=3
    for i in range(n): a=math.radians(a0+i*180/n); dx,dy=r*math.cos(a),r*math.sin(a); more(kind,[(x-dx,y-dy,z-.05),(x+dx,y+dy,z-.05),(x+dx,y+dy,z+h),(x-dx,y-dy,z+h)],'flora',(c,c,c),toward=(x+9*math.sin(a),y-9*math.cos(a),z+1),flip=i==1)
def fence(pts,gate=()):
    """a low iron fence round the grass"""
    for (x0,y0),(x1,y1) in zip(pts,pts[1:]):
        L=math.hypot(x1-x0,y1-y0); m=max(1,round(L/2.4)); d=((x1-x0)/L,(y1-y0)/L)
        for i in range(m+1):
            if i==m and (x1,y1)!=pts[-1]: continue
            x,y=x0+d[0]*L*i/m,y0+d[1]*L*i/m; vn((.024,.028,.027)); B.box(x,y,G0,.085,.085,1.02,0,'-z,+z'); B.poly([(x-.06,y-.06,G0+1.02),(x+.06,y-.06,G0+1.02),(x+.06,y+.06,G0+1.02),(x-.06,y+.06,G0+1.02)],toward=(x,y,99)); 
        for z in(.14,.86): bar(x0,y0,x1,y1,G0+z,.035,.03)
        q=int(L/.17)
        for i in range(q): u=L*(i+.5)/q; x,y=x0+d[0]*u,y0+d[1]*u; w=.009; B.poly([(x-d[0]*w,y-d[1]*w,G0+.08),(x+d[0]*w,y+d[1]*w,G0+.08),(x+d[0]*w*.3,y+d[1]*w*.3,G0+.98),(x-d[0]*w*.3,y-d[1]*w*.3,G0+.98)],toward=(x-d[1]*9,y+d[0]*9,G0))
def hedge(x0,x1,y0,y1,h=.95,seed=1):
    r=random.Random(seed); lx,ly=x1-x0,y1-y0; n=max(2,round(max(lx,ly)/.8)); al=lx>=ly; W=(ly if al else lx)/2; cx,cy=(x0+x1)/2,(y0+y1)/2; pr=[(-1,0),(-1.04,.5),(-.9,.88),(-.55,1),(.55,1),(.9,.88),(1.04,.5),(1,0)]; P_=[]
    for i in range(n+1): u=i/n; j=[(a*W+r.uniform(-.035,.035),b*h+(r.uniform(-.035,.035) if b else 0)) for a,b in pr]; P_.append([(x0+lx*u,cy+o,G0+z) if al else (cx+o,y0+ly*u,G0+z) for o,z in j])
    B.tex('grass',(.40,.50,.38)); mid=(cx,cy,G0+.3)
    for i in range(n):
        for j in range(len(pr)-1): q=[P_[i][j],P_[i+1][j],P_[i+1][j+1],P_[i][j+1]]; c=[sum(p[k] for p in q)/4 for k in range(3)]; o=(c[0],cy,G0+.35) if al else (cx,c[1],G0+.35); B.poly(q,toward=tuple(c[k]+(c[k]-o[k])*9 for k in range(3)),smooth=True)
    for e,s in((0,-1),(n,1)): B.poly(P_[e],toward=(cx+s*99*al,cy+s*99*(not al),G0))
def ground_(x0,x1,y0,y1,z,mat,tint,toward=99,n=1):
    for i in range(n): a,b=(x0+(x1-x0)*i/n,x0+(x1-x0)*(i+1)/n) if x1-x0>=y1-y0 else (x0,x1); c,d=(y0,y1) if x1-x0>=y1-y0 else (y0+(y1-y0)*i/n,y0+(y1-y0)*(i+1)/n); k=.93+.12*((i*5)%3)/2; B.tex(mat,tuple(v*k for v in tint)); B.poly([(a,c,z),(b,c,z),(b,d,z),(a,d,z)],toward=(a,c,99))
def kerb(x0,x1,y0,y1): vc((.37,.345,.30),.85); B.box((x0+x1)/2,(y0+y1)/2,RD-.02,x1-x0,y1-y0,.17+.002,0,'-z')
def trestle(x,y,rz):
    """a street-closed barrier: two striped boards on legs"""
    with B.at(x,y,RD if -41<y<-31.5 else G0,rz):
        for z in(.52,.86):
            for i in range(8): vc([(.62,.60,.55),(.62,.17,.02)][i%2],.6); a=-1.15+i*2.3/8; [B.poly([(a+.06,s*.02,z),(a+2.3/8+.06*(i<7),s*.02,z),(a+2.3/8-.06*(i<7),s*.02,z+.2),(a-.06*(i>0),s*.02,z+.2)],toward=(a,s*99,z)) for s in(-1,1)]
            vc((.4,.38,.34),.8); B.poly([(-1.15,-.02,z+.2),(1.15,-.02,z+.2),(1.15,.02,z+.2),(-1.15,.02,z+.2)],toward=(0,0,99))
        vc((.30,.24,.16),.85)
        for x_ in(-.95,.95): [B.beam((x_,s*.30,0),(x_,s*.03,1.08),.06,.04) for s in(-1,1)]
def sash_wall(L,h,tint,mat,holes,lits,seed=1,lintel='stone',z=0):
    """a wall seen from close by: real window openings"""
    R=random.Random(seed); wall((0,0),(L,0),z,h,lambda:B.tex(mat,tint),(L/2,-9),[(x,x+w,a,a+t) for x,a,w,t in holes])
    for i,(x,a,w,t) in enumerate(holes): window(x,a,w,t,WHITE,lintel,STONE,lits.get(i) or R.choice(['dim1','dim2','dim3']),tint,mat)
def behind():
    # ---- the buildings that were only fronts
    with B.at(-78.5,-26,G0,90):               # Canal Street, west side
        shell(10,8.05,8.49,13.5,DRED,r=6.6,b=0,seed=1); 
        with B.at(10,0,0): shell(7.2,7.65,8.09,13.5,CREAMB,seed=2)
        with B.at(17.2,0,0): shell(11.8,11.15,11.59,13.5,RED,l=6.4,r=6.6,seed=3,chim=2)
        with B.at(29,0,0): shell(11,7.85,8.29,13.5,TAN,r=0,seed=4)
        x=42; H_=(8.4,11.2,8.0,10.8,8.2); M_=((DRED,'brick'),(PALE,'ashlar'),(BROWN,'brick'),(TAN,'brick'),(RED,'brick')); W_s=(13,12,14,12,23)
        for i,w in enumerate(W_s):
            with B.at(x,0,0): shell(w,H_[i]-.06,H_[i]+.02,13.5,*M_[i],l=0 if i==0 else H_[i-1]-1 if H_[i]>H_[i-1] else None,r=0 if i==4 else H_[i+1]-1 if H_[i]>H_[i+1] else None,seed=10+i)
            x+=w
        # the slot between two buildings at y 14..16: a gate, set back a little, and dark behind it
        with B.at(40,.9,0): vc((.055,.085,.065),.6); B.poly(quad(0,2,0,2.5),toward=(1,-9,1)); [ (vc((.035,.055,.042),.6),B.poly(quad(i*.25-.012,i*.25+.012,.05,2.5,-.006),toward=(1,-9,1))) for i in range(1,8)]; vc(IRON,.5); B.box(1,-.03,.5,2,.05,.12,0,'+y'); B.box(1,-.03,1.9,2,.05,.12,0,'+y'); B.tex('brick',DRED); B.box(1,.12,2.5,2,.3,.55,0); vc(STONE,.85); B.box(1,.12,3.05,2,.42,.09,0)
        ground_(40,42,.0,13.4,0,'walk',(.72,.71,.69))
    with B.at(-61.5,16,G0,-90):               # Canal Street, east side
        shell(12.4,11.35,11.51,12.5,PALE,'ashlar',l=7.4,r=7.0,seed=21,chim=2)
        with B.at(12.4,0,0): shell(10.6,8.05,8.49,12.5,TAN,seed=22)
        with B.at(23,0,0): shell(9,10.95,11.39,12.5,RED,l=7.0,r=6.9,seed=23)
        with B.at(32,0,0): shell(10,7.95,8.39,12.5,CREAMB,b=None,seed=24)
    y=16
    for i,w in enumerate(W_s):
        HH=[q*.95+.5 for q in H_]; t,m=[(TAN,'brick'),(RED,'brick'),(GREYB,'brick'),(DRED,'brick'),(PALE,'ashlar')][i]
        with B.at(-61.5,y+w,G0,-90): shell(w,HH[i]-.06,HH[i]+.02,14,t,m,l=0 if i==4 else HH[i+1]-1 if HH[i]>HH[i+1] else None,r=None if i==0 else HH[i-1]-1 if HH[i]>HH[i-1] else None,seed=30+i)
        y+=w
    with B.at(-90,90,G0,0): shell(40,9.44,9.52,12,DRED,l=0,r=0,seed=40,chim=3,back='none')
    with B.at(-61.5,-26,G0,0):                # Court Street, the row before the courthouse
        with B.at(12.5,0,0): shell(8,10.75,11.19,11,BROWN,l=6.9,r=6.7,seed=51)
        with B.at(20.5,0,0): shell(6.5,7.75,8.19,11,GREYB,seed=52)
        with B.at(27,0,0): shell(10,11.35,11.79,11,RED,l=6.7,r=7.5,seed=53,chim=2)
        with B.at(37,0,0):                    # the bank: its east side and back are a few steps from the courthouse windows
            shell(9.5,8.6,8.6,11,PALE,'ashlar',b=None,seed=54,roofz=7.75,chim=0)
            with B.at(9.5,0,0,90):
                sash_wall(11,8.6,PALE,'ashlar',[(1.5,1.2,1.15,2.5),(4.9,1.2,1.15,2.5),(8.3,1.2,1.15,2.5),(1.5,5.1,1.15,1.7),(4.9,5.1,1.15,1.7),(8.3,5.1,1.15,1.7)],{1:'dim2'},5); vc((.60,.55,.46),.8); B.box(5.5,-.05,0,11,.12,.55,0,'+y,-z'); mold([(0,4.35),(.07,4.38),(.07,4.55),(.12,4.62),(0,4.68)],0,11); mold([(0,7.3),(.05,7.32),(.08,7.5),(.26,7.66),(.28,7.8),(0,7.9)],0,11); B.box(5.5,.1,8.6,11,.42,.10,0,'-z')
                B.tex('ashlar',PALE); B.poly([(0,.26,7.5),(11,.26,7.5),(11,.26,8.6),(0,.26,8.6)],toward=(5,99,8))
            with B.at(9.5,11,0,180):
                sash_wall(9.5,7.9,tuple(v*.96 for v in PALE),'ashlar',[(1.2,1.5,.95,1.6),(7.2,1.5,.95,1.6),(1.2,4.7,.95,1.7),(4.25,4.7,.95,1.7),(7.2,4.7,.95,1.7)],{3:'lit2'},6); back_door(4.7,0,1.0,2.15,(.05,.07,.10)); vc((.05,.05,.052),.6); [B.box(1.675+dx,-.05,1.55,.022,.022,1.5,0,'-z,+z') for q in(0,6) for dx in(q-.36,q-.12,q+.12,q+.36)]; downspout(9.15,0,7.8); vc((.26,.26,.255),.5); B.box(4.75,-.07,7.8,9.6,.16,.14,0,'+y')
    with B.at(-118,-26,G0,0): shell(12,8.54,8.62,13,BROWN,l=None,seed=61)
    with B.at(-106,-26,G0,0): shell(14,10.54,10.62,13,GREYB,l=7.6,r=7.0,seed=62)
    with B.at(-130,-26,G0,0): fblock(12,10.4,RED,'brick',4,2,63,{(0,1):'lit1'},OX,13,0,7.6)
    with B.at(-130,-46,G0,90): shell(20,9.54,9.62,13,TAN,l=0,r=0,seed=64,chim=2,back='none')
    for i,(x,w,h,t,l,r) in enumerate(((-77,14,8.4,CREAMB,None,None),(-91,15,11.2,RED,7.4,7.4),(-106,24,8.4,GREYB,None,0))):
        with B.at(x,-44.5,G0,180): shell(w,h-.06,h+.02,14,t,l=l,r=r,seed=71+i)
    # the corner building across from Canal Street. Its long side faces the square, right beside the walk to the courthouse
    with B.at(-64,-44.5,G0,180):
        shell(13,10.74,10.82,14,BROWN,l=9.9,r=7.4,seed=70,chim=2)
        with B.at(0,14,0,-90):
            H_1=[(1.1,1.0,1.0,1.75),(4.1,1.0,1.0,1.75),(9.9,1.0,1.0,1.75)]+[(x,z,1.0,1.75) for z in(4.55,7.65) for x in(1.1,4.1)]+[(x,7.65,1.0,1.75) for x in(7.1,9.9,12.1)]
            sash_wall(14,9.95,BROWN,'brick',H_1,{4:'lit3',8:'lit2'},9); vc((.36,.33,.28),.85); B.box(7,-.05,0,14,.12,.46,0,'+y,-z'); mold([(0,3.70),(.06,3.72),(.06,3.88),(.10,3.94),(0,3.98)],0,14)
            more('ghost1',quad(6.0,13.6,4.35,6.95,-.012),'ghost',toward=(7,-9,5)); back_door(7.6,0,1.05,2.2,(.05,.10,.08)); vc((.05,.10,.08),.5); B.box(7.6,-.45,2.62,1.7,.9,.10,.02,''); vc(IRON,.5); [B.tube([(7.6+s*.7,-.02,3.1),(7.6+s*.7,-.84,2.70)],.014,4) for s in(-1,1)]; downspout(13.62,0,9.9); downspout(.38,0,9.9)
    for i,(w,h,t,n) in enumerate(((9,8.6,GREYB,3),(9,10.2,TAN,3))):   # two more that look over the square
        with B.at(-64,-76.5+9*i,G0,90): fblock(w,h,t,'brick',n,1 if i==0 else 2,81+i,{(0,1):'lit1'},[NAVY,OX][i],12,0 if i==0 else 7.6,7.6 if i==0 else None,2,awn=(.10,.17,.12) if i else None)
    # ---- the back lots, between Canal Street and the courthouse
    ground_(-49,-30.35,-15,26,G0-.02,'asphalt',(1.05,1.03,1.0),n=4); ground_(-30.4,-15,12,26,G0+.025,'grass',(1,1,1),n=2)
    for i in range(7): stripe(-36.2,-31.4,-11+i*2.75-.05,-11+i*2.75+.05,(.50,.49,.45),G0-.012)
    for i in range(5): stripe(-46.6,-42.0,10+i*2.75-.05,10+i*2.75+.05,(.50,.49,.45),G0-.012)
    hedge(-30.35,-29.55,-14.4,25.4,.92,3)
    for n,x,y,rz,h in(('city-sedan',-33.8,-9.6,90,(.42,.41,.38)),('ashgrove-family-car',-33.9,-1.4,-90,(.05,.10,.09)),('city-suv',-33.8,4.1,90,(.09,.10,.13)),('city-sedan',-44.3,14.1,90,(.17,.04,.03))): prop('back',n,x,y,G0-.02,rz,2600,hue=h)
    prop('back','cafe-dumpster',-31.6,-13.2,G0-.02,0,600)
    for x,y in((-45.2,-14.3),(-44.5,-14.35),(-48.3,-8.2)): vc((.25,.26,.255),.45,1); B.cyl((x,y,G0),(x,y,G0+.78),.24,.27,9,caps=False); B.lathe([(.29,.78),(.26,.84),(.05,.90),(0,.90)],x,y,G0,9)
    with B.at(-34.5,-15,G0,180): vc(DSTONE,.9); B.box(2.6,-.75,-.02,4.2,1.5,1.0,.02,'+y'); vc((.13,.15,.14),.55); B.poly(quad(1.2,4.0,1.0,3.6,-.03),toward=(2,-9,2)); [(vc((.09,.10,.095),.55),B.poly(quad(1.2,4.0,1.0+j*.29,1.03+j*.29,-.04),toward=(2,-9,2))) for j in range(1,9)]; vc((.36,.10,.05),.6); B.box(2.6,-1.51,.62,4.0,.05,.2,0,'+y')      # a loading dock behind the furniture shop
    with B.at(-49,-6.4,G0,90):                  # a wooden stair up to Mrs. Whitcomb's back door
        wd=lambda k=1:vc((.30*k,.22*k,.15*k),.85); wd(); B.box(6.6,-.75,3.52,2.6,1.5,.12,0); back_door(6.7,3.62,.95,2.1,(.20,.05,.04),step=.02); n=9
        for i in range(n): wd(.9+.1*(i%2)); B.box(5.2-i*.46,-.95,3.3-i*.40,.52,1.05,.06,0)
        wd(.8); [B.beam((5.35,y,3.5),(1.1,y,-.05),.24,.06) for y in(-.44,-1.46)]; [B.box(x,y,0,.13,.13,h,0,'-z') for x,y,h in((5.45,-1.42,4.6),(7.8,-1.42,4.6),(5.45,-.1,3.5),(7.8,-.1,3.5),(1.15,-1.46,1.1),(3.2,-1.46,2.75))]; [B.beam((7.8,-1.42,3.62+z),(5.45,-1.42,3.62+z),.08,.05) for z in(.5,.94)]; [B.beam((5.45,-1.46,3.62+z),(1.15,-1.46,.1+z),.08,.05) for z in(.5,.94)]
    with B.at(-41.5,20.2,G0,0):                 # an old wooden garage
        L,D,H1,H2=8.0,5.2,2.7,4.1; c=(.34,.30,.235); vc(c,.9); [B.poly([(x,-D/2,0),(x,D/2,0),(x,D/2,H1),(x,0,H2),(x,-D/2,H1)],toward=(x*9,0,1)) for x in(-L/2,L/2)]; [B.poly([(-L/2,y,0),(L/2,y,0),(L/2,y,H1),(-L/2,y,H1)],toward=(0,y*9,1)) for y in(-D/2,D/2)]; vc((.075,.07,.068),.9); [B.poly([(-L/2-.3,s*(D/2+.35),H1-.18),(L/2+.3,s*(D/2+.35),H1-.18),(L/2+.3,0,H2+.04),(-L/2-.3,0,H2+.04)],toward=(0,s*9,99)) for s in(-1,1)]; vc((.16,.05,.035),.8)
        for x in(-2,2): B.poly(quad(x-1.4,x+1.4,.02,2.3,-D/2-.02),toward=(0,-9,1)); vc((.58,.54,.46),.7); [B.poly(quad(x+a,x+a+.1,.02,2.3,-D/2-.03),toward=(0,-9,1)) for a in(-1.4,-.05,1.3)]; vc((.16,.05,.035),.8)
        vc(tuple(v*.8 for v in c),.9); [B.poly(quad(-L/2+i*.5,-L/2+i*.5+.02,0,H1,-D/2-.008),toward=(0,-9,1)) for i in range(1,16)]
    for x,y in((-38.6,8.5),(-38.6,-13.9)): vn((.10,.078,.058)); B.cyl((x,y,G0),(x,y,G0+9.4),.15,.11,6); B.beam((x-1.1,y,G0+8.7),(x+1.1,y,G0+8.7),.11,.11); vn((.20,.21,.21)); B.cyl((x+.28,y,G0+7.2),(x+.28,y,G0+8.1),.2,seg=7)
    vn((.015,.015,.016))
    for o in(-1,0,1): p=[(-38.6+o,-13.9+22.4*t,G0+8.85-.9*t*(1-t)) for t in np.linspace(0,1,8)]; B.tube(p,.013,3); p=[(-38.6+o-10*t,8.5+t*(1.2+o),G0+8.85-1.6*t-1.2*t*(1-t)) for t in np.linspace(0,1,7)]; B.tube(p,.011,3); p=[(-38.6+o,8.5+31*t,G0+8.85+1.2*t-3.2*t*(1-t)) for t in np.linspace(0,1,9)]; B.tube(p,.013,3)
    flamp(-39.6,1.2,0)
    ground_(-15,40,12,26,G0+.025,'grass',(1,1,1),n=4); ground_(-15,-6.95,12.0,13.6,G0+.045,'walk',(.95,.94,.92)); ground_(-15,40,17.2,18.8,G0+.045,'walk',(.95,.94,.92),n=3)
    # the back and the east end of the courthouse, seen over the lawn. The two openings are the jury room's own windows
    with B.at(13.52,11.74,0,180): 
        ZC_=9.0 if False else CH; wall((0,0),(20.5,0),G0,ZC_,lambda:B.tex('ashlar',LIME),(10,-9),[(13.52-12.02,13.52-10.58,.93,2.47),(13.52-9.42,13.52-7.98,.93,2.47)]); vc((.60,.55,.46),.8); mold([(0,ZC_-.6),(.06,ZC_-.55),(.10,ZC_-.3),(.34,ZC_-.20),(.44,ZC_-.05),(.44,ZC_+.02),(0,ZC_+.08)],0,20.5); mold([(.0,G0),(.10,G0),(.10,.22),(.03,.33),(0,.36)],0,20.5)
        for x in(2.2,4.8,8.6,12.2,15.8,18.6): fw(x,5.5,1.2,1.85,'dim%d'%(1+int(x)%3))
        for x in(8.6,12.2,18.6): fw(x,1.1,1.2,2.0,'dim%d'%(1+int(x)%3))
        with B.at(0,0,G0): back_door(15.8,.55,1.2,2.3,(.06,.07,.09)); vc(DSTONE,.9); [B.box(15.8,-.6-j*.32,0,2.0,.32,.55-j*.18,0,'-z') for j in range(3)]
    with B.at(13.52,-9.4,0,90):
        wall((0,0),(21.14,0),G0,CH,lambda:B.tex('ashlar',LIME),(10,-9)); vc((.60,.55,.46),.8); mold([(0,CH-.6),(.06,CH-.55),(.10,CH-.3),(.34,CH-.20),(.44,CH-.05),(.44,CH+.02),(0,CH+.08)],0,21.14); mold([(.0,G0),(.10,G0),(.10,.22),(.03,.33),(0,.36)],0,21.14)
        for x in(2.4,6.2,10.0,13.8,17.8): fw(x,5.5,1.2,1.85,'dim%d'%(1+int(x)%3)); fw(x,1.39,1.2,2.1,'dim%d'%(1+int(x*2)%3))
    # the stone inside the hall's two end windows
    for s in(-1,1):
        vc((.56,.53,.47),.85); X0,X1=s*13.592,s*13.2; r_=.938; mid=(s*13.1,-12.1,2.3); PP=[(-r_,1.402),(-r_,3.1)]+[(-r_*math.cos(a/10*math.pi),3.1+r_*math.sin(a/10*math.pi)) for a in range(1,10)]+[(r_,3.1),(r_,1.402)]
        for (y0,z0),(y1,z1) in zip(PP,PP[1:]): B.poly([(X0,-12.1+y0,z0),(X1,-12.1+y0,z0),(X1,-12.1+y1,z1),(X0,-12.1+y1,z1)],toward=mid)
    # ---- the streets round the square
    grey=(.96,.95,.93)
    ground_(-49,45,28,36,RD,'asphalt',(1,1,1),n=6); ground_(-49,45,26,28,G0,'walk',grey,n=8); ground_(-49,56.5,36,38.5,G0,'walk',grey,n=8); kerb(-49,45,27.9,28.05); kerb(-49,54,35.95,36.1)                      # behind the courthouse
    ground_(45,54,-88,36,RD,'asphalt',(1,1,1),n=10); ground_(40,45,-31.36,28,G0,'walk',grey,n=5); ground_(40,45,-79,-41.1,G0,'walk',grey,n=4); ground_(54,56.5,-31.36,36,G0,'walk',grey,n=6); ground_(54,56.5,-90.5,-41.1,G0,'walk',grey,n=4)
    ground_(40,45,-41.1,-31.36,RD,'asphalt',(1,1,1)); [stripe(40.9,43.7,y,y+.5,(.56,.54,.49)) for y in np.arange(-40.6,-32,1.1)]; [kerb(a,b,c,d) for a,b,c,d in((44.9,45.05,-31.5,28),(44.9,45.05,-79,-41),(53.95,54.1,-31.5,36),(53.95,54.1,-88,-41),(40,45,-31.5,-31.35),(40,45,-41.1,-40.95))]
    for y in np.arange(-86,34,5.4):
        if not -45<y<-28: stripe(49.45,49.57,y,y+2.3,(.62,.46,.12))
    ground_(54,112,-41,-31.5,RD,'asphalt',(1,1,1),n=5); ground_(56.5,112,-31.36,-26,G0,'walk',grey,n=5); ground_(56.5,112,-44.5,-41.1,G0,'walk',grey,n=5); kerb(54,112,-31.5,-31.35); kerb(54,112,-41.1,-40.95); [stripe(56,110,y-.05,y+.05,(.62,.46,.12)) for y in(-36.18,-36.32)]
    ground_(-80,54,-88,-79,RD,'asphalt',(1,1,1),n=9); ground_(-64,45,-79,-75,G0,'walk',grey,n=9); ground_(-80,64,-90.5,-88,G0,'walk',grey,n=9); kerb(-64,45,-79.1,-78.95); kerb(-80,54,-88.05,-87.9); [stripe(x,x+2.3,-83.56,-83.44,(.62,.46,.12)) for x in np.arange(-76,42,5.4)]
    # ---- their buildings: (width, height, colour, wall, windows, floors, shop colour)
    def row(L,frame,sides,seed,aw=()):
        z=0
        for i,(w,h,t,m,n,f,c) in enumerate(L):
            hl=L[i-1][1] if i else None; hr=L[i+1][1] if i<len(L)-1 else None; rr=random.Random(seed+i)
            with B.at(*frame):
                with B.at(z,0,0): fblock(w,h,t,m,n,f,seed+i,{(rr.randrange(f),rr.randrange(n)):rr.choice(['lit1','lit2','lit3'])} if rr.random()<.55 else {},c,11,(sides[0] if hl is None else hl-1 if h>hl else None),(sides[1] if hr is None else hr-1 if h>hr else None),2 if (i==0 and sides[0]==0) or (i==len(L)-1 and sides[1]==0) else 0,awn=aw[i%len(aw)] if aw and i%3==1 else None,b=0)
            z+=w
    BR,AS='brick','ashlar'; aw=((.20,.07,.05),(.08,.15,.11),(.30,.27,.20))
    row([(13,8.6,DRED,BR,5,1,GREEN),(12,11.2,GREYB,BR,4,2,NAVY),(14,8.2,TAN,BR,5,1,OX),(12,10.4,RED,BR,4,2,BLACK),(13,8.8,PALE,AS,5,1,GREEN),(12,11.0,BROWN,BR,4,2,NAVY),(13,8.4,CREAMB,BR,5,1,OX),(15.5,10.6,DRED,BR,5,2,GREEN)],(-47.5,38.5,G0,0),(None,0),110,aw)            # north of the courthouse
    row([(12,8.4,RED,BR,4,1,NAVY),(13,10.8,CREAMB,BR,5,2,GREEN),(10,8.2,GREYB,BR,4,1,OX),(9,10.6,DRED,BR,3,2,BLACK),(9.5,8.6,TAN,BR,3,1,GREEN)],(56.5,38.5,G0,-90),(None,0),130,aw)                                   # east, facing the courthouse
    row([(14,11.4,PALE,AS,5,2,NAVY),(13,8.4,BROWN,BR,5,1,GREEN),(14,10.6,RED,BR,5,2,OX),(14.5,8.2,CREAMB,BR,5,1,BLACK)],(56.5,-26,G0,0),(0,None),140,aw)                                                             # Court Street goes on, north side
    row([(14.5,8.6,GREYB,BR,5,1,OX),(14,11.0,DRED,BR,5,2,GREEN),(13,8.2,TAN,BR,5,1,NAVY),(14,10.4,BROWN,BR,5,2,BLACK)],(112,-44.5,G0,180),(None,0),150,aw)                                                         # and south side
    row([(14,8.4,BROWN,BR,5,1,NAVY),(13,10.8,RED,BR,5,2,GREEN),(16,8.6,PALE,AS,5,1,BLACK)],(56.5,-58.5,G0,-90),(0,0),160,aw)
    with B.at(112,-14,G0,-90): fblock(44,10.2,DRED,'brick',12,2,170,{(0,5):'lit1'},NAVY,12,0,0)
    row([(12,10.8,TAN,BR,4,2,GREEN),(13,8.4,DRED,BR,5,1,NAVY),(14,11.2,CREAMB,BR,5,2,OX),(12,8.2,GREYB,BR,4,1,BLACK),(13,10.4,RED,BR,5,2,GREEN),(14,8.6,PALE,AS,5,1,NAVY),(12,11.0,BROWN,BR,4,2,OX),(13,8.4,TAN,BR,5,1,GREEN),(14,10.6,DRED,BR,5,2,BLACK),(12,8.2,CREAMB,BR,4,1,OX),(15,10.8,GREYB,BR,5,2,NAVY)],(64,-90.5,G0,180),(0,0),180,aw)            # south side of the square
    with B.at(-80,-93,G0,90): fblock(16.5,9.2,RED,'brick',5,2,199,{},OX,11,0,0)
    # ---- the square
    ground_(-30.0,40,-60.2,-58.8,G0+.012,'walk',(.90,.89,.87),n=5); ground_(-64,-30,-60.2,-58.8,G0+.012,'walk',(.90,.89,.87),n=3); ground_(-64,-61.6,-75,-43.4,G0,'walk',grey,n=4)
    for x in(-34.5,-5): ground_(x-.9,x+.9,-75,-60.2,G0+.012,'walk',(.90,.89,.87),n=2); ground_(x-.9,x+.9,-58.8,-43.4,G0+.012,'walk',(.90,.89,.87),n=2)
    fence([(-64,-44.55),(-61.55,-44.55),(-61.55,-43.95),(40.2,-43.95),(40.2,-75.2)]); [more('grass',[(x-.42,-43.90,G0+.40),(x+.42,-43.90,G0+.40),(x+.42,-43.90,G0+.83),(x-.42,-43.90,G0+.83)],toward=(x,99,0)) for x in(-5,-34.5)]; [(vn((.05,.05,.05)),B.poly([(x-.42,-43.915,G0+.40),(x+.42,-43.915,G0+.40),(x+.42,-43.915,G0+.83),(x-.42,-43.915,G0+.83)],toward=(x,-99,0))) for x in(-5,-34.5)]
    with B.at(-5,-66.6,G0):                     # a bandstand
        n=8; R_=3.3; P_=[(R_*math.cos((i+.5)/n*math.tau),R_*math.sin((i+.5)/n*math.tau)) for i in range(n)]; wh=(.66,.64,.59); vc((.42,.39,.34),.85); [B.poly([(*P_[i],0),(*P_[(i+1)%n],0),(*P_[(i+1)%n],.75),(*P_[i],.75)],toward=(P_[i][0]*9+P_[(i+1)%n][0]*9,P_[i][1]*9+P_[(i+1)%n][1]*9,.3)) for i in range(n)]; vc((.36,.33,.28),.8); B.poly([(x,y,.75) for x,y in P_],toward=(0,0,99)); vc(wh,.55)
        for i,(x,y) in enumerate(P_): a,b=P_[i],P_[(i+1)%n]; vc(wh,.55); B.box(x*.95,y*.95,.75,.15,.15,2.75,0,'-z,+z'); (bar(a[0]*.95,a[1]*.95,b[0]*.95,b[1]*.95,1.55,.07,.07),bar(a[0]*.95,a[1]*.95,b[0]*.95,b[1]*.95,.95,.05,.05),[B.box(a[0]*.95+(b[0]-a[0])*.95*j/6,a[1]*.95+(b[1]-a[1])*.95*j/6,.95,.04,.04,.62,0,'-z,+z') for j in range(1,6)]) if i!=1 else None; bar(a[0]*.95,a[1]*.95,b[0]*.95,b[1]*.95,3.2,.30,.10)
        for r0,z0,r1,z1,c in((3.75,3.45,1.0,4.75,(.125,.215,.175)),(1.0,4.75,1.0,5.35,wh),(1.35,5.35,0,6.3,(.125,.215,.175))): vc(c,.75); [B.poly([p for p in((P_[i][0]/R_*r0,P_[i][1]/R_*r0,z0),(P_[(i+1)%n][0]/R_*r0,P_[(i+1)%n][1]/R_*r0,z0),(P_[(i+1)%n][0]/R_*r1,P_[(i+1)%n][1]/R_*r1,z1),(P_[i][0]/R_*r1,P_[i][1]/R_*r1,z1))[:3 if r1==0 else 4]],toward=(P_[i][0]*9+P_[(i+1)%n][0]*9,P_[i][1]*9+P_[(i+1)%n][1]*9,z1+9)) for i in range(n)]
        vc((.55,.53,.48),.7); B.poly([(x/R_*3.7,y/R_*3.7,3.44) for x,y in P_],toward=(0,0,-99)); vc((.42,.39,.34),.85); [B.box(0,R_*.92+.2+j*.32,0,1.9,.34,.56-j*.19,0,'-z') for j in range(3)]
    for x,y,rz in((-20,-57.7,0),(8,-57.7,0),(-44,-57.7,0),(24,-57.7,0)): prop('back','park-bench-iron',x,y,G0,rz,300)
    for x,y in((-34.5,-61.4),(12,-57.2),(-52,-57.2)): crook(x,y,90,'B',seg=8) if False else flamp(x,y,90)
    # ---- trees that stand far enough away to be pictures
    for x,y,h,k in((-46,-52,9.6,'tree1'),(-57,-54,10.4,'tree2'),(-40,-66,10,'tree2'),(-52,-68,9.4,'tree1'),(-58.5,-71,8,'spruce'),(-28,-70,10.2,'tree1'),(12,-68,9.8,'tree2'),(31,-68,10.4,'tree1'),(35.5,-56,9.0,'spruce'),(-17,-72,9.2,'tree2'),
        (-21.5,-6.5,8.6,'tree1'),(-22.5,5.5,9.4,'tree2'),(-19,16,8.2,'spruce'),(-26,20.5,9.6,'tree1'),(31,-9,9.4,'tree2'),(33.5,5,9.8,'tree1'),(27,-19.5,8.8,'tree1'),(36.5,-20,8.4,'spruce'),(29,20.6,9.0,'tree2'),(3,21.5,9.6,'tree2'),(14,22,9.2,'tree1'),(-8,22,9,'tree1'),
        (41.8,-10,8,'tree1'),(41.8,-24.5,8,'tree2'),(41.8,14,8,'tree2'),(41.8,-52,8,'tree1'),(41.8,-66,8,'tree2'),(-50,-76.4,8,'tree1'),(-22,-76.4,8,'tree2'),(6,-76.4,8,'tree1'),(26,-76.4,8,'tree2'),(66,-30.4,7.6,'tree1'),(82,-30.4,7.8,'tree2'),(74,-42.2,7.4,'tree2'),(94,-42.2,7.6,'tree1')): card(x,y,h*1.06,k)
    for x,y in((-46,-52),(-57,-54),(-21.5,-6.5),(-22.5,5.5),(31,-9),(27,-19.5)): vc((.085,.066,.048),1); B.lathe([(0,.045),(.75,.040),(1.0,.0)][::-1],x,y,G0,9)
    for x,y,f in((-20,27.2,90),(16,27.2,90),(44.2,-14,0),(44.2,12,0),(44.2,-62,0),(-30,-78.2,-90),(4,-78.2,-90),(70,-30.2,-90),(98,-42.3,90)): flamp(x,y,f)
    for n,x,y,rz,h in(('city-suv',46.2,-17,0,(.12,.13,.14)),('city-sedan',46.2,3,0,(.30,.06,.045)),('ashgrove-family-car',52.8,-55,180,(.07,.11,.17)),('city-sedan',-8,-80.2,90,(.34,.33,.30)),('city-suv',-38,-86.8,-90,(.08,.12,.09)),('ashgrove-family-car',74,-32.7,90,(.36,.33,.26)),('city-sedan',88,-39.8,-90,(.07,.09,.12)),('city-suv',-24,29.2,90,(.30,.29,.26))): prop('back',n,x,y,RD,rz,620,hue=h)
    # ---- the ends of the walk: the street is closed there, so it says so
    for x,rz in((26.4,90),(-96.2,90)): [trestle(x+rb.uniform(-.15,.15),y,rz+rb.uniform(-6,6)) for y in(-28.7,-33.6,-36.4,-39.1,-42.4)]; s=1 if x<0 else -1; more('closed',[(x+s*.05,-36.4-s*.62,RD+1.12),(x+s*.05,-36.4+s*.62,RD+1.12),(x+s*.05,-36.4+s*.62,RD+1.43),(x+s*.05,-36.4-s*.62,RD+1.43)],toward=(x+s*99,-36,0)); vn((.06,.055,.05)); B.poly([(x+s*.03,-37.02,RD+1.12),(x+s*.03,-35.78,RD+1.12),(x+s*.03,-35.78,RD+1.43),(x+s*.03,-37.02,RD+1.43)],toward=(x-s*99,-36,0)); [B.box(x,-36.4+q,RD+.9,.04,.04,.52,0,'-z') for q in(-.45,.45)]
    # ---- what rises over the roofs, the fields, the woods
    with B.at(-27,-121,G0):                     # a church
        ct_=(.62,.60,.55); B.tex('brick',TAN); B.box(0,-14,0,13,26,9,0,'-z,+z'); vc((.09,.085,.085),.85); [B.poly([(s*7,-27.4,8.8),(s*7,-.6,8.8),(0,-.6,15.5),(0,-27.4,15.5)],toward=(s*99,-14,99)) for s in(-1,1)]; B.tex('brick',TAN); B.poly([(-6.5,-1,9),(6.5,-1,9),(0,-1,15.3)],toward=(0,99,9)); B.box(0,1.2,0,4.8,4.8,17,0,'-z,+z'); vc(ct_,.7); B.box(0,1.2,17,5.3,5.3,.7,0,''); B.box(0,1.2,17.7,3.9,3.9,4.2,0,'-z'); vc((.06,.06,.065),.8); [B.poly([(p[0]-.8*abs(p[1]),1.2+p[1]*1.97-.8*abs(p[0]),18.3),(p[0]+.8*abs(p[1]),1.2+p[1]*1.97+.8*abs(p[0]),18.3),(p[0]+.8*abs(p[1]),1.2+p[1]*1.97+.8*abs(p[0]),21),(p[0]-.8*abs(p[1]),1.2+p[1]*1.97-.8*abs(p[0]),21)],toward=(p[0]*99,p[1]*99,19)) for p in((0,1),(0,-1))]; vc((.60,.58,.53),.7); B.box(0,1.2,21.9,4.4,4.4,.4,0,''); vc((.10,.17,.14),.75); B.lathe([(2.5,22.3),(1.5,25.4),(0,36)],0,1.2,0,8,smooth=False); vc((.5,.42,.2),.4,1); B.box(0,1.2,35.8,.12,.12,1.9,0); B.box(0,1.2,36.8,.9,.12,.12,0)
    with B.at(101,52,-1.2):                      # the water tower
        vn((.30,.33,.34)); [B.cyl((4.6*math.cos(a),4.6*math.sin(a),0),(3.5*math.cos(a),3.5*math.sin(a),24),.28,.24,5,caps=False) for a in[i/6*math.tau for i in range(6)]]; B.cyl((0,0,0),(0,0,25),.7,seg=7,caps=False); [B.cyl((4.6*math.cos(a)*.98,4.6*math.sin(a)*.98,z),(4.6*math.cos(b)*.98,4.6*math.sin(b)*.98,z),.09,seg=4,caps=False) for z in(8,16) for a,b in[(i/6*math.tau,(i+1)/6*math.tau) for i in range(6)]]; vc((.46,.50,.51),.55); B.lathe([(0,22.6),(2.6,23.4),(4.6,25.6),(4.9,27),(4.9,31),(4.4,32.4),(2.4,34.2),(0,34.9)],0,0,0,18)
        N_=8; a0=math.radians(180+42); [ (B.tex('more',(1,1,1)),B.poly([(4.95*math.cos(a),4.95*math.sin(a),z) for a,z in((t0,27.2),(t1,27.2),(t1,30.8),(t0,30.8))],uv=[muv('harlan',f0,0),muv('harlan',f1,0),muv('harlan',f1,1),muv('harlan',f0,1)],toward=(99*math.cos(t0),99*math.sin(t0),29))) for t0,t1,f0,f1 in[(a0+(i/N_-.5)*1.9,a0+((i+1)/N_-.5)*1.9,i/N_,(i+1)/N_) for i in range(N_)]]
    co=(.33,.315,.275); CT=(.74,.70,.61); dk=(.10,.095,.09)      # the grain elevator: four silos, the long house on top, the tall house. Real openings, so no dark smudges round the glass
    with B.at(-152,-70,-1.2):
        vc(co,.9); [B.cyl((0,y,0),(0,y,27),4,seg=16) for y in(-12,-4,4,12)]; vc(tuple(v*.78 for v in co),.9); [B.cyl((0,y,z),(0,y,z+.35),4.07,seg=16,caps=False) for y in(-12,-4,4,12) for z in(17.6,22.2,26.6)]
        B.tex('ashlar',CT); B.box(0,0,27,5,26,4.2,0,'-z,+z,+x'); B.box(6,16,0,9,8,34,0,'-z,+z,+x,+y'); vc(dk,.9); B.box(0,0,31.2,5.8,26.8,.35,0,'-z'); B.box(6,16,34.5,9.9,8.9,.35,0,'-z'); vc(tuple(v*1.1 for v in co),.85); B.box(6,16,34,9.5,8.5,.5,0,'+z')
        [B.box(6,16,z,9.24,8.24,.34,0,'') for z in(13.2,19.6,26.0,32.3)]; vc(dk,.8); B.box(6,16,34.85,2.6,2.6,2.1,0,'-z'); vc((.36,.10,.07),.5); B.cyl((8.6,14,34.85),(8.6,14,40.5),.05,seg=5,caps=False)
        vc((.20,.20,.195),.6); [B.box(10.62,19.55,z,.10,.5,.05,0,'') for z in[12+.9*i for i in range(25)]]; [B.box(10.66,19.3+q*.5,12,.05,.05,22.4,0,'-z') for q in(0,1)]      # a ladder up the side
    with B.at(-141.5,-58,-1.2,90): sash_wall(8,34,CT,'ashlar',[(x-.5,z,1.0,1.75) for z in(9.6,15.6,22,28.4) for x in(1.5,3.85,6.2)],{10:'lit1'},seed=31)
    with B.at(-141.5,-50,-1.2,180): sash_wall(9,34,CT,'ashlar',[(x-.5,z,1.0,1.75) for z in(15.6,22,28.4) for x in(2.4,6.6)],{},seed=32)
    with B.at(-149.5,-83,-1.2,90): sash_wall(26,31.2,CT,'ashlar',[(x-.5,28.5,1.0,1.5) for x in(1.5,3.3,22.7,24.5)],{},seed=33,z=27); more('grain',quad(4.6,21.4,27.6,30.75,-.03),toward=(13,-9,29))
    with B.at(-92,-26,G0,0):                     # the long blank side of Harlow's: an old hotel sign, a back door, a window
        more('ghost2',quad(5.3,13.0,1.35,3.6,-.014),'ghost',toward=(8,-9,2)); back_door(1.3,0,1.0,2.15,(.07,.10,.08)); fw(3.3,1.25,.95,1.5,'dim2'); vc((.36,.33,.28),.85); B.box(6.9,-.04,0,13.2,.08,.30,0,'+y,-z')
    with B.at(-20,112,-1.2): B.tex('brick',DRED); B.cyl((0,0,0),(0,0,31),1.7,1.15,10); B.box(22,8,0,52,22,13,0,'-z'); vc((.10,.095,.09),.9); B.poly([(-4,-3,13.02),(48,-3,13.02),(48,19,13.02),(-4,19,13.02)],toward=(0,0,99))      # the old mill
    cx,cy=-15,-15; rg=[(0,-1.36),(70,-1.36),(125,-1.4),(165,-.8),(205,1.5),(250,7.5)]; n=40; r=random.Random(9); H=[[z+(r.uniform(-.8,1.6)*(i-2)*.55 if i>2 else 0) for j in range(n)] for i,(_,z) in enumerate(rg)]
    for i in range(1,len(rg)):
        for j in range(n):
            a,b=j/n*math.tau,(j+1)/n*math.tau; P0=lambda i_,j_,t:(cx+rg[i_][0]*math.cos(t),cy+rg[i_][0]*math.sin(t),H[i_][j_%n]); c=r.choice([(.10,.105,.05),(.135,.115,.065),(.085,.10,.045),(.15,.125,.075)]) if i>2 else (.095,.098,.055); B.set(c,.95,0,'land'); q=[P0(i,j,a),P0(i,j+1,b)]+([P0(i-1,j+1,b),P0(i-1,j,a)] if i>1 else [(cx,cy,-1.36)]); B.poly(q,toward=(cx,cy,999))
    for R0,h,m,z,k in((132,11,26,-1.6,1.0),(172,13,30,-1.0,.94),(238,17,34,4.5,.86)):    # three lines of winter woods, each farther and paler
        for i in range(m):
            if r.random()<.10 and R0<200: continue
            a,b=(i+.0)/m*math.tau,(i+1.02)/m*math.tau; j=r.uniform(-5,5); more('wood',[(cx+(R0+j)*math.cos(t),cy+(R0+j)*math.sin(t),v) for t,v in((b,z),(a,z),(a,z+h),(b,z+h))],'flora',(k,k,k),toward=(cx,cy,5),flip=i%2==1)
def tally(k):      # where the triangles go
    return sum(len(f)-2 if not isinstance(f,tuple) or len(f)<9 else 0 for f in k.f)
