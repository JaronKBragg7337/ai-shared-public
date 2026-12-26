# The Little Cinema's own things (popcorn machine, 35 mm projector, folding seat) and a reading armchair. All drawn in code for The Mall
#   blender -b --python g_new.py -- <ids>
import sys,os,json; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from f_canal import *
from mathutils.geometry import tessellate_polygon
MT.update(plush=((.70,.045,.040),.88,T_+'plush.png',5.,0),plushd=((.44,.022,.022),.9,T_+'plush.png',5.,0),tweed=((.165,.240,.145),.95,T_+'tweed.png',5.5,0),tweedd=((.070,.105,.060),.9,0,0,0),numplate=ex('numplate',.32,.85),projplate=ex('projplate',.32,.85),film35=ex('film35',.30),popsign=ex('popsign',.35),popbase=ex('popbase',.35),heap=ex('popheap',.8),
 wal=((1.02,.80,.62),.34,'walnut',1.4,0),wald=((.62,.46,.35),.32,'walnut',1.4,0),redp=((.52,.018,.016),.20,0,0,0),redin=((.40,.020,.016),.5,0,0,0),goldp=((.82,.51,.15),.24,0,0,1),kett=((.78,.79,.80),.16,0,0,1),trayin=((.62,.63,.64),.32,0,0,1),bulb=((1.,.80,.46),.3,0,0,0,dict(e=1.)),corn=((1.,.86,.56),.75,0,0,0),butter=((.90,.60,.20),.7,0,0,0),hull=((.30,.13,.03),.5,0,0,0),
 enam=((.055,.105,.092),.32,0,0,0),enamd=((.030,.058,.052),.40,0,0,0),nick=((.66,.66,.64),.22,0,0,1),cast=((.028,.030,.031),.62,0,0,0),gunm=((.13,.135,.14),.36,0,0,.9),filmb=((.030,.020,.015),.28,0,0,0),lens=((.030,.040,.075),.04,0,0,0),ruby=((.36,.012,.010),.10,0,0,0),beltm=((.045,.030,.022),.7,0,0,0),cordb=((.020,.020,.022),.5,0,0,0))
def frame(o,x,y,z):
    """a placement from an origin and three directions"""
    M=np.eye(4); M[:3,0],M[:3,1],M[:3,2],M[:3,3]=nrm(x),nrm(y),nrm(z),o; return M
nrm=S.nrm
SIDE=lambda x=0,y=0,z=0:frame((x,y,z),(0,1,0),(0,0,1),(1,0,0))      # draw a side view (y,z), thickness goes toward +x
FACE=lambda x=0,y=0,z=0:frame((x,y,z),(1,0,0),(0,0,1),(0,-1,0))      # draw a front view (x,z), thickness comes toward the viewer (-y)
def rpoly(pts,r,n=5):
    """an outline with rounded corners. r: one radius, or one per corner"""
    k=len(pts); r=[r]*k if not hasattr(r,'__len__') else r; o=[]
    for i in range(k):
        a,b,c=(np.array(pts[(i+q)%k],float) for q in(-1,0,1)); u,v=nrm(a-b),nrm(c-b)
        if r[i]<=0: o.append(tuple(b)); continue
        an=math.acos(np.clip(u@v,-1,1)); d=r[i]/math.tan(an/2); m=b+nrm(u+v)*r[i]/math.sin(an/2); p,q=b+u*d-m,b+v*d-m; t0=math.atan2(p[1],p[0]); dt=(math.atan2(q[1],q[0])-t0+PI)%(2*PI)-PI
        o+=[(m[0]+r[i]*math.cos(t0+dt*j/n),m[1]+r[i]*math.sin(t0+dt*j/n)) for j in range(n+1)]
    return o
