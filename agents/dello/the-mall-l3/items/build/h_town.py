# Canal Street itself, from The Defender, as things to take home: whole buildings, closed on every side.
#   blender -b --python h_town.py -- canal-harlow-coins-shop | canal-bank | canal-shop-row | canal-grain-elevator | canal-street-tree
# The fronts come from the game's own code (defender/canal/build/street.py + behind.py, read only). Sides, backs, roofs and the rooms behind the glass are made here.
# Equal windows and equal pieces of brick wall share one picture, so what is there can be sharp.
import sys,os,math,json,time; sys.dont_write_bytecode=True; HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE); T0=time.time()
CB='C:/Users/lilli/AI-Shared/agents/dello/defender/canal/build/'; WEB='C:/Users/lilli/AI-Shared/agents/dello/defender/site/lab/the-defender-3d/a/canal/'; TXC='C:/Users/lilli/AI-Shared/agents/dello/defender/canal/tex/'
G={'__name__':'canal','__file__':CB+'street.py'}; s_=open(CB+'street.py',encoding='utf8').read(); s_=s_[:s_.index('# ------------------------------------------------------------------ put it together')]
s_=s_.replace("art(pic,[(xr+s*.004","pic and art(pic,[(xr+s*.004",1)          # shops with a real room behind the glass have no picture there
exec(compile(s_,'street','exec'),G); s_=open(CB+'behind.py',encoding='utf8').read(); G['HERE']=CB[:-1]; exec(compile(s_[:s_.index('def behind():')],'behind','exec'),G); sys.path[:]=[HERE]+[p for p in sys.path if p!=HERE and 'defender' not in p]
import l3_common as LC; from l3_common import *; import rk; from mathutils import Matrix,Vector
T_=SH.TMP+'/'; TL=G['TILE']; TL.update(checker=1.2,boards=1.2,silo=(4),elev=4.,bark_t=.5)
PICS=dict(brick=(WEB+'brick.webp',.9),ashlar=(WEB+'ashlar.webp',.85),asphalt=(WEB+'asphalt.webp',.95),walk=(WEB+'walk.webp',.9),checker=(T_+'checker.png',.3),boards=(T_+'boards.png',.45),silo=(T_+'silo.png',.92),elev=(T_+'elev.png',.92),bark_t=(T_+'bark_t.png',.95),
 art=(TXC+'art.png',.5),sign=(TXC+'art.png',.45),pane=(TXC+'art.png',.12),lit=(TXC+'art.png',.2),more=(TXC+'more.png',.7),ghost=(T_+'ghost_hotel.png',.9),tray_g=(T_+'tray_gold.png',.5),tray_s=(T_+'tray_silver.png',.5),tray_c=(T_+'tray_copper.png',.5),leaf=(T_+'leaf_t.png',.7))
for k in list(TL): TL[k+'_lo']=TL[k]
def shade():
    """real materials for every name the kit used. name_lo = the same, but it takes less room in the picture (roofs, backs of parapets)"""
    for m in bpy.data.materials:
        n=m.name.split('.')[0]; k=n[:-3] if n.endswith('_lo') else n
        if m.get('done') or k not in PICS and k not in('vc','glowB','vn'): continue
        m['done']=1; m.use_nodes=True; nt=m.node_tree; b=nt.nodes.get('Principled BSDF') or nt.nodes.new('ShaderNodeBsdfPrincipled'); v=nt.nodes.new('ShaderNodeVertexColor'); v.layer_name='c'; K_=nt.links.new
        if k in('vc','vn','glowB'):
            K_(v.outputs[0],b.inputs['Base Color'])
            if k=='glowB': K_(v.outputs[0],b.inputs['Emission Color']); b.inputs['Emission Strength'].default_value=1; b.inputs['Roughness'].default_value=.4; continue
            M=lambda op,a,q:(lambda x:(setattr(x,'operation',op),[(K_(s,x.inputs[i]) if hasattr(s,'links') else setattr(x.inputs[i],'default_value',s)) for i,s in enumerate((a,q))],x.outputs[0])[-1])(nt.nodes.new('ShaderNodeMath'))
            al=v.outputs[1]; met=M('LESS_THAN',al,.4975); ro=M('ADD',M('MULTIPLY',met,M('MULTIPLY',al,2)),M('MULTIPLY',M('SUBTRACT',1,met),M('MULTIPLY',M('SUBTRACT',al,.5),2))); K_(met,b.inputs['Metallic']); K_(ro,b.inputs['Roughness']); continue
        f,ro=PICS[k]; t=nt.nodes.new('ShaderNodeTexImage'); t.image=bpy.data.images.load(f,check_existing=True); u=nt.nodes.new('ShaderNodeUVMap'); u.uv_map='uv'; K_(u.outputs[0],t.inputs[0]); x=nt.nodes.new('ShaderNodeMix'); x.data_type='RGBA'; x.blend_type='MULTIPLY'; x.clamp_result=False; x.inputs[0].default_value=1; K_(t.outputs[0],x.inputs[6]); K_(v.outputs[0],x.inputs[7]); K_(x.outputs[2],b.inputs['Base Color']); b.inputs['Roughness'].default_value=ro
        if k=='lit': K_(x.outputs[2],b.inputs['Emission Color']); b.inputs['Emission Strength'].default_value=.75
GL=[]        # panes you can see through: lists of corners
IN_={'room','room_b','room_h','room_l','lamp','case','counter','counter2','reg','bchair','mirror','rack','can','canw','crate','ladder','hplat','hplat2','lplat','bucket','board','saw','hammer','ctr','stool','cup','pie'}      # things inside a shop: the light is on in there
PLAIN=[0]
def plain(k):
    """in a long row, a 1 cm rounding on a shelf board is never seen: leave it off"""
    if PLAIN[0]:
        bx=k.box; ty=k.tube; k.box=lambda x,y,z,sx,sy,sz,b=0.,skip='':bx(x,y,z,sx,sy,sz,0. if b<.0135 else b,skip); k.tube=lambda path,rad,seg=6,*a,**kw:ty(path,rad,min(seg,4),*a,**kw)
    return k
def piece(name,fn,Ms,lit=1.):
    k=plain(G['KT'](name)); G['B']=k; [G['P'].__setitem__(n,k) for n in G['P']]; fn(k); k.f=k.f if lit==1 else [(f[0],f[1],tuple(min(v*lit,.94 if f[1] in('vc','vn') else 9) for v in f[2][:3])+tuple(f[2][3:]),*f[3:]) for f in k.f]; g=[f for f in k.f if f[1]=='glass']; k.f=[f for f in k.f if f[1]!='glass']
    for f in g:
        for m in Ms: GL.append([m@Vector(k.v[i]) for i in f[0]])
    o=rk.K.build(k,merge=True); me=o.data; bm=bmesh.new(); bm.from_mesh(me); bmesh.ops.delete(bm,geom=[v for v in bm.verts if not v.link_faces],context='VERTS'); bm.to_mesh(me); bm.free(); me.polygons.foreach_set('use_smooth',np.ones(len(me.polygons),bool)); me.set_sharp_from_angle(angle=math.radians(34)); o.name=name; o.matrix_world=Ms[0]; return o
def fr(x=0,y=0,z=0,rz=0): return Matrix.Translation((x,y,z))@Matrix.Rotation(math.radians(rz),4,'Z')
_dl=G['door_leaf']
def door_leaf(x0,x1,z0,z1,y,col,pic='dim1',closed=False,glass='pane',th=.045):
    _dl(x0,x1,z0,z1,y,col,pic,closed,glass,th); k=G['B']; f=.13; g0,g1=z0+.80,z1-.16; k.set(col,.42); yb=y+th/2 if glass=='glass' else y
    for a,b,c,d,ya,yc in((x0+f,x1-f,g0,g1,y-th/2,yb),(x0+f,x1-f,z0+.24,g0-.13,y-th/2,y-th/2+.012)):
        Q=[(a,c),(b,c),(b,d),(a,d)]; [k.poly([(*[Q[i][0]],ya,Q[i][1]),(Q[(i+1)%4][0],ya,Q[(i+1)%4][1]),(Q[(i+1)%4][0],yc,Q[(i+1)%4][1]),(Q[i][0],yc,Q[i][1])],toward=((a+b)/2,(ya+yc)/2,(c+d)/2)) for i in range(4)]
G['door_leaf']=door_leaf
I4=Matrix.Identity(4); quad,vc,mold,wall,art=[G[n] for n in('quad','vc','mold','wall','art')]; Bk=lambda:G['B']
class Town:
    """collects the pieces of one building. Things with the same key are made once and shown many times"""
    def __init__(s): s.obs=[]; s.cp={}; s.same={}; GL.clear()
    def add(s,name,fn,M=I4): s.same.setdefault(('own',name,len(s.same)),(fn,[]))[1].append(M)
    def many(s,key,fn,M): s.same.setdefault(key,(fn,[]))[1].append(M)
    def win(s,M,x,z,w,h,frame='WHITE',lintel='stone',pic='dim1',tint=(1,1,1),mat='brick',sill='STONE'): s.many(('win',w,h,str(frame),lintel,pic,str(tint),mat),lambda k:(G['window'](0,0,w,h,G[frame] if isinstance(frame,str) else frame,lintel,G[sill],pic,tint,mat),vc(G[sill],.85),k.poly([(0,0,0),(w,0,0),(w,.14,0),(0,.14,0)],toward=(w/2,0,9))),M@fr(x,0,z))
    def face(s,M,L,top,tint,mat,holes=(),z0=0.):
        """a wall L wide, front toward -y of M, laid out in squares of whole bricks. top: height, or a function of x"""
        C=3*TL[mat]; n=math.ceil(L/C-1e-6)
        for i in([1,0]+list(range(2,n)) if n>2 else range(n)):       # the panel the others copy is one from the middle, with nothing standing against it
            x0=i*C; cw=min(C,L-x0); tp=top(x0+cw/2) if callable(top) else top; j=int(round(z0/C)); 
            while j*C<tp-1e-6:
                z=j*C; ch=tp-z if tp-z<1.25*C else C; H=tuple(sorted((round(max(a-x0,0),3),round(min(b-x0,cw),3),round(max(c-z,0),3),round(min(d-z,ch),3)) for a,b,c,d in holes if a<x0+cw-1e-4 and b>x0+1e-4 and c<z+ch-1e-4 and d>z+1e-4))
                s.many(('wall',mat,str(tint),round(cw,3),round(ch,3),H,j==0 and z0==0),lambda k,cw=cw,ch=ch,H=H:wall((0,0),(cw,0),0,ch,lambda:Bk().tex(mat,tint),(cw/2,-9),H),M@fr(x0,0,z)); j+=1
                if z+ch>tp-1e-6: break
    def finish(s,id,**kw):
        for key,(fn,Ms) in s.same.items():
            o=piece(str(key[0])+str(len(s.obs)),fn,Ms,1.75 if (key[1] if key[0]=='own' else key[0]) in IN_ else 1.); 
            if len(Ms)>1: i=Ms[0].inverted(); s.cp[len(s.obs)]=[m@i for m in Ms[1:]]
            s.obs.append(o)
        shade(); n=sum(SH.tris(o)*(1+len(s.cp.get(i,[]))) for i,o in enumerate(s.obs)); print('TOWN',id,'pieces',len(s.obs),'made',sum(SH.tris(o) for o in s.obs),'shown',n,round(time.time()-T0,1),'s',flush=True)
        if GL:
            vs=[];fs=[]
            for q in GL: a=len(vs); vs+=[tuple(p) for p in q]; fs.append(tuple(range(a,a+len(q))))
            me=bpy.data.meshes.new('panes'); me.from_pydata(vs,[],fs); o=bpy.data.objects.new('panes',me); bpy.context.scene.collection.objects.link(o); o.hide_render=True; LC.GLASS_[:]=[(o,(.30,.36,.36),.10,.03)]
        a=dict(size=3072,shelf=1024,q=68,back=1.,under=.25,ao=.62,ao_dist=1.1,boost=LOW,view=(-1.0,-1.55,.62)); a.update(kw); return done(id,s.obs,copies=s.cp,**a)
