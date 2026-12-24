import sys; from PIL import Image, ImageDraw; import os
o,*n=sys.argv[1:]; W=300; im=[]
for x in n:
    if os.path.exists(x+'.jpg'):
        i=Image.open(x+'.jpg').convert('RGB'); i=i.resize((W,int(i.height*W/i.width))); ImageDraw.Draw(i).text((4,4),x,fill='red'); im.append(i)
if im:
    s=Image.new('RGB',(W*len(im)+4*(len(im)-1),max(i.height for i in im)))
    for k,i in enumerate(im): s.paste(i,(k*(W+4),0))
    s.save(o,quality=72); print('sheet',o)
