"""Exact phase tests, including two fragmented high-ratio adversaries."""
from itertools import combinations, product
from random import Random
from collections import Counter
from bisect import bisect_left

counts = Counter()
rng = Random(640212)


def next_pow(x):
    return max(4, 1 << (x-1).bit_length())


def pieces(a, gap=1):
    start = prev = a[0]
    for x in a[1:]:
        if x-prev > gap:
            yield start, prev
            start = x
        prev = x
    yield start, prev


def gap(a):
    return max((b-c for c,b in zip(a,a[1:])),default=0)


def f(a,b):
    good=[]
    for x,y in pieces(a):
        for l,u in pieces(b, y-x+1):
            assert next_pow(x+l)>y+u
            assert y+u <= 2*(x+l)-3
            counts["opposite clusters"]+=1
        if y-x+1>=gap(b):
            good.append((x,y-x,max(a)-y))
    return good


def audit(a,b):
    if any(next_pow(x+y)==x+y for x,y in product(a,b)):
        return
    m=max(a)+max(b)
    d=min(a)+min(b)
    if m<4:
        return
    p=1 << (m.bit_length()-1)
    left=f(a,b)
    right=f(b,a)
    for (x,w,r),(y,v,s) in product(left,right):
        assert r+s+2*(w+v)<=2*d-6
        assert abs(max(a)-max(b))<2*max(min(a),min(b))
        if m-p>=max(r,s):
            assert 2*p-m<=d-r-s-w-v-2
            counts["near next power"]+=1
        else:
            assert 0<m-p<max(r,s)<=2*d-6
            counts["just past a power"]+=1


def intervals():
    for m in range(10,19):
        M=2**m
        w=1 << (m//2)
        P=M**3
        # Lower and upper residues of the ordinary blocks. No enumeration of P.
        assert 8*w<M//2
        assert 4*w-2*w>0 and M//2-4*w+2*w<M
        assert 8*w-w>0 and M-8*w+w<M
        powers=[2**i for i in range(m+1,3*m)]
        for x,y in combinations(powers,2):
            if (x.bit_length()-y.bit_length())&1:
                assert next_pow(x+y-3*w)>x+y+3*w
                counts["actual opposite power boxes"]+=1
        assert 2*M-3*w>M
        assert (M//2+8*w)<M+4*w
        assert 2**(3*m)-M//2-4*w<=P
    # Full finite block witness checked by interval intersections and sorted reflection.
    M=1024
    w=32
    P=2**18
    a=[j*M+i for j in range(1,P//M) for i in range(4*w,M//2-4*w+1)]
    b=a.copy()
    for k in range(11,18):
        c=b if k&1 else a
        c.extend(range(2**k-w,2**k+w+1))
    a.sort()
    b.sort()
    for x in a:
        for j in range(11,20):
            t=2**j-x
            i=bisect_left(b,t-w)
            assert i==len(b) or b[i]>t+w
            counts["full reflected blocks"]+=1
    for s in (a,b):
        assert min(v-u for u,v in pieces(s))>=2*w
        assert max(x-2*y for y,x in zip(s,s[1:]))<0
        assert gap(s)==M//2+8*w


def circular():
    for m in range(4,17):
        M=2**m-1
        def turns(a):
            return (a^((a<<1 & M) | (a>>(m-1)))).bit_count()
        t=[turns(x) for x in range(M)]
        for x,j in enumerate(t):
            assert t[-x%M]==j
            for k in range(m):
                assert abs(t[(x+(1<<k))%M]-j)<=2
                counts["cyclic carry checks"]+=1
        # Small variations of the bit-width choice, including insertion and deletion.
        if m>=12:
            w=1
            # Three is inadequate at equality. Keep the failure as a negative control.
            if m==14:
                assert any(2*t[x]<=m-6 and 2*t[((1<<k)-x-s)%M]>=m+6
                           for x in range(M) for k in range(m) for s in range(-3,4))
                counts["rejected zero-slack approximation"]+=1
            gap1=4
            V=1<<(m-2)
            U=1<<(m-3)
            left={x for x,j in enumerate(t) if 2*j<=m-2*gap1}
            right={x for x,j in enumerate(t) if 2*j>=m+2*gap1}
            right.add(V)
            for k in range(m):
                for s in range(-3*w,3*w+1):
                    left.discard(((1<<k)-V-s)%M)
            assert U in left
            assert all(((1<<k)-x-s)%M not in right for k in range(m)
                       for x in left for s in range(-3*w,3*w+1))
            counts["rotating modular families"]+=1


if __name__=="__main__":
    menus=[list(j) for s in range(1,10)
           for j in combinations(range(2,11),s)]
    for a,b in combinations(menus,2):
        audit(a,b)
    for i in range(14000):
        a=sorted(rng.sample(range(2,110),rng.randrange(1,14)))
        b=sorted(rng.sample(range(2,100),rng.randrange(1,14)))
        audit(a,b)
    intervals()
    circular()
    for k in sorted(counts):
        print(k,counts[k])
