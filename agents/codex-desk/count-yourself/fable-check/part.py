# Fable: partial-recount graphs, own code. One snapshot per move; each slot keeps old or takes its count.
from itertools import product
def H(x):
    n=len(x); h=[0]*n
    for v in x: h[v]+=1
    return tuple(h)
def moves(x, allowed):
    n=len(x); h=H(x); diff=[i for i in range(n) if h[i]!=x[i]]
    out=set(); base=sum(x)
    # subset enumeration via DFS over differing slots
    def rec(k,cur,s):
        if k==len(diff):
            if s in allowed and tuple(cur)!=x and max(cur)<n: out.add(tuple(cur))
            return
        i=diff[k]; rec(k+1,cur,s)
        old=cur[i]; cur[i]=h[i]; rec(k+1,cur,s+h[i]-old); cur[i]=old
    rec(0,list(x),base); return out
def explore(start, allowed, once_extra=None):
    seen={start}; todo=[start]; edges=0; fixed=[]
    while todo:
        x=todo.pop()
        if H(x)==x: fixed.append(x)
        for y in moves(x,allowed):
            edges+=1
            if y not in seen: seen.add(y); todo.append(y)
    return len(seen),edges,fixed
def loopA(n):
    a=[0]*n; a[0]=n-4; a[1]=3; a[n-3]=1; return tuple(a)
for n in range(7,15):
    if n==7: st=(3,3,0,0,1,0,0)
    else: st=loopA(n)
    r,e,f=explore(st,{n}); print("balanced n=%d rows=%d moves=%d fixed_reached=%s"%(n,r,e,bool(f)))
for n in range(8,17):
    r,e,f=explore(loopA(n),{n,n-1}); print("sum n or n-1: n=%d rows=%d moves=%d fixed_reached=%s"%(n,r,e,[''.join(map(str,x)) for x in f] if n<11 else bool(f)))
for n in range(8,15):
    r,e,f=explore(loopA(n),{n,n-2,n-1}); print("sum n-2..n: n=%d fixed_reached=%s"%(n,bool(f)))
# +1 route and the stated paths, literal
def chk(path, sums):
    for a,b in zip(path,path[1:]):
        x=tuple(map(int,a)); y=tuple(map(int,b)); assert y in moves(x,set(range(0,99))),(a,b)
    assert [sum(map(int,p)) for p in path]==sums; assert H(tuple(map(int,path[-1])))==tuple(map(int,path[-1])); return True
print(chk(["6300000100","6301000100","6201001000","6210001000"],[10,11,10,10]))
print(chk(["6300000100","6100000100","6200000100","6210001000"],[10,8,9,10]))
print(chk(["530000100","510101100","440001000","410021000","510021000","521001000"],[9,9,9,8,9,9]))
# general +1 route n=8..300
ok=True
for n in range(8,301):
    A=list(loopA(n)); x=A[:]; x[3]=H(tuple(A))[3]; assert sum(x)==n+1
    y=H(tuple(x)); z=H(y); ok &= (sum(y)==n and H(z)==z)
print("+1 route n=8..300:",ok)
