import sys,os,re; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from s_lib import *; import random
# ---- the paper neighbourhoods: ten house styles as display models, the nine measured plans as open models, the Seed Home
S=1.0
def srgb(h): h=h.lstrip('#'); return tuple((lambda c:c/12.92 if c<=.04045 else ((c+.055)/1.055)**2.4)(int(h[i:i+2],16)/255) for i in (0,2,4))
def axisv(n,i): x=n.t.nodes.new('ShaderNodeSeparateXYZ'); n.t.links.new(n.pos((S,S,S)),x.inputs[0]); return x.outputs[i]
def siding(name,col,per=.21):
    """boards one above the other, a thin shadow under each"""
    n=N(M_(name)); z=axisv(n,2); f=n.math('FRACT',n.math('DIVIDE',z,per)); r=n.math('FLOOR',n.math('DIVIDE',z,per)); w=n.t.nodes.new('ShaderNodeTexWhiteNoise'); w.noise_dimensions='1D'; n.put(w.inputs['W'],r); c=n.mix(col,n.ramp(f,(0,.50),(.10,.90),(.16,1.0),(.94,1.08),(1,.6)),1,'MULTIPLY'); c=n.mix(c,n.ramp(w.outputs[0],(0,.93),(1,1.05)),1,'MULTIPLY'); c=n.mix(c,n.ramp(n.noise(n.pos((S,S,S*.35)),1.3,5,.6),(.3,.86),(.7,1.05)),1,'MULTIPLY'); n.bs('Base Color',c); n.bs('Roughness',.62); return n.m
def boards(name,col,per=.30):
    n=N(M_(name)); x=n.math('ADD',axisv(n,0),axisv(n,1)); f=n.math('FRACT',n.math('ADD',n.math('DIVIDE',x,per),50)); c=n.mix(col,n.ramp(f,(0,.55),(.05,.6),(.08,1),(.92,1.04),(1,.6)),1,'MULTIPLY'); c=n.mix(c,n.ramp(n.noise(n.pos((S,S,S*.3)),1.2,5,.6),(.3,.84),(.7,1.06)),1,'MULTIPLY'); n.bs('Base Color',c); n.bs('Roughness',.65); return n.m
def brickw(name,col,mort=(.50,.47,.42),k=1):
    n=N(M_(name)); c=n.t.nodes.new('ShaderNodeCombineXYZ'); n.put(c.inputs[0],n.math('ADD',axisv(n,0),axisv(n,1))); n.put(c.inputs[1],axisv(n,2)); b=n.t.nodes.new('ShaderNodeTexBrick'); n.t.links.new(c.outputs[0],b.inputs[0]); b.inputs['Scale'].default_value=1; b.inputs['Brick Width'].default_value=.30*k; b.inputs['Row Height'].default_value=.10*k; b.inputs['Mortar Size'].default_value=.010*k; b.inputs['Color1'].default_value=(*[v*.80 for v in col],1); b.inputs['Color2'].default_value=(*[min(1,v*1.18) for v in col],1); b.inputs['Mortar'].default_value=(*mort,1); q=n.mix(b.outputs[0],n.ramp(n.noise(n.pos((S,S,S)),1.1,5,.6),(.3,.82),(.7,1.08)),1,'MULTIPLY'); n.bs('Base Color',q); n.bs('Roughness',.85); return n.m
def shingle(name,col,row=.20,w=.32):
    n=N(M_(name)); c=n.t.nodes.new('ShaderNodeCombineXYZ'); g=n.t.nodes.new('ShaderNodeNewGeometry'); sp=n.t.nodes.new('ShaderNodeSeparateXYZ'); n.t.links.new(g.outputs['True Normal'],sp.inputs[0]); fx=n.math('GREATER_THAN',n.math('ABSOLUTE',sp.outputs[0]),n.math('ABSOLUTE',sp.outputs[1])); x,y=axisv(n,0),axisv(n,1); along=n.math('ADD',n.math('MULTIPLY',y,fx),n.math('MULTIPLY',x,n.math('SUBTRACT',1,fx))); n.put(c.inputs[0],along); n.put(c.inputs[1],n.math('MULTIPLY',axisv(n,2),1.6)); b=n.t.nodes.new('ShaderNodeTexBrick'); n.t.links.new(c.outputs[0],b.inputs[0]); b.inputs['Scale'].default_value=1; b.inputs['Brick Width'].default_value=w; b.inputs['Row Height'].default_value=row; b.inputs['Mortar Size'].default_value=.012; b.inputs['Color1'].default_value=(*[v*.78 for v in col],1); b.inputs['Color2'].default_value=(*[v*1.25 for v in col],1); b.inputs['Mortar'].default_value=(*[v*.35 for v in col],1); f=n.math('FRACT',n.math('DIVIDE',n.math('MULTIPLY',axisv(n,2),1.6),row)); q=n.mix(b.outputs[0],n.ramp(f,(0,1.12),(.85,.92),(1,.55)),1,'MULTIPLY'); q=n.mix(q,n.ramp(n.noise(n.pos((S,S,S)),60,2),(.3,.8),(.7,1.15)),1,'MULTIPLY'); n.bs('Base Color',q); n.bs('Roughness',.92); return n.m
def mats(wall,trim,roof,door,kind='siding'):
    {'siding':siding,'boards':boards,'brick':brickw,'concrete':lambda a,c:stone(a,c,.85,.18)}[kind]('wall',wall); plain('trim',trim,.5,0,.06); shingle('roof',roof); plain('door',door,.4,0,.2); stone('conc',(.42,.41,.38),.9,.2); brickw('brk',(.30,.105,.065)); metal('mtl',(.20,.20,.20),.45,.3); wood('deck',(.24,.14,.075),.5,'x',.7,.4); n=N(M_('glass')); f=n.noise(n.pos((S*.6,S*.6,S*.6)),1.4,2); n.bs('Base Color',n.ramp(f,(.3,(.035,.055,.07)),(.7,(.13,.20,.25)))); n.bs('Roughness',.05); light('lamp',(1,.75,.42),1.0); plain('leafy',(.10,.20,.06),.95,0,.5,60); plain('mull',(.055,.055,.06),.4)
