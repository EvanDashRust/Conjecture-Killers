"""Small exact counts for private ears on one path."""
from itertools import combinations, product
from math import gcd
from collections import Counter


def savings(m, rungs):
    graph = [[] for i in range(m + 1)]
    for a, b, weights in rungs + [(i, i + 1, (1,)) for i in range(m)]:
        graph[a].append((b, weights))
        graph[b].append((a, weights))

    def prices(x, seen):
        if x == m:
            return {0}
        out = set()
        for y, weights in graph[x]:
            if not seen >> y & 1:
                suffix = prices(y, seen | (1 << y))
                out.update(w + t for w in weights for t in suffix)
        return out

    return {m - z for z in prices(0, 1)}


def residue(a, b):
    if max(a) < max(b):
        a, b = b, a
    u = max(a)
    v = max(b)
    assert min(a) == min(b) == 0 and min(u, v) > 0
    s = {x + y for x in a for y in b}
    mod = {x % u for x in s}
    h = {i for i in range(u) if all((j + i) % u in mod for j in mod)}
    assert len(s) >= len(b) + len(mod)
    if all(x % u in h for x in b):
        g = u // len(h)
        assert u % len(h) == 0 and all(x % g == 0 for x in b)
        assert len(s) - 1 >= v // g
        return "one coset"
    assert 2 * (len(s) - 1) >= 2 * (len(a) - 1) + 3 * (len(b) - 1)
    return "growth"


def run():
    cnt = Counter()
    menus = []
    for last in range(1, 7):
        menus.extend({0, last} | {i+1 for i in range(last-1) if bits >> i & 1}
                     for bits in range(1 << (last - 1)))
    for x, y in product(menus, repeat=2):
        cnt["residue " + residue(x, y)] += 1
    for m in range(4, 10):
        # The path uses 0..m. Test all distinct-start families of size <=3.
        for kind, p in (("fixed", 1), ("fixed", 2), ("fixed", 4), ("mixed", 0)):
            possible = []
            for i in range(m):
                for j in range(i + 2, m + 1):
                    if p:
                        if j - i > p:
                            possible.append((i, j, (p,)))
                    else:
                        for a in (2, 4):
                            if j - i >= 2*a and a + 1 <= j - i:
                                possible.append((i, j, (a, a+1)))
            for count in range(1, 4):
                for family in combinations(possible, count):
                    if len({a for a, b, u in family}) != count:
                        continue
                    k = savings(m, list(family))
                    if min(k) < 0:
                        cnt["longer path"] += 1
                        continue
                    cnt[kind] += 1
                    assert len(k) > 1
                    if p:
                        assert count * gcd(*k) <= 512 * max(k)
                    else:
                        assert gcd(*k) == 1 and count <= 12 * max(k)
                    cut = family[(count-1)//2][0]
                    left = [f for f in family if f[1] <= cut]
                    right = [f for f in family if f[0] > cut]
                    a, b = savings(m, left), savings(m, right)
                    assert {x + y for x in a for y in b} <= k
                    if len(a) > 1 and len(b) > 1:
                        cnt["cut " + residue(a, b)] += 1
    for key in sorted(cnt):
        print(key, cnt[key])


if __name__ == "__main__":
    run()
