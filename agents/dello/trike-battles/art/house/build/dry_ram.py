import dry, gear, house, numpy as np
from hk import *
Z=house.Z
def body():
    g=Geo('body')
    for k,mir in(('SK',1),('BK',1),('FR',0),('UARM',1),('FARM',1),('HANDC',1),('TH',1),('SHIN',1),('META',1)):
        P=Z[k].astype(float); P=P[::6,::5] if P.shape[0]>60 else P[::4,::4]
        P=np.concatenate([P,Z[k].astype(float)[-1:, ::5][:, :P.shape[1]]]) if False else P
        for s in((1,-1) if mir else (1,)):
            V=(P*A(s,1,1)).reshape(-1,3); m=P.shape[1]; F=[(i*m+j,(i+1)*m+j,(i+1)*m+j+1,i*m+j+1) for i in range(P.shape[0]-1) for j in range(m-1)]
            for q in(F,[f[::-1] for f in F]): g.add(V,q,'plain',[[(0,0),(.1,0),(.1,.1),(0,.1)]]*len(q),tint=(.75,.6,.3) if k not in('SK','BK') else (.6,.5,.35))
    for C,R,ss in((Z['HC'],Z['HR'],(1,-1)),(Z['NC'],Z['NR'],(1,))):
        for s in ss: g.sweep(C*A(s,1,1),circ(1.,10),mat='plain',scale=list(R),tint=(.8,.75,.6),cap=False)
    return g
if __name__=='__main__':
    G=gear.gear_all(); b=body(); from PIL import Image; W=Image.new('RGB',(1800,1000))
    for k in(1,2,3): dry.shot({'b':b,'r':G['ram%d@head'%k]},'x','',HERE+'/../out/a.jpg',size=(600,500),V_=((3.6,-9.4,4.6),(0,-4.8,3.2),52)); W.paste(Image.open(HERE+'/../out/a.jpg'),((k-1)*600,0))
    for i,(k,cam,to) in enumerate(((1,(5.2,3.6,1.8),(1.4,1.7,.9)),(2,(5.2,3.6,1.8),(1.4,1.7,.9)),(2,(5.4,-3.6,1.7),(1.5,-2.0,1.2)))): dry.shot({'b':b,**{n:G[n] for n in G if n.startswith('leg%d'%k)}},'x','',HERE+'/../out/a.jpg',size=(600,500),V_=(cam,to,46)); W.paste(Image.open(HERE+'/../out/a.jpg'),(i*600,500))
    W.save(HERE+'/../out/sheet1.jpg',quality=88)
