"""Local controls for two_step_return.md and two_role_projection.md.
Run with Python 3.10+ and assertions enabled. No third-party dependencies.
"""

from collections import Counter
from itertools import combinations, product
from random import Random


def items(mask):
    while mask:
        x = mask & -mask
        yield x.bit_length() - 1
        mask -= x


def reach(g, source, allowed):
    todo = 1 << source
    seen = 0
    while todo:
        bit = todo & -todo
        seen |= bit
        todo = (todo | g[bit.bit_length() - 1]) & allowed & ~seen
    return seen


def paths(g, x, y, allowed):
    def walk(p, used):
        if p[-1] == y:
            yield p
            return
        for v in items(g[p[-1]] & allowed & ~used):
            yield from walk(p + (v,), used | 1 << v)

    yield from walk((x,), 1 << x)


def core(g, ps):
    h = [0] * len(g)
    L = set()
    for p in ps:
        L.add(len(p) - 1)
        for x, y in zip(p, p[1:]):
            h[x] |= 1 << y
            h[y] |= 1 << x
    return h, L


def full_neighbors(g, U):
    for v in items(U):
        remaining = U ^ (1 << v)
        while remaining:
            x = remaining & -remaining
            cc = reach(g, x.bit_length() - 1, remaining)
            if not any(g[y] & ~U for y in items(cc)):
                return False
            remaining ^= cc
    return True


def check_pole(g, N, s, z):
    assert s != z
    assert reach(g, s, N) == N
    assert (g[s] & N) and (g[z] & N)
    others = list(items(N & ~(1 << s | 1 << z)))
    assert min([(g[i] & N).bit_count() for i in others] + [2]) >= 2
    assert sum((g[i] & N).bit_count() == 2 for i in others) <= 1
    if min(len(p) - 1 for p in paths(g, s, z, N)) <= 4:
        return
    j = 0
    while min((g[s] & N).bit_count(), (g[z] & N).bit_count()) == 1:
        if (g[z] & N).bit_count() == 1:
            s, z = z, s
        N ^= 1 << s
        s = next(items(g[s] & N))
        j += 1
        assert s != z and j <= 3
    assert min((g[i] & N).bit_count() for i in items(N)) >= 2
    assert sum((g[i] & N).bit_count() == 2 for i in items(N & ~(1 << s | 1 << z))) <= 1


def donor_test(g, C, s, z):
    # At a selected component C only keep contact edges going into C.
    H = g[:]
    H[s] &= C
    H[z] &= C
    check_pole(H, C | 1 << s | 1 << z, s, z)


def test(g, r, strict, stats):
    U = (1 << r) - 1
    x, y, z = r, r + 1, r + 2
    F = (1 << (r + 3)) - 1
    assert g[x] & g[y] & 1
    if not full_neighbors(g, U):
        return
    if strict and any(g[i].bit_count() < 3 for i in range(r)):
        return
    # Every edge can be used on an x-y return or from 0 to z.
    K, prices = core(g, paths(g, x, y, F & ~(1 << z)))
    A, _ = core(g, paths(g, 0, z, U | (1 << z)))
    assert all(K[i] | A[i] == g[i] for i in range(r + 3))
    assert 2 in prices
    # Every internal core site is accessible off both tips.
    p = max(prices)
    for i in range(r):
        if K[i]:
            assert min(len(q) - 1 for q in paths(K, 0, i, U)) <= 2 * p
    stats["fold"] += 1
    if g[z] & 1:
        stats["direct"] += 1
    left = U ^ 1
    while left:
        start = (left & -left).bit_length() - 1
        C = reach(g, start, left)
        left ^= C
        assert g[0] & C
        cs = [j for j in (x, y) if g[j] & C]
        if not cs:
            stats["none"] += 1
            if strict:
                donor_test(g, C, 0, z)
        elif len(cs) == 1:
            a = cs[0]
            if (g[a] & C).bit_count() == 1:
                stats["one"] += 1
                if strict:
                    donor_test(g, C, 0, z)
            else:
                stats["many"] += 1
                B, Q = core(g, paths(g, 0, a, C | 1 | (1 << a)))
                assert B[a].bit_count() >= 3 and B[0].bit_count() >= 2
                assert all(i + 1 in prices for i in Q)
                if strict:
                    assert sum(B[i].bit_count() == 2 for i in items(C)) <= 2
                    assert any(abs(s - t) in (1, 2) for s, t in combinations(Q, 2))
        else:
            corepaths = list(paths(g, x, y, C | (1 << x) | (1 << y)))
            J, _ = core(g, corepaths)
            for v in items(C & g[0]):
                if J[v]:
                    stats["signed"] += 1
                    q = next(p for p in corepaths if v in p)
                    i = q.index(v)
                    j = len(q) - 1 - i
                    assert {2, i + 2, j + 2, i + j} <= prices
                    assert (i + 2) - 2 + (j + 2) - (i + j) == 2
                else:
                    stats["joint"] += 1
                    other = sum(1 << t for t in items(C) if not J[t])
                    L = reach(g, v, other)
                    roots = [t for t in items(C) if J[t] and g[t] & L]
                    assert len(roots) == 1 and not (g[x] | g[y]) & L
                    if strict:
                        t = roots[0]
                        N = L | 1 | (1 << z)
                        if (g[t] & L).bit_count() >= 2:
                            N |= 1 << t
                        H = g[:]
                        # Keep the edges touching L, no edges among contacts.
                        for u in items(N & ~L):
                            H[u] &= L
                        check_pole(H, N, 0, z)


