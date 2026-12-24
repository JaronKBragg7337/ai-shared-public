# python thumbs.py out.jpg id id ...   a sheet of the shelf pictures
import sys,os; from PIL import Image,ImageDraw
d='C:/Users/lilli/AI-Shared/agents/dello/the-mall-stock/motors/site/mall/assets/thumb/'; out,*ids=sys.argv[1:]; s=int(os.environ.get('S','330')); c=min(int(os.environ.get('C','5')),len(ids)); r=(len(ids)+c-1)//c; S=Image.new('RGB',(c*s,r*(s+18)),(40,36,32)); D=ImageDraw.Draw(S)
for i,k in enumerate(ids):
    try: S.paste(Image.open(d+k+'.webp').resize((s,s)),(i%c*s,i//c*(s+18)))
    except Exception as e: print(k,e)
    D.text((i%c*s+8,i//c*(s+18)+s+3),k,fill=(255,240,220))
S.save(('C:/Users/lilli/AppData/Local/Temp/claude/s/317588541935/scratchpad/ware_motors/look/' if ':' not in out else '')+out,quality=88)
