import os
from PIL import Image
N=[n for n in('0','aim','down','over','win1','win2','win3','prize') if os.path.exists('build/shots_tmp/claw_%s.png'%n)]
S=Image.new('RGB',(4*394,668*max(1,(len(N)+3)//4)))
for i,n in enumerate(N): S.paste(Image.open('build/shots_tmp/claw_%s.png'%n).convert('RGB').resize((390,664)),((i%4)*394,(i//4)*668))
S.save('build/shots_tmp/claw.jpg',quality=88)
