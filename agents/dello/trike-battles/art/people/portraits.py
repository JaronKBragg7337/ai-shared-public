# The row of faces on the start page. Three steps in one file:
#   python portraits.py pose ; (blender) portraits.py ; python portraits.py join        all of it:  bash portraits.sh
import sys,os,math; sys.dont_write_bytecode=True; HERE=os.path.dirname(os.path.abspath(__file__)).replace('\\','/'); sys.path.insert(0,HERE); import numpy as np
SITE=HERE+'/../../site/lab/trike-battles/a/people/'; WHO=['p%d'%i for i in range(6)]; BG='#1d4840'; TEAM='#d9482f'
LOOK=dict(p0=(30,-16,5),p1=(-28,14,-3),p2=(27,-15,4),p3=(-30,17,-5),p4=(28,-15,4),p5=(-27,14,-5))          # body turn, head back toward us, tilt
def step1():
    from look import Glb,SITE as S; from PIL import Image
    for w in WHO:
        G=Glb(S+w+'.glb'); M=G.world('stand',.08); by,hy,tp=[math.radians(a) for a in LOOK[w]]; R=lambda ax,a:(lambda c,s:np.array({'y':[[c,0,s],[0,1,0],[-s,0,c]],'z':[[c,-s,0],[s,c,0],[0,0,1]],'x':[[1,0,0],[0,c,-s],[0,s,c]]}[ax]))(math.cos(a),math.sin(a))
        def under(n,r):
            i=G.name[n]; o=M[i][:3,3].copy(); T=np.eye(4); T[:3,:3]=r; T[:3,3]=o-r@o
            def go(j): M[j]=T@M[j]; [go(c) for c in G.nodes[j].get('children',[])]
            go(i)
        under('neck_01',R('y',hy*.4)); under('head',R('y',hy*.6)@R('z',tp)@R('x',math.radians(-2))); K=M[G.joints]@G.IB; A=np.einsum('vk,vkij->vij',G.W,K[G.Jn]); B=R('y',by); V=(np.einsum('vij,vj->vi',A[:,:3,:3],G.V)+A[:,:3,3])@B.T; N=np.einsum('vij,vj->vi',A[:,:3,:3],G.N)@B.T; e=B@(M[G.name['head']]@np.array([0,.075,.0,1]))[:3]
        im=np.asarray(Image.open(S+w+'.webp').convert('RGBA'),'f4')/255; b=G.ex['team']; n=im.shape[0]; x0,y0,x1,y1=[int(round(v*n)) for v in b]; lin=lambda c:np.where(c<=.04045,c/12.92,((c+.055)/1.055)**2.4); srgb=lambda c:np.where(c<=.0031308,c*12.92,1.055*np.maximum(c,1e-8)**(1/2.4)-.055); col=lin(np.array([int(TEAM[i:i+2],16)/255 for i in(1,3,5)])); im=im.copy(); q=lin(im[y0:y1,x0:x1,:3]); im[y0:y1,x0:x1,:3]=srgb(np.clip(q*col*4.2,0,1)); Image.fromarray((im*255).astype('u1')).save(HERE+'/out/po_%s.png'%w); np.savez(HERE+'/out/po_%s.npz'%w,V=V,N=N,U=G.U,F=G.F,e=e)