LOW={'sign':1.7,**{k:.42 for k in list(TL) if k.endswith('_lo')},'vc_lo':.5,'ghost':.8}
def flat_(k,mat,q,uv=((0,0),(1,0),(1,1),(0,1)),toward=None,tint=(1,1,1)): k.tex(mat,tint); k.poly(q,uv=list(uv),toward=toward)
# ---------------------------------------------------------------- the parts every building needs
def mold2(prof,x0,x1,e0=None,e1=None):
    """a moulding like the game's, but its ends can meet another one round a corner: e0, e1 say how far each point runs past the end"""
    k=Bk(); a=[x0-(e0(o) if e0 else 0) for o,z in prof]; b=[x1+(e1(o) if e1 else 0) for o,z in prof]
    for i in range(len(prof)-1): (o0,z0),(o1,z1)=prof[i],prof[i+1]; m=Vector(((x0+x1)/2,-(o0+o1)/2,(z0+z1)/2)); nn=Vector((0,-(z1-z0),-(o1-o0))); k.poly([(a[i],-o0,z0),(b[i],-o0,z0),(b[i+1],-o1,z1),(a[i+1],-o1,z1)],toward=m+nn.normalized())
    for x,sg,e in((x0,-1,e0),(x1,1,e1)):
        if not e: k.poly([(x,-o,z) for o,z in prof]+[(x,0,prof[-1][1]),(x,0,prof[0][1])],toward=(x+sg*9,-.05,prof[0][1]))
def tin(w,z,col,m0=False,m1=False):
    """the pressed tin cornice of the street, with proper corners"""
    k=Bk(); e=lambda o:o; vc(col,.75); mold2([(0,z),(.06,z+.02),(.06,z+.12),(.10,z+.16),(.10,z+.50),(.16,z+.56),(.40,z+.62),(.44,z+.66),(.44,z+.76),(.50,z+.84),(.50,z+.88),(.02,z+.94)],0,w,e if m0 else None,e if m1 else None); n=max(3,round(w/.62))
    for i in range(n+1): x=.16+(w-.32)*i/n; k.box(x,-.25,z+.22,.13,.30,.38,.02,'+y,+z')
    for i in range(n): x=.16+(w-.32)*(i+.5)/n; vc(tuple(v*.86 for v in col),.8); k.poly(quad(x-.16,x+.16,z+.22,z+.44,-.103),toward=(x,-9,z))
def base(t,w,dep,front=1.9,side=.35,h=.15):
    """the building brings its own piece of sidewalk"""
    X0,X1,Y0,Y1=-side,w+side,-front,dep+side; n=max(2,round((X1-X0)/1.75))
    def slab(k):
        for i in range(n):
            for j in range(1): a,b=X0+(X1-X0)*i/n-(.008 if i==0 else 0),X0+(X1-X0)*(i+1)/n; c=.94+.10*((i*7)%5)/4; k.tex('walk',(c*1.06,c*1.04,c)); k.poly([(a+.008,Y0+.148,0),(b-.008,Y0+.148,0),(b-.008,.02,0),(a+.008,.02,0)],toward=(a,0,99)); vc((.12,.115,.10),.95); k.poly([(b-.008,Y0+.148,0),(b+.008,Y0+.148,0),(b+.008,.02,0),(b-.008,.02,0)],toward=(a,0,99))
        vc((.40,.385,.35),.85); m=max(2,round((X1-X0)/2.4)); [k.box(X0+(X1-X0)*(i+.5)/m,Y0+.075,-h,(X1-X0)/m-.008,.15,h+.004,.018,'') for i in range(m)]
        k.tex('walk_lo',(.98,.96,.92)); [k.poly(q,toward=(0,0,99)) for q in([(X0,.02,0),(.02,.02,0),(.02,Y1,0),(X0,Y1,0)],[(w-.02,.02,0),(X1,.02,0),(X1,Y1,0),(w-.02,Y1,0)],[(.02,dep-.02,0),(w-.02,dep-.02,0),(w-.02,Y1,0),(.02,Y1,0)])]
        vc((.30,.285,.255),.9); [k.poly(q,toward=tw) for q,tw in(([(X0,Y0+.15,-h),(X0,Y1,-h),(X0,Y1,0),(X0,Y0+.15,0)],(-99,0,0)),([(X1,Y0+.15,-h),(X1,Y1,-h),(X1,Y1,0),(X1,Y0+.15,0)],(99,0,0)),([(X0,Y1,-h),(X1,Y1,-h),(X1,Y1,0),(X0,Y1,0)],(0,99,0)))]; k.set((.20,.19,.17),.95,0,'vc_lo'); k.poly([(X0,Y0,-h),(X1,Y0,-h),(X1,Y1,-h),(X0,Y1,-h)],toward=(0,0,-99))
    t.add('base',slab)
STEP=[(0,.5,0.),(.5,.75,-.27),(.75,1.,-.52)]
def steps(h,dep): return lambda y:h+next(d for a,b,d in STEP if y<=b*dep+1e-6)
def roof(t,w,dep,h,ct,tint,mat,left,right,rz=None,seed=1,back=True,hb=None,chim=((.2,.5),)):
    """roof, gutter, inside faces of the low walls round it, and what stands on it. left/right: 'step', None (a neighbour's wall) or a height (flat top)"""
    rz=rz or h-.62; rb=rz-.22; lz=lambda y:rz-.22*y/dep; pr=.26; dk=tuple(v*.92 for v in tint); lo=mat+'_lo'; ST=G['STONE']; cop=tuple(v*.85 for v in ST); R=G['random'].Random(seed)
    def f(k):
        k.tex('asphalt_lo',(1.25,1.2,1.12)); k.poly([(0,0,rz),(w,0,rz),(w,dep,rb),(0,dep,rb)],toward=(w/2,0,99))
        k.tex(lo,dk); k.poly([(0,pr,rz-.02),(w,pr,rz-.02),(w,pr,ct-.03),(0,pr,ct-.03)],toward=(w/2,99,ct)); vc(cop,.9); k.box(w/2,pr/2+.03,ct-.05,w+.02,pr+.08,.075,0,'-z')
        for x,s,kind in((0,-1,left),(w,1,right)):
            if kind is None: continue
            X=x-s*.24; I_=(x-s*99,dep/2,h); O=(x+s*99,dep/2,h); k.tex(lo,dk); k.poly([(x,0,h-.02),(x,pr,h-.02),(x,pr,ct-.03),(x,0,ct-.03)],toward=O) if kind=='step' else 0
            St=[(a*dep,b*dep,h+d) for a,b,d in STEP] if kind=='step' else [(0,dep,kind)]
            for i,(a,c,z) in enumerate(St):
                k.tex(lo,dk); k.poly([(X,a,lz(a)-.03),(X,c,lz(c)-.03),(X,c,z),(X,a,z)],toward=I_); z_=St[i+1][2] if i+1<len(St) else (hb or h-.82); k.poly([(x,c,z_),(X,c,z_),(X,c,z),(x,c,z)],toward=(x,99,z)); vc(cop,.9); k.box(x-s*.12,(a+c)/2+.02,z,.36,c-a+.04,.075,0,'-z')
        zb=(hb or h-.82)
        if zb>rb+.05: k.tex(lo,dk); k.poly([(0,dep-.22,rb-.02),(w,dep-.22,rb-.02),(w,dep-.22,zb),(0,dep-.22,zb)],toward=(w/2,-99,zb)); vc(cop,.9); k.box(w/2,dep-.10,zb-.01,w,.30,.075,0,'-z')
        else: vc(cop,.9); k.box(w/2,dep-.03,zb-.03,w,.12,.05,0,'-z')
        if back: vc((.20,.215,.21),.5); k.box(w/2,dep+.07,rb-.09,w+.1,.16,.14,0,'-y')
        # a hatch, a vent box with slats, two pipes
        x,y=w*.62,dep*.34; z=lz(y); vc((.34,.35,.35),.55); k.box(x,y,z-.05,.95,.95,.38,.02,'-z'); vc((.24,.25,.25),.5); k.box(x,y,z+.33,1.05,1.05,.06,.015); x,y=w*.30,dep*.72; z=lz(y); vc((.42,.44,.44),.45,1); k.box(x,y,z-.05,1.25,.95,.85,.02,'-z'); vc((.05,.05,.05),.6); k.poly(quad(x-.5,x+.5,z+.12,z+.68,y-.480),toward=(x,-99,z)); vc((.36,.38,.38),.5,1); [k.poly([(x-.5,y-.482,z+.16+i*.095),(x+.5,y-.482,z+.16+i*.095),(x+.5,y-.53,z+.12+i*.095),(x-.5,y-.53,z+.12+i*.095)],toward=(x,y-9,z+9)) for i in range(6)]
        for a,b in((.80,.62),(.13,.30)): vc((.16,.16,.16),.7); x,y=w*a,dep*b; k.cyl((x,y,lz(y)-.05),(x,y,lz(y)+.55),.055,seg=10); k.lathe([(.14,0),(.07,.10),(.056,.11)],x,y,lz(y)-.03,10)
        for u,v in chim:
            x,y=w*u,dep*v; z=lz(y); k.tex('brick',tuple(c*.95 for c in G['DRED'])); k.box(x,y,z-.15,.69,1.035,1.55,0,'-z'); k.box(x,y,z+1.28,.79,1.135,.14,0,''); vc(ST,.9); k.box(x,y,z+1.42,.86,1.20,.10,.02); [ (vc((.42,.20,.13),.85),k.lathe([(.13,0),(.15,.03),(.125,.08),(.105,.38),(.13,.42),(.13,.47),(.09,.47),(.08,.30)],x,y+o,z+1.50,12),vc((.02,.018,.016),1),k.lathe([(.085,.33),(0,.33)],x,y+o,z+1.50,12)) for o in(-.27,.27)]
    t.add('roof',f)
