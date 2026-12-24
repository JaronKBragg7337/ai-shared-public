# the five big rides again as moving parts: one node per part, its origin on the axis it turns round. Cut from the finished shelf files, so look, material and pictures stay the same
from f_mats import *
import json as js, struct, bisect, shelf
OUT=shelf.SITE+'assets/ride/'; os.makedirs(OUT,exist_ok=True); NUM='C:/Users/lilli/AI-Shared/agents/dello/the-mall-stock/fair/stock/moving.json'
gl=lambda v,n=4:[round(float(v[0]),n)+0.0,round(float(v[2]),n)+0.0,round(-float(v[1]),n)+0.0]     # our (x,y,z) is the web's (x,z,-y)
def bring(id):
    A=shelf.load(shelf.SITE+'assets/shelf/%s.glb'%id); D={}
    for o in A:
        n=o.name.split('.')[0]; o.data=o.data.copy(); T=o.matrix_world.translation.copy(); o.parent=None; o.data.transform(o.matrix_world); o.matrix_world=Matrix.Identity(4); D[n]=(o,T)
    return D
def part(name,obs,at):
    act(obs[0]); [q.select_set(q in obs) for q in bpy.context.view_layer.objects]; bpy.context.view_layer.objects.active=obs[0]
    if len(obs)>1: bpy.ops.object.join()
    o=bpy.context.view_layer.objects.active; o.name=name+'__'; o.data.transform(Matrix.Translation(-Vector(at))); o.location=Vector(at); return o
def ship_out(id,parts):
    for o in parts: o.name=o.name.replace('__',''); o.data.name=o.name
    [q.select_set(q in parts) for q in bpy.context.view_layer.objects]; bpy.context.view_layer.objects.active=parts[0]; m0=parts[0].data.materials[0]
    for o in parts: o.data.materials.clear(); o.data.materials.append(m0)
    m0.name=id+'_s'; p=OUT+id+'.glb'
    bpy.ops.export_scene.gltf(filepath=p,export_format='GLB',use_selection=True,export_yup=True,export_apply=False,export_materials='EXPORT',export_image_format='WEBP',export_animations=False,export_cameras=False,export_lights=False,export_vertex_color='NONE',export_extras=False,export_copyright='',export_draco_mesh_compression_enable=True,export_draco_mesh_compression_level=6,export_draco_position_quantization=13 if 'carousel' in id else 14,export_draco_normal_quantization=8,export_draco_texcoord_quantization=12)
    # the pictures exactly as they were: put the shelf file's own bytes back
    def rd(f): b=open(f,'rb').read(); n=struct.unpack('<I',b[12:16])[0]; return js.loads(b[20:20+n]),b[28+n:]
    a,ab=rd(shelf.SITE+'assets/shelf/%s.glb'%id); j,jb=rd(p); role=lambda q:{'c':q['materials'][0]['pbrMetallicRoughness']['baseColorTexture']['index'],'o':q['materials'][0]['pbrMetallicRoughness']['metallicRoughnessTexture']['index'],'e':q['materials'][0].get('emissiveTexture',{}).get('index')}
    src=lambda q,t:q['textures'][t].get('extensions',{}).get('EXT_texture_webp',{}).get('source',q['textures'][t].get('source')); by=lambda q,b,i:b[q['bufferViews'][q['images'][i]['bufferView']].get('byteOffset',0):][:q['bufferViews'][q['images'][i]['bufferView']]['byteLength']]
    new={}; ra,rj=role(a),role(j)
    for k in ra:
        if ra[k] is not None and rj[k] is not None: new[j['images'][src(j,rj[k])]['bufferView']]=by(a,ab,src(a,ra[k]))
    bn=b''
    for i,v in enumerate(j['bufferViews']):
        d=new.get(i,jb[v.get('byteOffset',0):v.get('byteOffset',0)+v['byteLength']]); bn+=b'\0'*(-len(bn)%4); v['byteOffset']=len(bn); v['byteLength']=len(d); bn+=d
    bn+=b'\0'*(-len(bn)%4); j['buffers'][0]['byteLength']=len(bn); q=js.dumps(j,separators=(',',':')).encode(); q+=b' '*(-len(q)%4); open(p,'wb').write(struct.pack('<4sII',b'glTF',2,28+len(q)+len(bn))+struct.pack('<I4s',len(q),b'JSON')+q+struct.pack('<I4s',len(bn),b'BIN\0')+bn)
    print('NOTE ride',id,round(os.path.getsize(p)/1024),'KB was',round(os.path.getsize(shelf.SITE+'assets/shelf/%s.glb'%id)/1024),[(o.name,[round(x,3) for x in gl(o.location)],tris(o)) for o in parts],'pictures kept',len(new))
