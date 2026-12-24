# the arcade's carpet: glow-colored shapes on dark purple, repeats cleanly (one square is 2.6 metres)
import math,random; from PIL import Image,ImageDraw,ImageFilter; import numpy as np
N=1024; S=3; M=N*S; R=random.Random(11); im=Image.new('RGB',(M,M),(38,27,74)); d=ImageDraw.Draw(im); C=[(255,92,160),(255,150,40),(64,214,196),(250,214,72),(120,120,255),(236,232,220)]; put=[]
def spot(r):
    for _ in range(900):
        x,y=R.random()*M,R.random()*M
        if all(math.hypot(min(abs(x-a),M-abs(x-a)),min(abs(y-b),M-abs(y-b)))>r+q for a,b,q in put): put.append((x,y,r)); return x,y
def everywhere(f):
    for ox in(-M,0,M):
        for oy in(-M,0,M): f(ox,oy)
def line(P,w,c,ox,oy): Q=[(x+ox,y+oy) for x,y in P]; d.line(Q,fill=c,width=w,joint='curve'); [d.ellipse((x-w/2,y-w/2,x+w/2,y+w/2),fill=c) for x,y in(Q[0],Q[-1])]
kinds=['zig']*7+['tri']*8+['ring']*8+['wave']*7+['tri2']*5+['dot']*46+['dash']*34
for k in kinds:
    r={'zig':190,'tri':130,'ring':120,'wave':200,'tri2':150,'dot':34,'dash':52}[k]; p=spot(r)
    if not p: continue
    x,y=p; a=R.random()*6.28; c=R.choice(C); ca,sa=math.cos(a),math.sin(a); T=lambda u,v:(x+u*ca-v*sa,y+u*sa+v*ca)
    if k=='zig': P=[T(-150+i*60,(-1)**i*48) for i in range(6)]; everywhere(lambda o,q:line(P,24,c,o,q))
    elif k=='wave': P=[T(-160+i*8,46*math.sin(i*.42)) for i in range(41)]; everywhere(lambda o,q:line(P,22,c,o,q))
    elif k=='tri': P=[T(100*math.cos(t),100*math.sin(t)) for t in(0,2.094,4.189,6.283,8.4)]; everywhere(lambda o,q:line(P[:4],20,c,o,q))
    elif k=='tri2': P=[T(118*math.cos(t),118*math.sin(t)) for t in(0,2.094,4.189)]; c2=R.choice(C); P2=[T(34+46*math.cos(t),46*math.sin(t)) for t in(0,2.094,4.189)]; everywhere(lambda o,q:(d.polygon([(u+o,v+q) for u,v in P],fill=c),d.polygon([(u-20*ca+o-14*ca,v-20*sa+q-14*sa) for u,v in P2],fill=(38,27,74))))
    elif k=='ring': c2=R.choice(C); everywhere(lambda o,q:(d.ellipse((x-88+o,y-88+q,x+88+o,y+88+q),fill=c),d.ellipse((x-58+o,y-58+q,x+58+o,y+58+q),fill=(38,27,74)),d.ellipse((x-26+o,y-26+q,x+26+o,y+26+q),fill=c2)))
    elif k=='dot': everywhere(lambda o,q:d.ellipse((x-13+o,y-13+q,x+13+o,y+13+q),fill=c))
    else: P=[T(-32,0),T(32,0)]; everywhere(lambda o,q:line(P,15,c,o,q))
a=np.asarray(im.resize((N,N),Image.LANCZOS)).astype(float)/255; rs=np.random.RandomState(3); g=rs.rand(N,N); g=(g+np.roll(g,1,0)+np.roll(g,1,1)+np.roll(g,-1,0))/4; tuft=.86+.10*np.sin(np.arange(N)/N*6.283*128)[:,None]*np.sin(np.arange(N)/N*6.283*128)[None]; a=a*(.62+.62*g)[...,None]*tuft[...,None]
Image.fromarray((np.clip(a,0,1)*255+.5).astype(np.uint8)).save('../site/mall/assets/tex/funcarpet.webp',quality=80,method=6); Image.open('../site/mall/assets/tex/funcarpet.webp').save('shots_tmp/carpet.png'); l=a**2.2; print('mean linear',l.mean((0,1)).round(3),len(put))
