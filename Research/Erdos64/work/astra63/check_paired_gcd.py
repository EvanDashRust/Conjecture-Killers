"""Finite local controls for paired_gcd and the two-end closing identity.

No enumeration of candidate counterexamples.  A weighted edge in the
composition test means a private path.  Its weights test the interface,
not realization by a two-pole with full internal degrees.
"""
from collections import Counter
from itertools import combinations, product
from math import gcd

assert __debug__


def paths(adj, a, b, seen=()):
    if a == b:
        yield seen + (a,)
        return
    for c in adj[a]:
        if c not in seen:
            yield from paths(adj, c, b, seen + (a,))


def bypass_controls():
    # Enumerate only the bare U test after a successful fold.  Each
    # inward exit is a logical site.  Calling an exit a one-edge slot
    # before using its available bypass changes would be unjustified.
    count = Counter()
    survivors = Counter()
    nonbare = 0
    for n in range(1, 6):
        vertices = set(range(n))
        all_edges = list(combinations(range(n), 2))
        for mask in range(1 << len(all_edges)):
            g = [set() for _ in range(n)]
            edges = set()
            for bit, (i, j) in enumerate(all_edges):
                if (mask >> bit) & 1:
                    g[i].add(j)
                    g[j].add(i)
                    edges.add((i, j))
            if any(len(g[i] & g[j]) >= 2 for i, j in all_edges):
                continue
            seen = {0}
            for _ in range(n):
                seen.update(set().union(*(g[x] for x in seen)))
            if len(seen) != n:
                continue
            if sum(max(0, 3-len(a)) for a in g) > 4:
                continue
            for k in (1, 2):
                for entry in combinations(range(n), k):
                    for v, w in product(range(n), repeat=2):
                        h = [s.copy() for s in g]
                        for i in entry:
                            h[i].add(n)             # the same x
                        h[v].add(n+1)               # actual left label
                        h[w].add(n+2)               # actual right label
                        if any(len(t) < 3 for t in h):
                            continue
                        if any(len(set().union(*(h[i] for i in S)) - set(S)) < 3
                               for r in range(2, n+1)
                               for S in combinations(range(n), r)):
                            continue
                        count[n, k] += 1
                        routes = list(paths(g, v, w))
                        assert routes
                        used = {tuple(sorted((a, b))) for P in routes
                                for a, b in zip(P, P[1:])}
                        assert used == edges
                        # A nonbare slot of gcd one need not be modeled
                        # here by consecutive prices. Test either exit and
                        # each internal edge on an actual traversal.
                        for edge in [None, None, *edges]:
                            p = next(P for P in routes if edge is None or
                                     any(tuple(sorted((a, b))) == edge
                                         for a, b in zip(P, P[1:])))
                            bare = len(p) + 1
                            menu = [bare - 1 + t for t in (4, 6, 9)]
                            assert gcd(*(t-menu[0] for t in menu)) == 1
                            nonbare += 1
                        if v == w:
                            # Bare exits would double one incidence in fold.
                            continue
                        step = gcd(*(len(P)-len(routes[0]) for P in routes))
                        if step in (1, 2):
                            continue
                        assert n == 2 and set(entry) == vertices
                        assert edges == {(0, 1)}
                        survivors[n, k] += 1
    assert survivors == Counter({(2, 2): 2})
    print("Bare U by (order, entries)", sorted(count.items()))
    print("After bypass and duplicate tests", sorted(survivors.items()))
    print("Nonunit gcd-one bypass slots", nonbare)


