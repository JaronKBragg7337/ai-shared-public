cd /c/Users/lilli/AI-Shared/agents/dello/newsroom; FACE=1 timeout 100 node build/look.mjs out/f1.jpg joe:16 joe:33.1 alien:16 alien:33.1 2>&1 | cut -c1-300 | grep "!!"; timeout 90 node build/look.mjs out/l1.jpg joe:35 alien:69 joe:5 joe:44 2>&1 | cut -c1-200 | grep "!!"; python -c "
from PIL import Image
I=Image.open('out/f1.jpg'); L=Image.open('out/l1.jpg'); S=Image.new('RGB',(1500,1500))
for k in range(4): S.paste(I.crop((620,k*620,1240,k*620+620)).resize((500,500)),((k%2)*500+500,(k//2)*500))
S.paste(I.crop((0,0,620,1240)).resize((500,1000)),(0,0))
S.paste(L.crop((960,540,1920,1080)).resize((500,281)),(0,1000)); S.paste(L.crop((960,1080,1920,1620)).resize((500,281)),(500,1000)); S.paste(L.crop((960,1620,1920,2160)).resize((500,281)),(1000,1000)); S.save('out/f2.jpg',quality=88)"
