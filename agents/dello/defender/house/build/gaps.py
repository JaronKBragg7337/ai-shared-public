# look all the way round from many standing spots and list what is wrong: nothing there, the back of a wall, two surfaces in one place, or a surface with no light on it
#   blender -b --python gaps.py -- [spot,spot]
import sys,os,math,time,numpy as np; import bpy; from mathutils import Vector as V; from mathutils.bvhtree import BVHTree; T0=time.time()
R=os.path.dirname(os.path.abspath(__file__))+'/../out/'; A=sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else []; bpy.ops.wm.open_mainfile(filepath=R+'house.blend')
GR={'court':'court','hall':'hall','front':'front','jury':'jury','nook':'court','view':'court','clock':'court','gate':'court','exhibit':'court','case':'hall','fan':'hall'}
grp=lambda n:'hall' if n.startswith(('door_public','door_front')) else 'court' if n.startswith('door') else GR[n.split('_')[0]]
vs=[]; ps=[]; inf=[]; uv=[]
for o in bpy.context.scene.objects:
    if o.type!='MESH': continue
    me=o.data; b=len(vs); w=o.matrix_world; vs+=[<email> for v in me.vertices]; l=me.uv_layers['lm'].data; ms=[m.name for m in me.materials]
    for p in me.polygons: ps.append([b+i for i in p.vertices]); inf.append((o.name,ms[p.material_index])); uv.append([l[i].uv.copy() for i in p.loop_indices])
T=BVHTree.FromPolygons(vs,ps); LM={}
for g in('court','hall','front','jury'): LM[g]=sum(np.load(R+'lm_%s_%s.npy'%(g,q)).astype(np.float32).mean(2)*m for q,m in zip(('sky','a','b','lamp'),(4,2,2,1)))
def light(i,h):
    f=ps[i]; n=inf[i][0]; a=LM[grp(n)]; N=len(a); P=[vs[k] for k in f]
    for j in range(1,len(f)-1):
        x,y,z=P[0],P[j],P[j+1]; e,g,c=y-x,z-x,h-x; d00,d01,d11,d20,d21=e.dot(e),e.dot(g),g.dot(g),c.dot(e),c.dot(g); D=d00*d11-d01*d01
        if abs(D)<1e-14: continue
        v,w=(d11*d20-d01*d21)/D,(d00*d21-d01*d20)/D
        if v>-.02 and w>-.02 and v+w<1.02: u=uv[i][0]*(1-v-w)+uv[i][j]*v+uv[i][j+1]*w; return a[min(N-1,max(0,int(u.y*N))),min(N-1,max(0,int(u.x*N)))]
    return 1.
SP=dict(hall1=(1.9,-11.6,1.6),hall2=(2.2,-12.3,1.6),hallw=(-9,-12,1.6),halle=(10,-12.5,1.6),hallc=(-3,-13.8,1.6),hall3=(8.2,-12.3,1.6),hall4=(12.2,-12.6,1.6),hall5=(-12.3,-11.5,1.6),hall6=(-9.7,-13.2,1.6),hall7=(9.2,-10.6,1.6),lob7=(-4.4,-21.3,1.6),lob8=(4.4,-21.3,1.6),lob9=(0,-18.6,1.6),lob1=(0,-16,1.6),lob2=(3.2,-19,1.6),lob3=(-3.4,-20,1.6),lob4=(0,-21.4,1.6),lob5=(-3.8,-15.6,1.6),lob6=(3.8,-15.4,1.6),
 seat=(-1.45,.5,1.25),mid=(0,4.5,1.6),aisle=(0,-7,1.6),wside=(-5.6,1,1.6),judge=(0,8.35,1.85),wit=(3.4,7.5,1.5),jury=(5.7,2.4,1.55),back=(5,-8.8,1.6),clerk=(-3.4,7.7,1.5),jroom1=(7.2,5.9,1.6),jroom2=(12.8,11.0,1.6),
 street=(0,-29,.64),street2=(-6.5,-36.5,1.5),street3=(8,-30,.64),step=(1.5,-24.3,1.3),porch=(-3,-22.9,1.6),porch2=(3.6,-22.8,1.6))
for name in(A[0].split(',') if A else SP):
    e=V(SP[name]); C={}; n=0; out=name.startswith(('st','po')); NU,NV=540,220
    for iv in range(NV):
        el=math.radians(-88+176*(iv+.5)/NV); ce,se=math.cos(el),math.sin(el)
        for iu in range(NU):
            az=2*math.pi*(iu+.37)/NU; d=V((ce*math.cos(az),ce*math.sin(az),se)); h,nn,i,t=T.ray_cast(e,d); k=None; s=e; dd=0.
            for _ in range(4):   # glass is looked through
                if h is None or inf[i][1]!='glass': break
                k='pane'; s=h+d*.002; h,nn,i,t=T.ray_cast(s,d)
            if h is None: 
                if out or k=='pane': continue
                why,wh='NOTHING','-'; p=e+d*8
            else:
                p=h; m=inf[i][1]; wh=inf[i][0]+'/'+m
                if m in('view','glow','lay','dark'): continue
                if k=='pane' and not out and inf[i][0].startswith('front'): continue
                if nn.dot(d)>0: why='BACK'
                else:
                    N=[q for q in T.find_nearest_range(h,.0004) if q[2]!=i and q[1].dot(nn)>.98 and inf[q[2]][1] not in('lay','glass')] if (iu+iv)%2==0 else []
                    if N: i2=N[0][2]; why='DOUBLE'; wh+=' + '+inf[i2][0]+'/'+inf[i2][1]
                    elif light(i,h)<.006: why='UNLIT'
                    else: continue
            q=(why,wh,round(p.x*1.),round(p.y*1.),round(p.z*1.)); c=C.setdefault(q,[0.,V((0,0,0))]); c[0]+=ce; c[1]+=p*ce
    tot=NU*NV*.64; L=sorted(C.items(),key=lambda q:-q[1][0]); print('SPOT',name,'bad share %.2f%%'%(100*sum(v[0] for v in C.values())/tot),round(time.time()-T0),'s')
    for (why,wh,*_),(c,p) in L[:14]+[q for q in L[14:] if q[0][0]=='NOTHING']:
        if c/tot<.00012 and why!='NOTHING': continue
        p=p/c; print('  GAP %.3f%%'%(100*c/tot),why,wh,'at %.2f %.2f %.2f'%tuple(p),flush=True)
