# Facts only (names, kind, user, first appearance), no text or pictures from either site.
# 1) the 151 fruits listed at onepiecedevilfruits.com, saved from the browser on 12/28/2026  -> data/site.json
# 2) the One Piece Wiki's own fact box for each one, to tell manga from anime-only and film -> data/wiki.json
import json,re,sys,glob,os,urllib.request,urllib.parse,time
H=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if not os.path.exists(H+'/data/site.json'):
    f=sys.argv[1]; best=None
    for l in open(f,encoding='utf8'):
        if 'age-age-fruit' in l and 'wring-wring-fruit' in l:
            m=re.search(r'\[\[\\+"age-age-fruit.*?\]\]',l)
            if m:
                s=m.group(0)
                while '\\"' in s: s=s.replace('\\\\','\\').replace('\\"','"') if '\\\\' in s else s.replace('\\"','"')
                try: best=json.loads(s)
                except Exception as e: print('no',e)
    json.dump(best,open(H+'/data/site.json','w',encoding='utf8'),ensure_ascii=False,indent=0); print('site',len(best))
S=json.load(open(H+'/data/site.json',encoding='utf8')); FIX={'Tori Tori no Mi, Model: Arubatorosu':'Tori Tori no Mi, Model: Albatross','Mushi Mushi no Mi, Model: Suzumebachi':'Mushi Mushi no Mi, Model: Suzumebachi','Neko Neko no Mi, Model: Saber Tiger':'Neko Neko no Mi, Model: Saber Tiger','Ryu Ryu no Mi, Model: Torikeratopusu':'Ryu Ryu no Mi, Model: Triceratops','Inu Inu no Mi, Model: Kyubi no Kitsune':'Inu Inu no Mi, Model: Kyubi no Kitsune','Zo Zo no Mi':'Zou Zou no Mi','Ryu Ryu no Mi, Model: Nizuhoggu':'Ryu Ryu no Mi, Model: Nidhoggr','Sara Sara no Mi, Model: Ahorotoru':'Sara Sara no Mi, Model: Axolotl','Kumo Kumo no Mi Model Rosamygale Grauvogeli':'Kumo Kumo no Mi, Model: Rosamygale Grauvogeli','Uo Uo no Mi, Model: Seiryu':'Uo Uo no Mi, Model: Seiryu'}
def api(titles):
    q=urllib.parse.urlencode(dict(action='query',prop='revisions|categories',rvprop='content',rvsection=0,cllimit=500,redirects=1,format='json',titles='|'.join(titles)))
    r=urllib.request.Request('https://onepiece.fandom.com/api.php?'+q,headers={'User-Agent':'Mozilla/5.0 (research script)'}); return json.load(urllib.request.urlopen(r,timeout=30))
T={r[0]:FIX.get(r[2],r[2]) for r in S}; out={}; L=sorted(set(T.values()))
for i in range(0,len(L),25):
    d=api(L[i:i+25])['query']; ren={x['from']:x['to'] for x in d.get('normalized',[])+d.get('redirects',[])}
    pg={p['title']:p for p in d['pages'].values()}
    for t in L[i:i+25]:
        u=t
        while u in ren: u=ren[u]
        p=pg.get(u); w=(p or {}).get('revisions',[{}])[0].get('*','') if p else ''
        g=lambda k:(re.sub(r'<ref.*?(/>|</ref>)|\{\{Qref.*?\}\}','',(re.search(r'\|\s*'+k+r'\s*=\s*(.*?)\n\s*[|}]',w,re.S) or [None,''])[1],flags=re.S)).strip()
        clean=lambda s:re.sub(r'\s+',' ',re.sub(r'<[^>]*>',' ',re.sub(r'\[\[(?:[^\]|]*\|)?([^\]]*)\]\]',r'\1',re.sub(r"'''?",'',s)))).strip()
        out[t]=dict(title=u,found=bool(w),first=clean(g('first')),type=clean(g('type')),user=clean(g('user')),ename=clean(g('ename')),cats=[c['title'][9:] for c in (p or {}).get('categories',[])],noncanon=bool(re.search(r'non-?canon',w,re.I)))
    time.sleep(.5)
json.dump({s:out[t] for s,t in T.items()},open(H+'/data/wiki.json','w',encoding='utf8'),ensure_ascii=False,indent=0)
miss=[(s,t) for s,t in T.items() if not out[t]['found']]; print('missing',miss)
for s,t in T.items():
    o=out[t]
    if 'Chapter' not in o['first']: print(s,'|',o['title'],'|',o['first'],'|',o['cats'],o['noncanon'])
