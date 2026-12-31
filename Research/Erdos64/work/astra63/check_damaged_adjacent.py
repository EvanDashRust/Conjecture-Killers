"""Finite geometry checks only."""
import networkx as nx
from itertools import combinations,product
from random import Random

def square(G):
    return any(len(set(G[a])&set(G[b]))>1 for a,b in combinations(G,2))

def test(G,s,t):
    I=set(G)-{s,t}
    if G.has_edge(s,t) or not nx.is_connected(G.subgraph(I)):
        return (0,0,0)
    L=[]
    for z in range(len(I)-1,0,-1):
        for q in combinations(I,z):
            S=set(q)
            if any(S<=a for a,b in L):continue
            B=set().union(*(set(G[v]) for v in S))-S
            if len(B)<=2:
                assert len(B)==2
                L.append((S,B))
    for (a,b),(c,d) in combinations(L,2):
        assert not a&c and not b&c and not d&a and b!=d
    U=set(G)-set().union(*(a for a,b in L))
    R=G.subgraph(U).copy()
    for S,b in L:
        x,y=b;R.add_edge(x,y)
        H=G.subgraph(S|b)
        P=list(nx.all_simple_paths(H,x,y))
        assert set().union(*map(set,P))==S|b
        if all(G.degree(v)>=3 for v in S):assert len(set(map(len,P)))>=2
    R.add_edge(s,t)
    assert len(R)>=4
    assert all(nx.is_connected(R.subgraph(U-set(q))) for q in combinations(U,2))
    return (1,len(L),int(G.degree[s]>2 or G.degree[t]>2))

count=slots=high=shared=0
for G in nx.graph_atlas_g():
    if len(G)<3 or not nx.is_biconnected(G):continue
    if not square(G):
        for s,t in combinations(G,2):
            a,b,c=test(G,s,t)
            count+=a;slots+=b;high+=c
    if G.size()>2*len(G)+1:continue
    for u in G:
        H=G.copy();H.remove_node(u)
        if len(H)<3 or not nx.is_biconnected(H):continue
        for s,t in combinations(G[u],2):
            if len(set(map(len,nx.all_simple_paths(H,s,t))))!=1:continue
            shared+=1
            R=G.copy();R.remove_edges_from([(s,u),(t,u)])
            assert square(R) or any(G.degree(v)<3 for v in H if v not in (s,t))
print("rigid cases, nonempty expansions, high ports, exact common turns",count,slots,high,shared)

rng=Random(623);n=0
for _ in range(1500):
    D=rng.randint(3,30)
    costs=[rng.randint(1,D) for i in range(rng.randint(1,100))]
    p=0;windows=[];pairs=set()
    for x in costs:
        a=rng.randint(1,200)
        windows.append((p,p+D+a))
        base=p+rng.randrange(D+1)
        pairs.update(range(base,base+1+a//10))
        p+=x
    disjoint=[]
    for l,r in sorted(windows,key=lambda x:x[0]-x[1]):
        if not any(max(l,u)<=min(r,v) for u,v in disjoint):
            disjoint.append((l,r))
    assert all(any(u-(v-u)<=l<=r<=v+(v-u) for u,v in disjoint) for l,r in windows)
    assert p<=3*sum(r-l for l,r in disjoint)
    assert p<=3*(D+10)*len(pairs)
    n+=len(windows)
print("advance intervals and disjoint charging",n)
cases=0
for l in range(1,10):
    for steps in product(range(3),repeat=l):
        if 0 in steps[:-1]:continue
        coords=[sum(steps[:i]) for i in range(l)]
        if any(b-a==2 for a,b in combinations(coords,2)):continue
        assert len(steps)<=2 and sum(steps)<=3
        cases+=1
print("direct-only runs",cases)
print("PASS finite checks only")
