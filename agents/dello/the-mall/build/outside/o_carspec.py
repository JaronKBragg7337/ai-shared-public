# Four everyday cars in numbers: metres, front = +x, ground = 0. The same numbers draw the picture (o_cartex.py) and the shape (o_models.py).
# No real make: ordinary proportions only.
import math
def lerpt(T,x):
    if x<=T[0][0]: return T[0][1]
    for (a,p),(b,q) in zip(T,T[1:]):
        if x<=b: t=(x-a)/(b-a); return p+(q-p)*t
    return T[-1][1]
class Car:
    def __init__(s,**k): s.__dict__.update(k); s.x0,s.x1=-s.L/2,s.L/2; s.w=s.W/2; s.ra=s.r+.065
    def deck(s,x): return lerpt(s.DECK,x)
    def belt(s,x): return lerpt(s.BELT,x)
    def plan(s,x):
        e=min(x-s.x0,(s.x1-x)); T=((0,.80),(.05,.875),(.14,.93),(.32,.975),(.65,1.)); return lerpt(T,e)
    def low(s,x):
        """the lower edge of the body: sill, bumpers, wheel openings"""
        z=lerpt(s.LOW,x)
        for xw in(s.xr,s.xf):
            d=abs(x-xw)
            if d<s.ra: z=max(z,s.r+math.sqrt(s.ra**2-d*d))
        return z
    def roof(s,x): return lerpt(s.ROOF,x)
CARS=dict(
 sedan=Car(L=4.80,W=1.84,xf=1.45,xr=-1.36,r=.335,tw=.215,DECK=((-2.40,.93),(-2.25,1.00),(-1.70,1.045),(1.02,.985),(1.7,.895),(2.15,.79),(2.40,.70)),BELT=((-2.40,.84),(-2.0,.90),(0,.89),(1.0,.865),(2.0,.735),(2.40,.62)),LOW=((-2.40,.34),(-1.9,.25),(1.9,.22),(2.40,.26)),
  cowl=1.02,rf=.22,rr=-.98,back=-1.74,ROOF=((-.98,1.385),(-.45,1.455),(.0,1.455),(.22,1.425)),re=.63,doors=(.86,-.08,-.98),wins=((.70,-.05),(-.13,-.86),(-.92,-1.36)),tail='low',clad=0),
 suv=Car(L=4.68,W=1.90,xf=1.42,xr=-1.32,r=.365,tw=.235,DECK=((-2.34,1.06),(-2.1,1.08),(1.06,1.12),(1.7,1.055),(2.12,.965),(2.34,.86)),BELT=((-2.34,1.00),(-1.5,1.03),(0,1.00),(1.0,.985),(2.0,.89),(2.34,.76)),LOW=((-2.34,.40),(-1.9,.31),(1.9,.30),(2.34,.33)),
  cowl=1.06,rf=.44,rr=-1.74,back=-2.12,ROOF=((-1.74,1.63),(-1.0,1.70),(-.1,1.715),(.44,1.665)),re=.70,doors=(.88,-.05,-.98),wins=((.78,-.02),(-.10,-.98),(-1.06,-1.78)),tail='high',clad=1),
 hatch=Car(L=4.24,W=1.78,xf=1.30,xr=-1.26,r=.325,tw=.205,DECK=((-2.12,.98),(-1.95,1.00),(.92,1.00),(1.55,.915),(1.95,.80),(2.12,.70)),BELT=((-2.12,.93),(-1.2,.94),(0,.905),(.9,.88),(1.8,.75),(2.12,.62)),LOW=((-2.12,.36),(-1.7,.25),(1.7,.22),(2.12,.26)),
  cowl=.94,rf=.26,rr=-1.50,back=-1.97,ROOF=((-1.50,1.41),(-.8,1.50),(-.1,1.515),(.26,1.475)),re=.66,doors=(.78,-.10,-.96),wins=((.64,-.07),(-.15,-.95),(-1.02,-1.42)),tail='high',clad=0),
 pickup=Car(L=5.72,W=2.00,xf=1.86,xr=-1.72,r=.395,tw=.26,DECK=((-2.86,1.28),(-.98,1.28),(-.94,1.22),(1.30,1.215),(2.0,1.17),(2.62,1.10),(2.86,1.00)),BELT=((-2.86,1.14),(-.9,1.14),(1.2,1.10),(2.4,1.03),(2.86,.86)),LOW=((-2.86,.50),(-2.4,.42),(2.4,.40),(2.86,.42)),
  cowl=1.30,rf=.68,rr=-.78,back=-.94,ROOF=((-.78,1.86),(-.3,1.915),(.3,1.92),(.68,1.87)),re=.74,doors=(1.10,.20,-.72),wins=((.98,.24),(.15,-.70)),tail='truck',clad=1))
# ---- where each view lies on a car's own 1024 x 512 picture. PX dots per metre.
PX=150; ORDER=('sedan','suv','hatch','pickup'); TILE=dict(sedan=(0,0),suv=(1024,0),hatch=(0,512),pickup=(1024,512))
def side_uv(c,x,z): return 6+(x-c.x0)*PX, 6+(1.96-z)*PX
def top_uv(c,x,y): return 6+(x-c.x0)*PX, 312+abs(y)*PX
def front_uv(c,y,z): return 872+min(abs(y),1.0)*PX, 6+(1.68-z)*PX
def rear_uv(c,y,z): return 872+min(abs(y),1.0)*PX, 260+(1.68-z)*PX
WHEEL=dict(sedan=(800,404,54),hatch=(800,404,54))      # two wheel pictures; the sedan's is also on the suv, the hatch's on the pickup
WHEEL_OF=dict(sedan='sedan',suv='sedan',hatch='hatch',pickup='hatch')
