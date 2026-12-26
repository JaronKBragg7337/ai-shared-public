# Exhibits from The Defender. Models are the game's own (canal/build/exhibits.py); the coin is drawn again, sharper, with the same code (coin_pics.py).
#   blender -b --python e_exhibits.py -- <ids>
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); import b_violin as BV; from b_violin import *
X='C:/Users/lilli/AI-Shared/agents/dello/defender/site/lab/the-defender-3d/a/exhibits/'; T_=SH.TMP+'/'
def bring(n,flat=False,skip=()):
    ob=load(X+n+'.glb'); M=Matrix.Rotation(math.radians(-90),4,'X') if flat else Matrix.Identity(4); r=[]
    for o in ob: print('PIECE',o.name,[round(v,4) for v in o.dimensions],[m.name for m in o.data.materials],flush=True)
    for o in ob:
        w=<email>_world; o.parent=None; o.matrix_world=w
        if any(k in o.name for k in skip): o.hide_render=True; continue
        for m in o.data.materials: m.blend_method='OPAQUE' if hasattr(m,'blend_method') else None
        r.append(o)
    bpy.context.view_layer.update(); return r
def jacket(id):
    r=bring('jacket'); P=np.array([tuple(o.matrix_world@Vector(c)) for o in r for c in o.bound_box]); lo,hi=P.min(0),P.max(0); zt=hi[2]; print('JACKET',lo,hi)
    def f():      # a wooden hanger: shaped arms inside the shoulders, steel hook above the collar
        q=[(-.215,-.004,zt-.128),(-.15,-.004,zt-.086),(-.075,-.004,zt-.053),(0,-.004,zt-.040),(.075,-.004,zt-.053),(.15,-.004,zt-.086),(.215,-.004,zt-.128)]; S.tube('beech',S.spline(q,4),.0135,n=12,flat=(.55,1.35),wear=.0); a=np.linspace(-.35*PI,1.02*PI,17); hk=[(0,-.004,zt-.030),(0,-.004,zt+.022)]+[(.0225*math.sin(t+.35*PI)*1.0-.0 if 0 else -.0225*math.cos(t+PI/2+.0)*1.,-.004,zt+.0475+.0225*math.sin(t-PI/2)) for t in a]; 
        c=(0,zt+.052); R_=.023; arc=[(c[0]+R_*math.sin(t),-.004,c[1]-R_*math.cos(t)) for t in np.linspace(.0,1.52*PI,18)]; S.tube('steel',[(0,-.004,zt-.034),(0,-.004,zt+.010)]+arc,.0019,n=8); S.lathe('steel',[(0,0),(.0050,0),(.0050,.003),(0,.003)],at(0,-.004,zt-.0245),14,.0004)
    import l3_common as LC; LC.PLANE_[:]=['cloth']
    done(id,r+[wmesh(take(f),'hanger',wear=0)],size=2048,shelf=1024,q=84,normal=True,ao=.3,ao_dist=.04,back=.8,view=(-.5,-1.5,.12)); peek(id,'close',(0,-.4,.78),2.6,(-.3,-1.5,.3)); peek(id,'back',(0,0,.5),1.15,(.5,1.5,.2)); peek(id,'pocket',(.18,-.4,.35),3,(-.4,-1.4,.3)); LC.PLANE_[:]=[]
