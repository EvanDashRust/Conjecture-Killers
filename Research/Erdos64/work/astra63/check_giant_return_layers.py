"""Numerical checks for giant_return_layers.md. No graph comparisons."""
from itertools import combinations, combinations_with_replacement, permutations
from collections import Counter
from fractions import Fraction
from random import Random

R=Random(642610)
stats=Counter()


def gap(w):
    n=len(w)
    s=sum(w)
    l=0
    a=0
    mask=1
    prepaid=0
    for j,x in enumerate(w):
        if 4*x>a:l=j
        if j%8==0 and j<8*(n//8):
            prepaid+=x
        else:
            mask|=mask<<x
        a+=x
    assert 8*prepaid<=s
    coords=[j for j in range(s+1) if mask>>j&1]
    assert max((b-a for a,b in zip(coords,coords[1:])),default=0)<=w[l]
    assert coords[-1]+prepaid==s
    assert sum(w[:l])<4*w[l]
    stats['sorted subsets']+=1


def charge():
    for _ in range(8000):
        w=sorted(R.randint(1,100000) for i in range(R.randint(1,60)))
        q=Fraction(1,w[0])*2
        for j in range(1,len(w)-1,2):
            q+=Fraction(4,w[j]+w[j+1])
            assert 2*w[0]<=w[j]+w[j+1]
        assert sum(Fraction(1,t) for t in w)<=q
        stats['anchored cluster inequalities']+=1


def layers():
    for n in range(1,8):
        for rank in permutations(range(n)):
            # use reciprocal weights dividing 60 exactly
            cost=[R.choice([1,2,3,4,5,6,10,12]) for i in rank]
            u=[60//q for q in cost]
            intervals=[]
            for i in range(n):
                a=max([0]+[intervals[j][1] for j in range(i) if rank[j]<rank[i]])
                intervals.append((a,a+u[i]))
            s=0
            for t in range(max(b for a,b in intervals)):
                active=[j for j,(a,b) in enumerate(intervals) if a<=t<b]
                assert all(rank[i]>rank[j] for i,j in zip(active,active[1:]))
                s+=sum(cost[j] for j in active)
            assert s==60*n
            stats['weighted schedules']+=1

if __name__=='__main__':
    for n in range(1,12):
        for w in combinations_with_replacement(range(1,7),n):gap(w)
    for _ in range(1000):gap(sorted(R.randint(1,60) for i in range(R.randint(2,60))))
    charge()
    layers()
    for k in sorted(stats):print(k,stats[k])
