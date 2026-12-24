# "inside" aisle: shared bits. RAW = what pull.mjs took out of the pages
#   blender -b --python i_x.py -- look [ids]   quick unbaked pictures -> TMP/look_<script>.jpg      -- make [ids]   the real files through shelf.finish + a sheet
import sys,os,time,math,json,random; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from r_lib import *; from shelf import _py
import r_lib, w_common
from w_common import flatten,turn,car_parts,centre_of
RAW='C:/Users/lilli/AppData/Local/Temp/claude/s/317588541935/scratchpad/ware_inside/raw/'; LOOK=TMP+'/look/'; os.makedirs(LOOK,exist_ok=True); PIC=TMP+'/pic/'; os.makedirs(PIC,exist_ok=True)
_beam=S.beam
def _b2(s,p,q,w,h=None,*a,**k): _beam(s,p,q,w,w if h is None else h,*a,**k)
S.beam=_b2
def bsdf(m): return next((n for n in m.node_tree.nodes if n.type=='BSDF_PRINCIPLED'),None) if m and m.use_nodes else None
def alpha_of(m): b=bsdf(m); return 1 if b is None or b.inputs['Alpha'].links else b.inputs['Alpha'].default_value
def P(name,col=(.5,.5,.5),rough=.5,metal=0,emit=0,img=None,emi=None):
    """a plain finish; col '#hex' or linear. img: picture on the 'uv' map"""
    c=hx(col) if isinstance(col,str) else col; m=bpy.data.materials.new(name); m['done']=1; m.use_nodes=True; b=bsdf(m); b.inputs['Base Color'].default_value=(*c,1); b.inputs['Roughness'].default_value=rough; b.inputs['Metallic'].default_value=metal
    if emit: b.inputs['Emission Color'].default_value=(*(hx(emi) if emi else c),1); b.inputs['Emission Strength'].default_value=emit
    if img:
        nt=m.node_tree; t=nt.nodes.new('ShaderNodeTexImage'); t.image=bpy.data.images.load(img,check_existing=True); nt.links.new(t.outputs[0],b.inputs['Base Color'])
        if emit: nt.links.new(t.outputs[0],b.inputs['Emission Color'])
    return m
def weld(obs,ang=None):
    """raw files have every triangle apart: join them again, keep the hard edges, make smooth shading"""
    for o in obs:
        act(o); bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT')
        try: bpy.ops.mesh.remove_doubles(threshold=1e-5,use_sharp_edge_from_normals=ang is None)
        except TypeError: bpy.ops.mesh.remove_doubles(threshold=1e-5)
        bpy.ops.object.mode_set(mode='OBJECT')
        if o.data.has_custom_normals: bpy.ops.mesh.customdata_custom_splitnormals_clear()
        o.data.polygons.foreach_set('use_smooth',[True]*len(o.data.polygons))
        if ang is not None: o.data.set_sharp_from_angle(angle=math.radians(ang))
    return obs
def raw(id,ang=None,keep0=False):
    obs=load(RAW+id+'.glb'); W=[o.matrix_world.copy() for o in obs]
    for o,w in zip(obs,W): o.parent=None; o.matrix_world=w
    dead=[o for o in obs if not keep0 and o.data.materials and all(alpha_of(m)<.06 for m in o.data.materials)]
    dn={o.name for o in dead}; obs=[o for o in obs if o.name not in dn]
    for n in dn: bpy.data.objects.remove(bpy.data.objects[n])
    for o in obs:   # single-user, transforms applied, so sizes and texture directions are plain
        if o.data.users>1: o.data=o.data.copy()
        o.data.transform(o.matrix_world); o.matrix_world=Matrix.Identity(4)
    return weld(obs,ang)
def box(o): c=np.array([tuple(<email>) for v in o.data.vertices]); return c.min(0),c.max(0)
def boxes(obs): b=[box(o) for o in obs]; return np.min([x[0] for x in b],0),np.max([x[1] for x in b],0)
def rm(o): bpy.data.objects.remove(o)
def imgname(m):
    for n in (m.node_tree.nodes if m and m.use_nodes else []):
        if n.type=='TEX_IMAGE' and n.image: return n.image.name
    return ''