# ---- parts; the front faces -Y, z=0 is the ground
def win(k,x,y,z,w,h,face='-y',mull=(1,1),lit=False,shut=False,sill=True):
    """a real window: frame, sill, dark glass, bars. z = middle"""
    rz={'-y':0,'+y':180,'-x':-90,'+x':90}[face]
    with k.at(x,y,z,rz=rz):
        k.tex('trim'); t=.10; [k.box(s*(w/2+t/2),-.03,-h/2-t,t,.10,h+2*t) for s in (-1,1)]; k.box(0,-.03,h/2,w,.10,t); k.box(0,-.05,h/2+t,w+.30,.16,.05); k.box(0,-.03,-h/2-t,w,.10,t); (k.box(0,-.07,-h/2-t-.02,w+.34,.22,.06) if sill else None)
        k.tex('glass'); k.poly([(-w/2,-.012,-h/2),(w/2,-.012,-h/2),(w/2,-.012,h/2),(-w/2,-.012,h/2)],toward=(0,-9,0)); k.tex('trim'); [k.box(-w/2+w*i/(mull[0]+1),-.025,-h/2,.045,.03,h) for i in range(1,mull[0]+1)]; [k.box(0,-.027,-h/2+h*i/(mull[1]+1)-.022,w,.03,.045) for i in range(1,mull[1]+1)]
        if shut: k.tex('door'); [k.box(s*(w/2+t+.21),-.02,-h/2-.02,.36,.05,h+.06) for s in (-1,1)]
def door(k,x,y,z,w=1.0,h=2.1,glass=True,lamp=True,side=1):
    k.tex('trim'); [k.box(x+s*(w/2+.07),y-.03,z,.14,.12,h+.14) for s in (-1,1)]; k.box(x,y-.04,z+h,w+.36,.16,.16); k.tex('door'); k.box(x,y-.02,z,w,.06,h)
    for i,(a,b) in enumerate(((.12,.42),(.50,.92))):
        for s in (-1,1):
            k.tex('glass' if glass and i else 'door'); k.box(x+s*w*.22,y-.06,z+h*a,w*.32,.02,h*(b-a))
    k.tex('lamp'); k.box(x+side*w*.40,y-.08,z+h*.46,.06,.05,.06); (k.box(x+side*(w/2+.42),y-.10,z+h*.80,.14,.16,.24) if lamp else None)
def gable(k,w,d,z,rise,over=.45,th=.17,ridge='x',at=(0,0),wall=True,wm='wall'):
    a,b=(d,w) if ridge=='x' else (w,d); sl=rise/(a/2); e=a/2+over
    with k.at(at[0],at[1],z,rz=90 if ridge=='x' else 0):
        L=b/2+over*.75; k.tex('roof')
        for s in (-1,1): k.prism([(0,rise),(s*e,-sl*over),(s*e,-sl*over+th),(0,rise+th)],-L,L)
        k.tex('trim'); [k.beam((0,y,rise+th*.42),(s*(e+.01),y,-sl*over+th*.42),.05,th+.12,(0,0,1)) for s in (-1,1) for y in (-L-.02,L+.02)]; [k.box(s*(e+.02),0,-sl*over-.05,.05,2*L,.20) for s in (-1,1)]; k.tex('roof'); k.box(0,0,rise+th-.05,.34,2*L,.10)
        if wall: k.tex(wm); k.prism([(-a/2,0),(a/2,0),(0,rise-.01)],-b/2,b/2)
def hip(k,w,d,z,rise,over=.5,at=(0,0),th=.2):
    X,Y=w/2+over,d/2+over; r=max(0,(w-d)/2) if w>=d else 0; q=max(0,(d-w)/2) if d>w else 0
    with k.at(at[0],at[1],z):
        k.tex('trim'); k.box(0,0,-.08,2*X,2*Y,th); k.tex('roof'); z0=th-.08; R=[(-r,-q,rise),(r,q,rise)] if r or q else [(0,0,rise)]*2; A=[(-X-.05,-Y-.05,z0),(X+.05,-Y-.05,z0),(X+.05,Y+.05,z0),(-X-.05,Y+.05,z0)]
        if r or w==d: F=[[A[0],A[1],R[1],R[0]],[A[2],A[3],R[0],R[1]],[A[1],A[2],R[1]],[A[3],A[0],R[0]]]
        else: F=[[A[0],A[1],R[0]],[A[2],A[3],R[1]],[A[1],A[2],R[1],R[0]],[A[3],A[0],R[0],R[1]]]
        for f in F:
            f=[p for i,p in enumerate(f) if p not in f[:i]]; k.poly(f,away=(0,0,-20))
        k.box(0,0,z0-.06,2*X+.1,2*Y+.1,.06); (k.beam((-r,0,rise+.03),(r,0,rise+.03),.22,.08) if r else k.beam((0,-q,rise+.03),(0,q,rise+.03),.22,.08) if q else None); [k.beam((a[0],a[1],a[2]+.03),(b[0],b[1],b[2]+.03),.18,.07) for a,b in zip(A,(R[0],R[1] if r else R[0],R[1],R[0] if r else R[1]))]
def flat(k,w,d,z,over=.35,at=(0,0),h=.28,m='conc'): k.tex(m); k.box(at[0],at[1],z,w+2*over,d+2*over,h,b=.03); k.tex('mtl'); k.box(at[0],at[1],z+h,w+2*over+.06,d+2*over+.06,.05); k.tex('roof'); k.box(at[0],at[1],z+h+.05,w+2*over-.2,d+2*over-.2,.02)
def walls(k,w,d,h,at=(0,0),z=.3,cor=True,m='wall'):
    k.tex('conc'); k.box(at[0],at[1],0,w+.12,d+.12,z); k.tex(m); k.box(at[0],at[1],z,w,d,h)
    if cor: k.tex('trim'); [k.box(at[0]+sx*(w/2-.05),at[1]+sy*(d/2-.05),z,.16,.16,h) for sx in (-1,1) for sy in (-1,1)]; k.box(at[0],at[1],z+h-.22,w+.05,d+.05,.22); k.box(at[0],at[1],z,w+.05,d+.05,.12)
