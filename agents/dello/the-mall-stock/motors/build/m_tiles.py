# draws our own surface tiles (plain numpy, nothing from outside): tread plate, hazard stripes, corrugated sheet, camouflage, burlap, canvas weave, scrap patchwork, control panel
import numpy as np, math, os
from PIL import Image, ImageDraw, ImageFilter
O=os.path.dirname(os.path.dirname(os.path.abspath(__file__))).replace('\\','/')+'/src/'; S=512; yy,xx=np.mgrid[0:S,0:S]/S; R=np.random.default_rng(5)
def fnoise(cells,octv=5,seed=0,gain=.55):
    r=np.random.default_rng(seed); a=np.zeros((S,S)); amp=1; tot=0
    for o in range(octv):
        n=cells*2**o
        if n>256: break
        g=r.random((n,n)); X=xx*n; Y=yy*n; x0=X.astype(int); y0=Y.astype(int); fx=X-x0; fy=Y-y0; fx=fx*fx*(3-2*fx); fy=fy*fy*(3-2*fy); G=lambda i,j:g[j%n,i%n]
        a+=amp*((G(x0,y0)*(1-fx)+G(x0+1,y0)*fx)*(1-fy)+(G(x0,y0+1)*(1-fx)+G(x0+1,y0+1)*fx)*fy); tot+=amp; amp*=gain
    return a/tot
def save(a,n):
    a=np.clip(a,0,1); a=np.stack([a]*3,2) if a.ndim==2 else a; Image.fromarray((a*255).astype(np.uint8)).save(O+n+'.png'); print(n,round(float(a.mean()),3))
# tread plate: short raised bars, turned one way then the other; shaded as if lit from the upper left. mid grey 0.5 = the flat plate
h=np.zeros((S,S)); n=8
for i in range(n):
    for j in range(n):
        cx,cy=(i+.5)/n,(j+.5)/n; a=math.radians(45 if (i+j)%2 else -45)
        for ox in (-1,0,1):
            for oy in (-1,0,1):
                dx,dy=xx-cx+ox,yy-cy+oy; u=dx*math.cos(a)+dy*math.sin(a); v=-dx*math.sin(a)+dy*math.cos(a); h=np.maximum(h,np.clip(1-((u/.055)**2+(v/.017)**2),0,1)**.5)
gx=np.roll(h,1,1)-np.roll(h,-1,1); gy=np.roll(h,1,0)-np.roll(h,-1,0); sh=np.clip((-gx-gy)*1.2,-.42,.5); save(.46+.16*(h>0)+sh+(.12*(fnoise(4,5,3)-.5)),'tread')
# hazard stripes
s=((xx+yy)*4)%1; e=np.clip((np.abs(s-.5)-.25)*60,-1,1)*.5+.5; w=fnoise(6,5,9); f=fnoise(24,4,11); chip=np.clip((f-.62)*14,0,1)*np.clip((w-.42)*5,0,1)
y=np.array([.80,.52,.045]); k=np.array([.045,.043,.04]); c=y[None,None]*(1-e[...,None])+k[None,None]*e[...,None]; c*=(.82+.36*w)[...,None]; c=c*(1-chip[...,None])+np.array([.20,.13,.09])*chip[...,None]; save(c,'hazard')
# corrugated sheet: 7 waves a tile, light one side dark the other
v=(xx*7)%1; b=.5+.24*np.sin(v*2*math.pi)+.10*np.sin(v*4*math.pi+.6); st=fnoise(3,5,21); save(b*(.86+.28*st),'corr')
# board seams / rivet plate: a plate line round each tile with rivets, neutral grey
p=np.full((S,S),.56); d=np.minimum.reduce([xx,1-xx,yy,1-yy]); p-=.30*np.clip(1-d*S/3,0,1); p+=.10*np.clip(1-np.abs(d*S-6)/3,0,1)
for i in range(8):
    for (cx,cy) in ((i/8+.0625,.035),(i/8+.0625,.965),(.035,i/8+.0625),(.965,i/8+.0625)):
        r=np.hypot(xx-cx,yy-cy)*S; p=np.where(r<6,.62+.20*((cx-xx)+(cy-yy))*S/8.5,np.where(r<8,p*.62,p))
