until [ -f $TEMP/q10.done ]; do sleep 5; done; sleep 4
cd /c/Users/lilli/AI-Shared/agents/dello/the-mall-stock/ships
bash build/bl.sh s_cosmos.py cosmos-ore-bins > $TEMP/cos8.log 2>&1
echo done > $TEMP/q11.done
