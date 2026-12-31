"""Finite search tests of simultaneous two-start cut and transfer exponent.

Computes ranks by enumerating separators.  No asymptotic inputs are tested.
"""
from itertools import combinations
from random import Random
rng=Random(41073)

def sub(m):
    w=m
    while True:
        yield w
        if not w:break
        w=(w-1)&m

def join(items):
    out=0
    for x in items:out|=x
    return out

def fill(n,edges):
    adj=[1<<i for i in range(n)]
    for i,j in edges:
        adj[i]|=1<<j;adj[j]|=1<<i
    return [join(x for i,x in enumerate(adj) if m>>i&1) for m in range(1<<n)]

def values(closed,A,S):
    alive=(len(closed)-1)^S
    r={U:10000 for U in sub(alive)}
    for cut in sub(alive):
        current=A & alive & ~cut
        while closed[current]&alive&~cut!=current:
            current=closed[current]&alive&~cut
        R=alive^current
        r[R]=min(r[R],cut.bit_count())
    for U in sorted(r,reverse=True):
        m=U
        while m:
            b=m&-m
            r[U^b]=min(r[U^b],r[U])
            m^=b
    return r

def count(closed,A,draw=None):
    ranks=values(closed,A,0)
    possible=[X for X,v in ranks.items() if v==X.bit_count()]
    if draw and len(possible)>draw:
        possible=rng.sample(possible,draw)
    whole=len(closed)-1
    hits=0;cases=0;nontrivial=0
    costs={0:ranks}
    for X in possible:
        d=X.bit_count()
        R=join(U for U in sub(whole^A) if (closed[U]|X).bit_count()-U.bit_count()==d)
        J=whole^R
        Y=(closed[R]|X)&J
        assert Y.bit_count()==d
        def deficit(U):
            return (closed[U]&J&~U&~Y).bit_count()-(U&Y).bit_count()
        C=join(U for U in sub(J&~A) if U&Y and deficit(U)==1)
        assert deficit(C)<=d
        S=Y|(closed[C]&J&~C)
        assert S.bit_count()<=4*d
        cases+=1;nontrivial+=S.bit_count()>d
        if S not in costs:costs[S]=values(closed,A,S)
        for U in ranks:
            if ranks[U|X]<=d+1:
                assert costs[S][U&~S]<=1
                hits+=1
    return (cases,hits,nontrivial)

def rank_suite():
    total=[0,0,0];graphs=0
    for n in range(1,6):
        pairs=list(combinations(range(n),2))
        for mask in range(1<<len(pairs)):
            closed=fill(n,[edge for i,edge in enumerate(pairs) if mask>>i&1])
            for A in range(1,1<<n):
                if A.bit_count()<2:continue
                vals=count(closed,A)
                total=[v+w for v,w in zip(vals,total)]
            graphs+=1
    print("all labeled graphs through five",graphs)
    for _ in range(360):
        n=rng.randint(6,10)
        closed=fill(n,[e for e in combinations(range(n),2) if rng.randrange(3)==0])
        A=rng.randrange(3,1<<n)
        vals=count(closed,A,15)
        total=[v+w for v,w in zip(vals,total)]
    print("additional sampled graphs",360)
    print("separator constructions, rank implications, nonminimal-size cuts",*total)

def coefficients():
    from fractions import Fraction as Q
    b=Q(1,1000);direct=Q(1,100)
    margin=Q(1,10**22)
    assert (1-Q(7,10))*direct-b>margin
    assert 1-51*direct>margin
    assert Q(95,100)*Q(75,100)>Q(101,100)*Q(7,10)
    assert 1-53*b>margin
    assert b*Q(1,10**16)>100*margin
    assert b*Q(1,10**14)>100*margin
    print("fixed exponent inequalities passed")

if __name__=="__main__":
    if not __debug__:raise RuntimeError("enable assertions")
    rank_suite();coefficients()
