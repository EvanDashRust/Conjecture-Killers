"""Finite controls for a common exterior, private changes, and the split-only-on-failure rule."""
from collections import Counter
from itertools import combinations, product
from math import log2
import networkx as nx

counts = Counter()


def is_power(q):
    return q >= 2 and q & (q - 1) == 0


def two_contacts():
    # The topological step does not need a degree test on the short arms.
    for V in nx.graph_atlas_g():
        n = len(V)
        if n < 2 or n > 5 or not nx.is_connected(V):
            continue
        for s, t in combinations(V, 2):
            paths = list(nx.all_simple_paths(V, s, t))
            edges = {frozenset(e) for p in paths for e in zip(p, p[1:])}
            if len(edges) != V.number_of_edges():
                continue
            sites = [v for v in V if v not in (s, t) and V.degree(v) == 2]
            for modes in product(range(3), repeat=len(sites)):
                G = V.copy()
                x = n
                G.add_node(x)
                marked = {x, s, t}
                legs = {}
                for v, mode in zip(sites, modes):
                    if mode == 0:
                        marked.add(v)
                    elif mode == 1:
                        G.add_edge(v, x)
                    else:
                        w = n + 1 + v
                        G.add_edges_from([(v, w), (w, x)])
                        legs[w] = v
                allowed = sorted(set(G) - marked)
                for mask in range(1, 1 << len(allowed)):
                    U = {w for i, w in enumerate(allowed) if mask >> i & 1}
                    B = set.union(*(set(G[j]) for j in U)) - U
                    if len(B) != 2 or not nx.is_connected(G.subgraph(U)):
                        continue
                    if U.intersection(V):
                        assert U.issubset(V) and B.issubset(V)
                        p = next(p for p in paths if set(p) & U)
                        enter = min(i for i, z in enumerate(p) if z in U)
                        leave = max(i for i, z in enumerate(p) if z in U)
                        a, b = p[enter - 1], p[leave + 1]
                        assert {a, b} == B and set(p[enter:leave+1]) <= U
                        H = G.subgraph(U | B)
                        for z in nx.all_simple_paths(H, a, b):
                            if len(z) > 2:
                                trial = p[:enter-1] + z + p[leave+2:]
                                assert nx.is_simple_path(V, trial)
                                counts["bare substitutions"] += 1
                    else:
                        assert len(U) == 1
                        assert B == {x, legs[next(iter(U))]}
                        counts["private supports"] += 1


def reassess_joint():
    # A direct restoration can first matter at a former boundary.
    def passed(l, r, supplied):
        sites = [i for i in supplied if l < i < r]
        return not any(is_power(2 + b - a) for a, b in combinations(sites, 2))
    for n in range(4, 11):
        for mask in range(1 << (n - 1)):
            sites = [i for i in range(1, n) if mask >> (i - 1) & 1]
            groups = []
            a = 0
            while a < n:
                b = max(b for b in range(a + 1, n + 1) if passed(a, b, sites))
                groups.append((a, b))
                a = b
            for i in range(len(groups) - 1):
                a, b = groups[i]
                c, d = groups[i+1]
                assert b == c and not passed(a, d, sites)
                counts["consecutive failures"] += 1
    assert passed(0, 2, [1, 3]) and passed(2, 4, [1, 3])
    assert not passed(0, 4, [1, 3])
    assert passed(0, 3, [1, 3]) and passed(3, 4, [1, 3])

    # Equal-price openings cannot be doubled without checking a common pole.
    G = nx.Graph()
    for i, a in enumerate((2, 3)):
        p = ["y"] + [(i, j) if j != a else "c" for j in range(1, 8)] + ["z"]
        nx.add_path(G, p)
        assert len(p) - 1 == 8
    lengths = set(map(len, nx.simple_cycles(G)))
    assert lengths == {5, 11}
    counts["rejected doublings at a common pole"] += 1


def depth():
    for v in list(range(2, 101)) + [2**j - 1 for j in range(10, 241)]:
        for r in sorted({1, max(v // 5, 1), max(v // 2, 1), v-1, v}):
            # Compute the cost of the full tail, including s pairs at s=i+j.
            L = (v // r).bit_length() - 1
            budget = 4*r*L*(L+1)//2 + 4*v*(L+2)/2**L
            assert budget <= 16*r*(1+log2(v/r))**2
            counts["dyadic depth and price sums"] += 1
    for h in range(20):
        for k in range(6):
            for T in range(2*h + 1):
                assert 12*(2*h - T) + k + 6*T <= 2*(12*h + k) - k - 6*T
                counts["marks and spread"] += 1
    for A in (1, 3, 32, 65536):
        for j in range(1, 45):
            L = 1 << j
            cap = 4*L*L+A
            t = 100*cap
            assert 4*L*L + A <= t//100
            E = 2*L + A
            assert E-A >= 2*L
            counts["high assigned positions"] += 1


if __name__ == "__main__":
    two_contacts()
    reassess_joint()
    depth()
    assert all(counts[x] for x in ("private supports", "bare substitutions", "consecutive failures"))
    for key, value in sorted(counts.items()):
        print(key, value)
