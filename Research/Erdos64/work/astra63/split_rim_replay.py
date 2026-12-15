"""Build physical returns on one rim and verify the two and four cut exchanges."""

from itertools import combinations, permutations


def arc(start, stop, n):
    result = []
    at = start
    while at != stop:
        nxt = (at + 1) % n
        result.append(frozenset((at, nxt)))
        at = nxt
    return result


def check(n, xs, ys, partner, removed, expected):
    adjacency = {}

    def add(a, b):
        adjacency.setdefault(a, set()).add(b)
        adjacency.setdefault(b, set()).add(a)

    for i in range(n):
        j = (i + 1) % n
        if frozenset((i, j)) not in removed:
            add(i, j)
    prices = []
    for k, j in enumerate(partner):
        price = 2 + (xs[k] + ys[j]) % 4
        prices.append(price)
        path = [xs[k], *[(k, t) for t in range(1, price)], ys[j]]
        for a, b in zip(path, path[1:]):
            add(a, b)
    assert all(len(N) == 2 for N in adjacency.values())
    unused = set(adjacency)
    components = []
    while unused:
        start = next(iter(unused))
        prev, at = None, start
        transits = set()
        size = 0
        while at in unused:
            unused.remove(at)
            if isinstance(at, tuple):
                transits.add(at[0])
            prev, at = at, next(v for v in adjacency[at] if v != prev)
            size += 1
        assert at == start
        components.append((tuple(sorted(transits)), size))
    assert sorted(components) == sorted(expected(prices))
    assert sum(size for _, size in components) == n - len(removed) + sum(prices)


def replay(n, width):
    first, second = range(width), range(n // 2, n // 2 + width)
    pairs = four = 0
    for xs in combinations(first, 2):
        for ys in combinations(second, 2):
            a, b = xs
            c, d = ys
            removed = set(arc(a, b, n) + arc(c, d, n))
            for perm in permutations(range(2)):
                if perm == (1, 0):
                    expected = lambda p: [((0,), p[0] + n - d + a),
                                          ((1,), p[1] + c - b)]
                else:
                    expected = lambda p: [((0, 1), sum(p) + n - len(removed))]
                check(n, xs, ys, perm, removed, expected)
                pairs += 1
    for xs in combinations(first, 4):
        for ys in combinations(second, 4):
            a, b, c, d = xs
            A, B, C, D = ys
            removed = set(arc(a, b, n) + arc(c, d, n) + arc(A, B, n) + arc(C, D, n))
            expected = lambda p: [((1, 2), p[1]+p[2]+c-b+C-B),
                                  ((0, 3), p[0]+p[3]+n-D+a+A-d)]
            check(n, xs, ys, (0, 1, 2, 3), removed, expected)
            four += 1
    print(f"rim={n}, bin width={width}: {pairs} two-return, {four} four-return exchanges")


if __name__ == "__main__":
    for n, width in [(12, 4), (16, 6), (22, 8)]:
        replay(n, width)