def rear(t,w,dep,h,tint,mat,wins,door=None,wh=(1.,1.7),pics=('dim2','dim3','dim1'),sp=(.35,),low=(),dcol=(.10,.13,.12)):
    """the back wall: brick, windows, a door with a step, a rain pipe. wins [(x,z)] seen from behind, low: small barred windows"""
    M=fr(w,dep,0,180); H=[(x-wh[0]/2,x+wh[0]/2,z,z+wh[1]) for x,z in wins]+[(x-.45,x+.45,z,z+1.1) for x,z in low]; tn=tuple(v*.9 for v in tint); t.face(M,w,h,tn,mat,H)
    for i,(x,z) in enumerate(wins): t.win(M,x-wh[0]/2,z,wh[0],wh[1],'WHITE','stone',pics[i%len(pics)],tn,mat)
    for x,z in low: t.win(M,x-.45,z,.9,1.1,'WHITE','stone','dim3',tn,mat); t.many(('bars',),lambda k:(vc((.05,.05,.052),.6),[k.box(-.45+.15*i,-.05,-.03,.02,.02,1.16,0,'-z,+z') for i in range(1,6)],[k.box(0,-.05,zz,.94,.022,.022,0) for zz in(.10,.98)]),M@fr(x,0,z))
    def f(k):
        if door is not None:
            G['back_door'](door,0,1.0,2.15,dcol); vc((.52,.36,.14),.32,1); k.lathe([(0,-.075),(.024,-.07),(.03,-.055),(.012,-.03),(.012,0)],door+.38,0,1.2,10,'y'); vc(G['IRON'],.5); k.box(door,-.38,2.52,1.5,.76,.05,.012); [k.tube([(door+s*.66,-.02,2.98),(door+s*.66,-.70,2.57)],.012,6) for s in(-1,1)]; k.lathe([(.022,.17),(.045,.15),(.075,.10),(.150,.02),(.155,0)][::-1],door+.95,-.18,2.75,14); k.tube([(door+.95,0,2.86),(door+.95,-.10,2.96),(door+.95,-.18,2.92)],.013,6); k.set((1,.86,.62),.3,mat='glowB'); k.lathe([(0,-.045),(.035,-.03),(.042,0),(.03,.03)],door+.95,-.18,2.76,10)
        for q in sp:
            x=q if q>0 else w+q; vc((.20,.215,.21),.5); k.cyl((x,-.075,.18),(x,-.075,h),.045,seg=10,caps=False); k.box(x,-.10,h-.06,.26,.22,.24,.015); k.cyl((x,-.075,.20),(x,-.26,.07),.045,seg=10); [k.box(x,-.05,z,.15,.10,.035,.004) for z in(1.6,3.6,5.6) if z<h]
    t.add('rear',f,M)
def vault(t,x0,x1,y0,y1,z1,wallc,floor='boards',wains=None,name='room',tintf=(1,1,1)):
    """the room you see through the shop windows: floor, three walls, ceiling, two lamps"""
    def f(k):
        c=((x0+x1)/2,(y0+y1)/2,z1/2); k.tex(floor,tintf); k.poly([(x0,y0,.03),(x1,y0,.03),(x1,y1,.03),(x0,y1,.03)],toward=c); vc((.62,.58,.50),.9); k.poly([(x0,y0,z1),(x1,y0,z1),(x1,y1,z1),(x0,y1,z1)],toward=c)
        for q in([(x0,y1),(x1,y1)],[(x0,y0),(x0,y1)],[(x1,y0),(x1,y1)]): (a,b),(d,e)=q; zz=.03; vc(wallc,.85); k.poly([(a,b,1.0 if wains else zz),(d,e,1.0 if wains else zz),(d,e,z1),(a,b,z1)],toward=c); 
        if wains:
            vc(wains,.5)
            for q in([(x0,y1),(x1,y1)],[(x0,y0),(x0,y1)],[(x1,y0),(x1,y1)]): (a,b),(d,e)=q; k.poly([(a,b,.03),(d,e,.03),(d,e,1.0),(a,b,1.0)],toward=c)
            k.box((x0+x1)/2,y1-.02,.96,x1-x0,.05,.07,0,'+y'); n=round((x1-x0)/.6); vc(tuple(v*.8 for v in wains),.5); [k.box(x0+(x1-x0)*(i+.5)/n,y1-.008,.16,(x1-x0)/n-.14,.012,.70,.004,'+y') for i in range(n)]
    t.add(name,f)
def lamp(t,x,y,z,ceil): t.many(('hang',round(ceil-z,2)),lambda k:(vc((.05,.05,.05),.5),k.cyl((0,0,.16),(0,0,ceil-z),.010,seg=6),vc((.06,.13,.10),.35),k.lathe([(.022,.20),(.05,.17),(.09,.13),(.21,.02),(.215,0)][::-1],0,0,0,16),vc((.8,.77,.68),.6),k.lathe([(.205,.006),(.08,.12),(0,.14)][::-1],0,0,0,16),k.set((1,.88,.66),.3,mat='glowB'),k.lathe([(0,-.03),(.045,-.01),(.055,.03),(.03,.08)],0,0,0,12)),fr(x,y,z))
# ---------------------------------------------------------------- Harlow Coins
def harlow(id):
    t=Town(); w,dep=10.,13.8; D=G['DRED']; h=8.05; ct=8.49; base(t,w,dep); L=G; n=4; Wn=[w*(i+.5)/n-.5 for i in range(n)]; z=3.95+(3.55-1.8)*.44; cc=(.30,.34,.27)
    def front(k):
        L['harlow_front']()
        for x in(.22,w-.22): k.tex('brick',tuple(v*1.06 for v in D)); k.box(x,-.05,3.95,.44,.10,h-3.95-.3,0,'+y,-z')
        tin(w,h-.5,cc,m0=True)
        gc=L['GREEN']; vc((.10,.13,.12),.5); [k.poly([(a,-.0,0),(a,.13,0),(a,.13,2.35),(a,0,2.35)],toward=(.95,.05,1)) for a in(.45,1.45)]; k.poly([(.45,0,2.35),(1.45,0,2.35),(1.45,.13,2.35),(.45,.13,2.35)],toward=(.95,.05,0)); vc(L['DSTONE'],.85); k.box(.95,.02,0,1.0,.22,.035,0,'-z')
        vc(gc,.45); [(k.box((a+b)/2,.03,2.56,b-a,.10,.06,0,''),k.box((a+b)/2,.03,3.07,b-a,.10,.07,0,'')) for a,b in((2.3,5.2),(6.8,9.7),(5.5,6.5))]
        for x in(2.15,9.85): vc(gc,.45); k.box(x,.0,0,.32,.15,.17,.012,'+y,-z'); k.box(x,.0,1.385,.31,.13,.08,.006,'+y'); k.box(x,.0,3.03,.31,.13,.09,.006,'+y')
    t.add('post side',lambda k:(vc(L['GREEN'],.45),k.poly([(w+.004,-.056,0),(w+.004,.196,0),(w+.004,.196,3.92),(w+.004,-.056,3.92)],toward=(99,0,2))))
    t.face(fr(0,0,3.95),w,h-3.95,D,'brick',[(x,x+1.,z-3.95,z-2.15) for x in Wn]); t.add('front',front); [t.win(I4,x,z,1.,1.8,'CREAM','arch',p,D) for x,p in zip(Wn,('dim2','lit2','dim3','dim2'))]
    ML=fr(0,dep,0,-90); wl=[dep*(i+.5)/4-.5 for i in range(4)]; gh=(5.3,13.0,1.35,3.6); H=[(x,x+1.,4.6,6.4) for x in wl]+[gh,(2.95,3.90,1.25,2.75)]; t.face(ML,dep,8.05,D,'brick',H); [t.win(ML,x,4.6,1.,1.8,'WHITE','stone',p,D) for x,p in zip(wl,('dim1','lit2','dim3','dim1'))]; t.win(ML,2.95,1.25,.95,1.5,'WHITE','stone','dim2',D)
    def side(k):
        flat_(k,'ghost',quad(gh[0],gh[1],gh[2],gh[3]),toward=(9,-9,2)); vc(L['STONE'],.85); k.box(dep/2,-.03,3.92,dep,.10,.24,.012,'+y'); tin(dep,7.55,cc,m1=True); vc((.36,.33,.28),.85); k.box(dep/2,-.04,0,dep,.08,.30,0,'+y,-z')
        L['back_door'](1.3,0,1.0,2.15,(.07,.10,.08)); vc((.52,.36,.14),.32,1); k.lathe([(0,-.075),(.024,-.07),(.03,-.055),(.012,-.03),(.012,0)],1.68,0,1.2,10,'y')
    t.add('side',side,ML); t.face(fr(w,0,0,90),dep,steps(h,dep),tuple(v*.94 for v in D),'brick'); t.add('band',lambda k:(vc((.36,.33,.28),.85),k.box(dep/2,-.04,0,dep,.08,.30,0,'+y,-z')),fr(w,0,0,90))
    roof(t,w,dep,h,ct,D,'brick',8.49,'step',chim=((.86,.55),)); rear(t,w,dep,7.23,D,'brick',[(1.6,4.4),(5.0,4.4),(8.4,4.4)],door=5.0,low=[(1.9,1.35),(8.1,1.35)],sp=(.35,))
    # the shop behind the glass: a wall case full of coin books, a counter, trays and boards in the window
    vault(t,2.05,9.95,.21,3.4,3.08,(.50,.44,.31),'boards',(.10,.17,.13)); lamp(t,3.9,1.9,2.35,3.08); lamp(t,8.1,1.9,2.35,3.08); wd=(.16,.070,.036)
    def shelf(k):
        vc(wd,.4); k.box(0,3.22,.03,3.0,.34,.95,.01,'-z,+y'); k.box(0,3.38,.98,3.0,.02,1.75,0,'+y'); [k.box(s*1.485,3.26,.98,.04,.26,1.75,0,'+y') for s in(-1,0,1)]; [k.box(0,3.26,zz,3.0,.26,.03,0,'+y') for zz in(1.42,1.86,2.30,2.72)]; k.box(0,3.22,2.75,3.1,.36,.09,.02)
        r=G['random'].Random(4); C=[(.05,.10,.22),(.22,.04,.035),(.05,.14,.09),(.15,.10,.05),(.30,.26,.17)]
        for zz in(1.01,1.45,1.89,2.33):
            for a in(-1.46,.02):
                x=a
                while x<a+1.36:
                    b=.045+.03*r.random(); hh=.24+.09*r.random()
                    if r.random()<.88: vc(C[r.randrange(5)],.6); k.box(x+b/2,3.27,zz,b-.004,.17,hh,0,'+y,-z,-x' if r.random()<.5 else '+y,-z')
                    x+=b
    t.many(('case',),shelf,fr(3.95,0,0)); t.many(('case',),shelf,fr(8.05,0,0))
    def counter(k):
        vc(wd,.38); k.box(0,2.2,.03,2.5,.55,.62,.01,'-z'); vc((.50,.35,.15),.3,1); [k.box(x,y,.65,.022,.022,.36,0,'-z') for x in(-1.235,1.235) for y in(1.94,2.46)]; k.box(0,1.94,1.0,2.5,.024,.024,0); k.box(0,2.46,1.0,2.5,.024,.024,0)
        [flat_(k,m,[(x-.36,1.98,.70),(x+.36,1.98,.70),(x+.36,2.40,.76),(x-.36,2.40,.76)],toward=(x,1,99)) for x,m in((-.8,'tray_g'),(0,'tray_s'),(.8,'tray_c'))]
    t.add('counter',counter,fr(3.75,0,0)); t.many(('reg',),lambda k:(vc((.33,.23,.10),.35,1),k.box(0,0,0,.44,.40,.22,.03),k.box(0,.06,.22,.38,.24,.20,.04),vc((.75,.72,.62),.5),[k.box(-.13+.065*i,-.16-.0,.19+.0,.045,.045,.05,.01) for i in range(5)],vc((.02,.02,.02),.4),k.box(0,-.065,.27,.28,.012,.10,.004)),fr(8.2,2.2,.94)); t.add('counter2',lambda k:(vc(wd,.38),k.box(8.15,2.2,.03,2.4,.60,.88,.01,'-z'),vc((.24,.115,.06),.3),k.box(8.15,2.2,.90,2.5,.68,.045,.012)))
    def show(k):
        vc((.035,.075,.055),.95); k.box(0,.62,.03,2.88,.78,.62,0,'-z'); k.poly([(-1.40,.30,.655),(1.40,.30,.655),(1.40,.92,.80),(-1.40,.92,.80)],toward=(0,-9,99)); k.box(0,.96,.65,2.88,.10,.20,0,'-z')
        [flat_(k,m,[(x-.30,.36,.685),(x+.30,.36,.685),(x+.30,.72,.77),(x-.30,.72,.77)],toward=(x,-9,99)) for x,m in((-1.0,'tray_s'),(0,'tray_g'),(1.0,'tray_c'))]
        [(vc(wd,.4),k.box(x,.90,.85,.66,.035,.40,.008),art('boards',[(x-.30,.880,.88),(x+.30,.880,.88),(x+.30,.880,1.22),(x-.30,.880,1.22)],'art',toward=(x,-9,1))) for x in(-.95,.95)]
        vc(wd,.4); k.box(0,.88,.85,.30,.16,.04,.008); vc((.62,.42,.13),.3,1); k.lathe([(0,-.022),(.185,-.022),(.20,-.012),(.20,.012),(.185,.022),(0,.022)],0,.88,1.10,28,'y'); nn=24; k.tex('art'); k.poly([(.178*math.cos(a),.857,1.10+.178*math.sin(a)) for a in np.arange(nn)/nn*TAU],uv=[G['uvart']('coin',.5+.485*math.cos(a),.5+.485*math.sin(a)) for a in np.arange(nn)/nn*TAU],toward=(0,-9,1.1))
    t.many(('show',),show,fr(3.75,0,0)); t.many(('show',),show,fr(8.25,0,0))
    t.finish(id); looks(id,[('close',(.10,-.5,.22),4.2,(-.35,-1.5,.12)),('back',(0,0,.45),1.25,(.9,1.5,.75)),('side',(-.5,.05,.4),1.7,(-1.6,-.5,.35)),('up',(.05,-.5,.68),2.6,(-.6,-1.5,.1))])