def chim(k,x,y,z0,z1,s=.75): k.tex('brk'); k.box(x,y,z0,s,s*.8,z1-z0); k.tex('conc'); k.box(x,y,z1,s+.16,s*.8+.16,.12); k.set((.30,.13,.08),.8); k.cyl((x,y,z1+.12),(x,y,z1+.45),.15,.13,seg=12)
def steps(k,x,y,w,n=2,h=.3): k.tex('conc'); [k.box(x,y-.32*(i+.5),0,w,.32,h*(1-i/n)) for i in range(n)]
def bush(k,x,y,r=.5,seed=0,h=1):
    k.tex('leafy'); q=random.Random(seed); m=10
    P=lambda i,j:(lambda a,e,rr:(x+math.cos(a)*math.cos(e)*rr,y+math.sin(a)*math.cos(e)*rr,max(0,rr*h*(.55+math.sin(e)*.75))))(i%m/m*math.tau,(j/4*1.5-.45),r*(1+.35*nz(x+i%m*1.7,y+j*1.9,seed)))
    [k.poly([P(i,j),P(i+1,j),P(i+1,j+1),P(i,j+1)] if j<3 else [P(i,j),P(i+1,j),(x,y,r*h*1.33)],away=(x,y,r*.3)) for i in range(m) for j in range(4)]
def garden(k,w,d,seed=1,path=0,pw=1.2,L=3.0):
    """a path to the door and bushes along the front, so the model looks lived in"""
    k.tex('conc'); [k.box(path,-d/2-1.2-i*.72,0,pw,.62,.05) for i in range(int(L/.72))]; r=random.Random(seed)
    for i in range(12):
        x=-w/2+.5+i*(w-1)/11
        if abs(x-path)>1.2: bush(k,x,-d/2-.65-r.random()*.15,r.uniform(.32,.5),seed*20+i)
    [bush(k,sx*(w/2+.6),y,r.uniform(.4,.6),seed*50+int(y*7)) for sx in (-1,1) for y in (-d*.2,d*.25)]
def side(k,w,d,h,z=.3,rows=1,xs=(-.25,.25),ws=1.0,wh=1.2,back=True,step=2.6,zz=1.5,**kw):
    for j in range(rows):
        for q in xs: [win(k,sx*w/2,q*d,z+zz+j*step,ws,wh,'-x' if sx<0 else '+x',**kw) for sx in (-1,1)]
        if back: [win(k,q*w,d/2,z+zz+j*step,ws,wh,'+y',**kw) for q in (-.33,0,.33)]
CR=(.68,.62,.52); WH=(.86,.83,.77); RF=(.042,.036,.030); RR=(.145,.030,.021); DR=(.07,.030,.014); BL=(.023,.051,.117); GR=(.10,.195,.10); GY=(.195,.195,.187); SB=(.145,.255,.39); BR=(.258,.069,.045)
def ranch(k): w,d,h=14,8,2.8; walls(k,w,d,h); gable(k,w,d,.3+h,1.5,.6); [win(k,x,-d/2,1.8,1.7 if abs(x)>3 else 1.2,1.15,mull=(1,0)) for x in (-5.2,-2.5,2.5,5.2)]; door(k,0,-d/2,.3); side(k,w,d,h); chim(k,-4,.8,3,5.7,.9); steps(k,0,-d/2,1.8); garden(k,w,d,1)
def cape(k):
    w,d,h=10,8,2.7; walls(k,w,d,h); gable(k,w,d,.3+h,3.3,.4); [win(k,x,-d/2,1.85,1.1,1.25,shut=True) for x in (-3.1,3.1)]; door(k,0,-d/2,.3); side(k,w,d,h); chim(k,0,.5,5,7.4,1.0)
    for x in (-2.5,2.5): k.tex('wall'); k.box(x,-1.75,3.4,1.7,2.4,1.65); gable(k,1.7,2.4,5.05,.75,.18,.10,'y',(x,-1.75)); win(k,x,-2.95,4.35,.9,1.0,sill=False)
    [win(k,sx*w/2,0,4.4,.9,1.1,'-x' if sx<0 else '+x') for sx in (-1,1)]; steps(k,0,-d/2,1.7); garden(k,w,d,2)
def colonial(k):
    w,d,h=11,9,5.6; walls(k,w,d,h); hip(k,w,d,.3+h,2.4,.55); [win(k,x,-d/2,1.85+j*2.7,1.1,1.5,mull=(1,2),shut=True) for x in (-4.1,-2.15,2.15,4.1) for j in (0,1)]; win(k,0,-d/2,4.55,1.1,1.5,mull=(1,2)); door(k,0,-d/2,.3,1.15,2.2); side(k,w,d,h,rows=2,step=2.7,zz=1.55,mull=(1,2)); [chim(k,s*4.4,.6,6.5,9.2,.85) for s in (-1,1)]
    k.tex('conc'); k.box(0,-d/2-.9,0,3.0,1.8,.28); steps(k,0,-d/2-1.8,2.6); k.tex('trim'); [k.lathe([(.17,0),(.17,.08),(.13,.12),(.115,2.30),(.17,2.36),(.17,2.45)],x,-d/2-1.55,.28,14) for x in (-1.2,-.75,.75,1.2)]; k.box(0,-d/2-.85,2.73,3.1,1.8,.28); gable(k,3.1,1.8,3.0,.75,.12,.10,'y',(0,-d/2-.85),wm='trim'); garden(k,w,d+1.6,3)
