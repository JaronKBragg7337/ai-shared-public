# the picture wall: one sheet of every world's picture + the list that goes with it
import json,os; from PIL import Image,ImageOps,ImageFilter
H=os.path.dirname(os.path.abspath(__file__)); A=H+'/../site/mall/assets/'; W=H+'/../../the-mall-stock/worlds/'
L=json.load(open(W+'worlds.json',encoding='utf8')); N=5; w,h=408,255; R=-(-len(L)//N); S=Image.new('RGB',(N*w,R*h),(30,28,24)); out=[]
for i,q in enumerate(L):
    p=q['pic']; p=p if os.path.isabs(p) else W+(p if p.startswith('pics') else 'pics/'+p)
    I=Image.open(p).convert('RGB'); I=I.crop((230,0,970,462)) if q['id'].startswith('road-') else I      # The Road's pictures have words along the bottom
    im=ImageOps.fit(I,(w,h),Image.LANCZOS).filter(ImageFilter.UnsharpMask(1,60,2)); S.paste(im,(i%N*w,i//N*h)); q['url']={'/engine/':'/engine/hub/'}.get(q['url'],q['url']); out.append({k:q[k] for k in('id','name','what','url')})
S.save(A+'worlds.webp',quality=82,method=6); json.dump(dict(n=N,r=R,list=out),open(A+'worlds.json','w',encoding='utf8'),ensure_ascii=False,separators=(',',':')); print(len(L),S.size,os.path.getsize(A+'worlds.webp')//1024,'KB')

# the wall in the passage: 21 frames a side, a little smaller than they were built, so all 42 worlds hang there. mall.json comes from the builder, so run this again after a whole join.py
import math
P=A+'core/mall.json'; m=json.load(open(P,encoding='utf8')); t=(m['ware']['a']-90)*math.pi/180; c,s=math.cos(t),math.sin(t); F=[]
for side,h in((-3.2,342.0),(3.2,162.0)):
    for i in range(11):
        y=27.0+1.17*i
        for z in((2.08,1.24) if i else (2.08,)): F.append(dict(x=round(side*c-y*s,3),y=round(side*s+y*c,3),z=z,h=h,w=1.0,t=.625))
m['frames']=F; json.dump(m,open(P,'w',encoding='utf8'),separators=(',',':')); print('frames',len(F))
