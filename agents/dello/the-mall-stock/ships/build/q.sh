# waits for tv4 of the earlier chain, then bakes the next lists one after another
until grep -q "TOOK tv-inventor-drone" $TEMP/tv4.log 2>/dev/null; do sleep 5; done
cd /c/Users/lilli/AI-Shared/agents/dello/the-mall-stock/ships
bash build/bl.sh s_space.py > $TEMP/space.log 2>&1
bash build/bl.sh s_origin.py > $TEMP/origin.log 2>&1
bash build/bl.sh s_cosmos.py cosmos-space-elevator cosmos-old-lander cosmos-solar-table cosmos-array-stone cosmos-drill-rig > $TEMP/cos5.log 2>&1
bash build/bl.sh s_tv.py tv-paper-ball tv-golden-record tv-pioneer-plaque tv-voyager-probe tv-pioneer-probe tv-voyager-real tv-pioneer-real > $TEMP/tv5.log 2>&1
grep -h "SHELF\|FAIL" $TEMP/space.log $TEMP/origin.log $TEMP/cos5.log $TEMP/tv5.log | cut -c1-150
