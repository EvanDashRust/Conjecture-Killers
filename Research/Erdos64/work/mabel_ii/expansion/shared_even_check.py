"""Run python -B shared_even_check.py with NetworkX 3."""
from itertools import combinations
import networkx as nx


def ladder(t):
    G = nx.Graph()
    Q = [("q", i) for i in range(-1, 2*t+1)]
    X = [("x", i) for i in range(2*t+1)]
    nx.add_path(G, Q)
    nx.add_path(G, X)
    G.add_edge(X[0], Q[0])
    G.add_edge(X[0], Q[1])
    L = Q[:2]
    for j in range(1, t+1):
        L.append(("q", 2*j))
        G.add_edge(X[2*j-1], L[-1])
        G.add_edge(X[2*j], L[-1])
    return G, Q, X, L


def verify(t):
    G, Q, X, L = ladder(t)
    assert len(G) == 4*t+3 and len(X) + len(L) == 3*t+3
    assert nx.shortest_path_length(G, Q[0], Q[-1]) == 2*t+1
    assert [x for x in X if G.degree(x) != 3] == X[-1:] and G.degree(X[-1]) == 2
    p = {}
    count = 0
    for i, j in combinations(range(len(L)), 2):
        a, b = L[i], L[j]
        H = nx.Graph(G.subgraph(X + [a,b]))
        if H.has_edge(a,b):
            H.remove_edge(a,b)
        prices = [len(path)-1 for path in nx.all_simple_paths(H, a, b)]
        assert min(prices) >= b[1] - a[1]
        assert 3*max(prices) <= 5*min(prices)
        if j == 1:
            assert prices == [2]
        elif i <= 1:
            assert sorted(prices) == [b[1]+1, b[1]+2]
        else:
            span = b[1] - a[1]
            assert sorted(prices) == [span+1, span+2, span+2, span+3]
        p[i,j] = max(prices)
        count += len(prices)
    assert max(p.values()) == 2*t+2
    splits = 0
    for mask in range(1, 1 << (len(L)-1)):
        assert max(p[i,j] for i,j in p if (mask >> i ^ mask >> j) & 1) >= t
        splits += 1
    cycles = 0
    for c in nx.simple_cycles(G):
        assert len(c) % 4
        assert sum(a[0] != b[0] for a,b in zip(c, c[1:]+c[:1])) == 2
        cycles += 1
    assert cycles == count + t
    return count, cycles, splits


if __name__ == "__main__":
    tests = [verify(t) for t in range(2, 13)]
    print("One-loss ladders", len(tests), "paired proper paths and all cycles",
          sum(n for n,c,k in tests), sum(c for n,c,k in tests), "splits", sum(k for n,c,k in tests))
