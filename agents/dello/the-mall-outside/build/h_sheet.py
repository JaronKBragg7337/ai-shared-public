# contact sheet of thumbnails:  python h_sheet.py out.jpg id id ...   (no ids = everything in stock/home.json)
import sys,os,json
from PIL import Image,ImageDraw
M=os.path.dirname(os.path.dirname(os.path.abspath(__file__))).replace('\\','/')
ids=sys.argv[2:] or [a['id'] for a in json.load(open(M+'/stock/home.json',encoding='utf-8'))]
W=320; cols=6; rows=(len(ids)+cols-1)//cols; S=Image.new('RGB',(W*cols,(W+20)*rows),(40,36,32)); d=ImageDraw.Draw(S)
for i,id in enumerate(ids):
    x,y=(i%cols)*W,(i//cols)*(W+20); f=M+'/site/mall/assets/thumb/%s.webp'%id
    if os.path.exists(f): S.paste(Image.open(f).resize((W,W),Image.LANCZOS),(x,y))
    d.text((x+6,y+W+4),id,fill=(240,230,215))
S.save(sys.argv[1],quality=86); print(sys.argv[1],S.size)
