"""Finite controls for common_prefix_cut.md. Standard library only."""
from itertools import product, combinations
from random import Random

def bits(mask):
    while mask:
        b=mask&-mask
        yield b
        mask-=b

def sub(mask):
    w=mask
    while w:
        yield w
        w=(w-1)&mask
    yield 0

def reach(g,site,allowed):
    x=site&allowed
    while True:
        y=x
        for a in bits(x):
            y|=g[a]&allowed
        if y==x:return x
        x=y

def graph(n,edges):
    g={1<<i:0 for i in range(n)}
    for a,b in edges:
        g[1<<a]|=1<<b
        g[1<<b]|=1<<a
    return g

def prefix_geometry():
    seen=pair=shared=0
    A=7
    for r in (2,3,4):
        n=3+r
        U=((1<<n)-1)^A
        possible=list(combinations(range(3,n),2))
        for mask in range(1<<len(possible)):
            inside=[p for j,p in enumerate(possible) if mask>>j&1]
            g=graph(n,inside)
            if reach(g,8,U)!=U:continue
            for starts in product(list(bits(U)),repeat=3):
                G=graph(n,inside+[(j,w.bit_length()-1) for j,w in enumerate(starts)])
                cases=[]
                for x,w in zip(bits(A),starts):
                    for v in bits(U^w):
                        R=reach(G,w,(U|A)^x^v)
                        if R&A:continue
                        seen+=1
                        cases.append((x,v,R))
                for (x,v,R),(y,u,S) in combinations(cases,2):
                    if x==y:continue
                    assert not R&S and not R&u and not S&v
                    assert not any(G[a]&S for a in bits(R))
                    pair+=1
                    shared+=v==u
    assert shared and pair>shared
    print('regions, distinct pairs, shared v',seen,pair,shared)

def tests():
    rng=Random(64095)
    totals=[0,0,0]
    for _ in range(1200):
        n=8
        G=graph(n,[p for p in combinations(range(n),2) if rng.randrange(8)<2])
        V=(1<<n)-1
        def cuts(F,W,A):
            # Check all separators, accepting deleted endpoints.
            choices=[]
            for c in sub(F):
                if not reach(G,W,F^c)&A:choices.append(c)
            b=min(c.bit_count() for c in choices)
            return b,[c for c in choices if c.bit_count()==b]
        F=V
        A=rng.randrange(1,1<<n)
        X=rng.randrange(1,1<<n)
        d=cuts(F,X,A)[0]
        union=X
        for v in bits(V):
            if cuts(F,X|v,A)[0]==d:union|=v
        assert cuts(F,union,A)[0]==d
        totals[0]+=1
        linked=next((Y for Y in sub(X) if Y.bit_count()==d and cuts(F,Y,A)[0]==d),None)
        assert linked is not None
        for _ in range(4):
            B=rng.randrange(1,1<<n)
            h=cuts(F,linked|B,A)[0]
            if h>=d+3:
                assert any(cuts(F,linked|seq,A)[0]==d+3
                           for seq in sub(B&~linked) if seq.bit_count()==3)
                totals[1]+=1
            else:totals[2]+=1
    assert min(totals)>0
    print('unions, triple augmentations, residual demands',*totals)
if __name__=='__main__':
    assert __debug__
    prefix_geometry()
    tests()
