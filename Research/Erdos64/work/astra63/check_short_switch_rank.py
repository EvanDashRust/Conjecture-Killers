"""Finite independent tests for nested binary switches and the sliding residue."""
from itertools import product
from math import gcd
from random import Random
from functools import reduce

assert __debug__
R=Random(161)

def rank_minors(columns,mask):
    pivots={}
    for i,v in enumerate(columns):
        if not mask>>i&1:
            continue
        x=v&mask
        while x:
            r=x&-x
            if r not in pivots:
                pivots[r]=x
                break
            x^=pivots[r]
    return len(pivots)

blocks=steps=0
for n in range(1,9):
    ij=[(i,j) for i in range(n) for j in range(i,n)]
    for _ in range(240):
        C=[0]*n
        for i,j in ij:
            b=R.randrange(2)
            C[i]|=b<<j;C[j]|=b<<i
        f=(1<<n)-1
        r=rank_minors(C,f)
        opt=[x for x in range(1<<n) if x.bit_count()==r and rank_minors(C,x)==r]
        assert opt
        x=R.choice(opt)
        if r%2:
            options=[x^(1<<i) for i in range(n) if x>>i&1 and rank_minors(C,x^(1<<i))==r-1]
            assert options
            x=R.choice(options)
        while x:
            options=[x^m for m in range(1<<n) if m.bit_count()==2 and (x&m)==m and rank_minors(C,x^m)==x.bit_count()-2]
            assert options
            x=R.choice(options);steps+=1
        blocks+=1
print("binary principal chains",blocks,"pair deletions",steps)

def bitsum(sets):
    S=1
    for M in sets:
        add=0
        for a in M: add|=S<<a
        S=add
    return S
rates=0
for B in range(3,43):
    for _ in range(64):
        types={(R.randrange(3,B+1),R.randrange(3,B+1)) for _ in range(1+R.randrange(5))}
        d=gcd(*(x for t in types for x in t))
        A=max(max(t) for t in types)
        increments=[(0,a,b) for a,b in types for i in range(B)]
        S=bitsum(increments)
        every={i%d for i in range(A) if i%d==0}
        assert every=={0}
        assert all(any(S>>(i+A*j)&1 for j in range(A+1)) for i in range(0,A,d))
        Q=bitsum(increments+[(0,A)]*(4*B))
        assert all(Q>>j&1 for j in range(A*A,3*A*A+1) if j%d==0)
        start=R.randrange(10**6)
        targets={start+j for j in range(4)}
        assert all(any((a-4*i)%d in {z%d for z in targets} for i in range(d)) for a in range(d))
        rates+=1
print("residue, overlap, four-term correction cases",rates)
print("OK; arithmetic controls only")
