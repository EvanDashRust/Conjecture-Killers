"""Physical checks of two-level cuts, leaf accounting and paths via the opposite pole."""
from collections import Counter
from itertools import combinations
from random import Random
import networkx as nx

out = Counter()
rng = Random(97064)


# Use small-scale variable-width instances. The proof needs two disjoint
# interior level strips, with strip gap > k, and no path excess above k.
def check_crossings(g, s, t, rails, levels, radius):
    h = nx.single_source_shortest_path_length(g, s)
    d = h[t]
    k = max(len(p)-1 for p in nx.all_simple_paths(g, s, t))-d
    a, b = levels
    assert b-a-2*radius > k
    assert all(len(p)-1 <= d+k and nx.is_simple_path(g,p) for p in rails)
    owner = {v:i for i,p in enumerate(rails) for v in p}
    assert len(owner) == sum(map(len,rails))
    lists = []
    picks = []
    for level in levels:
        points = [next(v for v in p if h[v] == level) for p in rails]
        picks.append(points)
        strip = g.subgraph(v for v in g if abs(h[v]-level)<=radius)
        links = nx.Graph()
        links.add_nodes_from(range(len(rails)))
        for u,v in strip.edges:
            if u in owner and v in owner and owner[u]!=owner[v]:
                links.add_edge(owner[u],owner[v])
        off = strip.subgraph(set(strip)-owner.keys())
        for component in nx.connected_components(off):
            touched = {owner[v] for u in component for v in strip[u] if v in owner}
            links.add_edges_from(combinations(sorted(touched),2))
        lists.append(links)
    low, high = lists
    pairing = []
    samples = []
    for i in low:
        if low.degree(i) and high.degree(i):
            j, = low[i]
            assert set(high[i]) == {j}
            assert set(low[j]) == set(high[j]) == {i}
            if i<j:
                pairing.append((i,j))
                samples.append(picks[0][i])
        elif low.degree(i) == 0:
            samples.append(picks[0][i])
        else:
            samples.append(picks[1][i])
    assert 2*len(samples)>=len(rails)
    for x,y in combinations(samples,2):
        assert nx.shortest_path_length(g,x,y)>radius
        out["sample_distances"]+=1
    out["paired"]+=len(pairing)
    out["isolated"]+=len(rails)-2*len(pairing)
    out["rail_lists"]+=1


# Even when the same two rails meet at both levels, there need be no
# simple transverse path using both joins in reverse order.
for n in range(2,9):
    for seed in range(4):
        g=nx.Graph()
        s,t="s","t"
        rails=[[(i,j) for j in range(1,40)] for i in range(n)]
        for p in rails:
            nx.add_path(g,[s,*p,t])
        for i in range(0,n-1,2):
            for j in (10,28):
                if (seed+i+j)%4!=0:
                    if (seed+j)%2:
                        g.add_edge((i,j),(i+1,j))
                    else:
                        nx.add_path(g,[(i,j),("a",i,j),(i+1,j)])
        check_crossings(g,s,t,rails,(10,28),3)

# Exhaustion of pairs of simple colored graphs on five names.
pairs = list(combinations(range(5),2))
adj=[]
for bits in range(1<<len(pairs)):
    nb = [0]*5
    for i,(x,y) in enumerate(pairs):
        if bits>>i & 1:
            nb[x] |= 1<<y
            nb[y] |= 1<<x
    adj.append(nb)
for a in adj:
    for b in adj:
        if any(x and y and (x|y).bit_count()>1 for x,y in zip(a,b)):
            continue
        both = [i for i in range(5) if a[i] and b[i]]
        for i in both:
            j = a[i].bit_length()-1
            assert a[j]==b[j]==1<<i and j in both
        assert len(both)%2==0
        out["compatible_pairs_of_graphs"]+=1


def cover(g, s, t, S, step):
    h = nx.single_source_shortest_path_length(g,s)
    d = h[t]
    paths = list(nx.all_simple_paths(g,s,t))
    assert set().union(*map(set,paths)) == set(g)
    k = max(map(len,paths))-1-d
    bins={}
    for component in nx.connected_components(g.subgraph(set(g)-S)):
        i = min(h[v] for v in component)
        if max(h[v] for v in component)>i+step:
            return
        test=bins.setdefault(i//step,nx.Graph())
        for v in component:
            test.add_edges_from((v,u) for u in g[v])
    cuts=0
    for test in bins.values():
        for component in nx.connected_components(test):
            U = test.subgraph(component)
            boundary=S&component
            cuts+=len(boundary)
            assert boundary and all(g.degree(v)==U.degree(v) for v in component-S)
            art = set(nx.articulation_points(U))
            for block in nx.biconnected_components(U):
                if len(block&art)==1:
                    assert (block-art)&boundary
                    out["leaf_blocks"]+=1
            starts = set()
            for path in paths:
                if set(path)&(component-S):
                    i = next(j for j,v in enumerate(path) if v in component)
                    assert path[i]!=t
                    starts.add(path[i])
            for u in sorted(component-S):
                avoid = [q for q in nx.all_simple_paths(g,s,u) if t not in q]
                lo = min(map(len,avoid))-1
                assert lo<=h[u]+k
                spread = max(map(len,avoid))-1-lo
                out["marks"]+=1
                for r in sorted(starts-{u}):
                    for p in nx.all_simple_paths(U,r,u):
                        if t not in p:
                            assert len(p)-1<=h[u]+k+spread-h[r]
                            out["direct"]+=1
                            continue
                        pos = p.index(t)
                        assert pos<=d+k-h[r]
                        tail=p[pos:]
                        for q in avoid[:2]:
                            first=next(x for x in q if x in tail)
                            n=tail.index(first)
                            assert first!=t
                            assert n<=d+k-h[first]
                            assert len(tail)-1-n<=h[u]+k+spread-h[first]
                            out["first_hits"]+=1
                        out["opposite_pole"]+=1
                        if len(p)-1>h[u]+k+spread-h[r]:
                            out["false_direct_bound"]+=1
            out["pieces"]+=1
    assert cuts<=4*len(S)
    out["cut_tests"]+=1


# Square and power exclusions are not used in these topology checks.
for g in nx.graph_atlas_g():
    n=len(g)
    if not 3<=n<=6 or not nx.is_connected(g):
        continue
    for s,t in rng.sample(list(combinations(range(n),2)),2):
        if set().union(*(set(p) for p in nx.all_simple_paths(g,s,t)))!=set(g):
            continue
        for step in (1,3,6):
            S={s,t}|{v for v in g if rng.randrange(4)==0}
            cover(g,s,t,S,step)
cover(nx.cycle_graph(10),0,5,{0,5},6)
assert out["false_direct_bound"]>0 and out["paired"]>0
print(dict(sorted(out.items())))
