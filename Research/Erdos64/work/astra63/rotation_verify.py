"""Checks the small graphs, incidences and interval endpoints in rotation_barrier.md.
Uses direct DFS, independent of rotation_probe.py. No dependencies beyond Python.
"""
from collections import Counter
from itertools import combinations

RIM=[(0,1),(1,2),(2,10),(10,9),(9,0),(9,8),(8,13),(13,1)]
TILE=[(0,5),(0,6),(1,3),(1,6),(2,4),(2,5),(3,4),(3,6),(4,5)]
END=RIM+[(x,x+1) for x in [2,3,4,5,6,7,10,11,12]]

def graph(edges):
    g={}
    for u,v in edges:
        assert u!=v and v not in g.get(u,set())
        g.setdefault(u,set()).add(v)
        g.setdefault(v,set()).add(u)
    return g

def paths(g,u):
    used={u}
    def dfs(a):
        yield (a,)
        for b in g[a]-used:
            used.add(b)
            for p in dfs(b): yield (a,)+p
            used.remove(b)
    yield from dfs(u)

def cycles(g):
    for u in g:
        for p in paths(g,u):
            if len(p)>=3 and p[-1] in g[u] and min(p)==u and p[1]<p[-1]:
                yield p

def check3(g):
    assert len(g)>=4
    for k in range(3):
        for s in combinations(g,k):
            allowed=set(g)-set(s)
            seen={min(allowed)}
            q=list(seen)
            for v in q:
                for w in g[v]&allowed-seen:
                    if w not in seen:
                        seen.add(w)
                        q.append(w)
            assert seen==allowed

def orders(g):
    c=Counter(len(q) for q in cycles(g))
    print("Cycle lengths and counts",dict(sorted(c.items())))
    assert all(x&(x-1) for x in c)

def test():
    A=graph(END)
    orders(A)
    H=[p for p in paths(A,0) if len(p)==len(A)]
    c=Counter(p[-1] for p in H)
    print("Root 0 spanning paths",len(H),dict(sorted(c.items())))
    assert H and all(len(A[x])==3 for x in c)
    raw=[p for p in paths(A,0) if len(p)==len(A) and p[-1]==13]
    assert tuple(range(14)) in raw
    assert {x for x in A if len(A[x])==2}=={0,3,4,5,6,7,11,12}
    R=graph(RIM)
    orders(R)
    T=graph(TILE)
    orders(T)
    check3(graph(TILE+[(7,i) for i in range(3)]))
    menu=[p for p in paths(T,1) if p[-1]==2]
    lens=sorted({len(p)-1 for p in menu})
    print("Tile prices",lens,"spanning",next(p for p in menu if len(p)==7))
    assert lens==[3,4,5,6]
    assert all(min(len(p)-1 for p in paths(T,0) if p[-1]==u)==2 for u in (1,2))

    rails=[(2,20),(20,8),(10,21),(21,13)]
    B=[(a+d,b+d) for d in (0,30) for a,b in RIM+rails]+[(0,30),(20,50),(21,51)]
    K=graph(B)
    assert len(K)==18 and all(len(s)==3 for s in K.values())
    check3(K)
    print("Augmented tile and skeleton 3-connected")
    costs={frozenset((u+d,v+d)):1 for d in (0,30) for u,v in rails}
    central=frozenset((0,30))
    counts=Counter()
    for p in cycles(K):
        edges={frozenset((u,v)) for u,v in zip(p,p[1:]+p[:1])}
        k=sum(costs.get(e,0) for e in edges)
        mid=int(central in edges)
        counts[k,mid,len(edges)-k-mid]+=1
        if mid==0:
            assert k in (0,2,4)
            if k==0: assert len(p) in (5,6)
        # Check exact interval endpoints per projected cycle at a=16
        # and slopes to ensure the proof remains valid for larger powers.
        if k+mid:
            h=k+64*mid
            lo=4*h
            hi=7*h
            a=16
            base=(4*64 if mid else 4*k)
            assert base&(base-1)==0
            assert lo>=base and hi<2*base
            assert a*lo+len(p)>a*base and a*hi+len(p)<2*a*base
    print("Simple skeleton cycles",sum(counts.values()))
    print("By small chains, central chain, short edges",dict(sorted(counts.items())))
    print("PASS")

if __name__=="__main__":
    test()
