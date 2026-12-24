import json,re,sys
from PIL import Image,ImageDraw
a,b=int(sys.argv[1]),int(sys.argv[2]); R=[json.loads(l) for l in open('sweep.jsonl',encoding='utf8')][a:b]
W=15; S=Image.new('RGB',(W*132,((len(R)+W-1)//W)*302),(90,0,90)); D=ImageDraw.Draw(S)
for i,d in enumerate(R):
    try: m=Image.open('shots/'+(re.sub('[^a-zA-Z0-9]+','_',d['u']) or 'home')+'.jpg').convert('RGB').resize((130,281))
    except Exception: continue
    x,y=(i%W)*132,(i//W)*302; S.paste(m,(x,y+18)); D.text((x+2,y+3),d['u'].replace('games/','g/').replace('live-systems','ls').replace('tidemark-72','t72')[-22:],fill='white')
S.save('sheet.jpg',quality=88); print(len(R),S.size)
