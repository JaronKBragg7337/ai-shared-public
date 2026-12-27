import sys;from PIL import Image,ImageDraw
n,ids,c=sys.argv[1],sys.argv[2].split(','),int(sys.argv[3]);w,h=460,380;S=Image.new('RGB',(c*(w+4),((len(ids)+c-1)//c)*(h+4)));d=ImageDraw.Draw(S)
for i,k in enumerate(ids):
    x,y=(i%c)*(w+4),(i//c)*(h+4);S.paste(Image.open('shots/m/%s_%s.jpg'%(n,k)),(x,y));d.text((x+8,y+6),k,fill='white',stroke_width=2,stroke_fill='black')
S.save('shots/%s.jpg'%n,quality=86);print(S.size)
