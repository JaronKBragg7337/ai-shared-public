import sys,json; sys.path.insert(0,'build/shots_tmp')
from ed import ed
ed('stock.js',[("else M.st.probes.at(e.x,e.y,e.z,e.v.ac.value);};","else M.st.probes.at(e.x,e.y,e.z,e.v.ac.value);if(e.it.glow)for(const v of e.v.ac.value)v.multiplyScalar(e.it.glow);};")])
f='stock/rides.json'; L=json.load(open(f,encoding='utf8'))
for q in L:
    if q['id']=='claw-machine': q['glow']=1.7
json.dump(L,open(f,'w',encoding='utf8'),ensure_ascii=False,indent=1)
