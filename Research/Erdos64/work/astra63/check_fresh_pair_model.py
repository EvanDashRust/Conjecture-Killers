"""Numerical checks for fresh_pair_model.md.

The random fixtures sample finite type assignments.  The all-subsets existence
of the type table in the note is proved by a union bound, not by sampling.
"""
from itertools import product
from random import Random
from math import log2, ceil


def residue_checks():
    n = 0
    for h in (3,31,120,2**20):
        W = 1<<((1024*h)-1).bit_length()
        assert 1024*h<=W<2048*h
        assert 19*W//16+2*h < 3000*h
        assert 7*W//8+4*h<W
        for m in range(3,20):
            lo,hi=3*m*W//16+1,7*m*W//16-1
            if m<5:
                assert W-(m+1)-2*h*m>=lo
                assert W<=hi
            else:
                assert hi-lo>W
            n+=1
        T=10**6*h
        V=(2*T+W-1)//W*W
        assert V>T+2*h
        Z=1<<(64*(T+W)).bit_length()
        assert V+W+4*h<3*Z
        for j,i in product(range(1,60),range(3,21)):
            z=(2*j+1)*Z
            P=Z<<i
            assert abs(z-P)>2*T+4*h+2
            assert abs(z-P)>=Z
            n+=1
    return n


def sparse_counts():
    rng=Random(98773)
    n=0
    for h in (64,200,10011,2**40):
        d=1<<(ceil(16*(2+log2(h)))-1).bit_length()
        l=d.bit_length()-1
        assert 16*(2+log2(h))<=d<=32*(2+log2(h))
        assert sum(d//(2**j) for j in range(1,l+1))==d-1
        assert d//2+log2(h)+2 < 3*d/4
        for _ in range(200):
            r=l+2
            while 2*r<=h:
                # Consecutive right positions at distances 2r-l-2 and r-1
                smin=2*r-(l+1)
                assert smin>r and smin-(l+1)==2*(r-(l+1))
                r=smin+rng.randrange(0,8)
                n+=1
    return n


def run_fixture(h,d,m,seed):
    rng=Random(seed)
    l=d.bit_length()-1
    q=2*d*m
    neighbors=[set() for _ in range(q)]
    pair_count=0
    for i in range(m):
        for bit in (0,1):
            a=d*(2*i+bit)
            neighbors[a].add(a)
            pair_count+=1
            for j,s in product(range(i),range(2)):
                x=a+rng.randrange(d)
                y=d*(2*j+s)+rng.randrange(d)
                neighbors[x].add(y)
                neighbors[y].add(x)
                pair_count+=1
    def group(i):
        return range(2*d*i,2*d*(i+1))
    # Pair availability with one designated branch (self included)
    for i,j,b in product(range(m),range(m),range(2)):
        target=set(range(d*(2*j+b),d*(2*j+b+1)))
        assert any(target & neighbors[x] for x in group(i))
    # Each label requests on its own witness path.
    requests={}
    rejected=0
    def tree(path,ancestors):
        nonlocal rejected
        i=len(path)
        U=set()
        for r in range(1,i//2+1):
            k=i-2*r
            for x in group(ancestors[k]):
                w=word(x,r+1)
                if path[k:k+r]==w[:r] and path[k+r]!=w[r]:
                    U.add(x)
        unfit=set(ancestors[-2*l:])
        unfit.update(x//(2*d) for x in U)
        unfit.update(y//(2*d) for x in U for y in neighbors[x])
        rejected+=len(unfit)
        color=rng.choice([x for x in range(m) if x not in unfit])
        for x in group(color):
            a=path+word(x,h-i)
            requests.setdefault(a,set()).add((x,i))
        if i==h:
            return requests.pop(path)
        children=[tree(path+(b,),ancestors+[color]) for b in range(2)]
        a,b=children
        for x,k in a:
            for y in neighbors[x]:
                assert (y,2*i-k) not in b
        return a|b
    def word(x,n):
        digits=tuple(map(int,bin(x%(2*d))[2:].zfill(l+1)))+(1,)+(0,)*n
        return digits[:n]
    tree((),[])
    assert not requests
    return pair_count,rejected


if __name__=="__main__":
    print("Dyadic residue and marker inequalities",residue_checks())
    print("Long divergence count steps",sparse_counts())
    examples=[run_fixture(j,8,152,17+j) for j in range(6,11)]
    print("Sampled type-pair matches and rejected candidate types",examples)
