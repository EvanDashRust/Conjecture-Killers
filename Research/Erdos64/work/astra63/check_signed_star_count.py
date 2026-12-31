"""Finite checks of the clipped interval sweep and star arithmetic."""
from random import Random
from itertools import combinations, product
from math import gcd

rng = Random(641231)


def cover(n, E):
    out = set()
    batches = [[], [], []]
    pivots = [[], []]
    neighbors = [[] for _ in range(n)]
    for a, b in E:
        neighbors[a].append(b)
    l = 0
    while l < n:
        if not neighbors[l]:
            pivots[0].append(l)
            l += 1
            continue
        p = l
        pivots[0].append(p)
        step = 0
        while True:
            b, a = max(((b, a) for a in range(l, p+1)
                         for b in neighbors[a] if b > p), default=(-1, -1))
            if b < 0:
                break
            batches[step % 3].append((a, b))
            out.update(range(p+1, b))
            step += 1
            pivots[step % 2].append(b)
            p = b
        l = p+1
    assert out | set(pivots[0]+pivots[1]) == set(range(n))
    for L in pivots:
        assert all((a, b) not in E for a, b in combinations(L, 2))
    for L in batches:
        for I, J in combinations(L, 2):
            assert I[1] < J[0]
            assert not any((a, b) in E for a, b in product(I, J))


def intervals(n):
    pairs = list(combinations(range(n), 2))
    for mask in range(1 << len(pairs)):
        cover(n, {pair for k, pair in enumerate(pairs) if mask >> k & 1})
    print("all conflict graphs on", n, "ordered indices", 1 << len(pairs))


def trials():
    for t in range(2500):
        n = rng.randrange(7, 65)
        p = rng.uniform(.005, .40)
        cover(n, {(a, b) for a, b in combinations(range(n), 2)
                  if rng.random() < p})
    print("larger random conflict graphs", 2500)


def stars():
    nontrivial = 0
    for _ in range(9000):
        x = sorted(rng.sample(range(100), 7))
        p = []
        for i in range(7):
            u = rng.randint(1, 50)
            while any(abs(u-p[j]) == x[i]-x[j] for j in range(i)):
                u = rng.randint(1, 50)
            p.append(u)

        def s(i, j):
            return x[j]-x[i]-p[i]-p[j]

        all_s = [s(i, j) for i, j in combinations(range(7), 2)]
        nontrivial += 0 in all_s
        g = gcd(*all_s)
        assert g > 0
        assert all((2*p[i]) % g == 0 for i in range(1, 6))
        assert all(2*(x[j]-x[i]) >= g for i, j in combinations(range(1, 6), 2))
        assert any(all(s(i, j) for i, j in combinations(t, 2))
                   for t in combinations(range(1, 6), 3))
        for a, b, c, d in combinations(range(7), 4):
            assert s(a, d)+s(b, c)-s(a, b)-s(c, d) == 2*(x[c]-x[b])
    print("seven-leaf stars", 9000, "including exact pairs", nontrivial)


if __name__ == "__main__":
    intervals(6)
    trials()
    stars()
