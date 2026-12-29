# one thing up close: python dg.py loot bag "cam" "to" lens
import sys; sys.argv=[sys.argv[0]]+sys.argv[1:]; a=sys.argv; import dry_gear as D
from PIL import Image
O=D.O; n=a[2].split(','); V=eval(a[3]); W=Image.new('RGB',(700*len(V),560))
for i,(c,t,l) in enumerate(V): D.dry.shot({k:D.G[k] for k in n},'x','',O+'a.jpg',size=(700,560),V_=(c,t,l)); W.paste(Image.open(O+'a.jpg'),(700*i,0))
W.save(O+'sheet1.jpg',quality=90)
