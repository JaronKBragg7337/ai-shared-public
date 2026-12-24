# The Mall: the building. Five sides, two floors, one open middle under a glass roof.
#   blender -b --python mall.py -- [fast] [nobake] [preview]
# Middle of the court = 0,0. x east, y north, z up, metres. Side k faces -90+72k degrees. Inside a side: x = right as you face the shops, y = outward.
# Writes site/mall/assets/core/{hall,low,up,out}.glb, their light pictures (sky, sun, lamps kept apart so the page can follow the real time of day), and mall.json
import sys,os,math,json,random,time; HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE)
import bpy,bmesh,numpy as np; from rk import *; import rk; from mathutils import Vector,Matrix
A=sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else []; FAST='fast' in A; ROOT=os.path.dirname(HERE); OUT=os.environ.get('MALL_OUT',ROOT+'/site/mall/assets/core/'); TMP=os.environ['MALL_TMP']; os.makedirs(TMP,exist_ok=True); T0=time.time()
TILE.update(terrazzo=2.4,plaster=3.0,marble=2.4,tiles=1.2,carpet=2.0,funcarpet=2.6,weave=1.1,asphalt=2.5,snow=6.0)
reset(); gpu(); sc=bpy.context.scene; rng=random.Random(5)
T36=math.tan(math.radians(36)); R0,R1,R2=15.,22.,34.; UP=5.5; TH=lambda k:-90+72*k
G={n:K(n) for n in('hall','roof','low','up','out','ware','back')}; B=G['hall']; LAMPS=[]; SOLID=[]; SLOT=[]; SEAT=[]; POST=[]; SIGN=[]; SPOT={}; DOOR=[]; ZONE=[]; EDGE=[]; WALKZ=[]
class use:
    """draw into another piece of the building, keeping the place we stand"""
    def __init__(s,n): s.n=n
    def __enter__(s): global B; s.o=B; q=G[s.n]; s.st=q.stack; q.stack=list(B.stack); B=q; return q
    def __exit__(s,*a): global B; B.stack=s.st; B=s.o
def side(k,z=0): return B.at(0,0,z,TH(k)-90)
def corner(k,z=0): return B.at(0,0,z,TH(k)+36-90)
def P3(x,y,z=0): return B.stack[-1]@Vector((x,y,z))
def rot(): m=B.stack[-1]; return math.degrees(math.atan2(m[1][0],m[0][0]))
r2=lambda v:round(float(v),3)
def lamp(x,y,z,sx,sy,w,c=(1,.84,.64),shape=True,tilt=(0,0),glow='glow'):
    l=bpy.data.lights.new('l','AREA'); l.shape='RECTANGLE'; l.size=sx; l.size_y=sy; l.energy=w; l.color=c; o=bpy.data.objects.new('l',l); p=P3(x,y,z-.06); o.location=p; o.rotation_euler=(math.radians(tilt[0]),math.radians(tilt[1]),math.radians(rot())); sc.collection.objects.link(o); LAMPS.append(o)
    if shape: B.set((1,.93,.8),.3,mat=glow); B.poly([(x-sx/2,y-sy/2,z-.02),(x+sx/2,y-sy/2,z-.02),(x+sx/2,y+sy/2,z-.02),(x-sx/2,y+sy/2,z-.02)],toward=(x,y,z-9))
def can(x,y,z,w=34,r=.13):
    """a round recessed ceiling lamp"""
    B.set((.8,.62,.33),.3,1); B.lathe([(r,.0),(r+.035,-.012),(r+.035,.01)],x,y,z,14); B.set((1,.93,.8),.3,mat='glow'); B.poly([(x+r*math.cos(a/12*math.tau),y+r*math.sin(a/12*math.tau),z-.004) for a in range(12)],toward=(x,y,z-9)); lamp(x,y,z,.24,.24,w,shape=False)
