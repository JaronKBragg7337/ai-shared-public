#!/bin/bash
cd /c/Users/lilli/AI-Shared/agents/dello/the-mall-stock/ships; T=C:/Users/lilli/AppData/Local/Temp/claude/s/317588541935/scratchpad/ware_ships; H=C:/Users/lilli/AI-Shared/agents/dello/the-mall-stock/ships/site/mall/assets/shelf; export MSYS_NO_PATHCONV=1
bash build/bl.sh s_fixes.py space-cargo-crate space-gunship-model space-habitat-model 2>&1 | grep "SHELF\|Error\|CULL\|line" | cut -c1-230
bash build/bl.sh near.py $T/n5.jpg $H/space-cargo-crate.glb "-25,.45,1.1,.5,.5,.45" "-10,.2,3,.1,.4,.5" "75,.3,1.5,.7,.5,.5" 2>&1 | grep Error
bash build/bl.sh near.py $T/n6.jpg $H/space-habitat-model.glb "-30,.5,1.05,.5,.5,.4" "-12,.2,1.9,.35,.2,.4" "60,.4,1.4,.7,.5,.4" 2>&1 | grep Error
bash build/bl.sh near.py $T/n7.jpg $H/space-gunship-model.glb "-45,.4,1.1,.5,.5,.5" "165,.3,1.6,.4,.7,.6" "0,.2,1.8,.5,.4,.6" 2>&1 | grep Error
python -c "
from PIL import Image
I=[Image.open('$T/n%d.jpg'%k) for k in(5,6,7)]; W=Image.new('RGB',(I[0].width,sum(i.height for i in I))); y=0
for i in I: W.paste(i,(0,y)); y+=i.height
W.save('$T/n567.jpg',quality=88)"
echo done > $TEMP/q13.done
