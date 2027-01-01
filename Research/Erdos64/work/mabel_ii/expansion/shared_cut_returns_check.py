"""Check whole-cut quotient ranks, physical lifted paths and congestion."""
from collections import Counter
from itertools import combinations
from random import Random

import networkx as nx

from shared_turns_check import bits_rank


def edge(a,b):
    return tuple(sorted((a,b)))


STAT = Counter()
RNG = Random(459)


def tests(g):
    e = {edge(x,y):i for i,(x,y) in enumerate(g.edges)}
    rows = []
    for c in nx.simple_cycles(g):
        rows.append((len(c),sum(1 << e[edge(x,y)] for x,y in zip(c,c[1:]+c[:1]))))
    tau = {L:len(e)-len(g)+1-bits_rank(r for cost,r in rows if cost <= L)
           for L in range(1,len(g)+3)}
    basis = [L for L in range(2,len(g)+1) for _ in range(tau[L-1]-tau[L])]
    n = len(g)
    cuts = [{0}, {x for x in g if x%2 == 1}, {x for x in g if x%3 == 1}]
    for _ in range(3):
        cuts.append(set(RNG.sample(list(g), RNG.randrange(1,n))))
    for H in cuts:
        A = set(g)-H
        F = g.subgraph(A).copy()
        a = nx.number_connected_components(F)
        b = nx.number_connected_components(g.subgraph(H))
        tok = {}
        for x in sorted(A):
            for y in sorted(H & set(g[x])):
                t = n+len(tok)
                tok[t] = y
                F.add_edge(t,x)
        roots = sorted(tok)
        if any(len(H & set(g[x])) > 1 for x in A):
            STAT["shared foot"] += 1
        d = {x:nx.single_source_shortest_path_length(F,x) for x in roots}
        owner = {i:min(roots, key=lambda x:(d[x].get(i, 10*n),x)) for i in F}
        tree = nx.Graph()
        tree.add_nodes_from(F)
        for x in F:
            y = owner[x]
            if x != y:
                t = min(v for v in F[x] if d[y][v]+1 == d[y][x])
                assert owner[t] == y
                tree.add_edge(x,t)
        cells = nx.Graph()
        cells.add_nodes_from(roots)
        for x,y in F.edges:
            p,q = owner[x],owner[y]
            if p == q:
                continue
            cost = d[p][x]+1+d[q][y]
            if not cells.has_edge(p,q) or cells[p][q]["weight"] > cost:
                cells.add_edge(p,q,weight=cost,pair=(x,y))
        ct = nx.minimum_spanning_tree(cells)
        costs = sorted(ct.edges(data=True), key=lambda e:-e[2]["weight"])
        assert len(costs) == len(tok)-a
        for L,limit in tau.items():
            m = nx.Graph()
            m.add_nodes_from(roots)
            m.add_edges_from((x,y) for x,y in combinations(roots,2) if d[x].get(y, 10*n) <= L)
            k = nx.number_connected_components(m)
            assert k-a == sum(z["weight"]>L for x,y,z in costs)
            assert k-a <= limit+b-1
        for x,y,z in costs[:b-1]:
            ct.remove_edge(x,y)
        for x,y,z in ct.edges(data=True):
            tree.add_edge(*z["pair"])
        assert nx.number_connected_components(tree) <= a+b-1
        use, lengths = Counter(), []
        for T in nx.connected_components(tree):
            starts = sorted(T & set(roots))
            assert starts
            start = starts[0]
            depth = nx.single_source_shortest_path_length(ct,start)
            path, chosen = [], {}
            def visit(x,parent):
                path.append(x)
                r = owner[x]
                if x in tok and not depth[x]%2:
                    chosen[x] = len(path)-1
                others = set(tree[x]) - {parent}
                def toward(y):
                    return owner[y] == r and d[r][y] < d[r][x]
                for z in sorted(others,key=toward,reverse=(depth[r]%2==0)):
                    visit(z,x)
                    path.append(x)
                if x in tok and depth[x]%2:
                    chosen[x] = len(path)-1
            visit(start,None)
            order = sorted(starts,key=chosen.get)
            for x,y in zip(order,order[1:]):
                p = nx.shortest_path(tree,x,y)
                p[0],p[-1] = tok[x],tok[y]
                assert set(p[1:-1]) <= A
                assert len(p) - len(set(p)) == (p[0] == p[-1])
                assert len(p) >= (4 if p[0]==p[-1] else 3)
                assert all(g.has_edge(u,v) for u,v in zip(p,p[1:]))
                use.update(edge(u,v) for u,v in zip(p,p[1:]))
                lengths.append(len(p)-1)
                STAT["cycles" if p[0]==p[-1] else "paths"] += 1
        assert max(use.values(),default=0) <= 2
        assert len(lengths) >= len(tok)-a-b+1
        for s in (1,2,3):
            assert sum(x**s for x in lengths) <= 2*(3**(s-1))*sum(x**s for x in basis)
        STAT["cuts"] += 1
        STAT["nonzero forest discard"] += (b>1 and len(costs)>0)
        STAT["rank comparisons"] += len(tau)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    for graph in nx.graph_atlas_g():
        if 2 <= len(graph) <= 6 and nx.is_connected(graph):
            tests(graph)
    for i in range(80):
        graph = nx.cycle_graph(8)
        graph.add_edges_from((x,y) for x,y in combinations(range(8),2) if RNG.random() < .16)
        tests(graph)
    for k,v in sorted(STAT.items()):
        print(k,v)
    print("Cut ranks, threshold discards and contour paths passed")
