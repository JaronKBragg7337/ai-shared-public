import sys; from PIL import Image
n,k,c,w=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]); I=[Image.open('out/d_%s%d.png'%(n,i)).convert('RGB') for i in range(k)]; h=int(I[0].size[1]*w/I[0].size[0]); r=-(-k//c); S=Image.new('RGB',(c*(w+4),r*(h+4)))
for i,a in enumerate(I): S.paste(a.resize((w,h)),((i%c)*(w+4),(i//c)*(h+4)))
S.save('out/d_%s.jpg'%n,quality=86)
