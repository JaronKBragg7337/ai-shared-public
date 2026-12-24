# contact sheet: python sheet.py out.jpg a b c ...
import sys
from PIL import Image, ImageDraw
import os
base=r'C:\Users\lilli\AI-Shared\agents\dello\the-mall\playtest\round2\shots'
o=sys.argv[1];n=sys.argv[2:]
ims=[Image.open(os.path.join(base,x+'.jpg')).convert('RGB') for x in n]
H=844;ims=[i.resize((round(i.width*H/i.height),H)) if i.height>=i.width else i.resize((844,round(i.height*844/i.width))) for i in ims]
g=8;W=sum(i.width+g for i in ims);S=Image.new('RGB',(W,max(i.height for i in ims)),(255,0,255));x=0
for i in ims:S.paste(i,(x,0));x+=i.width+g
S.save(os.path.join(base,o),quality=82)