def solid(x,y,sx,sy,z0=0,z1=2.4,rz=0): p=P3(x,y,0); SOLID.append([r2(p.x),r2(p.y),r2(sx/2),r2(sy/2),r2(math.radians(rot()+rz)),r2(p.z+z0),r2(p.z+z1)])
def wall_solid(a,b,th=.2,z0=0,z1=3): L=math.dist(a,b); solid((a[0]+b[0])/2,(a[1]+b[1])/2,L,th,z0,z1,math.degrees(math.atan2(b[1]-a[1],b[0]-a[0])))
CUR=['hall']
def slot(x,y,z,w,d,h,face=0,tag='',on='plinth'): p=P3(x,y,z); SLOT.append(dict(s=CUR[0],x=r2(p.x),y=r2(p.y),z=r2(p.z),h=r2((rot()+face)%360),w=w,d=d,t=h,tag=tag,on=on))
def seat(x,y,z=.45,face=0): p=P3(x,y,z); SEAT.append([r2(p.x),r2(p.y),r2(p.z),r2((rot()+face)%360)])
def post(n,x,y,face=180): p=P3(x,y,0); POST.append(dict(n=n,x=r2(p.x),y=r2(p.y),z=r2(p.z),h=r2((rot()+face)%360),s=CUR[0]))
def sign(x,y,z,w,h,t,style='letters',face=180,**kw): p=P3(x,y,z); SIGN.append(dict(x=r2(p.x),y=r2(p.y),z=r2(p.z),w=w,h=h,t=t,k=style,r=r2((rot()+face)%360),s=CUR[0],**kw))
def spot(n,x,y,face=0): p=P3(x,y,0); SPOT[n]=[r2(p.x),r2(p.y),r2(p.z),r2((rot()+90+face)%360)]      # heading: 0 = east, counter-clockwise
Q=lambda pts,z,up=True:B.poly([(x,y,z) for x,y in pts],toward=(pts[0][0],pts[0][1],999 if up else -999))
# ---- the family colours
GREEN=(.035,.095,.068); BRASS=(.78,.55,.25); CREAM=(.86,.80,.70); STONE=(.70,.64,.55); INK=(.02,.022,.024); WALNUT=(.16,.085,.045); WHITE=(.85,.84,.81)
brass=lambda r=.28:B.set(BRASS,r,1)
def oak(k=1.0): B.tex('oak',(1.35*k,1.18*k,.95*k))
def balus(a,b,ends=True):
    """glass railing with an oak rail"""
    a,b=Vector((*a,0)),Vector((*b,0)); L=(b-a).length; n=max(1,round(L/1.5)); B.set((.75,.85,.84),.04,mat='glass'); B.poly([a+Vector((0,0,.06)),b+Vector((0,0,.06)),b+Vector((0,0,1.0)),a+Vector((0,0,1.0))]); B.set((.46,.33,.145),.42); B.beam(a+Vector((0,0,.05)),b+Vector((0,0,.05)),.05,.1); oak(); B.beam(a+Vector((0,0,1.04)),b+Vector((0,0,1.04)),.075,.05)
    brass(.22)
    for i in range(n+1): p=a.lerp(b,i/n); B.box(p.x,p.y,0,.03,.03,1.02)
    wall_solid(a[:2],b[:2],.14,-.3,1.1); p,q=P3(*a),P3(*b); EDGE.append([r2(p.x),r2(p.y),r2(q.x),r2(q.y),r2(p.z)])
def ringq(x,y,z,w,d,w2,d2,z2=None):
    """a flat (or sloped) frame between two rectangles, with nothing hidden under anything else"""
    z2=z if z2 is None else z2; o=[(x+a*w/2,y+b*d/2,z) for a,b in((-1,-1),(1,-1),(1,1),(-1,1))]; i=[(x+a*w2/2,y+b*d2/2,z2) for a,b in((-1,-1),(1,-1),(1,1),(-1,1))]
    for k in range(4): B.poly([o[k],o[(k+1)%4],i[(k+1)%4],i[k]],away=(x,y,z-9))
def skirt(x,y,z,w,d,h,t=.04,sl=.03):
    """a plinth band around the foot of something w by d"""
    o=[(x+a*(w/2+t),y+b*(d/2+t)) for a,b in((-1,-1),(1,-1),(1,1),(-1,1))]
    for k in range(4): p,q=o[k],o[(k+1)%4]; B.poly([(*p,z),(*q,z),(*q,z+h-sl),(*p,z+h-sl)],away=(x,y,z+h/2))
    ringq(x,y,z+h-sl,w+2*t,d+2*t,w,d,z+h)
def panelled(x0,x1,z0,z1,y,n=3,m=.07,dep=.014,s=-1):
    """a front with n framed panels, drawn flat with a shaded groove (real recesses this thin baked black). s=-1 faces -y"""
    c=(x1-x0)/n; T=((x0+x1)/2,y+s*9,(z0+z1)/2); c0=B.c; e=.013; sh=lambda k:setattr(B,'c',(c0[0]*k,c0[1]*k,c0[2]*k,*c0[3:]))
    for i in range(n):
        a,b=x0+i*c,x0+(i+1)*c; l,r=(m if i==0 else m/2),(m if i==n-1 else m/2); R=[(a,z0),(b,z0),(b,z1),(a,z1)]; I=[(a+l,z0+m),(b-r,z0+m),(b-r,z1-m),(a+l,z1-m)]; J=[(I[0][0]+e,I[0][1]+e),(I[1][0]-e,I[1][1]+e),(I[2][0]-e,I[2][1]-e),(I[3][0]+e,I[3][1]-e)]
        for k in range(4):
            j=(k+1)%4; B.c=c0; B.poly([(R[k][0],y,R[k][1]),(R[j][0],y,R[j][1]),(I[j][0],y,I[j][1]),(I[k][0],y,I[k][1])],toward=T); sh((1.35,.62,.38,.62)[k]); B.poly([(I[k][0],y,I[k][1]),(I[j][0],y,I[j][1]),(J[j][0],y,J[j][1]),(J[k][0],y,J[k][1])],toward=T)
        sh(.95); B.poly([(p[0],y,p[1]) for p in J],toward=T); B.c=c0
