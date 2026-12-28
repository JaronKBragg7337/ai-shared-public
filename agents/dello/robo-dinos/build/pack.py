# Puts the finished robots, paint and worlds where the page looks for them. python pack.py [rex flyer trike]
import sys, os, json, shutil, numpy as np
from PIL import Image
Image.MAX_IMAGE_PIXELS=None
H='C:/Users/lilli/AI-Shared/agents/dello/robo-dinos/'; O=H+'out/'; T=O+'tex/'; D=H+'site/lab/robo-dino-look/assets/'; [os.makedirs(D+x,exist_ok=True) for x in('dinos','tex','worlds','people')]
for f in os.listdir(T):
    if f.endswith('.jpg'): shutil.copy(T+f,D+'tex/'+f)
Image.open(T+'decals.png').save(D+'tex/decals.webp',quality=90,method=6)
who=sys.argv[1:] or [w for w in('rex','flyer','trike') if os.path.exists(O+w+'_full.glb') and os.path.exists(O+w+'_lite.glb')]
for w in who:
    for k in('full','lite'):
        if os.path.exists(O+'%s_%s.glb'%(w,k)): shutil.copy(O+'%s_%s.glb'%(w,k),D+'dinos/')
    d=json.load(open(O+w+'_info.json')); sb=d.get('seat_bone','hips'); sf=d.get('seat_faces',[])
    d['seats']=[q if isinstance(q,dict) else dict(at=q,bone=sb,face=sf[i] if i<len(sf) else 0) for i,q in enumerate(d.get('seats',[]))]
    if 'saddle_seat' in d: d['ride']=dict(at=d['saddle_seat'],bone=d.get('saddle_bone','hips'))
    json.dump(d,open(D+'dinos/'+w+'_info.json','w')); ao=Image.open(T+w+'_ao.png').convert('L').resize((4096,4096),Image.BICUBIC) if os.path.exists(T+w+'_ao.png') else None; ao=np.asarray(ao,np.float32)/255. if ao is not None else 1.
    for n,q in [('n',90)]+[(a+l,q) for l in '123' for a,q in(('a',86),('o',84))]:
        f=T+'%s_%s.png'%(w,n)
        q_=D+'dinos/%s_%s_s.webp'%(w,n)
        if not os.path.exists(f) or (os.path.exists(q_) and os.path.getmtime(q_)>max(os.path.getmtime(f),os.path.getmtime(T+w+'_ao.png') if os.path.exists(T+w+'_ao.png') else 0)): continue
        im=Image.open(f).convert('RGB')
        if n[0]=='o': a=np.asarray(im,np.float32).copy(); a[...,0]*=np.clip(.12+.88*ao,0,1); im=Image.fromarray(a.astype('uint8'))
        if n[0]=='a' and not np.isscalar(ao): a=np.asarray(im,np.float32)*(np.clip(.45+.55*ao,0,1)[...,None]); im=Image.fromarray(a.astype('uint8'))
        im.save(D+'dinos/%s_%s.webp'%(w,n),quality=q,method=4); im.resize((2048,2048),Image.LANCZOS).save(D+'dinos/%s_%s_s.webp'%(w,n),quality=q,method=5)
    print(w,{f:round(os.path.getsize(D+'dinos/'+f)/1e6,2) for f in sorted(os.listdir(D+'dinos')) if f.startswith(w)})
order=['studio','hangar','plain','jungle','cliffs','shore','snow','night']; L=[]
for i in order:
    d=D+'worlds/'+i+'/'
    if not os.path.exists(d+'world.json') or not os.path.exists(d+'ground2.jpg'): continue
    j=json.load(open(d+'world.json')); L.append(dict(id=i,name=j['name'],note=j.get('note','')))
    if os.path.exists(H+'out/nums.json'): n=json.load(open(H+'out/nums.json')).get(i); L[-1].update(nums=n) if n else None
    if not os.path.exists(d+'ground1.jpg') or os.path.getmtime(d+'ground1.jpg')<os.path.getmtime(d+'ground2.jpg'): Image.open(d+'ground2.jpg').resize((1024,1024),Image.LANCZOS).save(d+'ground1.jpg',quality=88)
    if not os.path.exists(d+'thumb.jpg'): im=Image.open(d+'pano2.jpg'); im.crop((512+140,330,1536-140,740)).resize((236,132),Image.LANCZOS).save(d+'thumb.jpg',quality=80)
json.dump(L,open(D+'worlds/list.json','w')); print('worlds',[x['id'] for x in L])
say={'rex':('Rex','The walk-in one. The whole front splits in half and a person walks in to drive it.'),'flyer':('Flyer','The ride-on one. You sit in a saddle on its back.'),'trike':('Trike','The carriage one. People ride in a cabin on its back.')}
json.dump([dict(id=w,name=say[w][0],say=say[w][1]) for w in('rex','flyer','trike') if os.path.exists(D+'dinos/%s_info.json'%w)],open(D+'dinos/list.json','w'))
