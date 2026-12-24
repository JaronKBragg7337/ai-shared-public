import sys,json
from PIL import Image,ImageDraw
L=json.load(open(sys.argv[1])); tag=sys.argv[2]; per=int(sys.argv[3]) if len(sys.argv)>3 else 14
for k in range(0,len(L),per):
    Q=L[k:k+per]; S=Image.new('RGB',(7*280,((len(Q)+6)//7)*462)); d=ImageDraw.Draw(S)
    for n,q in enumerate(Q):
        try: S.paste(Image.open('shots_tmp/%s/%s.png'%(tag,q[0])).convert('RGB').resize((278,442)),((n%7)*280,(n//7)*462+18)); d.text(((n%7)*280+4,(n//7)*462+3),q[0],fill='white')
        except Exception as e: print(q[0],e)
    S.save('shots_tmp/%s_%d.jpg'%(tag,k//per),quality=90)
print((len(L)+per-1)//per,'sheets')