def say(id,d): a=js.load(open(NUM,encoding='utf8')) if os.path.exists(NUM) else {}; a[id]=d; js.dump(a,open(NUM,'w',encoding='utf8'),indent=1)
def islands(o):
    V=np.empty(len(o.data.vertices)*3); o.data.vertices.foreach_get('co',V); V=V.reshape(-1,3); u,inv=np.unique(np.round(V,4),axis=0,return_inverse=True); inv=inv.ravel(); p=list(range(len(u)))
    def f(x):
        while p[x]!=x: p[x]=p[p[x]]; x=p[x]
        return x
    for q in o.data.polygons:
        a=f(inv[q.vertices[0]]); [p.__setitem__(f(inv[k]),a) for k in q.vertices[1:]]
    return V,np.array([f(x) for x in inv])
def lift_out(o,vert):
    """the faces whose points are in vert become their own piece"""
    q=o.copy(); q.data=o.data.copy(); bpy.context.scene.collection.objects.link(q)
    for t,keep in((q,True),(o,False)):
        bm=bmesh.new(); bm.from_mesh(t.data); bm.verts.ensure_lookup_table(); bmesh.ops.delete(bm,geom=[v for v in bm.verts if bool(vert[v.index])!=keep],context='VERTS'); bm.to_mesh(t.data); bm.free()
    return q
def wheel(id):
    D=bring(id); hub=D['wheel'][1]; pins=[]
    for i in range(8): p=D['gondola_%d'%(i+1)][1]-hub; pins.append([round(math.degrees(math.atan2(p.z,p.x))%360,3),round(math.hypot(p.x,p.z),4)])
    ps=[part('still',[D['base'][0]],(0,0,0)),part('turn',[D['wheel'][0]],hub)]; at=D['gondola_1'][1]
    for i in range(4): o,T=D['gondola_%d'%(i+1)]; o.data.transform(Matrix.Translation(at-T)); ps.append(part('car' if i==0 else 'car%d'%i,[o],at))     # red, yellow, teal, cream, all hanging from the first pin
    [bpy.data.objects.remove(D['gondola_%d'%i][0]) for i in range(5,9)]
    say(id,dict(cars=dict(nodes=['car','car1','car2','car3'],colours=['red','yellow','teal','cream'],note='all four hang from the first pin in the file; pin i takes cars[i % 4]'),axis=dict(part='turn',axis='z',at=gl(hub),turns='positive angle = counterclockwise seen from the front (+z)'),pins=dict(count=8,note='[angle in degrees from +x toward +y, distance from the hub]; car position = hub + distance*(cos, sin, 0) of angle + turn angle; the car itself is never turned',list=pins),seat=dict(part='car',at=[.10,-.36,.12],look=[.55,0,.84],note='between rail and roof; the ring passes in front of +z, the clearest views are to the sides (+x or -x)'))); ship_out(id,ps)
def carousel(id):
    D=bring(id); H=[(n,o,T) for n,(o,T) in D.items() if n.startswith('horse')]; lo=min(T.z for _,_,T in H); hi=max(T.z for _,_,T in H); poles=[]; G={'A':[],'B':[]}
    for n,o,T in H:
        V,L=islands(o); m=np.zeros(len(V),bool)
        for l in np.unique(L):
            if np.ptp(V[L==l][:,2])>2: m|=L==l
        p=lift_out(o,m); z=[v.co.z for v in p.data.vertices]; a,b=min(z),max(z)
        for v in p.data.vertices: v.co.z=.20 if v.co.z<(a+b)/2 else 4.12
        poles.append(p); G['A' if T.z<(lo+hi)/2 else 'B'].append(o)
    ps=[part('still',[D['base'][0]],(0,0,0)),part('turn',[D['turning'][0],*poles],(0,0,0)),part('horseA',G['A'],(0,0,0)),part('horseB',G['B'],(0,0,0))]; r=round(hi-lo,3)
    say(id,dict(axis=dict(part='turn',axis='y',at=[0,0,0],also=['horseA','horseB'],turns='positive angle = the way the horses run'),up=dict(horseA=dict(rest=0,**{'from':-.12,'to':r+.05}),horseB=dict(rest=0,**{'from':-r-.12,'to':.05}),note='metres to add to y. Rest is how they stand now: A low, B %.2f higher. The brass poles belong to turn and stay put, the horses slide on them. For a natural run: A = %.3f*(1-cos t), B = -%.3f*(1-cos t)'%(r,r/2,r/2)),seat=dict(part='horseA',at=[3.35,2.34,.46],look=[.18,0,-1],note='in the saddle of the outer horse at +x, its brass pole just left of the view; it runs toward -z'))); ship_out(id,ps)
