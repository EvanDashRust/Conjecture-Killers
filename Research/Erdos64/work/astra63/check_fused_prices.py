"""Check the four fused-region price sets and small cycle arithmetic."""
from itertools import combinations


def plus(s, t):
    return {x+y for x in s for y in t}


def hit(s):
    return any(x >= 4 and x & (x-1) == 0 for x in s)


edges = [(0, 1), (1, 2), (2, 3), (3, 4), (4, 0), (5, 6),
         (6, 7), (7, 5), (0, 5), (2, 6)]
g = [set() for _ in range(8)]
for x, y in edges:
    g[x].add(y)
    g[y].add(x)


def lengths(start, end):
    def dfs(path):
        if path[-1] == end:
            yield len(path)-1
            return
        for w in g[path[-1]]:
            if w not in path:
                yield from dfs(path + (w,))
    return set(dfs((start,)))


G = {1, 4, 5, 6}
E = {2, 3, 5, 6, 7}
M = {3, 4, 6, 7}
R = {3, 4, 5, 6, 7}
expected = {(1, 3): E, (1, 4): E, (1, 7): M,
            (3, 4): G, (3, 7): R, (4, 7): R}
for x, y in combinations((1, 3, 4, 7), 2):
    found = lengths(x, y)
    assert found == expected[x, y]
    print(x, y, sorted(found))

assert 16 in plus(plus(G, G), {4, 5})  # Two G and one triangle, three seams.
for h in range(3, 10):
    powers = {2**i for i in range(2, 7)}
    # One expanded triangle and all other turns consecutive.
    sites = {2*h + 3*i+j for i in range(h) for j in range(2)}
    assert hit(sites) == (h in (4, 5, 6, 7, 8))
    print("one triangle", h, "hits", sorted(sites & powers))

for h in range(3, 64):
    for b in (0, 1, 2, 3):
        sites = {2*h+b+3*i+j for i in range(h-b+1) for j in range(b+1)}
        if b == 2 or b == 3 and h >= 4 or b == 1 and h in (3, 4, 6, 7):
            assert hit(sites)
    pure = {3*i for i in range(h)}
    assert hit(plus(plus(pure, {2*h-1}), G))
    assert hit(plus(plus(pure, {2*h-1}), E))
    for a, b in ((0, 1), (1, 0)):
        pure = {3*i for i in range(h-1)}
        special = {2*h-1+b, 2*h+b}
        prices = plus(plus(pure, special), G)
        assert hit(prices) == (b == 1 or h >= 4)
print("Small and one-special-site controls passed.")
