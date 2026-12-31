"""Finite parity and layout checks for held_links.md."""
from itertools import product, combinations
from random import Random

def connected_tour(m,L):
    a=list(range(m)); degree=[0]*m
    for u,v in zip(L[::2],L[1::2]):
        degree[u]+=1;degree[v]+=1
        a=[a[v] if x==a[u] else x for x in a]
    return len(set(a))==1 and min(degree)==2

def check(m,base,dest):
    n=0
    for terms in product(*[(x,) if x==y else (x,y) for x,y in zip(base,dest)]):
        if connected_tour(m,terms):n+=1
    assert n>=2 and n%2==0
    return n

rng=Random(12264)
for m in range(2,6):
    base=sum(([i,(i+1)%m] for i in range(m)),[])
    options=[[k for k in range(m) if k!=i] for i in base]
    choices=product(*options) if m<=3 else [[rng.choice(X) for X in options] for _ in range(100)]
    n=0
    for arr in choices:
        for stop in range(3):
            d=base[:stop]+list(arr[stop:])
            check(m,base,d)
            n+=1
    print('sites',m,'parity trials',n)

orders=[]
for pos in combinations(range(8),4):
    L=[];x=0;y=4
    for i in range(8):
        if i in pos:
            L.append(x);x+=1
        else:
            L.append(y);y+=1
    if L[0]!=0:continue
    if any((L.index(i)-L.index(i+4))*(L.index(i+2)-L.index(i+6))>0 for i in (0,1)):continue
    # Remaining gaps connect positions (1,2), (3,4), (5,6).
    p=0;path=[L[0]]
    for i in range(4):
        p=L.index(L[p]^2);path.append(L[p])
        if p==7:break
        p+=1 if p%2 else -1
        path.append(L[p])
    assert p==7 and sorted(path)==list(range(8))
    orders.append(''.join(map(str,L)))
print('four-ear orders',orders)
assert len(orders)==6
for k in range(1,2001):
    for r in [1,2,7,10003]:
        D=1000*k*r
        assert 4*r+36*k*r < D/3
        assert 2*D/3+20*r<D
        assert 2*k*D+40*k*r+2*D+4*k*D/3<10**6*k*k*r
print("8000 margin checks")
