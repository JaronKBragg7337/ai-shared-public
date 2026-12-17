"""Kite, Heartbeat Observatory, 2026-12-16. Run with python -B study.py.
Pure Python 3.10+. No data downloads. Write results.json next to the script.
"""
from collections import Counter, deque
from itertools import combinations, product
import json
from math import comb, factorial, perm, prod
from pathlib import Path


def tally(x):
    counts = Counter(x)
    return tuple(counts[i] for i in range(len(x)))


def orbit(x):
    """Starting at x, return the eventual loop, or () on out-of-alphabet counts."""
    seen = {}
    while x not in seen:
        if max(x) >= len(x):
            return ()
        seen[x] = len(seen)
        x = tally(x)
    return tuple(list(seen)[seen[x]:])


def partitions(n, cap):
    if n == 0:
        yield ()
    for k in range(min(n, cap), 0, -1):
        for p in partitions(n-k, k):
            yield (k,) + p


def census(n):
    # A sorted first tally is enough because its own tally ignores order.
    totals = [0] * 4  # overflow, fixed, two-cycle, three-cycle
    for p in partitions(n, n):
        h = p + (0,) * (n-len(p))
        labels = factorial(n) // prod(factorial(t) for t in Counter(h).values())
        arrangements = factorial(n) // prod(factorial(c) for c in p)
        totals[len(orbit(h))] += labels * arrangements
    assert sum(totals) == n**n
    if n >= 4:
        assert totals[0] == n + factorial(n)
    return totals


def histograms(n, slots):
    if slots == 1:
        yield (n,)
        return
    for i in range(n+1):
        for tail in histograms(n-i, slots-1):
            yield (i,) + tail


def subsets_of_correct_positions(h):
    """For first tally h, count (word, marked k-subset of correct slots)."""
    available = Counter(h)
    poly = [1]
    for j, copies in enumerate(h):
        slots = available[j]
        if not copies or not slots:
            continue
        new = [0] * (len(poly) + min(slots, copies))
        for k in range(min(slots, copies)+1):
            coef = comb(slots, k) * perm(copies, k)
            for i, a in enumerate(poly):
                new[k+i] += coef * a
        poly = new
    denominator = prod(factorial(d) for d in h)
    for k, a in enumerate(poly):
        q, r = divmod(a * factorial(len(h)-k), denominator)
        assert not r
        yield q


def by_matches(n):
    moments = [[0]*4 for i in range(n+1)]
    for h in histograms(n, n):
        kind = len(orbit(h))
        for k, ways in enumerate(subsets_of_correct_positions(h)):
            moments[k][kind] += ways
    # If t places match, k places can be marked in binom(t,k) ways.
    result = []
    for t in range(n+1):
        line = [sum((-1)**(k-t) * comb(k,t) * moments[k][kind]
                    for k in range(t,n+1)) for kind in range(4)]
        assert min(line) >= 0
        result.append(line)
    assert list(map(sum, zip(*result))) == census(n)
    return result


def direct_check(n):
    # No grouping, no combinatorics.
    table = [[0]*4 for _ in range(n+1)]
    for x in product(range(n), repeat=n):
        h = tally(x)
        score = sum(a == b for a,b in zip(x,h))
        table[score][len(orbit(x))] += 1
    assert table == by_matches(n)


def join(n, pairs):
    x = [0] * n
    for i,v in pairs:
        x[i] = v
    return tuple(x)


def first(n):
    return join(n, [(0,n-4), (1,3), (n-3,1)])


def solution(n):
    return join(n, [(0,n-4), (1,2), (2,1), (n-4,1)])


def moves(x):
    """Choose changed positions from a single pre-move tally. No no-ops."""
    h = tally(x)
    differing = [i for i,v in enumerate(x) if v != h[i] and h[i] < len(x)]
    for size in range(2, len(differing)+1):
        for indexes in combinations(differing, size):
            if sum(h[i] - x[i] for i in indexes) == 0:
                y = list(x)
                for i in indexes:
                    y[i] = h[i]
                yield tuple(y)


