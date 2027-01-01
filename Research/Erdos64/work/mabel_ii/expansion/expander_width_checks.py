"""Finite subgraph and disjoint-branch controls. NetworkX required."""

from collections import Counter
from fractions import Fraction as F
from functools import lru_cache
from itertools import combinations
from random import Random

import networkx as nx


@lru_cache(None)
def bags(vertices, edges):
    if not vertices:
        return 0
    best = len(vertices)
    for x in vertices:
        neighbors = sorted({min(a,b) if b == x else b
                            for a,b in edges if x in (a,b)})
        remaining = tuple(v for v in vertices if v != x)
        moved = {(a,b) for a,b in edges if x not in (a,b)}
        moved.update(combinations(neighbors,2))
        best = min(best,max(1+len(neighbors),bags(remaining,tuple(sorted(moved)))))
    return best


def width(graph):
    return bags(tuple(sorted(graph)),tuple(sorted(tuple(sorted(e)) for e in graph.edges)))


def low(g):
    return sum(d<3 for _,d in g.degree)


def splits():
    results = Counter()
    for G in nx.graph_atlas_g():
        if not (2 <= len(G) <= 6 and nx.is_connected(G)):
            continue
        b = width(G)
        blocks = list(nx.biconnected_components(G))
        assert b == max(width(G.subgraph(C)) for C in blocks)
        results["blocks"] += len(blocks)
        for size in range(1,len(G)//2+1):
            for subset in combinations(G,size):
                A = set(subset)
                Y = set(nx.node_boundary(G,A))
                L,R = G.subgraph(A|Y), G.subgraph(set(G)-A)
                assert max(width(L),width(R)) >= b-len(Y)
                assert max(low(L),low(R)) <= low(G)+len(Y)
                assert set(L)&set(R)==Y
                results["ordered sides"] += 1
    print("Exact bag and mark tests",dict(results))


def branches():
    rng = Random(12930061)
    out = Counter()
    for h in (4,7,9,16,20):
        for r in (3,7,12,20):
            # Core and outside are genuinely connected. Paths between
            # them may have extra cross edges in the first r levels.
            Y = list(range(h))
            graph = nx.cycle_graph(h)
            row = [[j*h+i for j in range(6*r+1)] for i in range(h)]
            for path in row:
                nx.add_path(graph,path)
            nx.add_cycle(graph,[path[-1] for path in row])
            for j in range(1,r):
                for i in range(h):
                    if rng.random() < .4:
                        graph.add_edge(row[i][j],row[(i+1)%h][j])
            assert nx.is_biconnected(graph)
            d = nx.multi_source_dijkstra_path_length(graph,Y,weight=None)
            R = rng.randint(4*r,5*r)
            W = graph.subgraph([v for v in graph if d[v]<=R])
            all_used = set()
            for i,path in enumerate(row):
                ix = rng.randint(r+1,3*r-1)
                x = path[ix]
                component = nx.node_connected_component(
                    nx.restricted_view(W,[x],[]),path[ix+1])
                assert not component.intersection(Y)
                part = set(component)|{x}
                assert not part.intersection(all_used)
                all_used.update(part)
                # One common cycle can pay for two transitions, but it
                # spends independent edges in the two branch parts.
                circle = path + row[(i+1)%h][::-1]
                assert len(set(circle)) == len(circle)
                pairs = list(zip(circle,circle[1:]+circle[:1]))
                assert all(graph.has_edge(a,b) for a,b in pairs)
                assert sum((a==x and b in component) or (b==x and a in component)
                           for a,b in pairs)==1
                assert sum(a in part and b in part for a,b in pairs)>=r
                out["private charges"] += 1
            out["connected roots"] += 1
    print("Simultaneous outward tests",dict(out))


def disconnected_roots():
    count = Counter()
    for n in range(5,9):
        for T in nx.nonisomorphic_trees(n):
            branches = {x:list(nx.connected_components(nx.restricted_view(T,[x],[])))
                        for x in T}
            allpaths = dict(nx.all_pairs_shortest_path(T))
            for total in (2,3):
                for roots in combinations(T,total):
                    candidates = [x for x in T if x not in roots and
                                  sum(not set(roots).isdisjoint(P) for P in branches[x])>=2]
                    for j in range(1,len(candidates)+1):
                        for chosen in combinations(candidates,j):
                            blocked = any(all(not set(chosen).isdisjoint(allpaths[x][y][1:])
                                              for y in roots) for x in chosen)
                            if blocked:
                                count["blocked"] += 1
                                continue
                            assert len(chosen) <= 6*total
                            if total==2:
                                assert len(chosen)<=2
                            count["admissible"] += 1
    print("Disconnected root trees",dict(count))


def margins():
    total = 0
    for j in range(1,501):
        delta = F(j,2000)
        zeta = (delta/4)**2/(32*10**5)
        a = 1/(2-zeta)
        s = (2*a-1)/8
        eps = s/4
        assert 0 < s < delta/100
        assert (2+s)*(1-a)+(1+s)*s < 1
        assert 1-2*s+(1+s)*s < 1
        assert (2+s)*(1-a+eps) < 1
        assert 1-2*s+(2+s)*eps < 1
        assert 2+s-(1+delta)*(1-delta/16) < 1-2*s
        assert 1-2*s+(1-delta/16)*(2+delta) > 3+delta/2
        total += 1
    print("Strict scale margins",total)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    splits()
    branches()
    disconnected_roots()
    margins()
