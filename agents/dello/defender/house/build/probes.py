# how much light reaches a small thing standing at many points: from east, west, north, south, above, below, for each of the four lights.  blender -b --python probes.py
import sys,os,json; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); sys.dont_write_bytecode=True; import bpy,math,time,numpy as np; T0=time.time(); R_=os.path.dirname(os.path.abspath(__file__))+'/../out/'
bpy.ops.wm.open_mainfile(filepath=R_+'house.blend'); import mats; mats.gpu(); sc=bpy.context.scene; L=mats.Lights(sc); mats.setup(L,False)
P=[]
def grid(n,x0,x1,nx,y0,y1,ny,zs):
    for z in zs:
        for j in range(ny):
            for i in range(nx): P.append((n,round(x0+(x1-x0)*i/max(1,nx-1),3),round(y0+(y1-y0)*j/max(1,ny-1),3),z))
grid('court',-5.6,5.6,7,-8.6,8.6,9,(.75,1.65)); grid('hall',-11.5,11.5,8,-13.7,-10.5,2,(1.3,)); grid('hall',-4,4,3,-21,-15.5,3,(1.3,)); grid('jury',7.6,12.4,3,5.4,10.6,3,(1.2,)); grid('front',-12,12,5,-30.5,-27,2,(.4,)); grid('front',-4,4,3,-24.6,-22.9,2,(1.2,))
PL=json.load(open(R_+'walk.json'))['solid']
def inside(x,y,z):
    for q in PL:
        dx,dy=x-q[0],y-q[1]; c,s_=math.cos(q[4]),math.sin(q[4])
        if q[5]-.05<z<q[6]+.05 and abs(dx*c+dy*s_)<q[2]+.06 and abs(-dx*s_+dy*c)<q[3]+.06: return True
P=[p for p in P if not inside(*p[1:]) and not(p[0]=='court' and abs(p[1])<.6 and p[2]>7.9)]
# where faces really are: everybody who sits, and the places people stand and talk
P+=[('court',x,y,z) for x,y,z in((0,8.12,1.85),(0,8.12,2.15),(3.4,7.30,1.55),(3.4,7.30,1.80),(-3.4,7.35,1.35),(1.9,5.6,1.25),(-1.45,.62,1.2),(-1.45,.62,1.5),(-2.3,.62,1.2),(-3.15,.62,1.2),(1.6,.62,1.2),(2.6,.62,1.2),(0,2.7,1.65),(0,4.6,1.65),(2.2,6.0,1.65),(-1.45,-.3,1.6),(3.2,2.6,1.6))]+[('court',x,y,z) for x,z in((4.62,1.35),(5.57,1.55)) for y in(.5,2.3,4.1)]+[('jury',x,y,1.25) for x in(9.0,11.0) for y in(6.2,8.0,9.8)]+[('hall',x,y,1.55) for x,y in((0,-10.6),(0,-17.2),(0,-20.6),(3,-12))]
h=.03; V=[];F=[]; 
for n,x,y,z in P:
    b=len(V); V+=[(x+a*h,y+c*h,z+d*h) for a in(-1,1) for c in(-1,1) for d in(-1,1)]; F+=[[b+i for i in q] for q in((4,6,7,5),(0,1,3,2),(2,3,7,6),(0,4,5,1),(1,5,7,3),(0,2,6,4))]
me=bpy.data.meshes.new('p'); me.from_pydata(V,[],F); o=bpy.data.objects.new('p',me); sc.collection.objects.link(o); m=bpy.data.materials.new('w'); m.use_nodes=True; b=next(x for x in m.node_tree.nodes if x.type=='BSDF_PRINCIPLED'); b.inputs['Base Color'].default_value=(0,0,0,1); b.inputs['Specular IOR Level'].default_value=0; me.materials.append(m)
N=int(math.ceil(math.sqrt(len(F)))); n=N*4; uv=me.uv_layers.new(name='u'); 
for f in me.polygons:
    i=f.index; x,y=(i%N)*4,(i//N)*4
    for l,(a,c) in zip(f.loop_indices,((0,0),(4,0),(4,4),(0,4))): uv.data[l].uv=((x+a)/n,(y+c)/n)
b.inputs['Base Color'].default_value=(.8,.8,.8,1); im=bpy.data.images.new('p',n,n,float_buffer=True); t=m.node_tree.nodes.new('ShaderNodeTexImage'); t.image=im; [setattr(q,'select',False) for q in m.node_tree.nodes]; t.select=True; m.node_tree.nodes.active=t; [q.select_set(False) for q in sc.objects]; o.select_set(True); bpy.context.view_layer.objects.active=o; sc.cycles.samples=600; sc.cycles.max_bounces=8; sc.cycles.diffuse_bounces=6; sc.cycles.transparent_max_bounces=24; sc.cycles.sample_clamp_indirect=6; out=[]
for w in('sky','a','b','lamp'):
    L.set(**{'sky':dict(sky=1),'a':dict(a=1),'b':dict(b=1),'lamp':dict(lamp=1)}[w]); bpy.ops.object.bake(type='DIFFUSE',pass_filter={'DIRECT','INDIRECT'},uv_layer='u',margin=0,use_clear=True); a=np.array(im.pixels[:],np.float32).reshape(n,n,4)[...,:3]@np.array([.3,.55,.15]); q=a.reshape(N,4,N,4).mean((1,3)).ravel()[:len(F)].reshape(-1,6); out.append(q); print('PROBE',w,len(P),q.mean(0).round(3),round(time.time()-T0,1),'s',flush=True)
A=np.stack(out,1); json.dump([[p[0],*p[1:],*[round(float(v),3) for v in a.ravel()]] for p,a in zip(P,A)],open(R_+'probes.json','w'),separators=(',',':')); print('probes.json',os.path.getsize(R_+'probes.json'))
