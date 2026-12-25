# Surface pictures for the workshop, 2048 px, all repeat cleanly. python tex.py
import numpy as np,os; from PIL import Image,ImageFilter
O='C:/Users/lilli/Projects/hb-render-dello/assets/workshop/'; os.makedirs(O,exist_ok=True); P='C:/Users/lilli/Projects/'; N=2048
def noise(n,fx,oct=5,seed=0,fy=None):
    r=np.random.RandomState(seed); out=np.zeros((n,n),np.float32); a=1; fy=fy or fx
    for _ in range(oct):
        u,v=min(fx,n),min(fy,n); g=r.rand(v,u).astype(np.float32)
        def ax(m): x=np.arange(n)/n*m; i=x.astype(int); t=(x-i).astype(np.float32); return i%m,(i+1)%m,t*t*(3-2*t)
        x0,x1,tx=ax(u); y0,y1,ty=ax(v); out+=a*((g[np.ix_(y0,x0)]*(1-tx)+g[np.ix_(y0,x1)]*tx)*(1-ty)[:,None]+(g[np.ix_(y1,x0)]*(1-tx)+g[np.ix_(y1,x1)]*tx)*ty[:,None]); a*=.5; fx*=2; fy*=2
    return (out-out.min())/(out.max()-out.min())
s2l=lambda a:np.where(a<=.04045,a/12.92,((a+.055)/1.055)**2.4); l2s=lambda a:np.where(a<=.0031308,a*12.92,1.055*np.clip(a,1e-9,None)**(1/2.4)-.055)
def save(a,n,lin=True):
    a=np.clip(a,0,1); a=l2s(a) if lin else a; a=np.repeat(a[...,None],3,2) if a.ndim==2 else a; Image.fromarray((np.clip(a,0,1)*255+.5).astype(np.uint8)).save(O+n+'.jpg',quality=93); print(n,(s2l(a).mean((0,1)) if lin else a.mean((0,1))).round(3))
def normal(h,n,k):
    dx=(np.roll(h,-1,1)-np.roll(h,1,1))*k; dy=(np.roll(h,-1,0)-np.roll(h,1,0))*k; v=np.stack([-dx,dy,np.ones_like(h)],2); v/=np.linalg.norm(v,axis=2,keepdims=True); Image.fromarray(((v*.5+.5)*255+.5).astype(np.uint8)).save(O+n+'_n.jpg',quality=93)