def column(x,y,z0,z1,r=.30): B.set(CREAM,.7); B.lathe([(r,z0+.42),(r*.97,z1-.5)],x,y,0,20); B.set(STONE,.55); B.lathe([(r+.09,z0),(r+.09,z0+.30),(r+.02,z0+.40),(r,z0+.42)],x,y,0,20); brass(); B.lathe([(r*.97,z1-.5),(r+.05,z1-.46),(r+.05,z1-.40),(r+.02,z1-.36)],x,y,0,20); B.set(CREAM,.7); B.lathe([(r+.02,z1-.36),(r+.16,z1)],x,y,0,20); solid(x,y,r*2+.1,r*2+.1,z0,z1)
def wall(a,b,z0,z1,paint,toward,holes=()):
    """a flat wall with openings, seen from one side; paint() picks the finish"""
    a,b=Vector((*a,0)),Vector((*b,0)); L=(b-a).length; d=(b-a)/L; xs=sorted({0,L,*[h for q in holes for h in q[:2]]}); zs=sorted({z0,z1,*[h for q in holes for h in q[2:4]]}); paint()
    for i,j in zip(xs,xs[1:]):
        for c,e in zip(zs,zs[1:]):
            if any(q[0]<(i+j)/2<q[1] and q[2]<(c+e)/2<q[3] for q in holes): continue
            p,q=a+d*i,a+d*j; B.poly([(p.x,p.y,c),(q.x,q.y,c),(q.x,q.y,e),(p.x,p.y,e)],toward=(*toward,(c+e)/2))