def victorian(k):
    w,d,h=9,9,4.9; walls(k,w,d,h); gable(k,w,d,.3+h,3.4,.45,ridge='x'); gable(k,3.6,5.2,.3+h,3.0,.4,.16,'y',(-2.3,-2.2)); k.tex('wall'); k.box(-2.3,-d/2-.4,.3,3.6,.9,h); k.tex('trim'); [k.box(-2.3+s*1.8,-d/2-.83,.3,.16,.10,h) for s in (-1,1)]; [k.box(-2.3,-d/2-.84,z,3.7,.10,.16) for z in (.3,2.75,5.0)]
    [win(k,-2.3+x,-d/2-.85,1.9+j*2.5,.85,1.5) for x in (-.75,.75) for j in (0,1)]; win(k,-2.3,-d/2-.85,6.3,.7,1.0); door(k,1.3,-d/2,.3,1.05,2.15); win(k,3.3,-d/2,1.85,1.0,1.5); [win(k,x,-d/2,4.35,.95,1.45) for x in (1.3,3.3)]; side(k,w,d,h,rows=2,step=2.5)
    # round tower on the right, with a pointed hat
    X,Y=w/2-.2,-d/2+.3; k.tex('conc'); k.cyl((X,Y,0),(X,Y,.3),1.72,seg=8); k.tex('wall'); k.cyl((X,Y,.3),(X,Y,6.4),1.62,seg=8,smooth=False); k.tex('trim'); [k.cyl((X,Y,z),(X,Y,z+.18),1.70,seg=8,smooth=False) for z in (.3,2.8,6.25)]; k.tex('roof'); k.lathe([(2.0,6.40),(1.05,7.6),(0,9.9)],X,Y,0,8); k.cyl((X,Y,6.34),(X,Y,6.42),2.0,seg=8,smooth=False); k.tex('mtl'); k.cyl((X,Y,9.8),(X,Y,10.6),.04,.02,seg=6); k.lathe([(0,-.12),(.12,0),(0,.12)],X,Y,10.1,10)
    for a in (-112.5+0,-67.5,-22.5):
        r=math.radians(a); ap=1.62*math.cos(math.pi/8)
        for z in (1.9,4.4):
            with k.at(X+math.cos(r)*ap,Y+math.sin(r)*ap,z,rz=a+90): win(k,0,0,0,.62,1.35)
    # porch
    k.tex('deck'); k.box(1.35,-d/2-1.0,.0,3.4,2.0,.30); k.tex('trim'); [k.lathe([(.10,0),(.10,.5),(.055,.6),(.07,1.3),(.05,2.0),(.10,2.1),(.10,2.25)],x,-d/2-1.85,.30,10) for x in (-.2,1.35-.7,1.35+.7,2.9)]; k.box(1.35,-d/2-1.0,2.55,3.5,2.1,.20); k.tex('roof'); k.prism([(-1.15,0),(1.0,0),(1.0,.55)],-1.85,1.85) if False else None
    with k.at(1.35,-d/2-1.0,2.75,rz=90): k.tex('roof'); k.prism([(-1.25,.0),(1.0,.0),(1.0,.62),(-1.25,.10)],-1.9,1.9)
    k.tex('trim'); [k.box(x,-d/2-1.85,.95,.9,.05,.06) for x in (.22,2.48)]; [k.box(x+i*.14,-d/2-1.85,.30,.03,.03,.66) for x in (-.13,2.12) for i in range(6)]; steps(k,1.35,-d/2-2.0,1.4); chim(k,-3.2,1.6,6.2,9.3,.8); garden(k,w,d+3.2,4,1.35)
def modern(k):
    w,d,h=12,9,3.2; walls(k,w,d,h,cor=False); flat(k,w,d,.3+h,.5); k.tex('mull')
    for x0,ww,n in ((-3.3,4.7,4),(3.55,3.6,3)):
        k.tex('mull'); k.box(x0,-d/2-.03,.42,ww+.2,.12,2.75); k.tex('glass'); [k.box(x0-ww/2+ww*(i+.5)/n,-d/2-.065,.52,ww/n-.09,.08,2.55) for i in range(n)]
    k.tex('mtl'); [k.box(0,-d/2-.10,z,w+.1,.10,.07) for z in (1.35,2.55) if False]; door(k,.55,-d/2,.3,1.25,2.35); side(k,w,d,h,ws=2.2,wh=.7,zz=2.2,mull=(2,0),sill=False); k.tex('deck'); k.box(-3.3,-d/2-1.5,0,5.6,3.0,.24); k.tex('wall'); k.box(5.7,-d/2-1.2,0,.25,2.4,2.2); k.tex('conc'); k.box(2.2,-d/2-1.1,2.75,3.6,2.2,.16); k.tex('mtl'); k.cyl((3.75,-d/2-2.0,0),(3.75,-d/2-2.0,2.75),.06,seg=8); k.tex('conc'); k.box(2.6,1.6,.3+h+.33,2.6,2.2,.9); k.tex('glass'); k.box(-2.8,1.0,.3+h+.33,3.8,2.2,.16)
    k.tex('leafy'); [k.box(-3.3+(i-2)*1.05,-d/2-3.3,0,.9,.5,.55,b=.12) for i in range(5)]; garden(k,2,d+4.6,5,.55,1.6,2.0) if False else None; k.tex('conc'); [k.box(.55,-d/2-.9-i*.95,0,1.8,.8,.06) for i in range(4)]
def bungalow(k):
    w,d,h=11,9,2.9; walls(k,w,d,h); gable(k,w,d+3.6,.3+h-.05,2.6,.4,at=(0,-1.8+.9),wall=False); k.tex('wall'); 
    with k.at(0,-.9,.3+h-.05,rz=90): k.prism([(-6.3+0,0),(6.3,0),(0,2.58)],-w/2,w/2)
    k.tex('deck'); k.box(0,-d/2-1.25,0,w*.86,2.5,.28); k.tex('brk'); [k.box(x,-d/2-2.15,.28,.62,.62,1.0,b=.03) for x in (-4.3,-1.5,1.5,4.3)]; k.tex('trim'); [k.prism([(x-.22,1.28),(x+.22,1.28),(x+.14,2.95),(x-.14,2.95)],-d/2-2.35,-d/2-1.95) for x in (-4.3,-1.5,1.5,4.3)]; k.box(0,-d/2-2.15,2.92,w*.9,.34,.26); [win(k,x,-d/2,1.85,1.8,1.4,mull=(2,1)) for x in (-3.1,3.1)]; door(k,0,-d/2,.3,1.05,2.1); side(k,w,d,h)
    k.tex('wall'); k.box(0,-2.8,4.0,3.0,2.6,1.35); gable(k,3.0,2.6,5.35,.8,.3,.12,'y',(0,-2.8)); [win(k,x,-4.1,4.75,.75,.7,sill=False,mull=(1,0)) for x in (-.85,0,.85)]; steps(k,0,-d/2-2.5,1.9); chim(k,4.3,1.2,3.6,6.7,.8); garden(k,w,d+5,6)
