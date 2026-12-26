# The violin maker's workshop from HB Render. Shapes come from hb-render/room (read only), thinned for the hand; the bow is new.
#   blender -b --python b_violin.py -- <ids>
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from l3_common import *
ROOM='C:/Users/lilli/AI-Shared/agents/dello/hb-render/room'; WP='C:/Users/lilli/Projects/hb-render-dello/assets/workshop/'; sys.path.append(ROOM)
import shapes as S, violin as V
src=open(ROOM+'/build.py',encoding='utf8').read().split('S.seed(5); V.FINE=1.; shell()')[0]; B={'__file__':ROOM+'/build.py','__name__':'room'}; exec(compile(src,'room','exec'),B); sys.path.insert(0,HERE)
at,nrm=S.at,S.nrm; PI=math.pi; SP=1/.24
#            colour, roughness, picture, repeats per metre, metal
MT={'beech':((1.05,1.,.95),.55,'beech',1.,0),'walnut':((1.35,1.18,1.08),.42,'walnut',1.,0),'boards':((1.3,1.2,1.1),.6,'boards',1.,0),'maple':((1.,.98,.94),.55,'maple',SP,0),'spruce':((1.02,1.,.95),.55,'spruce',SP,0),'shaving':((1.08,1.,.88),.6,'spruce',SP,0),
 'ebony':((.015,.0125,.0115),.34,0,0,0),'steel':((.62,.61,.60),.30,0,0,1),'brass':((.80,.56,.24),.28,0,0,1),'copper':((.80,.42,.26),.28,0,0,1),'iron':((.060,.057,.055),.50,0,0,0),'string':((.70,.69,.68),.28,0,0,1),'leather':((.150,.058,.026),.45,0,0,0),'paper':((.80,.73,.58),.9,0,0,0),'felt':((.050,.105,.085),.95,0,0,0),
 'glue':((.34,.16,.04),.12,0,0,0),'enamel':((.035,.095,.078),.14,0,0,0),'enamelw':((.80,.77,.68),.25,0,0,0),'oxblood':((.20,.026,.018),.22,0,0,0),'bristle':((.10,.065,.035),.7,0,0,0),'cord':((.05,.045,.04),.8,0,0,0),'bulb':((1.,.78,.46),.3,0,0,0),'dark':((.012,.010,.009),.9,0,0,0),'hair':((.84,.80,.70),.5,0,0,0),'bone':((.86,.82,.72),.3,0,0,0),'pearl':((.78,.80,.78),.12,0,0,0),'mug':((.66,.63,.55),.18,0,0,0),
 'glassup':((.52,.56,.53),.05,0,0,0),'honeyline':((.80,.52,.20),.08,0,0,0),'glass':((.30,.34,.33),.04,0,0,0),'amber':((.42,.135,.012),.05,0,0,0),'red':((.27,.022,.010),.05,0,0,0),'honey':((.62,.30,.045),.05,0,0,0),'dye':((.020,.045,.12),.05,0,0,0),'gutwrap':((.62,.61,.58),.32,0,0,1),'pern':((.30,.085,.030),.24,'walnut',3.,0)}
def fid(top,back): return top,back
for k_,(t,b) in dict(v=((.70,.235,.030),(.62,.180,.025)),v2=((.98,.56,.14),(.95,.50,.13)),v3=((.44,.092,.022),(.40,.072,.019))).items(): MT[k_+'_top']=(t,.20,'spruce',SP,0); MT[k_+'_back']=(b,.19,'maple',SP,0); MT[k_+'_neck']=(tuple(c*.95 for c in b),.22,'maple',SP,0)
def wmat(n,mask=None):
    key=n+('+'+mask[0] if mask else ''); m=bpy.data.materials.get(key)
    if m: return m
    col,ro,pic,sc,me=MT[n][:5]; ex=MT[n][5] if len(MT[n])>5 else {}; m=bpy.data.materials.new(key); m.use_nodes=True; nt=m.node_tree; b=nt.nodes['Principled BSDF']; N=nt.nodes.new; K_=nt.links.new; v=N('ShaderNodeVertexColor'); v.layer_name='c'
    def mul(a,c): x=N('ShaderNodeMix'); x.data_type='RGBA'; x.blend_type='MULTIPLY'; x.clamp_result=False; x.inputs[0].default_value=1; K_(a,x.inputs[6]); (K_(c,x.inputs[7]) if hasattr(c,'links') else setattr(x.inputs[7],'default_value',c)); return x.outputs[2]
    o=mul(v.outputs[0],(*col,1))
    if pic: u=N('ShaderNodeUVMap'); u.uv_map='uv'; q=N('ShaderNodeMapping'); q.inputs['Scale'].default_value=(sc,sc,1); K_(u.outputs[0],q.inputs[0]); t=N('ShaderNodeTexImage'); t.image=bpy.data.images.load(pic if '/' in pic else WP+pic+'.jpg',check_existing=True); K_(q.outputs[0],t.inputs[0]); o=mul(o,t.outputs[0]); t.extension='EXTEND' if ex.get('ext') else 'REPEAT'
    if n in('pearl','hair'):
        g=N('ShaderNodeTexCoord'); q=N('ShaderNodeMapping'); q.inputs['Scale'].default_value=(1,1,1) if n=='pearl' else (8.,.03,8.); z=N('ShaderNodeTexNoise'); z.inputs['Scale'].default_value=260 if n=='pearl' else 330; z.inputs['Detail'].default_value=2; K_(g.outputs['Object'],q.inputs[0]); K_(q.outputs[0],z.inputs[0]); r=N('ShaderNodeValToRGB'); K_(z.outputs[0],r.inputs[0]); e=r.color_ramp.elements; C=[(.30,(.62,.74,.78)),(.45,(.92,.90,.86)),(.56,(.86,.70,.74)),(.70,(.66,.84,.76))] if n=='pearl' else [(.35,(.62,.55,.42)),(.60,(1.05,1.03,.98))]
        e[0].position,e[0].color=C[0][0],(*C[0][1],1); e[1].position,e[1].color=C[-1][0],(*C[-1][1],1)
        for a_,c_ in C[1:-1]: x_=e.new(a_); x_.color=(*c_,1)
        o=mul(o,r.outputs[0])
    if mask: u=N('ShaderNodeUVMap'); u.uv_map='uv'; q=N('ShaderNodeMapping'); q.inputs['Scale'].default_value=(1/.22,1/.366,1); q.inputs['Location'].default_value=(.5,.005/.366,0); K_(u.outputs[0],q.inputs[0]); t=N('ShaderNodeTexImage'); t.image=bpy.data.images.load(mask[1],check_existing=True); t.image.colorspace_settings.name='Non-Color'; K_(q.outputs[0],t.inputs[0]); o=mul(mul(o,t.outputs[0]),(1.33,1.33,1.33,1))
    if ex.get('n'): i2=N('ShaderNodeTexImage'); i2.image=bpy.data.images.load(ex['n'],check_existing=True); i2.image.colorspace_settings.name='Non-Color'; K_(q.outputs[0],i2.inputs[0]); g=N('ShaderNodeNormalMap'); g.uv_map='uv'; g.inputs[0].default_value=ex.get('ns',.8); K_(i2.outputs[0],g.inputs[1]); K_(g.outputs[0],b.inputs['Normal'])
    if ex.get('e'): K_(o,b.inputs['Emission Color']); b.inputs['Emission Strength'].default_value=ex['e']
    K_(o,b.inputs['Base Color']); b.inputs['Roughness'].default_value=ro; b.inputs['Metallic'].default_value=me
    if n=='bulb': K_(o,b.inputs['Emission Color']); b.inputs['Emission Strength'].default_value=1
    return m
