# writes stock/fair.json from the table below, only for things whose shelf file is really there
import json,os
H=os.path.dirname(os.path.abspath(__file__)); R=os.path.dirname(H); J={i['id']:i for i in json.load(open('C:/Users/lilli/AI-Shared/agents/dello/the-mall-inventory/jobs/fair.json',encoding='utf8'))}
CC0='https://creativecommons.org/publicdomain/zero/1.0/'; FR={'The Tree (Christmas game)':('The Tree',None)}
# id: (name, words, job id, {extra})
L=json.load(open(H+'/f_words.json',encoding='utf8')); out=[]; miss=[]
for id,name,what,job,*x in L:
    x=x[0] if x else {}; j=J[job]; f=R+'/site/mall/assets/shelf/%s.glb'%id
    if not os.path.exists(f): miss.append(id); continue
    m=json.load(open(H+'/meta/%s.json'%id)); w=j['world']; unknown=j['license'].startswith('license not')
    e=dict(id=id,name=name,shop='fair',what=what,maker=j['maker'] if j['maker']!='Jaron Bragg (by the repo)' else 'Heartbeat Observatory',license='not settled' if unknown else 'CC0 1.0',license_url=None if unknown else CC0,source=x.pop('source','Built by our own code for '+w.replace(' (Christmas game)','')+', finished for The Mall'),world=w,share=not unknown,big=max(m['size'])>3,kind=j['kind']); e['from']=w.replace(' (Christmas game)',''); e['from_url']=j['site_path']; e.update(x); out.append(e)
json.dump(out,open(R+'/stock/fair.json','w',encoding='utf8'),indent=1,ensure_ascii=False); print(len(out),'in the list; not made yet:',miss)
over=[(json.load(open(H+'/meta/%s.json'%e['id']))[k]) for e in out for k in('id','size','tris','shelf_kb')]
for i in range(0,len(over),4): print(*over[i:i+4])