def townhouse(k):
    w,d,h=6,10,6.6; walls(k,w,d,h,cor=False); flat(k,w,d,.3+h,.12,h=.22,m='trim'); k.tex('trim'); k.box(0,-d/2-.12,.3+h-.45,w+.3,.35,.45); [k.box(-w/2+.3+i*(w-.6)/8,-d/2-.33,.3+h-.75,.16,.28,.62) for i in range(9)]; k.tex('wall'); k.box(0,-d/2+.1,.3+h+.2,w,.25,.35); k.tex('conc'); k.box(0,-d/2-.05,2.60,w+.06,.16,.16)
    # bay window over two floors, stoop beside it
    with k.at(-1.15,-d/2,0): 
        P=[(-1.35,0),(1.35,0),(.85,-.75),(-.85,-.75)]; k.tex('conc'); k.prism([(-1.4,0),(1.4,0),(1.4,.3),(-1.4,.3)],-.78,0); k.tex('wall')
        for z0,z1 in ((.3,1.0),(2.55,3.35),(4.95,5.35)): [k.poly([(a[0],a[1],z0),(b[0],b[1],z0),(b[0],b[1],z1),(a[0],a[1],z1)],away=(0,-.2,z0)) for a,b in ((P[1],P[2]),(P[2],P[3]),(P[3],P[0]))]
        k.tex('glass')
        for z0,z1 in ((1.0,2.55),(3.35,4.95)): [k.poly([(a[0]*.985,a[1]*.985,z0),(b[0]*.985,b[1]*.985,z0),(b[0]*.985,b[1]*.985,z1),(a[0]*.985,a[1]*.985,z1)],away=(0,-.2,z0)) for a,b in ((P[1],P[2]),(P[2],P[3]),(P[3],P[0]))]
        k.tex('trim'); [k.box(x,y,.3,.10,.10,5.05) for x,y in ((-.85,-.75),(.85,-.75),(0,-.77),(-1.32,-.04),(1.32,-.04))]
        for z in (1.0,1.8,2.5,3.35,4.15,4.9,5.3): [k.beam((a[0],a[1],z),(b[0],b[1],z),.10,.09) for a,b in ((P[1],P[2]),(P[2],P[3]),(P[3],P[0]))]
        k.tex('mtl'); k.poly([(*P[1],5.35),(*P[2],5.35),(*P[3],5.35),(*P[0],5.35)],toward=(0,0,99))
    door(k,1.75,-d/2,.95,1.05,2.2); k.tex('conc'); k.box(1.75,-d/2-.55,0,1.7,1.1,.95); [k.box(1.75,-d/2-1.1-.30*(i+.5),0,1.5,.30,.95-.19*(i+1)) for i in range(4)]; k.tex('mtl'); [k.beam((1.75+s*.72,-d/2-1.1,1.80),(1.75+s*.72,-d/2-2.2,1.05),.05,.05) for s in (-1,1)]; [k.box(1.75+s*.72,-d/2-1.1-i*.36,.15 if i else .95,.04,.04,(1.72-.25*i)-(.15 if i else .95)) for s in (-1,1) for i in range(4)]; win(k,1.75,-d/2,4.15,1.0,1.55); [win(k,x,-d/2,6.0,.8,.7,mull=(1,0)) for x in (-1.6,0,1.6) if False]; [win(k,x,d/2,1.8+j*2.5,1.1,1.5,'+y') for x in (-1.5,1.5) for j in (0,1)]; chim(k,2.4,2.0,6.9,8.6,.8); bush(k,-1.2,-d/2-1.35,.42,3); bush(k,-2.2,-d/2-1.2,.5,4); bush(k,-.2,-d/2-1.25,.36,5)
def cottage(k):
    w,d,h=8,7,2.6; walls(k,w,d,h); gable(k,w,d,.3+h,3.0,.5); [win(k,x,-d/2,1.75,1.1,1.2,shut=True) for x in (-2.4,2.4)]; door(k,0,-d/2,.3,.95,2.0); k.tex('deck'); k.box(-2.4,-d/2-.24,.62,1.5,.34,.30); [bush(k,-2.95+i*.37,-d/2-.26,.20,40+i,1) for i in range(0)]; r=random.Random(3)
    for i in range(26): k.set(r.choice([(.62,.05,.05),(.80,.50,.10),(.75,.30,.45),(.85,.80,.70)]),.7); x=-3.05+r.random()*1.3; q=.07; k.box(x,-d/2-.24+r.uniform(-.1,.1),.92+r.random()*.12,q,q,q,b=.02)
    k.tex('leafy'); [k.box(-3.0+i*.24,-d/2-.24,.88,.20,.30,.12,b=.04) for i in range(6)]; gable(k,1.9,1.5,2.5,.8,.15,.10,'y',(0,-d/2-.75),wm='trim'); k.tex('trim'); [k.box(s*.85,-d/2-1.35,0,.12,.12,2.5) for s in (-1,1)]; side(k,w,d,h); [win(k,sx*w/2,0,4.2,.8,.9,'-x' if sx<0 else '+x') for sx in (-1,1)]; chim(k,2.8,.6,3.8,6.6,.9); steps(k,0,-d/2,1.6); garden(k,w,d+1.2,7)
    k.tex('trim'); [k.box(x,-d/2-3.3,0,.07,.04,.72) for x in np.linspace(-w/2-.8,w/2+.8,38) if abs(x)>.75]; [k.box(s*2.85,-d/2-3.27,z,4.0,.03,.06) for s in (-1,1) for z in (.2,.52)]
def split(k):
    w,d=12,9; walls(k,6.6,d,4.4,(-2.7,0)); walls(k,5.6,d,2.9,(3.4,0)); gable(k,6.6,d,4.7,1.7,.45,at=(-2.7,0)); gable(k,5.6,d,3.2,1.6,.45,at=(3.4,0)); k.tex('brk'); k.box(-2.7,-d/2-.03,.3,6.5,.12,1.5)
    [win(k,x,-d/2,3.65,1.5,1.2,mull=(1,0),shut=True) for x in (-4.2,-1.2)]; k.tex('trim'); k.box(-2.7,-d/2-.10,.3,4.5,.10,1.98+.12); k.tex('mull'); [k.box(-2.7,-d/2-.17,.32+i*.49,4.2,.06,.46,b=.015) for i in range(4)]; k.tex('conc'); k.box(-2.7,-d/2-2.6,0,4.4,5.1,.05)
    door(k,1.35,-d/2,.3,1.05,2.1); win(k,4.0,-d/2,1.8,2.6,1.4,mull=(3,0)); steps(k,1.35,-d/2,1.7); [win(k,-6.0,y,3.6,1.0,1.1,'-x') for y in (-2.2,2.2)]; [win(k,6.2,y,1.8,1.0,1.2,'+x') for y in (-2.2,2.2)]; [win(k,x,d/2,1.8,1.2,1.2,'+y') for x in (-4.2,-1.2,3.4)]; chim(k,3.6,1.4,3.8,6.2,.8); k.tex('conc'); [k.box(1.35,-d/2-1.2-i*.72,0,1.2,.62,.05) for i in range(5)]; [bush(k,2.9+i*.7,-d/2-.7,.38,60+i) for i in range(5)]; bush(k,-6.4,-3.4,.5,70); bush(k,6.7,2,.5,71)
