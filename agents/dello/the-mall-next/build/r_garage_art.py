# Label pictures, and the tyre's own pictures, for r_garage.py. All drawn here from nothing, our own names only.   MALL_TMP=... python r_garage_art.py
import sys; from n_art import *
class ndi:
    @staticmethod
    def gaussian_filter(a,s,mode=None):
        """a soft blur that wraps left to right (a tyre is a loop) and mirrors top to bottom"""
        s=s if hasattr(s,'__len__') else (s,s); a=np.asarray(a,np.float32); h,w=a.shape
        if s[1]>0: f=np.fft.rfftfreq(w); a=np.fft.irfft(np.fft.rfft(a,axis=1)*np.exp(-2*(math.pi*f*s[1])**2)[None],n=w,axis=1).astype(np.float32)
        if s[0]>0: b=np.concatenate([a,a[::-1]],0); f=np.fft.rfftfreq(2*h); a=np.fft.irfft(np.fft.rfft(b,axis=0)*np.exp(-2*(math.pi*f*s[0])**2)[:,None],n=2*h,axis=0)[:h].astype(np.float32)
        return a
RED,YEL,BLK=(178,30,24),(226,168,26),(30,30,33)
def fuel():
    # front label, 180 x 200 mm
    W,H=1620,1800; im=Image.new('RGB',(W,H),(238,229,208)); d=ImageDraw.Draw(im); d.rectangle((0,0,W,H*.565),fill=INK); sunset(d,W/2,H*.565,430,(238,132,48),INK,6); d.rectangle((0,H*.565,W,H*.565+20),fill=ORANGE)
    text(d,(W/2,170),'LAST LIGHT',262,CREAM,track=.045); text(d,(W/2,345),'GARAGE',92,(238,132,48),track=.60); text(d,(90,H*.675),'RACE FUEL',246,INK,anchor='lm',track=.02); text(d,(90,H*.785),'30 LITRES',128,ORANGE,anchor='lm',track=.05); line(d,beat(W*.60,W-90,H*.79,92),ORANGE,15)
    d.rectangle((0,H*.855,W,H),fill=RED); text(d,(W/2,H*.928),'NO FLAMES   GLOVES ON',118,CREAM,track=.07); out(grain(im,41,.02,4),'g_fuel')
    # small plate on the back
    W,H=1400,700; im=Image.new('RGB',(W,H),(238,229,208)); d=ImageDraw.Draw(im); d.rectangle((0,0,W,150),fill=INK); text(d,(W/2,80),'FILLING A CAR',112,CREAM,track=.06)
    for i,s in enumerate(('1. Engine off. Visor down.','2. Push the nozzle home until it clicks.','3. Tip it up. Air returns by the hose.','4. Lift off. It shuts itself.')): text(d,(70,232+i*122),s,72,INK,wide=True,anchor='lm')
    out(grain(im,42,.02,4),'g_fuel_back')
def jack():
    W,H=1760,320; im=Image.new('RGB',(W,H),YEL); d=ImageDraw.Draw(im); text(d,(W*.44,H*.52),'LAST LIGHT',250,BLK,track=.05); out(im,'g_jack')      # side plates: letters straight on the paint
    W,H=1400,1000; im=Image.new('RGB',(W,H),(238,229,208)); d=ImageDraw.Draw(im); d.rectangle((0,0,W,H*.46),fill=BLK); text(d,(W/2,H*.24),'LAST LIGHT',290,CREAM,track=.04); d.rectangle((0,H*.46,W,H*.46+22),fill=ORANGE)
    text(d,(70,H*.645),'2.5 TON',230,BLK,anchor='lm',track=.02); line(d,beat(W*.62,W-70,H*.66,88),ORANGE,15); text(d,(70,H*.865),'Lift, then set it on stands.',92,BLK,anchor='lm',wide=True); out(grain(im,43,.02,4),'g_jacktop')