TINT={'beech':(1.35,1.30,1.22),'walnut':(1.7,1.6,1.5),'boards':(1.5,1.4,1.3)}
def _boxfix():
    """the workshop's block leaves pin holes at its corners when the edges have a middle row: fan the corner out to every edge point"""
    import inspect; q=inspect.getsource(S.box); i=q.index("                for d in((1,0,0),(0,1,0),(0,0,1),(.577,.577,.577))"); j=q.index("    P=np.array(P); N=np.array(N); U=boxuv")
    q=q[:i]+"""                n=np.array((.57735,)*3)*S; P.append(S*(h-b)+n*b); N.append(n); W.append(wear); I=np.eye(3)
                for c in range(3):
                    for k in range(seg+1): t=k/seg*math.pi/2; n=(math.cos(t)*I[c]+math.sin(t)*I[(c+1)%3])*S; P.append(S*(h-b)+n*b); N.append(n); W.append(wear)
                    for k in range(seg): w=o+1+c*(seg+1)+k; x=(w,w+1,o); F.append(x if sx*sy*sz>0 else x[::-1])
"""+q[j:]
    exec(q,S.__dict__); B['box']=S.box
    if hasattr(V,'box'): V.box=S.box
_boxfix()
def wmesh(parts,name,masks={},dec=None,angle=40,weld=1e-5,wear=.45):
    """parts from the workshop kit -> one object. dec = keep about this many triangles"""
    P=[];F=[];U=[];Cc=[];mi=[];mats=[];o=0
    for p in parts:
        n=len(p['P']); w=np.clip(p['W'],0,1)[:,None]*wear; t=np.array(TINT.get(p['m'],(1,1,1))); c=(1-w)+w*t; c=c*(1+(p['r']-.5)*(.24 if p['m'] in('beech','walnut','boards','maple','spruce') else 0)); c=c*p['C'] if 'C' in p else c; P.append(p['P']); U.append(p['U']); Cc.append(c); F.append(p['F']+o); o+=n; mm=wmat(p['m'],masks.get(p.get('key',p['m'])))
        if mm not in mats: mats.append(mm)
        mi+=[mats.index(mm)]*len(p['F'])
    P=np.vstack(P); F=np.vstack(F); U=np.vstack(U); Cc=np.vstack(Cc); bad=np.array([len(set(f))<3 for f in F.tolist()]); F=F[~bad]; mi=np.array(mi)[~bad]
    me=bpy.data.meshes.new(name); me.from_pydata(P.tolist(),[],F.tolist()); [me.materials.append(m) for m in mats]; me.polygons.foreach_set('material_index',mi.astype(np.int32)); me.polygons.foreach_set('use_smooth',np.ones(len(F),bool)); u=me.uv_layers.new(name='uv'); u.data.foreach_set('uv',U[F.ravel()].astype(np.float32).ravel()); ca=me.color_attributes.new('c','FLOAT_COLOR','CORNER'); ca.data.foreach_set('color',np.column_stack([Cc,np.ones(len(Cc))])[F.ravel()].astype(np.float32).ravel()); me.update()
    bm=bmesh.new(); bm.from_mesh(me); bmesh.ops.remove_doubles(bm,verts=bm.verts,dist=weld); bmesh.ops.dissolve_degenerate(bm,dist=weld,edges=bm.edges); bm.to_mesh(me); bm.free(); ob=bpy.data.objects.new(name,me); bpy.context.scene.collection.objects.link(ob)
    if dec and tris(ob)>dec: act(ob); d=ob.modifiers.new('d','DECIMATE'); d.ratio=dec/tris(ob); bpy.ops.object.modifier_apply(modifier='d'); me=ob.data
    me.set_sharp_from_angle(angle=math.radians(angle)); print('PART',name,tris(ob)); return ob
def take(fn,seed=5,fine=.5):
    S.PARTS.clear(); S.seed(seed); V.FINE=fine; B['R'].seed(21); fn(); r=list(S.PARTS); S.PARTS.clear(); return r
Rx=lambda d:S.rot('x',d); UP=np.array([[1,0,0,0],[0,0,-1,0],[0,1,0,0],[0,0,0,1.]])      # stands a violin on its end, strings toward -y
# ---------------------------------------------------------------- the violin itself, with a clean, light mesh
def halfline(step=5):
    a,b,c=(np.asarray(V.spline(q,n))/1000 for q,n in((V.LOW,14),(V.MID,12),(V.UP,14))); pick=lambda q:np.vstack([q[:-1][::step],q[-1:]]); h=np.vstack([pick(a),pick(b),pick(c)]); h[:,1]=np.maximum.accumulate(h[:,1]); h[0,0]=h[-1,0]=0; return h
