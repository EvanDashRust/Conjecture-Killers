"""Finite checks for shared_pair_graph.md. No asymptotic signed oracles."""
from collections import Counter
from itertools import combinations, product
from random import Random
import networkx as nx

rng = Random(20138)
counts = Counter()

# Incidence loss and the single omitted component of a geodesic.
for _ in range(420):
    q = rng.randrange(3, 9)
    block = rng.randrange(4, 13)
    d = q * block
    Q = list(range(d+1))
    F = nx.path_graph(Q)
    levels = {x: [x] for x in Q}
    for _ in range(rng.randrange(d)):
        x = rng.choice(Q[1:-1])
        v = len(F)
        F.add_edge(v, rng.choice(levels[x]))
        levels[x].append(v)
        for near in (x-1, x+1):
            if rng.randrange(2):
                F.add_edge(v, rng.choice(levels[near]))
    assert nx.shortest_path_length(F, 0, d) == d
    S = {0, d}
    for i in range(1, q):
        S.update(levels[i*block])
    pieces = [set(C) for C in nx.connected_components(F.subgraph(set(F)-S)) if C & set(Q)]
    assert len(pieces) <= len(S)+1
    for V in pieces:
        e = max(V & set(Q)) - min(V & set(Q))
        assert e <= 2*d/q
        H = V | set(nx.node_boundary(F, V))
        assert nx.is_connected(F.subgraph(H)) and len(H) < len(F)
        assert H-V <= S
    B = 2*len(S)+1
    J = set(rng.sample(sorted(F), min(len(F), B)))
    assert sum(len(V & J) > B-len(S) for V in pieces) <= 1
    for V in pieces:
        if len(V & J) <= B-len(S):
            assert len((V & J) | set(nx.node_boundary(F, V))) <= B
    for omitted in [None, *range(len(pieces))]:
        H = F.subgraph(S | set().union(*(V for j, V in enumerate(pieces) if j != omitted)))
        A = nx.node_connected_component(H, 0)
        T = nx.node_connected_component(H, d)
        if A == T:
            counts["intact"] += 1
            continue
        assert omitted is not None
        v = min(T & set(Q))
        u = max(x for x in A & set(Q) if x < v)
        assert v-u <= 2*d/q+2
        assert not (set(range(u+1, v)) & (A | T))
        left, right = nx.shortest_path(H, 0, u), nx.shortest_path(H, v, d)
        route = left + list(range(u+1, v)) + right
        assert nx.is_simple_path(F, route) and len(route)-1 >= d
        counts["charged gap"] += 1

# Extra paths between arbitrary internal rung sites or rail sites admit
# the alternating return on every sufficiently long displacement.
for n in range(4, 14):
    G = nx.Graph()
    rank, side = {}, {}
    for i in range(n):
        for j in range(4):
            rank[i, j] = i
            side[i, j] = j // 2
            if j:
                G.add_edge((i, j-1), (i, j))
            if i and j in (0, 3):
                G.add_edge((i-1, j), (i, j))
    for a, b in combinations(rank, 2):
        i, j = rank[a], rank[b]
        if j-i < 3:
            continue
        via = list(range(i+1, j))
        if len(via) % 2 != side[a] ^ side[b]:
            via.pop()
        e = 3*side[a]
        route = [(i, k) for k in range(a[1], e+(-1 if e == 0 else 1), -1 if e == 0 else 1)]
        for v in via:
            route += [(v, k) for k in (range(4) if e == 0 else range(3, -1, -1))]
            e = 3-e
        route += [(v, e) for v in range(via[-1]+1, j)]
        route += [(j, k) for k in range(e, b[1]+(1 if e == 0 else -1), 1 if e == 0 else -1)]
        assert route[0] == a and route[-1] == b
        assert nx.is_simple_path(G, route)
        assert len(via) >= j-i-2
        counts["alternating returns"] += 1

# Two genuine price intervals can close through coincident feet on one
# or both sides. A zero connector does not consume a new vertex.
for x, y, a, b, c, d in product(range(3), range(3), range(2, 6), range(2, 6), range(4), range(4)):
    low = a+b+x+y
    high = 2*a+c+2*b+d+x+y
    if high < 2*low:
        continue
    power = 1 << (low-1).bit_length()
    i = min(2*a+c, power-b-x-y)
    j = power-x-y-i
    assert a <= i <= 2*a+c and b <= j <= 2*b+d
    H = nx.cycle_graph(i+j+x+y)
    assert nx.is_connected(H) and set(dict(H.degree()).values()) == {2}
    counts["integer closings"] += 1

for label, count in sorted(counts.items()):
    print(label, count)
print("OK")
