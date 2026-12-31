"""Physical cutoff proof, geometry only. Python 3 + networkx."""
from collections import Counter
from random import Random
from math import isqrt
import networkx as nx

counts = Counter()
rng = Random(884201)


def verify(G, P, k, R, all_prices=None):
    m = len(P)-1
    assert m >= 2*(k+2*R)+1
    inner = P[k+2*R:m-k-2*R+1]
    d = nx.multi_source_dijkstra_path_length(G, inner, weight=None)
    hist = Counter(d.values())
    r = min(range(1, R+1), key=hist.get)
    B = G.subgraph([u for u in d if d[u] <= r])
    a = k+2*R-r
    b = m-a
    assert [i for i,v in enumerate(P) if v in B] == list(range(a, b+1))
    assert nx.shortest_path_length(B, P[a], P[b]) == b-a
    assert R*sum(B.degree(i) < G.degree(i) for i in B) <= len(G)
    if all_prices is not None:
        assert all(len(p)-1+2*a in all_prices for p in nx.all_simple_paths(B, P[a], P[b]))
    counts['geometry'] += 1
    if all_prices is not None:
        counts['full-menu'] += 1
    if m > k:
        counts['strictly-above'] += 1


for m in range(8, 33):
    for i in range(5):
        G = nx.cycle_graph(m+1)
        G.add_edges_from((j, m+j+1) for j in range(1, m))
        if i:
            x = rng.randint(1, m-2)
            G.add_edges_from([(x, 2*m+1), (2*m+1, x+1)])
        paths = list(nx.all_simple_paths(G, 0, m))
        A = {len(p)-1 for p in paths}
        for k in range(1, 5):
            first = min(a for a in A if a >= k)
            if first >= 2*(k+2)+1:
                P = next(p for p in paths if len(p)-1 == first)
                verify(G, P, k, 1, A)

# The endpoint shortcut may take only a direct edge. Every other path
# must follow the backbone with its optional longer replacements.
for _ in range(380):
    m = rng.randint(300, 1700)
    P = list(range(m+1))
    G = nx.path_graph(P)
    G.add_edge(0, m)
    for i in range(18):
        x = rng.randrange(m)
        nx.add_path(G, [x, len(G), len(G)+1, x+1])
    for i in range(m//2):
        G.add_edge(rng.choice([0, m, rng.randrange(m)]), len(G))
    k = rng.randint(2, m//18)
    R = isqrt(len(G)-1)+1
    if 8*(k+R) <= m:
        counts['full-radius'] += 1
        verify(G, P, k, R)
for key in sorted(counts):
    print(key, counts[key])
assert counts['full-menu'] and counts['full-radius']
