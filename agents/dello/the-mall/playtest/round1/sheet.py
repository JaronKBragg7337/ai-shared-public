import sys
from PIL import Image,ImageDraw
out=sys.argv[1];h=int(sys.argv[2]);ns=sys.argv[3:]
ims=[]
for n in ns:
    try: im=Image.open(n+'.png').convert('RGB')
    except Exception as e: print(n,e); continue
    im=im.resize((int(im.width*h/im.height),h)); ImageDraw.Draw(im).text((4,4),n,fill=(255,0,0)); ims.append(im)
W=sum(i.width+6 for i in ims);s=Image.new('RGB',(W,h),'white');x=0
for i in ims: s.paste(i,(x,0));x+=i.width+6
s.save(out+'.png')
