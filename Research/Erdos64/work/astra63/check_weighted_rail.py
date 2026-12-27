"""Finite tests for the prescribed-edge rail argument and recutting.
Python 3.10+ with assertions enabled and no external dependencies.
"""
from collections import Counter
from itertools import combinations
from random import Random

assert __debug__


def graph(n, edges):
    G = [set() for _ in range(n)]
    for a, b in edges:
        G[a].add(b)
        G[b].add(a)
    return G


def paths(G, a, T, forbidden=frozenset()):
    todo = [(a,)]
    while todo:
        p = todo.pop()
        if p[-1] in T:
            yield p
            continue
        for v in G[p[-1]] - forbidden - set(p):
            todo.append(p + (v,))


def edges(p):
    return {tuple(sorted(e)) for e in zip(p, p[1:])}


def prescribed(G, stats):
    # a = 0, b is a leaf at the far side. Use actual traversals to
    # determine the terminal core, not a block decomposition algorithm.
    b = len(G) - 1
    through = list(paths(G, 0, {b}))
    if not through:
        return
    L = max(map(len, through)) - 1
    core = set().union(*(edges(p) for p in through))
    H = graph(len(G), core)
    for x in range(1, b):
        first = {}
        for p in paths(H, 0, {x}, {b}):
            for e in edges(p):
                first[e] = min(first.get(e, len(G)), len(p) - 1)
        for e, ell in first.items():
            assert e in core
            assert ell <= 5 * L
            stats["constrained edge tests"] += 1
            if ell > L:
                stats["longer than through maximum"] += 1
            # Choose an arbitrary original rail to x containing e.
            # Every rail edge must survive as a traversal option on
            # adjoining the segment through the mark.
        owners = list(paths(H, 0, {x}, {b}))
        if owners:
            red = min(owners, key=lambda p: (-len(p), p))
            walk = min((p for p in through if x in p), key=len)
            U = graph(len(G), edges(red) | edges(walk))
            covered = set().union(*(edges(p) for p in paths(U, 0, {b})))
            assert covered == edges(red) | edges(walk)
            stats["prefix restorations"] += 1
            stats["new path misses rail edge"] += int(bool(edges(red) - edges(walk)))


def core(G, T, cut):
    result = T - cut
    for x in T - cut:
        for p in paths(G, x, T - {x}, cut):
            result.update(p)
    return result


def recut(G, T, stats):
    V = set(range(len(G)))
    if core(G, T, set()) != V:
        return
    for size in (1, 2):
        for deleted in combinations(V, size):
            Q = set(deleted)
            D = core(G, T, Q)
            for x in V - Q - D:
                # Off-core mark x was originally on a return. Every side
                # still containing it behind one site must see the new cut.
                for u in V - Q - {x}:
                    side = {x}
                    last = set()
                    while last != side:
                        last = set(side)
                        side.update(set().union(*(G[i] for i in last)) - Q - {u})
                    if side & T:
                        continue
                    out = set().union(*(G[i] for i in side)) - side
                    assert out & Q
                    stats["suffix exit tests"] += 1


def main():
    stats = Counter()
    rng = Random(640327)
    for n in (6, 7, 8, 9):
        E = list(combinations(range(n-1), 2))
        masks = (range(1 << len(E)) if n <= 7 else
                 [rng.getrandbits(len(E)) for _ in range(450)])
        for mask in masks:
            G = graph(n, [(n-2, n-1)] + [e for i, e in enumerate(E) if mask >> i & 1])
            prescribed(G, stats)
    n = 5
    E = list(combinations(range(n), 2))
    for mask in range(1 << len(E)):
        G = graph(n, [e for i, e in enumerate(E) if mask >> i & 1])
        for T in ({0, 1}, {0, 1, 2}):
            recut(G, T, stats)
    for name in sorted(stats):
        print(name, stats[name])
    print("PASS finite rail geometry and new-exit checks only")


if __name__ == "__main__":
    main()