def farmhouse(k):
    w,d,h=13,9,3.0; walls(k,w,d,h); gable(k,w,d,.3+h,3.6,.5); gable(k,4.2,3.4,4.15,2.3,.35,.14,'y',(0,-2.95)); k.tex('wall'); k.box(0,-2.95,3.3,4.2,3.4,.9); win(k,0,-4.65,4.55,1.0,1.4,sill=False); [win(k,x,-d/2,1.85,1.15,1.35) for x in (-4.6,-2.3,2.3,4.6)]; door(k,0,-d/2,.3,1.1,2.15); side(k,w,d,h); [win(k,sx*w/2,q*2.0,4.6,.9,1.2,'-x' if sx<0 else '+x') for sx in (-1,1) for q in (-.5,.5)]
    k.tex('deck'); k.box(0,-d/2-1.25,0,w+.4,2.5,.28); k.tex('trim'); [k.box(x,-d/2-2.3,.28,.16,.16,2.45,b=.02) for x in (-6.2,-3.7,-1.25,1.25,3.7,6.2)]; k.box(0,-d/2-2.3,2.68,w+.4,.2,.24)
    with k.at(0,-d/2-1.2,2.9,rz=90): k.tex('roof'); k.prism([(-1.5,0),(1.25,0),(1.25,.72),(-1.5,.12)],-w/2-.4,w/2+.4)
    k.tex('trim')
    for a,b in ((-6.2,-3.7),(-3.7,-1.25),(1.25,3.7),(3.7,6.2)): [k.box((a+b)/2,-d/2-2.3,z,b-a,.06,.07) for z in (.42,1.05)]; [k.box(a+(b-a)*(i+.5)/9,-d/2-2.3,.42,.04,.04,.65) for i in range(9)]
    steps(k,0,-d/2-2.5,2.0); chim(k,-4.6,.8,4.8,8.0,.95); garden(k,w,d+5.2,8)
    k.tex('deck'); [ (k.box(x,-d/2-.9,.52,.62,.55,.06),k.box(x,-d/2-.66,.56,.62,.06,.72),[k.beam((x+s*.27,-d/2-1.25,.29),(x+s*.27,-d/2-.5,.29),.05,.05) for s in (-1,1)],[k.box(x+s*.27,-d/2-.9+q*.22,.3,.05,.05,.5) for s in (-1,1) for q in (-1,1)]) for x in (3.4,4.8)]
ST={'ranch':(ranch,CR,WH,RF,DR,'siding',12,'Ranch House'),'cape':(cape,SB,WH,RF,DR,'siding',10,'Cape House'),'colonial':(colonial,BR,WH,(.07,.07,.065),(.02,.05,.03),'brick',11,'Colonial House'),'victorian':(victorian,(.26,.20,.32),WH,RF,DR,'siding',11,'Victorian House'),'modern':(modern,GY,WH,(.10,.10,.10),BL,'boards',11,'Modern House'),'bungalow':(bungalow,(.33,.25,.14),WH,(.07,.055,.045),DR,'siding',11,'Bungalow'),'townhouse':(townhouse,(.25,.085,.06),WH,(.07,.07,.065),(.02,.03,.05),'brick',10,'Townhouse'),'cottage':(cottage,GR,WH,RF,(.35,.07,.04),'siding',9,'Cottage'),'split':(split,CR,WH,(.07,.07,.065),DR,'siding',11,'Split-Level House'),'farmhouse':(farmhouse,(.78,.75,.68),WH,RR,DR,'boards',12,'Farmhouse')}
def style(key):
    def g(id):
        global S
        f,wall,trim,roof,dr,kind,n,name=ST[key]; S=n; mats(wall,trim,roof,dr,kind); k=K('house'); f(k); o=k.build(); display(id,[o],name,n)
    return g
# ---- the nine measured plans: walls cut at chest height, every room with its own floor and furniture
def plans():
    t=open(DW+'src/plans.txt',encoding='utf8').read(); r=[]
    for b in re.split(r'\n  \{',t)[1:]:
        g=lambda p:re.search(p,b).group(1); r.append(dict(label=g(r'label: "([^"]+)"'),material=g(r'material: "([^"]+)"'),wall=g(r'wallColor: "([^"]+)"'),trim=g(r'trimColor: "([^"]+)"'),w=float(g(r' w: ([\d.]+)')),d=float(g(r' d: ([\d.]+)')),rooms=[(a,*map(float,(x,z,w,d)),c,f) for a,x,z,w,d,c,f in re.findall(r'room\("([^"]+)", ([\d.]+), ([\d.]+), ([\d.]+), ([\d.]+), "([^"]+)", "([^"]+)"\)',b)]))
    return r
