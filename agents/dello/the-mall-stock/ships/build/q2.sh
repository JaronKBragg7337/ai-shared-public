until [ "$(grep -c TOOK $TEMP/tv5.log 2>/dev/null)" = 7 ]; do sleep 5; done; sleep 6
cd /c/Users/lilli/AI-Shared/agents/dello/the-mall-stock/ships
bash build/bl.sh s_suit.py > $TEMP/suit.log 2>&1
bash build/bl.sh s_news.py tv-vex-robot tv-news-desk news-morning-team news-hologram-globe news-mug robot-mec-01 touch-oak-pail > $TEMP/news2.log 2>&1
grep -h "SHELF\|FAIL" $TEMP/suit.log $TEMP/news2.log | cut -c1-150
