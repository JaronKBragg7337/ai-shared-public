import json,sys,math
sys.path.insert(0,'../build/ware'); import w_layout as W
a=json.load(open('ref_mall.json')); b=json.load(open(sys.argv[1]))
for k in('slots','seats','posts','doors','esc'): print(k,len(a[k]),len(b[k]),'same' if a[k]==b[k] else 'DIFFERENT')
sa,sb=a['spots'],b['spots']; print('spots kept', all(sb.get(k)==v for k,v in sa.items()) if isinstance(sa,dict) else sa==sb[:len(sa)], 'new',[k for k in sb if k not in sa] if isinstance(sa,dict) else sb[len(sa):])
print('zones kept',a['zones']==b['zones'][:len(a['zones'])],'new',[z['id'] for z in b['zones'][len(a['zones']):]])
rm=[s for s in a['solid'] if s not in b['solid']]; print('solid gone',len(rm),rm[:4],'now',len(b['solid']))
print('signs gone',[s for s in a['signs'] if s not in b['signs']])
print('runs',len(b['runs']),'bays',len(b['bays']),'frames',len(b['frames']))
for z in b['zones'][len(a['zones']):]:
    r=[q for q in b['runs'] if q['s']==z['id']]; y=[q for q in b['bays'] if q['s']==z['id']]
    print(z['id'],'run m %.1f'%sum(q['len'] for q in r),'heights',sorted({(q['z'],q['t'],q['d']) for q in r}),'bay m2 %d'%sum(q['w']*q['d'] for q in y),[(q['w'],q['d'],q['z']) for q in y])
print({k:v for k,v in b['ware'].items() if k in('parts','door','box','a','pas','hall','yard','clamp')}); print('bytes',len(open(sys.argv[1]).read()))
from PIL import Image,ImageDraw
S=9; im=Image.new('RGB',(62*S*1,110*S),(245,242,235)); d=ImageDraw.Draw(im); P=lambda X,Y:((W.local(X,Y)[0]+40)*S,(131-W.local(X,Y)[1])*S)
def rect(x,y,w,dd,an,c,o=None):
    ca,sa_=math.cos(an),math.sin(an); d.polygon([P(x+u*ca-v*sa_,y+u*sa_+v*ca) for u,v in((-w/2,-dd/2),(w/2,-dd/2),(w/2,dd/2),(-w/2,dd/2))],fill=c,outline=o)
for s in b['solid']:
    q=s if isinstance(s,list) else list(s.values())
    if W.local(q[0],q[1])[1]>22: rect(q[0],q[1],q[2]*2,q[3]*2,q[4],(150,150,155))
for q in b['bays']: rect(q['x'],q['y'],q['w'],q['d'],math.radians(q['h']),(250,215,150),(120,80,20))
for q in b['runs']:
    h=math.radians(q['h']); f=(math.cos(h+math.pi/2),math.sin(h+math.pi/2)); rect(q['x']-f[0]*q['d']/2,q['y']-f[1]*q['d']/2,q['len'],q['d'],h,(120,170,235),(20,50,120)); x,y=P(q['x'],q['y']); x2,y2=P(q['x']+f[0]*.6,q['y']+f[1]*.6); d.line((x,y,x2,y2),fill=(200,0,0))
for q in b['frames']: x,y=P(q['x'],q['y']); h=math.radians(q['h']+90); x2,y2=P(q['x']+math.cos(h)*.8,q['y']+math.sin(h)*.8); d.line((x,y,x2,y2),fill=(0,140,0),width=2)
for k,s in b['spots'].items():
    if k not in sa: q=s if isinstance(s,list) else list(s.values()); x,y=P(q[0],q[1]); an=math.radians(q[2] if len(q)==3 else q[3]); x2,y2=P(q[0]+math.cos(an)*2,q[1]+math.sin(an)*2); d.ellipse((x-4,y-4,x+4,y+4),fill=(220,0,120)); d.line((x,y,x2,y2),fill=(220,0,120),width=2)
im.save('plan.png')
