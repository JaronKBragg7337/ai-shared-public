"""A violin in real measurements (metres). It lies on its back: x across, y along (0 = bottom, scroll at the far end), z up out of the top. cello=True: longer, wider, much deeper ribs."""
import numpy as np, math
from shapes import *
import shapes as S
LOW=[(0,0),(22,.8),(46,5.5),(70,18),(89,38),(100.5,60),(104,81),(102,100),(96,116),(92.4,127),(93.8,136.5)]
MID=[(90,141.5),(79,143.5),(68,151),(59.5,166),(55.6,184),(55,198),(57.5,213),(63,226),(70,234.5),(76.5,238)]
UP=[(79.3,243),(76.2,252),(78,263),(81.8,275),(84,289),(82,306),(73,324),(56,340),(33,350.5),(14,354.6),(0,355.5)]
def half(): return np.vstack([spline(LOW,14),spline(MID,12),spline(UP,14)])/1000
def outline(grow=0.):
    h=half(); full=np.vstack([h,(h*[-1,1])[-2:0:-1]])
    if FINE<.7: full=full[::2]
    if grow: d=nrm(np.roll(full,-1,0)-np.roll(full,1,0)); full=full+np.stack([d[:,1],-d[:,0]],1)*grow
    return full
def width(y,grow=0.):
    h=half(); k=np.argsort(h[:,1],kind='stable'); return np.maximum(np.interp(y,h[k,1],h[k,0]),0)+grow
_Y=np.linspace(-.05,.41,921); _W=np.where((_Y<0)|(_Y>.3555),0,width(np.clip(_Y,0,.3555))); _k=np.exp(-(np.arange(-60,61)*.0005/.0085)**2/2); _WS=np.convolve(_W,_k/_k.sum(),'same')
def arch(x,y,H=.0155):
    """height of the arched plate above its flat edge. The swell follows a smoothed outline, so the corners stay flat and no crease runs across"""
    x=np.abs(x); w=np.maximum(width(y),.002); ws=np.maximum(np.minimum(np.interp(y,_Y,_WS),w*1.25),.003); a=np.clip((y-.1775)/.1735,-1,1); L=(1-np.abs(a)**2.5)**.95; u=np.clip(x/(ws*.93),0,1); c=(np.cos(np.clip((u-.03)/.97,0,1)*math.pi)*.5+.5)**.9; d=np.clip((w-x)/.0105,0,1); d=d*d*(3-2*d); return H*L*c*d-.0008*np.exp(-((w-x)-.0075)**2/.000010)
FINE=1.
def plate(m,z,sgn=1,n=0,k=0,edge=.0036,**kw):
    """arched top (sgn 1) or back (sgn -1) with a rounded, overhanging edge"""
    n=n or int(61*FINE)//2*2+1; k=k or int(230*FINE)
    ys=.1777*(1-np.cos(np.linspace(0,math.pi,k)))+.0001; us=np.sin(np.linspace(-1,1,n)*math.pi/2); w=width(ys)
    X=us[None]*w[:,None]; Y=np.repeat(ys[:,None],n,1); Z=arch(X,Y)+edge; P=np.stack([X,Y,Z*sgn+z],2); du=np.gradient(P,axis=1); dv=np.gradient(P,axis=0); N=np.cross(du,dv).reshape(-1,3)*sgn; i=(np.arange(k-1)[:,None]*n+np.arange(n-1)).ravel(); F=np.concatenate([np.stack([i,i+1,i+n+1],1),np.stack([i,i+n+1,i+n],1)]); F=F if sgn>0 else F[:,::-1]
    W=np.clip((np.abs(X)-(w[:,None]-.0035))/.0025,0,1).ravel()*(w[:,None]>.01).repeat(n,1).ravel(); U=np.stack([X,Y],2).reshape(-1,2); r=S.RS.rand(); add(m,P.reshape(-1,3),N,U,F,W,r=r,**kw)
    O=outline(); q=len(O); d=nrm(np.roll(O,-1,0)-np.roll(O,1,0)); en=np.stack([d[:,1],-d[:,0]],1); P=[];N=[];F=[]   # the rim, half round
    for j in range(7): t=j/6*math.pi; P.append(np.column_stack([O+en*math.sin(t)*edge*.42,np.full(q,z+sgn*(edge/2+math.cos(t)*edge/2))])); N.append(np.column_stack([en*math.sin(t),np.full(q,sgn*math.cos(t))]))
    for j in range(6):
        a=np.arange(q)+j*q; b=(np.arange(q)+1)%q+j*q; t=np.concatenate([np.stack([a+q,b+q,b],1),np.stack([a+q,b,a],1)]); F.append(t if sgn>0 else t[:,::-1])
    P=np.vstack(P); add(m,P,np.vstack(N),P[:,:2],np.vstack(F),np.ones(len(P)),r=r,**kw)
