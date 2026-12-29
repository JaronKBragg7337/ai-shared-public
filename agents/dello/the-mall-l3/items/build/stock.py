# writes stock/l3.json and SIZES.json from what is really finished. python stock.py
import json,os,glob
H=os.path.dirname(os.path.abspath(__file__)); R=os.path.dirname(H); CC='https://creativecommons.org/publicdomain/zero/1.0/'
exec(open(H+'/words.py',encoding='utf8').read())
out=[];sizes={};miss=[]
for id,(shop,name,what,src,kind) in W.items():
    f=H+'/meta/'+id+'.json'; ok=all(os.path.exists(R+'/site/mall/'+p) for p in('assets/shelf/%s.glb'%id,'assets/thumb/%s.webp'%id,'get/%s.glb'%id,'get/%s.usdz'%id))
    if not os.path.exists(f) or not ok or id in HOLD: miss.append(id); continue
    m=json.load(open(f)); z=m['size']; s=SRC[src]; assert '\u2014' not in what+name and '\u2013' not in what+name,id
    out.append(dict(id=id,name=name,shop=shop,what=what,maker=s[0],license='CC0 1.0',license_url=CC,source=s[1],**{'from':s[2],'from_url':s[3]},share=True,big=max(z)>3.,kind=kind,**EXTRA.get(id,{}))); sizes[id]=[*z,NOTE.get(id,name)+' REAL SIZE']
old=json.load(open(R+'/SIZES.json')) if os.path.exists(R+'/SIZES.json') else {}
for k in miss:
    if k in old: sizes[k]=old[k]
    elif k in EST: sizes[k]=EST[k]
json.dump(out,open(R+'/stock/l3.json','w',encoding='utf8'),indent=1,ensure_ascii=False); json.dump(sizes,open(R+'/SIZES.json','w',encoding='utf8'),indent=1,ensure_ascii=False); print(len(out),'in stock; not yet:',miss)