mix=lambda a,b,t:a+(b-a)*t[...,None]; C=lambda *v:np.array(v,np.float32); Y,X=np.mgrid[0:N,0:N].astype(np.float32)/N
import sys as _s
ONLY='plan' in _s.argv
if ONLY: save=lambda *a,**k:None; normal=lambda *a,**k:None
# spruce, 24 cm across: fine straight year lines (about 1.4 mm apart), closer together toward one side, silky cross flecks
w=(noise(N,2,3,1,2)-.5)*.010+(noise(N,3,2,2,8)-.5)*.0022; n=168; r=np.random.RandomState(3); e=np.cumsum(r.lognormal(0,.22,n)); e/=e[-1]; x=(X+w)%1; k=np.clip(np.searchsorted(e,x.ravel()).reshape(N,N),0,n-1); a=np.where(k>0,e[np.maximum(k-1,0)],0); t=(x-a)/(e[k]-a); late=np.clip(t,0,1)**3.2*(.72+.5*r.rand(n)[k]); late*=(t<.985); f=noise(N,512,2,4,10); silk=noise(N,20,3,5,300); sp=mix(C(.800,.590,.345),C(.500,.275,.110),np.clip(late*.72+(f-.5)*.16,0,1)); sp*=(1+(silk-.5)*.16+(noise(N,2,3,6)-.5)*.14)[...,None]; save(sp,'spruce'); normal(-late*.5+f*.6,'spruce',.8)
# maple, 24 cm across: pale, with the flame running across the grain, tiny pores
fl=(noise(N,3,3,11,3)-.5)*.35; ph=(Y+(X-.5)*.18+fl*.030)*30+(noise(N,2,2,12,5)-.5)*1.7; am=.35+.65*noise(N,3,3,13,9); flame=(np.sin(ph*2*np.pi)*.5+.5)**1.35*am; po=np.clip(noise(N,420,2,14,40)-.66,0,1)*2.4; gr=noise(N,90,4,15,3); ma=mix(C(.780,.575,.350),C(.560,.335,.150),np.clip(flame*.78+(gr-.5)*.34,0,1)); ma*=(1-po*.35)[...,None]; save(ma,'maple'); normal(flame*.7-po*.8,'maple',.9)
# worked wood from the scan of a real veneer (Poly Haven, CC0): one honest board picture, 1 m along the grain, taken to three tones
im=Image.open(P+'cafe-sonnet/build/tex/white_oak_veneer_diff.jpg').convert('RGB'); print('scan',im.size); g=s2l(np.asarray(im.resize((N,N),Image.LANCZOS),np.float32)/255).mean(2); lo=np.asarray(Image.fromarray((np.clip(g*3,0,1)*255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(170)),np.float32)/255/3; d=np.clip(g/np.maximum(lo,.02),.4,1.7); d/=d.mean(); fine=noise(N,700,2,21,16); t=np.clip((d-.55)/.95+(fine-.5)*.18,0,1); sc=np.clip(noise(N,24,5,22,24)-.60,0,1)*1.6
def tone(a,b,c,n,stain):
    a,b,c=C(*a),C(*b),C(*c); o=np.where(t[...,None]<.5,mix(a,b,t*2),mix(b,c,t*2-1)); o=o*(1+(noise(N,2,4,23)-.5)*.30)[...,None]*(1-sc*stain)[...,None]; save(o,n)
tone((.235,.120,.050),(.420,.245,.120),(.560,.360,.195),'beech',.75); tone((.090,.047,.022),(.195,.112,.058),(.300,.190,.110),'boards',.9); tone((.055,.026,.012),(.120,.062,.030),(.185,.104,.056),'walnut',.5); normal(d*.55-sc*.5,'board',1.5)
sm=noise(N,9,6,31); st=np.zeros((N,N),np.float32); r=np.random.RandomState(9)
from PIL import ImageDraw
im=Image.new('L',(N,N),0); dr=ImageDraw.Draw(im)
for _ in range(900): x,y=r.rand(2)*N; L=r.gamma(2,60); q=r.rand()*6.28 if r.rand()<.35 else 1.57+r.normal()*.25; dr.line([(x,y),(x+np.cos(q)*L,y+np.sin(q)*L)],fill=int(40+r.rand()*140),width=1)
st=np.asarray(im,np.float32)/255; save(np.clip(.52+(sm-.5)*.55-(d-1)*.10+st*.22,0.08,1),'worn_r',False)
# steel: long fine scratches and faint finger marks (roughness)
br=noise(N,900,2,41,6); save(np.clip(.26+(br-.5)*.20+(noise(N,7,5,42)-.45)*.38+st*.18,.05,1),'steel_r',False)
# linen: a plain weave, 24 cm across, with thicker threads here and there
q=300; r=np.random.RandomState(17); tw=.75+.5*r.rand(q); th=.75+.5*r.rand(q); xi=(X*q).astype(int); yi=(Y*q).astype(int); fx=X*q-xi; fy=Y*q-yi; ov=(xi+yi)%2; hw=np.sin(fx*np.pi)**.7*tw[xi]*(.55+.45*np.where(ov==0,np.sin(fy*np.pi),0)); hf=np.sin(fy*np.pi)**.7*th[yi]*(.55+.45*np.where(ov==1,np.sin(fx*np.pi),0)); h=np.maximum(hw,hf); sl=(tw[xi]*.5+th[yi]*.5-1); save(np.stack([(.74+h*.10+sl*.16),(.67+h*.10+sl*.15),(.53+h*.09+sl*.13)],2)*(1+(noise(N,3,4,18)-.5)*.10)[...,None],'linen'); normal(h,'linen',1.1)
# paint, laid by hand: brush marks along the board, a few chips (for the bump)
b=noise(N,260,3,51,3); c=np.clip(noise(N,40,5,52)-.70,0,1)*3; normal(b*.5-c*.6,'paint',1.0)

# the maker's drawing: pencil on old paper, with real violin measurements in millimetres
import sys; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
def plan():
    import types; mu=types.ModuleType('mathutils'); mu.__path__=[]; ge=types.ModuleType('mathutils.geometry'); ge.tessellate_polygon=None; mu.Vector=None; mu.geometry=ge; sys.modules.update({'mathutils':mu,'mathutils.geometry':ge}); import violin as V; from PIL import ImageFont
    W2,H2=1454,2048; pap=.80+(noise(N,5,6,61)-.5)*.10+(noise(N,300,2,62)-.5)*.03; im=Image.fromarray((np.clip(np.stack([pap,pap*.945,pap*.80],2),0,1)*255).astype(np.uint8)).resize((W2,H2)); dr=ImageDraw.Draw(im); k=4.55; cx,by=560,1890; ink=(74,66,60)
    f=ImageFont.truetype('C:/Windows/Fonts/segoepr.ttf',34); g=ImageFont.truetype('C:/Windows/Fonts/segoepr.ttf',58); r=np.random.RandomState(4)
    def ln(p,w=3,c=ink): dr.line([tuple(q) for q in p],fill=c,width=w,joint='curve')
    O=V.outline(); pt=lambda x,y:(cx+x*1000*k,by-y*1000*k-20)
    for gr,w,c in((0,4,ink),(-.0044,2,(120,108,96)),(-.0072,1,(150,138,122))): o=V.outline(gr); o=np.vstack([o,o[:1]]); ln([pt(*q) for q in o],w,c)
    ln([pt(0,-.006),pt(0,.364)],1,(130,60,50))
    for y,t in((.0808,'208'),(.1985,'110'),(.160,'stop 195'),(.2895,'167')): w=float(V.width(np.array([y]))[0]); ln([pt(-w,y),pt(w,y)],1,(130,60,50)); dr.text((pt(.012,y)[0],pt(0,y)[1]-46),t,fill=(130,60,50),font=f)
    c=V.spline(V.FH,9)/1000
    for s in(1,-1): ln([pt(x*s,y) for x,y in c],7)
    sx=1235; ln([(sx,pt(0,0)[1]),(sx,pt(0,.3555)[1])],3); ln([(sx+30*k*.62,pt(0,0)[1]),(sx+30*k*.62,pt(0,.3555)[1])],3); ys=np.linspace(0,.3555,80); 
    for s,b in((-1,sx),(1,sx+30*k*.62)): ln([(b+s*float(V.arch(np.array([0.]),np.array([y]))[0])*1000*k*.9,pt(0,y)[1]) for y in ys],3)
    for a,t in((0,'355'),): ln([(1090,pt(0,0)[1]),(1090,pt(0,.3555)[1])],1,(130,60,50)); dr.text((1000,1030),t,fill=(130,60,50),font=f)
    for x,y,rr in((cx+330,430,150),(cx-420,1700,90)):
        for q in(0,1): dr.arc([x-rr-q*9,y-rr-q*9,x+rr+q*9,y+rr+q*9],200,200+95,fill=(170,158,140),width=1)
    dr.text((90,70),'No. 41',fill=ink,font=g); dr.text((92,150),'top plate, arching 15.5',fill=ink,font=f)
    im=im.filter(ImageFilter.GaussianBlur(.6)); a=np.asarray(im,np.float32)/255; st=np.asarray(Image.fromarray((np.clip((noise(1024,4,5,66)-.68)*4,0,1)*255).astype(np.uint8)).resize((W2,H2)),np.float32)/255; a=a*(1-st[...,None]*np.array([.10,.17,.28])); Image.fromarray((a*255).astype(np.uint8)).resize((N,N),Image.LANCZOS).save(O_+'plan.jpg',quality=93)
O_=O; plan(); print('plan')