def grain(o,along_u,axis=None):
    """turn the wood picture so the grain runs along the piece"""
    me=o.data; lo,hi=box(o); L=axis if axis is not None else int(np.argmax(hi-lo)); uv=me.uv_layers[0].data
    for p in me.polygons:
        li=list(p.loop_indices)[:3]; a,b,c=[me.vertices[me.loops[i].vertex_index].co for i in li]; ua,ub,uc=[Vector(uv[i].uv) for i in li]; e1,e2=b-a,c-a; n=e1.cross(e2)
        if n.length<1e-10: continue
        n.normalize(); d=Vector((0,0,0)); d[L]=1; d=d-n*d.dot(n)
        if d.length<.3: continue
        # solve d = s e1 + t e2
        A=np.array([[e1.x,e2.x],[e1.y,e2.y],[e1.z,e2.z]]); st=np.linalg.lstsq(A,np.array(d),rcond=None)[0]; g=(ub-ua)*st[0]+(uc-ua)*st[1]
        if (abs(g.x)<abs(g.y))==along_u:
            for i in p.loop_indices: u=uv[i].uv; uv[i].uv=(u[1],u[0])
def setmat(o,m): o.data.materials.clear(); o.data.materials.append(m); o.data.polygons.foreach_set('material_index',[0]*len(o.data.polygons)); return o
def split_z(o,z,lo_m,hi_m):
    """paint a glass shell by height: what is in it below z, clear above"""
    bm=bmesh.new(); bm.from_mesh(o.data); bmesh.ops.bisect_plane(bm,geom=bm.verts[:]+bm.edges[:]+bm.faces[:],plane_co=(0,0,z),plane_no=(0,0,1)); bm.to_mesh(o.data); bm.free(); o.data.materials.clear(); o.data.materials.append(lo_m); o.data.materials.append(hi_m)
    for p in o.data.polygons: p.material_index=int(p.center.z>z)
    return o
def text(lines,w,h,out,bg='#ffffff',fg='#111111',font='arialbd.ttf',pad=.06,extra=''):
    """a small sign picture. lines: [(text,size as part of height,y centre 0-1,colour or None)]"""
    out=PIC+out; _py("""
import sys,json; from PIL import Image,ImageDraw,ImageFont
out,w,h,bg,fg,font,lines,extra=sys.argv[1:]; w=int(w); h=int(h); im=Image.new('RGB',(w,h),bg); d=ImageDraw.Draw(im); exec(extra)
for t,s,y,c in json.loads(lines):
    k=int(s*h)
    while 1:
        f=ImageFont.truetype('C:/Windows/Fonts/'+font,k); b=d.textbbox((0,0),t,font=f)
        if b[2]-b[0]<w*.92 or k<8: break
        k=int(k*.94)
    d.text(((w-b[2]-b[0])/2,y*h-(b[3]+b[1])/2),t,font=f,fill=c or fg)
im.save(out)
""",out,w,h,bg,fg,font,json.dumps(lines),extra); return out
def quad(pts,m,name='q'):
    """flat picture: pts = bottom-left, bottom-right, top-right, top-left"""
    me=bpy.data.meshes.new(name); me.from_pydata([tuple(p) for p in pts],[],[(0,1,2,3)]); u=me.uv_layers.new(name='uv'); [setattr(u.data[i],'uv',q) for i,q in enumerate(((0,0),(1,0),(1,1),(0,1)))]; me.materials.append(m); o=bpy.data.objects.new(name,me); bpy.context.scene.collection.objects.link(o); return o
def one(obs,name='body'):
    """all of them as one object (keeps materials and pictures)"""
    for o in obs:
        for u in list(o.data.uv_layers)[1:]: o.data.uv_layers.remove(u)
        if o.data.uv_layers: o.data.uv_layers[0].name='uv'
        cs=o.data.color_attributes
        for a in [q for q in cs if q.name!='c']: cs.remove(a)
    return w_common.join(obs,name)
def move(obs,x=0,y=0,z=0,rz=0,sc=1): return flatten(obs,Matrix.Translation((x,y,z))@Matrix.Rotation(math.radians(rz),4,'Z')@Matrix.Scale(sc,4))
def tofloor(obs): lo,hi=boxes(obs); return move(obs,-(lo[0]+hi[0])/2,-(lo[1]+hi[1])/2,-lo[2])
def slim(o,n):
    t=tris(o)
    if t>n: act(o); d=o.modifiers.new('d','DECIMATE'); d.ratio=n/t; bpy.ops.object.modifier_apply(modifier='d')
    return o
