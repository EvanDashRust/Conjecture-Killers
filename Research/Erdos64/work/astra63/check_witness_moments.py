"""Moment ranks and a 2-connected cubic control. Python 3.10+, no imports outside Std."""
from collections import Counter
from itertools import combinations, product
from math import comb


def rank(words):
    pivots={}
    for w in words:
        while w:
            i=w.bit_length()
            if i not in pivots:
                pivots[i]=w
                break
            w ^= pivots[i]
    return len(pivots)


def masks(q,j):
    return [sum(1<<x for x in s) for s in combinations(range(2*q),j)]


def partners(x):
    a=0x55555555
    return ((x & a)<<1) | ((x & (a<<1))>>1)


def moment_rank(q,h,j):
    J=masks(q,2*h-j)
    return rank(sum(1 << k for k,b in enumerate(J)
                    if not (a&b) and (a|b)==partners(a|b))
                for a in masks(q,j))


def moment_bound(q,h):
    rows=[moment_rank(q,h,j) for j in range(h+1)]
    singles=[(1<<j)*comb(q,j) for j in range(h+1)]
    assert all(x>=y for x,y in zip(rows,singles))
    return rows[-1]+2*sum(rows[:-1]),singles[-1]+2*sum(singles[:-1])


def moment_controls():
    tests=0
    for p in (2,4,8):
        for q in range(max(1,(p-2)//2),6):
            h=q-(p-2)//2
            M,explicit=moment_bound(q,h)
            if h==1:
                assert M==p+2
            if p==4:
                assert M==(1<<(2*q-1))-(1<<(q-1))
            actual=[]
            # Each pair encodes an independent 3-bit even word.
            # Use straight translations of even weights at other sites.
            weights=[2*sum(bool(x & (3<<(2*i))) for i in range(q))
                     for x in range(1<<(2*q))]
            for extra in range(0,p,2):
                X=[x for x,w in enumerate(weights) if (w+extra)%p==0]
                assert len(X)>=M
                actual.append(len(X))
                # Subset zeta transform of the full binary indicator.
                A=[int((w+extra)%p==0) for w in weights]
                for i in range(2*q):
                    for z in range(1<<(2*q)):
                        if not (z>>i)&1:
                            A[z] ^= A[z^(1<<i)]
                for z,t in enumerate(A):
                    if z.bit_count()<=2*h:
                        tests+=1
                        assert t==int(z.bit_count()==2*h and partners(z)==z)
            print("p q h",p,q,h,"closed and matrix lower bounds",explicit,M,
                  "direct counts",actual)
    print("moment checks",tests)


def blocks(t):
    E=[]
    for i in range(3*t):
        o=2+6*i
        E.extend((o+a,o+b) for a,b in product((0,2,3),(1,4,5)) if (a,b)!=(0,1))
    for i in range(3):
        x=2+6*t*i
        E.extend(((0,x),(x+6*t-5,1)))
        E.extend((x+6*j+1,x+6*j+6) for j in range(t-1))
    return E


def basis(E):
    pivots={}
    words=[]
    for i,(a,b) in enumerate(E):
        w=(1<<a)|(1<<b)
        z=1<<i
        while w:
            j=w.bit_length()
            if j not in pivots:
                pivots[j]=(w,z)
                break
            u,v=pivots[j]
            w ^= u
            z ^= v
        if not w:
            words.append(z)
    return words


def mul(*objects):
    out={0:1}
    for obj in objects:
        new=Counter()
        for i,a in out.items():
            for j,b in obj.items():
                new[i+j]+=a*b
        out=new
    return out


def model(p):
    t=(p-1)//6
    E=blocks(t)
    n=18*t+2
    G=[set() for _ in range(n)]
    for x,y in E:
        assert x!=y and y not in G[x]
        G[x].add(y)
        G[y].add(x)
    assert len(E)==3*n//2 and all(len(row)==3 for row in G)
    for lost in [-1]+list(range(n)):
        a=int(lost==0)
        queue=[a]
        color={a:0}
        for x in queue:
            for y in G[x]-{lost}:
                if y not in color:
                    queue.append(y)
                    color[y]=1-color[x]
                assert color[y]!=color[x]
        assert len(color)==n-int(lost>=0)
    B=basis(E)
    assert p<=len(B)==9*t+2<2*p and all(v.bit_count()%2==0 for v in B)
    rho=rank(sum(((x&y).bit_count()%2)<<j for j,y in enumerate(B)) for x in B)
    assert rho==6*t+4 and rho>=p
    A=Counter()
    T=Counter()
    for mask in range(256):
        odd=0
        for i,(a,b) in enumerate(E[:8]):
            if mask>>i&1:
                odd ^= (1<<a)|(1<<b)
        if odd==0:
            A[mask.bit_count()]+=1
        elif odd==((1<<2)|(1<<3)):
            T[mask.bit_count()]+=1
    assert A=={0:1,4:5,6:2}
    assert T=={3:4,5:4}
    counts=mul(*([A]*(3*t)))+mul({2*t+2:3},*[T]*(2*t),*[A]*t)
    assert sum(counts.values())==1<<len(B) and max(counts)<3*p
    if p==16:
        assert (counts[16],counts[32])==(10575,190320)
    # Directly inspect the simple terminal paths in one block.
    paths=Counter()
    def visit(P):
        if P[-1]==3:
            paths[len(P)-1]+=1
            return
        for v in G[P[-1]]:
            if v in range(2,8) and v not in P:
                visit(P+[v])
    visit([2])
    assert paths==T
    # Local nonzero even words in the block are cycles since there are
    # only six vertices in this simple bipartite block.
    lengths=mul({0:3*t},{4:A[4],6:A[6]}) + mul({2*t+2:3},*[paths]*(2*t))
    assert set(lengths)=={4,6}|set(range(8*t+2,12*t+3,2))
    assert p not in lengths and 2*p not in lengths
    print('two-connected cubic bipartite n, r, p, rho',n,len(B),p,rho)
    print('lengths 4, 6 and every even price from',8*t+2,'to',12*t+2)
    print('counts at p and 2p',counts[p],counts[2*p])
    if p!=16:
        return
    # Also obtain spanning by exhibiting a basis of actual qualifying words.
    from random import Random
    rng=Random(6416)
    examples=[]
    for _ in range(500):
        mask=rng.getrandbits(20)
        x=0
        for j,v in enumerate(B):
            if mask>>j&1:
                x ^= v
        if x.bit_count() in (16,32) and rank(examples+[x])>len(examples):
            examples.append(x)
            if len(examples)==20:
                break
    assert rank(examples)==20
    print("explicit spanning family of dimension",len(examples))


if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("enable assertions")
    moment_controls()
    for p in (16,32,64,128):
        model(p)
    print("PASS. Finite controls only.")
