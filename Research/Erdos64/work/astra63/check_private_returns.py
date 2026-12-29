"""Exact small controls for private_returns.md, standard Python only."""
from itertools import combinations, permutations, product
from collections import Counter


def pairings(seq):
    if not seq:
        yield ()
        return
    for i, b in enumerate(seq[1:], start=1):
        for rest in pairings(seq[1:i] + seq[i+1:]):
            yield ((seq[0], b),) + rest


def has_cycle(n, edges, take):
    # Close a component, preserving parallel rim/ear edges.
    comp = list(range(n))
    for u, v in edges:
        if (take >> u) & (take >> v) & 1:
            cu, cv = comp[u], comp[v]
            if cu == cv:
                return True
            for j in range(n):
                if comp[j] == cv:
                    comp[j] = cu
    return False


def single(k):
    n = 2*k
    rim = [(i, (i+1) % n) for i in range(n)]
    count, keep = 0, []
    for matching in pairings(tuple(range(n))):
        count += 1
        edges = rim + list(matching)
        # Two disjoint cycles exist iff a bipartition has cycles on both sides.
        for take in range(1, 1 << (n-1)):
            if has_cycle(n, edges, take) and has_cycle(n, edges, ~take):
                break
        else:
            keep.append(matching)
    print("one parent", k, count, len(keep), keep)
    assert keep == ([tuple((i, i+k) for i in range(k))] if k <= 3 else [])


def arcs(n, a, b):
    lo, hi = sorted((a, b))
    inside = (1 << (hi+1)) - (1 << lo)
    return inside, ((1 << n) - 1) ^ inside ^ (1 << lo) ^ (1 << hi)


def together(n, pairs, used=0):
    if not pairs:
        return True
    for path in arcs(n, *pairs[0]):
        if not path & used and together(n, pairs[1:], used | path):
            return True
    return False


def double(n):
    # Generate triples of pairs by routing on the first rim. Test reflections too.
    first = [p for six in combinations(range(n), 6) for p in pairings(six)
             if together(n, p)]
    seen, keep = 0, []
    for t in permutations(range(1, n)):
        seen += 1
        pos = (0,) + t
        for p in first:
            if together(n, tuple((pos[i], pos[j]) for i, j in p)):
                break
        else:
            keep.append(pos)
    print("two parents", n, seen, len(keep), keep if len(keep) <= 2 else "(omitted)")
    assert len(keep) == {6: 90, 7: 116, 8: 2, 9: 0}[n]


def triangle():
    # Two possible sides per parent. At most one connection per side pair.
    bank = [(u, v, a, b) for u, v in combinations(range(3), 2)
            for a, b in product(range(2), repeat=2)]
    keep = Counter()
    for mask in range(1 << len(bank)):
        edges = [e for i, e in enumerate(bank) if (mask >> i) & 1]
        if all(not has_cycle(3, [(u, v) for u, v, a, b in edges
                                if choice[u] == a and choice[v] == b], 7)
               for choice in product(range(2), repeat=3)):
            keep[len(edges)] += 1
    print("one reserved ear each, three parents", sum(keep.values()), sorted(keep.items()))
    assert max(keep) == 8


if __name__ == "__main__":
    for k in range(2, 6):
        single(k)
    for n in range(6, 10):
        double(n)
    triangle()
