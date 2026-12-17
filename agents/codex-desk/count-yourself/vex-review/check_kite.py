"""Independent check of two Count Yourself claims. Python 3.10+, standard library.
Run python3 check_kite.py (without -O). No network or input files required.
All counts of time refer to first entry into the eventual cycle, starting at t=0.
"""
from collections import Counter, defaultdict, deque
from functools import cache
from itertools import product, accumulate
from math import factorial, prod

def H(x):
    counts = Counter(x)
    return tuple(counts[i] for i in range(len(x)))

def orbit(x):
    seen = {}
    while x not in seen:
        seen[x] = len(seen)
        x = H(x)
    return seen[x], len(seen)-seen[x]

def parts(n, bound=None):
    if n == 0:
        yield ()
        return
    for a in range(min(bound or n,n),0,-1):
        for tail in parts(n-a,a):
            yield (a,)+tail

def small():
    oeis = [3,4,7,4,7,7,7,6,7,6,7,7,7,6]+[7]*17+[8]*10
    for n,want in enumerate(oeis,4):
        # All possible first tallies, up to reordering. Pick an actual word
        # with that tally. A positive wait from step 2 fixes the original wait.
        best = 0
        visited = set()
        for p in parts(n):
            if len(p) in (1,n): continue
            y = H(p+(0,)*(n-len(p)))
            if y in visited: continue
            visited.add(y)
            best = max(best,2+orbit(y)[0])
        assert best == want, (n,best,want)
        if n<=6:
            assert best==max(orbit(x)[0] for x in product(range(n),repeat=n)
                             if 1<len(set(x))<n)
    print("All 41 OEIS values reproduced. Raw words checked at n=4,5,6.")

def T(x): return x*(x+1)//2

def charge(r,collision):
    # r lists the group sizes for identical counts in the residual bag.
    # Largest groups assigned lowest positive labels, then cheapest indices
    # assigned to largest values. Sum weighted costs by horizontal layers.
    s = sum(r)
    w = total = 0
    for a in r:
        w += T(s)
        total += s
        s -= a
    return 2*w+total if collision else w

def expand(u,marked=None,num=0):
    # u gives multiplicities of equal group sizes. If marked is specified,
    # exactly num groups of that size must occur.
    r = [marked]*num if num else []
    k = 1
    for m in u:
        if k==marked: k+=1
        r.extend([k]*m)
        k+=1
    return sorted(r,reverse=True)

def shapes(limit,u=()):
    # Append smaller parts. Even the cheapest charge increases at each append.
    for m in range(1,(u[-1] if u else limit)+1):
        v = u+(m,)
        if charge(expand(v),False)>limit: break
        yield v
        yield from shapes(limit,v)

@cache
def remaining(p):
    # Input is P4. At each transition form the actual indexed row,
    # coding n-b as -b. Low slots cannot overlap high slots for n>=35.
    seen = {}
    while True:
        row = Counter(p)
        row[0] = -1-len(p)
        row[-sum(p)] = 1
        key = tuple(sorted(row.items()))
        if key in seen: return 5+seen[key]
        seen[key] = len(seen)
        p = tuple(sorted((v for i,v in row.items() if i),reverse=True))

def lower(limit=42290):
    # Exhaust the multiplicity shapes one level deeper than a P3 search.
    # No inverse Q sequence, base obstruction or threshold inputs used.
    best = {}
    cases = trials = valid = 0
    for u in shapes(limit):
        cases+=1
        for marked in (1,2):
            for num in {0,*u}:
                trials+=1
                other=list(u)
                if num: other.remove(num)
                r=expand(other,marked,num)
                if sum(r)+(marked==2)<3: continue
                cost=charge(r,marked==2)
                if cost>limit: continue
                valid+=1
                p=tuple(sorted(other+[num+1,1],reverse=True))
                wait=remaining(p)
                if wait>=8 and (wait not in best or best[wait][0]>cost):
                    best[wait]=(cost,marked,p)
    print("Residual shapes, label tests, retained, distinct P4:",cases,trials,valid,remaining.cache_info().currsize)
    print("Lower bounds, distinguished label and minimizing P4:",best)
    assert {w:z[0] for w,z in best.items()}=={8:35,9:136,10:1168,11:42290}