def interval_controls():
    # delta = num/den, b minimized for the given a and maximum M.
    # The raised lower endpoint keeps half the excess above a threshold.
    n = 0
    for num, den in ((1, 64), (1, 17), (1, 2), (2, 3)):
        for M in range(1, 1025):
            if M*num < 8*den:
                continue
            for a in range(1, (M*(den-num))//(2*den)+1):
                b = 2*a + (M*num+den-1)//den
                new = max(a, (M*num+8*den-1)//(8*den))
                assert new*8*den >= M*num
                assert b <= M and 2*den*(b-2*new) >= M*num
                n += 1
    print("Retained true-slot intervals", n)


def powers(q):
    return [1 << j for j in range(q.bit_length())]


def is_power(x):
    return x > 0 and x & (x-1) == 0


def placement_controls():
    # A double placement collision on a cycle always detects a real
    # dyadic around one of its two arcs.  Include arm costs one and two.
    tests = 0
    for q in (8, 16, 32, 64):
        costs = powers(q//4)
        for b in range(q, 2*q+5):
            for d, p, r in product(range(1, b), costs, costs):
                at_p = {p % b, (q-p) % b}
                at_r = {(d+r) % b, (d+q-r) % b}
                if at_p & at_r:
                    arcs = (d+p+r, b-d+p+r)
                    assert any(t >= 4 and is_power(t) for t in arcs)
                tests += 1
        # Every ordinary band contributes at least one internal link to
        # an inter-band test.  Two seam losses are allowed.
        for a, b in product(range(q//2, 2*q+1, q//2), repeat=2):
            assert a+b+2 >= q
            assert (2*(a//2+1)-a)+(2*(b//2+1)-b)-2 > 0
    print("Two-image cycle positions", tests)

def connectors():
    # A closed two-track interval. Positive J windows have two independent
    # through matchings, singletons only the one. The arm may start or
    # end at either boundary of the chosen (possibly alternate) route.
    series = 0
    equal = 0
    swaps = 0
    endpoints = [(length, y, x) for length in (0, 1, 2)
                 for y in range(length+1) for x in (0, 1, 2)]

    def J(i):
        return ("J", i)

    for n in range(4):
        for inside in product((0, 1, 2), repeat=n):
            for gaps in product((0, 1), repeat=n+1):
                for left, right in product(endpoints, repeat=2):
                    a, y, x = left
                    b, z, t = right
                    g = (1, 2, 3, 4, 6, 8, 12, 16, 24)[series % 9]
                    q = g & (-g)
                    # Straight A in each guard costs 2, chosen A' differs
                    # by a multiple of g. Distinct arm prices are allowed.
                    A = 2 + g
                    C = 2 + 2*g
                    p, r = (3, 7) if g <= 2 else (q, 2*q)
                    X = [0, 1, A][x]
                    T = [0, 1, C][t]
                    w, w2 = 2+a, 2+b
                    front = X+p+y
                    back = A-X+p+a-y
                    front2 = T+r+z
                    back2 = C-T+r+b-z
                    assert (front+back-w-2*p) % g == 0
                    assert (front2+back2-w2-2*r) % g == 0
                    assert (2*p) % q == (2*r) % q == 0
                    assert max(front, back) <= A+a+p
                    assert max(front2, back2) <= C+b+r

                    graph = {}
                    cost = 0

                    def add(u, v, price):
                        nonlocal cost
                        if price == 0:
                            assert u == v
                            return
                        assert u != v and price > 0
                        assert v not in graph.setdefault(u, set())
                        graph[u].add(v)
                        graph.setdefault(v, set()).add(u)
                        cost += price

                    # Back guard. A position x at the right endpoint
                    # gives a zero A suffix, collapsed before gluing.
                    root = 0 if X == A else "arm-left"
                    add(root, 0, A-X)
                    add(root, J(y), p)
                    add(J(y), J(a), a-y)
                    cursor = a
                    translation = w
                    delta = 0
                    for i in range(n+1):
                        gap = gaps[i]
                        add(2*i, 2*i+1, i+1)
                        add(J(cursor), J(cursor+gap), gap)
                        cursor += gap
                        translation += i+1+gap
                        if i == n:
                            break
                        option = inside[i]
                        size = int(option > 0)
                        inc = g*(1+i)
                        translation += 2+size
                        delta += inc
                        if option == 2:
                            add(2*i+1, J(cursor+size), 2+inc)
                            add(J(cursor), 2*i+2, 1)
                            swaps += 1
                        else:
                            add(2*i+1, 2*i+2, 2+inc)
                            add(J(cursor), J(cursor+size), size)
                        cursor += size

                    # Front guard. The same point on J can be shared by
                    # both guards and all intervening singleton windows.
                    start = 2*n+1
                    target = start if T == 0 else "arm-right"
                    add(start, target, T)
                    add(target, J(cursor+z), r)
                    add(J(cursor), J(cursor+z), z)
                    equal += int(cursor == a)

                    assert all(len(l) == 2 for l in graph.values())
                    seen = {0}
                    stack = [0]
                    while stack:
                        for v in graph[stack.pop()]:
                            if v not in seen:
                                seen.add(v)
                                stack.append(v)
                    assert len(seen) == len(graph)
                    assert cost == translation+back-w+front2+delta
                    series += 1
    print("Physical closures", series, "all-J-point", equal, "interior swaps", swaps)


def residue_controls():
    n = 0
    for g in range(1, 257):
        q = g & -g
        m = g//q
        period = next(h for h in range(1, g+1) if pow(2, h, m) == 1 % m)
        for e in range(15):
            p = 1 << e
            if 2*p % q:
                continue
            assert pow(2, e+1+50*period, g) == 2*p % g
            n += 1
    print("Corrected residue progressions", n)


if __name__ == "__main__":
    bypass_controls()
    interval_controls()
    placement_controls()
    connectors()
    residue_controls()
    print("OK")
