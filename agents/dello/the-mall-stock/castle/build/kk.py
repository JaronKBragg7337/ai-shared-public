# The castle aisle's own kit, on top of rk.py: boards with grain along their length and their own shade, staves, turned things that wobble, cloth, flames, coals.
# The sizes come from the Kingdom's own pieces (Projects/kingdom/blender/kit.py); this puts the wood, iron, stone and cloth on and gives them real edges.
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from w_common import *
import random
from mathutils import noise as NZ
KD='C:/Users/lilli/Projects/kingdom/'; TX=KD+'game/assets/tex/'; RT=TEXDIR; MADE=TMP+'/made/'; os.makedirs(MADE,exist_ok=True)
LAB='C:/Users/lilli/Projects/heartbeat-observatory/lab/kingdom/assets/'
# picture, metres per tile, quarter turn (grain must run along v), tint, roughness, metal, how much the picture moves the roughness, how much of the picture shows (rest = its average)
PIC={'oak':(RT+'oak.webp',1.2,0,(.74,.585,.435),.66,0,.25,1),'timber':(TX+'rough_wood.webp',1.3,0,(1.25,.92,.66),.82,0,.2,1),'planks':(TX+'old_planks_02.webp',1.7,0,(1.25,1.0,.76),.75,0,.2,1),
 'dwood':(TX+'dark_wood.webp',1.1,1,(.62,.50,.42),.5,0,.3,1),'iron':(TX+'rusty_metal_04.webp',.8,0,(.42,.40,.39),.5,.55,.35,.55),
 'velvet':(TX+'velour_velvet.webp',.5,0,(1.4,1.4,1.4),.95,0,0,1),'cloth':(TX+'rough_linen.webp',.35,0,(1.5,1.46,1.38),.93,0,0,1),'hessian':(TX+'hessian_230.webp',.42,0,(1.25,1.12,.95),.93,0,0,1),
 'leather':(TX+'brown_leather.webp',.5,0,(1.1,1.0,.95),.55,0,.2,1),'fur':(TX+'curly_teddy_natural.webp',.4,0,(.9,.85,.76),1,0,0,1),
 'blocks':(TX+'rock_tile_floor.webp',2.0,0,(1.25,1.14,.98),.9,0,.1,1),'rubble':(TX+'medieval_blocks_05.webp',2.2,0,(.8,.76,.70),.92,0,.1,1),'lime':(TX+'lime.jpg',1.6,0,(.86,.82,.74),.95,0,0,1),
 'straw':(TX+'thatch_roof_angled.webp',1.1,0,(3.3,2.55,1.25),.95,0,0,1),'rushes':(TX+'rushes.webp',1.0,0,(1,1,.8),.95,0,0,1),'bark':(RT+'bark.webp',1.1,0,(.9,.8,.7),.95,0,0,1),'logend':(RT+'logend.webp',1,0,(.9,.8,.66),.85,0,0,1),
 'wicker':(MADE+'wicker.png',.16,0,(1,1,1),.8,0,.2,1),'estate':(TX+'estate.jpg',1,0,(1,1,1),.9,0,0,1),'arms':(TX+'banner_arms.jpg',1,0,(1,1,1),.55,0,0,1),'mud':(TX+'brown_mud_dry.webp',2.0,0,(.8,.7,.6),.97,0,0,1),
 'pile':(TX+'pile.jpg',.21,0,(1.5,1.5,1.46),.42,1,0,1),'chequer':(TX+'chequer.jpg',1,0,(1.3,1.25,1.2),.93,0,0,1),'soil':(TX+'brown_mud_dry.webp',.9,0,(1.1,1.0,.92),1,0,0,1),'plait':(MADE+'plait.png',.22,0,(1,1,1),.9,0,0,1),'daub':(TX+'clay_plaster.webp',2.0,0,(1.3,1.2,1.05),.95,0,0,1),'writing':(MADE+'writing.png',1,0,(1,1,1),.9,0,0,1),'coin':(TX+'coin.jpg',1,0,(1,1,1),.35,1,0,1)}
# plain stuff with a little life in it: noise size (per metre), amount, roughness, metal, second colour factor
STUFF={'clay':(18,.22,.62,0),'glaze':(14,.35,.22,0),'bread':(26,.42,.85,0),'cheese':(22,.16,.6,0),'meat':(20,.45,.5,0),'wax':(30,.07,.45,0),'parch':(16,.14,.9,0),'gilt':(22,.12,.3,1),'pewter':(26,.18,.34,.9),'steel':(24,.22,.36,.92),
 'horn':(30,.3,.4,0),'rope':(160,.35,.95,0),'grain':(260,.75,.9,0),'stone':(34,.24,.9,0),'soot':(12,.4,.98,0),'greens':(24,.5,.7,0),'water':(3,.1,.05,0),'plain':(12,.1,.7,0)}
