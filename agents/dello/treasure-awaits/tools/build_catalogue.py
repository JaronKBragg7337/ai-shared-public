# data/site.json + data/wiki.json -> src/DevilFruits/Catalogue.luau   (python tools/build_catalogue.py)
import json,re,os,urllib.parse
H=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); S=json.load(open(H+'/data/site.json',encoding='utf8')); W=json.load(open(H+'/data/wiki.json',encoding='utf8'))
W['dragon-dragon-fruit-model-nidhoggr'].update(title='Ryu Ryu no Mi, Model: Nidhöggr')
LIVE={'plume-plume-fruit':('smoke-smoke','Smoke-Smoke')}      # the prototype already calls this one Smoke-Smoke
CANON={'gold-gold-fruit':'film','luck-luck-fruit':'film','mini-mini-fruit':'anime','roll-roll-fruit':'anime','sickle-sickle-fruit':'anime','smelt-smelt-fruit':'anime','vision-vision-fruit':'event','whisper-whisper-fruit':'anime'}
q=lambda s:'"'+s.replace('\\','\\\\').replace('"','\\"')+'"'; rows=[]; seen=set()
strip=lambda s:re.sub(r'\s+',' ',re.sub(r'\{\{.*','',re.sub(r'\{\{[^{}]*\}\}','',s))).strip(' ;')
for slug,name,jp,kind,user,arc in S:
    w=W[slug]; base,_,model=slug.partition('-fruit'); model=re.sub(r'(^|-)(ancient-zoan|model)(?=-|$)','',model).strip('-'); base=base.replace('-jutsu',''); id=base+('-'+model if model else '')
    m=re.match(r"([A-Z][\w']*-[A-Z][\w']*)",name); key=m.group(1)+(': '+' '.join(x.capitalize() if x not in('no',) else x for x in model.split('-')) if model else '')
    if slug in LIVE: id,key=LIVE[slug]
    src=re.sub(r'\bfruit\b','Fruit',name).replace('Jutsu','Fruit'); src='Smoke-Smoke Fruit' if id=='smoke-smoke' else src
    ch=re.search(r'Chapter (\d+)',w['first']); ep=re.search(r'Episode (\d+)',w['first']); wu=strip(w['user']); u=wu if wu and not re.search(r'[();,]|----',wu) and len(wu)<40 else user
    if u=='Unknown': u=''
    k=kind.replace(' (unconfirmed)',''); also=[]
    for a in re.findall(r"[A-Z][\w']*-[A-Z][\w']*(?= Fruit)",strip(w['ename'].replace('{{','  {{')) if w['ename'] else '')+([ 'Plume-Plume'] if id=='smoke-smoke' else [])+(['Gol-Gol'] if id=='gold-gold' else []):
        b=a+(': '+key.split(': ')[1] if ': ' in key else '')
        if a!=key.split(':')[0] and b not in also: also.append(b)
    if id=='gum-gum': jp='Gomu Gomu no Mi'; also=['Human-Human: Nika']
    if slug=='bird-bird-fruit-model-albatross': jp='Tori Tori no Mi, Model: Albatross'
    assert id not in seen,id; seen.add(id); canon=CANON.get(slug,'manga'); assert canon!='manga' or ch or slug=='dragon-dragon-fruit-model-nidhoggr',slug
    f=[('id',q(id)),('key',q(key)),('source',q(src)),('japanese',q(jp)),('kind',q(k)),('user',q(u) if u else None),('chapter',ch.group(1) if ch and canon=='manga' else None),('episode',ep.group(1) if ep else None),('canon',q(canon)),('also','{ '+', '.join(map(q,also))+' }' if also else None),('site',q(slug)),('wiki',q(w['title'].replace(' ','_')))]
    rows.append((id,'\t{ '+', '.join('%s = %s'%x for x in f if x[1] is not None)+' },'))
rows.sort()
open(H+'/src/DevilFruits/Catalogue.luau','w',encoding='utf8',newline='\n').write('''--!strict
-- Every Devil Fruit on the list the team was given: %d of them. FACTS ONLY. Being in here does not mean the game has it: see Live.luau.
-- Made by tools/build_catalogue.py, so change that, not this file.
-- Names, kinds and users: onepiecedevilfruits.com. First appearance and manga / anime-only: One Piece Wiki. Read 12/28/2026. No text or pictures from either.
--   id        ours, for saving and for code. Never changes, even if the shown name does
--   key       what the player attribute DevilFruit holds
--   source    its name in the show        japanese  its Japanese name
--   canon     "manga", "anime" (only in the show), "film", "event"
--   chapter, episode   where it first appears (left out when it has none or it isn't known)
--   also      other English names for the same fruit
return {
%s
}
'''%(len(rows),'\n'.join(r for _,r in rows)))
print(len(rows),'fruits'); print('\n'.join(r for i,r in rows if i in('gum-gum','chop-chop','flame-flame','smoke-smoke','whisper-whisper','bird-bird-phoenix','dragon-dragon-nidhoggr','eleph-eleph-mammoth','float-float','straw-straw','glorp-glorp','mutt-mutt','cat-cat-saber-toothed-tiger')))
