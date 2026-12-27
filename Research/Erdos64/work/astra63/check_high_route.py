"""Small exhaustive and seeded checks for high_route_access.md, Python 3.10+.

Only the finite separator comparison is tested, not cycle avoidance.
"""

from itertools import combinations
from random import Random
from collections import Counter


def subsets(S):
    T = S
    while True:
        yield T
        if not T:
            break
        T = (T - 1) & S


def vertices(S):
    while S:
        b = S & -S
        yield b.bit_length() - 1
        S ^= b


def boundary(G, T):
    seen = 0
    for i in vertices(T):
        seen |= G[i]
    return seen & ~T


def reach(G, X, S):
    T = S & X
    while more := boundary(G, T) & X:
        T |= more
    return T


def cut(G, X, A, B, reused=False):
    free = X & ~B if reused else X
    best = A.bit_count()
    for T in subsets(free):
        if T.bit_count() >= best:
            continue
        if not reach(G, X ^ T, A) & B:
            best = T.bit_count()
    return best


def check(G, A, C, stats):
    V = (1 << len(G)) - 1
    R = reach(G, V ^ C, A)

    # Direct path union for the return core (no flow oracle).
    D = A
    def extend(v, seen):
        nonlocal D
        for j in vertices(G[v] & R & ~seen):
            b = 1 << j
            if b & A:
                D |= seen
            else:
                extend(j, seen | b)
    for i in vertices(A):
        extend(i, 1 << i)

    # Disjoint off-core components and their joints.
    U, joints = R ^ D, 0
    while U:
        comp = reach(G, U, U & -U)
        out = boundary(G, comp)
        assert (out & D).bit_count() == 1 and out & C
        joints |= out & D
        U ^= comp

    # Inclusion-maximal open slots.
    slots, poles, occupied = [], 0, 0
    for T in subsets(D ^ A):
        if not T:
            continue
        nb = boundary(G, T) & D
        assert nb.bit_count() >= 2
        if nb.bit_count() != 2 or any(not T & ~S for S in slots):
            continue
        assert not T & (occupied | poles) and not nb & occupied
        U = T
        while U:
            comp = reach(G, U, U & -U)
            assert boundary(G, comp) & D == nb
            assert (comp & joints) or (boundary(G, comp) & C)
            U ^= comp
        slots.append(T)
        occupied |= T
        poles |= nb

    mu = cut(G, V, A, C, True)
    distinct = cut(G, V, A, C)
    joint = cut(G, D, A, joints)
    both = cut(G, D, A, joints | poles)
    assert joint <= mu and both <= 4 * mu
    stats["cuts"] += 1
    stats["with slots"] += int(bool(poles))
    stats["with one-joint parts"] += int(bool(joints))
    stats["with both"] += int(bool(joints and poles))
    stats["reuse strictly larger"] += int(mu > distinct)
    stats["four times distinct fails"] += int(both > 4*distinct)


def graph(n, E):
    G = [0] * n
    for a, b in E:
        G[a] |= 1 << b
        G[b] |= 1 << a
    if min(map(int.bit_count, G)) < 3:
        return None
    for i, j in combinations(range(n), 2):
        S = ((1 << n) - 1) ^ (1 << i) ^ (1 << j)
        if reach(G, S, S & -S) != S:
            return None
    return G


def run():
    stats = Counter()
    n = 6
    E = list(combinations(range(n), 2))
    for mask in range(1 << len(E)):
        G = graph(n, (E[i] for i in vertices(mask)))
        if G is not None:
            stats["labelled 3-connected graphs of order 6"] += 1
            check(G, 7, 8, stats)
            check(G, 7, 24, stats)
    rng = Random(6416541)
    for n in (8, 9, 10, 11):
        done = 0
        for _ in range(10000):
            G = graph(n, (e for e in combinations(range(n), 2)
                          if rng.randrange(n) < 4))
            if G is not None:
                check(G, 7, 24, stats)
                check(G, 7, 56, stats)
                done += 1
                if done == 150:
                    break
        assert done == 150
    # A wheel minus its hub leaves a cycle. Every chosen start is
    # a pole of a gap, but removing the hub cuts ordinary linkage.
    n = 13
    G = graph(n, [(i, (i+1) % 12) for i in range(12)] +
                 [(i, 12) for i in range(12)])
    A = sum(1 << i for i in range(0, 12, 2))
    check(G, A, 1 << 12, stats)
    assert stats["four times distinct fails"] >= 1
    for key in sorted(stats):
        print(key, stats[key])


if __name__ == "__main__":
    run()
