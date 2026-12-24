until [ "$(grep -c TOOK $TEMP/space2.log 2>/dev/null)" = 16 ]; do sleep 5; done; sleep 6
cd /c/Users/lilli/AI-Shared/agents/dello/the-mall-stock/ships
bash build/bl.sh s_cosmos.py cosmos-drill-rig > $TEMP/cos6.log 2>&1
bash build/bl.sh bincheck.py none > $TEMP/bins.log 2>&1
bash build/bl.sh near.py C:/Users/lilli/AppData/Local/Temp/claude/s/317588541935/scratchpad/ware_ships/n2.jpg cosmos-meridian.glb "35,.12,3,.5,0,.4" "-35,.12,2.2,.5,.5,.6" "60,.3,2,.5,.5,.5" > $TEMP/near2.log 2>&1
echo done > $TEMP/q4.done