def looks(id,L):
    for n,aim,zoom,view in L: peek(id,n,aim,zoom,view,res=900,fine=True)
    peek(id,'shelf',(0,-.2,.45),1.5,(-.8,-1.5,.5),res=900)
# ---------------------------------------------------------------- the bank
def bank(id):
    t=Town(); w,dep=9.5,11.4; c=G['PALE']; h=8.6; L=G; base(t,w,dep,front=2.1); st=(.60,.55,.46); br=(.14,.105,.055)
    def front(k):
        T=(w/2,-9,2); wall((0,0),(w,0),0,h,lambda:k.tex('ashlar',c),(w/2,-9),[(3.95,5.55,.3,3.3),(1.35,2.55,1.2,3.4),(6.95,8.15,1.2,3.4)]); k.tex('ashlar',c)
        for a in(3.95,5.55): k.poly([(a,0,.3),(a,.32,.3),(a,.32,3.3),(a,0,3.3)],toward=(w/2,.1,1.5))
        k.poly([(3.95,0,3.3),(5.55,0,3.3),(5.55,.32,3.3),(3.95,.32,3.3)],toward=(w/2,.1,0)); vc((.10,.075,.04),.4,1); k.poly(quad(3.95,5.55,.3,3.3,.32),toward=T)
        for s in(-1,1):       # two bronze doors, each with three raised panels, a kick plate and a long handle
            x=w/2+s*.39; vc(br,.38,1); k.box(x,.29,.32,.74,.05,2.16,.008,'+y'); [ (vc(tuple(v*1.35 for v in br),.34,1),k.box(x,.262,a,.54,.016,b-a,.007,'+y'),vc(tuple(v*.8 for v in br),.4,1),k.box(x,.252,a+.07,.40,.012,b-a-.14,.005,'+y')) for a,b in((.62,1.12),(1.20,1.70),(1.78,2.34))]; vc((.60,.42,.17),.28,1); k.box(x,.262,.36,.62,.012,.18,.004,'+y'); xh=w/2+s*.075; k.cyl((xh,.215,1.05),(xh,.215,1.62),.014,seg=10); [k.cyl((xh,.215,zz),(xh,.27,zz),.010,seg=8) for zz in(1.10,1.57)]
        vc(br,.38,1); k.box(w/2,.28,2.48,1.6,.08,.08,.01,'+y'); [k.box(w/2+o,.29,2.56,.05,.05,.74,.006,'+y') for o in(-.775,-.26,.26,.775)]; k.box(w/2,.29,3.24,1.6,.05,.06,.006,'+y'); art('lit1',quad(4.0,5.5,2.56,3.24,.305),'lit',toward=T)
        vc(L['DSTONE'],.85); k.box(w/2,-.42,0,3.1,.84,.10,.012); k.box(w/2,-.27,.10,2.7,.56,.10,.012); k.box(w/2,-.02,.20,2.2,.70,.10,.012); vc(st,.8)
        for a,b,z0 in((3.67,3.95,.3),(5.55,5.83,.3)): k.box((a+b)/2,-.05,z0,b-a,.12,3.02,.012,'+y')
        k.box(w/2,-.06,3.32,2.30,.14,.24,.012,'+y'); mold([(0,3.56),(.10,3.58),(.12,3.66),(.22,3.72),(.22,3.78),(0,3.84)],w/2-1.25,w/2+1.25)
        for x in(.5,3.2,6.3,9.0): vc(st,.8); k.box(x,-.18,0,.74,.74,.5,.02); k.lathe([(.32,.5),(.335,.53),(.335,.57),(.30,.60),(.30,.62),(.285,.66),(.268,.72),(.265,2.2),(.252,4.0),(.225,5.55),(.24,5.57),(.24,5.61),(.225,5.63),(.235,5.72),(.29,5.82),(.30,5.90)],x,-.18,0,28); k.box(x,-.18,5.895,.70,.68,.15,.012)
        k.box(w/2,-.15,6.04,w+.20,.48,.75,.02,'+y'); art('bank',quad(1.6,7.9,6.13,6.13+6.3*70/780,-.394),'sign',toward=T); vc(st,.8); ex_=lambda o:o-.28 if o>.2 else o; mold2([(.38,6.76),(.45,6.84),(.45,6.95),(.63,7.10),(.63,7.22),(0,7.3)],0,w,ex_,ex_); n=26; [k.box(w*(i+.5)/n,-.46,6.86,.15,.14,.12,0,'+y,+z') for i in range(n)]
        k.box(w/2,-.05,1.10-.02,.0001,.0001,.0001,0) if False else None; [ (vc(st,.8),k.box(x+.6,-.06,1.06,1.56,.16,.14,.012,'+y'),k.box(x+.6,-.04,3.4,1.56,.12,.20,.012,'+y'),mold([(0,3.60),(.08,3.62),(.10,3.68),(.18,3.73),(.18,3.78),(0,3.83)],x-.24,x+1.44),[k.box(q,-.03,1.2,.14,.08,2.2,.008,'+y') for q in(x-.07,x+1.27)]) for x in(1.35,6.95)]
        k.box(w/2,-.03,8.46,w+.06,.20,.16,.02)
    t.add('front',front); [t.win(I4,x,1.2,1.2,2.2,(.14,.11,.07),None,p,c,'ashlar') for x,p in((1.35,'dim2'),(6.95,'lit2'))]
    HS=[(1.7,1.2,1.15,2.5),(5.1,1.2,1.15,2.5),(8.5,1.2,1.15,2.5),(1.7,4.90,1.15,.88),(5.1,4.90,1.15,.88),(8.5,4.90,1.15,.88)]
    cf=lambda o:o+.28 if o>.12 else 0
    def side(k,s_): vc(st,.8); k.box(dep/2,-.05,0,dep,.12,.55,.012,'+y,-z'); mold([(0,4.35),(.07,4.38),(.07,4.55),(.12,4.62),(0,4.68)],0,dep); mold2([(.10,6.04),(.10,6.76),(.17,6.84),(.17,6.95),(.35,7.10),(.35,7.22),(0,7.3)],0,dep,cf if s_<0 else None,cf if s_>0 else None); k.poly([(0,0,6.04),(dep,0,6.04),(dep,-.10,6.04),(0,-.10,6.04)],toward=(dep/2,0,0))
    for M,pp in((fr(0,dep,0,-90),('dim2','dim1','dim3','dim1','lit2','dim2')),(fr(w,0,0,90),('dim1','dim2','dim3','dim2','dim1','lit2'))): t.face(M,dep,h,c,'ashlar',[(x,x+a,z,z+b) for x,z,a,b in HS]); [t.win(M,x,z,a,b,'WHITE','stone',p,c,'ashlar') for (x,z,a,b),p in zip(HS,pp)]; t.add('bside'+pp[0],lambda k,s_=1 if pp[0]=='dim2' else -1:side(k,s_),M)
    roof(t,w,dep,h,h,c,'ashlar',h,h,rz=7.75,chim=(),hb=7.9); rear(t,w,dep,7.9,c,'ashlar',[(1.7,4.7),(4.75,4.7),(7.8,4.7)],door=4.7,low=[(1.7,1.5),(7.8,1.5)],sp=(-.35,),dcol=(.05,.07,.10))
    t.finish(id,view=(-.95,-1.6,.5)); looks(id,[('close',(0,-.5,.22),3.2,(-.35,-1.5,.10)),('back',(0,0,.45),1.25,(.9,1.5,.75)),('up',(0,-.5,.72),2.6,(-.5,-1.5,.0)),('roof',(0,0,.8),1.4,(-.6,-1.2,1.5))])
