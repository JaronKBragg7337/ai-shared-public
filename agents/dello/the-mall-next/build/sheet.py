import sys; from PIL import Image,ImageDraw
n=sys.argv[2:]; k=int(len(n)>6)+1; c=(len(n)+k-1)//k; S=Image.new('RGB',(c*394,k*848)); D=ImageDraw.Draw(S)
for i,a in enumerate(n):
    try: S.paste(Image.open('build/shots_tmp/r5_%s.jpg'%a).convert('RGB'),(i%c*394,i//c*848)); D.text((i%c*394+8,i//c*848+100),a,fill=(255,60,60))
    except Exception as e: print(a,e)
S.save(sys.argv[1],quality=84)