# ============================================================ the hall
def hall():
    pent=lambda R:[(R/math.cos(math.radians(36))*math.cos(math.radians(TH(k)+36)),R/math.cos(math.radians(36))*math.sin(math.radians(TH(k)+36))) for k in range(5)]
    B.tex('terrazzo'); 
    for k in range(5):      # ground floor, in ten pieces so the light picture gets good detail
        with side(k):
            B.tex('terrazzo'); Q([(-R0*T36,R0),(R0*T36,R0),(R1*T36,R1),(-R1*T36,R1)],0); Q([(0,0),(R0*T36,R0),(0,R0)],0); Q([(0,0),(0,R0),(-R0*T36,R0)],0)
    for k in range(5):
        door=k in(0,2,3); esc=k in(1,4)
        with side(k,UP):
            # the upper walkway
            if door:
                for s in(-1,1): B.tex('terrazzo'); q=[(s*4.3,R0),(s*R0*T36,R0),(s*R1*T36,R1),(s*4.3,R1)]; Q(q,0); B.set(WHITE,.8); Q(q,-.5,False)
                B.set((.80,.90,.88),.05,mat='glassfloor'); Q([(-4.3,19),(4.3,19),(4.3,R1),(-4.3,R1)],-.02); B.set(GREEN,.45); [B.box(x,20.5,-.30,.10,3.0,.26) for x in(-4.25,-2.15,0,2.15,4.25)]; [B.box(0,y,-.30,8.6,.12,.28) for y in(19.06,21.94)]; brass(); [B.box(x,20.5,-.035,.03,3.0,.036) for x in(-2.15,0,2.15)]
                edges=[((-R0*T36,R0),(-4.3,R0)),((-4.3,R0),(-4.3,19)),((-4.3,19),(4.3,19)),((4.3,19),(4.3,R0)),((4.3,R0),(R0*T36,R0))]
            elif esc:
                B.tex('terrazzo'); Q([(-R0*T36,R0),(R0*T36,R0),(R1*T36,R1),(-R1*T36,R1)],0); Q([(5.95,11.2),(8.1,11.2),(8.1,R0),(5.95,R0)],0); B.set(WHITE,.8); Q([(-R0*T36,R0),(R0*T36,R0),(R1*T36,R1),(-R1*T36,R1)],-.5,False); Q([(5.95,11.2),(8.1,11.2),(8.1,R0),(5.95,R0)],-.5,False)
                edges=[((-R0*T36,R0),(5.95,R0)),((8.1,11.2),(8.1,R0)),((5.95,11.2),(8.1,11.2)),((8.1,R0),(R0*T36,R0))]
            else: edges=[]
            for a,b in edges:
                balus(a,b); L=math.dist(a,b); mx,my=(a[0]+b[0])/2,(a[1]+b[1])/2; an=math.degrees(math.atan2(b[1]-a[1],b[0]-a[0]))
                with B.at(mx,my,0,an): B.set(CREAM,.55); B.box(0,0,-.56,L+.02,.10,.55); B.set((.46,.33,.145),.42); [B.box(0,s*.0455,-.09,L+.02,.039,.102) for s in(-1,1)]; brass(); B.box(0,0,-.60,L+.02,.13,.05); B.set((1,.9,.72),.4,mat='cove'); B.box(0,0,-.625,L,.05,.02)
            # downlights below the walkway and above it
            for x in(-10.5,-6.4,6.4,10.5) if door else (-10.5,-6.4,-2.1,2.1,6.4,10.5): can(x,18.6,-.5,30)
            with use('roof'): B.set(WHITE,.85); inn=17.2; Q([(-inn*T36,inn),(inn*T36,inn),((R1+.30)*T36,R1+.30),(-(R1+.30)*T36,R1+.30)],4.75,False); [can(x,19.8,4.75,34) for x in(-11,-6.6,-2.2,2.2,6.6,11)]
            with use('roof'): B.set((.93,.90,.84),.8); [B.box(x,19.6,4.60,.16,4.6,.15,skip='+z') for x in(-8.8,-4.4,0,4.4,8.8)]
        # ring beam and the glass roof
        with use('roof'),side(k):
            L=17.2*T36; B.set(GREEN,.4); B.box(0,17.1,10.05,2*L,.34,.95); brass(); B.box(0,16.9,10.05,2*L-.1,.05,.07); B.box(0,16.9,10.90,2*L-.1,.05,.07); B.set((1,.9,.72),.4,mat='cove'); B.box(0,16.98,10.03,2*L-.2,.06,.02)
            zr=lambda y:17.4-(y/17.2)**1.35*6.4; ys=[17.2,14.2,11.2,8.2,5.2,2.2]
            for y0,y1 in zip(ys,ys[1:]):
                z0,z1=zr(y0),zr(y1); w0,w1=y0*T36,y1*T36; B.set((.80,.90,.95),.04,mat='roofglass'); B.poly([(-w0,y0,z0),(w0,y0,z0),(w1,y1,z1),(-w1,y1,z1)]); B.set(GREEN,.4); B.beam((-w1,y1,z1-.06),(w1,y1,z1-.06),.09,.16); f=lambda i,n:-1+2*i/n
                n=6
                for i in range(1,n): B.beam((w0*f(i,n),y0,z0-.05),(w1*f(i,n),y1,z1-.05),.06 if i!=3 else .1,.12 if i!=3 else .22,caps=False)
                B.beam((w0,y0,z0-.10),(w1,y1,z1-.10),.16,.34,caps=False)
        with use('roof'),side(k): B.set(GREEN,.4); w=2.2*T36; B.poly([(-w,2.2,zr(2.2)),(w,2.2,zr(2.2)),(w,2.2,zr(2.2)+.7),(-w,2.2,zr(2.2)+.7)],toward=(0,0,17)); B.set((.80,.90,.95),.04,mat='roofglass'); B.poly([(-w,2.2,zr(2.2)+.7),(w,2.2,zr(2.2)+.7),(0,0,zr(2.2)+1.5)])
        with corner(k): [(column(sx*2.45,17.46,0,UP-.5),column(sx*2.45,17.46,UP,10.25,.26)) for sx in(-1,1)]
    # five rings of light hang from the roof, one inside the other
    for R,z,w in((6.2,10.6,0),(4.2,9.7,1),(2.3,8.9,0)):
      with use('roof'):
        for k in range(5):
            a0,a1=[math.radians(TH(k)+36*w+36*s) for s in(-1,1)]; r=R/math.cos(math.radians(36)); p,q=[(r*math.cos(a),r*math.sin(a),z) for a in(a0,a1)]; brass(.2); B.beam(p,q,.10,.14); B.set((1,.92,.78),.4,mat='glow'); B.beam((p[0],p[1],z-.09),(q[0],q[1],z-.09),.06,.05); brass(.3); B.cyl(p,(p[0]*.35,p[1]*.35,16.6),.012,seg=5,caps=False)
        for k in range(5): a=math.radians(TH(k)); lamp(R*.8*math.cos(a),R*.8*math.sin(a),z-.1,.9,.9,95,shape=False)
    fronts(); corners(); escalators(); court()
def fronts():
    """piers, headers, sign bands and the world doors"""
    for k in range(5):
        for lv in(0,1):
            with side(k,lv*UP):
                H=UP-.5 if lv==0 else 4.75
                for x in(-12,-4,4,12):
                    if (k,lv) in((1,0),(4,1)) and abs(x)<5: continue
                    B.set(STONE,.62); B.box(x,R1+.12,0,.62,.5,H,.03); B.set((.45,.40,.34),.5); skirt(x,R1+.12,0,.62,.5,.17); brass(); B.box(x,R1-.14,.5,.05,.02,H-1.2); solid(x,R1+.12,.7,.58)
        if k in(0,2,3):
            with side(k): world_door(k)
