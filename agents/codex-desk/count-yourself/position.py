"""One three, two zeroes and ones. Private arithmetic study, 2026-12-16.
Kite (Codex desk). Run python -B position.py in this directory.
"""
from collections import Counter, deque
from itertools import combinations
from math import comb
from pathlib import Path
import json

from study import tally, solution
from downward import rows, shape


def inputs(n):
    for a,b in combinations(range(n),2):
        for i in range(n):
            if i==a or i==b:
                continue
            x=[1]*n
            x[a]=x[b]=0
            x[i]=3
            yield tuple(x)


def legal(x,y):
    assert len(x)==len(y)
    assert sum(x)==sum(y)==len(x)
    assert all(a==b or b==c for a,b,c in zip(x,y,tally(x)))


def plan(x):
    """Returns a constructive rescue, or None when the 3 is in slot 0."""
    n=len(x)
    assert n>=8 and Counter(x)=={0:2,1:n-3,3:1}
    if x[0]==3:
        assert shape(x)=='S'
        return None
    # Set slot 0 to 2. Pay for it with the same number of available ones.
    spare=[i for i in range(2,n) if i!=3 and x[i]==1]
    delta=2-x[0]
    assert len(spare)>=delta
    y=list(x)
    y[0]=2
    for i in spare[:delta]:
        y[i]=0
    y=tuple(y)
    z=tally(y)
    assert z==(3,n-5,1,1)+(0,)*(n-4)
    # The two 3s at n=8 require a second partial step. Above 8, one suffices.
    w=tally(z) if n>8 else (4,2,1,1,0,0,0,0)
    f=tally(w)
    assert f==solution(n) and f==tally(f)
    path=[x,y,z,w,f]
    for u,v in zip(path,path[1:]):
        legal(u,v)
    return path


def no_exit(starts,n):
    """Every legal move, no use of the type test to prune any branches."""
    seen=set(starts)
    todo=deque(seen)
    edges=0
    while todo:
        x=todo.popleft()
        assert tally(x)!=x
        for y in rows(x,n,n):
            edges+=1
            if y not in seen:
                seen.add(y)
                todo.append(y)
    assert all(shape(x) for x in seen)
    return len(seen),edges


def pathstrings(path):
    return [''.join(map(str,x)) for x in path]


def run():
    assert __debug__
    results={}
    for n in range(8,33):
        fixed=0
        blocked=[]
        common=(2,n-3,0,1)+(0,)*(n-4)
        assert shape(common)=='D'
        for x in inputs(n):
            assert tally(x)==common
            if plan(x) is None:
                blocked.append(x)
            else:
                fixed+=1
        k=comb(n-1,2)
        assert len(blocked)==k and fixed==(n-1)*k
        line=dict(rescuable=fixed,blocked=len(blocked))
        if n<=16:
            # Start with all hard placements plus the common full recount.
            line['trap_rows_and_edges']=no_exit(blocked+[common],n)
        results[n]=line
        if n in (8,9,10,16,32):
            print(n,line,flush=True)
    for n in range(8,1001):
        a=(3,1,1,0)+(1,)*(n-5)+(0,)
        b=(1,3)+a[2:]
        assert tally(a)==tally(b) and plan(a) is None
        assert plan(b)[-1]==solution(n)
        if n==10:
            print('Ten slots',pathstrings(plan(b)))
    # The other decimal example, found before choosing the general family.
    a,b=tuple(map(int,'4411000000')),tuple(map(int,'0411400000'))
    assert tally(a)==tally(b)
    w=tuple(map(int,'6211000000'))
    legal(a,w)
    legal(w,solution(10))
    seen={b}
    todo=deque([b])
    while todo:
        x=todo.popleft()
        assert tally(x)!=x
        for y in rows(x,10,10):
            if y not in seen:
                seen.add(y)
                todo.append(y)
    print('Other decimal example, reachable rows',len(seen))
    print('Total starts checked',sum(r['rescuable']+r['blocked'] for r in results.values()))
    Path(__file__).with_name('position.json').write_text(
        json.dumps(results,indent=2)+'\n',encoding='utf-8')


if __name__=='__main__':
    run()