# ---------------------------------------------------------------- three shops in a row: the barber, the hardware store, the lunch counter
def awning(t,a,b,c0,c1,za=3.02,out=1.25,zd=2.28):
    n=max(4,round((b-a)/.42))
    def f(k):
        for i in range(n):
            p,q=a+(b-a)*i/n,a+(b-a)*(i+1)/n; c=c0 if i%2 else c1; vc(c,.95); m=5; Z=lambda u:za+(zd-za)*u-.045*math.sin(u*PI_); Y=lambda u:-.04-(out-.04)*u
            for j in range(m): u,v=j/m,(j+1)/m; k.poly([(p,Y(u),Z(u)),(q,Y(u),Z(u)),(q,Y(v),Z(v)),(p,Y(v),Z(v))],toward=(p,-9,99)); k.poly([(p,Y(u),Z(u)-.014),(q,Y(u),Z(u)-.014),(q,Y(v),Z(v)-.014),(p,Y(v),Z(v)-.014)],toward=(p,9,-99))
            sc_=[(p,-out-.006,zd),(q,-out-.006,zd)]+[(q-(q-p)*w,-out-.012,zd-.20-.055*math.sin(w*PI_)) for w in np.linspace(0,1,7)]; k.poly(sc_,toward=(p,-99,zd)); k.poly([(x,y+.010,z) for x,y,z in sc_],toward=(p,99,zd))
        vc((.10,.10,.10),.5); k.cyl((a,-out,zd-.012),(b,-out,zd-.012),.016,seg=8); [k.tube([(x,-.03,2.30),(x,-out,zd-.012)],.012,6) for x in(a+.03,b-.03)]
    t.add('awning',f)
PI_=math.pi
def inner(t,x0,w,pier,door,col):
    a,b=pier,w-pier; dx=a+(b-a)*door-.54; dw=1.08
    def f(k):
        vc(tuple(v*.9+.02 for v in col),.6); k.box(dx+dw/2,.545,.03,dw+.08,.95,2.64,0,'-y,-z'); k.box(w/2,.14,2.555,b-a,.08,1.35,0,'+z,-x,+x'); vc(col,.5); k.box(dx+dw/2,.915,2.31,dw,.05,.07,0,'+y'); vc(G['DSTONE'],.85); k.poly([(dx,.015,0),(dx+dw,.015,0),(dx+dw,.015,.016),(dx,.015,.016)],toward=(dx,-9,0)); vc(col,.5); k.box(w/2,.03,3.045,b-a,.09,.075,0,'+y')
    t.add('inner',f,fr(x0))
