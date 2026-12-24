import sys; sys.path.insert(0,'build/shots_tmp')
from ed import ed
ed('stock.js',[("me.h-Math.PI/2+Math.PI+.35","me.h-Math.PI/2+.35")])
ed('play.js',[
("st.probes.at(e.x,e.y,e.z,m.ac.value);G.add(m.g);","st.probes.at(e.x,e.y,e.z,m.ac.value);for(const v of m.ac.value)v.multiplyScalar(2.1);G.add(m.g);"),
("o.acts=()=>[['Drop the claw',go,1],","o.acts=()=>[...(o.ph==='aim'?[['Drop the claw',go,1]]:[]),"),
("then drop.',6500);}","then drop.',4200);}"),
])
