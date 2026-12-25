# long hair gathered low at one side and laid forward over the shoulder.  sidetail(points, places) moves the points; every strand keeps its order, so the painted strands run along the tail
import numpy as np, math
ss=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((np.asarray(x,float)-a)/(b-a),0,1)); nr=lambda v:v/np.maximum(np.linalg.norm(v,axis=-1,keepdims=True),1e-9)
def sidetail(P,e,side=1,length=.17):
    """e: ez eye height, nz neck joint height, ny neck axis (y), ray(origin,direction,far) -> distance or None against skin and clothes"""
    P=np.array(P,float); ez,nz,ny,ray=e['ez'],e['nz'],e['ny'],e['ray']; z0=ez-.028; zm=P[:,2].min(); t=np.clip((z0-P[:,2])/(z0-zm),0,1); mv=t>0
    phi=np.arctan2(P[:,0]*side,P[:,1]-ny); r=np.hypot(P[:,0],P[:,1]-ny); tg=.42; fg=math.radians(66); zg=ez-.112
    # how far out hair must lie round the neck and jaw
    A=np.linspace(-math.pi,math.pi,49); Zs=np.linspace(z0,zg-.02,9); T=np.zeros((9,49))
    for i,z in enumerate(Zs):
        for j,a in enumerate(A): d=np.array([math.sin(a)*side,math.cos(a),0]); h=ray(np.array([0,ny,z])+d*.16,-d,.16); T[i,j]=.16-h if h is not None else .05
    T=np.maximum(T,.045)
    for _ in range(2): T=(np.roll(T,1,1)+2*T+np.roll(T,-1,1))/4
    def skin(a,z): x=np.interp(a,A,np.arange(49)); y=np.interp(-z,-Zs,np.arange(9)); i,j=np.minimum(y.astype(int),7),np.minimum(x.astype(int),47); fy,fx=y-i,x-j; return (T[i,j]*(1-fx)+T[i,j+1]*fx)*(1-fy)+(T[i+1,j]*(1-fx)+T[i+1,j+1]*fx)*fy
    lay=np.zeros(len(P))          # which strands lie outside, 0..1
    for a in np.linspace(-math.pi,math.pi,25):
        m=mv&(np.abs(phi-a)<.2)
        if m.any(): lo,hi=np.percentile(r[m],[5,95]); q=np.clip((r-lo)/max(hi-lo,1e-4),0,1); lay=np.where(np.abs(phi-a)<.131,q,lay)
    q=np.clip(t/tg,0,1); s=ss(0,.92-.38*ss(1.5,2.5,np.abs(phi)),q); f1=phi+(fg+.10*(phi-fg)-phi)*s; z1=z0+(zg-z0)*q-.010*np.sin(math.pi*q); r1=r+(skin(f1,z1)+.004+.014*lay-r)*ss(0,.58,q); r1=np.maximum(r1,skin(f1,z1)+.003); W=np.c_[r1*np.sin(f1)*side,ny+r1*np.cos(f1),z1]
    # the tail itself: a soft rope from below the ear over the front of the shoulder
    def top(x,y): h=ray(np.array([x,y,nz+.045]),np.array([0,0,-1.]),.3); return nz+.045-h if h is not None else nz-.05          # from below the jaw, so only the shoulder counts
    def fro(x,z): h=ray(np.array([x,-.5,z]),np.array([0,1.,0]),.6); return -.5+h if h is not None else -.08
    g=np.array([math.sin(fg)*side*(skin(np.array([fg]),np.array([zg]))[0]+.013),ny+math.cos(fg)*(skin(np.array([fg]),np.array([zg]))[0]+.013),zg]); xs=side*.084; K=[g,None,None,None,None]; K[1]=np.array([side*.079,ny+.012,max(top(side*.079,ny+.012)+.029,zg-.045)]); K[2]=np.array([xs,ny-.045,top(xs,ny-.045)+.026]); z3=nz-.055; K[3]=np.array([xs,fro(xs,z3)-.028,z3]); z4=nz-length; K[4]=np.array([xs-side*.006,fro(xs-side*.006,z4)-.020,z4]); K=np.array(K)
    ku=np.r_[0,np.cumsum(np.linalg.norm(np.diff(K,axis=0),axis=1))]; ku/=ku[-1]; U=np.linspace(0,1,61); C=np.c_[[np.interp(U,ku,K[:,i]) for i in range(3)]].T
    for _ in range(30): C[1:-1]=(C[:-2]+2*C[1:-1]+C[2:])/4
    for k in range(1,60):          # never inside the jacket
        h=top(C[k,0],C[k,1])
        if C[k,1]>ny-.05: C[k,2]=max(C[k,2],h+.029)
        else: C[k,1]=min(C[k,1],fro(C[k,0],C[k,2])-.028)
    for _ in range(6): C[1:-1]=(C[:-2]+2*C[1:-1]+C[2:])/4
    Tn=nr(np.gradient(C,axis=0)); O=np.array([side*1.,-.35,.25]); N1=nr(O-(Tn@O)[:,None]*Tn); N2=np.cross(Tn,N1); u=np.clip((t-tg)/(1-tg),0,1); u=u*(1-.17*(.5+.5*np.sin(phi*9.+1.3*lay*4))*ss(.45,1.,u));          # ends of different lengths
    R=np.interp(u,[0,.08,.30,.65,.9,1],[.0140,.0215,.0275,.0270,.0170,.004])*(.42+.58*lay); I=lambda M:np.c_[[np.interp(u,U,M[:,i]) for i in range(3)]].T; th=phi*1.55+1.9; rope=I(C)+(I(N1)*np.cos(th)[:,None]*1.22+I(N2)*np.sin(th)[:,None]*.98)*R[:,None]
    b=ss(tg-.13,tg+.03,t)[:,None]; out=W*(1-b)+rope*b; return np.where(mv[:,None],out,P)
