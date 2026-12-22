# The drying yard. Green boards sit in the wind under roofs, then go into the kiln. Truck lane at y 9.
def pile(x,y,n=3,lv=2,top=True,tint=(1.02,.88,.64),grey=0):
    t=tuple(a*(1-grey)+b*grey for a,b in zip(tint,(.80,.78,.74)))
    for i in range(n):
        B.tex('block',(1.5,1.5,1.5)); [B.box(x+q,y+(i-(n-1)/2)*1.5,0,.3,1.15,.40) for q in (-1.25,0,1.25)]
        for k in range(lv): B.tex('roughwood',(1.1,1,.85)); [B.box(x+q,y+(i-(n-1)/2)*1.5,.40+k*1.26,.10,1.1,.10) for q in (-1.25,0,1.25)]; boards(x,y+(i-(n-1)/2)*1.5,.50+k*1.26,3.0,1.1,1.13,stick=True,tint=t)
    if top: B.tex('iron',(.9,.92,.92)); z=.44+lv*1.26+.10; q=[(x-1.85,y-n*.75-.35,z),(x+1.85,y-n*.75-.35,z),(x+1.85,y+n*.75+.35,z+.32),(x-1.85,y+n*.75+.35,z+.32)]; B.poly(q,toward=(x,y,99)); B.poly([(a,b,c-.02) for a,b,c in q],toward=(x,y,-99))
    solid(x,y,3.3,n*1.5)
# open sheds: posts, a roof, wind right through
for y0 in (22,37,52):
    steel_shed(381,y0,417,y0+9,4.3,1.2,6,col=(.30,.31,.32))
    for i,x in enumerate((384,390,396,402,408,414)):
        if (y0,x) in((22,408),(22,414)): continue
        [boards(x,y0+2.2+j*2.3,.5+k*1.26,3.0,1.1,1.13,stick=True,tint=(1.02,.88,.64) if (i+j)%3 else (.84,.80,.72)) for j in range(3) for k in range(2)]; B.tex('block',(1.5,1.5,1.5)); [B.box(x+q,y0+4.5,0,.3,6.6,.42) for q in (-1.25,0,1.25)]; solid(x,y0+4.5,3.2,7)
B.tex('block',(1.5,1.5,1.5)); [B.box(x+q,24.2,0,.3,1.2,.42) for x in (408,414) for q in (-1.25,0,1.25)]      # where the followed pack sits
[pile(x,y,3,2,True,grey=g) for x,y,g in ((424,48,.6),(424,55,.2),(431,52,.8),(438,52,.4),(445,52,.1),(431,60,.5),(438,60,.7),(445,60,.3),(452,56,.5))]
# the kilns: four insulated rooms, big doors, vents along the roof, fans inside
K0,KW,KD=430.,6.6,9.
for i in range(5): B.set((.70,.71,.70),.4,1); B.box(K0+i*KW,30.5,0,.24,KD,5.0)
B.box(K0+2*KW,35.0,0,4*KW+.24,.24,5.0); B.box(K0+2*KW,30.5,5.0,4*KW+.6,KD+.6,.30,.03); slab(K0-.5,18,K0+4*KW+.5,36,'concrete',.05)
for i in range(4):
    x=K0+(i+.5)*KW; solid(K0+i*KW,30.5,.4,KD); B.set((.70,.71,.70),.4,1); B.box(x,26.12,4.2,KW-.24,.24,.8)
    if i!=1:
        B.set((.80,.81,.80),.35); B.box(x,25.95,.08,KW-.4,.14,4.15,.02); B.set((.45,.47,.48),.4,1); [B.box(x+q,25.86,.1,.10,.05,4.1) for q in (-2.6,-1.3,0,1.3,2.6)]; [B.box(x,25.86,z,KW-.6,.05,.10) for z in (.7,2.1,3.5)]; solid(x,26,KW,.4)
    else:
                [boards(x+a,32.4-j*1.35,.35+k*1.26,3.0,1.1,1.13,stick=True) for a in (-1.6,1.6) for j in range(1) for k in range(2)]; B.set((.35,.36,.37),.4,1); [(B.lathe([(.42,-.1),(.50,-.1),(.50,.1),(.42,.1)],x+q,33.2,3.9,16,'y'),[B.box(x+q,33.2,3.9-.02,.7,.03,.09) for _ in (0,)]) for q in (-2.2,-.7,.8,2.3)]; lamp(x,30,4.8,1.2,.4,120); INSIDE.append([K0+KW,26,K0+2*KW,35,.5])
    B.set((.50,.52,.53),.4,1); [(B.box(x+q,y,5.3,.55,.55,.35,.02),B.box(x+q,y,5.72,.70,.70,.05)) for q in (-2.1,-.7,.7,2.1) for y in (28,33)]
    sign(x,25.8 if i!=1 else 25.95,4.75,1.6,.42,'KILN %d'%(i+1),0,False,'#7a1d12',frame=False)
# boiler house: burns the mill's own sawdust and bark, makes the kiln's heat and steam
B.tex('block',(4.2,4.0,3.6)); B.box(461.2,31,0,6,8,4.2,.0); B.tex('iron',(.55,.6,.62)); B.box(461.2,31,4.2,6.6,8.6,.16); B.set((.40,.41,.42),.4,1); B.cyl((462.4,32,4.2),(462.4,32,11.5),.32,seg=16); B.set((.20,.21,.22),.5); B.box(460,26.96,.05,1.2,.06,2.2); B.box(462.6,26.96,.05,2.0,.05,2.6); solid(461.2,31,6.2,8.2); sign(461.2,26.9,3.5,2.8,.5,'BOILER',0,False,'#7a1d12',frame=False)
B.set((.75,.76,.77),.3,1); [B.cyl((458.3,y,3.2),(456.6,y,3.2),.10,seg=10) for y in (29,30)]; B.cyl((456.7,29,3.2),(456.7,29,5.45),.10,seg=10); B.cyl((456.7,29,5.45),(430,29.4,5.45),.10,seg=10)
B.set((.12,.12,.13),.5); B.box(456.9,25.9,.9,.7,.3,1.0,.03); B.set((.15,.6,.35),.2); B.box(456.9,25.74,1.35,.44,.02,.3)       # control panel
sign(379.5,4.9,2.4,3.2,1.5,'DUBOIS DRY KILN|Air dried, then kiln dried',0,True,'#5b1a10','#f4e9d2'); sign(404,20.9,1.7,2.0,.7,'GREEN - WHITE OAK',0,True,'#efe9d6','#222'); [cone(x,12.4) for x in (400.5,428.5)]
[pole(x,-9.5) for x in (372,410,448,486)]; wires([(334,-9.5),(372,-9.5),(410,-9.5),(448,-9.5),(486,-9.5)]); fence([(376,66),(410,69),(450,69),(470,60)])
ok=lambda x,y: not(372<x<472 and -9<y<72); forest(350,7,494,91,90,ok); forest(350,-76,494,-8,120,lambda x,y: y<-16 or not 372<x<472)
def GROUND():
    global R,M,S,F
    F[:]=1-rect(370,-30,474,72,8); R=np.maximum(R,rect(377,3,468,66,4)); M=np.maximum(M,path([(412,12),(412,20),(424,20),(440,20)],2.2)*.5); R*=1-M*.4; S=np.clip((fbm(PX,PY,16,9)-.48)*5,0,1)*np.clip((fbm(PX,PY,3,12)-.30)*3,0,1)*.85
