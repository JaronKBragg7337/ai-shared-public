import sys; from PIL import Image
o,*f=sys.argv[1:]; I=[Image.open(x).convert('RGB') for x in f]; h=max(i.height for i in I); I=[i.resize((int(i.width*h/i.height),h)) for i in I]; S=Image.new('RGB',(sum(i.width for i in I)+6*(len(I)-1),h),(255,255,255)); x=0
for i in I: S.paste(i,(x,0)); x+=i.width+6
S.save(o)
