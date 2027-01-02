"""Projection, radial clearance and disjoint access in explicit finite domains."""
from itertools import combinations
from collections import Counter
import networkx as nx


def powers(g):
    for c in nx.simple_cycles(g):
        d = len(c)
        if d >= 4 and d & (d-1) == 0:
            yield c


def tests(g, cnt):
    """Use each connected component of every puncture as a possible whole ball."""
    for h in range(1, len(g)):
        for tup in combinations(g, h):
            S = set(tup)
            f = g.subgraph(set(g)-S)
            projected = {}
            cnt['deletions'] += 1
            for U in nx.connected_components(f):
                name = {}
                path = None
                aug = g.subgraph(U).copy()
                for x in U:
                    neigh = sorted(set(g[x]) & S)
                    if len(neigh)>1:
                        path = [neigh[0],x,neigh[1]]
                        break
                    if neigh:
                        name[x] = neigh[0]
                        aug.add_edge(x,-1)
                if path is None:
                    c = next(powers(aug),None)
                    if c:
                        i = c.index(-1)
                        sub = c[i+1:]+c[:i]
                        path = [name[sub[0]],*sub,name[sub[-1]]]
                if path:
                    d = len(path)-1
                    assert d & (d-1) == 0 and nx.is_simple_path(g,path)
                    assert not S.intersection(path[1:-1])
                    a,b = path[0],path[-1]
                    m = projected.setdefault(d,nx.Graph())
                    assert a != b and not m.has_edge(a,b)
                    m.add_edge(a,b)
                    cnt['failure at '+str(d)] += 1
                else:
                    cnt['successful'] += 1
                    # Each inner edge admits the two-way access of AngularTransfer 3
                    # to a fixed ordinary root and the apex.
                    root = min(U)
                    for a,b in f.subgraph(U).edges():
                        # An edge incident with the target is allowed.
                        src = {a,b}
                        sinks = {root,-1}
                        assert nx.has_path(aug,root,-1)
                        for x in aug:
                            rem = aug.subgraph(set(aug)-{x})
                            assert any(nx.has_path(rem,i,j) for i in src-{x} for j in sinks-{x})
                        cnt['accesses'] += 1
            for m in projected.values():
                assert not any(powers(m))


def annuli(cnt):
    for L in range(1000,30000):
        R = L//1000
        radii = [j*L//30 for j in range(11,20)]
        assert 4*(radii[0]-R)>L and radii[-1]+R<L
        assert all(b-a>2*R for a,b in zip(radii,radii[1:]))
        cnt["annuli"] += 1


if __name__ == "__main__":
    cnt = Counter()
    for graph in nx.graph_atlas_g():
        if len(graph)<3 or not nx.is_biconnected(graph) or any(powers(graph)):
            continue
        cnt['atlas'] += 1
        tests(graph,cnt)
    annuli(cnt)
    print('Biconnected dyadic-free atlas graphs through order 7 and all proper nonempty deletions.')
    print(sorted(cnt.items()))