def moves(x,totals):
    n=len(x)
    y=H(x)
    options=[(a,) if a==b or b>=n else (a,b) for a,b in zip(x,y)]
    for z in product(*options):
        if z!=x and sum(z) in totals: yield z

def row(s): return tuple(map(int,s))
def show(x): return ''.join(map(str,x))

def graph(n,dev=0):
    A=(n-4,3)+(0,)*(n-5)+(1,0,0)
    if n>=8: assert H(H(A))==A
    queue = deque([A])
    paths={A:[A]}
    edges=0
    while queue:
        x=queue.popleft()
        if x==H(x):
            return len(paths),edges,paths[x]
        for z in moves(x,{n,n+dev}):
            edges+=1
            if z not in paths:
                paths[z]=paths[x]+[z]
                queue.append(z)
    return len(paths),edges,None

def loops():
    for n in range(7,15):
        size,edges,sol=graph(n)
        print('Balanced',n,size,edges, 'fixed point reached?',bool(sol))
        assert bool(sol)==(n==7)
        if n==10: assert (size,edges)==(154,582)
    for dev in (-1,1):
        sol=graph(10,dev)[2]
        print('10 with deviation',dev, list(map(show,sol)) if sol else 'no escape')
    for n in range(8,101):
        a=(n-4,3)+(0,)*(n-5)+(1,0,0)
        edit=a[:3]+(1,)+a[4:]
        assert edit in moves(a,{n+1})
        assert H(H(H(edit)))==H(H(edit))
    print('One extra unit worked for n=8..100.')

def tallies(left,n=10):
    if n==1:
        if left<10: yield (left,)
        return
    for i in range(min(9,left)+1):
        for tail in tallies(left-i,n-1):
            yield (i,)+tail

def decimal():
    rev=defaultdict(list)
    counts=Counter()
    def words(x): return factorial(10)//prod(factorial(i) for i in x)
    # The number with no correct positions for a given tally can be
    # computed by counting words leaving out one forbidden digit per slot.
    @cache
    def avoid(tokens,banned):
        if not banned: return 1
        a=banned[0]
        return sum(avoid(tokens[:i]+(t-1,)+tokens[i+1:],banned[1:])
                   for i,t in enumerate(tokens) if i!=a and t)
    zeros=Counter()
    for x in tallies(10):
        if max(x)==1: k='overflow'
        else: k='fixed' if orbit(x)[1]==1 else 'cycle'
        counts[k]+=words(x)
        for z in moves(x,{10}): rev[z].append(x)
        zeros[k]+=avoid(x,tuple(sorted(x)))
        if avoid.cache_info().currsize>400000: avoid.cache_clear()
    counts['overflow']+=10
    zeros['overflow']+=9
    goal=row('6210001000')
    queue=deque([goal])
    seen={goal}
    while queue:
        for z in rev[queue.popleft()]:
            if z not in seen:
                seen.add(z)
                queue.append(z)
    total=sum(map(words,seen))
    print('Decimal census:',counts,'all wrong:',zeros)
    print('Edges, solvable weight, rescued:', sum(map(len,rev.values())),total,total-counts['fixed'])
    assert counts==dict(fixed=2813227200,cycle=7183143990,overflow=3628810)
    assert zeros==dict(fixed=1008059345,cycle=2439515764,overflow=9)
    assert sum(map(len,rev.values()))==1382428 and total==9627380280

