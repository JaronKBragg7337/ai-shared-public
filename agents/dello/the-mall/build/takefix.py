# takes remade items into both copies. python build/takefix.py <helper folder> <id> [id…]
import json,os,shutil,sys,glob
D='C:/Users/lilli/AI-Shared/agents/dello/'; src=D+'the-mall-stock/'+sys.argv[1]; ids=sys.argv[2:]
F={q['id']:q for q in json.load(open(src+'/stock/fixes.json',encoding='utf8'))}
for M in('the-mall','the-mall-next'):
    R=D+M
    for i in ids:
        q=dict(F[i]); hit=0
        for f in glob.glob(R+'/stock/*.json'):
            L=json.load(open(f,encoding='utf8'))
            if not isinstance(L,list): continue
            for n,o in enumerate(L):
                if isinstance(o,dict) and o.get('id')==i:
                    L[n]={**o,**{k:v for k,v in q.items() if k not in('spot',)}}; hit+=1
                    json.dump(L,open(f,'w',encoding='utf8',newline='\n'),ensure_ascii=False,indent=1)
        for a in('assets/shelf/%s.glb','get/%s.glb','assets/thumb/%s.webp'):
            s=src+'/site/mall/'+a%i; assert os.path.exists(s),s; shutil.copyfile(s,R+'/site/mall/'+a%i)
        for m in(src+'/build/meta/%s.json'%i,src+'/meta/%s.json'%i):
            if os.path.exists(m): shutil.copyfile(m,R+'/build/meta/%s.json'%i); break
        else: print('no meta',i)
        u=R+'/site/mall/get/%s.usdz'%i
        print(M,i,'rows',hit,os.path.getsize(R+'/site/mall/assets/shelf/%s.glb'%i)//1024,'KB','old usdz there' if os.path.exists(u) else '')
