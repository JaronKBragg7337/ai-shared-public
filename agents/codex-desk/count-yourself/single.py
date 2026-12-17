"""Kite (Codex desk), Heartbeat Observatory, 2026-12-16.
Run python -B single.py. Standard library only. No inputs from the earlier studies.
"""
from collections import Counter, defaultdict, deque
from itertools import combinations, product
from math import comb
from pathlib import Path
import json


def predict(x):
    n, k = len(x), max(x)
    if x[0] == k or k == 2:
        return False
    if 2*k < n:
        return True
    return 2*k == n+1 and x[1] != 1 and x[k] != 1


def counts(x):
    c = Counter(x)
    return tuple(c[i] for i in range(len(x)))


def route(x):
    n, k = len(x), max(x)
    assert n >= 8 and 2 <= k < n and Counter(x) == {0:k-1, 1:n-k, k:1}
    if not predict(x):
        return None
    route_rows = [x]
    if 2*k == n+1:
        # Move the one large entry to slot 1 and reduce its value by one.
        y = list(x)
        y[x.index(k)] = 0
        y[1], y[k] = k-1, 1
        x = tuple(y)
        route_rows.append(x)
        k -= 1
        assert Counter(x) == {0:k-1, 1:n-k, k:1}
    d = k - 1 - x[0]
    spare = [i for i in range(2,n) if i != k and x[i] == 1]
    assert len(spare) >= d
    y = list(x)
    y[0] = k-1
    for i in spare[:d]:
        y[i] = 0
    y = tuple(y)
    z = counts(y)
    assert z[:2] == (2*k-3,n-2*k+1)
    assert z[k-1] == z[k] == 1
    w = (n-4,2) + z[2:]
    route_rows.extend([y,z])
    if w != z:
        route_rows.append(w)
    f = counts(w)
    assert f == (n-4,2,1) + (0,)*(n-7) + (1,0,0,0)
    assert f == counts(f)
    if f != w:
        route_rows.append(f)
    assert len(route_rows) <= 5
    return route_rows


def direct_check(x):
    bins = [0]*len(x)
    for a in x:
        bins[a] += 1
    return bins


def validate(path):
    for x,y in zip(path,path[1:]):
        assert x != y and len(x) == len(y) == sum(y) == sum(x)
        assert min(y) >= 0 and max(y) < len(y)
        # Check counts directly, without using the route's histogram code.
        assert all(a == b or b == c for a,b,c in zip(x,y,direct_check(x)))
    last = path[-1]
    assert direct_check(last) == list(last)


def starts(n,k):
    for j in range(n):
        for positions in combinations((i for i in range(n) if i != j),n-k):
            x = [0]*n
            x[j] = k
            for i in positions:
                x[i] = 1
            yield tuple(x)


def expected(n,k):
    if 3 <= k and 2*k < n:
        return (n-1) * comb(n-1,k-1)
    if 2*k == n+1:
        return (n-1) * comb(n-3,(n-3)//2)
    return 0


def all_moves(x):
    # Independent brute force. Try the whole product of old and fresh entries.
    n = len(x)
    h = tuple(x.count(i) for i in range(n))
    options = [(a,) if a == b or b >= n else (a,b) for a,b in zip(x,h)]
    for y in product(*options):
        if y != x and sum(y) == n:
            yield y


def graph(n):
    # No predicted answers, no type checks and no predetermined target.
    roots = {x for k in range(2,n) for x in starts(n,k)}
    assert len(roots) == n * (2**(n-1)-2)
    seen = set(roots)
    pending = list(roots)
    previous = defaultdict(list)
    fixed = set()
    edges = 0
    while pending:
        x = pending.pop()
        if all(x.count(i) == a for i,a in enumerate(x)):
            fixed.add(x)
        for y in all_moves(x):
            previous[y].append(x)
            edges += 1
            if y not in seen:
                seen.add(y)
                pending.append(y)
    distances = {x:0 for x in fixed}
    queue = deque(fixed)
    while queue:
        y = queue.popleft()
        for x in previous[y]:
            if x not in distances:
                distances[x] = 1 + distances[y]
                queue.append(x)
    wins = Counter()
    for x in roots:
        assert (x in distances) == predict(x), x
        assert counts(x) not in distances
        if x in distances:
            validate(route(x))
            wins[max(x)] += 1
    assert all(wins[k] == expected(n,k) for k in range(2,n))
    far = max((distances.get(x,0),x) for x in roots)
    return dict(starts=len(roots), reachable=len(seen), changes=edges,
                fixed_points=len(fixed), rescued=sum(wins.values()),
                wins_by_value=dict(sorted(wins.items())), max_shortest=far[0],
                witness=far[1])


def run():
    assert __debug__
    results = {}
    for n in range(8,14):
        results[n] = graph(n)
        print(n, results[n], flush=True)
    print('Total starts checked',sum(r['starts'] for r in results.values()))
    # More constructive checks. Vary the size, the large value and its location.
    from random import Random
    random = Random(12162026)
    samples = 0
    for n in range(8,1001):
        for k in {3,(n-1)//2,random.randint(3,(n-1)//2)}:
            a = [k] + [1]*(n-k) + [0]*(k-2)
            random.shuffle(a)
            validate(route((0,)+tuple(a)))
            a.remove(1)
            a.append(0)
            random.shuffle(a)
            validate(route((1,)+tuple(a)))
            samples += 2
        if n % 2:
            k = (n+1)//2
            for j in (1,2,k):
                x = [0]*n
                x[j] = k
                for i in random.sample([i for i in range(n) if i not in {1,k,j}],n-k):
                    x[i] = 1
                validate(route(tuple(x)))
                samples += 1
    print('Extra construction samples',samples,flush=True)
    Path(__file__).with_name('single.json').write_text(
        json.dumps(dict(exhaustive=results,extra_samples=samples),indent=2)+'\n',encoding='utf-8')


if __name__ == '__main__':
    run()
