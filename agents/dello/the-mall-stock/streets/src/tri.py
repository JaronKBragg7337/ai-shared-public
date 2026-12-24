import sys; sys.argv=['x','h-B05','0','0']; exec(open('src/pieces.py').read().split("par={}")[0])
al=np.concatenate([v for v,_,m in P if not any(q in m for q in('leaf','bark'))]); lo,hi=al.min(0),al.max(0); c=np.array([(lo[0]+hi[0])/2,(lo[1]+hi[1])/2,0])
for v,I,m in P:
    if 'concrete' not in m: continue
    for t in I:
        q=(v[t]-c).round(2)
        if q[:,2].max()<=1.2 and (np.ptp(q[:,0])>6 or np.ptp(q[:,1])>6): print(m,q.tolist())
