until [ -f $TEMP/q11.done ]; do sleep 5; done; sleep 4
export MSYS_NO_PATHCONV=1
T=C:/Users/lilli/AppData/Local/Temp/claude/s/317588541935/scratchpad/ware_ships; S=C:/Users/lilli/AI-Shared/agents/dello/the-mall-stock/ships/site/mall/get
cd /c/Users/lilli/AI-Shared/agents/dello/the-mall-stock/ships
bash build/bl.sh s_cosmos.py cosmos-moon-carrier > $TEMP/cos9.log 2>&1
bash build/bl.sh s_ships.py cosmos-meridian > $TEMP/mer.log 2>&1
bash build/bl.sh near.py $T/n4.jpg $S/cosmos-moon-carrier.glb "-35,.25,1.1,.5,.5,.45" "150,.25,1.1,.5,.5,.45" "-80,.1,1.6,.5,.4,.45" > $TEMP/near4.log 2>&1
echo done > $TEMP/q12.done
