import sys; from PIL import Image,ImageDraw
D='C:/Users/lilli/AI-Shared/agents/dello/the-mall-stock/streets/site/mall/assets/thumb/'; ids=sys.argv[1:]; c=min(5,len(ids)); r=(len(ids)+c-1)//c; S=Image.new('RGB',(c*400,r*420),(40,36,32)); d=ImageDraw.Draw(S)
for i,k in enumerate(ids):
    try: S.paste(Image.open(D+k+'.webp').resize((400,400)),(i%c*400,i//c*420))
    except Exception as e: print(k,e)
    d.text((i%c*400+8,i//c*420+404),k,fill=(255,240,220))
S.save('C:/Users/lilli/AppData/Local/Temp/claude/s/317588541935/scratchpad/ware_streets/look.jpg',quality=88)
