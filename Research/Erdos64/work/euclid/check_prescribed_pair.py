"""Physical subregions and prescribed rows. No analytic constants are tested."""
from collections import Counter
from itertools import combinations
from random import Random
import networkx as nx

out=Counter()
rng=Random(64975)


def paths(g,x,y):
    return list(nx.all_simple_paths(g,x,y))


def proper(g,labels,x,y):
    return paths(g.subgraph(set(g)-labels|{x,y}),x,y)


def costs(paths):
    return {len(p)-1 for p in paths}


def audit(g,labels,s,t):
    open_set=set(g)-labels
    old={a:costs(proper(g,labels,s,a)) for a in sorted(labels-{s})}
    hi={a:max(m) for a,m in old.items()}
    lo={a:min(m) for a,m in old.items()}
    p0=hi[t]
    A=set().union(*[set(p) for p in proper(g,labels,s,t)])
    assert nx.is_connected(g.subgraph(A-{s,t}))
    assert lo[t]>=nx.shortest_path_length(g,s,t)
    X=labels-{s,t}
    for x in X:
        if set(g[x])&A:
            assert lo[x]<=p0+1
    pieces=list(nx.connected_components(g.subgraph(open_set-A)))
    for C in pieces:
        boundary=set(nx.node_boundary(g,C))
        v,=boundary&A
        assert v in open_set and boundary-{v}<=X
        region=g.subgraph(C|boundary).copy()
        region.remove_edges_from(combinations(boundary,2))
        assert all(region.degree(u)==g.degree(u) for u in C)
        for x in boundary-{v}:
            menu=costs(proper(region,boundary,x,v))
            assert lo[x]-p0<=min(menu)<=max(menu)<=hi[x]
            out["joint_prices"]+=1
            for y in boundary-{v,x}:
                menu=costs(proper(region,boundary,x,y))
                assert lo[x]-hi[y]<=min(menu)<=max(menu)<=hi[x]+hi[y]
                out["other_prices"]+=1
        for F in (boundary-{v}, *(({x}) for x in sorted(boundary-{v}))):
            if not F:
                continue
            value,x,y=min((min(costs(proper(region,boundary,a,b))),a,b)
                          for a in F for b in boundary-F)
            assert value==nx.shortest_path_length(region,x,y)
            assert max(costs(paths(region,x,y)))<=2*len(labels)*max(hi[a] for a in boundary-{v})
            out["proper_cuts"]+=1
    for mask in range(1<<len(pieces)):
        removed=set().union(*(p for j,p in enumerate(pieces) if mask>>j&1))
        vertices=open_set-removed
        active=set(nx.node_boundary(g, vertices))&labels
        assert s in active and t in active
        w=g.subgraph(vertices|active)
        assert nx.is_connected(w)
        assert len({u for u in vertices if g.degree(u)!=w.degree(u)})<=mask.bit_count()
        assert costs(proper(w,active,s,t))==old[t]
        for x,y in combinations(sorted(active-{s}),2):
            assert max(costs(proper(w,active,x,y)))<=hi[x]+hi[y]
        out["restorations"]+=1
    out["rows"]+=1


for n in range(3,10):
    for _ in range(40):
        g=nx.random_labeled_tree(n,seed=rng)
        for j in range(rng.randrange(3)):
            g.add_edge(*rng.sample(range(n),2))
        labels=set(range(n,n+rng.randrange(3,7)))
        for x in sorted(labels):
            for j in rng.sample(range(n),1+rng.randrange(2)):
                g.add_edge(x,j)
        audit(g,labels,n,n+1)

# A genuine first scale drop in a multi-contact component attached at v.
g=nx.Graph()
nx.add_path(g,[101,0,1,2,102])
nx.add_path(g,[1,3,4,103])
nx.add_path(g,[3]+list(range(5,65))+[104])
nx.add_path(g,[3]+list(range(65,81))+[105])
audit(g,set(range(101,106)),101,102)

# A computational check on the cover quantifiers for simple graphs.
for n in range(3,7):
    pairs=list(combinations(range(n),2))
    for mask in range(1<<len(pairs)):
        graph=nx.Graph()
        graph.add_nodes_from(range(n))
        graph.add_edges_from(e for j,e in enumerate(pairs) if mask>>j&1)
# Any nonedge with an isolated end contradicts the row requirement
        # with those two contacts as L and all others as X.
        strong=all(graph.degree(a) and graph.degree(b) for a,b in pairs
                   if not graph.has_edge(a,b))
        assert strong==all(graph.degree(x) for x in graph)
        if n>=4 and nx.number_of_isolates(graph):
            for a,b in pairs:
                if not graph.degree(a) or not graph.degree(b):
                    continue
                left=set(graph)-{a,b}
                if any(u in left and v in left for u,v in graph.edges):
                    continue
                assert any(not(set(graph[y])&{a,b}) for y in left)
                out["two_site_covers"]+=1
                break
        out["support_graphs"]+=1
print(dict(sorted(out.items())))