def ring(h): return np.vstack([h,(h*[-1,1])[-2:0:-1]])
def plate2(m,z,sgn,h,edge=.0036,key=None):
    """arched plate: rows across at every outline point, more columns near the edge where the channel is"""
    D=np.array([0,.0022,.0050,.0078,.0110,.0165,.027,.045]); w=h[:,0]; y=h[:,1]; f=np.minimum(1,w/.062)[:,None]; xs=np.maximum(w[:,None]-D[None]*f,0); X=np.hstack([-xs,np.zeros((len(h),1)),xs[:,::-1]]); Y=np.repeat(y[:,None],X.shape[1],1); Z=V.arch(X,Y)+edge; Z[0]=Z[-1]=edge; Z[:,0]=Z[:,-1]=edge; n=X.shape[1]; k=len(h)
    P=np.stack([X,Y,Z*sgn+z],2).reshape(-1,3); i=(np.arange(k-1)[:,None]*n+np.arange(n-1)).ravel(); F=np.concatenate([np.stack([i,i+1,i+n+1],1),np.stack([i,i+n+1,i+n],1)]); F=F if sgn>0 else F[:,::-1]
    q=P[F]; ar=np.linalg.norm(np.cross(q[:,1]-q[:,0],q[:,2]-q[:,0]),axis=1); F=F[ar>1e-11]; W=np.zeros(len(P)); p=S.add(m,P,np.tile([0,0,sgn],(len(P),1)),P[:,:2],F,W,r=.5,fixuv=True); p['key']=key or m
    O=ring(h); q=len(O); d=nrm(np.roll(O,-1,0)-np.roll(O,1,0)); en=np.stack([d[:,1],-d[:,0]],1); P=[];F=[];R=5
    for j in range(R): t=j/(R-1)*PI; P.append(np.column_stack([O+en*math.sin(t)*edge*.42,np.full(q,z+sgn*(edge/2+math.cos(t)*edge/2))]))
    for j in range(R-1): a=np.arange(q)+j*q; b=(np.arange(q)+1)%q+j*q; t=np.concatenate([np.stack([a+q,b+q,b],1),np.stack([a+q,b,a],1)]); F.append(t if sgn>0 else t[:,::-1])
    P=np.vstack(P); p=S.add(m,P,np.column_stack([np.tile(en,(R,1)),np.zeros(len(P))]),P[:,:2],np.vstack(F),np.ones(len(P))*.8,r=.5,fixuv=True); p['key']=key or m
def mask(top,seed=3,dust=.0,worn=.0,plain=False):
    """what is painted on a plate: inlaid border line, f-holes, darker varnish toward the edges, rubbed patches"""
    p=SH.TMP+'/mask_%d_%d_%d.png'%(top,seed,plain); h=V.half(); O=ring(h); c=V.spline(V.FH,9)/1000; t=np.linspace(0,1,len(c)); w=.0020+.0042*np.exp(-((t-.5)/.27)**2)+.0004; w=np.where((t<.10)|(t>.90),.0034,w); en=V.outline(-.0044); np.savez(SH.TMP+'/mask.npz',O=O,c=c,w=w,p=en)
    SH._py("""
import sys,math,numpy as np; from PIL import Image,ImageDraw,ImageFilter
z=np.load(sys.argv[1]); out=sys.argv[2]; top=int(sys.argv[3]); seed=int(sys.argv[4]); dust=float(sys.argv[5]); worn=float(sys.argv[6]); plain=int(sys.argv[7]); W,H=1760,2928; s=8000; X=lambda q:[((x+.11)*s,H-(y+.005)*s) for x,y in q]
def blur(a,r): return np.asarray(Image.fromarray((np.clip(a,0,1)*255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(r)),np.float32)/255
m=Image.new('L',(W,H),0); ImageDraw.Draw(m).polygon(X(z['O']),fill=255); a=np.asarray(m,np.float32)/255; e1=blur(a,26); e2=blur(a,90); r=np.random.RandomState(seed)
def noise(fx,fy): g=Image.fromarray((r.rand(fy,fx)*255).astype(np.uint8)); return np.asarray(g.resize((W,H),Image.BICUBIC),np.float32)/255
n=noise(5,9)*.6+noise(13,22)*.3+noise(40,70)*.1; shade=.80+.24*np.clip((e2-.5)*2,0,1)-.16*(1-np.clip((e1-.5)*2,0,1)); shade*=1+(n-.5)*(.06 if plain else .22); C=np.repeat(shade[...,None],3,2)
if not plain:   # thinner varnish is more golden, thicker is redder
    k=np.clip((shade-.80)*2.4,0,1)[...,None]; C=C*(np.array([.96,.86,.70])*(1-k)+np.array([1.02,1.10,1.25])*k)
if worn:
    yy,xx=np.mgrid[0:H,0:W]; 
    for cx,cy,rx,ry in ((-.052,.300,.030,.045),(.050,.052,.036,.040),(.0,.175,.040,.110)): q=np.exp(-(((xx/s-.11-cx)/rx)**2+(((H-yy)/s-.005-cy)/ry)**2)*1.2)*worn*(.55+.9*n); C=C*(1+q[...,None]*np.array([.18,.45,.9]))
if dust: yy,xx=np.mgrid[0:H,0:W]; q=np.exp(-(((xx/s-.11)/.030)**2+(((H-yy)/s-.005-.185)/.022)**2))*dust; C=C*(1-q[...,None]*.0)+q[...,None]*np.array([.75,.70,.60])*.35
# the inlaid line: dark, light, dark
f=Image.new('L',(W,H),0); d=ImageDraw.Draw(f); L=X(np.vstack([z['p'],z['p'][:3]])); d.line(L,fill=255,width=12,joint='curve'); d.line(L,fill=120,width=4,joint='curve'); b=np.asarray(f.filter(ImageFilter.GaussianBlur(.8)),np.float32)/255
if top:
    g=Image.new('L',(W,H),0); d=ImageDraw.Draw(g)
    for q in(1,-1):
        c=z['c']*[q,1]; T=np.gradient(c,axis=0); T/=np.linalg.norm(T,axis=1)[:,None]; N=np.stack([T[:,1],-T[:,0]],1)*(z['w']/2)[:,None]; d.polygon(X(np.vstack([c+N,(c-N)[::-1]])),fill=255)
        for a_,b_,R in((29.4,191.6,.0033),(52.4,130.6,.0043)): x,y=X([(a_/1000*q,b_/1000)])[0]; d.ellipse([x-R*s,y-R*s,x+R*s,y+R*s],fill=255)
        i=len(c)//2; n_=N[i]/np.linalg.norm(N[i])
        for v in(-1,1): p=c[i]+n_*v*z['w'][i]*.45; t_=T[i]*.0012; d.polygon(X([p-t_,p+t_,p+n_*v*.0017]),fill=255)
    h=np.asarray(g.filter(ImageFilter.GaussianBlur(1)),np.float32)/255; soft=np.asarray(g.filter(ImageFilter.GaussianBlur(10)),np.float32)/255; C=C*(1-.30*np.clip(soft*1.6,0,1))[...,None]; b=np.maximum(b*.93,h)
C=C*(1-b[...,None]*np.array([.985,.98,.96])); Image.fromarray((np.clip(C/1.33,0,1)*255+.5).astype(np.uint8)).save(out)
""",SH.TMP+'/mask.npz',p,int(top),seed,dust,worn,int(plain)); return ('m%d%d%d'%(top,seed,plain),p)
def bridge(m,poly,th,T=None,b=.0005,*a,**k):
    if m!='maple' or len(poly)!=25: return SLAB(m,poly,th,T,b,*a,**k)
    h=[(0,10.4),(4.2,9.7),(8.2,7.2),(10.4,3.4),(11.2,0),(20.9,0),(20.7,1.5),(17.6,2.7),(15.8,5.4),(15.3,8.8),(16.6,11.4),(19.6,12.6),(20.3,14.0),(18.9,15.0),(15.6,14.2),(13.0,14.8),(11.9,16.8),(12.4,19.0),(14.4,20.4),(17.0,20.0),(18.6,19.0),(19.6,20.2),(19.3,23.2),(18.4,27.0),(17.2,29.6),(14.0,31.3),(9.0,32.7),(4.5,33.5),(0,33.8)]; h=[(x/1000,y/1000) for x,y in h]; o=h+[(-x,y) for x,y in h[-2:0:-1]]; n0=len(S.PARTS); SLAB(m,o,th,T,.00035)
    t=np.linspace(0,2*PI,25)[:-1]; H_=np.column_stack([16*np.sin(t)**3,13*np.cos(t)-5*np.cos(2*t)-2*np.cos(3*t)-np.cos(4*t)])/1000*.21; H_=H_[::-1]+[0,.0237]; SLAB('dark',H_,th+.0004,T@at(0,0,-.0002),.00005)
    I=np.linalg.inv(T)
    for p in S.PARTS[n0:]: q=p['P']@I[:3,:3].T+I[:3,3]; q[:,2]=th/2+(q[:,2]-th/2)*(1.05-.55*np.clip(q[:,1]/.034,0,1)); p['P']=q@T[:3,:3].T+T[:3,3]
