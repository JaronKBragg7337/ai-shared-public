"""Two pictures stacked for a phone, old engine on top:  python pair.py <old> <new> <out>   (names in out/dello)"""
import sys; from PIL import Image,ImageDraw,ImageFont
D='C:/Users/lilli/Projects/hb-render-dello/out/dello/'; a,b,o=sys.argv[1:4]; A,B=(Image.open(D+x+'.png').convert('RGB') for x in(a,b)); W,H=A.size; B=B.resize((W,H)); T=84
S=Image.new('RGB',(W,2*(H+T)),(24,21,18)); d=ImageDraw.Draw(S); f=ImageFont.truetype('C:/Windows/Fonts/segoeuib.ttf',44)
for i,(im,t) in enumerate(((A,'Before: the engine as it was'),(B,'After: the new pieces on'))): d.text((28,i*(H+T)+12),t,fill=(244,234,214),font=f); S.paste(im,(0,i*(H+T)+T))
S.save(D+o+'.jpg',quality=92); print(o,S.size)