def on_top(m,line,wid,z,lift,sgn=1,H=1.,**kw):
    """a thin strip that follows the arch: inlay lines, f-holes"""
    L=np.asarray(line,float); wid=np.broadcast_to(np.asarray(wid,float),(len(L),)); d=nrm(np.gradient(L,axis=0)); s=np.stack([d[:,1],-d[:,0]],1); P=[];F=[]
    for q in(-1,-.33,.33,1): X=L+s*(wid/2*q)[:,None]; P.append(np.column_stack([X,(arch(X[:,0],X[:,1])+.0036+lift)*sgn+z]))
    n=len(L); P=np.vstack(P)
    for j in range(3): a=np.arange(n-1)+j*n; t=np.concatenate([np.stack([a,a+n,a+n+1],1),np.stack([a,a+n+1,a+1],1)]); F.append(t)
    F=np.vstack(F); p=P[F[0]]; F=F if np.cross(p[1]-p[0],p[2]-p[0])[2]*sgn>0 else F[:,::-1]; add(m,P,np.tile([0,0,sgn],(len(P),1)),P[:,:2],F,**kw)
_F=np.array([(33.5,212),(29,209.5),(26.6,204),(29,198.5),(33.5,196),(39,192),(44,182),(47,171),(51.5,161),(57.5,156),(63,157),(65.5,161.5),(63.5,166),(59,167.5)],float)
FM=lambda q:np.column_stack([np.asarray(q)[:,0]-5.5,122+(np.asarray(q)[:,1]-156)*1.34])      # the notches of the f-holes sit 160 mm from the bottom, where the bridge stands
FH=FM(_F)
def fhole(z,black):
    c=spline(FH,9)/1000; t=np.linspace(0,1,len(c)); w=.0020+.0042*np.exp(-((t-.5)/.27)**2)+.0004; w=np.where((t<.10)|(t>.90),.0034,w)
    for s in(1,-1):
        on_top(black,c*[s,1],w,z,.00016)
        for a,b,R in((29.4,191.6,.0033),(52.4,130.6,.0043)): q=np.linspace(0,2*math.pi,21); xy=np.array([(0,0)]+[(math.cos(v)*R,math.sin(v)*R) for v in q])+[a/1000*s,b/1000]; P=np.column_stack([xy,arch(xy[:,0],xy[:,1])+.0036+.0002+z]); add(black,P,np.tile([0,0,1.],(len(P),1)),xy,[(0,i,i+1) for i in range(1,21)])
