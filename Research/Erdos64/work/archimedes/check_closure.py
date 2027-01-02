"""Compare the label construction with exhaustive deletion and separation."""
from collections import Counter
from itertools import combinations
from random import Random
import networkx as nx


def labels(n):
    while n:
        e = n & -n
        yield e
        n -= e


def subsets(n):
    a = n
    while True:
        yield a
        if not a:
            break
        a = (a-1) & n


def adjacency(g):
    return {1 << v: sum(1 << x for x in g[v]) for v in g}


def component(ad, start, mask):
    reached = frontier = start & mask
    while frontier:
        new = 0
        for i in labels(frontier):
            new |= ad[i]
        frontier = new & mask & ~reached
        reached |= frontier
    return reached


def complete(ad, current):
    rest = sum(ad) ^ current
    add = 0
    bill = 0
    while rest:
        c = component(ad, rest & -rest, rest)
        rest ^= c
        boundary = 0
        for i in labels(c):
            boundary |= ad[i] & current
        bill += boundary.bit_count()
        reps = sorted({(c & ad[i]) & -(c & ad[i]) for i in labels(boundary)})
        if not reps:
            continue
        # BFS tree from the first representative, pruned to all chosen sites.
        pred = {reps[0]: 0}
        todo = reps[:1]
        for x in todo:
            for v in labels(c & ad[x]):
                if v not in pred:
                    pred[v] = x
                    todo.append(v)
        keep = 0
        for x in reps:
            while x and not x & keep:
                keep |= x
                x = pred[x]
        add |= keep
    return current | add, bill


def test(g, rng):
    ad = adjacency(g)
    V = sum(ad)
    stats = Counter()
    for mask in [rng.randint(1, V) for _ in range(4)]:
        start = mask | 1 | (1 << (len(g)-1))
        rounds = [start]
        for _ in range(3):
            z, _ = complete(ad, rounds[-1])
            rounds.append(z)
        for D in subsets(V):
            j = (D & ~start).bit_count()
            if j >= 3:
                continue
            retained = rounds[j+1] & ~D
            for x in labels(start & ~D):
                before = component(ad, x, V & ~D) & start
                after = component(ad, x, retained) & start
                assert before == after
                stats["surviving label tests"] += 1
                for v in labels(D & ~start):
                    extended = component(ad, x, (V & ~D) | v) & start
                    if extended != before:
                        assert v & rounds[j]
                        stats["essential sites"] += 1
    # Simultaneous cuts of excess at most three from a single linkage.
    left = rng.randint(1, V)
    right = rng.randint(1, V)
    a, b = V+1, 2*(V+1)
    aug = ad.copy()
    aug[a], aug[b] = left, right
    for x in labels(left):
        aug[x] |= a
    for x in labels(right):
        aug[x] |= b
    def hitting(D):
        return not component(ad, left, V & ~D) & right
    cuts = [D for D in subsets(V) if hitting(D) and
            all(not hitting(D ^ x) for x in labels(D))]
    k = min(x.bit_count() for x in cuts)
    gg = nx.Graph()
    for x in aug:
        for y in labels(aug[x]):
            gg.add_edge(x, y)
    P = 0
    routes = list(nx.node_disjoint_paths(gg, a, b)) if k else []
    assert len(routes) == k
    for path in routes:
        for x in path[1:-1]:
            assert not P & x
            P |= x
    levels = [P | a | b]
    for _ in range(3):
        levels.append(complete(aug, levels[-1])[0])
    for D in cuts:
        h = D.bit_count()-k
        if h <= 3:
            assert D & ~levels[h] == 0
            stats[f"minimal cuts at excess {h}"] += 1
    for D in subsets(V):
        h = (D & ~P).bit_count()
        if h >= 3:
            continue
        assert hitting(D) == hitting(D | (V & ~levels[h+1]))
        stats["two-terminal-set tests"] += 1
    stats["graphs"] += 1
    return stats


if __name__ == "__main__":
    rng = Random(640104)
    out = Counter()
    for g in nx.graph_atlas_g():
        if len(g) > 1:
            out.update(test(g, rng))
    for n in (8, 9, 10):
        for _ in range(50):
            g = nx.gnp_random_graph(n, rng.uniform(.13, .58), seed=rng)
            out.update(test(g, rng))
    for k in sorted(out):
        print(k, out[k])
