# Improved something in the mall? This says every world that uses the same thing (P-0237). Looks for the actual files, never guesses. Writes build/where_used.json: id -> [[world, address], ...], the first one is where it came from.
import json,re,subprocess
R='C:/Users/lilli/Projects/heartbeat-observatory'; H='C:/Users/lilli/AI-Shared/agents/dello/the-mall/'
W=[('games/corner-cafe/','Corner Cafe','/games/corner-cafe/'),('lab/kingdom/','Kingdom','/lab/kingdom/'),('games/last-light/','Last Light','/games/last-light/'),('games/prism-court/','Prism Court','/games/prism-court/'),('games/turkey-trouble/','Turkey Trouble','/games/turkey-trouble/'),('games/the-cosmos/','The Cosmos','/games/the-cosmos/'),('render/scenes/','hb-render (our own renderer)','/render/')]
F=[f for f in subprocess.run(['git','-C',R,'ls-files'],capture_output=True,text=True).stdout.split('\n') if f]; out={}
for q in json.load(open(H+'site/mall/assets/stock.json',encoding='utf8'))['items']:
    if q.get('from') and q.get('from_url')!='/mall/': out[q['id']]=[[q['from'],q['from_url']]]
    m=re.search(r'polyhaven\.com/a/([A-Za-z0-9_]+)',q.get('source') or '')
    if not m or q.get('kind')=='link': continue
    k=m.group(1); G=subprocess.run(['git','-C',R,'grep','-il','-w','--',k,'--','*.js','*.mjs','*.html','render/scenes/*.json'],capture_output=True,text=True).stdout.split(); L=[[n,u] for p,n,u in W if any(f.startswith(p) for f in G) and u!=q.get('from_url')]
    if L: out[q['id']]=out.get(q['id'],[])+L
json.dump(out,open(H+'build/where_used.json','w'),indent=0); print(len(out),'things in the mall also live in another world')
