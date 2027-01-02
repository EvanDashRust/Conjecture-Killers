"""Finite checks of the cyclic pair product and the inherited return cover."""

from collections import Counter
from fractions import Fraction as F
from itertools import combinations
from math import ceil, log
from random import Random

import networkx as nx


def pair(a, b):
    return min(a, b), max(a, b)


def edges(path):
    return set(pair(a, b) for a, b in zip(path, path[1:]))


def split(path, Y):
    start = None
    for j, v in enumerate(path):
        if v in Y:
            if start is not None:
                yield path[start:j+1]
            start = j


def balls(G, cycles, count):
    E = sorted(pair(a, b) for a, b in G.edges)
    dis = {e: {f: (0 if f == e else 100) for f in E} for e in E}
    routes = {}
    for circle in sorted(cycles, key=len, reverse=True):
        row = edges(circle + circle[:1])
        for e, f in combinations(sorted(row), 2):
            dis[e][f] = dis[f][e] = len(circle)
            routes[e, f] = routes[f, e] = row
    for r in range(1, len(G)+1):
        centers = []
        occupied = set()
        for e in E:
            if any(dis[e][f] <= 2*r for f in centers):
                continue
            bay = {g for g in E if dis[e][g] <= r}
            assert not bay & occupied
            occupied.update(bay)
            centers.append(e)
        Y = {x for e in centers for x in e}
        for f in set(E) - set(centers):
            e = min(centers, key=lambda x: dis[f][x])
            assert dis[e][f] <= 2*r
            loop = routes[e, f]
            V = nx.Graph()
            V.add_edges_from(loop - {e})
            path = nx.shortest_path(V, *e)
            assert f in edges(path)
            if not set(f) <= Y:
                assert any(f in edges(part) for part in split(path, Y))
                count["proper returns"] += 1
        for e, f in combinations(centers, 2):
            D = 4*r+dis[e][f]
            for x in E:
                if dis[e][x] > 2*r:
                    continue
                for y in E:
                    if dis[f][y] <= 2*r:
                        assert dis[x][y] <= D
                        count["product entries"] += 1
        count["ball covers"] += 1


def sparsify(weights, forest):
    J = nx.Graph()
    J.add_edges_from(sorted(weights))
    kept = nx.Graph()
    kept.add_nodes_from(J)
    if forest:
        while J.number_of_edges():
            degree = {x:sum(weights[pair(x,y)] for y in J[x]) for x in J}
            root = max(J, key=degree.get)
            level = nx.single_source_shortest_path_length(J, root)
            r = 0
            while True:
                U = {x for x in level if level[x] <= r}
                V = {x for x in level if level[x] == r+1}
                if 4*sum(degree[x] for x in V) <= sum(degree[x] for x in U):
                    break
                r += 1
            kept.add_edges_from(nx.bfs_tree(J.subgraph(U), root).edges)
            J.remove_nodes_from(U)
        assert 5*sum(w for e, w in weights.items() if nx.has_path(kept,*e)) >= 3*sum(weights.values())
        assert nx.is_forest(kept)
    else:
        t = 2*ceil(log(2*len(kept))) - 1
        for x, y in sorted(weights):
            if not nx.has_path(kept,x,y) or nx.shortest_path_length(kept,x,y)>t:
                kept.add_edge(x,y)
        assert all(nx.shortest_path_length(kept,*e) <= t for e in weights)
        assert nx.girth(kept)>t+1
        assert kept.number_of_edges() <= 4*len(kept)
    return kept


def verify_requests(G, Y, rng, stats):
    demands = {}
    reps = {}
    for x, y in combinations(sorted(Y), 2):
        for path in nx.all_simple_paths(G, x, y):
            if set(path[1:-1]) & Y:
                continue
            if len(path)>2:
                reps.setdefault((x,y), path)
            for e in edges(path):
                if not set(e) <= Y:
                    demands.setdefault(e, []).append(path)
    for u, v in G.edges:
        if not {u,v} <= Y:
            assert pair(u,v) in demands
    demands = {edge: rng.choice(rows) for edge, rows in sorted(demands.items())}
    weights = Counter(pair(p[0],p[-1]) for p in demands.values())
    if not weights:
        return
    for use_tree in (True, False):
        kept = sparsify(weights, use_tree)
        stats["forest tests" if use_tree else "spanner tests"] += 1
        for edge, row in demands.items():
            if not nx.has_path(kept, row[0], row[-1]):
                assert use_tree
                continue
            chain = nx.shortest_path(kept, row[0], row[-1])
            union = nx.Graph()
            nx.add_path(union,row)
            for a,b in zip(chain,chain[1:]):
                nx.add_path(union, reps[pair(a,b)])
            block = next(B for B in nx.biconnected_components(union) if set(edge)<=B)
            def port(x):
                if x in block:
                    return x
                root = nx.node_connected_component(removed(union,block),x)
                boundary = {v for y in root for v in union[y] if v in block}
                assert len(boundary) == 1
                return min(boundary)
            a,b = next((a,b) for a,b in zip(chain,chain[1:]) if port(a) != port(b))
            route = next(p for p in nx.all_simple_paths(union,a,b) if edge in edges(p))
            assert set(route) & Y <= set(chain)
            Q = reps[pair(a,b)]
            if not set(edge) <= set(Q):
                ear = next(part for part in split(route, set(Q)) if edge in edges(part))
                assert ear[0]!=ear[-1] and len(ear)>=3
                assert set(ear[1:-1]).isdisjoint(Q)
                stats["return ears"] += 1
            stats["assigned pairs"] += 1
            stats["changed pairs"] += len(chain)>2


def removed(G, B):
    return nx.restricted_view(G, list(B), [])


def sample():
    rng = Random(4545583)
    A, B = Counter(), Counter()
    for G in nx.graph_atlas_g():
        if not (3<=len(G)<=6 and nx.is_biconnected(G)):
            continue
        balls(G, list(nx.simple_cycles(G)), A)
        for s in range(2, min(5,len(G))):
            for labels in combinations(sorted(G), s):
                verify_requests(G, set(labels), rng, B)
    print("Actual edge balls",dict(A))
    print("Demands",dict(B))


def exponents():
    for i in range(1, 3001):
        d = F(i,12000)
        q = 1+1/(1-d)
        r = F(1,2)-d/16
        h = F(1,2)+d/40
        b = r-(h-r)*(1-d)/d
        t = (1-b)/q
        assert 1/q < r < F(1,2) < h
        assert b >= F(3,8)
        assert t+b>F(1,2)
        assert h-b+t <= F(2,5) < r
        assert 1/q+d/16<F(1,2)-d/8
        assert (1-h)+r<1
        rho = d*q/(q+1-d)
        assert r+rho*((1+1/q)*r-1/q)>1-r
    print("Inherited price exponents", 3000)


if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    sample()
    exponents()
