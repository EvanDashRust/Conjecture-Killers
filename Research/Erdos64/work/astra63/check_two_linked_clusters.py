"""Local enumeration of the node-separation arguments.

The controls use graph cuts and direct path packings. They do not certify
the asymptotic constants, extraction, or the terminal-path theorem.
"""
from collections import Counter
from itertools import combinations, product
from random import Random


def weak(a, T, c):
    n = len(a)
    for P, Q, z in separations(a):
        if min((P & T).bit_count(), (Q & T).bit_count()) > c*z:
            return False
    return True


def separations(a):
    n = len(a)
    V = (1 << n)-1
    for lab in product((0, 1, 2), repeat=n):
        p = sum(1 << j for j in range(n) if lab[j] == 1)
        q = sum(1 << j for j in range(n) if lab[j] == 2)
        if any(a[j] & p for j in range(n) if q >> j & 1):
            continue
        yield V ^ q, V ^ p, n-p.bit_count()-q.bit_count()


def corners_and_thinning(C):
    # Only four sites suffice to test every local position of the two
    # open sides and the separator against deletion of any one edge.
    n = 4
    V = (1 << n)-1
    edges = tuple(combinations(range(n), 2))
    for code in range(1 << len(edges)):
        a = [0]*n
        for j, (u, v) in enumerate(edges):
            if code >> j & 1:
                a[u] |= 1 << v
                a[v] |= 1 << u
        sep = set(separations(a))
        for P, Q, z in sep:
            for A, B, w in sep:
                r = ((P | A) & Q & B).bit_count()
                s = (P & A & (Q | B)).bit_count()
                assert (P | A, Q & B, r) in sep
                assert (P & A, Q | B, s) in sep
                assert r+s == z+w
                C["corner_pairs"] += 1
        for x, y in edges:
            if a[x] >> y & 1 == 0:
                continue
            b = a.copy()
            b[x] ^= 1 << y
            b[y] ^= 1 << x
            for P, Q, z in separations(b):
                if (P, Q, z) in sep:
                    continue
                if P >> x & 1:
                    u, v = x, y
                else:
                    u, v = y, x
                assert (P, Q | 1 << u, z+1) in sep
                assert (P | 1 << v, Q, z+1) in sep
                C["restored_edge"] += 1
        # Tight sides and their joins for an actual selected subset.
        for subset in range(1, V+1):
            small = [(P, Q, z) for P, Q, z in sep
                     if (P & subset).bit_count()*2 < subset.bit_count()]
            for U in range(1, V+1):
                if U & ~subset or any((U & P).bit_count() > z for P,Q,z in small):
                    continue
                tight = [(P, Q) for P, Q, z in small if (U & P).bit_count() == z]
                for P, Q in tight:
                    for A, B in tight:
                        if ((P | A) & subset).bit_count()*2 >= subset.bit_count():
                            continue
                        assert (P | A, Q & B) in tight
                        C["tight_unions"] += 1


def budget_tests(C):
    # Pruning constants and balanced inheritance, including endpoints on
    # both separators, sampled at sizes large compared with fixed d.
    rng = Random(640003)
    for _ in range(25000):
        d = rng.randrange(1, 100)
        g = rng.randrange(1000*d, 100000*d)
        f = 1+(g+d)//98
        assert g/4-d-2*(g+d)/98-1 > g/5
        assert f < g/10
        z = rng.randrange(0, g//10+1)
        Z = rng.randrange(z+1)
        A = rng.randrange((g-Z+1)//2, g-Z-(g+4)//5+1)
        B = g-A-Z
        assert A >= B >= g/5
        assert .45*g <= A <= A+z <= .9*g + 1e-6
        w = rng.randrange(0, g//100+1)
        Q = (A-w+1)//2
        assert Q >= g/5
        CQ = rng.randrange(max(0, z-w), z+1)
        CP = rng.randrange(0, z-CQ+1)
        assert CP <= w
        h = rng.randrange(1, 1000)
        assert 2*h*w+CP+w <= (2*h+2)*w
        C["boundary_budgets"] += 1


def four_way_obstruction(C):
    # For every five-vertex base and choice of T at separation bound one
    # or two, retain only edge-minimal cases. Test the stronger corner
    # conclusion: in a first side M, disjoint from T and carrying a
    # majority of marked sites, a minimal such M with an internal edge
    # always admits two proper subcorners of no higher separating order
    # covering M (using closed sides).
    n = 5
    V = (1 << n)-1
    edges = tuple(combinations(range(n), 2))
    allsep = []
    for code in range(1 << len(edges)):
        a = [0]*n
        for j, (u, v) in enumerate(edges):
            if code >> j & 1:
                a[u] |= 1 << v
                a[v] |= 1 << u
        allsep.append(set(separations(a)))
    for code in range(1, 1 << len(edges)):
        sep = allsep[code]
        used = [j for j in range(len(edges)) if code >> j & 1]
        for T in range(1, V+1):
            for c in (1, 2):
                def violates(P, Q, z):
                    return min((P & T).bit_count(), (Q & T).bit_count()) > c*z
                if any(violates(*S) for S in sep):
                    continue
                witnesses = {}
                for j in used:
                    witness = next((S for S in allsep[code ^ (1 << j)]-sep
                                    if violates(*S)), None)
                    if witness is None:
                        break
                    witnesses[j] = witness
                if len(witnesses) != len(used):
                    continue
                C["minimal_bases"] += 1
                for A, B, w in sep:
                    if T & ~B:
                        continue
                    M = A & ~B
                    for j, (P, Q, z) in witnesses.items():
                        x, y = edges[j]
                        if M >> x & 1 == 0 or M >> y & 1 == 0:
                            continue
                        if Q >> x & 1:
                            P, Q = Q, P
                        for U, W, v in ((P, Q, x), (Q, P, y)):
                            left = A & U
                            right = B | W | 1 << v
                            cut = (left & right).bit_count()
                            assert (left, right, cut) in sep
                            assert cut <= w and left & ~right != M
                            C["strict_subcorners"] += 1


if __name__ == "__main__":
    C = Counter()
    corners_and_thinning(C)
    budget_tests(C)
    four_way_obstruction(C)
    for key, value in sorted(C.items()):
        print(key, value)
