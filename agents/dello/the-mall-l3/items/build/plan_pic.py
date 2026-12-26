# the violin maker's drawing, drawn again for a print: same outline as the workshop's violin, lettered with our own drawn handwriting (no typeface)
import sys,types; sys.dont_write_bytecode=True
mu=types.ModuleType('mathutils'); mu.__path__=[]; ge=types.ModuleType('mathutils.geometry'); ge.tessellate_polygon=None; mu.Vector=None; mu.geometry=ge; sys.modules.update({'mathutils':mu,'mathutils.geometry':ge})
sys.path.insert(0,'C:/Users/lilli/AI-Shared/agents/dello/hb-render/room'); import violin as V; sys.path.insert(0,'C:/Users/lilli/AI-Shared/agents/dello/defender/canal/build'); from art import *; import numpy as np; from PIL import Image,ImageDraw,ImageFilter
import art
art.G.update({'s':(.40,[[(.34,.46),(.22,.55),(.09,.44),(.16,.31),(.31,.20),(.27,.05),(.13,.02),(.04,.10)]]),'p':(.50,[[(.08,.54),(.09,.1),(.07,-.36)],[(.08,.38),(.22,.55),(.39,.44),(.39,.16),(.24,.02),(.09,.12)]]),'e':(.46,[[(.08,.28),(.26,.31),(.37,.40),(.25,.55),(.09,.40),(.09,.14),(.22,.02),(.42,.11)]]),
 'r':(.38,[[(.09,.54),(.10,.3),(.08,.02)],[(.09,.32),(.20,.50),(.34,.51)]]),'c':(.43,[[(.37,.46),(.24,.55),(.08,.38),(.09,.13),(.22,.02),(.40,.10)]]),'i':(.24,[[(.09,.54),(.08,.2),(.12,.03),(.21,.05)],[(.12,.78),(.13,.80),(.12,.77)]]),
 'g':(.50,[[(.40,.50),(.24,.56),(.08,.38),(.11,.12),(.25,.06),(.39,.24)],[(.41,.54),(.40,.0),(.33,-.30),(.17,-.36),(.06,-.25)]]),',':(.22,[[(.11,.05),(.11,-.04),(.05,-.15)]]),'3':(.50,[[(.09,.86),(.24,.95),(.38,.82),(.30,.58),(.18,.52)],[(.18,.52),(.38,.44),(.42,.20),(.26,.03),(.07,.11)]]),
 '5':(.50,[[(.42,.93),(.26,.93),(.13,.92)],[(.13,.92),(.12,.72),(.10,.55)],[(.10,.55),(.28,.60),(.42,.42),(.38,.12),(.21,.02),(.06,.10)]]),'6':(.50,[[(.38,.95),(.18,.72),(.08,.34),(.16,.05),(.33,.05),(.41,.26),(.28,.45),(.10,.30)]])})
W2,H2=1454,2048; Z=2; n1=noise(H2,W2,420,61,4); n2=noise(H2,W2,5,62,2); pap=.82+(n1-.5)*.09+(n2-.5)*.03; im=Image.fromarray((np.clip(np.stack([pap,pap*.945,pap*.80],2),0,1)*255).astype(np.uint8)).resize((W2*Z,H2*Z),Image.LANCZOS); dr=ImageDraw.Draw(im); k=4.55; cx,by=560,1890; ink=(74,66,60); red=(140,62,50)
def ln(p,w=3,c=ink):
    p=[(a*Z,b*Z) for a,b in p]; dr.line(p,fill=c,width=max(1,round(w*Z)),joint='curve')
def say(x,y,t,h,c=ink,s=3): hand(im,(int(x*Z),int(y*Z)),t,int(h*Z),c,w=.075,seed=s)
O=V.outline(); pt=lambda x,y:(cx+x*1000*k,by-y*1000*k-20)
for x,y,rr in((cx+330,430,150),(cx-420,1700,90)):
    for q in(0,1): dr.arc([(x-rr-q*9)*Z,(y-rr-q*9)*Z,(x+rr+q*9)*Z,(y+rr+q*9)*Z],200,295,fill=(170,158,140),width=2)
for gr,w,c in((-.0072,1,(150,138,122)),(-.0044,1.8,(120,108,96)),(0,3.6,ink)): o=V.outline(gr); o=o[np.array([np.hypot(*(O-q).T).min()>=-gr*.93 for q in o])]; o=np.vstack([o,o[:1]]); ln([pt(*q) for q in o],w,c)
ln([pt(0,-.006),pt(0,.364)],1,red)
for y,t in((.0808,'208'),(.1985,'110'),(.160,'stop 195'),(.2895,'167')): w=float(V.width(np.array([y]))[0]); ln([pt(-w,y),pt(w,y)],1,red); say(pt(.010,y)[0],pt(0,y)[1]-12,t,34 if len(t)<4 else 23,red,len(t)+3)
c=V.spline(V.FH,9)/1000
for s in(1,-1): ln([pt(x*s,y) for x,y in c],6.4)
sx=1235; e=sx+30*k*.62
for xx in(sx,e): ln([(xx,pt(0,0)[1]),(xx,pt(0,.3555)[1])],2.6)
ys=np.linspace(0,.3555,120)
for s,b in((-1,sx),(1,e)): ln([(b+s*float(V.arch(np.array([0.]),np.array([y]))[0])*1000*k*.9,pt(0,y)[1]) for y in ys],2.6)
ln([(1090,pt(0,0)[1]),(1090,pt(0,.3555)[1])],1,red); [ln([(1078,y),(1102,y)],1,red) for y in(pt(0,0)[1],pt(0,.3555)[1])]; say(1004,1070,'355',36,red,5)
say(92,142,'No. 41',60,ink,7); say(94,212,'top plate, arching 15.5',34,ink,9)
im=im.filter(ImageFilter.GaussianBlur(.9)); a=np.asarray(im,np.float32)/255; st=np.asarray(Image.fromarray((np.clip((noise(H2,W2,380,66,4)-.66)*4,0,1)*255).astype(np.uint8)).resize(im.size),np.float32)/255; a=a*(1-st[...,None]*np.array([.06,.11,.19])); Image.fromarray((np.clip(a,0,1)*255).astype(np.uint8)).save(sys.argv[1],quality=95); print('ok',im.size)