SLAB=V.slab; V.slab=bridge
def fiddle(mats=('v_top','v_back','v_neck'),T=None,step=5,strings=True,fittings=True,chin=True,ribs=.030,necktris=3000,blacktris=5200,masks=None):
    """the violin of the workshop, lying on its back, scroll toward +y"""
    h=halfline(step); O0,P0,T0,F0=V.outline,V.plate,V.on_top,V.fhole
    def outl(g=0.):
        f=ring(h)
        if g: d=nrm(np.roll(f,-1,0)-np.roll(f,1,0)); f=f+np.stack([d[:,1],-d[:,0]],1)*g
        return f
    V.outline=outl; V.plate=lambda m,z,sgn=1,*a,**k:plate2(m,z,sgn,h,key='top' if sgn>0 else 'back'); V.on_top=lambda *a,**k:None; V.fhole=lambda *a:None
    try: parts=take(lambda:V.violin(*mats,strings=strings,fittings=fittings,chin=chin,ribs=ribs),5,.5)
    finally: V.outline,V.plate,V.on_top,V.fhole=O0,P0,T0,F0
    parts[0]['key']='ribs'; T=np.eye(4) if T is None else T
    for p in parts: A=T[:3,:3]; p['P']=p['P']@A.T+T[:3,3]
    keys={'top':masks[0],'back':masks[1]}; body=[p for p in parts if p.get('key') in('top','back','ribs')]; neck=[p for p in parts if p not in body and p['m']==mats[2]] if 0 else [p for p in parts if 'key' not in p and p['m']==mats[2]]; rest=[p for p in parts if 'key' not in p and p['m'] not in(mats[2],'string','maple','dark')]; br=[p for p in parts if 'key' not in p and p['m'] in('maple','dark') and p['m']!=mats[2]]; st=[p for p in parts if p['m']=='string']
    s=np.cbrt(abs(np.linalg.det(T[:3,:3]))); r=[wmesh(body,'body',keys,weld=2e-5*s,angle=46),wmesh(neck,'neck',dec=necktris,weld=1.5e-5*s,angle=44)]
    if rest: r.append(wmesh(rest,'fittings',dec=blacktris,weld=1.5e-5*s,angle=44))
    if br: r.append(wmesh(br,'bridge',weld=1e-5*s,angle=35))
    if st: r.append(wmesh(st,'strings',angle=80))
    return r
def violin(id):
    r=fiddle(masks=(mask(1,3,.5,.45),mask(0,4,0,.6)),step=5); done(id,r,size=2048,shelf=1024,q=84,ao=.6,ao_dist=.05,view=(-.75,-1.25,1.25),back=1.,under=1.)
    peek(id,'close',(0,-.18,.7),2.3,(-.6,-1.1,1.2),fine=False); peek(id,'fine',(0,-.18,.7),2.3,(-.6,-1.1,1.2),fine=True); peek(id,'scroll',(0,.40,.5),4,(-1.,-.6,.8)); peek(id,'bridge',(0,-.16,.75),5.5,(-.5,-1.2,.7)); thumb(id,38,(-.1,-.9,1.5),1.32)
