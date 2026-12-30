"""Finite controls for healthy_core.md. No third-party imports needed."""

import itertools
import random
from collections import defaultdict


def incidence(edges):
    result = defaultdict(list)
    for e, (x, y) in edges.items():
        result[x].append(e)
        result[y].append(e)
    return result


def check(original, damage, cap):
    original_n = len(incidence(original))
    assert min(map(len, incidence(original).values())) >= 3
    edges = {e: xy for e, xy in original.items() if e not in damage}
    b = len(damage)
    trimmed = retired = r = 0
    while True:
        adj = incidence(edges)
        leaf = next((v for v in adj if len(adj[v]) < 2), None)
        if leaf is not None:
            del edges[adj[leaf][0]]
            trimmed += 1
            continue
        unseen = set(edges)
        chains = []
        for v in sorted(adj, key=lambda x: len(adj[x]), reverse=True):
            for first in adj[v]:
                if first not in unseen:
                    continue
                x = v
                e = first
                trail = []
                while e in unseen:
                    unseen.remove(e)
                    trail.append(e)
                    a, z = edges[e]
                    x = a + z - x
                    if len(adj[x]) != 2:
                        break
                    a, z = adj[x]
                    e = a + z - e
                chains.append((trail, len(adj[v]) == 2))
        assert not unseen
        large = next(((path, ring) for path, ring in chains if len(path) > cap), None)
        if large is None:
            break
        path, ring = large
        r += 1
        retired += len(path) - int(not ring)
        for e in path:
            del edges[e]
    survivors = sum(not ring for _, ring in chains)
    branch = sum(len(es) >= 3 for es in adj.values())
    degree_two = sum(len(es) == 2 for es in adj.values())
    assert trimmed + retired + degree_two <= 2 * (b + r)
    assert original_n - branch <= 2 * (b + r)
    assert cap * r <= 2 * (b + r)
    assert len(original) - survivors <= 3 * (b + r)
    return r


def main():
    small = long = 0
    for n in range(1, 4):
        pairs = list(itertools.combinations_with_replacement(range(n), 2))
        for items in itertools.product(range(3), repeat=len(pairs)):
            edges = dict(enumerate(xy for i, xy in zip(items, pairs) for _ in range(i)))
            adj = incidence(edges)
            if len(adj) != n or min(map(len, adj.values())) < 3:
                continue
            for mask in range(1 << len(edges)):
                lost = {e for e in edges if mask & (1 << e)}
                long += check(edges, lost, 2)
                small += 1
    rng = random.Random(15439)
    trials = 2000
    full_long = 0
    for _ in range(trials):
        n = rng.randrange(20, 160, 2)
        cycle = [(i, (i + 1) % n) for i in range(n)]
        stub = list(range(n))
        rng.shuffle(stub)
        pairs = list(zip(stub[::2], stub[1::2]))
        edges = dict(enumerate(cycle + pairs))
        p = rng.random()
        lost = {n + i for i in range(n // 2) if rng.random() < p}
        full_long += check(edges, lost, 10)
    print("exhaustive_small_graph_and_damage_pairs", small)
    print("small_long_strings_deleted_at_cap_2", long)
    print("cycle_matching_trials", trials)
    print("long_strings_deleted_at_cap_10", full_long)
    print("all_loss_token_bounds_checked")


if __name__ == "__main__":
    main()
