# Fable: literal witnesses, simulated with my own sparse recount from the FIRST TALLY (row 1).
from collections import Counter
import sys
def step(row, n):            # row: dict slot->value (nonzero only)
    c = Counter(row.values()); z = n - len(row)
    out = dict(c)
    if z: out[0] = out.get(0,0) + z   # values are >0 so key 0 absent before
    return out
def tau_from_row1(row1, n):  # returns tau of the WORD whose tally is row1 (word itself is not periodic unless...)
    seen = [row1]; 
    while True:
        nx = step(seen[-1], n)
        for r in range(len(seen)-1, -1, -1):
            if seen[r] == nx: return r + 1, len(seen) - r   # +1: word is step 0 (valid when r>=1 or tally itself not returning to word; see note)
        seen.append(nx)
def G(p):
    lab = [i+1 for i,m in enumerate(p) for _ in range(m)]
    lab.sort(reverse=True); return lab[1:]
def W(p): return sum((i+1)*v for i,v in enumerate(p))
def Wfast(p):   # W(G(p)) without building
    tot=0; s=sum(p)-1
    for v in p:
        tot += s*(s+1)//2; s -= v
    return tot
Q=[2,2,1,1,1]; Qs=[Q]
for j in range(5): Qs.append(G(Qs[-1]))
thr=[W(q) for q in Qs[1:]]
print("thresholds waits 8..12:", thr, "| lens", [len(q) for q in Qs])
q=Qs[5]; t13=Wfast(q); print("wait 13:", t13)
# wait 14, 15 by multiplicity-compressed recursion
def Gc(runs):  # runs: list of (value,count) for a decreasing list; returns runs of G
    # labels: positions; G = labels with multiplicity p_i, drop largest -> decreasing: label i repeated p_i
    out=[]; pos=0
    for v,c in runs:
        # positions pos+1..pos+c each with multiplicity v -> contributes labels (pos+1..pos+c) each v times
        out.append((pos+1,pos+c,v)); pos+=c
    return out, pos
def W_of_G_runs(runs):
    # s_i = (sum_{k>=i} p_k) - 1 ; total = sum_i T(s_i)
    tot=0; total=sum(v*c for v,c in runs); s=total-1
    for v,c in runs:
        # c terms: s, s-v, ..., s-(c-1)v ; sum T(x)= sum x(x+1)/2
        # closed form
        a=s; S1=c*a - v*c*(c-1)//2; S2=c*a*a - 2*a*v*(c*(c-1)//2) + v*v*((c-1)*c*(2*c-1)//6)
        tot += (S2+S1)//2; s -= v*c
    return tot
def runs_of(p):
    r=[]; 
    for v in p:
        if r and r[-1][0]==v: r[-1]=(v,r[-1][1]+1)
        else: r.append((v,1))
    return r
assert W_of_G_runs(runs_of(Qs[4]))==thr[4]
print("wait 13 (compressed):", W_of_G_runs(runs_of(Qs[5])))
# Q6 as runs: G(Q5) = labels 1..len(Q5), label i repeated Q5[i-1] times, minus largest, decreasing
p=Qs[5]; L=len(p)
runsQ6=[(i+1,p[i]) for i in range(L-2,-1,-1)]   # label L dropped (p[L-1]==1)
assert p[-1]==1
print("wait 14:", W_of_G_runs(runsQ6))
# Q7 runs: positions in Q6 are blocks; label index ranges with multiplicity = value
runsQ7=[]; pos=0; blocks=[]
for v,c in runsQ6: blocks.append((pos+1,pos+c,v)); pos+=c
# G(Q6): label i (1..pos) repeated Q6[i-1] times, drop the largest label (pos, multiplicity 1), decreasing by label
assert runsQ6[-1][0]==1
tot=0; total=sum(v*c for v,c in runsQ6); # W(G(Q7)) needs Q7 as list of (label, mult) decreasing label: each label is its own run
# stream: Q7 entries decreasing: label i with multiplicity Q6[i-1]; W(G(Q7)) = sum_i T(s_i) over ENTRIES of Q7
# entries of Q7 = sum(Q6)-1 items; group: label i appears m_i times; consecutive entries equal value i
N7=total-1; sumQ7=sum(((a+b)*(b-a+1)//2)*v for a,b,v in blocks) - pos
s=sumQ7-1; tot=0
for a,b,v in reversed(blocks):
    for lab in range(b,a-1,-1):
        m = v - (1 if lab==pos else 0)
        if m<=0: continue
        c=m; vv=lab; A=s
        S1=c*A - vv*c*(c-1)//2; S2=c*A*A - 2*A*vv*(c*(c-1)//2) + vv*vv*((c-1)*c*(2*c-1)//6)
        tot += (S2+S1)//2; s -= vv*c
print("wait 15:", tot)
def witness_row1(c, n):
    row={}; slot=1
    # tally: c_i copies of integer i; place them in slots 1.. (any slots), single largest raised by n-W
    Wc=W(c); L=len(c); assert c[-1]==1 and n>=Wc
    for i,ci in enumerate(c, start=1):
        val = i + (n-Wc if i==L else 0)
        for _ in range(ci): row[slot]=val; slot+=1
    assert sum(row.values())==n and max(row.values())<n and slot-1<n
    return row
# every n from 35 to 1314: best construction available
bad=0
for n in range(35,1315):
    j=max(k for k in range(len(thr)) if thr[k]<=n)
    t,per=tau_from_row1(witness_row1(Qs[j+1],n),n)
    if t!=8+j: bad+=1; print("MISMATCH",n,t)
print("witness waits for all n in 35..1314 match 8/9/10 pattern:", bad==0)
for j,n0 in enumerate(thr):
    for n in (n0, n0+1, n0+7, 2*n0+3):
        t,per=tau_from_row1(witness_row1(Qs[j+1],n),n); print("wait",8+j,"n",n,"-> tau",t,"period",per)
