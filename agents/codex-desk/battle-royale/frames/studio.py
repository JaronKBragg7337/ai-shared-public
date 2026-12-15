# Offline concept stills only. No runtime implementation.
import bpy, math, os, random, sys
from pathlib import Path
from mathutils import Vector, Euler
from math import cos,sin,pi,radians
R=random.Random(72)
path=Path(__file__).resolve().parent
bpy.ops.wm.read_factory_settings(use_empty=True)
sc=bpy.context.scene
sc.render.engine='CYCLES'
sc.cycles.samples=12;sc.cycles.max_bounces=4;sc.cycles.use_denoising=True
sc.cycles.use_adaptive_sampling=True;sc.cycles.adaptive_threshold=.09
sc.render.threads_mode='FIXED';sc.render.threads=10
sc.render.resolution_x=1440;sc.render.resolution_y=810;sc.render.resolution_percentage=100
sc.render.image_settings.file_format='PNG'
sc.view_settings.view_transform='AgX'
try:sc.view_settings.look='AgX - Medium High Contrast'
except:pass
sc.view_settings.exposure=.1
sc.world=bpy.data.worlds.new('Mountain light');sc.world.use_nodes=True
nw=sc.world.node_tree
sky=nw.nodes.new('ShaderNodeTexEnvironment');sky.image=bpy.data.images.load(str(path/'studio.hdr'))
nw.links.new(sky.outputs[0],nw.nodes['Background'].inputs[0]);nw.nodes['Background'].inputs[1].default_value=.43
def rgb(s):return tuple((int(s[j:j+2],16)/255)**2.2 for j in [0,2,4])+(1,)
def mat(n,c,rough=.45,metal=0,em=0,amount=0,scale=22):
 m=bpy.data.materials.new(n);m.use_nodes=True;nt=m.node_tree;p=nt.nodes.get('Principled BSDF')
 p.inputs['Base Color'].default_value=rgb(c);p.inputs['Metallic'].default_value=metal;p.inputs['Roughness'].default_value=rough
 if em:
  p.inputs['Emission Color'].default_value=rgb(c);p.inputs['Emission Strength'].default_value=em
 if amount:
  tc=nt.nodes.new('ShaderNodeTexCoord')
  noise=nt.nodes.new('ShaderNodeTexNoise');noise.inputs['Scale'].default_value=scale;noise.inputs['Detail'].default_value=5;noise.inputs['Roughness'].default_value=.72
  nt.links.new(tc.outputs['Object'],noise.inputs[0])
  ramp=nt.nodes.new('ShaderNodeValToRGB');sr=ramp.color_ramp.elements
  sr[0].position=.22;sr[0].color=tuple(.35*v for v in rgb(c)[:3])+(1,)
  sr[1].position=.79;sr[1].color=tuple(1.25*v for v in rgb(c)[:3])+(1,)
  nt.links.new(noise.outputs[0],ramp.inputs[0]);nt.links.new(ramp.outputs[0],p.inputs['Base Color'])
  bump=nt.nodes.new('ShaderNodeBump');bump.inputs['Strength'].default_value=amount;bump.inputs['Distance'].default_value=.035 if scale<40 else .0018
  nt.links.new(noise.outputs[0],bump.inputs['Height']);nt.links.new(bump.outputs[0],p.inputs['Normal'])
  rg=nt.nodes.new('ShaderNodeMapRange');rg.inputs[3].default_value=max(.02,rough-.22);rg.inputs[4].default_value=rough+.17
  nt.links.new(noise.outputs[0],rg.inputs[0]);nt.links.new(rg.outputs[0],p.inputs['Roughness'])
 return m
stone=mat('salt-streaked concrete','868b87',.74,0,0,.36,4)
ash=mat('pier edges','414c52',.56,.1,0,.5,8)
steel=mat('steel','566773',.28,.82,0,.22,36)
bar=mat('metal','98a4a5',.23,.91,0,.1,78)
rust=mat('hull','b94b27',.45,.33,0,.4,8)
dark=mat('graphite','152431',.32,.49,0,.19,80)
night=mat('neoprene','151c24',.49,0,0,.21,180)
ink=mat('fabric','293a43',.58,0,0,.37,210)
strap=mat('webbing','425254',.56,0,0,.42,145)
ceram=mat('paint','cfcebb',.39,.24,0,.14,113)
honey=mat('road yellow','ef9731',.45,.13,0,.2,62)
blaze=mat('signal flare','f15717',.38,.21,0,.23,95)
copper=mat('visor','995321',.101,.86,0,.025,200)
glass=mat('midnight glass','11334a',.16,.72)
lit=mat('work light','ffdfaa',.28,0,6)
teal=mat('beacon','53f4ff',.42,0,5)
red=mat('code red','ff4b16',.35,0,5)
white=mat('stencil','e5e8db',.48,0,0,.28,77)
wet=mat('rain','39434d',.23,.23,0,.3,1.78)
water=mat('reservoir','124457',.135,.44,0,.21,2.1)
tarp=mat('sea green','127c87',.38,.23,0,.28,19)
meshes={}
parent=None
def obj(mesh,n,m,p,rot=(0,0,0)):
 o=bpy.data.objects.new(n,mesh);sc.collection.objects.link(o);o.parent=parent;o.location=p;o.rotation_euler=rot
 if mesh and m and not mesh.materials:mesh.materials.append(m)
 return o
def geo(name,pts,faces,m,p=(0,0,0),smooth=False):
 me=bpy.data.meshes.new(name);me.from_pydata(pts,[],faces);me.update()
 if smooth:
  for f in me.polygons:f.use_smooth=True
 return obj(me,name,m,p)
