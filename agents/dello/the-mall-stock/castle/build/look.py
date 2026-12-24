import sys,os; from PIL import Image,ImageDraw
d=os.path.dirname(os.path.abspath(__file__))+'/../site/mall/assets/thumb/'; out,c,w,*ids=sys.argv[1:]; c,w=int(c),int(w); n=len(ids); r=(n+c-1)//c; S=Image.new('RGB',(c*w,r*(w+16)),(40,36,32)); D=ImageDraw.Draw(S)
for i,k in enumerate(ids):
    try: S.paste(Image.open(d+k+'.webp').resize((w,w),3),(i%c*w,i//c*(w+16)))
    except Exception as e: print(k,e)
    D.text((i%c*w+6,i//c*(w+16)+w+2),k,fill=(255,240,220))
S.save(out,quality=88)
