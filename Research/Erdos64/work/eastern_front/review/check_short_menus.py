"""Verify short-menu tables using only Python's standard library."""
from collections import Counter
from itertools import combinations, combinations_with_replacement, product

STRONG = (
    (3, 6, 7, 10),
    (4, 6, 7, 10, 11),
    (5, 6, 7, 8, 9, 12, 13),
    (5, 6, 9, 10),
    (6, 7, 8, 9, 10, 11, 12, 13, 16, 17),
    (6, 7, 8, 9, 10, 11, 13, 14),
    (6, 7, 8, 10, 11, 12, 14, 15),
    (7, 8, 9, 11, 12, 13, 15, 16),
)
WEAK = (6, 7, 8)
STARS = {
    'AAVVAAVVAAD': (1, 5, 6, 9),
    'AVVAAVVAAAD': (1, 4, 5, 8, 9),
    'AVVAAVVAAVD': (1, 4, 5, 8, 9),
    'AAAAAVVAAVVAAD': (5, 8, 9, 12),
    'DAAAVVAXVVAAVD': (2, 3, 7, 11, 12),
}
SPLIT = {
    'VAAVVAAV': ((2, 3), (6, 7)),
    'DAXVVAAV': ((1, 2), (6, 7)),
}


def dyadic(s):
    return any(x > 0 and x & (x-1) == 0 for x in s)


def arithmetic():
    for a in STRONG:
        assert max(v-u for u, v in zip(a, a[1:])) <= 3
        assert a[-1] >= 2*a[0] + (0 if a[0] == 5 else 2)
    for k in range(2, 6):
        total = 0
        for row in combinations_with_replacement(STRONG, k):
            sums = {0}
            for a in row:
                sums = {s+v for s, v in product(sums, a)}
            assert dyadic(sums)
            if k == 5:
                assert any(all(x in sums for x in range(u, 2*u+1)) for u in sums)
            total += 1
        print("length", k, "lists", total)


def paths(w):
    """Enumerate the direct and all owner-mediated passages, with terminal edges."""
    own = [i for i, c in enumerate(w, 1) if c in 'VD']
    sites = [i for i, c in enumerate(w, 1) if c in 'AD']
    ans = {}
    for i, j in combinations(sites, 2):
        lengths = {j-i+2}
        for x, y in product(own, repeat=2):
            if max(i, x) < min(j, y):
                lengths.add(4+abs(i-x)+abs(j-y))
        ans[i, j] = lengths
    return ans


def stars():
    for w, ports in STARS.items():
        # In the fourth word a separate triple uses sites 1,2,3.
        unused = 3 if w == 'AAAAAVVAAVVAAD' else 0
        if unused:
            assert w[:3] == 'AAA'
        routes = paths('X'*unused+w[unused:])
        for p in combinations(ports, 2):
            assert 8 in routes[p]
        print(w, "star", ports, "gain", len(ports)-2+unused//3-(len(w)//3-2))
    real = paths('DAAVVXAD')
    assert 4 in real[1, 3] and 4 in real[1, 8] and 8 in real[3, 8]


def partitions(w, menus):
    """All possible identifications, retaining even those with a more complex obstruction."""
    sites = tuple(i for i, c in enumerate(w, 1) if c in 'AD')

    def extend(idx, blocks):
        if idx == len(sites):
            yield blocks
            return
        v = sites[idx]
        for i, block in enumerate(blocks):
            if any(dyadic(menus[u, v]) for u in block):
                continue
            yield from extend(idx+1, blocks[:i]+(block+(v,),)+blocks[i+1:])
        yield from extend(idx+1, blocks+((v,),))
    yield from extend(0, ())


def rank(w, M, blocks):
    pairs = {}
    for i, j in combinations(range(len(blocks)), 2):
        lengths = set().union(*(M[min(x,y), max(x,y)] for x, y in product(blocks[i], blocks[j])))
        pairs[i, j] = any(set(a) <= lengths for a in STRONG)
    value = next(k-1 for k in range(len(blocks), 0, -1)
                 for ports in combinations(range(len(blocks)), k)
                 if all(pairs[p] for p in combinations(ports, 2)))
    if w in SPLIT:
        left, right = SPLIT[w]
        assert all(set(STRONG[0]) <= M[p] for p in (left, right))
        assert all(set(WEAK) <= M[p] for p in product(left, right))
        pos = {u: i for i, b in enumerate(blocks) for u in b}
        value = max(value, sum(pos[i] != pos[j] for i, j in (left, right)))
    return value


def forests():
    for w in (*SPLIT, 'AAVVAXVD', 'AAAAAVVAXVD', 'DAAAVVAAVVXXVVAAD', *STARS):
        M = paths(w)
        counts = Counter(rank(w, M, p) for p in partitions(w, M))
        print(w, "partitions", sum(counts.values()), "ranks", sorted(counts.items()))
        if w in STARS:
            assert min(counts) >= 2 + (w == 'DAAAVVAXVVAAVD')
        if w == 'DAAAVVAAVVXXVVAAD':
            assert min(counts) >= 5
        if w == 'DAXVVAAV':
            assert min(counts) >= 1


if __name__ == "__main__":
    arithmetic()
    stars()
    forests()
