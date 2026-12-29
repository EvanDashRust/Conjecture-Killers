"""Finite residue and serial-switch checks."""
from itertools import combinations, permutations, product
from math import gcd
from random import Random


def two(x):
    return x & -x


def grouped():
    rng=Random(444)
    count=0
    for trial in range(24000):
        t=rng.randrange(1,121)
        b=[rng.randrange(1,50) for i in range(3)]
        x,y,z=rng.sample(range(3),3)
        diff=rng.randrange(1,32) if trial%2 else 0
        c=(max(1,two(diff)//2) if diff else two(b[0]))<<rng.randrange(5)
        E=(2*(b[x]+b[y]),2*(b[x]+b[z]),2*sum(b))
        steps=E+(E[2]+diff,)
        d=gcd(t,*steps)
        assert d==gcd(t,2*b[0],2*b[1],2*b[2],diff)
        assert not 2*c%two(d)
        a=2*c+b[0]+b[1]+sum(b[x]+b[i] for i in range(2) if i!=x)
        assert a==2*c+2*b[0]+2*b[1]+2*b[2]*(x==2)
        active={0:[]}
        q=[0]
        for u in q:
            for e in steps:
                v=(u+e)%t
                if v not in active:
                    q.append(v)
                    active[v]=active[u]+[e]
        D=2*c
        while D<4096 or (D-2*c)%(t//two(t)):
            D*=2
        path=active[(D-a-E[0])%t]
        assert len(path)<t and not (a+E[0]+sum(path)-D)%t
        count+=1
    print("Grouped records",count)


def serial():
    cnt=0
    for bits in product(range(1,5),repeat=3):
        b,p,q=bits
        D,E,F=b+p,b+q,p+q
        for x,y,k,l in product([1,2,7],repeat=4):
            # Active tips separated by x,y, same-direction passive tips by k,l.
            i=2*D+k-x
            j=2*D+l-y
            w=2*D+k+l-x-y
            assert i+j-w==2*D
            # Use separate passive rails at the second record.
            j=2*E+l-y
            w=D+F+E+k+l-x-y
            assert i+j-w==2*b
            # Cluster of length y lies on active rail. Use direct local turn.
            j=E-y
            w=D+k+F-x-y
            assert i+j-w==2*b
            cnt+=1
    print("Serial gain configurations",cnt)


def cluster_orders():
    total=0
    for n in range(3,9):
        for p in permutations(range(n)):
            ways=0
            for i,j,k in combinations(range(n),3):
                if p[i]<p[j]<p[k] or p[i]>p[j]>p[k]:
                    a,b=(0,1) if p[i]<p[j] else (1,0)
                    L=sorted([3*p[x]+a for x in [i,j]])
                    R=sorted([3*p[x]+b for x in [j,k]])
                    assert L[1]<R[0] or R[1]<L[0]
                    ways+=1
            assert n<5 or ways
            total+=ways
    print("Monotone triple layouts",total)


def kernel():
    # Uniform probabilities on different-sized classes and group
    # multiplicity, multiplied by a common scalar.
    from fractions import Fraction
    rng=Random(64)
    n=35
    trials=40
    for k in range(trials):
        u=list(range(n))
        v=list(range(n))
        rng.shuffle(u)
        rng.shuffle(v)
        X=[u[:5],u[5:17],u[17:]]
        Y=[v[:9],v[9:17],v[17:27],v[27:]]
        mass=[Fraction(0) for _ in range(n)]
        for A in X:
            for i in A:
                for j in A:
                    if i==j:
                        continue
                    B=next(B for B in Y if j in B)
                    for h in B:
                        if j!=h:
                            mass[h]+=Fraction(1,(len(A)-1)*(len(B)-1))
        assert mass==[Fraction(1)]*n
    print("Doubly stochastic grouped systems",trials)


if __name__=='__main__':
    assert __debug__
    grouped()
    serial()
    cluster_orders()
    kernel()
    print("All controls passed.")
