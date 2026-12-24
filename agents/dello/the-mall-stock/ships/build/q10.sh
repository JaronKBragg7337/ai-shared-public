until [ -f $TEMP/q9.done ]; do sleep 5; done; sleep 4
cd /c/Users/lilli/AI-Shared/agents/dello/the-mall-stock/ships
bash build/bl.sh s_news.py news-mug touch-oak-pail news-hologram-globe > $TEMP/news4.log 2>&1
bash build/bl.sh s_tv.py tv-paper-ball > $TEMP/tv6.log 2>&1
bash build/bl.sh s_suit.py cosmos-duty-helmet > $TEMP/suit3.log 2>&1
echo done > $TEMP/q10.done