# ---- upholstery: a pad is an outline (half width at every height) with a height on top of it, laid on a curved surface fn(x,s,h)
class Pad:
    def __init__(q,W,s0,s1,rb,rt,nb=4,nt=8,mid=8): q.a=(W,s0,s1,rb,rt,nb,nt,mid)
    def ring(q,i=0.):
        W,s0,s1,rb,rt,nb,nt,mid=q.a; W-=i; s0+=i; s1-=i; rb=max(rb-i,.002); rt=max(rt-i,.002); R=[(W-rb+rb*math.cos(t),s0+rb+rb*math.sin(t)) for t in np.linspace(-PI/2,0,nb+1)]+[(W,s0+rb+(s1-rt-s0-rb)*t) for t in np.linspace(0,1,mid+1)[1:-1]]+[(W-rt+rt*math.cos(t),s1-rt+rt*math.sin(t)) for t in np.linspace(0,PI/2,nt+1)]
        L=[(-x,s) for x,s in R[::-1]]; m=5; T_=[(R[-1][0]*(1-2*t),s1) for t in np.linspace(0,1,m+2)[1:-1]]; B=[(-R[0][0]*(1-2*t),s0) for t in np.linspace(0,1,m+2)[1:-1]]; return np.array(R+T_+L+B),np.array(R)
def fix(P,F,up):
    """turn every face so it looks the way up points"""
    F=np.array(F); n=np.cross(P[F[:,1]]-P[F[:,0]],P[F[:,2]]-P[F[:,0]]); return F if (n*up[F].mean(1)).sum()>0 else F[:,::-1]
def field(m,pad,H,fn,ins=(0,.0025,.006,.012,.020,.030),cols=None,i=0.,rows=None,uvk=1.,E=1e-4):
    """the soft face of a pad: height H(x,s,e) where e is the distance to the outline"""
    ring,R=pad.ring(i); c=[-1+2*k/9 for k in range(1,9)] if cols is None else cols; s1=R[-1][1]; s0=R[0][1]; V=sorted(set([round(s,6) for _,s in R]+[round(s,6) for s in([] if rows is None else rows)]))
    V=[s for k,s in enumerate(V) if k==0 or s-V[k-1]>.0015]; V[-1]=s1; hw=np.interp(V,R[:,1],R[:,0]); X=[]
    for w in hw: l=[w-min(q,w*.9*q/max(ins[-1],1e-9)) if ins[-1]>w*.9 else w-q for q in ins]; f=l[-1]; X.append([-q for q in l]+[f*q for q in c]+l[::-1])
    X=np.array(X); Sg=np.repeat(np.array(V)[:,None],X.shape[1],1); a=ring; b=np.roll(ring,-1,0); p=np.stack([X,Sg],-1).reshape(-1,1,2); ab=(b-a)[None]; t=np.clip(((p-a[None])*ab).sum(-1)/np.maximum((ab**2).sum(-1),1e-12),0,1); e=np.sqrt(((p-a[None]-ab*t[...,None])**2).sum(-1)).min(1).reshape(X.shape); h=H(X,Sg,e)
    P=np.stack(fn(X,Sg,h),-1); up=np.stack(fn(X,Sg,h+E),-1)-P; nv,nu=X.shape; N=np.cross(np.gradient(P,axis=1),np.gradient(P,axis=0)); N*=np.sign((N*up).sum(-1,keepdims=True)+1e-30); I=(np.arange(nv-1)[:,None]*nu+np.arange(nu-1)).ravel(); F=np.concatenate([np.stack([I,I+1,I+nu+1],1),np.stack([I,I+nu+1,I+nu],1)]); P=P.reshape(-1,3); return S.add(m,P,N.reshape(-1,3),np.stack([X,Sg],-1).reshape(-1,2)*uvk,fix(P,F,up.reshape(-1,3)),np.zeros(len(P)))
def loft(m,L,fn,E=1e-4):
    """a skin through matching outlines [(ring,h)...] that closes on itself"""
    k=len(L[0][0]); Q=[np.vstack([r,r[:1]]) for r,_ in L]; P=np.stack([np.stack(fn(r[:,0],r[:,1],np.full(k+1,h)),-1) for r,(_,h) in zip(Q,L)]); c=P.reshape(-1,3).mean(0); d1=np.gradient(P,axis=1); d1[:,0]=d1[:,-1]=(P[:,1]-P[:,-2])/2; d0=np.gradient(P,axis=0); N=np.cross(d1,d0); o=P-c; N*=np.sign((N*o).sum()) or 1
    l=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P[0],axis=0),axis=1))]; v=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P[:,0],axis=0),axis=1))]; n=len(L); I=(np.arange(n-1)[:,None]*(k+1)+np.arange(k)).ravel(); F=np.concatenate([np.stack([I,I+1,I+k+2],1),np.stack([I,I+k+2,I+k+1],1)]); U=np.stack(np.meshgrid(l,v),-1).reshape(-1,2); P=P.reshape(-1,3); N=N.reshape(-1,3); return S.add(m,P,N,U[:,::-1],fix(P,F,N),np.zeros(len(P)))
