import sys; sys.argv=['x']
exec(open('wit.py').read().split("# every n from 35")[0])
bad=0; pat={}
for n in range(35,45001):
    j=max(k for k in range(len(thr)) if thr[k]<=n)
    t,per=tau_from_row1(witness_row1(Qs[j+1],n),n)
    pat[t]=pat.get(t,0)+1
    if t!=8+j: bad+=1
print("witness sweep 35..45000 mismatches:",bad,pat)
