"""Exhaustive controls for suppressing a four-port center. Standard library."""
from collections import Counter
from itertools import combinations


def dyadic(k):
    return k >= 4 and k & (k-1) == 0


def edgeset(n):
    return {i: set() for i in range(n)}


def add_edge(g, x, y):
    assert x != y and x in g and y in g and y not in g[x]
    g[x].add(y)
    g[y].add(x)


def path(g, x, y, cost):
    for _ in range(cost - 1):
        v = len(g)
        g[v] = set()
        add_edge(g, x, v)
        x = v
    add_edge(g, x, y)


def cycles(g):
    """Count each simple cycle once, with the least vertex first."""
    hist = Counter()
    for root in g:
        stack = [(root, (root,))]
        while stack:
            x, walk = stack.pop()
            for y in g[x]:
                if y == root and len(walk) >= 3 and walk[1] < walk[-1]:
                    hist[len(walk)] += 1
                elif y > root and y not in walk:
                    stack.append((y, walk + (y,)))
    return hist


def check(target):
    m = 2 * (target - 2)
    ports = [0, 2, 4, target]
    rim = [(i, (i+1) % m) for i in range(m)]
    g = edgeset(m+1)
    for x, y in rim:
        path(g, x, y, 4)
    for i in ports:
        path(g, m, i, 2)
    hist = cycles(g)
    expected = Counter([4*m])
    for i, j in combinations(ports, 2):
        expected[4*(j-i+1)] += 1
        expected[4*(m-j+i+1)] += 1
    assert hist == expected and sum(hist.values()) == 13
    assert all(not dyadic(k) for k in hist)
    print("D", target, "rim", m, "ports", ports, "physical", sorted(hist.items()))

    def projected(links):
        p = edgeset(m)
        for x, y in rim + links:
            add_edge(p, x, y)
        return cycles(p)

    for ij in combinations(ports, 2):
        h = projected([ij])
        assert sum(h.values()) == 3 and all(not dyadic(k) for k in h)
    for j in ports[1:]:
        a, b = [i for i in ports[1:] if i != j]
        pairs = [(0, j), (a, b)]
        h = projected(pairs)
        assert h[target] > 0
        print("  matching", pairs, "projected dyadics",
              sorted((k, h[k]) for k in h if dyadic(k)))


if __name__ == "__main__":
    for d in (8, 16, 32, 64):
        check(d)
    print("All controls passed.")