def grid_sheet(files,out,cell=300,cols=7):
    _py("""
import sys,os; from PIL import Image,ImageDraw
out,cell,cols,*fs=sys.argv[1:]; cell=int(cell); cols=int(cols); n=len(fs); c=min(cols,n); r=(n+c-1)//c; S=Image.new('RGB',(c*cell,r*(cell+16)),(40,36,32)); D=ImageDraw.Draw(S)
for i,f in enumerate(fs):
    try: S.paste(Image.open(f).convert('RGB').resize((cell,cell)),(i%c*cell,i//c*(cell+16)))
    except Exception as e: print(f,e)
    D.text((i%c*cell+6,i//c*(cell+16)+cell+2),os.path.basename(f).split('.')[0],fill=(255,240,220))
S.save(out,quality=86)
""",out,cell,cols,*files)
def looks(items,out,view=(-.9,-1.5,.75),res=300):
    fs=[]
    for n,f in items:
        reset(); gpu(); stdmats()
        try: obs=f(); rk_materials(); shot(LOOK+n+'.webp',[o for o in obs if o.type=='MESH'],view,res=res,samples=14); fs.append(LOOK+n+'.webp')
        except Exception as e: import traceback; traceback.print_exc(); print('LOOK FAILED',n,e)
    grid_sheet(fs,out)
THINGS={}; THINGS_FIG=[None]
def thing(id,view=(-.9,-1.5,.75),zoom=1.12,after=None,tk=None,**kw):
    """@thing('the-id',view,...finish options)"""
    def d(fn): THINGS[id]=(fn,view,zoom,tk or {},kw); return fn
    return d
def main(tag):
    a=sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else ['make']; mode=a[0]; ids=a[1:] or list(THINGS); fs=[]; bad=[]
    for id in ids:
        fn,view,zoom,tk,kw=THINGS[id]; t=time.time(); reset(); gpu(); stdmats(); random.seed(5)
        try:
            obs=[o for o in fn() if o.type=='MESH']; bpy.context.view_layer.update(); rk_materials()
            if mode=='look': f=LOOK+id+'.webp'; shot(f,obs,view,zoom,res=360,samples=20,**tk); fs.append(f); print('LOOKED',id,T3(obs),[round(float(v),2) for v in (boxes(obs)[1]-boxes(obs)[0])],flush=True); continue
            kw=dict(kw); (THINGS_FIG[0] if kw.pop('fig',0) else finish)(id,obs,thumb=False,**kw); fin=[o for o in bpy.context.scene.objects if o.name.startswith('x_')]; shot(SITE+'assets/thumb/%s.webp'%id,fin,view,zoom,**tk); fs.append(SITE+'assets/thumb/%s.webp'%id)
        except Exception as e:
            import traceback; traceback.print_exc(); bad.append(id)
        print('TOOK',id,round(time.time()-t,1),flush=True)
    if fs: grid_sheet(fs,TMP+'/%s_%s.jpg'%(mode,tag),340 if mode=='look' else 300,6 if mode=='look' else 7)
    print('BAD',bad,flush=True)
# ---- more helpers (20:57+) ----
def nm(obs,*w): return [o for o in obs if any(o.name.startswith(q) for q in w)]
def named(obs,fn): return [o for o in obs if fn(o)]
def drop(obs,L):
    names={o.name for o in L}; keep=[o for o in obs if o.name not in names]
    for n in names: bpy.data.objects.remove(bpy.data.objects[n])
    return keep
def dice(obs,test,b=0):
    """replace rounded boxes (300 triangles each) by plain or softly cut ones of the same size: test(o) says which"""
    out=[]
    for o in obs:
        if not test(o): out.append(o); continue
        lo,hi=box(o); m=o.data.materials[0]; k=S(o.name); k.m('x'); c=(lo+hi)/2; d=hi-lo; bb=min(b,min(d)*.3); k.box(c[0],c[1],lo[2],d[0],d[1],d[2],bb); q=K.build(k,smooth=False); setmat(q,m); bpy.data.objects.remove(o); out.append(q)
    return out
