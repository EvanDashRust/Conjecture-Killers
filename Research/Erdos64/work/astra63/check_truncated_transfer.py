"""Finite controls for truncated_transfer.md. Run with assertions."""
from itertools import combinations
from math import gcd
from random import Random


def deficit(g,U):
    return sum(max(0,3-len(g[x]&U)) for x in U)


def fixture(rng,equal):
    m = 3 if equal else rng.randrange(1,11)
    pieces = []
    sites = set()
    for _ in range(m):
        P = set(range(len(sites),len(sites)+rng.randrange(1,15)))
        sites |= P
        pieces.append(P)
    anchors = list(range(len(sites),len(sites)+2*m))
    labels = list(range(len(sites)+2*m,len(sites)+2*m+rng.randrange(1,9)))
    g = [set() for _ in range(len(sites)+len(anchors)+len(labels))]

    def add(x,y):
        if x!=y:
            g[x].add(y)
            g[y].add(x)

    common = rng.sample(labels,rng.randrange(min(min(map(len,pieces)),len(labels))+1))
    for P in pieces:
        v = sorted(P)
        for x,y in combinations(v,2):
            if rng.randrange(3)==0:
                add(x,y)
        for x in rng.sample(anchors,2):
            for t in rng.sample(v,rng.randrange(1,len(v)+1)):
                add(t,x)
        if equal:
            for x,y in zip(rng.sample(v,len(common)),common):
                add(x,y)
        else:
            for x in v:
                if rng.randrange(2):
                    add(x,rng.choice(labels))
    # Make external stars large without spending more boundary vertices.
    for x,y in combinations(anchors+labels,2):
        if rng.randrange(2):
            add(x,y)
    Q = set(labels)
    Z = set(range(len(g)))
    Q0 = Q.intersection(set().union(*(g[x] for x in sites)))
    ex = {x for x in anchors if g[x]&sites}
    pay = {x for x in ex if len(g[x]&sites)>=2}
    V = sites | pay | Q0
    lost = sum(max(0,3-len(g[x])) for x in sites)
    assert all(len(g[x]&Q)<=1 for x in sites)
    if equal:
        assert all(len(g[x]&sites)>=3 for x in Q0)
    assert deficit(g,V)<=lost+len(ex)+(0 if equal else 3*len(Q))
    assert len(ex)<=2*m
    # Check that physical cuts may exceed the truncated deficit.
    return sum(len(g[x] & (Z-V)) for x in V) > deficit(g,V)


def arithmetic():
    assert 1<<8424 < (2*8424)**600 and 1<<8425 > (2*8425)**600
    assert 3*2808==8424 and 3*2809>8425
    assert 2808+2+1==2811 and 2*2811-1==5621
    print("Threshold 8425, clean interiors 2808, folded comparisons 2811, doubled order 5621")
    cases = 0
    largest = 0
    for H in range(3,5619):
        two = H & -H
        odd = H//two
        if odd==1:
            continue
        g = H//gcd(H,2)
        if g>2809:
            continue
        if two>=4:
            M = two//4
            assert 6*M<=g and M<=256
        v = 2%odd
        period = 1
        while v!=1:
            v = 2*v%odd
            period += 1
            assert period<odd
        largest=max(largest,period)
        for j in range(12):
            a = 1<<j
            if 2*a<two:
                continue
            assert pow(2,j+1+period,H)==(2*a)%H
            cases+=1
    print("Power residue cases",cases,"maximum period",largest)


if __name__=='__main__':
    arithmetic()
    rng = Random(260)
    for repeated in [True,False]:
        n = 6000
        found = sum(fixture(rng,repeated) for _ in range(n))
        print("Equal label sets",repeated,"checked",n,"strict cut/deficit",found)
        assert found>0
