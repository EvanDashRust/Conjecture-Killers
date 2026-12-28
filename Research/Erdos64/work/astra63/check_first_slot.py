"""Finite controls for first_bad_slot.md, singleton_test.md and first_body_pressure.md.

All integer arithmetic below uses gamma=1/4, delta=1/8 unless noted.
The geometric example has extra bivalents. Do not use it as an ordinary body.
"""
from collections import Counter
from itertools import combinations_with_replacement, product
from math import ceil
from random import Random


def edge(G,u,v):
    assert u!=v and v not in G[u]
    G[u].add(v)
    G[v].add(u)


def new(G):
    v=len(G)
    G[v]=set()
    return v


def path(G,a,b,d,t):
    seq=[a]+[new(G) for _ in range(d-1)]+[b]
    for x,y in zip(seq,seq[1:]):
        edge(G,x,y)
    for j in t:
        v=new(G)
        edge(G,seq[j-1],v)
        edge(G,seq[j],v)


def connected(G,drop):
    hit={next(x for x in G if x!=drop)}
    pending=list(hit)
    while pending:
        for v in G[pending.pop()]:
            if v!=drop and v not in hit:
                hit.add(v)
                pending.append(v)
    return len(hit)==len(G)-int(drop in G)


def lengths(G,a,b):
    found=set()
    def visit(u,P):
        if u==b:
            found.add(len(P)-1)
            return
        for v in G[u]:
            if v not in P:
                visit(v,P|{v})
    visit(a,{a})
    return found


