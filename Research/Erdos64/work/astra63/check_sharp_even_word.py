"""Finite controls for sharp_even_word.md. Run Python with assertions active."""

from itertools import combinations, product
from random import Random


def rank(rows):
    basis = {}
    for x in rows:
        while x:
            k = x.bit_length()
            if k not in basis:
                basis[k] = x
                break
            x ^= basis[k]
    return len(basis)


def test_word(p, fixed, pairs, *, sharp=False):
    m = len(pairs)
    edge = [(1 << a) ^ (1 << b) for _, a, b in pairs]
    r = rank(edge)
    assert set(fixed) == set(range(p))
    base = [(1 << x) ^ (1 << y)
            for x, y in zip(fixed, fixed[1:] + fixed[:1])]
    assert rank(base) == p - 1
    slots = [[] for _ in base]
    for i, (j, a, b) in enumerate(pairs):
        slots[j].append((i, a, b))
    for q in range(min(m, 2 * r) + 1):
        for omitted in combinations(range(m), q):
            skip = set(omitted)
            boundary = 0
            for i, e in enumerate(edge):
                if i not in skip:
                    boundary ^= e
            if boundary:
                continue
            retained = []
            equations = base.copy()
            for j, choices in enumerate(slots):
                now = fixed[j]
                for i, a, b in choices:
                    if i in skip:
                        continue
                    equations[j] ^= edge[i]
                    retained.append((1 << now) ^ (1 << a))
                    now = b
                retained.append((1 << now) ^ (1 << fixed[(j + 1) % len(fixed)]))
            connected = rank(retained) == p - 1
            if sharp and q < 2 * r:
                assert not connected
            if rank(equations) == p - 1:
                assert connected
                return q
    raise AssertionError((p, fixed, pairs))


def ladder(side_e, side_f, i, j, n, caps):
    # Vertices at half-integral coordinates, doubled. Rungs at even sites.
    e = (side_e, i)
    f = (side_f, j)
    low, high = i - 4, min(n, j + 4)
    spare = i - 2 if i % 2 == 0 else i - 1
    middle = [k for k in range(i + 1, j) if k % 2 == 0]
    start = side_e if caps else 1 - side_e
    if (start ^ (len(middle) % 2)) != 1 - side_f:
        middle.pop()
    assert len(middle) >= (j - i) / 2 - 2
    via = [(start, i)]
    for k in middle:
        side, t = via[-1]
        via += [(side, x) for x in range(t + 1, k + 1)]
        via += [(1 - side, k)]
    side, t = via[-1]
    assert side == 1 - side_f
    via += [(side, x) for x in range(t + 1, high + 1)]
    if caps:
        path = [(0, x) for x in range(low, spare + 1)]
        path += [(1, x) for x in range(spare, low - 1, -1)]
        other = [(side_f, x) for x in range(high, j - 1, -1)] + via
    else:
        path = [(side_e, x) for x in range(low, i + 1)]
        path += [(side_f, x) for x in range(j, high + 1)]
        other = [(start, x) for x in range(low, i)] + via
    assert len(path + other) == len(set(path + other))
    assert {path[0], path[-1], other[0], other[-1]} == set(product([0, 1], [low, high]))
    assert (path[0][1] == path[-1][1]) == caps
    visited = set()
    for pts in (path, other):
        for x, y in zip(pts, pts[1:]):
            visited.add(frozenset([x, y]))
            if {x, y} == {e, f}:
                continue
            if x[0] == y[0]:
                assert abs(x[1] - y[1]) == 1
            else:
                assert x[1] == y[1] and x[1] % 2 == 0
    assert frozenset([e, f]) in visited


if __name__ == "__main__":
    assert __debug__
    total = 0
    for p, t in [(2, 5), (3, 3)]:
        options = list(product(range(p), repeat=3))
        for n in range(t + 1):
            for pairs in product(options, repeat=n):
                test_word(p, list(range(p)), pairs)
                total += 1
    print("ordered small words", total)
    rng = Random(4829117)
    for _ in range(2500):
        p = rng.randrange(1, 8)
        fixed = list(range(p)) + [rng.randrange(p) for _ in range(rng.randrange(8))]
        rng.shuffle(fixed)
        pairs = [(rng.randrange(len(fixed)), rng.randrange(p), rng.randrange(p))
                 for _ in range(rng.randrange(13))]
        test_word(p, fixed, pairs)
    print("mixed repeated names", 2500)
    for p in range(2, 10):
        fixed = list(range(p)) + list(range(p - 2, 0, -1))
        pairs = [(i, a, b) for i, (a, b) in enumerate(zip(fixed, fixed[1:] + fixed[:1]))]
        assert test_word(p, fixed, pairs, sharp=True) == 2 * p - 2
    print("sharp path examples through", p)
    n = 80
    total = 0
    for i in range(12, n - 11):
        for j in range(i + 10, n + 1):
            for e, f, caps in product([0, 1], repeat=3):
                ladder(e, f, i, j, n, caps)
                total += 1
    print("same-ladder layouts", total)