def row(id):
    PLAIN[0]=1; t=Town(); L=G; dep=13.8; W=30.; base(t,W,dep); CR,RD_,TA=L['CREAMB'],L['RED'],L['TAN']; OX,NV,WH,ST=L['OX'],L['NAVY'],L['WHITE'],L['STONE']
    def up(x0,w,z0,z1,n,tint,ww,wh,fl,lintel,frame,pics,ccol,pil=False):
        fh=(z1-z0)/fl; top=z1+.55; P=[(w*(i+.5)/n-ww/2,z0+f*fh+(fh-wh)*.44) for f in range(fl) for i in range(n)]
        def f(k):
            if pil: [(k.tex('brick',tuple(v*1.06 for v in tint)),k.box(x,-.05,z0,.44,.10,top-z0-.3,0,'+y,-z')) for x in(.22,w-.22)]
            tin(w,top-.5,ccol)
        t.face(fr(x0,0,z0),w,top-z0,tint,'brick',[(x,x+ww,z-z0,z-z0+wh) for x,z in P]); t.add('upper',f,fr(x0)); [t.win(fr(x0),x,z,ww,wh,frame,lintel,pics[i%len(pics)],tint) for i,(x,z) in enumerate(P)]; return top
    t.add('pier sides',lambda k:[(k.tex('brick',c),k.poly([(x,-.082,0),(x,.284,0),(x,.284,3.95),(x,-.082,3.95)],toward=(x*99-99,0,2))) for x,c in((-.004,CR),(30.004,TA))])
    # the barber
    hb=up(0,7.2,3.95,7.1,3,CR,1.,1.75,1,'hood','GREEN',('dim2','lit2','dim1'),(.62,.56,.44)); t.add('barber',lambda k:L['shopfront'](7.2,'barber',None,(.42,.40,.35),.5,.4,CR))
    inner(t,0,7.2,.4,.5,(.42,.40,.35)); inner(t,7.2,11.8,.5,.5,OX); inner(t,19.,11.,.45,.30,NV)
    def pole(k):
        vc((.78,.76,.70),.3); n=16; H=.72; tw=1.6
        for j in range(12):
            for i in range(n):
                c=[(.62,.04,.03),(.80,.78,.72),(.05,.09,.27),(.80,.78,.72)][int(((i/n)+tw*j/12)*4)%4]; vc(c,.25); a,b=i/n*TAU,(i+1)/n*TAU; z0,z1=H*j/12,H*(j+1)/12; k.poly([(.072*math.cos(a),.072*math.sin(a),z0),(.072*math.cos(b),.072*math.sin(b),z0),(.072*math.cos(b),.072*math.sin(b),z1),(.072*math.cos(a),.072*math.sin(a),z1)],toward=(9*math.cos(a),9*math.sin(a),z0))
        vc((.66,.66,.68),.25,1); k.lathe([(0,-.20),(.03,-.18),(.045,-.13),(.095,-.05),(.098,0),(.074,.004)],0,0,0,20); k.lathe([(.074,.716),(.098,.72),(.095,.77),(.07,.84),(.03,.88),(.022,.92),(0,.94)],0,0,0,20); [k.box(0,.09,z,.05,.16,.03,.006) for z in(-.03,.74)]
    t.add('pole',pole,fr(.20,-.26,1.45)); vault(t,.42,6.78,.24,4.0,3.0,(.52,.55,.50),'checker',(.60,.58,.52),'room_b'); [lamp(t,x,2.0,2.35,3.0) for x in(2.0,5.2)]
    def chair(k):
        vc((.66,.66,.68),.25,1); k.lathe([(.27,0),(.27,.03),(.10,.07),(.055,.10),(.055,.40),(.12,.44)],0,0,0,20); k.box(0,-.44,.22,.34,.16,.03,.008); k.beam((0,-.10,.42),(0,-.42,.25),.05,.03); vc((.30,.035,.028),.35); k.box(0,0,.46,.54,.54,.13,.04); k.box(0,.27,.58,.50,.12,.56,.045); k.box(0,.30,1.17,.26,.09,.16,.035); vc((.80,.78,.72),.25); [(k.box(s*.31,.02,.68,.07,.46,.055,.02),k.box(s*.31,-.12,.46,.035,.05,.24,.004)) for s in(-1,1)]
    [t.many(('bchair',),chair,fr(x,2.15,.03,rz)) for x,rz in((1.75,18),(3.6,0),(5.45,-18))]
    def mirror(k): vc((.60,.62,.60),.3); k.box(0,3.93,1.22,1.42,.05,1.05,.012,'+y'); vc((.42,.47,.48),.06,0); k.poly(quad(-.63,.63,1.30,2.19,3.898),toward=(0,-9,1.7)); vc((.75,.73,.67),.3); k.box(0,3.80,.94,1.5,.38,.05,.012); r=G['random'].Random(3); [(vc(c,.12),k.lathe([(0,0),(.030,0),(.032,.10),(.012,.13),(.012,.17),(0,.17)],x,3.78,.99,10)) for x,c in zip((-.55,-.45,-.33,.2,.34,.52),((.05,.22,.12),(.35,.12,.02),(.08,.16,.35),(.60,.58,.52),(.05,.22,.12),(.40,.05,.03)))]
    [t.many(('mirror',),mirror,fr(x,0,0)) for x in(1.75,3.6,5.45)]
    # the hardware store
    hh=up(7.2,11.8,3.95,10.6,5,RD_,1.,1.85,2,'stone','WHITE',('dim1','dim2','dim3','lit2','dim2','dim1','dim2','dim3','dim1','dim2'),(.50,.44,.34),True); t.add('hard',lambda k:L['shopfront'](11.8,'hard',None,OX,.5,.5,RD_,sh=.72),fr(7.2)); vault(t,7.72,18.48,.24,3.8,3.0,(.55,.48,.34),'boards',(.13,.19,.15),'room_h',(.9,.9,.9)); [lamp(t,x,1.9,2.35,3.0) for x in(9.6,13.1,16.6)]
    def rack(k): vc((.30,.17,.085),.55); [k.box(s*.72,3.52,.03,.05,.46,2.15,.006,'-z') for s in(-1,1)]; [k.box(0,3.52,z,1.40,.44,.035,.004) for z in(.22,.72,1.20,1.66,2.10)]; k.box(0,3.76,.03,1.46,.02,2.1,0,'+y')
    RX=[8.6,10.15,11.7,14.5,16.05,17.6]; [t.many(('rack',),rack,fr(x)) for x in RX]; CC=[(.55,.045,.03),(.62,.42,.04),(.05,.13,.34),(.72,.70,.64),(.06,.24,.12),(.60,.20,.03)]
    def can(c): return lambda k:(vc(c,.35),k.lathe([(.086,0),(.086,.20)],0,0,0,11),vc((.62,.62,.62),.3,1),k.lathe([(.086,.20),(.080,.214),(.072,.206),(0,.206)],0,0,0,11))
    def far(c): return lambda k:(vc(c,.35),k.lathe([(.086,0),(.086,.20)],0,0,0,9),vc((.55,.55,.55),.3,1),k.lathe([(.086,.20),(0,.206)],0,0,0,9))
    r=G['random'].Random(8)
    for x in RX[:4]:
        for z in(.255,.755,1.235,1.695):
            q=-.58
            while q<.60:
                if r.random()<.86: i=r.randrange(6); t.many(('can',i),far(CC[i]),fr(x+q,3.44,z,r.uniform(0,360)))
                q+=.195
    def crate(k): vc((.42,.27,.14),.7); k.box(0,0,0,.42,.32,.24,.006); vc((.30,.19,.10),.7); [k.box(0,-.163,z,.42,.006,.05,0,'+y') for z in(.02,.095,.17)]
    [t.many(('crate',),crate,fr(x+o,3.46,z)) for x in RX[4:] for z in(.255,.755,1.235,1.695) for o in(-.45,0,.45) if r.random()<.85]
    def ladder(k): vc((.62,.40,.17),.5); [k.beam((s*.24*(1-.25*u),y,0),(s*.17,.0,1.75),.055,.028) for u,y in((0,-.34),) for s in(-1,1)]; [k.beam((s*.24,.42,0),(s*.17,.03,1.72),.035,.024) for s in(-1,1)]; [k.box(0,-.34*(1-z/1.75)*.98,z,.44-.13*z/1.75,.10,.026,.004) for z in(.28,.56,.84,1.12,1.40)]; vc((.55,.06,.03),.45); k.box(0,.0,1.73,.42,.18,.03,.006)
    def platform(x0,x1): return lambda k:(vc((.32,.19,.10),.6),k.box((x0+x1)/2,.72,.03,x1-x0,.90,.55,.0,'-z'),vc((.40,.25,.13),.5),k.box((x0+x1)/2,.72,.58,x1-x0,.94,.035,.006))
    t.add('hplat',platform(7.75,12.2),I4); t.add('hplat2',platform(14.0,18.45),I4); [t.many(('ladder',),ladder,fr(x,.80,.615,rz)) for x,rz in((8.35,12),)]
    for x0,n in((9.3,4),(15.6,5)):       # a pyramid of paint in each window
        for j in range(n): [t.many(('canw',(j*2+i)%6),can(CC[(j*2+i)%6]),fr(x0+(i-(n-j-1)/2)*.185,.62,.615+j*.215,40*i)) for i in range(n-j)]
    def bucket(k): vc((.58,.60,.61),.35,1); k.lathe([(0,.01),(.105,.01),(.11,0),(.15,.26),(.158,.265),(.158,.275),(.145,.272),(.108,.02),(0,.02)],0,0,0,12); k.tube([(.152*math.cos(a),-.04-.05*math.sin(a),.262+.10*math.sin(a)*-.0-.12*math.sin(a)*0+.0) for a in np.linspace(0,PI_,9)],.004,5)
    [t.many(('bucket',),bucket,fr(x,y,.615)) for x,y in((10.55,.60),(11.0,.75),(14.55,.62),(17.0,.70))]
    def saw(k): vc((.66,.67,.68),.28,1); k.prism([(0,0),(.52,.055),(.52,.10),(0,.15)],-.001,.001,0); vc((.42,.22,.09),.45); k.prism([(-.13,-.03),(.01,-.01),(.03,.07),(.01,.16),(-.11,.17),(-.14,.10)],-.012,.012,.004)
    def board(k): vc((.44,.30,.17),.7); k.box(0,0,0,1.5,.03,1.15,.008); [k.poly([(x-.0,-.017,z),(x+.012,-.017,z),(x+.012,-.017,z+.012),(x,-.017,z+.012)],toward=(x,-9,z)) for x in()]
    t.many(('board',),board,fr(11.35,1.02,.62)); t.many(('board',),board,fr(17.55,1.02,.62)); [t.many(('saw',),saw,fr(x,.99,z,0)) for x,z in((11.15,1.45),(11.15,1.18),(17.35,1.45),(17.35,1.18))]
    def hammer(k): vc((.45,.26,.11),.5); k.box(0,0,0,.028,.022,.30,.006); vc((.10,.10,.11),.35,1); k.box(0,0,.28,.13,.03,.035,.006)
    [t.many(('hammer',),hammer,fr(x+q,.985,.72)) for x in(11.0,17.2) for q in(0,.17,.34,.51,.68)]
    # the lunch counter
    hl=up(19.,11.,3.95,7.3,5,TA,1.,1.70,1,'arch','WHITE',('dim1','dim3','dim2','dim1','lit1'),(.24,.30,.34)); t.add('lunch',lambda k:L['shopfront'](11.,'lunch',None,NV,.30,.45,TA),fr(19.)); awning(t,19.45,29.55,(.62,.56,.44),(.05,.10,.17)); vault(t,19.47,29.53,.24,4.2,3.0,(.62,.55,.40),'checker',(.10,.16,.24),'room_l'); [lamp(t,x,1.75,2.25,3.0) for x in(20.8,23.4,26.0,28.4)]
    def ctr(k):
        vc((.085,.15,.23),.4); k.box(24.6,2.75,.03,8.8,.55,.92,.0,'-z'); vc((.66,.66,.68),.25,1); k.box(24.6,2.45,.10,8.8,.02,.12,.0); [k.box(24.6,2.47,z,8.8,.012,.02,0) for z in(.60,.70,.80)]; vc((.78,.74,.64),.2); k.box(24.6,2.70,.95,9.0,.78,.05,.015); vc((.66,.66,.68),.25,1); k.box(24.6,2.305,.955,9.0,.012,.04,0)
        vc((.52,.36,.19),.5); k.box(24.6,3.98,.03,8.8,.40,.92,0,'+y,-z'); k.box(24.6,3.96,.95,9.0,.46,.05,.01); [k.box(24.6,4.05,z,6.4,.26,.03,.004) for z in(1.50,1.88)]; vc((.66,.66,.68),.22,1); k.box(28.0,3.95,1.0,.62,.36,.62,.03); k.lathe([(.10,0),(.10,.22),(.04,.28),(0,.28)],27.85,3.95,1.62,16); k.lathe([(.10,0),(.10,.22),(.04,.28),(0,.28)],28.15,3.95,1.62,16)
    t.add('ctr',ctr); 
    def stool(k): vc((.66,.66,.68),.25,1); k.lathe([(.20,0),(.20,.015),(.05,.05),(.035,.08),(.035,.62),(.10,.66)],0,0,0,10); vc((.40,.04,.03),.35); k.lathe([(.16,.65),(.187,.67)],0,0,0,12); k.lathe([(.190,.705),(.18,.735),(.12,.752),(0,.756)],0,0,0,12); vc((.66,.66,.68),.22,1); k.lathe([(.187,.67),(.196,.685),(.190,.705)],0,0,0,12)
    [t.many(('stool',),stool,fr(21.1+i*.88,1.95,.03)) for i in range(9)]
    def cup(k): vc((.82,.80,.74),.2); k.lathe([(.075,.0),(.08,.014),(.03,.012),(.046,.085),(0,.05)],0,0,0,7)
    [t.many(('cup',),cup,fr(21.2+i*1.76,2.52,1.0)) for i in range(5)]; [t.many(('cup',),cup,fr(21.7+i*.28,4.03,z)) for z in(1.53,1.91) for i in range(0,21,2) if r.random()<.9]
    def pie(k): vc((.66,.68,.68),.25,1); k.lathe([(0,0),(.10,0),(.03,.02),(.03,.12),(.16,.125),(.165,.135),(0,.14)],0,0,0,12); vc((.66,.36,.10),.6); k.lathe([(.10,.14),(.135,.175),(.12,.19),(.06,.205),(0,.21)],0,0,0,10)
    [t.many(('pie',),pie,fr(x,2.78,1.0)) for x in(22.0,24.4,26.9)]; [t.many(('pie',),pie,fr(x,.62,.615)) for x in(25.2,26.1,27.0,27.9)]; t.add('lplat',platform(23.7,29.5),I4)
    # rain pipe between, sides, backs, roofs
    t.add('pipe',lambda k:(vc((.24,.25,.245),.5),k.cyl((6.92,-.24,.12),(6.92,-.24,6.9),.045,seg=10),[k.box(6.92,-.19,z,.15,.10,.035,.004) for z in(1.5,3.3,5.2)],k.box(6.92,-.22,6.85,.26,.22,.24,.015)))
    t.face(fr(0,dep,0,-90),dep,lambda x:steps(hb,dep)(dep-x),tuple(v*.94 for v in CR),'brick'); t.face(fr(30,0,0,90),dep,steps(hl,dep),tuple(v*.94 for v in TA),'brick')
    t.face(fr(7.2,dep,0,-90),dep,lambda x:steps(hh,dep)(dep-x),tuple(v*.94 for v in RD_),'brick',z0=6.9); t.face(fr(19.,0,0,90),dep,steps(hh,dep),tuple(v*.94 for v in RD_),'brick',z0=6.9)
    band=lambda k:(vc((.36,.33,.28),.85),k.box(dep/2,-.04,0,dep,.08,.30,0,'+y,-z')); t.many(('band',),band,fr(0,dep,0,-90)); t.many(('band',),band,fr(30,0,0,90))
    for x,w,h,tint,l,rr,ws,door,low,ch,sd in((0,7.2,hb,CR,'step',None,[(1.7,4.3),(5.5,4.3)],3.6,[(1.5,1.35),(5.7,1.35)],((.8,.6),),2),(7.2,11.8,hh,RD_,'step','step',[(1.8,4.2),(4.6,4.2),(7.4,4.2),(10.1,4.2),(1.8,7.6),(4.6,7.6),(7.4,7.6),(10.1,7.6)],7.4,[(1.8,1.35),(4.6,1.35)],((.15,.55),(.86,.62)),3),(19.,11.,hl,TA,None,'step',[(1.7,4.3),(4.4,4.3),(7.1,4.3),(9.5,4.3)],2.4,[(5.2,1.35),(8.2,1.35)],((.55,.6),),4)):
        q=Town.__new__(Town); q.same={}; q.obs=[]; q.cp={}; roof(q,w,dep,h,h+.44,tint,'brick',l,rr,seed=sd,chim=ch); rear(q,w,dep,h-.82,tint,'brick',ws,door=door,low=low,sp=(.3,),dcol=((.24,.20,.14),(.20,.05,.04),(.06,.08,.12))[sd-2])
        for key,(fn,Ms) in q.same.items(): t.same.setdefault(key if key[0]!='own' else ('own',key[1]+str(sd),key[2]),(fn,[]))[1].extend([fr(x)@m for m in Ms])
    t.finish(id,view=(-.8,-1.7,.55),size=2816,shelf=896,q=60); looks(id,[('barber',(-.38,-.5,.2),4.6,(-.3,-1.5,.12)),('hard',(-.06,-.5,.2),4.2,(-.15,-1.5,.10)),('lunch',(.32,-.5,.2),4.2,(.2,-1.5,.12)),('back',(0,0,.45),1.25,(.8,1.6,.8))])
