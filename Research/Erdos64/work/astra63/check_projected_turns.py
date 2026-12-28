"""Proof controls for projected_turns.md. Python 3 with assertions."""
from collections import Counter
from itertools import combinations, product
from math import gcd

from check_live_cap import adjacencies, paths, reach, sites


def add(a, u, v):
    assert u != v and not ((a[u] >> v) & 1)
    a[u] |= 1 << v
    a[v] |= 1 << u


def extra(a):
    a.append(0)
    return len(a) - 1


def cycle(a, n):
    ring = [extra(a) for _ in range(n)]
    for i, x in enumerate(ring):
        add(a, x, ring[i - 1])
    return ring


def ext(a, start, length):
    for _ in range(length):
        end = extra(a)
        add(a, start, end)
        start = end
    return start


def spectrum(a, x, y):
    return {len(p) - 1 for p in paths(a, x, y, (1 << len(a)) - 1)}


def two_connected(a):
    n = len(a)
    for x in range(n):
        mask = ((1 << n) - 1) ^ (1 << x)
        if reach(a, next(sites(mask)), mask) != mask:
            return False
    return True


def two_tags():
    c = Counter()
    for n in range(3, 6):
        for B in adjacencies(n):
            if not two_connected(B):
                continue
            menu = spectrum(B, 0, 1)
            if len(menu) == 1:
                continue
            c["variable_blocks"] += 1
            for a, b in product(range(3), repeat=2):
                L = B.copy()
                h = ext(L, 0, a)
                t = ext(L, 1, b)
                if a + b:
                    add(L, h, t)
                assert two_connected(L)
                outer = spectrum(L, h, t)
                assert len(outer) > 1 and {a+b+i for i in menu} <= outer
                c["extensions"] += 1
                c["both_new"] += int(a*b != 0)
    B = []
    cycle(B, 6)
    assert len(spectrum(B, 0, 1)) == 2 and spectrum(B, 0, 3) == {3}
    print("Two-tag variable endpoints", dict(sorted(c.items())))
    print("Unrelated tags fail on C6. 0-1 varies but 0-3 is exact.")


def paired_graph(length0, length1, z_equals_y, grouped):
    a = []
    y = extra(a)
    z = y if z_equals_y else extra(a)
    images = [y] if y == z else [y, z]
    mark = None
    for i, n in enumerate((length0, length1)):
        if grouped == i:
            mark = extra(a)
            # Equal-price partners are the antipodes when n is even.
            k = n // 2 if n % 2 == 0 else n
            leaves = [extra(a) for _ in range(k)]
            for w in leaves:
                add(a, w, mark)
            group = leaves * (n // k)
        else:
            group = cycle(a, n)
        # Contacts 0,1 have different classes in every case.
        add(a, y, group[0])
        add(a, z, group[1])
        images.extend(group)
    return a, images, mark


def two_copies():
    c = Counter()
    for n, m in product((3, 5, 6, 7, 10), repeat=2):
        for loop in (False, True):
            G, V, _ = paired_graph(n, m, loop, None)
            H = [paired_graph(n, m, loop, i) for i in (0, 1)]
            # Terminal leaves attach at two distinct sites of the original graph.
            for s, t in combinations(V, 2):
                visited = set()
                for p in paths(G, s, t, (1 << len(G)) - 1):
                    visited.update(p)
                    if len(visited) == len(G):
                        break
                if len(visited) != len(G):
                    continue
                c["good_loop" if loop else "good_distinct"] += 1
                hit = []
                for A, proj, mark in H:
                    x, y = proj[s], proj[t]
                    hit.append(any(mark in p for p in paths(A, x, y, (1 << len(A)) - 1)))
                assert any(hit)
                c["exactly_one_color"] += int(sum(hit) == 1)
    print("Two records with two actual contacts", dict(sorted(c.items())))
    assert c["exactly_one_color"] > 0


def remove_twos(v):
    return v // (v & -v)


def prices():
    tests = 0
    for g in range(1, 73):
        for k in (1, 2, 3):
            for A in combinations(range(1, 17), k):
                supplies = {5*g + a + b + j*g for a in A for b in A for j in (0, 2, 3)}
                got = gcd(*supplies)
                assert got == gcd(g, *(a + b for a in A for b in A))
                assert remove_twos(got) == remove_twos(gcd(g, *A))
                tests += 1
    print("Actual gcd identities", tests)


def parallel_obstruction():
    # Bare copies of C7, contact distance 3, and one step on each side.
    # The terminal projections are parallel edges, each carrying {5,6}.
    a = [0, 0]
    for _ in range(5):
        v = cycle(a, 7)
        add(a, 0, v[0])
        add(a, 1, v[3])
    V = (1 << len(a)) - 1
    lengths = set()
    for x in range(len(a)):
        for y in sites(a[x] & -(2 << x)):
            for p in paths(a, x, y, V):
                if len(p) >= 3:
                    lengths.add(len(p))
    assert lengths == {7, 10, 11, 12}
    assert spectrum(a, 0, 1) == {5, 6}
    print("Parallel copies need the separator. Actual cycle lengths", sorted(lengths))


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("run with assertions enabled")
    two_tags()
    two_copies()
    prices()
    parallel_obstruction()