def scroll(m,T,wid=1.):
    """the volute: a strap wound two and a quarter turns, wider toward its eye"""
    k=int(150*max(FINE,.5)); t=np.linspace(0,1,k); a=t*2*math.pi*2.25; R=.0190*np.exp(-a*.128); X=np.stack([np.zeros(k),-np.cos(a)*R,np.sin(a)*R],1); th=R*(1-math.exp(-.128*2*math.pi))*.62+.0002; W=(.0105+.0105*np.clip(t*1.15,0,1)**1.4)*wid; P=[];N=[];F=[]; o=np.stack([np.zeros(k),-np.cos(a),np.sin(a)],1); c=16
    q=np.arange(c)/c*2*math.pi; ex=.42; cx=np.sign(np.cos(q))*np.abs(np.cos(q))**ex; cy=np.sign(np.sin(q))*np.abs(np.sin(q))**ex; nx=np.sign(np.cos(q))*np.abs(np.cos(q))**(2-ex); ny=np.sign(np.sin(q))*np.abs(np.sin(q))**(2-ex)
    for i in range(k): P.append(X[i]+np.outer(cx,[W[i],0,0])+np.outer(cy,o[i])*th[i]); N.append(np.outer(nx,[th[i],0,0])+np.outer(ny,o[i])*W[i])
    for i in range(k-1):
        for j in range(c): b=(j+1)%c; F+=[(i*c+j,i*c+b,i*c+c+b),(i*c+j,i*c+c+b,i*c+c+j)]
    P=np.vstack(P); N=np.vstack(N); f=np.array(F); p=P[f[8]]; g=np.cross(p[1]-p[0],p[2]-p[0]); f=f if g@N[f[8][0]]>0 else f[:,::-1]; add(m,P,N,P[:,[0,1]],f,np.repeat(np.linspace(.3,1,k),c)*.6,T); 
    for s in(-1,1): rod(m,.0036,.0022,T@at(s*(W[-1]-.0006)-(.0022 if s<0 else 0),0,0,ry=90),16,.0008)