# ---------------------------------------------------------------- the grain elevator past the ROAD CLOSED sign
def elevator(id):
    t=Town(); L=G; EL=(1.08,1.04,.96); dk=(.10,.095,.09); rust=(.30,.10,.05)
    # x to the right along the road front, y back. Four silos in a line, the long house on top of them, the tall house at the right end
    def silo(k):
        k.tex('silo',(1.,1.,1.)); n=12; p=lambda i,z:(4*math.cos(i/n*PI_/2),4*math.sin(i/n*PI_/2),z)
        for j in range(3): z0,z1=27.2*j/3,27.2*(j+1)/3; [k.poly([p(i,z0),p(i+1,z0),p(i+1,z1),p(i,z1)],uv=[(i/n*2,z0/8.4),((i+1)/n*2,z0/8.4),((i+1)/n*2,z1/8.4),(i/n*2,z1/8.4)],away=(0,0,(z0+z1)/2),smooth=True) for i in range(n)]
        k.tex('elev_lo',(.9,.88,.84)); k.poly([(0,0,27.2)]+[p(i,27.2) for i in range(n+1)],toward=(0,0,99))
    [t.many(('silo',),silo,fr(x,0,0,90*q)) for x in(-12.,-4.,4.,12.) for q in(2,3,0,1)]       # the first one is shaded for all of them, so it is the one with open air on both ends
    def ring(k): k.tex('silo_lo',(.86,.85,.84)); k.lathe([(4.0,-.06),(4.10,0),(4.10,.34),(4.0,.42)],0,0,0,48)
    [t.many(('ring',),ring,fr(x,0,z)) for x in(-12,-4,4,12) for z in(26.4,)]
    def hoop(k): vc((.22,.13,.09),.6,1); k.lathe([(4.0,-.035),(4.035,-.03),(4.035,.03),(4.0,.035)],0,0,0,40)
    [t.many(('hoop',),hoop,fr(x,0,z)) for x in(-12,-4,4,12) for z in(3.5,7.5,11.5,15.5,19.5,23.5)]
    def fillers(k):
        for x in(-8,0,8): k.tex('elev_lo',(.80,.78,.74)); [k.poly([(x-1.6,s*2.1,0),(x+1.6,s*2.1,0),(x+1.6,s*2.1,27),(x-1.6,s*2.1,27)],toward=(x,s*99,9)) for s in(-1,1)]
    t.add('fill',fillers)
    HW=[(x-.6,x+.6,1.2,2.9) for x in(-11.2,-8.4,8.4,11.2)]
    def house(k):       # the long house on top
        k.tex('elev',EL); wall((-14,-2.5),(14,-2.5),27.2,31.6,lambda:k.tex('elev',EL),(0,-99),[(a+14,b+14,27.2+c,27.2+d) for a,b,c,d in HW]); wall((-14,2.5),(14,2.5),27.2,31.6,lambda:k.tex('elev',EL),(0,99),[(a+14,b+14,27.2+c,27.2+d) for a,b,c,d in HW]); k.poly([(-14,-2.5,27.2),(-14,2.5,27.2),(-14,2.5,31.6),(-14,-2.5,31.6)],toward=(-99,0,29)); k.tex('elev_lo',EL); k.poly([(-14.0,-2.5,27.2),(14,-2.5,27.2),(14,2.5,27.2),(-14,2.5,27.2)],toward=(0,0,-99))
        vc(dk,.8); k.poly([(-14.3,-2.9,31.55),(12.5,-2.9,31.55),(12.5,0,32.5),(-14.3,0,32.5)],toward=(0,-9,99)); k.poly([(-14.3,2.9,31.55),(12.5,2.9,31.55),(12.5,0,32.5),(-14.3,0,32.5)],toward=(0,9,99)); k.tex('elev',EL); k.poly([(-14,-2.5,31.6),(-14,2.5,31.6),(-14,0,32.45)],toward=(-99,0,32)); vc((.16,.15,.14),.7); [k.box(-.9,s*2.9,31.45,26.8,.06,.16,0) for s in(-1,1)]; [k.beam((-14.3,s*2.92,31.55),(-14.3,0,32.52),.05,.18) for s in(-1,1)]; k.poly([(-14.3,-2.9,31.50),(12.5,-2.9,31.50),(12.5,2.9,31.50),(-14.3,2.9,31.50)],toward=(0,0,-99))
        k.tex('elev_lo',(.9,.86,.78)); k.poly([(-14.3,-2.9,31.5),(-14.3,2.9,31.5),(-14.3,0,32.5)],toward=(-99,0,31.8)); k.poly([(12.5,-2.9,31.5),(12.5,2.9,31.5),(12.5,0,32.5)],toward=(99,0,31.8))
        G['more']('grain',[(-6.8,-2.53,27.55),(6.8,-2.53,27.55),(6.8,-2.53,30.1),(-6.8,-2.53,30.1)],'more',toward=(0,-99,29)); vc((.24,.22,.18),.7); [k.box(x,-2.54,27.5,.12,.06,2.65,0,'+y') for x in(-6.86,6.86)]; [k.box(0,-2.54,z,13.84,.06,.12,0,'+y') for z in(27.44,30.09)]
    t.add('house',house); gw=lambda M,x,z,w,h,p:t.many(('gwin',w,h,p),lambda k:(k.tex('elev_lo',(.7,.68,.63)),[k.poly(q,toward=(w/2,.1,h/2)) for q in([(0,0,0),(0,.22,0),(0,.22,h),(0,0,h)],[(w,0,0),(w,.22,0),(w,.22,h),(w,0,h)],[(0,0,h),(w,0,h),(w,.22,h),(0,.22,h)],[(0,0,0),(w,0,0),(w,.22,0),(0,.22,0)])],art(p,quad(0,w,0,h,.20),'lit' if p.startswith('lit') else 'pane',toward=(w/2,-9,h/2)),vc((.20,.24,.22),.6),[k.box(x,.16,0,.07,.07,h,0,'+y') for x in(.035,w/2,w-.035)],[k.box(w/2,.165,z,w,.06,.06,0,'+y') for z in(0,h/3-.03,2*h/3-.03,h-.06)],k.tex('elev',(1.2,1.16,1.06)),k.box(w/2,-.04,-.16,w+.3,.18,.16,.02,'+y')),M@fr(x,0,z))
    for M,s in((fr(0,-2.5,0),1),(fr(0,2.5,0,180),-1)): [gw(M,a if s>0 else -b,27.2+c,b-a,d-c,p) for (a,b,c,d),p in zip(HW,('dim1','dim2','dim2','dim1'))]
    # the tall house: 8 m square, 36 m high
    X0,X1,Y0,Y1,HT=12.5,20.5,-4.5,4.5,36.; Wf=[(x,z) for z in(9.6,15.6,21.6,28.) for x in(1.3,3.5,5.7)]
    def tall(M,Lw,wins,key,z0=0,door=False):
        H=[(x,x+1.,z,z+1.8) for x,z in wins]+([(2.4,5.6,0,4.2)] if door else []); 
        for j in range(9):       # nine rings of concrete, each 4 m, so the picture stays sharp
            h_=tuple((a,b,max(c-4*j,0),min(d-4*j,4)) for a,b,c,d in H if c<4*j+4-1e-4 and d>4*j+1e-4); tr=tuple(round(z-4*j,2) for z in(7.8,13.8,19.8,26.,32.4,36.) if 4*j-1.2<z<4*j+5.2); t.many(('ring8',Lw,h_,tr),lambda k,h_=h_:wall((0,0),(Lw,0),0,4,lambda:k.tex('elev',EL),(Lw/2,-9),h_),M@fr(0,0,4*j))
        [gw(M,x,z,1.,1.8,('dim1','dim2','dim3','dim2','lit1','dim1')[i%6]) for i,(x,z) in enumerate(wins)]
    MF=fr(X0,Y0); tall(MF,8.,Wf,'f',door=True); tall(fr(X1,Y0,0,90),9.,[(x,z) for z in(15.6,21.6,28.) for x in(1.8,6.2)],'r'); tall(fr(X1,Y1,0,180),8.,[(x,z) for z in(9.6,15.6,21.6,28.) for x in(1.3,5.7)],'b'); tall(fr(X0,Y1,0,-90),9.,[(x,33.) for x in()],'l')
    def trim(k):
        k.tex('elev_lo',(1.15,1.11,1.02)); [k.box((X0+X1)/2,0,z,8.36,9.36,.36,.03,'') for z in(7.8,13.8,19.8,26.,32.4)]; k.box((X0+X1)/2,0,HT-.02,8.7,9.7,.5,.04); vc(dk,.8); k.box((X0+X1)/2,0,HT+.48,9.1,10.1,.30,.03); vc((.30,.31,.30),.6); k.box(X0+2.6,1.6,HT+.75,2.6,2.6,2.1,.04); vc(dk,.8); k.box(X0+2.6,1.6,HT+2.85,2.9,2.9,.18,.03); vc((.45,.09,.05),.5); k.cyl((X1-1.4,-2.4,HT+.7),(X1-1.4,-2.4,HT+6.),.06,.04,seg=10); k.set((1.,.10,.05),.3,mat='glowB'); k.lathe([(0,-.02),(.11,.02),(.13,.12),(.09,.22),(0,.25)],X1-1.4,-2.4,HT+6.,12)
        # the truck door, its hood, and the spout that fills the wagons
        x=X0+4.; vc((.05,.05,.05),.9); k.poly([(X0+2.4,Y0+1.6,0),(X0+5.6,Y0+1.6,0),(X0+5.6,Y0+1.6,4.2),(X0+2.4,Y0+1.6,4.2)],toward=(x,-99,2)); k.tex('elev_lo',(.55,.53,.5)); [k.poly([(a,Y0,0),(a,Y0+1.6,0),(a,Y0+1.6,4.2),(a,Y0,4.2)],toward=(x,Y0+.8,2)) for a in(X0+2.4,X0+5.6)]; k.poly([(X0+2.4,Y0,4.2),(X0+5.6,Y0,4.2),(X0+5.6,Y0+1.6,4.2),(X0+2.4,Y0+1.6,4.2)],toward=(x,Y0+.8,0)); k.poly([(X0+2.4,Y0,.02),(X0+5.6,Y0,.02),(X0+5.6,Y0+1.6,.02),(X0+2.4,Y0+1.6,.02)],toward=(x,Y0+.8,9)); vc((.24,.28,.26),.6); n=11; [k.box(x,Y0+.42,1.9+i*.21,3.1,.05,.19,.012) for i in range(n)]
        vc((.22,.24,.23),.6); k.box(x,Y0-.9,4.55,4.4,1.9,.12,.02); [k.beam((x+s*2.0,Y0,5.9),(x+s*2.0,Y0-1.7,4.65),.05,.05) for s in(-1,1)]
        [ (vc((.42,.44,.44),.45,1),k.tube([(X0-.5,Y0+1.,31.),(X0-1.6,Y0-1.2,24.),(X0-1.6,Y0-1.6,9.),(X0-1.6,Y0-2.6,6.6)],.26,16),vc((.25,.26,.26),.5,1),k.cyl((X0-1.6,Y0-2.6,6.6),(X0-1.6,Y0-2.95,5.7),.27,.36,16,capmat=None),k.set((.02,.02,.02),.95),k.cyl((X0-1.6,Y0-2.948,5.705),(X0-1.6,Y0-2.953,5.693),.32,.32,16),[k.box(X0-1.6,-3.7+z*.0-(.9 if z>10 else 1.),z,.09,2.6,.09,0) for z in(11.,18.)])]
    t.add('trim',trim)
    def lad(k):        # a ladder up the side, with a safety cage
        vc((.30,.31,.30),.5,1); [k.box(s*.24,-.16,0,.05,.05,4.0,0,'-z,+z') for s in(-1,1)]; [k.cyl((-.24,-.16,z),(.24,-.16,z),.016,seg=6,caps=False) for z in np.arange(.2,4.,.4)]; k.box(0,-.08,1.9,.62,.16,.05,0)
        for z in(1.0,3.0): k.tube([(-.26,-.16,z),(-.36,-.45,z),(-.22,-.78,z),(0,-.88,z),(.22,-.78,z),(.36,-.45,z),(.26,-.16,z)],.018,6)
        [k.cyl((x,y,0),(x,y,4.),.013,seg=5,caps=False) for x,y in((-.36,-.45),(0,-.88),(.36,-.45))]
    [t.many(('lad',),lad,fr(X1,Y0+4.5,2.4+4*i,90)) for i in range(8)]
    def pad(k):
        k.tex('walk',(1.02,1.,.96)); n=6
        for i in range(n): a,b=-17.+38.5*i/n,-17.+38.5*(i+1)/n; k.poly([(a+(.03 if i else 0),-9.5,0),(b-(.03 if i<n-1 else 0),-9.5,0),(b-(.03 if i<n-1 else 0),-3.,0),(a+(.03 if i else 0),-3.,0)],toward=(a,0,99)); vc((.12,.115,.10),.95); k.poly([(b-.03,-9.5,0),(b+.03,-9.5,0),(b+.03,-3.,0),(b-.03,-3.,0)],toward=(a,0,99)) if i<n-1 else 0; k.tex('walk',(1.02,1.,.96))
        k.tex('walk_lo',(.98,.96,.92)); k.poly([(-17,-3.,0),(21.5,-3.,0),(21.5,5.5,0),(-17,5.5,0)],toward=(0,0,99)); vc((.34,.32,.29),.9); c=[(-17,-9.5),(21.5,-9.5),(21.5,5.5),(-17,5.5)]; [k.poly([(*c[i],-.35),(*c[(i+1)%4],-.35),(*c[(i+1)%4],0),(*c[i],0)],toward=((c[i][0]+c[(i+1)%4][0])/2*9-10,(c[i][1]+c[(i+1)%4][1])/2*9,0)) for i in range(4)]; k.set((.2,.19,.17),.95,0,'vc_lo'); k.poly([(x,y,-.35) for x,y in c],toward=(0,0,-99))
    t.add('pad',pad); t.finish(id,view=(-.75,-1.6,.35),ao_dist=2.5); looks(id,[('sign',(-.08,-.3,.72),2.8,(-.3,-1.5,.12)),('foot',(.28,-.4,.12),3.4,(-.4,-1.5,.18)),('back',(0,0,.45),1.2,(.9,1.5,.5)),('ladder',(.5,0,.35),3.,(1.4,-.9,.2))])
