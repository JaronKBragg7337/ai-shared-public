# The Road: winter hardwoods. Trunk and limbs grown by a small branching rule, fine twigs on see-through cards. All ours, CC0.
import sys,os,math,random; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import bpy,numpy as np; from rk import *; from mathutils import Vector,Matrix
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); OUT=ROOT+'/site/road/assets/props/'; TMP=os.environ['ROAD_TMP']; reset(); gpu(); OBJ=[]
def basis(d): x=d.cross(Vector((0,0,1))); x=(Vector((1,0,0)) if x.length<.05 else x).normalized(); return x,d.cross(x)
def limb(k,p,d,L,r0,r1,seg,steps,wob,rng,lift=0,flare=0):
    """a tapering, wandering tube; returns points along it"""
    pts=[(p.copy(),r0*(1+flare))]; q=p.copy(); d=d.normalized()
    for i in range(steps): d=(d+Vector((rng.gauss(0,wob),rng.gauss(0,wob),rng.gauss(0,wob)+lift))).normalized(); q=q+d*L/steps; f=(i+1)/steps; pts.append((q.copy(),r0+(r1-r0)*f))
    rings=[]
    for i,(c,r) in enumerate(pts):
        dd=((pts[min(i+1,len(pts)-1)][0]-pts[max(i-1,0)][0])).normalized(); x,y=basis(dd); rings.append([c+(x*math.cos(a/seg*math.tau)+y*math.sin(a/seg*math.tau))*r*(1+(.10*math.sin(a*2.1+i) if r>.12 else 0)) for a in range(seg)])
    v=0
    for i in range(len(pts)-1):
        l=(pts[i+1][0]-pts[i][0]).length; n=max(1,round(pts[0][1]*math.tau/1.1))
        for a in range(seg): b=(a+1)%seg; k.poly([rings[i][a],rings[i][b],rings[i+1][b],rings[i+1][a]],uv=[(a/seg*n,v/1.1),((a+1)/seg*n,v/1.1),((a+1)/seg*n,(v+l)/1.1),(a/seg*n,(v+l)/1.1)],away=(pts[i][0]+pts[i+1][0])/2,smooth=True)
        v+=l
    return pts,d
def card(k,p,d,L,rng,mat='twigs'):
    x,y=basis(d.normalized()); a=rng.uniform(0,math.pi); s=(x*math.cos(a)+y*math.sin(a))*L*.5; k.mat=mat; k.c=(1,1,1,1); k.poly([p-s,p+s,p+s+d.normalized()*L,p-s+d.normalized()*L],uv=[(0,0),(1,0),(1,1),(0,1)])
def crown(k,p,d,r,H,rng,n1=6,spread=.9,leaf=False,seg=6,base=0.0,tw=3.1,wide=1.0):
    k.tex('bark',(.80,.80,.82)); pts,dd=limb(k,p,d,H,r,r*.22,seg,6,.09,rng); tips=[]
    for i in range(n1):
        f=base+(1-base)*(i+.3)/n1; j=min(int(f*6),5); c=pts[j][0].lerp(pts[j+1][0],f*6-j); az=i*2.4+rng.uniform(-.4,.4); el=rng.uniform(.25,.75)*spread; b=Vector((math.cos(az)*math.cos(el),math.sin(az)*math.cos(el),math.sin(el))); L=H*(.72-.34*f)*rng.uniform(.8,1.15)*wide; rr=pts[j][1]*.55; k.tex('bark',(.80,.80,.82)); q,bd=limb(k,c,b,L,rr,rr*.22,5,4,.17,rng,.05); tips.append((q[-1][0],bd,L))
        for m in range(4):
            w=q[1+m%4][0]; a2=b.cross(Vector((0,0,1))); a2=(a2 if a2.length>.1 else Vector((1,0,0))).normalized()*(1 if m%2 else -1); d2=(bd*.6+a2*.75+Vector((0,0,rng.uniform(.05,.6)))).normalized(); L2=L*rng.uniform(.38,.55); k.tex('bark',(.78,.78,.80)); q2,b2=limb(k,w,d2,L2,rr*.42,rr*.10,3,2,.18,rng,.04); tips.append((q2[-1][0],b2,L2)); tips.append((q2[1][0],(b2+Vector((rng.uniform(-.5,.5),rng.uniform(-.5,.5),.3))),L2))
    tips.append((pts[-1][0],dd,H*.4)); tips.append((pts[-2][0],dd+Vector((.4,.3,0)),H*.4))
    for p_,d_,L_ in tips:
        for q in range(3): card(k,p_-d_.normalized()*tw*.38,d_+Vector((rng.uniform(-.35,.35),rng.uniform(-.35,.35),rng.uniform(-.1,.3))),tw*rng.uniform(.85,1.25),rng)
        if leaf and rng.random()<.75: card(k,p_-d_.normalized()*.4,d_,1.0,rng,'oakleaf')
    return pts
def out(k,**e): o=k.build(merge=False); OBJ.append(o); [o.__setitem__(a,b) for a,b in e.items()]; return o
# three standing kinds
for i,(H,r,cl,n,wide,sp) in enumerate(((23,.30,8.2,9,1.10,.8),(26,.25,11.5,8,.74,1.1),(18,.20,5.5,8,1.0,.8))):
    rng=random.Random(40+i); k=K('tree%d'%i); k.tex('bark',(1.0,.98,.95) if i!=1 else (.86,.87,.86)); pts,d=limb(k,Vector((0,0,-.3)),Vector((0,0,1)),cl+.3,r*1.12,r*.80,8,4,.012,rng,0,.35); crown(k,pts[-1][0],Vector((d.x,d.y,1)),r*.80,H-cl,rng,n,sp,seg=6,wide=wide); out(k)
