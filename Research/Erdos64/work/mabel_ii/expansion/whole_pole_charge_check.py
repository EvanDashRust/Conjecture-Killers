"""Finite controls for whole_pole_charge. Graphs are local test fixtures."""
from collections import Counter, defaultdict
from itertools import combinations, product
from random import Random

import networkx as nx

rng = Random(902124)
out = Counter()


def projections():
    # A physical side with three different old exterior-bearing open sites.
    # Exercise direct contact edges and an unsuppressed leaf at the low pole.
    for mask in range(1, 32):
        for links in product(range(3), repeat=3):
            for extra in range(4):
                G = nx.Graph()
                G.add_edges_from([(0, 1), (1, 2), (2, 0)])
                G.add_edges_from((i, 10+v) for i, v in enumerate(links))
                x, y = 3, 4
                G.add_edges_from((x, i) for i in range(3) if mask >> i & 1)
                G.add_edges_from((y, i) for i in range(3) if mask >> (4-i) & 1)
                if mask & 8:
                    G.add_edge(x, y)
                if x not in G or y not in G or G.degree(x) < 3 or len(set(G[y])-{x}) == 0:
                    continue
                labels = set(range(10, 13))
                labels.update(v for i, v in enumerate((x, y)) if extra >> i & 1)
                # Fold after discarding edges wholly between paid poles.
                C = nx.Graph()
                seen = {}
                duplicate = False
                for u, v in sorted(G.edges()):
                    if u in labels and v in labels:
                        continue
                    a, b = (-1 if u in labels else u), (-1 if v in labels else v)
                    assert a != b
                    key = frozenset([a, b])
                    if key in seen:
                        assert (set(seen[key]) & labels) != ({u, v} & labels)
                        duplicate = True
                    seen[key] = (u, v)
                    C.add_edge(a, b)
                if duplicate:
                    out["two-edge openings"] += 1
                    continue
                assert C.degree(-1) >= 3
                if y not in labels and C.degree(y) == 1:
                    C.remove_node(y)
                    out["low pole pruned"] += 1
                assert min(dict(C.degree()).values()) >= 2
                assert sum(C.degree(v) == 2 for v in C) <= 1
                for path in nx.cycle_basis(C):
                    if -1 not in path:
                        continue
                    h = path.index(-1)
                    a = path[h-1]
                    b = path[(h+1) % len(path)]
                    u, = set(seen[frozenset([-1, a])]) & labels
                    v, = set(seen[frozenset([-1, b])]) & labels
                    if u != v:
                        opened = [v]+path[h+1:]+path[:h]+[u]
                        assert nx.is_simple_path(G, opened)
                        out["genuine openings"] += 1
                out["simple degree tests"] += 1


def charging():
    for _ in range(1600):
        pairs = [set(rng.sample(range(23), 2)) for _ in range(rng.randrange(1, 150))]
        unpaid = list(range(len(pairs)))
        paid = set(rng.sample(range(23), rng.randrange(9)))
        for j in range(3):
            assert all(len(pairs[i]-paid) <= 2-j for i in unpaid)
            used = set()
            following = []
            for i in unpaid:
                support = pairs[i] - paid
                if used & support:
                    following.append(i)
                    assert support
                else:
                    used.update(support)
                    out[f"projection {j+1}"] += 1
            unpaid = following
            paid.update(used)
        assert not unpaid


def trace(root, kids, irregular):
    pending = [root]
    reached = set()
    while pending:
        a = pending.pop()
        reached.add(a)
        if a not in irregular:
            pending.extend(kids[a])
    return reached


def reset():
    # Red sets on a cut tree. An incidence may move to at most one child.
    for _ in range(450):
        n = rng.randrange(8, 280)
        kids = defaultdict(list)
        red = {i: set() for i in range(n)}
        height = 0
        depth = [0]*n
        for j in range(1, n):
            k = rng.randrange(j)
            kids[k].append(j)
            depth[j] = depth[k]+1
            height = max(height, depth[j])
        for j in reversed(range(n)):
            for i in kids[j]:
                assert not (red[j] & red[i])
                red[j].update(red[i])
            if not kids[j] or rng.randrange(8) == 0:
                red[j].add(j)
        irregular = {j for j in range(n) if red[j] and rng.randrange(2)}
        large = {j for j in irregular if len(red[j]) >= 3}
        roots1 = {0} | {k for j in large for k in kids[j]}
        first = set.union(*(trace(j, kids, irregular) for j in roots1))
        initial = (first & irregular)-large
        rest = set()
        for j in initial:
            below = trace(j, kids, set()) & irregular
            assert all(0 < len(red[k]) <= 2 for k in below)
            assert len(below) <= 2*(height+1)
            rest.update(below)
        assert irregular == large | rest
        roots2 = {0} | {k for j in large | rest for k in kids[j]}
        assert set.union(*(trace(j, kids, irregular) for j in roots2)) == set(range(n))
        out["two-pass nodes"] += n
        out["first small exceptions"] += len(initial)


def transitions():
    # A state gives the entrance, forbidden pole if present and pole edge counts.
    visited = set()
    pending = [(0, -1, 2, 2), (1, -1, 2, 2)]
    while pending:
        entry, banned, a, b = st = pending.pop()
        if st in visited:
            continue
        visited.add(st)
        cap = [a, b]
        assert banned == -1 or (cap[banned] == 1 and entry != banned)
        for common in [0, 1]:
            if cap[common] == 1:
                continue
            assert common != banned
            for far in [1, 2]:
                if common == entry:
                    pending.append((1, 0, 1, far))
                else:
                    pending.append((0, -1, 1, far))
                out["shared-pole payments"] += 1
        if min(a, b) >= 2:
            assert banned == -1
            pending.append((1-entry, entry, 1, 1))
            out["bundle payments"] += 1
        for d, e in product([1, 2], repeat=2):
            pending.append((0, -1, d, e))
            if banned >= 0:
                pending.append((0, 1, d, 1))
            out["free and independent exits"] += 1
    for length in range(1, 200):
        prices = list(range(length, 0, -1))
        for j in range(1, length+1):
            assert j**2 <= 4*sum((p+1)//2 for p in prices[-j:])
            out["binary weight budgets"] += 1


if __name__ == "__main__":
    projections()
    charging()
    reset()
    transitions()
    for key, count in sorted(out.items()):
        print(key, count)
    assert out["projection 3"] and out["low pole pruned"]
    print("OK")
