cd /c/Users/lilli/AI-Shared/agents/dello/newsroom; (timeout 40 node build/mzoom.mjs out/mz.png E,A,L,O $1 2>&1 | grep "!!" & timeout 50 node build/mouths.mjs out/mouths.jpg $1 2>&1 | cut -c1-300 & wait); python -c "
from PIL import Image
I=Image.open('out/mouths.jpg').resize((1368,792)); Z=Image.open('out/mz.png').convert('RGB').resize((1368,256)); S=Image.new('RGB',(1368,1050)); S.paste(Z,(0,0)); S.paste(I,(0,258)); S.save('out/m2.jpg',quality=88)"
