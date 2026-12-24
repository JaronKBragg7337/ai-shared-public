import sys
from PIL import Image
out,cols,w=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]); I=[Image.open(n).convert('RGB') for n in sys.argv[4:]]; I=[i.resize((w,round(i.height*w/i.width)),Image.LANCZOS) for i in I]; h=max(i.height for i in I); rows=-(-len(I)//cols)
S=Image.new('RGB',(w*cols,h*rows),(60,60,60)); [S.paste(i,((k%cols)*w,(k//cols)*h)) for k,i in enumerate(I)]; S.save(out,quality=88)