def cycles(G):
    # Each cycle is witnessed in each direction from its least-labelled site.
    seen=Counter()
    for v in sorted(G):
        def visit(u,P):
            if v in G[u] and len(P)>2: seen[len(P)]+=1
            for w in G[u]:
                if w>v and w not in P:
                    visit(w,P|{w})
        visit(v,{v})
    assert all(n%2==0 for n in seen.values())
    return dict(sorted((p,n//2) for p,n in seen.items()))


def dy(x):
    return x>=4 and x&(x-1)==0


def excess(Y,w=0):
    A=maxscore=None
    for val in sorted(Y):
        if val-1 not in Y:
            A=val
        if val-A>=w:
            score=val-2*A
            if maxscore is None or score>maxscore:
                maxscore=score
    return maxscore


def total(words,q=0):
    V={q}
    for X in words:
        V={a+b for a in V for b in X}
    return V


def passes(Y,J):
    return max(Y)<=J or 8*excess(Y)>=max(Y)


def toy():
    G={}
    s,t,u,v=(new(G) for _ in range(4))
    path(G,s,t,7,[2,4,6])
    edge(G,s,u)
    edge(G,t,v)
    path(G,u,v,12,[2,4])
    path(G,u,v,37,[])
    assert all(connected(G,w) for w in G)
    C=cycles(G)
    assert not any(map(dy,C))
    X={x+1 for x in lengths(G,s,t)}
    assert X=={8,9,10,11,15,16,17,40}
    print("physical toy",len(G),dict(Counter(map(len,G.values()))),sorted(X), C)
    Y={1}
    for k in range(1,23):
        Y=total([Y,X])
        assert all(any(dy(m-z) for m in Y) for z in range(k+2))
        if k>=3:
            assert set(range(8*k+1,17*k+2))<=Y
        if k==1: assert passes(Y,41)
        if k==2:
            assert not passes(Y,41)
            print("first two-term failure",sorted(Y),excess(Y))


def small_cost():
    # Small nonbare spectra with a unit, satisfying the slot margin (2).
    J=8
    S=[{1,2,3},{2,3,5},{1,3,5,6},{2,4,5,8},{3,4,7,8}]
    assert all(max(X)<=J and 8*(max(X)-2*min(X))>=2*max(X)-10 for X in S)
    K=0
    N=Counter()
    for k in range(1,J+1):
        for W in combinations_with_replacement(S,k):
            L=total(W)
            val=excess(L,J if k==J else 0)
            assert val is not None
            K=max(K, 2*sum(map(max,W))-10*k-8*val)
            N["small_words"]+=1
    assert K<=10*J*J
    # Additional terms can use their extrema. All sums verified literally.
    for k in (J+1,J+2,J+3):
        for W in combinations_with_replacement(S,k):
            val=excess(total(W))
            assert 8*val>=2*sum(map(max,W))-10*k-K
            N["longer_small_words"]+=1
    print("small aggregate",dict(N),"8K",K)


def aggregate():
    rng=Random(32964)
    C=Counter()
    J=32
    k0=10*(J+1)
    for _ in range(150):
        n=rng.randint(0,k0+30)
        k=rng.randint(0,16)
        if n+k==0: continue
        A=[]
        for j in range(n):
            m=rng.randrange(8,J)
            d=rng.randint(2,3*m//8)
            a=rng.randint(d,m-1)
            X={d,m,a,a+1}
            A.append(X)
        B=[]
        for j in range(k):
            m=rng.randint(J,400)
            d=rng.randint(2, m//4)
            b=2*d+1+ceil((m+1)/8)
            X=set(range(d,b+1))|{m}
            assert 8*(excess(X)-1)>=m+1
            B.append(X)
        # Compute sumsets as bitsets.
        Y=2
        for X in A+B:
            Z=0
            for x in X:
                Z|=Y<<x
            Y=Z
        V={i for i in range(Y.bit_length()) if Y>>i&1}
        mY=max(V)
        eY=excess(V)
        if sum(max(X)+1 for X in B)>=8*J or n>=k0:
            assert 8*eY>=mY
            C['forced']+=1
        if n>=k0:
            C['reserve_cut']+=1
        if n+k<=8:
            for z in range(n+k+2):
                assert excess({x-z for x in V})==eY+z
                C['translations']+=1
        C['words']+=1
    # Exercise all downward shifts separately on a sparse alphabet.
    Q=[{2,3,7},{4,5,12},{5,6,19}]
    for k in range(1,7):
        for W in combinations_with_replacement(Q,k):
            V=total(W,1)
            e=excess(V)
            for z in range(k+2):
                assert excess({x-z for x in V})==e+z
                C['translations']+=1
    print("word checks",dict(C))



def window():
    s=8
    small=[{2,3,6},{2,3,7},{2,4,5,7},{3,4,8}]
    large=[{3,4,5,6,7,8,9,10,18},{4,5,6,7,8,9,10,11,12,13,20},
           set(range(5,22))|{36},set(range(6,29))|{52}]
    assert all(8*(max(X)-2*min(X))>=2*max(X) for X in small+large)
    assert all(8*(excess(X)-1)>=max(X)+1 for X in large)
    C=Counter()
    K=0 # measured in eighths
    for k in range(1,s+1):
        for V in combinations_with_replacement(small,k):
            val=excess(total(V),s if k==s else 0)
            assert val is not None
            K=max(K,2*sum(map(max,V))-8*val)
            C["small_critical_words"]+=1
    for k in range(s+1,s+6):
        for V in combinations_with_replacement(small,k):
            assert 8*excess(total(V))>=2*sum(map(max,V))-K
            C["longer_critical_words"]+=1
    J=1+8*s+K+9
    rng=Random(33164)
    for _ in range(3000):
        l=rng.randint(3,50)
        n=rng.randint(0,20)
        G=rng.randint(0,13)
        V=[rng.choice(small) for j in range(n)]+[rng.choice(large) for j in range(G)]
        z=rng.randrange(n+G+1) if V else 0
        q=1+sum(map(max,V))
        A=total(V,1)
        assert passes(A,J)
        # Test both endpoint charges at an arbitrary l and admissible internal joins.
        CYC={x+l-z-1 for x in A}
        assert min(CYC)>=3
        assert 8*excess(CYC)>=q-1-8*l-K
        if not any(map(dy,CYC)):
            assert q-1<8*l+K
            C["avoiding_circuit_charges"]+=1
        R={x+2 for x in CYC}
        M=max(R)
        reserve=sum(sorted((max(X) for X in V if max(X)>s),reverse=True)[:8])
        assert 8*excess(R)>=2*M-reserve-10*(l+2)-K
        if 8*excess(R)<M:
            assert M<reserve+10*(l+2)+K
            C["failing_route_charges"]+=1
        C["mixed_routes"]+=1
    print("singleton window",dict(C),"8K",K,"J",J)


if __name__=="__main__":
    if not __debug__: raise RuntimeError("assertions required")
    toy()
    small_cost()
    aggregate()

    window()
