# pictures for the Canal Street items: coin trays, cards, plates, the evidence label, signs. Our own drawing code; letters Barlow and Nunito (OFL)
import sys; sys.dont_write_bytecode=True; sys.path.insert(0,'C:/Users/lilli/AI-Shared/agents/dello/defender/canal/build'); import exhibits as E; from art import *; import numpy as np; from PIL import Image,ImageDraw,ImageFilter
T=sys.argv[1]+'/'; rng=np.random.default_rng(4)
SR={'coin_a':(Image.open(T+'coin_a.png').convert('RGB'),Image.open(T+'coin_a_n.png').convert('RGB')),'coin_b':(Image.open(T+'coin_b.png').convert('RGB'),Image.open(T+'coin_b_n.png').convert('RGB'))}
TINT={'silver':(1.06,1.05,1.0),'gold':(1.16,.86,.36),'copper':(.96,.56,.36),'bronze':(.80,.60,.40)}
def lit(face,tint,rot,px):
    c,n=(np.asarray(q.rotate(rot,resample=Image.BICUBIC),float)/255 for q in SR[face]); n=n*2-1; a=math.radians(rot); nx,ny=n[...,0]*math.cos(a)-n[...,1]*math.sin(a),n[...,0]*math.sin(a)+n[...,1]*math.cos(a); L=np.array([-.45,.55,.70]); L/=np.linalg.norm(L); s=np.clip(nx*L[0]+ny*L[1]+n[...,2]*L[2],0,1); s=.42+.80*s+.55*np.clip((s-.80)/.2,0,1)**2; c=c*s[...,None]*np.array(TINT[tint]); return pic(np.clip(c,0,1)*255).resize((px,px),Image.LANCZOS)
W,H=1808,1240; K=W/.344; NX,NY=6,4
def tray(name,spec,empty=()):
    """velvet with 24 round beds, a coin in each. spec(i,j) -> radius in metres, metal, face"""
    n=noise(H,W,5,8,2); n2=noise(H,W,130,9,3); v=np.array([112,22,34])[None,None]*(.86+.16*n+.18*(n2-.5))[...,None]; im=pic(v); SS=1
    mk=Image.new('L',(W,H)); d=ImageDraw.Draw(mk); C=[]
    for j in range(NY):
        for i in range(NX): x,y=(i+.5)*W/NX,(j+.5)*H/NY; C.append((i,j,x,y)); r=.0232*K; d.ellipse((x-r,y-r,x+r,y+r),fill=255)
    m=np.asarray(mk,float)/255; up=np.asarray(Image.fromarray((m*255).astype(np.uint8)).transform((W,H),Image.AFFINE,(1,0,-9,0,1,-9)).filter(ImageFilter.GaussianBlur(9)),float)/255; edge=np.asarray(mk.filter(ImageFilter.GaussianBlur(5)),float)/255
    a=np.asarray(im,float); a*=(1-.34*m)[...,None]; a*=(1-.55*m*(1-up))[...,None]; rim=np.clip(edge*(1-m)*4*.5,0,1); a*=(1+.55*rim)[...,None]; im=pic(a); sh=Image.new('L',(W,H)); d=ImageDraw.Draw(sh); P=[]
    for i,j,x,y in C:
        if (i,j) in empty: continue
        r,met,face=spec(i,j); x+=rng.uniform(-2.5,2.5); y+=rng.uniform(-2.5,2.5); P.append((x,y,r,met,face)); q=r*K; d.ellipse((x-q+7,y-q+9,x+q+7,y+q+9),fill=215)
    im=Image.composite(Image.new('RGB',(W,H),(20,4,8)),im,sh.filter(ImageFilter.GaussianBlur(7)))
    for x,y,r,met,face in P:
        q=int(round(r*K)); c=lit(face,met,rng.uniform(-28,28),int(2*q*1.0/.9466)); w=c.width; k=Image.new('L',(w*2,w*2)); ImageDraw.Draw(k).ellipse(((w-q)*1.,(w-q)*1.,(w+q)*1.,(w+q)*1.),fill=0); k=Image.new('L',(w*3,w*3)); ImageDraw.Draw(k).ellipse((w*1.5-q*3,w*1.5-q*3,w*1.5+q*3,w*1.5+q*3),fill=255); im.paste(c,(int(x-w/2),int(y-w/2)),k.resize((w,w),Image.LANCZOS))
    im.save(T+name+'.png'); json.dump([[round(x/W,5),round(1-y/H,5),r] for x,y,r,_,_ in P],open(T+name+'.json','w'))
