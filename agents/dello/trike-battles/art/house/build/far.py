# the house for Trikes far away: h1, h2, h3, flag. Plain colours on the corners, about 1,500 triangles each
from house import *
import plan
D=plan.D; Bd=Body()
def far_all():
    G={}
    for lv in('h1','h2','h3'):
        g=G[lv]=Geo(lv); r=g.rng; J=lambda c,v=.12:(lambda q:tuple(min(1,x*q) for x in c))(1-v+2*v*r.random()); B=lambda x0,x1,y0,y1,z0,z1,m,t=(1,1,1),sk='': g.box(((x0+x1)/2,(y0+y1)/2,(z0+z1)/2),abs(x1-x0),abs(y1-y0),abs(z1-z0),m,0.,sk,t)
        # straps, beams, springs, deck, rail
        for s in(1,-1): B(s*.72,s*.88,-.86,4.12,4.78,4.95,'iron'); [g.cyl((s*1.74,y,4.60),(s*1.74,y,5.05),.09,6,'steel',tint=(.75,.3,.12),cap=(0,0)) for y in(-.52,1.45,3.3)]; [g.beam((s*.8,y,4.84),(s*1.74,y,4.63),.08,.08,'steel') for y in(-.52,1.45,3.3)]
        for y in(-.75,.30,2.97): a=Bd.ay(y); b_=np.linspace(0,1,7); P=[Bd.at(a,q)*A(-1,1,1)+Bd.nat(a,q)*A(-1,1,1)*.08 for q in b_[::-1]]+[Bd.at(a,q)+Bd.nat(a,q)*.08 for q in b_[1:]]; Q=[Bd.nat(a,q)*A(-1,1,1) for q in b_[::-1]]+[Bd.nat(a,q) for q in b_[1:]]; g.sweep(P,[(-.07,0),(.07,0)],N=Q,mat='leath',tint=(.55,.32,.18),cap=False,closed=False)
        B(-2.43,2.43,-.93,4.33,5.02,5.20,'wood',(.55,.44,.34)); B(-2.46,2.46,-.96,4.36,5.11,5.14,'brass',(1,1,1),'-z+z')
        for x in(-2.36,2.36): [B(x-.04,x+.04,y-.04,y+.04,5.2,6.15,'wood',(.42,.36,.32),'-z+z') for y in(-.86,.05,1.1,2.2,3.32,4.26)]; B(x-.045,x+.045,-.9,4.3,6.13,6.18,'wood',(.86,.62,.42)); [B(x-.015,x+.015,-.86,4.26,5.2+h,5.23+h,'rope') for h in(.34,.64)]
        for y,X in((-.865,(-1.2,-.52,.52,1.2)),(4.265,(-1.78,-.6,.6,1.78))): [B(x-.04,x+.04,y-.04,y+.04,5.2,6.15,'wood',(.42,.36,.32),'-z+z') for x in X]; w=2.36 if y<0 else 1.78; B(-w,w,y-.045,y+.045,6.13,6.18,'wood',(.86,.62,.42)); [B(-w,w,y-.015,y+.015,5.2+h,5.23+h,'rope') for h in(.34,.64)]
        for x0,x1,t in((-2.30,-1.25,(.80,.42,.20)),(-1.15,-.56,(.86,.80,.62)),(.56,1.15,(.86,.80,.62)),(1.25,2.30,(.80,.42,.20))): B(x0,x1,-.94,-.91,5.34,6.09,'cloth',t)
        B(-.28,.28,-.5,-.04,5.5,5.68,'leath',(.66,.3,.15)); B(-.26,.26,-.10,-.01,5.66,6.25,'leath',(.66,.3,.15)); B(2.07,2.32,2.3,3.1,5.2,5.68,'wood',(.62,.5,.4)); g.cyl((-2.215,1.32,5.41),(-2.215,2.19,5.41),.128,8,'ptin',tint=(.34,.55,.55)); B(2.1,2.33,.3,2.0,5.2,5.42,'wood',(.75,.55,.4)); B(2.12,2.32,.34,1.96,5.42,5.62,'leaf')
        for s in(1,-1): g.cyl((s*2.365,4.265,5.2),(s*2.385,4.285,8.65),.025,4,'wood',tint=(.8,.55,.36))
        # walls in upright strips; doors and windows are dark warm holes with a frame
        SC=[('wood',(.95,.90,.84)),('wood',(.70,.66,.62)),('wood',(1.,.84,.64)),('pwood',(.16,.40,.40)),('pwood',(.60,.16,.08)),('wood',(.80,.78,.78)),('pwood',(.62,.66,.58)),('tin',(1,.92,.86))]; WC={'h2':('pwood',(.30,.52,.50)),'h3':('pwood',(.030,.105,.115))}.get(lv); TR={'h1':('wood',(.80,.70,.60)),'h2':('pwood',(.98,.92,.78)),'h3':('pwood',(.36,.055,.045))}[lv]
        def wall(ax,c,s,a0,a1,ops):
            n=round((a1-a0)/(.33 if lv=='h1' else .5)); P=lambda a,h,e:(a,c+s*e,D+h) if ax=='y' else (c+s*e,a,D+h); fl=(s<0)==(ax=='y')
            def q(a,b,h0,h1,e,m,t): p=[P(a,h0,e),P(b,h0,e),P(b,h1,e),P(a,h1,e)]; g.quad(p if fl else [p[1],p[0],p[3],p[2]],m,t)
            for i in range(n): a,b=a0+(a1-a0)*i/n,a0+(a1-a0)*(i+1)/n; m,t=r.choice(SC) if WC is None else WC; q(a,b,0,2.38,0,m,J(t))
            for a,b,h0,h1 in ops: q(a-.08,b+.08,max(0,h0-.08),h1+.08,.02,*TR); q(a,b,h0,h1,.03,'soil',(1,.8,.6)); q(a,a+(b-a)*.25,h0,h1,.035,'print' if lv!='h3' else 'cloth',(1,.8,.6) if lv!='h3' else (.5,.075,.055)); q(b-(b-a)*.25,b,h0,h1,.035,'print' if lv!='h3' else 'cloth',(1,.8,.6) if lv!='h3' else (.5,.075,.055)) if h0>.1 else 0
        import levels as L; wall('y',.10,-1,-2.05,2.05,L.WF); wall('y',3.30,1,-2.05,2.05,L.WB); wall('x',2.05,1,.10,3.30,L.WL); wall('x',-2.05,-1,.10,3.30,L.WR)
        ZR,ZE,XE,y0,y1={'h1':(8.14,7.68,2.42,-.22,3.66),'h2':(8.6,7.64,2.45,-.16,3.60),'h3':(8.82,7.62,2.46,-.20,3.62)}[lv]; m,t={'h1':('tin',(1,.92,.86)),'h2':('ptin',(.52,.13,.075)),'h3':('shing',(.42,.30,.36))}[lv]; pr=(lambda q:(XE*q,ZR-(ZR-ZE)*(1-(1-q)**1.35))) if lv=='h3' else (lambda q:(XE*q,ZR-(ZR-ZE)*q)); K=4 if lv=='h3' else 2
        for s in(1,-1):
            for j in range(K):
                (xa,za),(xb,zb)=pr(j/K),pr((j+1)/K); n=5
                for i in range(n):
                    a,e=y0+(y1-y0)*i/n,y0+(y1-y0)*(i+1)/n; p=[(s*xb,a,zb),(s*xb,e,zb),(s*xa,e,za),(s*xa,a,za)]; p=p if s>0 else [p[1],p[0],p[3],p[2]]; g.quad(p,m,(J(t) if not(lv=='h1' and s>0 and i<2) else (.26,.40,.44))); 
                p=[(s*xb,y1,zb-.05),(s*xb,y0,zb-.05),(s*xa,y0,za-.05),(s*xa,y1,za-.05)]; g.quad(p if s>0 else [p[1],p[0],p[3],p[2]],'wood',(.6,.45,.34))
            for y,o in((y0,-1),(y1,1)): 
                for j in range(K): (xa,za),(xb,zb)=pr(j/K),pr((j+1)/K); g.beam((s*xa,y,za-.03),(s*xb,y,zb-.03),.04,.13,*[TR[0]],up=(0,0,1),tint=TR[1])
        for y,s in((.10,-1),(3.30,1)): p=[(-2.05,y,D+2.35),(2.05,y,D+2.35),(2.05,y,pr(.84)[1]-.05),(0,y,ZR-.05),(-2.05,y,pr(.84)[1]-.05)]; g.add(p,[(0,1,2,3,4)] if s<0 else [(4,3,2,1,0)],TR[0] if lv=='h2' else 'wood' if lv=='h1' else 'pwood',[[(0,0)]*5],tint=(.98,.92,.78) if lv=='h2' else (.85,.75,.65) if lv=='h1' else (.03,.105,.115))
        px,py,pz=plan.LEV[lv]['pipe']; g.cyl((px,py,7.6),(px,py,pz),.09,7,'iron') if lv!='h3' else B(px-.2,px+.2,py-.2,py+.2,7.8,pz-.3,'brick'); g.lathe((px,py,pz+.02),(0,0,1),[(0,.18),(.12,0)],7,'iron' if lv!='h3' else 'brass')
        gx,gy,gz=plan.LEV[lv]['gun']
        if lv!='h3':
            B(-.72,.72,gy-.62,gy+1.12,gz-.12,gz,'wood',(.9,.75,.6)); 
            for x in(-.7,.7): [B(x-.03,x+.03,y-.03,y+.03,gz,gz+.6,*(('wood',(.74,.62,.52)) if lv=='h1' else TR)) for y in(gy-.6,gy+.25,gy+1.1)]; [B(x-.015,x+.015,gy-.6,gy+1.1,gz+h,gz+h+.03,'rope' if lv=='h1' else 'brass') for h in(.3,.58)]; [B(x-.04,x+.04,y-.04,y+.04,gz-.6,gz-.1,'wood',(.8,.66,.52),'-z+z') for y in(gy-.5,gy+1.)]
            [B(-.7,.7,gy-.615,gy-.585,gz+h,gz+h+.03,'rope' if lv=='h1' else 'brass') for h in(.3,.58)]
        else:
            cy=gy+.28; n=14; R=lambda i,e:(math.cos(i*2*math.pi/n)*(.82+e),cy+math.sin(i*2*math.pi/n)*(.96+e)); [g.quad([(*R(i,0),gz-.16),(*R(i+1,0),gz-.16),(*R(i+1,.08),gz+.58),(*R(i,.08),gz+.58)],'pwood',(.055,.17,.18) if i%2 else (.36,.055,.045)) for i in range(n)]; [g.quad([(*R(i+1,0),gz-.16),(*R(i,0),gz-.16),(*R(i,.08),gz+.58),(*R(i+1,.08),gz+.58)],'wood',(.8,.46,.28)) for i in range(n)]; g.hose([(*R(i,.08),gz+.6) for i in range(n+1)],.03,4,'brass',1); g.add([(*R(i,-.02),gz) for i in range(n)],[tuple(range(n))],'wood',[[(0,0)]*n],tint=(.9,.56,.36)); B(-.44,.44,2.42,3.30,8.4,8.88,'pwood',(.030,.105,.115)); B(-.42,.42,2.44,3.28,8.88,9.24,'glow',(1.,.72,.40)); [B(x-.04,x+.04,y-.04,y+.04,8.88,9.28,'pwood',(.36,.055,.045)) for x in(-.44,.44) for y in(2.42,3.30)]
            for a in range(4): M=M4(rz(90*a),(0,2.86,0)); g.add([ap(M,p) for p in((-.62,-.62,9.26),(.62,-.62,9.26),(0,0,9.88))],[(0,1,2)],'ptin',[[(0,0)]*3],tint=(.20,.42,.36))
            g.cyl((0,2.86,9.8),(0,2.86,10.15),.03,5,'brass'); g.cyl((0,y0-.04,ZR+.03),(0,y1+.04,ZR+.03),.07,6,'brass')
            for y,o in((y0-.03,-1),(y1+.03,1)): [g.beam((sx*.03,y,ZR+.05),(sx*.17,y+o*.3,ZR+.42),.05,.05,'brass') for sx in(1,-1)]
        if lv!='h1':
            c=('stripe',(.86,.45,.36)) if lv=='h2' else ('cloth',(.95,.80,.55)); n=9
            for i in range(n): a,b=-1.75+3.5*i/n,-1.75+3.5*(i+1)/n; t=((.62,.09,.05) if i%2 else (.9,.85,.72)) if lv=='h2' else c[1]; p=[(a,-1.02,7.10),(b,-1.02,7.10),(b,.10,7.42),(a,.10,7.42)]; g.quad(p,'white',t); g.quad([p[1],p[0],p[3],p[2]],'white',tuple(x*.7 for x in t)); g.quad([(a,-1.03,6.95),(b,-1.03,6.95),(b,-1.03,7.10),(a,-1.03,7.10)],'white',t); g.quad([(b,-1.01,6.95),(a,-1.01,6.95),(a,-1.01,7.10),(b,-1.01,7.10)],'white',t)
            for s in(1,-1): g.cyl((s*1.75,-1.02,7.1),(s*1.22,-.875,6.15),.022,4,'brass' if lv=='h3' else 'pwood',cap=(0,0))
        L_=[(-1.2,-.865,6.36),(.70,-.02,7.0),(-.70,3.42,7.0)]+([(s*2.24,y,7.12) for s in(1,-1) for y in(-.02,3.42)] if lv=='h3' else [])+([(x,-.25,7.46) for x in np.linspace(-2.2,2.2,7)]+[(x,3.68,7.46) for x in np.linspace(-2.2,2.2,7)]+[(s*2.52,y,7.42) for s in(1,-1) for y in np.linspace(.2,3.3,5)] if lv=='h2' else [])
        for p in L_: g.lathe((p[0],p[1],p[2]-.06),(0,0,1),[(0,0),(.05,.05),(.12,0)],4,'glow',cap=(0,0))
    for s,n in((1,'flag'),(-1,'flag2')):
        x,y,z=s*2.385,4.285,8.65; g=G[n]=Geo(n,(x,y,z-.30)); g.sheet(lambda u,v:(x+s*.08*u*math.sin(u*6),y+.01+1.32*u*(1-.26*(1-abs(v-.5)*2)),z-.05-.2*u*u-v*.52*(1-.3*u)-.05*u),4,2,'white',True)
    for s,n in((1,'ladder_L'),(-1,'ladder_R')): g=G[n]=Geo(n,(s*2.05,4.30,D)); [g.cyl((s*2.05+q,4.375,.15),(s*2.05+q,4.375,5.2),.018,4,'rope',cap=(0,0)) for q in(-.19,.19)]; [g.box((s*2.05,4.375,.35+i*.6),.42,.04,.04,'wood',0.,'',(.9,.66,.46)) for i in range(8)]
    return G
if __name__=='__main__':
    import dry; G=far_all(); print({n:g.tris() for n,g in G.items()}); [dry.shot({'x':G[l],'f':G['flag'],'k':G['flag2']},'out','',dry.HERE+'/../out/d_far_%s.jpg'%l,size=(600,500)) for l in('h1','h2','h3')]
