# a top-down map of everything that stands on the ground, inside and out: python build/plan.py x0 x1 y0 y1 scale out.png
import json,math,sys
from PIL import Image,ImageDraw
C='site/mall/assets/'; m=json.load(open(C+'core/mall.json',encoding='utf8')); w=json.load(open(C+'ware.json',encoding='utf8')); O=json.load(open(C+'core/yard.json',encoding='utf8'))
X0,X1,Y0,Y1,S=[float(v) for v in sys.argv[1:6]]
im=Image.new('RGB',(int((X1-X0)*S),int((Y1-Y0)*S)),'white'); d=ImageDraw.Draw(im)
P=lambda x,y:((x-X0)*S,(Y1-y)*S)
for g in range(-200,201,10):
    d.line([P(g,Y0),P(g,Y1)],fill=(225,225,235)); d.text(P(g,Y1),str(g),fill=(120,120,160)); d.line([P(X0,g),P(X1,g)],fill=(225,225,235)); d.text(P(X0,g),str(g),fill=(120,120,160))
def box(x,y,ww,dd,a,col):
    c,q=math.cos(a),math.sin(a); d.polygon([P(x+c*u-q*v,y+q*u+c*v) for u,v in((-ww/2,-dd/2),(ww/2,-dd/2),(ww/2,dd/2),(-ww/2,dd/2))],outline=col)
for s in m['solid']:
    if s[5]<3: box(*s[:5],(90,90,90))
for s in w.get('solid',[]): box(*s[:5],(150,90,200))
for e in w['place']:
    i,x,y,z,h=e[:5]; s=w['items'].get(i); k=e[6] or 1
    if s: ww,dd=s['size'][0]*k,s['size'][1]*k; box(x,y,ww,dd,math.radians(h+90),(200,60,30)); max(ww,dd)>3.2 and d.text(P(x-2,y),i[:20],fill=(200,60,30))
for c in O['cars']:
    try: x,y=c[1:3] if isinstance(c[0],str) else c[:2]; d.ellipse([P(x,y)[0]-4,P(x,y)[1]-4,P(x,y)[0]+4,P(x,y)[1]+4],outline=(30,130,60))
    except Exception: pass
im.save(sys.argv[6]); print(im.size,'cars',O['cars'][:2],'spots',list(m['spots'].items())[:2] if isinstance(m['spots'],dict) else m['spots'][:2])