def white(id):
    r=fiddle(('spruce','maple','maple'),masks=(mask(1,5,plain=True),mask(0,6,plain=True)),step=6,strings=False,fittings=False,necktris=2700)
    def flat():      # the neck's flat face, where the fingerboard will be glued
        y=np.linspace(-.006,.1385,9); w=np.interp(y,[-.006,.1385],[.0170,.0123]); P=np.vstack([np.column_stack([q*w,y,np.full(9,z)]) for q,z in((-1,-.0004),(-1,.0012),(1,.0012),(1,-.0004))]); F=[]
        for j in range(3): a=np.arange(8)+j*9; F.append(np.concatenate([np.stack([a,a+10,a+1],1),np.stack([a,a+9,a+10],1)]))
        F=np.vstack(F); p=P[F[16]]; F=F if np.cross(p[1]-p[0],p[2]-p[0])[2]>0 else F[:,::-1]; F=np.vstack([F,[(0,9,18),(0,18,27)]]); S.add('spruce',P,np.tile([0,0,1.],(len(P),1)),P[:,:2],F,None,at(0,.352,.030+.0036+.0045,rx=5.2)) if 0 else S.add('maple',P,np.tile([0,0,1.],(len(P),1)),P[:,:2],F,np.zeros(len(P)),at(0,.352,.030+.0036+.0045,rx=5.2))
    r.append(wmesh(take(flat),'flat')); done(id,r,size=2048,shelf=1024,q=80,ao=.6,ao_dist=.05,view=(-.75,-1.25,1.25),under=1.); peek(id,'close',(0,-.1,.7),2,(-.6,-1.1,1.2)); thumb(id,38,(-.1,-.9,1.5),1.32)
def cello(id):
    """standing on its own little walnut stand: a base board, a post behind the body, a padded yoke round the neck"""
    M=at(0,0,.265)@UP@at(rx=-8,s=2.10); r=fiddle(('v3_top','v3_back','v3_neck'),M,step=5,chin=False,ribs=.0545,necktris=2200,blacktris=2400,masks=(mask(1,7,.0,.25),mask(0,8,0,.3))); bpy.context.view_layer.update()
    for o in r:
        if o.name.startswith('strings'):      # cello strings are thicker than a violin's
            o.data.update(); nn=[v.normal.copy() for v in o.data.vertices]
            for v,n_ in zip(o.data.vertices,nn): v.co+=n_*.00055
    Mi=np.linalg.inv(np.array(M)); P=np.vstack([(np.column_stack([np.array([tuple(<email>) for v in o.data.vertices]),np.ones(len(o.data.vertices))])@Mi.T)[:,:3] for o in r if not o.name.startswith('strings')])
    bd=P[P[:,1]<.33]; zb=bd[:,2].min(); 
    def hit(a,b):      # first thing met on the way from a to b (violin's own measures), as a point in those measures
        A,Z=(Vector((<email>([*q,1]))[:3]) for q in(a,b)); best=None
        for o in r:
            if o.name.startswith('strings'): continue
            I=o.matrix_world.inverted(); ok,p_,_,_=o.ray_cast(I@A,(I.to_3x3()@(Z-A)).normalized())
            if ok: p_=o.matrix_world@p_; best=p_ if best is None or (p_-A).length<(best-A).length else best
        return (<email>([*best,1]))[:3]
    zn=hit((0,.440,-.2),(0,.440,0))[2]; wn=abs(hit((.1,.440,zn+.008),(0,.440,zn+.008))[0]); print('CELLO back',zb,'neck back',zn,'half width',wn,'y',P[:,1].min(),P[:,1].max(),flush=True)
    w=lambda x,y,z:tuple((<email>([x,y,z,1]))[:3]); p=w(0,.004,-.004); q0=w(0,-.06,-.004); k_=(q0[2]-.0345)/(p[2]-q0[2]); q=tuple(np.array(q0)-(np.array(p)-np.array(q0))*k_)
    def st():
        S.tube('steel',[p,q],.0046,n=12); S.lathe('ebony',[(0,0),(.017,0),(.017,.006),(.010,.009),(.0055,.0095)],at(q[0],q[1],.0315),20,.0008)
        zc=zb-.020; bot=np.array(w(0,-.05,zc)); top_=np.array(w(0,.440,zc)); d=(top_-bot)/np.linalg.norm(top_-bot); bot=bot-d*((bot[2]-.026)/d[2]); L=np.linalg.norm(top_-bot); cy=(q[1]+bot[1])/2+.01
        S.box('walnut',(.40,.40,.028),at(0,cy,.0036),.008,0); [S.lathe('felt',[(0,0),(.016,0),(.016,.004),(0,.004)],at(sx*.165,cy+sy*.165,0),14,.0004) for sx in(-1,1) for sy in(-1,1)]
        S.box('walnut',(.092,.070,.026),at(bot[0],bot[1]+.001,.0310),.006,0); print('CELLO POST foot',bot.round(3),'top',top_.round(3),'base middle',round(cy,3),'pin',np.round(q,3),flush=True); S.box('walnut',(.046,.026,L),at(*bot)@at(rx=-math.degrees(math.atan2(d[1],d[2]))),.006,2)
        R=at(*top_)@at(rx=-math.degrees(math.atan2(d[1],d[2]))); hw=wn*2.1; dep=(zn-zc)*2.1      # the yoke: an arm forward, then two padded fingers beside the neck
        def yoke(): S.box('walnut',(.040,dep-.012,.030),at(0,-(dep-.012)/2,-.030),.005,1); S.box('walnut',(hw*2+.052,.018,.036),at(0,-dep+.016,-.030),.005,0); [S.box('walnut',(.017,.062,.036),at(sx*(hw+.0175),-dep-.018,-.030),.006,1) for sx in(-1,1)]; S.box('felt',(hw*2+.012,.005,.030),at(0,-dep+.0055,-.030),.002,0); [S.box('felt',(.005,.050,.030),at(sx*(hw+.0070),-dep-.018,-.030),.002,0) for sx in(-1,1)]
        S.group(yoke,R)
    done(id,r+[wmesh(take(st),'stand')],size=2048,shelf=1024,q=82,ao=.6,ao_dist=.10,view=(-.55,-1.5,.35)); peek(id,'close',(0,-.2,.5),2.2,(-.5,-1.4,.3)); peek(id,'back',(0,0,.5),1.2,(.8,1.4,.4)); peek(id,'neck',(0,0,.80),3.4,(.9,-1.2,.2))