def furn(k,f,x,y,w,d,r):
    """simple furniture, x,y = room centre, w,d = room size"""
    WO=(.30,.16,.08); L=(.62,.52,.40); B=lambda c,X,Y,Z,a,b,h,bb=.04:(k.set(c,.6),k.box(x+X,y+Y,.12+Z,a,b,h,b=bb if bb>=.06 else 0,skip='-z'))
    if f=='bed': B(WO,0,d/2-.12-1.05,0,1.7,2.1,.28); B((.80,.76,.68),0,d/2-1.2,.28,1.6,1.95,.22,.08); B((.16,.25,.33),0,d/2-1.5,.40,1.64,1.35,.13,.06); [B((.88,.86,.80),s*.4,d/2-.5,.48,.62,.40,.14,.06) for s in (-1,1)]; B(WO,0,d/2-.12,0,1.75,.09,1.0); [B(WO,s*1.15,d/2-.35,0,.42,.42,.5) for s in (-1,1) if w>3.2]
    elif f=='sofa': c=(.10,.24,.23); B(c,0,d/2-.6,.10,2.2,.9,.34,.07); B(c,0,d/2-.24,.40,2.2,.24,.42,.07); [B(c,s*1.02,d/2-.6,.10,.22,.9,.55,.07) for s in (-1,1)]; B((.42,.16,.08),0,-.1,.001,min(2.6,w*.6),min(1.9,d*.5),.02,.0); B(WO,0,-.05,.05,1.0,.55,.34); B((.03,.03,.035),0,-d/2+.3,.55,1.2,.06,.55,.01); B(WO,0,-d/2+.3,0,1.5,.38,.45)
    elif f=='kitchen': B((.74,.70,.62),0,d/2-.36,0,min(w-.5,3.8),.6,.86,.02); B((.10,.10,.10),0,d/2-.36,.86,min(w-.4,3.9),.64,.05,.01); B((.55,.56,.58),-min(w-.5,3.8)/2+.35,d/2-.36,0,.7,.66,1.15,.03); [B((.03,.03,.03),.5+a*.18,d/2-.36+b*.14,.91,.16,.16,.02,.0) for a in (-1,1) for b in (-1,1)]; B(WO,0,-d*.15,0,min(1.6,w*.4),.75,.85,.03); B((.80,.76,.68),0,-d*.15,.85,min(1.75,w*.45),.85,.05,.01)
    elif f=='bath': B((.86,.85,.82),-w/2+.55,.1,0,.75,min(1.6,d*.7),.55,.10); B((.30,.45,.50),-w/2+.55,.1,.545,.55,min(1.35,d*.58),.02,.0); B((.86,.85,.82),w/2-.45,d/2-.45,0,.38,.62,.42,.08); B((.86,.85,.82),w/2-.45,d/2-.22,.40,.44,.2,.40,.04); B(WO,w/2-.5,-d/2+.45,0,.75,.45,.78,.02); B((.88,.87,.84),w/2-.5,-d/2+.45,.78,.8,.5,.06,.02)
    elif f=='dining': B(WO,0,0,.68,min(2.0,w*.6),.95,.06,.02); [B(WO,sx*min(.8,w*.24),sy*.35,0,.09,.09,.68,.0) for sx in (-1,1) for sy in (-1,1)]; [(B(L,sx*min(.55,w*.18),sy*.80,.0,.42,.42,.44,.03),B(L,sx*min(.55,w*.18),sy*.99,.42,.42,.06,.46,.02)) for sx in (-1,1) for sy in (-1,1)]
    elif f=='desk': B(WO,0,d/2-.45,.68,min(1.6,w*.7),.7,.06,.02); [B(WO,s*min(.65,w*.28),d/2-.45,0,.10,.6,.68,.0) for s in (-1,1)]; B((.03,.03,.035),0,d/2-.30,.74,.62,.05,.42,.01); B((.12,.14,.16),0,d/2-1.15,.10,.5,.5,.38,.06); B(WO,-w/2+.28,-.1,0,.32,min(1.6,d*.5),1.15,.01)
    elif f=='bench': B(WO,0,d/2-.35,0,min(1.6,w*.6),.42,.45,.03); B(L,0,d/2-.35,.45,min(1.55,w*.58),.40,.07,.03); B((.30,.33,.24),0,-.1,.001,min(1.4,w*.5),min(.8,d*.35),.02,.0)
    elif f=='studio': B(WO,-w*.18,0,.78,2.2,1.0,.07,.02); [B(WO,-w*.18+sx*.95,sy*.4,0,.10,.10,.78,.0) for sx in (-1,1) for sy in (-1,1)]; B((.70,.32,.12),-w*.18+.5,.1,.85,.4,.3,.25,.04); B((.86,.83,.76),w*.25,d*.1,.5,.9,.06,1.1,.01); [B(WO,w*.25+s*.4,d*.1+.05,0,.06,.06,1.5,.0) for s in (-1,1)]