NAMES={0:('Town Square','town'),2:('World 2','world2'),3:('Ashgrove','ashgrove')}
def world_door(k):
    H=9.25; n,i=NAMES[k]; B.set(STONE,.6)
    for s in(-1,1): B.set((.33,.29,.24),.45); B.box(s*3.42,R1+.35,0,.62,1.3,H,.04); brass(.25); B.box(s*3.09,R1-.02,0,.07,.62,H-.1); B.box(s*3.74,R1-.30,0,.05,.05,H); B.set((1,.9,.72),.4,mat='cove'); B.box(s*3.14,R1+.55,0,.03,.05,H-.1)
    B.set((.33,.29,.24),.45); B.box(0,R1+.35,H,7.46,1.3,1.03,.04); brass(.25); B.box(0,R1-.02,H-.06,6.2,.62,.07); B.box(0,R1-.31,H+.66,7.5,.05,.06); B.set((1,.9,.72),.4,mat='cove'); B.box(0,R1+.55,H-.10,6.2,.05,.03)
    B.set((.20,.17,.14),.5); B.box(0,R1+.45,0,6.24,1.0,.025); brass(); B.box(0,R1-.06,0,6.24,.05,.03)
    [solid(s*3.5,R1+.35,.8,1.4,0,10) for s in(-1,1)]; CUR[0]='hall'; sign(0,R1-.32,H+.345,4.3,.54,n,'plate'); p=P3(0,R1+.95,0); DOOR.append(dict(id=i,name=n,x=r2(p.x),y=r2(p.y),w=6.16,t=H,r=r2(rot()))); spot('door-'+i,0,17.8,0); solid(0,R1+1.75,7,.5,0,10)
    lamp(0,R1-.8,H+.6,3,.3,60,shape=False)
def crew_doors(f0):
    """steel double doors: frame, wired windows, push bars, kick plates"""
    y=f0-.05; B.set((.10,.20,.155),.45); [B.box(s*1.06,f0-.045,0,.12,.11,2.24) for s in(-1,1)]; B.box(0,f0-.045,2.16,2.0,.11,.08); B.set((.01,.012,.012),.9); B.poly([(-1,f0-.012,0),(1,f0-.012,0),(1,f0-.012,2.16),(-1,f0-.012,2.16)],toward=(0,0,1))
    for s in(-1,1):
        x0,x1=sorted((s*.006,s*.994)); wx0,wx1=sorted((s*.22,s*.46)); xs=[x0,wx0,wx1,x1]; zs=[.012,.30,1.22,1.80,2.15]
        for i in range(3):
            for j in range(4):
                a,b,c,d=xs[i],xs[i+1],zs[j],zs[j+1]
                if i==1 and j==2:
                    B.set((.02,.03,.032),.08); B.poly([(a,y+.02,c),(b,y+.02,c),(b,y+.02,d),(a,y+.02,d)],toward=(0,0,1.5)); B.set((.62,.62,.60),.3,1); [B.box((a+b)/2,y-.004,z,b-a+.05,.016,.024) for z in(c-.024,d)]; [B.box(q,y-.004,c,.024,.016,d-c) for q in(a-.012,b+.012)]; [B.box(a+(b-a)*t,y+.012,c,.003,.003,d-c) for t in(.25,.5,.75)]; [B.box((a+b)/2,y+.012,c+(d-c)*t,b-a,.003,.003) for t in(.2,.4,.6,.8)]; continue
                if j==0: B.set((.62,.62,.60),.32,1)
                else: B.set((.36,.42,.385),.42)
                B.poly([(a,y,c),(b,y,c),(b,y,d),(a,y,d)],toward=(0,0,1.5))
        B.set((.62,.62,.60),.25,1); B.box(s*.50,y-.055,.98,.80,.035,.045,.01); [B.box(s*q,y-.028,.965,.06,.05,.075,.008) for q in(.13,.87)]; [B.cyl((s*1.0,y-.012,z),(s*1.0,y-.012,z+.11),.012,seg=8) for z in(.25,1.05,1.85)]
