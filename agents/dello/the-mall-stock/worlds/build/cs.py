# contact sheet of pictures: python cs.py out.jpg cols width a.png b.png ...
import sys; from PIL import Image,ImageDraw; import os
out,c,w,*F=sys.argv[1:]; c=int(c); w=int(w); I=[Image.open(f).convert('RGB') for f in F]; h=max(int(i.height*w/i.width) for i in I); R=-(-len(I)//c); S=Image.new('RGB',(c*w,R*(h+16)),(25,25,25)); D=ImageDraw.Draw(S)
for n,(i,f) in enumerate(zip(I,F)): S.paste(i.resize((w,int(i.height*w/i.width)),Image.LANCZOS),(n%c*w,n//c*(h+16))); D.text((n%c*w+4,n//c*(h+16)+h+2),os.path.basename(f)[:-4],fill=(255,230,170))
S.save(out,quality=88)