def tower(id):
    D=bring(id); c=D['carriage']; say(id,dict(axis=dict(part='car',axis='y',at=gl(c[1]),moves='straight up and down, no turning'),up=dict(car=dict(rest=0,**{'from':0,'to':9.3}),note='metres to add to y; at 9.3 the ring stops 18 cm under the crown'),seat=dict(part='car',at=[.62,1.02,1.22],look=[0,0,1],note='front right seat, facing out'))); ship_out(id,[part('still',[D['base'][0]],(0,0,0)),part('car',[c[0]],c[1])])
def pirate(id):
    D=bring(id); c=D['ship']; say(id,dict(axis=dict(part='swing',axis='z',at=gl(c[1]),limit_deg=37,note='swings freely to 45 without touching the legs or the ground; 37 is what the game uses, one swing there and back takes 8.7 s'),seat=dict(part='swing',at=[2.86,round(3.55+.25+.45+.78-5.18,3),0],look=[-1,0,0],note='bench near the bow, facing the mast'))); ship_out(id,[part('still',[D['base'][0]],(0,0,0)),part('swing',[c[0]],c[1])])
def track():
    LAY=[(-4.6,1.55,5.05),(0,1.55,5.15),(4.55,1.62,5.0),(6.55,3.15,2.4),(6.85,5.95,-.6),(5.35,8.55,-3.4),(2.35,9.15,-4.85),(-1.0,5.6,-4.55),(-3.4,2.05,-2.95),(-4.2,3.6,-.4),(-2.6,4.85,1.85),(.65,2.95,3.0),(3.4,2.6,1.4),(2.0,2.2,-1.4),(-1.2,2.0,-1.85),(-3.6,1.9,.6),(-5.65,1.7,3.0)]; P=[Vector((x,-z,y)) for x,y,z in LAY]; n=len(P)
    def cat(u): u=(u%1)*n; i=int(u); t=u-i; a,b,c,d=(P[(i+j)%n] for j in(-1,0,1,2)); return .5*((2*b)+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-a-3*c+d)*t**3)
    D=[cat(i/2400) for i in range(2401)]; L=[0]; [L.append(L[-1]+(b-a).length) for a,b in zip(D,D[1:])]; T=L[-1]
    def at(q): q=(q%1)*T; i=min(2399,max(0,bisect.bisect_left(L,q)-1)); f=(q-L[i])/max(1e-9,L[i+1]-L[i]); return D[i].lerp(D[i+1],f)
    def frame(q): p=at(q); f=(at(q+.004)-at(q-.004)).normalized(); r_=f.cross(Vector((0,0,1))).normalized(); u=r_.cross(f); h=lambda v:math.atan2(v.y,v.x); a=(at(q+.018)-at(q+.010)).normalized(); b=(at(q-.010)-at(q-.018)).normalized(); d=h(a)-h(b); d=math.atan2(math.sin(d),math.cos(d)); bk=max(-.75,min(.75,-d*1.5)); R=Matrix.Rotation(bk,3,f); return p,f,R@r_,R@u
    return frame,T
def coaster(id):
    D=bring(id); frame,T=track(); c,at_=D['car_1']; p,f,r_,u=frame(.045); off=at_-p; print('NOTE coaster shift',[round(x,4) for x in off],'base',[round(x,4) for x in D['base'][1]]); M=Matrix((r_,-f,u)).transposed().to_4x4()
    c.data.transform(Matrix.Translation(-at_)); c.data.transform(Rz(90)@M.inverted()); X=np.array([tuple(v.co) for v in c.data.vertices]); print('NOTE car',np.round(X.min(0),3),np.round(X.max(0),3)); c.data.transform(Matrix.Translation(at_)); bpy.data.objects.remove(D['car_2'][0])
    N=160; pts=[];ups=[]
    for i in range(N): q=frame(i/N); pts.append(gl(q[0]+off,3)); ups.append(gl(q[3],4))
    say(id,dict(axis=dict(part='car',note='set the car on the path point; its +x points along the track (toward the next point) and its +y along the up vector. The file leaves it standing at point %.1f'%(.045*N)),path=dict(closed=True,count=N,length=round(T,2),step=round(T/N,4),lift='points %d to %d are the chain lift, the station is around point 8'%(round(.175*N),round(.315*N)),points=pts,up=ups),up='see path.up, one per point',seat=dict(part='car',at=[.40,1.34,.24],look=[1,0,0],note='front row; a second car sits 2.6 m of track behind the first'))); q=part('car',[c],at_); ship_out(id,[part('still',[D['base'][0]],(0,0,0)),q])
if __name__=='__main__': run({'parkworks-sky-wheel':wheel,'parkworks-carousel':carousel,'parkworks-drop-tower':tower,'parkworks-pirate-ship':pirate,'parkworks-coaster':coaster})
