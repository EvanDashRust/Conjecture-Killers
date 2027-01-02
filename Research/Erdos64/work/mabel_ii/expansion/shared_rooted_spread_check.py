"""Physical checks of shared_rooted_spread.md. No signed price assumptions."""
from collections import Counter
from random import Random
from itertools import combinations
import networkx as nx

rng = Random(10617)
counts = Counter()


def prices(graph, inside, a, b):
    return {len(path)-1 for path in nx.all_simple_paths(graph.subgraph(inside | {a,b}), a, b)}


def verify(graph, U, v, Y):
    G = graph.subgraph(U | {v})
    tree = nx.Graph()
    blocks = {}
    for i, B in enumerate(nx.biconnected_components(G), 1):
        blocks[-i] = B
        tree.add_edges_from((-i, x) for x in B)
    rooted = nx.bfs_tree(tree, v)
    depth = nx.single_source_shortest_path_length(tree, v)
    descendants = {x: ({x} | set(nx.descendants(rooted, x))) & set(G) for x in G}
    menus = {}
    maximum = {}
    for x in sorted(G, key=depth.get):
        sub = descendants[x]
        marks = set(nx.node_boundary(graph, sub)) & Y
        assert all(set(graph[t]) <= sub | marks for t in sub - {x})
        menus[x] = {a: prices(graph, sub, x, a) for a in marks}
        maximum[x] = max((max(p) for p in menus[x].values()), default=0)
        prefix = nx.shortest_path(G, v, x)
        assert set(prefix) & sub == {x}
        for a in marks:
            assert {p+len(prefix)-1 for p in menus[x][a]} <= menus[v][a]
            counts["subtree price lifts"] += 1
        for a, b in combinations(marks, 2):
            p = prices(graph, sub, a, b)
            assert max(p) <= 2*maximum[x]
            if x != v:
                assert p <= prices(graph, U, a, b)
                counts["proper off-root triangles"] += 1
    h = max(max(p)-min(p) for p in menus[v].values())
    for T in range(2, maximum[v]+1):
        w = max((x for x in G if maximum[x] >= T), key=depth.get)
        if maximum[w] <= 2*T:
            counts["bounded first crossings"] += 1
            continue
        for b in rooted.successors(w):
            B = blocks[b]
            sources = {t: maximum[t] for t in B-{w} if maximum[t]}
            if not sources:
                continue
            local = {t: prices(G, B, w, t) for t in sources}
            if max(max(local[t])+sources[t] for t in sources) <= 2*T:
                continue
            assert all(sources[t] < T for t in sources)
            assert len(B) >= 3
            c = max(len(cyc) for cyc in nx.simple_cycles(G.subgraph(B)))
            assert c >= 2*(T-h)
            open_set = set().union(*(descendants[t] for t in B - {w}))
            assert nx.is_connected(G.subgraph(open_set))
            assert set(nx.node_boundary(graph, open_set)) <= {w} | Y
            for t in sources:
                assert max(local[t])-min(local[t]) <= h
                assert max(local[t]) >= c/2 >= min(local[t])
            for y in Y & set(nx.node_boundary(graph, open_set)):
                p = prices(graph, open_set, w, y)
                expected = {f+g for t in sources for f in local[t] for g in menus[t].get(y, set())}
                assert p == expected
                assert c/2-h <= min(p) and max(p) <= c/2+h+T
                counts["transverse block menus"] += 1
                if T > 6*h:
                    assert min(p) >= c/3 and max(p) <= 2*c
                    counts["separated large jumps"] += 1
    for a in Y:
        # Return core with exactly one near target, v. All fixed prefix
        # concatenations to real far contacts must lift.
        near = {a}
        C = set()
        for p in nx.all_simple_paths(graph.subgraph(set(G) | near), v, a):
            C.update(p)
        for W in nx.connected_components(graph.subgraph(U-C)):
            w, = set(nx.node_boundary(graph, W)) & C
            assert w in U
            prefix = nx.shortest_path(G.subgraph(C & set(G)), v, w)
            for y in (Y-near) & set(nx.node_boundary(graph, W)):
                assert {len(prefix)-1+j for j in prices(graph, W, w, y)} <= menus[v][y]
                counts["separated price lifts"] += 1
    counts["rooted networks"] += 1


for i in range(96):
    n = rng.randrange(4, 9)
    graph = nx.relabel_nodes(nx.random_labeled_tree(n-1, seed=rng), lambda x: x+1)
    graph.add_edge(0, rng.randrange(1, n))
    if i % 2:
        graph.add_edge(*rng.sample(range(n), 2))
    Y = set(range(n, n+3))
    for a in Y:
        for b in rng.sample(range(1, n), rng.randint(1, 2)):
            graph.add_edge(a, b)
    verify(graph, set(range(1, n)), 0, Y)
for d in range(6, 17):
    graph = nx.cycle_graph(2*d)
    graph.add_edge(d, 2*d)
    graph.add_edge(d, 2*d+1)
    verify(graph, set(range(1, 2*d)), 0, {2*d, 2*d+1})
assert counts["separated large jumps"]
for name, value in sorted(counts.items()):
    print(name, value)
print("OK")