import json
f=lambda i,j,k:'coin_a' if (i*3+j*5+k)%3 else 'coin_b'
tray('tray_silver',lambda i,j:(.0190,'silver',f(i,j,1)),empty=((4,1),))
tray('tray_gold',lambda i,j:(.0136 if j<2 else .0170,'gold',f(i,j,0)))
tray('tray_copper',lambda i,j:((.0148,.0122,.0138,.0110)[j],'copper' if (i+j)%3 else 'bronze',f(i,j,2)))
# little cards that say what is in each tray
S=Image.new('RGB',(900,900),(244,239,226))
for k,(a,b) in enumerate((('SILVER DOLLARS','the big ones'),('GOLD PIECES','ask to hold one'),('OLD COPPER','smooth from pockets'))):
    c=E.paper(900,300,(246,240,226),20+k,4); d=ImageDraw.Draw(c); d.rectangle((14,14,885,285),outline=(150,112,52),width=5); text(d,(450,118),a,104,(40,30,26),track=.05); text(d,(450,214),b,58,(120,44,40),'n'); S.paste(c,(0,k*300))
S.save(T+'cards.png')
def plate(name,s,w,h,px,bg=(196,150,72),ink=(42,26,10)):
    n=noise(h,w,40,3,3); a=np.array(bg)[None,None]*(.90+.16*n+.05*np.sin(np.arange(h)*1.7)[:,None])[...,None]; im=pic(a); d=ImageDraw.Draw(im); d.rectangle((9,9,w-10,h-10),outline=ink,width=4); text(d,(w/2,h/2),s,px,ink,'b',track=.12); im.save(T+name+'.png')
