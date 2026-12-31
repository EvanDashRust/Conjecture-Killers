"""Finite controls for residue_backbone.md. Python standard library only.

The synthetic graphs need not be dyadic-free and have no asserted minimum
comparison license. They test graph identities, not a denial sequence.
"""
from itertools import combinations,combinations_with_replacement
from math import gcd
from random import Random
RNG=Random(1093246)


def add_edge(G,x,y):
    assert x!=y
    G.setdefault(x,set()).add(y)
    G.setdefault(y,set()).add(x)


def remove(G,removed):
    return {x:nb-removed for x,nb in G.items() if x not in removed}


def components(G,absent):
    unseen=set(G)-absent
    while unseen:
        x=unseen.pop()
        q=[x]
        U={x}
        while q:
            x=q.pop()
            nxt=G[x]&unseen
            q.extend(nxt)
            U.update(nxt)
            unseen-=nxt
        yield frozenset(U)


def nb(G,U):
    return set.union(*(G[v] for v in U))-U


class MissingHypothesis(Exception):
    pass


def robust(G,cap=2):
    core=set(G)
    sides=set()
    for j in range(cap+1):
        for cut in combinations(G,j):
            pieces=list(components(G,set(cut)))
            if sum(2*len(p)>len(G) for p in pieces)!=1:
                raise MissingHypothesis
            for p in pieces:
                if 2*len(p)<=len(G):
                    core-=p
                    sides.add(p)
    maximal=[U for U in sides if not any(U<V for V in sides)]
    if any(4*len(U)>=len(G) for U in maximal):
        raise MissingHypothesis
    assert all(len(nb(G,U))<=cap for U in maximal)
    for U,V in combinations(maximal,2):
        assert U.isdisjoint(V) and V.isdisjoint(nb(G,U))
    assert set(G)-core==set().union(*maximal)
    for U in maximal:
        assert nb(G,U)<=core
    return core,maximal


def paths(G,a,b,allowed):
    q=[(a,)]
    while q:
        p=q.pop()
        for x in G[p[-1]]:
            if x in p:continue
            if x==b:
                yield p+(x,)
            elif x in allowed:
                q.append(p+(x,))


def corpus(d):
    n=6
    G={i:set() for i in range(n)}
    def extend(a,b,l):
        for _ in range(l-1):
            x=len(G)
            add_edge(G,a,x)
            a=x
        add_edge(G,a,b)
    for u,v in combinations(range(n),2):
        length=d*(1+int(RNG.randrange(6)==1))
        if d>1 and u==0:
            length+=int(v==1)
        extend(u,v,length)
    for _ in range(3):
        add_edge(G,RNG.randrange(n),len(G))
    # The alternative increases length by d while keeping its interior
    # in the existing side between two robust terminals.
    if d>=3:
        i,j=next((a,b) for a in range(n,len(G)) for b in G[a] if b>=n)
        extend(i,j,d+1)
    return G


def stage(G,d):
    core,sides=robust(G)
    assert core==set(range(6))
    good=remove(G,{0})
    new,_=robust(good)
    assert new<=core
    checked=0
    for a,b in combinations(sorted(new),2):
        for P in paths(good,a,b,set(good)):
            assert (len(P)-1)%d==0
            for i,x in enumerate(P):
                if x in core:continue
                W=next(V for V in sides if x in V)
                assert len(nb(G,W))==2
            checked+=1
    return checked,len(sides)


def robust_failures():
    # Check all one-vertex shrinkages of several complete graphs with
    # randomly chosen missing edges, retaining the giant hypotheses.
    ntests=nfail=0
    for _ in range(180):
        G={k:set() for k in range(10)}
        for a,b in combinations(G,2):
            if RNG.randrange(100)<63:add_edge(G,a,b)
        try:
            old,_=robust(G)
        except MissingHypothesis:
            continue
        for v in G:
            J=remove(G,{v})
            try:
                core,sides=robust(J)
            except MissingHypothesis:
                continue
            assert core<=old
            for w in old-set([v])-core:
                W=next(U for U in sides if w in U)
                assert v in nb(G,W)
                nfail+=1
            ntests+=1
    assert nfail>0
    return ntests,nfail


def image_tests():
    count=0
    D=128
    for a,b in combinations_with_replacement([1,2,4,8,16,32],2):
        for p,q in [(a,b),(b,a)]:
            for d in range(1,180):
                A={p,D-p}
                B={d+q,d+D-q}
                assert len(A)==len(B)==2 and len(A&B)<=1
                if A&B:
                    c=p+d+q
                    assert c>=4 and c&(c-1)==0
                    count+=1
    return count


if __name__=="__main__":
    sample=[stage(corpus(d),d) for d in (1,2,3,4,5,6)]
    print("nested graph tests", len(sample))
    print("paths realizing divisor",sum(t[0] for t in sample))
    print("maximal sides",sum(t[1] for t in sample))
    print("shrunk graphs and losses",*robust_failures())
    print("image collision checks",image_tests())
    assert 583+42*9<=970 and 420+90+1<550 and 980-4>960
    assert 3*(400-101)>2*400
    print("exponent and divisor guards passed")
