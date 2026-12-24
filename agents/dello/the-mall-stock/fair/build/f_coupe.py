# the red coupe from Last Light, again: true gaps between its panels, see-through dark glass over a real cabin, a coat of lacquer in the roughness
from f_mats import *
from f_park import load
import w_common as W, json as js, struct, shelf
CS='C:/Users/lilli/AppData/Local/Temp/claude/s/317588541935/scratchpad/mall_wheels/src/coupe.glb'
def thin(o,ratio):
    """fewer points; Blender's own collapse already holds on to open rims"""
    if ratio>=1: return o
    act(o); m=o.modifiers.new('d','DECIMATE'); m.ratio=ratio; bpy.ops.object.modifier_apply(modifier='d'); return o
def cut(o,gap=.0034,depth=.020):
    """pull the rim back a little and fold it inward: a rolled panel edge with a dark slot next to it"""
    bm=bmesh.new(); bm.from_mesh(o.data); bmesh.ops.remove_doubles(bm,verts=bm.verts,dist=2e-4); bm.normal_update(); nf=0; tw=[f for f in bm.faces if abs((c:=f.calc_center_median()).x)>.80 and abs(f.normal.x)>.6 and f.normal.x*c.x<0]
    for f in tw: f.normal_flip()       # the model we started from has strips of side skin that look inward along the wheel arches
    if tw: print('NOTE side skin turned out',o.name,len(tw))
    bm.normal_update()
    for v in list(bm.verts):      # a bite the thinning took out of a rim: two rim edges with a narrow wedge of nothing between them
        r=[e for e in v.link_edges if len(e.link_faces)==1]
        if len(r)!=2 or len(v.link_faces)<3: continue
        a,c=(e.other_vert(v) for e in r); full=sum(f.calc_angle() for l in v.link_loops for f in (l,)) if 0 else sum(l.calc_angle() for l in v.link_loops)
        if full<math.radians(285) or (a.co-v.co).angle(c.co-v.co)>math.radians(75): continue
        try: f=bm.faces.new((a,v,c))
        except ValueError: continue
        f.normal_update(); f.smooth=True; f.material_index=v.link_faces[0].material_index
        if f.normal.dot(v.normal)<0: f.normal_flip()
        nf+=1
    if nf: print('NOTE bites filled',o.name,nf)
    fl=0
    for _ in range(4):      # faces that look the other way than most of their neighbours
        bad=[f for f in bm.faces if (q:=[e for e in f.edges if len(e.link_faces)==2]) and sum(not e.is_contiguous for e in q)*2>len(q)]
        if not bad: break
        done=set()
        for f in bad:
            if any(g in done for e in f.edges for g in e.link_faces): continue
            f.normal_flip(); done.add(f); fl+=1
    if fl: print('NOTE turned the right way out',o.name,fl)
    bm.normal_update()
    tw=[f for f in bm.faces if abs((c:=f.calc_center_median()).x)>.80 and abs(f.normal.x)>.6 and f.normal.x*c.x<0]
    for f in tw: f.normal_flip()
    if tw: print('NOTE and again',o.name,len(tw)); bm.normal_update()
    ed=[e for e in bm.edges if len(e.link_faces)==1]; vs={v for e in ed for v in e.verts}; mv={}
    for v in vs:
        c=Vector((0,0,0)); n=0
        for e in v.link_edges:
            if len(e.link_faces)==1:
                f=e.link_faces[0]; t=(e.verts[1].co-e.verts[0].co).normalized(); q=f.normal.cross(t); q=q if q.dot(f.calc_center_median()-e.verts[0].co)>0 else -q; c+=q; n+=1
        mv[v]=(c.normalized() if c.length>1e-6 else Vector((0,0,0)),v.normal.copy())
    for v,(c,n) in mv.items(): v.co+=c*gap
    r=bmesh.ops.extrude_edge_only(bm,edges=ed)['geom']; nv=[g for g in r if isinstance(g,bmesh.types.BMVert)]; src={}
    for v in nv:
        s=min((e.other_vert(v) for e in v.link_edges if e.other_vert(v) in mv),key=lambda q:(q.co-v.co).length); v.co=s.co-mv[s][1]*depth-mv[s][0]*gap*.2
    old=set(vs); o.data.materials.append(bpy.data.materials['slot']); k=len(o.data.materials)-1; new=set(nv)
    for f in bm.faces:
        if any(v in new for v in f.verts): f.material_index=k
    bm.to_mesh(o.data); bm.free(); return len(ed)
