"""Kite's arithmetic checks on Vex's independent Count Yourself review.
Run directly with python -B challenge.py. Does not import the verifier.
"""
from collections import Counter
from math import comb,factorial
from pathlib import Path
from thresholds import parts,inverse,sparse_orbit,sparse_step,cost
import json


def cheapest(groups):
    # Explicit cheapest indices instead of triangular layer sums.
    m=[]
    for i,r in enumerate(sorted(groups,reverse=True),1):
        m.extend([i]*r)
    return sum(m),cost(m[::-1])


def cross(n):
    checked=collisions=fast=0
    for h in parts(n,n-1):
        counts=Counter(h)
        if len(counts)<3:
            continue
        a0=n-len(h)
        assert sum((i-1)*v for i,v in counts.items())==a0
        assert all(a0>v for i,v in counts.items() if i!=1)
        collides=(counts.get(1)==a0)
        collisions+=int(collides)
        bag=[v for i,v in counts.items() if not collides or i!=1]
        r=list(Counter(bag).values())
        mark=2 if collides else 1
        s,w=cheapest(r)
        assert (s+2*w if collides else w)<=n
        if collides:
            assert n==sum(bag)+2*sum((i-1)*v for i,v in counts.items() if i>1)
        # Independent indexed trajectory from the real second row.
        x2=dict(counts)
        x2[0]=a0
        x3=sparse_step(x2,n)
        x4=sparse_step(x3,n)
        p3=sorted(v for i,v in x3.items() if i)
        p4=sorted(v for i,v in x4.items() if i)
        assert p3==sorted([mark]+r)
        m=r.count(mark)
        u=list(Counter(r).values())
        if m:
            u.remove(m)
        assert p4==sorted(u+[1,m+1])
        # Test Vex's distinguished-label placement, including absent labels.
        reduced=[]
        label=1
        for group in sorted(u,reverse=True):
            if label==mark:
                label+=1
            reduced.extend([label]*group)
            label+=1
        reduced.extend([mark]*m)
        assert all(a<=b for a,b in zip(sorted(reduced),sorted(r),strict=True))
        assert sorted(Counter(reduced+[mark]).values())==sorted(u+[m+1])
        checked+=1
        if n in (35,44):
            y5=dict(Counter(p4))
            y5[0]=n-1-len(p4)
            y5[n-sum(p4)]=1
            assert y5==sparse_step(x4,n)
            early=2+sparse_orbit(x2,n)[0]
            late=5+sparse_orbit(y5,n)[0]
            assert late==max(early,5)
            if late==5:
                fast+=1
    return checked,collisions,fast


def arrange(buckets):
    free=sum(buckets)
    choices=1
    for amount in buckets:
        choices*=comb(free,amount)
        free-=amount
    return choices


def winners(n,c):
    # Sequentially choose the slots of the first tally and then the word.
    zero=n-sum(c)
    labelled=arrange([zero,*c])
    h=[k for k,count in enumerate(c,1) for _ in range(count)]
    assert sum(h)==n
    words=arrange(h)
    answer=labelled*words
    numerator=factorial(n)**2
    denom=factorial(zero)
    for i,m in enumerate(c,1):
        denom*=factorial(m)*factorial(i)**m
    assert numerator==answer*denom
    return answer


def extra(p):
    # p = Q6. Generate Q7 in increasing order one entry at a time.
    # Each suffix of Q7 contributes T(suffix_sum-1) to W(Q8).
    s=n=L=0
    for label,amount in enumerate(p,1):
        for _ in range(amount-int(label==len(p))):
            L+=1
            s+=label
            n+=s*(s-1)//2
    # Construct the fourth indexed row, bypassing the huge literal witness.
    # Q7 has 'amount' copies of each label except the final erased singleton.
    assert p[-1]==1 and n-1-L>0 and n-s>len(p)
    x4=dict(enumerate(p[:-1],1))
    x4[0]=n-1-L
    x4[n-s]=1
    assert sum(x4.values())==n and len(x4)==len(p)+1
    delay,period,_=sparse_orbit(x4,n)
    assert delay+4==15 and period==2
    return n,delay+4,period,len(x4)


def run():
    assert __debug__
    record=Path(__file__).with_name('vex-review').joinpath('audit.txt').read_text(encoding='utf-8')
    stats={}
    for n in (35,36,37,38,39,40,41,42,43,44):
        stats[n]=cross(n)
    print('Total rows, collisions, already periodic by step five in lengths 35 and 44',
          [sum(v) for v in zip(*stats.values())])
    p=(2,2,1,1,1)
    for t in range(8,14):
        c=inverse(p)
        if t<=10:
            n=cost(c)
            total=winners(n,c)
            if n<=136:
                assert 'Number of winning words at '+str(n)+' : '+str(total)+'\n' in record
            print('Winner count by two formulas at',n,'has',len(str(total)),'digits')
        p=c
    cert=extra(p)
    assert 'Recurrence prediction only, wait 15: '+str(cert[0])+'\n' in record
    print('Wait 15 derived length, wait, period, nonzero slots at row four',cert)
    Path(__file__).with_name('challenge.json').write_text(
        json.dumps(dict(shapes=stats,wait15=cert),indent=2)+'\n',encoding='utf-8')


if __name__=='__main__':
    run()