def gun():
    # wrap for the motor sleeve: right round 0.38 m, 0.105 m long. u=0 underneath, .5 on top
    W,H=3800,1050; im=Image.new('RGB',(W,H),(205,84,24)); d=ImageDraw.Draw(im); d.rectangle((0,H-120,W,H),fill=BLK); d.rectangle((0,H-150,W,H-120),fill=CREAM); d.rectangle((0,0,W,60),fill=BLK)
    for u,a in ((.27,-90),(.73,90)):
        t=Image.new('L',(1100,1100),0); q=ImageDraw.Draw(t); text(q,(550,440),'LAST',300,255,track=.05); text(q,(550,700),'LIGHT',300,255,track=.05); im.paste(Image.new('RGB',t.size,CREAM),(int(W*u-550),int(H*.47-550)),t.rotate(a,resample=Image.BICUBIC))
    out(grain(im,44,.015,3),'g_gun')
    N=700; im=Image.new('RGB',(N,N),BLK); d=ImageDraw.Draw(im); c=N/2
    for s,l in ((1,'ON'),(-1,'OFF')): text(d,(c+s*205,c-150),l,112,CREAM,track=.04); d.arc((c-290,c-290,c+290,c+290),20 if s>0 else 110,70 if s>0 else 160,fill=ORANGE,width=26)
    out(im,'g_gundial')
def hat():
    W,H=1200,760; im=Image.new('RGB',(W,H),(28,64,48)); d=ImageDraw.Draw(im); d.rounded_rectangle((26,26,W-26,H-26),radius=70,outline=CREAM,width=16); text(d,(W/2,210),'FROM THE',188,CREAM,track=.07); text(d,(W/2,430),'ROAD',300,(232,186,96),track=.07); line(d,beat(150,W-150,634,72),CREAM,13); out(grain(im,45,.02,3),'g_hat')
def saw():
    # guide bar: 640 x 62 mm of it, seen from the starter side
    W,H=3840,372; r=np.random.default_rng(5); a=np.full((H,W),222,np.float32)+ndi.gaussian_filter(r.normal(0,1,(H,W)),(.6,60))*45; im=Image.fromarray(np.clip(a,150,245).astype(np.uint8)).convert('RGB'); d=ImageDraw.Draw(im); k=(38,40,42)
    text(d,(W*.385,H*.5),'FROM THE ROAD',214,k,track=.10); line(d,beat(W*.60,W*.72,H*.56,86),(203,92,30),14); text(d,(W*.79,H*.5),'28 in',150,k,track=.06); out(im,'g_bar')
    W,H=1500,520; im=Image.new('RGB',(W,H),(34,34,37)); d=ImageDraw.Draw(im); text(d,(W/2,150),'FROM THE',150,CREAM,track=.12); text(d,(W/2,350),'ROAD',270,(240,150,60),track=.16); out(im,'g_sawtag')
    W,H=1200,300; im=Image.new('RGB',(W,H),(206,84,22)); d=ImageDraw.Draw(im); text(d,(W/2,H/2+4),'HR 72',236,CREAM,track=.06); out(im,'g_sawnum')
def chain():
    # one pitch-length of saw chain seen from the side: 76 x 7.6 mm, four pairs of tie straps with their rivets
    W,H=1524,152; im=Image.new('RGB',(W,H),(58,60,64)); d=ImageDraw.Draw(im); n=8; w=W/n
    for i in range(n):
        x=(i+.5)*w; c=(176,180,184) if i%2 else (140,144,149); d.rounded_rectangle((x-w*.44,H*.10,x+w*.44,H*.90),radius=48,fill=(40,41,44)); d.rounded_rectangle((x-w*.40,H*.16,x+w*.40,H*.84),radius=42,fill=c)
        for s in (-1,1): q=x+s*w*.22; d.ellipse((q-19,H/2-19,q+19,H/2+19),fill=(74,77,81)); d.ellipse((q-13,H/2-15,q+13,H/2+11),fill=(206,209,212))
    out(im,'g_chain')
