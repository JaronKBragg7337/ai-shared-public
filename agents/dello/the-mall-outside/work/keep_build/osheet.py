# python osheet.py out.jpg height cols folder/name folder/name ...   (folder under work/)
import sys; from PIL import Image,ImageDraw,ImageFont
out,h,cols,*N=sys.argv[1:]; h=int(h); cols=int(cols); I=[]
for n in N:
    i=Image.open('work/%s.png'%n).convert('RGB'); i=i.resize((int(i.width*h/i.height),h),Image.LANCZOS); d=ImageDraw.Draw(i); d.rectangle((0,0,len(n)*6+6,13),fill=(0,0,0)); d.text((3,1),n,fill=(255,255,255)); I.append(i)
w=I[0].width+4; R=(len(I)+cols-1)//cols; S=Image.new('RGB',(w*cols,(h+4)*R),(20,20,20))
for k,i in enumerate(I): S.paste(i,(k%cols*w,k//cols*(h+4)))
S.save(out,quality=88); print(S.size)
