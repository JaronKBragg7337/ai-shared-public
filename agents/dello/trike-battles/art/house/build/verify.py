# python verify.py : reads the finished files back: names, sizes, origins, and that people can walk through
import struct, json, os, sys, numpy as np; from flat import load, HERE
A_=HERE+'/../../../site/lab/trike-battles/a/house/'; ok=True
def say(c,t):
    global ok; ok&=bool(c); print(('ok   ' if c else 'BAD  ')+t)
def read(f): b=open(A_+f,'rb').read(); n=struct.unpack('<I',b[12:16])[0]; return json.loads(b[20:20+n]),len(b)
NEED=dict(house=['cradle','deck','room','seat','lever_L','lever_R','lid','chest','lamp','ladder_L','ladder_R','flag','flag2']+['h%d_%s'%(i,k) for i in(1,2,3) for k in('wall_f','wall_b','wall_l','wall_r','roof')],far=['h1','h2','h3'],gear=['thumper%d'%i for i in(1,2,3)]+['th%d_turn'%i for i in(1,2,3)]+['th%d_tilt'%i for i in(1,2,3)]+['ram%d@head'%i for i in(1,2,3)]+['leg%d@%s%s'%(k,b,s) for k in(1,2) for b in('meta','radius') for s in 'LR']+['wrench','pack1','pack2','pack3'],loot=['crate','crate_open','toolbox','toolbox_open','cells','cells_open','safe','safe_open','bag','haul','scrap','part','cell'])
TRI=dict(house=45000,house_s=18000,loot=12000,gear=1e9,house_far=1700); MB=dict(house=6,house_s=2.5,house_far=.5,gear=2,loot=1)
for f,need in(('house',NEED['house']),('house_s',NEED['house']),('house_far',NEED['far']),('gear',NEED['gear']),('loot',NEED['loot'])):
    if not os.path.exists(A_+f+'.glb'): say(0,f+'.glb is missing'); continue
    j,sz=read(f+'.glb'); N={n['name']:n for n in j['nodes']}; miss=[n for n in need if n not in N]; say(not miss,'%s.glb %.2f MB, %d pieces, missing: %s'%(f,sz/1e6,len(N),miss or 'none')); say(sz/1e6<MB[f],'%s under %.1f MB'%(f,MB[f])); T={}
    for n,d in N.items():
        if 'mesh' in d: p=j['meshes'][d['mesh']]['primitives'][0]; T[n]=j['accessors'][p['indices']]['count']//3
    if f in('house','house_s'): com=sum(v for n,v in T.items() if n[0]!='h'); L={k:com+sum(v for n,v in T.items() if n.startswith(k)) for k in('h1','h2','h3')}; say(max(L.values())<=TRI[f]*1.02,'%s triangles with one level showing: %s (limit %d)'%(f,L,TRI[f]))
    elif f=='house_far': say(max(T[k] for k in need)<=TRI[f],'far triangles %s'%T)
    else: say(sum(T.values())<=TRI[f],'%s triangles %d'%(f,sum(T.values())))
    if f=='loot':
        for n,w in dict(crate=(.8,.55,.55),toolbox=(.55,.3,.3),cells=(.4,.3,.35),safe=(.9,1.2,.8)).items(): a=j['accessors'][j['meshes'][N[n]['mesh']]['primitives'][0]['attributes']['POSITION']]; s=[round(q-p,2) for p,q in zip(a['min'],a['max'])]; say(all(abs(x-y)<.09 for x,y in zip(s,w)) and abs(a['min'][1])<.02,'%s is %s, wanted %s, bottom at %.3f'%(n,s,list(w),a['min'][1]))
    if f=='house':
        for n in('lid','lever_L','lever_R','lamp','ladder_L','ladder_R','flag','flag2','seat','chest'): a=j['accessors'][j['meshes'][N[n]['mesh']]['primitives'][0]['attributes']['POSITION']]; print('     ',n,'at',N[n].get('translation'),'from',[round(x,2) for x in a['min']],'to',[round(x,2) for x in a['max']])
H=json.load(open(A_+'house.json'))
for what in('full','lite'):
    try: M=load(HERE+'/../out/geo_%s.npz'%what)
    except Exception: continue
    lo,hi=M.P.min(1),M.P.max(1); 
    def inbox(b0,b1,skip=()): k=((hi>np.array(b0))&(lo<np.array(b1))).all(1); return sorted({M.names[i] for i in M.ob[k]}-set(skip))
    say(not inbox((-.48,.30,5.25),(.48,3.10,6.95),()),'%s: the way through the room is clear: %s'%(what,inbox((-.48,.30,5.25),(.48,3.10,6.95))))
    for nm,y0,y1 in(('front door',.05,.27),('back door',3.13,3.40)): c=inbox((-.40,y0,5.25),(.40,y1,7.0)); say(not c,'%s: %s clear: %s'%(what,nm,c))
    c=inbox((-1.6,3.62,5.25),(1.6,4.15,7.0)); say(not c,'%s: back porch clear: %s'%(what,c)); z=float(M.P[...,2].max()); print('      highest point %.2f'%z); k=[n for i,n in enumerate(M.names) if n not in('ladder_L','ladder_R','cradle')]; b=M.P[np.isin(M.ob,[M.names.index(n) for n in k])]; print('      lowest point without ladders and straps %.2f'%b[...,2].min())
    t=M.P[M.ob==M.names.index('cradle')]; q=t[(t[...,1]>3.4)&(np.abs(t[...,0])<1.8)]; say(q[...,2].min()>4.55,'%s: tail has room, lowest at the back %.2f'%(what,q[...,2].min()))
print('ALL GOOD' if ok else 'SOMETHING IS WRONG')
