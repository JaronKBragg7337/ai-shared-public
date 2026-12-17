"""Kite, 16 December 2026. Reproduce the proposed A282535 thresholds.
Counts are exact. Tuples in the ordinary check include all zeroes.
The compressed witnesses use only the nonzero entries and store their indexes.
"""
from collections import Counter
from itertools import groupby
from pathlib import Path
import json

# Transcribed solely for regression from OEIS A282535, offset 4.
REFERENCE = (3,4,7,4,7,7,7,6,7,6,7,7,7,6) + (7,)*17 + (8,)*10


def inverse(profile):
    """Assign the cheapest labels, then reserve one largest entry for zero."""
    assert profile and tuple(sorted(profile,reverse=True))==profile
    expanded = [j for j,v in enumerate(profile,1) for _ in range(v)]
    expanded.pop()
    return tuple(reversed(expanded))


def cost(c):
    return sum(i*r for i,r in enumerate(c,1))


def reduced_step(p):
    return tuple(sorted([1, *Counter(p).values()],reverse=True))


def sparse_step(state,n):
    """state maps nonzero positions (including slot 0 when positive) to entries."""
    assert len(state)<n and all(0<=i<n and 0<v<n for i,v in state.items())
    out = dict(Counter(state.values()))
    out[0] = n-len(state)
    return out


def sparse_orbit(state,n):
    seen=[]
    while state not in seen:
        seen.append(state)
        state = sparse_step(state,n)
    first = seen.index(state)
    return first,len(seen)-first,seen


def certificate(n,profile):
    # The starting word is run-length encoded. Run i has label i and length h[i].
    c = inverse(profile)
    assert c[-1]==1 and n>=cost(c)
    h = [i for i,v in enumerate(c,1) for _ in range(v)]
    h[-1] += n-cost(c)
    assert sum(h)==n and max(h)<n and n-len(h)>max(c)
    # No need to allocate a word with n entries. Step 1 is its exact tally.
    t,period,path = sparse_orbit(dict(enumerate(h)),n)
    assert t>0 and period==2
    assert sorted([v for i,v in path[2].items() if i],reverse=True)==list(profile)
    return t+1,h,path


def parts(n,limit):
    if n==0:
        yield ()
    for q in range(min(n,limit),0,-1):
        for r in parts(n-q,q):
            yield (q,)+r


def exact_small(n):
    # For every possible nonzero multiset of first counts, H^2 is independent of
    # ordering. Only a result with a positive remaining transient matters here.
    best=-1
    by_tail={}
    for p in parts(n,n-1):
        if len(p)==n:
            continue
        counts={v:sum(1 for _ in g) for v,g in groupby(p)}
        # H^3 is determined by the multiset of values of H^2.
        key=tuple(sorted([n-len(p),*counts.values()]))
        if key not in by_tail:
            v=dict(Counter(key))
            v[0]=n-len(key)
            dist=sparse_orbit(v,n)[0]
            if dist:
                by_tail[key]=3+dist
        if key in by_tail:
            best=max(best,by_tail[key])
        else:
            # For small n a cycle may begin before step 3.
            counts[0]=n-len(p)
            best=max(best,2+sparse_orbit(counts,n)[0])
    assert best>=3
    return best


def slow_direct(n,start):
    # Explicit rows and an independent repetition test, with no sparse indexing.
    x=tuple(i for i,amt in enumerate(start) for _ in range(amt))
    assert len(x)==n
    seen={}
    while x not in seen:
        seen[x]=len(seen)
        arr=[0]*n
        for v in x:
            arr[v]+=1
        x=tuple(arr)
    return seen[x],len(seen)-seen[x]


def run():
    assert __debug__, 'Run with assertions enabled.'
    values=tuple(exact_small(n) for n in range(4,45))
    assert values==REFERENCE,(values,REFERENCE)
    print('All 41 published entries match.')
    base=(2,2,1,1,1)
    cycle={(3,1),(1,1,1),(2,1,1)}
    for m in range(1,5):
        for groups in parts(m,m):
            p=tuple(sorted([1,*groups],reverse=True))
            assert reduced_step(reduced_step(p)) in cycle
    data={'reference_4_to_44':values,'thresholds':[], 'examples':{}}
    p=base
    for t in range(8,15):
        s=-1
        n=0
        for v in reversed(p):
            s+=v
            n+=s*(s+1)//2
        if t<14:
            c=inverse(p)
            assert cost(c)==n and reduced_step(c)==p
        data['thresholds'].append([t,n])
        if t<=12:
            for size in (n,n+1,2*n+17):
                tau,word,states=certificate(size,p)
                assert tau==t
                if size<=100000:
                    assert slow_direct(size,word)==(t,2)
                if size==n and t<=11:
                    data['examples'][t]=dict(n=n,run_lengths=word,rows_from_step_1=states)
        print('Steps',t,'first length',n,'checked',('dense and sparse' if t<=11 else
              'sparse witness' if t==12 else 'recurrence only'))
        if t<14:
            p=c
    Path(__file__).with_name('thresholds.json').write_text(
        json.dumps(data,indent=2)+'\n',encoding='utf-8')


if __name__=='__main__':
    run()
