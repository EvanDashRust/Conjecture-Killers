"""Finite checks for TwoLayers.md and Separated.md. Python >=3.10."""
from fractions import Fraction as Q
from itertools import combinations
from math import lcm


def prices(s, owners, a, b):
    """Enumerate simple site paths, including both external contact edges."""
    adj = [set() for _ in range(s + 1)]
    for u, v in [(i, i+1) for i in range(1, s)] + [(0, i) for i in owners]:
        adj[u].add(v)
        adj[v].add(u)

    def visit(word):
        if word[-1] == b:
            yield len(word) + 1
        else:
            for v in adj[word[-1]]:
                if v not in word:
                    yield from visit(word + (v,))
    return set(visit((a,)))


def short():
    for s in range(2, 6):
        counts = [0, 0, 0]
        for size in range(2, s + 1):
            for owners in combinations(range(1, s + 1), size):
                if any(b - a == 2 for a, b in combinations(owners, 2)):
                    continue
                leaves = {1, s}
                b = len(leaves.intersection(owners))
                if s == 4 and b == 2:
                    continue
                possible = [i for i in range(1, s + 1) if i in leaves or i not in owners]
                pairs = {p for p in combinations(possible, 2) if 4 in prices(s, owners, *p)}
                triangle = any(set(combinations(g, 2)) <= pairs for g in combinations(possible, 3))
                score = 2 if triangle else int(bool(pairs))
                assert 2 - b + score - s // 3 >= 1
                counts[b] += 1
        print("length", s, "owner masks by end count", counts)
    for s, owners in ((4, (1, 4)), (8, (1, 4, 5, 8))):
        sites = [i for i in range(1, s + 1) if i in (1, s) or i not in owners]
        print("obstruction", s, [p for p in combinations(sites, 2) if 4 in prices(s, owners, *p)])


def separated():
    words = [("VAAVVAAV", 3, 6), ("DAXVVAAV", 1, 6), ("DAAVVAAV", 3, 6),
             ("DAAVVXAD", 1, 7), ("AAVVAXVD", 2, 5), ("AAAAAVVAXVD", 5, 8)]
    for w, i, j in words:
        assert all(w[a - 1] in "AD" for a in (i, j))
        owners = [p for p, c in enumerate(w, 1) if c in "DV"]
        menu = prices(len(w), owners, i, j)
        assert set(range(5, 9)) <= menu
        print(w, i, j, sorted(menu))
    f = [Q(1)]
    for d in range(1, 201):
        y = (1 + d * (d - 1) * f[-1]) / (d ** 2 + 1)
        assert (3*d+2) <= (2*d*d+6*d+2)*y
        assert y < f[-1]
        f.append(y)
    assert all(f[i]+f[i+2] >= 2*f[i+1] for i in range(199))
    assert all(x >= f[6]+(6-d)*(f[5]-f[6]) for d, x in enumerate(f))
    den = lcm(f[6].denominator, f[5].denominator)
    tau = f[6] / (1 - 2*(f[5]-f[6]))
    assert tau > Q(1, 4)
    print("discrete interpolation denominator", den, "f(6)", den*f[6],
          "difference", den*(f[5]-f[6]), "tau >=", tau)
    for k in range(2, 7):
        assert any(5*k <= n <= 8*k for n in [16, 32])
    for j in range(1, 7):
        for num in range(2**j + 1):
            sums = {0}
            for _ in range(num):
                sums = {a+b for a in sums for b in range(5, 9)}
            for t in range(num//2+1):
                if t > 0:
                    sums = {a+b for a in sums for b in range(5, 9)}
                assert 8*num in sums
    assert not ({32, 64} & set(range(35, 8*7+1)))
    print("mixed expansion sums through 64; ordinary matching obstruction 7 -> 4")


if __name__ == "__main__":
    short()
    separated()
