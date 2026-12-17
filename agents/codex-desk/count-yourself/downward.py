"""Kite, Dec 16 2026. Follow-up to Vex's nine-slot observation.
Run python -B downward.py from this folder. Standard library only.
"""
from study import tally,first,solution
from collections import deque
def rows(x,lo,hi):
    h=tally(x)
    pos=[i for i,(v,t) in enumerate(zip(x,h)) if v!=t and t<len(x)]
    # Compute the biggest changes first, then prune impossible sums.
    pos.sort(key=lambda i:-abs(h[i]-x[i]))
    lower=[0]*(len(pos)+1)
    upper=lower.copy()
    for j in range(len(pos)-1,-1,-1):
        i=pos[j]
        diff=h[i]-x[i]
        lower[j]=lower[j+1]+min(0,diff)
        upper[j]=upper[j+1]+max(0,diff)
    z=list(x)
    def branch(k,s,touched):
        if s+lower[k]>hi or s+upper[k]<lo:
            return
        if k==len(pos):
            if touched:
                yield tuple(z)
            return
        i=pos[k]
        yield from branch(k+1,s,touched)
        z[i]=h[i]
        yield from branch(k+1,s+h[i]-x[i],True)
        z[i]=x[i]
    yield from branch(0,sum(x),False)
def search(n,d=1):
    start=first(n)
    via={start:None}
    queue=deque([start])
    edges=0
    while queue:
        x=queue.popleft()
        for y in rows(x,n-d,n):
            edges+=1
            if y not in via:
                via[y]=x
                queue.append(y)
    return via,edges
def trail(via,x):
    path=[]
    if x not in via: return path
    while x is not None:
        path.append(x)
        x=via[x]
    return path[::-1]
def fmt(x):
    return ''.join('0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ'[i] for i in x)
def shape(x):
    n=len(x)
    a,b,*tail=x
    if min(x)<0 or max(x)>=n or sum(x) not in (n-1,n):
        return None
    if b>=2:
        return 'D' if a+b>=n-1 else None
    if max(tail)<=1:
        return 'S'
    if sum(x)==n and sum(tail)==max(tail)==2:
        return 'F'
    return None

def route_ok(path,lo,hi):
    for x,y in zip(path,path[1:]):
        target=tally(x)
        assert len(x)==len(y)
        assert lo<=sum(y)<=hi and max(y)<len(y) and min(y)>=0
        assert x!=y and all(v in (a,b) for a,b,v in zip(x,target,y))
    assert tally(path[-1])==path[-1]


def two_down(n):
    a=first(n)
    b=a[:1]+(1,)+a[2:]
    c=a[:1]+(2,)+a[2:]
    f=solution(n)
    route_ok([a,b,c,f],n-2,n)
    assert [sum(x) for x in (a,b,c,f)]==[n,n-2,n-1,n]


def up(n):
    a=first(n)
    z=a[:3]+(1,)+a[4:]
    route_ok([a,z,tally(z),solution(n)],n,n+1)


def jump(x,y):
    return (x[:2]==(4,4) and x[4]==0 and sum(x[2:])==1 and
            y==(4,1)+x[2:4]+(2,)+x[5:])


def small_domain(n):
    """Exhaust the invariant itself, not just the graph from the loop."""
    from study import histograms
    tested=edges=0
    exceptions=[]
    for total in (n-1,n):
        for x in histograms(total,n):
            if not shape(x):
                continue
            tested+=1
            assert x!=tally(x)
            for y in rows(x,n-1,n):
                edges+=1
                if not shape(y):
                    assert n==9 and jump(x,y)
                    exceptions.append((fmt(x),fmt(y)))
    assert len(exceptions)==(6 if n==9 else 0)
    return tested,edges,sorted(exceptions)


def run():
    import json
    from pathlib import Path
    assert __debug__
    out=dict(graph={},whole_class={})
    for n in range(8,1001):
        up(n)
        two_down(n)
    for n in range(8,13):
        out['whole_class'][n]=small_domain(n)
        print('Whole class', n, *out['whole_class'][n][:2])
    for n in range(8,29):
        via,edges=search(n)
        bad=sum(not shape(x) for x in via)
        fixed=[x for x in via if x==tally(x)]
        assert (n==9)==bool(bad)==bool(fixed)
        out['graph'][n]=[len(via),edges,bad,len(fixed)]
        if n==9:
            p=trail(via,solution(n))
            route_ok(p,n-1,n)
            assert len(p)==6 and jump(p[2],p[3])
            out['nine']=[fmt(x) for x in p]
            escapes=sorted((fmt(x),fmt(y)) for x in via if shape(x)
                           for y in rows(x,8,9) if not shape(y))
            assert escapes==out['whole_class'][9][2]
        if n==10:
            assert len(via)==604 and edges==4145
        print('From loop',n,len(via),edges,'fixed',len(fixed),flush=True)
        del via
    Path(__file__).with_name('downward.json').write_text(
        json.dumps(out,indent=2)+'\n',encoding='utf-8')


if __name__=='__main__':
    run()
