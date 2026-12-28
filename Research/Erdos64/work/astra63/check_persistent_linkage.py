"""Check the topology of persistent_linkage.md on synthetic graph orders.
The graph families need not satisfy any cycle or physical price conditions.
"""
from itertools import combinations
from random import Random


def bits(mask):
    while mask:
        x = mask & -mask
        yield x
        mask ^= x


def adjacent(G, x):
    return G[x.bit_length()-1]


def reached(G, start, inside):
    seen, todo = 0, start & inside
    while todo:
        x = todo & -todo
        seen |= x
        todo = (todo | adjacent(G, x)) & inside & ~seen
    return seen


def return_sites(G, start, inside):
    # Explicit enumeration of paths between consecutive starts.
    A = start & inside
    union = A
    for v in bits(A):
        stack = [(v, v)]
        while stack:
            x, path = stack.pop()
            for y in bits(adjacent(G, x) & inside & ~path):
                if y & A:
                    union |= path
                else:
                    stack.append((y, path | y))
    return union


def high(G, inside, d):
    return sum(x for x in bits(inside)
               if (adjacent(G, x) & inside).bit_count() > d)


def link_from_paths(G, V, A, T):
    # A maximum packing permits first target and last source trimming.
    supports = set()
    for v in bits(A):
        stack = [(v, v)]
        while stack:
            x, path = stack.pop()
            if x & T:
                supports.add(path)
            else:
                for y in bits(adjacent(G, x) & V & ~path & ~A):
                    stack.append((y, path | y))
    attainable = {0: 0}
    for path in supports:
        for used, score in list(attainable.items()):
            if not path & used:
                m = used | path
                attainable[m] = max(attainable.get(m, 0), score + 1)
    return max(attainable.values())


def cuts(G, V, A, T):
    for count in range(len(G)+1):
        hit = [sum(c) for c in combinations(bits(V), count)
               if not (reached(G, A, V ^ sum(c)) & T)]
        if hit:
            return count, hit
    raise AssertionError


def edge_set(n, r):
    E = [(i, (i+1) % r) for i in range(r)]
    old = {tuple(sorted(e)) for e in E}
    others = [e for e in combinations(range(n), 2) if e not in old]
    return E, others


def instance(n, r, extra, S, d):
    G = [0]*n
    for a, b in edge_set(n, r)[0] + list(extra):
        G[a] |= 1 << b
        G[b] |= 1 << a
    full, rim = (1 << n)-1, (1 << r)-1
    D = return_sites(G, rim, full & ~S)
    A = rim & ~S
    T = high(G, D, d)
    count, separators = cuts(G, D, A, T)
    assert count == link_from_paths(G, D, A, T)
    for Y in separators:
        # Add more deletions independently, including surviving sources.
        for x in [0] + list(bits(full & ~(S | Y))):
            new = return_sites(G, rim, full & ~(S | Y | x))
            assert not (new & ~(D & ~Y))
            assert not high(G, new, d)
    # The full-graph comparison uses an arbitrary starting set.
    U = (rim ^ S) & full
    T = high(G, full, d)
    c2, sep2 = cuts(G, full, U, T)
    assert c2 == link_from_paths(G, full, U, T)
    for H in sep2:
        residual = reached(G, U, full & ~H)
        assert not high(G, residual, d)
        assert not (U & ~(residual | H))
        assert all(not (adjacent(G, v) & ~(residual | H))
                   for v in bits(residual))
    return 1, len(separators), len(sep2), int(count > 0)


def tests():
    for n in range(3, 6):
        for r in range(3, n+1):
            _, pool = edge_set(n, r)
            for mask in range(1 << len(pool)):
                extra = [e for j, e in enumerate(pool) if mask >> j & 1]
                for S in range(1 << n):
                    for d in (2, 3):
                        yield instance(n, r, extra, S, d)
    rng = Random(6446)
    for _ in range(2000):
        n = rng.randint(6, 9)
        r = rng.randint(3, n)
        _, pool = edge_set(n, r)
        yield instance(n, r, [e for e in pool if rng.random() < .4],
                       rng.randrange(1 << n), rng.randint(2, 5))


if __name__ == '__main__':
    cases, cuts1, cuts2, nonzero = map(sum, zip(*tests()))
    print("Graph, rim, deletion and degree cases", cases)
    print("Minimum separators in return core", cuts1, "positive linkage cases", nonzero)
    print("Minimum separators for arbitrary starting set", cuts2)
    print("Topology and trimming only. No comparison order or cycle claim.")
