"""Tiny through tests with loss at common endpoints. Not an order computation."""
import networkx as nx
from itertools import combinations
from random import Random
rng=Random(623)
visits=turns=stars=0
for G in nx.graph_atlas_g():
    if len(G)<4 or not nx.is_connected(G) or min(dict(G.degree()).values())<3:continue
    if G.size()>12:continue
    if any(not nx.is_connected(G.subgraph(set(G)-set(U))) for U in combinations(G,2)):continue
    e=list(G.edges())
    for x,y in e:
        H=G.copy();H.remove_edge(x,y)
        P=max(nx.all_simple_paths(H,x,y),key=len)
        # Put hypothetical variable positions among nonchosen slots incident to either end.
        used={tuple(sorted(q)) for q in zip(P,P[1:])}
        possible=[]
        for a,b in [(x,y),(y,x)]:
            F=H.copy();F.remove_node(a)
            for c in H[a]:
                if tuple(sorted((a,c))) in used: continue
                T=max(len(p)-1 for p in nx.all_simple_paths(F,b,c))
                possible.append((c,T))
                turns+=1
        for L in range(len(P)):
            Z={v for i,v in enumerate(P) if min(i,len(P)-1-i)<=L}
            Q=G.subgraph(set(G)-Z)
            for W in nx.connected_components(Q):
                if not W&set(P):continue
                assert not W&{v for v,t in possible if t<=L}
                visits+=1
# Record arithmetic and independence of the selected disjoint replacements.
for _ in range(2000):
    n=rng.randint(60,500)
    T=rng.randrange(2,20)
    intervals=[]
    for p in range(rng.randrange(1,40)):
        a=rng.randrange(n-1);b=rng.randint(a+1,min(a+4*T,n))
        intervals.append((a,b,rng.randint(1,b-a)))
    old=list(intervals)
    chosen=[]
    for a,b,s in intervals:
        if all(r<a or l>b for l,r,t in chosen):chosen.append((a,b,s))
    assert all(any(l-4*T<=x<=r+4*T for l,r,_ in chosen) for a,b,_ in old for x in (a,b))
    sums={0}
    for a,b,s in chosen:sums|={v+s for v in sums}
    assert len(sums)>len(chosen)
    stars+=len(chosen)
print("real terminal movement and middle-component tests",turns,visits)
print("independent short-span replacements",stars)
payments=0
for _ in range(5000):
    costs=[(rng.randint(3,150),rng.randint(1,50)) for i in range(rng.randrange(1,40))]
    n=3+sum(b-2 for b,h in costs)
    assert sum(b for b,h in costs)<=3*n
    x=sum(int((b*h)**.5) for b,h in costs)
    assert x*x<=3*n*sum(h for b,h in costs)
    payments+=len(costs)
print("telescoping payments",payments)
print("PASS local geometry and arithmetic only")
