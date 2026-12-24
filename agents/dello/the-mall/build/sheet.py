import sys;from PIL import Image,ImageDraw
out,h,*N=sys.argv[1:];h=int(h);I=[Image.open('build/shots_tmp/%s.png'%n).convert('RGB') for n in N];I=[i.resize((int(i.width*h/i.height),h),3) for i in I];S=Image.new('RGB',(sum(i.width+3 for i in I),h));x=0
for i in I: S.paste(i,(x,0));x+=i.width+3
S.save('build/shots_tmp/'+out,quality=90);print(S.size)