def bow(id):
    """new for the Mall: stick, hair, frog, silver winding. Lies on its side, tip toward +y, hair toward -x"""
    L=.728; y0=-.365
    def f():
        t=np.linspace(0,1,27); Y=y0+t*L*.985; cam=lambda t:-.0165*np.sin(np.clip(t,0,1)*PI)**1.15; x=.0155+cam(t); r=.00430-(.00430-.00265)*np.clip((t-.12)/.88,0,1)**.9; S.tube('pern',np.column_stack([x,Y,np.full(27,.0068)]),r,n=8,wear=.3)
        # the head: a carved nose with a bone face, thinner where it meets the stick
        yh=y0+L*.965; sp=lambda q,n=4:[tuple(v) for v in V.spline(np.array(q),n)]; hd=sp([(.0182,-.012),(.0182,-.002),(.0179,.006),(.0166,.0135),(.0138,.0200),(.0095,.0252),(.0040,.0292),(-.0030,.0322),(-.0098,.0340)],3)+sp([(-.0098,.0082),(-.0060,.0080),(.0000,.0066),(.0055,.0040),(.0095,.0002),(.0118,-.0050),(.0129,-.012)],3)
        def tap(n0):
            for p in S.PARTS[n0:]: k=1.08-.52*np.clip((p['P'][:,0]+.0098)/.0250,0,1); p['P'][:,2]=.0068+(p['P'][:,2]-.0068)*k
        n0=len(S.PARTS); S.slab('pern',hd,.0092,at(0,yh,.0022),.0016,smooth=60); S.slab('bone',[(-.0112,.0076),(-.0096,.0076),(-.0096,.0340),(-.0112,.0352)],.0092,at(0,yh,.0022),.0004); tap(n0)
        S.box('hair',(.0014,L*.965+.0092-.055,.0084),at(-.0104,(y0+.055+yh+.0092)/2,.0026),.0004,1)
        # frog: ebony with a hollow for the thumb, mother of pearl eye and slide, silver ferrule and heel
        fr=sp([(.0112,.0010),(.0060,.0026),(0,.0030),(-.0060,.0026),(-.0108,.0010)],3)+[(-.0108,.0585)]+sp([(-.0062,.0585),(-.0040,.0540),(0,.0510),(.0050,.0497),(.0090,.0500),(.0112,.0512)],3); S.slab('ebony',fr[::-1],.0108,at(0,y0,.0014),.0011,smooth=60)
        S.lathe('pearl',[(0,0),(.0034,0),(.0034,.0004),(0,.0006)],at(.0008,y0+.026,.0121),24,.0001); S.lathe('gutwrap',[(.0040,-.0004),(.0040,.0002),(.0043,.0005),(.0050,.0005),(.0053,.0002),(.0053,-.0004)],at(.0008,y0+.026,.0122),28,.0001)
        S.box('gutwrap',(.0060,.0130,.0118),at(-.0088,y0+.0522,.0009),.0010,1); S.box('pearl',(.0007,.0385,.0072),at(-.0111,y0+.0255,.0032),.0002,1); S.box('gutwrap',(.0085,.0014,.0112),at(-.0069,y0+.0014,.0012),.0005,1)
        # screw, leather, silver winding
        S.lathe('gutwrap',[(0,0),(.0030,.0004),(.0044,.002),(.0044,.0045),(.0036,.0050),(.0036,.0095),(.0044,.0100),(.0044,.0135),(0,.0135)],at(.0155,y0-.013,.0068,rx=-90),20,.0004)
        c=lambda y:(float(.0155+cam((y-y0)/(L*.985))),y,.0068); S.tube('leather',[c(y0+.0525),c(y0+.0535),c(y0+.0555),c(y0+.065),c(y0+.0755),c(y0+.0775),c(y0+.0785)],[.0044,.0053,.0057,.0058,.0057,.0054,.0044],n=18)
        w=.00172
        for i in range(25): y=y0+.0782+i*w; S.tube('gutwrap' if i%6!=5 else 'ebony',[c(y),c(y+w*.5),c(y+w)],[.00475,.00505,.00475],n=14,caps=False)
    done(id,[wmesh(take(f),'bow',weld=1e-6,angle=32)],size=1024,shelf=1024,q=82,ao=.6,ao_dist=.02,view=(-.9,-.55,1.1),under=1.); peek(id,'frog',(0,-.44,.5),7,(-.9,-.6,1.1)); peek(id,'tip',(0,.46,.5),8,(-.9,-.6,1.1)); thumb(id,42,(-.05,-.8,1.5),1.5)
# ---------------------------------------------------------------- the bench and its tools
def bench(id):
    """the workshop bench, one third shorter, with its vise and a few curls left on it"""
    s=src[src.index('def bench():'):src.index('def sprial')].replace("for y in(BY0+.22,m,BY1-.22):","for y in(BY0+.22,BY1-.22):").replace('(BY0+.72,BY0+1.70)','(BY0+.98,)').replace(',24,.001)',',14,.001)').replace(',28,.003)',',16,.003)').replace('n=20,wear=.7','n=10,wear=.7').replace(',32,.003,wear=1)',',18,.003,wear=1)').replace(',18,.002)',',10,.002)'); N=dict(B); N.update(BX=0.,BY0=-1.,BY1=1.,BZ=.905); exec(s,N)
    def f():
        N['bench'](); B['R'].seed(12)
        for i in range(16): r=B['R'].rand(3); B['shaving'](-.05+r[0]*.30,-.25+r[1]*.75,.905,1.35,['curl','chip','ribbon'][i%3])
    p=take(f); [q['P'].__imatmul__(np.eye(3)) if 0 else None for q in p]; A=S.rot('z',-90)[:3,:3]
    for q in p: q['P']=q['P']@A.T
    k=[q for q in p if q['m']=='shaving']; done(id,[wmesh([q for q in p if q['m']!='shaving'],'bench'),wmesh(k,'curls',dec=1500)],size=2048,shelf=1024,q=78,ao_dist=.25); peek(id,'close',(-.32,-.4,.85),2.8); peek(id,'top',(.1,0,1.),2.,(-.5,-1.,1.3))