# ---------------------------------------------------------------- a young street tree late in the fall, in its iron grate
def limb(k,P,R,seg,v0=0.):
    """a round, tapering branch along a list of points"""
    P=[Vector(p) for p in P]; n=len(P); d=[(P[min(i+1,n-1)]-P[max(i-1,0)]).normalized() for i in range(n)]; a=d[0].cross(Vector((.3,1,.2))).normalized(); rings=[]; v=v0; V=[]; tc=TL['bark_t']
    for i in range(n):
        a=(a-d[i]*a.dot(d[i])).normalized(); b=d[i].cross(a); v+=(P[i]-P[i-1]).length if i else 0; V.append(v/tc); rings.append([P[i]+(a*math.cos(t)+b*math.sin(t))*R[i] for t in[j/seg*TAU for j in range(seg)]])
    m=max(1,round(TAU*R[0]/tc*2))/2
    for i in range(n-1):
        for j in range(seg): q=(j+1)%seg; c=(P[i]+P[i+1])/2; pts=[rings[i][j],rings[i][q],rings[i+1][q],rings[i+1][j]]; k.poly(pts,uv=[(j/seg*m,V[i]),((j+1)/seg*m,V[i]),((j+1)/seg*m,V[i+1]),(j/seg*m,V[i+1])],away=c,smooth=True)
    k.poly(rings[-1],uv=[(.5,.5)]*seg,away=P[-2])
def tree(id):
    t=Town(); r=G['random'].Random(21); TW=[]; H=5.6
    def bend(p,d,L,n,up,wob):
        P=[Vector(p)]; d=Vector(d).normalized()
        for i in range(n): P.append(P[-1]+d*L/n); d=(d+Vector((r.gauss(0,wob),r.gauss(0,wob),up))).normalized()
        return P,d
    def wood(k):
        k.tex('bark_t',(1.05,1.,.95)); Pt,_=bend((0,0,.0),(.03,.02,1),H*.93,13,.10,.035); Rt=[.105*(1-(j/13)**.9*.93)+.004 for j in range(14)]; Rt[0]=.150; Rt[1]=.098; limb(k,Pt,Rt,12)
        a=r.uniform(0,TAU)
        for i in range(11):
            u=.36+.052*i; j=u*13; q=Pt[int(j)].lerp(Pt[min(int(j)+1,13)],j%1); a+=2.4+r.uniform(-.25,.25); rad=Rt[int(j)]*.62; L=(2.15-1.45*(u-.36)/.57)*r.uniform(.88,1.1); tilt=math.radians(56-22*(u-.36)/.57); d=Vector((math.cos(a)*math.sin(tilt),math.sin(a)*math.sin(tilt),math.cos(tilt))); P1,_=bend(q,d,L,6,.10,.09); R1=[max(rad*(1-.13*m_),.007) for m_ in range(7)]; limb(k,P1,R1,7)
            for h in range(6):
                w=.24+.135*h; j1=w*6; q1=P1[int(j1)].lerp(P1[min(int(j1)+1,6)],j1%1); dd=(P1[min(int(j1)+1,6)]-P1[int(j1)]); dd=dd.normalized() if dd.length>1e-6 else d; sd=dd.cross(Vector((0,0,1))).normalized()*(1 if h%2 else -1); d2=(dd*.75+sd*.75+Vector((0,0,r.uniform(.05,.45)))).normalized(); L2=L*(.50-.05*h)*r.uniform(.85,1.15); P2,_=bend(q1,d2,L2,4,.08,.11); R2=[max(R1[int(j1)]*.52*(1-.19*m_),.0042) for m_ in range(5)]; limb(k,P2,R2,5); TW.append(P2)
                for g in range(4):
                    q2=P2[1+g%4]; d3=((P2[-1]-P2[0]).normalized()*.7+Vector((r.gauss(0,.6),r.gauss(0,.6),r.gauss(.25,.35)))).normalized(); P3_,_=bend(q2,d3,L2*r.uniform(.30,.55),2,.05,.15); limb(k,P3_,[.0046,.0036,.0022],3); TW.append(P3_)
    t.add('wood',wood)
    LV=[(.74,.29,.018),(.64,.155,.014),(.44,.060,.016),(.74,.43,.045)]
    def leaf(c): 
        o=[(0,0),(.050,.004),(.038,.030),(.062,.052),(.028,.060),(0,.110)]
        def f(k):
            for s_ in(-1,1):
                vc(tuple(v*(1.06 if s_>0 else .92) for v in c),.6); m=[(0,0)]+[(x*s_,y) for x,y in o[1:-1]]+[(0,.11)]; k.poly([(x,y,abs(x)*.42-.10*y*y/.11) for x,y in m],toward=(0,0,9))
        return f
    fs=[leaf(c) for c in LV]; piece_first=[]
    def hang(M,i): t.many(('leaf',i),fs[i],M)
    # the wood has to be grown first, so the leaves know where the twigs are
    kk=G['KT']('dry'); G['B']=kk; st=r.getstate(); wood(kk); r.setstate(st); tw=list(TW); r2=G['random'].Random(5); n=0
    for P in tw:
        for q in range(2 if len(P)==3 else 3):
            if r2.random()<.66: p=P[-1].lerp(P[-2],r2.random()*.9); hang(Matrix.Translation(p)@Matrix.Rotation(r2.uniform(0,TAU),4,'Z')@Matrix.Rotation(math.radians(r2.uniform(-95,-20)),4,'X')@Matrix.Rotation(r2.gauss(0,.4),4,'Y')@Matrix.Scale(r2.uniform(1.0,1.6),4),r2.choices(range(4),(5,3,2,4))[0]); n+=1
    for q in range(90):
        x,y=r2.gauss(0,.42),r2.gauss(0,.42)
        if abs(x)<.92 and abs(y)<.92 and math.hypot(x,y)>.18: hang(Matrix.Translation((x,y,.020+r2.random()*.006))@Matrix.Rotation(r2.uniform(0,TAU),4,'Z')@Matrix.Rotation(r2.gauss(.0,.14),4,'X')@Matrix.Rotation(r2.gauss(0,.14)+(math.pi if r2.random()<.0 else 0),4,'Y')@Matrix.Scale(r2.uniform(.95,1.35),4),r2.choices(range(4),(3,3,4,2))[0])
    print('LEAVES',n,'twigs',len(tw),flush=True)
    def ground(k):
        a,b=.62,.98
        for (x0,x1,y0,y1) in((-b,-.004,-b,-a),(.004,b,-b,-a),(-b,-.004,a,b),(.004,b,a,b),(-b,-a,-a+.004,-.004),(-b,-a,.004,a-.004),(a,b,-a+.004,-.004),(a,b,.004,a-.004)): k.tex('walk',(1.02,1.,.95)); k.poly([(x0,y0,0),(x1,y0,0),(x1,y1,0),(x0,y1,0)],toward=(x0,y0,99))
        vc((.12,.11,.10),.95); k.poly([(-b,-b,-.004),(b,-b,-.004),(b,b,-.004),(-b,b,-.004)],toward=(0,0,99)); vc((.36,.34,.31),.88); c=[(-b,-b),(b,-b),(b,b),(-b,b)]; [k.poly([(*c[i],-.12),(*c[(i+1)%4],-.12),(*c[(i+1)%4],0),(*c[i],0)],toward=((c[i][0]+c[(i+1)%4][0])*9,(c[i][1]+c[(i+1)%4][1])*9,0)) for i in range(4)]; k.poly([(x,y,-.12) for x,y in c],toward=(0,0,-99))
        vc((.050,.036,.026),1.); k.poly([(-a,-a,-.002),(a,-a,-.002),(a,a,-.002),(-a,a,-.002)],toward=(0,0,99)); vc((.075,.085,.082),.5,.0); [k.box(s*(a-.022),0,0,.044,2*a,.016,.004,'-z') for s in(-1,1)]; [k.box(0,s*(a-.022),0,2*a-.088,.044,.016,.004,'-z') for s in(-1,1)]; k.lathe([(.258,0),(.258,.016),(.225,.016),(.225,0)],0,0,0,28); k.box(0,-(a+.24)/2,0,.030,a-.26,.016,.003,'-z'); k.box(0,(a+.24)/2,0,.030,a-.26,.016,.003,'-z')
        for j in range(-11,12):
            y=j*.0505; e=math.sqrt(max(.242**2-y*y,0)); [k.box(s*(e+(a-.04))/2 if e else s*(a-.03)/2,y,0,(a-.04)-e-(.012 if not e else 0),.026,.013,0,'-z') for s in(-1,1)]
    t.add('ground',ground); t.finish(id,size=2048,shelf=704,q=70,view=(-.7,-1.6,.30),ao_dist=.35,under=.6); looks(id,[('close',(.0,-.2,.62),2.6,(-.5,-1.5,.15)),('foot',(0,-.1,.04),4.5,(-.6,-1.4,.75)),('back',(0,0,.5),1.15,(.8,1.5,.35))])
ITEMS={'canal-harlow-coins-shop':harlow,'canal-bank':bank,'canal-shop-row':row,'canal-grain-elevator':elevator,'canal-street-tree':tree}
if __name__=='__main__':
    for id in sys.argv[sys.argv.index('--')+1:]: ITEMS[id](id); print('TOOK',id,round(time.time()-T0,1),flush=True)
