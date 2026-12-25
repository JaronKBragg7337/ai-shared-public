# python build/sheet.py <tag> <columns> [width] : puts out/eye/<tag>_*.jpg on one page, in the order they were made
import sys,glob,os
from PIL import Image,ImageDraw
t,c=sys.argv[1],int(sys.argv[2]); w=int(sys.argv[3]) if len(sys.argv)>3 else 640; F=sorted(glob.glob(f'out/eye/{t}_*.jpg'),key=os.path.getmtime); I=[Image.open(f).convert('RGB') for f in F]; h=int(I[0].height*w/I[0].width); S=Image.new('RGB',(c*(w+4),-(-len(I)//c)*(h+4))); d=ImageDraw.Draw(S)
for n,(f,i) in enumerate(zip(F,I)): x,y=(n%c)*(w+4),(n//c)*(h+4); S.paste(i.resize((w,h)),(x,y)); d.rectangle([x,y,x+9*len(os.path.basename(f)[len(t)+1:-4])+8,y+16],fill=(0,0,0)); d.text((x+4,y+2),os.path.basename(f)[len(t)+1:-4],fill=(255,255,120))
S.save(f'out/eye_{t}.jpg',quality=86); print(S.size)
