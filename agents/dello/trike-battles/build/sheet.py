import sys; from PIL import Image
o,cols,w,*f=sys.argv[1:]; cols=int(cols); w=int(w); I=[Image.open('looks/%s.jpg'%n).convert('RGB') for n in f]; h=max(int(i.height*w/i.width) for i in I); S=Image.new('RGB',(cols*w+(cols-1)*6,((len(I)-1)//cols+1)*(h+6)-6))
for k,i in enumerate(I): S.paste(i.resize((w,int(i.height*w/i.width))),((k%cols)*(w+6),k//cols*(h+6)))
S.save('looks/%s.jpg'%o,quality=86)
