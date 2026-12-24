# Draws the four cars' pictures from their numbers. RGB = colour, see-through part = where the paint colour goes (255 = paint, 0 = glass, lamps, trim).
import os,math,random,numpy as np; from PIL import Image,ImageDraw,ImageFilter,ImageFont; from o_carspec import *
HERE=os.path.dirname(os.path.abspath(__file__)); OUT=HERE+'/../../site/mall/assets/tex/'; K=4; R=random.Random(5)
GLASS=(12,17,24); TRIM=(20,20,20); CHROME=(150,150,150)
def draw(c,name):
    im=Image.new('RGB',(1024*K,512*K),(232,232,232)); ma=Image.new('L',im.size,255); d=ImageDraw.Draw(im); m=ImageDraw.Draw(ma); P=lambda f:(lambda L:[tuple(q*K for q in f(c,*p)) for p in L])
    tr=lambda col,paint:28 if paint==0 and col[2]<=col[0]+3 else paint      # trim and lamps are marked a little apart from glass
    def poly(f,L,col,paint=0): q=P(f)(L); paint=tr(col,paint); d.polygon(q,fill=col); m.polygon(q,fill=paint)
    def line(f,L,col,w,paint=None): q=P(f)(L); d.line(q,fill=col,width=int(w*PX*K),joint='curve'); paint is not None and m.line(q,fill=tr(col,paint),width=int(w*PX*K),joint='curve')
    def disc(f,p,r,col,paint=0): paint=tr(col,paint); x,y=P(f)([p])[0]; e=r*PX*K; d.ellipse((x-e,y-e,x+e,y+e),fill=col); m.ellipse((x-e,y-e,x+e,y+e),fill=paint)
    def lamp(f,L,col,glow=True):      # a dark gap round it, as on a real car: without it the paint's light base showed as a white edge
        line(f,L+[L[0]],(26,26,26),.026); poly(f,L,col)
        if glow and col[0]>120 and col[1]<40: q=[(lerp_(a[0],L[0][0],.0),a[1]) for a in L]; zc=sum(a[1] for a in L)/len(L); line(f,[(L[0][0]*.97+L[1][0]*.03,L[0][1]*.72+L[-1][1]*.28),(L[1][0],L[1][1]*.72+L[2][1]*.28)],(224,46,34),.016,0); line(f,[(L[0][0]*.97+L[1][0]*.03,L[0][1]*.30+L[-1][1]*.70),(L[1][0],L[1][1]*.30+L[2][1]*.70)],(96,8,8),.012,0)
    lerp_=lambda a,b,t:a+(b-a)*t
    def plate(f,z1,z0,txt):      # each end of a car is one half, mirrored, so a plate must read the same both ways
        poly(f,[(0,z1+.008),(.163,z1+.008),(.163,z0-.008),(0,z0-.008)],(24,24,26)); poly(f,[(0,z1),(.155,z1),(.155,z0),(0,z0)],(214,216,222)); line(f,[(0,z1-.013),(.150,z1-.013)],(46,84,150),.014,0); x,y=P(f)([(0,(z1+z0)/2-.008)])[0]
        ft=ImageFont.truetype('C:/Windows/Fonts/bahnschrift.ttf',int(.112*PX*K)); d.text((x,y),txt,font=ft,fill=(26,40,84),anchor='mm')
    PL=dict(sedan='OTTO',suv='MOM',hatch='WOW',pickup='TOOT')[name]
    cut=(38,38,38); S,T,F,B=side_uv,top_uv,front_uv,rear_uv; xs=lambda a,b,n=14:[a+(b-a)*i/n for i in range(n+1)]; ar=lambda xw,r,a0,a1,n=18:[(xw+math.cos(math.radians(a0+(a1-a0)*i/n))*r,c.r+math.sin(math.radians(a0+(a1-a0)*i/n))*r) for i in range(n+1)]
    # ---------------- the side
    for i in range(60):      # soft light and dark along the flank, as real doors have
        z=.30+i/60*.95; k=int(np.interp(i/59*9,range(10),[232,236,240,236,226,214,206,212,222,232])); line(S,[(c.x0,z),(c.x1,z)],(k,k,k),.018)
    line(S,[(x,c.belt(x)-.035) for x in xs(c.x0+.25,c.x1-.3)],(250,250,250),.016); line(S,[(x,c.belt(x)-.062) for x in xs(c.x0+.25,c.x1-.3)],(176,176,176),.022)
    hz=lambda x,q=0:c.deck(x)+.035+q      # foot of the windows
    def rf(x):      # the roof edge as the side sees it, with the sloping ends
        ze=lambda q:c.roof(q)-.055
        if x>c.rf: return ze(c.rf)+(x-c.rf)/(c.cowl-c.rf)*(c.deck(c.cowl)-ze(c.rf))
        if x<c.rr: return ze(c.rr)+(c.rr-x)/(c.rr-c.back)*(c.deck(c.back)-ze(c.rr))
        return ze(x)
    a,b=c.wins[0][0],c.wins[-1][1]; band=[(x,hz(x,-.015)) for x in xs(a+.05,b-.05)]+[(x,rf(x)-.035) for x in reversed(xs(a+.05,b-.05))]; poly(S,band,TRIM)
    for i,(p,q) in enumerate(c.wins):
        w=[(x,hz(x,.012)) for x in xs(p,q,8)]+[(x,max(rf(x)-.06,hz(x,.03))) for x in reversed(xs(p,q,8))]; poly(S,w,GLASS)
        if i<2: xx=(p+q)/2-.18; z0=hz(xx); zt=min(z0+.33,rf(xx-.12)-.10); poly(S,[(xx-.20,z0),(xx+.06,z0),(xx+.02,z0+(zt-z0)*.62),(xx-.03,zt),(xx-.15,zt),(xx-.20,z0+(zt-z0)*.6)],(21,25,31))
    if c.tail!='truck': line(S,[(x,hz(x,-.018)) for x in xs(a+.04,b-.04)],CHROME if name!='hatch' else TRIM,.016,0)
    # doors
    f,mi,r_=c.doors
    for x in(f,mi): line(S,[(x,c.low(0)+.10),(x+.01,c.belt(x)*.72),(x-.03,hz(x))],cut,.013)
    aw=c.xr+c.ra+.07; aw=max(aw,r_-.10); line(S,[(aw+.10,c.low(0)+.10),(aw+.03,c.r+.18),(min(r_,aw-.10) if aw>r_ else r_,c.belt(r_)-.10),(r_,hz(r_))],cut,.013); line(S,[(aw+.10,c.low(0)+.10),(f,c.low(0)+.10)],cut,.013)
    for x in(mi+.20,r_+.20):
        z=c.belt(x)-.10; line(S,[(x-.02,z-.022),(x+.15,z-.022)],(120,120,120),.030); line(S,[(x-.02,z),(x+.15,z)],(255,255,255),.026)
    # lower trim, wheel openings
    lo=[(x,c.low(0)+(.125 if c.clad else .055)) for x in(c.xr+c.ra,c.xf-c.ra)]; poly(S,[(c.xr+c.ra,0),(c.xf-c.ra,0),lo[1],lo[0]],TRIM if c.clad else (70,70,70),0)
    for xw in(c.xr,c.xf):
        if c.clad: q=ar(xw,c.ra+.075,-20,200); poly(S,q,TRIM)
        else: line(S,ar(xw,c.ra+.018,0,180),(150,150,150),.022)
        poly(S,ar(xw,c.ra,-60,240),(6,6,6))
    # lamps that wrap round the corners, fuel door, side marker
    e=c.x1; zf=c.belt(e-.25); lamp(S,[(e-.52,zf+.055),(e-.20,zf+.045),(e+.05,zf-.02),(e+.05,zf-.14),(e-.28,zf-.10)],(48,52,60)); poly(S,[(e-.40,zf+.035),(e-.18,zf+.028),(e+.05,zf-.03),(e+.05,zf-.10),(e-.22,zf-.075)],(196,214,246))
    e=c.x0; zr=c.belt(e+.2)
    if c.tail=='truck': lamp(S,[(e-.05,1.24),(e+.13,1.24),(e+.13,.86),(e-.05,.86)],(150,14,12)); poly(S,[(e-.05,1.02),(e+.13,1.02),(e+.13,.95),(e-.05,.95)],(200,204,214)); line(S,[(c.back-.02,.55),(c.back-.02,1.28)],cut,.022)
    elif c.tail=='high': lamp(S,[(e-.05,zr+.10),(e+.36,zr+.08),(e+.30,zr-.06),(e-.05,zr-.13)],(150,14,12))
    else: lamp(S,[(e-.05,zr+.05),(e+.40,zr+.03),(e+.32,zr-.05),(e-.05,zr-.12)],(150,14,12))
    line(S,[(c.xr-.10+.13*math.cos(t/16*math.tau),c.belt(c.xr)-.02+.085*math.sin(t/16*math.tau)) for t in range(17)] if c.tail!='truck' else [(-1.30,.80),(-1.12,.80),(-1.12,.98),(-1.30,.98),(-1.30,.80)],(120,120,120),.009)
    line(S,[(c.x1-.62,c.low(c.x1-.2)+.24),(c.x1,c.low(c.x1)+.25)],(90,90,90),.010); line(S,[(c.x0+.60,c.low(c.x0+.2)+.26),(c.x0,c.low(c.x0)+.26)],(90,90,90),.010)
    # ---------------- from above
    W=c.w; line(T,[(c.cowl-.02,W*.88),(c.cowl+.4,W*.86),(c.x1-.35,W*.80),(c.x1-.18,W*.62),(c.x1-.13,0)],cut,.012); line(T,[(c.cowl+.15,W*.42),(c.x1-.40,W*.34)],(196,196,196),.05); line(T,[(c.cowl+.15,W*.37),(c.x1-.40,W*.30)],(250,250,250),.03)
    poly(T,[(c.cowl+.10,0),(c.cowl+.06,W*.60),(c.cowl-.03,W*.90),(c.rf-.02,W*c.re*.97),(c.rf+.03,W*.4),(c.rf+.05,0)],TRIM); poly(T,[(c.cowl+.02,0),(c.cowl-.02,W*.58),(c.cowl-.09,W*.80),(c.rf+.035,W*c.re*.90),(c.rf+.07,W*.4),(c.rf+.09,0)],GLASS)
    line(T,[(c.cowl+.02,W*.10),(c.cowl-.10,W*.66)],(8,8,8),.022); poly(T,[(c.rf+.10,0),(c.rf+.10,.10),(c.rf+.17,.09),(c.rf+.17,0)],(26,28,30)); line(T,[(c.cowl-.13,0),(c.cowl-.17,W*.70)],(30,32,36),.05)
    if c.tail=='truck': poly(T,[(c.rr-.02,0),(c.rr-.02,W*.62),(c.back,W*.76),(c.back,0)],GLASS)
    else:
        poly(T,[(c.rr+.02,0),(c.rr,W*c.re*.92),(c.back+.03,W*.84),(c.back-.03,W*.4),(c.back-.05,0)],TRIM); poly(T,[(c.rr-.04,0),(c.rr-.06,W*c.re*.82),(c.back+.09,W*.72),(c.back+.03,W*.4),(c.back+.02,0)],GLASS)
        for i in range(7): x=c.rr-.10+(c.back-c.rr+.16)*i/6; line(T,[(x,0),(x+.02,W*.60)],(30,30,32),.007)
    if name=='sedan': line(T,[(c.back-.10,0),(c.back-.09,W*.55),(c.back-.05,W*.84),(c.x0+.10,W*.80)],cut,.012); poly(T,[(-.02,0),(-.02,W*.36),(-.50,W*.36),(-.50,0)],(16,18,22))
    if name=='suv':
        poly(T,[(.10,0),(.10,W*.40),(-.85,W*.40),(-.85,0)],(14,16,20)); line(T,[(c.rf-.15,W*c.re*.93),(c.rr+.15,W*c.re*.93)],(34,34,34),.045,0)
    if name=='pickup': poly(T,[(c.back-.05,0),(c.back-.05,W*.86),(c.x0+.05,W*.86),(c.x0+.05,0)],(60,60,62)); [line(T,[(c.back-.10,W*.1*i),(c.x0+.08,W*.1*i)],(34,34,34),.02) for i in range(1,9)]
    # ---------------- the front
    zt=c.deck(c.x1)-.02; gw=W*.56; zl=c.low(c.x1); big=c.tail=='truck'; h=.34 if big else .20 if c.clad else .13; g0=zt-.05
    poly(F,[(0,g0),(gw,g0-.01),(gw-.03,g0-h),(0,g0-h-.01)],(12,12,12)); [line(F,[(0,g0-h*t),(gw-.02,g0-h*t)],(74,74,76) if not big else (150,150,150),.012 if not big else .030) for t in((.25,.5,.75) if not big else (.33,.66))]; line(F,[(0,g0+.004),(gw,g0-.004),(gw-.03,g0-h),(0,g0-h-.01)],CHROME,.016,0); disc(F,(0,g0-h*.5),.05,(170,170,172))
    lamp(F,[(gw+.02,g0+.01),(1.0,g0+.03),(1.0,g0-.13-(.12 if big else 0)),(gw+.03,g0-.11-(.10 if big else 0))],(44,48,56)); [disc(F,(gw+.12+i*.13,g0-.045-(.05 if big else 0)),.044,(204,220,250)) for i in(0,1)]; line(F,[(gw+.04,g0-.10-(.10 if big else 0)),(.96,g0-.11-(.12 if big else 0))],(226,232,250),.014,0)
    poly(F,[(0,zl+.22),(W*.58,zl+.21),(W*.62,zl+.08),(0,zl+.07)],(14,14,14)); poly(F,[(W*.70,zl+.22),(W*.86,zl+.24),(W*.84,zl+.10),(W*.70,zl+.10)],(14,14,14)); disc(F,(W*.77,zl+.16),.035,(180,190,210)); plate(F,zl+.34,zl+.19,PL); poly(F,[(0,zl+.05),(1,zl+.05),(1,0),(0,0)],TRIM)
    if big: line(F,[(0,zl+.42),(1.,zl+.42)],(120,120,120),.02); 
    # ---------------- the back
    zd=c.deck(c.x0); zl=c.low(c.x0)
    if c.tail=='high':
        zb=c.deck(c.back)+.05; zt=c.roof(c.rr)-.09; poly(B,[(0,zt),(W*c.re*.86,zt-.02),(W*.80,zb),(0,zb)],TRIM); poly(B,[(0,zt-.03),(W*c.re*.80,zt-.05),(W*.74,zb+.03),(0,zb+.03)],GLASS); [line(B,[(0,zb+.05+(zt-zb-.13)*i/6),(W*.66,zb+.05+(zt-zb-.13)*i/6)],(30,30,32),.006) for i in range(7)]; line(B,[(0,zb+.02),(.24,zb+.10)],(6,6,6),.02)
        lamp(B,[(W*.62,zd+.0),(1.,zd+.05),(1.,zd-.17),(W*.66,zd-.14)],(160,14,12)); poly(B,[(W*.70,zd-.06),(1.,zd-.05),(1.,zd-.10),(W*.70,zd-.10)],(206,196,190)); line(B,[(W*.80,zb),(W*.84,zd-.2),(W*.80,zl+.24),(0,zl+.23)],cut,.012); pz=zd-.20
    elif c.tail=='truck': lamp(B,[(W*.84,zd-.05),(1.,zd-.05),(1.,zd-.44),(W*.84,zd-.44)],(160,14,12)); poly(B,[(W*.84,zd-.25),(1.,zd-.25),(1.,zd-.32),(W*.84,zd-.32)],(206,206,212)); line(B,[(W*.82,zd),(W*.82,zl+.24),(0,zl+.24)],cut,.014); poly(B,[(0,zd-.10),(.13,zd-.10),(.13,zd-.17),(0,zd-.17)],TRIM); line(B,[(.10,zd-.34),(W*.72,zd-.34)],(188,188,188),.22); poly(B,[(0,zl+.21),(1.,zl+.21),(1.,zl+.02),(0,zl+.02)],(96,96,98)); pz=zl+.18
    else: lamp(B,[(W*.44,zd-.09),(1.,zd-.05),(1.,zd-.22),(W*.48,zd-.21)],(160,14,12)); poly(B,[(W*.50,zd-.14),(W*.66,zd-.135),(W*.66,zd-.18),(W*.50,zd-.185)],(206,206,212)); line(B,[(W*.42,zd-.02),(W*.44,zd-.36),(0,zd-.37)],cut,.012); pz=zd-.12
    plate(B,pz,pz-.15,PL); poly(B,[(0,zl+.06),(1.,zl+.06),(1.,0),(0,0)],TRIM); lamp(B,[(W*.70,zl+.17),(W*.88,zl+.17),(W*.88,zl+.12),(W*.70,zl+.12)],(120,12,10))
    # ---------------- one wheel
    if name in WHEEL:
        cx,cy,r=[q*K for q in WHEEL[name]]; d.rectangle((cx-r-8,cy-r-8,cx+r+8,cy+r+8),fill=(15,15,15)); m.rectangle((cx-r-8,cy-r-8,cx+r+8,cy+r+8),fill=0); d.ellipse((cx-r*.98,cy-r*.98,cx+r*.98,cy+r*.98),fill=(150,151,154)); d.ellipse((cx-r*.90,cy-r*.90,cx+r*.90,cy+r*.90),fill=(17,17,18)); n=dict(sedan=5,suv=5,hatch=7,pickup=6)[name]
        d.ellipse((cx-r*.44,cy-r*.44,cx+r*.44,cy+r*.44),fill=(44,42,40))
        for i in range(n):
            for o in((-.13,.13) if name in('sedan','suv') else (0,)): a=i/n*math.tau+.3; d.line([(cx+math.cos(a+o*2.4)*r*.16,cy+math.sin(a+o*2.4)*r*.16),(cx+math.cos(a+o)*r*.94,cy+math.sin(a+o)*r*.94)],fill=(158,159,162),width=int(r*(.13 if o else .20)))
        d.ellipse((cx-r*.24,cy-r*.24,cx+r*.24,cy+r*.24),fill=(146,147,150)); d.ellipse((cx-r*.11,cy-r*.11,cx+r*.11,cy+r*.11),fill=(60,60,62))
    im=im.filter(ImageFilter.UnsharpMask(3,60,0)); im=im.resize((1024,512),Image.LANCZOS); ma=ma.resize((1024,512),Image.LANCZOS)
    for q in(im,ma): e=q.crop((874,0,875,512)).resize((14,512)); q.paste(e,(860,0)); e=q.crop((0,314,858,315)).resize((858,11)); q.paste(e,(0,303))      # carry the middle line on a little, so the seam down the middle of a car never shows
    return im,ma
if __name__=='__main__':
    A=Image.new('RGBA',(2048,1024)); 
    for n in ORDER:
        i,m=draw(CARS[n],n); a=np.asarray(m,np.float32)/255; i.putalpha(Image.fromarray((40+a*215).astype(np.uint8))); A.paste(i,TILE[n])      # never fully see-through, so no browser drops the colour under it
    A.save(OUT+'cars.webp',quality=84,alpha_quality=80,method=6,exact=True); print('cars',os.path.getsize(OUT+'cars.webp')//1024,'KB'); A.convert('RGB').save(HERE+'/../../work/cars.jpg',quality=88)
