import sys; sys.path.insert(0,'.'); import hk; hk.DET=float(sys.argv[1]) if len(sys.argv)>1 else .5
import levels, collections
G=levels.make(); com=sum(g.tris() for n,g in G.items() if n[:3] not in('h1_','h2_','h3_')); print(com,{l:com+sum(g.tris() for n,g in G.items() if n.startswith(l+'_')) for l in('h1','h2','h3')}); print({n:g.tris() for n,g in G.items()})
for n in G:
    c=collections.Counter(); k=collections.Counter()
    for p in G[n].P: t=sum(len(f)-2 for f in p['F']); c[(p['mat'],t)]+=t; k[(p['mat'],t)]+=1
    if G[n].tris()>500: print(n,' '.join('%s:%dx%d'%(m,t,k[(m,t)]) for (m,t),v in c.most_common(11)))
