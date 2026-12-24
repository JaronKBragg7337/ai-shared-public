until [ -f $TEMP/q8.done ]; do sleep 5; done; sleep 4
export MSYS_NO_PATHCONV=1
T=C:/Users/lilli/AppData/Local/Temp/claude/s/317588541935/scratchpad/ware_ships; S=C:/Users/lilli/AI-Shared/agents/dello/the-mall-stock/ships/site/mall/get
cd /c/Users/lilli/AI-Shared/agents/dello/the-mall-stock/ships
bash build/bl.sh near.py $T/n2.jpg $S/cosmos-meridian.glb "35,.12,3,.5,0,.4" "-35,.12,2.2,.5,.5,.6" "60,.3,2,.5,.5,.5" > $TEMP/near2.log 2>&1
bash build/bl.sh near.py $T/n3.jpg $S/cosmos-moon-carrier.glb "-35,.1,1.2,.5,.5,.5" "90,.1,1.2,.5,.5,.5" "180,.1,1.2,.5,.5,.5" > $TEMP/near3.log 2>&1
echo done > $TEMP/q9.done
