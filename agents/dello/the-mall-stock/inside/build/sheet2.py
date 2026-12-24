# one picture of all the new pieces from both aisles:  python build/sheet2.py out.jpg
import json,sys,os
from PIL import Image,ImageDraw,ImageFont
R=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); L=[]
for j in ('inside','castle'):
    f=R+'/%s/stock/%s2.json'%(j,j)
    if os.path.exists(f): L+=[(j,r) for r in json.load(open(f,encoding='utf8'))]
C,W=7,300; H=W+30; S=Image.new('RGB',(C*W,-(-len(L)//C)*H),'#efe7da'); d=ImageDraw.Draw(S); ft=ImageFont.truetype('C:/Windows/Fonts/segoeui.ttf',16)
for i,(j,r) in enumerate(L):
    x,y=i%C*W,i//C*H; S.paste(Image.open(R+'/%s/site/mall/assets/thumb/%s.webp'%(j,r['id'])).convert('RGB').resize((W,W),Image.LANCZOS),(x,y)); d.text((x+8,y+W+4),r['name'],fill='#2b241c',font=ft)
S.save(sys.argv[1],quality=90); print(len(L),'pieces',sys.argv[1])