# ---- the tyre. One picture is shared by all four: each half-turn of a tyre looks like the other half, so the letters stay sharp.
# rows (as shares of the picture's height): tread, the open side wall with the letters, the shaded side wall between two tyres, the inside
ROWS=dict(tread=(0,.42),top=(.43,.70),low=(.71,.90),inn=(.91,1.0))
def tyre(N=2048):
    r=np.random.default_rng(8); L=N; col=np.zeros((N,L,3),np.float32); rough=np.full((N,L),.66,np.float32); hgt=np.zeros((N,L),np.float32); lin=np.array([63,63,67],np.float32)
    def noise(h,w,s): a=r.normal(0,1,(h,w)).astype(np.float32); a=ndi.gaussian_filter(a,s,mode=('nearest','wrap')); return a/(a.std()+1e-6)
    R=lambda k:(int(ROWS[k][0]*N),int(ROWS[k][1]*N)); wrapx=lambda a:np.concatenate([a[:,L//2:],a[:,:L//2]],1)
    # tread: 1.147 m (half way round) by 0.33 m (shoulder to shoulder). px per metre along and across
    a0,a1=R('tread'); H=a1-a0; im=Image.new('L',(L*2,H*2),0); d=ImageDraw.Draw(im); Y=lambda t:t*2*H; n=14
    for i in range(-2,n+3):       # slanted cuts, in from each shoulder, staggered left to right
        for s in (0,1):
            x=(i+.5*s)/n*2*L; w=2*L*.0068; f=(lambda t:t) if s==0 else (lambda t:1-t); p=[(x,Y(f(.06))),(x+2*L*.012,Y(f(.17))),(x+2*L*.034,Y(f(.285)))]; q=[(b+w*k,c) for (b,c),k in zip(p,(1.5,1.2,.55))][::-1]; d.polygon(p+q,fill=255)
        x=(i+.25)/n*2*L; w=2*L*.0060; p=[(x,Y(.445)),(x+2*L*.022,Y(.555))]; d.polygon(p+[(x+2*L*.022+w,Y(.555)),(x+w,Y(.445))],fill=255)
    cut=np.asarray(im.resize((L,H),Image.LANCZOS),np.float32)/255; v=(np.arange(H)+.5)/H; gr=np.zeros((H,L),np.float32)
    for c in (.345,.655): gr=np.maximum(gr,np.clip((.0225-np.abs(v-c))/.006,0,1)[:,None])
    cut=np.maximum(cut,gr); nn=noise(H,L,(3,9)); n2=noise(H,L,(26,60)); base=lin*(1.06+.022*n2[...,None]+.03*nn[...,None]); pol=np.exp(-((v-.5)/.42)**6)[:,None]; base=base*(1+.10*pol[...,None])
    for c,w,k in ((.452,.0095,(214,104,34)),(.478,.0045,(222,212,190))):      # the ink lines a new tyre comes with, a little broken
        m=np.clip((w-np.abs(v-c))/.0016,0,1)[:,None]*np.clip(.86+.30*noise(H,L,(1.2,5)),0,1); base=base*(1-m[...,None])+np.array(k,np.float32)*.92*m[...,None]
    halo=np.clip(ndi.gaussian_filter(cut,(3,3))-cut,0,1)*2.0; base=base*(1+.42*halo[...,None])*(1-.68*cut[...,None]); edge=np.clip(1-np.minimum(v,1-v)/.075,0,1)[:,None]; base=base*(1-.30*edge[...,None]); col[a0:a1]=base; hgt[a0:a1]=-7.0*cut+.10*nn+.14*n2; rough[a0:a1]=.62+.16*cut+.03*nn
    # side wall: v goes from the shoulder (0) in to the bead (1): 0.130 m measured along the rubber
    def side(k,dark):
        a0,a1=R(k); H=a1-a0; v=(np.arange(H)+.5)/H; S=2; im=Image.new('L',(L*S,H*S),0); d=ImageDraw.Draw(im); 
        sx=(L*S/1.0)/(math.pi*.283); sy=H*S/.130          # px per metre
        def put(cx,s,mm,track,vy,m,stretch=1.0):
            t=Image.new('L',(int(len(s)*300*1.1)+200,420),0); text(ImageDraw.Draw(t),(t.width/2,210),s,300,255,track=track); b=t.getbbox(); t=t.crop(b); w=int(t.width*mm*.001*sx/t.height*stretch); h=int(mm*.001*sy); t=t.resize((w,h),Image.LANCZOS); m.paste(255,(int(cx*L*S-w/2),int(vy*H*S-h/2)),t); return w/(L*S)
        if not dark: put(.27,'LAST LIGHT',37,.10,.365,im,1.12); put(.755,'HEARTBEAT',21,.16,.365,im,1.15)
        big=np.asarray(im.resize((L,H),Image.LANCZOS),np.float32)/255; sm=Image.new('L',(L*S,H*S),0); 
        if not dark: put(.27,'305 / 660  R18   SEMI-SLICK   SOFT',7.5,.12,.595,sm); put(.755,'THIS SIDE OUT',7.5,.14,.555,sm); put(.755,'PIT 22',7.5,.14,.175,sm)
        sm=np.asarray(sm.resize((L,H),Image.LANCZOS),np.float32)/255; ring=lambda c,w,e=.006:np.clip((w-np.abs(v-c))/e+.5,0,1)[:,None]
        fine=(.5+.5*np.sin(np.arange(L)/L*2*math.pi*170))[None,:]*ring(.765,.028); arcs=np.zeros((1,L),np.float32); u=(np.arange(L)+.5)/L
        for lo,hi in ((.545,.625),(.885,.965)): arcs[0]=np.maximum(arcs[0],np.clip((np.minimum(u-lo,hi-u))/.0015,0,1))
        nn=noise(H,L,(2,4)); n2=noise(H,L,(20,70)); scr=np.clip(noise(H,L,(1.0,34))-2.1,0,1); base=lin*(1.10+.03*n2[...,None]+.02*nn[...,None]+.30*scr[...,None]); h=5.0*big+1.3*sm+1.8*(ring(.060,.009)+ring(.700,.010)+ring(.082,.004)+ring(.835,.008))+.55*fine+.08*nn
        if not dark:
            wear=np.clip(1.10+.13*noise(H,L,(1.4,3))-.10*np.clip(noise(H,L,(14,40)),0,3),0,1); m=(big*wear)[...,None]; tone=np.where(u<.52,1,0)[None,:,None]; base=base*(1-m)+(np.array([232,221,196],np.float32)*tone+np.array([210,98,30],np.float32)*(1-tone))*m
            m=(arcs*ring(.365,.032,.004)*wear)[...,None]; base=base*(1-m)+np.array([210,98,30],np.float32)*m; base=base*(1+.55*sm[...,None])
            base=base*(1-.30*np.exp(-(v/.05)**2))[:,None,None]*(1-.35*np.clip((v-.82)/.18,0,1))[:,None,None]
        else: base=base*np.interp(v,[0,.06,.16,.26,.5,1],[1.0,.86,.52,.34,.24,.18])[:,None,None]
        col[a0:a1]=base; hgt[a0:a1]=h; rough[a0:a1]=.62+.04*nn-.06*big
    side('top',0); side('low',1); a0,a1=R('inn'); H=a1-a0; v=(np.arange(H)+.5)/H; col[a0:a1]=lin*(np.interp(v,[0,.3,1],[.75,.45,.30])[:,None,None]*(1+.05*noise(H,L,(2,6))[...,None])); rough[a0:a1]=.88
    for (k0,e) in (('tread','top'),('top','low'),('low','inn')):       # fill the thin gaps between rows
        a=R(k0)[1]; b=R(e)[0]; m=(a+b)//2; col[a:m]=col[a-1]; col[m:b]=col[b]; hgt[a:m]=hgt[a-1]; hgt[m:b]=hgt[b]; rough[a:m]=rough[a-1]; rough[m:b]=rough[b]
    # relief: heights are in pixels-ish; turn slope into a normal picture (green up). u runs along the tyre, v (down the picture) from shoulder to bead
    g=ndi.gaussian_filter(hgt,.9,mode=('nearest','wrap')); gx=(np.roll(g,-1,1)-np.roll(g,1,1))/2; gy=np.zeros_like(g); gy[1:-1]=(g[2:]-g[:-2])/2; nx,ny,nz=-gx,gy,np.ones_like(g)*1.15; l=np.sqrt(nx*nx+ny*ny+nz*nz); nm=np.stack([nx/l,ny/l,nz/l],-1)*.5+.5
    Image.fromarray(np.clip(col+r.normal(0,1.6,(N,L,1)),0,255).astype(np.uint8)).save(OUT+'g_tyre_c.png'); Image.fromarray(np.clip(nm*255+.5,0,255).astype(np.uint8)).save(OUT+'g_tyre_n.png'); ao=np.ones((N,L),np.float32); Image.fromarray(np.stack([ao*255,np.clip(rough,.3,1)*255,ao*0],-1).astype(np.uint8)).save(OUT+'g_tyre_orm.png'); print('tyre')
if __name__=='__main__':
    w=sys.argv[1:] or ['fuel','jack','gun','hat','saw','chain','tyre']; [globals()[k]() for k in w]
