#!/bin/bash
cd /c/Users/lilli/AI-Shared/agents/dello/the-mall-stock/ships
bash build/bl.sh s_cosmos.py cosmos-ore-bins
export DRY=1
for f in s_cosmos s_ships s_space s_news s_origin s_suit s_tv; do echo "== $f"; bash build/bl.sh $f.py; done
echo done > $TEMP/q14.done
