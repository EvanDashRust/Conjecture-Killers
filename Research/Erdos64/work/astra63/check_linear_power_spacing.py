"""Arithmetic checks only. No statement that an abstract menu is physical."""
from itertools import combinations, product
from collections import Counter
from random import Random

def dyadic(t):
    return t>=4 and not (t & (t-1))

def samples(n,B):
    assigned=[]
    prices=[1<<k for k in range(B.bit_length())]
    def grow(i):
        if i==n:
            yield assigned.copy()
            return
        for q in [0,*prices]:
            if q and any(a and dyadic(2*(i-j)+q+a) for j,a in enumerate(assigned)):
                continue
            assigned.append(q)
            yield from grow(i+1)
            assigned.pop()
    yield from grow(0)

def images():
    tables=pairs=checked=0
    for n,L in [(7,2),(7,4),(6,8)]:
        for A in samples(n,L):
            stations=[i for i in range(n) if A[i]>1]
            units={i for i in range(n) if A[i]==1}
            h=A.count(0)
            images=[i+A[i]//2 for i in stations]+[i-A[i]//2+2*L for i in stations]
            assert len(images)==len(set(images))
            assert 2*len(stations)<=n+2*L
            missing={i for i in range(1,n) if i not in units and i-1 not in units}
            assert len(missing)<=2*h+2*L+1
            tables+=1
            for Q in [1,2,4,8]:
                weights=Counter()
                for i,a in enumerate(A):
                    if not a:continue
                    for b in range(1,2*Q-2,2):
                        j=i+4*Q-(b+1)//2
                        assert i+1<j<=i+4*Q
                        assert 2*(j-i)+b+1==8*Q
                        assert 2*(j-i-1)+b+3==8*Q
                        pairs+=1
                        if any(i!=z and (dyadic(2*abs(i-z)+b+1) or dyadic(2*abs(i-z)+b+3)) for z in units):
                            continue
                        assert j in missing or j>=n
                        weights[j]+=1
                        checked+=1
                assert not weights or max(weights.values())<=4*Q+1
    print('power tables, opposite-unit shifts, nonconflicting shifts',tables,pairs,checked)

def run(A,m,r):
    return {i for i in A if i%2==r and all(i+2*j in A for j in range(1,m+1))}
def sumsets(A,B):
    return {x+y for x in A for y in B}
def translations():
    rng=Random(882)
    tests=0
    for _ in range(1000):
        m=rng.randrange(1,6); Q=rng.randrange(1,12)
        shifts=sorted(rng.sample(range(1,150),rng.randrange(1,32)))
        menus=[{i for i in range(1,2*Q+1) if rng.random()<.85} for x in shifts]
        U=set().union(*[{x+y for y in Y} for x,Y in zip(shifts,menus)])
        V=set(shifts)
        K=set(range(2*m+2))
        S=sumsets(V,K)
        for r in (0,1):
            assert sum(len(run(Y,m,(r-x)%2)) for x,Y in zip(shifts,menus))<=(2*Q+1)*len(run(U,m,r))
            assert len(V)<=2*len(run(S,m,r))
            tests+=1
    print('location and multiplicity tests',tests)
def prefix_pairs():
    tested=0
    for m in range(1,24):
        for u in range(2*m+1):
            T={0}
            for d in [1]*u+[2]*(2*m-u):
                T.update({x+d for x in T})
            assert set(range(0,2*m+1,2))<=T
            tested+=1
    print('nonplain prefix choices',tested)
def entropy_pairs():
    from math import log2
    # Replace n^eta by a power r, n^(eta/2) by its square root.
    count=0
    for j in range(4,15):
        t=2**(2*j)
        m=2**j
        for l in range(5,13):
            A=t**l
            s=A//(t**3)
            for q in [2,4,t]:
                for h in [2,4,t]:
                    for offset in (s+2,2*s,3*s-2):
                        excess=q+h+2+offset
                        assert excess%2==0 and excess//2<A//(t*m)-1
                        count+=1
    z=1/32
    entropy=-z*log2(z)-(1-z)*log2((1-z)/15)
    assert entropy<3.99 and log2(16/15)>.01
    print('even-correction windows',count)
if __name__=='__main__':
    images();translations();prefix_pairs();entropy_pairs()
