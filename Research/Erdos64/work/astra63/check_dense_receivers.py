"""Checks of auxiliary sign, batch and conflict calculations."""
from random import Random
from fractions import Fraction


def conflict(rng):
    n=rng.randrange(3,60)
    locations=sorted(rng.sample(range(2*n),n))
    names=[rng.randrange(2) for _ in locations]
    sets=[]
    for _ in locations:
        b=rng.randrange(2,50)
        sets.append(set(rng.sample(range(1,b),max(1,(b-1)//3)))|{b})
    m=list(map(max,sets))
    avg=Fraction()
    for i,x in enumerate(locations):
        for j in range(i):
            if names[i]!=names[j]:
                continue
            delta=x-locations[j]
            if delta>max(m[i],m[j]):
                continue
            a,b=sets[i],sets[j]
            count=sum((v+delta in b)+(v-delta in b) for v in a)
            assert count*max(len(a),len(b))<=2*len(a)*len(b)
            avg+=Fraction(count,len(a)*len(b))
    assert avg<=12*n
    return n


def batch(rng):
    H=1024
    charges=[rng.randrange(1,33) for _ in range(rng.randrange(1,700))]
    groups=[0]
    for v in charges:
        if groups[-1]+v>H//4:
            groups.append(0)
        groups[-1]+=v
    assert all(v<=H//4 for v in groups)
    assert all(v>H//4-32 for v in groups[:-1])
    assert sum(groups)==sum(charges)
    assert H//8+H//16+H//64+max(groups)<=H
    return len(groups)


def windows(rng):
    n=rng.randrange(1,160)
    X=rng.sample(range(300),n)
    starts=sorted(((p,rng.randrange(1,70)) for p in X),
                  key=lambda v:-v[1])
    chosen=set()
    sites=set()
    expanded=set()
    for x,m in starts:
        W=set(range(x+1,x+m+1))
        sites|=W
        if not chosen&W:
            chosen|=W
            expanded.update(range(x+1-m,x+2*m+1))
    assert n<=len(sites)<=3*len(chosen) and sites<=expanded
    return n


if __name__=='__main__':
    rng=Random(630)
    print("starts in 2000 sign tests",sum(conflict(rng) for _ in range(2000)))
    print("batches in 2000 bill tests",sum(batch(rng) for _ in range(2000)))
    print("starts in 2000 interval tests",sum(windows(rng) for _ in range(2000)))