def _n(nt,t,**kw):
    n=nt.nodes.new(t)
    for k,v in kw.items(): setattr(n,k,v)
    return n
def _mul(nt,a,b):
    x=_n(nt,'ShaderNodeMix',data_type='RGBA',blend_type='MULTIPLY',clamp_result=False); x.inputs[0].default_value=1
    for q,s in ((a,6),(b,7)):
        if hasattr(q,'links') or hasattr(q,'is_output'): nt.links.new(q,x.inputs[s])
        else: x.inputs[s].default_value=(*q[:3],1)
    return x.outputs[2]
_avg={}
def avg(p):
    if p not in _avg: im=bpy.data.images.load(p,check_existing=True); a=np.array(im.pixels[:],np.float32).reshape(-1,4)[::37,:3]; a=np.where(a<=.04045,a/12.92,((a+.055)/1.055)**2.4); _avg[p]=tuple(float(v) for v in a.mean(0))
    return _avg[p]
def kk_mats():
    for m in list(bpy.data.materials):
        n=m.name.split('.')[0]
        if m.get('kk') or not(n in PIC or n in STUFF or n in('flame','coal')): continue
        m['kk']=1; m['done']=1; m.use_nodes=True; nt=m.node_tree; nt.nodes.clear(); out=_n(nt,'ShaderNodeOutputMaterial'); b=_n(nt,'ShaderNodeBsdfPrincipled'); nt.links.new(b.outputs[0],out.inputs[0]); v=_n(nt,'ShaderNodeVertexColor',layer_name='c')
        if n=='flame':
            nt.links.new(v.outputs[0],b.inputs['Emission Color']); b.inputs['Emission Strength'].default_value=1; nt.links.new(_mul(nt,v.outputs[0],(.5,.5,.5)),b.inputs['Base Color']); b.inputs['Roughness'].default_value=1; continue
        tc=_n(nt,'ShaderNodeTexCoord')
        if n=='coal':
            z=_n(nt,'ShaderNodeTexNoise'); z.inputs['Scale'].default_value=16; z.inputs['Detail'].default_value=5; nt.links.new(tc.outputs['Object'],z.inputs[0]); r=_n(nt,'ShaderNodeValToRGB'); nt.links.new(z.outputs[0],r.inputs[0]); e=r.color_ramp.elements; e[0].position=.36; e[0].color=(1,.52,.10,1); e[1].position=.60; e[1].color=(.012,.004,.002,1); q=e.new(.48); q.color=(.85,.13,.012,1)
            nt.links.new(_mul(nt,r.outputs[0],v.outputs[0]),b.inputs['Emission Color']); b.inputs['Emission Strength'].default_value=1; b.inputs['Base Color'].default_value=(.075,.066,.060,1); b.inputs['Roughness'].default_value=.95; continue
        if n in PIC:
            p,tile,turn_,tint,ro,me,rv,show=PIC[n]; t=_n(nt,'ShaderNodeTexImage'); t.image=bpy.data.images.load(p,check_existing=True); u=_n(nt,'ShaderNodeUVMap',uv_map='uv'); mp=_n(nt,'ShaderNodeMapping'); mp.inputs['Rotation'].default_value=(0,0,math.pi/2 if turn_ else 0); nt.links.new(u.outputs[0],mp.inputs[0]); nt.links.new(mp.outputs[0],t.inputs[0]); c=t.outputs[0]
            if show<1: x=_n(nt,'ShaderNodeMix',data_type='RGBA'); x.inputs[0].default_value=show; x.inputs[6].default_value=(*avg(p),1); nt.links.new(c,x.inputs[7]); c=x.outputs[2]
            nt.links.new(_mul(nt,_mul(nt,c,tint),v.outputs[0]),b.inputs['Base Color']); b.inputs['Metallic'].default_value=me
            if rv:
                g=_n(nt,'ShaderNodeRGBToBW'); nt.links.new(t.outputs[0],g.inputs[0]); k=_n(nt,'ShaderNodeMapRange'); a=sum(avg(p))/3; k.inputs[1].default_value=a*.5; k.inputs[2].default_value=a*1.7; k.inputs[3].default_value=min(1,ro+rv*.5); k.inputs[4].default_value=max(.05,ro-rv*.5); nt.links.new(g.outputs[0],k.inputs[0]); nt.links.new(k.outputs[0],b.inputs['Roughness'])
            else: b.inputs['Roughness'].default_value=ro
        else:
            sc,am,ro,me=STUFF[n]; z=_n(nt,'ShaderNodeTexNoise'); z.inputs['Scale'].default_value=sc; z.inputs['Detail'].default_value=6; z.inputs['Roughness'].default_value=.62; nt.links.new(tc.outputs['Object'],z.inputs[0])
            k=_n(nt,'ShaderNodeMapRange'); k.inputs[1].default_value=.28; k.inputs[2].default_value=.72; k.inputs[3].default_value=1-am; k.inputs[4].default_value=1+am; nt.links.new(z.outputs[0],k.inputs[0]); nt.links.new(_mul(nt,v.outputs[0],k.outputs[0]),b.inputs['Base Color']); b.inputs['Metallic'].default_value=me
            q=_n(nt,'ShaderNodeMapRange'); q.inputs[1].default_value=.3; q.inputs[2].default_value=.7; q.inputs[3].default_value=min(1,ro+.10); q.inputs[4].default_value=max(.04,ro-.08); nt.links.new(z.outputs[0],q.inputs[0]); nt.links.new(q.outputs[0],b.inputs['Roughness'])
