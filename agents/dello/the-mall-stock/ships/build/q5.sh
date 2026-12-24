until [ -f $TEMP/q4.done ]; do sleep 5; done; sleep 4
cd /c/Users/lilli/AI-Shared/agents/dello/the-mall-stock/ships
bash build/bl.sh s_suit.py > $TEMP/suit2.log 2>&1
S=C:/Users/lilli/AI-Shared/agents/dello/the-mall-stock/ships/site/mall/get
bash build/bl.sh near.py /n2.jpg $S/cosmos-meridian.glb "35,.12,3,.5,0,.4" "-35,.12,2.2,.5,.5,.6" "60,.3,2,.5,.5,.5" > $TEMP/near2.log 2>&1
echo done > $TEMP/q5.done
