# The claw machine: glass box, a chrome claw that really hangs from its rails, and a heap of soft friends. Runs through r_court.py.
from r_court import *
LITE=bool(os.environ.get('CLAW_LITE'))   # the light copy for the shelf: same machine, same pieces, fewer and simpler prizes (r_claw_make.sh runs both)
CW,CD=.84,.86; Z0,Z1=.86,1.66; CLAW=V(-.10,.02,1.36)
def drop(k,c,s,rot,col,belly):
    """a plush Shift: a soft droplet with two eyes and two feet"""
    if LITE:
        k.stack.append(Matrix.Translation(c)@rot); k.m('plush',col); k.turn([(0,-.050),(.050,-.030),(.052,.012),(.024,.058),(0,.085)],(0,0,0),(0,0,1),8); k.m('plush',belly); k.turn([(.030,.040),(.018,.056),(0,.061)],(0,0,-.010),(0,-1,0),7); [k.turn([(.019,-.012),(.015,.008),(0,.014)],(x,-.034,-.044),(0,-.8,.6),5) for x in (-.024,.024)]; k.m('gloss','#101014'); [k.turn([(.0072,.0),(0,.004)],(x,-.0525,.012),(0,-1,.25),5) for x in (-.018,.018)]; k.stack.pop(); return
    k.stack.append(Matrix.Translation(c)@rot); k.m('plush',col); k.turn([(0,-.050),(.034,-.045),(.055,-.018),(.050,.020),(.030,.052),(.012,.074),(0,.085)],(0,0,0),(0,0,1),10,look=lambda i,j:('plush',hx(col)))
    k.m('plush',belly); k.ball((0,-.030,-.012),(.034,.030,.030),8,5); [k.ball((x,-.026,-.047),(.018,.024,.012),6,4) for x in (-.024,.024)]; k.m('gloss','#101014'); [k.ball((x,-.0535,.012),(.0068,.0045,.0095),6,3) for x in (-.018,.018)]; k.stack.pop()
def starb(k,c,s,rot,col,n=5):
    k.stack.append(Matrix.Translation(c)@rot); k.m('plush',col); m=n*2; R=lambda a:s*(.74+.26*math.cos(a*n)); G=[[V(math.cos(a)*R(a)*q,h*s,math.sin(a)*R(a)*q) for a in [i/m*T for i in range(m)]] for q,h in ((.05,-.36),(.62,-.30),(1.0,0),(.62,.30),(.05,.36))]; k.grid(G,cv=True,cap=(True,True)); k.m('gloss','#101014'); [k.ball((x*s,-.335*s,.12*s),(.07*s,.05*s,.10*s),6,3) for x in (-.2,.2)]; k.stack.pop()
