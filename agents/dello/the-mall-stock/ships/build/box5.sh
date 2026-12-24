cd /c/Users/lilli/AI-Shared/agents/dello/the-mall-stock/ships
[ -n "$1" ] && bash build/bl.sh s_last.py $1 $2
cd ../fair; S=@C:/Users/lilli/AI-Shared/agents/dello/the-mall-stock/ships/site/mall/assets/shelf/
bash build/run2.sh build/f_views.py $S 'tv-news-truck-inside:-.6,.1,1.0:-.1,-1.5,.35:3.6|-1.2,.3,1.1:1.4,-.55,.35:2.4|.9,0,1.0:-1.2,-1.0,.3:2.0' 'cosmos-valhalla-camp:.1,0,.15:-.25,-1.5,.45:2.6|.55,-.3,.2:.2,-1.5,.35:1.0|-.3,-.2,.15:-.2,-1.5,.2:1.1' $(echo $2 | grep -q cabin && echo 'cosmos-crash-cabin')