def enumerate_folds(strict):
    # Interior sites are 0,...,r-1, center 0. Tips x,y both meet 0.
    # Relaxed row tests incidence geometry alone. For strict folds
    # require full interior degree, no 4- or 8-cycle, and all
    # nonempty interior sets with no z neighbor to have at least three exits.
    stats = Counter()
    for r in range(1, 7 if strict else 5):
        pairs = list(combinations(range(r), 2))
        for code in range(1 << len(pairs)):
            G = [0] * r
            for j in items(code):
                v, w = pairs[j]
                G[v] |= 1 << w
                G[w] |= 1 << v
            if reach(G, 0, (1 << r) - 1) != (1 << r) - 1:
                continue
            if strict and any((a & b).bit_count() >= 2 for a, b in combinations(G, 2)):
                continue
            A = [
                s
                for s in range(1, 1 << r)
                if not strict or all((s & y).bit_count() < 2 for y in G)
            ]
            B = [s for s in A if s & 1]
            for x, y, z in product(B, B, A):
                if strict and (
                    (x & y) != 1 or max((x & z).bit_count(), (y & z).bit_count()) >= 2
                ):
                    continue
                g = G + [x, y, z]
                for i, S in enumerate((x, y, z), r):
                    for t in items(S):
                        g[t] |= 1 << i
                if strict:
                    if any(g[i].bit_count() < 3 for i in range(r)):
                        continue
                    other = ((1 << r) - 1) & ~z
                    bad = False
                    S = other
                    while S:
                        adj = 0
                        for i in items(S):
                            adj |= g[i]
                        if (adj & ~S).bit_count() < 3:
                            bad = True
                            break
                        S = (S - 1) & other
                    if bad:
                        continue
                    if len(g) >= 8 and any(
                        len(p) == 7
                        for u in range(len(g) - 7)
                        for s, t in combinations(items(g[u]), 2)
                        for p in paths(g, s, t, ((1 << len(g)) - 1) & ~((2 << u) - 1))
                        if s > u and t > u
                    ):
                        continue
                test(g, r, strict, stats)
    print("strict folds" if strict else "relaxed geometry", sorted(stats.items()))


def packets():
    rng = Random(182037)
    B = 120
    menus = []
    for i, j in product(range(1, 60), repeat=2):
        pr = {2, i + j, i + 2, j + 2}
        if all(abs(v - u) > 2 for u, v in combinations(pr, 2)) and len(pr) == 4:
            menus.append(pr)
    assert menus
    # Exact option sums with a central step-two run on a packet.
    for _ in range(100):
        chosen = rng.choices(menus, k=160)
        bits = 1
        for pr in chosen:
            tmp = 0
            for v in pr:
                tmp |= bits << v
            bits = tmp
        witness = bits
        for j in range(1, 41):
            witness &= bits >> (2 * j)
        assert witness and max(map(max, chosen)) <= B
    print("signed menus with no individual step", len(menus), "packet checks", 100)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Use assertions")
    enumerate_folds(False)
    enumerate_folds(True)
    packets()
