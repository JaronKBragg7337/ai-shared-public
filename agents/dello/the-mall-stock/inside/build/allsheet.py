# every thing in the list on numbered contact sheets: python build/allsheet.py  -> <scratch>/ware_inside/all_1.jpg ...
import json,os
from PIL import Image,ImageDraw
W='C:/Users/lilli/AppData/Local/Temp/claude/s/317588541935/scratchpad/ware_inside/'
L=json.load(open('stock/inside.json',encoding='utf8')); L=L if isinstance(L,list) else L.get('items',L)
C,R,S=8,6,240; out=[]
for f in os.listdir(W):
    if f.startswith('all_'): os.remove(W+f)
for p in range(0,len(L),C*R):
    part=L[p:p+C*R]; rows=(len(part)+C-1)//C; I=Image.new('RGB',(C*S,rows*(S+16)),(40,37,33)); D=ImageDraw.Draw(I)
    for i,x in enumerate(part):
        f='site/mall/assets/thumb/%s.webp'%x['id']; X,Y=i%C*S,i//C*(S+16)
        if os.path.exists(f): t=Image.open(f).convert('RGB'); t.thumbnail((S,S)); I.paste(t,(X+(S-t.width)//2,Y))
        D.text((X+4,Y+S+2),x['id'][:38],fill=(240,232,215))
    n=W+'all_%d.jpg'%(p//(C*R)+1); I.save(n,quality=86); out.append(n)
print(len(L),out)