def corners():
    c36=math.cos(math.radians(36)); hw=3.22; f0=24.85
    for k in range(5):
        ent=k in(0,2,4)
        with corner(k):
            CUR[0]='hall'; H=4.4; F=36.
            if ent:
                B.tex('terrazzo'); Q([(-hw,f0),(hw,f0),(hw,F),(-hw,F)],0); q0=27.19; Q([(0,q0),(-hw,f0),(hw,f0)],0) if False else None; Q([(-hw,f0),(0,q0),(hw,f0)],.0005) if False else None
                for s in(-1,1):
                    wall((s*hw,f0),(s*hw,F),0,1.0,lambda:B.set(GREEN,.45),(0,30)); wall((s*hw,f0),(s*hw,F),1.0,H,lambda:B.set(CREAM,.75),(0,30)); brass(); B.box(s*(hw-.02),(f0+F)/2,1.0,.05,F-f0,.05); wall_solid((s*(hw+.1),f0),(s*(hw+.1),F),.2)
                    oak(); B.box(s*(hw-.32),30.4,.40,.46,2.6,.07,.02); B.set(INK,.5); [B.box(s*(hw-.32),30.4+d,0,.38,.06,.40) for d in(-1.1,1.1)]; solid(s*(hw-.32),30.4,.5,2.6,0,.5); [seat(s*(hw-.30),30.4+d,.47,90*s) for d in(-.7,.7)]
                B.set(WHITE,.85); Q([(-hw,f0-.6),(hw,f0-.6),(hw,F),(-hw,F)],H,False); [lamp(0,y,H-.01,1.6,.22,42) for y in(26.6,29.6,32.6)]
                B.set((.045,.05,.05),.98); B.box(0,33.9,0,3.8,2.4,.014)                 # the mat
                # glass doors, slid open
                B.set((.75,.85,.88),.05,mat='glass'); [B.poly([(s*1.45,F,0),(s*hw,F,0),(s*hw,F,2.6),(s*1.45,F,2.6)]) for s in(-1,1)]; B.poly([(-hw,F,2.7),(hw,F,2.7),(hw,F,H),(-hw,F,H)]); B.set(GREEN,.4); [B.box(x,F,0,.09,.12,H if abs(x)>3 else 2.65) for x in(-hw,-1.45,1.45,hw)]; B.box(0,F,2.6,2*hw,.14,.12); B.box(0,F,H-.1,2*hw,.14,.12); [wall_solid((s*1.45,F),(s*hw,F),.16) for s in(-1,1)]
                nm={0:'The Lot',2:'Main Street',4:'The Trail'}[k]; ii={0:'lot',2:'main',4:'trail'}[k]; sign(0,F-.1,3.35,2.7,.52,nm,'plate'); spot('enter-'+ii,0,31.2,180); sign(0,f0-.62,H+.02,1.1,.30,'EXIT','exit')
                B.set(CREAM,.7); B.poly([(-hw,f0-.6,H),(hw,f0-.6,H),(hw,f0-.6,5),(-hw,f0-.6,5)],toward=(0,0,4.7))
                with use('out'): outside_door(F,hw,nm)
            elif k==3: ware_front(f0,hw)      # the crew doors here open into the warehouse (mall_ware.py)
            else:
                wall((-hw-.1,f0),(hw+.1,f0),0,1.0,lambda:B.set(GREEN,.45),(0,0)); wall((-hw-.1,f0),(hw+.1,f0),1.0,5.0,lambda:B.set(CREAM,.75),(0,0)); brass(); B.box(0,f0-.02,1.0,2*hw,.05,.05); wall_solid((-hw,f0+.1),(hw,f0+.1),.3); crew_doors(f0); sign(0,f0-.06,2.42,1.5,.26,'CREW ONLY','plate'); sign(-2.3,f0-.06,2.0,.9,.9,'clock','clock'); spot('crew%d'%k,0,f0-.7,180)
                oak(); B.box(2.35,f0-.3,.40,1.3,.46,.07,.02); B.set(INK,.5); [B.box(2.35+d,f0-.3,0,.06,.38,.40) for d in(-.5,.5)]; solid(2.35,f0-.3,1.3,.5,0,.5); seat(2.35,f0-.32,.47,180)
        with corner(k,UP):
            wall((-hw-.1,f0),(hw+.1,f0),0,1.0,lambda:B.set(GREEN,.45),(0,0)); wall((-hw-.1,f0),(hw+.1,f0),1.0,4.75,lambda:B.set(CREAM,.75),(0,0)); brass(); B.box(0,f0-.02,1.0,2*hw,.05,.05); wall_solid((-hw,f0+.1),(hw,f0+.1),.3)
            planter(0,f0-.75,2.4,.7,.55,'planter-up%d'%k); sign(0,f0-.05,2.75,3.4,2.2,'art%d'%k,'art'); lamp(0,f0-1.1,4.6,1.6,.2,40,shape=False)
