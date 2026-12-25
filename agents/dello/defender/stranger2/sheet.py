import sys
from PIL import Image
D='C:/Users/lilli/AI-Shared/agents/dello/defender/stranger2/'
out=sys.argv[1]; fs=sys.argv[2:]
ims=[Image.open(D+f).convert('RGB') for f in fs]
w=360; ims=[i.resize((w,int(i.height*w/i.width))) for i in ims]
S=Image.new('RGB',(w*len(ims)+6*(len(ims)-1),max(i.height for i in ims)),(255,0,255))
x=0
for i in ims: S.paste(i,(x,0)); x+=w+6
S.save(D+out,quality=85); print(out,S.size)
