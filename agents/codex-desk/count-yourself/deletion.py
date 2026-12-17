"""Regression tests for the unrestricted deletion inequality in THRESHOLDS.
These finite tests include zero-based cutoffs, repeated groups and label gaps.
"""
from itertools import combinations_with_replacement,zip_longest
from collections import Counter
from thresholds import parts, inverse, cost


def dominates(p,q):
    return all(a>=b for a,b in zip_longest(p,q,fillvalue=0))


def run():
    assert __debug__
    bags=deletions=ties=0
    for size in range(1,10):
        for bag in combinations_with_replacement(range(1,10),size):
            bags+=1
            profile=tuple(sorted(Counter(bag).values(),reverse=True))
            g=inverse(profile)
            for h in range(10):
                assert sum(t>h for t in g)==max(0,sum(profile[h:])-1)
            for j in range(size):
                r=(bag[:j]+bag[j+1:])[::-1]
                assert dominates(r,g)
                deletions+=1
                ties+=int(bag.count(bag[j])>1)
    print('Multisets, deletions, deletions from tied groups',bags,deletions,ties)
    comparisons=0
    # All coordinatewise comparable pairs up to total weight 16.
    profiles=[p for n in range(1,17) for p in parts(n,n)]
    images={p:inverse(p) for p in profiles}
    for p in profiles:
        for q in profiles:
            if p==q or not dominates(p,q):
                continue
            gp,gq=images[p],images[q]
            assert dominates(gp,gq) and len(gp)>len(gq)
            assert cost(gp)>cost(gq)
            comparisons+=1
    print('Strictly ordered pairs',comparisons)


if __name__=='__main__':
    run()
