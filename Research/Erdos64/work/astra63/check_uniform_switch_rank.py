"""Palette, residue and rank-localization checks. Python standard library."""
from collections import Counter
from math import gcd
from random import Random

R=Random(120348)
C=Counter()


def rank(rows):
    basis={}
    for r in rows:
        while r:
            b=r&-r
            if b not in basis:
                basis[b]=r
                break
            r ^= basis[b]
    return len(basis)


def palette(B):
    a=R.randint(1,2*B)
    dif={a}
    for _ in range(R.randint(0,7)):
        dif.add(R.randint(1,2*B))
    d=gcd(*dif)
    # Actual sums using exactly the allocation in the proof.
    bits=1
    for e in dif:
        for _ in range(10*B):
            bits |= bits<<e
    lo,hi=2*a*B,4*a*B
    assert all((bits>>i)&1 for i in range(lo,hi+1,d))
    for _ in range(R.randint(1,9)):
        k=R.randint(1,(2*B)//d)
        add=[0,d*k]+[R.randint(0,k)*d for _ in range(4)]
        nxt=0
        for off in add:
            nxt |= bits << off
        bits=nxt
        hi+=k*d
        assert all((bits>>i)&1 for i in range(lo,hi+1,d))
        C["extensions"]+=1
    C["palettes"]+=1


def stepped(B):
    d=R.randint(5,B)
    h=R.randint(3,d-2)
    sign=R.choice([-1,1])
    starts=[0]
    # Test both signs of every individual real shift.
    for j in range(2*B):
        u=starts[-1]
        for _ in range(R.randint(1,4)):
            c=R.randint(1,(h+1)//4)
            u+=R.choice([sign*c,sign*(c-d)])
        starts.append(u)
    assert {((x+y)%d) for x in starts for y in range(h+1)}==set(range(d))
    hi=((40*B*B)//d)*d
    lo=max(starts)
    up=min(starts)+hi
    for target in [lo+h,up-h,*[R.randint(lo+h,up-h) for _ in range(13)]]:
        assert any(0<=target-j-k<=hi and (target-j-k)%d==0
                   for j in starts for k in range(h+1))
        C["activated"]+=1
    C["steps"]+=1


def localize():
    n=R.randint(20,90)
    w=2*list(range(n))
    R.shuffle(w)
    # Reading a random double occurrence word with two-arc costs.
    weights=[R.randint(1,15) for i in range(n)]
    U=R.randint(65,150)
    block,used=0,0
    bins={}
    labels={}
    for i in w:
        if used+weights[i]>U:
            block+=1
            used=0
        used+=weights[i]
        bins.setdefault(i,[]).append(block)
    A=[0]*n
    for i in range(n):
        labels.setdefault(tuple(bins[i]),[]).append(i)
        x,y=w.index(i),2*n-1-w[::-1].index(i)
        for j in w[x+1:y]:
            A[i]^=1<<j
        A[i] |= R.randrange(2)<<i
    big=0
    for x,I in labels.items():
        for y,J in labels.items():
            msk=sum(1<<j for j in J)
            cur=rank([A[i]&msk for i in I])
            if cur>big:
                big=cur
                T=set(I+J)
                mask=sum(1<<p for p in T)
                assert rank([A[i]&mask for i in T])>=cur
                assert len(set(x+y))<=4
                assert sum(weights[i] for i in T)<=4*U
                C["rectangles"]+=1
    assert rank(A)<=len(labels)**2*big
    C["localizations"]+=1

for _ in range(2000):
    palette(R.randint(2,35))
    stepped(R.randint(6,50))
for _ in range(420):
    localize()
for name,n in sorted(C.items()):
    print(name,n)
