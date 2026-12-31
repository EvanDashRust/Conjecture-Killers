"""Independent path and cut checks for the exterior matching lemma.

Tips of pair i are 2i and 2i+1. A distinguished parallel edge is
always distinguishable from an ordinary base edge at the same sites.
Open interiors of the distinguished matching are suppressed.
"""
from collections import Counter
from itertools import combinations
from random import Random


def bitsets(mask):
    while mask:
        a = mask & -mask
        yield a
        mask -= a


def adjacency(n, edges):
    a = [0]*n
    for u, v in edges:
        a[u] |= 1 << v
        a[v] |= 1 << u
    return a


def reachable(a, starts, blocked):
    found = starts & ~blocked
    q = found
    while q:
        b = q & -q
        q -= b
        v = a[b.bit_length()-1] & ~(found | blocked)
        q |= v
        found |= v
    return found


def supports(a, m):
    # Extend the actual simple path one edge at a time. Trim the initial
    # ordinary segment so that the first move is already a marked edge.
    result = {0}
    q = [(u, 3 << (u & ~1), 1 << (u//2)) for u in range(2*m)]
    states = set(q)
    while q:
        u, used, chosen = q.pop()
        result.add(chosen)
        if u < 2*m and not (used >> (u^1) & 1):
            c = (u^1, used | 1 << (u^1), chosen | 1 << (u//2))
            if c not in states:
                q.append(c)
                states.add(c)
        for b in bitsets(a[u] & ~used):
            c = (b.bit_length()-1, used | b, chosen)
            if c not in states:
                q.append(c)
                states.add(c)
    return result


def direct_supports(a, m):
    # A deliberately different brute force: enumerate ordered sequences of
    # distinct vertices. Consecutive marked pairs can choose either edge
    # when an ordinary edge is present in parallel.
    result = {0}
    n = len(a)
    def visit(seq, masks):
        result.update(masks)
        u = seq[-1]
        for v in range(n):
            if v in seq:
                continue
            nextmasks = set()
            if a[u] >> v & 1:
                nextmasks.update(masks)
            if u < 2*m and u^1 == v:
                nextmasks.update(x | 1 << (u//2) for x in masks)
            if nextmasks:
                visit(seq + (v,), nextmasks)
    for u in range(n):
        visit((u,), {0})
    return result


def masks(n, limit):
    for k in range(limit+1):
        for z in combinations(range(n), k):
            yield sum(1 << x for x in z)


def is_linked(a, m):
    # A cut of size k<m invalidates linkage iff one can split the surviving
    # components so that each closed side has room for k+1 tips. Both sets
    # can be made disjoint since the total number of tips is at least 2k+2.
    tip = (1 << (2*m))-1
    for d in masks(len(a), m-1):
        required = d.bit_count()+1-(d & tip).bit_count()
        remain = tip & ~d
        total = remain.bit_count()
        possible = {0}
        while remain:
            piece = reachable(a, remain & -remain, d) & tip
            remain &= ~piece
            possible |= {x+piece.bit_count() for x in tuple(possible)}
        if any(required <= x <= total-required for x in possible):
            return False
    return True


def test(a, m, C, independent=False):
    n = len(a)
    options = supports(a, m)
    if independent:
        assert options == direct_supports(a, m)
        C["direct_crosschecks"] += 1
    tip = (1 << (2*m))-1
    full = (1 << m)-1
    for s in options - {0, full}:
        if any((s | b) in options for b in bitsets(full ^ s)):
            C["extendable_supports"] += 1
            continue
        X = sum(3 << (2*i) for i in range(m) if s >> i & 1)
        Y = tip ^ X
        threshold = 2*s.bit_count()-2
        if Y.bit_count() <= threshold:
            C["trivial_tip_cuts"] += 1
            continue
        assert any(not (reachable(a, X, ban) & Y)
                   for ban in masks(n, threshold)), (a, m, s, options)
        C["nontrivial_tip_cuts"] += 1
        C["nontrivial_cuts_at_%d" % s.bit_count()] += 1
    if is_linked(a, m):
        largest = max(s.bit_count() for s in options)
        assert largest >= 1+m//2
        C["node_well_linked"] += 1
        if largest == 1+m//2:
            C["equality"] += 1
    C["graphs"] += 1


def main():
    C = Counter()
    for n, m in [(4, 2), (5, 2), (6, 3)]:
        edges = tuple(combinations(range(n), 2))
        for mask in range(1 << len(edges)):
            E = [e for i, e in enumerate(edges) if mask >> i & 1]
            test(adjacency(n, E), m, C, independent=n <= 5)
            C["exhaustive"] += 1
    rng = Random(64123104)
    for n, m, count in [(7, 3, 500), (8, 3, 360), (8, 4, 750),
                        (9, 4, 420), (10, 4, 180), (10, 5, 140), (12, 5, 60)]:
        for _ in range(count):
            p = rng.uniform(.08, .70)
            E = [e for e in combinations(range(n), 2) if rng.random() < p]
            test(adjacency(n, E), m, C)
            C["sampled"] += 1
    # Tight examples for the nonextendable-support cut of size 2s-2.
    for s in range(2, 20):
        m = 3*s-2
        edges = [(i, i+1) for i in range(1, 2*s-1, 2)]
        crosses = [(i, 2*s+2*(i-1)) for i in range(1, 2*s-1)]
        edges.extend(crosses)
        a = adjacency(2*m, edges)
        options = supports(a, m)
        chosen = (1 << s)-1
        assert chosen in options
        assert not any((chosen | 1 << j) in options for j in range(s, m))
        assert len(set(u for pair in crosses for u in pair)) == 4*s-4
        first = (1 << (2*s))-1
        cut = first ^ 1 ^ (1 << (2*s-1))
        assert not (reachable(a, first, cut) & ~first)
        C["tight_cut_controls"] += 1
    for key, value in sorted(C.items()):
        print(key, value)


if __name__ == "__main__":
    main()
