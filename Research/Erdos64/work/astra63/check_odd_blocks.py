"""Finite controls for the odd-part reductions. Python 3 with assertions."""
from collections import Counter
from itertools import combinations, product
from math import gcd

from check_projected_turns import add, cycle, extra, spectrum


def circle_check():
    counts = Counter()

    def feasible(D, L, O, marked):
        # Coordinates of p,q are 0,L in order on C_(2D).
        A = {r for r in marked if r not in {0, L}}
        dp = {x: abs(2*D - 2*x) for x in A}
        dq = {x: abs(2*D - 2*abs(x-L)) for x in A}
        return all(gcd(O, dq[i], dp[j]) > 1 for i in A for j in A)

    for D in range(3, 61):
        for L in range(1, 2*D):
            if L == D:
                continue
            for O in range(3, abs(L - D)+1, 2):
                if (D-L) % O:
                    continue
                counts["oriented_arcs"] += 1
                for i in range(1, L):
                    mark = {i, (i+D) % (2*D)}
                    if min(i, L-i) <= 2:
                        counts["near_pole"] += 1
                        assert not feasible(D, L, O, mark)
                    if not feasible(D, L, O, mark):
                        continue
                    counts["admissible_position_pairs"] += 1
                    for j in range(i+1, min(L, i+3)):
                        counts["near_pair"] += 1
                        M = mark | {j, (j+D) % (2*D)}
                        assert not feasible(D, L, O, M)
    print("Principal circle", dict(sorted(counts.items())))

    # Without the mate implication, the directed test alone can miss adjacent sites.
    O = 3*5*7*11
    i = next(k for k in range(1, O) if k % 15 == 0 and (k+1) % 77 == 0)
    d = next(k for k in range(1, O) if k % 21 == 0 and (k-1) % 55 == 0)
    L = 2*O + i + d
    D = L-O
    assert feasible(D, L, O, {i, i+1})
    assert not feasible(D, L, O, {i, i+1, i+D, i+1+D})
    print("Directed test alone permits adjacent sites", i, i+1, "on arc", L,
          "of circle", 2*D, "with odd part", O)


def constructions():
    number = 0
    for h in range(2, 11):
        for t in range(1, 10):
            # Two length-h arms of H and an exterior a,b path.
            a = []
            C = cycle(a, 2*h)
            u, v = C[0], C[h]
            tail = u
            for _ in range(t-1):
                end = extra(a)
                add(a, tail, end)
                tail = end
            add(a, tail, v)
            for i in range(1, h):
                for j in range(1, h):
                    p, q = C[i], C[-j]
                    got = spectrum(a, p, q)
                    expected = {i+j, 2*h-i-j, i+t+h-j, j+t+h-i}
                    assert got == expected
                    if i == j and 2*i == h:
                        assert got == {h, h+t}
                    number += 1
    print("Different alternatives, literal simple path spectra", number)


def small_chains():
    # A nonempty paid interval at small two-part has one or two interior sites
    # unless it is an edge. Under full spacing only the two-site case matters.
    good = []
    for k in range(1, 8):
        for parts in product(("DD", "WD", "DW"), repeat=k):
            if any(s == "WD" for s in parts[:-1]) or any(s == "DW" for s in parts[1:]):
                continue  # a W faces a further length-three interval
            word = "U".join(parts)
            if any(word[i] == word[i+2] == "D" for i in range(len(word)-2)):
                continue
            good.append((3*k, word))
            assert k <= 3
            if k > 1:
                assert word[0] == word[-1] == "D"
    print("Small chains with all gaps three", good)


