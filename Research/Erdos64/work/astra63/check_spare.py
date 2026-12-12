"""Check all surviving graphs and independently enumerate through order eight."""
from itertools import combinations, permutations, product
from collections import Counter
import sys


def signatures(adj):
    n = len(adj)
    ports = [i for i, nb in enumerate(adj) if len(nb) == 2]
    assert len(ports) == 3 and min(map(len, adj)) == 2
    # Arbitrary terminal ordering, including the choice of spare.
    groups = [[i for i in range(n) if len(adj[i]) == d]
              for d in sorted(set(map(len, adj)))]
    def mask(order):
        return sum(1 << k for k, (u, v) in enumerate(combinations(order, 2))
                   if v in adj[u])
    token = min(mask(sum(blocks, ())) for blocks in product(
        *(permutations(g) for g in groups)))
    def paths(u, v, seen):
        if u == v:
            yield len(seen)
            return
        for w in adj[u] - seen:
            yield from paths(w, v, seen | {u})
    spectra = [sorted(set(paths(u, v, set()))) for u, v in combinations(ports, 2)]
    assert all(p == list(range(p[0], n)) for p in spectra)
    return n, token, tuple(sorted(p[0] for p in spectra))


def exhaustive(n):
    # Label the endpoints 0,1 and possible extra bivalent 2.
    # Choose all neighbors of v larger than v in one step.
    adj = [set() for _ in range(n)]
    def visit(v):
        if v == n:
            # Directly check completion by 01 and absence of any octagon.
            for omit in range(n):
                root = int(omit == 0)
                reached = {root}
                for _ in range(n):
                    for i in list(reached):
                        reached.update(adj[i]-{omit})
                        if i < 2 and 1-i != omit:
                            reached.add(1-i)
                if len(reached) != n-1:
                    return
            if n == 8 and any(all(b in adj[a] for a,b in zip(
                    (0,)+seq, seq+(0,))) for seq in permutations(range(1,n))):
                return
            yield signatures(adj)
            return
        floor = 2 if v < 3 else 3
        for d in range(max(0, floor-len(adj[v])), n-v):
            for later in combinations(range(v+1, n), d):
                adj[v].update(later)
                for u in later:
                    adj[u].add(v)
                # A new square would have two neighbors of v with
                # another common neighbor. No other new edges were added.
                if not any(len(adj[i] & adj[j]) >= 2
                           for i,j in combinations(adj[v], 2)):
                    yield from visit(v+1)
                for u in later:
                    adj[u].remove(v)
                adj[v].difference_update(later)
    yield from visit(0)


def main():
    if not __debug__:
        raise RuntimeError('assertions required')
    found = Counter()
    for line in sys.stdin:
        tag, *data = line.split()
        b, edge, spare, *rows = map(int, data)
        assert tag == 'G' and len(rows) <= 8
        adj = [{v for v in range(len(rows)) if row >> v & 1} for row in rows]
        for i, nb in enumerate(adj):
            assert i not in nb and sum(1<<v for v in nb) == rows[i]
            assert all(i in adj[v] for v in nb)
        assert (0 in adj[b]) == bool(edge)
        assert all(len(adj[i]) == 2 for i in (0,b,spare))
        assert b == len(rows)-1
        found[signatures(adj)] += 1
    brute = Counter(key for n in range(3,9) for key in exhaustive(n))
    assert set(found) == set(brute)
    print('n graph-mask distances replay labelled')
    for key in sorted(found):
        print(*key, found[key], brute[key])


if __name__ == '__main__':
    main()
