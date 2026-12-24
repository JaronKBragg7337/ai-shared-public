until [ -f $TEMP/q6.done ]; do sleep 5; done; sleep 4
cd /c/Users/lilli/AI-Shared/agents/dello/the-mall-stock/ships
bash build/bl.sh s_space.py rocket-capsule rocket-sat-relay rocket-sat-weather rocket-sat-telescope > $TEMP/space3.log 2>&1
echo done > $TEMP/q7.done