def stool(id):
    s=src[src.index('    def stool():'):src.index('    group(stool,')]; s='\n'.join(l[4:] for l in s.split('\n')).replace('None,64,.004','None,40,.004').replace('None,56,.004','None,36,.004').replace(',10,.0006)',',6,.0006)').replace('np.linspace(0,1,24)','np.linspace(0,1,9)').replace('n=20,wear=.25','n=12,wear=.25').replace('n=14,wear=.5','n=8,wear=.5'); N=dict(B); exec(s,N); done(id,[wmesh(take(N['stool']),'stool')],size=1024,shelf=768,q=80,ao_dist=.15); peek(id,'close',(0,-.2,.85),2)
def planes(id):
    """three little arched planes in their sizes, on a walnut board"""
    def f():
        S.box('walnut',(.235,.112,.012),at(0,0,0),.004,0); S.box('felt',(.205,.082,.0012),at(0,0,.0115),.0004,0)
        for x,s,r,m in((-.068,1.75,8,'brass'),(.010,1.35,-6,'brass'),(.070,1.0,10,'brass')): B['plane'](at(x,-.002,.0125,rz=180+r),s,m)
        B['R'].seed(4); [B['shaving'](x,y,.0128,.8,k) for x,y,k in((-.030,-.030,'curl'),(.040,.026,'curl'),(.044,-.032,'chip'))]
    done(id,[wmesh(take(f),'planes',dec=5600,weld=4e-6)],size=1024,shelf=1024,q=82,ao_dist=.03,view=(-.6,-1.2,1.0)); peek(id,'close',(-.2,-.1,.6),2.2,(-.7,-1.1,.8))
def gouges(id):
    """the rack from the back of the bench: nine gouges, handles up"""
    def f():
        S.box('walnut',(.50,.056,.018),at(0,0,.062),.003,0,)
        for x in(-.232,.232): S.box('walnut',(.018,.070,.064),at(x,0,0),.003,2); S.box('walnut',(.022,.094,.012),at(x,0,0),.003,1)
        r=np.random.RandomState(3)
        for i in range(9): B['gouge'](at(-.192+i*.048,(.006 if i%2 else -.006),.214+r.rand()*.010,rx=180,rz=r.rand()*50-25),.10+r.rand()*.03,.008+.0016*i,[0,1,3,2,0,3,1,2,0][i])
    done(id,[wmesh(take(f),'gouges',dec=6000,weld=4e-6)],size=1024,shelf=1024,q=80,ao_dist=.05); peek(id,'close',(-.2,-.2,.6),2.4)
def jars(id):
    """varnish jars on a small tray. You look through the glass at the varnish: up to its level the jar has the varnish's colour, above it thin pale glass"""
    def jar(x,y,r,h,fill,col,lid='brass',brush=False,n=26):
        def f():
            zl=.004+h*.78*fill; t=.0022; ri=r*.80
            S.lathe(col,[(r*.86,0),(r-.0016,.0009),(r,.0036),(r,zl*.5),(r,zl)],None,n,0,wear=0); p=S.PARTS[-1]; z=p['P'][:,2]; y_=np.clip(z/zl,0,1); p['C']=np.array([.80,.72,.66])[None]*(1-y_[:,None])+np.array([1.25,1.42,1.6])[None]*y_[:,None]
            S.lathe('honeyline' if col!='dye' else 'glassup',[(r,zl),(r,zl+.0011)],None,n,0,wear=0)
            S.lathe('glassup',[(r,zl+.0011),(r,h*.80),(r*.985,h*.835),(r*.93,h*.868),(r*.85,h*.892),(ri,h*.915),(ri,h)]+([(ri-t*.5,h+.0008),(ri-t,h),(ri-t,h*.915),(r*.80,h*.868),(r-t,h*.80),(r-t,zl)] if lid is None else [(0,h)]),None,n,0,wear=0)
            if lid is None: S.lathe(col,[(r-t,zl),(r-t-.002,zl-.0006),(0,zl-.0008)],None,n,0,wear=0)
            else: S.lathe(lid,[(ri+.0004,h-.009),(ri+.0016,h-.0085),(ri+.0016,h+.0052),(ri+.0004,h+.0066),(ri*.80,h+.0072),(ri*.76,h+.0062),(0,h+.0062)],None,n,.0005)
            if brush: b=at(.002,.002,zl-.004,rx=14,ry=9); S.lathe('oxblood',[(0,.045),(.0036,.046),(.0042,.09),(.0030,.13),(.0042,.175),(.003,.1785),(0,.180)],b,12,.0006); S.lathe('brass',[(0,0),(.0046,0),(.0046,.018),(0,.018)],b@at(0,0,.030),14,.0004); S.lathe('bristle',[(0,0),(.0030,.004),(.0052,.018),(.0044,.032),(0,.033)],b,12,.0005)
        S.group(f,at(x,y,.010))
    J=[(-.098,.018,.034,.110,.86,'amber'),(-.022,.026,.030,.092,.74,'red'),(.046,.022,.026,.078,.84,'honey'),(.105,.020,.029,.100,.66,'dye','iron'),(.010,-.036,.021,.050,.72,'red',None,True),(-.056,-.038,.020,.058,.80,'honey'),(.078,-.036,.019,.054,.86,'amber')]
    def lab(x,y,r,z,w,h):      # paper that follows the glass
        n=9; a=np.linspace(-w/r/2,w/r/2,n); P=[];U=[];F=[]
        for q in a:
            for k in(0,1): P.append((x+math.sin(q)*(r+.0003),y-math.cos(q)*(r+.0003),z+h*k)); U.append((q*r*4,h*k*4))
        for i in range(n-1): k=i*2; F+=[(k,k+2,k+3),(k,k+3,k+1)]
        P=np.array(P); S.add('paper',P,np.column_stack([P[:,0]-x,P[:,1]-y,np.zeros(len(P))])/r,np.array(U),np.array(F),np.zeros(len(P)))
        for q0,z0,L_ in((-.36,.62,.72),(-.36,.36,.50)):      # two lines of ink
            a=np.linspace(q0*w/r,(q0+L_)*w/r,8); S.tube('dark',[(x+math.sin(q)*(r+.00035),y-math.cos(q)*(r+.00035),z+h*z0+math.sin(i*2.1)*h*.030) for i,q in enumerate(a)],.00045,n=4)
    def f():
        S.box('beech',(.300,.150,.010),at(0,0,0),.003,0); [S.box('beech',(.300,.009,.022),at(0,y,0),.003,0) for y in(-.0705,.0705)]; [S.box('beech',(.009,.133,.0215),at(x,0,0),.003,1) for x in(-.1455,.1455)]
        for q in J: jar(*q)
        for (x,y,r,h,*_),(w,k) in zip(J[:4],((.036,.024),(.032,.021),(.027,.018),(.030,.021))): lab(x,y,r,.010+h*.26,w,k)
    done(id,[wmesh(take(f),'jars',weld=4e-6)],size=1024,shelf=1024,q=84,ao=.45,ao_dist=.04,view=(-.6,-1.4,.8),boost={'paper':1.6}); peek(id,'close',(-.1,-.1,.4),2)