def planter(x,y,w,d,h,tag,n=3): B.set(CREAM,.6); B.box(x,y,0,w,d,h,.03,skip='-z'); brass(); B.box(x,y,h-.09,w+.02,d+.02,.035); B.set((.045,.03,.02),.98); Q([(x-w/2+.05,y-d/2+.05),(x+w/2-.05,y-d/2+.05),(x+w/2-.05,y+d/2-.05),(x-w/2+.05,y+d/2-.05)],h-.03) if False else B.box(x,y,h-.03,w-.10,d-.10,.036,skip='-z'); solid(x,y,w,d,0,h+.6); [slot(x+(i-(n-1)/2)*w/n,y,h,w/n,d,2.2,rng.uniform(0,360),tag,'soil') for i in range(n)]
def escalators():
    for k in(1,4):
        with side(k):
            for j,yc in enumerate((12.0,13.7)):      # a pair, side by side: the one by the court goes down
                x0,x1=-4.75,4.78; W=1.0; run=lambda x:max(0,min(1,(x-x0)/(x1-x0)))*UP; S=(UP)/(x1-x0); B.set((.30,.305,.31),.45,1); q=[(x0-1.2,-.02),(x0,-.02),(x1,UP-.02),(x1+1.2,UP-.02),(x1+1.2,UP-.75),(x1+.2,UP-.95),(x0+1.3,-.02)]
                for s in(-1,1):
                    yy=yc+s*(W/2+.17); B.set(GREEN if s*(1 if j else -1)>0 else (.72,.73,.74),.35,0 if s*(1 if j else -1)>0 else 1); B.prism(q,yy-.13,yy+.13); B.set((.75,.85,.88),.05,mat='glass'); pts=[(x0-1.15,.02),(x0-.1,.02),(x1+.1,UP+.02),(x1+1.15,UP+.02)]
                    for a,b in zip(pts,pts[1:]): B.poly([(a[0],yy,a[1]),(b[0],yy,b[1]),(b[0],yy,b[1]+.92),(a[0],yy,a[1]+.92)])
                    B.set((1,.9,.72),.4,mat='cove'); B.beam((x0,yy-s*.14,.10),(x1,yy-s*.14,UP+.10),.012,.03,caps=False)
                B.set((.50,.51,.52),.5,1); B.poly([(x0-1.2,yc+.52,-.75+.2),(x1+1.2,yc+.52,UP-.95),(x1+1.2,yc-.52,UP-.95),(x0-1.2,yc-.52,-.55)],toward=(0,yc,-99)) if False else B.poly([(x0+1.3,yc-.52,-.02),(x1+.2,yc-.52,UP-.95),(x1+.2,yc+.52,UP-.95),(x0+1.3,yc+.52,-.02)],toward=(0,yc,-99))
                B.set((.62,.63,.64),.35,1); B.box(x0-.75,yc,0,.95,W,.012); B.box(x1+.75,yc,UP,.95,W,.012); p,q_=P3(x0,yc),P3(x1,yc); WALKZ.append(dict(a=[r2(p.x),r2(p.y)],b=[r2(q_.x),r2(q_.y)],w=W,z0=0,z1=UP,dir=1 if j else -1,flat=1.2))
                for s in(-1,1): wall_solid((x0-1.3,yc+s*(W/2+.17)),(x1+1.3,yc+s*(W/2+.17)),.26,-1,9)
            wall_solid((x0+1.6,11.2),(x0+1.6,14.6),.2,0,.6); planter(1.9,12.85,3.0,1.1,.5,'under%d'%k,2); spot('esc%d-up'%k,-7.2,13.7,-90); spot('esc%d-top'%k,7.0,14.2,0)