def lin(h): return tuple(hx(h))
def glow(obs,pal,s=1.0):
    """light colours went white-ish on the way out: put the page's own back. pal: list of '#hex'"""
    done=set()
    for o in obs:
        for m in o.data.materials:
            if not m or m.name in done: continue
            done.add(m.name); b=bsdf(m)
            if not b or b.inputs['Emission Color'].links or b.inputs['Base Color'].links: continue
            e=b.inputs['Emission Color'].default_value; st=b.inputs['Emission Strength'].default_value
            if st<=0 or max(e[:3])<.45: continue
            def far(h): c=np.minimum(1,np.array(lin(h))*3); return float(np.abs(c-np.minimum(1,np.array(e[:3])*st)).sum())
            h=min(pal,key=far); b.inputs['Emission Color'].default_value=(*lin(h),1); b.inputs['Emission Strength'].default_value=s; b.inputs['Base Color'].default_value=(*lin(h),1); b.inputs['Roughness'].default_value=.5
def bevel(obs,w=.01,seg=1,ang=40):
    for o in obs:
        act(o); d=o.modifiers.new('b','BEVEL'); d.width=w; d.segments=seg; d.limit_method='ANGLE'; d.angle_limit=math.radians(ang); d.harden_normals=False; bpy.ops.object.modifier_apply(modifier='b'); o.data.polygons.foreach_set('use_smooth',[True]*len(o.data.polygons)); o.data.set_sharp_from_angle(angle=math.radians(35))
    return obs
def clip(o,axis,at,keep_low=True):
    bm=bmesh.new(); bm.from_mesh(o.data); n=[0,0,0]; n[axis]=1; c=[0,0,0]; c[axis]=at; bmesh.ops.bisect_plane(bm,geom=bm.verts[:]+bm.edges[:]+bm.faces[:],plane_co=c,plane_no=n,clear_outer=keep_low,clear_inner=not keep_low); bm.to_mesh(o.data); bm.free(); return o
def stand(k,w,d,h=.05,plate=None,saddles=(),wood='#4a2f1d'):
    """a wooden display base with a brass name plate; saddles: (x, height, half width) of the cradles that hold a hull"""
    k.m('walnut' if 'walnut' in bpy.data.materials else 'satin',wood); k.rbox((0,0,h/2),(w,d,h),.012,2); k.m('brass' if 'brass' in bpy.data.materials else 'satin','#c79a4a')
_paint=paint
def paint(ob,fn,mats=None):
    if 'c' not in ob.data.color_attributes: ob.data.color_attributes.new('c','FLOAT_COLOR','CORNER')
    return _paint(ob,fn,mats)

# ---- helpers of the Seam Room and after ----
def B3(o):
    """bounds in the page's own numbers: x0,y0,z0,x1,y1,z1 (y up)"""
    lo,hi=box(o); return (lo[0],lo[2],-hi[1],hi[0],hi[2],-lo[1])
def trim(obs,x0,y0,z0,x1,y1,z1,e=.004):
    """drop every triangle that reaches out of the page box (walls, skirting boards)"""
    out=[]
    for o in obs:
        bm=bmesh.new(); bm.from_mesh(o.data); bad=[v for v in bm.verts if not(x0-e<=v.co.x<=x1+e and y0-e<=v.co.z<=y1+e and z0-e<=-v.co.y<=z1+e)]
        fs={f for v in bad for f in v.link_faces}; bmesh.ops.delete(bm,geom=list(fs),context='FACES'); bm.to_mesh(o.data); n=len(bm.faces); bm.free()
        if n: out.append(o)
        else: rm(o)
    return out
def kill(obs,test): return drop(obs,[o for o in obs if test(o,B3(o),tris(o))])
def at3(obs,x,z,rz=0): return move(obs,-x,z,0) if not rz else move(move(obs,-x,z,0),rz=rz)
def scr_note(id,obs,pts):
    lo,hi=boxes(obs); c=((lo[0]+hi[0])/2,(lo[1]+hi[1])/2,lo[2]); q=[[round(float(p[i]-c[i]),4) for i in range(3)] for p in pts]; f='C:/Users/lilli/AI-Shared/agents/dello/the-mall-stock/inside/src/screens.json'
    d=json.load(open(f)) if os.path.exists(f) else {}; d[id]=q; json.dump(d,open(f,'w')); print('NOTE screen',id,q,flush=True)
