"""Topological parts of the repeated small-side test and bounded-height cuts."""
from collections import Counter
from itertools import combinations
from random import Random
import networkx as nx

rng=Random(97664)
cnt=Counter()


def sides(g,exclude):
    for a,b in combinations(sorted(g),2):
        comps=list(nx.connected_components(g.subgraph(set(g)-{a,b})))
        if len(comps)>1:
            for component in comps:
                if exclude.isdisjoint(component):
                    yield component,a,b


def probe(q,s,t,side,whole):
    base=set(q) if whole else side|{s,t}
    u=q.subgraph(base).copy()
    if not whole and u.has_edge(s,t):
        u.remove_edge(s,t)
    j=u.copy()
    j.add_edge(s,t)
    assert nx.is_biconnected(j)
    c=max(map(len,nx.simple_cycles(q)))
    paths=list(nx.all_simple_paths(u,s,t))
    assert set().union(*map(set,paths))==base
    assert max(map(len,paths))-1<=c
    for y in sorted(base-{s,t}):
        route=max(nx.all_simple_paths(u,s,y), key=len)
        f=j.copy()
        while (hit:=next(sides(f,{s,t,y}),None)) is not None:
            nodes,a,b=hit
            f.remove_nodes_from(nodes)
            f.add_edge(a,b)
            assert nx.is_biconnected(f)
            cnt["suppressed"]+=1
        seen=[(i,v) for i,v in enumerate(route) if v in f]
        assert nx.is_simple_path(f,[v for i,v in seen])
        cost={}
        for (a,v),(b,w) in zip(seen,seen[1:]):
            cost[v,w]=cost[w,v]=b-a
        for cycle in nx.simple_cycles(f):
            total=sum(cost.get((v,w),1) for v,w in zip(cycle,cycle[1:]+cycle[:1]))
            assert total<=c
            cnt["cycle_lifts"]+=1
        cutoff=len(route)
        for survive,a,b in sides(f,{s,t}):
            assert y in survive
            comps=list(nx.connected_components(q.subgraph(set(q)-{a,b})))
            old=next(part for part in comps if y in part)
            assert len(comps)>=2 and old&set(f)==survive
            if not whole:
                assert old<side
            pos=[i for i,v in enumerate(route) if v in old]
            start=min(pos)-1
            assert route[start] in (a,b)
            assert all(x in old or x in (a,b) for x in route[start:])
            assert all(x in old or v in old for x,v in zip(route[start:],route[start+1:]))
            cnt["other_gate_reentry"]+=len(pos)<len(route)-min(pos)
            cutoff=min(cutoff,min(pos))
            cnt["terminal_sides"]+=1
        initial={v for i,v in seen if i<cutoff}
        for a,b in combinations(f,2):
            parts=nx.connected_components(f.subgraph(set(f)-{a,b}))
            assert sum(bool(p&initial) for p in parts)<=1
        cnt["paths"]+=1
    cnt["tests"]+=1


def reduce(g,root):
    a,b=root
    q=g.copy()
    # Geometric pruning control, using small thresholds and no claim of
    # the large-scale absorption. Verify the full j-to-retained loss bill.
    while True:
        low={v for v in q if q.degree(v)<3}
        options=[(s,i,j) for s,i,j in sides(q,{a,b}) if len(s&low)>=2]
        useful=[]
        for s,i,j in options:
            u=q.subgraph(s|{i,j}).copy()
            if u.has_edge(i,j):
                u.remove_edge(i,j)
            p=nx.shortest_path(u,i,j)
            if len(s)>len(p)-2:
                useful.append((s,i,j,p))
        if not useful:
            break
        s,i,j,p=min(useful,key=lambda e:len(e[0]))
        keep=q.subgraph(set(q)-s).copy()
        nx.add_path(keep,p)
        assert nx.is_biconnected(keep) and keep.has_edge(a,b)
        assert sum(keep.degree(v)<3 for v in keep)<=len(low)-len(low&s)+len(p)-2+2
        q=keep
        cnt["shortenings"]+=1


for g in nx.graph_atlas_g():
    if not (4<=len(g)<=7 and g.size()<=10 and nx.is_biconnected(g)):
        continue
    e=rng.choice(sorted(g.edges))
    probe(g,*e,set(),True)
    cut=list(sides(g,set(e)))
    for side,s,t in cut[:2]:
        probe(g,s,t,side,False)
    reduce(g,e)

# A family of binary nested cuts with many sites of degree two.
for n in range(2,7):
    g=nx.Graph([(0,1)])
    prev=(0,1)
    for j in range(n):
        a,b=3*j+2,3*j+3
        g.add_edges_from([(prev[0],a),(prev[1],b),(a,b)])
        nx.add_path(g,[a,b+1,b])
        prev=(a,b)
    assert nx.is_biconnected(g)
    reduce(g,(0,1))
    if n<=3:
        probe(g,0,1,set(),True)

# Independent arithmetic check on two-threshold summation in LongPathSurplus.
for _ in range(2000):
    c=rng.randrange(1,200)
    g=rng.randrange(1,90)
    z=rng.randrange(100)
    j=[0]*g
    for it in range(2*z):
        j[rng.randrange(g)]+=1
    p=[rng.randrange(1,100*c+1) for _ in range(g)]
    fixed=sum(x for x,t in zip(p,j) if t and x<=20*t)
    bridges=rng.randint(0,g+1+2*z)
    assert fixed<=40*z
    assert sum(p)+bridges<=2*sum(p)+1+2*z
    cnt["chain_bills"]+=1
assert cnt["terminal_sides"] and cnt["shortenings"]
print(dict(sorted(cnt.items())))
