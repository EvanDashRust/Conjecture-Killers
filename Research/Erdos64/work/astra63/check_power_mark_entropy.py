"""Finite controls for shifted mark events, independent of the existence of a host."""
from collections import Counter
from fractions import Fraction
from itertools import pairwise, product
from random import Random


def theta():
    a = {}
    for length in (5, 6, 7):
        start = len(a) + 2
        for i, j in pairwise([0, *range(start, start + length - 1), 1]):
            a.setdefault(i, set()).add(j)
            a.setdefault(j, set()).add(i)
    return a


def windows(a):
    total = sum(map(len, a.values()))
    def extend(path, prob):
        if len(path)==9:
            assert len(set(path))==len(path)
            yield path, prob
            return
        pre, v = path[-2:]
        options = a[v] - {pre}
        for w in options:
            yield from extend(path+(w,), prob / len(options))
    return {p: q for v in a for w in a[v]
            for p,q in extend((v,w),Fraction(1,total))}


def check(a, paths, limit, rng, taboo, stats):
    good = [(w,q) for w,q in paths.items() if taboo.isdisjoint(w)]
    weights = {v:Fraction(len(n),sum(map(len,a.values()))) for v,n in a.items()}
    vertices = list(a)
    rng.shuffle(vertices)
    marks = {}
    # Include short subpaths even if a continuation would need to hit taboo.
    # In the original theta every nonbacktracking segment extends to length eight.
    spans = {(w[i],w[j],j-i) for w in paths for i in range(8) for j in range(i+1,9)
             if taboo.isdisjoint(w[i:j+1])}
    for x in vertices:
        if rng.randrange(4)==0:continue
        p=rng.choice([1,limit])
        if any(x==z and y in marks and d+p+marks[y] in (4,8)
               for z,y,d in spans):
            continue
        marks[x]=p
    mass=sum(weights[v] for v in marks)
    lost=limit.bit_length()*9*sum(weights[v] for v in taboo)
    event=[]
    for w,q in good:
        hits=[p for p in (1,2) if marks.get(w[8-p])==p]
        assert len(hits)<=1
        if hits:event.append((w,q))
    delta=sum(q for w,q in event)
    assert 0<=mass-delta<=lost
    stats['windows_tested']+=len(good)
    stats['shifted_hits']+=len(event)
    stats['two_prices']+=len(set(marks.values()))==2 and bool(event)
    for d in ((2,4) if limit==1 else (4,)):
        t=8-d
        forced={}
        low=sum(q for w,q in event if len(a[w[t]])==2)
        assert 2*low<=sum(weights[v] for v in a if len(a[v])==2 and v not in taboo)
        for w,q in event:
            stats['forced_at_branch']+=len(a[w[t]])>=3
            assert forced.setdefault(w[:t+1],w[t+1])==w[t+1]
            assert not any(marks.get(w[8-2*d+p])==p for p in range(1,limit+1))


if __name__=='__main__':
    a=theta()
    paths=windows(a)
    assert sum(paths.values())==1
    assert all(paths[w[::-1]]==p for w,p in paths.items())
    stats=Counter()
    rng=Random(640516)
    for limit,b in product((1,2),(0,1,2)):
        for _ in range(80):
            check(a,paths,limit,rng,set(rng.sample(list(a),b)),stats)
    assert stats['forced_at_branch']>0 and stats['two_prices']>0
    print('weighted length-eight windows',len(paths))
    print('mark tests',480)
    for key in sorted(stats):
        print(key,stats[key])
    num=0
    for limit,k in product(range(1,201),range(1,33)):
        powers=[1<<i for i in range(limit.bit_length())]
        d0=2*powers[-1]
        R=d0<<k
        assert limit<d0 and R<=limit<<(k+1)
        for p,q in product(powers,repeat=2):
            assert p==q or p+q+abs(p-q)==2*max(p,q)>=4
            d=d0<<(k-1)
            assert -R<=-2*d+q < -d < -p <=0
            assert p+(-p-(-2*d+q))+q==2*d
            num+=1
    assert 3*(Fraction(1,256)+3*Fraction(1,512))+Fraction(3,256)<Fraction(54,1000)
    print('power and mirror arithmetic',num)
