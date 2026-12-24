from f_mats import *
S=.36; T3=TMP+'/paper_%s.png'
def srgb(h): return tuple(((int(h[i:i+2],16)/255+.055)/1.055)**2.4 for i in(0,2,4))
def paper(name,col,kind,foil):
    s=M_(name); uv=s.n('TexCoord').outputs['UV']; c=s.mix(1,col,s.ramp(s.noise(16,4),.3,.7,.9,1.08),'MULTIPLY')
    if kind=='plain': return s.put(c,s.ramp(s.noise(30,3),.3,.7,.30,.42),0)
    f={'stars':'8e1b1f_stars','dots':'1f5a3a_dots','stripes':'c79a3a_stripes'}[kind]; t=s.n('TexImage',{0:s.n('Mapping',{0:uv,'Scale':(6.2,)*3}).outputs[0]}); t.image=bpy.data.images.load(T3%f,check_existing=True); m=s.ramp(s.n('RGBToBW',{0:t.outputs[0]}).outputs[0],.95,.55); gold=foil=='gold'; fc={'gold':(.86,.60,.22),'cream':(.82,.74,.58),'red':(.50,.03,.035),'white':(.86,.86,.84),'brown':(.20,.07,.02)}[foil]
    return s.put(s.mix(m,c,fc),s.math('SUBTRACT',.42,s.math('MULTIPLY',m,.18 if gold else 0)),s.math('MULTIPLY',m,.9) if gold else 0)
P={1:('8e1b1f','stars','gold','d9b24c',(1,1,.81,.16)),2:('1d2f5e','plain','','d5dbe0',(.6,.6,1.16,.23)),3:('e9dfc8','stripes','red','b3262b',(1.15,.85,.39,.08)),4:('1f5a3a','dots','cream','d9b24c',(.76,0,.56,.14)),5:('5a2a52','plain','','f1e8d2',(.75,.75,.63,.12)),6:('a9825a','stars','brown','b3262b',(.85,.67,.71,.14)),7:('1f6b6b','dots','white','d9b24c',(.53,.53,.96,.19)),8:('c79a3a','stripes','cream','2c7a4b',(1,.75,.35,.07)),9:('cfd6dc','plain','','b3262b',(.68,0,.51,.13)),10:('1d2f5e','stars','gold','d9b24c',(.77,.77,.67,.13)),11:('8e1b1f','dots','cream','f1e8d2',(.65,.65,.53,.10)),12:('1f5a3a','stripes','white','d5dbe0',(.55,.55,1.01,.2))}
def gift(i,at=(0,0,0),yaw=0,tie=True,sub=2):
    col,kind,foil,rib,(w,d,h,lid)=P[i]; w,d,h,lid=w*S,d*S,h*S,lid*S; pm=paper('pp%d'%i,srgb(col),kind,foil); rn='rb_'+rib
    if rn not in bpy.data.materials: s=M_(rn); gold=rib=='d9b24c'; q=s.noise(420,2,s.pos((1,1,1))); s.put(s.mix(1,srgb(rib),s.ramp(q,.3,.7,.86,1.1),'MULTIPLY'),.30,.35 if gold else 0)
    o=[]
    if d:
        o.append(O(pm,lambda k:k.box(0,0,0,w-.018,d-.018,h-lid*.5),.003,2)); o.append(O(pm,lambda k:k.box(0,0,h-lid,w,d,lid),.003,2)); b=min(w,d)*.105+.006; e=.0022
        def bands(k): k.box(0,0,0,w-.018+e*2,b,h-lid); k.box(0,0,0,b,d-.018+e*2,h-lid); k.box(0,0,h-lid-.001,w+e*2,b,lid+.001+e); k.box(0,0,h-lid-.001,b,d+e*2,lid+.001+e+.0005)
        o.append(O(rn,bands,0))
    else:
        r=w/2; b=r*.24; o.append(O(pm,lambda k:k.lathe([(0,0),(r-.009,0),(r-.006,.003),(r-.006,h-lid*.5)],seg=36),0)); o.append(O(pm,lambda k:k.lathe([(r-.007,h-lid),(r,h-lid),(r,h-.004),(r-.004,h),(0,h)],seg=36),0)); o.append(O(rn,lambda k:(k.lathe([(r-.006,h*.30),(r-.0035,h*.30),(r-.0035,h*.30+b),(r-.006,h*.30+b)],seg=36),k.box(0,0,h-.001,w*.985,b*.8,.0025),k.box(0,0,h-.001,b*.8,w*.985,.003)),0))
    if tie: o+=bow(rn,(0,0,h+.002),min(w,d or w)*.34+.012,38,None,True,th=.0010,sub=sub)
    return move(o,T_(*at)@Rz(yaw))
def pile(id):
    o=[]; H=lambda i:P[i][4][2]*S+.0035
    for i,x,y,yaw,z,t in ((1,0,.13,12,0,0),(3,.42,.10,-9,0,0),(8,-.42,.08,8,0,0),(2,.17,.43,22,0,1),(12,-.20,.42,-14,0,1),(10,.03,-.20,38,0,1),(4,-.30,-.24,0,0,1),(5,.35,-.22,24,0,1),(7,.47,.40,-20,0,1),(6,.005,.135,-16,H(1),1),(11,.44,.11,20,H(3),1),(9,-.42,.09,0,H(8),1)): o+=gift(i,(x,y,z),yaw,bool(t),2)
    finish(id,o,size=2048,shelf=640,q=66,tris_max=11000,view=(-.7,-1.5,.75),ao_dist=.10,ao=.55)
one=lambda i,v=(-.9,-1.5,.95):lambda id:finish(id,gift(i,sub=3),size=1024,shelf=384,tris_max=2600,view=v,ao_dist=.06,ao=.5)
run({'tree-wrapped-presents':pile,'tree-present-hatbox':one(4),'tree-present-tall-teal':one(7),'tree-present-brown-paper':one(6)})
