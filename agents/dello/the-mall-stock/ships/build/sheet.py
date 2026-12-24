# contact sheet of the finished shelf pictures: python build/sheet.py OUT.jpg COLS SIZE id ...
import sys,os; from PIL import Image,ImageDraw; R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+'/site/mall/assets/thumb/'
out,c,s,ids=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),sys.argv[4:]; S=Image.new('RGB',(c*(s+6),((len(ids)+c-1)//c)*(s+22)),(28,28,28)); d=ImageDraw.Draw(S)
for i,n in enumerate(ids):
    x,y=i%c*(s+6),i//c*(s+22)
    try: q=Image.open(R+n+'.webp').convert('RGBA'); q.thumbnail((s,s)); b=Image.new('RGBA',(s,s),(214,206,194,255)); b.alpha_composite(q,((s-q.width)//2,(s-q.height)//2)); S.paste(b.convert('RGB'),(x,y))
    except Exception as e: d.text((x+9,y+9),'missing',fill=(255,90,90))
    d.text((x+4,y+s+4),n,fill=(230,220,200))
S.save(out,quality=88)