def donut(k,c,s,rot,col): k.stack.append(Matrix.Translation(c)@rot); k.m('plush',col); k.turn([(s*.62+s*.36*math.cos(a),s*.36*math.sin(a)) for a in [i/7*T for i in range(7)]],(0,0,0),(0,1,0),12,close=True); k.stack.pop()
@item('claw-machine',[(-.9,-1.5,.45),(1.4,-1.1,.35),(-.02,-1.3,.6)],th((-.80,-1.5,.38),1.12,dark=.25),glass=None if LITE else ('glass',),parts=True,centre=False,size=2048,shelf=768,ao_dist=.2,alpha=not LITE)
def a():
    mats(); pic('marq','arcA_marq',.35,.85); LITE and M('plush',.95); rnd.seed(21); k=S('cabinet'); TE='#1f918d'; CR='#f3e6c8'; OR='#e2562c'; NV='#1b2f4a'; rg=lambda o,z,r=.05:rr(CW+2*o,CD+2*o,z,r+o,3 if LITE else 5)
    # base
    B=[(-.05,.0,'black','#101114'),(-.05,.07,'black','#101114'),(0,.075,'paint',TE),(0,.560,'paint',CR),(0,.585,'paint',OR),(0,.610,'paint',TE),(0,.795,'chrome','#ffffff'),(.012,.800,'chrome','#ffffff'),(.012,.835,'chrome','#ffffff'),(.0,.842,'chrome','#ffffff'),(-.035,.842,'black','#1a1c22'),(-.035,Z0-.10,'black','#1a1c22')]
    k.grid([rg(o,z) for o,z,_,_ in B],cv=True,cap=(True,True),look=lambda i,j:(B[i][2],B[i][3]))
    # posts and roof
    for sx in (-1,1):
        for sy in (-1,1): o=V(sx*(CW/2-.022),sy*(CD/2-.022),0); k.g+=1; k.grid([[p+o for p in rr(.044,.044,z,.016,3)] for z in (.835,Z1+.02)],cv=True,look=lambda i,j:('chrome',(1,1,1)))
    R=[(-.035,Z1+.03,'lit','#fff1cf'),(0,Z1,'chrome','#ffffff'),(.014,Z1+.004,'chrome','#ffffff'),(.014,Z1+.030,'paint',TE),(.006,Z1+.036,'paint',TE),(.006,Z1+.235,'chrome','#ffffff'),(.016,Z1+.240,'chrome','#ffffff'),(.016,Z1+.262,'paint',OR),(-.02,Z1+.290,'paint',OR),(-.045,Z1+.294,'paint',OR)]
    k.grid([rg(o,z) for o,z,_,_ in R],cv=True,cap=(True,True),look=lambda i,j:(R[i][2],R[i][3]))
    k.m('marq'); y=-CD/2-.0085; w=.74; k.g+=1; k.face([V(-w/2,y,Z1+.045),V(w/2,y,Z1+.045),V(w/2,y,Z1+.228),V(-w/2,y,Z1+.228)],[(0,0),(1,0),(1,1),(0,1)]); k.keep.add(k.g); k.m('neon','#ffd58a')
    [k.ball((x,y-.002,z),(.0075,.0055,.0075),*((4,2) if LITE else (6,3))) for z in (Z1+.040,Z1+.233) for x in [-.37+i/14*.74 for i in range(15)]]
    k.m('lit','#fff1cf'); [k.pipe([V(sx*(CW/2-.055),sy*(CD/2-.055),Z0),V(sx*(CW/2-.055),sy*(CD/2-.055),Z1)],.0055,6) for sx in (-1,1) for sy in (1,)]
    # back wall with rays, prize chute
    k.m('paint','#f2b04a'); yb=CD/2-.040; k.g+=1; k.face([V(-CW/2+.03,yb,Z0-.09),V(CW/2-.03,yb,Z0-.09),V(CW/2-.03,yb,Z1),V(-CW/2+.03,yb,Z1)]); k.keep.add(k.g)
    for i in range(12):
        a0=i/12*T; a1=a0+T/24; c=V(0,yb-.002,1.25); hit=lambda a:c+V(math.cos(a),0,math.sin(a))*min((CW/2-.032)/max(1e-6,abs(math.cos(a))),(.405 if math.sin(a)>0 else .47)/max(1e-6,abs(math.sin(a)))); k.m('paint','#f7dca0'); k.poly([c,hit(a0),hit(a1)],toward=(0,-9,1.25))
    ch=V(-.27,-.27,0); k.m('plastic','#dfeeea'); k.g+=1; q=lambda w,z:[p+ch for p in rr(w,w,z,.02,3)]; k.grid([q(.196,Z0-.09),q(.196,Z0+.115),q(.204,Z0+.12),q(.212,Z0+.115),q(.212,Z0-.09)],cv=True); k.m('black','#08080a'); k.face(q(.196,Z0-.03)); k.keep.add(k.g)
    # prize door, coin slot, controls shelf
    f=-CD/2; k.m('chrome'); k.rbox((-.215,f-.004,.30),(.31,.030,.27),.018,3); k.m('black','#0b0c0f'); k.rbox((-.215,f-.010,.30),(.272,.030,.232),.012,2); k.m('plastic','#c7dbe0'); k.rbox((-.215,f-.014,.325),(.250,.030,.165),.010,2); k.m('ink_' if 0 else 'paint',OR); k.rbox((-.215,f-.0225,.325),(.12,.016,.022),.006,2)
    k.m('chrome'); k.rbox((.235,f-.004,.34),(.17,.024,.25),.012,2); k.m('lit','#ff8a3a'); k.rbox((.235,f-.013,.385),(.075,.016,.075),.006,2); k.m('black','#0a0a0c'); k.rbox((.235,f-.0205,.39),(.006,.004,.044),.001,1); k.rbox((.235,f-.013,.262),(.085,.012,.06),.008,2)
    G=[(f+.01,.625),(f-.115,.655),(f-.130,.670),(f-.128,.690),(f-.112,.700),(f+.01,.745)]; xs=.33; k.m('paint',NV); k.g+=1; k.grid([[V(x,a,b) for a,b in fil(G,[0,.02,.01,.01,.01,0],3)] for x in (-xs,xs)],cv=True,cap=(True,True)); t=V(0,f-.052,.7225); n_=V(0,-.36,1).normalized(); k.m('black','#101114'); c=t+X*-.13; k.turn([(.034,0),(.033,.004),(.012,.006),(.0095,.012),(0,.012)],c,n_,20); k.m('chrome'); k.pipe([c+n_*.01,c+n_*.066],.0055,8); k.m('gloss','#e23a2a'); k.ball(c+n_*.080,.0195,16,10); k.m('chrome'); b=t+X*.12; k.turn([(.036,-.004),(.036,.006),(.030,.010),(.029,.006)],b,n_,22); k.m('lit','#ffb43c'); k.turn([(.029,.006),(.028,.018),(.022,.0225),(0,.0225)],b,n_,22)
    k.m('neon','#ff9a45'); y=f-.002; bt=[(-.40,0),(-.13,0),(-.10,.018),(-.07,0),(-.035,0),(-.018,-.016),(0,.050),(.020,-.032),(.038,0),(.075,0),(.105,.022),(.135,0),(.40,0)]; 
    for s in (-1,1): k.pipe([V(s*(CW/2+.002),a*s,.42+b) for a,b in bt],.0055,6)
    # rails that carry the claw
    k.m('chrome'); [k.pipe([V(x,-CD/2+.05,Z1-.035),V(x,CD/2-.05,Z1-.035)],.009,8) for x in (-.33,.33)]
    # the heap of prizes
    k.m('black','#2a3a52'); k.g+=1; k.face([V(-CW/2+.03,-CD/2+.03,Z0-.085),V(CW/2-.03,-CD/2+.03,Z0-.085),V(CW/2-.03,CD/2-.04,Z0-.085),V(-CW/2+.03,CD/2-.04,Z0-.085)]); k.keep.add(k.g)
    cs=[('#8fc7d8','#f3ead6'),('#f3a6b8','#fff1e6'),('#b9a2e0','#f6ecff'),('#f4c04a','#fff3d2'),('#7fcfa8','#effbe8'),('#ef7f4d','#ffe9d6')]; got=[]; q=0
    for lay,(z,num,rad) in enumerate(((Z0-.020,15 if LITE else 17,.36),(Z0+.060,13 if LITE else 14,.29),(Z0+.135,7,.20))):
        for _ in range(900):
            if num<=0: break
            x,y=U(-.33,.33),U(-.33,.31)
            if x<-.27+.18 and y<-.27+.18: continue
            if not lay and max(abs(x),abs(y))<.17: continue
            if lay and math.hypot(x-.07,y-.06)>rad: continue
            if any(abs(z-c)<.05 and math.hypot(x-a,y-b)<.107 for a,b,c in got): continue
            got.append((x,y,z)); num-=1; q+=1; rot=Matrix.Rotation(U(-.7,.7),4,'Z')@Matrix.Rotation(U(-.35,.35),4,'X')@Matrix.Rotation(U(-.6,.6),4,'Y'); c=cs[q%6]; p=V(x,y,z+U(-.01,.01)); r=(q*7)%10
            if r<6: drop(k,p,1,rot,*c)
            elif r<8: starb(k,p,.068,rot,c[0])
            else: donut(k,p,.064,rot,c[0])
    cb=k.build(sharp=45); g=S('gantry'); zt=Z1-.035; g.m('chrome'); [g.pipe([V(-.33,CLAW.y+d,zt),V(.33,CLAW.y+d,zt)],.007,8) for d in (-.03,.03)]; g.m('paint',OR); [g.rbox((x,CLAW.y,zt),(.045,.095,.034),.008,2) for x in (-.33,.33)]; go=g.build(at=(0,CLAW.y,zt),sharp=45)
    h=S('claw'); h.m('paint',OR); h.rbox((CLAW.x,CLAW.y,zt-.004),(.095,.105,.044),.010,2); h.m('chrome'); h.pipe([V(CLAW.x,CLAW.y,zt-.02),CLAW+Z*.05],.0035,4 if LITE else 6); h.turn([(0,.066),(.012,.064),(.030,.052),(.034,.045),(.034,.005),(.028,-.004),(.010,-.010),(0,-.010)],CLAW,seg=12 if LITE else 20,look=lambda i,j:(('paint',hx(TE)) if i==3 else ('chrome',(1,1,1)))); ho=h.build(at=(CLAW.x,CLAW.y,zt),sharp=40); obs=[cb,go,ho]
    for i in range(3):   # three fingers, each its own hinge
        a=math.radians(-90+i*120); d=V(math.cos(a),math.sin(a),0); p0=CLAW+d*.027+Z*.004; f_=S('finger_%d'%(i+1)); f_.m('chrome'); f_.pipe([p0,p0+d*.040-Z*.022,p0+d*.058-Z*.070,p0+d*.036-Z*.118,p0+d*.006-Z*.138],[.0062,.0060,.0056,.0050,.0030],5 if LITE else 6,sub=2 if LITE else 4,ratio=1.6); f_.turn([(0,-.010),(.0075,-.010),(.0075,.010),(0,.010)],p0,(-d.y,d.x,0),10); obs.append(f_.build(at=p0,sharp=50))
    M('glass',.03,img=None); m=bpy.data.materials['glass']; b_=next(n for n in m.node_tree.nodes if n.type=='BSDF_PRINCIPLED'); b_.inputs['Alpha'].default_value=.10; w_=S('glass'); w_.m('glass','#e6f4f2'); e=.012
    for P in ([V(-CW/2+.04,-CD/2+e,.84),V(CW/2-.04,-CD/2+e,.84),V(CW/2-.04,-CD/2+e,Z1),V(-CW/2+.04,-CD/2+e,Z1)],): w_.poly(P,toward=(0,-9,1.2))
    for s in (-1,1): x=s*(CW/2-e); w_.poly([V(x,-CD/2+.04,.84),V(x,CD/2-.04,.84),V(x,CD/2-.04,Z1),V(x,-CD/2+.04,Z1)],toward=(s*9,0,1.2))
    obs.append(w_.build(recalc=False)); print('PLUSH',len(got)); r3=lambda v:[round(c,3) for c in v]
    note('claw-machine',claw=r3((CLAW.x,CLAW.y,zt)),claw_tips_z=round(CLAW.z+.004-.138,3),claw_x_range=[-.26,.26],claw_y_range=[-.30,.28],rail_z=round(zt,3),chute=[-.27,-.27],chute_top_z=round(Z0+.12,3),prize_floor_z=round(Z0-.085,3),finger='each finger turns about its own origin, out/in along its own direction (-90, 30, 150 degrees)',stick=r3(c+n_*.08) if 0 else [-.13,round(f-.052-.027,3),.80],button=[.12,round(f-.06,3),.74]); return obs
