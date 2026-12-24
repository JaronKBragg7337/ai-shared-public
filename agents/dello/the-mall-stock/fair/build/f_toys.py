# The Tree's workshop toys and sled, Turkey Trouble's windmill and feather, The Arena's field kit
from f_mats import *
from f_rides1 import loft
def decal(mat,P,uv,to): k=K('d'); k.set(mat=mat); k.poly(P,uv=uv,toward=to); return k.build(smooth=False)
def rocket(id):
    painted_wood('cream',(.80,.70,.50),6); painted_wood('red',(.52,.04,.03),6); painted_wood('blue',(.04,.14,.36),6); metal('brass',(.80,.56,.22),.28,.25,60); s=M_('port'); s.put((.03,.07,.10),.05,0); L=lambda m,p,n=24,**k:O(m,lambda q:q.lathe(p,seg=n),**k)
    o=[L('cream',[(.030,.062),(.044,.075),(.056,.110),(.060,.150),(.057,.190),(.050,.222)]),L('red',[(.0505,.222),(.053,.226),(.050,.232),(.040,.262),(.024,.294),(.010,.316),(.006,.324),(.009,.331),(.006,.340),(0,.342)]),L('blue',[(.0585,.118),(.0615,.121),(.0625,.128),(.0605,.131)]),L('brass',[(0,.040),(.028,.040),(.036,.044),(.032,.058),(.030,.064)])]
    for a in(0,1,2,3):
        k=K('fin'); k.set(mat='red'); k.prism([(.040,.150),(.072,.118),(.096,.050),(.100,.004),(.086,.0),(.074,.030),(.050,.066),(.040,.070)],-.0065,.0065,.0025); q=k.build(smooth=False); move(q,Rz(45+90*a)); o.append(q)
    for a in(0,180): q=[O('brass',lambda k:k.lathe([(.0145,-.0575),(.0145,-.0635),(.0205,-.0635),(.0205,-.0575)],0,0,.176,18,'y')),O('port',lambda k:k.lathe([(0,-.062),(.0150,-.061)],0,0,.176,16,'y'))]; move(q,Rz(a)); o+=q
    finish(id,o,size=512,shelf=512,q=78,view=(-.8,-1.5,.45),ao_dist=.05,ao=.55,cs=8)
def boat(id):
    painted_wood('teal',(.03,.25,.26),6); wood('deck',(1.1,.85,.6),7,.45,(0,0,0),gain=1.7); cloth('sail',(.84,.79,.68),scale=14,h=.4); cloth('sail2',(.55,.05,.04),scale=14,h=.4); painted_wood('red',(.52,.04,.03),6); metal('brass',(.80,.56,.22),.28,.25,60); wood('mast',(1.2,.95,.65),9,.45,gain=1.7)
    N=14;ks=(0,.3,.6,.85,1); b=lambda t:max(.0015,.052*(1-max(0,t)**2.3)*(1-.35*max(0,-t)**2)); kl=lambda t:.020+.020*abs(t)**3; gn=lambda t:.078+.014*t*t+(.010*max(0,t)**2); f=lambda t,k,s:(s*b(t)*math.sin(k*math.pi/2)**.65,-.17*t,kl(t)+(gn(t)-kl(t))*k**1.2); o=[]
    for m,lo,hi in(('red',0,.3),('teal',.3,1)): o.append(O(m,lambda k:[k.poly([f(-1+2*i/N,h0,s),f(-1+2*(i+1)/N,h0,s),f(-1+2*(i+1)/N,h1,s),f(-1+2*i/N,h1,s)],away=(0,-.17*(-1+(2*i+1)/N),.075),smooth=True) for s in(1,-1) for i in range(N) for h0,h1 in zip(ks,ks[1:]) if h0>=lo-1e-6 and h1<=hi+1e-6],smooth=45))
    o.append(O('teal',lambda k:k.poly([f(-1,h,s) for s,H in((1,ks),(-1,ks[::-1][:-1])) for h in H],toward=(0,9,.05)),smooth=0)); o.append(O('deck',lambda k:[k.poly([(s*b(t0)*.96,-.17*t0,gn(t0)-.010),(s*b(t1)*.96,-.17*t1,gn(t1)-.010),(0,-.17*t1,gn(t1)-.008),(0,-.17*t0,gn(t0)-.008)],toward=(0,0,9)) for s in(1,-1) for t0,t1 in[(-1+2*i/N,-1+2*(i+1)/N) for i in range(N)]],smooth=0))
    for s in(1,-1): o.append(tube('mast',[(s*b(t),-.17*t,gn(t)) for t in[-1+2*i/12 for i in range(13)]],.0045,6,1))
    o.append(O('mast',lambda k:(k.cyl((0,-.035,.075),(0,-.035,.318),.0055,.004,seg=8),k.cyl((0,-.036,.112),(0,.128,.106),.0042,seg=8),k.box(0,.055,.080,.052,.060,.022,.004)))); o.append(ball('brass',(0,-.035,.320),.0085,10,6)); o.append(O('red',lambda k:k.box(0,.055,.102,.060,.068,.006,.002),smooth=0)); o.append(O('deck',lambda k:k.prism([(-.0,.0),(.0,.0)],0,0) if 0 else k.box(0,-.005,.0,.012,.20,.030,.003),smooth=0))
    def sail(m,A,B,C,bul):          # three corners: foot front, foot back, head
        n=8; V_=[];F=[];ix={}
        for i in range(n+1):
            for j in range(n+1-i): u,v=i/n,j/n; w=1-u-v; p=Vector(A)*w+Vector(B)*u+Vector(C)*v; p.x+=bul*27*u*v*w*.8+bul*4*u*w*.5; ix[i,j]=len(V_); V_.append(tuple(p))
        for i in range(n):
            for j in range(n-i): F.append((ix[i,j],ix[i+1,j],ix[i,j+1])); (i+j<n-1) and F.append((ix[i+1,j],ix[i+1,j+1],ix[i,j+1]))
        me=bpy.data.meshes.new('sail'); me.from_pydata(V_,[],F); me.uv_layers.new(name='uv'); me.materials.append(bpy.data.materials[m]); [setattr(p,'use_smooth',True) for p in me.polygons]; q=bpy.data.objects.new('sail',me); bpy.context.scene.collection.objects.link(q); d=q.modifiers.new('s','SOLIDIFY'); d.thickness=.0014; act(q); bpy.ops.object.modifier_apply(modifier='s'); return q
    o+=[sail('sail',(0,-.029,.120),(0,.122,.114),(0,-.029,.302),.020),sail('sail2',(0,-.045,.112),(0,-.155,.100),(0,-.041,.268),.014)]
    finish(id,o,size=1024,shelf=512,q=76,view=(-1.3,-1.0,.5),ao_dist=.05,ao=.55,cs=8)