def budget():
    for Q in (16, 32, 64, 128, 256, 512, 1024):
        # Upper lengths for positive excess using the complete series estimate.
        b = {e: e+2+((e+1)//2)*(Q//2-2) for e in range(1, 5)}
        assert b[1] == Q//2+1 and b[2] == Q//2+2
        assert all(b[e] <= e*(Q//2+1) for e in b)
        # At most two exterior W losses. All remaining intervals have e >= 1.
        best_zero = best_two = 0
        for losses in range(3):
            for n in range(5):
                for e in product(range(1, 5), repeat=n):
                    if sum(e) - losses > 2:
                        continue
                    length = 3*losses + sum(b[j] for j in e)
                    best_two = max(best_two, length)
                    if sum(e) <= losses:
                        best_zero = max(best_zero, length)
                        if 2*length >= 3*Q:
                            assert (Q, length, losses, e) == (16, 24, 2, (1, 1))
        assert best_two < 3*Q
        assert best_zero <= 3*Q//2
        print("Q", Q, "maximum length at E <= 0, E <= 2", best_zero, best_two)
    for circum in (72, 96, 120):
        for i in range(circum):
            for p, q in product((1, 2, 4), repeat=2):
                a = {(i+p) % circum, (i-p+16) % circum}
                b = {(i+7+q) % circum, (i+7-q+16) % circum}
                assert a != b
    print("Seven-step move in the saturated Q=16 case verified")


def cycles(a):
    result = Counter()
    for root in range(len(a)):
        stack = [(root,)]
        while stack:
            p = stack.pop()
            nbrs = a[p[-1]]
            if len(p) >= 3 and (nbrs >> root) & 1 and p[1] < p[-1]:
                result[len(p)] += 1
            for j in range(root+1, len(a)):
                if (nbrs >> j) & 1 and j not in p:
                    stack.append(p+(j,))
    return result


def ordinary(a, x, y, leads):
    # A mock ordinary two-pole K4 minus the pole edge. Its internal cycles
    # are irrelevant. The test checks equality of *all* cycle multiplicities.
    u, v = x, y
    if leads >= 1:
        u = extra(a)
        add(a, x, u)
    if leads >= 2:
        v = extra(a)
        add(a, v, y)
    r, s = extra(a), extra(a)
    for i, j in ((u, r), (u, s), (v, r), (v, s), (r, s)):
        add(a, i, j)


def attach(a, x, y, typ):
    if typ == "D":
        add(a, x, y)
    else:
        ordinary(a, x, y, int(typ))


def comparison_piece(a, t, z):
    end = extra(a)
    for _ in range(2):
        i, j = extra(a), extra(a)
        for r, s in ((t, i), (i, j), (j, end), (i, z), (j, z)):
            add(a, r, s)


def physical(distance, W, btype, dtype):
    a = [0] * (4+distance)
    z = len(a)-1
    # 0 = W base, 1 = b, 2 = unused cut c, 2+distance = t
    for i in range(2+distance):
        add(a, i, i+1)
    ordinary(a, 0, z, W)
    attach(a, 1, z, btype)
    if distance == 2:
        attach(a, 3, z, dtype)
    comparison_piece(a, 2+distance, z)
    return a


def comparison(distance, W, btype, dtype):
    a = [0] * (2 if distance < 2 else 4)
    ordinary(a, 0, 1, W+1)
    attach(a, 0, 1, btype)
    if distance == 2:
        add(a, 0, 2)
        add(a, 1, 3)
        attach(a, 2, 3, dtype)
        left, right = 2, 3
    else:
        left, right = 0, 1
    t = extra(a)
    add(a, t, left)
    z = right
    if distance == 1:
        z = extra(a)
        add(a, right, z)
    comparison_piece(a, t, z)
    return a


def tree_prices():
    tested = 0
    for d in range(3):
        for w, b, t in product((0, 1), ("D", 0, 1, 2), ("D", 0, 1, 2) if d == 2 else (None,)):
            a = physical(d, w, b, t)
            f = comparison(d, w, b, t)
            assert min(mask.bit_count() for mask in f) == 2
            assert sum(mask.bit_count() == 2 for mask in f) == 1
            assert cycles(a) == cycles(f)
            tested += 1
    print("W facing a parallel piece, cycle histograms and degrees", tested)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("run with assertions enabled")
    circle_check()
    constructions()
    small_chains()
    budget()
    tree_prices()
