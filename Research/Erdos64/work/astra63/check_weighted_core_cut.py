"""Small tests of the topology and nested pruning in weighted_core_cut.md."""
from itertools import combinations
from random import Random
from fractions import Fraction
import networkx as nx

rng = Random(645967)


def robust(g, k):
    keep = set(g)
    n = len(g)
    sides = set()
    for j in range(1, k+1):
        for cut in combinations(g, j):
            for comp in nx.connected_components(g.subgraph(set(g)-set(cut))):
                if 2*len(comp) <= n:
                    if 4*len(comp) >= n:
                        return None
                    sides.add(frozenset(comp))
                    keep -= comp
    return keep, [s for s in sides if not any(s < other for other in sides)]


def test_block(g):
    q1, q2 = robust(g, 1), robust(g, 2)
    if q1 is None or q2 is None:
        return None
    large = q1[0]
    anchors, pieces = q2
    b = g.subgraph(large)
    if len(large) < 3 or not nx.is_connected(g):
        return None
    assert nx.is_biconnected(b)
    a = d = 0
    for s, t in b.edges:
        if s in anchors and t in anchors:
            a += 1
        else:
            u, = [w for w in pieces if s in w or t in w]
            pole = set().union(*(g[v] for v in u))-u
            assert len(pole) == 2 and pole <= anchors
            x, y = sorted(pole)
            paths = nx.all_simple_paths(g.subgraph(pole | u), x, y)
            assert any(any({s, t} == {i, j} for i, j in zip(p, p[1:])) for p in paths)
            d += 1
    return large, a, d


def block_tests():
    ntested = a = d = sub = 0
    for _ in range(400):
        graph = nx.gnp_random_graph(13, rng.uniform(.18, .58), seed=rng)
        before = test_block(graph)
        if not before:
            continue
        ntested += 1
        large, x, y = before
        a += x
        d += y
        remaining = graph.copy()
        remaining.remove_node(rng.choice(list(graph)))
        after = test_block(remaining)
        if after and len(after[0]) >= 5:
            assert after[0] <= large
            sub += 1
    print("block, bare, supported, nested", ntested, a, d, sub)


def boundary(g, s):
    return set().union(*(g[x] for x in s))-set(s)


def minimize(g, remaining):
    score, best = Fraction(1), set()
    for d in range(1, len(remaining)//2+1):
        for group in combinations(sorted(remaining), d):
            ratio = Fraction(len(boundary(g, group) & remaining), d)
            if ratio < score:
                score, best = ratio, set(group)
    return score, best


def prunings():
    steps = losses = 0
    for _ in range(140):
        g = nx.gnp_random_graph(11, rng.uniform(.22, .7), seed=rng)
        if not nx.is_connected(g):
            continue
        v = set(g)
        start = len(g)
        alpha, _ = minimize(g, v)
        forced, removed = set(), set()
        for k in range(4):
            if not v:
                break
            x = rng.choice(sorted(v))
            v.remove(x)
            forced.add(x)
            steps += 1
            while v:
                score, s = minimize(g, v)
                if score >= alpha/2:
                    break
                removed |= s
                v -= s
                assert len(boundary(g, removed)) <= len(forced)+alpha*len(removed)/2
                if len(removed) <= start/2:
                    assert alpha*len(removed) <= 2*len(forced)
                losses += len(s)
    print("forced and pruned sites", steps, losses)


if __name__ == "__main__":
    block_tests()
    prunings()
