"""Cycle-space filtration controls on nested physical graphs.

All threshold ranks are recomputed from independent binary elimination.
Each synthetic slot has genuine private interiors. The controls use no
degree or forbidden-cycle hypotheses, as in radial_filtration sections 2-4.
"""
from collections import Counter, defaultdict
from itertools import count
from math import inf
from random import Random
import networkx as nx

T = Counter()


def add(pivots, x):
    while x:
        i = x.bit_length() - 1
        if i not in pivots:
            pivots[i] = x
            return True
        x ^= pivots[i]
    return False


def basis(rows):
    pivots = {}
    out = []
    for w, x in sorted(rows):
        if add(pivots, x):
            out.append((w, x))
    return out


def circuit_rows(edges):
    # Distinct edge identities allow a marker parallel to an actual edge.
    adj = defaultdict(list)
    for i, (a, b, w) in enumerate(edges):
        adj[a].append((b, w, 1 << i))
        adj[b].append((a, w, 1 << i))
    seen = set()
    for root in adj:
        todo = [((root,), 0, 0)]
        while todo:
            path, length, mask = todo.pop()
            for v, w, bit in adj[path[-1]]:
                if mask & bit or v < root:
                    continue
                nxt = mask | bit
                if v == root:
                    if nxt not in seen:
                        seen.add(nxt)
                        yield length + w, nxt
                elif v not in path:
                    todo.append((path + (v,), length + w, nxt))


def distance(edges, a, b):
    if not edges:
        return inf
    g = nx.Graph()
    for x, y, weight in edges:
        if not g.has_edge(x, y) or weight < g[x][y]["weight"]:
            g.add_edge(x, y, weight=weight)
    if a not in g or b not in g or not nx.has_path(g, a, b):
        return inf
    return nx.shortest_path_length(g, a, b, weight="weight")


def shape(rng, order):
    if order == 0:
        return None
    # The first and last points are always the two named poles.
    options = [[(0, 1), (1, 2)], [(0, 1), (1, 2), (2, 0)],
               [(0, 1), (1, 3), (0, 2), (2, 3)],
               [(0, 1), (1, 3), (0, 2), (2, 3), (1, 2)],
               [(0, 1), (1, 2), (2, 3), (1, 3)]]
    m = rng.choice(options)
    budget = [0] * len(m)
    for _ in range(order - 1):
        budget[rng.randrange(len(m))] += 1
    return [(a, b, shape(rng, k)) for (a, b), k in zip(m, budget)]


def realization(tree):
    fresh = count(2)
    edges = []
    nodes = []

    def fill(t, x, y, depth):
        start = len(edges)
        children = []
        if t is None:
            edges.append((x, y, 1))
        else:
            end = max(max(a, b) for a, b, child in t)
            labels = [x] + [next(fresh) for _ in range(end - 1)] + [y]
            for a, b, child in t:
                children.append(fill(child, labels[a], labels[b], depth + 1))
        data = dict(x=x, y=y, start=start, stop=len(edges), children=children, depth=depth)
        nodes.append(data)
        return data

    fill(tree, 0, 1, 0)
    assert len({frozenset((x, y)) for x, y, w in edges}) == len(edges)
    return edges, nodes


def tau(rows, L):
    return sum(w > L for w, mask in rows)


def check(tree):
    edges, nodes = realization(tree)
    cycles = list(circuit_rows(edges))
    B = basis(cycles)
    n = len({v for x, y, w in edges for v in (x, y)})
    assert len(B) == len(edges) - n + 1
    G = nx.Graph([(x, y) for x, y, w in edges])
    assert len(cycles) == sum(1 for _ in nx.simple_cycles(G))
    T["graphs"] += 1
    T["cycles"] += len(cycles)
    T["depth"] = max(T["depth"], max(node["depth"] for node in nodes))
    pieces = []
    for node in nodes:
        x, y = node["x"], node["y"]
        i, j = node["start"], node["stop"]
        ext = edges[:i] + edges[j:]
        inside = edges[i:j]
        d = node["d"] = distance(inside, x, y)
        b = node["b"] = distance(ext, x, y)
        mask = ((1 << j) - 1) ^ ((1 << i) - 1)
        node["physical"] = basis((w, m) for w, m in cycles if m & mask == m)
        kids = node["children"]
        if not kids:
            continue
        T["openings"] += 1
        local = [(z["x"], z["y"], z["d"]) for z in kids]
        assert d == distance(local, x, y)
        aug = local + ([(x, y, b)] if b < inf else [])
        T["finite_external"] += b < inf
        for k, z in enumerate(kids):
            assert z["b"] == distance(aug[:k] + aug[k + 1:], z["x"], z["y"])
        node["real"] = basis(circuit_rows(local))
        node["cap"] = basis(circuit_rows(aug))
        profile = [w for w, m in node["cap"]]
        if b < inf:
            profile.remove(d + b)
        pieces += profile
    assert sorted(pieces) == sorted(w for w, m in B)
    for L in range(n + 1):
        pivots = {}
        for w, m in B:
            if w <= L:
                add(pivots, m)
        real_sum = 0
        for node in nodes:
            with_x = pivots.copy()
            r = node["r"] = sum(add(with_x, m) for w, m in node["physical"])
            if not node["children"]:
                assert r == 0
                continue
            b = node["b"]
            h = tau(node["cap"], L) - (L < b + node["d"] < inf)
            assert r == h + sum(z["r"] for z in node["children"])
            assert tau(node["real"], max(L, 2*L - 2*b)) <= h <= tau(node["real"], L)
            real_sum += tau(node["real"], 2*L)
            T["factor_needed"] += tau(node["real"], L) > h
            T["profile_tests"] += 1
        assert real_sum <= tau(B, L)
        T["global_thresholds"] += 1


def main():
    rng = Random(474791)
    for order in range(1, 10):
        for _ in range(40):
            check(shape(rng, order))
    # A long ring and a two-edge return outside one nested slot.
    for a in range(3, 14):
        ring = [(i, i + 1, None) for i in range(2*a)]
        ring[-1] = (2*a - 1, 0, None)
        ring = [(a if i == 2*a - 1 else 2*a - 1 if i == a else i,
                 a if j == 2*a - 1 else 2*a - 1 if j == a else j, None)
                for i, j, _ in ring]
        check([(0, 1, None), (1, 2, None), (0, 2, ring)])
    assert T["factor_needed"]
    for k in sorted(T):
        print(k, T[k])


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Use active assertions")
    main()
