# Three bikes, made to ride. Front toward -Y, wheels touch z=0, the middle of the wheelbase is 0,0. The chain is on the right (-X), like real ones.
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from r_lib import *
X=Vector((1,0,0))
def wheel(name,c,R,tr,rimd,spokes=28,flange=.030,hubr=.020,tyre='#1b1b1d',wall='#1b1b1d',rim='#c4c7ca',rimmat='alu',hub='#c4c7ca',cogs=(),mag=None,seg=38):
    k=S(name); c=Vector(c); r0=R-2*tr+.004; q=7; pr=[]
    for i in range(q+1): a=math.radians(-128+256*i/q); pr.append((R-tr+tr*math.cos(a),tr*.96*math.sin(a)))
    k.turn(pr,c,X,seg,look=lambda i,j:('rubber',hx(wall if i in(0,q-1) or (wall!=tyre and i in(1,q-2)) else tyre)))
    w=tr*.80; r1=pr[0][0]+.001; k.m(rimmat,rim); k.turn([(r1,-w),(r1+.002,-w*1.02),(r1-.012,-w*1.02),(r0-rimd,-w*.35),(r0-rimd,w*.35),(r1-.012,w*1.02),(r1+.002,w*1.02),(r1,w)],c,X,seg)
    k.m('alu',hub); f=flange; k.turn([(0,-f-.018),(.0075,-f-.018),(.0075,-f-.006),(hubr*.72,-f-.006),(hubr*1.25,-f-.002),(hubr*1.25,-f+.002),(hubr*.62,-f+.007),(hubr*.55,0),(hubr*.62,f-.007),(hubr*1.25,f-.002),(hubr*1.25,f+.002),(hubr*.72,f+.006),(.0075,f+.006),(.0075,f+.018),(0,f+.018)],c,X,10)
    P=lambda a,r,x:c+Vector((x,math.cos(a)*r,math.sin(a)*r))
    if mag:
        for i in range(5):
            a=i/5*T+.31; b=[]
            for t in (0,.25,.6,.88,1): r=lerp(hubr*.8,r0-rimd+.004,t); h=interp([0,.25,.6,.88,1],[.030,.021,.016,.022,.036],t); d=interp([0,.5,1],[f*.95,.016,w*.8],t); b.append((r,h,d))
            G=[]
            for r,h,d in b:
                o=P(a,r,0); tn=Vector((0,-math.sin(a),math.cos(a))); G.append([o+tn*(h*u)+X*(d*v) for u,v in ((-1,-.45),(-.55,-1),(.55,-1),(1,-.45),(1,.45),(.55,1),(-.55,1),(-1,.45))])
            k.m(rimmat,rim); k.grid(G,cv=True)
    else:
        k.m('steel','#d3d6d9')
        for i in range(spokes): s=1 if i%2 else -1; a=i/spokes*T; o=(1 if (i//2)%2 else -1)*.95; k.pipe([P(a+o,hubr*1.12,s*f),P(a,r0-rimd+.002,s*.004)],.00115,3,caps=False)
    if cogs:
        for i,(r,x) in enumerate(cogs): k.m('steel','#9b9fa3' if i%2 else '#b9bcc0'); k.turn([(.012,x-.0014),(r,x-.0014),(r,x+.0014),(.012,x+.0014)],c,X,22)
    k.m('dark','#202022'); v=P(-.9,r0-rimd+.002,0); k.pipe([v,P(-.9,r0-rimd-.030,0)],.0028,5); return k.build(c)
def chain(k,bb,ax,r1,r2,x):
    a,b=Vector((x,bb.y,bb.z)),Vector((x,ax.y,ax.z)); d=b-a; L=d.length; th=math.atan2(d.z,d.y); al=math.acos((r1-r2)/L); P=[]; ps=lambda c,r,an:c+Vector((0,math.cos(an)*r,math.sin(an)*r)); n=16
    P+=[ps(a,r1,th+al+(T-2*al)*i/n) for i in range(n+1)]; e=ps(b,r2,th-al); s=P[-1]; P+=[s.lerp(e,i/14) for i in range(1,14)]; P+=[ps(b,r2,th-al+2*al*i/8) for i in range(9)]; s=P[-1]; e=P[0]; P+=[s.lerp(e,i/14) for i in range(1,14)]
    k.pipe(P,.0042,4,closed=True,ratio=.8,up=None,look=lambda i,j:('steel',hx('#6d7074' if i%2 else '#3d3f42')))
def crank(bb,ln,ring,xr=-.045,arm='#c4c7ca',ringc='#c4c7ca',ped='#222224',pw=.095,teeth=40,q=.066,inner=None,wide=.085):
    k=S('crank'); bb=Vector(bb); A=lambda r,a,x:bb+Vector((x,math.cos(a)*r,math.sin(a)*r)); n=teeth*2
    if ring:
        for rr,xx in ((ring,xr),)+(((inner,xr+.008),) if inner else ()):
            k.m('steel',ringc); k.grid([[A(rr*.80,i/n*T,x) if j in(0,3) else A(rr+(.0028 if (i//1)%2 else -.0022),i/n*T,x) for j,x in enumerate((xr-xr+xx-.0016,xx-.0016,xx+.0016,xx+.0016))] for i in range(n)],cu=True,cv=True)
        for i in range(5): a=i/5*T+.3; k.m('alu',arm); k.pipe([A(.010,a,xr-.004),A(ring*.88,a,xr-.001)],[.011,.0065],6,ratio=.45,up=X)
    k.m('alu',arm)
    for s,a in ((-1,math.pi),(1,0)):   # right foot forward
        k.m('alu',arm); k.pipe([A(-.006,a,s*(q-.010)),A(.02,a,s*(q-.006)),A(ln*.55,a,s*q),A(ln-.004,a,s*(q+.002)),A(ln+.010,a,s*(q+.002))],[.0135,.0145,.0105,.0115,.0085],8,ratio=.62,up=X); k.turn([(.012,-.004),(.012,.010),(.009,.012),(0,.012)],A(0,0,s*(q-.004)),X*s,12)
        c=A(ln,a,s*(q+.014+pw/2)); k.m('steel','#c4c7ca'); k.cyl(A(ln,a,s*(q)),c,.0055,seg=8); k.m('satin',ped); k.rbox(c,(pw,.022,.016),.005,1)
        for t in (-1,1): k.rbox(c+Vector((0,t*wide*.42,0)),(pw,.013,.018),.004,1); k.rbox(c+Vector((t*pw*.44,0,0)),(.012,wide*.9,.016),.004,1)
        k.m('satin','#e8882a'); [k.rbox(c+Vector((0,t*(wide*.42+.0065),0)),(pw*.5,.002,.009),.0005,1) for t in (-1,1)]
    k.m('alu',arm); k.cyl(A(0,0,-q+.012),A(0,0,q-.012),.012,seg=10); return k.build(bb)
def saddle(k,c,L,W,col,mat='skin_leather',rail='#c4c7ca',tilt=0,puff=.030,rivets=None):
    """c = the middle of its top"""
    c=Vector(c); n=13; G=[]
    for i in range(n+1):
        t=i/n; y=lerp(-L*.55,L*.45,t); w=W/2*interp([0,.04,.15,.45,.65,.82,.95,1],[.06,.16,.21,.30,.62,.96,.94,.55],t); z=interp([0,.08,.3,.6,.85,1],[-.018,-.004,-.002,-.004,.004,-.012],t); d=interp([0,.1,.5,.8,1],[.018,.030,.034,.040,.022],t); R=[]
        for u,v in ((-1,-1),(-1.02,-.62),(-.93,-.22),(-.62,-.04),(-.22,.0),(.22,0),(.62,-.04),(.93,-.22),(1.02,-.62),(1,-1),(.86,-.92),(.55,-.52),(-.55,-.52),(-.86,-.92)): R.append(c+Vector((u*w,y,z+v*d)))
        G.append(R)
    k.m(mat,col); k.grid(G,cv=True,cap=(True,True))
    if rivets: k.m('steel',rivets); [k.ball(c+Vector((s*W*.30*q,L*.40-abs(q)*.012,.0015-.001)),(.0045,.0045,.0022),8,4) for q in (.35,1) for s in (-1,1)]+[k.ball(c+Vector((0,-L*.48,-.003)),(.0045,.0045,.0022),8,4)]
    k.m('steel',rail); [k.pipe([c+Vector((s*.010,-L*.46,-.026)),c+Vector((s*.020,-L*.24,-.044)),c+Vector((s*.022,L*.12,-.046)),c+Vector((s*.040,L*.36,-.024))],.0036,6,sub=3) for s in (-1,1)]
def fender(k,c,R,w,a0,a1,mat,col,seg=22,tip=None):
    G=[]
    for i in range(seg+1):
        a=math.radians(lerp(a0,a1,i/seg)); f=1 if 1<=i<=seg-1 else .75; ring=[]
        for u,d in ((-1,-.014),(-.90,-.002),(-.40,.0055),(.40,.0055),(.90,-.002),(1,-.014),(.40,.0025),(-.40,.0025)): ring.append(Vector(c)+Vector((u*w/2*f,math.cos(a)*(R+d),math.sin(a)*(R+d))))
        G.append(ring)
    k.m(mat,col); k.grid(G,cv=True,cap=(True,True))
def bike(id,R,tr,base,bbh,cs,sta,stl,hta,rake,fl,htl,paint_,ttop=None,tube=(.0145,.0165,.0140),wh={},whr={},cr={},ringr=.085,cog=.034,x0=-.045,seat=(.27,.15,'#6b3f22'),shm=.70,steer=None,extra=None,fork=None,stay=.0075,frame_mat='paint',ax=.062,panel=None):
    F=Vector((0,-base/2,R)); B=Vector((0,base/2,R)); bb=Vector((0,base/2-math.sqrt(cs**2-(R-bbh)**2),bbh)); rad=math.radians; ds=Vector((0,math.cos(rad(sta)),math.sin(rad(sta)))); da=Vector((0,math.cos(rad(hta)),math.sin(rad(hta)))); pe=Vector((0,math.sin(rad(hta)),-math.cos(rad(hta)))); A0=F+pe*rake; HB=A0+da*fl; HT=HB+da*htl; ST=bb+ds*stl; O=(HB+HT)/2
    P=dict(F=F,B=B,bb=bb,ds=ds,da=da,HB=HB,HT=HT,ST=ST,O=O,pe=pe); k=S('frame'); pm=frame_mat; col=paint_
    k.m(pm,col); k.pipe([HB-da*.004,HB,HB+da*.01,HT-da*.01,HT,HT+da*.004],[tube[1]*1.10,tube[1]*1.22,tube[1]*1.08,tube[1]*1.08,tube[1]*1.22,tube[1]*1.10],14)
    k.pipe([bb,ST+ds*.012],tube[0],12); t0,t1=(HT-da*.026,ST-ds*.018) if ttop is None else ttop(P); k.pipe([t0,(t0+t1)/2 if ttop is None else t0.lerp(t1,.5)+Vector((0,0,-.012)),t1],tube[2],12,sub=4 if ttop else 0); (k.pipe([HB+da*.028,(HB+da*.028).lerp(bb,.5)+Vector((0,.010,-.028)),bb],tube[1],12,sub=5) if ttop else k.pipe([(HB+da*.028).lerp(bb,q) for q in (0,.10,.12,.14,.16,.44,.46,.48,.50,1)],tube[1],12,look=(lambda i,j:(pm,hx(panel if i in(1,3,4,5,7) else col) if isinstance(col,str) else col)) if panel else None))
    k.turn([(.012,-.036),(.021,-.036),(.021,.036),(.012,.036)],bb,X,16)
    for s in (-1,1):
        k.m(pm,col); k.pipe([bb+Vector((s*.014,.012,0)),bb.lerp(B,.32)+Vector((s*(tr+.010),0,0)),B+Vector((s*(ax-.004),-.02,.002)),B+Vector((s*(ax-.004),.0,0))],[stay*1.2,stay*1.15,stay,stay*.9],8,sub=3); k.pipe([ST-ds*.02+Vector((s*.010,.008,0)),ST.lerp(B,.30)+Vector((s*(tr+.010),0,0)),B+Vector((s*(ax-.004),-.004,.018)),B+Vector((s*(ax-.004),.0,0))],[stay*.9,stay*.95,stay*.85,stay*.8],8,sub=3)
        k.m('steel','#c4c7ca'); k.turn([(.012,-.003),(.012,.003),(.0075,.004),(.0075,.010),(0,.011)],B+Vector((s*(ax+.002),0,0)),X*s,8)
    k.pipe([bb.lerp(B,.30)+Vector((-(tr+.012),0,0)),bb.lerp(B,.30)+Vector((tr+.012,0,0))],stay*.8,8)
    top=bb+ds*shm; k.m('alu','#c4c7ca' if seat[2]!='#19191b' else '#2a2a2c'); k.pipe([ST-ds*.02,top-Vector((0,0,.050))],.0128,12); k.m('alu','#c4c7ca'); k.turn([(tube[0]*1.02,0),(tube[0]*1.3,.002),(tube[0]*1.3,.014),(tube[0]*1.02,.016)],ST-ds*.004,ds,12); k.rbox(top-Vector((0,0,.047)),(.034,.036,.018),.006,2)
    saddle(k,top,seat[0],seat[1],seat[2],rivets='#c9a24a' if len(seat)>3 else None)
    k.m('dark','#202022'); chain(k,bb,B,ringr,cog,x0)
    if extra: extra(k,P)
    fr=k.build(); k=S('steer'); fp=dict(col=col,r=.0125,tip=.0075,x=tr+.014,curve=.012); fp.update(fork or {}); k.m(fp.get('mat',pm),fp['col']); k.pipe([HB-da*.004,HB-da*.018],[tube[1]*1.12,.017],12); k.rbox(HB-da*.026,(fp['x']*2+.022,.030,.026),.010,2,Matrix.Rotation(rad(hta-90),4,'X') if 0 else None)
    for s in (-1,1): k.pipe([HB-da*.026+Vector((s*fp['x'],0,0)),HB.lerp(A0,.45)+Vector((s*(fp['x']+.004),0,0)),A0.lerp(HB,.18)+Vector((s*.049,-fp['curve']*.2,0)),F+Vector((s*.051,0,.002))],[fp['r'],fp['r']*.96,fp['r']*.78,fp['tip']],8,sub=4,ratio=1.0)
    k.m('steel','#c4c7ca'); [k.turn([(.012,-.003),(.012,.003),(.0075,.004),(.0075,.010),(0,.011)],F+Vector((s*.054,0,0)),X*s,8) for s in (-1,1)]
    k.m('alu','#c4c7ca' if id!='road-bike' else '#2a2a2c'); k.pipe([HT+da*.004,HT+da*.030],tube[1]*1.05,12)
    grip=steer(k,P); st=k.build(O); W=dict(wh); W2=dict(wh); W2.update(whr); obs=[fr,st,wheel('wheel_f',F,R,tr,**W),wheel('wheel_r',B,R,tr,**W2),crank(bb,**cr)]
    note(id,ride=dict(type='bike',seat=[round(v,3) for v in top],bars=[round(v,3) for v in grip],wheel_r=R,base=base,steer_tilt=round(90-hta,1),pedal=cr['ln']),steer_origin=[round(v,3) for v in O],bb=[round(v,3) for v in bb],axle_f=[round(v,3) for v in F],axle_r=[round(v,3) for v in B]); return obs
V=[(-1.5,-.45,.35),(1.1,-1.2,.5),(-.9,1.3,.55)]; KW=dict(parts=True,centre=False,size=1024,shelf=512,ao_dist=.25,views=V)
@item('city-bike',thumb=th((-1.5,-.62,.34)),**KW)
def a():
    M('wicker',.8,img=ART+'wicker.png'); GR='#7fa08c'; CR='#f0e6cf'; TAN='#9a5a2c'
    def ttop(P): return P['HB']+P['da']*(.125),P['bb']+P['ds']*.235
    def steer(k,P):
        da,HT=P['da'],P['HT']; c=HT+da*.085; k.m('alu','#c4c7ca'); k.pipe([HT+da*.02,HT+da*.075],.0120,12); f=c+Vector((0,-.055,.012)); k.pipe([HT+da*.070,c,f],[.0125,.0135,.0150],10,sub=3)
        bar=[f+Vector(p) for p in ((0,0,0),(.055,-.004,.002),(.12,-.022,.030),(.20,-.010,.062),(.262,.045,.066),(.285,.115,.058),(.292,.215,.050))]; L=[Vector((-p.x,p.y,p.z)) for p in bar[::-1]]+bar[1:]; k.pipe(L,.0111,8,sub=3)
        for s in (-1,1):
            g0,g1=[Vector((s*(p.x),p.y,p.z)) for p in (bar[-2]+Vector((0,-.004,0)),bar[-1])]; g1=g1+(g1-g0).normalized()*.006; k.m('skin_leather',TAN); k.pipe([g0,g0.lerp(g1,.04),g0.lerp(g1,.5),g0.lerp(g1,.96),g1],[.013,.0165,.0175,.0165,.012],10); k.m('steel','#c9a24a'); k.ball(g1,(.009,.006,.009),8,5)
            b=Vector((s*bar[4].x,bar[4].y+.01,bar[4].z)); k.m('alu','#c4c7ca'); k.rbox(b,(.022,.026,.022),.006,2); k.pipe([b+Vector((s*.006,-.01,-.014)),b+Vector((s*.030,.030,-.032)),b+Vector((s*.026,.11,-.040))],[.006,.0065,.005],6,sub=3,ratio=.6)
        grip=Vector((-(bar[-2].x+bar[-1].x)/2,(bar[-2].y+bar[-1].y)/2,(bar[-2].z+bar[-1].z)/2))
        b=Vector((.155,-.022,.055))+f; k.m('steel','#c9a24a'); k.turn([(.026,0),(.026,.004),(.022,.014),(.012,.021),(0,.023)],b,(0,.2,1),16); k.m('dark','#222224'); k.rbox(b-Vector((0,0,.010)),(.018,.024,.018),.005,1)
        # basket
        bc=Vector((0,P['O'].y-.215,f.z-.235)); hh=.225; W0,D0,W1,D1=.250,.185,.345,.250
        def ring(w,d,z,off=0,n=24): r=[]; [r.append(bc+Vector((math.copysign(abs(math.cos(a))**.42,math.cos(a))*(w/2-off),math.copysign(abs(math.sin(a))**.42,math.sin(a))*(d/2-off),z))) for a in [i/n*T for i in range(n)]]; return r
        S_=[ring(lerp(W0,W1,t),lerp(D0,D1,t),t*hh) for t in (0,.25,.5,.75,1)]; I_=[ring(lerp(W0,W1,t),lerp(D0,D1,t),t*hh+.006*(t<.1),.007) for t in (1,.5,0)]
        k.m('wicker',(1.35,1.3,1.25)); G=S_+I_; k.grid(G,cv=True,cap=(True,True),uv=lambda i,j:(j/24*4.0,(i if i<5 else (9-i)*1.6)*.42))
        k.m('wicker',(1.5,1.4,1.3)); 
        for z,w,d,r in ((hh,W1,D1,.0095),(0.004,W0,D0,.008)): k.pipe(ring(w,d,z),r,6,closed=True,uvl=lambda i,j:(i*.35,j/6*.4))
        k.m('skin_leather',TAN)
        for s in (-1,1): k.pipe([bc+Vector((s*.075,D1/2-.012,hh-.045)),bc+Vector((s*.075,D1/2+.014,hh+.006)),Vector((s*.075,f.y+.004,f.z+.016)),Vector((s*.075,f.y+.018,f.z-.004)),bc+Vector((s*.075,D1/2+.010,hh-.055))],.010,4,sub=3,ratio=.18,up=X)
        k.m('steel','#c4c7ca'); [k.pipe([P['F']+Vector((s*.056,0,.004)),P['F']+Vector((s*.075,-.03,.20)),bc+Vector((s*.090,.0,.0))],.0042,6,sub=3) for s in (-1,1)]
        fender(k,P['F'],.350+.012,.054,28,200,'paint',CR); k.m('steel','#c4c7ca'); [k.pipe([P['F']+Vector((s*.052,0,0)),P['F']+Vector((s*.026,math.cos(math.radians(a))*.362,math.sin(math.radians(a))*.362))],.0022,4) for s in (-1,1) for a in (196,)]
        l=Vector((0,P['HB'].y-.090,P['HB'].z+.012)); k.m('alu','#c9a24a'); k.pipe([P['HB']-P['da']*.02,l+Vector((0,.03,-.012))],.006,6); k.turn([(0,.038),(.016,.034),(.028,.012),(.032,-.010),(.032,-.014),(.028,-.014)],l,(0,1,0),16); k.m('glow','#ffe2a8'); k.turn([(.028,-.011),(.016,-.015),(0,-.0165)],l,(0,1,0),16); return grip
    def extra(k,P):
        B=P['B']; fender(k,B,.350+.012,.054,-22,170,'paint',CR); k.m('steel','#c4c7ca')
        for s in (-1,1):
            k.pipe([B+Vector((s*.066,0,0)),B+Vector((s*.030,math.cos(math.radians(-14))*.362,math.sin(math.radians(-14))*.362))],.0022,4); z=.35+.405; k.pipe([B+Vector((s*.068,.005,.01)),B+Vector((s*.070,.055,z-.350-.006))],.0045,6); k.pipe([B+Vector((s*.068,.0,.01)),B+Vector((s*.070,-.075,z-.350-.006))],.0045,6)
            k.pipe([Vector((s*.010,P['ST'].y+.02,P['ST'].z-.055)),Vector((s*.066,B.y-.17,z-.004)),Vector((s*.070,B.y,z)),Vector((s*.070,B.y+.17,z)),Vector((s*.045,B.y+.205,z))],.0050,6,sub=3)
        k.m('ply','#8a5228'); [k.rbox(Vector((x,B.y+.02,z+.008)),(.030,.36,.009),.003,2) for x in (-.052,0,.052)]; k.m('steel','#c4c7ca'); [k.pipe([Vector((-.07,B.y+y,z)),Vector((.07,B.y+y,z))],.004,6) for y in (-.12,.02,.16)]
        k.m('satin','#c8201c'); k.rbox(Vector((0,B.y+.213,z-.012)),(.060,.016,.030),.006,2)
        # chain guard, kickstand, little painted lugs
        G=[]; bb=P['bb']; x=-.056
        for i in range(19):
            t=i/18; y=lerp(bb.y-.118,B.y-.02,t); up=interp([0,.12,.35,.8,1],[-.02,.075,.108,.060,.028],t); dn=interp([0,.12,.35,.8,1],[-.05,-.02,.030,.022,.010],t); zc=lerp(bb.z,B.z,ss(.1,1,t)); G.append([Vector((x-.003,y,zc+up)),Vector((x-.0055,y,zc+(up+dn)/2)),Vector((x-.003,y,zc+dn)),Vector((x,y,zc+dn)),Vector((x,y,zc+up))])
        k.m('paint',CR); k.grid(G,cv=True,cap=(True,True)); k.m('steel','#c4c7ca'); k.pipe([bb+Vector((.030,.055,-.01)),bb+Vector((.055,.085,-.06)),bb+Vector((.085,.24,-.135+.0))],[.009,.008,.0075],8); k.m('rubber','#202022'); k.ball(bb+Vector((.086,.243,-.138)),(.010,.014,.009),8,6)
        k.m('steel','#c9a24a'); [k.turn([(.0150,0),(.0170,.002),(.0170,.010),(.0150,.012)],P['bb']+P['ds']*d,P['ds'],12) for d in (.215,.262)]
    obs=bike('city-bike',.350,.0190,1.075,.285,.455,69.5,.46,69.5,.055,.405,.165,GR,ttop=ttop,tube=(.0150,.0175,.0160),wh=dict(spokes=32,rimd=.004,tyre='#2a2320',wall='#c99a5e',rim='#e9ecee',rimmat='chrome'),whr=dict(cogs=((.034,-.045),)),cr=dict(ln=.170,ring=.086,ringc='#c4c7ca',ped='#5a3a24',wide=.080),seat=(.265,.205,TAN,1),shm=.655,steer=steer,extra=extra,ax=.066); return obs
@item('road-bike',thumb=th((-1.5,-.5,.28)),**KW)
def a():
    C='#c33a22'; BK='#19191b'
    def steer(k,P):
        da,HT=P['da'],P['HT']; k.m('alu','#2a2a2c'); c=HT+da*.045; f=c+Vector((0,-.098,.010)); k.pipe([HT+da*.02,HT+da*.066],.0165,12); k.pipe([c,c.lerp(f,.5),f],[.0165,.0145,.0185],10); k.pipe([f-X*.022,f+X*.022],.0195,12)
        pr=((0,0,0),(.06,0,0),(.155,-.004,0),(.197,-.030,-.002),(.206,-.075,-.012),(.208,-.098,-.055),(.210,-.080,-.105),(.212,-.030,-.130),(.213,.030,-.132)); R=[f+Vector(p) for p in pr]; L=[Vector((-p.x,p.y,p.z)) for p in R[::-1]]+R[1:]; n=len(R)-1
        pts,_=curve(L,5); N_=len(pts); k.pipe(pts,[.0125 if abs(p.x)<.075 else .0158 for p in pts],9,look=lambda i,j:('alu',hx('#2a2a2c')) if abs(pts[min(i,N_-1)].x)<.076 else ('matte',hx('#efe5cf' if i%2 else '#e4d8bd')))
        for s in (-1,1):
            h=f+Vector((s*.207,-.090,.000)); k.m('rubber','#1c1c1e'); k.pipe([h+Vector((0,.045,-.004)),h+Vector((0,.012,.006)),h+Vector((0,-.035,.016)),h+Vector((0,-.052,.044)),h+Vector((0,-.050,.056))],[.0165,.0175,.0160,.0150,.0100],10,sub=2,ratio=1.15); k.m('alu','#3a3a3d'); k.pipe([h+Vector((0,-.052,.020)),h+Vector((s*.004,-.074,-.010)),h+Vector((s*.006,-.072,-.060)),h+Vector((s*.008,-.052,-.095))],[.0085,.0095,.0080,.0055],7,sub=3,ratio=.55,up=X); k.m('steel','#c9ccd0'); k.ball(f+Vector((s*.2135,.031,-.132)),(.0135,.004,.0135),8,5)
        k.m('dark','#18181a'); k.rbox(f+Vector((0,-.060,.018)),(.048,.070,.014),.006,2,Matrix.Rotation(math.radians(-8),4,'X')); k.m('glow','#9fe8d8'); k.rbox(f+Vector((0,-.060,.0255)),(.034,.044,.002),.001,1,Matrix.Rotation(math.radians(-8),4,'X'))
        # front brake
        b=P['HB']-da*.030+Vector((0,-.026,0)); k.m('alu','#2a2a2c'); k.pipe([b+Vector((-.026,0,-.052)),b+Vector((-.034,0,-.018)),b,b+Vector((.034,0,-.018)),b+Vector((.026,0,-.052))],[.006,.009,.010,.009,.006],7,sub=3); k.m('dark','#19191b'); k.pipe([f+Vector((.03,-.004,-.018)),f+Vector((.045,-.050,-.075)),b+Vector((.034,-.022,.03)),b+Vector((.028,0,0))],.0024,5,sub=5); return f+Vector((-.207,-.075,.012))
    def extra(k,P):
        bb,B,ST,HB=P['bb'],P['B'],P['ST'],P['HB']; d=(HB+P['da']*.028-bb).normalized(); u=X.cross(d).normalized(); u=u if u.z>0 else -u
        def cage(o,d,u,bottle):
            k.m('alu','#2a2a2c'); c=o+u*.052
            for s in (-1,1): k.pipe([o+u*.018+d*.02,c+d*.0+X*s*.034-u*.012,c+d*.045+X*s*.038,c+d*.11+X*s*.036+u*.012,c+d*.125+u*.037+X*s*.004],.0028,5,sub=3)
            k.pipe([o+u*.018,o+u*.018+d*.13],.006,6,ratio=.5)
            if bottle: k.m('satin','#efe5cf'); k.turn([(0,.004),(.032,.004),(.0365,.010),(.0365,.105),(.031,.114),(.031,.120),(.0365,.128),(.0365,.158),(.030,.170)],c+u*.001,d,16,look=lambda i,j:('satin',hx('#c33a22' if i in(6,) else '#efe5cf'))); k.m('satin','#19191b'); k.turn([(.032,.168),(.032,.184),(.012,.194),(.012,.204),(.008,.206),(.008,.214),(0,.215)],c+u*.001,d,14)
        cage(bb+d*.17,d,u,True); ds=P['ds']; v=X.cross(ds).normalized(); v=v if v.y<0 else -v; cage(bb+ds*.17,ds,v,False)
        b=ST.lerp(B,.13)+Vector((0,.034,.012)); k.m('alu','#2a2a2c'); q=(ST-B).normalized(); w=X.cross(q); k.pipe([b-q*.052+X*-.024,b-q*.02+X*-.034,b,b-q*.02+X*.034,b-q*.052+X*.024],[.006,.009,.010,.009,.006],7,sub=3)
        # rear and front gear changers
        h=B+Vector((-.052,.010,-.030)); k.m('alu','#2a2a2c'); k.pipe([B+Vector((-.060,.004,-.006)),h+Vector((-.012,.012,-.004)),h+Vector((-.012,.004,-.036))],[.008,.012,.010],8,sub=2); k.pipe([h+Vector((-.004,0,-.030)),h+Vector((-.004,-.022,-.098))],[.009,.011],6,ratio=.4,up=X); [k.turn([(0,-.004),(.011,-.004),(.011,.004),(0,.004)],h+Vector((-.004,y,z)),X,12) for y,z in ((0,-.034),(-.022,-.094))]; k.rbox(bb+Vector((-.040,.028,.105)),(.012,.050,.020),.004,1)
        k.m('dark','#19191b'); k.pipe([B+Vector((-.062,.012,-.02)),B+Vector((-.066,.075,.012)),B+Vector((-.058,.050,.060)),B+Vector((-.050,-.03,.030))],.0024,5,sub=5); k.m('satin','#c8201c'); k.rbox(ST+Vector((0,.034,.060)),(.026,.018,.040),.006,2)
    obs=bike('road-bike',.336,.0135,1.0,.268,.412,73.2,.50,72.2,.046,.372,.155,C,tube=(.0155,.0205,.0155),wh=dict(spokes=24,rimd=.024,rim='#232326',rimmat='satin',hub='#2a2a2c',flange=.032),whr=dict(cogs=((.046,-.036),(.041,-.0395),(.036,-.043),(.031,-.0465),(.026,-.050))),cr=dict(ln=.172,ring=.100,inner=.074,arm='#2a2a2c',ringc='#3a3a3d',teeth=50,wide=.066,pw=.080),ringr=.100,cog=.036,x0=-.045,seat=(.272,.145,'#19191b'),shm=.735,steer=steer,extra=extra,panel='#efe5cf',fork=dict(col=BK,mat='satin',r=.0135,x=.030),stay=.0082,ax=.064)
    return obs
@item('kid-bmx',thumb=th((-1.5,-.72,.40)),**KW)
def a():
    BL='#1f6fc4'; YE='#f4c22b'; RD='#d8362a'
    def pad(k,a,b,r,col): d=(b-a); k.m('satin',col); k.pipe([a,a+d*.05,a+d*.95,b],[r*.7,r,r,r*.7],10,ratio=1.0); k.m('satin','#f6efe0'); k.pipe([a+d*.42,a+d*.44,a+d*.56,a+d*.58],[r*1.0,r*1.03,r*1.03,r*1.0],10)
    def steer(k,P):
        da,HT=P['da'],P['HT']; k.m('alu','#c4c7ca'); c=HT+da*.045; f=c+Vector((0,-.052,.0)); k.pipe([HT+da*.02,HT+da*.068],.0170,12); k.rbox(c.lerp(f,.5),(.046,.070,.036),.008,2); up=lambda z:Vector((0,z*.30,z)); k.m('chrome','#e4e7ea')
        R=[f+Vector((x,0,0))+up(z)+Vector((0,y,0)) for x,y,z in ((0,0,0),(.045,0,0),(.075,0,.018),(.118,0,.150),(.140,0,.172),(.20,.012,.180),(.315,.035,.186))]; L=[Vector((-p.x,p.y,p.z)) for p in R[::-1]]+R[1:]; k.pipe(L,.0111,8,sub=4); a=f+Vector((.096,0,0))+up(.095); b=Vector((-a.x,a.y,a.z)); k.pipe([a,b],.0085,8); pad(k,a.lerp(b,.10),a.lerp(b,.90),.023,RD)
        for s in (-1,1):
            g=[Vector((s*p.x,p.y,p.z)) for p in (R[-1]+(R[-2]-R[-1])*.92,R[-1])]; k.m('rubber',YE); n=9; k.pipe([g[0].lerp(g[1],i/n*1.02) for i in range(n+1)],[.021]+[.0165 if i%2 else .0148 for i in range(1,n)]+[.021],10); k.ball(g[1]+Vector((s*.002,0,0)),(.006,.019,.019),10,6)
            if s<0: b=g[0]+Vector((.022,0,0)); k.m('alu','#2a2a2c'); k.rbox(b,(.030,.030,.028),.007,2); k.pipe([b+Vector((-.004,-.02,-.004)),b+Vector((-.035,-.052,-.010)),b+Vector((-.110,-.050,-.010))],[.007,.0075,.0055],6,sub=3,ratio=.6); k.m('dark','#19191b'); k.pipe([b+Vector((.015,-.016,0)),b+Vector((.09,-.06,-.03)),Vector((-.03,P['HB'].y-.055,P['HB'].z+.12)),Vector((-.008,P['HB'].y-.028,P['HB'].z-.01))],.0026,5,sub=5)
        # number plate with a triangle on it
        q=f+up(.075)+Vector((0,-.034,0)); fw=Vector((0,-1,.30)).normalized(); upv=Vector((0,.30,1)).normalized(); o=[(-.098,.062),(-.075,.082),(.075,.082),(.098,.062),(.086,-.040),(.045,-.088),(-.045,-.088),(-.086,-.040)]; k.m('satin',YE); k.grid([[q+X*(x*w)+upv*(z*w)+fw*d for x,z in o] for w,d in ((.97,-.0015),(1,0),(.97,.0025))],cv=True,cap=(True,True)); k.m('satin','#f6efe0'); k.poly([q+X*(x*.86)+upv*(z*.86)+fw*.0032 for x,z in o],toward=q+fw); tr_=lambda r,d:[q+upv*(-.008)+X*(r*math.cos(a))+upv*(r*math.sin(a))+fw*d for a in (math.pi/2,math.pi/2+T/3,math.pi/2+2*T/3)]; k.m('satin',BL); k.poly(tr_(.066,.0040),toward=q+fw); k.m('satin','#f6efe0'); k.poly(tr_(.034,.0048),toward=q+fw)
        g0=R[-1]; return Vector((-(g0.x-.055),g0.y-.004,g0.z-.002))
    def extra(k,P):
        t0,t1=P['HT']-P['da']*.026,P['ST']-P['ds']*.018; pad(k,t0.lerp(t1,.20),t0.lerp(t1,.82),.027,RD); B=P['B']; bb=P['bb']
        b=bb.lerp(P['B'],.0); q=P['ST'].lerp(B,.20)+Vector((0,.030,.004)); k.m('alu','#c4c7ca'); d=(P['ST']-B).normalized(); k.pipe([q-d*.060+X*-.034,q-d*.02+X*-.044,q,q-d*.02+X*.044,q-d*.060+X*.034],[.006,.009,.010,.009,.006],7,sub=3); k.m('satin','#c8201c'); k.turn([(.022,-.004),(.022,.004),(.018,.007),(0,.007)],P['ST']+P['ds']*.05+Vector((0,.030,0)),(0,1,.1),14)
        k.m('steel','#c4c7ca'); [k.turn([(.008,0),(.017,.002),(.018,.010),(.017,.075),(.012,.080),(0,.080)],B+X*s*.068,X*s,12) for s in (-1,1)]
    return bike('kid-bmx',.252,.0245,.905,.272,.350,71,.235,73.5,.032,.330,.105,BL,tube=(.0150,.0185,.0165),wh=dict(rimd=.010,mag=1,rim=YE,rimmat='satin',hub='#c4c7ca',hubr=.026,flange=.030,tyre='#232224'),whr=dict(cogs=((.030,-.045),)),cr=dict(ln=.150,ring=.072,teeth=36,ringc=YE,arm='#e4e7ea',ped=YE,pw=.085,wide=.075),ringr=.072,cog=.030,seat=(.225,.135,RD),shm=.375,steer=steer,extra=extra,fork=dict(col='#e4e7ea',mat='chrome',r=.0145,x=.040,curve=0),ax=.066,stay=.0085)
if __name__=='__main__': run()
