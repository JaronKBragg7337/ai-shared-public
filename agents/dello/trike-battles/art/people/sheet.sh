#!/bin/bash
# the contact sheet:  bash sheet.sh   ->  check.jpg
cd /c/Users/lilli/AI-Shared/agents/dello/trike-battles/art/people; A=p0,p1,p2,p3,p4,p5
python look.py out/k1.png sheet $A front,q,side,back h=420 w=200; python look.py out/k2.png face $A front,q d=1.0
python look.py out/k3.png strip p5:run,p4:climb,p1:carry side,front n=8 w=170 h=300; python look.py out/k4.png strip p2:pry,p3:swing,p1:down,p0:wake,p0:sleep,p3:drive,p4:crouch,p2:gunner,p5:wave,p3:jog,p2:cheer q n=8 w=170 h=260
python - <<'P'
from PIL import Image
a,b,c,d=[Image.open('out/k%d.png'%i) for i in(1,2,3,4)]; b=b.resize((int(b.size[0]*a.size[1]/b.size[1]),a.size[1])); r=Image.new('RGB',(c.size[0],c.size[1]+d.size[1]),'white'); r.paste(c,(0,0)); r.paste(d,(0,c.size[1])); k=a.size[1]/r.size[1]; r=r.resize((int(r.size[0]*k),a.size[1])); im=Image.new('RGB',(a.size[0]+b.size[0]+r.size[0],a.size[1]),'white'); im.paste(a,(0,0)); im.paste(b,(a.size[0],0)); im.paste(r,(a.size[0]+b.size[0],0)); im.save('check.jpg',quality=88); print(im.size)
P
