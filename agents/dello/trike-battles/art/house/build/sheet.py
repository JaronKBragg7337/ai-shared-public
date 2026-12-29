# python sheet.py : check.jpg from the pictures in out/ (bash ../check/s.sh out:1 out:2 out:3 other:1 other:2 other:3 top:1 top:2 top:3 eye:1 eyel:2 eyeb:3)
from PIL import Image, ImageDraw, ImageFont; import os
O=os.path.dirname(os.path.abspath(__file__))+'/../out/'; A_=os.path.dirname(os.path.abspath(__file__))+'/../../../site/lab/trike-battles/a/house/'; R=[('From 12 m','out'),('From another Trike\'s seat','other'),('From above, roof off','top'),('Standing inside',None)]; w,h=640,380; W=Image.new('RGB',(w*3+40,(h+34)*4+10),(30,28,26)); d=ImageDraw.Draw(W); f=ImageFont.truetype('C:/Windows/Fonts/bahnschrift.ttf',22)
for r,(t,v) in enumerate(R):
    d.text((12,r*(h+34)+8),t,font=f,fill=(240,226,200))
    for i in range(3):
        n='p_%s_h%d.jpg'%(v or ('eye','eyel','eyeb')[i],i+1)
        if os.path.exists(O+n): W.paste(Image.open(O+n).resize((w,h),Image.LANCZOS),(10+i*(w+10),r*(h+34)+34))
W.save(A_+'check.jpg',quality=86); print(W.size)
