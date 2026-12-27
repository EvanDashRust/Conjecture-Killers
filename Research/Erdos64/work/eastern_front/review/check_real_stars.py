"""Exact internal witnesses for real-centered all-high replacements.

The paths have one edge between consecutive positive indices. The center
is 0. A leaf at a positive index has a new single edge to that site. The
identities of leaves are unrestricted before the square/octagon tests.
Only the edges incident with the listed sites or center are used here.
"""
from itertools import combinations


def check(order, contacts, leaves, first=1):
    assert first in (1, 4)
    assert all(first <= x <= order for x in contacts + leaves)
    assert set(contacts).isdisjoint(leaves)
    assert len(set(leaves)) == len(leaves)
    adj = [[] for _ in range(order+1)]
    for x, y in ([(0, x) for x in contacts]
                 + [(i, i+1) for i in range(first, order)]):
        adj[x].append(y)
        adj[y].append(x)

    def paths(x, y, steps):
        def visit(z, left, p):
            if not left:
                if z == y:
                    yield p
                return
            for vertex in adj[z]:
                if vertex not in p:
                    yield from visit(vertex, left-1, p+(vertex,))
        yield from visit(x, steps, (x,))

    def segment(x, y):
        if y < x:
            return tuple(range(x, y-1, -1))
        return tuple(range(x, y+1))

    def check_pair(x, y):
        got = set(paths(x, y, 6))
        direct = segment(x, y)
        expected = {direct} if len(direct) == 7 else set()
        for a, b in combinations(contacts, 2):
            p = segment(x, a)+(0,)+segment(b, y)
            if len(p) == 7 and len(set(p)) == 7:
                expected.add(p)
        assert got and got == expected, (order, contacts, x, y)
        return min(got)

    singles = [min(paths(0, x, 3)) for x in leaves]
    pairs = [check_pair(x, y) for x, y in combinations(leaves, 2)]
    return singles, pairs


def text(paths):
    return ' '.join('-'.join(map(str, p)) for p in paths)


rows = [
    ('AAVVAXVD', [1, 5, 6], 1),
    ('AAAAAVVAXVD', [4, 8, 9], 4),
    ('DAAAVVAAVVXXVVAAD', [3, 4, 7, 8, 11, 12, 15], 1),
    ('AAVVAAVVAAD', [1, 5, 6, 9], 1),
    ('AVVAAVVAAAD', [1, 4, 5, 8, 9], 1),
    ('AVVAAVVAAVD', [1, 4, 5, 8, 9], 1),
    ('AAAAAVVAAVVAAD', [4, 8, 9, 12], 4),
    ('DAAAVVAXVVAAVD', [3, 4, 7, 8, 11, 12], 1),
]

if __name__ == "__main__":
    for word, leaves, first in rows:
        hub = [i+1 for i, c in enumerate(word) if c in 'VD']
        assert all(word[i-1] in 'AX' for i in leaves)
        if first == 4:
            assert word[:3] == 'AAA'
        singles, pairs = check(len(word), hub, leaves, first)
        gain = len(leaves) + (first == 4) - len(word)//3
        print(word, leaves, 'extra', gain)
        print(text(singles))
        print(text(pairs))
    for order, contacts, leaves in [
        (7, [1, 5, 6], [3, 4, 7]),
        (8, [1, 2, 6], [3, 4, 8]),
        (8, [2, 3, 6], [1, 4, 8]),
        (8, [2, 3, 7], [1, 4, 5]),
        (9, [2, 3, 7], [1, 4, 5, 9]),
        (9, [2, 3, 6, 7], [1, 4, 5, 8]),
    ]:
        singles, pairs = check(order, contacts, leaves)
        print('window', order, contacts, leaves)
        print(text(singles))
        print(text(pairs))
    for n in range(2, 13):
        hub = [i for i in range(1, 4*n+1) if i % 4 in (2, 3)]
        leaves = [i for i in range(1, 4*n+1) if i % 4 in (0, 1)]
        check(4*n, hub, leaves)
    print('periodic checks 2 through 12 passed')
