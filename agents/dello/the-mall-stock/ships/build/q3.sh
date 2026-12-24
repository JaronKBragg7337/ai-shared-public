until [ "$(grep -c TOOK $TEMP/news2.log 2>/dev/null)" = 7 ]; do sleep 5; done; sleep 6
cd /c/Users/lilli/AI-Shared/agents/dello/the-mall-stock/ships
bash build/bl.sh s_space.py rocket-full rocket-capsule rocket-sat-relay rocket-sat-weather rocket-sat-telescope rocket-station $(cat $TEMP/q3more 2>/dev/null) > $TEMP/space2.log 2>&1
