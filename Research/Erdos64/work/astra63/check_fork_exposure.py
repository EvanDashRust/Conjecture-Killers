"""Integer and graph controls for fork_exposure.md. Uses networkx."""
from itertools import combinations
from random import Random
import networkx as nx


def power_count(a, b, j):
    d = 4
    tests = set()
    while d <= 4*j+2*b:
        low = max(1, -((2*b-d)//4))
        high = min(j, (d-2*a)//4)
        if low <= high:
            tests.update(range(low, high+1))
        d *= 2
    return tests


def dyadic(n):
    return n >= 4 and not (n & (n-1))


def main():
    n = 0
    for j in range(1, 25):
        for a in range(1, 80):
            for b in range(a, a+10):
                brute = {r for r in range(1, j+1)
                         if any(dyadic(s+4*r) for s in range(2*a, 2*b+1))}
                assert power_count(a, b, j) == brute
                n += 1
    print("exact tests", n)
    rng = Random(915726)
    rich = low = 0
    for _ in range(30000):
        s = rng.randint(1, 80)
        j = rng.randint(16*s, 200*s)
        a = rng.randint(1, 8*j)
        if rng.randrange(2):
            b = max(2*a-j, a+4*s)+rng.randint(0, s)
            assert len(power_count(a, b, j)) >= s
            rich += 1
        else:
            b = a+rng.randint(1, 23)
            V = max(b, 4)
            num = sum(V <= (1 << k) <= j for k in range(j.bit_length()))
            assert len(power_count(a, b, j)) >= ((b-a)//2)*num
            low += 1
    print("large interval", rich, "low run", low)
    tried = accepted = 0
    for G in nx.graph_atlas_g():
        if len(G) < 4 or min(dict(G.degree()).values()) < 3:
            continue
        if nx.node_connectivity(G) < 3:
            continue
        for e in G.edges():
            if max(G.degree(v) for v in e) > 3:
                continue
            for g in list(G.edges()):
                if g == e:
                    continue
                tried += 1
                H = G.copy()
                H.remove_edges_from([e, g])
                if any(len(list(nx.common_neighbors(H, x, y))) >= 2
                       for x, y in combinations(H, 2)):
                    continue
                accepted += 1
                paths = list(nx.all_simple_paths(H, *e))
                assert {frozenset(pair) for p in paths for pair in zip(p, p[1:])} == {
                    frozenset(edge) for edge in H.edges()}
                lengths = {len(p)-1 for p in paths}
                assert any(a+1 in lengths or a+2 in lengths for a in lengths)
    assert accepted
    print("ordered edge deletions", tried, "square-free", accepted)


if __name__ == "__main__":
    main()
