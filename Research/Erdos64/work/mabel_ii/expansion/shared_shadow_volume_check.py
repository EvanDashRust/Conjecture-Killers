"""Finite restoration and counting checks for shared_shadow_volume.md."""
from collections import Counter
from itertools import combinations
from math import ceil, log, sqrt
from random import Random
import networkx as nx

rng = Random(20270102)
counts = Counter()


def build():
    # Two rigid pieces sharing a marked pole pair and no other open site.
    # These are contact tests. No dyadic or order comparison is inferred.
    pieces = []
    g = nx.Graph()
    s = {-1, -2, -3}
    g.add_nodes_from(s)
    g.add_edge(0, 1)
    for j in range(2):
        cycle = list(range(2+j*10, 8+j*10))
        t = nx.wheel_graph(8)
        perm = dict(zip(t, [cycle[0], 0, 1] + cycle[1:]))
        t = nx.relabel_nodes(t, perm)
        assert nx.node_connectivity(t) == 3 and t.has_edge(0, 1)
        shadow = {v: {v} for v in t}
        for x, y in t.edges:
            if {x, y} == {0, 1}:
                continue
            if rng.random() < .3:
                # A link with its own genuine incidence to the old cut.
                w = len(g)+100
                g.add_edges_from((w, v) for v in (x, y, rng.choice(sorted(s))))
                shadow[x].add(w)
                shadow[y].add(w)
            else:
                g.add_edge(x, y)
        for x in cycle:
            if rng.random() < .25:
                # Hanging off-block material attached only at this site off S.
                a, b = len(g)+100, len(g)+101
                g.add_edges_from([(x, a), (x, b), (a, b), (a, -1), (b, -2)])
                shadow[x].update([a, b])
            if rng.random() < .1:
                g.add_edge(x, -3)
        pieces.append((t, cycle, shadow))
    assert all(g.degree(v) >= 3 for v in g if v not in s)
    return g, pieces, s


def nth_neighbors(g, u):
    return set().union(*(set(g[v]) for v in u))-set(u)


def run():
    for _ in range(50):
        g, pieces, s = build()
        for _ in range(20):
            r = {0, 1} | s
            for t, anchors, shadow in pieces:
                r.update(rng.sample(anchors, rng.randint(1, 4)))
            occupied = set()
            rem = g.subgraph(set(g)-r)
            for t, anchors, shadow in pieces:
                h = t.subgraph(set(t)-r)
                for c in nx.connected_components(h):
                    actual = set().union(*(shadow[v] for v in c))
                    assert actual == nx.node_connected_component(rem, min(c))
                    assert not actual & occupied
                    occupied.update(actual)
                    counts["components"] += 1
                    for v in c:
                        for u in nx.connected_components(h.subgraph(c-{v})):
                            opened = set().union(*(shadow[w] for w in u))
                            outside = nth_neighbors(g, opened)
                            assert v in outside and outside <= r | {v}
                            exits = nth_neighbors(t, u)
                            assert len(exits) >= 3 and exits <= outside
                            nr = sum(1 for a in opened for b in g[a] if b in r)
                            if nr <= 2:
                                assert nr == 2 and len(exits) == 3
                                assert outside == exits and not outside & s
                                assert opened == u
                                counts["light"] += 1
                            else:
                                counts["heavy"] += 1
    assert counts["light"] and counts["heavy"]


def arith():
    for l in [3, 4, 7, 10, 40, 80, 500, 1000, 10000, 1000000]:
        cost = log(2*l)
        for c in set([3, 4, 1+l, ceil(sqrt(l)*cost), max(3, l//2)]):
            if c > l+1:
                continue
            h = ceil(sqrt(c*cost))+2
            assert h + (1+5*c/h)*cost <= 9*(cost+sqrt(c*cost))
            counts["thresholds"] += 1
    for _ in range(2000):
        s, a = rng.randint(1, 1000), rng.randint(1, 1000)
        parts = [rng.randint(2*a, 4*a) for _ in range(rng.randint(1, s))]
        if sum(parts) <= (s+len(parts))*a:
            assert len(parts) <= s and sum(parts) <= 2*s*a
            counts["absorption"] += 1


if __name__ == "__main__":
    run()
    arith()
    for key in sorted(counts):
        print(key, counts[key])
