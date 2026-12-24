# Movie Theater: the red seat (from the page) and a stage-size screen with curtains (built new after the page's: velour legs, valance, black masking)
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from i_common import *; from i_common import _py
def seat1(id='seat'):
    obs=raw(id)
    for o in obs:
        if o.name.startswith('end'): clip(o,0,.355)
    return move(obs,rz=180)
@thing('theater-seat',(-.75,-1.5,.55),size=1024,shelf=320,tris_max=4200,ao_dist=.25)
def a(): return [one(seat1())]
@thing('theater-seat-row',(-.8,-1.5,.6),size=2048,shelf=320,tris_max=6000,ao_dist=.25)
def a():
    out=[]
    for i,id in enumerate(('seat','seat_up','seat')): out+=move([one(seat1(id),'s%d'%i)],x=(i-1)*.70)
    return [one(out)]
SCR=dict(w=3.20,h=1.80,z=.72,y=-.02)
@thing('theater-screen',(-.55,-1.5,.22),size=2048,shelf=768,ao_dist=.4)
def a():
    M('velvet',.92,var=.10,vs=6); M('walnut',.38,var=.28,vs=9,stretch=(1,1,9)); M('plankw',.5,var=.25,vs=5,stretch=(1,9,9)); M('gilt',.30,1,var=.08,vs=30); M('warm',.4,emit=1.4); M('mask',.95)
    k=S('b'); W,H=4.5,3.15; D=.95; w,h,z0,y0=SCR['w'],SCR['h'],SCR['z'],SCR['y']
    k.m('walnut','#5b3320'); k.rbox((0,0,.16),(W,D,.32),.015,2)
    for i in range(6): x=(i-2.5)*W/6; k.m('walnut','#6d3f27'); k.rbox((x,-D/2-.006,.165),(W/6-.06,.03,.22),.012,1); k.m('gilt','#d0a040'); k.box(x,-D/2-.020,.075,W/6-.14,.006,.008); k.box(x,-D/2-.020,.247,W/6-.14,.006,.008)
    k.m('gilt','#d0a040'); k.rbox((0,-D/2-.012,.325),(W+.03,.05,.030),.010,1)
    for i in range(9): k.m('plankw',mix(hx('#7a5433'),hx('#5f3f27'),(i*37%10)/10)); k.box(0,-D/2+.02+(i+.5)*(D-.04)/9,.318,W-.04,(D-.04)/9-.004,.022)
    # back wall, black masking, the white screen
    k.m('mask','#101012'); k.box(0,.16,.33,W-.1,.05,H-.42); k.rbox((0,y0+.045,z0+h/2),(w+.24,.07,h+.24),.01,1)
    f=text([('3',.62,.485,None)],1280,720,'leader.png',bg='#e9dfc6',fg='#1d1a16',font='georgiab.ttf',extra="import random as R,math; R.seed(3); d.pieslice([w/2-900,h/2-900,w/2+900,h/2+900],-90,60,fill='#cfc3a5'); d.line([(0,h/2),(w,h/2)],fill='#3a342b',width=4); d.line([(w/2,0),(w/2,h)],fill='#3a342b',width=4); [d.ellipse([w/2-r,h/2-r,w/2+r,h/2+r],outline='#1d1a16',width=8) for r in (300,262)]; [d.line([(x,0),(x+R.uniform(-3,3),h)],fill='#b9ad90',width=1) for x in [R.uniform(0,w) for _ in range(9)]]; [d.ellipse([x-r,y-r,x+r,y+r],fill='#6b6353') for x,y,r in [(R.uniform(0,w),R.uniform(0,h),R.uniform(1,3)) for _ in range(40)]]; F=ImageFont.truetype('C:/Windows/Fonts/georgiab.ttf',34); d.text((44,h-70),'HEARTBEAT CINEMA',font=F,fill='#1d1a16'); d.text((w-190,h-70),'REEL 1',font=F,fill='#1d1a16')")
    M('scr',.8,img=f,emit=.62); k.m('scr'); k.face([(-w/2,y0,z0),(w/2,y0,z0),(w/2,y0,z0+h),(-w/2,y0,z0+h)],[(0,0),(1,0),(1,1),(0,1)])
    # curtains: gathered cloth, a little uneven at the hem
    def drape(x0,x1,zb,zt,y,n,amp,seed,cols=None):
        r=random.Random(seed); ph=[r.uniform(-.3,.3) for _ in range(n*8+1)]; P=[]
        for i in range(n*8+1):
            t=i/(n*8); col=[]
            for j in range(9):
                v=j/8; sq=1-.10*math.sin(v*math.pi)**2*(1 if x0<0 else 1); xa=lerp(x0,x1,t); xc=x0 if x0<0 else x1; xx=xc+(xa-xc)*sq; a=amp*(1.12-.42*v); col.append((xx,y-a*math.sin(t*n*T+ph[i]*.6)-(.012*math.sin(v*9+i)),lerp(zb+.012*math.sin(i*1.7),zt,v)))
            P.append(col)
        k.grid(P)
    k.m('velvet','#8c1624'); drape(-W/2+.10,-w/2+.10,.36,H-.30,-.17,7,.050,1); drape(w/2-.10,W/2-.10,.36,H-.30,-.17,7,.050,2)
    k.m('velvet','#6f101c'); drape(-W/2+.04,-w/2-.12,.36,H-.30,-.27,4,.045,3); drape(w/2+.12,W/2-.04,.36,H-.30,-.27,4,.045,4)
    # tie-backs, the valance in swags, fringe, top beam
    for s in (-1,1): k.m('gilt','#d0a040'); k.pipe([(s*(W/2-.03),-.30,1.42),(s*(W/2-.30),-.345,1.36),(s*(w/2+.10),-.30,1.42)],.018,8,sub=4); k.turn([(0,.0),(.035,-.01),(.028,-.05),(.040,-.06),(.034,-.18),(0,-.18)],(s*(W/2-.30),-.36,1.36),seg=12)
    sw=6
    for i in range(sw):
        xa=-W/2+.02+i*(W-.04)/sw; xb=xa+(W-.04)/sw; P=[]; 
        for a in range(17):
            t=a/16; sag=.30*math.sin(t*math.pi)**.8; P.append([(lerp(xa,xb,t),-.33-.030*math.sin(v*math.pi*3.2)*math.sin(t*math.pi)-.02*v,H-.12-(.16+sag)*v) for v in [j/9 for j in range(10)]])
        k.m('velvet','#9a1a2a'); k.grid(P); k.m('gilt','#d9a945'); k.pipe([(p[-1][0],p[-1][1]-.006,p[-1][2]) for p in P],.012,6)
        for a in range(1,16): p=P[a][-1]; k.cyl((p[0],p[1]-.005,p[2]-.055),(p[0],p[1]-.005,p[2]),.008,.005,5)
    k.m('walnut','#5b3320'); k.rbox((0,-.16,H-.07),(W+.06,.44,.14),.02,2); k.m('gilt','#d0a040'); k.rbox((0,-.385,H-.012),(W+.10,.04,.030),.008,1); k.rbox((0,-.385,H-.128),(W+.08,.03,.018),.006,1)
    # side posts to the floor, footlights
    for s in (-1,1): k.m('walnut','#5b3320'); k.rbox((s*(W/2-.02),-.14,(H-.14)/2+.16),(.10,.34,H-.46),.012,1)
    for i in range(9): x=(i-4)*.46; k.m('gilt','#d0a040'); k.stack.append(Matrix.Translation((x,-D/2+.075,.342))); k.grid([[(math.cos(a)*.060*math.sin(b),-.0-.045*math.sin(a)*math.sin(b)*.9+.0,.060*math.cos(b)) for b in [q/5*math.pi/2 for q in range(6)]] for a in [math.pi+q/10*math.pi for q in range(11)]]); k.m('warm','#ffd890'); k.ball((0,.022,.022),.020,10,6); k.stack.pop()
    o=k.build(sharp=50); scr_note('theater-screen',[o],[(-w/2,y0,z0),(w/2,y0,z0),(w/2,y0,z0+h),(-w/2,y0,z0+h)]); return [o]
if __name__=='__main__': main('theater')
