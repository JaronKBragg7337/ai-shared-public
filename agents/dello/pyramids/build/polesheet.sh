cd /c/Users/lilli/AI-Shared/agents/dello/pyramids; H=${2:-http://127.0.0.1:8803}/lab/pyramids/explore/
bash /c/Users/lilli/AI-Shared/agents/dello/defender/build/heavy.sh "dello: look at the poles" timeout 110 node build/look.mjs ${1:-chromium} pole 390x844@2 $H "s=document.querySelector('[data-s=explore]').click();600" "o=document.querySelectorAll('#labs button')[2].click();4500" "n=PG.view.stop();Object.assign(PG.view,{la:82,lo:-30,r:7e6,t:0,h:0});4000" "sp=Object.assign(PG.view,{la:-86,lo:-30,r:5e6,t:0,h:0});4000" "near=Object.assign(PG.view,{la:86,lo:40,r:1.6e6,t:45,h:0});4000" "half=PG.LAY.put(450);Object.assign(PG.view,{la:82,lo:-30,r:7e6,t:0,h:0});2500" "chip=document.querySelector('#lay .x, #layx') && document.querySelector('[data-s=places]').click();1200" "chip2=document.querySelector('#places .x').click();1500" 2>&1 | grep -v "waiting for"; python -c "
from PIL import Image
L=['n','sp','near','half','chip2']; S=Image.new('RGB',(len(L)*392,844))
for i,k in enumerate(L): S.paste(Image.open('shots/pole_%s.png'%k).convert('RGB').resize((390,844)),(i*392,0))
S.save('shots/pole.jpg',quality=90)"
