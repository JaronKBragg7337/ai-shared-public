# The Road: surface photos (Poly Haven, CC0, already on this machine) -> small webp for phones, plus the pictures we draw ourselves.
import os, sys, math, numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
P='C:/Users/lilli/Projects/'; T='C:/Users/lilli/AI-Shared/agents/dello/the-road/site/road/assets/tex/'
S={ # name: (folder, base, size, has normal, tint, saturation)
 'bark':('turkey-work/polyhaven/bark_brown_02/bark_brown_02','jpg',512,1),
 'leaves':('turkey-work/polyhaven/brown_mud_leaves_01/brown_mud_leaves_01','jpg',1024,1),
 'mud':('race-team/game/assets/src/tex/brown_mud_02/brown_mud_02','jpg',512,1),
 'gravel':('turkey-work/polyhaven/gravelly_sand/gravelly_sand','jpg',512,1),
 'asphalt':('turkey-work/polyhaven/asphalt_02/asphalt_02','jpg',512,1),
 'grass':('race-team/game/assets/src/tex/withered_grass/withered_grass','jpg',512,0),
 'iron':('race-team/game/assets/src/tex/corrugated_iron/corrugated_iron','jpg',512,1),
 'plank':('turkey-work/polyhaven/wood_plank_wall/wood_plank_wall','jpg',512,1),
 'concrete':('race-team/game/assets/src/tex/concrete_floor_worn_001/concrete_floor_worn_001','jpg',1024,1),
 'precast':('race-team/game/assets/src/tex/precast_concrete_wall/precast_concrete_wall','jpg',512,0),
 'rust':('turkey-work/polyhaven/rusty_metal_02/rusty_metal_02','jpg',512,0),
 'brick':('cafe-sonnet/build/tex/red_brick_03','x',512,1),
 'oak':('cafe-sonnet/build/tex/white_oak_veneer','x',1024,1),
 'parquet':('cafe-sonnet/build/tex/herringbone_parquet','x',512,1),
 'roughwood':('kingdom/game/assets/src/tex/rough_wood/rough_wood','jpg',512,1),
 'block':('race-team/game/assets/src/tex/concrete_block_wall/concrete_block_wall','jpg',512,1),
}
def find(b,k):
    for s in ('_1k.jpg','.jpg','.webp','_2k.jpg'):
        if os.path.exists(P+b+k+s): return P+b+k+s
    raise SystemExit('missing '+b+k)
tot=0
for n,(b,_,sz,nor) in S.items():
    im=Image.open(find(b,'_diff')).convert('RGB').resize((sz,sz),Image.LANCZOS); im.save(T+n+'.webp',quality=80); tot+=os.path.getsize(T+n+'.webp')
    if nor: im=Image.open(find(b,'_nor_gl')).convert('RGB').resize((512,512),Image.LANCZOS); im.save(T+n+'_n.webp',quality=82); tot+=os.path.getsize(T+n+'_n.webp')
    a=np.asarray(Image.open(T+n+'.webp').convert('RGB')).astype(float)/255; print(n,'mean',np.round(a.mean((0,1)),2))
# ---- the end of a white oak log: ~110 growth rings, medullary rays, dark heart, pale sapwood, a drying check
def noise(n,oct,seed):
    r=np.random.default_rng(seed); out=np.zeros((n,n)); amp=1
    for o in range(oct):
        k=4*2**o; g=r.random((k,k)); g=np.pad(g,((0,1),(0,1)),mode='wrap'); im=Image.fromarray((g*255).astype(np.uint8)).resize((n,n),Image.BICUBIC); out+=np.asarray(im)/255.*amp; amp*=.5
    return out/out.max()
n=512; y,x=np.mgrid[0:n,0:n]/(n-1)*2-1; a=np.arctan2(y,x); r=np.hypot(x,y)*(1+.035*np.cos(a*3+1)+.02*np.cos(a*5)); nz=noise(n,4,3)
R=r**.85*110+nz*5; ring=(R%1.0); early=np.clip(1-ring*3.2,0,1)
heart=np.array([.60,.43,.27]); sap=np.array([.80,.68,.50]); w=np.clip((r-.80)/.05,0,1)[...,None]; c=heart*(1-w)+sap*w
c=c*(1-.30*early[...,None])*(.86+.28*noise(n,6,9)[...,None]); rays=(np.sin(a*170+nz*8)>.94)*(r>.12); c=c*(1+.12*rays[...,None])
chk=np.abs(((a-.7+np.pi)%(2*np.pi))-np.pi)<.014*(1.1-r); c[(chk)&(r<.72)]*=.35
saw=.5+.5*np.sin((x*.94+y*.34)*150+nz*6); c*=(.95+.07*saw[...,None]); c[r>.955]=np.array([.20,.15,.11])*(.7+.5*nz[r>.955][:,None])
Image.fromarray((np.clip(c,0,1)*255).astype(np.uint8)).save(T+'logend.webp',quality=86)
# ---- twigs: a spray of bare branches on nothing (for the winter crowns)
W=512; im=Image.new('L',(W*2,W*2),0); d=ImageDraw.Draw(im); rng=np.random.default_rng(5)
def twig(px,py,ang,l,wd,k):
    if k==0 or l<10: return
    q=(px,py)
    for i in range(6):
        ang+=rng.normal(0,.09); nx=q[0]+math.cos(ang)*l/6; ny=q[1]+math.sin(ang)*l/6; d.line([q,(nx,ny)],fill=255,width=max(2,int(wd*(1-i*.08)))); 
        if i>0 and rng.random()<.80: twig(nx,ny,ang+rng.choice([-1,1])*rng.uniform(.45,.95),l*rng.uniform(.36,.60),wd*.55,k-1)
        q=(nx,ny)
twig(W,2*W-6,-math.pi/2,2*W*.90,13,5)
im=im.resize((W,W),Image.LANCZOS); rgb=np.zeros((W,W,4),np.uint8); rgb[...,:3]=(74,62,54); rgb[...,3]=np.clip(np.asarray(im)*1.35,0,255); Image.fromarray(rgb).save(T+'twigs.webp',quality=88,exact=True)
# ---- oak leaves that hang on through winter (young white oak and beech keep them)
im=Image.new('RGBA',(W*2,W*2),(92,58,34,0)); d=ImageDraw.Draw(im)
for i in range(120):
    cx,cy=rng.normal(W,W*.36),rng.normal(W,W*.36); L=rng.uniform(70,120); th=rng.uniform(0,6.28); pts=[]
    for s in np.linspace(0,2*np.pi,40): rr=(.30+.10*math.cos(7*s)); pts.append((cx+L*(math.cos(s)*.55*math.cos(th)-math.sin(s)*rr*math.sin(th)),cy+L*(math.cos(s)*.55*math.sin(th)+math.sin(s)*rr*math.cos(th))))
    k=rng.uniform(.75,1.35); d.polygon(pts,fill=(int(128*k),int(82*k),int(48*k),255)); d.line([(cx-L*.55*math.cos(th),cy-L*.55*math.sin(th)),(cx+L*.55*math.cos(th),cy+L*.55*math.sin(th))],fill=(int(90*k),int(56*k),32,255),width=4)
im.resize((256,256),Image.LANCZOS).save(T+'oakleaf.webp',quality=85)
Image.fromarray((noise(512,7,21)*255).astype(np.uint8)).convert('L').save(T+'noise.webp',quality=80)
print('photos KB',tot//1024,'all KB',sum(os.path.getsize(T+f) for f in os.listdir(T))//1024)