def family(x):
    """Four types in the closure proof. No use in the graph search."""
    n = len(x)
    if min(x)<0 or max(x)>n-2 or sum(x)!=n or x[-1]:
        return None
    a,b,*tail = x
    if a>=2 and b>=2 and sum(tail)<=1:
        return 'D'
    if a>=2 and b<=1 and max(tail)<=1:
        return 'S'
    if a==1 and b==n-2 and sum(tail)==1:
        return 'E'
    c = n % 2
    if a==n-2-c and b==c and x[n//2]==2:
        return 'F'
    return None


def explore(n):
    start = first(n)
    q = deque([start])
    seen = {start}
    fixed = []
    edges = 0
    while q:
        x = q.popleft()
        if tally(x)==x:
            fixed.append(x)
        for y in moves(x):
            edges += 1
            if y not in seen:
                seen.add(y)
                q.append(y)
    if n>=8:
        assert not fixed and all(family(x) for x in seen)
        assert family(solution(n)) is None
    else:
        assert n==7 and fixed==[solution(7)]
    return seen,edges,len(fixed)


def escape(n):
    a = first(n)
    b = tally(a)
    z = a[:3]+(b[3],)+a[4:]
    c = tally(z)
    f = solution(n)
    assert a!=b and tally(b)==a
    assert sum(z)==n+1 and sum(c)==n and tally(c)==f and tally(f)==f


def check_whole_family(n):
    # Exhaust even the rows in the four classes unreachable from the loop.
    checked = transitions = 0
    for x in histograms(n,n):
        if family(x) is None:
            continue
        assert x!=tally(x)
        checked += 1
        for y in moves(x):
            transitions += 1
            assert family(y) is not None, (x,y)
    return [checked,transitions]


def early_moves(n):
    # Number all legal first tallies and construct the reversed move graph.
    # Compute exact shortest distances by breadth first search from the answer.
    xs = [x for x in histograms(n,n) if max(x)<n]
    index = {x:i for i,x in enumerate(xs)}
    parents = [[] for x in xs]
    for i,x in enumerate(xs):
        for y in moves(x):
            parents[index[y]].append(i)
    dist = {index[solution(n)]: 0}
    queue = deque(dist)
    while queue:
        i = queue.popleft()
        for j in parents[i]:
            if j not in dist:
                dist[j] = dist[i]+1
                queue.append(j)
    # Row t (minimum moves AFTER the first full tally) or the final row for
    # no possible path. Columns count the tallies and the original strings.
    stats = [[0,0] for _ in range(max(dist.values())+2)]
    for i,x in enumerate(xs):
        amount = factorial(n)//prod(factorial(d) for d in x)
        line = stats[dist.get(i,-1)]
        line[0] += 1
        line[1] += amount
    assert sum(v for _,v in stats) == n**n-n
    return dict(edges=sum(map(len,parents)), levels_then_unreachable=stats)


def run():
    assert __debug__, 'Run without -O to enable checks'
    for n in range(2,7):
        direct_check(n)
    data = dict(census={},graph={},family_checks={})
    for n in range(2,17):
        data['census'][n] = census(n)
        if n >= 7:
            seen,edges,num_fixed = explore(n)
            data['graph'][n] = [len(seen),edges,num_fixed]
            if n==10:
                data['decimal_reachable'] = sorted(''.join(map(str,x)) for x in seen)
                data['decimal_edges'] = edges
        if 8<=n<=11:
            data['family_checks'][n] = check_whole_family(n)
    for n in range(8,1001):
        escape(n)
    start = tuple(map(int,'8312111121'))
    assert all(i!=j for i,j in zip(start,tally(start)))
    assert tally(tally(start)) == solution(10)
    assert tuple(map(int,'3102100')) in set(moves(first(7)))
    assert tally(tuple(map(int,'3102100'))) == solution(7)
    data["early"] = {n:early_moves(n) for n in range(7,11)}
    print("Early intervention",data["early"][10])
    by_score = by_matches(10)
    assert all(line[3]==0 for line in by_score)
    data['decimal_by_matches'] = [line[:3] for line in by_score]
    Path(__file__).with_name('results.json').write_text(
        json.dumps(data,indent=2)+'\n', encoding='utf-8')
    print('Census for n=10 (overflow, fixed, two-cycle, three-cycle)', data['census'][10])
    print('Reachable rows, directed nontrivial moves, fixed points',data['graph'])
    print('Closure checks for whole families (states, transitions)',data['family_checks'])
    print('Passed direct enumeration n=2..6, graph n=7..16, escape n=8..1000.')


if __name__ == '__main__':
    run()
