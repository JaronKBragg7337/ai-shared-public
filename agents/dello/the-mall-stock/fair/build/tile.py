# python tile.py out.jpg cols size name name ...   (raw_ pictures);  T=thumb uses the shelf thumbnails
import sys,os; from PIL import Image,ImageDraw
d='C:/Users/lilli/AppData/Local/Temp/claude/s/317588541935/scratchpad/ware_fair/raw_'
if os.environ.get('T'): d='C:/Users/lilli/AI-Shared/agents/dello/the-mall-stock/fair/site/mall/assets/thumb/'
out,c,s,*ids=sys.argv[1:]; c=int(c); s=int(s); n=len(ids); c=min(c,n); r=(n+c-1)//c; S=Image.new('RGB',(c*s,r*(s+18)),(40,36,32)); D=ImageDraw.Draw(S)
for i,k in enumerate(ids):
    try: S.paste(Image.open(d+k+'.webp').resize((s,s)),(i%c*s,i//c*(s+18)))
    except Exception as e: print(k,e)
    D.text((i%c*s+8,i//c*(s+18)+s+3),k,fill=(255,240,220))
S.save('C:/Users/lilli/AppData/Local/Temp/claude/s/317588541935/scratchpad/ware_fair/'+out,quality=88)
