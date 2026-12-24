# The warehouse and the back lot, as numbers. Everything is in the passage's own terms: x = right as you walk away from the mall, y = metres from the middle of the mall.
# Used by mall_ware.py (the building), the light grid, and written into mall.json as `ware`, so the page draws floor lines and walks by the same list.
import math
A=162; C,S=math.cos(math.radians(A-90)),math.sin(math.radians(A-90))
def world(x,y): return x*C-y*S,x*S+y*C
def local(X,Y): return X*C+Y*S,-X*S+Y*C
F0=24.85; DOOR=1.55; HW=3.22                       # the wall in the mall, half the doorway, half the passage
Y0,Y1=39.6,83.6; XL,XR=-21.,18.5; AISLE=2.5        # the warehouse inside
PITCH=14.6; H_EAVE,H_RIDGE,H_CLEAR=9.5,10.6,8.5
BACK=2.9; BACKH=5.4                                # half the back door, its height
# id, name, which side of the aisle, which of three, colour of its floor paint and sign
DIST=[('castle','The Kingdom',1,0,(.40,.055,.050)),('ships','Ships and Space',1,1,(.045,.15,.42)),('motors','Motors and Machines',1,2,(.68,.42,.03)),
      ('inside','Kitchens and Rooms',-1,0,(.05,.27,.19)),('streets','Streets and Houses',-1,1,(.62,.22,.04)),('fair','The Fair',-1,2,(.46,.07,.30))]
def depth(s): return (XR if s>0 else -XL)-AISLE
def mid(i): return Y0+.1+PITCH*(i+.5)
def dist(s,i,u,v):
    """u along the aisle (right as you face in), v into the district -> passage terms"""
    return (AISLE+v,mid(i)-u) if s>0 else (-AISLE-v,mid(i)+u)
MOD=2.7                                            # one length of rack
LAMPX=[-16,-8,0,8,16]; LAMPY=[Y0+3.7+7.32*k for k in range(6)]; LAMPZ=7.7
# ---- the back lot. YD is its edge, counter-clockwise from the corner by the warehouse
_edge=lambda y:(43.0-C*y)/S                         # keeps clear of the Main Street sidewalk
YD=[(_edge(84.0),84.0),(_edge(128.5),128.5),(-38.5,128.5),(-38.5,84.0)]
LOOP=(-20.2,91.8,.2,112.2,3.0,4.6)                 # outer box of the path, its width, how round
BAYS=[(-10,102,12,12),(-29.7,102,16,16),(-14,120.7,28,14),(5.7,102.4,8,8),(6.0,90,5,5),(12.6,89.6,5,5),(4.6,110.6,5,5),(-24.2,88.4,5,5),(-33,88.4,5,5),(-33.4,114.6,5,5),(-33.4,122.8,5,5)]
POSTS=[(3.0,86.0),(-3.4,86.0),(.95,94.6),(.95,107.6),(.9,113.1),(-10,112.95),(-20.95,112.9),(-20.95,102),(-20.9,91.2),(-10,91.1),(-28.6,91.4),(-29.4,112.7),(9.3,93.0),(2.9,119.0)]
STR=[(1,0),(0,2),(1,9),(2,3),(3,4),(4,5),(5,6),(6,7),(7,8),(8,9),(9,2),(2,12),(8,10),(6,11),(4,13)]