def nine(id):
    global S
    n=34; S=n; P=plans(); print('PLANS',[(p['label'],p['w'],p['d'],len(p['rooms'])) for p in P]); P=P[:9]; mats(CR,WH,RF,DR); k=K('plans'); cx=18.7; cy=16.9; r=random.Random(1); wood('flr',(.42,.27,.15),.55,'x',.6,.35); lab=[]
    for i,p in enumerate(P):
        X=(i%3-1)*cx; Y=(1-i//3)*cy; w,d=p['w'],p['d']; wc=srgb(p['wall']); tc=srgb(p['trim']); H=1.35; T_=.20
        with k.at(X,Y,0):
            k.set((.36,.35,.32),.9); k.box(0,0,0,w+.3,d+.3,.10); k.tex('flr'); k.box(0,0,.10,w-.1,d-.1,.02)
            k.set(wc,.7); [k.box(0,s*(d/2-T_/2),.10,w,T_,H) for s in (-1,1)]; [k.box(s*(w/2-T_/2),0,.10,T_,d,H) for s in (-1,1)]; k.set((.90,.87,.80),.6); [k.box(0,s*(d/2-T_/2),.10+H,w+.03,T_+.03,.05) for s in (-1,1)]; [k.box(s*(w/2-T_/2),0,.10+H,T_+.03,d+.03,.05) for s in (-1,1)]
            for (nm,x,z,rw,rd,c,f) in p['rooms']:
                a=x+rw/2-w/2; b=d/2-(z+rd/2); rw=min(rw,2*(w/2-T_-abs(a))); rd=min(rd,2*(d/2-T_-abs(b))); k.set(tuple(min(1,v*1.0) for v in srgb(c)),.75); k.box(a,b,.115,rw-.02,rd-.02,.012)
                # inner walls round the room, with a gap for the door
                k.set((.80,.76,.68),.7); t=.11
                for s in (-1,1):
                    ye=b+s*(rd/2+t/2); xe=a+s*(rw/2+t/2)
                    if abs(ye)<d/2-.45: g=.95; [k.box(a+q*(g/2+(rw-g)/4),ye,.12,(rw-g)/2+t,t,H-.02) for q in (-1,1)] if s<0 or b<0 else None
                    if abs(xe)<w/2-.45: g=.95 if rd>2 else .8; [k.box(xe,b+q*(g/2+(rd-g)/4),.12,t,(rd-g)/2,H-.02) for q in (-1,1)] if s>0 or a>0 else None
                with k.at(0,0,0): furn(k,f,a,b,rw,rd,r)
            # front door and windows as light insets
            k.set(DR,.5); k.box(-w*.06,-d/2+T_/2,.12,1.0,T_+.06,H-.02); k.tex('glass'); [k.box(q*w,s*(d/2-T_/2),.80,1.4,T_+.05,.50) for q in (-.32,.30) for s in (-1,1)]; [k.box(s*(w/2-T_/2),q*d,.80,T_+.05,1.3,.50) for q in (-.25,.25) for s in (-1,1)]; k.set((.36,.35,.32),.9); k.box(-w*.06,-d/2-.55,0,1.4,.9,.10)
        lab.append((p['label'],'%g × %g m'%(w,d),X,Y-d/2-1.75))
    o=[k.build()]; lo,hi=ext(o)
    for i,(a,b,x,y) in enumerate(lab):
        f=words('pl%d'%i,[(a,.36,.40,(46,30,12),'georgiab.ttf'),(b,.76,.26,(70,48,22),'georgia.ttf')],420,130,(206,166,96)); q=plane('pl%d'%i,pic('pl%d'%i,f,.4,.6),0,0,0,4.6,1.4); flatten([q],Matrix.Translation((x,y,.09))@Matrix.Rotation(math.radians(-90),4,'X')); o.append(q); kk=K('t'); kk.set((.50,.33,.12),.4,.8); kk.box(x,y,0,4.8,1.6,.08); o.append(kk.build())
    display(id,o,'Nine House Plans, 1:34',n,ground='stone',tris_max=12000,size=2048,shelf=768,view=(-.5,-1.2,1.35))
def seed(id):
    """Open Building Institute Seed Home, 16 by 20 feet: four-foot wall modules, high stem walls, flat roof with solar panels"""
    global S
    n=6; S=n; mats((.29,.22,.135),(.74,.64,.44),(.07,.09,.085),(.25,.07,.03)); boards('wall',(.29,.22,.135),.20); boards('stem',(.09,.13,.11),.20); wood('raw',(.52,.36,.20),.5,'x',.6,.3); wood('rawz',(.52,.36,.20),.5,'z',.6,.3); glassy('pv',(.012,.020,.05),.10); k=K('s'); W,D=6.426,4.877
    k.tex('conc'); k.box(0,0,0,W,D,.235); k.tex('wall'); k.box(0,0,.27,W,D,2.44); k.tex('raw'); [k.box(0,0,z,W+.04,D+.04,.06) for z in (.235,2.70)]; k.tex('stem'); k.box(0,0,2.76,W,D,.91); k.tex('rawz')
    for i in range(6): [k.box(-W/2+W*i/5,s*(D/2+.012),.27,.09,.03,3.40) for s in (-1,1)]
    for i in range(5): [k.box(s*(W/2+.012),-D/2+D*i/4,.27,.03,.09,3.40) for s in (-1,1)]
    M=lambda i:-W/2+W*(i+.5)/5
    door(k,M(2),-D/2,.30,1.0,2.1); [win(k,M(i),-D/2,1.6,.92,1.6,mull=(0,1)) for i in (0,1,3,4)]; [win(k,M(i),-D/2,3.22,.92,.55,mull=(0,0),sill=False) for i in range(5)]; [win(k,M(i),D/2,1.75,.8,.9,'+y') for i in (1,3)]; [win(k,s*W/2,q,1.7,.8,1.1,'-x' if s<0 else '+x') for s in (-1,1) for q in (-1.2,1.2)]
    with k.at(0,.05,3.66):   # the roof slopes gently to the back; panels stand on it
        k.tex('raw'); k.prism([(-W/2-.70,0),(W/2+.70,0),(W/2+.70,.20),(-W/2-.70,.20)],-3.04,3.04); k.tex('mtl'); k.box(0,0,.20,W+1.5,6.18,.05); k.tex('trim'); [k.box(0,s*3.06,-.02,W+1.5,.05,.28) for s in (-1,1)]; [k.box(s*(W/2+.73),0,-.02,.05,6.16,.28) for s in (-1,1)]
        for j in range(2):
            for i in range(5):
                with k.at(-3.05+i*1.52,-1.5+j*2.2,.30,rx=24): k.tex('mtl'); k.box(0,0,0,1.46,1.9*.9,.05); k.tex('pv'); k.box(0,0,.045,1.40,1.65,.012); k.tex('mtl'); [k.box(q*.35,0,.055,.012,1.65,.006) for q in (-1,0,1)]; [k.box(0,q*.41,.055,1.4,.012,.006) for q in (-1,0,1)]
                k.tex('mtl'); [k.box(-3.05+i*1.52+s*.6,-1.5+j*2.2+.75,.24,.05,.05,.38) for s in (-1,1)]
    k.tex('conc'); k.box(0,-D/2-.75,0,2.0,1.3,.14); [k.box(0,-D/2-1.9-i*.7,0,1.2,.6,.05) for i in range(2)]; k.set((.20,.33,.30),.5); k.lathe([(0,0),(.62,0),(.65,.05),(.65,1.5),(.60,1.6),(.2,1.72),(0,1.72)],W/2+.95,1.2,.12,24); k.tex('conc'); k.box(W/2+.95,1.2,0,1.6,1.6,.12); k.tex('mtl'); k.tube([(W/2+.95,1.2,1.8),(W/2+.95,1.2,2.2),(W/2+.55,1.2,2.6),(W/2+.35,1.2,3.6)],.06,8); k.box(-W/2-.30,.6,.5,.35,.7,.9,b=.03); r=random.Random(4)
    k.tex('raw'); [k.box(s*2.0,-D/2-.62,0,2.0,.62,.42) for s in (-1,1)]; [bush(k,s*2.0-.75+i*.38,-D/2-.62,.24,i+int(s*9),1.7) for s in (-1,1) for i in range(5)]
    display(id,[k.build()],'Seed Home 16 × 20',n)
IT={**{'neighborhood-%s-model'%k:style(k) for k in ST},'nine-house-plans-model':nine,'seed-home-model':seed}
if __name__=='__main__': run(IT); sheet(list(IT),DW+'src/sheet_13.jpg')