plate('plate_harlow','HARLOW COINS',1200,200,112)
# the evidence label and the red seal
lab=E.paper(1280,660,(250,249,244),9,2).resize((1280,660)); d=ImageDraw.Draw(lab); ink=(28,30,36); d.rectangle((0,0,1280,128),fill=(176,34,30)); text(d,(640,66),'EVIDENCE',112,(255,250,240),track=.12); text(d,(48,184),'HARLAN COUNTY',60,ink,anchor='lm',track=.03)
for i,t in enumerate(('ITEM','FOUND','SEALED BY')): y=300+i*116; text(d,(48,y),t,50,(90,92,98),anchor='lm'); d.line((300,y+30,1232,y+30),fill=(120,122,128),width=4)
text(d,(316,296),'Coin in a card holder',62,(28,34,84),'n',anchor='lm'); scribble(lab,(340,428),300,72,(28,34,84),4); scribble(lab,(340,544),380,80,(28,34,84),8); lab.save(T+'ev_label.png')
s=Image.new('RGB',(1680,150),(186,40,34)); d=ImageDraw.Draw(s); text(d,(840,75),'SEALED  EVIDENCE  SEALED',112,(255,244,232),track=.10); s.save(T+'ev_seal.png')
# street signs
s=Image.new('RGB',(1600,400),(238,234,224)); a=np.asarray(s,float)*(.93+.10*noise(400,1600,160,5,4))[...,None]; s=pic(a); d=ImageDraw.Draw(s); d.rounded_rectangle((16,16,1583,383),30,outline=(26,26,28),width=12); text(d,(800,204),'ROAD CLOSED',250,(26,26,28),track=.04); s.save(T+'road_closed.png')
s=Image.new('RGB',(800,560),(240,236,226)); d=ImageDraw.Draw(s); d.rectangle((14,14,785,545),outline=(24,40,86),width=8); text(d,(400,130),'LETTERS',150,(24,40,86),track=.08); d.line((80,230,720,230),fill=(24,40,86),width=5); text(d,(400,320),'Picked up every day',74,(40,42,48),'n'); text(d,(400,430),'at 5 in the evening',74,(40,42,48),'n'); s.save(T+'letters.png')
# velvet for the case floor, cloth for the lamp shade
n=noise(512,512,4,8,2); n2=noise(512,512,90,9,3); pic(np.array([120,24,37])[None,None]*(.88+.14*n+.14*(n2-.5))[...,None]).save(T+'velvet.png')
y,x=np.mgrid[:512,:512]; w=.93+.05*np.sin(x*math.tau/6.4)+.05*np.sin(y*math.tau/6.4); pic(np.array([236,214,176])[None,None]*(w+.05*(noise(512,512,40,4,3)-.5))[...,None]).save(T+'linen_shade.png')
print('pictures ok')
# the striped boards of the road barrier, a little worn; and the letter box's small plate is above
w,h=2300,200; y,x=np.mgrid[:h,:w]; s=((x+y*.62)/232)%2; e=np.clip((np.abs(((s+.5)%1)-.5)*232-0)/2.5,0,1); o=np.where((s<1)[...,None],np.array([214,88,20])[None,None],np.array([232,228,216])[None,None]).astype(float)
wn=noise(h,w,170,12,5); gr=noise(h,w,6,13,2)*.5+np.repeat(noise(h,1,4,14,2),w,1)*.5; o*=(.90+.16*wn)[...,None]; ch=np.clip((noise(h,w,46,15,5)-.665)*14,0,1)*np.clip((gr-.40)*6,0,1); ed=np.clip(1-np.minimum(np.minimum(y,h-1-y)/9,np.minimum(x,w-1-x)/12),0,1)*np.clip((noise(h,w,30,16,4)-.42)*6,0,1); m=np.clip(ch+ed,0,1)[...,None]; o=o*(1-m)+np.array([150,122,88])[None,None]*(.8+.3*gr)[...,None]*m; pic(np.clip(o,0,255)).filter(ImageFilter.GaussianBlur(.6)).save(T+'stripes.png'); print('stripes ok')
# the bandstand: painted boards round its foot, and a plank floor
w,h=1400,300; y,x=np.mgrid[:h,:w]; bw=w/17; k=(x/bw).astype(int); g=(x/bw)%1; rb=np.random.default_rng(6).uniform(.93,1.03,18)[k]; a=np.array([226,221,206])[None,None]*(rb*(.95+.08*noise(h,w,40,21,4)))[...,None]; gap=np.clip(1-np.minimum(g,1-g)*bw/3.2,0,1); hi=np.clip(1-np.abs(g*bw-6)/3,0,1); a=a*(1-.72*gap)[...,None]*(1+.05*hi)[...,None]; dirt=np.clip((y-h*.72)/(h*.28),0,1)*noise(h,w,60,22,4); a*=(1-.25*dirt)[...,None]; pic(np.clip(a,0,255)).save(T+'skirt.png')
n_=2048; y,x=np.mgrid[:n_,:n_]; bw=n_/46; k=(y/bw).astype(int); g=(y/bw)%1; r=np.random.default_rng(8); base=r.uniform(.82,1.10,47)[k]; gr=noise(n_,n_//8,5,23,3); gr=np.repeat(gr,8,1)[:n_,:n_]*.6+noise(n_,n_,120,24,4)*.4; a=np.array([142,122,98])[None,None]*(base*(.78+.42*gr))[...,None]; gap=np.clip(1-np.minimum(g,1-g)*bw/2.4,0,1); off=(r.uniform(0,1,47)[k]*n_).astype(int); j=np.clip(1-np.abs(((x+off)%int(n_*.62))-3)/2.5,0,1); a=a*(1-.70*np.maximum(gap,j*.8))[...,None]; pic(np.clip(a,0,255)).save(T+'deck.png'); print('bandstand pictures ok')
