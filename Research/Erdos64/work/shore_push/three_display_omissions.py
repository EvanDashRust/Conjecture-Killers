"""Exact star-cover tests for three binary trees on the same leaf labels."""

from collections import Counter
from itertools import combinations_with_replacement, product
import argparse
import random


def trees(t):
    initial = (((0, -1), (1, -1), (2, -1)),)
    current = initial
    for label in range(3, t):
        vertex = 1 - label
        current = tuple(edges[:i] + edges[i + 1:] +
                        ((a, vertex), (b, vertex), (label, vertex))
                        for edges in current for i, (a, b) in enumerate(edges))
    return current


def pairing_table(t, edges):
    adj = {}
    for a, b in edges:
        adj.setdefault(a, []).append(b)
        adj.setdefault(b, []).append(a)
    result = {}
    for mask in range(1 << t):
        if mask.bit_count() % 2:
            continue
        mates = [-1] * t

        def pending(v, parent):
            if v >= 0:
                return v if mask >> v & 1 else None
            tips = [pending(w, v) for w in adj[v] if w != parent]
            tips = [w for w in tips if w is not None]
            if len(tips) == 2:
                x, y = tips
                mates[x], mates[y] = y, x
                return None
            if len(tips) > 2:
                raise AssertionError("odd root parity")
            return tips[0] if tips else None

        assert pending(-1, None) is None
        result[mask] = mates
    return result


def omissions(t):
    full = (1 << t) - 1
    for labels in product(range(3), repeat=t):
        masks = [full, full, full]
        for i, k in enumerate(labels):
            masks[k] ^= 1 << i
        if all(m.bit_count() % 2 == 0 for m in masks):
            yield masks


def connected(mates, t):
    prev = -1
    cur = 0
    for length in range(1, t + 1):
        nxt = next((a[cur] for a in mates if a[cur] >= 0 and a[cur] != prev), prev)
        prev, cur = cur, nxt
        if cur == 0:
            return length == t
    raise AssertionError("failed even-degree decomposition")


def rooted_shape(edges):
    adj = {}
    for a, b in edges:
        adj.setdefault(a, []).append(b)
        adj.setdefault(b, []).append(a)

    def shape(v, parent):
        return "(" + "".join(sorted(shape(w, v) for w in adj[v] if w != parent)) + ")"

    return min(shape(v, None) for v in adj if v < 0)


def examine(t, sample):
    universe = trees(t)
    if sample:
        rng = random.Random(20261205 + t)
        pool = [rng.choice(universe) for _ in range(min(120, len(universe)))]
        triples = [tuple(rng.choices(range(len(pool)), k=3)) for _ in range(sample)]
    else:
        pool = universe
        reps = {}
        for i, tree in enumerate(pool):
            reps.setdefault(rooted_shape(tree), i)
        triples = ((i, j, k) for i in reps.values()
                   for j, k in combinations_with_replacement(range(len(pool)), 2))
    tables = [pairing_table(t, edges) for edges in pool]
    choices = list(omissions(t))
    random.Random(271828 + t).shuffle(choices)
    n = 0
    worst = (0, None)
    for triple in triples:
        n += 1
        a, b, c = (tables[i] for i in triple)
        for nr, (x, y, z) in enumerate(choices, 1):
            if connected((a[x], b[y], c[z]), t):
                if nr > worst[0]:
                    worst = nr, triple
                break
        else:
            print("NO star-spanning circuit", t, [pool[i] for i in triple], flush=True)
            return
    print(t, "triples", n, "eligible omissions", len(choices),
          "worst first success", worst, "mode", "sample" if sample else "complete",
          flush=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("t", type=int, nargs="+")
    parser.add_argument("--sample", type=int, default=0)
    args = parser.parse_args()
    for leaves in args.t:
        examine(leaves, args.sample)