def key(id): done(id,bring('key',True),size=1024,shelf=768,q=84,ao=.45,ao_dist=.02,view=(-.4,-1.0,1.4),under=.9); peek(id,'close',(0,-.2,.5),1.9,(-.3,-1.,1.2)); thumb(id,0,(-.25,-.8,1.5),1.25)
def tray(id): done(id,bring('tray',True),size=1024,shelf=768,q=84,ao=.45,ao_dist=.03,view=(-.6,-1.2,1.3)); peek(id,'close',(-.2,-.3,.6),2.,(-.5,-1.1,1.1)); thumb(id,0,(-.45,-1.1,1.25),1.2)
def alarm(id): done(id,bring('alarm'),size=1024,shelf=1024,q=86,ao=.35,ao_dist=.02,back=.5,view=(-.5,-1.5,.25),boost={'screen':1.5}); peek(id,'close',(0,-.4,.6),2.,(-.4,-1.4,.4)); thumb(id,0,(-.5,-1.5,.25),1.15)
MT.update({k:((1,1,1),r_,T_+f+'.png',1,me,dict(ext=True,**({'n':T_+f+'_n.png','ns':1.1} if me else {}))) for k,f,r_,me in(('coina','coin_a',.34,.9),('coinb','coin_b',.34,.9),('cardf','card_front',.85,0),('cardb','card_back',.85,0))}); MT.update(cede=((.80,.78,.72),.9,0,0,0),coine=((.46,.45,.42),.36,0,0,.9),stap=((.62,.63,.65),.3,0,0,1))
def coin_parts():
    """the coin in its cardboard holder, which you can turn over to read the back"""
    h=.0635/2; ho=.0192; t=.0009; n=64; a=np.arange(n)/n*2*PI+PI/n*0; ca=np.column_stack([np.cos(a),np.sin(a)])*ho; rc=.0022
    def sq(q):       # a square with softly rounded corners, met along the same angle
        c,s=math.cos(q),math.sin(q); m=h/max(abs(c),abs(s)); x,y=c*m,s*m
        if abs(x)>h-rc and abs(y)>h-rc: cx,cy=math.copysign(h-rc,x),math.copysign(h-rc,y); v=np.array([x-cx,y-cy]); v=v/np.linalg.norm(v)*rc; return (cx+v[0],cy+v[1])
        return (x,y)
    so=np.array([sq(q) for q in a])
    def f():
        for s,m in((1,'cardf'),(-1,'cardb')):
            P=np.vstack([np.column_stack([so,np.full(n,s*t)]),np.column_stack([ca*1.02,np.full(n,s*t)])]); i=np.arange(n); j=(i+1)%n; F=np.concatenate([np.stack([i,j,j+n],1),np.stack([i,j+n,i+n],1)]); F=F if s>0 else F[:,::-1]; S.add(m,P,np.tile([0,0,s*1.],(len(P),1)),np.column_stack([.5+s*P[:,0]/(2*h),.5+P[:,1]/(2*h)]),F,np.zeros(len(P)),fixuv=True)
        i=np.arange(n); j=(i+1)%n
        for O,sg in((so,1),(ca*1.02,-1)): P=np.vstack([np.column_stack([O,np.full(n,-t)]),np.column_stack([O,np.full(n,t)])]); F=np.concatenate([np.stack([i,j,j+n],1),np.stack([i,j+n,i+n],1)]); S.add('cede',P,np.column_stack([np.vstack([O,O])*sg,np.zeros(2*n)]),P[:,:2],F if sg>0 else F[:,::-1],np.zeros(2*n))
        r=.0186; z=.00130
        for s,m in((1,'coina'),(-1,'coinb')):      # each face dips a hair below its rim, with a rounded edge
            pr=[(0,z-.00022),(.0168,z-.00022),(.0174,z),(.0182,z),(r,z-.0003)]; k=56; P=[(0,0,s*pr[0][1])]; U=[(.5,.5)]; q=np.arange(k)/k*2*PI
            for rr,zz in pr[1:]: P+=[(rr*math.cos(v),rr*math.sin(v),s*zz) for v in q]; U+=[(.5+s*rr/r*.4915*math.cos(v),.5+rr/r*.4915*math.sin(v)) for v in q]
            F=[(0,1+i_,1+(i_+1)%k) for i_ in range(k)]
            for b in range(3):
                for i_ in range(k): p0=1+b*k+i_; p1=1+b*k+(i_+1)%k; F+=[(p0,p0+k,p1+k),(p0,p1+k,p1)]
            F=np.array(F); F=F if s>0 else F[:,::-1]; S.add(m,P,np.tile([0,0,s*1.],(len(P),1)),U,F,np.zeros(len(P)),fixuv=True)
        k=112; q=np.arange(k)/k*2*PI; R_=np.where(np.arange(k)%2,r,r-.00012); i=np.arange(k); j=(i+1)%k; P=np.vstack([np.column_stack([np.cos(q)*R_,np.sin(q)*R_,np.full(k,-z+.0003)]),np.column_stack([np.cos(q)*R_,np.sin(q)*R_,np.full(k,z-.0003)])]); S.add('coine',P,P,P[:,:2],np.concatenate([np.stack([i,j,j+k],1),np.stack([i,j+k,i+k],1)]),np.zeros(2*k))
        for x,y,g in((-.0262,-.002,88),(.0262,.001,93),(-.001,-.0264,2)):      # three staples
            e=np.array([math.cos(math.radians(g)),math.sin(math.radians(g)),0])*.0052; c_=np.array([x,y,0])
            for s in(1,-1): S.tube('stap',[c_-e+[0,0,s*(t-.0004)],c_-e*.94+[0,0,s*(t+.00022)],c_+e*.94+[0,0,s*(t+.00022)],c_+e+[0,0,s*(t-.0004)]],.00030,n=6)
    return wmesh(take(f),'coin',weld=2e-6,angle=30)