def gluepot(id):
    def f(): B['gluepot'](at(rz=-28))
    done(id,[wmesh(take(f),'pot',dec=5800,weld=4e-6)],size=1024,shelf=768,q=82,ao_dist=.05,view=(-.8,-1.3,.8)); peek(id,'close',(0,0,.35),1.8,(-.6,-1.2,1.0))
def shoplamp(id):
    def f():
        B['lamp'](at(0,0,0)); S.PARTS[:]=[p for p in S.PARTS if p['m']!='cord']; S.tube('cord',[(0,0,.226),(.001,0,.42),(0,0,.60)],.0032,n=8); S.lathe('brass',[(0,.585),(.012,.588),(.040,.600),(.046,.612),(.046,.620),(0,.620)],None,28,.002)
        for p in S.PARTS:      # white enamel inside the shade
            if p['m']=='enamel': r=np.hypot(p['P'][:,0],p['P'][:,1]); i=p['N'][:,2]>.12; q=dict(p); k=i[p['F']].all(1); q['F']=p['F'][k]; q['m']='enamelw'; q['F']=q['F'][:,::-1]; p['F']=p['F'][~k][:,::-1]; S.PARTS.append(q); break
    done(id,[wmesh(take(f),'lamp',dec=4600,weld=4e-6)],size=1024,shelf=768,q=82,ao_dist=.10,ao=.4,view=(-.7,-1.5,-.12)); peek(id,'close',(0,0,.12),1.8,(-.6,-1.4,.35))
def cabinet(id):
    """thirty five small walnut drawers with brass knobs and paper labels"""
    s=src[src.index('def cabinet():'):src.index('    z=H+.032')].replace('at(x,y-D/2-o-.008,z+h*.48,rx=90),20,.0008)','at(x,y-D/2-o-.008,z+h*.48,rx=90),9,0)'); N=dict(B); N['D_']=.23; N['RB']=0
    def bx(m,size,T=None,b=.003,grain=None,edge=None,r=None,wear=1.,seg=2):   # lighter blocks: one bevel strip, no inner rim
        n0=len(S.PARTS); S.box(m,size,T,b,grain,edge,r,wear*.6,1); return S.PARTS[-1]
    N['box']=bx; exec(s,N); p=take(N['cabinet']); [q.__setitem__('P',q['P']-[1.03,0,0]) for q in p]; done(id,[wmesh(p,'cabinet',dec=13500)],size=2048,shelf=1024,q=78,ao_dist=.10); peek(id,'close',(-.2,-.5,.6),2.8)
def making(id):
    """ribs bent round their mould, a ring of small wooden clamps holding the glue"""
    s=src[src.index('    def mould():'):src.index('    group(mould,')]; s='\n'.join(l[4:] for l in s.split('\n')).replace('k=34','k=26').replace('np.linspace(0,2*math.pi,17)','np.linspace(0,2*math.pi,9)').replace('np.zeros(17)','np.zeros(9)').replace('M,n=6,caps=False','M,n=5,caps=False'); h=halfline(5)
    def outl(g=0.):
        f=ring(h)
        if g: d=nrm(np.roll(f,-1,0)-np.roll(f,1,0)); f=f+np.stack([d[:,1],-d[:,0]],1)*g
        return f
    O0=V.outline; V.outline=outl; N=dict(B); 
    def bx(m,size,T=None,b=.003,grain=None,edge=None,r=None,wear=1.,seg=2): return S.box(m,size,T,b,grain,edge,r,wear*.6,1)
    N['box']=bx; exec(s,N)
    def f():
        N['mould'](); S.box('maple',(.036,.018,.030),at(0,.0135,.001),.002,2); S.box('maple',(.052,.018,.030),at(0,.3405,.001),.002,2)
        for x,y,r in((.083,.128,40),(-.083,.128,-40),(.069,.2475,-40),(-.069,.2475,40)): S.box('spruce',(.018,.020,.031),at(x,y,.0005,rz=r),.001,2)
        S.lathe('dark',[(0,0),(.017,0),(.017,.0004),(0,.0004)],at(0,.085,.0262),24,.0001); S.lathe('dark',[(0,0),(.017,0),(.017,.0004),(0,.0004)],at(0,.265,.0262),24,.0001)
    p=take(f); V.outline=O0; done(id,[wmesh(p,'mould',weld=1e-5)],size=2048,shelf=1024,q=80,ao_dist=.04,view=(-.75,-1.2,1.15),under=.6); peek(id,'close',(-.2,-.2,.7),2.4,(-.7,-1.1,.9))
ITEMS={'violin':violin,'violin-bow':bow,'violin-before-varnish':white,'violin-in-the-making':making,'violin-cello':cello,'violin-workbench':bench,'violin-hand-planes':planes,'violin-gouges':gouges,'violin-varnish-jars':jars,'violin-glue-pot':gluepot,'violin-shop-lamp':shoplamp,'violin-stool':stool,'violin-cabinet':cabinet}
if __name__=='__main__': run(ITEMS,os.environ.get('TAG','violin'))