def extra():
    assert graph(10,-1)==(604,4145,None)
    for n in range(8,16):
        route=graph(n,-1)[2]
        assert bool(route)==(n==9)
        if route: print('9 slots using 8 or 9:',list(map(show,route)))
    for n in range(8,101):
        a=(n-4,3)+(0,)*(n-5)+(1,0,0)
        b=a[:1]+(1,)+a[2:]
        c=a[:1]+(2,)+a[2:]
        assert b in moves(a,{n-2}) and c in moves(b,{n-1})
        target=(n-4,2,1)+(0,)*(n-7)+(1,0,0,0)
        assert target in moves(c,{n}) and H(target)==target
    for n in (35,):
        # Enumerate every admissible shape at the boundary and find ALL ties.
        winners=[]
        for p in parts(n):
            if len(p) in (1,n): continue
            if orbit(p+(0,)*(n-len(p)))[0]==7: winners.append(p)
        assert len(winners)==1
        print("Unique winning positive first-tally multiset at 35:",winners[0])

def sparse_step(y,n):
    z=Counter(y.values())
    if n>len(y): z[0]=n-len(y)
    assert sum(z.values())==n and max(z.values())<n
    return dict(z)

def compressed_wait(p,n):
    # c is the descending sequence of row-2 counts outside slot zero.
    # Represent c by constant blocks instead of writing trillions of entries.
    blocks=Counter(dict(enumerate(p,1)))
    blocks[len(p)]-=1
    del blocks[len(p)]
    pos=weight=total=0
    for label,m in sorted(blocks.items(),reverse=True):
        weight+=label*(T(pos+m)-T(pos))
        total+=label*m
        pos+=m
    assert weight==n and n-total>max(blocks) and total<n and pos<n
    # Row 1 is the multiset of values i with frequencies c_i, padded with
    # zeros. Thus its sum is weight; the row defines at least one word.
    y=dict(blocks)
    y[n-total]=1
    y[0]=n-pos-1
    assert sum(y.values())==n and max(y)<n
    seen={}
    while (key:=tuple(sorted(y.items()))) not in seen:
        seen[key]=3+len(seen)
        y=sparse_step(y,n)
    assert seen[key]>3
    return seen[key],3+len(seen)-seen[key]

def witnesses():
    p=[2,2,1,1,1]
    for wait,n in enumerate((35,136,1168,42290,13684318,161521698019,616869605524755236),8):
        assert sum(T(k-1) for k in accumulate(reversed(p)))==n
        assert compressed_wait(p,n)==(wait,2)
        print('Exact boundary witness:',wait,n)
        if wait<=12:
            c=expand(p)[1:]
            for gap in (0,1,7,91):
                h=expand(c)
                assert h[0]>h[1]
                h[0]+=gap
                size=n+gap
                assert sum(h)==size
                if wait<=11:
                    word=tuple(i for i,a in enumerate(h) for _ in range(a))
                    assert orbit(word)==(wait,2)
                y=dict(enumerate(h))
                seen={}
                while (key:=tuple(sorted(y.items()))) not in seen:
                    seen[key]=1+len(seen)
                    y=sparse_step(y,size)
                assert seen[key]==wait
                if wait==8 and gap==0:
                    assert h==[6,5,4,4,3,3,2,2,2,1,1,1,1]
            if wait in (8,9):
                f=expand(c)
                count=factorial(n)**2//(factorial(n-len(f))*prod(factorial(i) for i in c)*prod(factorial(i) for i in f))
                print('Number of winning words at',n,':',count)
        if wait<14: p=expand(p)[1:]
    # One more prediction via blocks. To sum T(s-1) for all suffix
    # sums s of G(p), process consecutive equal entries as an arithmetic
    # progression and sum s*(s-1)/2 in closed form.
    base=answer=0
    for i,m in enumerate(p,1):
        m-=int(i==len(p))
        answer+=(m*base*(base-1)+(2*base-1)*i*T(m)+i*i*m*(m+1)*(2*m+1)//6)//2
        base+=i*m
    print('Recurrence prediction only, wait 15:',answer)

if __name__=='__main__':
    if not __debug__: raise RuntimeError("Run without -O to keep assertions enabled.")
    witnesses()
    loops()
    extra()
    small()
    lower()
    decimal()
    print("All checks passed.")