def step2():
    import bpy; from mathutils import Vector
    for w in WHO:
        bpy.ops.wm.read_factory_settings(use_empty=True); sc=bpy.context.scene; p=bpy.context.preferences.addons['cycles'].preferences; p.compute_device_type='OPTIX'; p.get_devices(); [setattr(d,'use',d.type=='OPTIX') for d in p.devices]; sc.render.engine='CYCLES'; sc.cycles.device='GPU'; sc.cycles.samples=96; sc.cycles.use_denoising=True; sc.render.film_transparent=True; sc.view_settings.view_transform='Standard'; sc.view_settings.exposure=0; sc.render.resolution_x,sc.render.resolution_y=640,800
        Z=np.load(HERE+'/out/po_%s.npz'%w); ax=lambda a:np.stack([a[:,0],-a[:,2],a[:,1]],1); V,N=ax(Z['V']),ax(Z['N']); me=bpy.data.meshes.new(w); me.from_pydata(V.tolist(),[],Z['F'].tolist()); uv=me.uv_layers.new(name='u'); u=Z['U'][Z['F']].reshape(-1,2).copy(); u[:,1]=1-u[:,1]; uv.data.foreach_set('uv',u.astype('f4').ravel()); me.polygons.foreach_set('use_smooth',[True]*len(me.polygons)); N=N/np.maximum(np.linalg.norm(N,axis=1,keepdims=True),1e-9); me.normals_split_custom_set_from_vertices(N.tolist()); o=bpy.data.objects.new(w,me); sc.collection.objects.link(o)
        m=bpy.data.materials.new('m'); m.use_nodes=True; nt=m.node_tree; t=nt.nodes.new('ShaderNodeTexImage'); t.image=bpy.data.images.load(HERE+'/out/po_%s.png'%w); bs=nt.nodes['Principled BSDF']; nt.links.new(t.outputs[0],bs.inputs['Base Color']); c=nt.nodes.new('ShaderNodeMath'); c.operation='GREATER_THAN'; c.inputs[1].default_value=.4; nt.links.new(t.outputs[1],c.inputs[0]); nt.links.new(c.outputs[0],bs.inputs['Alpha']); bs.inputs['Roughness'].default_value=.62; bs.inputs['Specular IOR Level'].default_value=.35; me.materials.append(m)
        W=bpy.data.worlds.new('w'); sc.world=W; W.use_nodes=True; W.node_tree.nodes['Background'].inputs[0].default_value=(.80,.88,1,1); W.node_tree.nodes['Background'].inputs[1].default_value=.50
        def area(loc,size,power,col): l=bpy.data.lights.new('a','AREA'); l.size=size; l.energy=power; l.color=col; a=bpy.data.objects.new('a',l); a.location=E+Vector(loc); a.rotation_euler=(-Vector(loc)).to_track_quat('-Z','Y').to_euler(); sc.collection.objects.link(a)
        e=Z['e']; E=Vector((e[0],-e[2],e[1])); area((-1.3,-1.6,1.0),1.0,58,(1,.93,.82)); area((1.5,-1.2,.1),1.6,13,(.85,.93,1)); area((.9,1.5,1.0),.9,38,(1,.95,.86))
        cam=bpy.data.cameras.new('c'); cam.lens=85; cam.sensor_width=36; cam.sensor_fit='VERTICAL'; cam.sensor_height=36; co=bpy.data.objects.new('c',cam); T=E+Vector((0,0,{'p1':-.005,'p4':-.005,'p5':-.030}.get(w,-.050))); d={'p1':.53,'p4':.50}.get(w,.445)*85/36; co.location=T+Vector((0,-d,.10)); co.rotation_euler=(T-co.location).to_track_quat('-Z','Y').to_euler(); sc.collection.objects.link(co); sc.camera=co; sc.render.filepath=HERE+'/out/po_%s_r.png'%w; bpy.ops.render.render(write_still=True); print('SAY',w)
def step3():
    from PIL import Image,ImageFilter,ImageEnhance
    s=Image.new('RGB',(960,200),BG)
    for i,w in enumerate(WHO): r=Image.open(HERE+'/out/po_%s_r.png'%w).convert('RGBA'); b=Image.new('RGBA',r.size,BG); r2=ImageEnhance.Color(r.convert('RGB')).enhance(1.14); r2.putalpha(r.getchannel('A')); b.alpha_composite(r2); s.paste(b.convert('RGB').resize((160,200),Image.LANCZOS).filter(ImageFilter.UnsharpMask(.7,45,0)),(i*160,0))
    s.save(SITE+'faces.webp',quality=90,method=6); s.resize((1920,400),Image.LANCZOS).save(HERE+'/out/faces_big.png'); print('faces.webp',os.path.getsize(SITE+'faces.webp')//1024,'KB')
if 'pose' in sys.argv: step1()
elif 'join' in sys.argv: step3()
else: step2()
