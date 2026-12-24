# The rest of the claw machine's friends: every colour and shape in the heap is a prize. blender -b --python r_plush2.py -- look|make [ids]
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import r_plush as P0
from r_plush import *
ITEMS.clear()
CO={'blue':('#7fbdd2','#f6eedb','#4d8aa0'),'pink':('#f29bb0','#fff1e6','#c56a83'),'lilac':('#b096dc','#f6ecff','#7c62ad'),'yellow':('#f0b83c','#fff3d2','#b98618'),'mint':('#74c9a0','#effbe8','#3f9470'),'orange':('#ea7440','#ffe9d6','#b04d20')}
def face(k,f,ex,ez,sw,sz,r=.0072):
    """two bead eyes with a glint and a stitched smile, on the cloth: f(x,z)=y of the front there"""
    for x in (-ex,ex): y=f(x,ez); k.m('eye','#0c0c10'); k.ball((x,y+.0008,ez),(r,r*.62,r*1.28),16,10); k.m('eye','#ffffff'); k.ball((x-r*.30,y-r*.46,ez+r*.46),(r*.29,r*.17,r*.33),8,6)
    k.m('thread','#2a2024'); k.pipe([V(x,f(x,sz+abs(x)**1.6*5.5)-.0006,sz+abs(x)**1.6*5.5) for x in [(-sw+i*sw/6) for i in range(13)]],.0009,6)
def tag(k,p): k.m('ribbon','#fff8ea'); k.rbox((p[0]+.004,p[1],p[2]),(.018,.0010,.011),.0004,1); k.m('ribbon','#1f3d33'); k.rbox((p[0]+.0085,p[1]-.0006,p[2]),(.006,.0010,.0055),.0002,1)
def star(id,col,belly,dark):
    def fn():
        fuzz(); k=S('plush'); s=.068; n=5; m=100; R=lambda a:s*(.80+.20*math.cos((a-math.pi/2)*n)-.035*math.cos((a-math.pi/2)*n*2)); z0=min(math.sin(i/m*T)*R(i/m*T) for i in range(m)); C=-z0+.0005
        PF=[(q,h) for q,h in ((.02,-.440),(.16,-.438),(.32,-.424),(.48,-.394),(.62,-.350),(.74,-.292),(.84,-.224),(.92,-.150),(.975,-.075),(1.0,0),(.975,.075),(.92,.150),(.84,.224),(.74,.292),(.62,.350),(.48,.394),(.32,.424),(.16,.438),(.02,.440))]
        k.m('fur',col); k.grid([[V(math.cos(a)*R(a)*q,h*s,math.sin(a)*R(a)*q+C) for a in [i/m*T for i in range(m)]] for q,h in PF],cv=True,cap=(True,True))
        def f(x,z):
            z=z-C; a=math.atan2(z,x); q=min(1,math.hypot(x,z)/R(a)); return next((lerp(u[1],v[1],(q-u[0])/(v[0]-u[0])) for u,v in zip(PF[:9],PF[1:10]) if q<=v[0]),0)*s if q>PF[0][0] else -.44*s
        k.m('felt',belly); BZ=C-.020; k.grid([[V(math.cos(a)*.026*q,f(math.cos(a)*.026*q,BZ+math.sin(a)*.015*q)-(.0022 if q<1 else .0002),BZ+math.sin(a)*.015*q) for a in [i/28*T for i in range(28)]] for q in (0,.45,.8,1.0)],cv=True)
        k.m('thread',dark); k.pipe([V(math.cos(a)*R(a)*1.004,0,math.sin(a)*R(a)*1.004+C) for a in [i/m*T for i in range(m)]],.0011,6,closed=True)
        for i in range(18): a=i/18*T; k.pipe([V(math.cos(a+d)*.0278,f(math.cos(a+d)*.0278,BZ+math.sin(a+d)*.0168)-.0008,BZ+math.sin(a+d)*.0168) for d in (-.05,.05)],.00075,5)
        face(k,f,.0150,C+.0165,.0085,C+.0045); tag(k,(R(.32)*math.cos(.32),.003,R(.32)*math.sin(.32)+C)); return [k.build(sharp=60)]
    return item(id,[(-.7,-1.5,.35),(1.2,-1.0,.5),(0,-1.5,.15)],th((-.55,-1.5,.35),1.15),size=1024,shelf=512,ao_dist=.05,normal=True)(fn)
def ring(id,col,belly,dark):
    def fn():
        fuzz(); k=S('plush'); s=.064; A,B=s*.62,s*.36; C=A+B-.0010; W=lambda a:1+.028*math.cos(a*2+.6)+.016*math.cos(a*3)
        k.m('fur',col); k.grid([[V(math.cos(a)*(A+B*W(a)*math.cos(b)),B*W(a)*1.02*math.sin(b),max(.0004,math.sin(a)*(A+B*W(a)*math.cos(b))+C)) for a in [i/72*T for i in range(72)]] for b in [j/22*T for j in range(23)]],cv=True)
        f=lambda x,z: -B*W(math.atan2(z-C,x))*1.02*math.sqrt(max(0,1-((math.hypot(x,z-C)-A)/(B*W(math.atan2(z-C,x))))**2))
        # felt icing on the front with stitches along its edge, like something from the bakery
        E=lambda a,e:(.55+.10*math.cos(a*7)+.05*math.cos(a*4+1))*e
        rowf=lambda e:[V(math.cos(a)*(A+B*e(a)),f(math.cos(a)*(A+B*e(a)),C+math.sin(a)*(A+B*e(a)))-.0018,C+math.sin(a)*(A+B*e(a))) for a in [i/96*T for i in range(96)]]
        edge=lambda e:[p+V(0,.0018,0) for p in rowf(e)]
        k.m('felt',belly); k.grid([edge(lambda a:-E(a+.7,1.04)),rowf(lambda a:-E(a+.7,1)),rowf(lambda a:-E(a+.7,.5)),rowf(lambda a:0),rowf(lambda a:E(a,.5)),rowf(lambda a:E(a,1)),edge(lambda a:E(a,1.04))],cv=True)
        k.m('thread',dark)
        for i in range(44): a=i/44*T; k.pipe([V(math.cos(a+d)*(A+B*(E(a,1)-.07)),f(math.cos(a+d)*(A+B*(E(a,1)-.07)),C+math.sin(a+d)*(A+B*(E(a,1)-.07)))-.0022,C+math.sin(a+d)*(A+B*(E(a,1)-.07))) for d in (-.028,.028)],.0007,5)
        k.pipe([V(math.cos(a)*(A+B*W(a))*1.002,0,max(.0012,math.sin(a)*(A+B*W(a))*1.002+C)) for a in [i/72*T for i in range(72)]],.0011,6,closed=True)
        g=lambda x,z:f(x,z)-.0018; face(k,g,.0170,C+A+.0015,.0070,C+A-.0085,.0062); tag(k,((A+B)*math.cos(.25),.003,(A+B)*math.sin(.25)+C)); return [k.build(sharp=60)]
    return item(id,[(-.7,-1.5,.35),(1.2,-1.0,.5),(0,-1.5,.15)],th((-.55,-1.5,.35),1.15),size=1024,shelf=512,ao_dist=.05,normal=True)(fn)
for n in ('lilac','yellow','orange'): little('plush-shift-'+n,*CO[n])
for n in CO: star('plush-star-'+n,*CO[n]); ring('plush-donut-'+n,*CO[n])
if __name__=='__main__': run()