def box(p,d,m,b=.0,a=(0,0,0)):
 k=(tuple(d),m)
 if k not in meshes:
  x,y,z=[v/2 for v in d];ps=[(i*x,j*y,l*z)for l in (-1,1)for j in (-1,1)for i in (-1,1)]
  o=geo('Panel',ps,[(0,2,3,1),(4,5,7,6),(0,1,5,4),(2,6,7,3),(0,4,6,2),(1,3,7,5)],m,p);meshes[k]=o.data;o.rotation_euler=a
 else:o=obj(meshes[k],'Panel',m,p,a)
 if b:
  be=o.modifiers.new('Worn corners','BEVEL');be.width=b;be.segments=3;be.harden_normals=True
 return o
def pathline(points,r,m,loop=False):
 data=bpy.data.curves.new('Pipe','CURVE');data.dimensions='3D';data.bevel_resolution=2;data.bevel_depth=r;data.use_fill_caps=True
 s=data.splines.new('POLY');s.points.add(len(points)-1);s.use_cyclic_u=loop
 for v,p in zip(s.points,points):v.co=(*p,1)
 return obj(data,'Strand',m,(0,0,0))
def pipe(a,b,r,m):return pathline([a,b],r,m)
def ring(p,r,thick,m,axis=1,steps=48,arc=2*pi):
 x,y,z=p
 return pathline([[(x,y+r*cos(i*arc/steps),z+r*sin(i*arc/steps)),(x+r*cos(i*arc/steps),y,z+r*sin(i*arc/steps)),(x+r*cos(i*arc/steps),y+r*sin(i*arc/steps),z)][axis] for i in range(steps+1)],thick,m,arc==2*pi)
def oval(p,d,m,rot=(0,0,0),n=24):
 key=('oval',n,m)
 if key not in meshes:
  vs=[];fs=[]
  for j in range(17):
   z=pi*(j/16-.5)
   for i in range(n):
    a=2*pi*i/n;vs.append((cos(a)*cos(z),sin(a)*cos(z),sin(z)))
    if j:
     k=j*n+i;u=j*n+(i+1)%n;fs.append((k-n,u-n,u,k))
  o=geo('Moulded piece',vs,fs,m,p,True);meshes[key]=o.data
 else:o=obj(meshes[key],'Moulded piece',m,p)
 o.scale=d;o.rotation_euler=rot
 return o
def shell(sections,m,n=36,fold=0,sub=1):
 v=[];f=[]
 for j,(x,y,z,rx,ry) in enumerate(sections):
  for i in range(n):
   a=2*pi*i/n;k=j*n+i;go=j*n+(i+1)%n
   s=1+fold*(sin(a*6+j*1.7)+.55*cos(a*13-j*2.7))
   v.append((x+rx*cos(a)*s,y+ry*sin(a)*s,z+fold*.087*sin(a*3+j)))
   if j:f.append((k-n,go-n,go,k))
 f+=[tuple(reversed(range(n))),tuple(range(len(v)-n,len(v)))]
 o=geo('Shaped cloth',v,f,m,smooth=True)
 if sub:
  mod=o.modifiers.new('Tailoring','SUBSURF');mod.render_levels=sub;mod.levels=sub
 return o
def limb(a,b,r,material,start=1,end=1):
 x,y,z=Vector(a);u,v,w=Vector(b);ls=[]
 for j in range(21):
  t=j/20;wrinkle=1+.034*sin(t*46)+(.05*sin(t*87)if t<.29 or t>.82 else 0)
  rack=wrinkle*(.86+.17*sin(t*pi)+.07*sin(t*3*pi))*r*(start*(1-t)+end*t)
  ls.append((x+(u-x)*t,y+(v-y)*t,z+(w-z)*t,rack,rack*1.05))
 return shell(ls,material,24,.032)
font=bpy.data.fonts.load('C:/Windows/Fonts/arialbd.ttf')
def text3(txt,p,size,m,rot=(pi/2,0,0),depth=.002):
 data=bpy.data.curves.new('Mark','FONT');data.body=txt;data.size=size;data.extrude=depth;data.font=font;data.align_x='CENTER';data.align_y='CENTER'
 return obj(data,'Mark',m,p,rot)
def light(p,target,energy,size,c,kind='AREA'):
 data=bpy.data.lights.new('Lamp',kind);data.color=rgb(c)[:3];data.energy=energy
 if kind=='AREA':data.shape='DISK';data.size=size
 if kind=='SUN':data.angle=.115
 o=obj(data,'Lamp',None,p);o.rotation_euler=(Vector(target)-Vector(p)).to_track_quat('-Z','Y').to_euler()
 return o
def shoot(tag,eye,aim,lens=40,aperture=4,fd=None):
 data=bpy.data.cameras.new(tag);camera=obj(data,tag,None,eye);camera.rotation_euler=(Vector(aim)-Vector(eye)).to_track_quat('-Z','Y').to_euler();sc.camera=camera
 data.lens=lens;data.dof.use_dof=aperture>0;data.dof.focus_distance=(Vector(eye)-Vector(fd or aim)).length;data.dof.aperture_fstop=max(.5,aperture)
 mode='draft' if 'draft' in sys.argv else 'final'
 sc.render.resolution_percentage=58 if mode=='draft' else 100
 sc.cycles.samples=4 if mode=='draft' else 15
 sc.render.filepath=str(path/((mode+'-'if mode=='draft' else '')+tag+'.png'));bpy.ops.render.render(write_still=True)