def split(o): act(o); [q.select_set(q is o) for q in bpy.context.view_layer.objects]; b=set(bpy.data.objects); bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT'); bpy.ops.mesh.separate(type='MATERIAL'); bpy.ops.object.mode_set(mode='OBJECT'); return [o]+[q for q in bpy.data.objects if q not in b]
def coupe(id):
    A=load(CS); wl=[]
    for k in('fl','fr','rl','rr'): r=bpy.data.objects['wheel_%s_spin'%k]; wl.append([r,*[c for c in r.children_recursive if c.type=='MESH']] if r.type=='MESH' else [c for c in r.children_recursive if c.type=='MESH'])
    drop=[o for o in A if o.name.startswith('driver') or o.data.materials and o.data.materials[0] and o.data.materials[0].name.startswith('driver')]; [A.remove(o) for o in drop]; [bpy.data.objects.remove(o) for o in drop]; W.turn(A,180)
    for o in bpy.data.objects:
        if o.type!='MESH': o.name='e_'+o.name
    inw={o for g in wl for o in g}; B=[q for o in A if o not in inw for q in split(o)]; mn=lambda o:o.data.materials[o.data.polygons[0].material_index].name.split('.')[0] if len(o.data.polygons) else ''
    # lacquer: deep red with a little depth to it, almost mirror smooth, dust and stone chips low down
    s=M_('lac'); z=s.n('SeparateXYZ',{0:s.pos()}).outputs[2]; n=s.noise(3.2,4); low=s.math('MULTIPLY',s.ramp(z,.46,.20),s.ramp(s.noise(7,6,rough=.72),.36,.66)); fl=s.noise(900,1); e=s.edge(.0035)
    c=s.mix(s.ramp(n,.3,.7),(.340,.0065,.010),(.400,.0085,.012)); c=s.mix(s.ramp(fl,.60,.75,0,.22),c,(.62,.05,.04)); c=s.mix(s.math('MULTIPLY',e,.35),c,(.66,.10,.08)); c=s.mix(s.math('MULTIPLY',low,.30),c,(.20,.155,.12)); s.put(c,s.math('ADD',s.ramp(s.noise(26,3),.3,.7,.085,.135),s.math('MULTIPLY',low,.42)),.10)
    M_('slot').put((.004,.004,.005),.9,0); s=M_('trimm'); s.put(s.mix(s.ramp(s.noise(60,4),.3,.7),(.018,.018,.020),(.032,.032,.034)),s.ramp(s.noise(140,3),.3,.7,.48,.66),0); M_('gloss').put((.010,.010,.011),.12,0); M_('grl').put((.008,.008,.009),.5,0); M_('plt').put((.75,.75,.72),.35,0); metal('ex',(.62,.62,.62),.22,.3,40,dark=.35); s=M_('intr'); s.put(s.mix(s.ramp(s.noise(22,4),.3,.7),(.055,.052,.050),(.095,.088,.080)),.72,0)
    s=M_('hide'); h=s.pic(KT+'brown_leather.webp',3.4); s.put(s.mix(.62,h,(.42,.215,.10)),.48,0); M_('gls').put((.010,.014,.016),.05,0); M_('lens').put((.03,.03,.035),.10,.3); s=M_('bulb'); s.put((.90,.92,.94),.10,.25,emit=(.9,.92,1),k=.22); M_('tail').put((.42,.006,.006),.12,0,emit=(.6,.01,.01),k=.10); M_('brk').put((.24,.003,.003),.14,0); metal('rimm',(.66,.67,.69),.20,.25,40,dark=.45); M_('barr').put((.045,.045,.048),.45,.4); metal('dsc',(.42,.42,.43),.30,.5,70,dark=.4); paint('cal',(.60,.40,.02),.30); s=M_('rub'); s.put(s.mix(s.ramp(s.noise(14,5),.35,.7),(.020,.020,.021),(.050,.046,.042)),.84,0)
    MM=dict(paint='lac',trim='trimm',pillar='gloss',gap='slot',liner='slot',grille='grl',plate='plt',exhaust='ex',interior='intr',seat='hide',glass='gls',lamp_brake='brk',lamp_lens='lens',lamp_head='bulb',rim='rimm',lamp_tail='tail',caliper='cal',rubber='rub',barrel='barr',disc='dsc')
    R=dict(paint=.74,trim=.38,pillar=.6,gap=.6,liner=.30,grille=.6,interior=.30,seat=.6,glass=.42,lamp_brake=.6,lamp_lens=.6,lamp_head=.6,rim=.62,lamp_tail=.5,exhaust=.45,rubber=.17,barrel=.5,disc=.35,caliper=1); keep=[]; glass=[]; edges=0
    from mathutils.bvhtree import BVHTree
    pv=[];pf=[]
    for o in B:
        if mn(o)=='paint': k=len(pv); pv+=[<email> for v in o.data.vertices]; pf+=[[k+q for q in p.vertices] for p in o.data.polygons]
    TR=BVHTree.FromPolygons(pv,pf); mid=Vector((0,0,.6))
    for o in B:
        m=mn(o)
        if not m or m=='lamp_cover': bpy.data.objects.remove(o); continue
        o.data=o.data.copy(); o.data.transform(o.matrix_world); o.matrix_world=Matrix.Identity(4); weld(o,2e-4); thin(o,R.get(m,1))
        if m=='gap':      # the old painted lines become the floor of the slots
            for v in o.data.vertices:
                h,n,_,d=TR.find_nearest(v.co)
                if d<.03: n=n if n.dot(h-Vector((0,h.y,.45)))>0 else -n; v.co=h-n*.017
        o.data.materials.clear(); o.data.materials.append(bpy.data.materials[MM[m]])
        if m=='paint': edges+=cut(o)
        if m=='paint' and o.data.has_custom_normals and o.name.startswith('body'):      # the turned faces would keep their old inward light
            [q.select_set(q is o) for q in bpy.context.view_layer.objects]; bpy.context.view_layer.objects.active=o; bpy.ops.mesh.customdata_custom_splitnormals_clear(); print('NOTE stored shading cleared',o.name)
        shadeauto(o,42); (glass if m=='glass' else keep).append(o)
    WH=[]
    for g in wl:
        q=[]
        for o in g: at=o.matrix_world.translation.copy(); q+= [(p,at) for p in split(o)]
        at=q[0][1]; P=[]
        for p,_ in q:
            m=mn(p); p.data=p.data.copy(); p.data.transform(p.matrix_world); p.matrix_world=Matrix.Identity(4); weld(p,2e-4); act(p); d=p.modifiers.new('d','DECIMATE'); d.ratio=R.get(m,1); bpy.ops.object.modifier_apply(modifier='d')
            if m=='rim': bm=bmesh.new(); bm.from_mesh(p.data); n0=len(bm.faces); bmesh.ops.holes_fill(bm,edges=[e for e in bm.edges if len(e.link_faces)==1],sides=10); bmesh.ops.recalc_face_normals(bm,faces=bm.faces); print('NOTE hub holes filled',len(bm.faces)-n0); bm.to_mesh(p.data); bm.free()
            p.data.materials.clear(); p.data.materials.append(bpy.data.materials[MM[m]]); shadeauto(p,40); P.append(p)
        j=join(P,'w'); j.data.transform(Matrix.Translation(-at)); j.location=at; WH.append(j)
    bpy.context.view_layer.update(); xs=sum(w.location.x for w in WH)/4; ys=sum(w.location.y for w in WH)/4
    for w in WH: w.name='wheel_'+('f' if w.location.y<ys else 'r')+('r' if w.location.x<xs else 'l')
    old=js.load(open('C:/Users/lilli/AI-Shared/agents/dello/the-mall/build/meta/%s.json'%id)); print('NOTE old',old.get('parts'),old['size'],old['tris'],'rim edges',edges,'wheels',[(w.name,[round(v,2) for v in w.location],tris(w)) for w in WH])
    from collections import Counter
    c=Counter(); [c.update({o.data.materials[0].name:tris(o)}) for o in keep+glass]; print('NOTE by finish',dict(c)); G=join(glass,'glass'); body=join(keep,'body')
    finish(id,[body,*WH,G],size=2048,shelf=1024,parts=True,view=(-1.25,-1.3,.5),ao_dist=.16,ao=.62,q=66,oq=50,cs=8,boost={'lac':1.15,'rub':.5,'slot':.3,'intr':.6,'trimm':.7,'rimm':1.2},thumb=False)
    for p,nm in((shelf.SITE+'get/%s.glb'%id,id),(shelf.SITE+'assets/shelf/%s.glb'%id,id+'_s')):
        d=open(p,'rb').read(); n=struct.unpack('<I',d[12:16])[0]; j=js.loads(d[20:20+n]); rest=d[20+n:]; m=j['materials'][0]; g=js.loads(js.dumps(m)); g['name']=nm+'_glass'; g['pbrMetallicRoughness']['baseColorFactor']=[1,1,1,.62]; g['alphaMode']='BLEND'; m.pop('alphaMode',None); j['materials']=[m,g]
        for nd in j['nodes']:
            if 'mesh' in nd and nd['name'].startswith('glass'): [q.__setitem__('material',1) for q in j['meshes'][nd['mesh']]['primitives']]
        b=js.dumps(j,separators=(',',':')).encode(); b+=b' '*(-len(b)%4); open(p,'wb').write(struct.pack('<4sII',b'glTF',2,20+len(b)+len(rest))+struct.pack('<I4s',len(b),b'JSON')+b+rest)
    fin=[o for o in bpy.context.scene.objects if o.name.startswith('x_')]; gg=next(o for o in fin if 'glass' in o.name); m=gg.data.materials[0].copy(); gg.data.materials[0]=m; b=m.node_tree.nodes['Principled BSDF']; b.inputs['Alpha'].default_value=.62; shelf.picture(shelf.SITE+'assets/thumb/%s.webp'%id,fin,(-1.25,-1.3,.5)); shelf.picture(shelf.TMP+'/coupe_side.webp',fin,(-1.5,-.35,.32)); shelf.picture(shelf.TMP+'/coupe_back.webp',fin,(1.1,1.4,.5))
if __name__=='__main__': run({'summit-sports-coupe':coupe})