def blocks(id):
    image('pic',TMP+'/sg_blocks.png',.5); wood('bk',(1.25,1.0,.70),8,.5,gain=1.7); [painted_wood(n,c,6) for n,c in(('r',(.52,.04,.03)),('b',(.04,.15,.40)),('y',(.72,.40,.05)),('g',(.05,.26,.09)))]; o=[]; r=random.Random(3)
    def cube(x,y,z,a,fs,s=.074):
        q=[O('bk',lambda k:k.box(0,0,0,s,s,s,.0045),smooth=0)]; h=s/2; e=h+.0004; w=h-.006
        for (n,u,v),i in zip((((0,-1,0),(1,0,0),(0,0,1)),((-1,0,0),(0,-1,0),(0,0,1)),((1,0,0),(0,1,0),(0,0,1)),((0,0,1),(1,0,0),(0,1,0)),((0,1,0),(-1,0,0),(0,0,1))),fs):
            n,u,v=Vector(n),Vector(u),Vector(v); c=Vector((0,0,h))+n*e; q.append(decal('pic',[c-u*w-v*w,c+u*w-v*w,c+u*w+v*w,c-u*w+v*w],[((i%4+a_)/4,1-(i//4+1-b_)/2) for a_,b_ in((.02,.02),(.98,.02),(.98,.98),(.02,.98))],c+n))
        move(q,T_(x,y,z)@Rz(a)); o.extend(q)
    cube(-.084,.004,0,8,(3,4,1,5,2)); cube(.0,-.012,0,-5,(0,6,2,4,1)); cube(.086,.006,0,13,(1,3,5,6,0)); cube(-.040,.0,.0742,-11,(5,2,0,4,3)); cube(.048,.002,.0742,6,(6,7,3,0,5)); cube(.002,.004,.1484,18,(4,1,7,2,6))
    finish(id,o,size=1024,shelf=512,q=78,view=(-.7,-1.5,.6),ao_dist=.06,ao=.6,boost={'pic':1.7},cs=8)
def doll(id):
    s=M_('skin'); x=s.n('TexCoord').outputs['Object']; m=s.n('Mapping',{0:x,'Location':(.5,.5,0),'Scale':(1,1,1)}); p=s.n('SeparateXYZ',{0:x}).outputs; cb=s.n('CombineXYZ',{0:s.math('ADD',s.math('MULTIPLY',p[0],1/.116),.5),1:s.math('ADD',s.math('MULTIPLY',s.math('SUBTRACT',p[2],.250),1/.116),.5)}).outputs[0]; t=s.n('TexImage',{0:cb},extension='EXTEND'); t.image=bpy.data.images.load(TMP+'/doll_face.png'); fr=s.math('MULTIPLY',s.math('LESS_THAN',p[1],-.004),s.math('GREATER_THAN',p[2],.203)); base=(.84,.55,.40); w=s.noise(400,3); s.put(s.mix(1,s.mix(fr,base,t.outputs[0]),s.ramp(w,.3,.7,.93,1.04),'MULTIPLY'),.85,0,bump=w,h=.0003)
    cloth('dress',(.66,.12,.18),scale=16,h=.5); cloth('white',(.86,.80,.68),scale=18,h=.5); cloth('shoe',(.05,.04,.045),scale=18); fur('yarn',(.36,.13,.045),(.52,.22,.08),(1,1,1),500,.9,.0012); M_('btn').put((.75,.52,.2),.3,.8); velvet('ribbon',(.05,.20,.24))
    o=[ball('skin',(0,0,.250),(.056,.052,.054),28,18)]
    sk=[]; n=40
    for m,P in(('dress',[(.020,.198),(.030,.190),(.034,.176),(.030,.160),(.040,.146),(.058,.118),(.074,.088),(.084,.066)]),('white',[(.080,.075),(.086,.060),(.089,.052)])):
        V_=[(q*(1+.075*math.cos(i/n*math.tau*10)*(max(0,(.17-z)/.12)))*math.cos(i/n*math.tau),q*.86*(1+.075*math.cos(i/n*math.tau*10)*(max(0,(.17-z)/.12)))*math.sin(i/n*math.tau),z) for q,z in P for i in range(n)]; F=[(j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n,(j+1)*n+i) for j in range(len(P)-1) for i in range(n)]; me=bpy.data.meshes.new('d'); me.from_pydata(V_,[],F); me.uv_layers.new(name='uv'); me.materials.append(bpy.data.materials[m]); [setattr(p,'use_smooth',True) for p in me.polygons]; q=bpy.data.objects.new('d',me); bpy.context.scene.collection.objects.link(q); d=q.modifiers.new('s','SOLIDIFY'); d.thickness=.002; act(q); bpy.ops.object.modifier_apply(modifier='s'); o.append(q)
    o.append(O('ribbon',lambda k:k.lathe([(.0315,.156),(.0335,.159),(.0335,.165),(.0320,.168)],seg=20)))
    for s_ in(1,-1):
        o.append(tube('dress',[(s_*.026,0,.186),(s_*.044,-.004,.178),(s_*.062,-.010,.160)],[.013,.0165,.0135],10,3)); o.append(tube('skin',[(s_*.060,-.010,.163),(s_*.074,-.018,.142),(s_*.082,-.028,.126)],[.0095,.0092,.0085],8,3)); o.append(ball('skin',(s_*.084,-.031,.121),(.0115,.0105,.012),10,7)); o.append(O('white',lambda k:k.lathe([(.013,-.003),(.0155,.0),(.013,.003)],seg=10))); move(o[-1],T_(s_*.0625,-.0108,.159)@Ry(s_*-52))
        o.append(tube('white',[(s_*.026,0,.085),(s_*.028,-.002,.050),(s_*.029,-.002,.020)],[.0125,.0118,.0108],10,2)); o.append(ball('shoe',(s_*.030,-.010,.0125),(.0148,.024,.0125),12,8)); o.append(ball('btn',(0,-.0345+.0015*0,.180-.010*(s_+1)/2),.0032,8,5))
        # pigtails
        for j in range(5): a=j/5*math.tau; o.append(tube('yarn',[(s_*.050,.006,.272),(s_*(.070+.010*math.cos(a)),.006+.012*math.sin(a),.262),(s_*(.078+.011*math.cos(a)),.004+.013*math.sin(a),.228),(s_*(.071+.006*math.cos(a)),.0+.006*math.sin(a),.194)],[.007,.010,.010,.003],6,3))
        o+=bow('ribbon',(s_*.058,-.004,.274),.016,rot=0,tails=False,sub=2,tilt=70)
    for i in range(18):           # hair: thick strands from the parting
        for s_ in(1,-1):
            t=i/17; y=-.040+.088*t; h=.0535*math.sqrt(max(0,1-(y/.054)**2)); o.append(tube('yarn',[(0,y*.96,.252+h*1.02),(s_*h*.62,y*.98,.254+h*.80),(s_*h*1.02,y*.9+.002,.262+h*.12),(s_*.052,.006+y*.15,.270)],[.0050,.0058,.0056,.004],5,2))
    for i in range(9): a=math.radians(20+140*i/8); o.append(tube('yarn',[(.050*math.cos(a),.0475*math.sin(a)*1.02,.268),(.054*math.cos(a),.0515*math.sin(a)*1.04,.245),(.046*math.cos(a),.046*math.sin(a)*1.04,.216)],[.0095,.0105,.006],6,2))
    print('NOTE doll',sum(tris(q) for q in o)); finish(id,o,size=1024,shelf=512,q=76,tris_max=6500,view=(-.5,-1.5,.3),ao_dist=.04,ao=.55,boost={'skin':1.5},cs=8)
def sled(id):
    wood('ash',(1.25,.92,.58),2.4,.42,(0,0,90),gain=1.7,wear=.25); painted_wood('red',(.50,.035,.03),4,wear=.7); metal('steel',(.50,.51,.52),.35,.4,40,dark=.3); s=M_('rope'); a=s.noise(180,3); s.put(s.mix(s.ramp(a,.3,.7),(.40,.29,.17),(.66,.53,.35)),.9,0,bump=a,h=.002); o=[]
    for s_ in(1,-1):
        x=s_*.205; P=[(x,.60,.055),(x,.30,.020),(x,-.20,.020),(x,-.46,.045),(x*.99,-.62,.130),(x*.96,-.68,.235),(x*.92,-.635,.315),(x*.90,-.56,.320)]; o.append(tube('red',P,.0175,8,4)); o.append(tube('steel',[(p[0],p[1],p[2]-.0175) for p in P[:5]],.0075,5,4))
        for y in(-.30,.02,.34): o.append(tube('red',[(x,y,.03),(s_*.185,y,.205)],.013,7,1))
        o.append(O('red',lambda k:k.box(s_*.175,.0,.196,.034,1.16,.030,.008),smooth=0))
    o.append(O('red',lambda k:[k.box(0,y,.196,.40,.040,.028,.006) for y in(-.30,.02,.34)],smooth=0)); o.append(tube('red',[(-.186,-.56,.320),(0,-.60,.322),(.186,-.56,.320)],.016,8,3))
    for i in range(5): x=-.172+.086*i; q=O('ash',lambda k:k.box(x,.02,.226,.074,1.20,.017,.006),smooth=0); o.append(q)
    o.append(O('steel',lambda k:[k.lathe([(.0075,.243),(.006,.2465),(0,.247)],-.172+.086*i,y,0,8) for i in range(5) for y in(-.30,.02,.34)]))
    o.append(tube('rope',[(-.186,-.575,.325),(-.15,-.72,.27),(-.05,-.86,.10),(.05,-.90,.03),(.16,-.82,.05),(.20,-.70,.20),(.186,-.575,.325)],.0085,6,5)); [o.append(ball('rope',(s_*.186,-.572,.332),.017,8,6)) for s_ in(1,-1)]
    finish(id,o,size=1024,shelf=512,q=76,view=(-1.0,-1.4,.7),ao_dist=.15,ao=.6,cs=8)
def flags(id):
    s=M_('snow'); n=s.noise(9,6); s.put(s.mix(s.ramp(n,.3,.7),(.70,.79,.92),(.94,.96,.99)),.6,0,bump=s.noise(60,5),h=.006); painted_wood('pole',(.82,.80,.74),3); cloth('fr',(.62,.035,.035),scale=5); cloth('fg',(.80,.47,.06),scale=5); metal('brass',(.80,.56,.22),.28,.2,40); wood('board',(1.0,.72,.45),2.2,.6,(0,90,0),gain=1.5,wear=.4); o=[]
    for s_,m in((-1,'fr'),(1,'fg')):
        x=s_*.80; q=ball('snow',(x,0,0),(.30,.27,.15),18,10); 
        for v in q.data.vertices: v.co.z=max(0,v.co.z*(1+.2*math.sin(v.co.x*17+s_)*math.cos(v.co.y*13)))
        o.append(q); o.append(O('pole',lambda k:k.cyl((x,0,.05),(x,0,1.92),.019,.016,seg=10))); o.append(ball('brass',(x,0,1.94),.030,12,8))
        a,b=12,8; V_=[];F=[]
        for j in range(b+1):
            for i in range(a+1): u,v=i/a,j/b; L=.62*(1-.0*v); y=.055*u**.8*math.sin(u*7.5+v*1.4+s_); V_.append((x-s_*-1*(-.015-L*u*(1-.5*abs(v-.5)*0))*1 if s_<0 else x-.015-L*u,y,1.36+.50*v-.05*u*u+(.0 if abs(v-.5)<1 else 0)))
        for j in range(b):
            for i in range(a): q=j*(a+1)+i; F.append((q,q+1,q+a+2,q+a+1))
        # swallow tail
        V_=[(X+( (1 if s_<0 else -1)*-.16*(1-abs(((k//(a+1))/b)-.5)*2)*((k%(a+1))/a)**6),Y,Z) for k,(X,Y,Z) in enumerate(V_)]; me=bpy.data.meshes.new('flag'); me.from_pydata(V_,[],F); me.uv_layers.new(name='uv'); me.materials.append(bpy.data.materials[m]); [setattr(p,'use_smooth',True) for p in me.polygons]; q=bpy.data.objects.new('flag',me); bpy.context.scene.collection.objects.link(q); d=q.modifiers.new('s','SOLIDIFY'); d.thickness=.004; act(q); bpy.ops.object.modifier_apply(modifier='s'); o.append(q)
    finish(id,o,size=1024,shelf=512,q=74,view=(-.5,-1.5,.35),ao_dist=.15,ao=.5,cs=8)
def feather(id):
    s=M_('vane'); p=s.n('SeparateXYZ',{0:s.pos()}).outputs; y=p[1]; u=s.ramp(y,-.11,.17); b=s.noise(1,3,s.n('CombineXYZ',{0:s.math('ADD',s.math('MULTIPLY',y,420),s.math('MULTIPLY',s.math('ABSOLUTE',p[0]),260)),1:s.math('MULTIPLY',p[0],30),2:0}).outputs[0]); ba=s.math('ADD',u,s.math('MULTIPLY',b,.035)); w=s.math('SINE',s.math('MULTIPLY',ba,95)); c=s.mix(s.ramp(w,-.2,.3),(.055,.026,.014),(.24,.115,.045)); c=s.mix(s.math('MULTIPLY',s.ramp(ba,.80,.82),s.ramp(ba,.93,.915)),c,(.020,.014,.012)); c=s.mix(s.ramp(ba,.925,.94),c,(.72,.52,.31)); c=s.mix(s.ramp(ba,.16,.02),c,(.55,.50,.44)); s.put(s.mix(1,c,s.ramp(b,.3,.7,.72,1.25),'MULTIPLY'),s.ramp(ba,.5,.8,.55,.35),0,bump=b,h=.0006); M_('quill').put((.78,.68,.50),.35,0)
    n=40; W=lambda t:.0005+.030*(math.sin(math.pi*min(1,t*1.02+.03)**.72)**.62)*(1-.18*(1-t)); Z=lambda t:.030*math.sin(t*2.3)+.004; r=random.Random(2); V_=[];F=[]; sp={(1,11),(-1,17),(1,26),(-1,30)}
    for s_ in(1,-1):
        i0=len(V_)
        for i in range(n+1):
            t=i/n; c=.020*math.sin(t*2.6)
            for j in range(5): v=j/4; w=W(t)*(1.0 if s_>0 else .82)*(1+r.uniform(-.02,.02)); V_.append((c+s_*w*v,-.095+.265*t+.022*v*v*(1-t*.6),Z(t)-.006*v*v+.0008*math.sin(i*1.7)*v))
        for i in range(n):
            for j in range(4):
                if (s_,i) in sp and j>=1: continue
                a=i0+i*5+j; F.append((a,a+1,a+6,a+5))
    me=bpy.data.meshes.new('f'); me.from_pydata(V_,[],F); me.uv_layers.new(name='uv'); me.materials.append(bpy.data.materials['vane']); [setattr(p,'use_smooth',True) for p in me.polygons]; q=bpy.data.objects.new('f',me); bpy.context.scene.collection.objects.link(q); d=q.modifiers.new('s','SOLIDIFY'); d.thickness=.0007; act(q); bpy.ops.object.modifier_apply(modifier='s'); o=[q]
    o.append(tube('quill',[(-.006,-.165,.003)]+[(.020*math.sin(t*2.6),-.095+.265*t,Z(t)+.0008) for t in(0,.2,.4,.6,.8,.97)],[.0017,.0026,.0024,.0019,.0014,.0009,.0004],6,4))
    for i in range(16): a=r.uniform(0,6.28); t=r.uniform(-.02,.06); o.append(tube('quill',[(0,-.092+t,.006),(.010*math.cos(a),-.094+t,.007+.006*math.sin(a)),(.019*math.cos(a+.4),-.100+t,.007+.011*math.sin(a+.4))],[.0007,.0006,.0001],3,2,caps=False))
    finish(id,o,size=1024,shelf=512,q=78,view=(-.9,-1.2,1.3),ao_dist=.02,ao=.4,cs=8)
def mill(id):
    A=only(SITEG+'turkey-trouble/assets/world.glb',['windmill','windmill_wheel']); g=metal('galv',(.46,.48,.48),.42,.4,5,m=.8,dark=.35); RED=paint('vane',(.46,.05,.035),.5,.7,(.40,.40,.39),.01,.2,3,dirt=.3); T=next(o for o in A if o.name.split('.')[0]=='windmill'); Wh=next(o for o in A if 'wheel' in o.name); c=centre_of(Wh); print('NOTE wheel at',tuple(c),'tower',tuple(centre_of(T)),[round(v,2) for v in T.dimensions]); [o.data.materials.clear() or o.data.materials.append(bpy.data.materials[rusty('galv2',(.42,.44,.44),.32,.45,.8,.75)]) for o in A]
    for o in A: move(o,Matrix.Identity(4)); weld(o,1e-4); shadeauto(o,35)
    # a new wheel: eighteen curved blades on two rings, painted tips; a tail with a red band
    bpy.data.objects.remove(Wh); y=c.y; o=[]
    def blades(k):
        for i in range(18):
            a=i/18*math.tau; e=.118; 
            for j in range(3):
                q=[]
                for r_,s_ in((.42,j),(1.25,j),(1.25,j+1),(.42,j+1)): w=e*(s_/3-.5)*2*(1.0 if r_>1 else .42); d=.10*(s_/3-.5)*2+.03*math.sin(math.pi*s_/3); q.append((r_*math.cos(a)-w*math.sin(a),d,r_*math.sin(a)+w*math.cos(a)))
                k.poly(q)
    b=O('galv2',blades,smooth=40); m=b.modifiers.new('s','SOLIDIFY'); m.thickness=.008; act(b); bpy.ops.object.modifier_apply(modifier='s'); o.append(b); t=O('vane',lambda k:[k.poly([(r_*math.cos(a)-w*math.sin(a),-.02+.10*w/.118-0*1,r_*math.sin(a)+w*math.cos(a)) for r_,w in((1.08,-.105),(1.262,-.120),(1.262,.120),(1.08,.105))]) for a in[i/18*math.tau for i in range(18)]],smooth=0) if 0 else None
    o.append(O('galv2',lambda k:([k.lathe([(R,.07),(R+.022,.07),(R+.022,.095),(R,.095),(R,.07)],0,0,0,36,'y') for R in(.62,1.12)],[k.cyl((0,.10,0),(1.12*math.cos(a),.085,1.12*math.sin(a)),.012,seg=5,caps=False) for a in[i/6*math.tau for i in range(6)]],k.lathe([(0,-.14),(.05,-.13),(.09,-.08),(.10,.0),(.10,.22),(0,.22)],0,0,0,14,'y'))))
    w=join(o,'wheel'); w.location=(c.x,y,c.z); bpy.context.view_layer.update(); T.name='tower'; print('NOTE mill',tris(T),tris(w)); finish(id,[T,w],size=2048,shelf=768,q=70,parts=True,view=(-.9,-1.5,.15),ao_dist=.3,ao=.5,cs=6)
def bunk(team):
    def g(id):
        c={'a':(.80,.19,.025),'b':(.012,.31,.65)}[team]; s=M_('vin'); n=s.noise(3,5); sc=s.ramp(s.noise(9,7,rough=.75),.56,.72,0,.4); s.put(s.mix(sc,c,(.30,.26,.20)),s.ramp(n,.3,.7,.28,.42),0,bump=s.noise(5,3),h=.02); s=image('band',TMP+'/bk_%s.png'%team,.36); M_('seam').put(tuple(q*.45 for q in c),.5,0); metal('steel',(.5,.5,.5),.4,.3,40); M_('valve').put((.03,.03,.03),.5,0); s=M_('splat'); s.put((.72,.80,.10) if team=='b' else (.75,.12,.45),.16,0); r=random.Random(3 if team=='a' else 8); o=[]
        def pillow(P,z0,z1,N=48,rows=14,bul=.05,sq=2,bx=1,by=1,cx=0,cy=0,rep=2):
            """an inflated drum: outline squareness sq, belly between the seams, soft top"""
            V_=[];F=[];U=[]; Z=[]
            for j in range(rows+1): t=j/rows; Z.append(t)
            for t in Z:
                e=1+bul*abs(math.sin(math.pi*t*3))**.7-.0; ed=min(1,(1-t)/.10,(t)/.05+.55); e*=.80+.20*math.sin(min(1,ed)*math.pi/2) if ed<1 else 1
                for i in range(N): a=i/N*math.tau; C,S=math.cos(a),math.sin(a); V_.append((cx+bx*e*math.copysign(abs(C)**(2/sq),C),cy+by*e*math.copysign(abs(S)**(2/sq),S),z0+(z1-z0)*t))
            k=K('p'); k.set(mat='band')
            for j in range(rows):
                for i in range(N): q=[j*N+i,j*N+(i+1)%N,(j+1)*N+(i+1)%N,(j+1)*N+i]; k.poly([V_[v] for v in q],uv=[(i/N*rep,Z[j]),((i+1)/N*rep,Z[j]),((i+1)/N*rep,Z[j+1]),(i/N*rep,Z[j+1])],away=(cx,cy,(z0+z1)/2),smooth=True)
            w=k.build(); o.append(w); o.append(O('vin',lambda k:(k.poly([V_[rows*N+i] for i in range(N)],toward=(cx,cy,99)),),smooth=0)); top=[Vector(V_[rows*N+i]) for i in range(0,N)]; o.append(tube('seam',[tuple(p) for p in top[::2]],.016,5,1,closed=True)); return V_
        pillow(0,0,1.45,bx=.52,by=.52,cx=-1.45,cy=.1,N=40); pillow(0,0,1.15,bx=.85,by=.42,sq=6,cx=.05,cy=.25,N=48,bul=.035)
        # a wedge
        W=[(-.62,0),(.62,0),(.0,1.30)]; k=K('w'); k.set(mat='band'); M_x=1.55; D=.42; n=10
        for (x0,z0),(x1,z1) in((W[0],W[2]),(W[2],W[1])):
            for i in range(n):
                for j in range(6):
                    q=[]
                    for a,b in((i,j),(i+1,j),(i+1,j+1),(i,j+1)): u,v=a/n,b/6; nx,nz=(z1-z0),-(x1-x0); L=math.hypot(nx,nz); s_=1 if nx*(x0+x1)>=0 or 1 else -1; h=.055*math.sin(math.pi*u)*math.sin(math.pi*v); sg=1 if (nx*((x0+x1)/2)+nz*((z0+z1)/2-.43))>0 else -1; q.append(((M_x+x0+(x1-x0)*u+sg*nx/L*h,-D+2*D*v-.05,z0+(z1-z0)*u+sg*nz/L*h),((v if sg>0 else 1-v)*.5,(z0+(z1-z0)*u)/1.3)))
                    k.poly([e[0] for e in q],uv=[e[1] for e in q],away=(M_x,-.05,.42),smooth=True)
        o.append(k.build())
        for s_ in(1,-1):
            k=K('e'); k.set(mat='vin'); G_=8
            for i in range(G_):
                for j in range(3):
                    q=[]
                    for a,b in((i,j),(i+1,j),(i+1,j+1),(i,j+1)): u=a/G_; z=1.30*u; hw=.62*(1-u); x=-hw+2*hw*b/3; q.append((M_x+x,-.05+s_*(D+.05*math.sin(math.pi*min(1,u*1.0))*math.sin(math.pi*b/3)),z))
                    k.poly(q,toward=(M_x,s_*99,.5),smooth=True)
            o.append(k.build()); o.append(tube('seam',[(M_x+x,-.05+s_*D,z) for x,z in W],.016,5,1,closed=True))
        for x,y in((-1.45,-.46),(.05,-.20),(1.55,-.50)): o.append(O('valve',lambda k:k.lathe([(0,-.03),(.035,-.03),(.04,.0),(.04,.02)],x,y,.14,10,'y')))
        for x,y in((-2.05,-.3),(-.85,-.42),(.95,-.22),(2.2,-.4)): o.append(tube('steel',[(x,y,0),(x,y,.06),(x+.03,y,.07)],.008,5,1)); 
        # paint splats where balls landed
        for x,y,z,R,ax in((-1.30,-.435,.95,.055,8),(-1.62,-.415,.52,.045,-18),(.30,-.198,.70,.06,0),(-.32,-.196,.38,.045,0)):
            a=[]; m=18
            for i in range(m): t=i/m*math.tau; q=R*(1+.55*(r.random()**3)*(1 if i%2 else .2)); a.append(Vector((q*math.cos(t),0,q*math.sin(t)-(.03 if i==m*3//4 else 0))))
            q=O('splat',lambda k:[k.poly([Vector((0,-.012,0)),a[i],a[(i+1)%m]],toward=(0,-9,0)) for i in range(m)],smooth=60); move(q,T_(x,y-.012,z)@Rz(ax)); o.append(q)
        finish(id,o,size=1024,shelf=512,q=74,view=(-.5,-1.5,.5),ao_dist=.25,ao=.55,boost={'band':1.3},cs=8)
    return g
def kit(id):
    """vest and mask on a stand, the marker resting on its pegs"""
    c=(.78,.18,.025); s=M_('vest'); g=s.n('RGBToBW',{0:s.pic(KT+'hessian_230.webp',9)}).outputs[0]; q=s.math('MULTIPLY',s.n('SeparateXYZ',{0:s.pos()}).outputs[2],math.tau/.062); qs=s.math('POWER',s.math('ABSOLUTE',s.math('SINE',s.math('MULTIPLY',q,.5))),.35); cc=s.mix(1,s.mix(1,c,s.ramp(g,.2,.7,.80,1.10),'MULTIPLY'),s.ramp(qs,.2,.9,.55,1.05),'MULTIPLY'); s.put(cc,.75,0,bump=qs,h=.008); cloth('strap',(.022,.023,.026),scale=12,h=.5); paint('blk',(.020,.021,.024),.42,.4,(.16,.16,.17),.0015,.1,60); s=M_('lens'); s.put(s.mix(s.ramp(s.noise(4,3),.35,.65),(.22,.09,.02),(.05,.03,.10)),.04,.55); metal('steel',(.62,.63,.65),.25,.3,60); M_('hop').put(tuple(q*.9 for q in c),.12,0); wood('stand',(1,.75,.5),3,.45,gain=1.6); metal('tank',(.16,.17,.18),.3,.2,30,m=.6); o=[]
    o.append(O('stand',lambda k:(k.lathe([(0,0),(.21,0),(.215,.012),(.21,.028),(.05,.036),(.022,.05),(.019,.12),(.019,1.02),(0,1.02)],seg=24)))); 
    # vest: a shaped shell open at the sides, front and back panels
    n=36; P=[(.200,.150,.62),(.207,.152,.70),(.213,.150,.80),(.224,.150,.90),(.232,.146,.98),(.228,.138,1.06),(.205,.122,1.13)]; V_=[];F=[]
    for a,b,z in P:
        for i in range(n): t=i/n*math.tau; C,S=math.cos(t),math.sin(t); V_.append((a*math.copysign(abs(C)**.82,C),b*math.copysign(abs(S)**.86,S),z))
    for j in range(len(P)-1):
        for i in range(n):
            t=(i+.5)/n*math.tau
            if j>=3 and abs(math.sin(t))<.42+.10*(j-3): continue
            F.append((j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n,(j+1)*n+i))
    me=bpy.data.meshes.new('v'); me.from_pydata(V_,[],F); me.uv_layers.new(name='uv'); me.materials.append(bpy.data.materials['vest']); q=bpy.data.objects.new('v',me); bpy.context.scene.collection.objects.link(q); bm=bmesh.new(); bm.from_mesh(me); bmesh.ops.delete(bm,geom=[v for v in bm.verts if not v.link_faces],context='VERTS'); bmesh.ops.recalc_face_normals(bm,faces=bm.faces); bm.to_mesh(me); bm.free(); d=q.modifiers.new('sd','SUBSURF'); d.levels=1; d=q.modifiers.new('s','SOLIDIFY'); d.thickness=.022; d.offset=1; act(q); [bpy.ops.object.modifier_apply(modifier=m) for m in('sd','s')]; [setattr(p,'use_smooth',True) for p in q.data.polygons]; o.append(q)
    for s_ in(1,-1):
        o.append(strip('strap',[(s_*.115,-.135,1.06),(s_*.125,-.110,1.135),(s_*.120,.0,1.185),(s_*.125,.105,1.135),(s_*.115,.135,1.06)],[(1,0,0)]*5,.062,.010,4)); [o.append(strip('strap',[(s_*.150,-.150,z),(s_*.232,-.075,z),(s_*.245,0,z),(s_*.232,.075,z),(s_*.150,.150,z)],[(0,0,1)]*5,.032,.007,3)) for z in(.70,.80)]; o.append(O('blk',lambda k:[k.box(s_*.240,-.045,z-.018,.016,.045,.036,.004) for z in(.70,.80)],smooth=0))
        for i in range(2): o.append(tube('hop',[(s_*.105,-.180,.665+.0*i),(s_*.105,-.180,.775)],.0,6,1)) if 0 else None
        o.append(O('strap',lambda k:k.box(s_*.095,-.183,.64,.115,.045,.135,.012),smooth=0)); o.append(O('blk',lambda k:k.box(s_*.095,-.186,.745,.120,.052,.036,.008),smooth=0))
    # mask on a head block
    H=1.30; o.append(ball('stand',(0,.02,H),(.074,.088,.108),18,12)); m=loft('blk',[(-.02,H-.03,.082,.085),(.045,H-.028,.084,.092),(.088,H-.035,.074,.088),(.118,H-.050,.052,.066),(.132,H-.062,.030,.040)],n=18,sub=2); o.append(m)
    q=O('lens',lambda k:[k.poly([((.079+.006*b0)*math.sin(a),-(.080+.045*math.cos(a)-.010),H+.012+z0) for a,z0,b0 in((a0,-.030,0),(a1,-.030,0),(a1,.045,1),(a0,.045,1))],away=(0,.1,H),smooth=True) for a0,a1 in[(-1.25+2.5*i/12,-1.25+2.5*(i+1)/12) for i in range(12)]]); o.append(q); fr=[((.081)*math.sin(a),-(.074+.045*math.cos(a)),H+.012+z) for z,A in((-.033,[-1.3+2.6*i/10 for i in range(11)]),(.048,[1.3-2.6*i/10 for i in range(11)])) for a in A]; o.append(tube('blk',fr,.0075,6,1,closed=True))
    o.append(O('blk',lambda k:[k.box(x,-.128+abs(x)*.35,H-.088+j*.016,.020,.012,.006,.001) for x in(-.034,0,.034) for j in range(3)],smooth=0)); o.append(strip('strap',[(.080,-.03,H+.02),(.088,.05,H+.022),(.052,.118,H+.02),(0,.128,H+.02),(-.052,.118,H+.02),(-.088,.05,H+.022),(-.080,-.03,H+.02)],[(0,0,1)]*7,.036,.004,3)); o.append(O('hop',lambda k:k.box(0,-.098,H+.062,.115,.035,.012,.004),smooth=0))
    # the marker, held in front on two pegs, muzzle to the left
    mk=[O('blk',lambda k:(k.box(0,0,0,.26,.036,.062,.007),k.box(.045,0,-.012,.13,.030,.014,.004),k.cyl((-.13,0,.040),(-.245,0,.040),.0155,.0145,seg=14),k.box(-.075,0,-.075,.034,.030,.080,.008),k.lathe([(.0,.062),(.026,.062),(.026,.082),(.020,.088)],.01,0,0,12)),.0,smooth=30),O('steel',lambda k:(k.cyl((-.245,0,.040),(-.46,0,.040),.0125,seg=14),k.lathe([(.0145,-.46),(.0165,-.455),(.0165,-.432),(.0145,-.428)],0,0,.040,14,'x'),[k.cyl((-.27-.022*i,-.0135,.040),(-.27-.022*i,.0135,.040),.003,seg=5) for i in range(7)],k.cyl((.128,0,.012),(.150,0,.012),.013,seg=10)))]
    gp=O('blk',lambda k:k.box(0,0,-.115,.036,.032,.118,.009),smooth=0); move(gp,T_(.070,0,.004)@Ry(-16)); mk.append(gp); mk.append(tube('blk',[(.044,0,-.010),(.020,0,-.030),(.024,0,-.062),(.060,0,-.066)],.0042,5,3)); mk.append(tube('steel',[(.036,0,-.012),(.030,0,-.030),(.038,0,-.046)],.0038,5,2)); mk.append(ball('hop',(.015,0,.142),(.078,.044,.058),20,12)); mk.append(O('blk',lambda k:k.lathe([(.030,.0),(.032,.008),(.024,.014),(0,.016)],.045,0,.186,12))); t=O('tank',lambda k:k.lathe([(0,0),(.022,.002),(.034,.016),(.036,.04),(.036,.150),(.030,.172),(.014,.184),(.012,.205)],0,0,0,18)); move(t,T_(.335,0,.000)@Ry(-90)@T_(0,0,0)); mk.append(t)
    move(mk,T_(.05,-.265,.93)@Rx(8)); o+=mk; o.append(O('stand',lambda k:([k.cyl((x,-.13,z),(x,-.285,z+.004),.009,seg=8) for x,z in((-.06,.918),(.155,.898))])))
    print('NOTE kit',sum(tris(q) for q in o)); finish(id,o,size=1024,shelf=768,q=72,tris_max=9000,view=(-.6,-1.5,.3),ao_dist=.08,ao=.55,cs=8)
if __name__=='__main__': run({'tree-toy-rocket':rocket,'tree-toy-boat':boat,'tree-toy-blocks':blocks,'tree-toy-doll':doll,'tree-sled':sled,'tree-sled-flags':flags,'turkey-feather':feather,'turkey-farm-windmill':mill,'arena-bunkers-orange':bunk('a'),'arena-bunkers-blue':bunk('b'),'arena-kit':kit})