for n_,(p_,t_,*_) in PIC.items(): TILE[n_]=t_
class C(K):
    """round and soft things go in the object itself; boards and stones go in .B so their edges can be softened on their own"""
    def __init__(s,name,seed=1): super().__init__(name); s.B=K(name+'_b'); s.B.stack=s.stack; s.R=random.Random(seed); s.FL=[]
    def m(s,mat,tint=(1,1,1),var=0): q=1+s.R.uniform(-var,var); s.tex(mat,tuple(v*q for v in tint)); s.B.tex(mat,tuple(v*q for v in tint)); return s
    def board(s,a,b,w,h,mat='oak',up=(0,0,1),ch=.004,tint=(1,1,1),var=.13,wob=.0,skip='',taper=1,endtint=.62):
        """a sawn piece from a to b, w across and h along 'up', grain along it, small chamfer on every edge. skip: any of t(op) b(ottom) 0 1 (ends) l r"""
        k=s.B; R=s.R; a=Vector(a); b=Vector(b); d=b-a; L=d.length; d/=L; sd=d.cross(Vector(up)); sd=(d.cross(Vector((1,0,0))) if sd.length<1e-5 else sd).normalized(); u=sd.cross(d); t=TILE.get(mat,1); q=1+R.uniform(-var,var); warm=R.uniform(-.03,.03); col=tuple(v*q*(1+warm*(1-i)) for i,v in enumerate(tint)); o=R.random()*3; ov=R.random()*3
        ch=min(ch,w*.3,h*.3,L*.3); H=lambda w_,h_:[(-w_+ch,-h_),(w_-ch,-h_),(w_,-h_+ch),(w_,h_-ch),(w_-ch,h_),(-w_+ch,h_),(-w_,h_-ch),(-w_,-h_+ch)]
        J=[(R.uniform(-wob,wob),R.uniform(-wob,wob)) for _ in range(8)]; c=(a+b)/2
        def ring(p,f,ins,j): return [p+sd*(x*f+J[(i//2+j*4)%8][0]*(1 if wob else 0))*(1-ins/(w/2))+u*(y*f+J[(i//2+j*4)%8][1])*(1-ins/(h/2)) for i,(x,y) in enumerate(H(w/2,h/2))]
        r0=ring(a+d*ch,1,0,0); r1=ring(b-d*ch,taper,0,1); e0=ring(a,1,ch,0); e1=ring(b,taper,ch,1); P=[0]
        for i in range(8): x0,y0=H(w/2,h/2)[i]; x1,y1=H(w/2,h/2)[(i+1)%8]; P.append(P[-1]+math.hypot(x1-x0,y1-y0))
        nm=['b','','r','','t','','l','']
        k.tex(mat,col)
        for i in range(8):
            if nm[i] and nm[i] in skip: continue
            j=(i+1)%8; uu=(o+P[i]/t,o+P[i+1]/t); k.poly([r0[i],r0[j],r1[j],r1[i]],uv=[(uu[0],ov),(uu[1],ov),(uu[1],ov+L/t),(uu[0],ov+L/t)],away=c)
        for g,(r,e) in enumerate(((r0,e0),(r1,e1))):
            if str(g) in skip: continue
            k.tex(mat,tuple(v*(1+endtint)/2 for v in col))
            for i in range(8): j=(i+1)%8; k.poly([r[i],r[j],e[j],e[i]],uv=[(o+P[i]/t,ov),(o+P[i+1]/t,ov),(o+P[i+1]/t,ov+ch/t),(o+P[i]/t,ov+ch/t)],away=c)
            k.tex(mat,tuple(v*endtint for v in col)); k.poly(e,uv=[(o+x/t,ov+y/t*.25) for x,y in H(w/2,h/2)],away=c)
        return s
    def slab(s,x,y,z,sx,sy,sz,mat='oak',grain=None,**kw):
        """a board by its box: centre x,y, bottom z; grain along the longest side unless told"""
        g=grain or 'xyz'[max(range(3),key=lambda i:(sx,sy,sz)[i])]
        if g=='x': return s.board((x-sx/2,y,z+sz/2),(x+sx/2,y,z+sz/2),sy,sz,mat,(0,0,1),**kw)
        if g=='y': return s.board((x,y-sy/2,z+sz/2),(x,y+sy/2,z+sz/2),sx,sz,mat,(0,0,1),**kw)
        return s.board((x,y,z),(x,y,z+sz),sx,sy,mat,(0,1,0),**kw)
    def planks(s,x,y,z,sx,sy,sz,n,mat='oak',run='x',gap=.003,**kw):
        """n boards side by side filling a box; run = which way they run; they lie across the next widest side"""
        D={'x':sx,'y':sy,'z':sz}; o=[q for q in 'xyz' if q!=run]; ac=max(o,key=lambda q:D[q]); w=D[ac]/n
        for i in range(n):
            f=-D[ac]/2+w*(i+.5); S=dict(D); S[ac]=w-gap; X,Y,Z=x,y,z
            if ac=='x': X+=f
            if ac=='y': Y+=f
            if ac=='z': Z+=f+D['z']/2-w/2+gap/2
            s.slab(X,Y,Z,S['x'],S['y'],S['z'],mat,run,**kw)
        return s
    def rev(s,prof,x=0,y=0,z=0,seg=24,f=None,mat=None,smooth=True,col=None,a0=0,squash=1,caps=False):
        """turned on a wheel; prof goes bottom centre, out, up, in. f(angle,share of the way) bends the radius"""
        if mat: s.tex(mat,col or (1,1,1))
        t=TILE.get(s.mat,1); n=len(prof); L=[0]
        for (r0,h0),(r1,h1) in zip(prof,prof[1:]): L.append(L[-1]+math.hypot(r1-r0,h1-h0))
        T=L[-1]; RM=max(p[0] for p in prof); rep=max(1,round(RM*math.tau/t)) if TILE.get(s.mat) else 1
        def P(i,j):
            a=a0+j/seg*math.tau; r,h=prof[i]; w=f(a,L[i]/T) if f else 1
            if isinstance(w,tuple): dz=w[1]; w=w[0]
            else: dz=0
            return (x+math.cos(a)*r*w,y+math.sin(a)*r*w*squash,z+h+(dz if r>1e-6 else 0))
        for i in range(n-1):
            for j in range(seg):
                q=[P(i,j),P(i,j+1),P(i+1,j+1),P(i+1,j)]; uv=[(j/seg*rep,L[i]/t),((j+1)/seg*rep,L[i]/t),((j+1)/seg*rep,L[i+1]/t),(j/seg*rep,L[i+1]/t)]
                if prof[i][0]<1e-6: q=q[1:]; uv=uv[1:]
                elif prof[i+1][0]<1e-6: q=q[:3]; uv=uv[:3]
                s.poly(q,uv=uv,smooth=smooth)
        return s
    def staves(s,prof,n,mat='oak',x=0,y=0,z=0,seam=.0035,tint=(1,1,1),var=.16,inside=None):
        """a coopered wall: every stave its own piece of wood, a dark seam between. prof = outside, bottom to top; inside = thickness, or None"""
        t=TILE.get(mat,1); R=s.R; L=[0]
        for (r0,h0),(r1,h1) in zip(prof,prof[1:]): L.append(L[-1]+math.hypot(r1-r0,h1-h0))
        s.nst=n; p=lambda r,a,h:(x+math.cos(a)*r,y+math.sin(a)*r,z+h); rows=[(prof,1)]
        if inside: rows.append(([(r-inside,h) for r,h in prof],-1))
        for i in range(n):
            a0,a1=i/n*math.tau,(i+1)/n*math.tau; am=(a0+a1)/2; q=1+R.uniform(-var,var); w=R.uniform(-.04,.04); col=(tint[0]*q*(1+w),tint[1]*q,tint[2]*q*(1-w)); o,ov=R.random()*3,R.random()*3
            for pr,sg in rows:
                for k,((r0,h0),(r1,h1)) in enumerate(zip(pr,pr[1:])):
                    e=seam/max(r0,.01); A=[(a0+e/2,0),(am,.0015),(a1-e/2,0)]; s.tex(mat,col)
                    for (b0,d0),(b1,d1) in zip(A,A[1:]):
                        P=[p(r0+d0*sg,b0,h0),p(r0+d1*sg,b1,h0),p(r1+d1*sg,b1,h1),p(r1+d0*sg,b0,h1)]; uv=[(o+(b0-a0)*r0/t,ov+L[k]/t),(o+(b1-a0)*r0/t,ov+L[k]/t),(o+(b1-a0)*r0/t,ov+L[k+1]/t),(o+(b0-a0)*r0/t,ov+L[k+1]/t)]; s.poly(P if sg>0 else P[::-1],uv=uv if sg>0 else uv[::-1],smooth=True)
                    s.tex(mat,tuple(v*.22 for v in col)); g=.0025*sg; b0,b1=a1-e/2,a1+e/2; P=[p(r0-g,b0,h0),p(r0-g,b1,h0),p(r1-g,b1,h1),p(r1-g,b0,h1)]; P=[p(r0,b0,h0),p(r0,b1,h0),p(r1,b1,h1),p(r1,b0,h1)]; s.poly(P if sg>0 else P[::-1],smooth=True)
            if inside:
                r,h=prof[-1]; s.tex(mat,tuple(v*.9 for v in col)); w_=(a1-a0)*r/t; s.poly([p(r,a0,h),p(r+.0015,am,h),p(r,a1,h),p(r-inside,a1,h),p(r-inside-.0015,am,h),p(r-inside,a0,h)],uv=[(o,ov),(o+w_/2,ov),(o+w_,ov),(o+w_,ov+inside/t),(o+w_/2,ov+inside/t),(o,ov+inside/t)])
        return s
    def hoop(s,r0,r1,z,w,x=0,y=0,zz=0,th=.004,seg=None,mat='iron',rivet=.6):
        seg=seg or getattr(s,'nst',18)*2; r0+=.0014; r1+=.0014; s.tex(mat); s.lathe([(r0,-w/2),(r0+th,-w/2+.002),(r1+th,w/2-.002),(r1,w/2)],x,y,zz+z,seg)
        if rivet:
            for d in (-.012,.012): a=rivet+d/r0*1.2; q=(r0+r1)/2+th; s.tex(mat,(1.5,1.45,1.4)); s.cyl((x+math.cos(a)*q,y+math.sin(a)*q,zz+z),(x+math.cos(a)*(q+.003),y+math.sin(a)*(q+.003),zz+z),.0055,.0035,seg=8)
        return s
    def head(s,r,z,n,mat='oak',x=0,y=0,tint=(1,1,1),var=.13,seg=36,th=.02,up=1,gap=.003):
        """a round lid or cask head made of n straight boards"""
        R=s.R; t=TILE.get(mat,1); w=2*r/n
        for i in range(n):
            l,h=-r+w*i+gap/2,-r+w*(i+1)-gap/2; q=1+R.uniform(-var,var); col=tuple(v*q for v in tint); o,ov=R.random()*3,R.random()*3; pts=[]
            top=[]; bot=[]; t0,t1=(math.acos(max(-1,min(1,q_/r))) for q_ in (l,h)); m=max(1,math.ceil((t0-t1)/(math.tau/seg)-1e-6))
            for j in range(m+1): a_=t0+(t1-t0)*j/m; X,Y=math.cos(a_)*r,math.sin(a_)*r; top.append((X,Y)); bot.append((X,-Y))
            ring=[p for k,p in enumerate(bot+top[::-1]) if k==0 or (abs(p[0]-(bot+top[::-1])[k-1][0])+abs(p[1]-(bot+top[::-1])[k-1][1]))>1e-5]
            s.tex(mat,col); s.poly([(x+a,y+b,z) for a,b in ring],uv=[(o+a/t,ov+b/t) for a,b in ring],toward=(x,y,z+99*up)); s.tex(mat,tuple(v*.6 for v in col))
            if i<n-1: s.tex(mat,tuple(v*.18 for v in col)); X=h+gap/2; Y=math.sqrt(max(r*r-X*X,0)); s.poly([(x+X-gap/2,y-Y,z-.001*up),(x+X+gap/2,y-Y,z-.001*up),(x+X+gap/2,y+Y,z-.001*up),(x+X-gap/2,y+Y,z-.001*up)],toward=(x,y,z+99*up))
        return s
    def grid(s,fn,nu,nv,mat=None,col=None,size=(1,1),smooth=True,flip=False,closed=False):
        """a cloth: fn(u,v) gives the point; size = real width and height for the weave"""
        cf=col if callable(col) else None       # col may be a function of (u,v): stripes, soot
        if mat: s.tex(mat,(1,1,1) if cf else col or (1,1,1))
        t=TILE.get(s.mat,1); P=[[Vector(fn(i/nu,j/nv)) for i in range(nu+1)] for j in range(nv+1)]
        for j in range(nv):
            for i in range(nu):
                q=[P[j][i],P[j][i+1],P[j+1][i+1],P[j+1][i]]; uv=[(i/nu*size[0]/t,j/nv*size[1]/t),((i+1)/nu*size[0]/t,j/nv*size[1]/t),((i+1)/nu*size[0]/t,(j+1)/nv*size[1]/t),(i/nu*size[0]/t,(j+1)/nv*size[1]/t)]
                k=[a for a in range(4) if (q[a]-q[a-1]).length>1e-6]
                if len(k)<3: continue
                if cf: s.tex(mat,cf((i+.5)/nu,(j+.5)/nv))
                q=[q[a] for a in k]; uv=[uv[a] for a in k]; s.poly(q[::-1] if flip else q,uv=uv[::-1] if flip else uv,smooth=smooth)
        return s
    def pipe(s,pts,r,seg=8,mat=None,col=None,caps=True,flat=1,twist=0):
        """one smooth tube through points (rope, handles, horns). r may be a list; flat squashes it across"""
        if mat: s.tex(mat,col or (1,1,1))
        P=[Vector(p) for p in pts]; n=len(P); Rr=r if isinstance(r,(list,tuple)) else [r]*n; t=TILE.get(s.mat,1); rings=[]; L=0; Ls=[]; x=None
        for i in range(n):
            d=(P[min(i+1,n-1)]-P[max(i-1,0)]).normalized()
            if x is None: x=d.cross(Vector((0,0,1))); x=(d.cross(Vector((1,0,0))) if x.length<1e-3 else x).normalized()
            x=(x-d*x.dot(d)).normalized(); y=d.cross(x); L+=(P[i]-P[i-1]).length if i else 0; Ls.append(L)
            rings.append([P[i]+(x*math.cos(k/seg*math.tau+twist*L)*flat+y*math.sin(k/seg*math.tau+twist*L))*Rr[i] for k in range(seg)])
        cc=max(1,round(math.tau*max(Rr)/t*1)) if s.mat in PIC else 1
        for i in range(n-1):
            for k in range(seg): j=(k+1)%seg; w=math.tau*max(Rr)/t/seg; s.poly([rings[i][k],rings[i][j],rings[i+1][j],rings[i+1][k]],uv=[(k*w,Ls[i]/t),((k+1)*w,Ls[i]/t),((k+1)*w,Ls[i+1]/t),(k*w,Ls[i+1]/t)],smooth=True)
        if caps: s.poly(rings[0][::-1]); s.poly(rings[-1])
        return s
    def ropes(s,pts,r,strands=3,turns=30,col=(.5,.38,.2),seg=6,sub=3):
        """a laid rope: the strands really wind round each other"""
        P=[Vector(p) for p in pts]; Q=[]; 
        for a,b in zip(P,P[1:]): Q+=[a.lerp(b,i/sub) for i in range(sub)]
        s.pipe(Q+[P[-1]],r,seg,'rope',col); return s
    def ball(s,x,y,z,r,sx=1,sy=1,sz=1,seg=12,rings=7,mat=None,col=None,lump=0,seed=0,cut=None):
        if mat: s.tex(mat,col or (1,1,1))
        lo=0 if cut is None else cut
        pr=[(math.sin(math.pi*(lo+(1-lo)*i/rings))*r,-math.cos(math.pi*(lo+(1-lo)*i/rings))*r*sz) for i in range(rings+1)]
        pr[-1]=(0,pr[-1][1])
        if lo==0: pr[0]=(0,pr[0][1])
        f=(lambda a,t:sx*(1+lump*NZ.noise(Vector((math.cos(a)*1.3+seed,math.sin(a)*1.3,t*2.6+seed*.7))))) if lump or sx!=1 else None
        return s.rev(pr,x,y,z,seg,f,squash=sy/sx)
    def flame(s,x,y,z,h=.06,w=None,lean=0):
        """a still flame: bright heart, orange tip"""
        w=w or h*.20; pr=[(0,0),(w*.62,h*.06),(w,h*.20),(w*.94,h*.34),(w*.66,h*.55),(w*.34,h*.76),(0,h)]; cs=[(.55,.30,.35),(1,.62,.22),(1,.86,.45),(1,.70,.22),(1,.42,.06),(.95,.22,.02)]; n=10
        for i in range(6):
            s.mat='flame'; s.c=(*cs[i],1)
            for j in range(n):
                P=lambda k,a:(x+math.cos(a)*pr[k][0]+lean*(pr[k][1]/h)**2*h,y+math.sin(a)*pr[k][0],z+pr[k][1]); a,b=j/n*math.tau,(j+1)/n*math.tau; q=[P(i,a),P(i,b),P(i+1,b),P(i+1,a)]
                if i==0: q=q[1:]
                if i==5: q=q[:3]
                s.poly(q,smooth=True)
        return s
    def candle(s,x,y,z,r,h,lit=True,seed=0,drips=3):
        """tallow candle: melted lip, drips, wick, flame"""
        T=h; w=lambda a,t:1+.02*math.sin(a*3+seed)+.012*math.sin(a*5+2+seed); s.rev([(r*1.05,0),(r,.02),(r*.985,T*.5),(r*.97,T-.02),(r*.95,T-.004),(r*.86,T),(r*.7,T-.004),(r*.35,T-.007),(0,T-.007)],x,y,z,20,w,'wax',col=(.88,.79,.58))
        for i in range(drips):
            a=.6+i*2.1+seed; l=h*(.28+.22*((i*7+seed*3)%3)/2); l=min(l,.12); X,Y=x+math.cos(a)*r*.985,y+math.sin(a)*r*.985; q=r*.15; s.pipe([(X,Y,z+T-l-.004),(X,Y,z+T-l+q),(X,Y,z+T-l*.5),(X*1+0,Y,z+T-.006)],[q*.5,q*1.25,q*.8,q*.7],7,'wax',(.90,.81,.61))
        s.pipe([(x,y,z+T-.009),(x,y,z+T+.004),(x+.0015,y,z+T+.010)],[.0014,.0012,.0010],6,'soot',(.03,.022,.018))
        if lit: s.flame(x+.001,y,z+T+.004,h=max(.034,min(r*2.6,.075)))
        return s
    def coals(s,x,y,z,r,n=26,size=.045,dome=.05):
        s.tex('coal',(1.25,1.1,1)); s.lathe([(r*.97,-size*.10),(r*.55,dome*.62),(0,dome*.80)],x,y,z,seg=22)      # the glow underneath, showing in the gaps
        for i in range(n):
            d=math.sqrt((i+.5)/n); a=i*2.399; q=size*s.R.uniform(.62,1.02); hot=s.R.choice((.05,.10,.16,.34,.8)); s.tex('coal',(hot,)*3); s.ball(x+math.cos(a)*d*(r-size*.7),y+math.sin(a)*d*(r-size*.7),z+dome*(1-d*d)+q*.2,q,1,s.R.uniform(.75,1),.72,seg=8,rings=5,mat='coal',col=(hot,)*3,lump=.55,seed=i*1.7)
        return s
    def nail(s,p,d,r=.007,col=(1.4,1.35,1.3)):
        p=Vector(p); d=Vector(d).normalized(); s.tex('iron',col); s.cyl(p,p+d*r*.45,r,r*.62,seg=8); return s
    def strap(s,a,b,w,up,th=.004,nails=3,mat='iron',r=.007,ends=True):
        a,b=Vector(a),Vector(b); u=Vector(up); s.board(a+u*th/2,b+u*th/2,w,th,mat,up,ch=.0012,var=.05)
        for i in range(nails): s.nail(a.lerp(b,(i+.5)/nails)+u*th,u,r)
        return s
    def done(s):
        kk=[]
        if s.f:
            o=s.build(); act(o); bpy.ops.object.shade_smooth_by_angle(angle=math.radians(42)); kk.append(o)
        if s.B.f:
            o=s.B.build(); [setattr(p,'use_smooth',True) for p in o.data.polygons]; w=o.modifiers.new('w','WEIGHTED_NORMAL'); w.weight=50; w.keep_sharp=True; kk.append(o)
        kk_mats(); rk_materials(); return kk
def curve(P,k=4):
    """a smooth line through a few points"""
    P=[Vector(p) for p in P]; Q=[P[0]*2-P[1]]+P+[P[-1]*2-P[-2]]; o=[]
    for i in range(1,len(Q)-2):
        a,b,c,d=Q[i-1:i+3]
        for j in range(k): t=j/k; o.append((b*2+(c-a)*t+(a*2-b*5+c*4-d)*t*t+(b*3-a-c*3+d)*t**3)*.5)
    return o+[P[-1]]
def pillow(c,x,y,z,sx,sy,sz,mat='cloth',col=(.80,.76,.66),rz=0,seed=0,n=10,flat=0,piping=None):
    """a stuffed cushion: corners drawn in, a few soft creases. flat: how much the underside is pressed flat"""
    with c.at(x,y,z,rz=rz):
        def f(sg):
            def g(u,v):
                a,b=u*2-1,v*2-1; e=max(0,(1-abs(a)**3.2)*(1-abs(b)**3.2)); h=e**.42; k=1+.10*(a*a*b*b)-.05*(a*a*(1-b*b)+b*b*(1-a*a)); cr=.06*NZ.noise(Vector((a*2.3+seed,b*2.3,sg)))+.05*math.sin((a*3+b*5)+seed)*(1-e); return (a*sx/2*k,b*sy/2*k,sz/2*(h*(1 if sg>0 else 1-flat)*sg+cr*e**.3))
            return g
        c.grid(f(1),n,n,mat,col,size=(sx,sy)); c.grid(f(-1),n,n,mat,col,size=(sx,sy),flip=True)
        if piping: P=[]; m=8; [P.append(f(1)(*q)) for q in [(i/m,0) for i in range(m)]+[(1,i/m) for i in range(m)]+[(1-i/m,1) for i in range(m)]+[(0,1-i/m) for i in range(m)]]; c.pipe(P+[P[0]],sz*.05,5,'plain',piping,caps=False)
def bedcover(c,x0,x1,y0,y1,z,drop,mat,col,puff=.05,seed=1,foot=True,nu=30,nv=20,out=.02,hem=None,fd=None):
    """a coverlet: over the top, round the edges, down both sides and the foot (the foot is at -y). (y1 = its upper edge)"""
    fd=drop if fd is None else fd; W=x1-x0; L=y1-y0; tot=W+2*drop; totv=L+(fd if foot else 0); R=.05
    def f(u,v):
        s=u*tot-drop; t=v*totv-(fd if foot else 0)      # s across, t along: below 0 hangs
        dx=max(0,-s,s-W); dy=max(0,-t); X=x0+min(max(s,0),W); Y=y0+max(t,0); sx=-1 if s<0 else 1; r=lambda d:(min(d,R*1.57)/ (R*1.57)); 
        a=min(1,min(max(s,0),W-min(s,W) if s<W else 0)/.25) if 0<s<W else 0; b=min(1,max(t,0)/.25); body=puff*(a*(2-a))*(b*(2-b))*(1+.35*NZ.noise(Vector((X*2.2,Y*2.2,seed))))
        n=NZ.noise(Vector((X*3+seed,Y*3,0)))
        ox=R*math.sin(min(dx/R,1.57)) if dx>0 else 0; oy=R*math.sin(min(dy/R,1.57)) if dy>0 else 0; dn=max(dx,dy); down=(R*(1-math.cos(min(dn/R,1.57)))+max(0,dn-R*1.57)) if dn>0 else 0
        fold=(.016*math.sin((Y if dx>=dy else X)*15+seed+2*n)+.010*math.sin((Y if dx>=dy else X)*31+seed))*min(1,dn/.18); cr=.0
        return (X+sx*(ox+(out*dn/max(drop,.01)+fold if dx>0 and dx>=dy else 0)),Y-(oy+(out*dn/max(drop,.01)+fold if dy>0 and dy>dx else 0)),z+body-down+.006*NZ.noise(Vector((X*9,Y*5,seed)))*(1 if dn==0 else 0))
    c.grid(f,nu,nv,mat,col,size=(tot,totv)); return f
def lozenges(c,f,us,vs,du,dv,col,lift=.004,mat='plain'):
    """little stitched diamonds on a cloth sheet f(u,v)"""
    for j,v in enumerate(vs):
        for i,u in enumerate(us):
            uu=u+(us[1]-us[0])/2*(j%2)
            if uu>1-du: continue
            P=[Vector(f(uu+a*du,v+b*dv)) for a,b in ((0,-1),(1,0),(0,1),(-1,0))]; no=(P[1]-P[0]).cross(P[2]-P[1]).normalized(); no=-no if no.z<-.2 else no; c.tex(mat,col); c.poly([p+no*lift for p in P],toward=(P[0]+P[2])/2+no*9)
def pleats(c,p,d,z0,z1,w,n=6,amp=.045,mat='velvet',col=(1,1,1),tie=None,wt=.35,seed=0,rows=14,per=8,wb=None):
    """a curtain hanging from p along direction d; tie = height where a cord pulls it in"""
    p=Vector(p); d=Vector(d).normalized(); o=Vector((-d.y,d.x,0)); wb=wb or w
    def at(t):
        z=z0+(z1-z0)*t
        if tie is None: return w+(wb-w)*(1-t),amp*(.75+.5*(1-t)),z
        q=(z-z0)/(tie-z0) if z<tie else (z1-z)/(z1-tie); e=(1-q) if z<tie else (1-q); k=e**3; W=(wb if z<tie else w)*(1-k)+w*wt*k; return W,amp*(1-.35*k),z
    def f(u,v):
        W,A,z=at(v); u2=u+.012*math.sin(v*5+seed+u*9); return p+d*(W*(u-.0))+o*(A*math.sin(u*n*math.tau+seed+.5*math.sin(v*3+seed))+.25*A*math.sin(u*n*2*math.tau+1))+Vector((0,0,z-p.z+(.012*math.sin(u*n*math.tau) if v==0 else 0)))
    c.grid(f,n*per,rows,mat,col,size=(w*1.8,z1-z0))
    if tie is not None:
        W,A,z=at((tie-z0)/(z1-z0)); m=p+d*W/2; return Vector((m.x,m.y,tie)),W/2,A
def wob(amt,seed=0,fz=1.6):
    """a hand-made wobble for rev()"""
    return lambda a,t:1+amt*NZ.noise(Vector((math.cos(a)*1.2+seed,math.sin(a)*1.2,t*fz+seed*.37)))
def small(id,obs,**kw): return finish(id,obs,**{**dict(size=512,shelf=256),**kw})
