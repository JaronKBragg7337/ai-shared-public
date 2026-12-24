# The prizes from the claw machine: a soft little Shift you can carry away. Same shape as the ones in the heap, sewn properly.
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from r_court import *
ITEMS.clear()
def fuzz(): M('fur',.95,var=.10,vs=420,bump=.55,bs=900,bd=.0016); M('felt',.92,var=.06,vs=700,bump=.3,bs=1400,bd=.0006); M('thread',.7,var=.05,vs=900); M('eye',.16); M('ribbon',.55,var=.04,vs=300)
def little(id,col,belly,dark):
    def fn():
        fuzz(); k=S('plush'); ez=.052
        pr=[(0,.004),(.020,.0035),(.036,.007),(.047,.018),(.0535,.034),(.0545,.052),(.051,.070),(.044,.087),(.034,.103),(.0235,.117),(.0145,.128),(.008,.136),(.0035,.1405),(0,.1415)]
        k.m('fur',col); k.turn(pr,(0,0,0),(0,0,1),30,sub=2)
        # belly patch: a felt oval that follows the body
        r=lambda z:next((lerp(a[0],b[0],(z-a[1])/(b[1]-a[1])) for a,b in zip(pr[1:],pr[2:]) if a[1]<=z<=b[1]),.05)
        P=[]
        for q in (0,.45,.8,1.0):
            row=[]
            for i in range(24):
                a=i/24*T; x=math.cos(a)*.030*q; z=.0365+math.sin(a)*.026*q; R=r(z)+(.0024 if q<1 else .0002); row.append(V(x,-math.sqrt(max(1e-6,R*R-x*x)),z))
            P.append(row)
        k.m('felt',belly); k.grid(P,cv=True)
        # stitches round the patch and a seam up each side
        k.m('thread',dark)
        for i in range(22):
            a=i/22*T; pts=[]
            for d in (-.045,.045): x=math.cos(a+d)*.0318; z=.040+math.sin(a+d)*.0278; R=r(z)+.0012; pts.append(V(x,-math.sqrt(max(1e-6,R*R-x*x)),z))
            k.pipe(pts,.00075,5)
        for s in (-1,1): k.pipe([V(s*(r(z)+.0002),0,z) for z in [.012+i*.0095 for i in range(13)]],.0011,6)
        # eyes and a stitched smile
        for x in (-.0185,.0185):
            z=.079; y=-math.sqrt(r(z)**2-x*x); k.m('eye','#0c0c10'); k.ball((x,y-.0002,z),(.0072,.0040,.0092),16,10); k.m('eye','#ffffff'); k.ball((x-.0022,y-.0039,z+.0034),(.0021,.0012,.0024),8,6)
        k.m('thread','#2a2024'); k.pipe([V(x,-math.sqrt(r(.0680)**2-x*x)-.0006,.0690+abs(x)**1.6*5.5) for x in [(-.0085+i*.0017) for i in range(11)]],.0009,6)
        # feet, and the tag in the seam
        k.m('fur',col); [k.ball((x,-.034,.0085),(.0165,.0215,.0105),18,10) for x in (-.0225,.0225)]
        k.m('ribbon','#fff8ea'); k.rbox((.0565,.004,.030),(.016,.0010,.011),.0004,1); k.m('ribbon','#1f3d33'); k.rbox((.0590,.0034,.030),(.006,.0010,.0055),.0002,1)
        return [k.build(sharp=60)]
    return item(id,[(-.7,-1.5,.35),(1.2,-1.0,.5),(0,-1.5,.15)],th((-.55,-1.5,.35),1.15),size=1024,shelf=512,ao_dist=.05,normal=True)(fn)
little('plush-shift-blue','#7fbdd2','#f6eedb','#4d8aa0'); little('plush-shift-pink','#f29bb0','#fff1e6','#c56a83'); little('plush-shift-mint','#74c9a0','#effbe8','#3f9470')
if __name__=="__main__": run()