def coin(id):
    done(id,[coin_parts()],size=2048,shelf=1024,q=88,normal=True,ao=.35,ao_dist=.004,under=1.,back=1.,boost={'coina':1.5,'coinb':1.5}); peek(id,'close',(0,0,.5),1.7,(-.35,-.8,1.4)); thumb(id,0,(-.3,-.75,1.5),1.35)
def phone(id): done(id,bring('phone'),size=1024,shelf=768,q=84,ao=.3,ao_dist=.01,back=.8,view=(-.5,-1.5,.25)); peek(id,'back',(0,0,.7),1.8,(.5,1.4,.4)); thumb(id,0,(-.55,-1.4,.25),1.15)
def lineup(id): done(id,bring('lineup',True),size=2048,shelf=1024,q=86,ao=.3,ao_dist=.02,back=1.,under=.3,view=(-.3,-1.,1.4)); peek(id,'close',(0,.25,.5),2.2,(-.3,-.9,1.3)); thumb(id,0,(-.2,-.75,1.5),1.02)
def lamptag(id): done(id,bring('tag',True),size=2048,shelf=1024,q=84,ao=.35,ao_dist=.015,back=1.,under=.9,view=(-.3,-1.,1.4)); peek(id,'close',(0,.1,.5),2.2,(-.35,-.9,1.1)); thumb(id,0,(-.2,-.75,1.5),1.0)
def folder(id): done(id,bring('folder',True),size=2048,shelf=1024,q=84,ao=.35,ao_dist=.015,back=1.,under=.5,view=(-.35,-1.,1.3)); peek(id,'close',(.0,.3,.6),2.1,(-.35,-1.,1.2)); peek(id,'side',(-.3,-.3,.5),3.,(-1.,-1.1,.35)); thumb(id,0,(-.28,-.85,1.35),1.1)
def thumbs(id): [thumb(i,0,(-.2,-.75,1.5),z) for i,z in(('exhibit-photo-lineup',1.0),('exhibit-lamp-tag',.98))]
ITEMS={'exhibit-case-folder':folder,'thumbs':thumbs,'exhibit-phone':phone,'exhibit-photo-lineup':lineup,'exhibit-lamp-tag':lamptag,'exhibit-jacket':jacket,'exhibit-key':key,'exhibit-coin':coin,'exhibit-coin-tray':tray,'exhibit-alarm-keypad':alarm}
if __name__=='__main__': run(ITEMS,os.environ.get('TAG','exh'))