def pipe(m,ring,h,fn,r=.0038,n=6,skip=None):
    q=np.vstack([ring,ring[:2]]) if skip is None else ring[skip]; P=np.stack(fn(q[:,0],q[:,1],np.full(len(q),h)),-1); S.tube(m,P[:-1] if skip is None else P,r,None,n=n,caps=skip is not None)
rollh=lambda e,r,h:h*np.sqrt(np.clip(1-(1-np.clip(e/r,0,1))**2,0,1))
# ---------------------------------------------------------------- the folding cinema seat
def seat(id):
    lean=math.radians(15); y0,z0=.128,.395; cur=lambda x:.62*x*x
    def fb(x,s,h): t=h+cur(x)+.018*np.sin(np.clip(s/.62,0,1)*PI*1.0); return x,y0+s*math.sin(lean)-t*math.cos(lean),z0+s*math.cos(lean)+t*math.sin(lean)*1.
    tl=math.radians(5); fs=lambda x,s,h:(x,.095-s*math.cos(tl)+h*math.sin(tl)*0-0*x,.372+h+s*math.sin(tl))
    back=Pad(.236,0,.672,.035,.125); cush=Pad(.222,0,.445,.030,.060,nt=6)
    def f():
        # back: a bent walnut shell with a red pad set in it
        O,_=back.ring(0); B,_=back.ring(.0045); I_,_=back.ring(.011); loft('wal',[(I_,-.0015),(back.ring(.0025)[0],0.),(O,-.0030),(O,-.0125),(B,-.0165)],fb); field('wal',back,lambda x,s,e:np.full_like(x,-.0165),fb,ins=(0,.02),cols=[-.75,-.5,-.25,0,.25,.5,.75],i=.0045,rows=np.linspace(.06,.6,9))
        fd=S.PARTS[-1]; fd['F']=fd['F'][:,::-1]; fd['N']=-fd['N']      # this sheet is seen from behind
        fl=7; wz=.166; seam=.470
        def H(x,s,e):
            d=np.abs((x/wz*.5+.5)*fl%1-.5)*2; inside=np.clip((wz-np.abs(x))/.004,0,1); g=np.sqrt(np.clip(1-d**2,0,1)); fade=np.clip((seam-s)/.012,0,1)*np.clip((s-.045)/.012,0,1); base=rollh(e,.030,.036); head=rollh(np.abs(s-seam),.030,1.)*.9+.1; b=np.where(s>seam,base*(.72+.38*head),base*(.86+.0*x)); w=inside*fade; return b*(1-w)+w*(base*(.80+.34*g))
        cols=[]; k=fl*6
        W=.236-.012-.030
        field('plush',back,H,fb,i=.012,ins=(0,.002,.006,.013,.021,.030),cols=[(-wz+2*wz*j/k)/W for j in range(k+1)],rows=[.045,.051,.057]+list(np.linspace(.09,.44,7))+[.458,.464,.470,.476,.483,.495,.515])
        pipe('plushd',back.ring(.0125)[0],.0015,fb,.0036)
        # seat: a deep cushion with a round front, on a dark pan
        R0,_=cush.ring(0); R1,_=cush.ring(.004); loft('plush',[(R1,.004),(R0,.012),(R0,.050),(R0,.074)],fs); field('plush',cush,lambda x,s,e:.074+rollh(e,.040,.026)+.010*np.cos(np.clip(x/.22,-1,1)*PI/2)*np.clip(e/.06,0,1),fs,ins=(0,.003,.009,.018,.029,.040),cols=np.linspace(-1,1,11)[1:-1],rows=np.linspace(.04,.40,9)); pipe('plushd',R0,.0745,fs,.0040); pipe('plushd',R0,.0085,fs,.0034)
        P1=[cush.ring(q)[0] for q in(.012,.016,.040)]; loft('cast',[(P1[0],.004),(P1[0],-.010),(P1[1],-.014),(P1[2],-.018)],fs); field('cast',cush,lambda x,s,e:np.full_like(x,-.018),lambda x,s,h:fs(x,s,h),i=.040,ins=(0,.02),cols=[-.5,0,.5])
        fd=S.PARTS[-1]; fd['F']=fd['F'][:,::-1]; fd['N']=-fd['N']
        # standards: walnut panels with a raised field, brass line and iron feet
        for s in(-1,1):
            x0=s*.262-.0165; out=rpoly([(-.150,.018),(.168,.018),(.196,.600),(-.262,.600),(-.250,.500)],[.012,.012,.018,.020,.10],6); S.slab('wal',out,.033,SIDE(x0),b=.0045)
            inn=rpoly([(-.128,.050),(.144,.050),(.166,.548),(-.214,.548),(-.206,.500)],[.014,.014,.022,.022,.09],6)
            for sg,xx in((s,x0+(.033 if s>0 else 0)),):
                T=SIDE(xx) if s>0 else frame((xx,0,0),(0,-1,0),(0,0,1),(-1,0,0)); q=inn if s>0 else [(-a,b) for a,b in inn][::-1]; S.slab('wald',q,.0042,T,b=.0032); c=np.array(q); c=np.vstack([c,c[:1]]); w=np.column_stack([c,np.full(len(c),.0004)]); S.tube('goldp',(w@T[:3,:3].T+T[:3,3]),.0019,None,n=5,caps=False)
            foot=rpoly([(-.176,0),(.196,0),(.186,.022),(.120,.030),(-.100,.030),(-.166,.022)],[.003,.003,.006,.03,.03,.006],4); S.slab('cast',foot,.046,SIDE(s*.262-.023),b=.004)
            for yy in(-.150,.166): S.lathe('nick',[(0,0),(.0085,0),(.0085,.0035),(.006,.0058),(0,.0062)],at(s*.262,yy,.0236),6,0)
            # arm: a thick rounded walnut cap with a soft nose
            arm=rpoly([(-.292,-.031),(.190,-.031),(.190,.031),(-.292,.031)],[.029,.012,.012,.029],7); S.slab('wald',arm,.030,frame((s*.262,0,.6000),(0,1,0),(-1,0,0),(0,0,1)),b=.0100)
            # hinge, and the bracket that carries the back
            S.lathe('gunm',[(0,0),(.030,0),(.030,.004),(.024,.007),(.013,.008),(.013,.0195)][::1],frame((s*.2455,.078,.402),(0,1,0),(0,0,s),(-s,0,0)),24,.0008); S.lathe('nick',[(0,0),(.0075,0),(.0075,.002),(0,.003)],frame((s*.2375,.078,.402),(0,1,0),(0,0,s),(-s,0,0)),14,0)
            S.box('gunm',(.020,.030,.150),at(s*.2365,.158,.470,rx=-math.degrees(lean)),.003,2)
            for zz in(.500,.590): S.lathe('nick',[(0,0),(.006,0),(.006,.002),(0,.003)],frame((s*.226,.1745+(zz-.5)*.268+.008,zz),(1,0,0),(0,.26,.96),(0,.96,-.26)),12,0)
        # brass number plate, on the back near the top
        sp=.585; n=np.array([0,math.cos(lean),-math.sin(lean)]); u=np.array([0,math.sin(lean),math.cos(lean)]); o=np.array([float(v) for v in fb(np.array(0.),np.array(sp),np.array(-.0165))]); T=frame(o,(-1,0,0),u,n); S.slab('goldp',rpoly([(-.032,-.016),(.032,-.016),(.032,.016),(-.032,.016)],.005,4),.0026,T,b=.0008); flat('numplate',.060,.030,T@at(0,0,.00275)); [S.lathe('goldp',[(0,0),(.0024,0),(.0020,.0010),(0,.0014)],T@at(a*.0275,0,.0026),8,0) for a in(-1,1)]
    done(id,[wmesh(take(f),'seat',wear=0,angle=42,weld=4e-6)],size=2048,shelf=1024,q=80,ao=.5,ao_dist=.16,back=1.,view=(-.8,-1.5,.65),boost={'numplate':2.2},drop=False); peek(id,'close',(0,-.2,.68),2.,(-.6,-1.5,.6)); peek(id,'back',(0,0,.55),1.15,(.8,1.5,.6)); peek(id,'plate',(0,.45,.86),4.,(.3,1.5,.35)); peek(id,'under',(0,-.3,.3),2.2,(-1.1,-1.3,.15))