def court():
    CUR[0]='hall'
    # the fountain: a stone pentagon you can sit on
    for R,z,h in((3.3,0,.46),(1.35,.0,.95)):
        for k in range(5):
            with side(k): w=R*T36; wi=(R-.36)*T36; B.tex('marble',(.92,.88,.80)); Q([(-w,R),(w,R),(wi,R-.36),(-wi,R-.36)],h); B.set(STONE,.5); B.poly([(-w,R,z),(w,R,z),(w,R,h),(-w,R,h)],toward=(0,99,.2)); B.tex('tiles',(.16,.50,.47)); B.poly([(-wi,R-.36,z),(wi,R-.36,z),(wi,R-.36,h),(-wi,R-.36,h)],toward=(0,0,.3)); B.poly([(-wi,R-.36,.60),(wi,R-.36,.60),(0,0,.60)],toward=(0,0,9)) if R<2 else None; brass(); B.box(0,R+.005,h-.10,2*w,.02,.03)
            if R>2:
                with side(k): [seat(x,R-.12,.47,0) for x in(-1.2,0,1.2)]; solid(0,R/2+.4,2*R*T36*.72,R-.8,0,.6) if False else None
    for k in range(5):
        with side(k): solid(0,1.65,2*1.65*T36+1.0,3.3,0,.55); B.tex('tiles',(.16,.50,.47)); Q([(-2.94*T36,2.94),(2.94*T36,2.94),(0,0)],.02); B.set((.95,.8,.5),.4,mat='glow'); B.box(0,2.6,.05,1.2,.05,.03)
    brass(); B.lathe([(0,.0),(.16,.0),(.16,.9),(.09,1.0),(.07,1.75),(.62,2.0),(.66,2.04),(.60,2.05),(.06,1.9),(.05,2.35),(.30,2.48),(.32,2.51),(.05,2.45),(.0,2.75)],0,0,0,20)
    # café tables: two groups, between the escalators and the doors
    def cafe(x,y,rz=0,n=4,c=GREEN):
        with B.at(x,y,0,rz):
            B.tex('marble',(1,.97,.92)); B.lathe([(0,.74),(.40,.74),(.41,.725),(.40,.71),(0,.71)],0,0,0,24); B.set(INK,.45); B.lathe([(.0,.71),(.035,.70),(.035,.05),(.22,.02),(.23,0)],0,0,0,14); solid(0,0,.62,.62,0,.8)
            for i in range(n):
                with B.at(0,0,0,360/n*i+45): chair(0,-.70,0,c)
        slot(x,y,.74,.5,.5,.4,rz,'cafe','table')
    def chair(x,y,rz=0,c=GREEN):
        with B.at(x,y,0,rz):
            B.set(c,.4); [B.beam((sx*.19,sy*.18,0),(sx*.17,sy*.16,.45),.022,.022) for sx in(-1,1) for sy in(-1,1)]; oak(); B.box(0,0,.445,.42,.42,.025,.008); B.set(c,.4); [B.beam((s*.17,-.17,.45),(s*.17,-.23,.84),.022,.022) for s in(-1,1)]; oak(); [B.beam((-.18,-.21-i*.011,.62+i*.09),(.18,-.21-i*.011,.62+i*.09),.014,.055) for i in range(3)]; seat(0,.02,.47,0); solid(0,0,.40,.40,0,.5)
    for a,d,r in((328,7.4,10),(346,8.9,35),(317,10.4,20),(212,7.4,60),(194,8.9,0),(223,10.4,40)): cafe(d*math.cos(math.radians(a)),d*math.sin(math.radians(a)),r)
    # tree boxes with benches, and the information desk
    for a,d in((18,11.8),(162,11.8),(72,12.6),(108,12.6),(252,12.6),(288,12.6)):
        with B.at(0,0,0,a-90): planter(0,d,1.5,1.5,.55,'tree',1)
    with side(0):
        with B.at(0,11.3,0,0):
            for i in range(9):
                a0,a1=[math.radians(200+140*t/9) for t in(i,i+1)]; f=lambda a,r:(r*math.cos(a),r*math.sin(a)+1.1); B.set(GREEN,.4); B.poly([(*f(a0,1.75),0),(*f(a1,1.75),0),(*f(a1,1.75),1.02),(*f(a0,1.75),1.02)],toward=(*f((a0+a1)/2,9),.5)); B.set(CREAM,.7); B.poly([(*f(a0,1.45),0),(*f(a1,1.45),0),(*f(a1,1.45),1.02),(*f(a0,1.45),1.02)],toward=(0,1.1,.5)); oak(); B.poly([(*f(a0,1.85),1.06),(*f(a1,1.85),1.06),(*f(a1,1.25),1.06),(*f(a0,1.25),1.06)],toward=(0,0,99)); B.poly([(*f(a0,1.85),1.02),(*f(a1,1.85),1.02),(*f(a1,1.85),1.06),(*f(a0,1.85),1.06)],toward=(*f((a0+a1)/2,9),1.04)); B.poly([(*f(a0,1.85),1.02),(*f(a1,1.85),1.02),(*f(a1,1.25),1.02),(*f(a0,1.25),1.02)],toward=(0,0,-99)); brass(); m=f((a0+a1)/2,1.77); B.beam((*f(a0,1.765),.12),(*f(a1,1.765),.12),.02,.05,caps=False); an=math.degrees((a0+a1)/2)
                with B.at(*f((a0+a1)/2,1.6),0,an): solid(0,0,.6,.62,0,1.1)
            sign(0,-.70,.56,1.6,.34,'Information','plate'); post('info',0,.35,180)
    # two map stands and the five-sided clock
    for i,a in enumerate((300,240,97)):
        with B.at(0,0,0,a-90):
            with B.at(0,14.0,0,0): B.set(GREEN,.4); B.box(0,0,0,.95,.22,2.05,.03); brass(); B.box(0,0,0,1.0,.27,.10); B.box(0,0,1.98,1.0,.27,.05); solid(0,0,1.0,.3); [sign(0,s*.115,1.2,.80,1.42,'map','map',90-90*s) for s in(-1,1)]
    with B.at(0,0,0,0):
        with B.at(0,5.5,0,0): B.set(GREEN,.4); B.lathe([(.24,0),(.24,.16),(.13,.26),(.07,.5),(.06,2.55),(.12,2.62),(.12,2.7)],0,0,0,14); brass(); B.lathe([(.10,.5),(.085,.53),(.085,.56),(.07,.6)],0,0,0,14); B.cyl((0,-.13,3.12),(0,.13,3.12),.47,seg=28); B.set(GREEN,.4); B.cyl((0,-.11,3.12),(0,.11,3.12),.52,seg=28); [sign(0,s*.14,3.12,.86,.86,'clock','clock',90-90*s) for s in(-1,1)]; solid(0,0,.4,.4)
    # places for the two games in the court
    with side(3): slot(0,8.9,0,3.2,1.8,1.2,90,'hockey','floor')
    with side(2): slot(.4,9.0,0,3.4,2.2,1.2,0,'pool','floor')
exec(open(HERE+'/mall_shops.py',encoding='utf8').read())
exec(open(HERE+'/mall_outside.py',encoding='utf8').read())
exec(open(HERE+'/mall_ware.py',encoding='utf8').read())
hall(); shops(); outside(); ware()
exec(open(HERE+'/mall_bake.py',encoding='utf8').read())