save(p*(.86+.28*fnoise(4,5,31)),'plates')
# camouflage: four flat colours with soft borders
q=fnoise(3,4,41,.5); q2=fnoise(4,4,43,.5); C=[np.array(c) for c in ((.215,.225,.105),(.30,.255,.15),(.075,.090,.050),(.40,.37,.24))]; m=np.zeros((S,S,3))+C[0]; m[q>.53]=C[1]; m[q2>.57]=C[2]; m[(q<.40)&(q2<.47)]=C[3]; im=Image.fromarray((m*255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(1.2)); save(np.asarray(im)/255.*(.9+.2*fnoise(64,2,45))[...,None],'camo')
# burlap and canvas: crossing threads
def weave(n,name,k):
    a=np.sin(xx*n*math.pi*2); b=np.sin(yy*n*math.pi*2); t=(np.sign(np.sin(xx*n*math.pi)*np.sin(yy*n*math.pi))+1)/2; z=t*np.abs(np.sin(yy*n*math.pi))+(1-t)*np.abs(np.sin(xx*n*math.pi)); save((.58-k/2+k*z)*(.88+.24*fnoise(8,5,51))*(.94+.12*fnoise(100,1,53)),name)
weave(40,'burlap',.42); weave(72,'canvas',.22)
# scrap patchwork: overlapping sheets, each its own tone, neutral grey (the tint gives the colour)
im=Image.new('RGB',(S,S),(120,116,110)); D=ImageDraw.Draw(im); rr=np.random.default_rng(8)
for i in range(26):
    x,y0=rr.integers(-60,S),rr.integers(-60,S); w,h_=rr.integers(90,230),rr.integers(80,200); base=[(150,140,128),(120,98,82),(105,112,110),(142,120,96),(92,86,82),(128,132,124)][i%6]
    for ox in (-S,0,S):
        for oy in (-S,0,S):
            D.rectangle((x+ox+3,y0+oy+4,x+ox+w+3,y0+oy+h_+4),fill=(48,42,38)); D.rectangle((x+ox,y0+oy,x+ox+w,y0+oy+h_),fill=base,outline=(70,62,56))
            for t in np.linspace(.08,.92,5):
                for px,py in ((x+w*t,y0+6),(x+w*t,y0+h_-6)): D.ellipse((px+ox-2.5,py+oy-2.5,px+ox+2.5,py+oy+2.5),fill=(74,66,60),outline=(170,160,148))
save(np.asarray(im)/255.*(.80+.40*fnoise(5,6,61))[...,None],'patch')
# control panel: gauges, switches, lamps on dark steel
im=Image.new('RGB',(S,S),(58,62,62)); D=ImageDraw.Draw(im)
for j in range(4):
    for i in range(4):
        x,y0=i*128+64,j*128+64; k=(i*5+j*3)%5; D.rounded_rectangle((x-56,y0-56,x+56,y0+56),6,outline=(34,36,36),width=2)
        if k==0: D.ellipse((x-38,y0-38,x+38,y0+38),fill=(212,205,184),outline=(20,20,20),width=4); [D.line((x+30*math.cos(a),y0+30*math.sin(a),x+36*math.cos(a),y0+36*math.sin(a)),fill=(20,20,20),width=2) for a in np.linspace(math.pi*.8,math.pi*2.2,11)]; a=2.6+i+j; D.line((x,y0,x+28*math.cos(a),y0+28*math.sin(a)),fill=(170,30,20),width=4)
        elif k==1:
            for q in range(3): D.rectangle((x-42+q*32,y0-22,x-24+q*32,y0+24),fill=(24,24,24)); D.rectangle((x-39+q*32,y0-20,x-27+q*32,y0+2),fill=(170,170,165))
        elif k==2: [D.ellipse((x-36+q*28,y0-10,x-18+q*28,y0+8),fill=[(190,40,24),(214,150,30),(60,150,70)][q],outline=(18,18,18),width=3) for q in range(3)]
        elif k==3: D.rectangle((x-44,y0-28,x+44,y0+28),fill=(20,44,34),outline=(14,14,14),width=4); D.line([(x-40+q*8,y0+14*math.sin(q*1.3+i)) for q in range(11)],fill=(90,220,140),width=2)
        else: [D.line((x-42,y0-30+q*12,x+42,y0-30+q*12),fill=(22,24,24),width=5) for q in range(6)]
save(np.asarray(im)/255.*(.86+.24*fnoise(5,5,71))[...,None],'panel')