rng=random.Random(77); k=K('sapling'); k.tex('bark',(1.25,1.22,1.2)); pts,d=limb(k,Vector((0,0,-.1)),Vector((0,0,1)),1.6,.045,.035,5,3,.03,rng); crown(k,pts[-1][0],Vector((0,0,1)),.035,3.2,rng,6,.5,leaf=True,seg=4,tw=1.0); out(k)
# the tree we follow: three 10 ft logs (3.2 m with trim), then the crown
R=[.36,.325,.295,.265]; rng=random.Random(7)
for i,n in enumerate('abc'):
    for bare in (0,1):
        k=K('log_%s%s'%(n,'_bare' if bare else '')); r0,r1=R[i]*(.955 if bare else 1),R[i+1]*(.955 if bare else 1); seg=16
        k.tex('oak',(1.02,.86,.62)) if bare else k.tex('bark',(1.0,.98,.95)); prev=None
        ring=lambda x,r,s:[Vector((x,math.cos(a/seg*math.tau)*r*(1+.03*math.sin(a*1.7+s)),math.sin(a/seg*math.tau)*r*(1+.03*math.sin(a*1.7+s)))) for a in range(seg)]
        for j in range(5):
            x=3.2*j/4; c=ring(x,r0+(r1-r0)*j/4,j*.5)
            if prev:
                for a in range(seg): b=(a+1)%seg; u=2/seg; k.poly([prev[a],prev[b],c[b],c[a]],uv=[(a*u,(x-.8)/1.1),((a+1)*u,(x-.8)/1.1),((a+1)*u,x/1.1),(a*u,x/1.1)],away=Vector((x-.4,0,0)),smooth=True)
            prev=c
        for x,r,s in ((0,r0,-1),(3.2,r1,1)): c=ring(x,r,0 if s<0 else 2); k.tex('logend'); k.poly(c,uv=[(.5+.49*math.cos(a/seg*math.tau),.5+.49*math.sin(a/seg*math.tau)) for a in range(seg)],away=(1.6,0,0))
        out(k)
rng=random.Random(11); k=K('crown'); crown(k,Vector((0,0,0)),Vector((.02,0,1)),R[3],13.5,rng,9,.8,seg=8,wide=1.12,tw=2.7); out(k)
k=K('stump'); k.tex('bark',(1,.98,.95)); k.lathe([(.56,-.25),(.46,.0),(.40,.18),(.37,.34)],seg=16); k.tex('logend'); k.poly([(.372*math.cos(a/16*math.tau),.372*math.sin(a/16*math.tau),.34) for a in range(16)],uv=[(.5+.49*math.cos(a/16*math.tau),.5+.49*math.sin(a/16*math.tau)) for a in range(16)],toward=(0,0,9)); k.tex('roughwood',(1.5,1.2,.8)); k.box(.0,0,.335,.07,.58,.05); k.set((.02,.16,.62),.6); k.box(-.44,0,.02,.02,.14,.16); out(k)
# undergrowth, a brush pile, one board, one pack of boards on stickers
k=K('brush'); rng=random.Random(3); k.tex('bark',(.8,.78,.76))
for i in range(16): a=rng.uniform(0,6.28); limb(k,Vector((rng.uniform(-1.6,1.6),rng.uniform(-1.1,1.1),.1)),Vector((math.cos(a),math.sin(a),rng.uniform(.05,.35))),rng.uniform(1.2,2.6),.045,.015,4,2,.1,rng)
for i in range(9): a=rng.uniform(0,6.28); card(k,Vector((rng.uniform(-1.4,1.4),rng.uniform(-1,1),.15)),Vector((math.cos(a),math.sin(a),.35)),1.7,rng)
out(k)
print('TREES',{o.name:(sum(len(p.vertices)-2 for p in o.data.polygons),[m.name for m in o.data.materials]) for o in OBJ})
export(OUT+'trees.glb',OBJ)
# far trees: a picture of each standing tree on nothing
exec(open(os.path.dirname(os.path.abspath(__file__))+'/preview.py').read()); pv_mats()
for n in ('twigs','oakleaf'):
    m=bpy.data.materials[n]; nt=m.node_tree; t=next(x for x in nt.nodes if x.type=='TEX_IMAGE'); b=next(x for x in nt.nodes if x.type=='BSDF_PRINCIPLED'); nt.links.new(t.outputs[1],b.inputs['Alpha'])
pv_scene(512,512,24); sc=bpy.context.scene; sc.cycles.transparent_max_bounces=96; sc.render.film_transparent=True; sc.view_settings.view_transform='Standard'; sc.view_settings.exposure=-1.1
for o in OBJ: o.hide_render=True
pv_cam((0,-60,0),(0,0,0)); c=sc.camera; c.data.type='ORTHO'
for i in range(3):
    o=bpy.data.objects['tree%d'%i]; o.hide_render=False; z=max(v.co.z for v in o.data.vertices); w=max(abs(v.co.x) for v in o.data.vertices)*2; s=max(z,w); c.data.ortho_scale=s; c.location=(0,-60,s/2); c.rotation_euler=(math.pi/2,0,0); pv_shot(TMP+'/far%d.png'%i); print('FAR',i,round(s,2)); o.hide_render=True
import subprocess; subprocess.run(['python','-c',"from PIL import Image; import sys; S=Image.new('RGBA',(1536,512)); [S.paste(Image.open(sys.argv[1]+'/far%d.png'%i).convert('RGBA'),(i*512,0)) for i in range(3)]; S.save(sys.argv[2],quality=84,exact=True)",TMP,ROOT+'/site/road/assets/tex/fartrees.webp'])