# ---------------------------------------------------------------- the reading armchair
def armchair(id):
    lean=math.radians(12); fb=lambda x,s,h:(x,.205+s*math.sin(lean)-(h+.35*x*x*np.clip(s/.3,0,1))*math.cos(lean),.300+s*math.cos(lean)+(h+.35*x*x*np.clip(s/.3,0,1))*math.sin(lean))
    back=Pad(.300,0,.690,.020,.150,nt=10); ch=Pad(.2925,0,.560,.030,.040,nt=5); fc=lambda x,s,h:(x,.225-s,.318+h+.010*s/.56)
    B=[(x,s) for s,xs in((.300,(-.18,-.06,.06,.18)),(.420,(-.12,0,.12)),(.540,(-.18,-.06,.06,.18))) for x in xs]
    def f():
        r0,_=back.ring(0)
        def H(x,s,e):
            h=rollh(e,.075,.085)+.022*np.exp(-((s-.24)/.10)**2)*np.clip(e/.05,0,1)
            for bx,bs in B: d=np.hypot(x-bx,s-bs); h=h-.030*np.exp(-(d/.022)**2)-.010*np.exp(-(d/.055)**2)
            return h
        us=np.linspace(-1,1,27)[1:-1]; field('tweed',back,H,fb,ins=(0,.004,.012,.026,.046,.072),cols=us,rows=np.linspace(.03,.66,30)); loft('tweed',[(back.ring(.006)[0],-.090),(r0,-.080),(r0,-.040),(r0,0)],fb); field('tweed',back,lambda x,s,e:np.full_like(x,-.090),fb,i=.006,ins=(0,.03),cols=np.linspace(-1,1,8)[1:-1],rows=np.linspace(.05,.62,9)); fd=S.PARTS[-1]; fd['F']=fd['F'][:,::-1]; fd['N']=-fd['N']
        pipe('tweedd',r0,.001,fb,.0050); pipe('tweedd',r0,-.0815,fb,.0042)
        for bx,bs in B:
            q=np.array([[bx]]),np.array([[bs]]); e=np.array([[.2]]); h=H(*q,e); p=[float(v[0,0]) for v in fb(*q,h+.0015)]; n=np.array([0,-math.cos(lean),math.sin(lean)]); S.lathe('tweedd',[(0,-.004),(.0115,-.003),(.0125,.0005),(.0100,.0042),(.0050,.0060),(0,.0064)],frame(p,(1,0,0),np.cross(n,(1,0,0)),n),14,0)
        # the seat cushion, thick and a little crowned, with cord round both edges
        q0,_=ch.ring(0); q1,_=ch.ring(.004); loft('tweed',[(q1,.002),(q0,.012),(q0,.055),(q0,.098),(q1,.108)],fc); field('tweed',ch,lambda x,s,e:.108+rollh(e,.110,.034),fc,i=.004,ins=(0,.008,.024,.050,.082,.114),cols=np.linspace(-1,1,9)[1:-1],rows=np.linspace(.03,.53,12)); pipe('tweedd',q1,.1085,fc,.0048); pipe('tweedd',q1,.0040,fc,.0044)
        # the frame under it, and two rolled arms
        S.box('tweed',(.600,.560,.190),at(0,-.050,.130),.012,0,seg=2)
        for s in(-1,1):
            pr=[(-.055,.130),(.062,.130),(.062,.470)]; cx,cz,r=.020,.545,.074; a=np.linspace(-.92,PI,16); pr+=[(cx+r*math.cos(t),cz+r*math.sin(t)*.96) for t in a]; pr+=[(-.055,.40),(-.055,.27)]; pr=[(s*x,z) for x,z in pr]; pr=pr if s>0 else pr[::-1]; n=len(pr); Q=np.array(pr); X=s*.355; ys=[-.352,-.346,.250]; ins=[.010,0,0]; c=Q.mean(0); d=np.roll(Q,-1,0)-Q; en=nrm(np.stack([d[:,1],-d[:,0]],1)); vn=nrm(en+np.roll(en,1,0)); P=[];U=[];F=[];L=np.r_[0,np.cumsum(np.linalg.norm(np.diff(np.vstack([Q,Q[:1]]),axis=0),axis=1))]
            for y,i_ in zip(ys,ins):
                R=Q-vn*i_; R=np.vstack([R,R[:1]]); P+=[(X+a_,y,b_) for a_,b_ in R]; U+=[(l,y) for l in L]
            for k in range(len(ys)-1):
                for j in range(n): b=k*(n+1)+j; e=b+n+1; F+=[(b,b+1,e+1),(b,e+1,e)]
            P=np.array(P); up=P-np.array([X,0,.38]); up[:,1]=0; vN=np.vstack([np.vstack([vn,vn[:1]])]*len(ys)); S.add('tweed',P,np.column_stack([vN[:,0],np.zeros(len(vN)),vN[:,1]]),np.array(U),fix(P,F,up),np.zeros(len(P)))
            inn=Q-vn*.010; fr=[(X+a_,-.352,b_) for a_,b_ in inn]; tri=tessellate_polygon([[Vector((a_,b_,0)) for a_,b_ in inn]]); P=np.array(fr); up=np.tile([0,-1.,0],(n,1)); S.add('tweed',P,up,inn,np.array([t if np.cross(inn[t[1]]-inn[t[0]],inn[t[2]]-inn[t[0]])>0 else t[::-1] for t in tri]),np.zeros(n))
            bk=[(X+a_,.250,b_) for a_,b_ in Q]; tri=tessellate_polygon([[Vector((a_,b_,0)) for a_,b_ in Q]]); P=np.array(bk); S.add('tweed',P,-up,Q,np.array([t if np.cross(Q[t[1]]-Q[t[0]],Q[t[2]]-Q[t[0]])<0 else t[::-1] for t in tri]),np.zeros(n))
            q=np.vstack([inn+vn*.003,(inn+vn*.003)[:2]]); S.tube('tweedd',np.column_stack([X+q[:,0],np.full(len(q),-.3515),q[:,1]])[:-1],.0046,None,n=6,caps=False)
            # turned feet in front on small brass cups, plain raked ones behind
            S.lathe('wald',[(0,.024),(.0125,.024),(.0150,.034),(.0235,.066),(.0300,.092),(.0315,.102),(.0290,.110),(.0340,.116),(.0340,.124),(.0300,.130),(0,.130)],at(s*.355,-.305,0),24,.0012); S.lathe('goldp',[(0,0),(.0150,0),(.0165,.004),(.0150,.026),(.0125,.028)],at(s*.355,-.305,0),20,.0008); S.tube('wald',[(s*.335,.245,.0),(s*.335,.222,.135)],[.0155,.0220],None,n=4)
        S.box('tweedd',(.640,.012,.004),at(0,-.330,.131),.001,0,seg=1)
    LC.PLANE_[:]=[]; done(id,[wmesh(take(f),'armchair',wear=0,angle=44,weld=4e-6)],size=2048,shelf=1024,q=78,ao=.55,ao_dist=.18,back=.8,view=(-.8,-1.5,.65),drop=False); peek(id,'close',(-.1,-.2,.62),2.,(-.7,-1.4,.7)); peek(id,'back',(0,0,.5),1.1,(.8,1.5,.6)); peek(id,'arm',(-.4,-.4,.5),2.6,(-.6,-1.5,.35))
ITEMS={'cinema-seat':seat,'canal-armchair':armchair}
if __name__=='__main__': run(ITEMS,os.environ.get('TAG','new'))
