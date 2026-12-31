"""Cutoff geodesicity checks. Uses networkx, tests actual paths, no lifts."""
from random import Random
import networkx as nx

rng = Random(972554)
counts = dict(paths=0, ears=0, short_entire=0, extension=0, cuts=0, arms=0)


def check(G, P, k):
    m = len(P)-1
    pos = {v:i for i, v in enumerate(P)}
    idx = list(range(k, m-k+1))
    cold = P[:k]+P[m-k+1:]
    core = G.subgraph(set(G)-set(cold))
    off = set(G)-set(P)
    counts["paths"] += 1
    f = dict(pos)
    if idx:
        u = P[k]
        f.update({a:k+b for a, b in nx.single_source_shortest_path_length(core, u).items()})
        assert all(f[i] == pos[i] for i in P)
        counts["extension"] += 1
    for i in range(m+1):
        H = G.subgraph(off | {P[i]})
        d = nx.single_source_shortest_path_length(H, P[i])
        for y, t in d.items():
            if i in idx:
                assert abs(f[y]-i) <= t
                counts["arms"] += 1
            for w in G[y]:
                if w in pos and pos[w] > i:
                    j = pos[w]
                    counts["ears"] += 1
                    if t+1 < j-i:
                        assert m-(j-i)+t+1 < k
                        assert i not in idx and j not in idx
                        counts["short_entire"] += 1
    B = max(1, m//16)
    M = P[k+2*B:m-k-2*B+1]
    if not M or not cold:
        return
    # Cut cost need not be minimal for this implication.
    X = set()
    for L in (P[:k], P[m-k+1:]):
        Z = G.subgraph(off | set(L) | set(M)).copy()
        Z.add_edges_from([(-1, v) for v in L]+[(-2, v) for v in M])
        X.update(nx.minimum_node_cut(Z, -1, -2))
    for part in nx.connected_components(G.subgraph(off-X)):
        contacts = {v for u in part for v in G[u] if v in pos and v not in X}
        if contacts.intersection(cold):
            assert contacts.isdisjoint(M)
    counts["cuts"] += 1


for G in nx.graph_atlas_g():
    if len(G) < 3 or not nx.is_connected(G):
        continue
    s, t = rng.sample(list(G), 2)
    options = list(nx.all_simple_paths(G, s, t))
    for k in range(1, len(G)):
        route = min((p for p in options if len(p) > k), key=len, default=None)
        if route is not None:
            check(G, route, k)

for _ in range(450):
    m = rng.randint(10, 54)
    k = rng.randint(2, m//4)
    P = list(range(m+1))
    G = nx.path_graph(P)
    G.add_edge(0, m)
    # Pendant edges and detours cannot make a shorter qualifying route.
    for j in range(8):
        v = len(G)
        x, y = sorted(rng.sample(P[1:-1], 2))
        if y-x <= 6:
            nx.add_path(G, [x]+list(range(v, v+y-x+1))+[y])
        else:
            G.add_edge(x, v)
    check(G, P, k)
print(counts)
assert all(counts.values())