def violin(top='v_top',back='v_back',neck='v_neck',black='ebony',strings=True,fittings=True,chin=True,ribs=.030,open_=False,peg='ebony',bow=False):
    """made around z=0 = underside of the ribs"""
    O=outline(-.0026); q=len(O); d=nrm(np.roll(O,-1,0)-np.roll(O,1,0)); en=np.stack([d[:,1],-d[:,0]],1); L=np.r_[0,np.cumsum(np.linalg.norm(np.diff(np.vstack([O,O[:1]]),axis=0),axis=1))]; O2=np.vstack([O,O[:1]]); e2=np.vstack([en,en[:1]]); P=np.vstack([np.column_stack([O2,np.zeros(q+1)]),np.column_stack([O2,np.full(q+1,ribs)])]); a=np.arange(q); add(back,P,np.vstack([np.column_stack([e2,np.zeros(q+1)])]*2),np.column_stack([P[:,2],np.tile(L,2)]),np.concatenate([np.stack([a,a+1,a+q+2],1),np.stack([a,a+q+2,a+q+1],1)]))
    plate(back,0,-1); 
    if open_: return
    plate(top,ribs,1); pl=outline(-.0044); pl=np.vstack([pl,pl[:2]])
    for off,m,w in((0,black,.0013),): on_top(m,pl,w,ribs,.00010); on_top(m,pl,w,0,.00010,-1)
    fhole(ribs,black)
    zt=ribs+.0036; ang=-5.2; NT=at(0,.352,zt+.0045,rx=-ang)                                    # neck leans back a little
    def nk():
        k=40; y=np.linspace(-.006,.137,k); w=np.interp(y,[-.006,.137],[.0168,.0122]); th=np.interp(y,[-.006,.012,.030,.120,.137],[.034,.0275,.0168,.0140,.0190]); c=22; a=np.linspace(math.pi,2*math.pi,c); P=[];N=[]
        for i in range(k): P.append(np.column_stack([np.cos(a)*w[i],np.full(c,y[i]),np.sin(a)*th[i]])); N.append(np.column_stack([np.cos(a)*th[i],np.zeros(c),np.sin(a)*w[i]]))
        i=(np.arange(k-1)[:,None]*c+np.arange(c-1)).ravel(); P=np.vstack(P); add(neck,P,np.vstack(N),P[:,:2],np.concatenate([np.stack([i,i+1,i+c+1],1),np.stack([i,i+c+1,i+c],1)])[:,::-1])
        for s in(-1,1):                                                                          # the box the pegs go through
            poly=np.vstack([spline([(.128,-.0190),(.150,-.0240),(.180,-.0312),(.203,-.0360),(.219,-.0360)],6),spline([(.222,-.0240),(.214,-.0120),(.203,-.0066),(.190,-.0030),(.160,.0012),(.128,.0035)],6)]); slab(neck,poly,.0046,at(s*.0112-(.0025),0,0)@np.array([[0,0,1,0],[1,0,0,0],[0,1,0,0],[0,0,0,1.]]),.0009)
        box(neck,(.019,.074,.0045),at(0,.170,-.0285,rx=-11),.001,1); box(neck,(.021,.012,.024),at(0,.134,-.0195),.002,1); scroll(neck,at(0,.2205,-.0175),1.)
        if fittings:
            fb=[]; k=30; c=13
            for y in np.linspace(-.131,.139,k): w=np.interp(y,[-.131,.139],[.0212,.0119]); a=np.linspace(-1,1,c); fb.append(np.column_stack([a*w,np.full(c,y),.0052+.0032*(1-a**2)*(w/.0212)]))
            P=np.vstack(fb); i=(np.arange(k-1)[:,None]*c+np.arange(c-1)).ravel(); add(black,P,np.column_stack([P[:,0]*14,np.zeros(len(P)),np.ones(len(P))]),P[:,:2],np.concatenate([np.stack([i,i+1,i+c+1],1),np.stack([i,i+c+1,i+c],1)]),np.zeros(len(P)))
            for s in(-1,1): e=np.array([(s*np.interp(y,[-.131,.139],[.0212,.0119]),y,z) for y in(-.131,.139) for z in(.0002,.0052)]); add(black,e,np.tile([s,0,0],(4,1)),e[:,1:],[(0,2,3),(0,3,1)] if s>0 else [(0,3,2),(0,1,3)],np.ones(4)*.5)
            box(black,(.0424,.0016,.0050),at(0,-.1312,.0002),.0006); w=.0121; slab(black,[(-w,0),(w,0),(w,.0070),(w*.6,.0088),(0,.0096),(-w*.6,.0088),(-w,.0070)],.0052,at(0,.1442,.0003,rx=90),.0006)
            for j,(y,s) in enumerate(((.149,1),(.163,-1),(.176,1),(.189,-1))):
                z=-.0165-.05*(y-.149)*3; X=at(-s*.0160,y,z,ry=s*90); lathe(peg,[(0,0),(.0029,0),(.0036,.034),(.0052,.0355),(.0052,.0375),(.0036,.039),(.0034,.0415)],X,18,.0006); lathe(peg,[(0,0),(.0042,.0008),(.0064,.0035),(.0062,.0062),(.003,.0085),(0,.009)],X@at(0,0,.0405)@np.diag([1.75,.62,1.55,1.]),18,.0005)
    group(nk,NT)
    if not fittings: return
    # bridge, tailpiece, chin rest, button
    c=[(-.0205,0),(-.0125,0),(-.0098,.0062),(-.0040,.0088),(0,.0095),(.0040,.0088),(.0098,.0062),(.0125,0),(.0205,0),(.0207,.0032),(.0182,.0072),(.0160,.0135),(.0195,.0175),(.0178,.0225),(.0186,.0285),(.0125,.0322),(.0045,.0338),(-.0045,.0338),(-.0125,.0320),(-.0186,.0272),(-.0178,.0215),(-.0195,.0170),(-.0160,.0135),(-.0182,.0072),(-.0207,.0032)]
    zb=zt+float(arch(np.array([.0165]),np.array([.1580]))[0])-.0002; slab('maple',c,.0040,at(0,.1605,zb,rx=90),.0005)
    k=26; y=np.linspace(.0100,.1050,k); w=np.interp(y,[.010,.033,.105],[.0098,.0112,.0205]); zz=np.interp(y,[.010,.105],[zt+.0040,zt+.0235]); a=np.linspace(-1,1,11); P=np.vstack([np.column_stack([a*w[i],np.full(11,y[i]),zz[i]+.0065*(1-a**2)*w[i]/.0205+.001]) for i in range(k)]); i=(np.arange(k-1)[:,None]*11+np.arange(10)).ravel(); F=np.concatenate([np.stack([i,i+1,i+12],1),np.stack([i,i+12,i+11],1)]); N=np.column_stack([P[:,0]*28,np.full(len(P),-.17),np.ones(len(P))]); add(black,P,N,P[:,:2],F,np.repeat(np.linspace(0,1,k)>.9,11)*.8); add(black,P*[1,1,1]-[0,0,.0036],-N,P[:,:2],F[:,::-1])
    for s in(-1,1): add(black,np.vstack([np.column_stack([s*w,y,zz+.001]),np.column_stack([s*w,y,zz-.0026])]),np.tile([s,0,0],(2*k,1)),np.column_stack([np.zeros(2*k),np.tile(y,2)]),np.concatenate([np.stack([np.arange(k-1),np.arange(k-1)+k,np.arange(k-1)+k+1],1),np.stack([np.arange(k-1),np.arange(k-1)+k+1,np.arange(k-1)+1],1)])[:,::-s],np.ones(2*k)*.6)
    box(black,(.041,.0022,.0052),at(0,.1055,zt+.0215),.0008); lathe(black,[(0,-.003),(.0042,-.003),(.0042,.004),(.0068,.0055),(.0062,.0092),(0,.0105)],at(0,-.001,ribs*.5,rx=90),20,.0008); box(black,(.030,.0035,.0040),at(0,.0012,zt+.0006),.0008); tube(black,[(-.0052,.011,zt+.0055),(-.0050,.003,zt+.0052),(-.003,-.0045,zt-.004),(0,-.0095,ribs*.5)],.0011,n=8); tube(black,[(.0052,.011,zt+.0055),(.0050,.003,zt+.0052),(.003,-.0045,zt-.004),(0,-.0095,ribs*.5)],.0011,n=8)
    if chin:
     cr=spline([(-.016,.006),(-.030,.004),(-.058,.010),(-.078,.026),(-.086,.050),(-.080,.070),(-.062,.074),(-.040,.066),(-.024,.050),(-.016,.030)],6,True); cc=cr.mean(0); g=9; P=[];
     for j in range(g+1): f=1-j/g; P.append(np.column_stack([cc+(cr-cc)*max(f,.001),np.full(len(cr),zt+.0225-.0085*(1-f**2.4))]))
     n=len(cr); P=np.vstack(P); F=[]
     for j in range(g):
         for i in range(n): b=(i+1)%n; F+=[(j*n+i,j*n+b,j*n+n+b),(j*n+i,j*n+n+b,j*n+n+i)]
     nn=np.zeros_like(P); f=np.array(F); fn=np.cross(P[f[:,1]]-P[f[:,0]],P[f[:,2]]-P[f[:,0]]); [np.add.at(nn,f[:,q],fn) for q in range(3)]; s=1 if nn[:,2].mean()>0 else -1; add(black,P,nn*s,P[:,:2],f if s>0 else f[:,::-1],(np.arange(len(P))<n)*1.); slab(black,cr,.0038,at(0,0,zt+.0188),.0012); 
     for x,yy in((-.030,.0015),(-.044,.0035)): rod('steel',.0022,.044,at(x,yy-.0035,-.006),12,.0004)
    if strings:
        a=[-.0170,-.0057,.0057,.0170]; nut=[-.0083,-.0028,.0028,.0083]; ztop=lambda x:zb+.0338-.0040*(x/.0170)**2+.0006; I=NT
        for j in range(4):
            e=(<email>([nut[j],.1452,.0095,1]))[:3]; g=(<email>([nut[j]*.75,.149+.0133*[0,2,3,1][j],-.0135,1]))[:3]; b=np.array([a[j],.1585,ztop(a[j])]); t=np.array([a[j]*.82,.1005,zt+.0290-.0040*abs(j-1.5)/1.5]); r=[.00042,.00038,.00034,.00014][j]; tube('string',[t,b,e,g],r,n=7,caps=False)
            if j==3: rod('steel',.0021,.0085,at(t[0]-.0002,t[1]-.008,t[2]-.001),12,.0004)
