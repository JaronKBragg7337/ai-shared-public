# The lie of the land: one road, six places. Shared by every zone build; the page has the same few formulas in land.js.
import math, numpy as np
X0,X1=-90.,1060.
ZONES=[('harvest',X0,142),('sawmill',142,349),('drying',349,495),('workshop',495,694),('highway',694,853),('store',853,X1)]
BENDS=[(106,178,4,3.0),(324,374,-2,1.4),(472,518,2,1.2),(670,718,-2.4,1.5),(836,870,1.2,1.0)]      # x from, x to, sideways, up
def bump(x,a,b): return np.where((x>a)&(x<b),np.sin(np.pi*np.clip((x-a)/(b-a),0,1))**2,0.)
def cy(x): x=np.asarray(x,float); return sum(s*bump(x,a,b) for a,b,s,u in BENDS)
def cz(x): x=np.asarray(x,float); return sum(u*bump(x,a,b) for a,b,s,u in BENDS)
PADS=[(4,-2,100,46),(180,-4,322,80),(376,-4,470,72),(520,-4,668,68),(720,-28,834,18),(872,-4,1026,64)]      # flat ground
def sm(a,b,x): t=np.clip((x-a)/(b-a),0,1); return t*t*(3-2*t)
def hills(x,y): return 2.6*np.sin(x*.031+1.3)*np.cos(y*.043+.4)+1.7*np.sin(x*.067+y*.052)+.5*np.sin(x*.17+2)*np.sin(y*.19)+2.2
def ground(x,y):
    x=np.asarray(x,float); y=np.asarray(y,float); dr=np.abs(y-cy(x)); base=cz(x); w=sm(9,34,dr); near=1e9
    for a,b,c,d in PADS: dx=np.maximum(np.maximum(a-x,x-c),0); dy=np.maximum(np.maximum(b-y,y-d),0); near=np.minimum(near,np.hypot(dx,dy))
    w=np.minimum(w,sm(1,26,near)); far=sm(60,120,np.abs(y)); open_=sm(650,720,x)*.72      # farm country is flatter
    ditch=-.35*np.exp(-((dr-6.8)/1.3)**2)*sm(.5,6,near)
    return base*(1-sm(8,40,dr))+hills(x,y)*w*(1-open_)*(1+far*1.2)+ditch+.05*np.sin(x*1.3)*np.sin(y*1.7)*w
def vnoise(x,y,s,seed=0):
    r=np.random.default_rng(seed); G=r.random((257,257)); u=np.asarray(x)/s; v=np.asarray(y)/s; i=np.floor(u).astype(int); j=np.floor(v).astype(int); f=u-i; g=v-j; f=f*f*(3-2*f); g=g*g*(3-2*g); q=lambda a,b:G[a%256,b%256]
    return (q(i,j)*(1-f)+q(i+1,j)*f)*(1-g)+(q(i,j+1)*(1-f)+q(i+1,j+1)*f)*g
def fbm(x,y,s,seed=0): return sum(vnoise(x,y,s/2**o,seed+o)*.5**o for o in range(4))/1.875

def win(x,a,b,c,d): return sm(a,b,x)*(1-sm(c,d,x))
def rin(x): return 2.4*win(np.asarray(x,float),690,724,832,862)          # inner edge of each side of the road: opens into a divided highway
def rout(x): x=np.asarray(x,float); return 3.4+.6*sm(100,122,x)+6.8*win(x,690,724,832,862)
def lane(x): x=np.asarray(x,float); return 1.8+.2*sm(100,122,x)+6.35*win(x,690,724,832,862)
