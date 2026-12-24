until [ -f $TEMP/q7.done ]; do sleep 5; done; sleep 4
cd /c/Users/lilli/AI-Shared/agents/dello/the-mall-stock/ships
bash build/bl.sh s_cosmos.py cosmos-drill-rig > $TEMP/cos7.log 2>&1
bash build/bl.sh bincheck.py none > $TEMP/bins.log 2>&1
bash build/bl.sh s_space.py syl-astronaut syl-astronaut-blue > $TEMP/space4.log 2>&1
echo done > $TEMP/q8.done
